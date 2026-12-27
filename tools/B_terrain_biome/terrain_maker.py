#!/usr/bin/env python3
"""Terrain and biome generator: from a short description to height tiles, masks, water, routes and placements.

    python tools/B_terrain_biome/terrain_maker.py tools/B_terrain_biome/specs/river_settlement.json --out OUTPUT
    python tools/B_terrain_biome/terrain_maker.py --check OUTPUT          reads the written files again and tests them

Needs Python 3 and numpy (Pillow only for the plan picture). Same spec and seed, same files. Nothing here touches an Unreal project."""
import argparse, csv, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "placement"), os.path.join(os.path.dirname(HERE), "F_foliage_scatter")]; sys.dont_write_bytecode = True
import numpy as np
import terrain_core as T, orra_place as O, orra_ground as G

LAYERS = dict(grass=("M_BM_GrassSoil", 2.), earth=("M_BM_EarthPacked", 2.), field=("M_BM_SoilTilled", 2.), sand=("M_BM_WetSand", 2.), shingle=("M_BM_CoastalShingle", 2.), silt=("M_BM_SiltDark", 1.), rock=("M_BM_ShoreRock", 4.), path=("M_BM_GravelCompacted", 2.), paving=("M_BM_FlagstonePathLarge", 4.))
COLOUR = dict(grass=(92, 104, 52), earth=(98, 78, 54), field=(84, 58, 42), sand=(176, 160, 128), shingle=(140, 134, 126), silt=(66, 62, 50), rock=(150, 146, 136), path=(166, 144, 112), paving=(158, 152, 140))
KINDS = dict(paving="paving", earth="earth", grass="grass", floor="earth", mud="silt", forest="earth", bed="silt")
BIOMES = ["none", "coast", "river", "woodland", "meadow", "hillside", "field", "settlement"]; CODE = dict(coast="c", river="r", woodland="w", meadow="m", hillside="h")
DAMP = dict(coast=.22, hillside=.12, woodland=.52, meadow=.40, river=.55, field=.35, settlement=.3, none=.2)
LAYER_NO = {k: i for i, k in enumerate(LAYERS)}; ROOT = os.path.dirname(os.path.dirname(HERE))
SLOPES = [("flat", 5), ("gentle", 15), ("steep", 30), ("very steep", 45), ("cliff", 90)]
QUADS = (63, 126, 252, 504, 1008, 2016, 4032)          # samples - 1 of the landscape sizes that Unreal's documentation recommends
MOST = dict(tree=8, shrub=6, log=4, rock=8)             # different species per site: every mesh more is memory
SPACE = dict(tree=5., shrub=4., log=11., rock=9.)


class SpecError(ValueError): pass


def contours(X, Y, V, level):
    """Lines of equal height, high ground on their left. Each is an array of points."""
    U = V >= level; m = U[:-1, :-1].astype(int) + U[:-1, 1:] + U[1:, :-1] + U[1:, 1:]; to, at = {}, {}; st = X[0, 1] - X[0, 0]
    for j, i in zip(*np.nonzero((m > 0) & (m < 4))):
        c = [(j, i), (j, i + 1), (j + 1, i + 1), (j + 1, i)]; up = [bool(U[q]) for q in c]; ev = []
        if min(V[q] for q in c) < -1e8: continue
        for a, b, ua, ub in zip(c, c[1:] + c[:1], up, up[1:] + up[:1]):
            if ua != ub: k = (min(a, b), max(a, b)); w = (level - V[k[0]]) / (V[k[1]] - V[k[0]]); at[k] = (X[k[0]] + w * (X[k[1]] - X[k[0]]), Y[k[0]] + w * (Y[k[1]] - Y[k[0]])); ev.append((k, ub))
        for n, (k, rising) in enumerate(ev):
            if rising: to[ev[(n + 1) % len(ev)][0]] = k                    # the ground is high from here to the next event; the line closes that corner
    out, done = [], set(); first = [k for k in sorted(to) if k not in set(to.values())] + sorted(to)
    for k in first:
        L = []
        while k in to and k not in done: done.add(k); L.append(at[k]); k = to[k]
        if len(L) > 1: out.append(np.array(L + [at[k]] if k in at else L))
    return out


class Terrain:
    def __init__(s, spec):
        s.spec, s.seed = spec, int(spec.get("seed", 1)); q = spec["site"]; s.tiles = tuple(q.get("tiles", (2, 2))); s.quads = int(q.get("quads_per_tile", 504)); s.step = float(q.get("sample_m", .5)); s.zs = float(q.get("z_scale", 50)); s.sea = spec.get("sea_m")
        if s.quads not in QUADS: raise SpecError("quads_per_tile must be one of %s" % (QUADS,))
        s.nx, s.ny = s.tiles[0] * s.quads + 1, s.tiles[1] * s.quads + 1; w, h = (s.nx - 1) * s.step, (s.ny - 1) * s.step; s.x0, s.y0 = q.get("south_west_m", (-w / 2, -h / 2)); s.box = (s.x0, s.y0, s.x0 + w, s.y0 + h); s.X, s.Y = np.meshgrid(s.x0 + np.arange(s.nx) * s.step, s.y0 + np.arange(s.ny) * s.step)
        s.checks, s.notes, s.roads, s.rivers, s.cliffs, s.walls = [], [], [], [], [], []; s.free = np.zeros(s.X.shape, bool); s.field = np.zeros(s.X.shape); s.paint = np.full(s.X.shape, -1, np.int8); s.sets = []; s.fields = []; s.keep = np.zeros(s.X.shape); s.P = O.Pieces(); s.L = O.Layout(s.P, spec["name"], s.seed)
    def check(s, name, ok, text=""): s.checks.append(dict(check=name, ok=bool(ok), text=text))
    def at(s, x, y, Z=None): return T.sample(s.Z if Z is None else Z, s.x0, s.y0, s.step, x, y)

    # ---- the land ----
    def land(s):
        """The big forms, on a grid of 1 m; then the weather."""
        k = max(1, int(round(1. / s.step))); X, Y = s.X[::k, ::k], s.Y[::k, ::k]; Z = np.zeros(X.shape); s.k = k
        for i, f in enumerate(s.spec["land"]):
            seed = s.seed * 100 + i
            if "plane" in f: a = f["plane"]; Z = Z + a.get("z", 0) + X * a.get("slope", (0, 0))[0] + Y * a.get("slope", (0, 0))[1]
            elif "coast" in f:                                                     # a line with the land on its left; profile: [distance from the line, height]
                L = T.curve(f["coast"], 6.); d, side, _ = T.to_line(X, Y, L); d = np.where(side > 0, d, -d) + f.get("ragged", 6.) * T.fractal(X, Y, 45., seed, 4); s.coast = L; Q = np.array(f["profile"], float); Z = Z + np.interp(d, Q[:, 0], Q[:, 1])
            elif "hill" in f: a = f["hill"]; dx, dy = X - a["at"][0], Y - a["at"][1]; t = math.radians(a.get("turn", 0)); r = a["r"] if isinstance(a["r"], list) else [a["r"]] * 2; u, v = (dx * math.cos(t) + dy * math.sin(t)) / r[0], (dy * math.cos(t) - dx * math.sin(t)) / r[1]; Z = Z + a["h"] * T.smooth(1 - np.sqrt(u * u + v * v))
            elif "ridge" in f: a = f["ridge"]; d, _, _ = T.to_line(X, Y, T.curve(a["line"], 6.)); Z = Z + a["h"] * T.smooth(1 - d / a["width"])
            elif "valley" in f: a = f["valley"]; d, _, _ = T.to_line(X, Y, T.curve(a["line"], 6.)); d = d + a.get("ragged", 8.) * T.fractal(X, Y, 60., seed, 3); f0 = a.get("floor", 0.); Z = Z - a["depth"] * (1 - T.smooth((d - f0) / (a["width"] - f0)))
            elif "noise" in f: a = f["noise"]; n = T.fractal(X, Y, a["size"], seed, a.get("octaves", 5), a.get("gain", .42), a.get("ridged", False)); n = n * T.smooth((Z - (s.sea or 0) + .5) / 4.) if a.get("dry_land_only") else n; Z = Z + a["h"] * n
            else: raise SpecError("unknown kind of land: %s" % list(f))
        w = s.spec.get("weather", {}); hard = np.zeros(Z.shape)
        for a in w.get("hard", []): hard = np.maximum(hard, a.get("by", 1.) * T.smooth(T.region(X, Y, a["polygon"]) / a.get("blend", 15.)))
        s.Z1 = Z; Z, laid, run = T.weather(Z, 1., float(w.get("strength", .4)), hard if w.get("hard") else None, None if s.sea is None else s.sea - .3); s.laid, s.run, s.Z = (np.clip(T.finer(q, k), lo, hi) if k > 1 else q for q, lo, hi in ((laid, -99, 99), (run, 0, 1), (Z, -999, 999)))
        a = s.spec.get("detail", {}); s.Z = s.Z + a.get("h", .10) * T.fractal(s.X, s.Y, a.get("size", 7.), s.seed + 7, 4, .55)
    def level(s, dist, z, blend, W=None):
        """Bring the land to the height z where dist <= 0 and back to itself over `blend` metres."""
        t = T.smooth(dist / np.maximum(blend, 1e-6)); s.Z = z * (1 - t) + s.Z * t; s.keep = np.maximum(s.keep, (dist <= .5).astype(float)) if W else s.keep
    def edge_blend(s, P, b):
        """Width of the transition around a polygon: one number, or one for every edge (small = a hard edge such as a quay)."""
        if not isinstance(b, list): return float(b)
        if len(b) != len(P): raise SpecError("blend needs one number for every edge of the polygon")
        a = w = 0.
        for v, p, q in zip(b, P, P[1:] + P[:1]): d, _, _ = T.to_line(s.X, s.Y, [p, q]); k = 1 / (d + .05) ** 2; a = a + v * k; w = w + k
        return a / w
    def flats(s):
        for f in s.spec.get("flats", []):
            d = -T.region(s.X, s.Y, f["polygon"]); m = d <= 0; z = f.get("z"); z = float(s.Z[m].mean()) if z is None else z; c = s.X[m].mean(), s.Y[m].mean(); g = f.get("fall", (0, 0)); f["z_m"] = round(z, 3); s.level(d, z + (s.X - c[0]) * g[0] + (s.Y - c[1]) * g[1] + f.get("rough", .02) * T.fractal(s.X, s.Y, 6., s.seed + 31, 3), s.edge_blend(f["polygon"], f.get("blend", 14.)), f.get("clear", True))
    def includes(s):
        """The result of another tool (settlement, harbour) with the ground it was made for."""
        for q in s.spec.get("include", []):
            with open(os.path.join(ROOT, q["layout"]), encoding="utf-8") as f: D = json.load(f)
            at, yaw = q["at"], math.radians(q.get("yaw", 0.)); c, k = math.cos(yaw), math.sin(yaw); out = lambda p: [at[0] + p[0] * c - p[1] * k, at[1] + p[0] * k + p[1] * c]; u, v = (s.X - at[0]) * c + (s.Y - at[1]) * k, -(s.X - at[0]) * k + (s.Y - at[1]) * c; gf = os.path.join(ROOT, os.path.dirname(q["layout"]), "ground.json")
            for a in q["areas"]:
                if a.get("only_paint"): s.paint[T.region(s.X, s.Y, [out(p) for p in a["polygon"]]) >= 0] = LAYER_NO[KINDS[a["kind"]]]; continue
                P = [out(p) for p in a["polygon"]]; d = -T.region(s.X, s.Y, P); z = at[2] + a.get("z", 0.); kind = None
                if a.get("heights"):
                    with open(gf, encoding="utf-8") as f: g = json.load(f)
                    Z = np.array(g["z"], float); z = at[2] + T.sample(Z, g["x0"], g["y0"], g["step"], np.clip(u, *a.get("x", (-1e9, 1e9))), np.clip(v, *a.get("y", (-1e9, 1e9)))) + a.get("lift", 0.); kind = [list(n) for n in g["kind"]]
                    K = np.array(kind); names = {q_: KINDS[n] for q_, n in g["kinds"].items()}; i, j = np.clip(((u - g["x0"]) / g["step"]).astype(int), 0, K.shape[1] - 1), np.clip(((v - g["y0"]) / g["step"]).astype(int), 0, K.shape[0] - 1); G_ = K[j, i]
                    for q_, n in names.items(): m = (d <= 0) & (G_ == q_); s.paint[m] = LAYER_NO[n]
                elif a.get("kind"): s.paint[d <= 0] = LAYER_NO[KINDS[a["kind"]]]
                s.level(d, z, s.edge_blend(P, a.get("blend", 24.)), a.get("clear", True)); s.sets.append(dict(name=D["name"], polygon=P))
            for w in D["placements"]: p = out((w["x_m"], w["y_m"])); s.L.put(w["asset"], (p[0], p[1], w["z_m"] + at[2]), w["yaw_deg"] + q.get("yaw", 0.), "set " + w["group"], "", w["pitch_deg"], w["roll_deg"], w["scale"])
    def rivers_(s, first=False):
        """Twice: first the valley land is raised above the river, then, after building ground is levelled, the bed and its banks are cut."""
        s.rivers = []; no = np.full(s.X.shape, 1e9); up, low, rim, bed, e0 = -no, no.copy(), -no, no.copy(), no.copy()
        for r in s.spec.get("rivers", []):
            L, t = T.even(T.curve(r["line"], 3.), 2.); a, b = r["from"], r.get("to")
            if "into" in r:                                                       # a side stream ends in the middle of the other one, at its level
                q = next((q for q in s.rivers if q["name"] == r["into"]), None)
                if q is None: raise SpecError("%s flows into %s, which has to stand before it in the spec" % (r["name"], r["into"]))
                k = int(((q["line"] - L[-1]) ** 2).sum(1).argmin()); b = float(q["z"][k]); m = min(6, len(L) - 1); w = T.smooth(np.arange(m + 1) / m)[:, None]; L[-m - 1:] += w * (q["line"][k] - L[-1]); L, t = T.even(L, 2.)
            z = np.interp(t, [q[0] * t[-1] for q in r["levels"]], [q[1] for q in r["levels"]]) if "levels" in r else a + (b - a) * t / t[-1]
            half, deep, bank = r["width"] / 2, r.get("depth", 1.), r.get("bank", .3); d, side, along = T.to_line(s.X, s.Y, L); q = 1 + .10 * T.noise(along, side * 0, 23., s.seed + 41); e = d - half * q; lv = np.interp(along, t, z); s.wavy = q
            g = lv - deep * (1 - T.smooth((e + half) / half) ** 2) - .05; bed = np.where(e < 0, np.minimum(bed, lv + (g - lv) * np.clip(-e / .7, 0, 1)), bed)
            rm = lv + np.minimum(.12, .3 * np.maximum(e, 0)); flat = r.get("meadow", 0.); low = np.minimum(low, rm + bank * np.maximum(e - .4 - flat, 0) + np.minimum(np.maximum(e, 0), flat + .4) * .035); rim = np.where(e < 7, np.maximum(rim, rm), rim)
            up = np.maximum(up, rm + .012 * np.maximum(e, 0) - .15 * np.maximum(e - 70, 0)); e0 = np.minimum(e0, e); s.rivers.append(dict(name=r["name"], line=L, t=t, z=z, half=half, dist=e, level=lv, depth=deep, into=r.get("into")))
        if not s.rivers: return
        land = (s.Z + up + np.sqrt((s.Z - up) ** 2 + .3 * np.minimum(np.maximum(e0, 0), 6) + 1e-9)) / 2 if first else s.Z; s.Z = np.where(e0 < 0, bed, np.maximum(np.minimum(land, low), np.minimum(rim, low)))          # no steeper than the bank, and nowhere lower than the water next to it
    def cliffs_(s):
        for c in s.spec.get("cliffs", []):
            n = len(c["pieces"]); L, t = T.even(T.curve(c["line"], 1.), .25); pts = [L[0, :2]]; i = 0                         # points at equal straight distances: the pieces are 8 m long
            for name in c["pieces"]:
                l = s.P.find(name); l = math.dist(l.links["start"][0], l.links["end"][0])
                while i < len(L) - 1 and math.dist(L[i, :2], pts[-1]) < l: i += 1
                u = L[i, :2] - pts[-1]; pts.append(pts[-1] + u / np.sqrt((u * u).sum()) * l)
            pts = np.array(pts); K = T.to_line(s.X, s.Y, np.concatenate([[pts[0] - (pts[1] - pts[0]) * 40], pts, [pts[-1] + (pts[-1] - pts[-2]) * 40]])); d = np.where(K[1] > 0, K[0], -K[0]); a = K[2] - math.dist(pts[0], pts[1]) * 40; end = np.maximum(np.maximum(-a, a - sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))), 0.)          # metres beyond the first or last piece
            z, h = float(c["z"]), float(c.get("height", 6.)); fade = 1 - T.smooth(end / c.get("ends", 45.)); fade = fade * (1 - T.smooth((d - c.get("top", 12.)) / c.get("back", 45.))); wide = 1.1 + 1.1 * end; up = h * T.smooth((d - 1.1 + .25 * np.minimum(end, 10)) / wide) * fade
            near = 1 - T.smooth((np.abs(d - 2.) - c.get("shelf", 7.)) / 16.); near = near * fade; s.Z = s.Z * (1 - near) + z * near + up; s.keep = np.maximum(s.keep, ((np.abs(d - 1) < 3.4) & (end <= 0)).astype(float)); s.free |= (np.abs(d - 2) < 3.5) & (end < 14)
            prev = None
            for name, p, q in zip(c["pieces"], pts, pts[1:]):
                P = s.P.find(name); yaw = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])); y0 = P.links["start"][0][1]; k = math.radians(yaw); it = s.L.put(P, (p[0] + y0 * math.sin(k), p[1] - y0 * math.cos(k), z - P.links["start"][0][2]), yaw, "cliff"); prev and s.L.allow(prev, it); prev = it
            for m in c.get("foot", []): s.beside(m, pts, z)
            s.cliffs.append(dict(points=pts, z=z, height=h))
    def beside(s, m, pts, z):
        """A piece at the foot of a cliff: {"piece", "along": metres from the start, "out": metres in front of it, "yaw"}."""
        L, t = T.even(pts, .5); x, y = np.interp(m["along"], t, L[:, 0]), np.interp(m["along"], t, L[:, 1]); j = min(int(m["along"] / .5), len(L) - 2); u = L[j + 1] - L[j]; yaw = math.degrees(math.atan2(u[1], u[0])); k = math.radians(yaw); o = m.get("out", 0.); s.L.put(m["piece"], (x + o * math.sin(k), y - o * math.cos(k), z + m.get("lift", 0.)), yaw + m.get("yaw", 0.), "cliff foot")
    def terraces_(s):
        for f in s.spec.get("terraces", []):
            H = T.blur(s.Z, 60) if f.get("follow", True) else s.Z; r, z0, n = float(f["rise"]), float(f["z"]), int(f["steps"]); gx, gy = T.gradient(H, s.step); g = np.maximum(np.sqrt(gx * gx + gy * gy), .02); ins = T.region(s.X, s.Y, f["polygon"]); mix = T.smooth(ins / f.get("blend", 5.) + 1); lv = [z0 + i * r for i in range(n + 1)]; tilt = .12
            k = np.clip(np.floor((H - z0) / r), 0, n - 1); Z = np.where((H >= z0) & (H < lv[n]), z0 + k * r + tilt * (H - z0 - k * r), H)                       # the beds: nearly level
            for i in range(1, n + 1): d = (H - lv[i]) / g; lo = lv[i - 1] + tilt * r; Z = np.where(np.abs(d) < .7, lo + (lv[i] - lo) * np.clip((d + .15) / .45, 0, 1), Z)          # the step, hidden in the wall
            s.Z = Z * mix + s.Z * (1 - mix); s.field = np.maximum(s.field, (ins > 1.) & (H > z0) & (H < lv[n])); s.free |= (ins > 0) & (H > z0 - .5) & (H < lv[n] + .5); name = f.get("wall", "0113_LowRetainingWall_A"); P = s.P.find(name); l = math.dist(P.links["start"][0], P.links["end"][0]); gaps = [np.array(q, float) for q in f.get("openings", [])]
            for i in range(1, n + 1):
                for C in contours(s.X[::2, ::2], s.Y[::2, ::2], np.where(ins > 0, H, -1e9)[::2, ::2], lv[i]):
                    C, t = T.even(C, .5); C = C[2:-2] if len(C) > 14 else []; j = 0; prev = None
                    if len(C) == 0: continue
                    for _ in range(3): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
                    C, t = T.even(C, .1); u = np.gradient(C, axis=0); u /= np.sqrt((u ** 2).sum(1))[:, None]; C = C + .3 * np.stack([u[:, 1], -u[:, 0]], 1)          # the pivot line of the walls: 0.3 m downhill of the step
                    p = C[0]; far = f.get("opening_m", 3.2) / 2 + l / 2
                    while True:
                        k = j; ok = False
                        while k < len(C) and math.dist(C[k], p) < l: k += 1
                        if k >= len(C): break
                        q = p + (C[k] - p) * (l / math.dist(C[k], p)); m = (p + q) / 2; M_ = np.array([[m[0]]]), np.array([[m[1]]])                 # each piece begins where the last one ends
                        if any(T.to_line(*M_, g_)[0][0, 0] < far for g_ in gaps) or T.region(*M_, f["polygon"])[0, 0] < l * .6: prev = None; p, j = q, max(j, k - 2); continue
                        it = s.L.put(P, (p[0], p[1], lv[i] - f.get("wall_top", P.hi[2]) + .06), math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), "terrace wall"); prev and s.L.allow(prev, it); prev = it; p, j = q, max(j, k - 2)          # its face looks downhill: high ground on the left of the line
            s.fields.append(dict(H=H, g=g, ins=ins, levels=lv, spec=f, gaps=gaps))
    def crops(s):
        """Rows of finished crop pieces along the beds, in the parts of a terrace field that ask for them."""
        n = 0
        for f in s.fields:
            H, g = f["H"], f["g"]; lv = f["levels"]; gx, gy = T.gradient(H, s.step)
            for q in f["spec"].get("crops", []):
                for i in range(1, len(lv) - 1):
                    k = q["kinds"][(i - 1) % len(q["kinds"])]; p = s.P.find(k["piece"]); l = k.get("length", round(p.hi[0] - p.lo[0], 1)); c0 = [(a + b) / 2 for a, b in zip(p.lo, p.hi)]
                    for C in contours(s.X[::2, ::2], s.Y[::2, ::2], np.where(f["ins"] > 0, H, -1e9)[::2, ::2], lv[i]):
                        C, t = T.even(C, .5)
                        if len(C) < 14: continue
                        for _ in range(12): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
                        for m in range(40):
                            d = k.get("first", 1.5) + m * k["row"]; U, tt = T.even(np.stack([C[:, 0] + d * s.at(C[:, 0], C[:, 1], gx) / s.at(C[:, 0], C[:, 1], g), C[:, 1] + d * s.at(C[:, 0], C[:, 1], gy) / s.at(C[:, 0], C[:, 1], g)], 1), .1); w = int(round(l / .1)); done = 0
                            for j in range(w // 2, len(U) - w // 2 - 1, w):
                                x, y = U[j]; a, b = U[j - w // 2], U[j + w // 2]; h, slope = float(s.at(x, y, H)), float(s.at(x, y, g))
                                if not (lv[i] + .8 * slope < h < lv[i + 1] - k.get("last", 1.1) * slope) or T.region(np.array([[x]]), np.array([[y]]), q["polygon"])[0, 0] < 0 or any(T.to_line(np.array([[x]]), np.array([[y]]), o)[0][0, 0] < f["spec"].get("opening_m", 3.2) / 2 + l / 2 for o in f["gaps"]): continue
                                yaw = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); u = math.radians(yaw); s.L.put(p, (x - c0[0] * math.cos(u) + c0[1] * math.sin(u), y - c0[0] * math.sin(u) - c0[1] * math.cos(u), float(s.at(x, y))), yaw, "crop"); n += 1; done += 1
        if n: s.counts["crop"] = n
    def roads_(s):
        for r in s.spec.get("roads", []):
            half, grade = r["width"] / 2, r["grade"]; k = 8
            if "line" in r: P = r["line"]
            else:
                Zc = T.blur(s.Z, 8)[::k, ::k]; shut = np.zeros(Zc.shape, bool); pts = [r["from"]] + r.get("via", []) + [r["to"]]
                for v in s.rivers: shut |= v["dist"][::k, ::k] < 3.
                if s.sea is not None: shut |= Zc < s.sea + .8
                shut |= T.blur(s.free.astype(float), 3)[::k, ::k] > .02; P = []
                for i, (a, b) in enumerate(zip(pts, pts[1:])):
                    for p in (a, b): m = (np.abs(s.X[::k, ::k] - p[0]) < 9) & (np.abs(s.Y[::k, ::k] - p[1]) < 9); shut[m] = False
                    W = T.route(Zc, s.x0, s.y0, k * s.step, a[:2], b[:2], grade * .8, shut); P += [tuple(q) for q in W[:-1:4]] if len(W) > 8 else W[:-1]
                    if len(W) > 8 and math.dist(P[-1], W[-1]) < 12: P.pop()
                P.append(tuple(pts[-1][:2]))
            L, t = T.even(T.curve([q[:2] for q in P], 1.5), 1.)
            for q in s.roads:                                                    # an end close to another road moves onto it
                for j in (0, len(L) - 1): e = ((q["line"] - L[j]) ** 2).sum(1); L[j] = q["line"][e.argmin()] if e.min() < 9. else L[j]
            for _ in range(int(r.get("round", 12))): L[1:-1] = (L[:-2] + 2 * L[1:-1] + L[2:]) / 4
            L, _ = T.even(L, 1.); t = np.concatenate([[0.], np.cumsum(np.sqrt(((L[1:] - L[:-1]) ** 2).sum(1)))]); d0 = s.at(L[:, 0], L[:, 1], T.blur(s.Z, 10)); fix = {}
            for p in [r.get("from"), r.get("to")] + r.get("via", []) + [q for q in r.get("line", []) if len(q) > 2]:
                if p is not None and len(p) > 2: fix[int(np.argmin((L[:, 0] - p[0]) ** 2 + (L[:, 1] - p[1]) ** 2))] = float(p[2])
            for q in s.roads:                                                    # a road that starts or ends on another one meets it at its height
                for j in (0, len(L) - 1):
                    e = ((q["line"] - L[j]) ** 2).sum(1); m = int(e.argmin())
                    if e[m] < 9. and j not in fix: fix[j] = float(q["z"][m])
                e = ((L[:, None] - q["line"][None]) ** 2).sum(2)                 # and as long as it lies on the other one it has the other's surface
                for j in np.nonzero(e.min(1) < (q["half"] + .9) ** 2)[0]: fix.setdefault(int(j), float(q["z"][e[j].argmin()]))
            for f in s.spec.get("flats", []) + s.sets:                              # on building ground the road keeps to the ground: ramps begin outside
                a = T.region(L[None, :, 0], L[None, :, 1], f["polygon"])[0]
                for j in np.nonzero(a > 2.)[0]: fix.setdefault(int(j), float(d0[j]))
            z = T.gentle(d0, t, grade * .9, fix, r.get("fill", .35))
            for _ in range(8): z2 = z.copy(); z2[1:-1] = (z[:-2] + 2 * z[1:-1] + z[2:]) / 4; [z2.__setitem__(j, v) for j, v in fix.items()]; z = z2
            d, side, along = T.to_line(s.X, s.Y, L); zr = np.interp(along, t, z); over = np.maximum((s.X - L[0, 0]) * (L[0, 0] - L[2, 0]) + (s.Y - L[0, 1]) * (L[0, 1] - L[2, 1]), 0) / math.dist(L[0], L[2]), np.maximum((s.X - L[-1, 0]) * (L[-1, 0] - L[-3, 0]) + (s.Y - L[-1, 1]) * (L[-1, 1] - L[-3, 1]), 0) / math.dist(L[-1], L[-3]); over = np.where(along <= 0, over[0], 0) + np.where(along >= t[-1] - 1e-6, over[1], 0); e = np.maximum(d - half - .4, over); ins = e <= 0;          # a road ends square
            cut = r.get("bank", .55) * np.maximum(e, 0) * np.minimum(1., .35 + np.maximum(e, 0) / 3.)
            Z = np.clip(s.Z, zr - cut, zr + cut); Z = np.where(ins, zr - .015 * np.minimum(d, half), Z)
            for v in s.rivers: Z = np.where(ins, Z, s.Z + (Z - s.Z) * np.clip(v["dist"] / min(4.5, max(1.5, min(float(s.at(*L[j], v["dist"])) for j in (0, -1)) - .3)), 0, 1))          # the river keeps its bed; the end of a bridge road slopes down to the water
            s.Z = Z; s.keep = np.maximum(s.keep, (e < .6).astype(float)); s.roads.append(dict(name=r["name"], line=L, t=t, z=z, half=half, dist=np.maximum(d - half, over), kind=r.get("kind", "path"), grade=grade, wear=r.get("wear", 1.), surface=zr - .015 * np.minimum(d, half)))
        for v in reversed(s.roads): s.Z = np.where(v["dist"] <= .4, v["surface"], s.Z)          # where two roads meet, the one named first has the last word

    # ---- what covers it ----
    def cover(s):
        X, Y, st = s.X, s.Y, s.step; s.H = np.clip(np.round(s.Z * 12800. / s.zs) + 32768, 0, 65535).astype(np.uint16); s.Z = (s.H.astype(float) - 32768) * s.zs / 12800.          # from here on only what is written to the file
        gx, gy = T.gradient(T.blur(s.Z), st); s.rise = np.sqrt(gx * gx + gy * gy); s.gx, s.gy = gx, gy; s.slope = np.degrees(np.arctan(s.rise)); s.zone = np.searchsorted([q[1] for q in SLOPES][:-1], s.slope).astype(np.uint8)
        n1, n2 = T.fractal(X, Y, 14., s.seed + 51, 4), T.fractal(X, Y, 38., s.seed + 52, 3); s.under = np.zeros(X.shape); s.level_ = np.full(X.shape, np.nan)
        if s.sea is not None: s.under = np.maximum(0, s.sea - s.Z); s.level_[s.Z < s.sea] = s.sea
        near = np.full(X.shape, 99.)
        for r in s.rivers: m = r["dist"] < 0; s.under = np.where(m, np.maximum(s.under, r["level"] - s.Z), s.under); s.level_[m & (s.Z < r["level"])] = r["level"][m & (s.Z < r["level"])]; near = np.minimum(near, np.maximum(r["dist"], 0))
        over = s.Z - s.sea if s.sea is not None else np.full(X.shape, 99.); hollow = T.blur(s.Z[::4, ::4], 12); hollow = np.clip((T.finer(hollow, 4) if (s.nx - 1) % 4 == 0 and (s.ny - 1) % 4 == 0 else T.blur(s.Z, 60)) - s.Z, -2, 2)
        s.biome = np.zeros(X.shape, np.uint8); wob = 6 * n1 + 26 * n2
        for b in reversed(s.spec["biomes"]):
            if b["biome"] not in BIOMES: raise SpecError("biomes must be some of " + ", ".join(BIOMES))
            m = np.ones(X.shape, bool) if "polygon" not in b else T.region(X, Y, b["polygon"]) + wob > 0
            if "above_sea" in b: m &= (over > b["above_sea"][0]) & (over < b["above_sea"][1] + n1)
            if "near_river" in b: m &= near < b["near_river"] + 3 * n1
            s.biome[m] = BIOMES.index(b["biome"])
        s.biome[s.under > .5] = BIOMES.index("river") if s.sea is None else 0; damp = np.array([DAMP[b] for b in BIOMES])[s.biome]
        s.wet = np.clip(damp + .20 * hollow + .30 * s.run + .10 * n2 - np.maximum(0, s.slope - 8) / 90, .02, .95); s.wet = np.maximum(s.wet, np.clip(1.02 - np.minimum(np.maximum(near, 0), 99) / 9., 0, 1) * (near < 9)); s.wet = np.where(s.under > 0, 1 + s.under, s.wet); s.wet = np.where((s.sea is not None) & (over > 0) & (over < 1.2), np.maximum(s.wet, 1 - over / 1.6), s.wet)
        k = s.k; Z2 = s.Z[::k * 2, ::k * 2]; X2, Y2 = X[::k * 2, ::k * 2], Y[::k * 2, ::k * 2]; sh = np.zeros(Z2.shape); d = 3.                 # the sun never moves here: which ground lies in the shade of the land
        while d < 260: z = T.sample(s.Z, s.x0, s.y0, st, X2 + G.TO_SUN[0] * d, Y2 + G.TO_SUN[1] * d); out = (X2 + G.TO_SUN[0] * d < s.box[0]) | (X2 + G.TO_SUN[0] * d > s.box[2]) | (Y2 + G.TO_SUN[1] * d < s.box[1]) | (Y2 + G.TO_SUN[1] * d > s.box[3]); sh = np.maximum(sh, np.where(out, 0, T.smooth((z - Z2 - G.RISE * d) / (.4 + .02 * d)))); d *= 1.12
        s.sun = 1 - np.clip(T.finer(sh, k * 2), 0, 1); W = {q: np.zeros(X.shape) for q in LAYERS}; W["grass"][:] = 1.
        def lay(name, a):
            a = np.clip(a, 0, 1)
            for q in W: W[q] *= 1 - a
            W[name] += a
        B = lambda *n: np.isin(s.biome, [BIOMES.index(q) for q in n]); soft = lambda m: T.blur(m.astype(float), 6)
        lay("earth", soft(B("woodland")) * T.smooth(.62 + 1.1 * n1)); lay("earth", .75 * T.smooth((s.rise - .42) / .2) * T.smooth(.4 + 1.5 * n1)); lay("earth", soft(B("settlement")) * T.smooth(.35 + n1)); lay("silt", T.smooth((s.wet - .86) / .1) * (s.rise < .25) * (s.under <= 0) * T.smooth(.5 + 1.4 * n1))
        lay("field", T.blur(s.field, 2)); lay("field", soft(B("field")) * (T.smooth((.16 - s.rise) / .05)))
        beach = s.spec.get("beach", "sand"); a = T.smooth((s.spec.get("beach_top", 1.3) + .5 * n1 - over) / .5) * T.smooth((.30 - s.rise) / .1); lay(beach, a if s.sea is not None else 0 * a); lay("shingle", T.smooth(.5 - 2.4 * np.abs(over - .75 - .4 * n1)) * T.smooth(.2 + 2 * n2) * (s.rise < .4) if s.sea is not None else 0 * a); lay("silt", T.smooth((-over - 2.2 - n1) / .8) if s.sea is not None else 0 * a)
        for r in s.rivers: e = r["dist"]; lay("shingle", T.smooth((.5 + .8 * n1 - e) / .6) * T.smooth(.75 + n2)); lay("silt", T.smooth((.2 - e) / .5) * T.smooth(-.15 + 1.4 * n1))
        lay("rock", T.smooth((s.rise + .12 * n1 - .72) / .2)); 
        for c in s.cliffs: d, side, a = T.to_line(X, Y, c["points"]); lay("shingle", T.smooth((2.2 + 2. * n1 - d) / 1.2) * (side <= 0) * .9); lay("rock", ((side > 0) & (d < 2.6) & (d > .3)).astype(float))
        for r in s.roads: lay("path" if r["kind"] != "track" else "earth", r["wear"] * T.smooth((.25 + .35 * n1 - r["dist"]) / .5))
        for i, q in enumerate(LAYERS):
            m = s.paint == i
            if m.any() and q != "grass": lay(q, T.blur(m.astype(float), 1) * (s.rise < 1.2))
        A = np.stack([W[q] for q in LAYERS]); A[A < .06] = 0; A /= A.sum(0); F = np.floor(A * 255).astype(np.int16); rest = 255 - F.sum(0); order = np.argsort(-(A * 255 - F), 0, kind="stable")
        for i in range(len(LAYERS)): F[order[i], np.arange(s.ny)[:, None], np.arange(s.nx)[None]] += (rest > i).astype(np.int16)
        s.W = dict(zip(LAYERS, F.astype(np.uint8))); s.n1 = n1; s.near = near

    # ---- plants and stones over the whole site ----
    def scatter(s):
        with open(os.path.join(os.path.dirname(HERE), "F_foliage_scatter", "species.json"), encoding="utf-8") as f: S = json.load(f)
        main = {p.number: p for p in s.P.values() if p.role == "primary" and p.number}; den = dict(tree=1., shrub=1., log=1., rock=1.) | s.spec.get("density", {}); used = {}; s.counts = {}; s.dens = {}
        dens = {}; W = s.biome == BIOMES.index("woodland"); C = {c: s.biome == BIOMES.index(b) for b, c in CODE.items()}; clear = T.fractal(s.X, s.Y, 55., s.seed + 61, 3); dry = (s.under <= 0) & (s.keep < .5) & ~s.free & (s.field < .5)
        dens["tree"] = dry * (s.slope < 28) * (C["w"] * T.smooth(.85 + 1.2 * clear) + C["m"] * .05 * T.smooth(.2 + 2 * clear) + C["h"] * .07 * T.smooth(.1 + 2 * clear) + C["c"] * .05 + C["r"] * .22); dens["shrub"] = dry * (s.slope < 32) * (C["w"] * .35 + C["m"] * .10 * T.smooth(.3 + 2 * clear) + C["h"] * .32 * T.smooth(.3 + 2 * clear) + C["c"] * .22 * T.smooth(.3 + 2 * clear) + C["r"] * .3)
        dens["log"] = dry * (s.slope < 14) * C["w"] * .6; dens["rock"] = dry * (s.biome != BIOMES.index("field")) * (s.biome != BIOMES.index("settlement")) * np.clip(.05 + .5 * T.smooth((s.rise - .35) / .3) + .3 * C["h"] * T.smooth(2 * clear) + .15 * C["c"], 0, 1); s.dens = {k: np.clip(v, 0, 1) for k, v in dens.items()}
        S = {k: v for k, v in S.items() if v["layer"] in dens and int(k) in main}
        for n in (123, 124, 623, 1123, 2123, 2124, 1623, 2623, 124): S[str(n)] = dict(layer="rock", light=[0, 1], wet=[0, 1 if n == 1623 else .85], biomes="chmwr", turn="free", r=max(main[n].size[:2]) / 2, weight=[1., 1.6, .5, .08, .4, .8, .4, .3][[123, 124, 623, 1123, 2123, 2124, 1623, 2623].index(n)], slope=40, drift=9)
        used = {}; cell = 7.; way = np.min([q["dist"] for q in s.roads], 0) if s.roads else None
        def clash(x, y, r):
            for i in range(int(x // cell) - 2, int(x // cell) + 3):
                for j in range(int(y // cell) - 2, int(y // cell) + 3):
                    if any((x - a) ** 2 + (y - b) ** 2 < (.82 * (r + c)) ** 2 for a, b, c in used.get((i, j), ())): return True
            return False
        for li, layer in enumerate(("rock", "tree", "log", "shrub")):
            q = {k: v for k, v in S.items() if v["layer"] == layer}; here = {c: float((C[c] & dry).mean()) for c in C}; score = {k: v["weight"] * sum(here[c] for c in v["biomes"]) for k, v in q.items()}; pick = sorted(sorted(q, key=int), key=lambda k: -score[k])[:int(s.spec.get("species", {}).get(layer, MOST[layer]))]; g = SPACE[layer]
            nx, ny = int((s.box[2] - s.box[0]) / g), int((s.box[3] - s.box[1]) / g); I, J = np.meshgrid(np.arange(nx), np.arange(ny)); h = lambda n: T._hash(I, J, s.seed * 13 + li * 7 + n); PX, PY = s.x0 + (I + .5 + .9 * (h(1) - .5)) * g, s.y0 + (J + .5 + .9 * (h(2) - .5)) * g
            a = [np.round((PY - s.y0) / s.step).astype(int), np.round((PX - s.x0) / s.step).astype(int)]; go = h(3) < s.dens[layer][a[0], a[1]] * den[layer]; R = {n: h(n) for n in (4, 5, 6)}; m = 0
            for j, i in zip(*np.nonzero(go)):
                x, y = float(PX[j, i]), float(PY[j, i]); b, w, l, sl = CODE.get(BIOMES[s.biome[a[0][j, i], a[1][j, i]]]), s.wet[a[0][j, i], a[1][j, i]], s.sun[a[0][j, i], a[1][j, i]], s.slope[a[0][j, i], a[1][j, i]]
                shade = .35 if b == "w" and layer != "tree" else 1.; l = l * shade; c = [k for k in pick if b in q[k]["biomes"] and q[k]["wet"][0] - .08 <= w <= q[k]["wet"][1] + .05 and (q[k]["light"][0] - .25 <= l <= q[k]["light"][1] + .2 or layer == "tree") and sl <= q[k]["slope"]]
                if not c: continue
                t = R[4][j, i] * sum(q[k]["weight"] for k in c)
                for k in c:
                    t -= q[k]["weight"]
                    if t <= 0: break
                P = main[int(k)]; r = q[k]["r"] * (.8 if layer == "tree" and b == "w" else 1.); sc = round(.85 + .35 * R[5][j, i], 3); yaw = R[6][j, i] * 360 if q[k]["turn"] != "wind" else float(s.spec.get("wind_deg", 160)) + (R[6][j, i] - .5) * 40
                if way is not None and float(s.at(x, y, way)) < dict(rock=.55 * math.hypot(*P.size[:2]), log=.55 * math.hypot(*P.size[:2]), tree=.9, shrub=.6 * r)[layer] * sc: continue          # nothing sticks out over a road
                if clash(x, y, r * sc) or not (s.box[0] + 1 < x < s.box[2] - 1 and s.box[1] + 1 < y < s.box[3] - 1): continue
                used.setdefault((int(x // cell), int(y // cell)), []).append((x, y, r * sc)); z = float(s.at(x, y)); n = (-float(s.at(x, y, s.gx)), -float(s.at(x, y, s.gy)), 1.); u = math.sqrt(sum(v * v for v in n)); tilt = G.lie([v / u for v in n], yaw) if layer in ("log", "rock") else (0., 0.)
                s.L.put(P, (round(x, 3), round(y, 3), round(z - (.10 * P.size[2] * sc if layer == "rock" else .05 + .25 * min(1., float(s.at(x, y, s.rise))) * (layer == "tree")), 3)), round(yaw, 1), layer, "", round(tilt[0], 1), round(tilt[1], 1), sc); m += 1
            s.counts[layer] = m
        s.used = used
    def patches(s):
        """Full ground cover (tool F) in small areas, as a sample of the density: the whole site is left to the engine's own scatter with the masks."""
        if not s.spec.get("patches"): return
        import foliage_scatter as F
        S = F.species(); names = {v: k for k, v in F.BIOME.items()}; me = s
        class Patch(F.Site):
            def biome(q, x, y): c = CODE.get(BIOMES[me.biome[min(max(int(round((y - me.y0) / me.step)), 0), me.ny - 1), min(max(int(round((x - me.x0) / me.step)), 0), me.nx - 1)]]); return c if me.at(x, y, me.keep) < .3 and not (me.at(x, y, me.field) > .3) and (me.sea is None or me.at(x, y) > me.sea + .35) else None          # nothing of the land grows in the sea
        for n, p in enumerate(s.spec["patches"]):
            x, y = p["at"]; w, h = p["size"]; b = (x - w / 2, y - h / 2, x + w / 2, y + h / 2); m = 12.; i0, i1 = (max(0, int((b[k] - q) / s.step) + g) for k, q, g in ((0, s.x0 + m, 0), (2, s.x0 - m, 1))); j0, j1 = (max(0, int((b[k] - q) / s.step) + g) for k, q, g in ((1, s.y0 + m, 0), (3, s.y0 - m, 1))); Z = s.Z[j0:j1 + 1, i0:i1 + 1]
            water = [dict(z=float(np.median(r["z"][(np.abs(r["line"][:, 0] - x) < w / 2 + 4) & (np.abs(r["line"][:, 1] - y) < h / 2 + 4)])), line=[[round(float(v), 2) for v in q] for q in r["line"][::2]], width=r["half"] * 2) for r in s.rivers if ((np.abs(r["line"][:, 0] - x) < w / 2 + 4) & (np.abs(r["line"][:, 1] - y) < h / 2 + 4)).any()]
            sp = dict(name="patch%d" % n, seed=s.seed * 10 + n, boundary=[[b[0], b[1]], [b[2], b[1]], [b[2], b[3]], [b[0], b[3]]], ground=dict(heights=dict(x0=s.x0 + i0 * s.step, y0=s.y0 + j0 * s.step, step=s.step, rows=Z.tolist())), biomes=[dict(biome="meadow")], water=water, roads=[dict(name=r["name"], line=[[float(v) for v in q] for q in r["line"][::2]], width=2 * r["half"] + .5) for r in s.roads if ((np.abs(r["line"][:, 0] - x) < w / 2 + 6) & (np.abs(r["line"][:, 1] - y) < h / 2 + 6)).any()], density=dict(tree=0, shrub=p.get("shrub", .5), log=p.get("log", .4), litter=p.get("litter", 1.), ground=p.get("ground", 1.)), wind_deg=s.spec.get("wind_deg", 160))
            q = Patch(sp, s.P, S, HERE)
            for (i, j), v in s.used.items():
                for (a, c, r) in v:
                    if b[0] - 6 < a < b[2] + 6 and b[1] - 6 < c < b[3] + 6: q.used["shrub"].add(a, c, min(r, 1.2), None); q.used["ground"].add(a, c, min(r, .5), None); q.used["log"].add(a, c, min(r, 1.), None)
            q.build(); k = 0
            for i in q.items: s.L.put(i["piece"], (i["x"], i["y"], i["z"]), i["yaw"], "patch " + i["layer"], "", i["pitch"], i["roll"], i["scale"]); k += 1
            s.counts["patch %d" % n] = k

    # ---- files ----
    def flip(s, A): return A[::-1]                                       # the files begin with the north edge = the smallest y of Unreal
    def write(s, out):
        n = s.spec["name"]; J = lambda *p: os.path.join(out, *p); [os.makedirs(J(d), exist_ok=True) for d in ("height", "masks")]
        for d in ("height", "masks"): [os.remove(J(d, f)) for f in os.listdir(J(d)) if f.startswith(n + "_") and f.endswith(".png")]
        T.png(J("height", n + "_height.png"), s.flip(s.H)); q = s.quads; tiles = []; F = s.flip(s.H); u8 = lambda a: np.clip(np.round(a), 0, 255).astype(np.uint8)
        for y in range(s.tiles[1]):
            for x in range(s.tiles[0]):
                f = "%s_x%d_y%d.png" % (n, x, y); T.png(J("height", f), F[y * q:(y + 1) * q + 1, x * q:(x + 1) * q + 1]); a, b = s.x0 + x * q * s.step, s.box[3] - y * q * s.step; tiles.append(dict(file="height/" + f, x_m=[round(a, 3), round(a + q * s.step, 3)], y_m=[round(b - q * s.step, 3), round(b, 3)], ue_corner_cm=[round(a * 100, 2), round(-b * 100, 2)], ue_centre_cm=[round((a + q * s.step / 2) * 100, 2), round(-(b - q * s.step / 2) * 100, 2)]))
        M = {"layer_" + k: (v, "weight of the landscape layer %s; all layers together are 255 everywhere" % k) for k, v in s.W.items()}
        M["wetness"] = (u8(np.clip(s.wet, 0, 1) * 255), "0 = dry, 255 = soaked or under water"); M["runoff"] = (u8(s.run * 255), "how much rain runs past here: gullies are bright"); M["sunlight"] = (u8(s.sun * 255), "255 = the fixed sun reaches the ground, 0 = shade of the land (plants and buildings not counted)"); M["slope_zone"] = (s.zone, "; ".join("%d = %s (up to %d degrees)" % (i, a, b) for i, (a, b) in enumerate(SLOPES))); M["biome"] = (s.biome, "; ".join("%d = %s" % q for q in enumerate(BIOMES)))
        M["protected"] = (u8((s.keep > .5) * 255), "255 = road, building ground or cliff piece: put no plants, stones or water here"); M["water_depth"] = (u8(np.minimum(s.under, 5.1) * 50), "depth of the water, 1 = 2 cm, 255 = 5.1 m or more")
        for k in ("tree", "shrub"): M["density_" + k] = (u8(s.dens[k] * 255), "how closely %ss may stand" % k)
        for k, (a, _) in M.items(): T.png(J("masks", "%s_%s.png" % (n, k)), s.flip(a))
        used = [k for k in s.W if s.W[k].any()]; z = lambda v: round(float(v), 3)
        D = dict(schema="orra-terrain/1", name=n, seed=s.seed, test_environment=True, note="A test environment. It has nothing to do with the existing Bellmouth map and must not replace it.", units="metres, Z up, y to the north; ue_* in Unreal centimetres with Y to the south", x_m=[s.box[0], s.box[2]], y_m=[s.box[1], s.box[3]], extent_m=[s.box[2] - s.box[0], s.box[3] - s.box[1]], samples=[s.nx, s.ny], sample_m=s.step, height=dict(file="height/%s_height.png" % n, bits=16, metres="(value - 32768) * %g / 12800" % s.zs, step_mm=round(s.zs / 12.8, 3), lowest_m=z(s.Z.min()), highest_m=z(s.Z.max())),
            unreal=dict(landscape_scale=[s.step * 100, s.step * 100, s.zs], centre_cm=[round((s.box[0] + s.box[2]) * 50, 2), round(-(s.box[1] + s.box[3]) * 50, 2), 0], corner_cm=[round(s.box[0] * 100, 2), round(-s.box[3] * 100, 2), 0], picture_rows="the first row is the north edge = the smallest Y in Unreal"), tiles=dict(across=s.tiles[0], down=s.tiles[1], samples=s.quads + 1, shared_border="1 row or column of samples", files=tiles), sea_m=s.sea,
            layers={k: dict(material=LAYERS[k][0], tile_m=LAYERS[k][1], used=k in used) for k in LAYERS}, masks={k: dict(file="masks/%s_%s.png" % (n, k), means=t) for k, (_, t) in M.items()}, requirements=s.spec.get("requirements", {}))
        W = dict(schema="orra-water/1", sea_m=s.sea, rivers=[dict(name=r["name"], points=[dict(x_m=z(a[0]), y_m=z(a[1]), level_m=z(l), width_m=round(2 * r["half"], 2), depth_m=r["depth"], ue_cm=[round(float(a[0]) * 100, 1), round(-float(a[1]) * 100, 1), round(float(l) * 100, 1)]) for a, l in [(r["line"][i], r["z"][i]) for i in [*range(0, len(r["z"]) - 1, 3), len(r["z"]) - 1]]], into=r["into"]) for r in s.rivers])
        R = dict(schema="orra-routes/1", routes=[dict(name=r["name"], kind=r["kind"], width_m=round(2 * r["half"], 2), greatest_grade=r["grade"], length_m=z(r["t"][-1]), points=[dict(x_m=z(a[0]), y_m=z(a[1]), z_m=z(h), ue_cm=[round(float(a[0]) * 100, 1), round(-float(a[1]) * 100, 1), round(float(h) * 100, 1)]) for a, h in zip(r["line"][::2], r["z"][::2])]) for r in s.roads])
        dump(J("water.json"), W); dump(J("routes.json"), R); dump(J("terrain.json"), D); s.inner(); bad = verify(out, s.check); D["checks"] = s.checks; D["passed"] = all(c["ok"] for c in s.checks); D["instances"] = s.counts; dump(J("terrain.json"), D)
        s.L.overlaps = lambda *a, **k: []; s.L.checks = s.checks; s.L.write(out, None, dict(tool="B_terrain_biome", spec=s.spec, instances=s.counts, view=dict(terrain="terrain.json", water=None, land=False, cameras=s.cameras()))); s.plan(J("plan.png")); return D
    def cameras(s):
        """Heights of eyes, figures and targets are above the ground or water there, unless the camera says "absolute"."""
        out = []
        for c in s.spec.get("cameras", []):
            c = json.loads(json.dumps(c)); g = lambda p: [p[0], p[1], round(max(float(s.at(p[0], p[1])), s.sea if s.sea is not None else -1e9) + p[2], 3)]
            for k in ("eye", "look", "figure"):
                if k in c and not c.get("absolute"): c[k] = g(c[k] if len(c[k]) > 2 else c[k] + [0.])
            out.append(c)
        return out
    def inner(s):
        """What only the program itself can test, before anything was rounded or written."""
        r = s.spec.get("requirements", {}); a = s.under > 0; walk = (s.slope < 44.7) & (s.under < .6)
        if "sea_share" in r: v = float(((s.sea is not None) & (s.Z < (s.sea or 0))).mean()); s.check("share of sea", r["sea_share"][0] <= v <= r["sea_share"][1], "%.2f, wanted %.2f to %.2f" % (v, *r["sea_share"]))
        if "walkable_share" in r: v = float(walk[~a].mean()); s.check("ground a walker can stand on (below 44.7 degrees)", v >= r["walkable_share"], "%.3f of the dry land, wanted at least %.3f" % (v, r["walkable_share"]))
        for f in s.spec.get("flats", []): m = T.region(s.X, s.Y, f["polygon"]) > 2.; m &= np.all([q["dist"] > 2. for q in s.roads] + [m], 0); v = float(np.percentile(s.slope[m], 99)); g = f.get("max_slope_deg", 5.); s.check("building ground %s is level enough" % f["name"], v <= g, "99 of 100 samples below %.1f degrees, wanted %.1f" % (v, g))
        gap = [(0., "")]
        for i in s.L.items:                                                    # the pieces reach 0.4 m into the ground
            if i.group == "cliff": P, a = i.piece, math.radians(i.yaw); gap += [(i.pos[2] - float(s.at(i.pos[0] + u * math.cos(a) - v * math.sin(a), i.pos[1] + u * math.sin(a) + v * math.cos(a))), "%s at %.0f, %.0f" % (P.name, *i.pos[:2])) for u in np.linspace(P.links["start"][0][0] + .3, P.links["end"][0][0] - .3, 5) for v in (-1., 0., 1.)]
        if len(gap) > 1: s.check("cliff pieces stand on the ground", max(gap)[0] < .3, "ground at most %.2f m below the foot of a piece %s; the pieces reach 0.4 m down" % max(gap))
        for c in s.cliffs:
            P = [i for i in s.L.items if i.group == "cliff"]; w = max([min(math.dist(a.link("end")[0], b.link("start")[0]) for b in P if b is not a) for a in P if any(math.dist(a.link("end")[0], b.link("start")[0]) < 1 for b in P if b is not a)] or [0]); s.check("cliff pieces join", w < .002, "widest joint %.2f mm" % (w * 1000)); break
        E = [(k, r["line"][j]) for k, r in enumerate(s.roads) for j in (0, -1)]; own = list(range(len(s.roads)))
        for k, e in E:
            for m, q in enumerate(s.roads):
                if m != k and (min(((q["line"] - e) ** 2).sum(1)) < 2.3 ** 2 or any(min(((q["line"] - np.array(b)) ** 2).sum(1)) < 2.3 ** 2 and math.dist(a, e) < 2.3 for a, b in s.spec.get("bridged", []) + [(b, a) for a, b in s.spec.get("bridged", [])])): x, y = own[k], own[m]; own = [x if v == y else v for v in own]
        for k, r in enumerate(s.roads):                                                                       # crossings
            for m, q in enumerate(s.roads[:k]):
                if own[k] != own[m] and np.sqrt(((r["line"][:, None] - q["line"][None]) ** 2).sum(2)).min() < 1.2: x, y = own[k], own[m]; own = [x if v == y else v for v in own]
        if s.roads: s.check("all roads hang together", len(set(own)) == 1, "%d roads, %d separate networks" % (len(own), len(set(own))))
        B = [np.array(i.foot()) for i in s.L.items if i.group == "bridge"]; hole = 0.; on = lambda p: any(T.region(np.array([[p[0]]]), np.array([[p[1]]]), b)[0, 0] > -.1 for b in B)          # bridges stand where the road needs them
        for p, q in s.spec.get("bridged", []):
            n = max(2, int(math.dist(p, q) / .1)); c = 0.
            for k in range(n + 1): c = 0. if on([p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n]) else c + math.dist(p, q) / n; hole = max(hole, c)
        if s.spec.get("bridged"): s.check("bridges reach from road to road", hole < .35, "longest piece of the crossing without a bridge under it %.1f m" % hole)
        if s.roads and s.rivers: wet = [float(np.max(s.at(r["line"][:, 0], r["line"][:, 1], s.under))) for r in s.roads]; s.check("no road runs through water", max(wet) < .1, "deepest water on a road %.2f m" % max(max(wet), 0))
        n = [i for i in s.L.items if i.group in ("tree", "shrub", "rock", "log")]; bad = [i for i in n if float(s.at(i.pos[0], i.pos[1], s.keep)) > .75]; s.check("no plant or stone on roads and building ground", not bad, "%d of %d stand there" % (len(bad), len(n)))
    def plan(s, path):
        try: from PIL import Image, ImageDraw
        except ImportError: s.notes.append("Pillow is not installed: no plan picture"); return
        A = sum(s.W[k][..., None] / 255. * np.array(COLOUR[k], float) for k in LAYERS); l = np.sqrt(1 + s.gx ** 2 + s.gy ** 2); A = A * np.clip((s.gx * -.62 + s.gy * .5 + .62) / l / .62, .35, 1.5)[..., None] ** .8; w = np.clip(s.under / 2.5, 0, 1)[..., None] ** .5; A = np.where(s.under[..., None] > 0, A * (1 - .45 - .5 * w) + np.array((44, 72, 88.)) * (.45 + .5 * w), A)
        lv = np.floor(s.Z / 2.); c = np.zeros(s.Z.shape, bool); c[1:] |= lv[1:] != lv[:-1]; c[:, 1:] |= lv[:, 1:] != lv[:, :-1]; A = np.where((c & (s.under <= 0))[..., None], A * .82, A); d = s.dens["tree"]; I = Image.fromarray(np.clip(s.flip(A), 0, 255).astype(np.uint8)).convert("RGB"); D = ImageDraw.Draw(I, "RGBA"); X = lambda p: ((p[0] - s.x0) / s.step, (s.box[3] - p[1]) / s.step)
        for i in s.L.items:
            x, y = X(i.pos); g = i.group
            if g in ("tree", "shrub", "rock"): r = {"tree": max(2.5, i.piece.size[0] * i.scale * .8), "shrub": 1.8, "rock": 1.8}[g]; D.ellipse((x - r, y - r, x + r, y + r), fill={"tree": (38, 58, 30, 170), "shrub": (62, 82, 40, 170), "rock": (196, 192, 184, 230)}[g])
            elif g in ("cliff", "terrace wall", "bridge", "piece") or g.startswith("set "): D.polygon([X(p) for p in i.foot()], fill=(214, 206, 188, 255) if g != "cliff" else (170, 164, 152, 255), outline=(60, 56, 50, 255))
        for r in s.roads: D.line([X(p) for p in r["line"]], fill=(240, 226, 190, 255), width=max(2, int(2 * r["half"] / s.step * .6))); m = r["line"][len(r["line"]) // 2]; x, y = X(m); D.text((x + 7, y - 5), r["name"], fill=(255, 250, 235, 255), stroke_width=2, stroke_fill=(30, 28, 24, 255))
        for r in s.rivers: m = r["line"][len(r["line"]) // 3]; x, y = X(m); D.text((x + 12, y), r["name"], fill=(190, 220, 235, 255), stroke_width=2, stroke_fill=(20, 30, 40, 255))
        for f in s.sets: D.line([X(p) for p in f["polygon"] + f["polygon"][:1]], fill=(255, 210, 120, 200), width=1)
        for f in s.spec.get("flats", []): D.line([X(p) for p in f["polygon"] + f["polygon"][:1]], fill=(255, 210, 120, 255), width=2); x, y = X(f["polygon"][0]); D.text((x + 6, y - 14), "%s  %.1f m" % (f["name"], f["z_m"]), fill=(255, 225, 160, 255), stroke_width=2, stroke_fill=(30, 28, 24, 255))
        for k in range(1, s.tiles[0]): D.line((k * s.quads, 0, k * s.quads, s.ny), fill=(255, 255, 255, 90))
        for k in range(1, s.tiles[1]): D.line((0, k * s.quads, s.nx, k * s.quads), fill=(255, 255, 255, 90))
        b = 50 / s.step; D.rectangle((14, s.ny - 26, 14 + b, s.ny - 20), fill=(255, 255, 255, 255)); D.text((14, s.ny - 44), "50 m", fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255)); D.text((14, 10), "%s   %d x %d m   heights %.1f to %.1f m   lines every 2 m   north is up" % (s.spec["name"], s.box[2] - s.box[0], s.box[3] - s.box[1], s.Z.min(), s.Z.max()), fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255)); I.save(path)
    def build(s, out):
        s.land(); s.rivers_(True); s.flats(); s.includes(); s.rivers_(); s.cliffs_(); s.terraces_(); s.roads_()
        s.cover(); s.scatter(); s.crops(); s.patches()
        for p in s.spec.get("pieces", []): x, y = p["at"][:2]; s.L.put(p["piece"], (x, y, p["at"][2] if len(p["at"]) > 2 else float(s.at(x, y)) + p.get("lift", 0.)), p.get("yaw", 0.), p.get("group", "piece"))
        return s.write(out)


def dump(path, D):
    with open(path, "w", encoding="utf-8") as f: json.dump(D, f, indent=1); f.write("\n")


def verify(out, check):
    """Tests of the written files alone: they need nothing of what the program knew while it built them."""
    with open(os.path.join(out, "terrain.json"), encoding="utf-8") as f: D = json.load(f)
    with open(os.path.join(out, "routes.json"), encoding="utf-8") as f: R = json.load(f)["routes"]
    with open(os.path.join(out, "water.json"), encoding="utf-8") as f: V = json.load(f)["rivers"]
    r = D["requirements"]; H = T.read_png(os.path.join(out, D["height"]["file"])); q = D["tiles"]; n = q["samples"] - 1; A = {}; st = D["sample_m"]; zs = D["unreal"]["landscape_scale"][2]
    for i, t in enumerate(q["files"]): A[i % q["across"], i // q["across"]] = T.read_png(os.path.join(out, t["file"]))
    pairs = [(np.array_equal(A[x, y][:, -1], A[x + 1, y][:, 0]), "x%d y%d / x%d y%d" % (x, y, x + 1, y)) for x in range(q["across"] - 1) for y in range(q["down"])] + [(np.array_equal(A[x, y][-1], A[x, y + 1][0]), "x%d y%d / x%d y%d" % (x, y, x, y + 1)) for x in range(q["across"]) for y in range(q["down"] - 1)]
    check("neighbouring tiles have the same border heights", all(a for a, _ in pairs), "%d of %d borders of %d samples are identical%s" % (sum(a for a, _ in pairs), len(pairs), n + 1, "".join("; differs: " + b for a, b in pairs if not a)))
    check("the tiles together are the whole height picture", all(np.array_equal(A[x, y], H[y * n:(y + 1) * n + 1, x * n:(x + 1) * n + 1]) for x, y in A), "%d tiles, %d x %d samples" % (len(A), H.shape[1], H.shape[0]))
    e = [(H.shape[1] - 1) * st, (H.shape[0] - 1) * st]; w = r.get("extent_m", D["extent_m"]); check("extent", e == [float(v) for v in w] and e == D["extent_m"], "%g x %g m, wanted %g x %g" % (*e, *w))
    Z = (H[::-1].astype(float) - 32768) * zs / 12800.; lo, hi = r.get("height_m", (-1e9, 1e9)); check("heights inside the wanted range, none cut off", Z.min() >= lo and Z.max() <= hi and H.min() > 0 and H.max() < 65535, "%.2f to %.2f m%s; steps of %.2f mm" % (Z.min(), Z.max(), "" if lo < -1e8 else ", wanted %g to %g" % (lo, hi), zs / 12.8))
    M = {k: T.read_png(os.path.join(out, m["file"])) for k, m in D["masks"].items()}; check("every mask has the size of the height picture", all(m.shape == H.shape for m in M.values()), "%d masks" % len(M)); S = sum(m.astype(int) for k, m in M.items() if k.startswith("layer_")); check("layer weights add up to 255 everywhere", bool((S == 255).all()), "%d samples" % S.size)
    c = 126; most = max(sum(bool((M[k][j:j + c + 1, i:i + c + 1] > 0).any()) for k in M if k.startswith("layer_")) for j in range(0, H.shape[0] - 1, c) for i in range(0, H.shape[1] - 1, c)); lim = r.get("layers_per_component", 8); check("layers per landscape component", most <= lim, "at most %d in one component of %d x %d quads, limit %d" % (most, c, c, lim))
    P = M["protected"][::-1] > 0; wall = np.zeros(Z.shape, bool); x0, y0 = D["x_m"][0], D["y_m"][0]
    for a in r.get("steps_allowed", []): X, Y = np.meshgrid(x0 + np.arange(Z.shape[1]) * st, y0 + np.arange(Z.shape[0]) * st); wall |= T.region(X, Y, a["polygon"]) > 0
    d = np.maximum(np.abs(np.diff(Z, axis=1, append=Z[:, -1:])), np.abs(np.diff(Z, axis=0, append=Z[-1:]))); f = float(d[~wall].max()); g = r.get("largest_step_m", .75); j, i = np.unravel_index(np.argmax(np.where(wall, 0, d)), d.shape); check("the ground has no jumps outside the marked cliffs and terrace walls", f <= g, "largest difference between neighbouring samples %.2f m on %.2f m at %.0f, %.0f, wanted at most %.2f" % (f, st, x0 + i * st, y0 + j * st, g))
    for t in R:
        L, s = T.even(np.array([(p["x_m"], p["y_m"]) for p in t["points"]]), 1.); z = T.sample(Z, x0, y0, st, L[:, 0], L[:, 1]); u = np.gradient(L, axis=0); u /= np.sqrt((u ** 2).sum(1))[:, None]; h = t["width_m"] / 2 * .85; side = [T.sample(Z, x0, y0, st, L[:, 0] - k * h * u[:, 1], L[:, 1] + k * h * u[:, 0]) for k in (-1, 1)]; k = min(4, len(z) - 1); G_ = np.abs(z[k:] - z[:-k]) / (s[k:] - s[:-k]); X = np.abs(side[0] - side[1]) / (2 * h); m = t["greatest_grade"]
        far = np.ones(len(L), bool)
        for q2 in R:
            if q2 is not t: P2 = np.array([(p["x_m"], p["y_m"]) for p in q2["points"]]); far &= ((L[:, None] - P2[None]) ** 2).sum(2).min(1) > (h + q2["width_m"] / 2 + 5) ** 2          # where roads meet, the side road follows the slope of the other
        X = X[far] if far.any() else X[:1] * 0
        q = t["width_m"] / 2 + 4; dam = z - np.maximum(*[T.sample(Z, x0, y0, st, L[:, 0] - k * q * u[:, 1], L[:, 1] + k * q * u[:, 0]) for k in (-1, 1)]); high = int((dam > 1.5).sum()); check("%s: lies in the land" % t["name"], high <= 40, "%d m on a bank more than 1.5 m above both sides, highest %.1f m, wanted at most 40 m" % (high, max(dam.max(), 0.)))
        check("%s: slope along the road" % t["name"], G_.max() <= m + 1e-6, "steepest %.1f %% over 4 m, wanted at most %.1f %% (%.0f m long)" % (G_.max() * 100, m * 100, s[-1])); check("%s: slope across the road" % t["name"], X.max() <= .06, "at most %.1f %%, wanted at most 6 %% (junctions left out)" % (X.max() * 100)); wd = M["water_depth"][::-1]; k = [int(wd[int(round((b - y0) / st)), int(round((a - x0) / st))]) for a, b in L]; check("%s: dry" % t["name"], max(k) == 0, "water on %d of %d metres" % (sum(v > 0 for v in k), len(k)))
    for v in V:
        z = [p["level_m"] for p in v["points"]]; check("%s flows downhill" % v["name"], all(a >= b for a, b in zip(z, z[1:])), "%.2f to %.2f m" % (z[0], z[-1]))
        L = np.array([(p["x_m"], p["y_m"]) for p in v["points"]]); u = np.gradient(L, axis=0); u /= np.sqrt((u ** 2).sum(1))[:, None]; low = 9.; bed = 9.; other = [(q, np.array([(p["x_m"], p["y_m"]) for p in q["points"]])) for q in V if q is not v]
        for p, a, b in zip(L, u, z):
            for k in (-1, 1):
                o = p + k * (v["points"][0]["width_m"] * .55 + 1.5) * np.array((-a[1], a[0]))
                if x0 < o[0] < D["x_m"][1] and y0 < o[1] < D["y_m"][1] and not (D["sea_m"] is not None and b <= D["sea_m"] + .05): low = min(low, float(T.sample(Z, x0, y0, st, *o)) - b) if all(((Q - o) ** 2).sum(1).min() > (q["points"][0]["width_m"] * .55 + 2.5) ** 2 for q, Q in other) else low
            if x0 < p[0] < D["x_m"][1] and y0 < p[1] < D["y_m"][1]: bed = min(bed, b - float(T.sample(Z, x0, y0, st, *p)))
        check("%s stays in its bed" % v["name"], low > 0 and bed > .2, "banks at least %.2f m above the water, water at least %.2f m deep in the middle" % (low, bed))
    return D


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec", nargs="?"); p.add_argument("--out"); p.add_argument("--check"); a = p.parse_args(); C = []
    if a.check: verify(a.check, lambda n, ok, t="": C.append(dict(check=n, ok=bool(ok), text=t)))
    else:
        if not a.spec or not a.out: p.error("a spec and --out are needed")
        o = os.path.abspath(a.out)
        if any(q.lower() == "content" for q in o.replace("\\", "/").split("/")) or (os.path.isdir(o) and any(f.lower().endswith((".umap", ".uasset", ".uproject")) for f in os.listdir(o))): p.error("the output folder looks like part of an Unreal project; choose a separate folder")
        with open(a.spec, encoding="utf-8") as f: s = json.load(f)
        os.makedirs(o, exist_ok=True); t = Terrain(s); D = t.build(o); C = D["checks"]; print("%s: %g x %g m, %d tiles, %.1f to %.1f m, %d pieces %s" % (s["name"], *D["extent_m"], len(D["tiles"]["files"]), D["height"]["lowest_m"], D["height"]["highest_m"], len(t.L.items), D["instances"]))
    for c in C: print("   %s %s - %s" % ("ok  " if c["ok"] else "FAIL", c["check"], c["text"]))
    return 0 if all(c["ok"] for c in C) else 1


if __name__ == "__main__": sys.exit(main())
