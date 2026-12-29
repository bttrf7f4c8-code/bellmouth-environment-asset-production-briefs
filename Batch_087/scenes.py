#!/usr/bin/env python3
"""The fish market of the concept picture, laid out anew with the pieces of this batch.     python scenes.py [--no-pictures] [--size 1280x720] [--samples 24] [--only camera] [--out folder]

The eye stands at the origin, 1.70 m above the market ground, and looks along +Y. Directions and distances were measured in the picture from the size of the people in it: the deck of the pier lies at the height of the market, the sea 1.6 m below it.
Works only inside the repository. Writes validation/scenes/market/ and previews/_assembly_market_<camera>.png. Water, open ground and haze are stand-ins for the picture; people are not part of the library."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); sm, SKY, HAZE, rocks = M.sm, M.SKY, M.HAZE, M.rocks
EYE, SEA = 1.70, -1.60
SHORE = [(2.4, -9.), (2.1, 1.), (1.55, 5.2), (-.4, 9.), (-4.4, 22.), (-9.6, 43.), (-22., 57.), (-70., 74.)]          # edge of the level market ground; the sea lies to the right of it
def off(x, y):
    """Distance from the edge of the market ground: positive on the side of the sea."""
    b = (1e9, 1.)
    for (a, c), (p, q) in zip(SHORE[:-1], SHORE[1:]):
        n = math.hypot(p - a, q - c); t = min(1, max(0, ((x - a) * (p - a) + (y - c) * (q - c)) / n ** 2)); d = math.hypot(x - a - t * (p - a), y - c - t * (q - c)); s = 1. if (p - a) * (y - c) - (q - c) * (x - a) < 0 else -1.
        if d < b[0]: b = (d, s)
    return b[0] * b[1]
def g(x, y):
    d = off(x, y); w = .5 * math.sin(x * .9 + 1.7 * math.sin(y * .37)) + .5 * math.sin(y * .8 - x * .35)
    k = 1. - .52 * sm(6., 10., y); return round(-.02 - .90 * sm(-.1, 1.9 * k, d + .15 * w) - .60 * sm(1.4 * k, 5.4 * k, d + .4 * w * k) - 2.4 * sm(4.6 * k, 17. * k, d) + .035 * w * sm(.3, 2, d), 3)          # narrower towards the pier
def turn(p, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return c * p[0] - s * p[1], s * p[0] + c * p[1]
MEANT = [("^1115_OldPier_Bent", "^0149_LowTideSandBank", "piles stand in the sand"), ("^0147_|^012[34]_", "^0147_|^012[34]_|^0149_|^1140_", "rocks bedded in one another and in the ground"), ("^1378_MarketRow", "^0361_ProduceCrate|^0379_LashedStall_Frame", "crates and posts beside the tables: only the coarse collision bodies touch, the visible meshes are apart (pair_meshes.py)")]          # (piece, piece, why they stand in each other): everything else that overlaps is a fault
def market(P):
    """Picture 'fish market at the timber pier'."""
    L = O.Layout(P, "market"); add = lambda k, x, y, z=0., w=0., g_="stall", s=1.: L.put(k, (round(x, 4), round(y, 4), round(z, 4)), w, group=g_, scale=s); lk = lambda q, n: q.link(n)[0]
    O_, A = (-1.03, 4.30), 50.; at = lambda x, y, o=O_, a=A: tuple(p + q for p, q in zip(o, turn((x, y), a)))
    # the stall: frame, striped cloth, two lamps and the scale on the hooks of the front pole
    f = add("0379_LashedStall_Frame", *O_, 0, A); add("0379_LashedStall_BillowingCloth", *O_, 0, A); h = [lk(f, "hook_%d" % i) for i in (1, 2, 3, 4)]
    add("0264_MarketLamp_PrismGlass", *h[0], 20); add("0264_MarketLamp_PrismGlass", *h[1], 70); add("0363_ChainScale_WideBrassPan", *h[2], A - 40)
    sw = 250.; tie = at(2.10, -1.50); px, py = turn((1.0, -3.3), sw); add("0379_CornerSail_TwoPosts", tie[0] - px, tie[1] - py, 0, sw)          # cream sail at the edge of the market, its corner on the end of the right-hand cross beam
    # the counter: fish bin in the middle, pears on a bench on the left, plank table with ice tub, pail, weight and bag behind
    B = -40.; fb = (-.03, 2.30); on = lambda c, x, y: at(x, y, c, B); add("0362_FishBin_BigMackerel", *fb, 0, B); tb = on(fb, -.42, 1.02); add("0299_CommunalTable", *tb, 0, B); zt = P.find("0299_CommunalTable").hi[2]
    for k, x, y, w in (("0362_IceTub_Zinc", .62, -.10, 30), ("0386_StavePail_Small", 1.07, -.12, 0), ("0363_BrassWeight_OnBlock", .02, -.30, B + 6), ("0368_PaperBag_BrownOpen", -.46, -.12, B - 14), ("0364_LettuceBasket_Willow", -.94, .06, B)): add(k, *on(tb, x, y), zt, w)
    add("0362_LumpIce_Heap", *on(tb, .62, -.10), zt + .225, 60); pb = (-1.10, 2.075); zb = P.find("0358_FoldingBench").hi[2]; add("0358_FoldingBench", *pb, 0, B); add("0361_PearCrate_LargePears", *on(pb, .36, 0), zb, B); add("0361_PearCrate_LargePears", *on(pb, -.42, 0), zb, B + 180)
    # more tables under the cloth and rows of stalls behind
    tc = at(-.55, .20); add("0299_CommunalTable", *tc, 0, A); [add(k, *at(x, y, tc, A), zt, w) for k, x, y, w in (("0364_LettuceBasket_Willow", -.86, .04, A + 90), ("0364_PearBasket_Willow", -.10, .02, A), ("0383_OpenCrate", .74, 0, A))]
    for k, x, y, w in (("1378_MarketRow_Behind6m", -3.95, 8.70, 62), ("1378_MarketRow_Behind6m", -9.0, 15.0, 66), ("1378_MarketRow_Behind6m", -8.2, 21.0, 246), ("1378_MarketRow_Behind6m", -13.4, 17.0, 246), ("1378_MarketRow_Behind6m", -12.0, 27.4, 68), ("1378_MarketRow_Behind6m", -17.6, 25.0, 250)): add(k, x, y, 0, w, "rows")
    r2 = add("0379_LashedStall_Frame", *at(-1.62, 6.0), 0, A, "rows"); c2 = at(-1.62, 6.0); add("0379_CanvasSwags_Cream5m", *at(-.35, 0, c2), 2.985, A, "rows"); [add("0264_MarketLamp_PrismGlass", *lk(r2, "hook_%d" % i), 33 * i, "rows") for i in (2, 4)]
    for k, x, y, w in (("0361_ProduceCrate", -3.36, 6.05, 34), ("0386_BandedBarrel", -4.80, 5.10, 0), ("0364_LettuceBasket_Willow", -2.6, 7.7, 10), ("0382_ShippingCrate", -6.4, 11.6, 20), ("0386_BandedBarrel", -5.5, 12.4, 0), ("0361_ProduceCrate", -7.33, 17.72, -30)): add(k, x, y, 0, w, "rows")
    # the pier: from the land behind the market out to the right
    S, Y = "1115_OldPier_Span5m", 117.4 - 180; d = turn((1, 0), Y); p0 = (-8.95, 44.5); a = add("1115_TrestleWalk_Landing", *p0, 0, Y, "pier"); n = 11; pt = lambda s, l=0.: (p0[0] + d[0] * s - d[1] * l, p0[1] + d[1] * s + d[0] * l); link = "first span"
    for i in range(n): a = L.join(S, "start", a, link, "pier"); link = "end"
    for i in range(1, n + 1): add("1115_OldPier_Bent" + ("RakedStruts" if i % 2 else "WeedPiles"), *pt(5 * i), 0, Y, "pier")
    for s, l, w in ((33.7, -.45, Y + 3), (36.7, .35, Y - 4), (25.5, .5, Y + 180)): add("1401_Bicycle_TwoCrates", *pt(s, l), 0, w, "pier")
    # the shore: sand bank, weed rocks, boulders, gulls
    add("0149_LowTideSandBank_17m", 13.4, 8.6, SEA + .02, -10, "shore")
    for k, x, y, w, dz, s in (("0147_WeedRocks_LongBoulder", 5.15, 6.9, 24, .10, .56), ("0147_WeedRocks_Cluster", 6.6, 5.9, 200, .10, .62), ("0147_WeedRocks_FlatLedge", 3.6, 7.2, -30, .06, .50), ("0147_WeedRocks_Cluster", 3.9, 5.2, 80, .08, .36), ("0147_WeedRocks_FlatLedge", 8.6, 13.0, 40, .05, .9), ("0147_WeedRocks_LongBoulder", -1.0, 15.6, 110, .15, .8), ("0147_WeedRocks_FlatLedge", -4.2, 27., 100, .05, 1.)): add(k, x, y, g(x, y) - dz, w, "stones", s)
    q = rocks(L, g, 26, 31, (1.8, 2.5, 9.5, 9.5), lambda x, y, z: -1.55 < z < -.55 and all(math.hypot(x - a, y - c) > 1.25 for a, c in ((5.15, 6.9), (6.6, 5.9), (3.6, 7.2), (3.9, 5.2))), ("0123_LimestoneBoulder", "0124_AngularRockCluster"), (.14, .50), .16, "stones", .8)
    for k, x, y, w in (("0421_Gull_Standing", 4.75, 9.2, 30), ("0421_Gull_Standing", 5.1, 9.9, 170), ("0421_Gull_Resting", 6.3, 10.1, 80), ("0421_Gull_Standing", 6.6, 9.3, 200), ("0421_Gull_Standing", 7.3, 9.0, 330)): add(k, x, y, max(g(x, y), SEA - .06) + {6.6: .072, 7.3: .146}.get(x, 0.), w, "birds")          # two of them stand on the sand bank
    # the headland with its glasshouses, hills behind
    hd = add("1140_NearHeadland_MeadowPoint200m", 14, 88, SEA, 0, "far"); [add("1216_ShoreGlasshouse_14m", *lk(hd, "glasshouse_%d" % i), w, "far") for i, w in ((1, 4), (2, -3), (3, -8))]
    for k, x, y, z, w, s in (("1140_FarHill_WoodedTrees300m", -170, 250, -4, 24, 1.), ("1140_FarHill_WoodedRidge420m", -60, 640, -6, 180, 1.)): add(k, x, y, z, w, "far", s)
    q += rocks(L, lambda x, y: SEA - .5, 9, 33, (124, 118, 170, 190), lambda x, y, z: True, ("0123_LimestoneBoulder", "0124_AngularRockCluster"), (2.2, 5.), .1, "far", 9.)
    L.allow_named(MEANT); x0, y0, st, nx, ny = -40., -9., .5, 150, 160; z = [[g(x0 + i * st, y0 + j * st) for i in range(nx)] for j in range(ny)]; kind = [[1 if off(x0 + i * st, y0 + j * st) < .7 else 0 for i in range(nx)] for j in range(ny)]
    land = dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["M_BM_SandDry", "earth"], z=z, kind=kind)
    return L, dict(sky=dict(SKY(150, 13, .70, 9.), fill=3.0), haze=HAZE(6000, 90, (.30, .25, .32)), swell=.24, water=SEA, water_colour=[.014, .040, .062], bed=SEA - 6, ground=[], ground_data=land, cameras=[dict(name="stall_and_pier", eye=[0, 0, EYE], look=[0, 10, EYE - 1.68], lens=21, exposure=1.1), dict(name="under_the_pier", eye=[4.3, 5.4, .02], look=[6.0, 14.4, -.70], lens=26, exposure=.95)], lamps=[dict(at=[round(q[0], 3), round(q[1], 3), round(q[2] - .27, 3)], watt=26) for q in h[:2]])
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--out", default=""); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); os.chdir(HERE)
    L, view = market(P); M.amber(view); f = os.path.join(HERE, "validation", "scenes", "market"); os.makedirs(f, exist_ok=True); json.dump(view.pop("ground_data"), open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"; view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/")
    D = L.write(f, {}, dict(view=view)); print("market:", D["placed"], "pieces,", D["triangles"], "triangles, passed", D["passed"])
    if not a.no_pictures:
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_market_%s.png" % os.path.basename(q)[5:-4]))
    sys.exit(not D["passed"])
