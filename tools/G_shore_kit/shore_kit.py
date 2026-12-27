#!/usr/bin/env python3
"""Lays water and shore pieces in runs, closes the gaps with fitted meshes and adds land, sea, debris, masks and water data.

    python tools/G_shore_kit/shore_kit.py tools/G_shore_kit/specs/spring_to_river.json --out <folder>

Writes placements.csv, layout.json, plan.svg, ground.json (landscape under the pieces), generated/*.fbx (transitions, banks, sea), water.json, masks/*.png + masks.json, debris.csv. Needs bpy. Never opens an Unreal project."""
import argparse, csv, json, math, os, struct, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools", "placement")]; sys.dont_write_bytecode = True
import bpy, numpy as np
import orra_place as O, orra_ground as G, shore_mesh as M
IN, OUT = ("upstream", "start", "x-"), ("downstream", "end", "x+"); LEVEL = {126: -.15, 626: -.15, 1126: -.15, 1626: -.15, 2126: -.15, 2626: -.15}; STRIP = {126, 133, 148, 149, 155}; FOAM = {149: 148, 1649: 1648, 2149: 2148, 2649: 2648}
MASONRY = {1152: dict(half=1.86, bed=1.5, lap=.18)}                                                        # walls instead of banks: the ground runs up to them
COLOURS = {"water piece": "#5f8f9c", "water sheet": "#9cc7d1", "transition": "#c98a4b", "land": "#8d9a6a", "sea": "#a9c4cc", "foam": "#dfe7e6", "debris": "#7a5a3a", "plant": "#4f7a45"}


def fam(p): return (p.number - 1) % 500 + 1
def pick(p, names): return next((n for n in names if n in p.links), None)
def rot(yaw, v): c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return np.stack([v[..., 0] * c - v[..., 1] * s, v[..., 0] * s + v[..., 1] * c, v[..., 2]], -1)
def world(it, P): return rot(it.yaw, np.asarray(P, float)) + np.array(it.pos)


class Shore:
    def __init__(s, spec, out):
        s.spec, s.out, s.seed = spec, out, int(spec.get("seed", 1)); s.P = O.Pieces(); s.L = O.Layout(s.P, spec["name"], s.seed); s.K = M.Kit(s.P, out); s.runs, s.made, s.joints, s.exits, s.normals = {}, {}, [], {}, {}; os.makedirs(os.path.join(out, "generated"), exist_ok=True)
        for f in os.listdir(os.path.join(out, "generated")): os.remove(os.path.join(out, "generated", f)) if f.startswith("SHR_") and f.endswith(".fbx") else None
    # ---- what a piece shows at its ends ----
    def level(s, p, link):
        q = p.links.get("tail_level") or p.links.get("water_level_out") if link in OUT else None; q = q or p.links.get("water_level"); z = q[0][2] if q else LEVEL.get(p.number); return None if z is None else z - p.links[link][0][2]
    def section(s, p, link):
        into = link in IN; lv = s.level(p, link)
        if p.number in MASONRY:
            a = MASONRY[p.number]; c, d, n = s.K.frame(p, link, into); x = c[:2] + d * (a["lap"] if into else -a["lap"]); u = np.r_[-2.6, -2.2, -a["half"], -a["bed"], np.linspace(-a["bed"] + .1, a["bed"] - .1, 21), a["bed"], a["half"], 2.2, 2.6]; bed = lambda v: s.K.drop(x + n * v, p) - c[2] + .015
            mid = [bed(v) for v in np.linspace(-a["bed"] + .1, a["bed"] - .1, 21)]; z = np.r_[0, 0, -.03, mid[0], mid, mid[-1], -.03, 0, 0]; k = len(u); return M.Section(u, z, np.tile([0., 0, 1], (k, 1)), np.tile([.5, .1, .3, .5], (k, 1)), ["M_BM_GrassSoil"] * 3 + ["M_BM_RiverPebbles"] * (k - 7) + ["M_BM_GrassSoil"] * 3, (), lv), a["lap"]
        return s.K.section(p, link, into, level=lv), 0.
    def sheet(s, p, prefer=None):
        """The water sheet that belongs to a piece."""
        q = [w for w in s.P.values() if w.number == p.number and w.name != p.name and any(t in w.short for t in ("Water", "Sheet", "Spill", "Curtain")) and "StepDown" not in w.short]; return q[0] if q else None
    def water_end(s, p, link):
        w = s.sheet(p); lv = s.level(p, link)
        if w:
            try: l = link if link in w.links else link; q = M.Kit.section(s.K, w if l in w.links else _with(w, p, l), l, link in IN, only=(M.WATER,), level=lv); return q
            except ValueError: pass
        h = 1.45 if p.number in MASONRY else abs(np.ptp(s.section(p, link)[0].u)) * .38; k = 9; return M.Section(np.linspace(-h, h, k), np.full(k, lv), np.tile([0., 0, 1], (k, 1)), np.tile([.3, 0, .1, .5], (k, 1)), [M.WATER] * (k - 1), (), lv)
    # ---- generated pieces ----
    def make(s, name, buf, seam, hulls, group, pos, yaw, links=None, note=""):
        full = "SHR_%s_%s" % (s.spec["name"], name); o, tri, hit, want = M.build(full, buf, seam, os.path.join(s.out, "generated"), hulls); V = np.array([v.co[:] for v in o.data.vertices]); s.made[full] = dict(name=full, triangles=tri, seam_points=want, seam_points_met=hit, hulls=len(hulls), materials=[m.name.split(".")[0] for m in o.data.materials])
        a = dict(name=full, bounds_min_m=V.min(0).tolist(), bounds_max_m=V.max(0).tolist(), triangles=tri, category="Generated shore mesh", role="generated", notes=note, snap=dict(connections=[dict(name=k, pos_m=list(p), dir=list(d)) for k, (p, d) in (links or {}).items()]), files=dict(fbx="generated/%s.fbx" % full), collision=dict(hulls=len(hulls)))
        p = O.Piece("generated", a); p.number = 0; it = s.L.put(p, pos, yaw, group, note); s.normals[it.id] = M.corner(o); return it
    # ---- runs ----
    def run(s, r):
        up = r.get("flow", "down") == "up"; first, last = (OUT, IN) if up else (IN, OUT); prev = gap = None; E = []; strip = None; name = r["id"]; pos, yaw = r.get("at", (0, 0, 0)), r.get("yaw", 0.)
        if "from" in r: m = s.exits[r["from"]]; pos, yaw = m["pos"], m["yaw"]; prev = m
        todo = list(r["pieces"])
        for n, e in enumerate(todo):
            if isinstance(e, dict) and "gap" in e: gap = e["gap"]; continue
            if isinstance(e, dict) and "mouth" in e:
                q = s.P.find(next(x for x in todo[n + 1:] if isinstance(x, str))); feed = s.P.find(e["of"]); A, _ = s.section(feed, pick(feed, OUT)); lp = prev["item"].piece; Lx, Rx = s.section(lp, pick(lp, OUT))[0], s.section(q, pick(q, IN))[0]; w = e.get("width", 4.); g = M.mouth(A, Lx, Rx, w, s.seed + n, e.get("stones", 5.)); y = Lx.u[-1]; c = prev["pos"]; at = np.array(c) + rot(prev["yaw"], np.array([w / 2, 0, 0.]))
                it = s.make("Mouth_%s" % e["mouth"], g["ground"], g["seam"], g["hulls"], "transition", at, prev["yaw"], {"x-": ((-w / 2, 0, 0), (-1, 0, 0)), "x+": ((w / 2, 0, 0), (1, 0, 0)), "stream": ((0, y, 0), (0, 1, 0))}, "stream mouth"); s.exits[e["mouth"]] = dict(pos=tuple(world(it, [0, y, 0.])), yaw=prev["yaw"] - 90, item=it, link="stream", mouth=g, section=A, feed=feed); s.joints.append(dict(kind="fitted", at=it, a=prev["item"].piece.name, b=q.name)); E.append(dict(item=it, gen=g, mouth=True)); prev = dict(item=it, pos=tuple(world(it, [w / 2, 0, 0.])), yaw=prev["yaw"]); continue
            p = s.P.find(e); a, b = pick(p, first), pick(p, last); a = a or b
            if prev is None: c = p.links[a][0]; it = s.L.put(p, pos, yaw, "water piece", name)
            elif gap is not None and "item" in prev and prev["item"].piece.batch != "generated" or gap is not None:
                q = prev["item"].piece if prev["item"].piece.batch != "generated" else prev["feed"]; qa = pick(q, last) or pick(q, first); (Ap, Al), (Bp, Bl) = ((p, a), (q, qa)) if up else ((q, qa), (p, a)); (A, la), (B, lb) = s.section(Ap, Al), s.section(Bp, Bl); strip = fam(Ap) in STRIP or Al in ("x+", "start") and fam(Ap) in STRIP
                w = None if strip else (s.water_end(Ap, Al), s.water_end(Bp, Bl)); shift = gap.get("shift")
                if strip and shift is None: f = lambda S: np.interp(0, (S.z - S.level)[np.argsort(S.z)], S.u[np.argsort(S.z)]); shift = f(A) - f(B)
                lnk = gap.get("name") or "%s_To_%s" % (Ap.short.split("_")[0], Bp.short.split("_")[0]); g = M.loft(A, B, gap.get("length", 6.) + la + lb, gap.get("turn", 0.), shift or 0., 0. if strip else gap.get("fall", .05), s.seed * 100 + n, gap.get("step", .1), gap.get("stones", 3. if strip else 9.), gap.get("cut"), w, gap.get("bar", .05)); end, turn_ = g["end"]
                back = lambda pt, yw, dd: np.array(pt) + rot(yw, np.array([dd, 0., 0.]))
                if up: y0 = prev["yaw"] - turn_; q1 = back(prev["pos"], prev["yaw"], lb); p0 = q1 - rot(y0, np.array(end)); nx = dict(pos=tuple(back(p0, y0, la)), yaw=y0)
                else: y0 = prev["yaw"]; p0 = back(prev["pos"], y0, -la); q1 = p0 + rot(y0, np.array(end)); nx = dict(pos=tuple(back(q1, y0 + turn_, -lb)), yaw=y0 + turn_)
                k = sum(x["kind"] == "fitted" for x in s.joints) + 1; t = math.radians(turn_); it2 = s.make("T%02d_%s" % (k, lnk), g["ground"], g["seam"], g["hulls"], "transition", p0, y0, {"upstream": ((0, 0, 0), (-1, 0, 0)), "downstream": (tuple(end), (math.cos(t), math.sin(t), 0))}, "%.1f m, falls %.2f m" % (g["length"], g["fall"])); s.joints.append(dict(kind="fitted", at=it2, a=Ap.name, b=Bp.name)); E.append(dict(item=it2, gen=g))
                if g["water"]:
                    wt = s.make("T%02d_%s_Water" % (k, lnk), g["water"], [], [], "water sheet", p0, y0, None, "belongs to T%02d" % k); s.joints[-1]["water"] = wt; s.joints[-1]["exact"] = g["water"].exact; s.L.allow(it2, wt)
                prev, gap = nx, None; it = s.at(p, a, prev, up, name)
            else:
                it = s.at(p, a, prev, up, name)
                if "item" in prev and prev["item"].piece.batch != "generated": s.direct(prev, it, a, up)
            c = p.links[b or a]; y1 = it.yaw + (math.degrees(math.atan2(c[1][1], c[1][0])) + (180 if (b or a) in IN else 0) if b else 0); prev = dict(item=it, link=b, pos=tuple(world(it, np.array(c[0]))), yaw=y1); w = s.sheet(p); E.append(dict(item=it, a=a, b=b))
            if fam(p) in STRIP: strip = True
            elif w: q = s.L.put(w, it.pos, it.yaw, "water sheet", "belongs to %d" % it.id); s.L.allow(it, q); E[-1]["water"] = q
            if p.number in FOAM and r.get("foam", True): f = s.P.find("%04d" % FOAM[p.number]); q = s.L.put(f, it.pos, it.yaw, "foam", "belongs to %d" % it.id); s.L.allow(it, q)
        for x, y in zip(E, E[1:]): s.L.allow(x["item"], y["item"]); [s.L.allow(x["water"], y["item"]) for _ in [0] if "water" in x]; [s.L.allow(x["item"], y["water"]) for _ in [0] if "water" in y]; [s.L.allow(x["water"], y["water"]) for _ in [0] if "water" in x and "water" in y]
        s.runs[name] = dict(items=E[::-1] if up else E, strip=bool(strip), up=up, spec=r); s.levels(E)
    def at(s, p, link, prev, up, name):
        c, d = p.links[link]; a = math.degrees(math.atan2(d[1], d[0])); yaw = prev["yaw"] + (0 if up else 180) - a; q = rot(yaw, np.array(c)); return s.L.put(p, np.array(prev["pos"]) - q, yaw, "water piece", name)
    def direct(s, prev, it, a, up):
        q = prev["item"].piece; b = prev["link"]; S, T = s.section(q, b)[0], s.section(it.piece, a)[0]; head = [pick(x, IN) is None or pick(x, OUT) is None for x in (q, it.piece)]; S, T = (_part(S, T), T) if head[0] and np.ptp(S.u) > np.ptp(T.u) else (S, _part(T, S)) if head[1] and np.ptp(T.u) > np.ptp(S.u) else (S, T); d = max(_apart(S, T), _apart(T, S)); A, B = s.level(q, b), s.level(it.piece, a); s.joints.append(dict(kind="direct", at=it, a=q.name, b=it.piece.name, off_mm=round(float(d) * 1000, 2), level_step_m=round(abs(A - B), 3) if None not in (A, B) else 0.))
    def levels(s, E):
        """Swaps in the sloping sheet of the high-water and low-water pieces where the ordinary level joins them."""
        for x, y in zip(E, E[1:]):
            if any(k not in i for k in ("a", "water") for i in (x, y)): continue
            lx, ly = s.level(x["item"].piece, x["b"]), s.level(y["item"].piece, y["a"])
            if abs(lx - ly) < .005: continue
            for i, end, want in ((x, "water_level_out", ly), (y, "water_level", lx)):
                w = next((q for q in s.P.values() if q.number == i["item"].piece.number and "StepDown" in q.short), None)
                if w and abs(w.links[end][0][2] - want) < .005: i["water"].piece = w; [j.update(level_step_m=0.) for j in s.joints if j["at"] is y["item"] or j["at"] is x["item"]]; break
    # ---- land and sea ----
    def edge(s, e, k, strip):
        """Right (0) or left (1) long edge of an element: world points, normals, colours, materials."""
        it = e["item"]
        if e.get("mouth"): g = e["gen"]; q = [g["sea"]] if k == 0 else list(g["land"])
        elif "gen" in e: q = [e["gen"][("right", "left")[k]]]
        else:
            p = it.piece; w = None if p.number in MASONRY or not (e["a"] and e["b"]) or e["a"] == e["b"] else s.K.sides(p, e["a"], e["b"])
            if w: q = [w[k]]
            elif not e["b"] or e["a"] == e["b"]:                                                         # a spring or a head: the whole border, once
                if k: return []
                l = e["a"]; c, d, n = s.K.frame(p, l, l in IN); P, N, C, Mt = s.K.loops(p)[0]; u = (P[:, :2] - c[:2]) @ n; w = s.next_width(e); on = (np.abs((P[:, :2] - c[:2]) @ d) < M.TOL) & (u > w[0] + .002) & (u < w[1] - .002); m = len(P); i = next(i for i in range(m) if on[i] and not on[(i + 1) % m]); idx = [(i + 1) % m]
                while not on[(idx[-1] + 1) % m]: idx.append((idx[-1] + 1) % m)
                q = [(P[idx], N[idx], C[idx], [Mt[i] for i in idx[:-1]])]
            else:                                                                                          # rock or masonry: the land reaches a little way into it
                (ca, da, na), (cb, db, nb) = s.K.frame(p, e["a"], True), s.K.frame(p, e["b"], False); h = MASONRY[p.number]["half"] - .06 if p.number in MASONRY else None; A, B = s.section(p, e["a"])[0], s.section(p, e["b"])[0]; j = -1 if k else 0; h = h or min(abs(A.u[j]), abs(B.u[j])) + .02; h = h if k else -h; L = float(np.hypot(*(cb - ca)[:2])); lap = MASONRY[p.number]["lap"] if p.number in MASONRY else .0; T = np.r_[lap / L, np.linspace(.04, .96, 22), 1 - lap / L]; run = 1.1; za, zb = ca[2] + np.interp(h, A.u, A.z) - .004, cb[2] + np.interp(h, B.u, B.z) - .004; pts = []          # both ends come down to the bank of the next piece
                for t in T:
                    x = ca[:2] + (cb - ca)[:2] * t + na * h; z = s.K.drop(x, p); z = (z if z is not None else 0.) - (.07 if p.number in MASONRY else .04); a_, b_ = (float(M.smooth(1 - (v - lap) / run)) for v in (t * L, L - t * L)); pts.append((*x, z + (za - z) * a_ + (zb - z) * b_))
                pts = np.array(pts); q = [(pts, np.tile([0., 0, 1], (24, 1)), np.tile([.2, .2, .3, .5], (24, 1)), ["M_BM_GrassSoil"] * 23)]
        out = []
        for P, N, C, Mt in q:
            N = rot(it.yaw, N) if N is not None else np.array([s.normals[it.id].get(tuple(np.round(p, 3)), (0, 0, 1)) for p in np.asarray(P, np.float32)]) ; N = N if "gen" not in e or e.get("mouth") is None and False else N; N = rot(it.yaw, N) if "gen" in e else N; out.append(dict(P=world(it, P), N=N, C=np.asarray(C), M=list(Mt), sea=strip and k == 0))
        return out
    def next_width(s, e):
        """How wide the neighbour of a head piece is."""
        for r in s.runs.values():
            for x, y in list(zip(r["items"], r["items"][1:])):
                for p, q, l in ((x, y, 0), (y, x, 1)):
                    if p is e: S = s.section(q["item"].piece, q["b" if l else "a"])[0] if "a" in q else None; return (S.u[0], S.u[-1]) if S else (-50, 50)
        return -50, 50
    def outline(s):
        S = []
        for r in s.runs.values():
            for e in r["items"]:
                S += s.edge(e, 0, r["strip"]); S += [dict(q, P=q["P"][::-1], N=q["N"][::-1], C=q["C"][::-1], M=q["M"][::-1]) for q in s.edge(e, 1, r["strip"])[::-1]]
        loops = []
        while S:
            c = S.pop(0); P, N, C, Mt, sea = c["P"], c["N"], c["C"], c["M"], [c["sea"]] * len(c["P"]); first = P[0]
            while True:
                k = min(range(len(S)), key=lambda i: np.hypot(*(S[i]["P"][0] - P[-1])[:2]), default=None); home = np.hypot(*(first - P[-1])[:2])
                if k is None or home <= np.hypot(*(S[k]["P"][0] - P[-1])[:2]): break
                q = S.pop(k); same = np.linalg.norm(q["P"][0] - P[-1]) < .012; a = 1 if same else 0
                if same: Mt = Mt + q["M"]
                else: Mt = Mt + [Mt[-1] if Mt else "M_BM_GrassSoil"] + q["M"]
                P, N, C, sea = np.concatenate([P, q["P"][a:]]), np.concatenate([N, q["N"][a:]]), np.concatenate([C, q["C"][a:]]), sea + [q["sea"]] * (len(q["P"]) - a)
            if np.linalg.norm(P[0] - P[-1]) < .012: P, N, C, sea = P[:-1], N[:-1], C[:-1], sea[:-1]
            else: Mt = Mt + [Mt[-1]]
            loops.append(dict(P=P, N=N, C=C, M=Mt, sea=np.array(sea)))
        return loops
    def land(s):
        q = s.spec["land"]; x0, y0, x1, y1 = q["box"]; s.box = q["box"]; s.loops = s.outline(); R = np.concatenate([l["P"] for l in s.loops]); sea = np.concatenate([l["sea"] for l in s.loops]); C = np.concatenate([l["C"] for l in s.loops]); Mt = sum((l["M"] for l in s.loops), []); N = np.concatenate([l["N"] for l in s.loops]); s.back = np.array([np.array(a) + (np.array(b) - np.array(a)) * i / k for l in q.get("banks", []) for a, b in zip(l, l[1:]) for k in [max(1, int(math.dist(a, b) / .5))] for i in range(k + 1)], float).reshape(-1, 3); g = G.Ground(q.get("relief")); s.relief = g; rise = q.get("rise", .05); depth = q.get("sea_depth", 2.2); keep = [0]
        for i in range(1, len(R)): keep.append(i) if np.linalg.norm(R[i, :2] - R[keep[-1], :2]) > .3 else None
        A = np.concatenate([R[keep], s.back]); tag = np.r_[sea[keep], np.zeros(len(s.back), bool)]; w0 = np.r_[np.ones(len(keep)), np.full(len(s.back), 3.)]; dry = ~tag; mean = float(A[tag, 2].mean()) if tag.any() else 0.
        def height(x, y, d=None):
            e = np.hypot(A[:, 0] - x, A[:, 1] - y); w = w0 / (e + .02) ** 5; d = float(e.min()) if d is None else d; f = float(M.smooth(.5 + (e[dry].min() - e[tag].min()) / 2.4)) if tag.any() else 0.; w = w * (np.where(tag, f, 1 - f) + 1e-6); w /= w.sum(); z = float(w @ A[:, 2]); z += f * float(M.smooth(d / 7.)) * (mean - z); return z + (1 - f) * float(M.smooth(d / 3.)) * (rise * d + g.z(x, y)) - f * min(depth, .085 * d) * float(M.smooth(d / 1.2)), f
        s.height = height; rim = lambda x, y: min(x - x0, x1 - x, y - y0, y1 - y); s.sink = .30
        V, F, idx, D = M.fill([l["P"] for l in s.loops], [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], lambda x, y, d: height(x, y, d)[0] - s.sink * (1 - float(M.smooth(rim(x, y) / 1.2))), lambda d: min(1.3, .13 + .17 * d), s.seed + 40); m = V[F].mean(1); near = np.array([int(np.argmin((R[:, 0] - x) ** 2 + (R[:, 1] - y) ** 2)) for x, y in V[:, :2]]); nf = near[F].min(1); df = D[F].mean(1); fs = np.array([height(x, y)[1] for x, y in m[:, :2]]); j = M.noise(m[:, 0], m[:, 1], .7, s.seed + 9)
        sand = np.array(["M_BM_WetSand" if x > .5 else "M_BM_GrassSoil" for x in fs], object); rim_m = np.array([Mt[i] for i in nf], object); bare = np.array(["Sand" in x or "Shingle" in x for x in rim_m]); grow = np.where(bare, 1.3, .30); mats = np.where(df + .55 * grow * j < grow, rim_m, sand); cc = np.tile([.0, .12, .30, .5], (len(V), 1)); cc[:, 3] = .5 + .25 * M.noise(V[:, 0], V[:, 1], 1.6, s.seed + 4); k = (1 - M.smooth(D / .8))[:, None]; cc = cc * (1 - k) + C[near] * k; cc[idx >= 0] = C[idx[idx >= 0]]; b = M.K.Buf()
        for a in sorted(set(mats)):
            f = F[mats == a]; w, i = np.unique(f, return_inverse=True); f = i.reshape(-1, 3); b.add(V[w], f, (V[w][:, :2] / M.K.TILE_M[a])[f], np.clip(cc[w], 0, 1), a)
        s.landmesh = (V, F); it = s.make("Land", b, [(tuple(p), tuple(n)) for p, n in zip(R, N)], [], "land", (0, 0, 0), 0., None, "use complex collision as simple"); s.L.allow(it, *[x for x in s.L.items if x is not it]); s.rim_met = int((idx >= 0).sum()); s.rim_all = len(R); s.landitem = it; s.R, s.Rsea = R, sea
    def sea(s):
        """One water surface for all beaches: from under the sand out to the edge of the land, and up the stream mouths to the end of the stream's own sheet."""
        r = [x for x in s.runs.values() if x["strip"]]
        if not r: return
        lv = s.spec["land"]["sea_level"]; s.sea_level = lv; V, F = s.landmesh; x0, y0, x1, y1 = s.box; ex = [m for m in s.exits.values()]
        def level(x, y):
            z = lv
            for m in ex: q = rot(-m["item"].yaw, np.array([x, y, 0.]) - np.array(m["item"].pos)); h = m["mouth"]["width"] / 2; z = max(z, m["item"].pos[2] + m["mouth"]["lev"](q[0], q[1])) if abs(q[0]) < h and q[1] <= m["mouth"]["seam"][0][0][1] + 1e-6 else z
            return z
        st = [e for q in r for e in q["items"]]; poly = s.spec["land"]["sea"]; rings = []; seam = []; cut = []
        for m in ex:
            w = s.water_end(m["feed"], pick(m["feed"], OUT)); yw = m["yaw"]; P = np.array(m["pos"]) + rot(yw, np.stack([0 * w.u, w.u, w.z], 1)); cut.append(P)
        q = [tuple(p) for p in poly]
        for P in cut:                                                                                     # the outline of the sea climbs up to the end of the stream's sheet
            i = min(range(len(q)), key=lambda i: G.seg(P[len(P) // 2][:2], q[i - 1], q[i])); a, b = np.array(q[i - 1][:2]), np.array(q[i][:2]); PP = P if np.linalg.norm(P[0][:2] - a) < np.linalg.norm(P[-1][:2] - a) else P[::-1]; q = q[:i] + [tuple(p) for p in PP] + q[i:]
        ring = np.array([p if len(p) == 3 else (*p, level(*p)) for p in q]); dens = []
        for i in range(len(ring)):
            a, b = ring[i - 1], ring[i]; k = max(1, int(np.linalg.norm(b[:2] - a[:2]) / .8)) if len(q[i]) == 2 or len(q[i - 1]) == 2 else 1; dens += [a + (b - a) * j / k for j in range(k)]
        ring = np.array(dens); ring[:, 2] = [p[2] if any(np.abs(p - c).sum(1).min() < 1e-6 for c in cut) else level(p[0], p[1]) for p in ring]; lo, hi = ring.min(0), ring.max(0); O2 = [tuple(p[:2]) for p in ring]; big = [(lo[0] - 1, lo[1] - 1), (hi[0] + 1, lo[1] - 1), (hi[0] + 1, hi[1] + 1), (lo[0] - 1, hi[1] + 1)]
        W, T, idx, D = M.fill([ring], big, lambda x, y, d: level(x, y), lambda d: .35 if d < 4 else min(2., .35 + .1 * (d - 4)), s.seed + 60, holes=False); c = W[T].mean(1); T = T[[G.inside(p[:2], O2) for p in c]]; u, inv = np.unique(T, return_inverse=True); W, T, idx = W[u], inv.reshape(-1, 3), idx[u]; free = idx < 0; W[free, 2] += .008 * M.noise(W[free, 0], W[free, 1], .8, s.seed + 61) + .010 * M.noise(W[free, 0], W[free, 1], 2.6, s.seed + 62)
        zg = np.array([s.ground(x, y, -9.) for x, y in W[:, :2]]); dp = W[:, 2] - zg; col = np.stack([np.clip(dp / 1.5, 0, 1), np.clip(.8 * M.smooth(1 - np.abs(dp - .03) / .05) * (M.noise(W[:, 0], W[:, 1], .5, s.seed + 63) > -.1), 0, 1), np.full(len(W), .1), np.full(len(W), .5)], 1); b = M.K.Buf(); b.add(W, T, W[:, :2][T], col, M.WATER); s.seaitem = s.make("Sea", b, [], [], "sea", (0, 0, 0), 0., None, "one surface for all beach strips, level %.2f" % lv); s.L.allow(s.seaitem, *[x for x in s.L.items if x is not s.seaitem]); s.sea_joint = [float(np.min(np.linalg.norm(W - p, axis=1))) for P in cut for p in P]
    # ---- heights over the whole site ----
    def tops(s, x, y, water=False):
        z = None
        for it in s.solid if not water else s.wet:
            l, h = it.piece.lo, it.piece.hi; q = rot(-it.yaw, np.array([x, y, 0.]) - np.array([*it.pos[:2], 0.]))
            if l[0] - .01 <= q[0] <= h[0] + .01 and l[1] - .01 <= q[1] <= h[1] + .01: t = s.K.drop(q[:2], it.piece) if not water else s.K.sheet(q[:2], it.piece); z = t + it.pos[2] if t is not None and (z is None or t + it.pos[2] > z) else z
        return z
    def ground(s, x, y, none=None):
        s.solid = getattr(s, "solid", None) or [i for i in s.L.items if i.group in ("water piece", "transition", "land") and "Water" not in i.piece.short.split("_")[-1]]; z = s.tops(x, y); return none if z is None else z
    def raster(s):
        st = s.spec.get("mask_step", .25); x0, y0, x1, y1 = s.box; nx, ny = int(round((x1 - x0) / st)), int(round((y1 - y0) / st)); s.solid = [i for i in s.L.items if i.group in ("water piece", "transition", "land")]; s.wet = [i for i in s.L.items if i.group in ("water sheet", "sea")]; Z = np.full((ny, nx), np.nan); W = np.full((ny, nx), np.nan)
        for j in range(ny):
            for i in range(nx):
                x, y = x0 + (i + .5) * st, y0 + (j + .5) * st; a, b = s.tops(x, y), s.tops(x, y, True); Z[j, i] = np.nan if a is None else a; W[j, i] = np.nan if b is None else b
        s.st, s.Z, s.W = st, Z, W; dep = np.where(np.isnan(W) | np.isnan(Z), 0, np.maximum(W - Z, 0)); s.D = dep; k = M.kdtree.KDTree(max(1, int((dep > .015).sum()))); I = np.argwhere(dep > .015); [k.insert((i, j, 0), n) for n, (j, i) in enumerate(I)]; k.balance(); e = M.kdtree.KDTree(max(1, int((dep <= .015).sum()))); J = np.argwhere(dep <= .015); [e.insert((i, j, 0), n) for n, (j, i) in enumerate(J)]; e.balance(); s.dist = np.zeros_like(Z); s.lvl = np.zeros_like(Z)
        for j in range(ny):
            for i in range(nx):
                if dep[j, i] > .015: s.dist[j, i] = -e.find((i, j, 0))[2] * st; s.lvl[j, i] = W[j, i]
                else: q = k.find((i, j, 0)); s.dist[j, i] = q[2] * st; s.lvl[j, i] = W[tuple(I[q[1]])]
        up = np.nan_to_num(Z - s.lvl, nan=9.); s.moist = np.where(dep > .015, 1., M.smooth(1 - np.maximum(up, 0) / .35) * M.smooth(1 - s.dist / 2.2))
    def masks(s):
        d = os.path.join(s.out, "masks"); os.makedirs(d, exist_ok=True); lo = float(np.floor(np.nanmin(s.Z))); hi = lo + 65.535 * max(1, math.ceil((np.nanmax(s.Z) - lo) / 65.535)); z = np.nan_to_num(s.Z, nan=lo); f = lambda a: a[::-1]            # first row of the picture = largest y = smallest Unreal Y
        png(os.path.join(d, "height.png"), f(np.round((z - lo) / (hi - lo) * 65535))); png(os.path.join(d, "water_depth.png"), f(np.round(np.clip(s.D * 1000, 0, 65535)))); c8 = lambda a: np.round(np.clip(a, 0, 1) * 255); M.K.write_png(os.path.join(d, "shore_masks.png"), f(np.stack([c8(s.moist), c8(s.D > .015), c8(s.dist / 8)], -1)))
        save(os.path.join(d, "masks.json"), dict(size=[s.Z.shape[1], s.Z.shape[0]], metres_per_pixel=s.st, first_pixel="smallest x, largest y (Unreal: smallest X, smallest Y)", x_m=[s.box[0], s.box[2]], y_m=[s.box[1], s.box[3]], ue_x_cm=[s.box[0] * 100, s.box[2] * 100], ue_y_cm=[-s.box[3] * 100, -s.box[1] * 100], files={"height.png": "16 bit; metres = %.3f + value * %.6f" % (lo, (hi - lo) / 65535), "water_depth.png": "16 bit, millimetres", "shore_masks.png": "R wet ground, G water, B distance to the water, 0 to 8 m; import as Masks (no sRGB)"}), indent=1)
    # ---- what the water leaves behind ----
    def debris(s):
        T = rules(); rng = np.random.default_rng(s.seed + 70); s.loose = []; clear = s.spec.get("keep_clear", []); ny, nx = s.Z.shape; gy, gx = np.gradient(s.dist); sheer = np.hypot(*np.gradient(np.nan_to_num(s.Z, nan=0.), s.st)); foot = [(i, [p[:2] for p in i.foot()]) for i in s.L.items if i.group == "water piece"]
        strip = np.zeros_like(s.dist, bool); seafrac = np.zeros_like(s.dist); near = lambda x, y: s.height(x, y)[1]
        for rule in s.spec.get("debris", []):
            q = dict(T[rule] if isinstance(rule, str) else {**T[rule["rule"]], **rule}); a, b = q["zone"]; dl, dh = q.get("depth", [-9, 9]); ok = (s.dist >= a) & (s.dist <= b) & ~np.isnan(s.Z) & (sheer < q.get("steep", .7)); ok &= (s.D >= dl) & (s.D <= dh) if "depth" in q else True; J = np.argwhere(ok); J = J[(J[:, 0] > 5) & (J[:, 0] < ny - 6) & (J[:, 1] > 5) & (J[:, 1] < nx - 6)]
            if not len(J): continue
            side = q.get("side"); n = int(round(q["per_100_m2"] * len(J) * s.st ** 2 / 100 * s.spec.get("debris_density", 1.))); tries = 0; got = 0
            while got < n and tries < n * 60:
                tries += 1; j, i = J[rng.integers(len(J))]; x, y = s.box[0] + (i + rng.random()) * s.st, s.box[1] + (j + rng.random()) * s.st
                if side and (near(x, y) < .5 if side == "sea" else near(x, y) > .15) or any(G.to_line((x, y), c["line"]) < c["width"] / 2 + .4 for c in clear): continue
                if q.get("clump") and float(M.noise(np.array([x]), np.array([y]), q["clump"], s.seed + 71 + len(rule if isinstance(rule, str) else rule["rule"]))[0]) < rng.uniform(-.1, .25): continue
                p = s.P.find(q["assets"][int(rng.integers(len(q["assets"])))]); r = q.get("r") or max(p.size[:2]) * .42
                if any(math.hypot(x - a_[0], y - a_[1]) < .8 * (r + a_[2]) for a_ in s.loose): continue
                z = s.ground(x, y)
                if z is None: continue
                k = max(.15, min(r, .8)); e = [s.Z[int(np.clip((y + k * t - s.box[1]) / s.st, 0, ny - 1)), int(np.clip((x + k * c - s.box[0]) / s.st, 0, nx - 1))] for c, t in ((1, 0), (-1, 0), (0, 1), (0, -1))]
                if np.isnan(e).any() or max(e) - min(e) > q.get("uneven", .5) * 2 * k + .05: continue
                shore = math.degrees(math.atan2(gx[j, i], -gy[j, i])) ; yaw = {"shore": shore + rng.normal(0, 14), "wind": G.SUN_YAW + rng.normal(0, 20)}.get(q.get("turn"), rng.uniform(0, 360)); nn = np.array([(e[1] - e[0]) / (2 * k), (e[3] - e[2]) / (2 * k), 1.]); nn /= np.linalg.norm(nn); pt, rl = G.lie(tuple(nn), yaw) if q.get("lie", True) else (0., 0.); sc = float(rng.uniform(*q.get("scale", (.9, 1.12)))); it = s.L.put(p, (x, y, min(z, float(np.mean(e)) + .02) - q.get("sink", .02) - max(0., p.lo[2])), yaw, q["group"], q["note"], pt, rl, round(sc, 3)); s.loose.append((x, y, r, it)); got += 1
        B = {o.id: G.box([p[:2] for p in o.foot()]) for o in s.L.items}; meet = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
        for *_, it in s.loose: s.L.allow(it, *[o for o in s.L.items if o is not it and meet(B[it.id], B[o.id])])
    # ---- results ----
    def water_data(s):
        B = []; vol = []
        for n, r in s.runs.items():
            if r["strip"]: continue
            pts = []
            for e in r["items"]:
                it = e["item"]
                if "gen" in e: g = e["gen"]; k = max(2, int(g["length"] / 2)); a, b = it.piece.links["upstream"][0], it.piece.links["downstream"][0]; Q = [(world(it, np.array(a) + (np.array(b) - a) * t), g["level"][0] + (g["level"][1] - g["level"][0]) * float(M.smooth(t)) + it.pos[2]) for t in np.linspace(0, 1, k + 1)]
                elif e["a"] and e["b"] and e["a"] != e["b"]: p = it.piece; a, b = np.array(p.links[e["a"] if e["a"] in IN else e["b"]][0]), np.array(p.links[e["b"] if e["b"] in OUT else e["a"]][0]); i_, o_ = (e["a"], e["b"]) if e["a"] in IN else (e["b"], e["a"]); k = max(2, int(np.linalg.norm(b - a) / 2)); la, lb = a[2] + s.level(p, i_), b[2] + s.level(p, o_); Q = [(world(it, _bend(p, i_, o_, t)), la + (lb - la) * t + it.pos[2]) for t in np.linspace(0, 1, k + 1)]
                else: continue
                for P, lv in Q:
                    if pts and np.hypot(*(P - pts[-1][0])[:2]) < .3: continue
                    pts.append((P, float(lv)))
            row = []
            for i, (P, lv) in enumerate(pts):
                a, b = pts[max(i - 1, 0)][0], pts[min(i + 1, len(pts) - 1)][0]; d = (b - a)[:2] / max(np.hypot(*(b - a)[:2]), 1e-6); m = np.array([-d[1], d[0]]); w = []; dm = 0.
                for u in np.arange(-6, 6.01, .1):
                    x, y = P[:2] + m * u; j, k = int((y - s.box[1]) / s.st), int((x - s.box[0]) / s.st)
                    if 0 <= j < s.D.shape[0] and 0 <= k < s.D.shape[1] and s.D[j, k] > .015: w.append(u); dm = max(dm, s.D[j, k])
                l = [u for u in w if u <= 0]; run = _middle(w); fall = (pts[max(i - 1, 0)][1] - pts[min(i + 1, len(pts) - 1)][1]) / max(np.hypot(*(b - a)[:2]), .1)
                if run: row.append(dict(x_m=round(float(P[0]), 3), y_m=round(float(P[1]), 3), level_m=round(lv, 3), width_m=round(run, 2), depth_m=round(float(dm), 2), slope=round(max(0., float(fall)), 4), suggested_speed_m_s=round(min(2.2, .25 + 3.2 * math.sqrt(max(0., float(fall)))), 2), ue_x_cm=round(float(P[0]) * 100, 1), ue_y_cm=round(-float(P[1]) * 100, 1), ue_z_cm=round(lv * 100, 1)))
            B.append(dict(name=n, kind="stream", points=row))
        if hasattr(s, "sea_level"): B.append(dict(name="sea", kind="still or tidal", level_m=s.sea_level, deepest_m=round(float(s.D.max()), 2), outline_m=[[round(float(v), 2) for v in p[:2]] for p in s.spec["land"]["sea"]]))
        for it in s.wet:
            l, h = it.piece.lo, it.piece.hi; mid = world(it, np.array([(l[0] + h[0]) / 2, (l[1] + h[1]) / 2, 0.])); c, q = s._depth(it); vol.append(dict(sheet=it.piece.name, id=it.id, centre_m=[round(float(v), 2) for v in mid[:2]], size_m=[round(h[0] - l[0], 2), round(h[1] - l[1], 2)], yaw_deg=round(it.yaw, 2), surface_m=[round(l[2] + it.pos[2], 3), round(h[2] + it.pos[2], 3)], deepest_m=c, use="wading" if c <= .9 else "swimming depth: block or handle"))
        save(os.path.join(s.out, "water.json"), dict(about="Levels, widths and depths measured in the finished meshes. Speeds are a suggestion from the slope, not a simulation. Units: metres, Z up; ue_* in centimetres.", water=B, volumes=vol, collision=dict(pieces="UCX_ hulls in the FBX files", generated=[dict(mesh=k, hulls=v["hulls"], collision="simple hulls" if v["hulls"] else ("none (water surface)" if v["materials"] == [M.WATER] else "use complex collision as simple")) for k, v in s.made.items()])), indent=1); s.bodies = B
    def _depth(s, it):
        c = [p[:2] for p in it.foot()]; x0, y0, x1, y1 = G.box(c); m = 0.
        for j in range(max(0, int((y0 - s.box[1]) / s.st)), min(s.D.shape[0], int((y1 - s.box[1]) / s.st) + 1)):
            for i in range(max(0, int((x0 - s.box[0]) / s.st)), min(s.D.shape[1], int((x1 - s.box[0]) / s.st) + 1)):
                if s.D[j, i] > m and G.inside((s.box[0] + (i + .5) * s.st, s.box[1] + (j + .5) * s.st), c): m = s.D[j, i]
        return round(float(m), 2), None
    def landscape(s):
        """Height grid for the engine's landscape: just below the land mesh at its rim, well below everything that lies on it."""
        x0, y0, x1, y1 = s.box; m = s.spec["land"].get("around", 40); st = 1.; X, Y = np.arange(x0 - m, x1 + m + st / 2, st), np.arange(y0 - m, y1 + m + st / 2, st); R, K = [], []; low = {}
        for i in s.L.items:
            if i.group in ("water piece", "transition"): f = [p[:2] for p in i.foot()]; low[i.id] = (f, G.box(f), i.pos[2] + i.piece.lo[2])
        for y in Y:
            r = []
            for x in X:
                e = min(x - x0, x1 - x, y - y0, y1 - y); z, f = s.height(x, y); z -= .06; z -= 1.3 * float(M.smooth((e - 2.) / 1.5))
                for P, b, q in low.values():
                    if b[0] - 2 < x < b[2] + 2 and b[1] - 2 < y < b[3] + 2 and (G.inside((x, y), P) or e > 2. and G.to_edge((x, y), P) < 1.6): z = min(z, q - .4)
                r.append(round(z, 3))
            R.append(r)
        kind = [[1 if s.height(x + .5, y + .5)[1] > .5 else 0 for x in X[:-1]] for y in Y[:-1]]; save(os.path.join(s.out, "ground.json"), dict(x0=float(X[0]), y0=float(Y[0]), step=st, nx=len(X), ny=len(Y), kinds=["M_BM_GrassSoil", "M_BM_WetSand"], kind=kind, z=R), separators=(",", ":")); s.far = min(min(r) for r in R)
    def checks(s):
        J, c = s.joints, s.L.check; d = [j for j in J if j["kind"] == "direct"]; bad = [j for j in d if j["off_mm"] > 12]; c("pieces that touch have the same end section", not bad, "%d joints, largest difference %.2f mm%s" % (len(d), max([j["off_mm"] for j in d] or [0]), "; do not fit: " + "; ".join("%s / %s %.0f mm" % (j["a"][5:], j["b"][5:], j["off_mm"]) for j in bad) if bad else "")); bad = [j for j in d if j["level_step_m"] > .005]; c("water is level at every joint", not bad, "; ".join("%s / %s: %.2f m" % (j["a"][5:], j["b"][5:], j["level_step_m"]) for j in bad) or "no step")
        t = [s.made[k] for k in s.made if "_T0" in k or "_T1" in k or "Mouth" in k]; t = [q for q in t if not q["name"].endswith("Water")]; n, m = sum(q["seam_points"] for q in t), sum(q["seam_points_met"] for q in t); c("transitions use the edge points of their neighbours", n == m, "%d of %d points shared in %d transitions" % (m, n, len(t))); q = s.made[s.landitem.piece.name]; c("land uses the edge points of the pieces", s.rim_met >= .995 * s.rim_in(), "%d of %d edge points inside the box" % (min(s.rim_met, s.rim_in()), s.rim_in()))
        x0, y0, x1, y1 = s.box; e = [(n, world(x["item"], np.array(x["item"].piece.links[l][0]))) for n, q in s.runs.items() for x, l in [(q["items"][0], q["items"][0].get("b" if q["up"] else "a"))] * ("from" not in q["spec"] or q["up"]) + [(q["items"][-1], q["items"][-1].get("a" if q["up"] else "b"))] * (not q["up"]) if l and x.get("a") and x.get("b") and x["a"] != x["b"]]; e = [(n, p) for n, p in e if x0 < p[0] < x1 and y0 < p[1] < y1]; c("every run leaves the site or ends in a head piece", not e, "; ".join("%s ends at %.1f, %.1f: add pieces or make the box smaller" % (n, *p[:2]) for n, p in e) or "%d runs" % len(s.runs))
        o = s.openings(); c("no opening along the edge of the land", o[0] <= .11, "largest distance to the pieces beside it %.0f mm near %.1f, %.1f" % (o[0] * 1000, *o[1][:2]))
        w = s.seams(); c("no gap in the ground: every open edge lies on a partner", w[0] <= .004, "largest distance %.1f mm over %d points" % (w[0] * 1000, w[1]))
        if hasattr(s, "sea_level"): own = [(i["item"].piece.name, i["item"].pos[2] + v) for r in s.runs.values() if r["strip"] for i in r["items"] if i["item"].piece.batch != "generated" for v in [next((s.level(i["item"].piece, l) for l in i["item"].piece.links if l in IN + OUT and s.level(i["item"].piece, l) is not None), None)] if v is not None]; far = max(own, key=lambda q: abs(q[1] - s.sea_level)); c("the sea stands where the shore pieces expect it", abs(far[1] - s.sea_level) < .005, "sea level %.3f m; %s expects %.3f m" % (s.sea_level, far[0], far[1]))
        if hasattr(s, "sea_joint"): c("sea meets the stream sheets", max(s.sea_joint or [0]) < .002, "largest distance %.1f mm" % (1000 * max(s.sea_joint or [0])))
        own = np.zeros_like(s.Z, bool)
        for i in s.solid:
            if i is s.landitem: continue
            f = [p[:2] for p in i.foot()]; b = G.box(f)
            for j in range(max(0, int((b[1] - s.box[1]) / s.st) - 1), min(own.shape[0], int((b[3] - s.box[1]) / s.st) + 2)):
                for k in range(max(0, int((b[0] - s.box[0]) / s.st) - 1), min(own.shape[1], int((b[2] - s.box[0]) / s.st) + 2)): own[j, k] |= G.inside((s.box[0] + (k + .5) * s.st, s.box[1] + (j + .5) * s.st), f)
        ny, nx = s.Z.shape; j, i = np.mgrid[0:ny, 0:nx]; low = s.lvl.copy()                                                                                       # beside a fall the lower water counts
        for a in range(-4, 5):
            for b in range(-4, 5): low = np.minimum(low, np.roll(np.roll(s.lvl, a, 0), b, 1))
        inner = (np.minimum(np.minimum(i, nx - 1 - i), np.minimum(j, ny - 1 - j)) * s.st > 1.3); dry = ~own & inner & (s.D <= 0) & (s.dist > 0) & (s.dist < 3) & (s.Z < low - .01); c("land beside the water stands above it", dry.sum() * s.st ** 2 < .3, "%.2f m2 lower than the water next to it%s" % (dry.sum() * s.st ** 2, "" if not dry.any() else ", first near " + "; ".join("%.1f, %.1f (%.2f under)" % (s.box[0] + (b + .5) * s.st, s.box[1] + (a + .5) * s.st, s.lvl[a, b] - s.Z[a, b]) for a, b in np.argwhere(dry)[::max(1, int(dry.sum() // 6))][:7]))); hole = inner & np.isnan(s.Z); c("ground everywhere", hole.sum() == 0, "%d empty cells of %d" % (hole.sum(), s.Z.size))
        for q in s.spec.get("keep_clear", []):
            L = q["line"]; pts = []; [pts.append((a[0] + (b[0] - a[0]) * t / 10, a[1] + (b[1] - a[1]) * t / 10)) for a, b in zip(L, L[1:]) for t in range(11)]; z = [s.ground(x, y) for x, y in pts]; g = max([abs(b - a) / max(math.dist(p, r), .05) for a, b, p, r in zip(z, z[1:], pts, pts[1:]) if None not in (a, b) and math.dist(p, r) > .05] or [0]); c("%s can be walked" % q["name"], g <= .75, "steepest %.0f %%" % (g * 100))
    def rim_in(s): x0, y0, x1, y1 = s.box; return int(((s.R[:, 0] > x0) & (s.R[:, 0] < x1) & (s.R[:, 1] > y0) & (s.R[:, 1] < y1)).sum())
    def seams(s):
        """Distance of every edge point of the land's inner border from the surface that lies on the other side, and back."""
        from mathutils import Vector
        m = s.K.mesh(s.landitem.piece); k = M.kdtree.KDTree(len(m["V"])); [k.insert(v, i) for i, v in enumerate(m["V"].tolist())]; k.balance(); x0, y0, x1, y1 = s.box; w = n = 0
        for p in s.R:
            if x0 < p[0] < x1 and y0 < p[1] < y1: w = max(w, k.find(Vector(p))[2]); n += 1
        for i in s.solid:
            if i.group != "transition" or "Water" in i.piece.short: continue
            m = s.K.mesh(i.piece); k = M.kdtree.KDTree(len(m["V"])); [k.insert(v, a) for a, v in enumerate(m["V"].tolist())]; k.balance()
            for q in s.gen[i.id]["seam"]: w = max(w, k.find(Vector(q[0]))[2]); n += 1
        return w, n
    def walk(s):
        """Start and goals of the walk test: heights that the spec leaves open are read from the ground."""
        w = s.spec.get("walk")
        if not w: return None
        up = lambda p: [p[0], p[1], round(s.ground(p[0], p[1], 0.), 3) if len(p) == 2 or p[2] is None else p[2]]; return dict(w, start=[up(p) for p in w["start"]], reach=[dict(q, at=up(q["at"])) for q in w["reach"]])
    def openings(s):
        """The border of the land, three points on every edge: how far is the nearest surface of the pieces beside it?"""
        from mathutils import Vector
        x0, y0, x1, y1 = s.box; w, at = 0., np.zeros(3); near = [(i, np.array(i.piece.lo), np.array(i.piece.hi)) for i in s.solid if i is not s.landitem]
        for l in s.loops:
            for a, b in zip(l["P"], np.roll(l["P"], -1, 0)):
                for t in (.25, .5, .75):
                    q = a + (b - a) * t
                    if not (x0 < q[0] < x1 and y0 < q[1] < y1): continue
                    m = 9.
                    for i, lo, hi in near:
                        k = rot(-i.yaw, q - np.array(i.pos))
                        if (k > lo - .5).all() and (k < hi + .5).all(): h = s.K.tree(i.piece).find_nearest(Vector(k), m); m = min(m, h[3]) if h[0] is not None else m
                        if m < .004: break
                    if m > w: w, at = m, q
        return w, at
    def go(s):
        for r in s.spec["runs"]: s.run(r)
        s.gen = {e["item"].id: e["gen"] for r in s.runs.values() for e in r["items"] if "gen" in e}
        for q in s.spec.get("extra", []): s.L.put(q["asset"], q["at"], q.get("yaw", 0), q.get("group", "foam"), q.get("note", ""))
        s.land(); s.sea(); s.raster(); s.masks(); s.debris(); s.water_data(); s.landscape(); s.checks()
        s.L.lines = [dict(points=[(s.box[0], s.box[1]), (s.box[2], s.box[1]), (s.box[2], s.box[3]), (s.box[0], s.box[3]), (s.box[0], s.box[1])], colour="#8d8a7a", dash="6 4")] + [dict(points=q["line"], colour="#a04a2a", dash="3 3", text=q["name"]) for q in s.spec.get("keep_clear", [])]
        cams = [dict(q) for q in s.spec.get("cameras", [])]
        for q in cams:
            for k in ("eye", "figure", "look"):
                if k in q and len(q[k]) == 2 or k in q and q[k][2] is None: z = s.ground(*q[k][:2], 0.); q[k] = [q[k][0], q[k][1], round(z + (1.65 if k == "eye" else 0), 3)]
        D = s.L.write(s.out, COLOURS, dict(tool="G_shore_kit", spec=s.spec, generated=list(s.made.values()), joints_list=[dict(kind=j["kind"], a=j["a"], b=j["b"], off_mm=j.get("off_mm"), level_step_m=j.get("level_step_m"), mesh=j["at"].piece.name if j["kind"] == "fitted" else None) for j in s.joints], view=dict(ground_file="ground.json", land_z=round(s.far - .3, 2), water=None if not hasattr(s, "sea_level") else round(s.sea_level - .04, 3), water_box=None if not hasattr(s, "sea_level") else s.box, cameras=cams), walk=s.walk()))
        with open(os.path.join(s.out, "debris.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, O.HEAD); w.writeheader(); w.writerows(i.row() for *_, i in s.loose)
        return D


def _part(S, T):
    """The part of a wide end section that lies opposite a narrower one (the rill at the foot of the spring house)."""
    u = np.r_[T.u[0], S.u[(S.u > T.u[0] + .002) & (S.u < T.u[-1] - .002)], T.u[-1]]; f = lambda q: np.stack([np.interp(u, S.u, c) for c in q.T], -1); return M.Section(u, np.interp(u, S.u, S.z), f(S.n), f(S.c), [S.mats[0]] * (len(u) - 1), S.stones, S.level)
def _apart(S, T):
    """Largest distance of the points of one end section from the line of the other."""
    P, Q = np.stack([S.u, S.z], 1), np.stack([T.u, T.z], 1); a, d = Q[:-1], np.diff(Q, axis=0); l = np.maximum((d ** 2).sum(1), 1e-12); t = np.clip(((P[:, None] - a) * d).sum(-1) / l, 0, 1); return float(np.linalg.norm(P[:, None] - a - t[..., None] * d, axis=-1).min(1).max())
def rules():
    with open(os.path.join(HERE, "debris.json"), encoding="utf-8") as f: T = json.load(f); T.pop("about", None); return T
def save(path, data, **k):
    with open(path, "w", encoding="utf-8") as f: json.dump(data, f, **k)
def _with(w, p, l):
    q = O.Piece.__new__(O.Piece); q.__dict__.update(w.__dict__); q.links = dict(w.links, **{l: p.links[l]}); return q
def _middle(w):
    """Width of the wet stretch that holds the middle."""
    if not w: return 0.
    k = min(range(len(w)), key=lambda i: abs(w[i])); a = b = k
    while a and w[a] - w[a - 1] < .15: a -= 1
    while b < len(w) - 1 and w[b + 1] - w[b] < .15: b += 1
    return w[b] - w[a] if abs(w[k]) < 1.2 else 0.
def _bend(p, a, b, t):
    """Point on the centre line of a piece: a smooth curve between its two connections."""
    (P, d), (Q, e) = p.links[a], p.links[b]; P, Q = np.array(P), np.array(Q); l = np.linalg.norm(Q - P); d, e = -np.array(d) * l, np.array(e) * l; h = (2 * t ** 3 - 3 * t ** 2 + 1, t ** 3 - 2 * t ** 2 + t, -2 * t ** 3 + 3 * t ** 2, t ** 3 - t ** 2); return h[0] * P + h[1] * d + h[2] * Q + h[3] * e
def png(path, a):
    """16 bit grey."""
    a = np.asarray(a).astype(">u2"); h, w = a.shape; raw = b"".join(b"\0" + r.tobytes() for r in a); c = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    with open(path, "wb") as f: f.write(b"\x89PNG\r\n\x1a\n" + c(b"IHDR", struct.pack(">IIBBBBB", w, h, 16, 0, 0, 0, 0)) + c(b"IDAT", zlib.compress(raw, 9)) + c(b"IEND", b""))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec"); p.add_argument("--out", required=True); a = p.parse_args(); bpy.ops.wm.read_factory_settings(use_empty=True)
    with open(a.spec, encoding="utf-8") as f: spec = json.load(f)
    s = Shore(spec, a.out); D = s.go(); print("%s: %d pieces, %d generated meshes, %.1f million triangles" % (D["name"], D["placed"], len(s.made), D["triangles"] / 1e6)); [print("  ", "ok  " if c["ok"] else "FAIL", c["check"], "-", c["text"]) for c in D["checks"]]; sys.exit(0 if D["passed"] else 1)


if __name__ == "__main__": main()
