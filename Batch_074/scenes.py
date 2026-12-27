#!/usr/bin/env python3
"""Assembly test and pictures of Batch_074.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts the pieces together the way they are meant to stand, with pieces of earlier batches round them, and checks the joints and overlaps. Works only inside the repository:
it uses tools/placement and neighbouring batches. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and previews/_assembly_<name>_<camera>.png.
Water, ground and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def joints(L, text="every piece meets the next one"): g = L.gaps(); L.check(text, bool(g) and all(q["gap_mm"] < 1 and q["facing"] for q in g), "%d joints, widest gap %.2f mm" % (len(g), max((q["gap_mm"] for q in g), default=9999)))
def grid(x0, y0, st, nx, ny, fn, kind): z = [[round(fn(x0 + i * st, y0 + j * st), 3) for i in range(nx)] for j in range(ny)]; return dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "grass"], z=z, kind=[[int(kind(q)) for q in r] for r in z])
def sm(a, c, x): t = min(1, max(0, (x - a) / (c - a))); return t * t * (3 - 2 * t)

def on(c, yaw, x, y): a = math.radians(yaw); return c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a)      # point on a turned table

def kitchen(P):
    """Kitchen corner of the concept picture: window wall and doorway wall of the construction kit, stone side wall with range and shelf, window seat, table, loggia with the iron railing."""
    L = O.Layout(P, "kitchen"); q = []; add = lambda k, p, y=0., g="room": q.append(L.put(k, p, y, group=g)) or q[-1]
    w = add("0227_WindowWall_2m", (0, 0, 0)); d = L.join("0228_DoorwayWall_2m", "side_start", w, "side_end", "room"); q.append(d); [add("0226_StoneWall_2m", (0, y, 0), -90) for y in (2, 4)]; [add("0221_FloorPanel_2m", (x, y, 0)) for x in (0, 2) for y in (0, 2)]; add("0225_CornerPost_3m", (4.0, 0, 0), 90)
    add("0053_CasementWindow_Frame", (1, 0, .9)); add("0053_CasementWindow_LeafLeft", (.571, .124, .972), 96); add("0053_CasementWindow_LeafRight", (1.429, .124, .972), -104)
    add("0311_WindowSeat_Bench1m6", (1.135, .172, 0), 180); add("0311_WindowSeat_CushionPair", (.98, .176, SEAT), -90); add("0311_Cat_AsleepCurled", (1.62, .47, SEAT), 150)
    X0 = .312; add("0281_CastIronRange", (X0 + .43, 2.95, .03), 90); add("0298_WallShelf_KitchenWare", (X0, 1.40, 1.35), 90); add("0273_ShelfPot_TrailingHeartLeaf", (X0 + .13, .985, 1.35 + .42), 90)
    add("0314_Curtain_LinenInTheWind", (3.0, .258, 0), 180); t = (2.35, 2.05); add("0271_GardenTable_Planks1m8", (*t, 0), 0); T = .7455
    add("0310_DiningChair", (2.55, 2.74, 0), 8); add("0310_ChairBack_CoatAndScarf", (2.55, 2.74, 0), 8)
    for k, x, y, yaw in (("0288_BreadBoard_TornLoaf", -.42, .06, 160), ("0294_Mug_BlueGlazeRun", .02, .17, 200), ("0317_Jar_DriedLavender", .62, -.20, 30), ("0091_NetMending_NetAndShuttle", .42, .16, 176), ("0091_NetMending_TwineBall", .02, -.18, 20)): add(k, (t[0] + x, t[1] + y, T), yaw, "table")
    add("0319_Boots_WorkPairLaced", (2.28, .42, 0), 172)
    [add("0226_StoneWall_CornerPier", (x, -1.12, 0), 0, "loggia") for x in (1.670, 4.030)]; add("0036_BalconyRailing_Iron2m", (3.0, -.96, 0), 180, "loggia"); add("0091_BalconyRailing_NetsDrying", (3.0, -.96, 0), 180, "loggia")
    L.allow(*q); g = L.items[0]; return L, dict(water=-6.0, bed=-9, ground=[dict(points=rect(1.6, -1.2, 4.4, -.02), z=-.004, kind="paving")], cameras=[dict(name="window", eye=[3.55, 4.25, 1.62], look=[1.35, .1, 1.02], lens=24, exposure=.7), dict(name="table", eye=[1.55, 3.55, 1.45], look=[2.75, .2, .85], lens=26, exposure=.5), dict(name="cat", eye=[2.05, 1.65, 1.25], look=[1.22, .25, .60], lens=34, exposure=1.6)])
SEAT = .552
def market(P):
    """Fish stall of the concept picture: lashed frame with the striped cloth, bin with mackerel, scale and lamps on the rings, pears, counter with weights and bags, ice tub."""
    L = O.Layout(P, "market"); q = []; add = lambda k, p, y=0., g="stall": q.append(L.put(k, p, y, group=g)) or q[-1]
    f = add("0379_StallFrame_LashedPoles", (0, 0, 0)); add("0379_StallCloth_StripedInTheWind", (0, 0, 0)); R = [f.link("ring_%d" % (i + 1))[0] for i in range(4)]
    add("0362_FishCounter_MackerelOnIce", (-.62, -.62, 0)); add("0363_HangingScale_PanWithFish", tuple(R[1]), 12); add("0264_MarketLamp_WireCage", tuple(R[0]), 5); add("0264_MarketLamp_WireCage", tuple(R[3]), 40)
    add("0271_GardenTable_Planks1m8", (.72, -.52, 0), 90); add("0363_CounterSet_WeightsAndBags", (.72, -1.08, .7455), 8); add("0361_PearCrate_Heaped", (.70, -.56, .7455), 4); add("0361_PearCrate_Heaped", (.74, .02, .7455), -3); add("0361_PearCrate_Heaped", (1.02, -1.86, 0), 22)
    add("0362_IceTub_Zinc", (-1.02, .28, 0), 30); add("0362_FishBaskets", (-1.75, -1.62, 0), 20); add("0361_ProduceCrate", (.2, 1.0, 0), 180)
    L.allow(*q); return L, dict(water=-.9, bed=-3.5, ground=[dict(points=rect(-20, -20, 20, 3.4), z=-.004, kind="paving")], cameras=[dict(name="front", eye=[-.3, -5.6, 1.65], look=[0, 0, 1.35], lens=30, figure=[2.6, -1.9, 0]), dict(name="fish", eye=[.42, -2.05, 1.66], look=[-.72, -.55, .86], lens=30), dict(name="counter", eye=[1.9, -2.9, 1.55], look=[.45, -.55, .85], lens=34)])
def garden(P):
    """Garden path of the concept picture: old fig tree over the path, bough over the gate, lavender and rosemary along the path, plank table with jug and tea towel."""
    L = O.Layout(P, "garden"); q = []; add = lambda k, p, y=0., g="garden", **o: q.append(L.put(k, p, y, group=g, **o)) or q[-1]
    p = add("0715_GardenGateway_StonePiers", (0, 6.4, 0), 0, "gate"); add("0715_GardenGateway_GreenLeaf", tuple(p.link("hinge")[0]), 62, "gate")
    for i in range(3): add("1213_FieldWall_DryStoneRail", (-4.99 - 4 * i, 6.4, 0), 0, "gate"); add("1213_FieldWall_DryStoneRail", (.99 + 4 * i, 6.4, 0), 0, "gate")
    [add("0102_FlagPath_%s" % "AB"[i % 2], (0, 5.0 - 2 * i, 0), 90 * i, "path") for i in range(6)]; add("0166_FigTree_OldLeaning", (-2.90, 4.55, 0), 20); add("0175_FigBough_OverTheGate", (-1.29, 4.60, 2.10), 40)
    [add("0194_LavenderClump_InFlower", (x, y, -.03), yaw) for x, y, yaw in ((1.62, 4.9, 0), (1.70, 3.95, 130), (1.60, 3.0, 250), (1.72, 2.1, 60), (1.62, 1.2, 190), (-1.65, -.6, 80), (-1.72, -1.6, 310))]; [add("0188_RosemaryShrub_Upright", (x, y, -.02), yaw) for x, y, yaw in ((-1.80, 2.2, 0), (-1.62, .55, 200), (2.75, 4.4, 90))]
    t = (2.65, -1.05); add("0271_GardenTable_Planks1m8", (*t, 0), 78, "table"); add("0310_DiningChair", (1.93, -1.36, 0), 84, "table"); T = .7455
    add("0317_EnamelJug_GardenSprigs", (*on(t, 78, -.12, -.05), T), 210, "table"); add("0299_TeaTowel_OverTableEdge", (*on(t, 78, .42, .42), T), -102, "table"); add("0288_BreadBoard_TornLoaf", (*on(t, 78, .30, -.10), T), 250, "table")
    L.allow(*q); g = lambda x, y: -.035 - .05 * (abs(x) > 1.02) + .05 * math.sin(x * .7) * math.sin(y * .6) * sm(1.2, 4, abs(x))
    return L, dict(ground_data=grid(-26, -22, .5, 105, 105, g, lambda z: 1), ground=[], cameras=[dict(name="path", eye=[.35, -4.6, 1.65], look=[-.15, 3, 1.35], lens=27, figure=[0, 4.6, 0]), dict(name="table", eye=[.65, -2.75, 1.55], look=[2.75, -.80, .85], lens=34), dict(name="gate", eye=[.55, 2.3, 1.6], look=[-.1, 6.6, 1.55], lens=27)])
def washing(P):
    """Washing place under the arcade: fountain and arcade of Batch_023 with a line in every arch, baskets, melon cart in the street."""
    L = O.Layout(P, "washing"); A = "1241_WashFountain_"; q = []; add = lambda k, p, y=0., g="street": q.append(L.put(k, p, y, group=g)) or q[-1]
    w = add(A + "TwinBasin6m", (0, 0, 0), 0, "arcade"); a = add(A + "ArcadeBay", (0, -2.05, 0), 0, "arcade"); b = L.join(A + "ArcadeBay", "start", a, "end", "arcade"); e = L.join(A + "ArcadeEnd", "bay", b, "end", "arcade"); q += [b, e]
    [add("0277_WashLine_ThreeSheets", (x + .26, -1.78, 2.34), 0, "arcade") for x in (0, 3)]
    add("0320_WashBasket_HeapedLinen", (1.05, -2.95, 0), 200); add("0320_WashBasket_FoldedLinen", (3.75, -2.72, 0), 12); add("0401_Handcart", (5.35, -4.55, 0), 202); add("0401_HandcartLoad_Melons", (5.35, -4.55, 0), 202); add("0271_GardenTable_Planks1m8", (2.75, -5.15, 0), 12); add("0364_Melon_CutOnBoard", (2.95, -5.18, .7455), 6)
    L.allow(*q); return L, dict(ground=[dict(points=rect(-20, -24, 26, .1), z=-.004, kind="paving")], cameras=[dict(name="arcade", eye=[1.0, -8.6, 1.7], look=[3.1, -1.6, 1.55], lens=27, figure=[.35, -3.6, 0]), dict(name="baskets", eye=[2.15, -4.85, 1.5], look=[2.35, -2.4, .62], lens=26), dict(name="cart", eye=[3.25, -6.95, 1.6], look=[4.35, -4.55, .75], lens=30)])
def arch(P):
    """Under the stone arch bridge: swallows and their mud nests at the abutments, bird on the clamped pipe, punt on the river."""
    L = O.Layout(P, "arch"); A = "1116_StoneBridge_"; q = []; add = lambda k, p, y=0., g="birds": q.append(L.put(k, p, y, group=g)) or q[-1]
    s = add(A + "RiverSpan9m", (0, 0, 0), 0, "bridge"); f = L.join(A + "FloodArch_RoundDoor", "start", s, "end", "bridge"); q.append(f); add(A + "ClampedPipe", (9.0, 0, 0), 0, "bridge")
    add("0439_SwallowNest_RowOfThree", (.502, -1.55, -3.62), 90, "nests"); add("0439_SwallowNest_OnTheWall", (.502, -.35, -3.66), 90, "nests"); add("0439_SwallowNest_OnTheWall", (8.498, -2.05, -3.60), -90, "nests"); add("0439_SwallowNest_RowOfThree", (8.498, -.90, -3.64), -90, "nests")
    add("0424_Swallow_Gliding", (3.1, -4.1, -3.35), 38); add("0424_Swallow_TightTurn", (1.75, -2.35, -3.25), 118); add("0424_Swallow_Gliding", (6.3, -3.3, -2.75), 160); [add("0424_Swallow_OnTheWire", (x, -2.79, -.79), y) for x, y in ((9.75, -84), (10.02, -97))]
    add("0907_CanopyPunt_CrateLoad", (5.3, -5.2, -5.0), 74, "boat"); L.allow(*q)
    def g(x, y): u = max(-(x + .4), x - 9.4 if y > -2 else x - 9.9); return -6.1 + 1.55 * sm(-.2, 1.6, u) + 2.3 * sm(3.2, 12, u) + .10 * math.sin(x * .9) * math.sin(y * .8)
    return L, dict(water=-5.0, bed=-6.3, ground_data=grid(-24, -26, .5, 116, 90, g, lambda z: z > -4.6), ground=[], cameras=[dict(name="river", eye=[2.2, -12.5, -3.55], look=[4.9, 0, -2.6], lens=28), dict(name="nests", eye=[2.55, -3.3, -3.75], look=[.6, -1.35, -3.42], lens=36), dict(name="birds", eye=[4.6, -5.3, -3.5], look=[2.72, -3.6, -3.32], lens=58)])
# Routes for tools/placement/layout_check.py: a body of the player's size walks from "start" to every "reach"
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(kitchen=dict(start=[[3.6, 3.6, 0]], cell=.1, reach=[way("at the range", 1.6, 2.95, 0), way("at the window seat", 1.3, 1.15, 0), way("doorway to the loggia", 3.0, .55, 0)]),
            market=dict(start=[[0, -4, 0]], cell=.12, reach=[way("at the fish", -.6, -1.5, 0), way("at the counter", 1.6, -.9, 0), way("behind the bin", -.35, .35, 0)]),
            garden=dict(start=[[0, -4.5, 0]], cell=.15, reach=[way("at the table", 1.75, -.6, 0), way("under the fig tree", -1.9, 3.7, 0), way("in the gate", .2, 6.2, 0)]),
            washing=dict(start=[[0, -6, 0]], cell=.12, reach=[way("at the basin through the arch", 1.6, -1.85, 0), way("at the melon cart", 4.6, -5.9, 0)]))
SCENES = dict(kitchen=kitchen, market=market, garden=garden, washing=washing, arch=arch)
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
