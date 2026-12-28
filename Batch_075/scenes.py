#!/usr/bin/env python3
"""Assembly test and pictures of Batch_075.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts the pieces together the way they are meant to stand, connection point on connection point, and checks the joints. Works only inside the repository:
it uses tools/placement and the construction kit of Batch_018, 034 and 055. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and previews/_assembly_<name>_<camera>.png.
Ground and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def joints(L, text="every piece meets the next one"): g = L.gaps(); L.check(text, bool(g) and all(q["gap_mm"] < 1 and q["facing"] for q in g), "%d joints, widest gap %.2f mm" % (len(g), max((q["gap_mm"] for q in g), default=9999)))
W = {"F": ("0225_FullWall_2m", 2), "W": ("0227_WindowWall_2m", 2), "D": ("0228_DoorwayWall_2m", 2), "C": ("0228_DoorwayWall_2m", 2), "O": ("1225_FullWall_Frame_4m", 4), "S": ("0226_StoneWall_2m", 2), "A": ("1226_StoneWall_Arch_4m", 4), "d": ("0725_FullWall_Diagonal_1m", 1), "l": ("0727_SlitWindowWall_1m", 1), "p": ("0231_RoofPanel_2m", 2), "e": ("0231_EaveExtension_2m", 2), "r": ("0232_RidgeJoint_2m", 2), "a": ("0722_FoundationTile_2m", 2)}
def along(at, yaw, u): a = math.radians(yaw); return at[0] + u * math.cos(a), at[1] + u * math.sin(a)
class House:
    """Pieces on the kit grid. Walls and roofs are written as rows of letters (table W); yaw 0 = front, 90 = right side, 180 = back, -90 = left side."""
    def __init__(s, P, name): s.L, s.q, s.ends = O.Layout(P, name), [], []
    def put(s, key, at, yaw=0, group="house", **k): p = s.L.put(key, at, yaw, group=group, **k); s.q.append(p); return p
    def mir(s, key, at, yaw=0, group="house"): return s.put(key, at, yaw, group, scale=-1., roll=180.)          # left and right exchanged: Scale X = -1 in Unreal
    def row(s, names, at, yaw, z, group="walls"):
        u, out = 0, []
        for c in names:
            if c != ".":
                p = s.put(W[c][0], (*along(at, yaw, u), z), yaw, group); out.append(p)
                if c == "W": [s.put("0227_WindowWall_SlideShutter", p.at(v), yaw, group) for v in ((.742, -.044, .858), (1.738, -.044, .858))]
                if c in "DC": [s.put("0228_DoorwayWall_" + n, p.at((.4, -.0465, h)), yaw - (165 if c == "D" else 0), group) for n, h in (("LowerLeaf", .02), ("UpperLeaf", 1.13))]        # D open, C closed
            u += W[c][1] if c != "." else 2
        return out
    def posts(s, pts, z, key="0225_CornerPost_3m"): [s.put(key, (x, y, z), w, "walls") for x, y, w in pts]
    def floors(s, sq, z, key="0221_FloorPanel_2m"): [s.put(key, (x, y, z), 0, "floors") for x, y in sq]
    def leaf(s, wall, turn, mirror=False):
        p = wall.link("hinge")[0]; return s.mir("0228_InnerDoorLeaf", p, wall.yaw + turn, "inside") if mirror else s.put("0228_InnerDoorLeaf", p, wall.yaw - turn, "inside")
    def gable(s, at, yaw, z):
        """Gable at the left end of a roof 4 m deep whose eave runs along yaw."""
        g = lambda x, y: (at[0] + x * math.cos(math.radians(yaw)) - y * math.sin(math.radians(yaw)), at[1] + x * math.sin(math.radians(yaw)) + y * math.cos(math.radians(yaw))); s.put("0229_GablePanel_2m", (*g(0, 4), z), yaw - 90, "roof"); s.mir("0229_GablePanel_2m", (*g(0, 0), z), yaw - 90, "roof")
        for n in ("", "Eave"): s.put("0231_RoofVerge_Left" + n, (*g(0, 0), z), yaw, "roof"); s.put("0231_RoofVerge_Right" + n, (*g(0, 4), z), yaw + 180, "roof")
        s.put("0232_RidgeJoint_End", (*g(0, 2), z + 1.5), yaw, "roof")
    def hip(s, at, yaw, z, corner=True):
        """Outer corner with a hip over one grid square: the two half panels, the cover and the corner of the eave. yaw = the wall that starts here."""
        a = s.put("0231_RoofPanel_HipLeft", (*at, z), yaw, "roof"); b = s.put("0231_RoofPanel_HipRight", (*along(at, yaw + 90, 2), z), yaw - 90, "roof"); c = s.put("0232_RidgeJoint_Hip", (*at, z), yaw, "roof"); s.ends += [(a, "hip", c, "roof_right"), (b, "hip", c, "roof_left")]
        if corner: e = s.put("0231_EaveExtension_HipCorner", (*at, z), yaw, "roof"); s.ends.append((e, "hip", c, "hip_low"))
        return c
    def done(s, text="hips, valleys and corners meet their neighbours"):
        s.L.allow(*s.q); d = [(math.dist(a.link(l)[0], b.link(m)[0]), a.piece.short, l, b.piece.short, m) for a, l, b, m in s.ends]; w = max(d); s.L.check(text, w[0] < .001, "%d places, widest gap %.2f mm %s" % (len(d), w[0] * 1000, "" if w[0] < .001 else w[1:])); return s.L

def l_house(P):
    """L-shaped house, two storeys: valley over the inner corner, one hip, two gables; the upper floor is reached over a gallery in the corner of the yard."""
    h = House(P, "l_house"); [h.put("0222_FoundationTile_4m", (x, y, 0), 0, "ground") for x, y in ((0, 0), (4, 0), (4, -4))]
    for z, rows in ((0, ("WD", "FW", "WF", "FWWF", "WFO", "FW")), (3, ("WD", "FW", "O", "WFWF", "OWF", "WF"))):
        for names, at, yaw in zip(rows, ((0, 0), (4, 0), (4, -4), (8, -4), (8, 4), (0, 4)), (0, -90, 0, 90, 180, -90)): h.row(names, at, yaw, z)
        h.posts([(0, 0, 0), (4, 0, 0), (4, -4, 0), (8, -4, 90), (8, 4, 180), (0, 4, -90)], z)
        a = h.put("0228_InnerDoorWall_184", (4, 0, z), 0, "inside"); h.mir("0225_InnerWall_184", (8, 0, z), 0, "inside"); h.leaf(a, 95)
    h.floors([(x, y) for x in (0, 2, 4, 6) for y in (0, 2)] + [(x, y) for x in (4, 6) for y in (-4, -2)], 3); z = 6
    h.row("pp", (0, 0), 0, z, "roof"); r = h.put("0231_RoofPanel_ValleyRight", (4, 0, z), 0, "roof"); l = h.put("0231_RoofPanel_ValleyLeft", (4, 2, z), -90, "roof"); g = h.put("0231_RoofPanel_ValleyGutter", (4, 0, z), 0, "roof"); k = h.put("0231_EaveExtension_ValleyCorner_2m", (4, 0, z), 0, "roof"); h.ends += [(r, "valley", g, "roof_right"), (l, "valley", g, "roof_left"), (k, "valley", g, "valley_low")]
    h.row("pp", (4, 0), -90, z, "roof"); h.row("ppp", (8, -4), 90, z, "roof"); h.row(".ppp", (8, 4), 180, z, "roof"); c = h.hip((8, 4), 180, z); h.row("e", (0, 0), 0, z, "roof"); h.row(".e", (4, 0), -90, z, "roof"); h.row("eeee", (8, -4), 90, z, "roof"); h.row("eeee", (8, 4), 180, z, "roof"); a = h.row("rrr", (0, 2), 0, z + 1.5, "roof"); b = h.row("rrr", (6, -4), 90, z + 1.5, "roof"); h.ends += [(c, "hip_high", a[2], "end"), (c, "hip_high", b[2], "end"), (g, "valley_high", a[2], "end")]
    h.gable((0, 0), 0, z); h.gable((8, -4), 90, z); y = h.put("1234_BalconyModule_Gallery_4m", (0, 0, 3), 0, "stairs"); h.put("1234_BalconyModule_GalleryEndOpen", (0, 0, 3), 0, "stairs")
    for x, v in ((-4, 0), (-2, 1.5)): h.put("0233_StairModule_2m", (x, 0, v), -90, "stairs"); h.mir("0233_StairModule_Rail", (x, -1, v), -90, "stairs"); h.put("0233_StairModule_Rail", (x, 0, v), -90, "stairs")
    h.put("0722_FoundationTile_2m", (-6, -2, 0), 0, "ground"); L = h.done()
    return L, dict(ground=[dict(points=rect(-60, -60, 70, 60), z=-.15, kind="paving")], cameras=[dict(name="yard", eye=[-6.2, -10.6, 2.4], look=[3.4, 0, 3.6], lens=26, figure=[1.2, -4.4, -.15]), dict(name="valley", eye=[-3.6, -7.2, 9.0], look=[4.3, .6, 6.5], lens=34), dict(name="back", eye=[15.5, 12.5, 7.6], look=[5.2, 1.0, 4.2], lens=30), dict(name="inner_corner", eye=[1.0, -4.6, 4.7], look=[4.2, .2, 6.3], lens=28)])
def hipped_house(P):
    """Hipped house of 10 x 4 m: stone below, timber above; inner walls with doors, a stair one can walk up inside, a balcony that is reached from outside."""
    h = House(P, "hipped_house"); [h.put("0222_FoundationTile_4m", (x, 0, 0), 0, "ground") for x in (0, 4)]; h.row("a", (8, 0), 0, 0, "ground"); h.row("a", (8, 2), 0, 0, "ground"); h.put("0722_FoundationTile_2m", (10, -2, 0), 0, "ground")
    for names, at, yaw in (("SDAS", (0, 0), 0), ("SS", (10, 0), 90), ("SSAS", (10, 4), 180), ("SS", (0, 4), -90)): h.row(names, at, yaw, 0)
    h.posts([(0, 0, 0), (10, 0, 90), (10, 4, 180), (0, 4, -90), (2, 0, 0), (4, 0, 90)], 0, "0226_StoneWall_CornerPier")
    for names, at, yaw in (("WFCFW", (0, 0), 0), ("FW", (10, 0), 90), ("WFWFW", (10, 4), 180), ("WF", (0, 4), -90)): h.row(names, at, yaw, 3)
    h.posts([(0, 0, 0), (10, 0, 90), (10, 4, 180), (0, 4, -90)], 3)
    for z, n in ((0, "170"), (3, "184")): a = h.put("0228_InnerDoorWall_" + n, (2, 4, z), -90, "inside"); h.mir("0225_InnerWall_" + n, (2, 0, z), -90, "inside"); h.leaf(a, 100)
    h.floors([(x, y) for x in (0, 2, 8) for y in (0, 2)] + [(4, 0), (6, 0)], 3); h.put("0221_FloorPanel_StairWell_Long", (4, 4, 3), -90, "floors"); h.put("0221_FloorPanel_StairWell_LongGuard", (4, 4, 3), -90, "inside")
    for x, z in ((4, 0), (6, 1.5)): h.put("0233_StairModule_2m", (x, 3.5, z), -90, "stairs"); h.put("0233_StairModule_Rail", (x, 3.5, z), -90, "stairs"); h.mir("0233_StairModule_Rail", (x, 2.5, z), -90, "stairs")
    h.put("0234_BalconyModule_2m", (4, 0, 3), 0, "stairs"); h.put("0234_BalconyModule_EndRail", (4, 0, 3), 0, "stairs"); h.mir("0234_BalconyModule_EndRailOpen", (6, 0, 3), 0, "stairs")
    for x, z in ((10, 0), (8, 1.5)): h.put("0233_StairModule_2m", (x, -1, z), 90, "stairs"); h.put("0233_StairModule_Rail", (x, -1, z), 90, "stairs")
    z = 6; c = [h.hip(at, yaw, z) for at, yaw in (((0, 0), 0), ((10, 0), 90), ((10, 4), 180), ((0, 4), -90))]; h.row("ppp", (2, 0), 0, z, "roof"); h.row("ppp", (8, 4), 180, z, "roof"); r = h.row("rrr", (2, 2), 0, z + 1.5, "roof"); h.row("eeeee", (0, 0), 0, z, "roof"); h.row("eeeee", (10, 4), 180, z, "roof"); h.row("ee", (10, 0), 90, z, "roof"); h.row("ee", (0, 4), -90, z, "roof")
    h.ends += [(c[0], "hip_high", r[0], "start"), (c[3], "hip_high", r[0], "start"), (c[1], "hip_high", r[2], "end"), (c[2], "hip_high", r[2], "end")]; L = h.done()
    return L, dict(ground=[dict(points=rect(-60, -60, 70, 60), z=-.15, kind="paving")], cameras=[dict(name="street", eye=[-5.0, -10.5, 2.3], look=[5.0, 0, 3.7], lens=26, figure=[1.4, -3.2, -.15]), dict(name="roof", eye=[16.0, -9.5, 11.0], look=[5.6, 1.6, 6.0], lens=32), dict(name="stair", eye=[2.35, .75, 1.65], look=[6.2, 3.0, 1.35], lens=20), dict(name="stair_top", eye=[9.4, .75, 4.75], look=[5.2, 3.0, 3.3], lens=22), dict(name="inner_door", eye=[3.9, .7, 4.6], look=[1.9, 2.7, 4.1], lens=20)], lamps=[dict(at=[3.3, 1.5, 2.4], watt=70), dict(at=[8.6, 1.3, 2.4], watt=50), dict(at=[4.6, 1.2, 5.4], watt=70), dict(at=[8.6, 1.7, 5.4], watt=50), dict(at=[1.0, 2.4, 5.4], watt=35)])
def corner_house(P):
    """House of 8 x 8 m on a street corner under one pyramid roof: four different corners - cut off by 4 m, 2 m and 1 m, and a square one. A cross wall inside."""
    h = House(P, "corner_house"); [h.put("0222_FoundationTile_4m", (x, y, 0), 0, "ground") for x in (0, 4) for y in (0, 4)]; z = 3
    h.put("1230_AngledCorner_BayWindow", (0, 0, 0), 0, "walls"); h.put("1230_AngledCorner_BayGlass", (0, 0, 0), 0, "walls"); h.put("0230_AngledCorner_Wall", (8, 0, 0), 90, "walls"); h.put("0730_AngledCorner_Small", (8, 8, 0), 180, "walls"); h.posts([(0, 8, -90)], 0)
    for names, at, yaw in (("D", (4, 0), 0), ("WFd", (8, 2), 90), ("dWFW", (7, 8), 180), ("WF", (0, 8), -90)): h.row(names, at, yaw, 0)
    h.put("0225_InnerWall_184", (0, 6, 0), 0, "inside"); h.put("0225_InnerWall_200", (2, 6, 0), 0, "inside"); h.put("0225_InnerWall_200", (4, 6, 0), 0, "inside"); a = h.mir("0228_InnerDoorWall_184", (8, 6, 0), 0, "inside"); h.leaf(a, 80, True)
    q = [h.put("1230_RoofCorner_Cut4m", (0, 0, z), 0, "roof"), h.put("0230_RoofCorner_Cut2m", (8, 0, z), 90, "roof"), h.put("0730_RoofCorner_Cut1m", (8, 8, z), 180, "roof")]; c = h.hip((0, 8), -90, z); t = [h.hip(at, yaw, z + 1.5, False) for at, yaw in (((6, 2), 90), ((6, 6), 180), ((2, 6), -90))]; h.ends += [(q[1], "hip", t[0], "hip_low"), (q[2], "hip", t[1], "hip_low"), (c, "hip_high", t[2], "hip_low")] + [(x, "hip_high", q[0], "hip") for x in t]
    for names, at, yaw in (("p", (4, 0), 0), ("pp", (8, 2), 90), (".pp", (8, 8), 180), (".p", (0, 8), -90)):
        g = h.row(names, at, yaw, z, "roof"); k = h.row(names.replace("p", "e") if yaw != 180 else ".eee", at, yaw, z, "roof")
        if yaw in (0, 90): i, j = {0: (0, 1), 90: (1, 2)}[yaw]; h.ends += [(q[i], "side_x", g[0], "side_start"), (q[j], "side_y", g[-1], "side_end"), (q[i], "eave_x", k[0], "side_start"), (q[j], "eave_y", k[-1], "side_end")]
    h.row("e", (0, 8), -90, z, "roof"); L = h.done()
    return L, dict(ground=[dict(points=rect(-60, -60, 70, 60), z=-.15, kind="paving")], cameras=[dict(name="corner", eye=[-6.6, -7.6, 1.9], look=[2.6, 2.6, 2.9], lens=28, figure=[-.6, .4, -.15]), dict(name="other_side", eye=[17.5, -7.0, 5.0], look=[5.6, 3.0, 3.2], lens=30), dict(name="above", eye=[15.0, 15.5, 11.5], look=[4.4, 4.2, 3.9], lens=30), dict(name="inside", eye=[6.6, 5.2, 1.6], look=[1.8, 2.4, 2.7], lens=18)], lamps=[dict(at=[4.6, 3.6, 3.0], watt=110), dict(at=[3.0, 7.0, 2.4], watt=40)])
# Routes for tools/placement/layout_check.py: a body of the player's size walks from "start" to every "reach"
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(l_house=dict(start=[[2, -6, -.15]], cell=.2, reach=[way("gallery", 1.0, -.8, 3), way("upper room behind the gallery", 1.5, 2.6, 3), way("upper room of the wing, through the inner door", 6.0, -2.4, 3), way("lower room", 1.5, 2.6, 0), way("lower room of the wing", 6, -2.4, 0)]),
            hipped_house=dict(start=[[3, -3, -.15]], cell=.2, reach=[way("hall", 3.1, 1.2, 0), way("small room, through the inner door", 1.0, 2.6, 0), way("upper floor, over the inner stair (the balcony door is shut)", 9.2, 3.0, 3), way("upper floor in front of the stair well", 5.0, 1.2, 3), way("upper small room, through the inner door", 1.0, 2.6, 3), way("balcony, over the outer stair", 5.0, -.7, 3)]),
            corner_house=dict(start=[[5, -3, -.15]], cell=.2, reach=[way("large room", 4.0, 4.0, 0), way("back room, through the inner door", 3.0, 7.0, 0)]))
SCENES = dict(l_house=l_house, hipped_house=hipped_house, corner_house=corner_house)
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
