#!/usr/bin/env python3
"""Assembly test and pictures of Batch_077.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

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
def on(c, yaw, x, y): a = math.radians(yaw); return c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a)

def meet(L, key, link, to, to_link, yaw, pitch, group):
    """Joins a piece that is also tilted (pipes on a wall)."""
    p = L.pieces.find(key); q = O.turn(O.matrix(yaw, pitch, 0.), p.links[link][0]); C = to.link(to_link)[0]; it = L.put(p, [C[i] - q[i] for i in range(3)], yaw, group, pitch=pitch); it.joined[link] = (to, to_link); to.joined[to_link] = (it, link); L.allow(it, to); return it

TIDE = -.90                                                                                  # high water below the quay
def quay(P):
    """Trawler at the finished quay at high water: boarding plank through the gate in the bulwark, fenders on both sides of the gap, trawl boards, net, searchlight, baskets on the quay."""
    L = O.Layout(P, "quay"); W = "0082_QuayWall"; w = L.put(W, (-12, 0, 0), group="quay"); q = [w]
    for _ in range(5): w = L.join(W, "start", w, "end", "quay"); q.append(w)
    y = -2.77; b = L.put("1406_Trawler14m_GreenHull", (0, y, TIDE), 0, group="boat"); at = lambda n: tuple(b.link(n)[0]); add = lambda k, p, yaw=0., g="boat", **o: q.append(L.put(k, p, yaw, group=g, **o)) or q[-1]; q.append(b)
    d = at("wheelhouse door"); add("1406_Trawler14m_WheelhouseDoor", (d[0] - .92, d[1], d[2])); add("1406_Trawler14m_HatchCover", at("hatch cover")); add("1406_Trawler14m_GateBoards", at("gate starboard"), 180)
    add("1406_Trawler14m_TrawlBoard", at("trawl board starboard"), -16); add("1406_Trawler14m_TrawlBoard", at("trawl board port"), 196); n = at("net on deck"); add("0091_TrawlNet_HeapWithFloats", (n[0] - .15, n[1], n[2]), 90)
    s = add("1406_Searchlight_Swivel", at("searchlight"), 25); add("1406_Searchlight_Head", tuple(s.link("lamp axis")[0]), 25, pitch=6)
    [add("0909_BoatFender_CorkInNet", at("fender port %d" % i), 180) for i in (1, 2, 3, 4)]; add("1907_Riverboat_BoardingPlank", (-.60, -2.18, TIDE + .62 + .045), 90, "gang", pitch=7.4)          # rollers on the quay, foot on the deck
    add("0585_QuayFender_RopeRoll2m", (9.0, 0, 0), 0, "quay"); add("0585_QuayFender_RopeRoll2m", (-9.4, 0, 0), 0, "quay"); [add("0085_TimberBollard_IronMushroom", (x, .46, 0), 0, "quay") for x in (-7.4, 7.6)]
    for k, x, y_, a in (("0862_CrabPot_WickerDome", 1.75, 1.55, 40), ("0862_CrabPot_WickerDome", 2.30, 2.05, 200), ("0862_EelBasket_TwoThroats", 3.05, 1.25, 12), ("0862_FishCreel_LiddedHip", 1.25, 2.15, 330), ("0362_FishBaskets", -3.4, 1.7, 0)): add(k, (x, y_, 0), a, "gear")
    L.allow(*q); return L, dict(water=TIDE, bed=-4.0, ground=[dict(points=rect(-24, .9, 24, 14), z=-.012, kind="paving")], cameras=[dict(name="berth", eye=[14.5, -14.0, 3.6], look=[1.3, -1.2, 1.5], lens=34, figure=[-1.9, 1.35, 0]), dict(name="bow", eye=[9.4, -10.2, 1.1], look=[.4, -2.0, .85], lens=30), dict(name="quayside", eye=[5.4, 4.4, 1.75], look=[.3, -1.8, .55], lens=26, figure=[-2.2, 1.7, 0]), dict(name="deck", eye=[-6.0, -3.3, 1.35], look=[.9, -3.0, .75], lens=24), dict(name="gear", eye=[1.3, -.05, 1.5], look=[2.3, 1.75, .15], lens=30)])

def kitchen(P):
    """Kitchen of the concept pictures: timber wall with the wide opening, balcony door open to a gallery, boiler range on the stone wall, copper pipes and ship's lamps, table and chair."""
    L = O.Layout(P, "kitchen"); q = []; add = lambda k, p, y=0., g="room", **o: q.append(L.put(k, p, y, group=g, **o)) or q[-1]; W = "0248_WallPipe_"; S = "0247_WallPipe_"; pi = lambda *a: q.append(meet(L, *a, "pipes")) or q[-1]
    w = add("0228_DoorwayWall_WideOpening_4m", (0, 0, 0)); [add("0226_StoneWall_2m", (0, y, 0), -90) for y in (2, 4)]; [add("0221_FloorPanel_2m", (x, y, 0)) for x in (0, 2) for y in (0, 2)]
    f = add("0543_BalconyDoor_Frame2m", tuple(w.link("opening")[0])); add("0543_BalconyDoor_LeafLeft", tuple(f.link("leaf left")[0]), 98); add("0543_BalconyDoor_LeafRight", tuple(f.link("leaf right")[0]), -96)
    add("1234_BalconyModule_Gallery_4m", (0, 0, 0), 0, "gallery"); add("1234_BalconyModule_GalleryEnd", (0, 0, 0), 0, "gallery"); add("1234_BalconyModule_GalleryEnd", (3.955, 0, 0), 0, "gallery"); add("1234_BalconyModule_GalleryPost", (4, -1.84, -3.0), 0, "gallery")
    X0 = .312; r = add("0281_BoilerRange_CopperTank", (X0, 2.72, 0), 90); add("0281_BoilerRange_FireDoor", tuple(r.link("fire door")[0]), 90 - 118); add("0281_BoilerRange_OvenDoor", tuple(r.link("oven door")[0]), 90)
    add("0291_CopperKettle", (X0 + .40, 2.60, .871), 40); add("0756_BulkheadLamp_RoundCage", (X0, 1.18, 1.98), 90); add("0756_BulkheadLamp_RoundCage", (3.52, -.001, 2.02), 0)
    X, Y = 3.42, .163; a = add(W + "IntoWall", (X, Y, .495), 180, "pipes", pitch=-90); v = pi("0249_WallPipe_ValveHandWheel", "start", a, "start", 180, 90); b = pi(S + "Straight25cm", "start", v, "end", 180, 90); t = pi(W + "Tee", "start", b, "end", 180, 90); pi(W + "IntoWall", "start", t, "branch", 180, 180)
    c = pi(S + "Straight1m", "start", t, "end", 180, 90); d = pi(S + "Straight25cm", "start", c, "end", 180, 90); e = pi(W + "Elbow90", "end", d, "end", 180, 180); h = pi(S + "Straight1m", "start", e, "start", 180, 0); k = pi(S + "Straight1m", "start", h, "end", 180, 0); pi(W + "IntoWall", "start", k, "end", 180, 0)
    z = h.pos[2]; [add(S + "Clip", (X, Y, u), 180, "pipes", pitch=90) for u in (.86, 1.52, 2.20)]; [add(S + "Clip", (u, Y, z), 180, "pipes") for u in (3.10, 2.05, 1.50)]
    T = .7455; m = (2.78, 3.02); add("0271_GardenTable_Planks1m8", (*m, 0), 78, "table"); add("0310_DiningChair", (3.56, 3.05, 0), -84, "table"); [add(k_, (*on(m, 78, x, y), T), u, "table") for k_, x, y, u in (("0288_BreadBoard_TornLoaf", .10, .06, 200), ("0294_Mug_BlueGlazeRun", -.26, -.22, 60), ("0317_EnamelJug_GardenSprigs", -.66, -.08, 130))]
    add("0862_CrabPot_WickerDome", (.62, -1.45, 0), 30, "gallery")
    L.allow(*q); joints(L, "the pipes meet each other"); return L, dict(water=-6.5, bed=-9, ground=[], lamps=[dict(at=[X0 + .12, 1.18, 1.98], watt=9), dict(at=[X0 + .35, 2.25, .50], watt=5)], cameras=[dict(name="range", eye=[3.75, 3.70, 1.60], look=[.35, 2.05, 1.18], lens=25, exposure=.9), dict(name="door", eye=[1.15, 3.95, 1.62], look=[2.35, .1, 1.30], lens=22, exposure=.7), dict(name="pipes", eye=[4.85, 1.75, 1.60], look=[3.25, .16, 1.48], lens=26, exposure=.9), dict(name="balcony", eye=[3.7, -1.70, 1.62], look=[1.1, .9, 1.25], lens=22, exposure=.4)])

def garden(P):
    """House wall with a corner under wisteria, old cypress at the corner, a row of slim cypresses behind the field wall, plane-tree bough at the top edge of the view."""
    L = O.Layout(P, "garden"); q = []; add = lambda k, p, y=0., g="garden", **o: q.append(L.put(k, p, y, group=g, **o)) or q[-1]
    [add("0226_StoneWall_2m", (-2 * i, 0, 0), 0, "house") for i in (1, 2, 3, 4)]; [add("0226_StoneWall_2m", (0, 2 * i, 0), 90, "house") for i in range(3)]; H = 2.4
    f = add("0197_Wisteria_TrunkFoot", (-4.6, 0, 0), 0, "wisteria"); r = add("0197_Wisteria_Run2m", (-4.6, 0, H), 0, "wisteria"); n = L.join("0197_Wisteria_Run2m", "start", r, "end", "wisteria"); q.append(n); c = L.join("0197_Wisteria_OuterCorner", "start", n, "end", "wisteria"); q.append(c); e = L.join("0197_Wisteria_Run2m", "start", c, "end", "wisteria"); q.append(e)
    add("0197_Wisteria_HangingFlowers", (-5.35, -.16, H + .10), 0, "wisteria"); add("0165_Cypress_OldTwinTop", (2.30, -1.55, 0), 40, "trees"); [add("0165_Cypress_SlimColumn", (x, 9.6 + d, 0), a, "trees", scale=s_) for x, d, a, s_ in ((3.4, 0, 0, 1.), (6.4, .3, 130, .92), (9.6, -.1, 250, 1.06), (12.9, .2, 70, .96))]
    [add("1213_FieldWall_DryStoneRail", (.62 + 4 * i, 7.6, 0), 0, "wall") for i in range(4)]; add("0175_PlaneBough_TopEdge", (-6.3, -3.9, 3.30), 6, "trees")
    [add("0102_FlagPath_%s" % "AB"[i % 2], (-7 + 2 * i, -2.3, 0), 90 * i, "path") for i in range(4)]; [add("0194_LavenderClump_InFlower", (x, y, -.03), a) for x, y, a in ((-2.9, -.92, 0), (-1.35, -.95, 130), (1.35, 2.9, 250), (1.42, 4.4, 60))]; add("0188_RosemaryShrub_Upright", (1.25, 1.35, -.02), 20)
    t = (-1.2, -4.6); add("0271_GardenTable_Planks1m8", (*t, 0), 8, "table"); add("0310_DiningChair", (-1.35, -3.85, 0), 6, "table"); add("0317_EnamelJug_GardenSprigs", (*on(t, 8, .25, .05), .7455), 210, "table"); L.allow(*q); joints(L, "the wisteria runs meet")
    g = lambda x, y: -.035 - .05 * (abs(y + 2.3) > 1.02 or x > 0) + .05 * math.sin(x * .7) * math.sin(y * .6) * sm(5.5, 9, math.hypot(x, y)); return L, dict(ground_data=grid(-28, -24, .5, 121, 121, g, lambda z: 1), ground=[], cameras=[dict(name="corner", eye=[4.6, -6.4, 1.65], look=[-.6, 1.4, 1.75], lens=26, figure=[.9, -2.6, 0]), dict(name="wall", eye=[-7.6, -5.4, 1.6], look=[-2.2, -.1, 1.75], lens=26), dict(name="trunk", eye=[-6.0, -2.3, 1.5], look=[-4.2, -.1, 1.7], lens=28)])

def terrace(P):
    """Finished terrace pergola of the row house under two lengths of wisteria."""
    L = O.Layout(P, "terrace"); q = []; add = lambda k, p, y=0., g="house", **o: q.append(L.put(k, p, y, group=g, **o)) or q[-1]; h = add("1007_RowhouseCartPassage", (0, 0, 0)); add("1025_FlatParapetRoof_TerracePergola", (0, 0, 3.0)); z = 3.0 + PT
    r = add("0197_Wisteria_PergolaTop_2m", (.62, 3.0, z), 0, "wisteria"); n = L.join("0197_Wisteria_PergolaTop_2m", "start", r, "end", "wisteria"); q.append(n); add("0197_Wisteria_HangingFlowers", (1.0, 5.6, 3.0 + 2.52), 90, "wisteria"); Z = 3.146
    t = (2.9, 3.3); add("0271_GardenTable_Planks1m8", (*t, Z), 90, "table"); [add("0310_DiningChair", (x, 3.3, Z), a, "table") for x, a in ((2.05, 88), (3.75, -86))]; add("0317_EnamelJug_GardenSprigs", (t[0], t[1] + .3, Z + .7455), 30, "table"); L.allow(*q); joints(L, "the two lengths meet")
    return L, dict(ground=[dict(points=rect(-9, -9, 16, 17), z=-.004, kind="paving")], cameras=[dict(name="under", eye=[5.9, 6.9, Z + 1.62], look=[2.4, 2.6, Z + 1.60], lens=22, exposure=.3), dict(name="street", eye=[9.5, -7.5, 6.2], look=[2.8, 2.8, 4.6], lens=30, figure=[4.8, -1.8, 0])])
PT = 2.872                                                                                   # top of the laths of the pergola above the terrace

def way(name, x, y, z): return dict(name=name, at=[x, y, z])
DK = TIDE + .62                                                                              # main deck of the trawler
WALK = dict(quay=dict(start=[[-.6, 2.6, 0]], cell=.1, reach=[way("deck at the foot of the plank", -.6, -2.9, DK), way("aft deck", -3.9, -4.0, DK), way("other side of the deck", -.6, -4.2, DK), way("inside the wheelhouse", 1.55, -2.85, DK), way("foredeck", 4.8, -2.9, TIDE + 1.30)]),
            kitchen=dict(start=[[3.4, 1.4, 0]], cell=.1, reach=[way("at the range", 1.55, 2.0, 0), way("in the balcony door", 2.0, .30, 0), way("on the gallery", 2.4, -1.0, 0), way("at the hand wheel", 3.4, .75, 0)]),
            garden=dict(start=[[-4, -6.5, 0]], cell=.15, reach=[way("at the wisteria", -4.6, -1.0, 0), way("round the corner", .75, 3.6, 0), way("at the field wall", 3.6, 6.6, 0)]),
            terrace=dict(start=[[4.9, 1.2, 3.15]], cell=.12, reach=[way("under the wisteria", 2.9, 5.2, 3.14), way("at the front rail", 2.9, .9, 3.16)]))
SCENES = dict(quay=quay, kitchen=kitchen, garden=garden, terrace=terrace)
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
