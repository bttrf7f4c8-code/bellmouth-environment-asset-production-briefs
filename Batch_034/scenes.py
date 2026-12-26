#!/usr/bin/env python3
"""Assembly pictures of Batch_034: half-bay and double-width pieces together with the 2 m kit of Batch_018.     python scenes.py [name,name]      Needs bpy.

Nothing in these pictures but delivered meshes and the ground. The meshes come from the source .blend files of this batch and of Batch_018 and sit on the grid.
ORRA_QUICK=1 makes small test pictures, ORRA_OUT=<folder> writes them somewhere else. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector, Matrix, Euler
import generator as G, orra_core as core
QUICK, OUT = bool(os.environ.get("ORRA_QUICK")), os.environ.get("ORRA_OUT", f"{HERE}/previews"); ME = {}; Z = (0, 0, 1); X = (1, 0, 0)
OLD = {"WindowWall_2m": [("WindowWall_SlideShutter", (.742, -.044, .858), 0), ("WindowWall_SlideShutter", (1.738, -.044, .858), 0)], "DoorwayWall_2m": [("DoorwayWall_LowerLeaf", (.4, -.0465, .02), 0), ("DoorwayWall_UpperLeaf", (.4, -.0465, 1.13), -75)]}      # companions of the Batch_018 pieces
G.PARTS.update({k: v for k, v in OLD.items() if k not in G.PARTS})
def load(batch):
    have = set(bpy.data.objects)
    with bpy.data.libraries.load(f"{os.path.dirname(HERE)}/{batch}/source/{batch}.blend", link=False) as (src, dst): dst.objects = [n for n in src.objects if n.startswith("ORRA-") and int(n[5:9]) > 220]
    for o in dst.objects:
        if o is not None and o.type == "MESH": ME.setdefault(o.name.split("_", 1)[1].split(".")[0], o.data)
    for o in [q for q in bpy.data.objects if q not in have]: bpy.data.objects.remove(o)
def start(w=1280, h=720, samples=16, threads=2):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_034.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        if not o.name.startswith("PV_"): bpy.data.objects.remove(o)
    load("Batch_018"); core.setup_render(*((800, 450, 6) if QUICK else (w, h, samples)), threads); s = bpy.context.scene; s.view_settings.exposure = .25; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, mirror=False):
    """One mesh and its companions. turn = {companion: (axis, degrees)}; mirror = scale X -1."""
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()):
        q = (turn or {}).get(d); L = Matrix.Translation(p) @ (Euler([math.radians(v) for v in y]).to_matrix().to_4x4() if isinstance(y, tuple) else Matrix.Rotation(math.radians(y), 4, "Z"))
        if q: L = Matrix.Translation(p) @ Matrix.Rotation(math.radians(q[1]), 4, Vector(q[0]))
        c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ L
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, f.location.z) if len(figure) == 2 else figure
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def ground(z): bpy.data.objects["PV_Ground"].location.z = z; bpy.data.objects["PV_Figure"].location.z = z
# ---------------------------------------------------------------- helpers: rows of wall pieces, roofs
WD = lambda n: int(next(q for q in n.split("_") if q[0].isdigit() and q.endswith("m"))[:-1])                                              # width of a piece in metres, from its name
def run(names, at, yaw, z=0.):                             # pieces side by side along a wall; yaw 0 front, 90 right, 180 back, -90 left
    a, u = math.radians(yaw), 0
    for n in names: put(n, (at[0] + u * math.cos(a), at[1] + u * math.sin(a), z), yaw); u += WD(n)
def posts(pts, z=0., name="CornerPost_3m"): [put(name, (x, y, z), w) for x, y, w in pts]
def corners(L, z=0., name="CornerPost_3m", x0=0): posts([(x0, 0, 0), (x0 + L, 0, 90), (x0 + L, 4, 180), (x0, 4, -90)], z, name)
def roof(L, z, front, back, eaves, eaves_back, ridge, gables=("GablePanel_2m", "GablePanel_2m")):
    """Gable roof over a house 4 m deep. gables = left, right."""
    for (x, m), g in zip(((0, False), (L, True)), gables):
        y0, y1 = (0, 4) if m else (4, 0); w = 90 if m else -90; q = 1 if m else -1
        if g == "GablePanel_Loft_4m": put(g, (x, y0, z), w)
        elif g == "GableTip_1m": [(put("GableTip_1m", (x, a, z), w, mirror=k), put("GableUpper_1m", (x, a + (q if not k else -q), z), w, mirror=k)) for a, k in ((y0, False), (y1, True))]
        else: put(g, (x, y0, z), w); put(g, (x, y1, z), w, mirror=True)
        for n in ("", "Eave"): put("RoofVerge_" + ("Right" if m else "Left") + n, (x, 0, z)); put("RoofVerge_" + ("Left" if m else "Right") + n, (x, 4, z), 180)
        put("RidgeJoint_End", (x, 2, z + 1.5), 180 if m else 0)
    for row in (front, eaves): run(row, (0, 0), 0, z)
    for row in (back, eaves_back): run(row, (L, 4), 180, z)
    run(ridge, (0, 2), 0, z + 1.5)
# ---------------------------------------------------------------- the pictures
def works_house():
    """Workshop 8 x 4 m: sliding door behind the cart ramp, green iron window in the end wall, rooflights, ridge lantern, veranda roof over the door."""
    start(); ground(-.5); [put("FoundationTile_4m", (4 * i, 0, 0)) for i in (0, 1)]; run(["FullWall_Diagonal_1m", "SlitWindowWall_1m", "DoorwayWall_Sliding_4m", "WindowWall_2m"], (0, 0), 0); run(["FullWall_Frame_4m"], (8, 0), 90); run(["FullWall_Frame_4m"] * 2, (8, 4), 180); run(["IronWindowWall_4m"], (0, 4), -90); corners(8); put("CartRamp_4m", (2, 0, 0))
    roof(8, 3., ["RoofPanel_Skylight_4m"] * 2, ["RoofPanel_2m"] * 4, ["EaveExtension_2m", "EaveExtension_Veranda_4m", "EaveExtension_2m"], ["EaveExtension_2m"] * 4, ["RidgeJoint_2m", "RidgeJoint_Lantern_4m", "RidgeJoint_2m"], ("GablePanel_Loft_4m", "GablePanel_Loft_4m")); shot("works_house", (-6.2, -9.6, 1.5), (3.1, .6, 1.85), 27, (1.2, -2.6))
def cottage():
    """House of 5 x 4 m, a length that needs the 1 m pieces: narrow door, slit window, hatch floor, smoke vent."""
    start(); ground(-.5); [put("FloorPanel_2m", (2 * i, 2 * j, 0)) for i in (0, 1) for j in (0, 1)]; [put("FloorPanel_Hatch_1m", (4, 2 * j, 0)) for j in (0, 1)]; [put("FloorPanel_Footing", (x, 2 * j, 0)) for x in (0, 2, 4, 5) for j in range(3)]
    run(["SlitWindowWall_1m", "DoorwayWall_1m", "WindowWall_2m", "FullWall_Diagonal_1m"], (0, 0), 0); run(["WindowWall_2m", "FullWall_2m"], (5, 0), 90); run(["FullWall_2m", "FullWall_Diagonal_1m", "FullWall_2m"], (5, 4), 180); run(["FullWall_2m", "WindowWall_2m"], (0, 4), -90); corners(5); put("BarrowRamp_1m", (1, 0, 0))
    roof(5, 3., ["RoofPanel_2m", "RoofPanel_1m", "RoofPanel_2m"], ["RoofPanel_2m", "RoofPanel_1m", "RoofPanel_2m"], ["EaveExtension_2m", "EaveExtension_Boxed_1m", "EaveExtension_2m"], ["EaveExtension_2m", "EaveExtension_Boxed_1m", "EaveExtension_2m"], ["RidgeJoint_2m", "RidgeJoint_SmokeVent_1m", "RidgeJoint_2m"], ("GableTip_1m", "GablePanel_2m"))
    put("ToolCloset_1m", (5.02, 2.6, -.5), 90); [put("PerimeterWall_2m", (x, -4.2, -.5)) for x in (-3, 0)]; put("PerimeterWall_Stile_1m", (-1, -4.2, -.5)); shot("cottage", (9.6, -7.6, 1.35), (2.6, .6, 1.95), 27, (.6, -2.7))
def inn():
    """Stone ground floor with the arch, timber storey with gallery on posts, wide stair, iron balcony, wing with the bay window corner."""
    start(); ground(-.01); put("FoundationTile_4m", (0, 0, 0)); run(["StoneWall_Arch_4m"], (0, 0), 0); run(["StoneWall_LampNiche_1m", "StoneWall_2m", "StoneWall_LampNiche_1m"], (4, 0), 90); run(["StoneWall_2m"] * 2, (4, 4), 180); run(["StoneWall_2m"] * 2, (0, 4), -90); corners(4, name="StoneWall_CornerPier")
    put("FloorPanel_StairWell_4m", (0, 0, 3.)); put("StairModule_Steep_1m", (2, 1, 0)); run(["DoorwayWall_2m", "WindowWall_2m"], (0, 0), 0, 3.); run(["DoorwayWall_1m", "FullWall_Diagonal_1m", "WindowWall_2m"], (4, 0), 90, 3.); run(["FullWall_Frame_4m"], (4, 4), 180, 3.); run(["FullWall_Diagonal_1m", "DoorwayWall_1m", "WindowWall_2m"], (0, 4), -90, 3.); corners(4, 3.); put("BalconyModule_Iron_1m", (0, 3, 3.), -90)
    roof(4, 6., ["RoofPanel_2m"] * 2, ["RoofPanel_2m"] * 2, ["EaveExtension_2m"] * 2, ["EaveExtension_2m"] * 2, ["RidgeJoint_2m"] * 2); put("BalconyModule_Gallery_4m", (0, 0, 3.), parts=False); put("BalconyModule_GalleryPost", (4, -G.GD + .16, 0)); put("BalconyModule_GalleryEnd", (4, 0, 3.), mirror=True); [put("StairModule_Wide_2m", (-4 + 2 * k, 0, 1.5 * k), -90) for k in (0, 1)]; put("StairModule_WideBase", (-2, 0, 0), -90)
    put("AngledCorner_BayWindow", (8, 0, 0), 90); put("AngledCorner_BayFloor", (8, 0, 3.), 90); run(["StoneWall_2m"] * 2, (8, 4), 180); shot("inn", (8.4, -11.6, 1.7), (1.9, 0, 3.05), 24, (4.6, -3.0))
def yard():
    """Settlement edge: truss gate, wattle fence with garden gate, wall with railing, lych gate, roofed lookout, mast."""
    start(); ground(0.); put("SettlementGate_Truss_8m", (0, 0, 0)); put("FenceSection_Wattle_4m", (-4, 0, 0)); put("FenceSection_GardenGate_1m", (-5, 0, 0)); [put("FenceSection_Wattle_4m", (-9 - 4 * k, 0, 0)) for k in (0, 1)]; [put("PerimeterWall_Railing_4m", (8 + 4 * k, 0, 0)) for k in (0, 1)]; put("SettlementGate_Lych_2m", (16, 0, 0)); [put("PerimeterWall_2m", (18 + 2 * k, 0, 0)) for k in (0, 1)]
    put("LookoutDeck_Roofed_4m", (10, 5.2, 0)); [(put("StairModule_2m", (11.5, 1.2 + 2 * k, 1.5 * k), parts=False), put("StairModule_Rail", (11.5, 1.2 + 2 * k, 1.5 * k)), put("StairModule_Rail", (12.5, 1.2 + 2 * k, 1.5 * k), mirror=True)) for k in (0, 1)]; put("LookoutDeck_StairTrestle", (11.5, 3.2, 0)); put("LookoutDeck_Mast_1m", (-3.6, 5., 0)); shot("yard", (-2.8, -10.8, 2.3), (4.7, 2., 2.55), 23, (3.1, -1.9))
def hall():
    """Two bays of the work hall with the crane rail, workplaces in a row, cart shed against a wall."""
    start(); ground(0.); [put("WorkspaceBay_Hall_8m", (8 * k, 0, 0), parts=False) for k in (0, 1)]; put("WorkspaceBay_HallVerge", (0, 0, 0)); put("WorkspaceBay_HallVerge", (16, 4, 0), 180); put("WorkspaceBay_CraneTrolley", (3.1, 2., 3.55)); run(["StoneWall_2m"] * 6, (-12, 5.), 0); run(["StoneWall_2m"] * 6, (-12, 5.), 0, 3.); [put("CartShed_4m", (-11.6 + 4 * k, 5., 0)) for k in (0, 1)]; put("WorkspaceBay_Stall_2m", (-3.2, 2.6, 0)); put("HalfWall_Bench_4m", (2.5, -5.4, 0), 180); shot("hall", (-5.6, -9.2, 1.9), (1.0, 1.4, 2.0), 23, (1.6, -1.2))
def dock():
    """Goods door on the cellar plinth: floor 1.00 m above the yard, cart height."""
    start(); ground(-1.); put("FoundationTile_Cellar_8m", (0, 0, 0)); run(["IronWindowWall_4m", "DoorwayWall_Sliding_4m"], (0, 0), 0); run(["FullWall_Frame_4m"], (8, 0), 90); run(["FullWall_Frame_4m"] * 2, (8, 4), 180); run(["IronWindowWall_4m"], (0, 4), -90); corners(8); roof(8, 3., ["RoofPanel_2m"] * 4, ["RoofPanel_2m"] * 4, ["EaveExtension_2m"] * 4, ["EaveExtension_2m"] * 4, ["RidgeJoint_2m"] * 4, ("GablePanel_Loft_4m", "GablePanel_Loft_4m")); shot("dock", (10.6, -8.6, .75), (3.9, .4, 1.35), 26, (3.2, -1.6))
SCENES = {f.__name__: f for f in (works_house, cottage, inn, yard, hall, dock)}
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
