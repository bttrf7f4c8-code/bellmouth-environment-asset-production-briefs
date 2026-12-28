#!/usr/bin/env python3
"""Seven of the twelve layouts a third time, with the pieces of this batch in their places.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Each function takes the finished layout of Batch_082 (which starts from Batch_080 and Batch_079) and swaps, adds or moves pieces, so that the picture comes closer to the concept picture.
Works only inside the repository. Writes validation/scenes/<name>/ and previews/_assembly_<name>_<camera>.png."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_082", os.path.join(ROOT, "Batch_082", "scenes.py")); S82 = importlib.util.module_from_spec(s_); s_.loader.exec_module(S82); S80, M = S82.S80, S82.M
Place, sm, swap, drop, keep, add, tone, light, heights, one = M.Place, M.sm, S80.swap, S80.drop, S80.keep, S80.add, S80.tone, S80.light, S80.heights, S82.one
B = "1406_CabinBoat11m_GreenHull"; P_ = "1116_StoneBridge_"; H_ = "1260_PumpHall_"; G_ = "1216_LongGlasshouse_"
def cabin_boat(L, x, y, z, yaw, skip=()):
    """The boat with its eight fenders; returns the hull."""
    b = L.put(B, (x, y, z), yaw, group="boat")
    for e, w in (("starboard", 0), ("port", 180)):
        for i in (1, 2, 3, 4):
            if (e, i) not in skip: L.put("0909_BoatFender_CorkInNet", tuple(b.link("fender %s %d" % (e, i))[0]), yaw + w, group="boat")
    return b
def rope(L, name, at, boat, link, z=0.):
    """Mooring line from the bollard at `at` to a hawse of the boat; turned about the bollard and stretched by up to 10 %."""
    e = boat.link(link)[0]; dx, dy = e[0] - at[0], e[1] - at[1]; r = L.pieces.find(name); q = L.put(name, (at[0], at[1], z), math.degrees(math.atan2(dy, dx)), group="boat"); c = q.link("boat")[0]; d0, d1 = math.dist(c[:2], at[:2]), math.hypot(dx, dy); print("rope %s: %.2f m wanted, %.2f m long, end %.2f m, hawse %.2f m" % (name, d1, d0, c[2], e[2])); return q


def harbour(L, v):
    """The cabin boat of the picture in the place of the trawler, bow towards the eye."""
    keep(L, lambda q: q.group != "boat" and not q.piece.name.endswith(("MooringLine_Slack6m", "MooringLine_Taut"))); b = cabin_boat(L, -2.2, -4.2, -.90, 202.4); rope(L, "0085_MooringLine_Slack4m4", (-6.3, .85), b, "mooring line bow starboard")
    for q in L.items:
        if "0091_TrawlNet_HeapWithFloats" in q.piece.name: q.pos = (q.pos[0] + .08, q.pos[1] - .03, q.pos[2])          # clear of the wall of the house
    add(L, "near", ("0085_TimberBollard_IronMushroom", 5.3, .55, 0, 0)); rope(L, "0085_MooringLine_Slack4m4", (5.3, .55), b, "mooring line stern starboard")
def engine(L, v):
    """Cabin boat in front, stern towards the harbour; rocks show through the scrub of the hill."""
    drop(L, "0905_FerryLaunch"); drop(L, "0085_MooringLine_Taut"); b = cabin_boat(L, -33.73, -31.98, -1.60, 195); rope(L, "0085_MooringLine_FallingAway4m", (-31.456, -35.68), b, "mooring line stern port")
    v["cameras"][0].update(eye=[-36.0, -38.6, 1.60], look=[-22.107, -24.213, 1.75])
    for q in L.items:
        if "1140_FarHill_WoodedTrees300m" in q.piece.name and q.pos[0] < 100: q.piece = L.pieces.find("1140_FarHill_RockyRidge380m")
        if q.piece.name.endswith("0082_QuayWall") and abs(q.pos[0] - 22.6) < .01: q.pos = (22.6, q.pos[1] - 1.85, q.pos[2])          # room for the corner below
    L.put("0082_QuayWall_InnerCorner90", (20.6, -6.85, 0), 0, group="town")          # closes the quay between the sea base of the hall and the quay on the right; its first 0.7 m stand in the end of the sea base
def settle(L, v, *places):
    """Pieces (part of the name, x, y) that ground_check.py found hanging in the air go down onto the ground."""
    z = heights(v)
    for name, x, y in places:
        q = min((q for q in L.items if name in q.piece.name), key=lambda q: math.dist(q.pos[:2], (x, y))); assert math.dist(q.pos[:2], (x, y)) < .1, (name, x, y); q.pos = (q.pos[0], q.pos[1], round(z(q.pos[0], q.pos[1]) - .05, 3))
def farm(L, v):
    """The long glasshouse with its open roof lights, and hills on which the rock comes through. The house is two bays shorter at the far end than the one it takes the place of, so that the bridge and the river show."""
    drop(L, "1216_GlassHall"); drop(L, "0247_WallPipe"); o = Place(L, (1.76, 16.99, 0), -70); g = "glass"; n0 = -2; row = {-3: "VentBay3m", -1: "VentBay3m", 1: "VentBay3m", 2: "DoorBay3m", 3: "VentBay3m"}
    b = {i: o.put(G_ + row.get(i, "Bay3m"), 3 * i, 0, 0, 0, g) for i in range(n0, 5)}; o.put(G_ + "Gable", 3 * n0, 0, 0, 0, g); a = b[2].link("door leaf open")[0]; L.put(G_ + "DoorLeaf", tuple(a), b[2].yaw, group=g)
    L.items[:] = [q for q in L.items if not ("0208_BeanTrellis" in q.piece.name and math.dist(q.pos[:2], (-1.283, 22.140)) < .02)]       # the end of this row would stand in the new wall
    for q in L.items:
        if "0774_ClayPot" in q.piece.name: q.pos = (4.35, 8.28, q.pos[2])
    [o.put("1216_GlassHall_VineRow", 3 * i + .1, y, 0, 0, g) for i in range(n0, 5) for y in (1.15, 3.2)]
    swap(L, "1140_FarHill_WoodedTrees300m", "1140_FarHill_RockyRidge380m", lambda q: q.pos[0] > 100)
    v["cameras"][0].update(eye=[2.2, -2.0, 3.3], look=[-1.2, 9., 2.2]); settle(L, v, ("0123_LimestoneBoulder", -10.20, 40.29))
def river(L, v):
    """Low pier with the pyramid head, wide flood arch, battered abutment with the bronze door, pipe over the parapet; rock on the far hill."""
    swap(L, P_ + "RiverPier", P_ + "RiverPier_LowPyramid"); swap(L, P_ + "FloodArch_RoundDoor", P_ + "FloodArch_Wide"); drop(L, P_ + "ClampedPipe_LeftHand"); add(L, "bridge", (P_ + "BatteredAbutment_BronzeDoor", 15.6, 0, 0, 0), (P_ + "PierPipe_OverParapet", 10.0, 0, 0, 0))
    swap(L, "1140_FarHill_WoodedTrees300m", "1140_FarHill_RockyScrub260m"); L.items[:] = [q for q in L.items if not ("0662_SlimYoungOak" in q.piece.name and math.dist(q.pos[:2], (18.9348, .8467)) < .02)]
    for q in L.items:
        if "0123_LimestoneBoulder" in q.piece.name and math.dist(q.pos[:2], (10.3, -4.7)) < .02: q.pos = (10.35, -5.20, q.pos[2])
        if "0124_AngularRock_" in q.piece.name and q.pos[1] > -4.6 and q.pos[0] < 11.2: q.pos = (q.pos[0], q.pos[1] - 1.1, q.pos[2])          # the foot of this pier is wider
        if "0186_ReedCluster" in q.piece.name and math.dist(q.pos[:2], (4.4, -4.9)) < .6: q.pos = (q.pos[0] - .75, q.pos[1] - 4.5, q.pos[2] - .45)
        if q.group == "boat" and math.dist(q.pos[:2], (5.2, 4.6)) < 1.5: q.pos = (q.pos[0] + 1.7, q.pos[1] + 1.0, q.pos[2])          # the punt and its crates: under the arch, not at its left edge
    clear_door(L, v)
    for q in L.items:          # reeds in the lower left corner of the first picture; those of the older pictures stood in front of its arch
        if "Reed" in q.piece.name and q.pos[1] < -2.4: q.pos = (0, 0, -99)
    L.items[:] = [q for q in L.items if q.pos[2] > -90]; add(L, "plants", *(("0186_ReedCluster", x, y, z, w, .82) for x, y, z, w in ((5.75, -4.85, -6.1, 0), (5.45, -5.05, -6.1, 75), (5.95, -4.55, -6.15, 200), (6.35, -4.75, -6.35, 40), (5.55, -4.45, -6.1, 130), (5.25, -4.75, -6.0, 300))))
    add(L, "bridge", (P_ + "RiverMoss_PierLowPyramid", 9.0, 0, 0, 0), (P_ + "RiverMoss_AbutmentBronzeDoor", 15.6, 0, 0, 0)); river_stones(L, v); settle(L, v, ("0124_AngularRockCluster", -1.82, 8.00))
    for x, y, z, s, roll in ((20.95, -3.30, -4.45, 1.05, -13), (20.55, -2.60, -1.30, .80, 0), (17.35, -2.60, -.75, .55, 0)): L.put("1196_IvyWall_OldStems", (x, y, z), 0, group="plants", scale=s, roll=roll)          # the lower one leans with the battered wall
    v["water_clear"] = dict(ripple=[1.3, 5., .010], tint=[.50, .44, .26], depth=1.7); v["sky"].update(sun=[106, 11], fill=6.0)
    for q in v["tint"]:
        if "0123_LimestoneBoulder" in q["asset"] or "0124_AngularRock" in q["asset"]: q["rgb"] = [.44, .35, .26]
    tone(v, ("1156_River", "M_BM_RiverStone", (.80, .64, .47)), ("1156_River", "M_BM_LimestoneWeathered", (.66, .54, .40)), ("1156_River", "M_BM_BasaltSett", (1.2, .95, .72)), ("1156_River", "M_BM_Moss", (1.5, 1.45, .7)), ("RiverMoss_", "M_BM_Moss", (1.7, 1.65, .75)), ("1196_IvyWall", "M_BM_FoliageAtlas", (1.6, 1.6, 1.0)))
    v["cameras"] = [dict(name="under_the_arch", eye=[6.2, -6.6, -4.12], look=[10.0, 0, -2.75], lens=15, exposure=1.25), dict(name="at_the_bronze_door", eye=[14.2, -8.9, -3.55], look=[18.4, -3.0, -3.25], lens=22, exposure=1.25)]
def wide_bed(L, v):
    """The river runs up to the pier and through the flood arch; the shingle rises gently from a line that ends beside the bronze door."""
    old = heights(v); g = v["ground_data"]; A_, B_ = (7.6, -7.5), (16.9, -4.3); X = lambda i: g["x0"] + g["step"] * i; Y = lambda j: g["y0"] + g["step"] * j; dx, dy = B_[0] - A_[0], B_[1] - A_[1]; n = math.hypot(dx, dy)
    def bed(x, y, h):
        k = sm(7.8, 9.2, x) * (1 - sm(17.0, 18.6, x)) * (1 - sm(5.5, 8.5, y)) * sm(-16, -12.5, y)
        if k <= 0: return h
        d = ((x - A_[0]) * dy - (y - A_[1]) * dx) / n if y < -2.6 else -2.; z = (-5.0 + (.20 * d if d > 0 else max(.24 * d, -.62)) + .05 * math.sin(1.9 * x + y) * math.sin(1.4 * y - .7 * x)); return h + (min(h, z) - h) * k
    g["z"] = [[round(bed(X(i), Y(j), h), 3) for i, h in enumerate(r)] for j, r in enumerate(g["z"])]
    for j, r in enumerate(g["kind"]):
        for i in range(len(r)):
            if 8.3 < X(i) < 18.2 and -13.5 < Y(j) < 7: r[i] = 2
    new = heights(v); cut = lambda q: (7.6 < q.pos[0] < 18 and -13.5 < q.pos[1] < 8 or 4.5 < q.pos[0] < 9 and -10 < q.pos[1] < -4) and q.group != "bridge"
    L.items[:] = [q for q in L.items if not cut(q) or "Reed" in q.piece.name or not any(k in q.piece.name for k in ("0123_Limestone", "0124_Angular", "0156_Stream", "Turf_")) and (q.pos[2] > -3 or q.pos[2] + new(*q.pos[:2]) - old(*q.pos[:2]) > -4.9)]
    for q in L.items:
        if cut(q) and q.pos[2] < -3 and "Reed" not in q.piece.name: q.pos = (q.pos[0], q.pos[1], round(q.pos[2] + new(*q.pos[:2]) - old(*q.pos[:2]), 3))
def river_stones(L, v):
    """Round river stones on the shingle and in the shallows."""
    R_ = "1156_River"; wide_bed(L, v); z = heights(v); r = random.Random(1156); at = []; top = z
    def lay(k, x, y, w, s, a, b, dip):
        """Lies on the slope of the bank: plane through the heights under the piece."""
        c, n = math.cos(math.radians(w)), math.sin(math.radians(w)); G = [(u, q, top(x + (u * c - q * n) * s, y + (u * n + q * c) * s)) for u in (-a, 0, a) for q in (-b, 0, b)]; m = sum(g[2] for g in G) / 9; su, sq = sum(g[0] * g[2] for g in G) / (6 * a * a * s), sum(g[1] * g[2] for g in G) / (6 * b * b * s)
        L.put(R_ + k, (x, y, round(m - dip * s, 3)), w, group="stones", scale=s, pitch=round(math.degrees(math.atan(su)), 1), roll=round(math.degrees(math.atan(sq)), 1)); at.append((x, y))
    ax, ay = .945, .325          # along the edge of the water, right of it the shingle
    for i_, (u, d) in enumerate(((1.6, .7), (5.0, .6), (8.2, .7), (3.2, 2.6), (6.7, 2.7), (9.7, 2.3), (1.0, 3.0), (3.6, -.65), (7.4, -.95), (4.9, 4.5), (8.4, 4.4))): lay("Stones_LooseSpread4m", round(7.6 + u * ax + d * ay, 2), round(-7.5 + u * ay - d * ax, 2), round(19 + (0 if d < 0 else r.uniform(-14, 14)) + 180 * (i_ % 2)), (1., .92, 1.05)[i_ % 3], 1.6, 1.0, .02)
    for k, n, lo, hi, d, a, b, dip in (("Boulder_WaterWorn", 9, .40, .95, 1.9, .5, .4, .12), ("Stones_WaterWornGroup", 20, .45, 1.0, 1.0, .4, .3, .05)):
        i = 0
        while n and i < 4000:
            i += 1; x, y = r.uniform(7.8, 17.6), r.uniform(-11.2, -4.6)
            if math.dist((x, y), (6.2, -6.6)) < 2.4 or z(x, y) < -5.45 or any(math.dist((x, y), q) < (d if m_ > 7 else 0) for m_, q in enumerate(at)) or (16.5 < x and y > -4.8): continue
            lay(k, round(x, 2), round(y, 2), r.randrange(360), round(r.uniform(lo, hi), 2), a, b, dip); n -= 1
def clear_door(L, v):
    """The bank of the older pictures hid the lower wall of the abutment and its door. It is dug away to the sill, shingle runs up to the door."""
    old = heights(v); g = v["ground_data"]; z0 = g["z"]; dx, dy = (19.15, -3.2), (16.5, -4.2)
    def far_(x, y): ax, ay = dy[0] - dx[0], dy[1] - dx[1]; t = min(max(((x - dx[0]) * ax + (y - dx[1]) * ay) / (ax * ax + ay * ay), 0), 1); return math.dist((x, y), (dx[0] + t * ax, dx[1] + t * ay))
    def low(x, y, h):
        if not (15.2 < x < 26 and -10 < y < -2.2): return h
        z = -4.74 + .50 * max(0., far_(x, y) - .9) + .05 * math.sin(2.1 * x + y) * math.sin(1.7 * y - .6 * x); return h + (min(h, z) - h) * sm(15.2, 16.4, x)
    X = lambda i: g["x0"] + g["step"] * i; Y = lambda j: g["y0"] + g["step"] * j; Z = [[round(low(X(i), Y(j), h), 3) for i, h in enumerate(r)] for j, r in enumerate(z0)]; g["z"] = Z
    for j, r in enumerate(g["kind"]):
        for i in range(len(r)):
            if 15.2 < X(i) < 24 and -9.6 < Y(j) < -2.2: r[i] = 2 if Z[j][i] < -3.55 else 1
    new = heights(v)
    for q in L.items:
        if q.group in ("plants", "stones") and "Ivy" not in q.piece.name and 15 < q.pos[0] < 26 and -10 < q.pos[1] < -2.3: q.pos = (q.pos[0], q.pos[1], round(q.pos[2] + new(*q.pos[:2]) - old(*q.pos[:2]), 3))
    r = random.Random(84); free = lambda x, y: far_(x, y) > .75 and y < -3.45
    for k, n, lo, hi, dip in (("1156_RiverStones_WaterWornGroup", 12, .45, .9, .06), ("1156_RiverBoulder_WaterWorn", 6, .4, .8, .12), ("0185_WoodlandFern", 13, .8, 1.15, .03), ("0193_CreamMeadowTuft", 16, .8, 1.2, .03), ("0183_DryGrassTuft", 9, .8, 1.2, .03)):
        while n:
            x, y = r.uniform(17., 23.5), r.uniform(-9., -3.4)
            if not free(x, y) or "River" not in k and new(x, y) < -4.0 or math.dist((x, y), (22.5, -3.4)) < .6: continue
            s = round(r.uniform(lo, hi), 2); L.put(k, (round(x, 2), round(y, 2), round(new(x, y) - dip * s, 3)), r.randrange(360), group="stones" if "River" in k else "plants", scale=s); n -= 1
def pumphall(L, v):
    """Ribs closed to riveted boxes, copper mains along the walls, sluice stands with coarse screws, the towel over the kerb stone."""
    n = 9; p = lambda k, x, y=0., z=0., w=0., g="hall": L.put(k, (x, y, z), w, group=g); [p(H_ + "RibCoverPlates", 4 * k) for k in range(n + 1)]
    for e in (-1, 1):
        for k in range(n): p("1249_CopperMain_Bay4m", 4 * k if e > 0 else 4 * k + 4, e * 5.72, 2.92, 0 if e > 0 else 180, "pipes")
        for x, w in ((0, 180), (4 * n, 0)): p("1249_CopperMain_EndCap", x, e * 5.72, 2.92, w, "pipes")
    for q in list(L.items):
        if "WideBasin_CurtainBay" in q.piece.name: L.put("1249_SluiceStand_BigScrew", q.at((2.2, .13, .125)), q.yaw, group="machines")
    drop(L, "2304_BlanketPile_Rumpled"); p(H_ + "KerbStone_Towel", 7.24, 1.42, .34, 0, "floor")
def gorge(L, v):
    """Copper pipes over the main, five stone arches across the end of the valley, a ridge with rock."""
    add(L, "main", ("1248_MainPipe_CopperBendsOverFlange", -.95, -16.0, 17.1, 90)); add(L, "bridge", ("1116_FarBridge_StoneFiveArches", 139, 130, 11.0, 120, 1.3)); swap(L, "1140_FarHill_WoodedRidge420m", "1140_FarHill_RockyRidge380m", lambda q: q.pos[0] > 100)
    z = heights(v); r = random.Random(845)          # beside the pipe one looked at the bare back of the last crag, and between its foot and the river into the stand-in water
    for x, y, k, s in ((5.6, 8.2, 0, 1.15), (7.4, 10.4, 0, 1.25), (5.9, 12.6, 0, 1.1), (8.3, 7.0, 0, 1.0), (7.9, 13.4, 0, 1.2), (6.2, 15.2, 0, 1.2), (3.4, 9.0, 0, .8), (3.2, 13.0, 0, .62), (1.2, 7.4, 0, .85), (.6, 11.4, 1, 1.1), (2.6, 15.6, 1, 1.1), (3.5, 17.3, 2, 1.0), (1.5, 17.0, 2, .9), (4.3, 6.2, 1, 1.0), (9.4, 9.0, 2, .9), (9.0, 11.8, 2, .8), (9.6, 5.0, 1, .8), (3.6, 11.2, 2, 1.0), (.4, 14.6, 2, 1.1)):
        L.put(("0662_SlimYoungOak", "0171_WetlandShrub", "1195_ThornThicket_2m6")[k], (x, y, round(min(z(x + a, y + b) for a in (-.4, 0, .4) for b in (-.4, 0, .4)) - .1, 3)), r.randrange(360), group="woods", scale=s)
    for n, x, y, h, w in (("Block_Single", 11.4, 10.6, -2.6, 40), ("Blocks_Heap", 10.7, 5.2, -2.9, 110), ("Block_Split", 12.2, 13.9, -2.7, 200), ("Block_Single", 9.4, .6, -2.5, 160)): L.put("1123_Gorge_Fallen" + n, (x, y, h), w, group="river")
    settle(L, v, ("1195_ThornThicket_2m6", -17.42, 30.25), ("0662_TreePicture_SlimYoungOak", 87.12, -15.88))
def street(L, v):
    """The arches stand behind the trough, not in front of it, and open on a yard with washing, a tree and houses. Beside the bakery the steps with the green rails climb to the door of the next house."""
    D, E = 1.6, -3.; YA = 4.97                                                    # tram street, bakery side, face of the arches
    drop(L, "0001_RoughLimestoneWall"); drop(L, "1241_WashFountain_Arcade"); drop(L, "0277_WashLine"); drop(L, "0110_DrainageChannel"); drop(L, "0111_DrainGrate"); W_ = "1241_WashFountain_Arcade"
    add(L, "wash", (W_ + "Start", -2.1, YA, 0, 0), *[(W_ + "Bay", x, YA, 0, 0) for x in (-2.1, .9, 3.9)], (W_ + "End", 6.9, YA, 0, 0), ("0277_WashLine_ThreeSheets", 1.16, YA + .27, 2.34, 0))
    for x in (-6, -4, -2, .5, 2.5, 4.5, 6.5, 8.5): L.put("0110_DrainageChannel", (x, 1.55, 0.), 0, group="road")
    for x in (3, 5, 7, 9, 11): L.put("0110_DrainageChannel_RunningWater2m", (x, 1.855, 0.), 180, group="road")          # the water runs towards the eye, into the grate
    L.put("0110_DrainageChannel_RunningWater_IntoGrate", (1., 1.855, 0.), 180, group="road"); L.put("0111_DrainGrate", (0., 1.55, 0.), 0, group="road")
    for q in L.items:
        if q.group == "bakery" or "0261_Wrought" in q.piece.name and abs(q.pos[0] - 11.3) < .02: q.pos = (q.pos[0] + E, *q.pos[1:])
        if "0401_Handcart" in q.piece.name: q.pos = (-.35, -1.35, 0)
    add(L, "yard", ("0009_MerchantHouse", 21.4, 23.1, 0, -90), ("0508_FishermansHouseGable", 21.6, 31.6, 0, -90), ("0166_OrchardTree", 8.4, 11.6, 0, 40, 1.25), ("0113_LowRetainingWall_A", 9.6, 9.4, 0, 0), ("0113_LowRetainingWall_B", 7.6, 9.4, 0, 0), ("0113_LowRetainingWall_A", 5.6, 9.4, 0, 0))
    for q in L.items:
        if q.group in ("track", "houses") or q.group == "plants" and q.pos[0] > 18: q.pos = (q.pos[0] + D, *q.pos[1:])
        if "0261_Wrought" in q.piece.name and abs(q.pos[0] - 11.3 - E) < .02 and abs(q.pos[1] + 1.7) < .02: q.pos = (q.pos[0], -.36, q.pos[2])
    drop(L, "0774_ClayPot_DoorShrub"); add(L, "street", ("0774_ClayPot_DoorShrub", 10.02 + E, -2.10, 0, 40), ("1120_LaneSteps_IronRails_2m45", 10.60 + E, -1.85, 0, 0)); o = Place(L, (16.25 + E, -3.22, -.55), 180); u = lambda k, x, y, z=0., w=0.: o.put(k, x, y, z, w, "step house"); W, F = "0226_StoneWall_2m", 3.
    [u(W, 2 * i, 0) for i in range(3)]; u("0228_BrickDoorwayWall_2m", 0, 0, F); u("0227_BrickWindowWall_PlasterRemains_2m", 2, 0, F); u("0225_BrickWall_PlasterRemains_2m", 4, 0, F); [u(W if z == 0 else "0225_BrickWall_2m", 6 - 2 * i, 4, z, 180) for i in range(3) for z in (0, F)]
    for x, w in ((0, -90), (6, 90)): [u(W if z == 0 else "0225_BrickWall_2m", x, y, z, w) for y in ((2, 4) if w < 0 else (0, 2)) for z in (0, F)]
    for i in range(3): [u(k, 2 * i if w == 0 else 6 - 2 * i, 0 if w == 0 else 4, 2 * F, w) for k in ("0231_RoofPanel_ClayTile_2m", "0231_EaveExtension_ClayTile_2m") for w in (0, 180) if (k[:4], i, w) != ("0231", 2, 180) or "Eave" not in k]; u("0232_RidgeJoint_ClayTile_2m", 2 * i, 2, 2 * F + 1.5)
    u("0053_CasementWindow_Frame", 3, 0, F + .9); u("0053_CasementWindow_LeafLeft", 2.571, .124, F + .972); u("0053_CasementWindow_LeafRight", 3.429, .124, F + .972)
    for q in L.items:
        if "0175_PlaneBough" in q.piece.name: q.pos = (-1.35, 4.05, 3.75)
    v["lamps"] = [dict(q, at=[q["at"][0] + E, *q["at"][1:]]) for q in v["lamps"]]; v["cameras"] = [dict(name="wash_place_and_tram", eye=[-3.7, 1.05, 1.95], look=[6.3, 2.25, 1.25], lens=24, exposure=.85)]
MEANT = [("RiverMoss_", "StoneBridge_", "moss sits on its bridge piece"), ("RiverStones|RiverBoulder", "RiverStones|RiverBoulder|GravelBed|LimestoneBoulder|Reed|Fern|Tuft", "stones lie among each other"), ("RiverStones_LooseSpread", "StoneBridge_BatteredAbutment", "small stones lie against the foot of the wall"), ("CabinBoat11m", "BoatFender", "fenders lie against the planks"), ("LongGlasshouse", "LongGlasshouse", "bays, gable and door of one house"), ("RibCoverPlates", "PumpHall_|CopperMain", "plates lie round the rib"), ("CopperMain", "PumpHall_PumpSet", "the cylinder of the pump stands just in front of the pipe; the hulls overlap, the meshes do not"), ("CopperMain", "PumpHall_ArchedBay|CopperMain|PumpHall_E", "brackets on the wall, pipe through the rib"),
         ("SluiceStand", "WideBasin", "stands on the weir"), ("StoneBridge_PierPipe", "StoneBridge_", "clamped to the bridge"), ("CopperBendsOverFlange", "PipeBridge_Long", "lies over the main"), ("KerbStone_Towel", "WalkBay", "stands on the kerb"), ("MooringLine", "TimberBollard|CabinBoat|QuayWall", "eye round the neck, end on the hawse"),
         ("QuayWall_InnerCorner90", "PumpHall_SeaBase_End", "the corner of the quay starts inside the end of the sea base")]
S82.MEANT = list(S82.MEANT) + MEANT
SCENES = dict(harbour=harbour, engine=engine, farm=farm, river=river, pumphall=pumphall, gorge=gorge, street=street)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); p.add_argument("--out", default="", help="folder for trial pictures"); a = p.parse_args(); P = O.Pieces(); bad = 0; wing = S82.wing_wall
    for n in a.names.split(",") if a.names else SCENES:
        os.chdir(HERE); S82.wing_wall = (lambda L, v, z0: wing(L, v, z0, (21.56, -2.75))) if n == "river" else wing          # the bank wall starts at the end of the new abutment
        L, view = M.SCENES[n](P); M.amber(view); S80.SCENES[n](L, view); S82.SCENES[n](L, view); S82.settle(L, n); SCENES[n](L, view); S82.meant(L); f = os.path.join(HERE, "validation", "scenes", n); new = [q for q in L.items if q.piece.batch.endswith("084")]
        L.check("pieces of this batch in the layout", bool(new), str(len(new))); view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/"); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view)); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
