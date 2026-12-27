#!/usr/bin/env python3
"""Tool I: furnishes a room with finished pieces.   python tools/I_interior_placer/interior_placer.py specs/kitchen.json --out examples/kitchen [--trials 80]

Reads a room (walls, doors, windows, turn of the house to the fixed sun) and a preset, tries many arrangements and keeps the best one that passes every rule:
nothing stands in a doorway or in front of a window it would cover, every piece keeps its working space, and a person can walk from the door to all of them.
Same spec and seed give the same room. Plain Python 3, nothing to install. Writes placements.csv (Unreal columns), layout.json, plan.svg. Never opens an Unreal project."""
import argparse, heapq, json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "placement")); sys.dont_write_bytecode = True
import orra_place as O

SUN = (.62, -.55, .42)                     # direction to the sun, as in every batch
BODY = .72                                 # width of the player body in metres (radius 0.36, as in tool Q)
STYLES = ("plain", "compact", "large", "soft", "daily", "mended")
# wall modules of the construction kit: piece, length, thickness, opening (kind, centre from the left end seen from outside, width, bottom, top), extra pieces (key, link of the wall piece or position, yaw)
MODULES = {
 "wall2": ("225_FullWall_2m", 2, .17, None, ()), "wall1": ("725_FullWall_Diagonal_1m", 1, .17, None, ()), "wall4": ("1225_FullWall_Frame_4m", 4, .17, None, ()),
 "stone2": ("226_StoneWall_2m", 2, .31, None, ()), "stone1": ("726_StoneWall_LampNiche_1m", 1, .31, None, ()),
 "window2": ("227_WindowWall_2m", 2, .17, ("window", 1., 1., .90, 2.20), (("053_CasementWindow_Frame", (1., 0, .90), 0), ("053_CasementWindow_LeafLeft", ("053_CasementWindow_Frame", "hinge_left"), 0), ("053_CasementWindow_LeafRight", ("053_CasementWindow_Frame", "hinge_right"), 0))),
 "slit1": ("727_SlitWindowWall_1m", 1, .17, ("window", .5, .44, .90, 2.20), ()),
 "iron4": ("1227_IronWindowWall_4m", 4, .18, ("window", 2., 3.7, .93, 2.69), (("1227_IronWindowWall_Glass", (0, 0, 0), 0), ("1227_IronWindowWall_Sash", (1.084, .08, .936), 0), ("1227_IronWindowWall_Sash", (2.084, .08, .936), 0))),
 "door2": ("228_DoorwayWall_2m", 2, .17, ("door", 1., 1.12, 0., 2.24), (("041_PlankDoor_Frame", (1., 0, 0), 0), ("041_PlankDoor_Leaf", ("041_PlankDoor_Frame", "hinge"), -105))),
 "door1": ("728_DoorwayWall_1m", 1, .17, ("door", .5, .80, 0., 2.15), (("728_DoorwayWall_Leaf_1m", (.098, -.004, .012), -110),)),
 "cart4": ("1228_DoorwayWall_Sliding_4m", 4, .17, ("door", 2., 2.24, 0., 2.42), ()),
}


# loose parts that belong to a piece: name, connection of the main piece (or a place), turn
PARTS = {
 71: (("0071_CoopCounter_Flap", "flap", 0),), 301: (("0301_SingleBed_Mattress", "mattress", 0),), 302: (("0302_DoubleBed_Mattress", "mattress", 0),), 571: (("0571_CoopHutch_Tambour", "slide", 0),), 801: (("0801_CaptainBed_Bedding", "bedding", 0),), 875: (("0875_CheeseStand_Bell", "bell_seat", 0),),
 1071: (("1071_SupplyHall_TopFlap", "top_flap", 0), ("1071_SupplyHall_Gate", "gate", 0)), 1079: tuple(("1079_StepVitrine_" + a, b, 0) for a, b in (("PaneLeft", "pane_left"), ("PaneRight", "pane_right"), ("Drawer", "drawer_1"), ("Drawer", "drawer_2"), ("Drawer", "drawer_3"), ("Goods", "goods"))),
 1301: (("1301_BunkBed_Bedding", "lower bedding", 0), ("1301_BunkBed_Bedding", "upper bedding", 0)), 1302: (("1302_FamilyBed_Bedding", "bedding", 0),), 1306: (("1306_FamilyWardrobe_Door", "right door hinge", 0),), 1312: (("1312_LibraryWall_RollingLadder", (.55, -.415 - .055, 0.), 0),), 1363: (("1363_PlatformScale_Arm", "arm_pivot", 0),),
 1571: tuple(("1571_CoopArcade_BinLid", "lid_%d" % i, 0) for i in (1, 2, 3)), 1801: (("1801_BoxBed_Bedding", "bedding", 0),), 1802: (("1802_PaddedBed_Bedding", "bedding", 0),), 1812: (("1812_CurtainedBookcase_Door", "door hinge", 0),), 2301: (("2301_SleptBed_Bedding", "bedding", 0),), 2302: (("2302_SharedBed_Bedding", "bedding", 0),),
 2571: (("2571_CoopMended_Flap", "flap", 0),), 2579: (("2579_RackCase_Glass", (0, 0, 0), 0), ("2579_RackCase_Goods", (0, 0, 0), 0)), 2801: (("2801_SplicedBed_Bedding", "bedding", 0),), 2802: (("2802_FourBoardBed_Bedding", "bedding", 0),), 2806: (("2806_PlankWardrobe_Door", "odd_door", 0),),
}


def O_in(p, P):
    c = False
    for i in range(len(P)):
        (x0, y0), (x1, y1) = P[i], P[i - 1]
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0: c = not c
    return c


class SpecError(ValueError): pass


def rot(a): r = math.radians(a); return math.cos(r), math.sin(r)
def spin(p, a): c, s = rot(a); return p[0] * c - p[1] * s, p[0] * s + p[1] * c


def clip(P, x0, y0, x1, y1):
    """Convex outline cut to a rectangle."""
    for ax, v, sg in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        Q = []
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]; da, db = (a[ax] - v) * sg, (b[ax] - v) * sg
            if da >= 0: Q.append(a)
            if da * db < 0: t = da / (da - db); Q.append(tuple(a[k] + (b[k] - a[k]) * t for k in range(2)))
        P = Q
        if len(P) < 3: return []
    return P


def area(P): return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2 if len(P) > 2 else 0.


class Wall:
    """One wall seen from the room: a runs from left to right, b is the distance from its face into the room."""
    def __init__(s, side, o, yaw, length): s.side, s.o, s.yaw, s.length = side, o, yaw, length; s.x, s.y = rot(yaw), spin((0, 1), yaw); s.open = []
    def at(s, a, b): return s.o[0] + s.x[0] * a - s.y[0] * b, s.o[1] + s.x[1] * a - s.y[1] * b
    def ab(s, p): d = p[0] - s.o[0], p[1] - s.o[1]; return d[0] * s.x[0] + d[1] * s.x[1], -(d[0] * s.y[0] + d[1] * s.y[1])
    def rect(s, a0, a1, b0, b1): return [s.at(a0, b0), s.at(a1, b0), s.at(a1, b1), s.at(a0, b1)]


class Room:
    def __init__(s, spec):
        s.spec = spec; s.turn = float(spec.get("yaw", 0)); s.origin = tuple(float(v) for v in spec.get("origin", (0, 0, 0))); s.shell = spec.get("shell"); s.height = float(spec.get("height", 2.83)); T = {}      # 2.83 m: underside of the beams of FloorPanel_2m lying at 3.00 m
        if s.shell:
            L = {k: sum(MODULES[m][1] for m in s.shell.get(k, []) if s.known(m)) for k in "SENW"}
            if L["S"] != L["N"] or L["E"] != L["W"] or not L["S"] or not L["E"]: raise SpecError("the walls do not close: S %d m, N %d m, E %d m, W %d m" % (L["S"], L["N"], L["E"], L["W"]))
            s.grid = L["S"], L["E"]; T = {k: max(MODULES[m][2] for m in s.shell[k]) for k in "SENW"}
        elif "inner" in spec: s.grid = tuple(float(v) for v in spec["inner"]); T = {k: 0. for k in "SENW"}
        else: raise SpecError('give "shell" (kit modules per wall) or "inner" (width, depth) with "openings"')
        W, D = s.grid; s.x0, s.y0, s.x1, s.y1 = T["W"], T["S"], W - T["E"], D - T["N"]; s.thick = T
        s.walls = {"S": Wall("S", (s.x1, s.y0), 180, s.x1 - s.x0), "E": Wall("E", (s.x1, s.y1), -90, s.y1 - s.y0), "N": Wall("N", (s.x0, s.y1), 0, s.x1 - s.x0), "W": Wall("W", (s.x0, s.y0), 90, s.y1 - s.y0)}
        cut = {"S": W - s.x1, "E": D - s.y1, "N": s.x0, "W": s.y0}; full = {"S": W, "N": W, "E": D, "W": D}
        def add(k, o, n):
            kind, u, w, z0, z1 = o; a = full[k] - u - cut[k]; w_ = s.walls[k]
            if a - w / 2 < -.05 or a + w / 2 > w_.length + .05: raise SpecError("%s %s does not fit into wall %s" % (kind, n, k))
            w_.open.append(dict(kind=kind, a=a, w=w, z0=z0, z1=z1, wall=k, id="%s_%s%d" % (kind, k, sum(q["kind"] == kind for q in w_.open) + 1)))
        if s.shell:
            for k in "SENW":
                u = 0.
                for m in s.shell[k]:
                    if MODULES[m][3]: q = MODULES[m][3]; add(k, (q[0], u + q[1], *q[2:]), m)
                    u += MODULES[m][1]
        for o in spec.get("openings", []): add(o["wall"], (o["kind"], float(o["at"]), float(o["width"]), float(o.get("sill", 0. if o["kind"] == "door" else .9)), float(o.get("top", 2.2))), o["kind"])
        s.doors = [o for w in s.walls.values() for o in w.open if o["kind"] == "door"]; s.windows = [o for w in s.walls.values() for o in w.open if o["kind"] == "window"]
        if not s.doors: raise SpecError("the room needs a door")
        x, y = spin(SUN[:2], -s.turn); s.sun = (x, y, SUN[2]); s.patches = []
        for o in s.windows + s.doors: s.light(o)
    def beam(s, x, y):
        """Nearest place under a beam of the ceiling panels, for things that hang."""
        W, D = s.grid
        if not s.shell or W % 2 or D % 2: return x, y
        i, j = min(max(int(x // 2), 0), int(W) // 2 - 1), min(max(int(y // 2), 0), int(D) // 2 - 1); B = (.69, 1.29)
        return (x, min((2 * j + b for b in B), key=lambda v: abs(v - y))) if (i + j) % 2 else (min((2 * i + b for b in B), key=lambda v: abs(v - x)), y)
    def known(s, m):
        if m not in MODULES: raise SpecError("unknown wall module %s; known: %s" % (m, ", ".join(MODULES)))
        return True
    def light(s, o):
        """Where the fixed sun falls through an opening: outlines on the floor and on the walls (eaves, trees and houses opposite are not taken into account)."""
        w = s.walls[o["wall"]]; n = w.y; f = s.sun[0] * n[0] + s.sun[1] * n[1]; o["sun"] = f > .05
        if not o["sun"]: return
        t = s.thick[o["wall"]]; slip = t / f; da = -(s.sun[0] * w.x[0] + s.sun[1] * w.x[1]) * slip; dz = -s.sun[2] * slip; A = clip([(o["a"] - o["w"] / 2 + da, o["z0"] + dz), (o["a"] + o["w"] / 2 + da, o["z0"] + dz), (o["a"] + o["w"] / 2 + da, o["z1"] + dz), (o["a"] - o["w"] / 2 + da, o["z1"] + dz)], o["a"] - o["w"] / 2, o["z0"], o["a"] + o["w"] / 2, o["z1"])
        if not A: return
        P = [(*w.at(a, 0), z) for a, z in A]; S = s.sun; F = clip([(p[0] - S[0] * p[2] / S[2], p[1] - S[1] * p[2] / S[2]) for p in P], s.x0, s.y0, s.x1, s.y1)
        if area(F) > .02: s.patches.append(dict(window=o["id"], on="floor", points=F))
        for v in s.walls.values():
            g = S[0] * v.y[0] + S[1] * v.y[1]
            if v is w or g >= -.05: continue
            Q = []
            for p in P: b = v.ab(p)[1]; k = b / -g; q = (p[0] - S[0] * k, p[1] - S[1] * k); Q.append((v.ab(q)[0], p[2] - S[2] * k))
            Q = clip(Q, 0, 0, v.length, s.height)
            if area(Q) > .02: s.patches.append(dict(window=o["id"], on=v.side, points=Q))


class Item:
    """A piece in the room, in room axes."""
    def __init__(s, piece, x, y, z, yaw, role, group="furniture", zones=(), note=""):
        s.piece, s.x, s.y, s.z, s.yaw, s.role, s.group, s.zones, s.note = piece, x, y, z, yaw, role, group, list(zones), note; l, h = piece.lo, piece.hi; s.foot = [(x + a, y + b) for a, b in (spin(q, yaw) for q in ((l[0], l[1]), (h[0], l[1]), (h[0], h[1]), (l[0], h[1])))]; s.z0, s.z1 = z + l[2], z + h[2]; s.free = set(); s.wall = None; s.stand = None
        s.cx, s.cy = (sum(p[i] for p in s.foot) / 4 for i in (0, 1)); s.box = min(p[0] for p in s.foot), min(p[1] for p in s.foot), max(p[0] for p in s.foot), max(p[1] for p in s.foot)
    def local(s, a, b): x, y = spin((a, b), s.yaw); return s.x + x, s.y + y
    def lrect(s, x0, y0, x1, y1): return [s.local(*q) for q in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]


def inside(p, P):
    c = False
    for i in range(len(P)):
        (x0, y0), (x1, y1) = P[i], P[i - 1]
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0: c = not c
    return c


class Furnisher:
    def __init__(s, room, table, surfaces, pieces, seed, style): s.room, s.T, s.top, s.P, s.rng, s.style = room, table, surfaces, pieces, random.Random(seed), style; s.items, s.missing, s.score, s.why = [], [], 0., ""
    # ---- rules ----
    def fits(s, new, zones=True):
        R = s.room
        for it in new:
            if it.box[0] < R.x0 - .05 or it.box[1] < R.y0 - .05 or it.box[2] > R.x1 + .05 or it.box[3] > R.y1 + .05: s.why = "too large for the free wall or room"; return False
            if it.z1 > R.height + .02: s.why = "higher than the room"; return False
            flat = it.z1 < .16 and it.role == "rug"
            for d in R.doors:
                w = R.walls[d["wall"]]
                if not flat and it.z0 < d["z1"] - .05 and not O.apart(it.foot, w.rect(d["a"] - d["w"] / 2 - .08, d["a"] + d["w"] / 2 + .08, -.1, 1.), .01): s.why = "only room in front of a door"; return False
            for o in R.windows:
                w = R.walls[o["wall"]]; b = min(w.ab(p)[1] for p in it.foot); A = [w.ab(p)[0] for p in it.foot]
                if it.role != "curtain" and b < .30 and it.z1 > o["z0"] + .06 and it.z0 < o["z1"] - .05 and max(A) > o["a"] - o["w"] / 2 + .03 and min(A) < o["a"] + o["w"] / 2 - .03: s.why = "only room in front of a window"; return False
            for q in s.items:
                if q in it.free or it in q.free or min(it.z1, q.z1) - max(it.z0, q.z0) < .01: continue
                if flat != (q.role == "rug" and q.z1 < .16): continue
                if not O.apart(it.foot, q.foot, .012): s.why = "no free place"; return False
            if zones and not flat and it.z0 < 1.9 and it.role != "curtain":
                for q in s.items:
                    if q in it.free or it in q.free: continue
                    if it.z0 > 1. and max(it.box[2] - it.box[0], it.box[3] - it.box[1]) and min(abs(it.box[2] - it.box[0]), abs(it.box[3] - it.box[1])) < .36 and it.wall: continue      # a shelf or a picture on the wall may hang over a working space
                    if any(not O.apart(it.foot, z, .03) for z in q.zones): s.why = "would close the working space of " + q.role; return False
            for z in it.zones:
                if min(p[0] for p in z) < R.x0 - .08 or min(p[1] for p in z) < R.y0 - .08 or max(p[0] for p in z) > R.x1 + .08 or max(p[1] for p in z) > R.y1 + .08: s.why = "no working space in front"; return False
                for q in s.items:
                    if q in it.free or it in q.free or q.z0 > 1.9 or (q.role == "rug") or (q.wall and q.z0 > 1. and min(abs(q.box[2] - q.box[0]), abs(q.box[3] - q.box[1])) < .36) or q.role == "curtain": continue
                    if not O.apart(q.foot, z, .03): s.why = "no working space in front"; return False
        return True
    # ---- wishes ----
    def wish(s, it, w, wall=None):
        v = s.rng.uniform(0, .5); R = s.room; near = lambda x, y, o: math.dist((x, y), R.walls[o["wall"]].at(o["a"], .3))
        for k, f in w.items():
            if k == "window" and R.windows: v += f * max(0, 1.5 - min(near(it.cx, it.cy, o) for o in R.windows))
            elif k == "door": v += f * (3. - min(near(it.cx, it.cy, o) for o in R.doors))
            elif k == "sun": v += f * s.lit(it)
            elif k == "centre": v -= f * math.dist((it.cx, it.cy), ((R.x0 + R.x1) / 2, (R.y0 + R.y1) / 2))
            elif k == "centred" and wall: v -= f * abs(wall.ab((it.cx, it.cy))[0] - wall.length / 2)
            elif k == "corner": v += f * (min(math.dist((it.cx, it.cy), c) for c in ((R.x0, R.y0), (R.x1, R.y0), (R.x1, R.y1), (R.x0, R.y1))) < 1.5)
            elif k == "near":
                for r, g in f.items():
                    d = [math.dist((it.cx, it.cy), (q.cx, q.cy)) for q in s.items if q.role == r]
                    if d: v += g * (3. - min(d))
        if wall:                             # no useless slits between two pieces on one wall
            A = [wall.ab(p)[0] for p in it.foot]; lo, hi = min(A), max(A); stops = [0., wall.length]
            for q in s.items:
                if q.wall is wall and min(q.z1, it.z1) > max(q.z0, it.z0): B = [wall.ab(p)[0] for p in q.foot]; stops += [min(B), max(B)]
            for g in (min([lo - x for x in stops if x <= lo + .02] or [9]), min([x - hi for x in stops if x >= hi - .02] or [9])): v -= .5 if .05 < g < .45 else 0
        return v
    def lit(s, it):
        """Share of 1 that says how much a piece stands in direct sun."""
        c = 0.
        for p in s.room.patches:
            if p["on"] == "floor":
                if it.z0 < .9 and not O.apart(it.foot, p["points"], .02): c = max(c, 1.)
            elif it.wall and it.wall.side == p["on"]:
                A = [it.wall.ab(q)[0] for q in it.foot]
                if len(p["points"]) > 2 and not O.apart([(min(A), it.z0), (max(A), it.z0), (max(A), it.z1), (min(A), it.z1)], p["points"], .02): c = max(c, 1.)
        return c
    # ---- pieces ----
    def options(s, role):
        """Pieces for a role: those in the wanted style first, the others in a shuffled order."""
        n = [int(k) for k in s.T["roles"][role]["pieces"]]; s.rng.shuffle(n); w = s.style if isinstance(s.style, list) else [s.style]; k = [STYLES.index(x) for x in w if x in STYLES]; n.sort(key=lambda q: 0 if (q - 1) // 500 in k else 1); return [s.P.find("%04d" % q) if q in s.P.short_ok else s.P.first(q) for q in n]
    def on_wall(s, piece, role, wall, a, front, turn=0, z=0., wallpivot=None):
        """a = middle of the piece along the wall."""
        l, h = piece.lo, piece.hi; C = [spin(q, turn) for q in ((l[0], l[1]), (h[0], l[1]), (h[0], h[1]), (l[0], h[1]))]; x0, x1, y1 = min(c[0] for c in C), max(c[0] for c in C), max(c[1] for c in C); b = 0. if abs(y1) < .04 and not turn else y1 + .012; p = wall.at(a - (x0 + x1) / 2, b); it = Item(piece, p[0], p[1], z, O.wrap(wall.yaw + turn), role); it.wall = wall
        if front:
            if turn: it.zones = [it.lrect(l[0] + .6, h[1], h[0], h[1] + front), it.lrect(l[0] + .6, l[1] - front, h[0], l[1])]
            else: m = min(.12, (h[0] - l[0]) * .15); it.zones = [it.lrect(l[0] + m, l[1] - front, h[0] - m, l[1])]; it.stand = [it.lrect(l[0] - .1, l[1] - max(front, .85), h[0] + .1, l[1])]      # a slim piece needs little free depth, but one must be able to stand in front of it
        return it
    def places(s, wall, w, z0, z1):
        """Sensible middles for a piece of width w: corners, next to neighbours and openings, centred on windows, a few anywhere."""
        L = wall.length; c = [w / 2 + .01, L - w / 2 - .01, L / 2]
        for q in s.items:
            if q.wall is wall and min(q.z1, z1) > max(q.z0, z0): B = [wall.ab(p)[0] for p in q.foot]; c += [min(B) - w / 2 - .02, max(B) + w / 2 + .02]
            elif q.z0 < 1.9 and min(wall.ab(p)[1] for p in q.foot) < .8: B = [wall.ab(p)[0] for p in q.foot]; c += [min(B) - w / 2 - .05, max(B) + w / 2 + .05]
        for o in wall.open: c += [o["a"], o["a"] - o["w"] / 2 - w / 2 - .12, o["a"] + o["w"] / 2 + w / 2 + .12]
        return [a for a in c + [s.rng.uniform(w / 2, max(L - w / 2, w / 2)) for _ in range(3)] if w / 2 - .02 <= a <= L - w / 2 + .02]
    def add(s, items):
        for a in items:
            for b in items:
                if a is not b: a.free.add(b)
        s.items += items; return True
    def best(s, make, w, zones=True):
        """The best candidate that keeps all rules; make yields (items, wall)."""
        top = None
        for items, wall in make:
            if s.fits(items, zones):
                v = s.wish(items[0], w, wall) + sum(getattr(i, "bonus", 0.) for i in items)
                if top is None or v > top[0]: top = v, items
        if top: s.score += top[0]; s.add(top[1])
        return top
    # ---- steps ----
    def step(s, st):
        role = st["role"]
        if st.get("chance", 1.) < 1. and s.rng.random() >= st["chance"]: return True
        if role == "goods": return s.goods(st)
        r = s.T["roles"][role]; how = r["how"]; done = 0
        for _ in range(st.get("n", 1)):
            ok = False; used = {i.piece.number for i in s.items if i.role == role}
            for piece in sorted(s.options(role), key=lambda p: p.number in used)[:6]:
                o = r["pieces"].get(str(piece.number), {})
                if getattr(s, "do_" + how)(st, r, o, piece): ok = True; break
            if not ok: break
            done += 1
        return done > 0
    def do_wall(s, st, r, o, p):
        W = [s.behind.wall] if st.get("behind") and getattr(s, "behind", None) else list(s.room.walls.values())
        return s.best(((([s.on_wall(p, st["role"], w, a, 0 if st.get("behind") else r.get("front", .6))]), w) for w in W for a in s.places(w, p.size[0], p.lo[2], p.hi[2])), dict(st.get("score", {})))
    def do_head(s, st, r, o, p):
        def make():
            for w in s.room.walls.values():
                for a in s.places(w, p.size[1], p.lo[2], p.hi[2]):
                    it = s.on_wall(p, st["role"], w, a, r["front"], -90); yield [it], w
                    for k in (0, 1): j = s.on_wall(p, st["role"], w, a, r["front"], -90); j.zones = [j.zones[k]]; j.bonus = -.6; yield [j], w      # one long side against a wall if need be
        return s.best(make(), st.get("score", {}))
    def do_hang(s, st, r, o, p):
        z = o["mount"]; W = [s.behind.wall] if st.get("behind") and getattr(s, "behind", None) else list(s.room.walls.values()); over = [q for q in s.items if q.role in st.get("above", ()) and q.wall]; sc = dict(st.get("score", {}))
        if r.get("light") == "-": sc.setdefault("sun", -2.)
        def make():
            for q in over:
                zz = max(z, q.z1 + .10 - p.lo[2]) if q.piece.name not in s.top else max(z, s.top[q.piece.name]["z"] + .28 - p.lo[2])
                if zz + p.hi[2] < s.room.height - .1 and zz < z + .5: it = s.on_wall(p, st["role"], q.wall, q.wall.ab((q.cx, q.cy))[0], 0, z=zz); it.free.add(q); it.bonus = 2.; yield [it], q.wall
            if st.get("above") and over: return
            for w in W:
                for a in s.places(w, p.size[0], z + p.lo[2], z + p.hi[2]): yield [s.on_wall(p, st["role"], w, a, r.get("front", 0), z=z)], w
        return s.best(make(), sc)
    def do_curtain(s, st, r, o, p):
        n = 0
        for w in s.room.walls.values():
            for win in w.open:
                if win["kind"] == "window" and win["w"] < 1.2 and p.size[0] < 1.7:
                    it = s.on_wall(p, "curtain", w, win["a"], 0, z=win["z1"] + o["rod"])
                    if s.fits([it], False): s.add([it]); n += 1
        return n
    def do_table(s, st, r, o, p):
        """Table with seats that are pushed in; the ring of 0.55 m round them stays clear on the sides where people sit."""
        R = s.room; knee = o.get("knee", 0); seats = [q for k in st.get("seats", []) for q in s.options(k)[:1]][:1]
        def make():
            for _ in range(70):
                yaw = s.rng.choice((0, 90, 180, 270)); x, y = s.rng.uniform(R.x0 + .4, R.x1 - .4), s.rng.uniform(R.y0 + .4, R.y1 - .4); t = Item(p, x, y, 0., yaw, st["role"]); G = [t]; l, h = p.lo, p.hi
                if seats and knee:
                    q = seats[0]; w = q.size[0] + .10; n = max(1, int(2 * knee / w)); xs = [(k - (n - 1) / 2) * max(w, min(2 * knee / n, .72)) for k in range(n)]
                    for sd in ((-1,) if o.get("sides") == 1 else (-1, 1)):
                        for k in xs: a, b = t.local(k, l[1] + q.lo[1] * -1 - .20 - q.size[1] * .0 if sd < 0 else h[1] - q.lo[1] * -1 + .20); c = Item(q, a, b, 0., O.wrap(yaw + (180 if sd < 0 else 0) + s.rng.uniform(-7, 7)), "chair" if q.number % 500 == 310 else "stool"); G.append(c)
                    d = q.size[1] - .20 + .45; t.zones = [t.lrect(l[0] + .1, l[1] - d, h[0] - .1, l[1])] + ([] if o.get("sides") == 1 else [t.lrect(l[0] + .1, h[1], h[0] - .1, h[1] + d)])
                else: t.zones = [t.lrect(l[0] - .5, l[1] - .5, h[0] + .5, h[1] + .5)]
                for a in G: a.free |= set(G)
                yield G, None
        return s.best(make(), dict(st.get("score", {})))
    def do_free(s, st, r, o, p):
        R = s.room; f = r.get("front", .6)
        def make():
            for _ in range(70): it = Item(p, s.rng.uniform(R.x0 + .3, R.x1 - .3), s.rng.uniform(R.y0 + .3, R.y1 - .3), 0., s.rng.choice((0, 90, 180, 270)) + (s.rng.uniform(-12, 12) if st["role"] == "easy_chair" else 0), st["role"]); l, h = p.lo, p.hi; it.zones = [it.lrect(l[0], l[1] - f, h[0], l[1])]; yield [it], None
        return s.best(make(), dict(st.get("score", {})))
    def do_screen(s, st, r, o, p):
        """Privacy screen along the open side of a bed, 0.85 m away so that somebody can stand between them."""
        Q = [i for i in s.items if i.role == st["beside"]]
        if not Q: return None
        q = Q[0]; l, h = p.lo, p.hi; a0, a1, front = q.piece.lo[0], q.piece.hi[0], q.piece.lo[1]
        def make():
            for flip in (0, 180):
                for d in (.86, .95, 1.05):
                    for u in (.5, .35, .65, .2, .8):
                        c = a0 + (a1 - a0) * u; x, y = (c - (l[0] + h[0]) / 2, front - d - h[1]) if not flip else (c + (l[0] + h[0]) / 2, front - d + l[1]); x, y = q.local(x, y); it = Item(p, x, y, 0., O.wrap(q.yaw + flip), st["role"]); it.bonus = -abs(u - .5) - d; yield [it], None
        return s.best(make(), {})
    def do_counter(s, st, r, o, p):
        """Counter with the keeper's place (0.85 m) between it and the shelves on the wall behind; customers stand at -Y."""
        l, h = p.lo, p.hi; back = .45 if st["role"] == "shop_counter" else 0.
        def make():
            for w in s.room.walls.values():
                for a in s.places(w, p.size[0], 0, 1.):
                    b = back + .85 + h[1]; x, y = w.at(a - (l[0] + h[0]) / 2, b); it = Item(p, x, y, 0., O.wrap(w.yaw), st["role"]); it.line = w; it.zones = [it.lrect(l[0] + .1, l[1] - r["front"], h[0] - .1, l[1]), it.lrect(l[0] + .1, h[1], h[0] - .1, h[1] + .85)]; it.bonus = -2.5 * any(abs(q["a"] - a) < p.size[0] / 2 + .5 for q in w.open if q["kind"] == "door") - 1. * any(True for q in w.open if q["kind"] == "window"); yield [it], None
        t = s.best(make(), dict(st.get("score", {})))
        if t: t[1][0].keeper = True; s.behind = type("Back", (), dict(wall=t[1][0].line))
        return t
    def do_board(s, st, r, o, p):
        """Teaching wall: no window in it, the longer the better."""
        def make():
            for w in s.room.walls.values():
                if any(q["kind"] == "window" for q in w.open): continue
                deep = (s.room.x1 - s.room.x0 + s.room.y1 - s.room.y0) - w.length; a = w.length / 2
                if "mount" in o: it = s.on_wall(p, "board", w, a, 0, z=o["mount"])
                else: it = s.on_wall(p, "board", w, a, 0); it.x, it.y = w.at(a, o["stand"] + p.hi[1]); it = Item(p, it.x, it.y, 0., it.yaw, "board"); it.line = w
                it.line = w; it.bonus = .3 * deep - 3. * any(True for q in w.open if q["kind"] == "door"); yield [it], None
        return s.best(make(), {"sun": -2.})
    def do_teacher(s, st, r, o, p):
        w = next(i for i in s.items if i.role == "board").line; l, h = p.lo, p.hi
        def make():
            for k in (.5, .32, .68, .25, .75):
                a = w.length * k; x, y = w.at(a, 1.05 - l[1] + (.25 if w.length < 0 else 0)); it = Item(p, x, y, 0., O.wrap(w.yaw + 180), st["role"]); it.zones = [it.lrect(l[0] + .1, l[1] - .75, h[0] - .1, l[1])]; it.bonus = -abs(k - .5); it.line = w; yield [it], None
        return s.best(make(), {})
    def do_rows(s, st, r, o, p):
        """Rows of desks that look at the board: gangway between the columns, 0.35 m behind the last seat."""
        R = s.room; w = next(i for i in s.items if i.role == "board").line; T = next((i for i in s.items if i.role == "teacher_desk"), None); deep = (R.x1 - R.x0 + R.y1 - R.y0) - w.length; first = max(w.ab(q)[1] for q in T.foot) + 1.0 if T else 2.2; seat = s.P.first(o["seat"]) if "seat" in o else None; l, h = p.lo, p.hi
        d0 = h[1]; d1 = -l[1] + (.55 if seat else 0.); pitch = d0 + d1 + (.38 if seat or p.size[1] < .7 else .30); aisle = .88; cw = p.size[0]; nc = int((w.length - 1.56 + aisle) // (cw + aisle)) or 1; nr = int((deep - first - .55 + .38) // pitch); G = []
        while nc * cw + (nc - 1) * aisle + 2 * .78 > w.length and nc > 1: nc -= 1
        if nr < 1 or nc < 1 or nc * cw + (nc - 1) * aisle + 2 * .55 > w.length: s.why = "class too small for rows"; return None
        full = nc * cw + (nc - 1) * aisle
        for i in range(nr):
            for j in range(nc):
                a = (w.length - full) / 2 + j * (cw + aisle) - l[0]; b = first + d0 + i * pitch; x, y = w.at(a, b); t = Item(p, x, y, 0., O.wrap(w.yaw), "desks"); L = [t]
                for k in o.get("seats", []): u, v = t.local(k, l[1] - .16); L.append(Item(seat, u, v, 0., O.wrap(w.yaw + 180 + s.rng.uniform(-8, 8)), "pupil_chair"))
                u = .5 * (l[0] + h[0]); t.use = t.local(h[0] + aisle / 2 if j < nc - 1 or nc == 1 else l[0] - aisle / 2, l[1])
                if s.fits(L): [q.free.update(L) for q in L]; G += L
        n = sum(q.role == "desks" for q in G)
        if n < 2: s.why = "class too small for rows"; return None
        s.score += .25 * n * {341: 2, 841: 1, 1341: 5, 2341: 1, 2841: 3}.get(p.number, 1); s.add(G); s.pupils = n * {341: 2, 841: 1, 1341: 5, 2341: 1, 2841: 3}.get(p.number, 1); return G
    def do_rug(s, st, r, o, p):
        Q = [i for i in s.items if i.role == st["under"]]
        if not Q: return None
        q = Q[0]; yaw = 0 if (q.box[2] - q.box[0] > q.box[3] - q.box[1]) == (p.size[0] > p.size[1]) else 90; dx, dy = spin((0, -.25 if st["under"] == "easy_chair" else 0), q.yaw); it = Item(p, q.cx + dx, q.cy + dy, .001, yaw, "rug"); it.free |= set(s.items); return s.best([([it], None)], {}, False)
    def do_lamp(s, st, r, o, p):
        R = s.room; z = R.height; Q = [i for i in s.items if i.role == st.get("over")]
        if Q:
            q = Q[0]; t = s.top.get(q.piece.name, {}).get("z", q.z1)
            if z + p.lo[2] < (t + .70 if r.get("low") else 2.0): return None
            c = [(q.cx, q.cy)] if q.wall is None else [q.local((q.piece.lo[0] + q.piece.hi[0]) / 2, q.piece.lo[1] - .15)]
        elif st.get("over"): return True
        else:
            if z + p.lo[2] < 2.0: return None
            c = [(R.x0 + (R.x1 - R.x0) * u, R.y0 + (R.y1 - R.y0) * v) for u in (.5, .33, .67) for v in (.5, .33, .67)]
        L = [i for i in s.items if i.role in ("lamp", "table_lamp")]
        def make():
            for x, y in c: x, y = R.beam(x, y); it = Item(p, x, y, z, 0, st["role"], "light"); it.bonus = min([3.] + [math.dist((x, y), (q.x, q.y)) for q in L]) * .5; yield [it], None
        return s.best(make(), {}, False)
    def do_on(s, st, r, o, p): return s.goods(dict(st, n=1), [p], "light")
    def goods(s, st, only=None, group="goods"):
        """Things on worktops: they keep to the free rectangle measured by measure_surfaces.py."""
        H = [i for i in s.items if i.role == st["on"] and i.piece.name in s.top]; n = 0
        if not H: return True
        for _ in range(st.get("n", 1)):
            t = s.rng.choice(H); f = s.top[t.piece.name]; x0, y0, x1, y1 = f["free"]; done = False; used = {i.piece.number for i in s.items if i.group == group}; pool = only or [s.P.first(k) for k in s.rng.sample(s.T["goods"][st["set"]], len(s.T["goods"][st["set"]])) if k not in used]
            for q in pool:
                if q.lo[2] < -.03 or q.hi[2] > .85: continue
                for _ in range(8):
                    a = s.rng.uniform(-14, 14) + (0 if t.role not in ("table", "desks") else s.rng.choice((0, 180))); C = [spin(c, a) for c in ((q.lo[0], q.lo[1]), (q.hi[0], q.lo[1]), (q.hi[0], q.hi[1]), (q.lo[0], q.hi[1]))]; X, Y = [c[0] for c in C], [c[1] for c in C]
                    if max(X) - min(X) > x1 - x0 or max(Y) - min(Y) > y1 - y0: break
                    u, v = s.rng.uniform(x0 - min(X), x1 - max(X)), s.rng.uniform(y0 - min(Y), y1 - max(Y)); x, y = t.local(u, v); it = Item(q, x, y, f["z"] + .001 - max(q.lo[2], 0), O.wrap(t.yaw + a), "on_" + t.role, group); it.free |= {t} | t.free
                    if all(O.apart(it.foot, g.foot, -.015) or min(it.z1, g.z1) - max(it.z0, g.z0) < .01 for g in s.items if g is not t and g not in t.free or (g.group in ("goods", "light") and g.z0 < 1.6)) and all(it.z1 < g.z0 or O.apart(it.foot, g.foot, 0.) for g in s.items if g.role in ("pot_rack", "spices", "tool_wall", "wall_shelf")): s.add([it]); t.free.add(it); done = True; break
                if done: break
            n += done
        if not n: s.why = "nothing fits on top"
        return n > 0
    # ---- walking ----
    def walk(s, cell=.04):
        """Widest way from the first door to every other door and to the working space of every piece."""
        R = s.room; nx, ny = int((R.x1 - R.x0) / cell), int((R.y1 - R.y0) / cell); B = bytearray(nx * ny)
        for it in s.items:
            if it.z0 > 1.9 or it.z1 < .16 or it.role == "curtain" or it.group in ("goods",) or (it.wall and it.z0 > .9 and min(it.box[2] - it.box[0], it.box[3] - it.box[1]) < .20): continue
            i0, i1, j0, j1 = max(int((it.box[0] - R.x0) / cell), 0), min(int((it.box[2] - R.x0) / cell) + 1, nx), max(int((it.box[1] - R.y0) / cell), 0), min(int((it.box[3] - R.y0) / cell) + 1, ny); sq = abs(it.yaw % 90) < .01
            for j in range(j0, j1):
                for i in range(i0, i1):
                    if sq or inside((R.x0 + (i + .5) * cell, R.y0 + (j + .5) * cell), it.foot): B[j * nx + i] = 1
        far = 99.; D = [0. if B[k] else far for k in range(nx * ny)]; a, d = 1., 1.36
        for j in range(ny):
            for i in range(nx):
                k = j * nx + i
                if D[k]:
                    v = D[k]; v = min(v, (D[k - 1] if i else 0.) + a, (D[k - nx] if j else 0.) + a, (D[k - nx - 1] if i and j else 0.) + d, (D[k - nx + 1] if j and i < nx - 1 else 0.) + d); D[k] = v
        for j in range(ny - 1, -1, -1):
            for i in range(nx - 1, -1, -1):
                k = j * nx + i
                if D[k]:
                    v = D[k]; v = min(v, (D[k + 1] if i < nx - 1 else 0.) + a, (D[k + nx] if j < ny - 1 else 0.) + a, (D[k + nx + 1] if i < nx - 1 and j < ny - 1 else 0.) + d, (D[k + nx - 1] if i and j < ny - 1 else 0.) + d); D[k] = v
        def cells(P):
            X, Y = [p[0] for p in P], [p[1] for p in P]; out = []
            for j in range(max(int((min(Y) - R.y0) / cell), 0), min(int((max(Y) - R.y0) / cell) + 1, ny)):
                for i in range(max(int((min(X) - R.x0) / cell), 0), min(int((max(X) - R.x0) / cell) + 1, nx)):
                    if inside((R.x0 + (i + .5) * cell, R.y0 + (j + .5) * cell), P): out.append(j * nx + i)
            return out
        gate = lambda o: cells(R.walls[o["wall"]].rect(o["a"] - o["w"] / 2 + .1, o["a"] + o["w"] / 2 - .1, .02, .9)); W = [0.] * (nx * ny); H = []
        for k in gate(R.doors[0]):
            if D[k] > W[k]: W[k] = D[k]; H.append((-D[k], k))
        heapq.heapify(H)
        while H:
            v, k = heapq.heappop(H); v = -v
            if v < W[k]: continue
            i = k % nx
            for q in ((k - 1) if i else -1, (k + 1) if i < nx - 1 else -1, k - nx, k + nx):
                if 0 <= q < nx * ny:
                    u = min(v, D[q])
                    if u > W[q]: W[q] = u; heapq.heappush(H, (-u, q))
        out = []; wide = lambda v: round(max(2 * (v - .5) * cell, 0.), 2); pos = lambda k: (R.x0 + (k % nx + .5) * cell, R.y0 + (k // nx + .5) * cell)
        def reach(name, C, item=None): k = max(C, key=lambda k: W[k], default=None); out.append(dict(name=name, width_m=wide(W[k]) if k is not None else 0., at=pos(k) if k is not None else (0, 0), item=item))
        for o in R.doors[1:]: reach(o["id"], gate(o))
        for it in s.items:
            if s.T["roles"].get(it.role, {}).get("how") == "head": reach(it.role, sum((cells(z) for z in it.zones), []), it)      # one side of a double bed is enough
            else:
                for n, z in enumerate(it.stand or it.zones): reach(it.role + (" back" if n else ""), cells(z), it)
            if hasattr(it, "use"): x, y = it.use; reach(it.role, cells([(x - .3, y - .3), (x + .3, y - .3), (x + .3, y + .3), (x - .3, y + .3)]), it)
        s.reach = out; return out


class Stock(O.Pieces):
    """The catalog with a quick way to the main piece of a number."""
    def __init__(s, **k):
        super().__init__(**k); s.short_ok = (); s.main = {p.number: p for p in s.values() if p.role == "primary" and p.number}
        s.main.update({10001: s.find("1071_SupplyHall_LockerWall"), 10002: s.find("2571_CoopMended_CrateShelf")})          # two loose shelves that are not main pieces
    def first(s, n): return s.main[int(n)]


def data(name):
    with open(os.path.join(HERE, name + ".json"), encoding="utf-8") as f: return json.load(f)


def solve(spec, pieces, trials=80, log=None):
    T, top, room = data("furniture"), data("surfaces"), Room(spec)
    if spec["preset"] not in T["presets"]: raise SpecError("unknown preset %s; known: %s" % (spec["preset"], ", ".join(T["presets"])))
    steps = [q for q in T["presets"][spec["preset"]] if q["role"] not in spec.get("leave_out", [])] + [q if isinstance(q, dict) else dict(role=q) for q in spec.get("add", [])]; lane = float(spec.get("aisle", .80)); best = None; fail = {}
    for t in range(trials):
        F = Furnisher(room, T, top, pieces, int(spec.get("seed", 1)) * 1000 + t, spec.get("style", "plain")); left, must = [], 0
        for st in steps:
            ok = F.step(st)
            if not ok and st.get("alt"): ok = F.step(dict(st, role=st["alt"]))
            if not ok:
                left.append(dict(role=st["role"], reason=F.why or "no place that suits")); must += bool(st.get("must"))
                if st.get("must"): fail[st["role"]] = fail.get(st["role"], 0) + 1
        W = F.walk(); narrow = [q for q in W if q["width_m"] < lane - .001]; shut = [q for q in W if q["width_m"] < BODY]
        v = F.score - 1.2 * len(left) - 40 * must - 6 * len(narrow) - 40 * len([q for q in shut if q in narrow]) + .6 * min([q["width_m"] for q in W] or [1])
        if best is None or v > best[0]: best = v, F, left, narrow, must, t
    F = best[1]; F.left, F.narrow, F.must, F.trial, F.total, F.lane, F.fail = best[2], best[3], best[4], best[5], best[0], lane, fail; return F


def layout(F, spec, pieces):
    """Room axes -> world, with the shell of kit pieces, the checks and the cameras."""
    R = F.room; L = O.Layout(pieces, spec["name"], int(spec.get("seed", 1))); ox, oy, oz = R.origin; world = lambda x, y, z=0.: (ox + spin((x, y), R.turn)[0], oy + spin((x, y), R.turn)[1], oz + z); put = lambda k, x, y, z, yaw, group, note="": L.put(k, world(x, y, z), yaw + R.turn, group, note); W, D = R.grid; sh = []; find = lambda k: pieces.find("%04d_%s" % (int(k.split("_")[0]), k.split("_", 1)[1]))
    if R.shell:
        for side, (o, yaw) in {"S": ((0, 0), 0), "E": ((W, 0), 90), "N": ((W, D), 180), "W": ((0, D), 270)}.items():
            u = 0.; g = "wall " + side
            for m in R.shell[side]:
                key, n, _, _, extra = MODULES[m]; at = lambda p: (o[0] + spin((u + p[0], p[1]), yaw)[0], o[1] + spin((u + p[0], p[1]), yaw)[1], p[2] if len(p) > 2 else 0.); sh.append(put(find(key), *at((0, 0, 0)), yaw, g)); names = {}
                for k, where, dy in extra:
                    p = where if not isinstance(where[0], str) else tuple(a + b for a, b in zip(names[where[0]], find(where[0]).links[where[1]][0])); names[k] = p; sh.append(put(find(k), *at(p), yaw + dy, g, "stands open" if dy else ""))
                u += n
        stone = {k: any(m.startswith("stone") for m in R.shell[k]) for k in "SENW"}
        for a, b, x, y, yaw in (("S", "W", 0, 0, 0), ("S", "E", W, 0, 90), ("E", "N", W, D, 180), ("N", "W", 0, D, 270)): sh.append(put(find("226_StoneWall_CornerPier" if stone[a] or stone[b] else "225_CornerPost_3m"), x, y, 0, yaw, "corners"))
        if W % 2 == 0 and D % 2 == 0:
            for i in range(int(W) // 2):
                for j in range(int(D) // 2):
                    q = (i + j) % 2 if spec.get("floor_boards") == "turned" else int(D > W); sh.append(put(find("221_FloorPanel_2m"), 2 * i + 2 * q, 2 * j, 0, 90 * q, "floor")); sh.append(put(find("221_FloorPanel_2m"), 2 * i + 2 * q, 2 * j, 3., 90 * q, "ceiling"))
    L.allow(*sh); made = {}
    for it in F.items: made[it] = put(it.piece, it.x, it.y, it.z, it.yaw, "wall S hung" if it.wall is not None and it.wall.side == "S" and it.z0 > .3 else it.group, it.role.replace("_", " "))
    for it in F.items:
        for k, link, dy in PARTS.get(it.piece.number, ()) if it.piece.role == "primary" else (): p = it.piece.links[link][0] if isinstance(link, str) else link; x, y = it.local(p[0], p[1]); q = put(pieces.find(k), x, y, it.z + p[2], it.yaw + dy, made[it].group, "belongs to " + it.piece.short); L.allow(q, made[it], *[made[b] for b in it.free if b in made]); it.wall and L.allow(q, *sh)
    for a in F.items:
        for b in a.free:
            if b in made: L.allow(made[a], made[b])
        if a.wall or a.group == "light" or a.role in ("rug", "curtain"): [L.allow(made[a], q) for q in sh]
    top = {q["name"]: q for q in F.reach}; low = min([q["width_m"] for q in F.reach] or [0]); must = [r["role"] for r in F.left if any(st.get("must") and st["role"] == r["role"] for st in data("furniture")["presets"][spec["preset"]])]
    L.check("everything the preset must have is in the room", not must, ", ".join(must)); L.check("no piece in a doorway, over a window, in another piece or in a working space", True, "kept by the search; hulls are tested by tools/placement/layout_check.py"); L.check("way from the door to every working space at least %.2f m wide" % F.lane, not F.narrow, "narrowest %.2f m" % low + "".join("; %s %.2f m" % (q["name"], q["width_m"]) for q in F.narrow[:6]))
    sunny = [it for it in F.items if F.T["roles"].get(it.role, {}).get("light") == "-" and F.lit(it)]; L.check("nothing that suffers from light stands in direct sun", not sunny, ", ".join(it.role for it in sunny)); P = lambda q: [list(world(*p)[:2]) for p in q]; r4 = lambda q: [[round(v, 3) for v in p] for p in q]
    for p in R.patches:
        if p["on"] == "floor": L.lines.append(dict(points=P(p["points"] + p["points"][:1]), fill="#f2c25b", colour="#c98f1f", width=.5, text=""))
    for it in F.items:
        for z in it.zones: L.lines.append(dict(points=P(z + z[:1]), colour="#8aa1a8", width=.6, dash="3 3"))
    L.lines.append(dict(points=P([(R.x0, R.y0), (R.x1, R.y0), (R.x1, R.y1), (R.x0, R.y1), (R.x0, R.y0)]), colour="#222", width=2.5))
    for w in R.walls.values():
        for o in w.open: a0, a1 = o["a"] - o["w"] / 2, o["a"] + o["w"] / 2; L.lines.append(dict(points=P([w.at(a0, 0), w.at((a0 + a1) / 2, 0), w.at(a1, 0)]), colour="#a5462f" if o["kind"] == "door" else ("#e09a1f" if o["sun"] else "#4f86a8"), width=6))
    c = lambda x, y, z: [round(v, 3) for v in world(x, y, z)]; mx, my = (R.x0 + R.x1) / 2, (R.y0 + R.y1) / 2; d = R.doors[0]; w = R.walls[d["wall"]]; e = w.at(d["a"], .30); far = max(((R.x0, R.y0), (R.x1, R.y0), (R.x1, R.y1), (R.x0, R.y1)), key=lambda q: math.dist(q, e)); n = max(W, D); back = [R.x0 + .35 if far[0] > mx else R.x1 - .35, R.y0 + .35 if far[1] > my else R.y1 - .35]
    H = [i.foot for i in F.items if i.z + i.piece.hi[2] > 1.45 and i.z < 1.9]          # what blocks the view at eye level
    def open_view(p):
        """How far a person sees from here over a fan of 90 degrees towards the middle of the room."""
        if any(O_in(p, f) for f in H): return -1.
        a = math.atan2(my - p[1], mx - p[0]); t = 0.
        for k in range(-4, 5):
            d = .15
            while d < 6 and not any(O_in((p[0] + d * math.cos(a + k * .19), p[1] + d * math.sin(a + k * .19)), f) for f in H): d += .15
            t += min(d, 1.5) * 2 + d * .3
        return t
    spots = [(R.x0 + u, R.y0 + v) for u in (.4, .9, R.x1 - R.x0 - .9, R.x1 - R.x0 - .4) for v in (.4, .9, R.y1 - R.y0 - .9, R.y1 - R.y0 - .4)]; far = max([p for p in spots if math.dist(p, e[:2]) > .55 * n] or spots, key=lambda p: open_view(p) + .5 * math.dist(p, e[:2]))
    cams = [dict(name="cutaway", eye=c(mx - .1 * n, my - 1.05 * n, 1.25 * n + 1.2), look=c(mx, my - .06 * n, .3), lens=34, hide=["ceiling", "light", "wall S"]), dict(name="from_door", eye=c(e[0], e[1], 1.62), look=c((far[0] + mx) / 2, (far[1] + my) / 2, .95), lens=17, exposure=2.4), dict(name="opposite", eye=c(far[0], far[1], 1.70), look=c(mx + (mx - far[0]) * .4, my + (my - far[1]) * .4, .95), lens=17, exposure=2.4)]
    light = [dict(id=o["id"], wall=o["wall"], direct_sun=o["sun"], outline_on=[dict(on=p["on"], points=r4(P(p["points"]) if p["on"] == "floor" else p["points"])) for p in R.patches if p["window"] == o["id"]]) for o in R.windows + R.doors]
    extra = dict(tool="I_interior_placer", spec=spec, inner_size_m=[round(R.x1 - R.x0, 3), round(R.y1 - R.y0, 3), R.height], narrowest_way_m=low, ways=[dict(to=q["name"], width_m=q["width_m"]) for q in F.reach], left_out=F.left, sun_in_the_room=light, trials_best=F.trial, score=round(F.total, 2),
        walk=dict(start=[c(*w.at(d["a"], .45), 0.)], reach=[dict(name=q["name"], at=c(*q["at"], 0.)) for q in F.reach if q["width_m"] >= BODY]), view=dict(water=None, ground=[dict(points=P([(-.0, -.0), (W, 0), (W, D), (0, D)]), z=oz - (.012 if R.shell and W % 2 == 0 and D % 2 == 0 else 0.), kind="floor")], cameras=cams, lamps=[dict(at=c(it.cx, it.cy, max(it.z0 - .07, .3) if it.role == "lamp" else (it.z0 + it.z1) / 2 + .35), watt=34 if it.role == "lamp" else 9) for it in F.items if it.role in ("lamp", "table_lamp", "bench_lamp")], land_z=oz - .45))
    if hasattr(F, "pupils"): extra["pupils"] = F.pupils
    return L, extra


def plan(F, title):
    """Plan in room axes: 90 px per metre, front wall S below."""
    R = F.room; W, D = R.grid; k, m = 90, 60; X = lambda x: m + x * k; Y = lambda y: m + (D - y) * k; pt = lambda P: " ".join("%.1f,%.1f" % (X(x), Y(y)) for x, y in P); G = {"furniture": "#c9ad84", "goods": "#e3cf8a", "light": "#fff3b0"}
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="11">' % (W * k + 2 * m, D * k + 2 * m + 46), '<rect width="100%" height="100%" fill="#f6f3ec"/>', '<path fill-rule="evenodd" fill="#6f675a" d="M%.1f %.1fh%.1fv%.1fh%.1fzM%.1f %.1fh%.1fv%.1fh%.1fz"/>' % (X(0), Y(D), W * k, D * k, -W * k, X(R.x0), Y(R.y1), (R.x1 - R.x0) * k, (R.y1 - R.y0) * k, -(R.x1 - R.x0) * k)]
    for p in R.patches:
        if p["on"] == "floor": o.append('<polygon points="%s" fill="#f3c04f" fill-opacity=".45"/>' % pt(p["points"]))
    for w in R.walls.values():
        t = R.thick[w.side] or .1
        for q in w.open: o.append('<polygon points="%s" fill="%s"/>' % (pt(w.rect(q["a"] - q["w"] / 2, q["a"] + q["w"] / 2, -t, 0)), "#f6f3ec" if q["kind"] == "door" else ("#f0a92b" if q["sun"] else "#8fb6cf")))
        for p in R.patches:
            if p["on"] == w.side: A = [q[0] for q in p["points"]]; o.append('<polyline points="%s" stroke="#f0a92b" stroke-width="5" fill="none"/>' % pt([w.at(min(A), .02), w.at(max(A), .02)]))
    for it in F.items: o += ['<polygon points="%s" fill="none" stroke="#5f8290" stroke-width=".8" stroke-dasharray="4 3"/>' % pt(z) for z in it.zones]
    for it in sorted(F.items, key=lambda i: (i.role != "rug", i.z1)):
        flat = it.role == "rug"; hung = it.wall is not None and it.z0 > .3; o.append('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="#3a352c" stroke-width="%s"%s><title>%s %s</title></polygon>' % (pt(it.foot), "#b8887a" if flat else G[it.group], ".35" if flat else (".5" if hung else ".95"), .6 if flat else 1.1, ' stroke-dasharray="3 2"' if hung or it.group == "light" else "", it.role, it.piece.name))
    for it in F.items:
        if it.group == "goods" or it.role in ("chair", "stool", "pupil_chair", "curtain"): continue
        a, b = it.local((it.piece.lo[0] + it.piece.hi[0]) / 2, it.piece.lo[1]); n = "%04d %s" % (it.piece.number, it.role.replace("_", " ")); hung = it.wall is not None and it.z0 > .3; y = Y(it.cy) + (4 if not hung else -7); y += 13 if it.role == "rug" or it.group == "light" else 0; o.append('<text x="%.1f" y="%.1f" text-anchor="middle" fill="%s" font-size="%d">%s</text>' % (min(max(X(it.cx), m + 46), X(W) - 46), y, "#7a5a10" if it.group == "light" else "#1d1a14", 9 if hung or it.group == "light" or it.role == "rug" else 11, n))
    v = R.sun; l = math.hypot(v[0], v[1]); cx, cy = X(W) + 26, m + 6; o.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="#d98a12" stroke-width="3" marker-end="url(#a)"/><defs><marker id="a" markerWidth="5" markerHeight="5" refX="2.5" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5z" fill="#d98a12"/></marker></defs><text x="%.1f" y="%.1f" text-anchor="middle" fill="#a5670c">sunlight</text>' % (cx + v[0] / l * 18, cy + 20 - v[1] / l * 18, cx - v[0] / l * 14, cy + 20 + v[1] / l * 14, cx, cy - 8)); b = D * k + 2 * m
    o.append('<path d="M%d %d h%d" stroke="#222" stroke-width="3"/><text x="%d" y="%d">1 m</text><text x="%d" y="%d">%s. Narrowest way %.2f m. Yellow: direct sun. Dashed blue: working space that stays clear. Dashed outline: hangs on the wall or from the ceiling.</text><text x="%d" y="%d">Numbers are ORRA catalog numbers. Not tested in Unreal.</text>' % (m, b, k, m, b - 6, m + k + 14, b + 4, title, min([q["width_m"] for q in F.reach] or [0]), m + k + 14, b + 20)); return "\n".join(o + ["</svg>"]) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec"); p.add_argument("--out"); p.add_argument("--trials", type=int, default=80); a = p.parse_args(); P = Stock()
    with open(a.spec, encoding="utf-8") as f: spec = json.load(f)
    try: F = solve(spec, P, a.trials)
    except SpecError as e: sys.exit("spec error: %s" % e)
    L, extra = layout(F, spec, P); out = a.out or os.path.join(HERE, "examples", spec["name"]); D = L.write(out, {"furniture": "#8d6f4b", "goods": "#c9b36a", "light": "#e8d27a", "floor": "#d9d2c4", "ceiling": "#d9d2c4", "corners": "#6d6d74"}, extra)
    with open(os.path.join(out, "plan.svg"), "w", encoding="utf-8") as f: f.write(plan(F, spec["name"].replace("_", " ")))
    print("%s: %d pieces (%d furniture and goods), inner %.2f x %.2f m, narrowest way %.2f m, %s" % (spec["name"], D["placed"], len(F.items), *extra["inner_size_m"][:2], extra["narrowest_way_m"], "all checks passed" if D["passed"] else "NOT passed: " + "; ".join(c["check"] + " (" + c["text"] + ")" for c in D["checks"] if not c["ok"]))); [print("   left out:", q["role"], "-", q["reason"]) for q in F.left]; sys.exit(0 if D["passed"] else 1)


if __name__ == "__main__": main()
