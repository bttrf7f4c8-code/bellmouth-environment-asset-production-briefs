#!/usr/bin/env python3
"""The street of the concept picture, laid out anew with the pieces of this batch.     python scenes.py [--no-pictures] [--size 1280x720] [--samples 24] [--out folder]

The eye stands at the origin and looks along +X, as in the picture: wash place on the left, bakery on the right, the tram crosses 16 m further on, the street falls to the sea.
Works only inside the repository. Writes validation/scenes/street/ and previews/_assembly_street_<camera>.png."""
import argparse, glob, importlib.util, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); sm, grid, SKY, HAZE = M.sm, M.grid, M.SKY, M.HAZE
class At(M.Place):
    """Pieces in the axes of a group: origin, yaw; put(name, x, y, z, yaw, group, scale); at() gives a point of the group in the scene."""
    def put(s, k, x, y, z=0., yaw=0., g="town", scale=1.): q = super().put(k, x, y, z, yaw, g); q.scale = scale; return q
    def at(s, p): return s.o[0] + s.c * p[0] - s.s * p[1], s.o[1] + s.s * p[0] + s.c * p[1], s.o[2] + p[2]
W, F, C = "1241_Wash", "1063_Bakery", "1413_"
SL = .17
def road(x):
    """Height of the street along the picture axis: level in front, down to the tram, level under the rails, then down to the sea."""
    return -SL * (min(max(x, 9.5), 15.5) - 9.5) - .16 * max(0., min(x, 45) - 20) - .165 * max(0., min(x, 97) - 45)
MEANT = [                                                                     # (piece, piece, why they stand in each other): everything else that overlaps is a fault
    ("^0[16]01_WornSlabs", "^0[16]01_WornSlabs", "two runs of paving, 10 degrees apart, meet in a wedge"), ("^0101_WornSlabs", "^1103_WornSlabs", "the sloping lane runs in under the paving of the tram track"),
    ("^0[16]01_WornSlabs|^0102_WornFootway", "^1063_|^1241_|^1120_|^0102_", "walls, steps, troughs and kerbs are bedded in the paving"), ("^1063_", "^1063_|^1073_", "shop front let into the house, awning fixed to the front"),
    ("^1241_", "^1241_", "trough, riser and arcade belong together"), ("^1103_", "^1413_Overhead_Mast", "foot of the mast in the paving"), ("^0110_", "^0111_", "grate in the runnel"), ("^1260_PumpHall", "^1260_PumpHall", "bays share a rib")]
def street(P):
    L = O.Layout(P, "street"); q = []; add = lambda k, x, y, z=0., w=0., g="street", **o: q.append(L.put(k, (round(x, 3), round(y, 3), round(z, 3)), w, group=g, **o)) or q[-1]; SEA_ = -16.
    # wash place: 10 degrees to the left of the axis
    w = At(L, (4.38, 3.56, 0), 10); [w.put(W + k, *p, 0, "wash") for k, p in (("Arcade_TwoArches", (0, 0, 0)), ("Arcade_Parapet", (1.5, 0, 0)), ("Trough_6m", (-3.25, 0, 0)), ("Trough_Water6m", (-3.25, 0, 0)), ("Riser_RedWheel", (.75, 0, 0)), ("Riser_Streams", (.75, 0, 0)))]
    w.put("0277_WashLine_ThreeSheets", 1.50, .52, 2.62, 0, "wash"); [w.put("0001_RoughLimestoneWall", -4.1 - 4 * i, .02, z, 0, "wash") for i in range(1) for z in (0,)]
    [w.put("0110_WornRunnel_" + k, -7.6 + 4 * i, -3.04, 0, 0, "road") for i in range(3) for k in ("4m", "Water4m")]
    for a_ in (-2.2, -7.04, -11.04):                                                    # level paving in the axes of the wash place; the runnel lies between the first two rows; each row ends where the slope begins
        ue = (9.5 - w.o[0] - w.s * -(a_ + 4)) / w.c; [w.put("0601_WornSlabs_Street4x4_SettMend" if i == 2 and a_ < -8 else "0101_WornSlabs_Street4x4", ue - 4 * i, a_, -.003 * i, 0, "road") for i in range(1, 5)]
    w.put("0111_DrainGrate", -.55, -2.62, .004, 0, "road"); w.put("0320_WashBasket_HeapedLinen", -.95, -2.05, 0, 205, "wash", 1.12)
    # bakery: the front turns 9 degrees towards the axis
    b = At(L, (6.95, -3.10, 0), 171); b.put(F + "Front_TealOven", 0, 0, 0, 0, "bakery"); b.put(F + "House_StoneBrick", -.95, 0, 0, 0, "bakery"); b.put("1073_BakeryAwning_SaggingCanvas", 2.8, 0, 2.76, 0, "bakery"); b.put("1288_BakeryLoaves_FlouredRow", 2.35, .12, 1.079, 0, "bakery"); b.put("1284_BakeryTowel_BlueStripes", 2.55, 0, 1.079, 0, "bakery")
    b.put("1256_HoodedLantern_ScrollArm", -.55, 0, 3.55, 0, "bakery"); add("0774_ClayPot_DoorShrub", 6.72, -2.60, 0, 40, "bakery"); c = add("0401_MelonCart_DarkPlanks", 3.07, -1.66, 0, 14, "cart"); L.put("0401_HandcartLoad_Melons", c.pos, c.yaw, group="cart")
    [b.put("0102_WornFootway_RoundedKerb4m", 1.4 - 4 * i, -.02, 0, 0, "road") for i in range(2)]
    add("1120_LaneSteps_NarrowBlackRails_1m9", 7.45, -2.28, 0, -16, "steps")
    # street: slabs level in front, then down the slope
    a = math.degrees(math.atan(SL))
    for j in range(4):
        for i in range(2): x = 9.5 + 4 * i * math.cos(math.radians(a)); (i < 1 or x < 14) and add("0101_WornSlabs_Street4x4", x, 4.35 - 4 * j, road(x), 0, "road", pitch=-a)
    # tram street
    zt = road(17); [add("1103_WornSlabs_TramTrack4m", 17.0, y, zt, 90, "track") for y in range(-16, 25, 4)]; add("1418_StreetTram_GreenCream", 17.0, 4.05, zt - .28, 90, "track"); [add(C + "Overhead_ContactWire20m", 17.0, y, zt, 90, "track") for y in (-19, 1)]; add(C + "Overhead_MastOneTrack", 14.6, -9, zt, 90, "track"); add(C + "Overhead_MastOneTrack", 14.6, 19, zt, 90, "track")
    # houses
    add("1008_OldCornerHouse_BalconyClayHip", 22.6, 11.5, road(21.6) + .18, -97, "houses"); add("1007_OldNarrowHouse_SlateHip", 31.6, 4.7, road(30) + .18, -97, "houses"); add("1009_OldGableHouse_ThreeStorey", 35.4, 13.2, 1.2, -97, "houses"); add("1007_OldNarrowHouse_SlateHip", 17.0, -9.4, zt + 1.4, 178, "houses"); add("0508_FishermansHouseGable", 43.6, 3.2, road(43) - .3, -97, "houses")
    w2 = At(L, (22.6, 11.5, road(21.6) + .18), -97); [w2.put("0197_Wisteria_Run2m", 8.42, y_, z_, 90, "plants", 1.25) for y_, z_ in ((3.6, 5.5), (5.2, 5.3))]; [w2.put("0197_Wisteria_HangingFlowers", 8.62, y_, z_, 90, "plants", k_) for y_, z_, k_ in ((3.9, 5.2, 1.7), (5.0, 5.0, 2.0), (6.1, 5.0, 1.8), (7.0, 4.9, 1.5), (5.6, 4.2, 1.5))]
    b.put("1196_IvyWall_OldStems", -.62, -.02, 2.2, 0, "plants")
    H = "1260_PumpHall_"; o = At(L, (92, -15.6, road(92) - .25), -10); a_ = o.put(H + "ArchedBay", 0, 0, 0, 0, "hall"); o.join(H + "EntranceGable", "bay", a_, "bay start", "hall")
    for _ in range(4): a_ = o.join(H + "ArchedBay", "bay start", a_, "bay end", "hall")
    q += w.q + b.q + w2.q + o.q; add("0175_PlaneBough_TopEdge", 2.6, 1.92, 3.64, -62, "plants"); add("0175_PlaneBough_TopEdge", 3.0, 2.95, 3.84, -48, "plants"); add("1093_FarHarbour_Crane_JibUp", 122, -25.5, -15, 60, "harbour")
    def g(x, y): z = road(x) - 8 * sm(108, 122, x) - 14 * sm(30, 46, abs(y)) * sm(40, 60, x); z += 1.4 * sm(5, 9, -y) * sm(10, 13, x) * (1 - sm(24, 34, x)); z = max(z, 1.86) if 11.4 < x < 15.6 and -15 < y < -3.9 else z; return round(z, 3) - .030 - (.24 if -8 < x < 13.6 and -9 < y < 5 else 0)
    L.allow_named(MEANT); return L, dict(sky=dict(SKY(158, 19, .6, 9.), fill=2.0), haze=HAZE(16000, 60, (.23, .21, .29)), swell=.6, water_colour=[.008, .026, .050], water=SEA_, bed=SEA_ - 8, ground=[], ground_data=dict(grid(-20, -60, 1.0, 156, 121, g, lambda z: 0), kinds=["M_BM_CobblesWornLoaves", "M_BM_CobblesWornLoaves"]), lamps=LAMPS(b), cameras=[dict(name="wash_place_and_tram", eye=[0, 0, 1.90], look=[10, 0, 1.18], lens=24.5, exposure=.7)])
def LAMPS(b): r = lambda *p: [round(v, 3) for v in b.at(p)]; return [dict(at=r(.10, 1.31, 1.33), watt=5), dict(at=r(.98, 1.31, 1.50), watt=9), dict(at=r(2.15, 1.35, 1.98), watt=11), dict(at=r(4.30, 1.25, 1.98), watt=11)]
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--out", default=""); p.add_argument("--extra", default="", help="folder with a trial build of this batch"); a = p.parse_args(); P = O.Pieces(); os.chdir(HERE)
    L, view = street(P); M.amber(view); view["sky"]["strength"] = round(view["sky"]["strength"] * 1.5, 3); view["sky"]["energy"] = round(view["sky"]["energy"] * .74, 2); view["sky"]["colour"] = [1., .69, .37]; view["sky"]["fill"] = 3.5; f = os.path.join(HERE, "validation", "scenes", "street"); os.makedirs(f, exist_ok=True); json.dump(view.pop("ground_data"), open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"; view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/")
    D = L.write(f, {}, dict(view=view)); print("street:", D["placed"], "pieces,", D["triangles"], "triangles, passed", D["passed"])
    if not a.no_pictures:
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)], check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_street_%s.png" % os.path.basename(q)[5:-4]))
    sys.exit(not D["passed"])
