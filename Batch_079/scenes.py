#!/usr/bin/env python3
"""The twelve concept pictures, laid out from finished pieces.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Every layout stands in the frame of the project: quays at z = 0, water at -1.60 (mean). The sky panorama of this batch and a sun lamp in the same place light the pictures.
Works only inside the repository: it uses tools/placement and the other batches. Writes validation/scenes/<name>/ (placements.csv with Unreal values, layout.json, plan.svg) and
previews/_assembly_<name>_<camera>.png. Water, open ground, haze and people (one grey figure) are stand-ins for the picture."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def mod(b): s = importlib.util.spec_from_file_location("scenes_" + b, os.path.join(ROOT, "Batch_" + b, "scenes.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
M76 = mod("076"); rect, sm, Place, SEA = M76.rect, M76.sm, M76.Place, M76.SEA; grid = lambda *a: dict(M76.grid(*a), kinds=["earth", "meadow"])
SKY = lambda az, el=10., strength=1., energy=5.: dict(image="../../../textures/T_BM_SkyTwilight_BC.png", sun=[az, el], strength=strength, energy=energy)
HAZE = lambda depth=6000, start=60, colour=(.40, .31, .40): dict(start=start, depth=depth, colour=list(colour))


def _at(p, x, y): return p.o[0] + p.c * x - p.s * y, p.o[1] + p.s * x + p.c * y
Place.at = _at
def shift(p, names, dx, dy=0., dz=0., yaw=None):
    """Moves pieces that a borrowed function has placed already."""
    for q in p.q:
        if any(n in q.piece.name for n in names): q.pos = (q.pos[0] + dx, q.pos[1] + dy, q.pos[2] + dz)
def trawler(L, x, y, z, yaw, lights=True):
    """Trawler of Batch_077 with all its loose parts; returns the hull."""
    b = L.put("1406_Trawler14m_GreenHull", (x, y, z), yaw, group="boat"); q = [b]; at = lambda n: tuple(b.link(n)[0]); add = lambda k, p, w=0., **o: q.append(L.put(k, p, yaw + w, group="boat", **o)) or q[-1]; c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); d = at("wheelhouse door")
    add("1406_Trawler14m_WheelhouseDoor", (d[0] - .92 * c, d[1] - .92 * s, d[2])); add("1406_Trawler14m_HatchCover", at("hatch cover")); add("1406_Trawler14m_TrawlBoard", at("trawl board starboard"), -16); add("1406_Trawler14m_TrawlBoard", at("trawl board port"), 196); add("0091_TrawlNet_HeapWithFloats", at("net on deck"), 90)
    v = add("1406_Searchlight_Swivel", at("searchlight"), 25); add("1406_Searchlight_Head", tuple(v.link("lamp axis")[0]), 25, pitch=6); [add("0909_BoatFender_CorkInNet", at("fender %s %d" % (e, i)), w) for e, w in (("port", 180), ("starboard", 0)) for i in (1, 2, 3, 4)]; L.allow(*q); return b


def harbour(P):
    """Picture 'harbour with the horned clock tower': trawler with its stern at a narrow quay, houses on the left; across the water the town hill with the tower, iron arch bridge, cranes, steamer and ship hall."""
    L = O.Layout(P, "harbour"); q = []; add = lambda k, x, y, z=0., w=0., g="near", **o: q.append(L.put(k, (x, y, z), w, group=g, **o)) or q[-1]; W = "0082_QuayWall"; w = add(W, -16, 0)
    for _ in range(14): w = L.join(W, "start", w, "end", "near"); q.append(w)
    q.append(trawler(L, .1, -8.7, -.90, 250))
    for k, x, y in (("0007_NarrowRowhouse", -10.6, 3.2), ("0008_FishermansHouse", -5.4, 3.1), ("0509_MerchantHouseNarrow", 3.9, 3.4), ("0508_FishermansHouseGable", 10.4, 3.3), ("2009_MerchantHouseHill", 18.0, 3.6), ("0009_MerchantHouse", 32.8, 3.6)): add(k, x, y, 0, 0, "houses")
    [add("0197_Wisteria_Run2m", -2.6 + 2 * i, 3.04, 3.05) for i in range(2)]; add("0197_Wisteria_TrunkFoot", -2.2, 3.0, .1); add("0197_Wisteria_HangingFlowers", -1.6, 2.96, 3.2); [add("0247_CopperPipe_Straight2m", -3.35, 2.94, .10 + 2 * i, 0, pitch=-90) for i in range(3)]; add("1073_ShaftAwning_ClothOut", 7.0, 2.35, 2.95); add("1073_ShaftAwning_FrontBar", 7.0, .87, 2.55)
    add("0085_TimberBollard_IronMushroom", -6.3, .85, 0, 20); add("0085_TimberBollard_IronMushroom", -3.6, .5); add("0085_TimberBollard_IronMushroom", 9.6, .55); add("0091_TrawlNet_HeapWithFloats", -6.6, 2.15, 0, 40); add("2265_DeckLantern_Weighted", -7.15, 1.35, 0, 15); add("0386_BandedBarrel", -2.7, 2.25); add("0386_BandedBarrel", -1.85, 2.28, 0, 70); add("0387_OpenBarrel", -1.0, 2.3, 0, 30); add("2882_RollerCrate_TinPatch", 1.2, 2.2, 0, 90); add("0862_FishCreel_LiddedHip", -5.2, 2.75, 0, 120)
    add("0085_MooringLine_Slack6m", -3.6, .5, 0, -68); add("0085_MooringLine_Taut", 9.6, .55, 0, 212); [add("0083_MooringPost", x, -.35, 0) for x in (-1.2, 7.0, 13.6)]; add("0585_QuayFender_RopeRoll2m", 12, 0)
    A = -26.; c, s_ = math.cos(math.radians(A)), math.sin(math.radians(A)); D = 130.; f = Place(L, (-11.6 + D * c, 1.75 + D * s_, 0), A - 90); T_ = "1010_FarTown_"                # frame of the far shore: x to the right of the picture, y away from it
    f.put("1009_FarTown_QuayRow72m", -112, 0); f.put("1009_FarTown_QuayRow72m", -40, 6, 0, -6); a = f.put(T_ + "HillBlock_Dense", -122, 22, 3); b = f.join(T_ + "HillBlock_Square", "block start", a, "block end"); f.join(T_ + "HillEdge_Left", "block", a, "block start"); f.join(T_ + "HillEdge_Right", "block", b, "block end"); g = f.put(T_ + "HillBlock_Gardens", -128, 70, 23); f.join(T_ + "HillEdge_Right", "block", g, "block end")
    [setattr(f.put("1280_ClockTower_" + n_, -54, 44, 15.4 + 1.3 * h_, -26, "tower"), "scale", 1.3) for n_, h_ in (("Base", 0), ("Shaft46", 5.96), ("ClockStorey", 10.56), ("HornCrown", 16.20), ("Bell", 20.74))]; f.put("1012_FarTown_CouncilHall", -112, 118, 42); f.put("1116_FarBridge_IronArch", -4, 34, 13, 0, "bridges"); f.put(T_ + "HillBlock_Gardens", 25, 34, 2.5); f.put(T_ + "HillEdge_Right", 85, 34, 2.5)
    for k, x, y, z, w in (("1093_FarHarbour_Crane_JibOut", 22, -6, 0, 24), ("1093_FarHarbour_Crane_JibUp", 37, -4, 0, -30), ("1094_FarHarbour_ShipHall", 62, -14, 0, 14), ("1098_FarHarbour_Mole72m", 50, -1, SEA, 0)): f.put(k, x, y, z, w, "harbour")
    t = f.put("1405_FarHarbour_Steamer", 30, -34, SEA, 186, "sea"); f.join("1260_FarSmoke_Stack30m", "source", t, "smoke", "sea", yaw=A - 96); f.put("1406_FarHarbour_FishingFleet", -26, -40, SEA, 6, "sea"); f.put("1406_FarHarbour_BoatUnderSail", -4, -30, SEA, 160, "sea")
    [f.smoke(x, y, z, r, .3) for x, y, z, r in ((-90, 26, 24, 5), (-60, 30, 24, -4), (-100, 88, 45, 2), (-20, 12, 20, 8))]; [f.put(k, x, y, -3, r, "hills") for k, x, y, r in (("1140_FarHill_Wooded300m", -90, 108, 6), ("1140_FarHill_Wooded300m", 160, 96, -8), ("1140_FarHill_Fields280m", 330, 60, -30), ("1140_FarHill_Wooded300m", -350, 150, 20))]
    L.allow(*q, *f.q); e = (-11.6, 1.75, 1.95)
    return L, dict(sky=dict(SKY(-128, 15, .85, 8.5), fill=1.35), haze=HAZE(5200, 70, (.42, .34, .42)), swell=.34, water_colour=[.008, .024, .038], water=-.9, bed=-9, ground=[dict(points=rect(-24, .9, 60, 40), z=-.012, kind="paving")], cameras=[dict(name="trawler_and_town", eye=list(e), look=[e[0] + 20 * c, e[1] + 20 * s_, 1.95], lens=24, exposure=.75)])


def saltworks(p):
    """Six pans, channel and open shed with salt heaps in the frame of p (Batch_072)."""
    for j, y in enumerate((-6, 1)): [p.put("1150_SaltPan_" + ("Raked" if (i + j) % 2 else "Brine"), 8 * i, y, 0, 0, "salt") for i in range(3)]
    a = p.put("1152_SaltPan_Channel4m", 0, 0, 0, 0, "salt")
    for i in range(1, 6): a = p.join("1152_SaltPan_" + ("ChannelGate" if i % 2 else "Channel4m"), "start", a, "end", "salt")
    b = [p.put("1239_SaltShed_Bay4m", 6 + 4 * i, 9.2, 0, 0, "salt") for i in range(3)]; p.join("1239_SaltShed_End", "shed", b[0], "bay start, back corner", "salt"); p.join("1239_SaltShed_End", "shed", b[2], "bay end", "salt"); [p.put("1239_SaltShed_Heap", 8 + 4 * i, 12.2, 0, 170 * i, "salt") for i in range(2)]
def bell(p, x, y, z, yaw, turn=0.):
    d = p.put("1096_HeadlandBell_Drum", x, y, z, yaw, "bell"); h = p.join("1096_HeadlandBell_Horns", "drum", d, "horns", "bell", yaw=p.yaw + turn); p.join("1096_HeadlandBell_Bell", "axle", h, "bell axle", "bell")
def seat(L, x, y, yaw):
    """Window seat with cushions and sleeping cat; the wall is behind (x, y), the front looks towards -Y before turning."""
    p = Place(L, (x, y, 0), yaw); p.put("0311_WindowSeat_Bench1m6", 0, 0, 0, 0, "room"); p.put("0311_WindowSeat_CushionPair", .155, -.004, .552, 90, "room"); p.put("0311_Cat_AsleepCurled", -.485, -.298, .552, -30, "room"); return p.q
def rocks(L, z, n, seed, box, ok, kinds=("0123_LimestoneBoulder", "0124_AngularRockCluster", "2623_BoulderInThree_Fitting", "1623_DripBoulder_Undercut"), scale=(.8, 1.9), sink=.25, group="rocks", apart=2.6):
    """Scatters pieces on a ground function where ok(x, y, z) says so."""
    r = random.Random(seed); at, q = [], []
    for _ in range(n * 60):
        x, y = r.uniform(box[0], box[2]), r.uniform(box[1], box[3]); h = z(x, y)
        if len(q) >= n or not ok(x, y, h) or any(math.hypot(x - a, y - b) < apart for a, b in at): continue
        at.append((x, y)); k = r.uniform(*scale); q.append(L.put(r.choice(kinds), (x, y, h - sink * k), round(r.uniform(0, 360)), group=group, scale=round(k, 2)))
    return q


def kitchen(P):
    """Picture 'kitchen with the open balcony door': table with net and bread, stove, green cupboard, window seat with the cat; outside roofs, salt pans and the bell on its headland."""
    L = O.Layout(P, "kitchen"); q = []; add = lambda k, x, y, z=0., w=0., g="room", **o: q.append(L.put(k, (x, y, z), w, group=g, **o)) or q[-1]; SEA_ = -15.5
    w = add("0228_DoorwayWall_WideOpening_4m", 0, 0); f = add("0543_BalconyDoor_Frame2m", *w.link("opening")[0]); add("0543_BalconyDoor_LeafLeft", *f.link("leaf left")[0], 92); add("0543_BalconyDoor_LeafRight", *f.link("leaf right")[0], -100)
    [add("0225_InnerWall_200", 0, 2 + 2 * i, 0, -90) for i in range(3)]; [add("0225_InnerWall_200", 4, 2 * i, 0, 90) for i in range(3)]; [add("0221_FloorPanel_2m", x, y) for x in (0, 2) for y in (0, 2, 4)]; [add("0221_FloorPanel_2m", x, y, 3.2) for x in (0, 2) for y in (0, 2, 4)]
    add("1234_BalconyModule_Gallery_4m", 0, 0, 0, 0, "gallery"); [add("1234_BalconyModule_GalleryEnd", x, 0, 0, 0, "gallery") for x in (0, 3.955)]; add("0091_BalconyRailing_NetsDrying", 2.55, -1.93, 0, 180, "gallery"); add("0862_CrabPot_WickerDome", 2.95, -1.25, 0, 30, "gallery"); add("0774_ClayPot_DoorShrub", .62, -1.45, 0, 60, "gallery", scale=.8)
    X = 3.9; add("0781_CornerStove_ArchedDoor", X - .42, 2.52, 0, -118); add("0784_GreenCupboard_KneadingSlide", X - .26, 1.30, 0, -90); add("0298_WallShelf_KitchenWare", X, 1.30, 1.35, -90); add("0273_ShelfPot_TrailingHeartLeaf", X - .13, 1.84, 1.77, -90)
    q += seat(L, .1, 1.02, 90); add("0319_Boots_WorkPairLaced", .98, 1.55, 0, 60); add("2316_WornRug_CurledCorner", 1.55, 1.15, 0, 90); add("0314_Curtain_LinenInTheWind", 2.84, .235, 0, 180)
    t = (2.12, 2.98); T_ = .7455; add("0271_GardenTable_Planks1m8", *t); add("0310_DiningChair", 1.86, 1.94, 0, 176); add("0310_ChairBack_CoatAndScarf", 1.86, 1.94, 0, 176)
    for k, x, y, yaw in (("0288_BreadBoard_TornLoaf", .02, -.16, 170), ("0294_Mug_BlueGlazeRun", .32, -.10, 200), ("0317_Jar_DriedLavender", .76, -.22, 30), ("0091_NetMending_NetAndShuttle", -.42, -.05, 176), ("0091_NetMending_TwineBall", .56, .0, 20)): add(k, t[0] + x, t[1] + y, T_, yaw, "table")
    for k, x, y, z, a in (("1508_FishermansHouseQuay", 5.6, -13.5, -8.2, 8), ("2508_FishermansHouseRepaired", -4.5, -21, -10.0, -10), ("1010_HillsideHouseWide", 9.5, -31, -11.2, 16), ("1508_FishermansHouseQuay", -1.0, -38, -11.9, -6), ("0010_HillsideCottage", -15, -33, -11.5, -18), ("2508_FishermansHouseRepaired", 14, -48, -13.4, 10)): add(k, x, y, z, a, "houses")
    A, B = (-78., -132.), (-7., -160.)                                                                                # headland: ridge from A, on the right, down to the bell at B
    def g(x, y):
        dx, dy = B[0] - A[0], B[1] - A[1]; t_ = min(1, max(0, ((x - A[0]) * dx + (y - A[1]) * dy) / (dx * dx + dy * dy))); d = math.hypot(x - A[0] - t_ * dx, y - A[1] - t_ * dy); n = 1.5 * math.sin(x * .16 + 1.2 * math.sin(y * .11)) + 1.1 * math.sin(y * .21 - x * .07); top = 17 - 26.5 * t_ ** .8; ridge = top - (top + 23) * sm(6 + 5 * t_, 26 + 16 * (1 - t_), d + n) + .5 * n
        town = -8.6 - 5.0 * sm(10, 58, -y + .10 * x + n) - 8 * sm(62, 80, -y + .10 * x + .5 * n) - 5 * sm(22, 44, x - 6); z = max(ridge, town if y > -90 else -40); f = sm(-50, -42, x) * sm(-1, -7, x) * sm(-138, -132, y) * sm(-108, -114, y); return round(z + (SEA_ + 1.0 - z) * f, 3)
    p = Place(L, (-13.5, -128, SEA_ + 1.03), 180); saltworks(p); r = Place(L, (0, 0, 0), 0); r.put("1096_HeadlandBell_RockyPoint", B[0], B[1], SEA_ + 7, 68.4, "rocks"); bell(r, B[0], B[1], SEA_ + 7, 20, 25); [r.put(k, x, y, SEA_, w, "rocks") for k, x, y, w in (("1124_ShoreRocks_Group", 13, -168, 20), ("1137_ShoreRocks_Skerry", 24, -176, -25), ("1124_ShoreRocks_Group", 3, -146, 140), ("1137_ShoreRocks_Skerry", 9, -188, 40))]; q += p.q + r.q; pans = lambda x, y: -46 < x < -8 and -146 < y < -104
    q += rocks(L, g, 60, 5, (-90, -186, 6, -96), lambda x, y, z: SEA_ - .6 < z < SEA_ + 10 and not pans(x, y)); q += rocks(L, g, 90, 6, (-110, -180, -8, -96), lambda x, y, z: z > SEA_ + 5 and not pans(x, y) and math.hypot(x - B[0], y - B[1]) > 11, ("1164_RockPine_EightPads", "1195_ThornThicket_2m6", "1161_LyingCoastOak", "1195_ThornThicket_2m6", "0171_WetlandShrub"), (.8, 1.2), .15, "trees", 4.2)
    L.allow(*q); return L, dict(sky=dict(SKY(-30, 12, .9, 7.), fill=1.6), haze=HAZE(7000, 80), swell=.5, water=SEA_, water_colour=[.020, .060, .095], bed=SEA_ - 8, ground=[], ground_data=grid(-200, -210, 2.0, 126, 102, g, lambda z: z > SEA_ + 2.2), tint=[dict(asset="0225_InnerWall_200", material="M_BM_LimePlaster", rgb=[1.10, .92, .66]), dict(asset="0228_DoorwayWall_WideOpening", material="M_BM_LimePlaster", rgb=[1.10, .92, .66])], lamps=[dict(at=[3.36, 2.62, .55], watt=160), dict(at=[1.3, 5.2, 2.7], watt=420), dict(at=[3.0, 3.5, .45], watt=60)], cameras=[dict(name="table_and_view", eye=[1.9, 4.4, 1.5], look=[1.9 + 4 * .208, 4.4 - 4 * .978, 1.5 - 4 * .137], lens=24, exposure=.42), dict(name="view", eye=[1.9, .4, 1.62], look=[-1.0, -10, .2], lens=26, exposure=.6)])


def bakery_house(L, at, yaw):
    """Bakery front (Batch_029) with a stone ground floor behind it and a storey and roof of the construction kit, 8 x 4 m; at = left corner of the front seen from the street, at street level."""
    p = Place(L, at, yaw); u = lambda k, x, y, z=0., w=0., g="bakery": p.put(k, x, y, z, w, g); B = "1063_BakeryFront_"; f = .15; X = .5
    b = u(B + "Front", X, 0, f); [u(B + n, X + x, y, f + z, w) for n, x, y, z, w in (("Glass", 0, 0, 0, 0), ("DoorLeaf", 5.02, .09, 0, 0), ("Awning", 3.42, 0, 2.44, 0), ("Bread", 3.42, .05, 1.0, 0), ("OvenWall", 3.42, 1.6, 0, 0))]
    [u("0076_StonePilaster_Mid", x, 0, f) for x in (.25, 7.75)]; [u("0226_StoneWall_2m", 0, 2 + 2 * j, f, -90) for j in (0, 1)]; [u("0226_StoneWall_2m", 8, 2 * j, f, 90) for j in (0, 1)]; [u("0226_StoneWall_2m", 8 - 2 * i, 4, f, 180) for i in range(4)]; z = f + 3
    [u("0221_FloorPanel_2m", 2 * i, 2 * j, h) for i in range(4) for j in (0, 1) for h in (f, z)]
    for i in range(4):
        w = u("0227_WindowWall_2m" if i in (0, 2, 3) else "0225_FullWall_2m", 2 * i, 0, z); u("0225_FullWall_2m", 8 - 2 * i, 4, z, 180); u("0231_RoofPanel_2m", 2 * i, 0, z + 3); u("0231_EaveExtension_2m", 2 * i, 0, z + 3); u("0231_RoofPanel_2m", 8 - 2 * i, 4, z + 3, 180); u("0231_EaveExtension_2m", 8 - 2 * i, 4, z + 3, 180); u("0232_RidgeJoint_2m", 2 * i, 2, z + 4.5)
        if i == 1: continue
        u("0053_CasementWindow_Frame", 2 * i + 1, 0, z + .9); u("0053_CasementWindow_LeafLeft", 2 * i + .571, .124, z + .972); u("0053_CasementWindow_LeafRight", 2 * i + 1.429, .124, z + .972); u("0054_LouveredShutter_OpenLeft", 2 * i + .56, -.03, z + .93); u("0054_LouveredShutter_OpenRight", 2 * i + 1.44, -.03, z + .93)
    for x, w in ((0, 0), (8, 180)): y0, y1 = (0, 4) if w == 0 else (4, 0); [u("0225_FullWall_2m", x, y, z, -90 if w == 0 else 90) for y in ((2, 4) if w == 0 else (0, 2))]; u("0231_RoofVerge_Left", x, y0, z + 3, w); u("0231_RoofVerge_Right", x, y1, z + 3, w + 180); u("0231_RoofVerge_LeftEave", x, y0, z + 3, w); u("0231_RoofVerge_RightEave", x, y1, z + 3, w + 180); u("0232_RidgeJoint_End", x, 2, z + 4.5, w); u("0229_GablePanel_2m", x, y1, z + 3, w - 90)
    return p


def street(P):
    """Picture 'street with wash place, tram and bakery': arcade with the basins on the left, bakery on the right, tram crossing, street down to the green iron hall above the sea."""
    L = O.Layout(P, "street"); q = []; add = lambda k, x, y, z=0., w=0., g="street", **o: q.append(L.put(k, (x, y, z), w, group=g, **o)) or q[-1]; F = "1241_WashFountain_"; SEA_ = -16.
    add(F + "TwinBasin6m", -1.2, 4.35, 0, 0, "wash"); a = add(F + "ArcadeBay", -1.2, 2.3, 0, 0, "wash"); b = L.join(F + "ArcadeBay", "start", a, "end", "wash"); e = L.join(F + "ArcadeEnd", "bay", b, "end", "wash"); q += [b, e]; [add("0277_WashLine_ThreeSheets", x + .26 - 1.2, 2.57, 2.34, 0, "wash") for x in (3,)]
    [add("0001_RoughLimestoneWall", -2.4 + 4 * i, 4.9, z, 0, "wash") for i in range(2) for z in (0, 3)]; add("0320_WashBasket_HeapedLinen", .35, 1.85, 0, 200); add("0320_WashBasket_FoldedLinen", 1.0, 1.62, 0, 12)
    h = bakery_house(L, (10.2, -2.55, 0), 180); q += h.q; add("0401_Handcart", 1.3, -2.2, 0, 188); add("0401_HandcartLoad_Melons", 1.3, -2.2, 0, 188); add("0774_ClayPot_DoorShrub", 10.75, -2.1, 0, 40); add("0261_WroughtStreetLamp", 11.3, -1.7, 0, 180)
    T0 = 13.6; [add("1413_StreetTrack_Double", T0 + 2.6, y, 0, 90, "track") for y in range(-26, 27, 4)]; add("1418_StreetTram_GreenCream", T0, 4.3, -.28, 90, "track"); W = "1413_Overhead_"
    [add(W + "MastTwoTracks", T0 - 2.6, y, 0, 90, "track") for y in (-9, 21)]; [add(W + "ContactWire20m", x, y, 0, 90, "track") for x in (T0, T0 + 2.6) for y in (-19, 1)]
    for k, x, y, z, w in (("2516_ApartmentsRepaired", 19.6, 6.2, 0, 0), ("2009_MerchantHouseHill", 32.5, 5.4, 0, 0), ("0508_FishermansHouseGable", 44.5, 5.0, -1.0, 0), ("0009_MerchantHouse", 28.8, -3.9, 0, 180), ("2508_FishermansHouseRepaired", 40.6, -4.1, -.6, 180), ("0008_FishermansHouse", 53, -4.4, -2.4, 180)): add(k, x, y, z, w, "houses")
    add("0197_Wisteria_TrunkFoot", 25.6, 6.15, .05, 0, "plants"); [add("0197_Wisteria_Run2m", 21.5 + 2 * i, 6.18, 3.0, 0, "plants") for i in range(3)]; add("0197_Wisteria_HangingFlowers", 24.0, 5.98, 3.2, 0, "plants")
    H = "1260_PumpHall_"; o = Place(L, (62, 1.5, -5.4), 0); a = o.put(H + "ArchedBay", 0, 0, 0, 0, "hall"); o.join(H + "EntranceGable", "bay", a, "bay start", "hall")
    for _ in range(4): a = o.join(H + "ArchedBay", "bay start", a, "bay end", "hall")
    q += o.q; add("0175_PlaneBough_TopEdge", -.9, 3.4, 4.35, -48, "plants"); add("1093_FarHarbour_Crane_JibUp", 118, -14, -15, 60, "harbour")
    def g(x, y): z = -5.4 * sm(36, 60, x); return round(z - 14 * sm(84, 96, x) - 14 * sm(24, 40, abs(y)) * sm(40, 60, x), 3) - .012
    L.allow(*q); return L, dict(sky=dict(SKY(158, 19, .6, 9.), fill=2.0), haze=HAZE(6500, 60, (.28, .24, .31)), swell=.6, water_colour=[.010, .035, .060], water=SEA_, bed=SEA_ - 8, ground=[], ground_data=dict(grid(-20, -60, 1.0, 130, 121, g, lambda z: 0), kinds=["M_BM_CobblesWornLoaves", "M_BM_CobblesWornLoaves"]), lamps=[dict(at=[6.3, -4.35, 1.45], watt=60), dict(at=[8.6, -3.5, 2.5], watt=30)], cameras=[dict(name="wash_place_and_tram", eye=[-1.75, 1.0, 1.72], look=[9, 1.75, 2.02], lens=24, exposure=.7), dict(name="to_the_sea", eye=[9.5, .6, 1.7], look=[40, .4, 1.9], lens=30, exposure=.8)])


def garden_house(L, at, yaw):
    """Two-storey stone house, 8 x 4 m, from the construction kit: door and window below, a wall of louvred screens above, tiled roof with chimneys, climbers. at = left corner of the front."""
    p = Place(L, at, yaw); u = lambda k, x, y, z=0., w=0., g="house": p.put(k, x, y, z, w, g); f = .1
    for z in (f, f + 3):
        for i in range(4):
            if (i, z) != (1, f): u("0226_StoneWall_2m", 2 * i, 0, z)
            u("0226_StoneWall_2m", 8 - 2 * i, 4, z, 180)
        [u("0226_StoneWall_2m", 0, 2 + 2 * j, z, -90) for j in (0, 1)]; [u("0226_StoneWall_2m", 8, 2 * j, z, 90) for j in (0, 1)]; [u("0221_FloorPanel_2m", 2 * i, 2 * j, z) for i in range(4) for j in (0, 1)]
    u("0228_DoorwayWall_2m", 2, 0, f)
    z = f + 6
    for i in range(4): [u(k, 2 * i, 0, z) for k in ("0231_RoofPanel_2m", "0231_EaveExtension_2m")]; [u(k, 8 - 2 * i, 4, z, 180) for k in ("0231_RoofPanel_2m", "0231_EaveExtension_2m")]; u("0232_RidgeJoint_2m", 2 * i, 2, z + 1.5)
    for x, w in ((0, 0), (8, 180)): y0, y1 = (0, 4) if w == 0 else (4, 0); u("0231_RoofVerge_Left", x, y0, z, w); u("0231_RoofVerge_Right", x, y1, z, w + 180); u("0231_RoofVerge_LeftEave", x, y0, z, w); u("0231_RoofVerge_RightEave", x, y1, z, w + 180); u("0232_RidgeJoint_End", x, 2, z + 1.5, w); u("0229_GablePanel_2m", x, y1, z, w - 90)
    u("1038_LouvredScreen_FourPanels", 3.15, -.002, f + 3.82); [u("1231_EaveExtension_Veranda_4m", x, 0, f + 2.98) for x in (0, 4)]; u("0197_Wisteria_TrunkFoot", 7.2, -.03, 0, 0, "plants"); u("1196_IvyWall_OldStems", 7.35, -.02, 3.2, 0, "plants"); [u("0033_ChimneyStack_Ridge", x, 2, f + 7.5) for x in (1.4, 6.6)]
    return p


def garden(P):
    """Picture 'garden path with the conservatory': open gate and fig tree on the left, rill beside the path, lavender wall and table on the right, house with the louvred wall and iron conservatory in one line, sea and hills beyond."""
    L = O.Layout(P, "garden"); q = []; add = lambda k, x, y, z=0., w=0., g="garden", **o: q.append(L.put(k, (round(x, 3), round(y, 3), round(z, 3)), w, group=g, **o)) or q[-1]; SEA_ = -34.; E = (-.45, -3.55, 1.62)
    YB = -56.; cb, sb = math.cos(math.radians(YB)), math.sin(math.radians(YB)); F0 = (1.61, 10.15); fr = lambda u, v: (F0[0] + cb * u - sb * v, F0[1] + sb * u + cb * v)          # building line: u along the front towards the viewer, v into the building
    add("0076_StonePilaster_Mid", -2.02, -1.80, -.75, 0, "gate"); add("0076_StonePilaster_Mid", -2.02, -1.80, -.75, 180, "gate"); add("1070_JoineryYard_GateLeaf", -1.76, -1.72, .03, 83, "gate"); add("1213_FieldWall_DryStoneRail", -7.6, -2.00, 0, 0, "gate"); add("0166_FigTree_OldLeaning", -5.0, 1.6, 0, 20, "plants"); add("0175_FigBough_OverTheGate", -1.7, -.6, 3.0, 30, "plants")
    [add("0102_FlagPath_%s" % "AB"[i % 2], 0, -5 + 2 * i, 0, 90 * i, "path") for i in range(6)]; [add("0102_FlagPath_%s" % "AB"[i % 2], *fr(-1.6 - 2 * i, -2.65), -.010, YB, "path") for i in range(4)]; [add("0102_FlagPath_%s" % "AB"[i % 2], *fr(2.4 + 2 * i, -2.30), -.014, YB, "path") for i in range(3)]
    r_ = [add("0656_RillRiffle_GravelBar", -1.98, 8.6, 0, -90, "rill")]; [r_.append(L.join(k, "upstream", r_[-1], "downstream", "rill")) for k in ("0641_Rill_TurfBanks", "0656_RillRiffle_GravelBar", "0642_RillBend_S")]; [q.append(L.put(k + "_WaterSurface", x.pos, x.yaw, group="rill")) for k, x in zip(("0656_RillRiffle", "0641_Rill", "0656_RillRiffle", "0642_RillBend"), r_)]; q += r_[1:]
    for x, y, w, k in ((-3.25, 1.6, 30, .72), (-3.35, 4.0, 160, .85), (-3.1, 6.4, 80, .6), (-3.5, 9.2, 250, .9), (-1.10, 8.6, 20, .25)): add("0123_LimestoneBoulder", x, y, -.12, w, "rill", scale=k)
    [add("1702_LavenderWall_Straight2m", 1.03, 3.5 - 2 * i, 0, -90, "plants") for i in range(2)]; [add("0194_LavenderClump_InFlower", 1.72 + .12 * (i % 2), .15 + .82 * i, .10, 70 * i, "plants", scale=.92) for i in range(5)]; add("0102_FlagPath_A", 0, 6.9, -.006, 90, "path"); add("0102_FlagPath_B", *fr(.4, -2.5), -.012, YB, "path"); ok = lambda x, y: (x - F0[0]) * sb - (y - F0[1]) * cb > 4.2 or x < 0
    for k, n, seed, x0, x1, y0, y1, d in (("0194_LavenderClump_InFlower", 9, 22, -4.6, -3.4, 1.0, 12.0, 1.1), ("0188_RosemaryShrub_Upright", 6, 23, 2.6, 4.2, -.6, 4.2, .95), ("0194_LavenderClump_InFlower", 13, 24, 1.8, 3.0, .6, 5.0, .55), ("1192_RedFlowerBush_55Flowers", 4, 25, -6.6, -4.9, 2.0, 14.0, 1.6), ("0185_WoodlandFern", 8, 26, -3.4, -2.85, .5, 11.0, .9), ("0193_CreamMeadowTuft", 14, 28, -3.6, -2.9, 1.0, 12.0, .6), ("0171_WetlandShrub", 4, 29, -6.7, -5.0, 6.0, 20.0, 2.6)):
        rg, at = random.Random(seed), []
        for _ in range(n * 40):
            x, y = rg.uniform(x0, x1), rg.uniform(y0, y1)
            if len(at) < n and ok(x, y) and all(math.hypot(x - u, y - v) > d for u, v in at): at.append((x, y)); add(k, x, y, -.05, round(rg.uniform(0, 360)), "plants", scale=round(rg.uniform(.85, 1.15), 2))
    t = (1.42, -.90); T_ = .7455; add("0271_GardenTable_Planks1m8", *t, 0, 6, "table"); add("0310_DiningChair", 1.30, -.06, 0, 186, "table"); add("0317_EnamelJug_GardenSprigs", t[0] - .30, t[1] + .06, T_, 215, "table"); add("0299_TeaTowel_OverTableEdge", t[0] + .30, t[1] - .405, T_, 6, "table")
    A = "1216_Conservatory_"; a = add(A + "Bay4m", *fr(0, 4.9), .6, YB, "glass"); d = L.join(A + "DoorBay4m", "bay start", a, "bay end", "glass"); c = L.join(A + "Bay4m", "bay start", d, "bay end", "glass"); q += [d, c, L.join(A + "EndWall", "bay on the right", a, "bay start", "glass"), L.join(A + "EndWall", "bay on the left", c, "bay end", "glass"), L.join(A + "Steps", "terrace", d, "steps", "glass")]
    q += [L.put(A + "DoorLeaf", d.link("hinge left")[0], YB + 100, group="glass"), L.put(A + "DoorLeaf", d.link("hinge right")[0], YB + 180, group="glass")]; [add(A + "GardenChair", *fr(u, 1.35), .6, YB + w, "glass") for u, w in ((1.5, 6), (2.9, -8), (9.2, 4), (10.6, -6))]; [add("0774_ClayPot_DoorShrub", *fr(u, 1.45), .6, w, "plants") for u, w in ((4.35, 0), (7.7, 80))]; add("1280_BracketClock_TwoHorns", *fr(4.0, .45), 3.0, YB, "glass")
    [add("0001_RoughLimestoneWall", *fr(4 * i, 4.93), z, YB, "house") for i in range(3) for z in (-.02, 2.98)]; hy = math.radians(-46); q += garden_house(L, (fr(-.45, -1.0)[0] - 8 * math.cos(hy), fr(-.45, -1.0)[1] - 8 * math.sin(hy), 0), -46).q; side = Place(L, (*fr(-.45, -1.0), 0), 44); [side.put(k, x, -.03, z, 0, "plants") for k, x, z in (("0197_Wisteria_TrunkFoot", 1.1, 0), ("0197_Wisteria_Run2m", .2, 3.0), ("0197_Wisteria_Run2m", 1.6, 4.3), ("1196_IvyWall_OldStems", 2.2, 3.2))]; q += side.q; add("1010_HillsideHouseWide", *fr(-.2, 7.9), .9, YB, "house"); [add("1213_FieldWall_DryStoneRail", -7.2, 2 + 4 * i, 0, 90, "gate") for i in range(5)]
    def g(x, y):
        w = -7.6 + .6 * math.sin(y * .2); o = max(w - x, y - 36, 0.); z = -.04 - .05 * (abs(x) > 1.02) + .05 * math.sin(x * .7) * math.sin(y * .6) * sm(1.2, 4, abs(x)); xr = -1.98 - 1.5 * sm(-3.2, -7.2, y); z -= .28 * (1 - sm(.55, .95, abs(x - xr))) * (-7.2 < y < 8.8); z += -(3.0 * sm(0, 5, o) + 12 * sm(4, 40, o) + 16 * sm(30, 95, o)); return round(z - 8 * sm(95, 130, o), 3)
    f = Place(L, (-38, 104, -31.5), 24); f.put("1010_FarTown_HillBlock_Dense", 0, 0, 0, 180, "far"); f.put("1009_FarTown_QuayRow72m", 30, 30, -1.5, 180, "far"); q += f.q; [add(k, x, y, SEA_ - 2, w, "far") for k, x, y, w in (("1140_FarHill_Wooded300m", -330, 560, 12), ("1140_FarHill_Fields280m", -80, 640, -10), ("1140_FarHill_Wooded300m", 190, 620, 190), ("1140_FarHill_Wooded300m", -560, 430, 40))]
    def free(x, y): u, v = (x - F0[0]) * cb + (y - F0[1]) * sb, -(x - F0[0]) * sb + (y - F0[1]) * cb; return not (abs(x) < 1.7 and y < 8) and not (-3.0 < x < -1.0 and y < 9) and v < -3.9 and not (x > .3 and y < .6 and x < 3.2)
    q += lawn(L, g, (-7.4, -1.2, 8.0, 27), free, 51, 1.75, GREEN[2:]); q += [L.put("1194_FlowerVerge_2m", (x, y, g(x, y) - .02), w, group="plants") for x, y, w in ((-3.3, .8, 80), (-3.2, 2.9, 95), (-3.35, 5.2, 86), (-3.2, 7.6, 92), (-3.4, 10.4, 84), (-4.4, 3.6, 40), (-4.6, 7.8, 130), (1.45, 6.2, 88))]; q += [L.put("1200_GreenMeadow_" + k, (x, y, g(x, y) - .02), w, group="plants") for k, x, y, w in (("WhiteUmbels", -5.9, 3.0, 0), ("VioletSpikes", -5.7, 6.1, 60), ("WhiteUmbels", -5.9, 9.4, 120), ("VioletSpikes", -5.6, 12.6, 200), ("WhiteUmbels", -5.8, 15.6, 260))]
    q += rocks(L, g, 16, 3, (-26, 6, -9, 60), lambda x, y, z: z < -1.0, ("0165_Cypress_SlimColumn", "0170_LeaningWillow", "1161_LyingCoastOak"), (.7, 1.0), .1, "trees", 5.5); tl = fr(5.2, -12.)
    L.allow(*q); return L, dict(sky=dict(SKY(158, 19, .95, 11.), fill=2.4), tint=[dict(asset="1070_JoineryYard_GateLeaf", material="M_BM_PaintedTimber_Mustard", rgb=[.17, .42, .85])], haze=HAZE(5200, 60, (.50, .36, .38)), swell=.5, water=SEA_, bed=SEA_ - 8, ground=[], ground_data=dict(grid(-140, -20, 1.0, 180, 190, g, lambda z: z > -.35)), lamps=[dict(at=[*fr(5.5, 2.2), 2.6], watt=60)], cameras=[dict(name="gate_and_conservatory", eye=list(E), look=[E[0], E[1] + 10, E[2] - .25], lens=24, exposure=.95), dict(name="terrace", eye=[*fr(.6, 1.5), 2.2], look=[*fr(8, .2), 1.8], lens=26, exposure=1.0)])


def river(P):
    """Picture 'under the stone bridge': river arch with nests, clamped pipe, flood arch with the round door, punt with its load, shingle, reeds, wooded hills."""
    L = O.Layout(P, "river"); A = "1116_StoneBridge_"; q = []; add = lambda k, x, y, z=0., w=0., g="bridge", **o: q.append(L.put(k, (x, y, z), w, group=g, **o)) or q[-1]; W_ = -5.
    s_ = add(A + "RiverSpan9m", 0, 0); i_ = L.join(A + "RiverPier", "start", s_, "end", "bridge"); q += [i_, L.join(A + "FloodArch_RoundDoor", "start", i_, "end", "bridge"), add(A + "ClampedPipe_LeftHand", *i_.pos, i_.yaw)]
    add("0439_SwallowNest_RowOfThree", .502, -1.55, -3.62, 90, "birds"); add("0439_SwallowNest_OnTheWall", .502, -.35, -3.66, 90, "birds"); add("0439_SwallowNest_RowOfThree", 8.498, -.90, -3.64, -90, "birds"); add("0424_Swallow_Gliding", 3.1, .9, -2.75, 38, "birds"); add("0424_Swallow_TightTurn", 5.75, -1.35, -2.55, 118, "birds")
    add("0907_CanopyPunt_CrateLoad", 5.2, 4.6, W_, 24, "boat")
    def g(x, y):
        c = 5.5 - 11 * sm(8, 60, y) + 4 * sm(60, 110, y); u = abs(x - c) - 5.9 - 2.2 * sm(4, 14, y) - 2.0 * sm(3.2, 9, -y) + 4.2 * sm(-2.5, -7, y) * sm(0, 3, x - c); n = .5 * math.sin(x * .33 + 1.1 * math.sin(y * .21)) + .3 * math.sin(y * .52 - x * .17); z = W_ - 1.1 + 1.55 * sm(-.4, 2.2, u + .4 * n) + 2.3 * sm(3.2, 14, u) + 4.0 * sm(12, 40, u) + 7 * sm(36, 90, u) + .22 * n
        if abs(y) < 9 and not -.6 < x < 17.6: z = max(z, -.05 - 5.2 * sm(2.8, 9, abs(y)))
        if -.6 < x < 11.6 and abs(y) < 3.6: z = min(z, W_ - .9)
        return round(z, 3)
    land = lambda x, y, z: z > W_ + .9 and not (abs(y) < 9); q += rocks(L, g, 54, 11, (-60, 9, 60, 105), land, ("0162_MatureBroadOak", "1162_HollowGiantOak", "2162_ButtressOak_FloodLine", "0170_LeaningWillow", "1170_SplitWillow_LeafRoom", "1662_HalfCrownOak_StubSide", "0662_SlimYoungOak"), (.8, 1.2), .3, "trees", 6.5)
    q += rocks(L, g, 26, 4, (-4, 6, 14, 24), lambda x, y, z: W_ - .75 < z < W_ + .25, ("0123_LimestoneBoulder", "0124_AngularRockCluster"), (.35, 1.0), .2, "stones", 1.2); q += rocks(L, g, 90, 9, (8.0, -10.2, 17, -3.9), lambda x, y, z: W_ - .5 < z < W_ + 1.4, ("0123_LimestoneBoulder", "0123_LimestoneBoulder", "0124_AngularRockCluster"), (.13, .55), .25, "stones", .42)
    for i, (x, y) in enumerate(((11.2, -6.4), (13.4, -6.9), (11.4, -9.0), (13.6, -9.3))): add("0156_StreamGravelBed", x, y, g(x, y) - .06, 90 * i, "stones")
    [add(k, x, y, W_ - .30, w, "plants", scale=c_) for k, x, y, w, c_ in (("0186_ReedCluster", 6.55, -8.1, 20, .95), ("0186_ReedCluster", 7.05, -8.5, 0, .80), ("0186_ReedCluster", 5.9, -7.5, 80, 1.0), ("0186_ReedCluster", 7.75, -8.75, 160, .62), ("0186_ReedCluster", 5.1, -6.7, 220, 1.0), ("0186_ReedCluster", 6.35, -8.9, 300, .85), ("1186_ReedWall_2m", 1.2, -5.6, 24, .8), ("0186_ReedCluster", 3.9, -6.0, 40, .9))]; add("2196_TreeIvy_WallTop", 16.4, -2.75, .75, 0, "plants"); [add("0696_ClimbingIvy_OneRunner", x, -2.98, z, 0, "plants") for x, z in ((16.9, -2.0), (16.1, -1.5))]
    for k, n, seed, box, ok, sc, d in (("0171_WetlandShrub", 34, 31, (-40, 9, 50, 60), lambda x, y, z: W_ + .5 < z < W_ + 4, (.9, 1.5), 1.7), ("1186_ReedWall_2m", 16, 32, (-20, 8, 30, 50), lambda x, y, z: W_ - .3 < z < W_ + .3, (.8, 1.1), 2.0), ("1200_GreenMeadow_WhiteUmbels", 40, 33, (-24, 8, 34, 40), lambda x, y, z: z > W_ + .8, (.9, 1.2), 2.6), ("1180_LaidFieldHedge_2m", 14, 34, (-40, 14, 50, 70), lambda x, y, z: z > W_ + 1.5, (.9, 1.3), 3.0), ("0193_CreamMeadowTuft", 20, 35, (11.5, -9.5, 17, -3.9), lambda x, y, z: z > W_ + .3, (.8, 1.2), .5), ("0185_WoodlandFern", 14, 36, (12, -9.5, 17.4, -3.9), lambda x, y, z: z > W_ + .6, (.8, 1.2), .6)): q += rocks(L, g, n, seed, box, ok, (k,), sc, .04, "plants", d)
    q += lawn(L, g, (-34, 9, 46, 46), lambda x, y: g(x, y) > W_ + .75, 37, 2.4, GREEN) + lawn(L, g, (10.5, -10, 18, -3.2), lambda x, y: g(x, y) > W_ + 1.0, 38, 1.7, GREEN[2:])
    add("1140_FarHill_Wooded300m", 60, 330, -14, 20, "far"); add("1140_FarHill_Wooded300m", -150, 380, -10, -30, "far"); add("1140_FarHill_Wooded300m", 230, 260, -14, 70, "far")
    L.allow(*q); return L, dict(sky=dict(SKY(204, 14, .55, 10.), fill=2.8), swell=.18, water_colour=[.016, .030, .026], haze=HAZE(5200, 60, (.30, .24, .26)), water=W_, bed=W_ - 2.2, ground=[], ground_data=grid(-70, -30, 1.0, 141, 151, g, lambda z: z > W_ + .5), cameras=[dict(name="under_the_arch", eye=[9.0, -11.0, -3.75], look=[8.7, 0, -2.95], lens=20, exposure=.9), dict(name="from_the_bank", eye=[-3.6, -12, -2.6], look=[6, 0, -2.6], lens=26, exposure=.6)])


def borrow(P, batch, name, new, sky, cameras, **o):
    """A layout of another batch as the start of a new one, with the sky of this batch."""
    L, view = getattr(mod(batch), name)(P); L.name = new; view.update(sky=sky, cameras=cameras, **o); g = view.get("ground_data")
    if g: g["kinds"] = ["meadow" if k == "grass" else k for k in g.get("kinds", ["earth", "grass"])]
    return L, view
def sampled(g):
    """Height function of a ground grid (bilinear)."""
    def f(x, y):
        u, v = min(max((x - g["x0"]) / g["step"], 0), g["nx"] - 1.001), min(max((y - g["y0"]) / g["step"], 0), g["ny"] - 1.001); i, j = int(u), int(v); u, v, z = u - i, v - j, g["z"]
        return (z[j][i] * (1 - u) + z[j][i + 1] * u) * (1 - v) + (z[j + 1][i] * (1 - u) + z[j + 1][i + 1] * u) * v
    return f
def turf(L, z, box, free, seed, n, apart=1.15, kinds=("1200_FullMeadow_3m", "0200_WetMeadowPatch", "0193_CreamMeadowTuft", "0194_PurpleHillFlowers", "0183_DryGrassTuft")):
    """Living ground cover on open land: grasses and flowers wherever free(x, y) allows it."""
    return rocks(L, z, n, seed, box, lambda x, y, h: free(x, y), kinds, (.8, 1.15), .03, "plants", apart)


GREEN = ("1200_GreenMeadow_WhiteUmbels", "1200_GreenMeadow_VioletSpikes", "1181_GreenTurf_Plain", "1181_GreenTurf_Daisies")
def lawn(L, z, box, free, seed, step=1.9, kinds=("1181_GreenTurf_Plain", "1181_GreenTurf_Plain", "1181_GreenTurf_Daisies"), scale=(.92, 1.12), group="plants", lift=-.012):
    """Closed ground cover: patches on a loose grid wherever free(x, y) allows it."""
    r = random.Random(seed); q = []; nx, ny = int((box[2] - box[0]) / step), int((box[3] - box[1]) / step)
    for i in range(nx):
        for j in range(ny):
            x, y = box[0] + step * (i + .5 + r.uniform(-.24, .24) + .5 * (j % 2)), box[1] + step * (j + .5 + r.uniform(-.24, .24))
            if free(x, y): q.append(L.put(r.choice(kinds), (round(x, 3), round(y, 3), round(z(x, y) + lift, 3)), r.randrange(0, 360, 15), group=group, scale=round(r.uniform(*scale), 2)))
    return q
def spring(P):
    """Picture 'spring under the rock': overhanging rock with moss curtains, white torrent out of the cave, clear pool with sunken boulders, three-arched front, platform with the main, trees above."""
    L = O.Layout(P, "spring"); A, G_ = "1153_SpringPlatform_", "SpringGrotto_"; q = []; add = lambda k, x, y, z=0., w=0., g="spring", **o: q.append(L.put(k, (x, y, z), w, group=g, **o)) or q[-1]
    o = add("1127_" + G_ + "Overhang", 0, 0)
    for n, k, w in ((1, "2m", -8), (2, "1m", 6), (5, "1m", 10), (8, "1m", -6), (10, "1m", 14)): add("1127_" + G_ + "MossCurtain_" + k, *o.link("moss_%d" % n)[0], w, "moss")          # a dense group at the left, single ones along the lip, bare rock between them
    h = add("1153_" + G_ + "ThreeArchFront", 1.9, 0); [add(k, 0, 0) for k in ("1158_" + G_ + "TorrentBed", "1158_" + G_ + "TorrentWater", "1145_" + G_ + "PoolBasin", "1145_" + G_ + "PoolWater")]
    a = L.join(A + "StartBay3m", "gallery", h, "gallery", "platform"); q.append(a)
    for k in ("Bay3m", "Bay3m"): a = L.join(A + k, "start", a, "end", "platform"); q.append(a)
    q.append(L.join(A + "Landing", "start", a, "end", "platform")); r = add("0156_StreamGravelBed", 0, -13.6, -.80)
    def g(x, y):
        inner = max(abs(x) - 8.8, -(y + 11.8), y - .4); n = .10 * math.sin(x * .7) * math.sin(y * .6 + 1); z = -.30 + .34 * sm(-9.5, -3, y) + .9 * sm(9.5, 17, abs(x)) + 4.6 * sm(-.5, 7.5, y) * sm(8.6, 12, abs(x)) + 5.2 * sm(4.6, 9.5, y) + 6 * sm(8, 30, y) + 1.0 * sm(12.5, 22, -y) + n
        if x > 7 and y < 1.2: z = min(z, -.12 + .10 * sm(12, 17, x)) if y > -3.4 else z
        if inner < -.05: z = -4.2
        elif inner < 1.2: z = min(z, -.34 + .34 * sm(-9.5, -3, y) + .30 * inner)
        if abs(x) < 9.2 and .3 < y < 5.4: z = -4.2
        if y < -11.8 and abs(x) < 2.4: z = min(z, -.95 + .5 * sm(.7, 2.4, abs(x)))
        return round(z, 3)
    q += [L.put(k, (x, y, z), w, group="trees", scale=c) for k, x, y, z, w, c in (("0162_MatureBroadOak", 6.5, 8.6, 5.0, 40, 1.05), ("1662_HalfCrownOak_StubSide", -3.0, 9.4, 5.6, 170, 1.), ("0170_LeaningWillow", -11.5, 3.6, 2.0, -40, 1.), ("0662_SlimYoungOak", 11.8, 4.2, 2.6, 0, 1.15), ("2162_ButtressOak_FloodLine", 17.5, 8.0, 5.6, 90, 1.), ("0162_MatureBroadOak", -15, 9.5, 6.0, 100, 1.1), ("0171_WetlandShrub", 10.8, 1.9, .9, 0, 1.2), ("0171_WetlandShrub", -10.4, .6, .5, 120, 1.3), ("0171_WetlandShrub", 13.8, 2.6, 1.4, 200, 1.4), ("0175_PlaneBough_TopEdge", 6.4, -5.6, 4.7, 172, 1.))]
    q += [L.put(k, (x, y, g(x, y) - .02 if abs(x) > 8.9 else z), w, group="plants", scale=c) for k, x, y, z, w, c in (("1194_FlowerVerge_2m", -7.7, -3.3, -.16, 62, 1.), ("1194_FlowerVerge_2m", -7.95, -5.4, -.22, 84, 1.), ("1194_FlowerVerge_2m", -7.6, -7.2, -.30, 110, 1.), ("0194_PurpleHillFlowers", -8.4, -4.3, -.12, 0, 1.2), ("1200_GreenMeadow_VioletSpikes", -9.6, -4.4, 0, 30, 1.), ("1200_GreenMeadow_WhiteUmbels", -9.9, -7.0, 0, 90, 1.), ("1185_TrunkFern_17Fronds", -8.3, -1.2, .0, 50, 1.), ("0185_WoodlandFern", 7.9, -2.1, -.1, 0, 1.2), ("1185_TrunkFern_17Fronds", 9.6, .9, .3, 80, .9))]
    q += lawn(L, g, (-20, -13, -8.9, 2.), lambda x, y: True, 71, 2.1, GREEN[:3]) + lawn(L, g, (8.9, -13, 24, 0.6), lambda x, y: not (y > -2.6 and x < 15.5), 72, 2.1, GREEN[:3]) + rocks(L, g, 16, 73, (9.4, -12, 20, -3.4), lambda x, y, z: True, ("0123_LimestoneBoulder", "0124_AngularRockCluster"), (.5, 1.2), .3, "rocks", 2.2); q += lawn(L, g, (2.2, 5.6, 26, 26), lambda x, y: g(x, y) > 2., 74, 2.3, GREEN) + rocks(L, g, 64, 75, (2.5, 6.0, 26, 34), lambda x, y, z: z > 2., ("0171_WetlandShrub", "0662_SlimYoungOak", "1185_TrunkFern_17Fronds", "0171_WetlandShrub"), (.9, 1.3), .1, "trees", 1.9); L.allow(*q)
    return L, dict(sky=dict(SKY(-52, 27, .7, 9.), fill=2.0, colour=(1., .70, .40)), land=False, haze=HAZE(420, 14, (.52, .46, .30)), ground=[], ground_data=grid(-32, -30, .5, 129, 121, g, lambda z: z > -4), tint=[dict(asset="PoolWater", material="M_BM_WaterSurface", rgb=[.24, .96, .86], scatter=[.02, .26, .22], amount=.16), dict(asset="ThreeArchFront", material="M_BM_LimestoneWeathered", rgb=[.82, .66, .45])] + [dict(asset="SpringGrotto_" + p, material=m, rgb=c) for p in ("TorrentBed", "PoolBasin") for m, c in (("M_BM_LimestoneWeathered", [.64, .52, .37]), ("M_BM_RiverStone", [.70, .60, .48]), ("M_BM_Moss", [.62, .72, .50]))], cameras=[dict(name="pool", eye=[-5.4, -9.3, .55], look=[-.55, -.55, .80], lens=23, figure=[10.6, -.75, 0], exposure=.6), dict(name="platform", eye=[14.4, -1.4, 1.7], look=[2, -1.1, 1.2], lens=24, exposure=.6)])


def pumphall(P):
    """Picture 'inside the pump hall': six bays, grating walk, basins with weirs, pumps and inlets on both sides, lamps; harbour hills outside the end wall."""
    L = O.Layout(P, "pumphall"); H = "1260_PumpHall_"; q = []; add = lambda k, x, y=0., z=0., w=0., g="hall": q.append(L.put(H + k, (x, y, z), w, group=g)) or q[-1]; N = 5; X = 4 * (N + 2)
    [add("ArchedBay", 4 * k) for k in range(N + 2)]; add("EntranceGable", 0); add("EndWall", X); add("FloorBay", 0, g="floor"); add("FloorBay", X, w=180, g="floor"); [add("PendantLamp", 4 * k + 2, 0, 8.40, g="lamps") for k in range(N + 2)]
    for k in range(1, N + 1):
        add("WalkBay", 4 * k, g="floor"); add("WeirBay", 4 * k, 3.35, g="floor"); add("WeirBay", 4 * k + 4, -3.35, 0, 180, "floor")
        for e in (-1, 1): add("PumpSet" if k % 2 else "MainInlet", 4 * k + 2, e * (5.55 if k % 2 else 5.10), .35, 0 if e > 0 else 180, "machines")
    q += [L.put(k, (x, y, z), w, group="far") for k, x, y, z, w in (("1140_FarHill_Wooded300m", 130, 300, -4, 70), ("1140_FarHill_Wooded300m", 420, 210, -4, 20), ("1093_FarHarbour_Crane_JibOut", 92, 21, -.8, 40), ("1406_FarHarbour_FishingFleet", 74, 6, -.45, 20), ("1098_FarHarbour_Mole72m", 70, -44, -.45, 10))]
    L.allow(*q); return L, dict(sky=dict(SKY(38, 11, .42, 9.), fill=1.5), haze=HAZE(5000, 40, (.27, .21, .20)), water=-.45, bed=-1.37, ground=[], water_colour=[.02, .19, .17], lamps=[dict(at=[4 * k + 2, 0, 6.5], watt=90) for k in range(N + 2)] + [dict(at=[4 * k + 2, e * 2.6, 1.1], watt=26) for k in range(1, N + 1) for e in (-1, 1)], cameras=[dict(name="along_the_walk", eye=[3.1, .28, 1.92], look=[20, -.12, 2.45], lens=21, exposure=.7), dict(name="weirs", eye=[7.2, -.8, 1.7], look=[14, 4.6, .8], lens=25, exposure=.9)])


def market(P):
    """Picture 'fish market at the timber pier': the stall of Batch_074 at the water, trestle pier with bicycles, more awnings, glasshouses on the hill across the water."""
    L, view = borrow(P, "074", "market", "market", dict(SKY(150, 12, .55, 9.), fill=2.8), [dict(name="stall_and_pier", eye=[-.75, -3.15, 1.70], look=[2.35, 4.4, 1.42], lens=21, exposure=.75), dict(name="along_the_pier", eye=[-4.5, 7.2, 2.6], look=[14, 14.5, 1.1], lens=28, exposure=.8)], swell=.3, water_colour=[.010, .028, .040], haze=HAZE(6500, 60, (.28, .23, .29)))
    for u in L.items:                                                                         # pears on the left, fish in the middle, as in the picture
        n = u.piece.name; d = (-1.72, -.10) if "GardenTable" in n or ("PearCrate" in n and u.pos[2] > .5) else (-2.55, -.35) if "PearCrate" in n else (-1.72, -.10) if "CounterSet" in n else (1.02, .05) if "FishCounter" in n else (2.56, -.5) if "IceTub" in n else (.6, .9) if "FishBaskets" in n else None
        if d: u.pos = (u.pos[0] + d[0], u.pos[1] + d[1], u.pos[2])
    A = "1115_TrestleWalk_"; Y = -72.; a = L.put(A + "Landing", (-2.0, 52.0, .02), Y, group="pier"); q = [a]; link = "first span"; n = 10
    for i in range(n): a = L.join(A + "Span5m", "start" if i % 2 == 0 else "end", a, link, "pier"); link = "end" if i % 2 == 0 else "start"; q.append(a)
    q.append(L.join(A + "Landing", "first span", a, link, "pier")); p = Place(L, (-2.0, 52.0, .02), Y); [p.put(A + ("BentBraced" if i in (3, 5, 7) else "Bent"), 5 * i, 0, 0, 0, "pier") for i in range(1, n)]; p.put("1401_Bicycle_TwoCrates", 33.0, -.55, 0, 4, "pier"); p.put("1401_Bicycle_TwoCrates", 40.4, .35, 0, -5, "pier"); q += p.q
    for k, x, y, w in (("1778_WaveCanopy_SlidingCloth", -6.4, 4.2, 12), ("0278_CourtyardShadeCanopy", -11.6, 5.2, -8)):
        q.append(L.put(k, (x, y, 0), w, group="stalls"))
    q += [L.put(k, (x, y, z), w, group="stalls") for k, x, y, z, w in (("0361_ProduceCrate", -5.3, 3.2, 0, 10), ("0361_ProduceCrate", -6.6, 3.0, 0, -8), ("0386_BandedBarrel", -4.6, 5.0, 0, 0), ("0320_WashBasket_FoldedLinen", -7.6, 3.6, 0, 30))]
    def g(x, y): d = y - 3.4 - 3.2 * sm(9, 24, x) + .8 * math.sin(x * .3); z = -.02 - 1.0 * sm(.1, 3.2, d) - 2.2 * sm(3, 14, d); far = math.hypot((x - 40) / 1.6, y - 118) + 5 * math.sin(x * .05); h = -4 + 13 * (1 - sm(10, 62, far)); return round(max(z if y < 60 else -9, h if y > 40 else -9), 3)
    q += rocks(L, g, 34, 8, (3.0, 2, 26, 13), lambda x, y, z: -1.35 < z < -.30, ("0123_LimestoneBoulder", "0124_AngularRockCluster"), (.35, 1.1), .22, "rocks", 1.5); p = Place(L, (27, 104, 0), 0); p.put("1216_FarFields_Glasshouses", 0, 0, g(30, 112) + .2, 5, "far"); q += [L.put("0421_Shorebird", (x, y, round(g(x, y), 3)), w, group="birds") for x, y, w in ((5.6, 4.7, 20), (6.3, 4.4, 200), (7.4, 4.9, 110), (8.6, 4.2, 60))]; q += p.q
    q += rocks(L, g, 34, 12, (-60, 78, 140, 165), lambda x, y, z: z > 1.0 and not (8 < x < 52 and 80 < y < 118), ("1162_FarTrees_BroadGroup", "0162_MatureBroadOak", "1161_LyingCoastOak"), (.7, 1.), .2, "far", 9); q += [L.put(k, (x, y, -3), w, group="far") for k, x, y, w in (("1140_FarHill_Wooded300m", -190, 330, 30), ("1140_FarHill_Wooded300m", 330, 460, 0))]
    view.update(water=-.95, bed=-4.2, ground=[dict(points=rect(-20, -20, 4.2, 3.4), z=-.004, kind="paving")], ground_data=dict(grid(-70, -20, 1.0, 215, 195, g, lambda z: z > 1.0), kinds=["M_BM_SandDry", "meadow"])); L.allow(*L.items); return L, view


def engine(P):
    """Picture 'harbour with the glass engine hall': seen from the corner of a near quay with fish crates, launch in front, hall with its gable and outfall pipes, stack, town hill behind it, cranes and tram on the right."""
    E, A = (-36., -38.6, 1.85), 46.; c, s_ = math.cos(math.radians(A)), math.sin(math.radians(A)); at = lambda d, r: (E[0] + d * c + r * s_, E[1] + d * s_ - r * c)                         # d metres into the picture, r metres to the right
    L, view = borrow(P, "073", "hall", "engine", dict(SKY(57, 8, .42, 8.), fill=3.2), [dict(name="across_the_harbour", eye=list(E), look=[*at(20, 0), 3.0], lens=24, exposure=1.0), dict(name="hall", eye=[-9, -24, 1.4], look=[11, -4, 3.4], lens=30, exposure=1.0)], swell=.22, water_colour=[.008, .018, .026], haze=HAZE(6500, 80, (.27, .21, .24)))
    view["lamps"] = view.get("lamps", []) + [dict(at=[3. + 4.4 * i, 0, 5.2], watt=1100) for i in range(4)]; q = []; add = lambda k, x, y, z=0., w=0., g="near", **o: q.append(L.put(k, (x, y, z), w, group=g, **o)) or q[-1]; W = "0082_QuayWall"
    n = Place(L, (-28.5, -36.2, 0), 110); w = n.put(W, -8, 0); w = n.join(W, "start", w, "end"); a, l = n.join(W + "_OuterCornerRound", "start", w, "end"), "end"                        # near quay: x along its edge towards the corner, y inland
    for _ in range(4): a = n.join(W, "start", a, l)
    for k, x, y, z, r in (("0085_TimberBollard_IronMushroom", 1.50, 2.6, 0, 10), ("0362_FishBoxes_StackOfTwo", .30, 1.45, 0, 62), ("0362_FishBox_Mackerel", .62, 2.35, 0, 12), ("0362_FishBox_Mackerel", -.25, 2.15, 0, -20), ("0362_IceTub_Zinc", 1.25, .95, 0, 0), ("0091_TrawlNet_HeapWithFloats", -1.2, 3.2, 0, 60), ("0386_BandedBarrel", -1.7, 1.0, 0, 0), ("0862_FishCreel_LiddedHip", -.9, 1.3, 0, 100)): n.put(k, x, y, z, r)
    b = add("0905_FerryLaunch_GreenHull", *at(10.6, -3.4), -1.0, -22, "boats"); add("0085_MooringLine_Taut", *n.at(1.5, 2.6), 0, 118)
    for k, d, r, z, w in (("1406_Workboat_LoadingBoom", 35.5, -4.2, -1.45, 6), ("1407_CargoBarge_HoopedCover", 30, 14.0, -1.45, 196), ("0406_FishingSkiff", 19, 2.6, -1.55, 200)): add(k, *at(d, r), z, w, "boats")
    f = Place(L, (-45.4, -45.0, -.012), 64.2); [f.put(W, 4 * i, 0) for i in range(11)]                                                                                                  # quay on the left with its houses
    for k, x in (("1508_FishermansHouseQuay", 9.5), ("2508_FishermansHouseRepaired", 22.6), ("0509_MerchantHouseNarrow", 32.5)): f.put(k, x, 3.4, 0, 0, "houses")
    [f.put("0197_Wisteria_Run2m", 9.5 + 2 * i, 3.34, 3.1, 0, "houses") for i in range(3)]; f.put("0091_NetDryingRack", 19.15, 1.75, 0, 6); f.put("0091_NetDryingRack", 24.4, 1.55, 0, -4); f.put("0386_BandedBarrel", 10.3, 1.25); f.put("0386_BandedBarrel", 11.05, 1.15); f.put("0082_QuayWall", 44, 0)
    [add(W, -20 - 4 * i, -6.85) for i in range(3)]; r = Place(L, (22.6, -7.0, 0), -90); [r.put(W, 4 * i, 0) for i in range(15)]                                                                                                # quay on the right, front to the west
    for x, w in ((11.5, -12), (21.5, 14)): r.put("1093_CraneLatticeFrame_Pedestal", x, 3.4, 0, 0, "cranes"); r.put("1093_CraneLatticeFrame_QuayJib", x, 3.4, 0, w, "cranes")
    r.put("1418_StreetTram_GreenCream", 1.5, 9.5, 0, 184, "near"); r.put("1009_FarTown_QuayRow72m", -24, 40, 0, 0, "town"); add("1009_FarTown_QuayRow72m", -78, 5, 0, 0, "town"); T_ = "1010_FarTown_"; o = at(90, 0); t = Place(L, (o[0], o[1], 0), A - 90)
    a = t.put(T_ + "HillBlock_Dense", -72, 0, 2.2); b = t.join(T_ + "HillBlock_Square", "block start", a, "block end"); t.join(T_ + "HillEdge_Left", "block", a, "block start"); t.join(T_ + "HillEdge_Right", "block", b, "block end"); g = t.put(T_ + "HillBlock_Gardens", -34, 48, 22.2); t.join(T_ + "HillEdge_Left", "block", g, "block start"); t.join(T_ + "HillEdge_Right", "block", g, "block end")
    [t.put(k, x, y, z, w, "hills") for k, x, y, z, w in (("1140_FarHill_Wooded300m", -20, 88, -3, 0), ("1140_FarHill_Wooded300m", 215, 40, -3, -24), ("1140_FarHill_Wooded300m", -270, 60, -3, 22))]; h = L.put("1260_FarSmoke_Stack30m", (9.0, 11.2, 17.4), 10, group="smoke", scale=.55); [t.smoke(x, y, z, w, .3) for x, y, z, w in ((-50, 8, 22, 5), (-14, 14, 24, -4), (14, 54, 44, 3))]; q += n.q + f.q + r.q + t.q + [h]
    c2, s2 = math.cos(math.radians(64.2)), math.sin(math.radians(64.2)); left = [[-45.4 + u * c2 - v * s2, -45. + u * s2 + v * c2] for u, v in ((0, .9), (48, .9), (48, 60), (0, 60))]; back = [[n.o[0] + n.c * x - n.s * y, n.o[1] + n.s * x + n.c * y] for x, y in ((-60, .9), (1.05, .9), (1.05, 40), (-60, 40))]
    view["ground"] += [dict(points=left, z=-.016, kind="paving"), dict(points=rect(23.5, -80, 160, 6.4), z=-.015, kind="paving"), dict(points=rect(-160, -5.9, 160, 260), z=-.018, kind="paving")] + [dict(points=back, z=-.014, kind="paving")]; L.allow(*L.items); return L, view


def farm(P):
    """Picture 'farm above the river': sluice channel and pear tree in front, chard rows running past the glasshouse on the right, river with two bridges, town below the hills. The camera stands at the origin and looks along +Y."""
    L = O.Layout(P, "farm"); q = []; add = lambda k, x, y, z=0., w=0., g="farm", **o: q.append(L.put(k, (round(x, 3), round(y, 3), round(z, 3)), w, group=g, **o)) or q[-1]; W, EY = -2.2, 2.75
    A = -35.; cu, su = math.cos(math.radians(A)), math.sin(math.radians(A)); uv = lambda x, y: (cu * x + su * y, -su * x + cu * y); at = lambda u, v: (cu * u - su * v, su * u + cu * v); VC, LOW = 2.57, 0.; AC = -44.; cc, sc_ = math.cos(math.radians(AC)), math.sin(math.radians(AC)); vc = lambda x, y: -sc_ * x + cc * y; uc = lambda x, y: cc * x + sc_ * y; ch = lambda u, v: (cc * u - sc_ * v, sc_ * u + cc * v)          # u along the rows, v away from the camera; uc, vc the same for the channel
    wall = lambda y: 5.6 - (y - 6.5) * .364                                                       # foot of the glasshouse wall
    def g(x, y):
        u, v = uv(x, y); w_, k_ = vc(x, y), uc(x, y); n = .10 * math.sin(x * .31 + 1) * math.sin(y * .23) + .05 * math.sin(x * .9) * math.sin(y * .7 + 2); k = 2.6 * math.sin(x * .07 + 1) + 1.1 * math.sin(x * .19); near = .30 * sm(VC - 1.2, VC - 5, w_) + n * sm(1.6, 5, abs(w_ - VC)) * (0 if w_ > VC and u > -10.5 and y < 21 else 1)
        near -= 4.8 * sm(20, 31, y + k - 8 * sm(-3, -13, x) - 34 * sm(15, 24, x)); far = -4.6 + 3.6 * sm(66, 73, y + k + 10 * sm(-15, -9, x) * sm(3, -2, x)) * sm(-50, -36, x + .1 * (y - 60)) + 2.4 * sm(92, 132, y) * sm(-50, -30, x) + 4.0 * math.exp(-((x + 7.5) / 5.5) ** 4 - ((y - 43) / 4.5) ** 4)
        if abs(w_ - VC) < .85 and -19.6 < k_ < 9.4: near = min(near, -1.75)
        return round(max(near, far), 3)
    C = "1211_FieldChannel_"; k = None
    for i, t in enumerate(("DryStone4m",) * 3 + ("SluiceDrop",) + ("DryStone4m",) * 3): k = L.join(C + t, "upstream", k, "downstream", "channel") if k else add(C + t, *ch(-18.7, VC), LOW, AC, "channel"); q += [k, L.put(C + t + "Water", k.pos, k.yaw, group="channel")]
    for i in range(8):                                                                           # chard rows from the channel to the path along the glasshouse
        v = 4.7 + 1.10 * i; u = -9.6 + .22 * (i % 3); j = 0
        while vc(*at(u, v)) < VC + 1.75: u += .25
        while True:
            x, y = at(u + 2.0, v)
            if x > wall(y) - 1.0 or y < 1.: break
            P0 = at(u, v) if (i + j) % 2 else (x, y); add("1207_ChardRow_FullGrown2m", *P0, -.005, A if (i + j) % 2 else A + 180, "crops"); j += 1; u += 2.0
    for u, v, k_ in [(-31 + 2.1 * i, 8.0 + 1.15 * j, ("1707_KaleRow_TallStems", "2707_CabbageRow_CutHeads", "1207_ChardRow_FullGrown2m")[j % 3]) for i in range(8) for j in range(8)]:
        x, y = at(u, v)
        if y < 27.5 and vc(x, y) > VC + 1.8 and vc(*at(u + 2, v)) > VC + 1.8: add(k_, x, y, g(x, y) - .01, A, "crops")
    [add("0208_BeanTrellis", *at(-24 + 2.05 * i, 17.4 + 1.5 * j), g(*at(-24 + 2.05 * i, 17.4 + 1.5 * j)), A, "crops") for i in range(6) for j in range(2) if at(-24 + 2.05 * i, 17.4 + 1.5 * j)[1] < 28]
    G = "1216_GlassHall_"; h = add(G + "Bay", .58 + 4.2, 17 + 1.09, 0, -70, "glass"); q.append(L.join(G + "Gable", "house", h, "start", "glass", yaw=-70))
    for t in ("Bay", "Bay", "DoorBay", "Bay"):
        h = L.join(G + t, "start", h, "end", "glass"); q.append(h)
        if t == "DoorBay": D_ = h
    e = h.link("end")[0]; add(G + "Gable", *e, 110, "glass"); hc, hs = math.cos(math.radians(-70)), math.sin(math.radians(-70)); on = lambda p, x, y: (p.pos[0] + hc * x - hs * y, p.pos[1] + hs * x + hc * y)
    add(G + "DoorLeaf", *on(D_, .588, -3.0), 0, -70 - 82, "glass"); [add(G + "VineRow", *on(D_, x, y), 0, -70, "glass") for x in (-8.6, -5.6, -2.6, .4, 3.0) for y in (-1.1, 1.5)]; add(G + "Staging", *on(D_, 1.9, -1.9), 0, 110, "glass"); add("0774_ClayPot_DoorShrub", *on(D_, -.35, -3.7), 0, 0)
    [add("0247_WallPipe_Straight1m", *on(D_, 3.05, -3.23), .25 + i, -70, "glass", pitch=-90) for i in range(2)]; [add("0361_ProduceCrate", *on(D_, x, y), z, w) for x, y, z, w in ((-1.0, -4.2, 0, -64), (-2.55, -4.15, 0, -80), (2.2, -3.95, 0, -75))]
    hx, hy = at(-11.2, 8.4); add("0401_Handcart", hx, hy, g(hx, hy), 28); add("0361_ProduceCrate", hx - .2, hy - .1, g(hx, hy) + .62, 30); add("0166_OrchardTree", -4.45, 3.7, g(-4.45, 3.7), 40, "trees"); add("0175_PearBough_FromTheStem", -3.30, 2.75, 3.52, 8, "trees")
    for x, y, w in ((-2.9, 4.0, 136), (-4.2, 5.3, 136), (-5.6, 6.6, 136), (-7.0, 8.0, 136), (-8.4, 9.4, 136), (-1.6, 2.7, 136), (.8, 4.9, -44), (-.7, 6.35, 136), (-3.7, 9.2, 136), (-5.2, 10.7, -44)): add("1194_FlowerVerge_2m", x, y, g(x, y) - .03, w, "plants")
    for k_, x, y, w in (("0194_LavenderClump_InFlower", -3.6, 4.0, 0), ("1200_GreenMeadow_WhiteUmbels", -3.3, 3.7, 20), ("1200_GreenMeadow_VioletSpikes", -4.7, 5.0, 80), ("1200_GreenMeadow_WhiteUmbels", -5.4, 5.6, 140), ("1200_GreenMeadow_VioletSpikes", -3.9, 4.5, 210), ("0194_LavenderClump_InFlower", -5.2, 6.0, 90), ("1200_GreenMeadow_VioletSpikes", -6.8, 7.0, 10), ("0188_RosemaryShrub_Upright", -8.0, 8.3, 0)): add(k_, x, y, g(x, y) - .02, w, "plants")
    B = "1116_StoneBridge_"; b = add(B + "RiverSpan9m", -18.5, 60.5, .35, -4, "bridge"); i_ = L.join(B + "RiverPier", "start", b, "end", "bridge"); q.append(i_); q.append(L.join(B + "RiverSpan9m", "start", i_, "end", "bridge")); T_ = "1115_TrestleWalk_"
    for i in range(6): add(T_ + "Span5m", -40 + 5 * i * .99, 46.2 - 5 * i * .10, -.5, -6, "bridge"); add(T_ + ("BentBraced" if i % 2 else "Bent"), -40 + 5 * i * .99, 46.2 - 5 * i * .10, -.5, -6, "bridge")
    F = "1010_FarTown_"; o = Place(L, (0, 0, 0), 0); a = o.put(F + "HillBlock_Dense", -46, 150, -1.0, 0); b = o.join(F + "HillBlock_Square", "block start", a, "block end"); o.join(F + "HillEdge_Left", "block", a, "block start"); o.join(F + "HillEdge_Right", "block", b, "block end"); o.put("1014_FarTown_Farm", 70, 118, .2, 0, "fields"); o.put("1162_FarTrees_BroadGroup", 6, 126, .6, 0, "fields"); o.put("1162_FarTrees_BroadGroup", 44, 98, -.8, 90, "fields")
    [o.put(k_, x, y, z, w, "hills") for k_, x, y, z, w in (("1140_FarHill_Wooded300m", 175, 235, -4, -14), ("1140_FarHill_Fields280m", 30, 380, -18, 0), ("1140_FarHill_Wooded300m", 330, 180, -4, -40))]; [o.smoke(x, y, z, r, .35) for x, y, z, r in ((-10, 158, 15, 5), (18, 164, 18, -8), (44, 150, 12, 3))]; q += o.q
    path = lambda x, y: -12.9 < uv(x, y)[0] < -9.6 and vc(x, y) > VC + 1.4; beds = lambda x, y, m=.7: uv(x, y)[0] > -9.6 - m and 4.2 - m < uv(x, y)[1] < 13.2 + m and vc(x, y) > VC + 1.7 - m and x < wall(y) - 1. + m
    def free(x, y): u, v = uv(x, y); return abs(vc(x, y) - VC) > 1.75 and not (-32.5 < u < -13.0 and 7.0 < v < 20.4 and vc(x, y) > VC) and not beds(x, y) and not (y < 21 and wall(y) - .3 < x < wall(y) + 8) and not path(x, y) and g(x, y) > W + .5
    q += lawn(L, g, (-30, 1.0, 6, 34), free, 41, 1.95, GREEN[1:]) + lawn(L, g, (6, 20, 30, 34), free, 43, 2.6, GREEN); q += rocks(L, g, 20, 42, (-48, 27, 40, 52), lambda x, y, h: h > W - .3, ("0171_WetlandShrub", "0123_LimestoneBoulder", "0171_WetlandShrub", "1200_GreenMeadow_WhiteUmbels"), (.8, 1.2), .12, "trees", 3.) + rocks(L, g, 46, 44, (-44, 62, 70, 112), lambda x, y, h: h > W + .4, ("0662_SlimYoungOak", "0171_WetlandShrub", "0162_MatureBroadOak", "1195_ThornThicket_2m6", "1161_LyingCoastOak"), (.8, 1.1), .1, "trees", 6.5); L.allow(*q)
    return L, dict(sky=dict(SKY(196, 15, .62, 10.), fill=2.0), haze=HAZE(6000, 90, (.27, .23, .30)), swell=.22, water=W, water_colour=[.030, .085, .125], bed=-7, ground=[dict(points=[at(u, v) for u, v in ((-9.75, 9.1), (-2.2, 4.2), (4.6, 4.2), (1.3, 13.2), (-9.75, 13.2))], z=.004, kind="earth"), dict(points=[at(u, v) for u, v in ((-12.6, 6.0), (-9.8, 9.2), (-9.8, 19), (-12.6, 19))], z=.012, kind="earth")], ground_data=grid(-66, -12, .75, 212, 216, g, lambda z: z > W - .7), cameras=[dict(name="fields_and_glasshouse", eye=[0, 0, EY], look=[0, 10, EY - 1.65], lens=24, exposure=.6), dict(name="glasshouse", eye=[*at(-9.6, 9.0), 1.7], look=[wall(8), 8, 1.5], lens=26, exposure=.6)])


def airfield(P):
    """Picture 'landing over the runway': cowl and instruments, runway, windsock, hangar with the aeroplane (Batch_071), fields and river on the left, town and sea at the far end."""
    X, Y, Z = -52, 0, 21.; L, view = borrow(P, "071", "cockpit", "airfield", dict(SKY(36, 10, .62, 9.), fill=2.6), [dict(name="from_the_seat", eye=[X, Y, Z], look=[X + 10, Y, Z - 3.1], lens=17, exposure=.52), dict(name="over_the_field", eye=[-30, 26, 14], look=[70, -6, 2], lens=26, exposure=.35)], haze=HAZE(9000, 100, (.27, .22, .29)))
    def g(x, y):
        n = math.sin(x * .021 + 1.3 * math.sin(y * .017)); z = -.05 + .5 * n * sm(16, 60, abs(y)); z -= 15 * sm(230, 330, x + 14 * n); c = 78 + 26 * math.sin(x * .014) + .10 * x; z -= 6.0 * (1 - sm(5, 15, abs(y - c))) * sm(-140, -100, x); z += 60 * sm(120, 330, y - .15 * x) * (1 - .6 * sm(260, 420, x)); return round(z + 30 * sm(170, 420, -y) * (1 - sm(200, 330, x)), 2)
    
    for u in L.items:
        if math.dist(u.pos, (-36, 0, 9.5)) < 3.: u.pos = (u.pos[0] + X + 36, u.pos[1], u.pos[2] + Z - 9.5)
    c = next(q for q in L.items if "CockpitFront" in q.piece.name); c.pitch = -15.5; c.R = O.matrix(c.yaw, c.pitch, c.roll)
    q = []; p = Place(L, (0, 0, 0), 0); T_ = "1010_FarTown_"; r = Place(L, (252, 34, -2.4), -90)
    for k, x, y, z in ((T_ + "HillBlock_Dense", -46, -8, -1.0), (T_ + "HillBlock_Square", 14, -8, -1.0), (T_ + "HillBlock_Gardens", 74, -4, -1.0)): r.put(k, x, y, z, 0)
    p.put("1009_FarTown_QuayRow72m", 300, 60, -7, 100); p.put("1094_FarHarbour_ShipHall", 345, 30, -13.2, -90, "harbour"); p.put("1093_FarHarbour_Crane_JibOut", 335, 70, -13.2, 60, "harbour"); p.put("1093_FarHarbour_Crane_JibUp", 340, -30, -13.2, 110, "harbour"); [p.smoke(x, y, z, w, .4) for x, y, z, w in ((262, 40, 12, 20), (268, -40, 14, 10))]; p.put("1116_FarBridge_StoneFiveArches", 40, 74, .6, 82, "far")
    [p.put(k, x, y, z, w, "hills") for k, x, y, z, w in (("1140_FarHill_Wooded300m", 170, 330, 4, 0), ("1140_FarHill_Wooded300m", 420, 300, -14, 30), ("1140_FarHill_Fields280m", -60, 300, 2, 20), ("1140_FarHill_Wooded300m", 180, -380, 0, 180))]; q += p.q + r.q
    for i in range(6):
        for j in range(3): q.append(L.put("1207_VegetableField_ChardRows" if j else "0208_BeanTrellis", (-8 + 4.1 * i, 25 + 3.4 * j, -.03), 0, group="fields"))
    q += [L.put("1213_FieldWall_DryStoneRail", (-10 + 4 * i, 22.3, 0), 0, group="fields") for i in range(8)]; river_ = lambda x: 78 + 26 * math.sin(x * .014) + .10 * x
    q += rocks(L, g, 60, 21, (-10, 30, 235, 190), lambda x, y, z: z > -1.0 and abs(y - river_(x)) > 13 and (y > river_(x) or x > 70) and not (-14 < x < 24 and y < 42) and (abs(y - river_(x)) < 34 or y > 110) and not (20 < x < 60 and 40 < y < 110), ("0162_MatureBroadOak", "1162_FarTrees_BroadGroup", "0662_SlimYoungOak", "1162_FarTrees_BroadGroup"), (.8, 1.1), .3, "trees", 9.); q += rocks(L, g, 40, 22, (-10, -190, 235, -62), lambda x, y, z: True, ("1162_FarTrees_BroadGroup", "0162_MatureBroadOak"), (.8, 1.1), .3, "trees", 12.)
    q += [L.put("0165_Cypress_SlimColumn", (x, y, 0), w, group="trees") for x, y, w in ((66, -23, 0), (68.4, -21.6, 90), (70.6, -24, 200))]; q += [L.put("0123_LimestoneBoulder", (x, y, -.15), w, group="field") for x, y, w in ((-13, 13, 0), (-10.8, 14.5, 80), (-12, 16.4, 190))]; q += rocks(L, g, 110, 61, (-34, -34, 92, 21.5), lambda x, y, z: (abs(y) > 8.8 or x < -1.8) and not (y < -10 and x < 62 and x > 20), ("0193_CreamMeadowTuft", "0194_PurpleHillFlowers", "0183_DryGrassTuft"), (.8, 1.6), .02, "plants", .9)
    view.update(ground_data=dict(grid(-140, -260, 5., 112, 130, g, lambda z: z > -4)), water=-5.2, bed=-16, ground=[]); L.allow(*L.items); return L, view


def gorge(P):
    """Picture 'long pipe bridge': the stretch of the gorge of Batch_078 with the sky of this batch, wooded slopes behind it and the view down to the river."""
    L, view = borrow(P, "078", "gorge", "gorge", dict(SKY(150, 22, .6, 10.), fill=3.2), [
        dict(name="over_the_bridge", eye=[-2.7, -14.2, 19.95], look=[9.6, 6.4, 13.2], lens=19, exposure=.85),
        dict(name="down_the_gorge", eye=[-2.2, -4.5, 20.4], look=[26, 1.5, 8.5], lens=21, exposure=.85)], haze=HAZE(5000, 60, (.27, .23, .28)))
    G_ = view["ground_data"]; G_["kinds"] = ["forest", "forest"]; g = sampled(G_); centre = mod("078").centre; r = random.Random(7912); at = [q.pos[:2] for q in L.items if q.group in ("plants", "backdrop") and "FarHill" not in q.piece.name]; F = []
    kinds = ("0162_MatureBroadOak", "0662_SlimYoungOak", "1662_HalfCrownOak_StubSide", "0662_SlimYoungOak", "1195_ThornThicket_2m6", "1195_ThornThicket_2m6")
    for _ in range(16000):                                                          # woods on the slopes behind the pieces
        x, y = r.uniform(-60, 128), r.uniform(-90, 96); a, u = centre(x, y); past = max(u - (57 if a < 0 else 41), -14 - u); k = r.choice(kinds)
        if len(F) >= 620 or (abs(x + 2.9) < 9 and abs(y) < 52) or abs(a) < (13 if past > 3 else 43) or any(math.hypot(x - q[0], y - q[1]) < (2.8 if "Thicket" in k else 4.9) for q in at): continue
        at.append((x, y)); F.append(L.put(k, (round(x, 2), round(y, 2), round(g(x, y) - .15, 3)), round(r.uniform(0, 360)), group="backdrop", scale=round(r.uniform(.85, 1.15), 2)))
    spots = json.load(open(os.path.join(HERE, "gorge_ground.json"))); r.shuffle(spots)     # woods down to the edge of the gorge, on the heights measured by make_ground.py
    for x, y, z in spots:
        low = y < 2 and -3 < x < 30; k = r.choice(kinds[4:] if low else ("0662_SlimYoungOak", "1662_HalfCrownOak_StubSide", "0662_SlimYoungOak", "1195_ThornThicket_2m6", "1195_ThornThicket_2m6"))
        if abs(x + 2.9) < (6 if "Thicket" in k else 10.5) or any(math.hypot(x - q[0], y - q[1]) < (2.3 if "Thicket" in k else 3.8) for q in at): continue
        at.append((x, y)); F.append(L.put(k, (x, y, round(z - .12, 3)), round(r.uniform(0, 360)), group="backdrop", scale=round(r.uniform(.70, 1.05), 2)))
    L.allow(*F, *[q for q in L.items if q.group in ("plants", "backdrop", "north", "south", "main")]); return L, view


def amber(view):
    """The low amber sun of the brief: stronger and more golden than the lamp of the plain layouts, with less grey light from all sides."""
    q = view["sky"]; q["colour"] = list(q.get("colour") and [1., .60, .26] or [1., .54, .19]); q["energy"] = round(q["energy"] * 1.6, 2); q["strength"] = round(q["strength"] * .85, 3); q["fill"] = round(q.get("fill", 1.) * .75, 2)
SCENES = dict(harbour=harbour, kitchen=kitchen, street=street, garden=garden, river=river, spring=spring, pumphall=pumphall, market=market, engine=engine, farm=farm, airfield=airfield, gorge=gorge); WALK = {}
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); bad = 0
    for n in a.names.split(",") if a.names else SCENES:
        L, view = SCENES[n](P); amber(view); o = L.overlaps(); f = os.path.join(HERE, "validation", "scenes", n); L.check("no other pieces run into each other (bounding boxes)", not o, "%d pairs %s" % (len(o), [(x.piece.name, y.piece.name) for x, y in o][:6] if o else "")); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view, **({"walk": WALK[n]} if n in WALK else {}))); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(HERE, "previews", "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
