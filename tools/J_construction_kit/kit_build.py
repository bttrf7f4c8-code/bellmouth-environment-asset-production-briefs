#!/usr/bin/env python3
"""Puts kit pieces together from a short list and checks the building.

    python3 tools/J_construction_kit/kit_build.py <building.json> [--out folder] [--check] [--pictures]

Reads   the list of pieces (cells, storey, yaw), kit_pieces.json (joints of every piece) and kit_joins.csv (measured joints)
Writes  layout.json, placements.csv, plan.svg, joints.csv (and ground.json) into the folder of the building, in the format of tools/placement
Checks  grid, two pieces in one place, support, open ends, every joint against the measured list, doors that open onto a drop
--check     also runs layout_check.py (collision hulls against each other, walk through the building); needs bpy
--pictures  also runs layout_view.py; needs bpy
Plain Python 3 otherwise. Concept tool: it says whether pieces fit, not who may build where."""
import argparse, collections, csv, json, math, os, shutil, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); PLACE = os.path.join(ROOT, "tools", "placement"); sys.path[:0] = [HERE, PLACE]
import kit_rules as K, orra_place as O, orra_ground as OG
BATCHES = ["Batch_018", "Batch_034", "Batch_055", "Batch_075", "Batch_080"]; NEW = os.path.join(HERE, "new_pieces"); EPS = 1e-3
GROUPS = {"floor": "floors", "foundation": "floors", "ramp": "stairs", "stair": "stairs", "gable": "roof", "roof": "roof", "ridge": "roof", "fence": "yard", "yard wall": "yard", "gate": "yard", "work bay": "yard", "store": "yard", "lookout": "yard", "balcony": "balcony"}
OWN_STEPS = {"DoorwayWall_HillSteps_2m": 1.}          # door pieces that bring their own steps down to the ground
ROOFS = ("gable", "roof", "ridge")
unit = lambda v: tuple(c / math.sqrt(sum(q * q for q in v)) for c in v)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
length = lambda v: math.sqrt(dot(v, v))


class Kit:
    """What is known about the pieces: joints (kit_pieces.json), measured pairs (kit_joins.csv), joint covers (new_pieces)."""
    def __init__(s, folder=HERE, root=ROOT):
        with open(os.path.join(folder, "kit_pieces.json"), encoding="utf-8") as f: s.data = json.load(f)
        s.of = {e["piece"]: e for e in s.data["pieces"]}; s.short = {}; [s.short.setdefault(n[5:], []).append(n) for n in s.of]
        with open(os.path.join(folder, "kit_joins.csv"), encoding="utf-8") as f: s.pairs = {frozenset([(r["a"], r["a_joint"], 0), (r["b"], r["b_joint"], 1 if (r["a"], r["a_joint"]) == (r["b"], r["b_joint"]) else 0)]): r for r in csv.DictReader(f)}
        s.meshes = O.Pieces(root, BATCHES); s.covers = {}
        with open(os.path.join(NEW, "manifest.json"), encoding="utf-8") as f: s.covers = {a["name"]: O.Piece("generated", a) for a in json.load(f)["assets"]}
    def find(s, name):
        """Full name (0227_WindowWall_2m), name without number if it is unambiguous, or number of a main piece."""
        n = str(name).replace("ORRA-", "")
        if n in s.of: return s.of[n]
        m = s.short.get(n) or [k for k in s.of if k.startswith(n + "_") and s.meshes["ORRA-" + k].role == "primary"]
        if len(m) != 1: raise KeyError("no such kit piece: %s%s" % (name, " (more than one: %s)" % ", ".join(m) if m else ""))
        return s.of[m[0]]
    def pair(s, a, ja, b, jb): return s.pairs.get(frozenset([(a, ja, 0), (b, jb, 1 if (a, ja) == (b, jb) else 0)]))


class One:
    """One placed piece. Turns are multiples of 90 degrees, so everything stays exact."""
    def __init__(s, n, e, pos, yaw, mirror, q, where):
        s.n, s.e, s.pos, s.yaw, s.mirror, s.q, s.where, s.name, s.family = n, e, pos, yaw % 360, mirror, q, where, e["piece"], e["family"]; a = math.radians(s.yaw); s.c, s.s = (round(math.cos(a)), round(math.sin(a))) if s.yaw % 90 == 0 else (math.cos(a), math.sin(a)); s.J = []
        for j in e["joints"]: s.J.append(dict(j, piece=s, A=s.at(j["at"]), B=s.at(j["to"]), D=unit(s.turn(j["dir"])), body_w=s.turn(j["body"]) if "body" in j else None, met=[]))
        r = e["footprint"]["metres"]; s.rect = None
        if r: P = [s.at((x, y, 0)) for x in (r[0], r[2]) for y in (r[1], r[3])]; s.rect = (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P))
        s.flat = s.family in ("floor", "foundation") and s.rect and s.rect[2] > s.rect[0] or s.name.endswith(("CornerFloor", "Floor", "Landing")) and s.family in ("cut corner", "stair")
    def turn(s, v): x = -v[0] if s.mirror else v[0]; return (s.c * x - s.s * v[1] + 0., s.s * x + s.c * v[1] + 0., v[2] + 0.)
    def at(s, p): q = s.turn(p); return tuple(a + b for a, b in zip(s.pos, q))
    def __str__(s): return "%s (%s)" % (s.name, s.where)


# ---------------------------------------------------------------- joints
def meet(a, b):
    """Do two joints lie on each other? Returns the covered stretch of a and of b as (from, to) in metres, or None."""
    La, Lb = length(sub(a["B"], a["A"])), length(sub(b["B"], b["A"]))
    if La < EPS and Lb < EPS: return ((0, 0), (0, 0)) if length(sub(a["A"], b["A"])) < EPS else None
    if La < EPS: m = meet(b, a); return m and (m[1], m[0])
    u = unit(sub(a["B"], a["A"])); t = []
    for p in (b["A"], b["B"]):
        d = sub(p, a["A"]); k = dot(d, u); t.append(k)
        if length(sub(d, tuple(k * c for c in u))) > EPS: return None
    lo, hi = max(min(t), 0.), min(max(t), La)
    if Lb < EPS: return ((lo, lo), (0, 0)) if -EPS <= t[0] <= La + EPS else None
    if hi - lo < .01: return None
    s = 1 if t[1] > t[0] else -1; q = sorted(((lo - t[0]) * s, (hi - t[0]) * s)); return (lo, hi), tuple(q)


def onto_face(h, w):
    """Something that hangs on a wall or leans against it may do so at any height between 1 m below the floor and the wall head."""
    top = max(j["A"][2] for j in w["piece"].J if j["kind"] == "wall_face"); z = h["A"][2]
    if w["name"] != "face_foot" or not w["A"][2] - 1. - EPS <= z <= top + EPS: return None
    return meet(h, dict(w, A=(*w["A"][:2], z), B=(*w["B"][:2], z)))


def connect(items):
    """Finds all joints that meet: opposite directions, kinds that may join. Fills j["met"] with (other joint, from, to)."""
    J = [j for p in items for j in p.J]; out = []; by = collections.defaultdict(list); box = lambda j: [(min(a, b), max(a, b)) for a, b in zip(j["A"], j["B"])]
    for i, j in enumerate(J): j["box"] = box(j); by[j["kind"]].append((i, j))
    for i, a in enumerate(J):
        for kb in sorted({y for x, y in K.JOIN if x == a["kind"]}):
            for k, b in by[kb]:
                face = {a["kind"], b["kind"]} == {"hang", "wall_face"}
                if k <= i or a["piece"] is b["piece"] or dot(a["D"], b["D"]) > -.999 or any(p[1] < q[0] - EPS or q[1] < p[0] - EPS for p, q in list(zip(a["box"], b["box"]))[:2 if face else 3]): continue
                if face: m = onto_face(a, b) if a["kind"] == "hang" else (lambda q: q and (q[1], q[0]))(onto_face(b, a))
                else: m = meet(a, b)
                if m: a["met"].append((b, *m[0])); b["met"].append((a, *m[1])); out.append((a, b))
    return out


def bare(j, kinds=None):
    """Length of a joint that no partner covers; for a joint in one point 1 if there is none."""
    L = length(sub(j["B"], j["A"])); R = sorted((a, b) for o, a, b in j["met"] if kinds is None or o["kind"] in kinds)
    if L < EPS: return 0. if R else 1.
    if any(o["kind"] in ("post_side", "stair_side") and (kinds is None or o["kind"] in kinds) and a <= EPS and b >= L - .01 for o, a, b in j["met"]): return 0.
    t = free = 0.
    for a, b in R: free += max(a - t, 0.); t = max(t, b)
    free += max(L - t, 0.); return free if free > .02 else 0.


# ---------------------------------------------------------------- the building
class Building:
    def __init__(s, spec, kit=None):
        s.spec, s.kit, s.items, s.bad, s.notes = spec, kit or Kit(), [], [], []; s.land = Land(spec["ground"]) if spec.get("ground") else None
        for i, q in enumerate(spec["pieces"]): s.add(i + 1, q)
        s.joins = connect(s.items); s.grid(); s.places(); s.support(); s.ends(); s.measured(); s.doors(); s.close()
    def fault(s, check, text): s.bad.append((check, text))
    def add(s, i, q):
        cx, cy = q["cell"]; x, y, z = cx * K.CELL, cy * K.CELL, q.get("level", 0) * K.STOREY + q.get("steps", 0) * K.SITE_STEP; yaw = float(q.get("yaw", 0)); a = math.radians(yaw); c, n = math.cos(a), math.sin(a); u = 0.
        if "row" in q:                                    # pieces that follow each other along the wall, down the steps if they have any; a number leaves so many cells free
            for k, m in enumerate(q["row"]):
                if isinstance(m, (int, float)): u += m * K.CELL; continue
                p = m if isinstance(m, dict) else dict(piece=m); e = s.kit.find(p["piece"]); r = dict({k_: v for k_, v in q.items() if k_ != "row"}, **p); s.items.append(One(len(s.items), e, (x + u * c, y + u * n, z), yaw, r.get("mirror", False), r, "entry %d, piece %d" % (i, k + 1))); u += e["length_m"]; z += next((j["at"][2] for j in e["joints"] if j["kind"] in ("yard_end", "fence_end", "ridge_end") and j["name"] == "end"), 0.)
        else:
            e = s.kit.find(q["piece"]); r = e["footprint"]["metres"] or (0, 0, 2, 2); w, d = abs(r[2] - r[0]) or K.CELL, abs(r[3] - r[1]) or K.CELL
            for k in range(q.get("repeat", [1, 1])[0]):
                for m in range(q.get("repeat", [1, 1])[1]): dz = q.get("rise", [0, 0]); s.items.append(One(len(s.items), e, (x + k * w * c - m * d * n, y + k * w * n + m * d * c, z + (k * dz[0] + m * dz[1]) * K.SITE_STEP), yaw, q.get("mirror", False), q, "entry %d%s" % (i, "" if q.get("repeat", [1, 1]) == [1, 1] else ", no. %d.%d" % (k + 1, m + 1))))

    # ---- checks
    def grid(s):
        for p in s.items:
            if p.e["footprint"]["kind"] == "loose" and not p.name.endswith("Firewood"): continue
            if p.yaw % K.YAW_STEP: s.fault("grid", "%s: yaw %g is not a multiple of %d" % (p, p.yaw, K.YAW_STEP)); continue
            if not K.on_grid(p.pos) and not p.q.get("free"): s.fault("grid", "%s: pivot at %s is off the %g m grid" % (p, [round(v, 3) for v in p.pos], K.STEP))
            for j in p.J:
                if not j.get("free_end") and not j.get("thickness") and not p.q.get("free") and not (K.on_grid(j["A"]) and K.on_grid(j["B"])): s.fault("grid", "%s: joint %s is off the grid" % (p, j["name"]))
    def places(s):
        """Two floors, two roofs or two walls in the same place."""
        def halves(p, q): return any(a["kind"] == b["kind"] and a["kind"] in ("hip_side", "valley_side") and dot(a["D"], b["D"]) < -.99 and meet(a, b) for a in p.J for b in q.J)          # the two panels of one hip or valley share their cell
        def cross(a, b): return min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
        F = [(p, "roof" if p.family == "roof" else "floor") for p in s.items if p.flat or p.family == "roof" and p.rect and p.rect[2] > p.rect[0] and p.rect[3] > p.rect[1]]
        for i, (p, k) in enumerate(F):
            for q, m in F[i + 1:]:
                if k == m and abs(p.pos[2] - q.pos[2]) < .4 and min(cross(p.rect, q.rect)) > .01 and not halves(p, q): s.fault("one place", "%s and %s cover the same cells" % (p, q))
        W = [(p, j, j["A"][2] + (max(q["B"][2] for q in p.J) - j["A"][2])) for p in s.items for j in p.J if j["kind"] == "wall_foot"]; Y = [(p, p.rect, p.pos[2]) for p in s.items if p.family in ("fence", "yard wall", "gate", "balcony", "store", "work bay") and p.rect]
        for i, (p, a, za) in enumerate(W):
            for q, b, zb in W[i + 1:]:
                if p is q or min(za, zb) - max(a["A"][2], b["A"][2]) < .01: continue
                m = meet(dict(a, A=(*a["A"][:2], 0.), B=(*a["B"][:2], 0.)), dict(b, A=(*b["A"][:2], 0.), B=(*b["B"][:2], 0.)))
                if m and m[0][1] - m[0][0] > .01: s.fault("one place", "%s and %s stand on the same line" % (p, q))
        for p in s.items:                                 # an inner wall that starts at the grid line would stand inside the outer wall and look out of it
            for j in p.J:
                if j["kind"] != "wall_side": continue
                for q in s.items:
                    f = next((g for g in q.J if g["kind"] == "wall_foot"), None)
                    if q is p or f is None or q.family == "gable" or abs(q.pos[2] - p.pos[2]) > .1 or dot(f["D"], (0, 0, -1)) < .9 or not any(g["body_w"] and dot(g["body_w"], j["D"]) < -.99 for g in q.J if g["kind"] == "wall_side"): continue
                    m = meet(dict(f, A=(*f["A"][:2], 0.), B=(*f["B"][:2], 0.)), dict(A=(*j["A"][:2], 0.), B=(*j["A"][:2], 0.), D=j["D"], kind="point"))
                    if m and (EPS < m[0][0] < length(sub(f["B"], f["A"])) - EPS or any(g["kind"] == "wall_side" and dot(g["D"], h["D"]) < -.99 for h in q.J if h["kind"] == "wall_side" and length(sub(h["A"][:2], j["A"][:2])) < EPS for g, _, _ in h["met"] if g is not j)): s.fault("one place", "%s runs from inside into %s: behind a timber wall use InnerWall_184, behind a stone wall InnerWall_170" % (p, q)); break
        for i, (p, r, z) in enumerate(Y):
            for q, t, u in Y[i + 1:]:
                if p.family == q.family and abs(z - u) < .3 and p.rect[2] - p.rect[0] + p.rect[3] - p.rect[1] > 0:
                    w = cross(r, t)
                    if min(w) > .01 or min(w) > -EPS and max(w) > .01 and (p.yaw - q.yaw) % 180 == 0 and p.family in ("fence", "yard wall", "gate"): s.fault("one place", "%s and %s stand in the same place" % (p, q))
        for i, p in enumerate(s.items):
            for q in s.items[i + 1:]:
                if p.name == q.name and p.pos == q.pos and p.yaw == q.yaw and p.mirror == q.mirror: s.fault("one place", "%s is there twice (%s)" % (p, q.where))
    def surfaces(s, x, y, skip=None):
        """Heights of everything one can stand on at a point: floors, balconies, stairs, ramps, ground."""
        out = [s.land.z(x, y)] if s.land else []
        for p in s.items:
            if p is skip or not p.rect or not (p.rect[0] - EPS <= x <= p.rect[2] + EPS and p.rect[1] - EPS <= y <= p.rect[3] + EPS): continue
            if p.flat or p.family == "balcony": out.append(p.pos[2])
            elif p.family in ("stair", "ramp") and "climb" in p.e:
                t, f = next(j for j in p.J if j["kind"] in ("stair_top", "ramp_top")), next(j for j in p.J if j["kind"] in ("stair_foot", "ramp_foot")); d = unit((*sub(t["A"], f["A"])[:2], 0.)) if p.family == "ramp" else tuple(t["D"]); run = p.e["climb"]["run_m"] if p.family == "ramp" else 2.; k = dot(sub((x, y, 0), (*f["A"][:2], 0)), t["D"]) / run; out.append(f["A"][2] + max(0., min(1., k)) * (t["A"][2] - f["A"][2]))
            elif p.name.endswith("HoopOnSteps_4m"): out += [p.pos[2], p.pos[2] + .5]
            elif p.family == "lookout": out.append(p.pos[2] + (0. if "Cantilever" in p.name else 3.))
        return out
    def support(s):
        carried = []; F = [p for p in s.items if p.flat]
        def grounded(p, lo, hi, pts):
            """The ground has to lie between lo and hi, measured from the floor level of the piece."""
            for x, y in pts:
                g = s.land.z(x, y) - p.pos[2] if s.land else 0. - p.pos[2]
                if g < lo - .02: s.fault("support", "%s hangs %.2f m above the ground at (%.1f, %.1f)" % (p, lo - g, x, y)); return
                if g > hi + .02: s.fault("support", "%s: the ground stands %.2f m too high at (%.1f, %.1f)" % (p, g - hi, x, y)); return
        def on_floor(me, a, b, z): return all(any(abs(h - z) < .03 for h in s.surfaces(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, me)) for t in (.05, .5, .95))          # without the stair itself
        def held(x, y, z, me):
            """A floor corner is held by a wall head, a footing, a post, a foundation or a stair well beam."""
            q = (x, y, z)
            for p in s.items:
                for j in p.J:
                    if j["kind"] in ("wall_head", "inner_head", "footing_top", "post_head") and meet(j, dict(A=q, B=q)): return True
            return False
        for p in s.items:
            n, r, lo = p.name, p.rect, p.e["bounds"][0][2]; short = n[5:]
            if p.q.get("held"): s.notes.append("%s: held by %s" % (p, p.q["held"])); continue
            if p.flat and p.family != "foundation" and short not in ("StairModule_Landing",):
                C = [(x, y) for x in (r[0], r[2]) for y in (r[1], r[3])]; z = p.pos[2]
                if short in ("FloorPanel_PoleFoot_2m",): grounded(p, lo, -.19, C); continue
                for x, y in C:
                    if held(x, y, z, p): continue
                    ok = False
                    for ux, uy in ((1, 0), (0, 1)):      # joists span up to 4 m between two held points, along floor edges
                        e = []
                        for sg in (1, -1):
                            for k in range(1, 9):
                                a, b = x + sg * k * .5 * ux, y + sg * k * .5 * uy
                                if not any(f.rect[0] - EPS <= a <= f.rect[2] + EPS and f.rect[1] - EPS <= b <= f.rect[3] + EPS and abs(f.pos[2] - z) < EPS for f in F): break
                                if held(a, b, z, p): e.append(k * .5); break
                        ok |= len(e) == 2 and sum(e) <= 4.01
                    if not ok: s.fault("support", "%s: nothing holds the floor at (%g, %g), %g m up" % (p, x, y, z))
            elif p.family == "foundation": grounded(p, lo, -.02 if "Hill" not in n else 9., [(x, y) for x in (r[0], (r[0] + r[2]) / 2, r[2]) for y in (r[1], (r[1] + r[3]) / 2, r[3])] if "Hill" not in n and "Cellar" not in n else [(r[0], r[1]), (r[2], r[1])])
            elif short == "FloorPanel_Footing": grounded(p, lo, -.19, [p.pos[:2]])
            elif short == "StairModule_Landing":
                if not all(any(o["kind"] in ("stair_top", "floor_edge") for o, _, _ in j["met"]) for j in [next((j for j in p.J if j["met"]), p.J[0])]): s.fault("support", "%s: no stair arrives at the landing" % p)
                else: grounded(p, lo, -.05, [(r[0] + .1, r[1] + .1), (r[2] - .1, r[3] - .1)]) if s.land and not any(abs(h - p.pos[2] - lo) < .05 for h in s.surfaces((r[0] + r[2]) / 2, (r[1] + r[3]) / 2, p)) else None
            elif p.family in ("wall", "half wall", "stone wall", "window wall", "door wall", "cut corner", "gable") and r and p.J:
                for j in p.J:
                    if j["kind"] == "wall_foot":
                        f = bare(j, ("floor_seat", "wall_head"))
                        if f and p.family == "cut corner" and on_floor(p, j["A"], j["B"], j["A"][2]): continue          # the slanting wall crosses the floor of its cell
                        if f and s.land and p.family != "gable": u = [j["A"][i] + (j["B"][i] - j["A"][i]) * t for t in (.02, .5, .98) for i in (0, 1)]; grounded(p, min(lo, -.03), .30 if "Hill" not in n and "Battered" not in n and "Slope" not in n else 2.5, list(zip(u[::2], u[1::2])))
                        elif f: s.fault("support", "%s: %.2f m of its foot stand on nothing" % (p, f))
                    elif j["kind"] == "inner_foot" and not on_floor(p, j["A"], j["B"], j["A"][2]): s.fault("support", "%s: there is no floor under all of its foot" % p)
                    elif j["kind"] == "roof_bear" and bare(j, ("wall_head",)): s.fault("support", "%s: its lower edge does not lie on walls everywhere (%s)" % (p, j["name"]))
                    elif j["kind"] == "post_foot" and not j["met"]:
                        if s.land: grounded(p, min(lo, -.05), .3, [p.pos[:2]])
                        else: s.fault("support", "%s stands on nothing" % p)
            elif p.family == "roof" and any(j["kind"] == "roof_bear" for j in p.J):
                low = next(j for j in p.J if j["kind"] == "roof_low"); b = next(j for j in p.J if j["kind"] == "roof_bear")
                if bare(b, ("wall_head",)) and bare(low, ("roof_high",)): s.fault("support", "%s: its lower edge lies neither on a wall nor on a roof panel" % p)
            elif p.family in ("stair", "ramp"):
                for j in p.J:
                    if j["kind"] in ("stair_foot", "ramp_foot") and not any(o["kind"] in ("stair_top", "stair_base") for o, _, _ in j["met"]) and not on_floor(p, j["A"], j["B"], j["A"][2]):
                        u = [j["A"][i] + (j["B"][i] - j["A"][i]) * t for t in (.05, .5, .95) for i in (0, 1)]; g = max(abs(min((s.land.z(x, y) if s.land else 0.) - j["A"][2] for x, y in zip(u[::2], u[1::2]))), abs(max((s.land.z(x, y) if s.land else 0.) - j["A"][2] for x, y in zip(u[::2], u[1::2]))))
                        if g > .11 and "Terrace" not in n or g > .5: s.fault("support", "%s: its foot is %.2f m off the ground" % (p, g))
            elif p.family in ("fence", "yard wall", "gate", "work bay", "lookout", "store") and r and short != "LeanToStore_Side":
                if short == "LookoutDeck_StairTrestle" or p.e["role"] == "loose part": continue
                P = [(r[0], r[1]), (r[2], r[3])] if p.family in ("fence", "yard wall", "gate") else [(x, y) for x in (r[0], r[2]) for y in (r[1], r[3])]; tilt = .5 if any(w in n for w in ("Stepped", "Raked", "Hoop", "Stilt", "Cantilever", "TwoTier")) else 0.; grounded(p, lo - (0 if s.land else 9), .30 + tilt * (2 if "Stilt" in n or "Cantilever" in n else 1), P)
    def ends(s):
        for p in s.items:
            left = p.q.get("open_ends", {})
            for j in p.J:
                if j["kind"] not in K.MUST_CLOSE or j.get("inner"): continue
                if j.get("one_of_four"):
                    if j["name"] == "side_x" and not any(k["met"] for k in p.J): s.fault("open ends", "%s stands alone: it needs %s" % (p, K.MUST_CLOSE[j["kind"]]))
                    continue
                f = bare(j)
                if f and j["kind"] == "ridge_end" and any(o["kind"] in ("ridge_end", "hip_end", "valley_end") and length(sub(o["A"], j["A"])) < EPS for q in s.items if q is not p for o in q.J): continue          # the ridge ends where hips, valleys or another ridge arrive
                if f and j["kind"] == "balcony_side" and any(o["kind"] == "wall_face" and (m := meet(j, o)) and m[0][1] - m[0][0] > length(sub(j["B"], j["A"])) - .02 for q in s.items if q is not p for o in q.J): continue          # the balcony ends at the face of another wall
                if not f or j["kind"] == "stair_top" and s.land and all(abs(s.land.z(*[j["A"][i] + (j["B"][i] - j["A"][i]) * t for i in (0, 1)]) - j["A"][2]) < .12 for t in (.1, .5, .9)): continue
                if j["name"] in left: s.notes.append("%s: %s left open: %s" % (p, j["name"], left[j["name"]])); continue
                L = length(sub(j["B"], j["A"])); s.fault("open ends", "%s: %s at (%g, %g, %g) is open%s; it needs %s" % (p, j["name"], *[round(v, 2) for v in j["A"]], " over %.2f of %.2f m" % (f, L) if L > EPS else "", K.MUST_CLOSE[j["kind"]]))
    def measured(s):
        """Every tight joint against kit_joins.csv."""
        s.rows = []
        for a, b in s.joins:
            tight, means = K.may_join(a["kind"], b["kind"]); r = s.kit.pair(a["piece"].name, a["name"], b["piece"].name, b["name"]); P, Q = a["piece"], b["piece"]; same = a["look"] == b["look"]; L = max((hi - lo for o, lo, hi in a["met"] if o is b), default=0.)
            res = r["result"] if r else "not measured" if tight else "meets on the grid"
            if tight and r is None and {a["kind"], b["kind"]} == {"wall_side", "post_side"}: res = "post stands on the other side"      # the wall passes behind the post
            s.rows.append(dict(a=P.n, b=Q.n, a_piece=P.name, a_joint=a["name"], b_piece=Q.name, b_joint=b["name"], what=means, x=round(max(a["A"][0], b["A"][0]), 3), y=round(max(a["A"][1], b["A"][1]), 3), z=round(max(min(a["A"][2], a["B"][2]), min(b["A"][2], b["B"][2])), 3), length_m=round(L, 2), a_look=a["look"], b_look=b["look"], result=res, slit_mm=r["slit_mm"] if r else "", cover="", boundary=""))
            why = P.q.get("accept") or Q.q.get("accept")
            if res == "not measured": s.fault("joints", "%s %s / %s %s: this joint is not on the measured list" % (P, a["name"], Q, b["name"]))
            if r and r["result"].startswith("no"):
                if {a["kind"], b["kind"]} == {"wall_side", "post_side"} and r["result"] == "no: the wall is deeper than the post" and why is None: s.fault("joints", "%s / %s: the wall is %s mm deeper than the post; stone walls need a stone pier" % (P, Q, r["wall_behind_post_mm"]))
                elif {a["kind"], b["kind"]} == {"yard_end", "gate_side"} and any(o.get("one_of_four") for j in (a, b) for o, _, _ in j["met"]): s.rows[-1]["result"] = "fits: an end pier stands between"
                elif why: s.notes.append("%s / %s: %s, accepted: %s" % (P, Q, r["result"], why))
                elif {a["kind"], b["kind"]} == {"yard_end", "gate_side"}: s.fault("joints", "%s / %s: %s mm open between the gate and the wall; it needs PerimeterWall_EndPier at the joint" % (P, Q, r["slit_over_60mm"]))
                else: s.fault("joints", "%s %s / %s %s: %s (slit %s mm, faces in one plane %s cm2)" % (P, a["name"], Q, b["name"], r["result"][4:], r["slit_mm"], r["flicker_cm2"]))
            elif r and r["result"] == "only with a floor between" and any(any(o["kind"] == "floor_seat" for o, _, _ in j["met"]) and not bare(j, ("floor_seat",)) for j in (a, b) if j["kind"] == "wall_foot"): s.rows[-1]["result"] = "fits: a floor lies between"
            elif r and r["result"] == "only with a floor between" and not why: s.fault("joints", "%s on %s: %s mm open between the two walls, a floor has to lie between them" % (P, Q, r["slit_over_60mm"]))
    def doors(s):
        for p in s.items:
            o = p.e.get("opening")
            if not o or p.family != "door wall" or p.q.get("no_way"): continue
            m = (o["nominal"][0] + o["nominal"][1]) / 2; z = p.pos[2]; down = OWN_STEPS.get(p.name[5:], .47)
            for side, y, d in (("outside", -.75 if down < .9 else -1.8, down), ("inside", .65, .47)):
                q = p.at((m, y, 0)); h = [v - z for v in s.surfaces(q[0], q[1])] or [-9.]
                if not any(-d - .02 <= v <= .10 + (down if side == "outside" else 0) for v in h): s.fault("doors", "%s: %s of the door there is a drop of %.2f m" % (p, side, -max([v for v in h if v < .11] or [-9.])))
    def close(s):
        """Puts a joint cover on every wall joint that needs one: a lath on timber and mixed joints, mortar between stone walls. A post on the joint is a cover too."""
        s.covers = []; at_post = collections.defaultdict(list)
        for p in s.items:
            for j in p.J:
                if j["kind"] == "post_side": at_post[tuple(round(v, 2) for v in j["A"][:2])].append((min(j["A"][2], j["B"][2]), max(j["A"][2], j["B"][2])))
        for (a, b), r in zip(s.joins, s.rows):
            kinds = {a["kind"], b["kind"]}
            if kinds == {"yard_end", "gate_side"}: r["boundary"] = "straight joint at the gate"; continue
            if not kinds <= {"wall_side", "gable_ridge"}: r["boundary"] = ("same material" if a["look"] == b["look"] else {"wall_side": "the post covers the wall ends", "post_side": "the post covers the wall ends"}.get(a["kind"], "%s against %s: %s" % (a["look"], b["look"], r["what"]))); continue
            m = s.kit.pair(a["piece"].name, a["name"], b["piece"].name, b["name"]); z0, z1 = max(min(j["A"][2], j["B"][2]) for j in (a, b)), min(max(j["A"][2], j["B"][2]) for j in (a, b)); q = tuple(round(v, 2) for v in a["A"][:2]); stone = a["look"] == b["look"] == "stone"
            if any(lo <= z0 + EPS and hi >= z1 - EPS for lo, hi in at_post.get(q, [])): r["cover"], r["boundary"] = "post", "the post covers the joint"; continue
            if (m and not m["cover"]) and a["look"] == b["look"]: r["boundary"] = "same material"; continue
            n = K.cover(a["look"], b["look"], z1 - z0); w = a["body_w"] or b["body_w"] or a["piece"].turn(K.Y); w = a["piece"].turn(K.Y) if a["body_w"] is None else w; yaw = math.degrees(math.atan2(w[1], w[0])) - 90; s.covers.append((n, (a["A"][0], a["A"][1], z0), O.wrap(yaw), a["piece"], b["piece"])); r["cover"], r["boundary"] = n, "same material, mortar in the joint" if stone else "same material, lath over the joint" if a["look"] == b["look"] else "%s against %s: straight joint with a lath over it" % (a["look"], b["look"])

    # ---- output
    def layout(s):
        L = O.Layout(s.kit.meshes, s.spec["name"]); own = {}; J = collections.defaultdict(set); [(J[a["piece"].n].add(b["piece"].n), J[b["piece"].n].add(a["piece"].n)) for a, b in s.joins]; parts = collections.defaultdict(list)
        for p in s.items:
            g = p.q.get("group") or ("roof" if "RoofCorner" in p.name else None) or GROUPS.get(p.family, "posts" if p.rect and p.rect[0] == p.rect[2] and p.rect[1] == p.rect[3] else "walls"); own[p.n] = L.put("ORRA-" + p.name, p.pos, p.yaw, g, p.q.get("note", ""), roll=180. if p.mirror else 0., scale=-1. if p.mirror else 1.); how = p.q.get("open", True if p.family == "door wall" else False); k = float(how)
            if p.q.get("parts") == "none": continue
            for short, at, pose in K.SEATS.get(p.name[5:], []):
                if pose.get("leave_out") and k > .5: continue
                m = p.mirror != bool(pose.get("mirror")); yaw = pose.get("yaw", 0.) * k; q = p.at((at[0] + pose.get("slide", 0.) * k, at[1], at[2])); n = next(x for x in s.kit.of if x[5:] == short); parts[p.n].append(L.put("ORRA-" + n, q, p.yaw + (-yaw if p.mirror else yaw), g, "part of %d" % own[p.n].id, roll=(180. if m else 0.) + pose.get("roll", 0.) * k, scale=-1. if m else 1.))
        for n, at, yaw, a, b in s.covers: c = L.put(s.kit.covers[n], at, yaw, "roof" if "gable" in (a.family, b.family) else "covers", "over the joint of %d and %d" % (own[a.n].id, own[b.n].id)); L.allow(c, *[own[i] for i in {a.n, b.n} | J[a.n] | J[b.n]], *parts[a.n], *parts[b.n])
        for i, p in enumerate(s.items):
            [L.allow(own[p.n], own[k]) for k in J[p.n]]; [L.allow(x, y) for x in parts[p.n] for y in [own[k] for k in J[p.n] | {p.n} | {m for k in J[p.n] for m in J[k]}] + parts[p.n]]
            for q in s.items[i + 1:]:                     # roof on gables, posts and walls; pieces that meet in one grid point at a corner
                if {p.family, q.family} & set(ROOFS) and s.near(p, q): L.allow(own[p.n], own[q.n])
                elif s.corner(p, q) or {p.name[5:], q.name[5:]} & K.PARTS and s.near(p, q): L.allow(own[p.n], own[q.n])
                elif "stair" in (p.family, q.family) and {p.family, q.family} & {"foundation", "floor"} and abs(p.pos[2] - q.pos[2]) < EPS and s.near(p, q): L.allow(own[p.n], own[q.n])          # a stair that begins in the middle of a room stands on the floor
        return L, own
    def near(s, p, q):
        """Closer than half a metre in plan. A loose part counts by its own size."""
        box = lambda x: x.rect or (lambda P: (min(c[0] for c in P), min(c[1] for c in P), max(c[0] for c in P), max(c[1] for c in P)))([x.at((a, b, 0)) for a in (x.e["bounds"][0][0], x.e["bounds"][1][0]) for b in (x.e["bounds"][0][1], x.e["bounds"][1][1])]); p, q = box(p), box(q); return all(min(p[i + 2], q[i + 2]) - max(p[i], q[i]) > -.51 for i in (0, 1))
    def corner(s, p, q):
        """Two pieces that touch the same corner post, or a floor and a wall on its corner."""
        A, B = ({tuple(round(v, 2) for v in c) for j in x.J for c in (j["A"], j["B"])} for x in (p, q)); return bool(A & B)
    def write(s, folder):
        os.makedirs(folder, exist_ok=True); L, own = s.layout(); names = dict(grid="every pivot and joint on the grid, turns of 90 degrees", **{"one place": "no two pieces in one place", "support": "everything stands on something", "open ends": "no open wall, roof, stair or fence ends", "joints": "every tight joint is on the measured list as fitting", "doors": "no door opens onto a drop"})
        for k, v in names.items(): t = [x for c, x in s.bad if c == k]; L.check(v, not t, "; ".join(t[:20]))
        for r in s.rows: r["a"], r["b"] = own[r["a"]].id, own[r["b"]].id
        if s.rows:
            with open(os.path.join(folder, "joints.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, list(s.rows[0])); w.writeheader(); w.writerows(s.rows)
        if os.path.isdir(os.path.join(folder, "generated")): shutil.rmtree(os.path.join(folder, "generated"))
        for n in sorted({c[0] for c in s.covers}): os.makedirs(os.path.join(folder, "generated"), exist_ok=True); shutil.copyfile(os.path.join(NEW, "meshes", n + ".fbx"), os.path.join(folder, "generated", n + ".fbx"))
        view = dict(s.spec.get("view", {}))
        if s.land: s.land.write(os.path.join(folder, "ground.json"), s.items); view["ground_file"] = "ground.json"
        extra = dict(view=view, notes=s.notes, joint_covers=len(s.covers))
        if s.spec.get("walk"): extra["walk"] = s.spec["walk"]
        D = L.write(folder, extra=extra); path = os.path.join(folder, "layout.json")
        with open(path, encoding="utf-8") as f: q = json.load(f)
        q["joints"] = D["joints"] = len(s.rows)          # the joints of the kit are found here, not by Layout.join
        with open(path, "w", encoding="utf-8") as f: json.dump(q, f, indent=1)
        return D


class Land:
    """Ground of the example: a slope as in orra_ground.py, level places with banks, and pressed down below floors and stairs so that it never comes through them."""
    def __init__(s, g): s.g, s.base = g, OG.Ground(g); s.low = []
    def z(s, x, y):
        z = s.base.z(x, y)
        for f in s.g.get("level", []):
            x0, y0, x1, y1 = f["box"]; d = math.hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)); b = f.get("bank", 1.); z = f["z"] + (z - f["z"]) * OG.smooth(d / b) if d < b else z
        return z
    def write(s, path, items):
        x0, y0, x1, y1 = s.g["box"]; st = s.g.get("step", .25); nx, ny = int(round((x1 - x0) / st)) + 1, int(round((y1 - y0) / st)) + 1; Z = [[s.z(x0 + i * st, y0 + j * st) for i in range(nx)] for j in range(ny)]; kinds = [s.g.get("kind", "grass")]; kind = [[0] * (nx - 1) for _ in range(ny - 1)]
        deep = collections.Counter()                      # under a piece the ground goes down out of sight; at an outer edge only just below the surface, or a ditch would open beside the stair
        for p in items:
            r = p.rect; climbs = p.family in ("stair", "ramp") and "climb" in p.e
            if not r or r[0] == r[2] or r[1] == r[3] or not (p.flat or climbs): continue
            if climbs: f, t = next(q for q in p.J if q["kind"] in ("stair_foot", "ramp_foot")), next(q for q in p.J if q["kind"] in ("stair_top", "ramp_top"))
            for j in range(max(int((r[1] - y0) / st), 0), min(int(math.ceil((r[3] - y0) / st)) + 1, ny)):
                for i in range(max(int((r[0] - x0) / st), 0), min(int(math.ceil((r[2] - x0) / st)) + 1, nx)):
                    x, y = x0 + i * st, y0 + j * st; side = min(x - r[0], r[2] - x, y - r[1], r[3] - y)
                    if side < -EPS: continue
                    deep[i, j] += 1; low = side < .1 and deep[i, j] < 2; z = p.pos[2] if p.flat else f["A"][2] + max(0., min(1., dot(sub((x, y, 0), (*f["A"][:2], 0)), t["D"]) / p.e["climb"]["run_m"])) * (t["A"][2] - f["A"][2]); Z[j][i] = min(Z[j][i], z - (.03 if low or p.family == "foundation" else .24 if p.flat else .15))
        for q in s.g.get("paths", []):
            if q["kind"] not in kinds: kinds.append(q["kind"])
            n = kinds.index(q["kind"])
            for j in range(ny - 1):
                for i in range(nx - 1):
                    if OG.to_line((x0 + (i + .5) * st, y0 + (j + .5) * st), q["line"]) < q["width"] / 2 * (1 + .18 * OG.noise(i * .31, j * .31, 5)): kind[j][i] = n
        with open(path, "w", encoding="utf-8") as f: json.dump(dict(nx=nx, ny=ny, x0=x0, y0=y0, step=st, z=[[round(v, 3) for v in r] for r in Z], kind=kind, kinds=kinds), f, separators=(",", ":"))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec"); p.add_argument("--out"); p.add_argument("--check", action="store_true"); p.add_argument("--pictures", action="store_true"); p.add_argument("--only"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", default="16"); a = p.parse_args(argv)
    with open(a.spec, encoding="utf-8") as f: spec = json.load(f)
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.spec)), spec["name"]); B = Building(spec); D = B.write(out); print("%s: %d pieces placed (%d with parts and covers), %d joints, %d joint covers, %s" % (spec["name"], len(B.items), D["placed"], len(B.rows), len(B.covers), "all checks passed" if D["passed"] else "%d problems" % len(B.bad)))
    for c, t in B.bad: print("  ", c + ":", t)
    for t in B.notes: print("   note:", t)
    code = 0 if D["passed"] else 1
    if a.check: code |= subprocess.call([sys.executable, os.path.join(PLACE, "layout_check.py"), out])
    if a.pictures: code |= subprocess.call([sys.executable, os.path.join(PLACE, "layout_view.py"), out, "--size", a.size, "--samples", a.samples] + (["--only", a.only] if a.only else []))
    return code


if __name__ == "__main__": sys.exit(main())
