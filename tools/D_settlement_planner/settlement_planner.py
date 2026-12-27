#!/usr/bin/env python3
"""Tool D: plans a settlement block.   python tools/D_settlement_planner/settlement_planner.py specs/river_quarter.json --out examples/river_quarter

Reads geography (boundary, slope, water, streets, existing buildings) and wishes (districts with a mix of uses, squares, parks, waterworks, land for players),
lays out plots along the streets, puts finished buildings of the catalog on them, furnishes yards and public places and checks the result.
Same spec and seed give the same plan. Plain Python 3. Writes plots.csv, placements.csv (Unreal columns), ground.json, layout.json, plan.svg. Never opens an Unreal project."""
import argparse, csv, heapq, html, json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "placement")); sys.dont_write_bytecode = True
import orra_place as O
from orra_ground import Ground

SUN = (.62, -.55, .42); RISE = SUN[2] / math.hypot(SUN[0], SUN[1]); TO_SUN = (SUN[0] / math.hypot(SUN[0], SUN[1]), SUN[1] / math.hypot(SUN[0], SUN[1])); STREET = .15          # floors lie 0.15 m above the street, as in Batch_005
BUILD = {                                  # whole buildings of the catalog, by use
 "home": (8, 508, 1008, 2508, 509), "hill": (10, 1010, 2510, 510), "shop": (9, 1009, 2509, 509), "service": (13, 513, 1013, 2513, 14, 514, 1014, 2514), "court": (16, 516, 1016, 2516), "terrace": (7, 2507)}
GROUND = {10: (-1.15, .75), 1010: (-1.15, .75), 2510: (-.95, .35), 510: (-.55, 2.55), 14: (-.95, -.95), 514: (-.85, -.85), 1014: (-.95, -.95), 2514: (-.95, -.95)}          # ground at the front and at the back below the floor, from the building specs; all others -0.15
ROOFS = (("0026_CurvedSlateRoof_Bay4m", "2526_CurvedSlateRoof_ScarfedBow4m"), "0026_CurvedSlateRoof_GableEnd")
WATER = (241, 242, 743, 1242, 1741, 2242, 2741, 2742); LAMPS = (261, 1761, 2261, 2761, 755); BIG_TREES = (162, 173, 174, 168, 179, 167); TREES = (166, 663, 667, 668, 673, 674, 679, 1163, 2210, 2710)
YARD = {                                   # number, wish: sun / shade / any, place: back / house / any
 "home": ((201, "sun", "back"), (202, "sun", "any"), (703, "sun", "back"), (2701, "sun", "back"), (1201, "sun", "back"), (217, "shade", "back"), (717, "shade", "back"), (277, "sun", "any"), (1777, "sun", "any"), (166, "sun", "back"), (708, "sun", "any"), (268, "sun", "house"), (771, "sun", "house"), (743, "any", "any"), (273, "sun", "house"), (709, "sun", "back"), (720, "any", "back"), (403, "any", "house"), (212, "any", "any")),
 "terrace": ((201, "sun", "back"), (701, "sun", "any"), (707, "sun", "any"), (717, "shade", "back"), (771, "any", "house"), (708, "sun", "back"), (2768, "sun", "house"), (709, "sun", "back")),
 "shop": ((382, "any", "house"), (1390, "any", "house"), (401, "any", "any"), (419, "any", "house"), (385, "shade", "back"), (1381, "any", "back"), (271, "sun", "any"), (217, "shade", "back"), (274, "sun", "any"), (258, "any", "house")),
 "service": ((401, "any", "any"), (402, "any", "any"), (1381, "any", "house"), (1385, "shade", "house"), (1383, "any", "any"), (325, "sun", "any"), (411, "any", "any"), (1399, "shade", "house"), (1392, "any", "house"), (1401, "any", "any"), (1400, "any", "any"), (382, "any", "any")),
 "court": ((743, "any", "centre"), (173, "sun", "any"), (1771, "sun", "any"), (271, "sun", "any"), (277, "sun", "any"), (1777, "sun", "any"), (268, "sun", "any"), (201, "sun", "back"), (273, "sun", "any"), (1218, "shade", "back"), (258, "any", "house"), (274, "sun", "house"))}
HEDGES = ("0180_WindbreakHedge_2m", "0214_WattleFence", "0213_PaleOrchardFence", "2714_WattleFence_PeeledPatch")
COLOUR = dict(home="#d9b98a", terrace="#cfa071", hill="#c7a35f", shop="#c97b5a", service="#8e8a7c", court="#b58fa0", water="#4d8fae")


class SpecError(ValueError): pass


# ---- plane geometry ----
def inside(p, P):
    c = False
    for i in range(len(P)):
        (x0, y0), (x1, y1) = P[i], P[i - 1]
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0: c = not c
    return c
def seg(p, a, b): u, v = b[0] - a[0], b[1] - a[1]; l = u * u + v * v; t = max(0., min(1., ((p[0] - a[0]) * u + (p[1] - a[1]) * v) / l)) if l else 0.; return math.hypot(p[0] - a[0] - t * u, p[1] - a[1] - t * v)
def cross(a, b, c, d):
    s = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]); return s(a, b, c) * s(a, b, d) < 0 and s(c, d, a) * s(c, d, b) < 0
def box(P): return min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)
def gap(P, Q):
    """Distance of two outlines of any shape, 0 if they meet."""
    if inside(P[0], Q) or inside(Q[0], P): return 0.
    E, F = [(P[i - 1], P[i]) for i in range(len(P))], [(Q[i - 1], Q[i]) for i in range(len(Q))]
    if any(cross(*e, *f) for e in E for f in F): return 0.
    return min(min(seg(p, *f) for p in P for f in F), min(seg(q, *e) for q in Q for e in E))
def area(P): return abs(sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P)))) / 2
def centre(P): return sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)
def far(A, B, d): return A[0] > B[2] + d or B[0] > A[2] + d or A[1] > B[3] + d or B[1] > A[3] + d


class Frame:
    """Along a street front: s runs along it, d leads away from the street. A building placed with .yaw has its front (-Y) towards the street."""
    def __init__(s, o, t): l = math.hypot(*t); s.o, s.t = o, (t[0] / l, t[1] / l); s.n = (-s.t[1], s.t[0]); s.yaw = math.degrees(math.atan2(s.t[1], s.t[0]))
    def at(s, a, d): return s.o[0] + s.t[0] * a + s.n[0] * d, s.o[1] + s.t[1] * a + s.n[1] * d
    def rect(s, a0, a1, d0, d1): return [s.at(a0, d0), s.at(a1, d0), s.at(a1, d1), s.at(a0, d1)]


class Solid:
    def __init__(s, key, x, y, z, yaw, group, note="", scale=1.):
        s.piece, s.x, s.y, s.z, s.yaw, s.group, s.note = key, x, y, z, O.wrap(yaw), group, note; c, q = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); s.R = (c, q); l, h = key.lo, key.hi; s.foot = [s.p(a, b) for a, b in ((l[0], l[1]), (h[0], l[1]), (h[0], h[1]), (l[0], h[1]))]; s.box = box(s.foot); s.z1 = z + h[2]; s.mates = []
    def p(s, a, b): c, q = s.R; return s.x + a * c - b * q, s.y + a * q + b * c


class Town:
    def __init__(s, spec, pieces, folder="."):
        s.spec, s.P = spec, pieces; s.rng = random.Random(int(spec.get("seed", 1))); g = spec.get("ground", {}); s.G = Ground(g, folder); s.edge = [tuple(p) for p in spec["boundary"]]; s.solids, s.plots, s.keep, s.ground, s.notes = [], [], [], [], []
        if len(s.edge) < 3: raise SpecError("the boundary needs at least three corners")
        s.water = [dict(name=w.get("name", "water"), poly=[tuple(p) for p in w["polygon"]], z=float(w.get("z", -1.2))) for w in spec.get("water", [])]; s.areas = [dict(a, poly=[tuple(p) for p in a["polygon"]]) for a in spec.get("areas", [])]; s.districts = [dict(d, poly=[tuple(p) for p in d["polygon"]], done={}) for d in spec.get("districts", [])]; s.roads = []
        for d in s.districts:
            bad = [u for u in d["mix"] if u not in BUILD]
            if bad: raise SpecError("unknown use %s; known: %s" % (bad[0], ", ".join(BUILD)))
        for k in spec.get("streets", []):
            L = [tuple(p) for p in k["line"]]; w = float(k["width"]); S = []
            for a, b in zip(L, L[1:]): f = Frame(a, (b[0] - a[0], b[1] - a[1])); l = math.dist(a, b); S.append((f, l)); s.ground.append(dict(poly=f.rect(0, l, -w / 2, w / 2), kind="paving" if k["kind"] != "path" else "earth", street=k["name"]))
            for p in L[1:-1]: s.ground.append(dict(poly=[(p[0] + w / 2 * math.cos(i * math.pi / 4), p[1] + w / 2 * math.sin(i * math.pi / 4)) for i in range(8)], kind="paving" if k["kind"] != "path" else "earth", street=k["name"]))
            s.roads.append(dict(name=k["name"], kind=k["kind"], w=w, line=L, segs=S))
        if not s.roads: raise SpecError("a settlement needs at least one street")
        s.lanes = [dict(q, box=box(q["poly"])) for q in s.ground]; s.entry = tuple(spec.get("entry", s.roads[0]["line"][0]))
    # ---- ground ----
    def Z0(s, x, y): return s.G.z(x, y)
    def Z(s, x, y):
        """Ground after grading: levelled where a building or yard needs it."""
        for p in s.plots:
            if p.get("pad") is not None and p["box"][0] <= x <= p["box"][2] and p["box"][1] <= y <= p["box"][3] and inside((x, y), p["padded"]): return p["pad"]
        return s.Z0(x, y)
    def lit(s, x, y, h=.6):
        """Does the fixed sun reach this place? Buildings and large trees count as blocks of 0.8 of their height."""
        z = s.Z(x, y) + h
        for q in s.solids:
            H = (q.z1 - q.z) * .8 + q.z - z
            if H < 1.4 or q.group == "light": continue
            r = H / RISE; b = (x + TO_SUN[0] * r, y + TO_SUN[1] * r)
            if far((min(x, b[0]), min(y, b[1]), max(x, b[0]), max(y, b[1])), q.box, 0): continue
            if inside((x, y), q.foot) or any(cross((x, y), b, q.foot[i - 1], q.foot[i]) for i in range(4)): return False
        return True
    # ---- may something be here? ----
    def land(s, P, water=1.5, roads=True, areas=True, plots=True, own=None):
        B = box(P)
        if not all(inside(p, s.edge) for p in P) or any(cross(P[i - 1], P[i], s.edge[j - 1], s.edge[j]) for i in range(len(P)) for j in range(len(s.edge))): return False
        if roads and any(not far(B, q["box"], 0) and gap(P, q["poly"]) < .01 for q in s.lanes): return False
        if any(not far(B, box(w["poly"]), water) and gap(P, w["poly"]) < water for w in s.water): return False
        if areas and any(a is not own and not far(B, box(a["poly"]), 0) and gap(P, a["poly"]) < max(a.get("buffer", .5), .01) for a in s.areas): return False
        return not plots or not any(q is not own and not far(B, q["box"], 0) and gap(P, q["poly"]) < .01 for q in s.plots)
    def clear(s, q, tol=.02, air=.25):
        for o in s.solids:
            if not far(q.box, o.box, air) and not (q.z1 < o.z or o.z1 < q.z) and not O.apart([(a * 1., b * 1.) for a, b in q.foot], o.foot, tol) : return False
            if air and not far(q.box, o.box, air) and gap(q.foot, o.foot) < air: return False
        return not any(not far(q.box, k["box"], 0) and gap(q.foot, k["poly"]) < .01 for k in s.keep)
    def put(s, key, x, y, yaw, group, note="", z=None): q = Solid(key if isinstance(key, O.Piece) else s.P.find(key) if isinstance(key, str) else s.P.first(key), x, y, s.Z(x, y) if z is None else z, yaw, group, note); s.solids.append(q); return q
    def keepout(s, P): s.keep.append(dict(poly=P, box=box(P)))
    # ---- plots ----
    def along(s):
        """Both sides of every street, main streets first."""
        for r in sorted(s.roads, key=lambda r: ("main", "lane", "path").index(r["kind"])):
            if r["kind"] == "path": continue
            for f, l in r["segs"]:
                for side in (1, -1): a = f.at(0, r["w"] / 2) if side > 0 else f.at(l, -r["w"] / 2); yield r, Frame(a, (f.t[0] * side, f.t[1] * side)), l
    def district(s, p): return next((d for d in s.districts if inside(p, d["poly"])), None)
    def busy(s, p): return any(a["use"] == "square" and gap([p, (p[0] + .01, p[1]), (p[0], p[1] + .01)], a["poly"]) < 25 for a in s.areas)
    def uses(s, d, r, p):
        n = sum(d["done"].values()) or 1.; W = sum(d["mix"].values()); wet = any(gap([p, (p[0] + .01, p[1]), (p[0], p[1] + .01)], w["poly"]) < 40 for w in s.water); out = []
        for u, m in d["mix"].items():
            v = m / W - d["done"].get(u, 0) / n + s.rng.uniform(0, .08)
            if u == "shop": v += .18 * s.busy(p) - .10 * (r["kind"] != "main")
            if u == "service": v += .12 * wet - .08 * (r["kind"] == "main")
            out.append((v, u))
        return [u for v, u in sorted(out, reverse=True)]
    def floor(s, f, q, a, d, use):
        """Floor height and pad of a building on this ground, or None if the ground is too uneven."""
        l, h = q.lo, q.hi; u = min(((abs(c[1]), c[0]) for k, (c, v) in getattr(q, "links", {}).items() if "_S_floor0_" in k), default=(0, (l[0] + h[0]) / 2))[1] - l[0]; w = h[0] - l[0]; gf, gb = GROUND.get(getattr(q, "number", 0), (-STREET, -STREET)); zf = [s.Z0(*f.at(a + v, 0)) for v in (0, u, w)]
        if max(zf) - min(zf) > .5 or abs(zf[1] - zf[0]) > .35 or abs(zf[1] - zf[2]) > .35: return None
        back = s.Z0(*f.at(a + w / 2, d + h[1]))
        if use == "hill": z = s.Z0(*f.at(a + u, d + l[1])); return (z - gf, z) if abs(back - z - (gb - gf)) <= .8 else None          # these stand in the slope; only the strip in front of them is level, from the foot of the steps to the front wall
        return (zf[1] - gf, zf[1]) if abs(back - zf[1]) <= 1.1 else None
    def buildings(s):
        for r, f, L in s.along():
            a = 0.; last = []
            while a < L - 4:
                d = s.district(f.at(a + 2, 6)); done = None
                if d:
                    for u in s.uses(d, r, f.at(a, 0)):
                        done = s.terrace(r, f, L, a, d) if u == "terrace" else s.house(r, f, L, a, d, u, last)
                        if done: break
                if done: a = done; last = last[-2:]
                else: a += .5
    def new_plot(s, f, a0, a1, deep, use, r, d, pad, setback, house_back): q = dict(id=len(s.plots) + 1, use=use, street=r["name"], district=d["name"], frame=f, a0=a0, a1=a1, deep=deep, poly=f.rect(a0, a1, 0, deep), pad=pad, setback=setback, back=house_back, items=[]); q["padded"] = f.rect(a0, a1, 0, min(house_back + 1.2, deep)); q["box"] = box(q["poly"]); s.plots.append(q); d["done"][use] = d["done"].get(use, 0) + (a1 - a0); return q
    def house(s, r, f, L, a, d, use, last):
        N = [n for n in BUILD[use] if n not in last]; s.rng.shuffle(N)
        for n in N:
            q = s.P.first(n); w = q.size[0] + 1.2; l, h = q.lo, q.hi
            for back in ((6., 1.2) if use == "service" else (1.8, .9) if use in ("home", "hill") and r["kind"] == "lane" else (.8,)):
                y = back - l[1]; x = a + .6 - l[0]
                for yard in {"court": (12., 10., 8.), "service": (1., .6)}.get(use, (11., 8., 5.5, 4.)):
                    deep = y + h[1] + yard
                    if a + w > L + .01 or not s.land(f.rect(a, a + w, .02, deep)): continue
                    g = s.floor(f, q, x + l[0], y, use)
                    if not g: continue
                    p = s.new_plot(f, a, a + w, deep, use, r, d, g[1], back, y + h[1]); p["padded"] = f.rect(a, a + w, back - .3, y) if use == "hill" else p["padded"]; X, Y = f.at(x, y); b = s.put(q, X, Y, f.yaw, use, "plot %d" % p["id"], g[0]); p["items"].append(b); p["house"] = b; last.append(n); s.doors(p, b); return a + w + (s.rng.uniform(0, 1.) if r["kind"] == "lane" else 0.)
        return None
    def terrace(s, r, f, L, a, d):
        """Row of one-storey houses with a slate attic, 4 m each, closed by brick gables."""
        most = s.rng.choice((4, 5, 6))
        for n in range(most, 1, -1):
            for yard in (9., 7., 5.):
                deep = .9 + .63 + 8.5 + yard; w = 4. * n + .7
                if a + w > L + .01 or not s.land(f.rect(a, a + w, .02, deep)): continue
                q = s.P.first(7); g = s.floor(f, type("Row", (), dict(lo=(0, 0, 0), hi=(4. * n, 8., 3.))), a + .35, 1.53, "terrace")
                if not g: continue
                row = []
                for i in range(n):
                    a0, a1 = a + .35 + 4 * i, a + .35 + 4 * i + 4; p = s.new_plot(f, a0 - (.35 if i == 0 else 0), a1 + (.35 if i == n - 1 else 0), deep, "terrace", r, d, g[1], .9, 1.53 + 8.48); X, Y = f.at(a0, 1.53); b = s.put(s.rng.choice(BUILD["terrace"]), X, Y, f.yaw, "terrace", "plot %d" % p["id"], g[0]); p["items"].append(b); p["house"] = b; s.doors(p, b); row.append(b); row.append(s.put(s.rng.choice(ROOFS[0]), X, Y, f.yaw, "terrace", "roof of plot %d" % p["id"], g[0] + 3.))
                X, Y = f.at(a + .35, 1.53); row.append(s.put(ROOFS[1], X, Y, f.yaw, "terrace", "gable", g[0] + 3.)); X, Y = f.at(a + .35 + 4 * n, 1.53 + 8.); row.append(s.put(ROOFS[1], X, Y, f.yaw + 180, "terrace", "gable", g[0] + 3.))
                for b in row: b.mates = row
                return a + w
        return None
    def doors(s, p, b):
        """Front doors, back doors, and the strips in front of them that stay free."""
        f = p["frame"]; p["front"], p["rear"] = [], []
        for k, (c, v) in b.piece.links.items():
            if "_floor0_" not in k or abs(v[2]) > .5: continue
            x, y = b.p(c[0], c[1]); c_, s_ = b.R; dx, dy = v[0] * c_ - v[1] * s_, v[0] * s_ + v[1] * c_; w = 1.6 if "double" in k or "arch" in k else .8; run = 2.2 if dx * f.n[0] + dy * f.n[1] > -.5 else 0
            u = (x - f.o[0]) * f.t[0] + (y - f.o[1]) * f.t[1]; e = (x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1]
            if run: P = [(x - dy * w, y + dx * w), (x + dy * w, y - dx * w), (x + dy * w + dx * run, y - dx * w + dy * run), (x - dy * w + dx * run, y + dx * w + dy * run)]; p["rear"].append((x, y))
            else: P = f.rect(u - w, u + w, -.6, e); p["front"].append(dict(name=k, door=(x, y), street=f.at(u, -.3), z=b.z))
            s.keepout(P)
        if not p["front"]: u = (p["a0"] + p["a1"]) / 2; p["front"].append(dict(name="front", door=f.at(u, p["setback"]), street=f.at(u, -.3), z=b.z))
    # ---- water points ----
    def nodes(s):
        N, E = [], {}
        for k, r in enumerate(s.roads):
            for (f, l) in r["segs"]:
                n = max(int(l // 2), 1); first = len(N)
                for i in range(n + 1): N.append((*f.at(l * i / n, 0), k)); E.setdefault(len(N) - 1, [])
                for i in range(first, len(N) - 1): w = math.dist(N[i][:2], N[i + 1][:2]); E[i].append((i + 1, w)); E[i + 1].append((i, w))
                if first and N[first - 1][2] == k and math.dist(N[first - 1][:2], N[first][:2]) < .1: E[first].append((first - 1, 0.)); E[first - 1].append((first, 0.))
        for i, a in enumerate(N):
            for j in range(i): b = N[j]; w = math.dist(a[:2], b[:2]); a[2] != b[2] and w < 2.6 and (E[i].append((j, w)), E[j].append((i, w)))
        s.N, s.E = N, E
    def near(s, p): i = min(range(len(s.N)), key=lambda i: math.dist(s.N[i][:2], p)); return i, math.dist(s.N[i][:2], p)
    def ways(s, starts):
        D = {}; H = [(d, i) for i, d in starts]; heapq.heapify(H)
        while H:
            d, i = heapq.heappop(H)
            if i in D: continue
            D[i] = d; [heapq.heappush(H, (d + w, j)) for j, w in s.E[i] if j not in D]
        return D
    def water_points(s):
        """Greedy: a pump or fountain in a niche of 4 m wherever a stretch of street would be too far from water."""
        R = float(s.spec.get("rules", {}).get("water_point_m", 60)); s.points = [dict(at=centre(a["poly"]), source=a["name"]) for a in s.areas if a["use"] in ("square",)]; k = 0; street = [i for i, n in enumerate(s.N) if s.roads[n[2]]["kind"] != "path" and s.district((n[0], n[1])) or any(s.district(f) for f in [(n[0] + dx, n[1] + dy) for dx in (-9, 9) for dy in (-9, 9)])]
        cover = s.ways([s.near(p["at"]) for p in s.points]) if s.points else {}
        spots = []
        for r, f, L in s.along():
            a = 1.
            while a + 4 < L:
                if s.land(f.rect(a, a + 4., .02, 3.6)): spots.append((r, f, a, s.near(f.at(a + 2, 0))))
                a += 3.
        while spots:
            open_ = {i for i in street if cover.get(i, 1e9) > R * .8}
            if not open_: break
            best = max(spots, key=lambda q: sum(1 for i, d in s.ways([q[3]]).items() if i in open_ and d <= R * .8)); r, f, a, n = best; gain = sum(1 for i, d in s.ways([n]).items() if i in open_ and d <= R * .8)
            if gain < 10: break                                          # 20 m of street more, or it is not worth a pump
            L_ = s.land(f.rect(a, a + 4., .02, 3.6)); spots.remove(best)
            if not L_: continue
            q = s.P.first(WATER[k % len(WATER)]); d = s.district(f.at(a + 2, 5)) or dict(name="", done={}); x, y = f.at(a + 2 - (q.lo[0] + q.hi[0]) / 2, .45 - q.lo[1]); p = s.new_plot(f, a, a + 4., 3.6, "water", r, dict(name=d["name"], done={}), None, 0, 3.); p["front"] = []; p["items"].append(s.put(q, x, y, f.yaw, "water point", "plot %d" % p["id"], s.Z0(*f.at(a + 2, 0)))); s.points.append(dict(at=f.at(a + 2, 0), source="plot %d" % p["id"])); k += 1; cover = s.ways([s.near(p["at"]) for p in s.points]); spots = [q for q in spots if s.land(q[1].rect(q[2], q[2] + 4., .02, 3.6))]
        s.cover = s.ways([s.near(p["at"]) for p in s.points]) if s.points else {}; s.reach = R
    # ---- furnishing ----
    def scatter(s, poly, key, group, wish="any", bias=None, tries=40, yaws=(0, 90, 180, 270), base=0., edge=.3, note="", air=.25, turn=None):
        """Best of some random places inside an outline."""
        q = s.P.first(key) if isinstance(key, int) else s.P.find(key); B = box(poly); best = None
        for _ in range(tries):
            x, y = s.rng.uniform(B[0], B[2]), s.rng.uniform(B[1], B[3])
            if not inside((x, y), poly): continue
            yaw = base + s.rng.choice(yaws) if turn is None else turn(x, y); c = Solid(q, x, y, s.Z(x, y), yaw, group, note); mx, my = centre(c.foot); c = Solid(q, 2 * x - mx, 2 * y - my, s.Z(x, y), yaw, group, note)
            if not all(inside(p, poly) for p in c.foot) or min(seg(p, poly[i - 1], poly[i]) for p in c.foot for i in range(len(poly))) < edge or not s.clear(c, air=air): continue
            Zs = [s.Z(*p) for p in c.foot]
            if max(Zs) - min(Zs) > .35: continue
            c = Solid(q, c.x, c.y, min(Zs), yaw, group, note); v = s.rng.uniform(0, .4) + (bias(x, y) if bias else 0)
            if wish != "any": v += 1.5 * (s.lit(x, y) == (wish == "sun")) - .8
            if best is None or v > best[0]: best = v, c
        if best: s.solids.append(best[1]); return best[1]
    def yards(s):
        s.dark = 0
        for p in s.plots:
            if p["use"] == "water" or "house" not in p: continue
            f = p["frame"]; d0, d1 = (p["back"], p["deep"]) if p["use"] != "service" or p["setback"] < 4 else (.3, p["setback"]); Y = f.rect(p["a0"], p["a1"], d0, d1); p["yard"] = Y; M = [f.at(p["a0"] + (p["a1"] - p["a0"]) * u, d0 + (d1 - d0) * v) for u in (.2, .5, .8) for v in (.2, .5, .8)]; p["sun"] = sum(s.lit(*m) for m in M) / 9.; W = list(YARD.get(p["use"] if p["use"] != "hill" else "home")); s.rng.shuffle(W); n = {"home": 5, "hill": 4, "terrace": 2, "shop": 4, "service": 4, "court": 8}[p["use"]]; got = 0; s.dark += p["sun"] == 0; along = lambda x, y: (x - f.o[0]) * f.n[0] + (y - f.o[1]) * f.n[1]
            if p["use"] == "court": W.sort(key=lambda w: w[0] not in (743, 173, 1771))
            for k, wish, place in W:
                if got >= n: break
                if wish == "sun" and p["sun"] < .12 and k not in (268, 271, 771, 274, 273): continue          # nothing that must grow or dry goes into a yard without sun
                bias = {"back": lambda x, y: .8 * (along(x, y) - d0) / (d1 - d0), "house": lambda x, y: -.8 * (along(x, y) - d0) / (d1 - d0), "centre": lambda x, y: -.2 * math.dist((x, y), centre(Y)), "any": None}[place]; c = s.scatter(Y, k, "yard", wish, bias, 24, base=f.yaw, note="plot %d" % p["id"]); got += c is not None
                if c: p["items"].append(c)
        lines = []
        for p in s.plots:
            if "yard" not in p or p["use"] == "service": continue
            f = p["frame"]; key = HEDGES[(p["id"] * 7 + int(s.spec.get("seed", 1))) % len(HEDGES)] if p["use"] != "terrace" else HEDGES[2]; q = s.P.find(key); a0, a1 = p["a0"], p["a1"]; w = q.hi[0] - q.lo[0]; m = (q.lo[0] + q.hi[0]) / 2
            for A, B in ((f.at(a0, p["deep"] - .15), f.at(a1, p["deep"] - .15)), (f.at(a0, p["back"] + .3), f.at(a0, p["deep"] - .5)), (f.at(a1, p["deep"] - .5), f.at(a1, p["back"] + .3))):
                l = math.dist(A, B); n = int((l + .1) // 2.); g = Frame(A, (B[0] - A[0], B[1] - A[1])); off = (l - 2. * n) / 2
                for i in range(n):
                    x, y = g.at(off + 2 * i + 1 - m, 0); c = Solid(q, x, y, min(s.Z(*g.at(off + 2 * i + .1, 0)), s.Z(*g.at(off + 2 * i + 1.9, 0))), g.yaw, "fence", "plot %d" % p["id"])
                    if any(math.dist((c.x, c.y), o) < 1.0 for o in lines) or any(o.group != "fence" and not far(c.box, o.box, 0) and not O.apart(c.foot, o.foot, .02) for o in s.solids) or any(not far(c.box, k["box"], 0) and gap(c.foot, k["poly"]) < .01 for k in s.keep) or any(o.group == "fence" and not far(c.box, o.box, 0) and not O.apart(c.foot, o.foot, .22) for o in s.solids): continue
                    lines.append((c.x, c.y)); s.solids.append(c); c.fence = True; p["items"].append(c)
    def leftover(s):
        """Trees and a few seats on land in the districts that no plot took."""
        for d in s.districts:
            B = box(d["poly"]); n = int(area(d["poly"]) / 260)
            for i in range(n * 3):
                x, y = s.rng.uniform(B[0], B[2]), s.rng.uniform(B[1], B[3]); q = s.P.first(s.rng.choice((268, 2268) if i % 5 == 4 else TREES + BIG_TREES[3:])); c = Solid(q, x, y, 0, s.rng.randrange(0, 360, 15), "park" if i % 5 == 4 else "tree", "open ground")
                if not inside((x, y), d["poly"]) or not s.land(c.foot, .8) or not s.clear(c, air=.5): continue
                Zs = [s.Z(*p) for p in c.foot]
                if max(Zs) - min(Zs) < .5: s.solids.append(Solid(q, x, y, min(Zs), c.yaw, c.group, c.note))
    def places(s):
        """Squares, parks, waterworks, land for players, land that is taken."""
        for a in s.areas:
            P, u = a["poly"], a["use"]; f = Frame(P[0], (P[1][0] - P[0][0], P[1][1] - P[0][1])); m = centre(P); s.ground.append(dict(poly=P, kind={"square": "paving", "park": "grass", "waterworks": "earth"}.get(u, "grass"), area=a["name"])); face = lambda x, y: math.degrees(math.atan2(m[1] - y, m[0] - x)) + 90
            if u == "square":
                hall = a.get("hall", True) and s.scatter(P, s.rng.choice((20, 520, 1020, 2520)), "square", "any", lambda x, y: -.1 * math.dist((x, y), m), 160, base=f.yaw, edge=3.); fountain = s.scatter(P, s.rng.choice((1272, 241, 1741)), "square", "any", lambda x, y: -.05 * math.dist((x, y), m), 120, base=f.yaw, edge=2., air=2.)
                if fountain: next(q for q in s.points if q["source"] == a["name"])["at"] = centre(fountain.foot); fountain.note = "public water"
                for k, n in ((1261, 1), (1280, 1), (1780, 1), (268, 4), (1268, 2), (1273, 3), (1376, 0), (1378, 2), (379, 2), (404, 2), (878, 2), (1275, 1), (1258, 1)):
                    for _ in range(n):
                        if k == 1780 and any(q.piece.number == 1280 for q in s.solids): continue
                        s.scatter(P, k, "square", "sun" if k in (268, 1268, 1273) else "any", (lambda x, y: -.12 * min(seg((x, y), P[i - 1], P[i]) for i in range(len(P)))) if k in (268, 1268, 1273, 1275, 1258) else None, 50, base=f.yaw, edge=1.0, air=1.3, turn=face if k in (268, 1268) else None)
            elif u == "park":
                for _ in range(max(2, int(area(P) / 130))): s.scatter(P, s.rng.choice(BIG_TREES), "tree", "any", None, 40, range(0, 360, 15), edge=.4, air=.6)
                for k, n in ((1270, 1), (1202, 1), (268, 4), (2269, 1), (1167, 0), (241, 0), (757, 0), (1274, 2), (702, 1), (271, 2)):
                    for _ in range(n): s.scatter(P, k, "park", "sun", None, 50, base=f.yaw, edge=.8, air=.9, turn=face if k == 268 else None)
                for _ in range(int(area(P) / 60)): s.scatter(P, s.rng.choice(TREES), "tree", "sun", None, 30, range(0, 360, 15), edge=.4, air=.4)
            elif u == "waterworks":
                for k in (1246, 1245, 260, 253, 1742, 1249, 325, 1400): s.scatter(P, k, "waterworks", "any", None, 120, base=f.yaw, edge=1., air=1.6)
            elif u == "player":
                n = 0
                for i in range(len(P)):
                    A, B = P[i], P[(i + 1) % len(P)]; l = math.dist(A, B); k = max(1, round(l / 12)); g = Frame(A, (B[0] - A[0], B[1] - A[1])); inward = 1 if inside(g.at(l / 2, .5), P) else -1
                    for j in range(k):
                        x, y = g.at(l * j / k + .6, .6 * inward); q = s.P.first(498); c = Solid(q, x, y, s.Z(x, y), g.yaw + (0 if inward > 0 else 180), "player land", "corner post of the player land")
                        if s.clear(c): s.solids.append(c); n += 1
                a["cells"] = s.cells(P, f)
            s.keepout(P) if u in ("player", "existing") else None
    def cells(s, P, f):
        """Free building squares of 4 x 4 m on the kit grid, 2 m away from the border."""
        best = []; l = [((p[0] - f.o[0]) * f.t[0] + (p[1] - f.o[1]) * f.t[1], (p[0] - f.o[0]) * f.n[0] + (p[1] - f.o[1]) * f.n[1]) for p in P]; B = box(l)
        for i in range(8):                   # the grid may start anywhere; the start that gives most squares wins
            for j in range(8):
                out = []; a = B[0] + i * .5
                while a + 4 <= B[2]:
                    d = B[1] + j * .5
                    while d + 4 <= B[3]:
                        R = f.rect(a, a + 4, d, d + 4); Zs = [s.Z(*p) for p in R]
                        if all(inside(p, P) for p in R) and min(seg(p, P[k - 1], P[k]) for p in R for k in range(len(P))) >= 1.99 and max(Zs) - min(Zs) < .6: out.append(R)
                        d += 4.
                    a += 4.
                if len(out) > len(best): best = out
        return best
    def lamps(s):
        """Lamps on the street edge, twice as many where the houses keep the sun out for ever."""
        k = 0
        for r in s.roads:
            if r["kind"] == "path": continue
            side = 1; wait = 6.
            for f, l in r["segs"]:
                a = 3.
                while a < l - 2:
                    x, y = f.at(a, 0); shade = not s.lit(x, y, 1.); wait += 1.
                    if wait >= (13. if shade else 24.):
                        for e in (side, -side):
                            q = s.P.first(LAMPS[k % len(LAMPS)]); X, Y = f.at(a, e * (r["w"] / 2 - .38)); c = Solid(q, X, Y, s.Z(X, Y), f.yaw + (0 if e > 0 else 180), "light", r["name"]); other = [g for g in s.lanes if g["street"] != r["name"]]
                            if s.clear(c, air=.3) and not any(gap(c.foot, g["poly"]) < 1. for g in other) and all(math.dist((X, Y), d["street"]) > 1.6 for p in s.plots for d in p.get("front", [])) and s.land(c.foot, .5, roads=False, plots=False): s.solids.append(c); wait = 0.; side = -e; k += 1; break
                    a += 1.
    def existing(s):
        for e in s.spec.get("existing", []):
            q = s.P.find(e["piece"]); x, y = e["at"]; b = s.put(q, x, y, float(e.get("yaw", 0)), "existing", "already there", s.Z0(x, y) + float(e.get("floor", STREET))); m = float(e.get("buffer", 2.)); X = box(b.foot); s.areas.append(dict(name=e.get("name", q.short), use="existing", civic=e.get("civic", True), poly=[(X[0] - m, X[1] - m), (X[2] + m, X[1] - m), (X[2] + m, X[3] + m), (X[0] - m, X[3] + m)], buffer=0.))
    def build(s): s.existing(); s.nodes(); s.water_points(); s.places(); s.buildings(); s.yards(); s.lamps(); s.leftover(); return s
    # ---- result ----
    def checks(s, L):
        H = [p for p in s.plots if "house" in p]; bad = [(a["id"], b["id"]) for i, a in enumerate(s.plots) for b in s.plots[i + 1:] if not far(a["box"], b["box"], 0) and gap(a["poly"], b["poly"]) < .001 and not O.apart(a["poly"], b["poly"], .005)]; L.check("plots do not overlap", not bad, str(bad[:5]) if bad else "%d plots" % len(s.plots))
        out = [p["id"] for p in s.plots if not all(inside(q, s.edge) for q in p["poly"]) or any(gap(p["poly"], w["poly"]) < 1. for w in s.water)]; L.check("plots stay inside the boundary and off the water", not out, str(out) if out else "")
        on = [(p["id"], a["name"]) for p in s.plots for a in s.areas if gap(p["poly"], a["poly"]) < .005]; L.check("plots stay off squares, parks, player land and existing buildings", not on, str(on[:5]) if on else "%d areas" % len(s.areas))
        far_ = []; s.start = s.ways([s.near(s.entry)])
        for p in H:
            i, d = s.near(p["front"][0]["street"]); p["water_m"] = round(d + s.cover.get(i, 9e9), 1) if s.cover else None; p["entry_m"] = round(d + s.start.get(i, 9e9), 1)
            if p["water_m"] is None or p["water_m"] > s.reach: far_.append((p["id"], p["water_m"]))
        L.check("every front door has a public water point within %g m on foot" % s.reach, not far_, ", ".join("plot %d: %s m" % q for q in far_[:8]) if far_ else "farthest %.0f m" % max([p["water_m"] for p in H] or [0])); cut = [p["id"] for p in H if p["entry_m"] > 1e8]; L.check("every front door is connected to the entry by streets", not cut, str(cut) if cut else "farthest %.0f m" % max([p["entry_m"] for p in H] or [0]))
        steps = [p["id"] for p in H if p["pad"] is not None and p["house"].piece.number not in GROUND and not (-.05 <= p["front"][0]["z"] - s.Z0(*p["front"][0]["street"]) <= .40)]; L.check("ground floors lie at most 0.4 m above the street in front (raised granaries and hill houses have their own steps)", not steps, str(steps) if steps else ""); bank = max([abs(s.Z0(*q) - p["pad"]) for p in H if p["pad"] is not None for q in p["padded"]] or [0]); L.check("no building ground is cut or filled by more than 1.6 m", bank <= 1.6, "largest %.2f m" % bank); pl = [a for a in s.areas if a["use"] == "player"]
        inn = [q.piece.name for a in pl for q in s.solids if q.group != "player land" and not far(q.box, box(a["poly"]), 0) and gap(q.foot, a["poly"]) < .01]; L.check("land for players is empty except for its corner posts", not inn, ", ".join(inn[:5]) if inn else ", ".join("%s: %.0f m2, %d building squares" % (a["name"], area(a["poly"]), len(a["cells"])) for a in pl)); near = [(a["name"], b["name"], round(gap(a["poly"], b["poly"]), 1)) for a in pl for b in s.areas if b["use"] == "existing" and b.get("civic") and gap(a["poly"], b["poly"]) < float(s.spec.get("rules", {}).get("player_to_civic_m", 8))]
        if pl: L.check("land for players keeps %g m away from civic buildings" % float(s.spec.get("rules", {}).get("player_to_civic_m", 8)), not near, str(near) if near else "")
        for d in s.districts:
            n = sum(d["done"].values()) or 1; W = sum(d["mix"].values()); t = ", ".join("%s %.0f %% (wish %.0f %%)" % (u, 100 * d["done"].get(u, 0) / n, 100 * m / W) for u, m in d["mix"].items()); L.check("district %s got every use it asked for" % d["name"], all(d["done"].get(u) for u, m in d["mix"].items() if m > 0), t + " of the street front")
    def layout(s):
        L = O.Layout(s.P, s.spec["name"], int(s.spec.get("seed", 1))); made = {}
        for q in s.solids: made[id(q)] = L.put(q.piece, (q.x, q.y, q.z), q.yaw, q.group, q.note)
        for q in s.solids:
            for b in q.mates: q is not b and L.allow(made[id(q)], made[id(b)])
        F = [q for q in s.solids if q.group == "fence"]
        for i, a in enumerate(F):
            for b in F[i + 1:]: not far(a.box, b.box, .1) and L.allow(made[id(a)], made[id(b)])
        s.checks(L); return L
    def surface(s, step=.5, margin=24.):
        """Heights and surface kinds on a grid, for the pictures, the walking test and as a mask for the landscape."""
        B = box(s.edge); x0, y0 = math.floor(B[0] - margin), math.floor(B[1] - margin); nx, ny = int((B[2] + margin - x0) / step) + 1, int((B[3] + margin - y0) / step) + 1; K = [["g"] * (nx - 1) for _ in range(ny - 1)]; code = dict(paving="p", earth="e", grass="g", floor="f")
        def fill(P, c):
            b = box(P)
            for j in range(max(int((b[1] - y0) / step), 0), min(int((b[3] - y0) / step) + 1, ny - 1)):
                for i in range(max(int((b[0] - x0) / step), 0), min(int((b[2] - x0) / step) + 1, nx - 1)):
                    if inside((x0 + (i + .5) * step, y0 + (j + .5) * step), P): K[j][i] = c
        for p in s.plots:
            if "yard" in p: fill(p["poly"], {"service": "e", "court": "p", "shop": "p"}.get(p["use"], "g")); p["use"] not in ("court", "shop") and fill(p["frame"].rect(p["a0"], p["a1"], 0, p["setback"]), "p" if p["use"] == "terrace" else "e")
            else: fill(p["poly"], "p")
        for g in sorted(s.ground, key=lambda g: g["kind"] == "paving"): fill(g["poly"], code[g["kind"]])
        Zs = []; low = min([w["z"] for w in s.water] or [0])
        for j in range(ny):
            row = []
            for i in range(nx):
                x, y = x0 + i * step, y0 + j * step; z = s.Z(x, y)
                for w in s.water:
                    d = min(seg((x, y), w["poly"][k - 1], w["poly"][k]) for k in range(len(w["poly"]))); z = min(z, w["z"] + .5 - .9 * min(d, 2.4)) if inside((x, y), w["poly"]) else min(z, w["z"] + .5 + .9 * d)
                row.append(round(z, 2))
            Zs.append(row)
        return dict(schema="orra-ground/1", x0=x0, y0=y0, step=step, nx=nx, ny=ny, kinds=dict(p="paving", e="earth", g="grass", f="floor"), kind=["".join(r) for r in K], z=Zs)


class Stock(O.Pieces):
    def __init__(s, **k): super().__init__(**k); s.main = {p.number: p for p in s.values() if p.role == "primary" and p.number}
    def first(s, n): return s.main[int(n)]


def plan(T, L, title):
    B = box(T.edge); m = 34; k = min(9., 1500 / (B[2] - B[0])); X = lambda x: m + (x - B[0]) * k; Y = lambda y: m + (B[3] - y) * k; pt = lambda P: " ".join("%.1f,%.1f" % (X(p[0]), Y(p[1])) for p in P); W, H = (B[2] - B[0]) * k + 2 * m, (B[3] - B[1]) * k + 2 * m
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %.0f" font-family="sans-serif" font-size="11">' % (W, H + 62), '<defs><clipPath id="c"><rect width="%.0f" height="%.0f"/></clipPath>' % (W, H) + '<pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V8" stroke="#777" stroke-width="1.4"/></pattern><pattern id="v" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M6 3V9M3 6H9" stroke="#4d7a4a" stroke-width="1"/></pattern></defs><rect width="100%" height="100%" fill="#f6f3ec"/><g clip-path="url(#c)">', '<polygon points="%s" fill="#e9ecd9" stroke="#7a7466" stroke-width="1.5" stroke-dasharray="7 4"/>' % pt(T.edge)]
    for w in T.water: o.append('<polygon points="%s" fill="#a9cbdc" stroke="#4d8fae"/>' % pt(w["poly"]))
    for a in T.areas: o.append('<polygon points="%s" fill="%s" stroke="#6b6b5e" stroke-width=".8"/>' % (pt(a["poly"]), {"square": "#e4d8c0", "park": "#bcd3a4", "waterworks": "#c8d5d8", "player": "url(#v)", "existing": "url(#h)"}[a["use"]]))
    for g in T.lanes: o.append('<polygon points="%s" fill="#ded3bf"/>' % pt(g["poly"]))
    for p in T.plots: o.append('<polygon points="%s" fill="%s" fill-opacity=".35" stroke="#5a5245" stroke-width=".7"/>' % (pt(p["poly"]), COLOUR[p["use"]]))
    for q in sorted(T.solids, key=lambda q: q.z1):
        if q.group == "light": o.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="#f2c230" stroke="#6b5310" stroke-width=".7"/>' % (X(q.x), Y(q.y))); continue
        c = COLOUR.get(q.group, {"tree": "#7ea86a", "park": "#a7b98b", "yard": "#b9ad93", "fence": "#6f7f58", "square": "#b99b6e", "waterworks": "#6f97a8", "existing": "#77736a", "water point": "#2f7ea6", "player land": "#3f6d3c"}.get(q.group, "#aaa")); o.append('<polygon points="%s" fill="%s" fill-opacity="%s" stroke="#3a352c" stroke-width=".5"><title>%s %s</title></polygon>' % (pt(q.foot), c, ".6" if q.group == "tree" else ".95", html.escape(q.piece.name), html.escape(q.note)))
    for p in T.points: o.append('<circle cx="%.1f" cy="%.1f" r="7" fill="none" stroke="#1f6f9a" stroke-width="2"/>' % (X(p["at"][0]), Y(p["at"][1])))
    for p in T.plots:
        if "house" in p: c = centre(p["house"].foot); o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="9" fill="#1d1a14">%d</text>' % (X(c[0]), Y(c[1]) + 3, p["id"]))
    for r in T.roads: f, l = max(r["segs"], key=lambda q: q[1]); x, y = f.at(l / 2, 0); w = -f.yaw; w = w + 180 if not -90 <= O.wrap(w) <= 90 else w; o.append('<text transform="translate(%.1f %.1f) rotate(%.1f)" text-anchor="middle" fill="#5a4a30" font-size="12">%s</text>' % (X(x), Y(y) + 3, w, html.escape(r["name"])))
    for a in T.areas: c = centre(a["poly"]); o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="12" font-weight="bold" fill="#23331f" stroke="#f6f3ec" stroke-width="3" paint-order="stroke">%s</text>' % (X(c[0]), Y(c[1]), html.escape(a["name"])))
    v = TO_SUN; cx, cy = W - 30, 34; o.append('</g><path d="M%.1f %.1fL%.1f %.1f" stroke="#d98a12" stroke-width="3" marker-end="url(#a)"/><defs><marker id="a" markerWidth="5" markerHeight="5" refX="2.5" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5z" fill="#d98a12"/></marker></defs><text x="%.1f" y="%.1f" text-anchor="middle" fill="#a5670c">sunlight</text>' % (cx + v[0] * 16, cy - v[1] * 16, cx - v[0] * 14, cy + v[1] * 14, cx - 8, cy - 20)); x = m; o.append('<path d="M%d %.0f h%.0f" stroke="#222" stroke-width="3"/><text x="%d" y="%.0f">20 m</text>' % (m, H + 14, 20 * k, m, H + 8)); x += 20 * k + 24
    for n, t in (("home", "house"), ("terrace", "terrace"), ("shop", "shop"), ("court", "flats with a court"), ("service", "store or workshop"), ("hill", "hill house")): o.append('<rect x="%.0f" y="%.0f" width="11" height="11" fill="%s" stroke="#3a352c"/><text x="%.0f" y="%.0f">%s</text>' % (x, H + 5, COLOUR[n], x + 15, H + 15, t)); x += 30 + 6.2 * len(t)
    o.append('<text x="%d" y="%.0f">%s. Blue rings: public water. Yellow dots: lamps. Hatched: existing buildings. Crosses: land for players. Numbers: plots in plots.csv. Not tested in Unreal.</text>' % (m, H + 38, html.escape(title))); return "\n".join(o + ["</svg>"]) + "\n"


def write(T, L, out):
    G = T.surface(); C = L.checks; n = {}; [n.__setitem__(p["use"], n.get(p["use"], 0) + 1) for p in T.plots]; H = [p for p in T.plots if "house" in p]; B = box(T.edge); c = centre(T.edge); r = max(B[2] - B[0], B[3] - B[1]); z = T.Z0(*c); look = T.spec.get("cameras"); f, l = T.roads[0]["segs"][0]; e = f.at(3, 0); t = f.at(min(l, 40), 0)
    cams = look or [dict(name="overview", eye=[c[0] - .30 * r, c[1] - .95 * r, z + .62 * r], look=[c[0], c[1], z], lens=34), dict(name="street", eye=[*e, T.Z0(*e) + 1.65], look=[*t, T.Z0(*t) + 2.2], lens=24)]
    extra = dict(tool="D_settlement_planner", spec=T.spec, plots=len(T.plots), uses=n, yards_without_sun=T.dark, water_points=[dict(source=p["source"], at_m=[round(v, 2) for v in p["at"]]) for p in T.points], player_land=[dict(name=a["name"], area_m2=round(area(a["poly"])), building_squares_4m=[[[round(v, 2) for v in p] for p in R] for R in a["cells"]]) for a in T.areas if a["use"] == "player"],
        walk=dict(cell=.25, start=[[*T.entry, T.Z(*T.entry)]], reach=[dict(name="plot %d %s" % (p["id"], d["name"]), at=[round(v, 3) for v in (*d["street"], T.Z0(*d["street"]))]) for p in H for d in p["front"][:1]]), view=dict(ground_file="ground.json", water=min([w["z"] for w in T.water]) if T.water else None, bed=min([w["z"] for w in T.water]) - 2.4 if T.water else None, land_z=min(min(q) for q in G["z"]) - .05, cameras=cams))
    D = L.write(out, {}, extra)
    with open(os.path.join(out, "ground.json"), "w", encoding="utf-8") as h: json.dump(G, h, separators=(",", ":"))
    with open(os.path.join(out, "plan.svg"), "w", encoding="utf-8") as h: h.write(plan(T, L, T.spec["name"].replace("_", " ")))
    u = lambda v: round(v * 100, 1)
    with open(os.path.join(out, "plots.csv"), "w", newline="", encoding="utf-8") as h:
        w = csv.writer(h); w.writerow("plot use district street area_m2 building ue_door_x_cm ue_door_y_cm ue_floor_z_cm ue_pad_z_cm deepest_cut_m highest_fill_m yard_sun_share walk_to_water_m walk_to_entry_m ue_corners_cm".split())
        for p in T.plots:
            d = p["front"][0] if p.get("front") else None; cut = [T.Z0(*q) - p["pad"] for q in p["padded"]] if p.get("pad") is not None else [0]; b = p.get("house") or p["items"][0]; w.writerow([p["id"], p["use"], p["district"], p["street"], round(area(p["poly"]), 1), b.piece.name, *((u(d["door"][0]), u(-d["door"][1]), u(d["z"])) if d else ("", "", "")), u(p["pad"]) if p.get("pad") is not None else "", round(max(max(cut), 0), 2), round(max(-min(cut), 0), 2), round(p["sun"], 2) if "sun" in p else "", p.get("water_m", ""), p.get("entry_m", ""), " ".join("%g/%g" % (u(x), u(-y)) for x, y in p["poly"])])
    return D


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec"); p.add_argument("--out"); a = p.parse_args()
    with open(a.spec, encoding="utf-8") as f: spec = json.load(f)
    try: T = Town(spec, Stock(), os.path.dirname(os.path.abspath(a.spec))).build()
    except SpecError as e: sys.exit("spec error: %s" % e)
    L = T.layout(); D = write(T, L, a.out or os.path.join(HERE, "examples", spec["name"])); print("%s: %d plots, %d pieces, %.1f million triangles, %s" % (spec["name"], len(T.plots), D["placed"], D["triangles"] / 1e6, "all checks passed" if D["passed"] else "NOT passed")); [print("  ", "ok  " if c["ok"] else "FAIL", c["check"], "-", c["text"]) for c in D["checks"]]; sys.exit(0 if D["passed"] else 1)


if __name__ == "__main__": main()
