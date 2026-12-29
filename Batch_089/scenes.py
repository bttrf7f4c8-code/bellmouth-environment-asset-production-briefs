#!/usr/bin/env python3
"""The kitchen of the concept picture, laid out anew with the pieces of this batch.     python scenes.py [--no-pictures] [--size 1280x720] [--samples 24] [--only camera] [--out folder]

The door wall stands on the line y = 0 with the room at +Y and the sea at -Y; floor of the room z = 0. Directions and sizes were measured in the picture.
Works only inside the repository. Writes validation/scenes/kitchen/ and previews/_assembly_kitchen_<camera>.png. Water, open ground and haze are stand-ins for the picture."""
import argparse, glob, importlib.util, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); sm, SKY, HAZE, rocks, Place = M.sm, M.SKY, M.HAZE, M.rocks, M.Place
SEA = -10.5
EYE, YAW, LENS = (1.42, 3.96, 1.66), 20., 21.5                            # eye in the room; degrees to the left of the door wall's normal
WL, WR, WD = 3.89, .11, .30                                             # faces of the left, right and door wall
A_, B_ = (-170., -222.), (19., -135.)                                    # headland: ridge from A, on the right, down to the bell at B
PX, PY = 20., -100.                                                       # front corner of the salt works; pans 7 m further out, shed behind them
def g(x, y):
    dx, dy = B_[0] - A_[0], B_[1] - A_[1]; t = min(1, max(0, ((x - A_[0]) * dx + (y - A_[1]) * dy) / (dx * dx + dy * dy))); d = math.hypot(x - A_[0] - t * dx, y - A_[1] - t * dy); n = 1.5 * math.sin(x * .16 + 1.2 * math.sin(y * .11)) + 1.1 * math.sin(y * .21 - x * .07); top = 26 - 29.5 * t ** 1.7; ridge = top - (top + 18) * sm(5 + 5 * t, 24 + 14 * (1 - t), d + n) + .5 * n
    town = -8.1 + .08 * n - 6.4 * sm(24, 31, -y) - 8 * sm(50, 64, -y + .10 * x + .5 * n) - 5 * sm(24, 46, x - 6); z = max(ridge, town if y > -70 else -40); f = sm(PX - 33, PX - 26, x) * sm(PX + 11, PX + 5, x) * sm(PY - 20, PY - 15, y) * sm(PY + 13, PY + 9, y); return round(z + (SEA + 1.0 - z) * f, 3)
MEANT = [("^0225_KitchenWall|^0228_KitchenDoorWall", "^0225_KitchenWall|^0228_KitchenDoorWall|^0221_KitchenFloor", "walls meet in the corner and stand on the floor"), ("^0221_KitchenFloor", "^0221_KitchenFloor", "floor panels side by side"),
    ("^0543_FoldingDoor", "^0228_KitchenDoorWall|^0543_FoldingDoor|^0221_KitchenFloor", "frame and leaves in their opening"), ("^0536_KitchenBalcony", "^0228_KitchenDoorWall|^0536_KitchenBalcony|^0543_FoldingDoor_Frame", "balcony hangs on the wall"), ("^0091_BalconyNets", "^0536_KitchenBalcony", "nets tied to the rail"),
    ("^0310_ChairCoat", "^0310_KitchenChair", "coat over the chair"), ("^0301_SeatMattress", "^0311_WindowSeat|^0311_Cat|^0305_Pillow", "mattress on the seat, pillows and cat sunk in it"), ("^0311_Cat", "^0305_Pillow", "cat curled against the pillow"), ("^0305_Pillow", "^0305_Pillow", "pillows lean on each other"),
    ("^0091_NetHeap", "^0091_|^0288_", "net thrown over the end of the shuttle"), ("^1096_", "^1096_|^0123_|^0124_|^1623_|^2623_", "bell, drum and point"), ("^1150_|^1152_|^1239_", "^1150_|^1152_|^1239_", "salt works share their banks"), ("^0123_|^0124_|^1124_|^1137_|^1164_|^1195_|^0171_|^0662_|^0173_|^0673_", "^0123_|^0124_|^1124_|^1137_|^1164_|^1195_|^0171_|^0662_|^0173_|^0673_|^1096_", "rocks, trees and scrub of the headland")]
HOUSES = (("1008_HarbourHouse_LongSlateRoof", .97, -11.97, -8.0, -47), ("1008_HarbourHouse_TwoSlateGables", 29.0, -20.0, -8.0, 160), ("1008_HarbourHouse_TwoSlateGables", 3.0, -35.0, -14.4, 166), ("1008_HarbourHouse_LongSlateRoof", -8.5, -9.5, -8.0, 196))
def free(x, y, d=1.6):
    """True where no house stands within d metres."""
    for k, hx, hy, z, a in HOUSES:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); u, v = (x - hx) * c + (y - hy) * s, -(x - hx) * s + (y - hy) * c; w, e = (14.2, 8.1) if "Long" in k else (11.4, 9.0)
        if -.3 - d < u < w + d and -.5 - d < v < e + d: return False
    return True
def kitchen(P):
    """Picture 'kitchen with the open balcony door'."""
    L = O.Layout(P, "kitchen"); add = lambda k, x, y, z=0., w=0., g_="room", s=1., **o: L.put(k, (round(x, 4), round(y, 4), round(z, 4)), round(w, 3), group=g_, scale=s, **o)
    # room: floor, ceiling, walls, door
    [add("0221_KitchenFloor_DarkBoards2m", x, y, z) for x in (0, 2) for y in (0, 2, 4) for z in (0., 2.95 + .19)]
    add("0228_KitchenDoorWall_DarkPosts4m", 0, 0); [add("0225_KitchenWall_OchreLimewash2m", 0, 2 + 2 * i, 0, -90) for i in range(3)]; [add("0225_KitchenWall_OchreLimewash2m", 4, 2 * i, 0, 90) for i in range(3)]; [add("0225_KitchenWall_OchreLimewash2m", 4 - 2 * i, 6, 0, 180) for i in range(2)]
    f = add("0543_FoldingDoor_Frame", 2., 0); LW = P.find("0543_FoldingDoor_GlazedLeaf").link("next leaf")[0][0] if hasattr(P.find("0543_FoldingDoor_GlazedLeaf"), "link") else .436
    for side, a, b in (("leaf left", 101., -74.), ("leaf right", 82., 256.)):
        (x, y, z) = f.link(side)[0]; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); add("0543_FoldingDoor_GlazedLeaf", x, y, z, a, "doors"); add("0543_FoldingDoor_GlazedLeaf", x + LW * c + (.060 if side == "leaf right" else -.060), y + LW * s, z, b, "doors")
    # balcony
    add("0536_KitchenBalcony_WornBoards", 2., 0, 0, 0, "balcony"); add("0536_KitchenBalcony_Railing", 2., 0, 0, 0, "balcony"); add("0091_BalconyNets_SkeinsAndBag", 2., 0, 0, 0, "balcony"); add("0862_LobsterPot_TwoStorey", 2.62, -.50, .10, 30, "balcony"); add("0274_TallLavenderPot_InFlower", 1.13, -.42, .10, 200, "balcony"); add("0273_HeartLeaf_HangingShoots", 2.50, WD + .16, 2.45, 180, "plants")
    # left wall: stove, cupboard, shelves
    add("0281_KitchenStove_ArchedFireDoor", WL - .17, 2.40, 0, -118, "hearth"); add("0284_KitchenCupboard_SeaGreenStoneTop", WL, 1.36, 0, -90, "kitchen"); add("0298_KitchenShelf_DarkBoard1m3", WL, 1.52, 1.79, -90, "kitchen"); add("0298_KitchenShelf_DarkBoard0m75", WL, 1.36, 1.46, -90, "kitchen")
    w = lambda k, y, d, z, yaw=0., g_="ware", s=1.: add(k, WL - d, y, z, yaw, g_, s); HI, LO, TOP = 1.79, 1.46, .918
    w("0273_HeartLeaf_BigTrailingPot", 1.92, .14, HI, -90, "plants"); w("0298_KitchenCrock_RustSpeckled", 1.54, .15, HI, 40); w("0317_KitchenJug_InkBlue", 1.29, .15, HI, 200); w("0298_PreserveJar_GoldenFruit", 1.05, .15, HI, 0)
    w("0293_BlueLineBowls_StackOfTwo", 1.60, .125, LO, 0); w("0298_SmallPot_BrownGlazeLid", 1.40, .12, LO, 30); w("0293_BlueLineBowl_Small", 1.25, .11, LO, 0); w("0290_CopperPot_LidTwoEars", 1.10, .125, LO, 60)
    w("0293_FruitBowl_GoldenFruit", 1.78, .27, TOP, 20); w("0292_MortarPestle_DarkStone", 1.53, .25, TOP, 130); w("0274_RosemaryPot_Kitchen", 1.22, .26, TOP, 80, "plants")
    # right wall: window seat with the cat, a shelf with a plant beside the door
    Y0 = WD + .02 + 1.21; add("0311_WindowSeat_GreenBoards", WR, Y0, 0, 90, "seat"); add("0301_SeatMattress_Ticking", WR, Y0, 0, 90, "seat"); add("0305_Pillow_TickingLeaning", .42, WD + .03, .545, 180, "seat"); add("0305_Pillow_DeepRedWool", WR + .02, .78, .545, 98, "seat"); add("0311_Cat_AsleepCurled", .56, .70, .550, 75, "seat")
    add("0298_KitchenShelf_DarkBoard0m75", .53, WD, 1.98, 180, "kitchen"); add("0273_HeartLeaf_SmallTrailingPot", .50, WD + .13, 1.98, 180, "plants")
    add("0319_Boots_WorkPairLaced", .98, 1.12, 0, 60, "floor"); add("2316_WornRug_CurledCorner", 1.42, 1.60, 0, 96, "floor")
    # curtain on the lintel, blown into the room
    add("0314_BlownCurtain_LooseLinen", 2.99, WD + .142 + .260, 2.56, 180, "curtain")
    # table and chair
    tx, ty, TH = 2.12, 2.74, .765; add("0299_KitchenTable_ThickPlanks", tx, ty, 0, 2, "table"); add("0310_KitchenChair_BroadRail", 2.34, 1.71, 0, 18, "table"); add("0310_ChairCoat_TealAndRust", 2.34, 1.71, 0, 18, "table")
    for k, x, y, yaw in (("0317_LavenderJar_DarkRuns", 2.750, 2.910, 20), ("0091_NetMending_TwineBall", 2.580, 2.820, 200), ("0317_Mug_BlueBreakingOverCream", 2.465, 2.670, 20), ("0288_BreadBoard_TornFarmLoaf", 2.280, 2.610, 176), ("0091_NettingShuttle_BoatShaped", 2.070, 2.710, 205), ("0091_NetHeap_ThrownOnTable", 1.770, 2.670, 10)): add(k, x, y, TH + (.030 if "Mug" in k else 0.), yaw, "table")
    # roofs below, salt works, headland with the bell
    for k, x, y, z, a in HOUSES: add(k, x, y, z, a, "houses")
    p = Place(L, (PX, PY, SEA + 1.03), 180); M.saltworks(p); r = Place(L, (0, 0, 0), 0); r.put("1096_HeadlandBell_RockyPoint", B_[0], B_[1], SEA + 7, 95, "rocks"); M.bell(r, B_[0], B_[1], SEA + 7, 20, 32)
    [r.put(k + e, x, y, SEA, w_, "rocks") for e in ("", "_Surf") for k, x, y, w_ in (("1124_ShoreRocks_Group", 36, -139, 20), ("1137_ShoreRocks_Skerry", 46, -145, -25), ("1124_ShoreRocks_Group", 28, -112, 140), ("1137_ShoreRocks_Skerry", 37, -120, 40), ("1124_ShoreRocks_Group", 25, -96, 70))]
    [add(k, x, y, g(x, y) - .1, w_, "trees") for k, x, y, w_ in (("0662_SlimYoungOak_LOD1", .4, -18.0, 30), ("0173_PaleShadeTree_LOD1", -2.4, -21.5, 120), ("0673_TwinPaleTree_LOD1", -5.6, -23.5, 200), ("0662_SlimYoungOak_LOD1", 18.5, -14.5, 75))]
    rocks(L, g, 70, 8, (-16, -31, 26, -3), lambda x, y, z: z > -15 and free(x, y), ("0171_WetlandShrub_LOD1", "1195_ThornThicket_2m6_LOD1"), (.6, 1.2), .15, "trees", 1.5)
    pans = lambda x, y: PX - 29 < x < PX + 4 and PY - 19 < y < PY + 9
    dry = lambda lo, x, y, z: z > SEA + lo and not pans(x, y) and math.hypot(x - B_[0], y - B_[1]) > 8
    crag = lambda x, y: math.sin(x * .085 + 1.7 * math.sin(y * .060 + .6)) + .7 * math.sin(y * .13 - x * .05)          # > 0: bare rock comes through here
    big = ("0123_LimestoneBoulder", "0123_LimestoneBoulder", "0124_AngularRockCluster"); rocks(L, g, 190, 5, (-130, -226, 34, -104), lambda x, y, z: SEA - .6 < z < SEA + 27 and not pans(x, y) and crag(x, y) > .45, big, (1.8, 4.6), .26, "rocks", 3.0)
    rocks(L, g, 110, 9, (-130, -226, 34, -104), lambda x, y, z: SEA - .6 < z < SEA + 4.5 and not pans(x, y), big, (1.2, 3.0), .3, "rocks", 2.6)
    rocks(L, g, 2100, 6, (-130, -224, 22, -116), lambda x, y, z: dry(2.5, x, y, z) and crag(x, y) < .85, ("1195_ThornThicket_2m6_LOD2", "0171_WetlandShrub_LOD2", "0171_WetlandShrub_LOD2"), (.70, 1.50), .32, "trees", 1.6); rocks(L, g, 26, 7, (-125, -216, 6, -130), lambda x, y, z: dry(9, x, y, z), ("1164_RockPine_EightPads_LOD2",), (.30, .55), .15, "trees", 9)
    L.allow_named(MEANT); a = math.radians(YAW); c = lambda n, e, look, **o: dict(name=n, eye=list(e), look=look, **o)
    return L, dict(sky=dict(SKY(-109, 14, .27, 19.), fill=3.2, tint=[.88, .93, 1.12], colour=[1., .66, .34]), haze=HAZE(16000, 200, (.24, .24, .38)), swell=.5, water=SEA, water_colour=[.004, .045, .085], bed=SEA - 8, ground=[], ground_data=dict(M.grid(-196, -272, 2.8, 102, 97, g, lambda z: z > SEA + 2.2), kinds=["earth", "field"]),
        lamps=[dict(at=[3.18, 2.24, .50], watt=14), dict(at=[1.7, 5.3, 2.3], watt=230, colour=[1., .84, .66], size=.6)],
        cameras=[c("table_and_view", EYE, [EYE[0] + 5 * math.sin(a), EYE[1] - 5 * math.cos(a), EYE[2]], lens=LENS, shift=-.125, exposure=.95), c("balcony", (2.0, 1.3, 1.62), [.6, -10, .3], lens=26, exposure=.55), c("hearth", (2.75, 4.00, 1.35), [3.34, 2.00, .98], lens=23, exposure=.55), c("window_seat", (2.55, 2.75, 1.45), [.2, .75, .70], lens=30, exposure=.8)])
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--out", default=""); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); os.chdir(HERE)
    L, view = kitchen(P); f = os.path.join(HERE, "validation", "scenes", "kitchen"); os.makedirs(f, exist_ok=True); json.dump(view.pop("ground_data"), open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"; view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/")
    D = L.write(f, {}, dict(view=view)); print("kitchen:", D["placed"], "pieces,", D["triangles"], "triangles, passed", D["passed"])
    if not a.no_pictures:
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_kitchen_%s.png" % os.path.basename(q)[5:-4]))
    sys.exit(not D["passed"])
