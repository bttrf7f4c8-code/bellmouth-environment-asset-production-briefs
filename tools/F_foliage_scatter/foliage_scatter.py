#!/usr/bin/env python3
"""Tool F: scatters the plants of the catalog.   python tools/F_foliage_scatter/foliage_scatter.py specs/wet_woodland.json --out examples/wet_woodland

Every plant grows where its rules in species.json fit: light under the fixed sun (land, buildings and crowns throw shade that never moves), soil moisture, slope, biome.
Species form drifts, keep their distance, stay off roads, buildings and excluded land. Same spec and seed give the same result.
Plain Python 3. Writes placements.csv (Unreal columns), instances.csv, foliage_types.csv, ground.json, layout.json, plan.svg. Never opens an Unreal project."""
import argparse, csv, json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "placement")); sys.dont_write_bytecode = True
import orra_place as O, orra_ground as G

LAYERS = ("tree", "log", "shrub", "ground", "litter"); CELL = dict(tree=3.4, log=4.6, shrub=1.9, ground=.72, litter=1.25)          # metres between the places that are tried
FILL = dict(tree=.55, log=.22, shrub=.34, ground=.80, litter=.42)                                                                  # share of the suitable places that is used at density 1
BIOME = dict(coast="c", hillside="h", woodland="w", meadow="m", river="r"); DAMP = dict(c=.22, h=.12, w=.52, m=.40, r=.55)            # soil moisture far from water
CULL = dict(tree=None, log=160, shrub=140, ground=60, litter=35); COLOURS = dict(tree="#5f8f52", log="#8a6f4d", shrub="#8fae5d", ground="#b8c98a", litter="#c2a56d")


class SpecError(ValueError): pass


def fits(v, lo, hi, soft):
    """1 inside the range, falling to 0 over `soft` outside it."""
    return max(0., 1 - (lo - v) / soft) if v < lo else max(0., 1 - (v - hi) / soft) if v > hi else 1.


class Near:
    """Points in squares, for quick neighbours."""
    def __init__(s, cell): s.c, s.d, s.far = cell, {}, 0.
    def add(s, x, y, r, o): s.d.setdefault((int(x // s.c), int(y // s.c)), []).append((x, y, r, o)); s.far = max(s.far, r)
    def at(s, x, y, d):
        n = int(d // s.c) + 1; i, j = int(x // s.c), int(y // s.c)
        for a in range(i - n, i + n + 1):
            for b in range(j - n, j + n + 1): yield from s.d.get((a, b), ())


class Site:
    def __init__(s, spec, pieces, species, folder="."):
        s.spec, s.P, s.S, s.folder = spec, pieces, species, folder; s.seed = int(spec.get("seed", 1)); s.rng = random.Random(s.seed); s.edge = [tuple(p) for p in spec["boundary"]]; s.G = G.Ground(spec.get("ground"), folder); s.main = {p.number: p for p in pieces.values() if p.role == "primary" and p.number}
        s.water = [dict(z=float(w["z"]), poly=[tuple(p) for p in w["polygon"]] if "polygon" in w else None, line=w.get("line"), width=float(w.get("width", 0))) for w in spec.get("water", [])]; s.roads = [dict(r, line=[tuple(p) for p in r["line"]], width=float(r["width"])) for r in spec.get("roads", [])]; s.out = [[tuple(p) for p in e["polygon"]] for e in spec.get("exclusions", [])]
        s.zones = [(BIOME.get(b["biome"]), [tuple(p) for p in b["polygon"]] if "polygon" in b else None) for b in spec["biomes"]]; s.wind = float(spec.get("wind_deg", 160)); s.density = dict.fromkeys(LAYERS, 1.) | spec.get("density", {}); s.houses = []; s.items = []; s.given = []
        if None in [z for z, _ in s.zones]: raise SpecError("biomes must be one of " + ", ".join(BIOME))
        for b in spec.get("buildings", []): s.houses.append(([tuple(p) for p in b["polygon"]], float(b.get("z", s.G.z(*b["polygon"][0]))), float(b["height"])))
        for p in spec.get("pieces", []): s.given.append((s.P.find(p["piece"]), p["at"], float(p.get("yaw", 0)), p.get("lift", 0)))
        for q, at, yaw, up in s.given: c, k = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); s.houses.append(([(at[0] + x * c - y * k, at[1] + x * k + y * c) for x, y in ((q.lo[0], q.lo[1]), (q.hi[0], q.lo[1]), (q.hi[0], q.hi[1]), (q.lo[0], q.hi[1]))], s.G.z(*at) + up, q.hi[2]))
        if spec.get("around"):                       # the result of another tool: everything in it is a building or prop to keep clear of
            with open(os.path.join(folder, spec["around"]), encoding="utf-8") as f: D = json.load(f)
            for r in D["placements"]:
                q = s.P.find(r["asset"]); M = O.matrix(r["yaw_deg"], r["pitch_deg"], r["roll_deg"]); s.houses.append(([(r["x_m"] + M[0][0] * x + M[0][1] * y, r["y_m"] + M[1][0] * x + M[1][1] * y) for x, y in ((q.lo[0], q.lo[1]), (q.hi[0], q.lo[1]), (q.hi[0], q.hi[1]), (q.lo[0], q.hi[1]))], r["z_m"], q.hi[2]))
        s.hbox = [G.box(h[0]) for h in s.houses]; s.crowns = Near(6.); s.used = {l: Near(max(CELL[l], 1.5)) for l in LAYERS}; s.memo = {}; low = s.edge; s.B = G.box(low); s.max_r = dict((l, max([v["r"] for v in species.values() if v["layer"] == l])) for l in LAYERS)
    # ---- what a place is like ----
    def depth(s, x, y):
        """Nearest water: (height of the ground above it, distance). Under water the first number is negative."""
        best = None; z = s.G.z(x, y)
        for w in s.water:
            d = (0. if G.inside((x, y), w["poly"]) else G.to_edge((x, y), w["poly"])) if w["poly"] else max(0., G.to_line((x, y), w["line"]) - w["width"] / 2)
            if best is None or d < best[1]: best = z - w["z"], d, w
        return best
    def biome(s, x, y):
        q = 2.4 * G.noise(x / 5, y / 5, s.seed + 71), 2.4 * G.noise(x / 5, y / 5, s.seed + 72)          # borders are never straight lines
        return next((b for b, P in s.zones if P is None or G.inside((x + q[0], y + q[1]), P)), None)
    def wet(s, x, y, b):
        w = DAMP[b] + max(-.18, min(.32, .45 * s.G.hollow(x, y))) + .08 * G.noise(x / 6, y / 6, s.seed + 5) - max(0., s.G.slope(x, y, 1.5) - 8) / 90 + float(s.spec.get("moisture", 0)); d = s.depth(x, y); w = max(.02, min(.93, w))
        if d:
            if d[1] <= 0 and d[0] < 0: return 1 - d[0]
            w = max(w, min(1., 1.02 - max(d[0], 0) / 1.3 - d[1] / 22))
        return w
    def light(s, x, y, h=.4):
        """1 = the sun reaches it all day long, 0 = it never does. Crowns let some of the light through."""
        k = (round(x * 2), round(y * 2), h)
        if k in s.memo: return s.memo[k]
        z = s.G.z(x, y) + h; T = G.TO_SUN; v = 1. if s.G.sunny(x, y, h) else 0.
        if v:
            for (P, b, H), B in zip(s.houses, s.hbox):
                r = (b + H * .85 - z) / G.RISE
                if r <= 0: continue
                e = (x + T[0] * r, y + T[1] * r)
                if min(x, e[0]) > B[2] or max(x, e[0]) < B[0] or min(y, e[1]) > B[3] or max(y, e[1]) < B[1]: continue
                if G.inside((x, y), P) or any(cross((x, y), e, P[i - 1], P[i]) for i in range(len(P))): v = 0.; break
        if v:
            for cx, cy, R, (b, H, thin) in s.crowns.at(x + T[0] * 11, y + T[1] * 11, 14):
                t = (cx - x) * T[0] + (cy - y) * T[1]; side = abs((cx - x) * T[1] - (cy - y) * T[0])
                if t > -R * .4 and side < R and b + .28 * H < z + G.RISE * max(t, 0) < b + H * .98: v *= .66 if thin else .42
        s.memo[k] = max(v, 0.); return s.memo[k]
    # ---- may it stand here ----
    def free(s, layer, x, y, r, crown, tall):
        p = (x, y); keep = dict(tree=crown * .72 + .5, log=r * .8 + .3, shrub=r + .25, ground=min(r, .6) * .7 + .08, litter=.25)[layer]
        for w in s.roads:
            d = G.to_line(p, w["line"]) - w["width"] / 2
            if d < (max(crown * .55, .7) if layer == "tree" else keep if layer != "ground" else .06 + .5 * min(tall, .6) + r * .5): return False
        for (P, b, H), B in zip(s.houses, s.hbox):
            if B[0] - keep < x < B[2] + keep and B[1] - keep < y < B[3] + keep and (G.inside(p, P) or G.to_edge(p, P) < keep): return False
        return not any(G.inside(p, P) or G.to_edge(p, P) < r * .7 for P in s.out)
    def room(s, layer, x, y, r):
        for l in LAYERS[:LAYERS.index(layer) + 1]:
            if layer == "litter" and l in ("shrub", "ground"): continue
            f = {("tree", "tree"): .95, ("log", "tree"): .62, ("shrub", "tree"): .5, ("ground", "tree"): .16, ("ground", "log"): .62, ("ground", "shrub"): .55, ("litter", "tree"): .15, ("litter", "log"): .45}.get((layer, l), .85)
            for a, b, q, _ in s.used[l].at(x, y, (r + s.max_r[l]) * f):
                need = (r * .5 + q * f) if l == "tree" and layer != "tree" else (r + q) * f
                if (a - x) ** 2 + (b - y) ** 2 < need * need: return False
        return True
    # ---- growing ----
    def grow(s, layer):
        c = CELL[layer] / math.sqrt(max(s.density[layer], .01)) if s.density[layer] > 1 else CELL[layer]; use = min(1., s.density[layer]) * FILL[layer] * (1.1 if s.density[layer] > 1 else 1); names = [n for n in s.S if s.S[n]["layer"] == layer]; B = s.B; cells = [(i, j) for i in range(int((B[2] - B[0]) / c) + 1) for j in range(int((B[3] - B[1]) / c) + 1)]; s.rng.shuffle(cells)
        for i, j in cells:
            x, y = B[0] + (i + s.rng.random()) * c, B[1] + (j + s.rng.random()) * c; u, pick, scale, side = s.rng.random(), s.rng.random(), s.rng.random(), s.rng.random()
            if not G.inside((x, y), s.edge): continue
            b = s.biome(x, y)
            if not b: continue
            w, l, t = s.wet(x, y, b), s.light(x, y, 1.6 if layer == "tree" else .4), s.G.slope(x, y, 1.); river = b != "r" and .6 < w and (s.depth(x, y) or (9, 99))[1] < 5; W = []
            for n in names:
                q = s.S[n]
                if b not in q["biomes"] and not (river and "r" in q["biomes"]): continue
                v = fits(l, *q["light"], .16) * fits(w, *q["wet"], .07) * fits(t, 0, q["slope"], 5)
                if v < .05: continue
                D = q["drift"]; k = int(n); v *= q["weight"] * (.04 + G.smooth((G.noise(x / D, y / D, s.seed * 7 + k) + .25) / .7))          # drifts: every species has its own patches
                if layer in ("tree", "log", "shrub") and any(o == n and (a - x) ** 2 + (e - y) ** 2 < (3.4 * q["r"] + 3) ** 2 for a, e, _, o in s.used[layer].at(x, y, 3.4 * q["r"] + 3)): v *= .12          # the same mesh twice side by side is what people notice
                W.append((v, n))
            total = sum(v for v, _ in W)
            if not W or u > use * min(1., total * (1.6 if layer in ("tree", "log") else 2.2)): continue
            pick *= total
            for v, n in W:
                pick -= v
                if pick <= 0: break
            s.plant(layer, n, x, y, scale, side, l, w)
    def plant(s, layer, n, x, y, scale, side, light, wet):
        q, P = s.S[n], s.main[int(n)]; k = round(.86 + .28 * scale, 3) if layer != "log" else round(.92 + .16 * scale, 3); r = q["r"] * k; R = max(P.size[0], P.size[1]) * .5 * k
        if not s.free(layer, x, y, r, R, P.size[2] * k) or not s.room(layer, x, y, r): return
        if q["turn"] == "sun": yaw = G.SUN_YAW + (side - .5) * 34
        elif q["turn"] == "wind": yaw = s.wind + (side - .5) * 30
        elif q["turn"] == "water": g = s.G.normal(x, y, 3.); yaw = math.degrees(math.atan2(g[1], g[0])) + (side - .5) * 40
        else:
            yaw = side * 360; twin = min(((a - x) ** 2 + (e - y) ** 2, o[1]) for a, e, _, o in [(a, e, _, o) for a, e, _, o in s.twins.at(x, y, 4 * r + 1) if o[0] == n] or [(9e9, 0, 0, (0, yaw + 180))])
            if abs(O.wrap(yaw - twin[1])) < 50: yaw += 137.5                                                                            # neighbours of one mesh never look the same way
        s.twins.add(x, y, 0, (n, yaw)); z = s.G.z(x, y); m = s.G.normal(x, y, max(.3, min(1.2, r))); deg = math.degrees(math.acos(min(1., m[2]))); pitch = roll = 0.
        if wet > 1 and layer in ("ground", "shrub"): z = s.depth(x, y)[2]["z"] if int(n) != 2178 else z                                      # reeds and rushes have their zero at the water line
        elif layer in ("ground", "litter") or layer == "log" and P.size[2] < 1.7: pitch, roll = G.lie(m, yaw)
        elif layer == "shrub": f = min(1., 12 / max(deg, .1)); m = (m[0] * f, m[1] * f, m[2]); l = math.sqrt(sum(v * v for v in m)); pitch, roll = G.lie(tuple(v / l for v in m), yaw)
        if layer in ("tree", "shrub", "log") and not wet > 1: z -= math.tan(math.radians(deg)) * min(.35 * r, .3)                             # the foot reaches into the slope
        it = dict(layer=layer, n=n, piece=P, x=x, y=y, z=z, yaw=O.wrap(yaw), pitch=pitch, roll=roll, scale=k, rank=round(s.rng.random(), 4), light=light, wet=wet, r=r); s.items.append(it); s.used[layer].add(x, y, r, n)
        if layer == "tree": s.crowns.add(x, y, R * .92, (z, P.hi[2] * k, (int(n) - 1) % 500 + 1 in (179, 169, 170)))
    def build(s):
        s.twins = Near(2.)
        for l in LAYERS: s.memo = {}; s.grow(l)
        return s
    # ---- checks ----
    def patterns(s, cell=.5, reach=24.):
        """Looks for repetition: does one mesh keep appearing at the same offset from itself? Returns the worst cases (z-score against chance, mesh, how often, offset)."""
        by = {}; [by.setdefault(i["n"], []).append((i["x"], i["y"])) for i in s.items]; worst = []
        for n, L in by.items():
            if len(L) < 12: continue
            L = L[:700]; C = {}; m = 0
            for i, a in enumerate(L):
                for b in L[i + 1:]:
                    dx, dy = b[0] - a[0], b[1] - a[1]
                    if dx * dx + dy * dy > reach * reach: continue
                    if dx < 0 or dx == 0 and dy < 0: dx, dy = -dx, -dy
                    k = (round(dx / cell), round(dy / cell)); C[k] = C.get(k, 0) + 1; m += 1
            if m < 40: continue
            k, c = max(C.items(), key=lambda q: q[1]); d = math.hypot(*k) * cell; ring = [v for q, v in C.items() if abs(math.hypot(*q) * cell - d) < 2.]; mean = sum(ring) / max(1., math.pi * 4 * d / cell ** 2 / 2 if d > 2 else math.pi * (d + 2) ** 2 / cell ** 2 / 2); worst.append(((c - mean) / math.sqrt(max(mean, .35)), n, c, (k[0] * cell, k[1] * cell)))
        return sorted(worst, reverse=True)
    def checks(s, L):
        I = s.items; T = [i for i in I if i["layer"] == "tree"]; bad = [i["n"] for i in I if not s.free(i["layer"], i["x"], i["y"], i["r"], max(i["piece"].size[:2]) * .5 * i["scale"], i["piece"].size[2] * i["scale"])]; L.check("nothing stands on a road, in a building or on excluded land", not bad, str(bad[:6]) if bad else "%d plants" % len(I)); steep = [(i["n"], round(s.G.slope(i["x"], i["y"], 1.))) for i in I if s.G.slope(i["x"], i["y"], 1.) > s.S[i["n"]]["slope"] + 5.1]; L.check("no plant on ground steeper than it stands", not steep, str(steep[:5]) if steep else "")
        wrong = [i["n"] for i in I if fits(i["wet"], *s.S[i["n"]]["wet"], .07) == 0 or fits(i["light"], *s.S[i["n"]]["light"], .16) == 0]; L.check("every plant has the light and moisture of its rules", not wrong, str(wrong[:6]) if wrong else ""); dry = [i["n"] for i in I if i["wet"] <= 1 and s.S[i["n"]]["wet"][0] > 1.05]; L.check("water plants stand in water, land plants do not", not dry and not [i for i in I if i["wet"] > 1.08 and s.S[i["n"]]["wet"][1] <= 1], str(dry[:5]) if dry else "")
        N = Near(4.); close = 0; [N.add(i["x"], i["y"], i["r"], i) for i in T]; pairs = [(i["n"], o["n"]) for i in T for a, b, r, o in N.at(i["x"], i["y"], i["r"] + s.max_r["tree"]) if o is not i and math.hypot(a - i["x"], b - i["y"]) < (i["r"] + r) * .94]; L.check("trees keep their distance", not pairs, str(pairs[:4]) if pairs else "%d trees" % len(T))
        w = s.patterns(); L.check("no mesh repeats at a fixed offset", not w or w[0][0] < 9, "most frequent: ORRA-%04d, %d pairs at the same offset (%.1f times the spread of chance)" % (int(w[0][1]), w[0][2], w[0][0]) if w else "too few plants to judge")
        same = []; M = Near(2.); [M.add(i["x"], i["y"], 0, i) for i in I]
        for i in I:
            if s.S[i["n"]]["turn"] != "free": continue
            o = min((((a - i["x"]) ** 2 + (b - i["y"]) ** 2, id(o), o) for a, b, _, o in M.at(i["x"], i["y"], 3.) if o is not i and o["n"] == i["n"]), default=None)
            if o and o[0] < 9 and abs(O.wrap(o[2]["yaw"] - i["yaw"])) < 8 and abs(o[2]["scale"] - i["scale"]) < .03: same.append(i["n"])
        L.check("neighbours of one mesh differ in turn or size", len(same) <= max(2, .02 * len(I)), "%d of %d look alike" % (len(same), len(I)))
    def layout(s):
        L = O.Layout(s.P, s.spec["name"], s.seed); [L.put(q, (*at, s.G.z(*at) + up), yaw, "given") for q, at, yaw, up in s.given]
        for i in s.items: p = L.put(i["piece"], (i["x"], i["y"], i["z"]), i["yaw"], i["layer"], "", i["pitch"], i["roll"], i["scale"]); i["id"] = p.id
        L.overlaps = lambda *a, **k: []; s.checks(L); return L          # crowns and leaves may touch; distances are checked by their own rules
    def surface(s, step=.5, margin=30.):
        B = s.B; x0, y0 = math.floor(B[0] - margin), math.floor(B[1] - margin); nx, ny = int((B[2] + margin - x0) / step) + 1, int((B[3] + margin - y0) / step) + 1; Z = [[round(s.G.z(x0 + i * step, y0 + j * step), 2) for i in range(nx)] for j in range(ny)]; K = []
        for j in range(ny - 1):
            row = ""
            for i in range(nx - 1):
                x, y = x0 + (i + .5) * step, y0 + (j + .5) * step; e = next((r for r in s.roads if G.to_line((x, y), r["line"]) < r["width"] / 2), None); d = s.depth(x, y) if s.water else None; b = s.biome(x, y) if not e else None; row += {"paving": "p"}.get(e.get("kind"), "e") if e else "m" if d and d[1] < 1.2 and d[0] < .35 else "l" if b == "w" else "g"
            K.append(row)
        return dict(schema="orra-ground/1", x0=x0, y0=y0, step=step, nx=nx, ny=ny, kinds=dict(p="paving", e="earth", g="grass", m="mud", l="forest"), kind=K, z=Z)


def cross(a, b, c, d): f = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]); return f(a, b, c) * f(a, b, d) < 0 and f(c, d, a) * f(c, d, b) < 0


def seen(i, eye):
    """Is this plant still drawn from here? Small plants thin out from half their distance on, by their rank."""
    c = i["cull"]; d = math.dist((i["x"], i["y"]), eye[:2]); return c is None or d < c * (.5 + .5 * (1 - i["rank"]))


def write(s, L, out):
    for i in s.items: c = CULL[i["layer"]]; i["cull"] = None if c is None else round(min(c, max(18., c * (.45 + max(i["piece"].size) * i["scale"] * .7))))
    cams = json.loads(json.dumps(s.spec.get("cameras", []))); near = {}
    for c in cams:
        if c.get("far_density"): c["hide_ids"] = [i["id"] for i in s.items if not seen(i, c["eye"])]; near[c["name"]] = dict(plants=len(s.items), drawn=len(s.items) - len(c["hide_ids"]), triangles_all=sum(i["piece"].triangles for i in s.items), triangles_drawn=sum(i["piece"].triangles for i in s.items if seen(i, c["eye"])))
    n = {}; [n.__setitem__(i["n"], n.get(i["n"], 0) + 1) for i in s.items]; w = [q["z"] for q in s.water]; D = L.write(out, COLOURS, dict(tool="F_foliage_scatter", spec=s.spec, plants={l: sum(i["layer"] == l for i in s.items) for l in LAYERS}, species=len(n), density_examples=near, view=dict(ground_file="ground.json", water=max(w) if w else None, bed=min(w) - 2.4 if w else None, land_z=None, cameras=cams)))
    with open(os.path.join(out, "ground.json"), "w", encoding="utf-8") as h: json.dump(s.surface(), h, separators=(",", ":"))
    with open(os.path.join(out, "instances.csv"), "w", newline="", encoding="utf-8") as h:
        f = csv.writer(h); f.writerow("id layer number density_rank cull_end_cm light wet".split())
        for i in s.items: f.writerow([i["id"], i["layer"], i["n"], i["rank"], i["cull"] * 100 if i["cull"] else 0, round(i["light"], 2), round(i["wet"], 2)])
    with open(os.path.join(out, "foliage_types.csv"), "w", newline="", encoding="utf-8") as h:
        f = csv.writer(h); f.writerow("asset batch layer instances triangles_each scale_min scale_max turn align_to_ground cull_start_cm cull_end_cm min_light max_light min_wet max_wet max_slope_deg biomes".split())
        for k in sorted(n, key=int): I = [i for i in s.items if i["n"] == k]; q, P = s.S[k], I[0]["piece"]; c = max([i["cull"] or 0 for i in I]); f.writerow([P.name, P.batch, q["layer"], len(I), P.triangles, min(i["scale"] for i in I), max(i["scale"] for i in I), q["turn"], q["layer"] in ("ground", "litter"), c * 50, c * 100, *q["light"], *q["wet"], q["slope"], q["biomes"]])
    with open(os.path.join(out, "plan.svg"), "w", encoding="utf-8") as h: h.write(plan(s))
    return D


def plan(s):
    B = s.B; m = 24; k = min(16., 1200 / (B[2] - B[0])); X = lambda x: m + (x - B[0]) * k; Y = lambda y: m + (B[3] - y) * k; pt = lambda P: " ".join("%.1f,%.1f" % (X(p[0]), Y(p[1])) for p in P); W, H = (B[2] - B[0]) * k + 2 * m, (B[3] - B[1]) * k + 2 * m; o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %.0f" font-family="sans-serif" font-size="12"><rect width="100%%" height="100%%" fill="#f6f3ec"/>' % (W, H + 44)]; st = 1.5; y = B[1]
    while y < B[3]:                              # shade and moisture as a background
        x = B[0]
        while x < B[2]:
            p = (x + st / 2, y + st / 2)
            if G.inside(p, s.edge): b = s.biome(*p) or "m"; w, l = s.wet(*p, b), s.light(*p); v = 236 - 70 * (1 - l) ; c = "#7fb2c9" if w > 1 else "#%02x%02x%02x" % (int(v - 34 * w), int(v - 6 * w), int(v - 26)); o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (X(x), Y(y + st), st * k + .5, st * k + .5, c))
            x += st
        y += st
    for r in s.roads: o.append('<polyline points="%s" fill="none" stroke="#d8c9ab" stroke-width="%.1f"/>' % (pt(r["line"]), r["width"] * k))
    for P, _, _ in s.houses: o.append('<polygon points="%s" fill="#a08a72" stroke="#4a4034"/>' % pt(P))
    for P in s.out: o.append('<polygon points="%s" fill="none" stroke="#a03c2c" stroke-dasharray="6 4"/>' % pt(P))
    for l in ("litter", "ground", "log", "shrub", "tree"):
        for i in s.items:
            if i["layer"] == l: r = max(i["piece"].size[:2]) * .5 * i["scale"]; o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" fill-opacity="%s"%s/>' % (X(i["x"]), Y(i["y"]), max(r * k * (.92 if l == "tree" else .8), 1.2), COLOURS[l], ".45" if l == "tree" else ".8", ' stroke="#33502c" stroke-width=".7"' if l == "tree" else ""))
    v = G.TO_SUN; cx, cy = W - 40, 40; o.append('<path d="M%.1f %.1fl%.1f %.1f" stroke="#d98a12" stroke-width="4"/><circle cx="%.1f" cy="%.1f" r="5" fill="#d98a12"/><text x="%.1f" y="%.1f" text-anchor="end" fill="#8a540a">towards the sun</text>' % (cx, cy, v[0] * 24, -v[1] * 24, cx + v[0] * 24, cy - v[1] * 24, cx - 10, cy)); o.append('<path d="M%d %.0f h%.0f" stroke="#222" stroke-width="3"/><text x="%.0f" y="%.0f">10 m</text>' % (m, H + 8, 10 * k, m + 10 * k + 8, H + 12)); x = m + 10 * k + 60
    for l in LAYERS: o.append('<circle cx="%.0f" cy="%.0f" r="6" fill="%s"/><text x="%.0f" y="%.0f">%s %d</text>' % (x, H + 8, COLOURS[l], x + 10, H + 12, l, sum(i["layer"] == l for i in s.items))); x += 100
    o.append('<text x="%d" y="%.0f">%s: dark ground never gets sun, blue is water. Not tested in Unreal.</text></svg>' % (m, H + 32, s.spec["name"].replace("_", " "))); return "\n".join(o) + "\n"


def species(): 
    with open(os.path.join(HERE, "species.json"), encoding="utf-8") as f: return json.load(f)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec"); p.add_argument("--out"); a = p.parse_args()
    with open(a.spec, encoding="utf-8") as f: spec = json.load(f)
    try: s = Site(spec, O.Pieces(), species(), os.path.dirname(os.path.abspath(a.spec))).build()
    except SpecError as e: sys.exit("spec error: %s" % e)
    L = s.layout(); D = write(s, L, a.out or os.path.join(HERE, "examples", spec["name"])); print("%s: %d plants of %d species %s, %.1f million triangles, %s" % (spec["name"], len(s.items), D["species"], D["plants"], D["triangles"] / 1e6, "all checks passed" if D["passed"] else "NOT passed")); [print("  ", "ok  " if c["ok"] else "FAIL", c["check"], "-", c["text"]) for c in D["checks"]]; [print("   %s: %d of %d plants drawn, %.1f of %.1f million triangles" % (k, v["drawn"], v["plants"], v["triangles_drawn"] / 1e6, v["triangles_all"] / 1e6)) for k, v in D["density_examples"].items()]; sys.exit(0 if D["passed"] else 1)


if __name__ == "__main__": main()
