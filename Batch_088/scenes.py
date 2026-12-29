#!/usr/bin/env python3
"""The garden path of the concept picture, laid out anew with the pieces of this batch.     python scenes.py [--no-pictures] [--size 1280x720] [--samples 24] [--only camera] [--out folder]

The eye stands at the origin, 1.65 m above the path, and looks along +Y. Directions and distances were measured in the picture from the size of the people in it.
Works only inside the repository. Writes validation/scenes/garden/ and previews/_assembly_garden_<camera>.png. Water, open ground and haze are stand-ins for the picture; people are not part of the library."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); sm, SKY, HAZE, rocks, lawn = M.sm, M.SKY, M.HAZE, M.rocks, M.lawn
EYE, SEA = 1.65, -34.
KX, Y0, RUN, BEND = -.65, -3.5, 4., 8.5                                 # line between path and kerb, start of the path, length of a run, start of the bend
TY, P0 = -74.4, (3.150, 18.904)                                         # terrace: direction of its run (towards the eye), axis of the first column
HY, H0 = -53.13, (-5.14, 28.42)                                         # house: direction of its garden front, left end of it
TZ, EDGE = .45, .35                                                     # terrace floor above the path, terrace edge in front of the columns
def turn(p, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return c * p[0] - s * p[1], s * p[0] + c * p[1]
def at(o, a, x, y): q = turn((x, y), a); return o[0] + q[0], o[1] + q[1]
def back(o, a, x, y): return turn((x - o[0], y - o[1]), -a)
EDGE_L = [(-9., -12.), (-8.6, 6.), (-8.6, 13.), (-9.5, 18.), (-12.8, 25.5), (-13.6, 33.), (-4., 46.), (30., 52.)]          # edge of the garden terrace: beyond it (left, behind) the hillside falls to the bay
def beyond(x, y):
    b = (1e9, 1.)
    for (a, c), (p, q) in zip(EDGE_L[:-1], EDGE_L[1:]):
        n = math.hypot(p - a, q - c); t = min(1, max(0, ((x - a) * (p - a) + (y - c) * (q - c)) / n ** 2)); d = math.hypot(x - a - t * (p - a), y - c - t * (q - c)); s = 1. if (p - a) * (y - c) - (q - c) * (x - a) > 0 else -1.
        if d < b[0]: b = (d, s)
    return b[0] * b[1]
BC, BE = (KX - 6., BEND), (KX - 6. + 6 * math.cos(math.radians(30)), BEND + 3.)            # centre of the bend, its end on the kerb line
def side(x, y):
    """(distance to the left of the kerb line, how far along): positive on the side of the stream."""
    if y < BEND: return KX - x, y
    a = math.degrees(math.atan2(y - BC[1], x - BC[0]))
    if a < 30: return 6. - math.hypot(x - BC[0], y - BC[1]), BEND + a / 30 * 3.14
    u, v = back(BE, 120., x, y); return v, BEND + 3.14 + u
def level(s): return -.36 + .16 * sm(5.6, 6.0, s) + .16 * sm(7.7, 8.1, s)
def paved(x, y):
    d, s = side(x, y); u, v = back((1.35, .5), 0, x, y); a, c = back((.278, 12.5), 120., x, y)
    return -.05 < -d < 2.05 and Y0 < s < BEND + 15.2 or 0 <= u <= 4. and 0 <= v <= 12. or 0 <= a <= 12. and -4 <= c <= 0 or (y > 12.4 and a < 0 and c > -4 and math.hypot(x - .278, y - 12.5) < 4)
def g(x, y):
    d, s = side(x, y); o = max(0., beyond(x, y)); n = .5 * math.sin(x * 1.1 + 1.3 * math.sin(y * .5)) + .5 * math.sin(y * .9 - x * .4); z = -.03 + .03 * n
    if paved(x, y): z = -.32
    elif s < BEND + 15.3 and -.1 < d < 3.:                                 # trough under the stream, rising to the bank stones; the ground grid has a step of 0.5 m
        lv = level(max(s, 4.5)); z = -.32 if s < 3.4 and d < 1.2 else (lv - .46 + .42 * min(1., max(0., (d - .8) / .4))) * (1 - sm(1.3, 2.6, d)) + (.02 + .03 * n) * sm(1.3, 2.6, d)
    return round(z - 3.2 * sm(0, 5, o) - 13 * sm(4, 42, o) - 16 * sm(32, 95, o) - 8 * sm(95, 135, o), 3)
MEANT = [("^0102_GardenFlags_", "^0202_PlanterWall_|^0216_GardenLoggia_", "bed walls and terrace front stand on the paving, their foot goes through it"), ("^0202_PlanterWall_", "^0202_PlanterBed_", "soil behind the wall"), ("^0216_Garden", "^0216_Garden", "bays, end pieces and room share columns, gutter and roof edge"),
    ("^0216_GardenLoggia_StartFrame", "^0008_GardenHouse", "the terrace runs up to the foot of the house"), ("^1213_FieldWall", "^1213_FieldWall", "dry walls meet at a bend"), ("^0141_StreamBoulder|^0123_", "^0141_|^0107_|^0123_", "boulders bedded in the bank and round the spring"), ("^0102_GardenFlags_", "^0008_GardenHouse|^0239_LeanTo", "the paving runs up to the foot of the house and under the porch posts")]          # (piece, piece, why they stand in each other): everything else that overlaps is a fault
def garden(P):
    """Picture 'garden path by the iron loggia'."""
    L = O.Layout(P, "garden"); add = lambda k, x, y, z=0., w=0., g_="path", s=1., **o: L.put(k, (round(x, 4), round(y, 4), round(z, 4)), round(w, 3), group=g_, scale=s, **o)
    F, K, R = "0102_GardenFlags_", "0107_MossyKerb_", "0141_GardenRill_"
    # path, kerb and stream: three straight runs, the bend, two more runs
    for i in range(3): add(F + "Straight4m", KX, Y0 + 4 * i, 0, 90); add(K + "Straight4m", KX, Y0 + 4 * i, 0, 90)
    add(F + "BendLeft30", KX, BEND, 0, 90); add(K + "BendLeft30", KX, BEND, 0, 90); [(add(F + "Straight4m", *at(BE, 120., 4 * i, 0), 0, 120), add(K + "Straight4m", *at(BE, 120., 4 * i, 0), 0, 120)) for i in (0, 1, 2)]
    add(R + "CulvertMouth", KX, 4.5, -.36, 90, "stream"); add(R + "Falls4m", KX, 4.5, -.36, 90, "stream"); add(R + "WaterFalls4m", KX, 4.5, -.36, 90, "stream"); add(R + "BendLeft30", KX, BEND, -.04, 90, "stream"); add(R + "WaterBend30", KX, BEND, -.04, 90, "stream")
    for i in (0, 1, 2): add(R + "Straight4m", *at(BE, 120., 4 * i, 0), -.04, 120, "stream"); add(R + "Water4m", *at(BE, 120., 4 * i, 0), -.04, 120, "stream")
    # the wide paving in front of the terrace
    [add(F + "Court4x4", 1.35, .5 + 4 * i, 0, 90, "court") for i in range(3)]; add(F + "CourtFiller30", KX, BEND, 0, 90, "court"); add(F + "CourtWedge30", .278, 12.5, 0, 0, "court"); [add(F + "Court4x4", *at((.278, 12.5), 120., 4 * i, 0), 0, 120, "court") for i in (0, 1, 2)]
    # iron loggia with the garden room
    lg = lambda u, v: at(P0, TY, u, v); G_ = "0216_GardenLoggia_"; add(G_ + "StartFrame", *lg(0, 0), TZ, TY, "loggia"); d = None
    for i in range(6): q = add(G_ + ("DoorBay" if i == 1 else "GlazedBay"), *lg(2.4 * i, 0), TZ, TY, "loggia"); d = q if i == 1 else d
    add(G_ + "EndColumn", *lg(14.4, 0), TZ, TY, "loggia"); [add("0216_GardenRoom_ClayBay4m8", *lg(4.8 * i, 0), TZ, TY, "loggia") for i in range(3)]; add("0216_GardenRoom_StartWall", *lg(0, 0), TZ, TY, "loggia"); add("0216_GardenRoom_EndWall", *lg(14.4, 0), TZ, TY, "loggia"); add(G_ + "Steps", *lg(3.6, -EDGE), TZ, TY, "loggia")
    add(G_ + "DoorLeaf", *d.link("hinge left")[0], TY + 104, "loggia"); add(G_ + "DoorLeaf", *d.link("hinge right")[0], TY + 78, "loggia"); add("0280_BracketClock_RoundEars", *lg(9.6, -.0625), TZ + 2.75, TY, "loggia")
    for u, v, w in ((5.55, 1.55, 6), (6.45, 1.50, -5), (7.75, 1.55, 4), (8.75, 1.45, -8), (10.25, 1.5, 5), (11.15, 1.55, -4), (12.75, 1.5, 8), (13.65, 1.55, 0)): add("1216_Conservatory_GardenChair", *lg(u, v), TZ, TY + w, "loggia")
    for u, v, w in ((7.10, .80, 0), (2.05, 1.75, 90), (9.55, 1.9, 200), (11.95, 2.05, 140)): add("0166_CitrusTree_ClayPot", *lg(u, v), TZ, w, "loggia")
    # bed in front of the terrace and the round bed with lavender and rosemary
    W_, D = "0202_Planter", 1.6 + EDGE; bed = [(at(lg(6.2, -D), TY - 90, -1.6, -1.6), TY - 90, 1), (lg(6.2, -D), TY, 0), (lg(8.6, -D), TY, 0), (lg(11.0, -D), TY, 1), ((.85, 6.2), -90, 1), ((2.45, 4.6), 0, 1), ((4.05, 6.2), 90, 1), ((2.45, 7.8), 180, 1)]
    for (x, y), w, c in bed: add(W_ + ("Wall_Curve90" if c else "Wall_Straight2m4"), x, y, 0, w, "beds"); add(W_ + ("Bed_SoilQuarter" if c else "Bed_Soil2m4"), x, y, 0, w, "beds")
    SO = .37; pl = lambda k, x, y, w, s=1., z=SO: add(k, x, y, z, w, "plants", s)
    for x, y, w, s in ((1.55, 5.62, 0, 1.0), (2.18, 5.32, 80, .95), (1.50, 6.55, 160, .92), (2.35, 6.95, 220, .95)): pl("0194_Lavender_MoundFullBloom", x, y, w, s)
    for x, y, w, s in ((3.30, 5.40, 0, .92), (3.65, 6.25, 120, .96), (3.25, 7.00, 230, .90)): pl("0188_Rosemary_TallPaleBlue", x, y, w, s)
    for i, (u, v) in enumerate(((5.35, -.95), (6.3, -1.15), (7.1, -.85), (7.9, -1.2), (8.8, -.9), (9.7, -1.15), (10.5, -.9), (11.3, -1.1), (11.95, -.8))): pl("0171_GardenShrub_FreshGreen", *lg(u, v), 67 * i, .46 + .07 * (i % 3))
    for i, (u, v) in enumerate(((5.0, -1.35), (6.7, -1.5), (8.3, -1.52), (9.2, -1.5), (10.1, -1.5), (11.8, -1.35))): pl(("0185_WoodlandFern", "0193_WhiteFlowers_Cushion")[i % 2], *lg(u, v), 50 * i, .8)
    e = lambda u, v: at(BE, 120., u, v)
    for k, u, v, w, s in (("0123_LimestoneBoulder", 12.75, .62, 30, .95), ("0141_StreamBoulder_MossCap", 12.45, 1.45, 200, .95), ("0141_StreamBoulder_MossCap", 12.30, -.10, 80, .60)): x, y = e(u, v); add(k, x, y, -.16, w, "stream", s)
    for k, u, v, w, s in (("0185_WoodlandFern", 12.9, 1.75, 10, 1.), ("0185_WoodlandFern", 13.45, .30, 140, .95), ("0171_GardenShrub_FreshGreen", 13.8, 1.35, 60, .8)): x, y = e(u, v); add(k, x, y, g(x, y), w, "plants", s)
    # house with shutters, porch and washing
    hs = lambda u, v: at(H0, HY, u, v); hz = .18; add("0008_GardenHouse_StoneClayHip", *H0, hz, HY, "house"); add("0038_ShutterRow_FourLouvred", *hs(.95, 0), hz + 3.62, HY, "house"); add("0239_LeanToPorch_ClayBraced", *hs(.35, 0), 0, HY, "house"); add("0277_PorchWashLine_FiveCloths", *hs(2.3, -1.45), 2.30, HY, "house"); add("0197_WhiteClimber_HouseCorner", *hs(12.4, 0), 0, HY, "plants")
    # gate, pier, fig
    px, py = -1.666, 2.234; p = add("0215_GardenPier_RoughBlocks", px, py, 0, 10, "gate"); h = p.link("gate")[0]; add("0215_GardenGate_HeavyRingLatch", h[0], h[1], .02, 100, "gate"); add("0196_WallIvyStrand", px + .05, py - .335, 1.9, 0, "plants"); add("1213_FieldWall_MossBoulders4m", px - .40 - 4.0, py - .1, -.05, 0, "gate"); fg = (-2.95, 3.55); add("0166_FigTree_BroadLeavesOverPath", *fg, g(*fg), 12, "plants")
    # table with the jug on the paving, a chair at its far side
    tx, ty = 1.86, 3.46; add("0271_GardenTable_EndBoards2m", tx, ty, 0, 0, "table"); add("0310_GardenChair_SlatBack", tx + .10, ty + .80, 0, 6, "table"); add("0317_EnamelJug_GardenSprigs", tx - .05, ty - .02, .755, 200, "table"); add("0299_TeaTowel_OverTableEdge", tx + .28, ty - .46, .755, 0, "table")
    # bank of the stream: boulders, ferns, white flowers, green shrubs, lavender
    for x, y, w, s in ((-2.24, 5.05, 20, .95), (-2.25, 6.95, 150, .80), (-2.30, 8.75, 250, .95), (-3.30, 10.9, 60, .8)): add("0141_StreamBoulder_MossCap", x, y, g(x, y) + .02, w, "stream", s)
    B_ = lambda k, x, y, w, s=1., dz=0.: add(k, x, y, g(x, y) + dz, w, "plants", s)
    for k, x, y, w, s in (("0193_WhiteFlowers_Cushion", -1.98, 6.05, 0, 1.05), ("0193_WhiteFlowers_Cushion", -2.45, 7.75, 100, .9), ("0185_WoodlandFern", -2.02, 7.85, 40, .8), ("0185_WoodlandFern", -2.15, 9.75, 200, .95), ("0185_WoodlandFern", -2.05, 4.15, 120, .85), ("0185_WoodlandFern", -2.75, 6.1, 300, .9),
        ("0171_GardenShrub_FreshGreen", -2.85, 7.95, 0, 1.05), ("0171_GardenShrub_FreshGreen", -3.35, 6.35, 130, .9), ("0171_GardenShrub_FreshGreen", -3.75, 9.3, 250, 1.1), ("0171_GardenShrub_FreshGreen", -2.55, 4.7, 60, .8), ("0194_Lavender_MoundFullBloom", -2.35, 10.55, 0, 1.05), ("0194_Lavender_MoundFullBloom", -3.05, 11.75, 130, 1.), ("0194_Lavender_MoundFullBloom", -3.85, 13.1, 220, 1.05), ("0194_Lavender_MoundFullBloom", -4.6, 14.4, 300, 1.)): B_(k, x, y, w, s)
    for x, y, w in ((-6.30, 9.75, 112), (-7.82, 13.50, 100), (-8.54, 17.48, 113), (-10.13, 21.20, 116)): add("1213_FieldWall_MossBoulders4m", x, y, g(x, y) - .04, w, "far wall")
    # the hillside below, the town, the bay and the hills beyond
    q = rocks(L, g, 26, 5, (-60, 12, -9, 70), lambda x, y, z: z < -1.2 and beyond(x, y) > 2.5, ("0165_Cypress_SlimColumn_LOD1", "0165_Cypress_OldTwinTop_LOD1", "0161_WindShapedOak_LOD1", "0168_LowSpreadingTree_LOD1"), (.7, 1.0), .1, "trees", 5.)
    for k, x, y, z, w in (("1010_FarTown_HillBlock_Dense", -66, 118, -31.5, 200), ("1010_FarTown_HillBlock_Gardens", -8, 150, -31.5, 188), ("1009_FarTown_QuayRow72m", -40, 178, -33., 190)): add(k, x, y, z, w, "far")
    for k, x, y, w, s in (("1140_FarHill_WoodedTrees300m", -430, 700, 22, .8), ("1140_FarHill_WoodedRidge420m", -130, 860, 4, .85), ("1140_FarHill_WoodedRidge420m", -560, 1150, 18, 1.25), ("1140_FarHill_WoodedRidge420m", 80, 1350, 0, 1.35), ("1140_FarHill_WoodedRidge420m", -430, 1900, 10, 2.0)): add(k, x, y, SEA - 2, w, "far", s)
    free = lambda x, y: not paved(x, y) and side(x, y)[0] > 2.35 and beyond(x, y) < -.4 and math.hypot(x - fg[0], y - fg[1]) > .9 and not (y < 2.75)
    lawn(L, g, (-11.4, 2.6, -1.8, 23.5), free, 51, 1.7, ("1181_GreenTurf_Plain_LOD1", "1181_GreenTurf_Daisies_LOD1", "1200_GreenMeadow_WhiteUmbels_LOD1"))
    lawn(L, g, (-11.2, 2.4, -1.2, 23.5), lambda x, y: free(x, y) or 1.75 < side(x, y)[0] <= 2.35 and not paved(x, y) and 2.75 < y < 22, 53, 1.25, ("1181_GreenTurf_Plain_LOD2",))
    def yard(x, y):                                                       # grass behind the paving, up to the porch
        u, v = back(BE, 120., x, y); a, c = back(H0, HY, x, y); return u > 13.6 and beyond(x, y) < -.5 and c < -3.4 and a > -6
    lawn(L, g, (-13.6, 19, -2, 40), yard, 52, 1.7, ("1181_GreenTurf_Plain_LOD1", "1181_GreenTurf_Daisies_LOD1", "1181_GreenTurf_Plain_LOD1"))
    L.allow_named(MEANT); x0, y0, st, nx, ny = -112., -12., .5, 300, 340; z = [[g(x0 + i * st, y0 + j * st) for i in range(nx)] for j in range(ny)]; land = dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "meadow"], z=z, kind=[[1 if beyond(x0 + i * st, y0 + j * st) > -.5 else 0 for i in range(nx)] for j in range(ny)])
    return L, dict(sky=dict(SKY(111.7, 9.5, .62, 11.), fill=3.3), haze=HAZE(7500, 80, (.46, .34, .36)), swell=.4, water=SEA, bed=SEA - 8, ground=[], ground_data=land, lamps=[dict(at=[*lg(3.6, 4.4), TZ + 2.5], watt=120)] + [dict(at=[*lg(u, 4.6), TZ + 2.4], watt=90) for u in (8.4, 13.2)],
        cameras=[dict(name="path_and_loggia", eye=[0, 0, EYE], look=[0, 10, EYE - .20], lens=26, exposure=1.45), dict(name="terrace", eye=[*lg(13.95, 1.0), TZ + 1.65], look=[*lg(3.0, 1.35), TZ + 1.35], lens=24, exposure=1.4), dict(name="stream", eye=[.75, 2.9, 1.25], look=[-1.55, 7.6, -.15], lens=32, exposure=1.35), dict(name="bay", eye=[-4.6, 12.2, 1.65], look=[-13., 34., -1.6], lens=26, exposure=1.35)])
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--out", default=""); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); os.chdir(HERE)
    L, view = garden(P); M.amber(view); f = os.path.join(HERE, "validation", "scenes", "garden"); os.makedirs(f, exist_ok=True); json.dump(view.pop("ground_data"), open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"; view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/")
    D = L.write(f, {}, dict(view=view)); print("garden:", D["placed"], "pieces,", D["triangles"], "triangles, passed", D["passed"])
    if not a.no_pictures:
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_garden_%s.png" % os.path.basename(q)[5:-4]))
    sys.exit(not D["passed"])
