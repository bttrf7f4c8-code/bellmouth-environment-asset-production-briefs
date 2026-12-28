#!/usr/bin/env python3
"""Assembly pictures of Batch_055: sloping-site, coastal and repaired pieces together with the kit of Batch_018 and Batch_034.     python scenes.py [name,name]      Needs bpy.

The meshes come from the source .blend files of the three batches and sit on the grid. Ground and water are stand-ins made for the picture; they are not part of the delivery.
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
def start(w=1280, h=720, samples=24, threads=2, exposure=.25):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_055.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        if not o.name.startswith("PV_"): bpy.data.objects.remove(o)
    load("Batch_018"); load("Batch_034"); core.setup_render(*((800, 450, 6) if QUICK else (w, h, samples)), threads); s = bpy.context.scene; s.view_settings.exposure = exposure; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]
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

def soil(x0, x1, y0, y1, fn, mat=None, step=.25):
    """Stand-in ground."""
    b = core.Buf(); core.field(b, x0, x1, y0, y1, step, fn, mat or core.EARTH, lambda X, Y, Z: np.stack([0 * X + .2, 0 * X + .55, 0 * X + .6, 0 * X + .5], -1)); o = bpy.data.objects.new("SceneSoil", core.to_mesh("SceneSoil", b, f"{os.path.dirname(HERE)}/Batch_001/textures")); bpy.context.scene.collection.objects.link(o)
def water(z, r=(-80, 80, -90, 0)):
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .35; u.inputs["Distance"].default_value = .06
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); me = bpy.data.meshes.new("SceneWater"); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWater", me))
ip = np.interp
def rough(X, Y, k=.05): return k * (np.sin(X * 1.7 + Y * .6) * np.sin(Y * 2.1 - X * .4) + .5 * np.sin(X * 4.1) * np.sin(Y * 3.7 + 1))
def gable(x, z, right, a, b=None):
    """Two halves of a gable end over a house 4 m deep, with verges."""
    b = b or a; w = 90 if right else -90; y0, y1 = (0, 4) if right else (4, 0); put(a, (x, y0, z), w); put(b, (x, y1, z), w, mirror=True)
    for n in ("", "Eave"): put("RoofVerge_" + ("Right" if right else "Left") + n, (x, 0, z)); put("RoofVerge_" + ("Left" if right else "Right") + n, (x, 4, z), 180)
    put("RidgeJoint_End", (x, 2, z + 1.5), 180 if right else 0)
def cover(L, z, eaves, ridge, x=0, back="EaveExtension_2m"):
    """Roof slopes, eaves and ridge of a house 4 m deep and L long."""
    n = L // 2; run(["RoofPanel_2m"] * n, (x, 0), 0, z); run(["RoofPanel_2m"] * n, (x + L, 4), 180, z); run(eaves, (x, 0), 0, z); run([back] * n, (x + L, 4), 180, z); run(ridge, (x, 2), 0, z + 1.5)
# ---------------------------------------------------------------- the pictures
def hillhouse():
    """House of two storeys on a steep slope: vault for boats under one half, battered stone wall under the other, hill side pieces at the back, bridge from the upper floor to the hill."""
    start(); bpy.data.objects["PV_Ground"].hide_render = True; put("FoundationTile_HillVault_4m"); [put("FloorPanel_2m", (4 + 2 * i, 2 * j, 0)) for i in (0, 1) for j in (0, 1)]
    run(["WindowWall_2m", "FullWall_2m", "StoneWall_Battered_2m", "StoneWall_Battered_2m"], (0, 0), 0); run(["StoneWall_Battered_2m", "FullWall_HillSide_2m"], (8, 0), 90); run(["FullWall_HillSide_2m", "WindowWall_HighBand_2m", "WindowWall_HighBand_2m", "FullWall_HillSide_2m"], (8, 4), 180); run(["FullWall_HillSide_2m", "FullWall_2m"], (0, 4), -90); put("StoneWall_BatteredPier", (8, 0, 0), 90); posts([(0, 0, 0), (8, 4, 180), (0, 4, -90)])
    [put("FloorPanel_2m", (2 * i, 2 * j, 3.)) for i in range(4) for j in (0, 1)]; run(["WindowWall_2m", "FullWall_2m", "WindowWall_2m", "FullWall_2m"], (0, 0), 0, 3.); run(["WindowWall_2m", "FullWall_2m"], (8, 0), 90, 3.); run(["DoorwayWall_2m", "FullWall_2m", "FullWall_2m", "FullWall_2m"], (8, 4), 180, 3.); run(["FullWall_2m"] * 2, (0, 4), -90, 3.); corners(8, 3.)
    cover(8, 6., ["EaveExtension_LogGutter_2m"] * 4, ["RidgeJoint_2m"] * 4); gable(8, 6., True, "GablePanel_2m"); gable(0, 6., False, "GablePanel_2m"); [put("BalconyModule_HillBridge_2m", (8, y, 3.), 180) for y in (4, 6)]; put("BalconyModule_HillAbutment", (8, 8, 3.), 180)
    g = lambda X, Y: ip(Y, [-14, -5, -.4, 0, 2, 4, 5.2, 8.2, 8.6, 20], [-3.4, -2.35, -1.98, -1.9, -.45, .75, 1.2, 2.55, 2.95, 4.2]) + ip(X, [3.5, 6], [-.08, .34]) * ip(Y, [-4, 0, 1], [0, 1, 0]) + rough(X, Y)
    soil(-16, 22, -14, -.02, g); soil(-16, .02, -.02, 4, g); soil(7.98, 22, -.02, 4, g); soil(-16, 22, 4, 8.45, g); soil(-16, 6, 8.45, 20, g); soil(8, 22, 8.45, 20, g); soil(6, 8, 8.75, 20, lambda X, Y: np.maximum(2.97 + 0 * X, g(X, Y))); shot("hillhouse", (17.2, -9.4, .9), (4.9, 1.6, 2.1), 28, (9.6, -3.4, float(g(np.array(9.6), np.array(-3.4)))))
def steprow():
    """Three small houses in a row on a street that falls to the right, each half a metre lower than the one before."""
    start(); bpy.data.objects["PV_Ground"].hide_render = True; F = (["DoorwayWall_HillSteps_2m", "WindowWall_2m"], ["WindowWall_2m", "DoorwayWall_HillSteps_2m"], ["DoorwayWall_HillSteps_2m", "WindowWall_HighBand_2m"])
    for k in range(3):
        x, z = 4 * k, -.5 * k; put("FoundationTile_4m", (x, 0, z)); run(F[k], (x, 0), 0, z); run(["FullWall_2m"] * 2, (x + 4, 0), 90, z); run(["FullWall_HillSide_2m"] * 2, (x + 4, 4), 180, z); corners(4, z, x0=x); last = k == 2
        if k == 0: run(["FullWall_2m"] * 2, (0, 4), -90, z); gable(0, z + 3., False, "GablePanel_2m")
        cover(4, z + 3., ["EaveExtension_LogGutter_2m"] * 2 if k == 1 else ["EaveExtension_2m"] * 2, ["RidgeJoint_2m", "RidgeJoint_2m" if last else "RidgeJoint_StepEnd_2m"], x)
        if last: gable(x + 4, z + 3., True, "GablePanel_2m")
        else: put("RoofPanel_StepCheek", (x + 4, 0, z + 3.)); put("RoofPanel_StepCheek", (x + 4, 4, z + 3.), 180, mirror=True)
    put("LeanToStore_2m", (12.02, .6, -1.5), 90); g = lambda X, Y: ip(X, [-20, -2, 14, 30], [1.2, -.13, -1.62, -2.6]) + ip(Y, [-12, -4], [-.3, 0]) + rough(X, Y, .02); soil(-20, 30, -14, 0, g); soil(12, 30, 0, 14, g); soil(-20, 0, 0, 14, g); shot("steprow", (15.4, -9.8, .95), (6.0, .4, 1.35), 28, (8.6, -3.0, float(g(np.array(8.6), np.array(-3.)))))
def hillpath():
    """Garden stair of the site slope between a stepped wall and a raked fence, hoop gate at the top, roofed work deck on legs beside it."""
    start(); bpy.data.objects["PV_Ground"].hide_render = True; [put("StairModule_Terrace_2m", (0, 2 * j, .5 * j)) for j in range(4)]; [put("PerimeterWall_Stepped_2m", (2.3, 8 - 2 * j, 2. - .5 * j), -90) for j in range(3)]; [put("FenceSection_RakedRails_2m", (-.12, 8 - 2 * j, 2. - .5 * j), -90) for j in range(2)]; put("FenceSection_RakedEndPost", (-.12, 4, 1.), 180)
    put("SettlementGate_HoopOnSteps_4m", (-1, 8.50, 2.)); put("WorkspaceBay_StiltDeck_4m", (-5.1, .4, 1.15))
    [put("FloorPanel_PoleFoot_2m", (4.6 + 2 * i, 3.2 + 2 * j, 2.55)) for i in (0, 1) for j in (0, 1)]; run(["HalfWall_SlopeBase_2m"] * 2, (8.6, 7.2), 180, 2.55)
    g = lambda X, Y: ip(Y, [-12, 0, 8, 9.06, 24], [-2., 0, 2., 2.46, 5.4]) + rough(X, Y, .03) * ((X < -.3) | (X > 2.3)); soil(-22, 0, -12, 24, g); soil(2., 24, -12, 24, g); soil(0, 2, -12, .02, g); soil(0, 2, 9.02, 24, g); shot("hillpath", (6.4, -7.4, 1.3), (-.2, 4.4, 1.75), 27, (1.1, 2.4, .667))
def coasthouse():
    """House at the water's edge: sea plinths, cobble wall, flood boards in the door, storm shutters, corner that turns to the wind, roof held down by stones and ropes."""
    start(); ground(-.62); [put("FoundationTile_SeaPlinth_4m", (4 * i, 0, 0)) for i in (0, 1)]; run(["StoneWall_SeaCobble_2m", "DoorwayWall_FloodBoard_2m", "WindowWall_StormShutter_2m"], (0, 0), 0); put("AngledCorner_WindFacets", (8, 0, 0), 90); run(["WindowWall_StormShutter_2m"], (8, 2), 90); run(["FullWall_SilverShingle_2m"] * 4, (8, 4), 180); run(["FullWall_SilverShingle_2m", "StoneWall_SeaCobble_2m"], (0, 4), -90); put("StoneWall_SeaCobblePier", (0, 0, 0)); posts([(8, 4, 180), (0, 4, -90)])
    cover(8, 3., ["EaveExtension_StoneWeights_2m"] * 4, ["RidgeJoint_RopeNet_2m"] * 4); gable(8, 3., True, "GablePanel_LouvreEye_2m"); gable(0, 3., False, "GablePanel_LouvreEye_2m"); put("FoundationRamp_BoatSkids_2m", (10.2, 0, -.05)); put("FloorPanel_SpacedDeck_2m", (10.2, 0, -.05)); put("FloorPanel_SpacedDeck_2m", (10.2, 2, -.05)); [put("FenceSection_SandFence_2m", (-7 + 2 * i, 1.2, -.62)) for i in range(3)]
    g = lambda X, Y: ip(Y, [-9, -5, -2, 1], [-2.0, -1.15, -.66, -.6]) + rough(X, Y, .02); soil(-24, 28, -9, 12, g, core.EARTH); water(-1.25, (-90, 90, -120, -2)); bpy.data.objects["PV_Ground"].hide_render = True; shot("coasthouse", (14.6, -8.8, .75), (4.6, 1.2, 1.3), 28, (7.4, -2.2, -.68))
def strand():
    """Beach yard: gate of old ship's ribs, sail over a work place, half a boat as a store, stair with rope rail, mast top lookout, sea wall."""
    start(); ground(0); put("SettlementGate_ShipRibs_4m", (0, 0, 0)); [put("FenceSection_SandFence_2m", (-2 - 2 * i, 0, 0)) for i in range(3)]; [put("PerimeterWall_SeaWall_2m", (4 + 2 * i, 0, 0)) for i in range(5)]; put("WorkspaceBay_SailRoof_4m", (5.2, 3.6, 0)); put("LookoutDeck_MastTop", (-3.4, 4.2, 0)); [put("StoneWall_SeaCobble_2m", (.4 + 2 * i, 9.2, 0)) for i in (0, 1)]; put("LeanToStore_HalfBoat_2m", (1.4, 9.2, 0)); [put("HalfWall_BoatPlank_2m", (10.4 + 2 * i, 6.2, 0)) for i in range(2)]
    shot("strand", (8.6, -8.4, 1.6), (1.8, 3.2, 1.75), 26, (2.0, 1.9))
def mendedhouse():
    """Old house of two storeys that has been repaired again and again."""
    start(); ground(-.5); [put("FoundationTile_Underpinned_4m", (4 * i, 0, 0)) for i in (0, 1)]; run(["StoneWall_BrickRepair_2m", "WindowWall_TwoSashes_2m", "DoorwayWall_ClosedCartDoor_2m"], (0, 0), 0); put("AngledCorner_GuardStone", (8, 0, 0), 90); run(["FullWall_ScarfedFeet_2m"], (8, 2), 90); run(["FullWall_ScarfedFeet_2m"] * 4, (8, 4), 180); run(["StoneWall_BrickRepair_2m"] * 2, (0, 4), -90); put("StoneWall_CornerPier"); posts([(8, 4, 180), (0, 4, -90)]); put("FoundationRamp_IronTracks_2m", (4, 0, 0))
    [put("FloorPanel_Patched_2m", (2 * i, 2 * j, 3.)) for i in range(4) for j in (0, 1)]; run(["WindowWall_TwoSashes_2m", "DoorwayWall_2m", "FullWall_ScarfedFeet_2m", "WindowWall_2m"], (0, 0), 0, 3.); run(["WindowWall_TwoSashes_2m", "FullWall_ScarfedFeet_2m"], (8, 0), 90, 3.); run(["FullWall_ScarfedFeet_2m"] * 4, (8, 4), 180, 3.); run(["FullWall_ScarfedFeet_2m"] * 2, (0, 4), -90, 3.); corners(8, 3.); [put("BalconyModule_IronBrackets_2m", (2 * i, 0, 3.)) for i in (0, 1)]; put("BalconyModule_EndRail", (0, 0, 3.)); put("BalconyModule_EndRail", (3.91, 0, 3.))
    cover(8, 6., ["EaveExtension_SplicedTails_2m"] * 4, ["RidgeJoint_CopperWrap_2m"] * 4); gable(8, 6., True, "GablePanel_StrappedRafter_2m"); gable(0, 6., False, "GablePanel_StrappedRafter_2m"); put("LeanToStore_OldSashes_2m", (8.02, 2.0, -.3), 90); shot("mendedhouse", (15.4, -10.2, 1.3), (4.6, .8, 2.7), 28, (6.8, -3.4))
def mendedyard():
    """Yard behind it: gate with a new stone pier, wall rebuilt in the middle, mended fence, work place with a patched roof, lookout on spliced legs."""
    start(); ground(0); put("SettlementGate_StonePier_4m"); [put("PerimeterWall_Rebuilt_2m", (4.45 + 2 * i, 0, 0)) for i in range(4)]; [put("PerimeterWall_2m", (-2.45 - 2 * i, 0, 0)) for i in range(2)]; [put("FenceSection_Mended_2m", (-6.45 - 2 * i, 0, 0)) for i in range(2)]; put("WorkspaceBay_PatchedRoof_4m", (5.4, 4.4, 0)); put("LookoutDeck_SplicedLegs", (-3.6, 5.4, 0)); put("StairModule_NewNosings", (-3.6, 1.35, 0), 0); put("StairModule_NewNosings", (-3.6, 3.35, 1.5), 0); [put("HalfWall_OldDoors_2m", (10.6 + 2 * i, 6.6, 0)) for i in range(2)]
    shot("mendedyard", (9.2, -8.6, 1.6), (1.6, 3.0, 1.75), 26, (2.2, 2.2))
if __name__ == "__main__":
    for f in (hillhouse, steprow, hillpath, coasthouse, strand, mendedhouse, mendedyard):
        if not PICK or f.__name__ in PICK: f()
