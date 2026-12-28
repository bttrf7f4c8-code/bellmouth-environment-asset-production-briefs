#!/usr/bin/env python3
"""The twelve layouts of Batch_079 once more, with the details of this batch in their places.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Each function takes the finished layout of Batch_079 and swaps or adds pieces; everything else (ground, sky, light, camera) stays as it was, so the pictures of the two batches can be laid side by side.
Works only inside the repository. Writes validation/scenes/<name>/ and previews/_assembly_<name>_<camera>.png."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); Place, rocks, sm = M.Place, M.rocks, M.sm
STAND, REST, GLIDE = "0421_Gull_Standing", "0421_Gull_Resting", "0421_Gull_Gliding"
def swap(L, old, new, ok=lambda q: True, dx=(0, 0, 0)):
    """Puts another piece in the place of pieces whose name contains `old`; both have the same pivot. new = name or list of names used in turn."""
    new = [new] if isinstance(new, str) else new; n = 0
    for q in L.items:
        if old in q.piece.name and ok(q): q.piece = L.pieces.find(new[n % len(new)]); q.pos = tuple(a + b for a, b in zip(q.pos, dx)); n += 1
    return n
def keep(L, ok):
    """Keeps the pieces for which ok is true and numbers them again: later pieces count on from the length of the list."""
    n = len(L.items); L.items = [q for q in L.items if ok(q)]; new = {q.id: i + 1 for i, q in enumerate(L.items)}; L.free = {tuple(sorted((new[a], new[b]))) for a, b in L.free if a in new and b in new}
    for q in L.items: q.id = new[q.id]
    return n - len(L.items)
def drop(L, old, ok=lambda q: True): return keep(L, lambda q: not (old in q.piece.name and ok(q)))
def clay(L, ok=lambda q: True):
    """Clay tiles in the place of the shingles on roofs of the construction kit."""
    for n in ("0231_RoofPanel_2m", "0231_EaveExtension_2m", "0232_RidgeJoint_2m"): swap(L, n, n[:-2] + "ClayTile_2m", ok)
    for n in ("0231_RoofVerge_LeftEave", "0231_RoofVerge_RightEave", "0231_RoofVerge_Left", "0231_RoofVerge_Right", "0232_RidgeJoint_End"): a, e = n.rsplit("_", 1); swap(L, n, a + "_ClayTile_" + e, lambda q, n=n: ok(q) and q.piece.name.endswith(n))
def add(L, group, *rows):
    """rows = (name, x, y, z, yaw[, scale[, pitch]])"""
    q = [L.put(r[0], tuple(round(v, 3) for v in r[1:4]), r[4], group=group, scale=r[5] if len(r) > 5 else 1., pitch=r[6] if len(r) > 6 else 0.) for r in rows]; L.allow(*L.items); return q
def gulls(L, *rows): return add(L, "birds", *rows)


def harbour(L, v):
    v["swell"], v["water_colour"] = .60, [.006, .026, .052]                    # choppy, deep blue
    tone(v, ("1406_Trawler14m", "M_BM_PaintHullGreen", (.7, 2.3, 1.9)), shine=.22)          # the paint is almost black: in this low sun its gloss would hide the green
    e = v["cameras"][0]["eye"]; gulls(L, (STAND, -6.3, .85, 1.06, 210), (STAND, -1.2, -.35, 1.02, 130), (REST, -2.55, 1.2, 0, 60), (STAND, .6, .75, 0, 250), (GLIDE, e[0] + 15, e[1] - 6.5, 6.4, 35, 1., 6), (GLIDE, e[0] + 24, e[1] - 15, 8.6, 60), (GLIDE, e[0] + 21, e[1] - 4.5, 9.3, 10, 1., -4), (GLIDE, e[0] + 38, e[1] - 17, 7.0, 95))
def kitchen(L, v):
    drop(L, "0311_WindowSeat_CushionPair"); c, s = math.cos(math.radians(90)), math.sin(math.radians(90))
    L.put("0311_SeatCushion_MadderRed", (.19, .62, .765), 90, group="room", roll=70.); cat = next(q for q in L.items if "Cat_Asleep" in q.piece.name); cat.pos = (cat.pos[0] + .05, *cat.pos[1:])          # the red cushion leans on the wall behind the cat
    v["water_colour"] = [.006, .028, .058]; v["tint"].append(dict(asset="CornerStove_ArchedDoor", material="M_BM_KitchenCopper", rgb=[.55, .60, .66]))                    # deep blue sea, older copper
    tone(v, ("0271_GardenTable", "M_BM_TimberWeathered", (.52, .37, .26)), ("0221_FloorPanel", "M_BM_TimberWeathered", (.74, .60, .48)))          # oiled table, darker boards
    add(L, "room", ("0293_GlazedBowl_Quinces", 3.62, 1.02, .90, 20)); gulls(L, (STAND, 1.62, -1.93, 1.02, 200), (GLIDE, -3.5, -26, 3.2, 120), (GLIDE, 1.0, -34, 5.4, 60))
def gables(L, group, brick=False):
    """Right halves of the gables: the houses of the kit had only the left ones. A left half at (x, y, z, yaw) starts at the front corner; its partner starts 2 m farther along the same wall."""
    for q in [q for q in L.items if "0229_GablePanel_2m" in q.piece.name and q.group == group]:
        if brick: q.piece = L.pieces.find("0229_BrickGable_LeftHalf_2m")
        add(L, group, ("0229_BrickGable_RightHalf_2m" if brick else "0229_GablePanel_RightHalf_2m", *q.at((2., 0, 0)), q.yaw))
def street(L, v):
    up = lambda q: q.group == "bakery"; swap(L, "0227_WindowWall_2m", "0227_BrickWindowWall_PlasterRemains_2m", up); front = lambda q: up(q) and abs(q.pos[1] + 2.55) < .02 and abs(abs(q.yaw) - 180) < 1
    swap(L, "0225_FullWall_2m", "0225_BrickWall_PlasterRemains_2m", front); swap(L, "0225_FullWall_2m", ["0225_BrickWall_2m", "0225_BrickWall_PlasterRemains_2m"], up); clay(L); gables(L, "bakery", True)
    add(L, "bakery", *(("0225_BrickWall_CornerQuoins", x, y, 3.15, w) for x, y, w in ((2.2, -6.55, 0), (10.2, -6.55, 90), (10.2, -2.55, 180), (2.2, -2.55, -90))), ("0256_HoodedWallLantern", 9.55, -2.545, 3.35, 180))
    a = next(q for q in L.items if "WashFountain_ArcadeBay" in q.piece.name); keep(L, lambda q: q is not a)                                          # first bay away: the trough with its running taps stands open, as in the picture
    f = next(q for q in L.items if "WashFountain_TwinBasin6m" in q.piece.name); add(L, "wash", *(("1241_WashFountain_TapStream", *f.at((x, -.355, .878)), 0) for x in (2.13, 2.47, 3.53))); add(L, "wash", ("0300_ZincPail_WashCloth", *f.at((3.6, -1.30, 0)), 30))
    for q in L.items:
        if "0401_Handcart" in q.piece.name: q.pos = (q.pos[0] + 1.75, q.pos[1] + .50, q.pos[2])
        if "0320_WashBasket_HeapedLinen" in q.piece.name: q.pos = (1.15, 2.95, 0)
        if "0320_WashBasket_FoldedLinen" in q.piece.name: q.pos = (1.80, 2.55, 0)
    v["cameras"] = [dict(name="wash_place_and_tram", eye=[-2.75, 1.20, 1.70], look=[9, 1.42, 1.80], lens=21, exposure=.75)]
    for q in L.items:                                                            # the tram a little further up its cross street: the view goes past it down to the glass hall and the sea
        if "1418_StreetTram" in q.piece.name: q.pos = (q.pos[0], q.pos[1] + 1.6, q.pos[2])
    tone(v, *(("1063_BakeryFront", "M_BM_PaintedTimber_" + k, (.42, .62, .74)) for k in ("BlueGreen", "DeepGreen")))
    gulls(L, (STAND, 6.0, -4.55, 7.72, 60), (GLIDE, 21, 1.8, 8.6, 200), (GLIDE, 27, .4, 10.4, 150))
def garden(L, v):
    clay(L); gables(L, "house"); swap(L, "0194_LavenderClump_InFlower", "0194_Lavender_MoundFullBloom"); swap(L, "1702_LavenderWall_Straight2m", "1702_LavenderHedge_FullBloom2m")
    swap(L, "1231_EaveExtension_Veranda_4m", "1231_EaveExtension_ClayTileVeranda_4m"); h = next(q for q in L.items if "1038_LouvredScreen_FourPanels" in q.piece.name); add(L, "house", ("0277_RopeClothesline", *h.at((.80, -.93, -3.92)), h.yaw))
    g = next(q for q in L.items if "1070_JoineryYard_GateLeaf" in q.piece.name); at, w = g.pos, g.yaw; drop(L, "1070_JoineryYard_GateLeaf"); add(L, "gate", ("0215_GardenGate_BracedLeaf_Green", at[0] - .02, at[1] + 1.10, at[2], w + 180))     # opened the other way, so that its ledges and braces face the path
    v["tint"] = [t for t in v.get("tint", []) if "GateLeaf" not in t["asset"]]
    gulls(L, (GLIDE, -7.5, 34, 7.5, 40), (GLIDE, -3.5, 46, 10.5, 70))
    tone(v, ("1038_LouvredScreen", "M_BM_PaintedTimber_DeepGreen", (.34, .95, .95)))          # the orange sun of these pictures turns dark green into khaki
def river(L, v):
    """From under the arch, as in the picture, with the sun behind the woods; the clean stone of the library gets the brown of the old bridge."""
    far(L); v["sky"].update(sun=[128, 11], fill=4.2, energy=11.); v["tint"] = v.get("tint", []) + [dict(asset=k, material="M_BM_LimestoneWeathered", rgb=c) for k, c in (("1116_StoneBridge_", [.62, .56, .48]), ("0123_LimestoneBoulder", [.58, .50, .42]), ("0124_AngularRockCluster", [.58, .50, .42]))]
    drop(L, "1186_ReedWall_2m", lambda q: q.pos[1] < -4); drop(L, "0186_ReedCluster", lambda q: q.pos[0] < 5); add(L, "plants", *(("0186_ReedCluster", x, y, -5.30, w) for x, y, w in ((1.15, -2.75, 20), (.75, -3.6, 140), (1.35, -1.9, 260))))
    v["cameras"] = [dict(name="under_the_arch", eye=[2.3, -5.0, -3.55], look=[8.4, 4.0, -2.75], lens=17, exposure=1.1)] + [dict(c, name="from_the_shingle") for c in v["cameras"][:1]]
def pumphall(L, v):
    add(L, "floor", *(("1260_PumpHall_WeirFullFlow", *q.pos, q.yaw) for q in list(L.items) if "PumpHall_WeirBay" in q.piece.name)); add(L, "floor", ("0300_StoneBlock_LinenCloth", 3.66, 1.02, 0, 200), ("0300_ZincPail_WashCloth", 3.76, .50, 0, 60))
    v["cameras"][0].update(eye=[.60, .20, 2.05], look=[20, -.10, .35], lens=20, exposure=.80); v.setdefault("tint", []).append(dict(asset="1260_PumpHall_", material="M_BM_HallGlass", rgb=[1, 1, 1], clear=.72))                   # from the door, with the block at the foot of the railing; clear glass
def market(L, v):
    swap(L, "0421_Shorebird", [STAND, REST]); swap(L, "1162_FarTrees_BroadGroup", "1162_FarTrees_LeafyGroup"); a = [q for q in L.items if "TrestleWalk_Span5m" in q.piece.name]; e = v["cameras"][0]["eye"]
    gulls(L, (GLIDE, e[0] + 3.2, e[1] + 17, 5.0, 100), (GLIDE, e[0] + 7.5, e[1] + 26, 7.4, 60), (GLIDE, e[0] + 1.2, e[1] + 33, 8.2, 140), *((STAND, *q.at((2.0 + .3 * i, -.86, 1.06)), 40 * i) for i, q in enumerate(a[2:5]))); far(L)
    c = v["cameras"][0]; d = [a - b for a, b in zip(c["look"], c["eye"])]; n = math.sqrt(sum(q * q for q in d)); c["eye"] = [round(a + .85 * q / n, 3) for a, q in zip(c["eye"], d)]; light(v, 1.15, .12)          # one step closer to the stall
    tone(v, ("0379_StallCloth", "M_BM_ClothStripedYellow", (.95, 1.20, .78)), ("0362_FishCounter", "M_BM_SkinMackerel", (.60, .74, .84)), ("0363_HangingScale", "M_BM_SkinMackerel", (.60, .74, .84)), ("0123_LimestoneBoulder", "M_BM_LimestoneWeathered", (.52, .46, .38)), ("0124_AngularRock", "M_BM_LimestoneWeathered", (.52, .46, .38)), ("FarFields_Glasshouses", "M_BM_FarTown", (.80, 1.12, 1.0))); v["water_colour"] = [.008, .036, .060]; v["swell"] = .55
    tone(v, ("1115_TrestleWalk", "M_BM_HarborTimberBleached", (.40, .29, .21)), ("1115_TrestleWalk", "M_BM_TimberWeathered", (.55, .42, .33)), ("0379_StallFrame", "M_BM_TimberWeathered", (.62, .47, .36)))          # tarred and wet timber, darker than the bleached quay
def engine(L, v): e = v["cameras"][0]["eye"]; gulls(L, (GLIDE, e[0] + 9, e[1] + 12, 5.2, 160, 1., 5), (GLIDE, e[0] + 19, e[1] + 15, 7.0, 120), (GLIDE, e[0] + 26, e[1] + 30, 9.0, 200)); far(L); light(v, 1.25, .16); tone(v, ("FarTown", "M_BM_FarTown", (1.0, .80, .58)), ("0905_FerryLaunch_GreenHull", "M_BM_PaintHullGreen", (3.0, 4.6, 3.2))); tone(v, ("1260_PumpHall_", "M_BM_HallGlass", (1, 1, 1)), clear=.5); v["water_colour"] = [.006, .022, .034]
def heights(v):
    """Height of the stand-in ground of a layout at (x, y), interpolated on its grid."""
    g = dict(v["ground_data"]); R = g["z"]          # a copy: the grid may be made finer later on
    def z(x, y): u, w = (x - g["x0"]) / g["step"], (y - g["y0"]) / g["step"]; i, j = min(max(int(u), 0), len(R[0]) - 2), min(max(int(w), 0), len(R) - 2); u, w = u - i, w - j; return (R[j][i] * (1 - u) + R[j][i + 1] * u) * (1 - w) + (R[j + 1][i] * (1 - u) + R[j + 1][i + 1] * u) * w
    return z
def tone(v, *rows, **more):
    """Colour of single materials in this picture only: (part of the piece's name, material, factors). In the engine: a material instance."""
    v.setdefault("tint", []).extend(dict(asset=a, material=m, rgb=list(c), **more) for a, m, c in rows)
def light(v, k, e):
    """More sky light (factor k) and e stops of exposure: for layouts whose foreground lies in the shade."""
    q = v["sky"]; q["fill"] = round(q["fill"] * k, 2); q["strength"] = round(q["strength"] * (1 + (k - 1) * .4), 3)
    for c in v["cameras"]: c["exposure"] = round(c["exposure"] + e, 2)
def farm(L, v): v["ground_data"]["kinds"] = ["earth", "meadow"]; swap(L, "0194_LavenderClump_InFlower", "0194_Lavender_MoundFullBloom"); far(L); light(v, 1.7, .35)
def airfield(L, v):
    swap(L, "1412_Runway_SlabCracked", ["1412_Runway_SlabTarredJoints", "1412_Runway_SlabPatched"]); swap(L, "1412_Runway_SlabPlain", ["1412_Runway_SlabPlain", "1412_Runway_SlabTarredJoints", "1412_Runway_SlabPlain", "1412_Runway_SlabPlain", "1412_Runway_SlabPatched"], lambda q: q.pos[0] > 5)
    far(L); z = heights(v); apron = lambda x, y: 14 < x < 68 and y < -9; M.rocks(L, z, 95, 80, (-26, -44, 78, 21), lambda x, y, h: abs(y) > 9.8 and not apron(x, y), ("1200_GreenMeadow_WhiteUmbels", "1200_GreenMeadow_VioletSpikes", "1200_GreenMeadow_WhiteUmbels"), (1., 1.5), .02, "plants", 3.0)
    M.rocks(L, z, 26, 81, (-24, 9, 120, 74), lambda x, y, h: h > -1.2 and (y > 44 or x > 30) and abs(y) > 13, ("0171_WetlandShrub", "0188_RosemaryShrub_Upright", "0662_SlimYoungOak"), (.9, 1.4), .05, "plants", 6.0); L.allow(*L.items)
    v["tint"] = v.get("tint", []) + [dict(asset="1412_Runway_", material="M_BM_RunwayConcrete", rgb=[.40, .50, .64])]; v["ground_data"]["kinds"] = ["earth", "meadow"]; tone(v, ("FarTown", "M_BM_FarTown", (1.45, 1.12, .80)))
def gorge(L, v):
    v["ground_data"]["kinds"] = ["turf", "turf"]
    b = add(L, "lodge", ("1117_PipeBridge_Long_ValveLodge", -8.4, 28.9, 16.55, 0))[0]; add(L, "lodge", ("0756_BulkheadLamp_RoundCage", *b.link("lamp")[0], 0)); keep(L, lambda q: not (q.group in ("plants", "backdrop") and math.dist(q.pos[:2], b.pos[:2]) < (3.2 if "Thicket" in q.piece.name else 5.0))); far(L)
def far(L):
    """Leafy groups in the place of the round ones, everywhere."""
    swap(L, "1162_FarTrees_BroadGroup", "1162_FarTrees_LeafyGroup")
SCENES = dict(harbour=harbour, kitchen=kitchen, street=street, garden=garden, river=river, pumphall=pumphall, market=market, engine=engine, farm=farm, airfield=airfield, gorge=gorge)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); bad = 0
    for n in a.names.split(",") if a.names else SCENES:
        os.chdir(HERE); L, view = M.SCENES[n](P); M.amber(view); k0 = len(L.items); SCENES[n](L, view); o = L.overlaps(); f = os.path.join(HERE, "validation", "scenes", n); new = [q for q in L.items if q.piece.batch.endswith("080")]
        L.check("no other pieces run into each other (bounding boxes)", not o, "%d pairs %s" % (len(o), [(x.piece.name, y.piece.name) for x, y in o][:6] if o else "")); L.check("pieces of this batch in the layout", bool(new) or n == "river", str(len(new))); view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/"); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view)); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(HERE, "previews", "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
