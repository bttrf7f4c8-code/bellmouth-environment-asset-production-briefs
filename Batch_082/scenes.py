#!/usr/bin/env python3
"""Eleven of the twelve layouts once more, with the pieces of this batch in their places.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Each function takes the finished layout of Batch_080 (which itself starts from Batch_079) and swaps, adds or moves pieces, so that the picture comes closer to the concept picture.
Works only inside the repository. Writes validation/scenes/<name>/ and previews/_assembly_<name>_<camera>.png."""
import re, argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_080", os.path.join(ROOT, "Batch_080", "scenes.py")); S80 = importlib.util.module_from_spec(s_); s_.loader.exec_module(S80); M = S80.M
Place, sm, grid, swap, drop, keep, add, tone, light, heights = M.Place, M.sm, M.grid, S80.swap, S80.drop, S80.keep, S80.add, S80.tone, S80.light, S80.heights
TREES = ("0162_TreePicture_BroadOak", "0168_TreePicture_LowSpreading", "0662_TreePicture_SlimYoungOak", "0162_TreePicture_BroadOak", "0164_TreePicture_SaltPine")
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def hills(L): return swap(L, "1140_FarHill_Wooded300m", "1140_FarHill_WoodedTrees300m")
def one(L, name): return next(q for q in L.items if name in q.piece.name)
def turned(P, C, w):
    """Corners of a local rectangle in the world."""
    c, s = math.cos(math.radians(w)), math.sin(math.radians(w)); return [[round(C[0] + x * c - y * s, 3), round(C[1] + x * s + y * c, 3)] for x, y in P]
def ship_hall(L, C, w, bays=4):
    """Glass ship hall of Batch_070 with the timber hull, stocks and scaffolding of Batch_071, on its own quay. C = middle of the mouth, w = yaw; the mouth looks along local -Y."""
    A, S = "1094_YardHall_", "1090_"; g = "ship hall"; o = Place(L, (C[0], C[1], 0.), w); b = o.put(A + "Bay6", 0, 0, 0, 0, g); o.join(A + "Portal", "bay", b, "front", g)
    for _ in range(bays - 1): b = o.join(A + "Bay6", "front", b, "back", g)
    o.join(A + "GlassGable", "bay", b, "back", g); h = o.put(S + "Stocks_TimberHull", 0, 12.6, 0, -90, g); yw = w - 90
    for i in range(11): o.q.append(L.put(S + "Stocks_KeelBlocks", h.link("keel block %d" % (i + 1))[0], yw, group=g))
    for i in range(5): o.q += [L.put(S + "Stocks_BilgeShore", h.link("shore starboard %d" % (i + 1))[0], yw, group=g), L.put(S + "Stocks_BilgeShore", h.link("shore port %d" % (i + 1))[0], yw + 180, group=g)]
    for side, x in ((-90, -3.32), (90, 3.32)):          # scaffolds on both sides of the hull
        y0 = 22.3 if side < 0 else 4.3; c = o.put(S + "Scaffold_Bay3m", x, y0, 0, side, g)
        for _ in range(5): c = o.join(S + "Scaffold_Bay3m", "bay behind", c, "next bay", g)
        o.join(S + "Scaffold_End", "last bay", c, "next bay", g)
    [o.put("0325_PlankStack", x, y, 0, a, g) for x, y, a in ((9.4, -3.4, 4), (-9.0, -3.8, 176), (-9.4, 9., 90))]
    [o.put("0082_QuayWall", -20 + 4 * i, -8, 0, 0, g) for i in range(10)]; [o.put("0082_QuayWall", -20, 40 - 4 * i, 0, -90, g) for i in range(12)]; L.allow(*L.items); return o


def harbour(L, v):
    hills(L); drop(L, "1094_FarHarbour_ShipHall"); C, w = (36.4, -69.4), -163.; far = lambda q: "FarHarbour_Steamer" in q.piece.name or ("FarSmoke_Stack30m" in q.piece.name and q.scale > .9)
    for q in L.items:
        if far(q): q.pos = (q.pos[0] + 13., q.pos[1] + 9., q.pos[2])                # the steamer lies further out, free of the hall
    ship_hall(L, C, w); v["ground"].append(dict(points=turned(rect(-19.9, -7.1, 40, 60), C, w), z=-.013, kind="paving"))
    tone(v, ("0247_CopperPipe", "M_BM_HarborCopperPatina", (2.1, .70, .42)), ("1094_YardHall", "M_BM_IronPaintGreen", (.7, 1.25, 1.1)))
def engine(L, v):
    hills(L); drop(L, "1010_FarTown"); add(L, "town", ("1010_FarTown_LooseHillside176m", 17.9, 34.5, 2.2, -44))
    f = Place(L, (-45.4, -45.0, -.012), 64.2); g = "net gallery"; G = "0091_NetGallery_"; x0 = 31.4; o = one(L, "OutfallWater"); at = o.pos; drop(L, "1260_PumpHall_OutfallWater")
    add(L, "base", ("1260_PumpHall_OutfallCascade", *at, 0)); b = [f.put(G + "Bay3m", x0 + 3 * i, 3.38, 0, 0, g) for i in range(4)]; f.put(G + "EndPost", x0 + 12, 3.38, 0, 0, g); [f.put(G + "Cloth3m", x0 + 3 * i, 3.38, 0, 0, g) for i in (0, 1, 3)]
    for i, k in ((0, "Pale"), (1, "Red"), (2, "Pale")): p = b[i].link("net_beam")[0]; L.put(G + "HangingNet" + k, p, 64.2, group=g)
    L.allow(*L.items)
def street(L, v):
    """Large pale setts, a stone channel with running water along the wash place, the wide awning, a lantern on a long arm; seen from the trough, and the street falls far enough to show the sea above the glass hall."""
    road = [L.put("0101_PaleSettRoad_4m_" + "AB"[i % 2], (9.6 - 4 * i, -.45, 0.), 180, group="road") for i in range(5)]
    for i in range(9): L.put("0110_DrainageChannel", (-7.0 + 2 * i, 1.55, 0.), 0, group="road"); L.put("0110_DrainageChannel_RunningWater2m", (-7.5 + 2 * i, 1.55, 0.), 0, group="road")
    L.put("0110_DrainageChannel_RunningWater_IntoGrate", (10.5, 1.55, 0.), 0, group="road"); L.put("0111_DrainGrate", (11.0, 1.55, 0.), 0, group="road")
    drop(L, "1063_BakeryFront_Awning"); f = one(L, "1063_BakeryFront_Front"); L.put("1063_BakeryFront_AwningFullWidth", f.at((3.5, 0, 2.42)), f.yaw, group="bakery")
    q = one(L, "1241_WashFountain_ArcadeBay"); L.put("1241_WashFountain_ArcadeStart", q.pos, q.yaw, group="wash")
    for q in L.items:                                                           # hall further away and lower: the sea shows above its roof
        if q.group == "hall": q.pos = (q.pos[0] + 16., q.pos[1], -7.2)
    def g(x, y):
        z = -7.2 * sm(26, 74, x); z = z - 14 * sm(100, 108, x) - 14 * sm(24, 40, abs(y)) * sm(40, 60, x) - .012
        if -7 <= x <= 11 and -2 <= y <= 2: z = -.10 if y < 1.2 else -.25          # room for the sett plates and the channel
        return round(z, 3)
    v["ground_data"] = dict(grid(-20, -60, 1.0, 130, 121, g, lambda z: 0), kinds=["paving"] * 2); v["cameras"] = [dict(name="wash_place_and_tram", eye=[-3.7, 1.05, 2.28], look=[9, 3.55, .98], lens=21, exposure=.80)]
    for q in L.items:
        if "0175_PlaneBough" in q.piece.name: q.pos = (-1.75, 3.45, 3.95)
        if "0401_Handcart" in q.piece.name: q.pos = (.95, -1.55, 0)
        if q.group == "houses" and q.pos[0] > 34: q.pos = (q.pos[0], q.pos[1], round(g(q.pos[0] - (4 if q.pos[1] < 0 else -4), 0), 2))
    drop(L, "0256_HoodedWallLantern"); L.put("1256_HoodedLantern_ScrollArm", (10.0, -2.545, 3.55), 180, group="bakery"); L.allow(*L.items)
def market(L, v):
    """Low tide: the pier stands high on its piles above a wide beach; the counter in the middle, scale to its right, lamps on the left."""
    hills(L); swap(L, "0362_FishCounter_MackerelOnIce", "0362_FishCounter_SilverMackerelInLumpIce"); t = one(L, "0362_IceTub_Zinc"); L.put("0362_LumpIce_Heap", t.at((0, 0, .225)), 0, group="stall"); ring = {i + 1: x for i, x in enumerate((-1.05, -.35, .45, 1.1))}
    for q in L.items:
        if "0363_HangingScale" in q.piece.name: q.pos = (ring[3], *q.pos[1:])
        if "0264_MarketLamp" in q.piece.name and q.pos[0] > 0: q.pos = (ring[2], *q.pos[1:])
    def g(x, y): d = y - 3.4 - 3.2 * sm(9, 24, x) + .8 * math.sin(x * .3); z = -.02 - 1.3 * sm(.1, 4, d) - 3.0 * sm(3, 17, d) + .06 * math.sin(x * .9 + y * .7) * sm(1, 4, d); far = math.hypot((x - 40) / 1.6, y - 118) + 5 * math.sin(x * .05); h = -4.4 + 13.4 * (1 - sm(10, 62, far)); return round(max(z if y < 60 else -9, h if y > 40 else -9), 3)
    for q in L.items:
        if q.group in ("rocks", "birds"): q.pos = (q.pos[0], q.pos[1], round(g(*q.pos[:2]) - .22 * q.scale * (q.group == "rocks"), 3))
    M.rocks(L, g, 30, 21, (2, 6, 34, 17), lambda x, y, z: -2.9 < z < -1.2, ("0123_LimestoneBoulder", "0124_AngularRockCluster"), (.3, .95), .22, "rocks", 1.6); M.rocks(L, g, 9, 22, (4, 5, 20, 13), lambda x, y, z: -2.15 < z < -1.0, ("0421_Gull_Standing", "0421_Gull_Resting"), (1., 1.), 0., "birds", 1.2)
    M.rocks(L, g, 110, 23, (-50, 84, 130, 160), lambda x, y, z: z > 1.5 and not (4 < x < 58 and y < 121), TREES, (.75, 1.1), .1, "far", 4.2); v["ground_data"] = dict(grid(-70, -20, 1.0, 215, 195, g, lambda z: z > .2), kinds=["M_BM_SandDry", "meadow"]); v["water"], v["bed"] = -2.15, -6.
    L.put("0379_MarketCloth_TornCream", (2.6, -1.2, 0.), 20, group="stalls"); c = v["cameras"][0]; c.update(eye=[-.30, -2.30, 1.74], look=[2.45, 4.4, .42], lens=21); L.allow(*L.items)
def garden(L, v):
    """The path bends to the left along a quick little stream behind a stone kerb; the striped cloth hangs over the edge of the table; dark shutters."""
    hills(L); q = one(L, "0271_GardenTable"); drop(L, "0299_TeaTowel"); add(L, "table", ("0271_TableCloth_BlueStripes_OverTheEdge", *q.at((-.40, -.418, .748)), q.yaw)); r = random.Random(82); Y0 = 2.0
    keep(L, lambda q: q.group != "rill" and not (q.group == "path" and q.pos[0] < .5 and q.pos[1] > Y0)); K = "0641_GardenStream_StoneKerb_"; e = L.put("0102_FlagPath_CurveR4_22", (0, Y0, 0), 90, group="path"); arc = [e] + [L.join("0102_FlagPath_CurveR4_22", "start", e, "end", "path")]; e = arc[-1]; at, w = e.link("end")
    run = [L.put("0102_FlagPath_" + "AB"[i % 2], (at[0] - .7071 * (1 + 2 * i), at[1] + .7071 * (1 + 2 * i), 0), 135 + 90 * (i % 2), group="path") for i in range(5)]
    [L.put(K + "Straight2m", (0, Y0 - 2 - 2 * i, 0), 90, group="stream") for i in range(1)]; [L.put(K + "CurveR4_22", p.pos, p.yaw, group="stream") for p in arc]; [L.put(K + "Straight2m", (at[0] - .7071 * 2 * i, at[1] + .7071 * 2 * i, 0), 135, group="stream") for i in range(5)]
    on = lambda s, d: (at[0] - .7071 * s - .7071 * d, at[1] + .7071 * s - .7071 * d)              # beside the straight run: way, distance to the left
    def clear(q):
        x, y = q.pos[:2]; d = -.7071 * (x - at[0]) - .7071 * (y - at[1]); s = -.7071 * (x - at[0]) + .7071 * (y - at[1]); c = math.hypot(x + 4, y - Y0); return not ((s > -.3 and -1.2 < d < 2.75) or (Y0 - .3 < y < at[1] + 1.5 and 1.35 < c < 5.2 and x < 1.2) or (y <= Y0 and -2.7 < x < 1.1 and y > -.4))
    keep(L, lambda q: q.group != "plants" or "Bough" in q.piece.name or "Fig" in q.piece.name or "Ivy" in q.piece.name or "Wisteria" in q.piece.name or "Lavender" in q.piece.name and q.pos[0] > .9 or clear(q))
    for x, y, z_, w_, s in ((-2.05, -.28, -.08, 70, .30), (-1.42, -.18, -.26, 200, .22), (-1.72, -.42, -.24, 10, .20), (-2.6, .3, -.12, 120, .34)): L.put("0123_LimestoneBoulder", (x, y, z_), w_, group="stream", scale=s)
    for k, s, d in (("0188_RosemaryShrub_Upright", .4, 3.3), ("1200_GreenMeadow_WhiteUmbels", 1.3, 3.1), ("0194_Lavender_MoundFullBloom", 2.2, 3.2), ("0194_Lavender_MoundFullBloom", 3.1, 3.3), ("0188_RosemaryShrub_Upright", 4.2, 3.5), ("0185_WoodlandFern", 1.0, 2.9), ("0185_WoodlandFern", 3.7, 2.9), ("1192_RedFlowerBush_55Flowers", 2.4, 4.6), ("0171_WetlandShrub", .6, 4.6), ("0194_Lavender_MoundFullBloom", 5.2, 3.2), ("0171_WetlandShrub", 5.6, 4.6)): add(L, "plants", (k, *on(s, d), -.05, r.randrange(360)))
    for k, x, y in (("0185_WoodlandFern", -2.95, .5), ("1200_GreenMeadow_WhiteUmbels", -3.1, 1.5), ("0188_RosemaryShrub_Upright", -3.5, 2.6), ("0194_Lavender_MoundFullBloom", -3.0, 2.3), ("0171_WetlandShrub", -4.3, 1.2), ("0185_WoodlandFern", -2.95, 3.2)): add(L, "plants", (k, x, y, -.05, r.randrange(360)))
    P = [[1.0, 2.0], [1.0, 3.0], [4.6, 4.4], [2.4, 7.7], [-1.0, 9.4], [-.45, 7.55], [.7, 5.5]]
    def seg(x, y, a, b): u = min(max(((x - a[0]) * (b[0] - a[0]) + (y - a[1]) * (b[1] - a[1])) / math.dist(a, b) ** 2, 0), 1); return math.hypot(x - a[0] - u * (b[0] - a[0]), y - a[1] - u * (b[1] - a[1]))
    def inside(x, y): n = 0; return sum((p[1] > y) != (q[1] > y) and x < (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1]) + p[0] for p, q in zip(P, P[1:] + P[:1])) % 2 == 1
    def grass(x, y):          # small patches of turf where only bare ground showed between the paths
        way = min(seg(x, y, (0, -6), (0, Y0)), seg(x, y, at[:2], (at[0] - 7, at[1] + 7)), abs(math.hypot(x + 4, y - Y0) - 4) if x > -4 and Y0 < y < at[1] + .3 else 9); far = seg(x, y, (.6, 7.6), (3.9, 2.6)); edge = min(seg(x, y, p, q) for p, q in zip(P, P[1:] + P[:1]))
        return way > 1.42 and far > 1.36 and not inside(x, y) and edge > .22 and not (x < .9 and y < at[1] and x < 0)
    for box in ((.9, -5.6, 2.3, 2.2), (-1.6, 4.6, 2.2, 9.9)): M.lawn(L, lambda x, y: -.012, box, grass, 83, .62, scale=(.40, .50))
    v["ground"] = v.get("ground", []) + [dict(points=[[1.0, 2.0], [1.0, 3.0], [4.6, 4.4], [2.4, 7.7], [-1.0, 9.4], [-.45, 7.55], [.7, 5.5]], z=-.012, kind="paving")]
    for q in L.items:          # the clock hangs on the third column of the glass porch (Batch_079 had its plate in the air between two columns)
        if "1280_BracketClock" in q.piece.name: q.pos = (4.668, 6.182, 3.0)
    for x in (2., 6., 10., 14., 18.): L.put("1213_FieldWall_DryStoneRail", (x, -10., -.03), 0, group="far wall")          # the far side of the garden, seen from the terrace
    for x, y, w_, s in ((7.6, -6.2, 40, 1.), (12.4, -4.6, 160, .92), (17.2, -6.8, 280, 1.05), (11.0, -8.0, 95, .85)): L.put("0166_OrchardTree", (x, y, -.04), w_, group="orchard", scale=s)
    for k, x, y in (("0171_WetlandShrub", 4.6, -9.0), ("1192_RedFlowerBush_55Flowers", 9.0, -9.1), ("0171_WetlandShrub", 14.6, -9.0), ("0188_RosemaryShrub_Upright", 5.6, -8.9), ("1200_GreenMeadow_WhiteUmbels", 7.0, -8.6), ("1200_GreenMeadow_WhiteUmbels", 12.6, -8.8)): add(L, "orchard", (k, x, y, -.05, r.randrange(360)))
    M.lawn(L, lambda x, y: -.012, (2.9, -8.4, 18., 1.6), lambda x, y: seg(x, y, (8.1, 9.3), (13.2, 1.7)) > 4.4 and not (x < 4.6 and y > -1.6), 84, 1.55, scale=(.85, 1.1))
    v["tint"] = [q for q in v["tint"] if "1038" not in q["asset"]]; tone(v, ("1038_LouvredScreen", "M_BM_PaintedTimber_DeepGreen", (.16, .36, .30)), shine=.15); L.allow(*L.items)
def wing_wall(L, v, z0, p0=(17.46, -2.75), w=-25.):
    """Stone wing wall that holds the road bank behind the bridge, stepped down with the slope; ground, ivy and shrubs to fit. The stand-in ground of Batch_079 had a bare 5 m step here, and its gravel beds hung over a hollow."""
    c, s = math.cos(math.radians(w)), math.sin(math.radians(w)); at = lambda t, d: (round(p0[0] + t * c - d * s, 3), round(p0[1] + t * s + d * c, 3)); top = (0., -.55, -1.25); g0 = v["ground_data"]
    def nat(x, y):          # the river bank without the road bank (the formula of Batch_079)
        m = 5.5 - 11 * sm(8, 60, y) + 4 * sm(60, 110, y); u = abs(x - m) - 5.9 - 2.2 * sm(4, 14, y) - 2.0 * sm(3.2, 9, -y) + 4.2 * sm(-2.5, -7, y) * sm(0, 3, x - m); n = .5 * math.sin(x * .33 + 1.1 * math.sin(y * .21)) + .3 * math.sin(y * .52 - x * .17); return -6.1 + 1.55 * sm(-.4, 2.2, u + .4 * n) + 2.3 * sm(3.2, 14, u) + 4.0 * sm(12, 40, u) + 7 * sm(36, 90, u) + .22 * n
    beds = []
    for q in L.items:
        if "0156_StreamGravelBed" in q.piece.name:          # the two rear beds dip under the front ones instead of lying on them like slabs
            a = 5. if q.pos[1] > -8 else 0.; beds.append((*q.pos, math.tan(math.radians(a))))
            if a: q.roll, q.pitch = (a, 0.) if abs(q.yaw) < 1 else (0., a); q.R = O.matrix(q.yaw, q.pitch, q.roll)
    def g(x, y):
        t, d = (x - p0[0]) * c + (y - p0[1]) * s, -(x - p0[0]) * s + (y - p0[1]) * c; h = z0(x, y)
        if 17.2 < x < 18 and abs(y) < 2.3: h = -.05
        elif x < 17.7 and x > 16.4 and -9 < y < -2: h = min(h, nat(x, y))          # the old grid had half a step here
        elif t > 0 and y < 0:
            if d > .5 and t < 15 and d < 9: h = max(h, (top[min(int(t / 4), 2)] - .06) * (1 - sm(12, 15, t)) + h * sm(12, 15, t))
            elif d <= .5 and t < 13 and y > -14: h = min(h, nat(x, y))
        if x < -.6 and 2.9 < abs(y) < 9.2: k = sm(0, 6, -.6 - x); h = min(h, nat(x, y)) * (1 - k) + h * k          # the same step at the other end of the bridge
        E = sorted((max(abs(x - bx), abs(y - by)) - 1.95, bz + (y - by) * a) for bx, by, bz, a in beds); under = [bz for e, bz in E if e <= 0]
        if under: h = max(h, min(under) - .03)
        elif E and E[0][0] < 1.5: h = max(h, E[0][1] - .03 - 1.4 * E[0][0] ** 1.3)
        return round(h, 3)
    x0, y0, st = g0["x0"], g0["y0"], g0["step"] / 2; nx, ny = 2 * len(g0["z"][0]) - 1, 2 * len(g0["z"]) - 1; K = g0["kind"]
    Z = [[g(x0 + st * i, y0 + st * j) for i in range(nx)] for j in range(ny)]; k_ = lambda i, j: K[min(j // 2, len(K) - 1)][min(i // 2, len(K[0]) - 1)]
    g0.update(step=st, nx=nx, ny=ny, z=Z, kind=[[1 if Z[j][i] > -1.6 and 17 < x0 + st * i < 34 and -10 < y0 + st * j < -2 else k_(i, j) for i in range(len(K[0]) * 2 - 1)] for j in range(len(K) * 2 - 1)])
    for k in range(3): L.put("0082_QuayWall", (*at(4 * k, 0), top[k]), w, group="bridge")
    drop(L, "2196_TreeIvy_WallTop"); keep(L, lambda q: not (q.group in ("trees", "plants") and 17.2 < q.pos[0] < 31 and -9.5 < q.pos[1] < -2.4))
    for t, d, h, k, r, sc in ((1.1, -.10, -3.0, "1196_IvyWall_OldStems", 0, 1.1), (3.6, -.10, -2.9, "1196_IvyWall_OldStems", 0, .95), (8.2, -.10, -3.1, "1196_IvyWall_OldStems", 0, 1.0), (.55, -.06, .02, "0196_WallIvyStrand", 0, 1.), (2.5, -.06, .02, "0196_WallIvyStrand", 0, .9), (5.3, -.06, -.53, "0196_WallIvyStrand", 0, 1.), (6.7, -.06, -.53, "0196_WallIvyStrand", 0, .8)): L.put(k, (*at(t, d), h), w + r, group="plants", scale=sc)
    for i in range(16):          # shrubs on the bank behind the wall, their twigs hang over the coping
        x, y = at(.9 + .82 * i, 1.75 + .5 * (i % 2) + .2 * math.sin(5.3 * i) + (.70 if (i * i + i // 3) % 3 == 1 else 0)); L.put(("0171_WetlandShrub", "1195_ThornThicket_2m6", "1200_GreenMeadow_WhiteUmbels")[(i * i + i // 3) % 3], (x, y, round(g(x, y) - .06, 2)), 47 * i % 360, group="plants", scale=round(.92 + .15 * math.sin(2.7 * i), 2))
    for q in L.items:
        if q.group in ("trees", "plants") and -6.8 < q.pos[0] < -.6 and 2.8 < abs(q.pos[1]) < 9.4: q.pos = (q.pos[0], q.pos[1], round(g(*q.pos[:2]) - .06, 3))
    for i in range(9):
        x, y = -1.5 - .62 * i, 3.7 + 1.5 * (i % 3) + .3 * math.sin(4.1 * i); L.put(("0171_WetlandShrub", "1195_ThornThicket_2m6")[i % 2], (round(x, 2), round(y, 2), round(g(x, y) - .08, 2)), 53 * i % 360, group="plants", scale=round(.95 + .15 * math.sin(2.1 * i), 2))
    R = random.Random(56); near = [q for q in L.items if q.group == "stones"]          # stones along the edge of the shingle, down to the water
    for i in range(95):
        x, y = R.uniform(8.3, 9.75), R.uniform(-10.9, -4.1); big = i % 3 == 0; k = "0123_LimestoneBoulder" if big else R.choice(("0124_AngularRock_A", "0124_AngularRock_B", "0124_AngularRock_C")); c_ = round(R.uniform(.14, .32) if big else R.uniform(.30, .75), 3); near.append(L.put(k, (round(x, 2), round(y, 2), round(g(x, y) - (.12 if big else .05) * c_, 3)), R.randrange(360), group="stones", scale=c_))
    L.allow(*near)
    for i in range(9):           # low growth at the foot
        x, y = at(.7 + 1.35 * i, -.75 - .35 * (i % 3)); L.put(("0193_CreamMeadowTuft", "1200_GreenMeadow_WhiteUmbels", "0183_DryGrassTuft")[i % 3], (x, y, round(g(x, y) - .03, 2)), 71 * i % 360, group="plants", scale=round(1. + .2 * math.sin(3.3 * i), 2))
    return g
def river(L, v):
    """From close to the arch, so that it spans the picture; woods in place of the meadow hills behind it."""
    drop(L, "1140_FarHill"); z = heights(v); add(L, "far", ("1140_FarHill_WoodedTrees300m", 40, 262, -6, 4), ("1140_FarHill_WoodedRidge420m", -190, 330, -10, 30), ("1140_FarHill_WoodedRidge420m", 270, 330, -10, -26)); tone(v, ("0124_AngularRock_", "M_BM_LimestoneWeathered", (.58, .50, .42)), ("1116_StoneBridge_", "M_BM_LimestoneWeathered", (1.12, .98, .50)), ("0082_QuayWall", "M_BM_LimestoneWeathered", (1.12, .98, .50)), ("ClampedPipe", "M_BM_IronPaintGreen_MainPipe", (.62, .62, .50)), ("0907_CanopyPunt", "M_BM_SailCanvas", (.95, .58, .22)))
    M.rocks(L, z, 330, 51, (-68, 62, 69, 119), lambda x, y, h: h > -3.4, TREES, (.8, 1.15), .1, "trees", 4.4); M.rocks(L, z, 26, 52, (-40, 26, 60, 62), lambda x, y, h: h > -3.6, ("0162_MatureBroadOak", "0662_SlimYoungOak", "2162_ButtressOak_FloodLine"), (.8, 1.1), .25, "trees", 5.5); M.rocks(L, z, 40, 53, (-46, 13, -5, 60), lambda x, y, h: h > -4.3, ("0162_MatureBroadOak", "0662_SlimYoungOak", "0170_LeaningWillow"), (.75, 1.0), .25, "trees", 4.6); M.rocks(L, z, 60, 54, (-40, 11, 40, 40), lambda x, y, h: h > -4.6, ("0171_WetlandShrub", "1200_GreenMeadow_WhiteUmbels", "1186_ReedWall_2m"), (.8, 1.2), .1, "plants", 2.0)
    keep(L, lambda q: not ("Reed" in q.piece.name and q.pos[1] < -2.5)); add(L, "plants", *(("0186_ReedCluster", x, y, -5.55, w) for x, y, w in ((4.12, -4.95, 0), (4.40, -4.80, 90), (3.92, -4.05, 200), (3.45, -3.30, 40), (4.72, -4.95, 130))))
    M.rocks(L, z, 170, 55, (17, -14, 62, 34), lambda x, y, h: h > -3.9, ("0162_MatureBroadOak", "0662_SlimYoungOak", "1195_ThornThicket_2m6", "0171_WetlandShrub"), (.7, 1.05), .2, "trees", 2.9)
    z = wing_wall(L, v, z)
    for x, y, w, s in ((8.35, -4.75, 130, .60), (9.35, -5.6, 250, .85), (8.7, -6.2, 70, .42), (10.3, -4.7, 300, .66)): L.put("0123_LimestoneBoulder", (x, y, round(-5.02 - .32 * s, 3)), w, group="stones", scale=s)
    L.put("0123_LimestoneBoulder", (7.5, -5.55, -5.90), 20, group="stones", scale=1.05)          # stands on the river bed, its top just breaks the water
    for q in L.items:
        if "0186_ReedCluster" in q.piece.name and q.pos[1] < -2.5: q.scale = .95 if q.pos[0] < 4.0 else .85 if q.pos[0] < 4.2 else .74 if q.pos[0] < 4.5 else .62
    o = Place(L, (5.2, 4.6, -5.0), 24)          # goods in the boat, high enough to be seen over its side
    for n, x, y, h, w in (("0861_DoorstepCrates_Apples", -.10, -.24, .262, 0), ("0861_DoorstepCrates_Apples", .57, .06, .266, 180), ("0361_PearCrate_Heaped", -.12, .24, .276, 4)): o.put(n, x, y, h, w, "boat")
    v["cameras"] = [dict(name="under_the_arch", eye=[4.7, -6.5, -3.85], look=[8.5, .6, -2.45], lens=14.5, exposure=1.25)] + [q for q in v["cameras"] if q["name"] == "from_the_shingle"]; v["water_colour"] = [.030, .027, .017]; light(v, 1.6, 0.); q = v["ground_data"]; q["kinds"] = ["forest", "turf", "M_BM_RiverPebbles", "grass"]
    for j, row in enumerate(q["kind"]):          # pebbles where the shingle lies, grass on the bank behind the first arch
        for i in range(len(row)):
            x, y = q["x0"] + q["step"] * i, q["y0"] + q["step"] * j; h = q["z"][min(j, len(q["z"]) - 1)][min(i, len(q["z"][0]) - 1)]
            if 7 < x < 19 and -15 < y < -2.4 and h < -3.4: row[i] = 2
            elif -9 < x < 1 and 2.4 < y < 10: row[i] = 3
    r = random.Random(57)          # tufts on that bank, for the eye that looks up the river from the shingle
    for i in range(34): x, y = r.uniform(-4.6, -.7), r.uniform(3.0, 6.2); L.put(("0193_CreamMeadowTuft", "0183_DryGrassTuft", "1200_GreenMeadow_WhiteUmbels")[i % 3], (round(x, 2), round(y, 2), round(z(x, y) - .05, 2)), r.randrange(360), group="plants", scale=round(r.uniform(.9, 1.3), 2))
def pumphall(L, v):
    """The hall once more, two bays longer, with the wide basins of this batch."""
    H = "1260_PumpHall_"; N = 7; X = 4 * (N + 2); keep(L, lambda q: q.group == "far"); hills(L); p = lambda k, x, y=0., z=0., w=0., g="floor": L.put(H + k, (x, y, z), w, group=g)
    [p("ArchedBay", 4 * k, g="hall") for k in range(N + 2)]; p("EntranceGable", 0, g="hall"); p("EndWall", X, g="hall"); p("FloorBay", 0); p("FloorBay", X, w=180); [p("BellLamp_GreenCage", 4 * k + 2, 0, 8.40, g="lamps") for k in range(N + 2)]
    p("WalkBay_OpenStart", 4); [p("WalkBay", 4 * k) for k in range(2, N + 1)]; [p("WideBasin_EndWall", x, e * 2.6125, 0, w) for x, w in ((4.30, 90), (X - 4.30, -90)) for e in (-1, 1)]
    for e, row in ((1, "PMCPMCP"), (-1, "PMCPMCP")):          # P pump set, M big main, C curtain only
        for k, c in enumerate(row, 1):
            p("WideBasin_" + ("MainBay" if c == "M" else "CurtainBay"), 4 * k + (0 if e > 0 else 4), e * 4.25, 0, 0 if e > 0 else 180)
            if c == "P": p("PumpSet", 4 * k + (2.1 if e > 0 else 1.9), e * 5.49, .35, 0 if e > 0 else 180, "machines")
    add(L, "floor", ("2304_BlanketPile_Rumpled", 7.30, 1.50, .34, 70), ("0300_ZincPail_WashCloth", 7.72, .985, .34, 60)); L.allow(*L.items)
    v["lamps"] = [dict(at=[4 * k + 2, 0, 6.5], watt=80) for k in range(N + 2)] + [dict(at=[4 * k + 2, e * 3.0, 1.6], watt=22) for k in range(1, N + 1) for e in (-1, 1)]; v["water_colour"] = [.012, .21, .20]
    v["tint"] = [q for q in v.get("tint", []) if "LinenCloth" not in q["asset"]]; add(L, "far", ("1010_FarTown_LooseHillside176m", 150, 62, -9, -58), ("1140_FarHill_WoodedTrees300m", 330, 170, -10, -50)); tone(v, ("1260_PumpHall_WideBasin", "M_BM_WaterSurface", (.2, 1.9, 1.8))); v["sky"].update(sun=[56, 17], energy=17.)
    for q in v["tint"]: q.update(clear=.9) if q["material"] == "M_BM_HallGlass" else None
    v["cameras"] = [dict(name="along_the_walk", eye=[2.9, .16, 2.02], look=[24, -.10, 1.05], lens=20, exposure=.80), dict(name="weirs", eye=[8.6, .3, 1.85], look=[15.5, 5.6, .5], lens=22, exposure=.9)]
def ground_plants(L, v, above=.33, below=1.5, top=1.0):
    """Plants and trees that stand a little above the new ground, or deep in it, go down (up) to it; what hangs on walls or boughs stays."""
    z = heights(v)
    for q in L.items:
        if q.group in ("plants", "trees") and not any(k in q.piece.name for k in ("Bough", "Ivy", "Wisteria", "Reed", "FlowerVerge")):
            e = q.pos[2] - z(*q.pos[:2])
            if above < e < top or e < -below: q.pos = (*q.pos[:2], round(z(*q.pos[:2]) - .06, 3))
def farm(L, v):
    """Wide river mouth in place of the flat far bank: the town lies low along the water, wooded hills run down to the sea behind it."""
    hills(L); z0 = heights(v); wet = lambda x, y: sm(64, 74, y + 3 * math.sin(x * .09)) * (1 - sm(34, 60, x + .10 * (y - 70) + 5 * math.sin(y * .06))) * (1 if y < 236 else 0)
    def g(x, y): a = wet(x, y); return round((1 - a) * z0(x, y) - 4.8 * a, 3)
    drop(L, "1010_FarTown"); drop(L, "1014_FarTown_Farm"); drop(L, "1260_FarSmoke"); keep(L, lambda q: not (q.group in ("trees", "fields") and q.pos[1] > 62 and (wet(*q.pos[:2]) > .02 or g(*q.pos[:2]) < -1.9)))
    o = Place(L, (14, 196, -.35), -13); o.put("1010_FarTown_LowShore200m", 0, 0, 0, 0, "town"); [o.smoke(x, y, z, w, s) for x, y, z, w, s in ((-46, 22, 13, 20, .34), (-8, 40, 18, 12, .40), (31, 18, 12, 26, .30))]
    o.put("1094_FarHarbour_ShipHall", -116, 34, -1.9, -62, "harbour"); o.put("1093_FarHarbour_Crane_JibOut", -98, 3, -1.9, 160, "harbour"); o.put("1093_FarHarbour_Crane_JibUp", -132, 8, -1.9, 120, "harbour")
    add(L, "hills", ("1140_FarHill_WoodedRidge420m", 165, 292, -4, -14), ("1140_FarHill_WoodedTrees300m", 128, 222, -4, -28), ("1140_FarHill_WoodedRidge420m", -40, 700, -16, 4)); drop(L, "1140_FarHill_Fields280m"); keep(L, lambda q: not ("WoodedTrees300m" in q.piece.name and q.pos[0] > 170))
    M.rocks(L, g, 26, 41, (40, 74, 104, 150), lambda x, y, z: z > -1.3, TREES, (.75, 1.05), .1, "trees", 5.5); v["ground_data"] = dict(grid(-120, -12, 1.5, 200, 176, g, lambda z: z > -3.4), kinds=["earth", "meadow"]); L.allow(*L.items); ground_plants(L, v)
def airfield(L, v):
    """Town flat and wide between the end of the runway and the sea, hangar and aeroplane nearer, deep green field."""
    hills(L); z0 = heights(v); n = lambda x, y: math.sin(x * .021 + 1.3 * math.sin(y * .017)); g = lambda x, y: round(z0(x, y) + (15 * sm(230, 330, x + 14 * n(x, y)) - 15 * sm(318, 360, x) - 4.0 * sm(172, 204, x) * (1 - sm(318, 330, x))) * (y < 190), 2)
    drop(L, "1010_FarTown"); drop(L, "1009_FarTown"); drop(L, "1260_FarSmoke"); drop(L, "1140_FarHill_Fields280m"); town = lambda x, y: 196 < x < 312 and y < 108
    for q in L.items:
        d = (-30., -14.) if q.group == "hangar" else (-19., -9.5) if q.group == "plane" else (-28., -16.) if "Cypress" in q.piece.name else (-22., 0.) if q.group == "harbour" else None
        if d: q.pos = (q.pos[0] + d[0], q.pos[1] + d[1], q.pos[2])
        if "1412_Windsock" in q.piece.name:          # nearer, and the sock side-on to the pilot
            q.pos = (-6.5, 12.6, q.pos[2]); q.yaw = -84. if q.piece.name.endswith("_Sock") else q.yaw
    keep(L, lambda q: not (q.group in ("trees", "plants") and "Cypress" not in q.piece.name and (town(*q.pos[:2]) or (-9 < q.pos[0] < 34 and -64 < q.pos[1] < -16))))
    for q in L.items:          # the ground falls towards the sea here; the trees go down with it
        if q.group == "trees" and q.pos[0] > 165: q.pos = (*q.pos[:2], round(g(*q.pos[:2]) - .1, 3))
    add(L, "town", ("1010_FarTown_FlatQuarter190m", 209, 5, -4.4, -90), ("1010_FarTown_FlatQuarter190m", 214, -178, -4.5, -88)); r = Place(L, (209, 5, -4.4), -90); [r.smoke(x, y, z, w, s) for x, y, z, w, s in ((-52, 40, 12, 20, .45), (18, 62, 13, 8, .40), (90, 30, 11, 30, .35))]
    add(L, "hills", ("1140_FarHill_WoodedRidge420m", 300, 330, -8, 16), ("1140_FarHill_ValleySide160m", 40, 196, 2, 8))
    M.rocks(L, g, 60, 43, (150, -120, 204, 96), lambda x, y, z: abs(y) > 14 and (x > 190 or abs(y) > 46), TREES, (.6, .85), .1, "trees", 5.); M.rocks(L, g, 520, 44, (-20, 126, 320, 330), lambda x, y, z: z > -1, TREES, (.8, 1.1), .1, "trees", 5.)
    M.rocks(L, g, 900, 45, (-34, -60, 110, 60), lambda x, y, z: (abs(y) > 9.2 or x < -2) and not (-9 < x < 34 and -64 < y < -16) and not (-12 < x < 24 and 21 < y < 36), ("1200_GreenMeadow_WhiteUmbels", "1200_GreenMeadow_VioletSpikes", "0193_CreamMeadowTuft", "0183_DryGrassTuft"), (.8, 1.3), .04, "plants", 1.25)
    v["ground_data"] = dict(grid(-140, -290, 5., 112, 136, g, lambda z: z > -4), kinds=["field", "field"]); v["ground"] = v.get("ground", []) + [dict(points=[[-10, -19], [13, -17], [24, -30], [18, -40], [2, -37], [-9, -30]], z=.02, kind="bed")]; tone(v, ("1412_Runway", "M_BM_RunwayConcrete", (.50, .56, .68)), shine=.15); L.allow(*L.items); ground_plants(L, v)
def gorge(L, v):
    """The gorge laid anew from the pieces of Batch_078: 48 m, a bend, 128 m that run back towards the camera. The bridge crosses a side valley of the near bank and keeps beside the river, so that the river runs away on the right hand.
    r = distance from the river (+ near bank), u = way along it (downstream); the near tower stands at r = 10, u = 103."""
    V8 = M.mod("078"); G = V8.G; XB, ZP = V8.XB, V8.ZP; A = "1117_PipeBridge_Long_"; keep(L, lambda q: False); k_ = math.sqrt(.5); TH = -150.; ct, st = math.cos(math.radians(TH)), math.sin(math.radians(TH)); P2 = (14 * k_, 14 - 14 * k_); UB = 14 * math.pi / 4; U0, R0 = 103., 10.
    lo = lambda r, u: (P2[0] + (u - UB + r) * k_, P2[1] + (u - UB - r) * k_) if u > UB else (u, -r); T0 = lo(R0, U0)          # way and distance -> gorge frame (straight parts only)
    W = lambda x, y: (XB + ct * (x - T0[0]) - st * (y - T0[1]), -24 + st * (x - T0[0]) + ct * (y - T0[1])); wl = lambda x, y: (T0[0] + ct * (x - XB) + st * (y + 24), T0[1] - st * (x - XB) + ct * (y + 24))
    def ru(x, y): a, b = wl(x, y); r, u = V8.centre(a + 32, b); return r, u - 32
    rnd = random.Random(8201); mods = []; C = (("Wall16m_Cleft", "Hillside16m_Outcrops", (-16, 5, 0)), ("Wall16m_Pillar", "Hillside16m_Meadow", (0, 5, 0)), ("Wall16m_Pillar", "Hillside16m_Meadow", (0, -5, 180)), ("Wall16m_Buttress", "Hillside16m_Outcrops", (16, -5, 180)), ("Wall16m_Cleft", "Hillside16m_Meadow", (32, -5, 180)))
    def module(c, side, at=None, prev=None, hill=True, joint=("start", "end")):
        w = L.put(G + C[c][0], (*W(*at[:2]), 0), at[2] + TH, group=side) if prev is None else L.join(G + C[c][0], joint[0], prev, joint[1], side)
        if hill: L.put(G + C[c][1], w.pos, w.yaw, group=side); mods.append((C[c][2], w, side))
        return w
    e = None; first = None                                          # far bank (left hand of the current)
    for i, c in enumerate((0, 3, 1)): e = module(c, "north", (-48, 5, 0), e, i < 2); first = first or e
    L.put(G + "HillsideSpur_Left", (*W(0, 5), 0), TH, group="north"); L.join(G + "WallEnd_Left", "end", first, "start", "north"); e = L.join(G + "WallBend45_Inner", "start", e, "end", "north")
    for i, c in enumerate((1, 0, 3, 4, 1, 0, 3, 2)):
        e = module(c, "north", None, e, i > 0)
        if i == 0: L.put(G + "HillsideSpur_Right", e.pos, e.yaw, group="north")
    L.join(G + "WallEnd_Right", "start", e, "end", "north"); back = ("end", "start")
    e = first = module(2, "south", (-32, -5, 180)); e = module(3, "south", None, e, True, back); e = module(4, "south", None, e, True, back); L.join(G + "WallEnd_Right", "start", first, "end", "south"); e = L.join(G + "WallBend45_Outer", "end", e, "start", "south"); L.put(G + "HillsideBend45_Outer", e.pos, e.yaw, group="south")
    for c in (2, 3, 4): e = module(c, "south", None, e, True, back)
    L.join(G + "WallEnd_Left", "end", e, "start", "south"); e = first = module(4, "south", (*lo(5, UB + 96), 225)); L.join(G + "WallEnd_Right", "start", first, "end", "south")          # the side valley between u = 59 and 91
    for c in (2, 3): e = module(c, "south", None, e, True, back)
    L.join(G + "WallEnd_Left", "end", e, "start", "south"); r = None
    for k in "flat run flat run flat flat bend flat run flat flat run bar run flat run flat run flat flat flat flat flat".split():
        nm = dict(run=G + "Rapids8m_Run", bar=G + "Rapids8m_BlockBar", flat="1141_River_Shallows", bend="1142_RiverBend45_FallenTree")[k]; r = L.put(nm, (*W(-48, 0), 1.40), TH, group="river") if r is None else L.join(nm, "upstream", r, "downstream", "river")
        L.put(dict(run=G + "Rapids8m_Run_Water", bar=G + "Rapids8m_BlockBar_Water", flat="1141_River_WaterSurface", bend="1142_RiverBend45_WaterSurface")[k], r.pos, r.yaw, group="river")
    t, f, d = (L.put(A + n, (XB, y, ZP), w, group="bridge") for n, y, w in (("Tower", 24, -90), ("TowerFarBank", -24, 90), ("Deck8m", 24, -90)))
    for _ in range(5): d = L.join(A + "Deck8m", "start", d, "end", "bridge")
    [L.put(A + "Cables_%dof3" % (i + 1), (XB, e_ * (24 - 8 * i), ZP), -90 * e_, group="bridge") for i in range(3) for e_ in (1, -1)]; [L.join(A + "BackStay16m", "tower", q, "land", "bridge") for q in (t, f)]
    for q in (t, f):
        m = L.join("1248_MainPipe_Elbow90", "start", q, "pipe land", "main")
        for _ in range(2):
            m = L.join(G + "MainPipe_Straight8m", "start", m, "end", "main"); c, s = math.cos(math.radians(m.yaw)), math.sin(math.radians(m.yaw)); [L.put(G + "MainPipe_IronStand", (m.pos[0] + x * c, m.pos[1] + x * s, m.pos[2]), m.yaw, group="main") for x in (.7, 3., 4.75, 7.3)]
    b = L.put(A + "ValveLodge", (XB - 3.30, -12.5, 16.05), 0, group="lodge"); L.put("0756_BulkheadLamp_RoundCage", b.link("lamp")[0], 0, group="lodge")
    def g(x, y):
        """Ground behind and between the pieces, after the function of Batch_078; the side valley falls to the river."""
        r, u = ru(x, y); out = max(-48 - u, u - 139, min(u - 59, 91 - u) if r > 0 else -9, 0); r = abs(r); n = .5 * math.sin(x * .21 + 1.3 * math.sin(y * .13)) + .4 * math.sin(y * .27 + x * .05) + .8 * math.sin(x * .061 - y * .043); hi = min(prof(r - 5) + n * sm(37, 46, r), 36 + 2 * n)
        if out <= 0: return round(hi * sm(34.5, 37.2, r) - 9 * (1 - sm(34.5, 37.2, r)), 3)
        o = max(out - 2, 0); t_ = sm(0, 1, o / (13 + .30 * max(r - 13, 0))); low = min(-.4 + .34 * max(r - 6, 0) + .8 * n * sm(7, 14, r), 40.) if r > 5.5 else -2.4; return round(low - 1.6 * (1 - sm(9, 14, o)) if r < 12.5 else (hi - .22) * (1 - t_) + low * t_, 3)
    Yp, Zp = (7.6, 11., 16., 20.8, 23.6, 24., 27.2, 27.9, 30., 32., 40.), (14.8, 15.6, 16.0, 16.2, 16.2, 17.5, 17.5, 18.0, 20.5, 22.4, 24.8)
    def prof(y): return next((za + (zb - za) * (y - ya) / (yb - ya) for ya, yb, za, zb in zip(Yp, Yp[1:], Zp, Zp[1:]) if ya <= y <= yb), Zp[0] if y < Yp[0] else min(Zp[-1] + .30 * (y - Yp[-1]), 36.))
    at = []; free = lambda x, y, d: all(math.hypot(x - a, y - c) > d for a, c in at); OAK = ("0662_SlimYoungOak", "0162_MatureBroadOak", "1662_HalfCrownOak_StubSide", "0662_SlimYoungOak"); BUSH = ("1195_ThornThicket_2m6", "1195_ThornThicket_2m6", "0171_WetlandShrub"); eye = (XB + 1.0, -22.9)
    def tree(x, y, z):
        """A tree or a shrub where it hides neither the bridge nor the river."""
        r, u = ru(x, y); near = math.dist((x, y), eye); low = (near < 34 and x > XB + 1.5) or abs(x - XB) < 6.5 or (r > 0 and r < 13.5 and u > 88); k = rnd.choice(BUSH if low else OAK if rnd.random() < .72 else BUSH); a = 2.2 if k in BUSH else 3.9
        if (abs(x - XB) < (3.4 if low else 6.) and -45 < y < 46) or math.dist((x, y), b.pos[:2]) < 3.2 or near < 5 or not free(x, y, a) or (y > -14 and near < 90 and abs(math.degrees(math.atan2(x - eye[0], y - eye[1])) - 5) < 5 and not low and z > 12): return
        at.append((x, y)); L.put(k, (round(x, 2), round(y, 2), round(z - .12, 3)), round(rnd.uniform(0, 360)), group="woods", scale=round(rnd.uniform(.8, 1.1), 2))
    S_ = json.load(open(os.path.join(ROOT, "Batch_079", "gorge_ground.json")))
    for (px, py, pw), w, side in mods:                              # heights measured on the pieces, carried over to their new places
        s = 1 if pw == 0 else -1; Q = [((x - px) * s, (y - py) * s, z) for x, y, z in S_ if 0 < (x - px) * s < 16 and (y > 0) == (py > 0)]; rnd.shuffle(Q); c, n = math.cos(math.radians(w.yaw)), math.sin(math.radians(w.yaw)); [tree(w.pos[0] + a * c - q * n, w.pos[1] + a * n + q * c, z) for a, q, z in Q[:46]]
    E_ = json.load(open(os.path.join(HERE, "gorge_ledges.json")))             # shrubs and small trees on the ledges of the walls (make_ledges.py)
    for q in [q for q in L.items if "1121_Gorge_Wall" in q.piece.name]:
        c, n = math.cos(math.radians(q.yaw)), math.sin(math.radians(q.yaw)); Q = E_[q.piece.name.split("1121_")[1]]
        for a, d_, z in Q:
            x, y = q.pos[0] + a * c - d_ * n, q.pos[1] + a * n + d_ * c; big = z > 5 and rnd.random() < .30
            if math.dist((x, y), eye) < 7 or not free(x, y, 2.4 if big else 1.0): continue
            at.append((x, y)); L.put("0662_SlimYoungOak" if big else rnd.choice(BUSH), (round(x, 2), round(y, 2), round(z - .1, 3)), round(rnd.uniform(0, 360)), group="woods", scale=round(rnd.uniform(.60, .90) if big else rnd.uniform(.60, 1.10), 2))
    add(L, "woods", ("0175_PlaneBough_TopEdge", XB + 6.4, -20.4, 21.0, 172), ("0175_PlaneBough_TopEdge", XB + 7.83, -18.6, 21.2, 167))
    for x in (-5.27, -5.155):          # two copper pipes up the front of the valve house, into its iron band; the wall leans back by 2.3 degrees
        for i in range(4):
            h = i + (0. if i < 3 else -.02); q = L.put("0247_WallPipe_Straight1m" if i < 3 else "0247_WallPipe_Straight25cm", (x, round(-13.772 + .0409 * h, 4), round(17.55 + h, 3)), 90, group="lodge"); q.pitch, q.roll = 87.66, -90; q.R = O.matrix(90, 87.66, -90)
        for h in (.45, 1.75, 2.8): q = L.put("0247_WallPipe_Clip", (x, round(-13.772 + .0409 * h, 4), round(17.55 + h, 3)), 90, group="lodge"); q.pitch, q.roll = 87.66, -90; q.R = O.matrix(90, 87.66, -90)
    for _ in range(5200):
        x, y = rnd.uniform(-110, 120), rnd.uniform(-60, 190); r, u = ru(x, y); gap = 0 < r and 63 < u < 87
        if not gap and abs(r) < 38 or gap and r < 13: continue
        if math.dist((x, y), eye) < 75: tree(x, y, g(x, y))
    far = lambda x, y, h: h > 3 and math.dist((x, y), eye) > 75 and abs(ru(x, y)[0]) > 39; M.rocks(L, g, 620, 47, (-140, -20, 190, 210), far, TREES[:4], (.8, 1.1), .1, "woods", 5.6)
    e75 = lambda s, o: (round(XB + .2588 * s - .9659 * o, 1), round(-24 + .9659 * s + .2588 * o, 1)); add(L, "hills", ("1140_FarHill_ValleySide160m", *e75(250, 130), 14, 75), ("1140_FarHill_ValleySide160m", *e75(120, -112), 20, -105), ("1140_FarHill_ValleySide160m", *e75(330, 70), 12, 82), ("1140_FarHill_ValleySide160m", *e75(280, -110), 12, -98), ("1140_FarHill_WoodedRidge420m", *e75(640, 40), 0, -8), ("1140_FarHill_WoodedRidge420m", *e75(420, 330), 10, 48)); drop(L, "FarHill_Wooded300m")
    v.update(ground_data=dict(grid(-150, -90, 2., 176, 156, g, lambda z: z > 1.5), kinds=["forest", "forest"]), cameras=[dict(name="over_the_bridge", eye=[XB + 1.0, -22.9, 19.35], look=[XB + 1.0 + 2.55, -12.9, 18.0], lens=19, exposure=1.15), dict(name="down_the_gorge", eye=[-1.9, -8.0, 19.6], look=[5.6, 12, 9.5], lens=21, exposure=.9)]); v["sky"].update(sun=[126, 27]); tone(v, ("1121_Gorge_", "M_BM_LimestoneWeathered_Sun", (1.06, .96, .80)), ("1141_", "M_BM_WaterSurface", (.9, 1.7, 2.1)), ("1142_", "M_BM_WaterSurface", (.9, 1.7, 2.1)), ("1117_", "M_BM_TimberWeathered", (.86, .70, .52)), ("1117_PipeBridge", "M_BM_LimestoneWeathered", (1.10, .98, .78))); L.allow(*L.items)
    g_ = L.gaps(); L.check("every piece of the gorge meets the next one", bool(g_) and all(q["gap_mm"] < 1 and q["facing"] for q in g_), "%d joints, widest gap %.2f mm" % (len(g_), max(q["gap_mm"] for q in g_))); L.check("the deck of the bridge ends at the near tower", abs(d.link("end")[0][1] + 24) < .001, "")
NATURAL = r"^(01[2-9]\d|06[4-9]\d|11[2-5]\d|116\d|117\d|118\d|119\d|120\d_(Green|Full)|16[2-9]\d|21[2-9]\d|26[2-9]\d|1009|1010|1140|1260_FarSmoke|1175)_"   # rocks, ground, water, plants, hills: may be bedded in one another
MEANT = [                                                                     # (piece, piece, why they stand in each other): everything else that overlaps is a fault
    ("^1116_StoneBridge", "^1116_StoneBridge", "stones of pier, arch and pipe bracket toothed into each other"),
    ("^(022[1-9]|023[0-9]|005\\d|054\\d|1063|0033|1038)_", "^(022[1-9]|023[0-9]|005\\d|054\\d|1063|0033|1038)_", "construction kit: wall corners, floor in wall, ridge over panel, stack through the roof"),
    ("^024[78]_WallPipe", "^0247_WallPipe_Clip", "pipe in its clip"), ("^1260_PumpHall", "^1260_PumpHall", "bays share a rib"), ("^1412_Hangar", "^1412_Hangar", "bays share a rib"), ("^1406_Trawler", "^1406_", "fittings of the boat"), ("^1406_Searchlight", "^1406_Searchlight", "head in its fork"),
    ("^1412_Plane_Body", "^1412_Plane", "chocks at the wheels"), ("^0082_QuayWall", "^0085_", "bollard foot in the coping"), ("^1241_", "^1241_", "basin in the arcade"), ("^1121_", "^1123_|^1125_|^1141_|^1142_", "fallen blocks and river bed against the wall"),
    ("^1117_", "^1130_|^1121_", "tower, lodge and landings founded in the hillside"), ("^1247_|^1248_|^1249_", "^1130_|^1247_|^1248_|^1249_", "pipe stands and thrust blocks founded in the hillside"),
    ("^0091_NetGallery", "^0091_NetGallery|^0082_QuayWall|^0509_", "gallery: posts let into the quay, cloth over the beams and fixed at the wall"), ("^0082_QuayWall", "^0082_QuayWall", "two quay runs meet at a corner, one lies 12 mm lower"), ("^1508_", "^0082_QuayWall", "foot of the house built into the quay")]
FIX = dict(                                                                   # props that stood in something: (piece, near x, y, shift), measured on the meshes (tools/placement/pair_meshes.py)
    street=[("2009_MerchantHouseHill", 32.5, 5.4, (4.95, 0, 0)), ("0508_FishermansHouseGable", 44.5, 5.0, (7.1, 0, 0)), ("0320_WashBasket_FoldedLinen", 1.8, 2.55, (0, -.70, 0)), ("0320_WashBasket_HeapedLinen", 1.15, 2.95, (-.15, -1.05, 0)), ("0300_ZincPail_WashCloth", 2.4, 3.05, (0, -.10, .122)), ("0421_Gull_Standing", 6.0, -4.55, (0, 0, .232))],
    farm=[("0774_ClayPot_DoorShrub", 4.262, 8.696, (.42, -.30, 0)), ("0361_ProduceCrate", -4.556, 13.205, (.10, 0, -.045)), ("0123_LimestoneBoulder", -10.30, 41.59, (.1, -1.3, 0))],
    market=[("0123_LimestoneBoulder", 11.21, 9.08, None), ("0123_LimestoneBoulder", 11.18, 5.13, (-.95, -.3, 0)), ("0123_LimestoneBoulder", 13.08, 6.08, None), ("0124_AngularRockCluster", 13.13, 9.64, (.5, .9, 0)), ("0123_LimestoneBoulder", 13.37, 9.50, (1.0, .9, 0)), ("0421_Gull_Standing", 12.10, 9.14, None), ("0421_Gull_Standing", 5.6, 4.7, (-.15, .10, .80)), ("0421_Gull_Resting", 5.449, 8.55, (.15, -.10, .79)), ("0421_Gull_Resting", 9.98, 9.66, (-.10, -.25, .02))],
    engine=[("0197_Wisteria_Run2m", -44.27, -34.99, (1.49, -.72, 0))],
    garden=[("0641_GardenStream_StoneKerb_Straight2m", -5.414, 9.071, None), ("0641_GardenStream_StoneKerb_Straight2m", -6.828, 10.485, None)] + [("1213_FieldWall_DryStoneRail", -7.2, y, (-.42, 0, 0)) for y in (2., 6., 10.)],
    harbour=[("0082_QuayWall", 54.36, -59.73, (0, 0, -.012)), ("0197_Wisteria_TrunkFoot", -2.2, 3.0, (0, -.40, 0)), ("0091_TrawlNet_HeapWithFloats", -6.6, 2.15, (.09, -.03, 0))])
def settle(L, n):
    for name, x, y, d in FIX.get(n, []):
        if d is None: keep(L, lambda q: not (name in q.piece.name and math.dist(q.pos[:2], (x, y)) < .1)); continue
        q = min((q for q in L.items if name in q.piece.name), key=lambda q: math.dist(q.pos[:2], (x, y))); assert math.dist(q.pos[:2], (x, y)) < .1, (n, name, q.pos); q.pos = tuple(round(a + b, 3) for a, b in zip(q.pos, d))
def meant(L):
    """Pairs that may stand in each other: joined pieces, nature in nature and the rows of MEANT. Replaces the blanket permission of the earlier layouts."""
    nat = [bool(re.match(NATURAL, q.piece.name.replace("ORRA-", ""))) for q in L.items]; N = [q.piece.name.replace("ORRA-", "") for q in L.items]; R_ = [(re.compile(a), re.compile(b)) for a, b, _ in MEANT]; free = set()
    for i, q in enumerate(L.items):
        for o, _ in q.joined.values(): free.add((min(q.id, o.id), max(q.id, o.id)))
        for j in range(i):
            if nat[i] and nat[j] or any(a.search(N[i]) and b.search(N[j]) or a.search(N[j]) and b.search(N[i]) for a, b in R_): free.add((min(q.id, L.items[j].id), max(q.id, L.items[j].id)))
    L.free = free
SCENES = dict(harbour=harbour, street=street, garden=garden, river=river, pumphall=pumphall, market=market, engine=engine, farm=farm, airfield=airfield, gorge=gorge)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); bad = 0
    for n in a.names.split(",") if a.names else SCENES:
        os.chdir(HERE); L, view = M.SCENES[n](P); M.amber(view); S80.SCENES[n](L, view); SCENES[n](L, view); settle(L, n); meant(L); f = os.path.join(HERE, "validation", "scenes", n); new = [q for q in L.items if q.piece.batch.endswith("082")]
        L.check("pieces of this batch in the layout", bool(new), str(len(new))); view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/"); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view)); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(HERE, "previews", "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
