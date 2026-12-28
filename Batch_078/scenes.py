#!/usr/bin/env python3
"""Assembly test and pictures of Batch_078.     python scenes.py [name] [--no-pictures] [--size 1280x720] [--samples 24]

A stretch of the gorge as in the concept picture of the pipe bridge: crags on both banks, a river that falls between boulders, the long pipe bridge of Batch_073, the main and the path
that follow the hillside round the spur. Works only inside the repository: it uses tools/placement and neighbouring batches. Writes validation/scenes/<name>/ (placements.csv, layout.json,
plan.svg) and previews/_assembly_<name>_<camera>.png. Ground beyond the pieces, distant water, haze and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def joints(L, text="every piece meets the next one"): g = L.gaps(); L.check(text, bool(g) and all(q["gap_mm"] < 1 and q["facing"] for q in g), "%d joints, widest gap %.2f mm" % (len(g), max((q["gap_mm"] for q in g), default=9999)))
def grid(x0, y0, st, nx, ny, fn, kind): z = [[round(fn(x0 + i * st, y0 + j * st), 3) for i in range(nx)] for j in range(ny)]; return dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "turf"], z=z, kind=[[int(kind(q)) for q in r] for r in z])
def sm(a, c, x): t = min(1, max(0, (x - a) / (c - a))); return t * t * (3 - 2 * t)


class _G(str):
    """G + "Wall16m_Cleft" gives the full name with the number it carries."""
    NO = dict(Wall=1121, FallenBlock=1123, ScreeFan=1125, Hillside=1130, Rapids=1141, BridgeLanding=1117, MainPipe_Straight=1247, MainPipe_IronStand=1247, MainPipe_Curve=1248, MainPipe_Bend=1248, MainPipe_Thrust=1248, MainPipe_Air=1249)
    def __add__(s, k): return "%d_Gorge_%s" % (next(v for q, v in s.NO.items() if k.startswith(q)), k)
G = _G("Gorge_"); ZP, XB = 17.56, -2.93          # path and bridge deck above the foot datum of the walls; middle of the bridge, 2.93 m before a joint of the main
def centre(x, y):
    """Distance from the middle line of the river (positive = south bank) and way along it: straight along +x to x = 32, bend of 45 degrees to the left (radius 14), straight on."""
    if x <= 32: return -y, x
    a = math.atan2(x - 32, 14 - y) if y < 14 or x > 32 else math.pi
    if 0 <= a <= math.pi / 4: return math.hypot(x - 32, y - 14) - 14, 32 + 14 * a
    k = math.sqrt(.5); px, py = 32 + 14 * k, 14 - 14 * k; u, v = (x - px) * k + (y - py) * k, -(x - px) * k + (y - py) * k; return -v, 32 + 14 * math.pi / 4 + u
def gorge(P):
    """Both banks: six walls and hillsides, inner and outer bend, end pieces, 11 river pieces, bridge, main with fittings, trees and shrubs."""
    L = O.Layout(P, "gorge"); N, S, R, B, M, T = [], [], [], [], [], []; n = lambda k, x, y, z=0., yaw=0.: L.put(k, (x, y, z), yaw)
    # north bank: walls from x = -16 to 32, spur, one wall behind it
    W = ["Wall16m_Cleft", "Wall16m_Pillar", "Wall16m_Buttress"]; H = ["Hillside16m_Outcrops", "Hillside16m_Meadow", "HillsideSpur_Left"]; w = None
    for i in range(3):
        w = L.put(G + W[i], (-16, 5, 0), 0, group="north") if w is None else L.join(G + W[i], "start", w, "end", "north"); N.append(w); x = -16 + 16 * i; N.append(L.put(G + H[i], (x, 5, 0) if i < 2 else (32, 5, 0), 0, group="north"))
    c = L.join(G + "WallBend45_Inner", "start", w, "end", "north"); a = L.join(G + "Wall16m_Pillar", "start", c, "end", "north"); h = L.put(G + "HillsideSpur_Right", a.pos, a.yaw, group="north"); N += [c, a, h, L.join(G + "WallEnd_Right", "start", a, "end", "north"), L.join(G + "WallEnd_Left", "end", N[0], "start", "north")]
    # south bank: seen from the river everything runs the other way round
    s = L.put(G + "Wall16m_Pillar", (0, -5, 0), 180, group="south"); S = [s, L.put(G + "Hillside16m_Meadow", s.pos, 180, group="south")]; e = s
    for k, q in (("Wall16m_Buttress", "Hillside16m_Outcrops"), ("Wall16m_Cleft", "Hillside16m_Meadow")): e = L.join(G + k, "end", e, "start", "south"); S += [e, L.put(G + q, e.pos, e.yaw, group="south")]
    o = L.join(G + "WallBend45_Outer", "end", e, "start", "south"); S += [o, L.put(G + "HillsideBend45_Outer", o.pos, o.yaw, group="south"), L.join(G + "WallEnd_Left", "end", o, "start", "south"), L.join(G + "WallEnd_Right", "start", s, "end", "south")]
    # river: falls 2.55 m from x = -24 to the end
    r = None
    for k in ("run", "flat", "run", "bar", "flat", "run", "run", "bend", "run", "flat"):
        nm = dict(run=G + "Rapids8m_Run", bar=G + "Rapids8m_BlockBar", flat="1141_River_Shallows", bend="1142_RiverBend45_FallenTree")[k]; r = L.put(nm, (-24, 0, 0), 0, group="river") if r is None else L.join(nm, "upstream", r, "downstream", "river"); R.append(r)
        R.append(L.put(dict(run=G + "Rapids8m_Run_Water", bar=G + "Rapids8m_BlockBar_Water", flat="1141_River_WaterSurface", bend="1142_RiverBend45_WaterSurface")[k], r.pos, r.yaw, group="river"))
    # the long pipe bridge of Batch_073
    A = "1117_PipeBridge_Long_"; t = L.put(A + "Tower", (XB, 24, ZP), -90, group="bridge"); f = L.put(A + "TowerFarBank", (XB, -24, ZP), 90, group="bridge"); d = L.put(A + "Deck8m", (XB, 24, ZP), -90, group="bridge"); B = [t, f, d]
    for _ in range(5): d = L.join(A + "Deck8m", "start", d, "end", "bridge"); B.append(d)
    B += [L.put(A + "Cables_%dof3" % (i + 1), (XB, 24 - 8 * i, ZP), -90, group="bridge") for i in range(3)] + [L.put(A + "Cables_%dof3" % (i + 1), (XB, -24 + 8 * i, ZP), 90, group="bridge") for i in range(3)] + [L.join(A + "BackStay16m", "tower", q, "land", "bridge") for q in (t, f)]
    B += [L.put(G + "BridgeLanding", (XB, 5, 0), 0, group="bridge"), L.put(G + "BridgeLanding_FarBank", (XB, -5, 0), 180, group="bridge")]
    # the main: leaves the tower, turns into the ledge and follows the hillside
    en = L.join("1248_MainPipe_Elbow90", "end", t, "pipe land", "main"); M.append(en); m = en; at = "start"
    for k in ("Straight8m", "Straight8m", "Straight8m", "Bend45", "Straight8m"): m = L.join(G + ("MainPipe_" + k), "start", m, at, "main"); at = "end"; M.append(m)
    es = L.join("1248_MainPipe_Elbow90", "start", f, "pipe land", "main"); M.append(es); m2 = es
    for k in ("Straight8m",) * 4: m2 = L.join(G + ("MainPipe_" + k), "start", m2, "end", "main"); M.append(m2)
    at = "end"
    for _ in range(4): m2 = L.join(G + "MainPipe_Curve11_R41", "end", m2, at, "main"); at = "start"; M.append(m2)
    def on(p, u, k, dz=0.): yw = math.radians(p.yaw); T.append(L.put(k, (p.pos[0] + u * math.cos(yw), p.pos[1] + u * math.sin(yw), p.pos[2] + dz), p.yaw, group="main"))
    for p in M:
        if "Straight8m" in p.piece.name: [on(p, u, G + "MainPipe_IronStand") for u in (.7, 3.0, 4.75, 7.3)]
    on(M[2], 6.0, G + "MainPipe_AirValve"); on(M[7], 2.0, G + "MainPipe_AirValve"); b = M[4]; q, rb = math.radians(b.yaw) + math.pi / 8, 5.976; c0 = (b.pos[0] - rb * math.sin(math.radians(b.yaw)), b.pos[1] + rb * math.cos(math.radians(b.yaw))); T.append(L.put(G + "MainPipe_ThrustBlock", (c0[0] + rb * math.sin(q), c0[1] - rb * math.cos(q), b.pos[2]), math.degrees(q), group="main"))
    # rocks at the foot of the crags and in the river
    K = [n(k, x, y, z, w) for k, x, y, z, w in ((G + "FallenBlocks_Heap", 9, 3.6, -.9, 0), (G + "FallenBlock_Single", -10.5, -3.6, -.5, 40), (G + "FallenBlock_Split", 21.5, -3.9, -1.6, 100), (G + "ScreeFan9m", -9.5, 5.2, -.4, 0), (G + "ScreeFan9m", 22, -5.2, -1.7, 180), (G + "FallenBlock_Single", 27, 3.7, -2.0, 160), (G + "FallenBlocks_Heap", 41.5, -2.6, -2.2, 220), (G + "FallenBlock_Split", 48.5, 14.4, -2.4, 30))]
    # trees and shrubs of other batches: on the hillsides, on ledges and at the foot
    V = [n(k, x, y, z, w) for k, x, y, z, w in PLANTS]; [setattr(p, "group", "plants") for p in V]; [setattr(p, "group", "rocks") for p in K]
    L.allow(*N, *S, *R, *B, *M, *T, *K, *V); joints(L); L.check("the deck of the bridge ends at the far tower", abs(d.link("end")[0][1] + 24) < .001, ""); L.check("the main leaves the elbow in the axis of the ledge", abs(en.link("start")[0][1] - 27.35) < .002 and abs(en.link("start")[0][2] - 17.10) < .002, "%.3f %.3f" % en.link("start")[0][1:]); L.check("the main ends exactly at the end of the spur piece", max(abs(a_ - b_) for a_, b_ in zip(m_end(M[5]), h.link("pipe end")[0])) < .003, "%s %s" % (m_end(M[5]), h.link("pipe end")[0])); L.check("the main ends exactly at the end of the hollow bank", max(abs(a_ - b_) for a_, b_ in zip(M[-1].link("start")[0], S[7].link("pipe start")[0])) < .003, "%s %s" % (M[-1].link("start")[0], S[7].link("pipe start")[0]))
    Yp, Zp = (7.6, 11., 16., 20.8, 23.6, 24., 27.2, 27.9, 30., 32., 40.), (14.8, 15.6, 16.0, 16.2, 16.2, 17.5, 17.5, 18.0, 20.5, 22.4, 24.8)
    def prof(y): return next((za + (zb - za) * (y - ya) / (yb - ya) for ya, yb, za, zb in zip(Yp, Yp[1:], Zp, Zp[1:]) if ya <= y <= yb), Zp[0] if y < Yp[0] else min(Zp[-1] + .30 * (y - Yp[-1]), 36.))
    def g(x, y):
        """Stand-in ground: hidden below the pieces, hill behind them; past their ends the hillside runs down into open country."""
        r, u = centre(x, y); past, up = u - (57 if r < 0 else 41), -14 - u; out = max(past, up, 0); r = abs(r); n_ = .5 * math.sin(x * .21 + 1.3 * math.sin(y * .13)) + .4 * math.sin(y * .27 + x * .05) + .8 * math.sin(x * .061 - y * .043); hi = min(prof(r - 5) + n_ * sm(37, 46, r), 36 + 2 * n_)
        if out <= 0: return round(hi * sm(34.5, 37.2, r) - 9 * (1 - sm(34.5, 37.2, r)), 3)
        o = max(out - 2, 0); t = sm(0, 1, o / (13 + .75 * max(r - 13, 0))); low = min(-.4 + .34 * max(r - 6, 0) + .8 * n_ * sm(7, 14, r), 40.) if r > 5.5 else (-4.2 if past > 0 else -1.3); return round(low - 1.6 * (1 - sm(9, 14, o)) if r < 12.5 else (hi - .22) * (1 - t) + low * t, 3)
    # behind the pieces: wooded far hills of Batch_076 and single trees on the stand-in ground
    F = [n("1140_FarHill_Wooded300m", x, y, z, w) for x, y, z, w in ((30, 100, 24, 0), (162, 40, 12, -135), (0, -100, 24, 180), (-190, 30, 8, 80))]; rnd = random.Random(78); at = []; kinds = ("1662_HalfCrownOak_StubSide", "1164_RockPine_EightPads", "1161_LyingCoastOak", "1173_SevenLayerPaleTree", "1179_TwinHangingBirch", "1195_ThornThicket_2m6", "1195_ThornThicket_2m6")
    for _ in range(4000):
        x, y = rnd.uniform(-70, 130), rnd.uniform(-95, 98); r, u = centre(x, y); past = max(u - (57 if r < 0 else 41), -14 - u)
        if len(at) >= 90 or abs(r) < 15 or (past < 14 and abs(r) < 42) or any(math.hypot(x - q[0], y - q[1]) < 7.5 for q in at): continue
        at.append((x, y)); F.append(n(rnd.choice(kinds), x, y, g(x, y) - .12, round(rnd.uniform(0, 360))))
    [setattr(p, "group", "backdrop") for p in F]; L.allow(*F, *V)
    cams = [dict(name="over_the_bridge", eye=[XB - .55, -20.5, ZP + 1.62], look=[XB + 11.5, 24, 14.6], lens=26, figure=[XB - .2, -13.4, ZP]), dict(name="down_the_river", eye=[-22.5, 2.2, 2.0], look=[20, -1.6, 7.6], lens=22, figure=[-12.6, -4.45, 0], exposure=1.0), dict(name="up_to_the_bridge", eye=[29, 1.0, .25], look=[-2.9, -.6, 10.4], lens=22, figure=[18.2, 4.5, -1.3], exposure=1.05), dict(name="round_the_spur", eye=[14.5, 32.6, ZP + 1.75], look=[38, 27.4, 16.4], lens=26, figure=[22.5, 30.9, ZP]), dict(name="from_the_air", eye=[-27, -37, 47], look=[23, 5, 5], lens=30)]
    return L, dict(haze=dict(start=40, depth=1500, colour=[.50, .43, .42]), water=-2.86, bed=-14, ground=[], ground_data=grid(-150, -130, 2, 180, 140, g, lambda z: z > 1.5), cameras=cams)
def m_end(p): return p.link("end")[0]
# (piece, x, y, z, yaw); heights measured on the meshes below them
PLANTS = [
    ("1164_RockPine_EightPads", -12.5, 17.5, 15.54, 30), ("1161_LyingCoastOak", 9.5, 16.5, 15.51, 200), ("1662_HalfCrownOak_StubSide", 20.5, 17.5, 15.59, 80), ("1664_CreepingPine_6m", 15, 9.2, 10.52, -95),
    ("2172_HangingConifer_WetRock", 4.2, 6.9, 8.28, 0), ("1195_ThornThicket_2m6", -7.5, 12.4, 13.98, 40), ("1195_ThornThicket_2m6", 1.5, 11.5, 14.53, 200), ("1671_LaidShrub_ThreeStools", 12.8, 12.2, 14.92, 20),
    ("1181_TussockGrass_OldFoot", 6, 9, 9.67, 0), ("1181_TussockGrass_OldFoot", -4.5, 9.4, 13.12, 60), ("0694_PurpleGlobes_SevenStems", 7.8, 24.4, 16.13, 0), ("1194_HeatherCushion_Woody", 17.5, 24.2, 16.13, 0),
    ("1194_HeatherCushion_Woody", 2.6, 23.8, 16.66, 90), ("1162_HollowGiantOak", -11, 36, 21.97, 20), ("1173_SevenLayerPaleTree", 6, 36, 21.11, 0), ("2662_StagheadOak_CableBrace", 17, 35.8, 21.05, 120),
    ("1179_TwinHangingBirch", -2, 35.4, 20.71, 60), ("1195_ThornThicket_2m6", 11.5, 33.8, 19.09, 10), ("1185_TrunkFern_17Fronds", 1.8, 33.5, 18.76, 0), ("1195_ThornThicket_2m6", 22.5, 33.9, 19.28, -30),
    ("0668_ThreeStemUmbrella", 27, 19.5, 16.09, 0), ("1669_CombedSnag_SpiralGrain", 30.5, 14, 15.1, 30), ("1161_LyingCoastOak", 27.05, 15.41, 15.23, 160), ("1164_RockPine_EightPads", 36.6, 22.84, 15.6, 70),
    ("1195_ThornThicket_2m6", 36.6, 15.06, 14.6, 30), ("1662_HalfCrownOak_StubSide", 24.58, 36.98, 21.02, 0), ("1195_ThornThicket_2m6", 22.6, 32.6, 17.84, 0), ("2172_HangingConifer_WetRock", 42.68, 14.64, 8.4, 0),
    ("1662_HalfCrownOak_StubSide", -12, -17, 15.6, 10), ("1161_LyingCoastOak", 10, -17.5, 15.54, 30), ("1164_RockPine_EightPads", 24.5, -16.5, 15.47, 100), ("1195_ThornThicket_2m6", -6.8, -12.2, 14.77, 90),
    ("1195_ThornThicket_2m6", 4.6, -12, 14.74, 10), ("1671_LaidShrub_ThreeStools", 16.5, -11.4, 14.51, 190), ("2172_HangingConifer_WetRock", -9.5, -6.9, 9.78, 180), ("1664_CreepingPine_6m", 8, -8.8, 9.45, 85),
    ("1181_TussockGrass_OldFoot", 1.2, -20.5, 16.24, 0), ("0694_PurpleGlobes_SevenStems", 0.8, -23.6, 16.19, 0), ("1194_HeatherCushion_Woody", 2.4, -22.4, 16.35, 40), ("1173_SevenLayerPaleTree", -11, -35.8, 20.98, 90),
    ("1162_HollowGiantOak", 11, -36, 21.97, 250), ("1179_TwinHangingBirch", 3, -35.2, 20.34, 0), ("1195_ThornThicket_2m6", 7, -33.8, 19.01, 60), ("2662_StagheadOak_CableBrace", 25, -35.6, 20.65, 10),
    ("1185_TrunkFern_17Fronds", -5.8, -33.4, 18.68, 0), ("1161_LyingCoastOak", 43, -13.5, 15.51, 60), ("1195_ThornThicket_2m6", 38, -9.3, 14.12, 0), ("1664_CreepingPine_6m", 50.5, 0.4, 9.5, 130),
    ("1185_TrunkFern_17Fronds", -6, 4.2, -0.62, 0), ("1185_TrunkFern_17Fronds", 14.5, -4.4, -1.73, 0), ("2171_RedRootThicket", 3.2, 4.6, 1.86, 20), ("2171_RedRootThicket", -14, -4.5, -0.45, 200),
    ("1184_GiantLeaves_NineLeaves", 17, 4.5, -1.69, 0), ("0670_UprightWillow", 24.5, -4.7, -1.13, 0)]
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(gorge=dict(start=[[-12, 30.6, ZP]], cell=.2, reach=[way("landing", XB, 28, ZP), way("middle of the bridge", XB, 0, ZP), way("south landing", XB, -28, ZP), way("path on the south bank", 10, -30.6, ZP), way("path in front of the spur", 24, 30.6, ZP)]))
SCENES = dict(gorge=gorge)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); bad = 0
    for n in a.names.split(",") if a.names else SCENES:
        L, view = SCENES[n](P); o = L.overlaps(); f = os.path.join(HERE, "validation", "scenes", n); L.check("no other pieces run into each other (bounding boxes)", not o, "%d pairs %s" % (len(o), [(x.piece.name, y.piece.name) for x, y in o][:6] if o else "")); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view, **({"walk": WALK[n]} if n in WALK else {}))); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(HERE, "previews", "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
