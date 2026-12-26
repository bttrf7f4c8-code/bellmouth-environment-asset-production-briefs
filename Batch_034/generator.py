#!/usr/bin/env python3
"""ORRA-0721..0740 and 1221..1240 - Bellmouth settlement construction kit, half-bay (V2) and double-width (V3) pieces.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 721,733 --previews
Same grid as the first set in Batch_018 (ORRA-0221 to 0240): 2 m grid with half steps of 1 m, storeys of 3.00 m, walls behind the grid line, roof pitch 3 : 4.
Moving parts are separate meshes with the origin on the hinge or slide line; PARTS lists where they sit on the fixed part.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit_more import *
import kit_more
globals().update({k: v for k, v in vars(kit_more).items() if not k.startswith("__")})
for _m in ("kit_half", "kit_double"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"import {_m}; globals().update({{k: v for k, v in vars({_m}).items() if not k.startswith('__')}})")
BUILD = "Player settlement construction kit"
PARTS = {}                                                 # fixed mesh -> [(moving or added mesh, position, yaw or (x, y, z) angles in degrees)] for previews and scenes
B = Batch("Batch_034", "Settlement construction kit: half-bay and double-width pieces", __file__)
SEAL = {"HalfWall_Lattice_1m", "SlitWindowWall_1m", "SlitWindowWall_Leaf", "DoorwayWall_1m", "DoorwayWall_Leaf_1m", "ToolCloset_1m", "ToolCloset_Leaf"}      # small gaps between boards get a closing strip
def add(num, desc, name, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    fn = sealed(globals()[fn]) if desc in SEAL else globals()[fn]
    B.add(num, desc, name, BUILD, fn, role=role, priority="P1_Map_Core" if num <= 1000 else "P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
O3 = (0, 0, 0)
N_ = dict(zip(range(21, 41), ("2m square timber floor panel", "4m square stone foundation tile", "Sloped wooden foundation ramp", "Half-height timber wall", "Full-height timber wall", "Full-height stone wall", "Windowed timber wall", "Doorway timber wall", "Triangular timber gable panel", "Angled wall corner module",
    "Roof eave extension", "Roof ridge modular joint", "Snap-aligned stair module", "Balcony floor module", "Timber fence section", "Stone perimeter wall section", "Open settlement gate frame", "Covered exterior workspace bay", "Storage lean-to shelter", "Small freestanding lookout deck")))
def ad(num, desc, fn, role="primary", parts=(), **kw): add(num, desc, N_[num % 100], fn, role, parts, **kw)
# half-bay pieces
ad(721, "FloorPanel_Hatch_1m", "floor_hatch", parts=[("FloorPanel_HatchLid", (.5, HY[1] - .004, 0), 0)]); ad(721, "FloorPanel_HatchLid", "hatch_lid", "companion")
ad(722, "FoundationTile_2m", "plinth_vent")
ad(723, "BarrowRamp_1m", "barrow_ramp")
ad(724, "HalfWall_Lattice_1m", "half_lattice")
ad(725, "FullWall_Diagonal_1m", "wall_diag")
ad(726, "StoneWall_LampNiche_1m", "stone_niche")
ad(727, "SlitWindowWall_1m", "wall_slit", parts=[("SlitWindowWall_Leaf", (SO["x0"] - .012, -.024, .902), -100)]); ad(727, "SlitWindowWall_Leaf", "slit_leaf", "companion")
ad(728, "DoorwayWall_1m", "door_narrow", parts=[("DoorwayWall_Leaf_1m", (.098, -.004, .012), -35)]); ad(728, "DoorwayWall_Leaf_1m", "door_leaf", "companion")
ad(729, "GableTip_1m", "gable_tip"); ad(729, "GableUpper_1m", "gable_upper", "companion")
ad(730, "AngledCorner_Small", "angled_small", parts=[("AngledCorner_SmallFloor", O3, 0)]); ad(730, "AngledCorner_SmallFloor", "angled_small_floor", "companion")
ad(731, "EaveExtension_Boxed_1m", "eave_1m"); ad(731, "RoofPanel_1m", "roof_1m", "companion")
ad(732, "RidgeJoint_SmokeVent_1m", "ridge_vent")
ad(733, "StairModule_Steep_1m", "stair_steep")
ad(734, "BalconyModule_Iron_1m", "balcony_small")
ad(735, "FenceSection_GardenGate_1m", "fence_gate", parts=[("FenceSection_GardenGateLeaf", (.088, -.030, .312), -30)]); ad(735, "FenceSection_GardenGateLeaf", "fence_gate_leaf", "companion")
ad(736, "PerimeterWall_Stile_1m", "yard_stile")
ad(737, "SettlementGate_Lych_2m", "gate_lych")
ad(738, "WorkspaceBay_Stall_2m", "bay_stall")
ad(739, "ToolCloset_1m", "closet", parts=[("ToolCloset_Leaf", (.074, -CD_ - .012, .16), -110)]); ad(739, "ToolCloset_Leaf", "closet_leaf", "companion")
ad(740, "LookoutDeck_Mast_1m", "mast_lookout")
# double-width pieces
ad(1221, "FloorPanel_StairWell_4m", "floor_well", parts=[("FloorPanel_StairWellGuard", O3, 0)]); ad(1221, "FloorPanel_StairWellGuard", "well_guard", "companion")
ad(1222, "FoundationTile_Cellar_8m", "plinth_cellar", parts=[("FoundationTile_CellarDoor", (CDX[0] + .011, .10, -.960), -80)]); ad(1222, "FoundationTile_CellarDoor", "cellar_doors", "companion")
ad(1223, "CartRamp_4m", "cart_ramp")
ad(1224, "HalfWall_Bench_4m", "half_bench")
ad(1225, "FullWall_Frame_4m", "wall_frame")
ad(1226, "StoneWall_Arch_4m", "stone_arch")
ad(1227, "IronWindowWall_4m", "iron_window", parts=[("IronWindowWall_Glass", O3, 0), ("IronWindowWall_Sash", (_iw_bays()[1][0] + .024, .080, IW["z0"] + .036), -40), ("IronWindowWall_Sash", (_iw_bays()[2][0] + .024, .080, IW["z0"] + .036), 0)]); ad(1227, "IronWindowWall_Glass", "iron_window_glass", "companion", lod=SEE); ad(1227, "IronWindowWall_Sash", "iron_sash", "companion", lod=SEE)
ad(1228, "DoorwayWall_Sliding_4m", "door_slide", parts=[("DoorwayWall_SlidingLeaf", (DD["x0"] - .03 - .55, -.064, DD["z1"] + .147), 0)]); ad(1228, "DoorwayWall_SlidingLeaf", "slide_leaf", "companion")
ad(1229, "GablePanel_Loft_4m", "gable_full", parts=[("GablePanel_LoftDoor", (1.604, -.010, .052), -60)]); ad(1229, "GablePanel_LoftDoor", "loft_leaf", "companion")
ad(1230, "AngledCorner_BayWindow", "corner_bay", parts=[("AngledCorner_BayGlass", O3, 0), ("AngledCorner_BayFloor", O3, 0)]); ad(1230, "AngledCorner_BayGlass", "corner_bay_glass", "companion", lod=SEE); ad(1230, "AngledCorner_BayFloor", "corner_bay_floor", "companion")
ad(1231, "EaveExtension_Veranda_4m", "eave_veranda"); ad(1231, "RoofPanel_Skylight_4m", "roof_sky", "companion", lod=SEE)
ad(1232, "RidgeJoint_Lantern_4m", "ridge_lantern", lod=SEE)
ad(1233, "StairModule_Wide_2m", "stair_wide"); ad(1233, "StairModule_WideBase", "stair_base", "companion")
ad(1234, "BalconyModule_Gallery_4m", "gallery", parts=[("BalconyModule_GalleryEnd", O3, 0), ("BalconyModule_GalleryPost", (4., -GD + .16, -3.), 0)]); ad(1234, "BalconyModule_GalleryEnd", "gallery_end", "companion"); ad(1234, "BalconyModule_GalleryPost", "gallery_post", "companion")
ad(1235, "FenceSection_Wattle_4m", "fence_wattle")
ad(1236, "PerimeterWall_Railing_4m", "wall_rail")
ad(1237, "SettlementGate_Truss_8m", "gate_truss")
ad(1238, "WorkspaceBay_Hall_8m", "hall_bay", parts=[("WorkspaceBay_CraneTrolley", (3.1, 2., HZ + .315 - .215), 0), ("WorkspaceBay_HallVerge", O3, 0), ("WorkspaceBay_HallVerge", (8., 4., 0), 180)]); ad(1238, "WorkspaceBay_HallVerge", "hall_verge", "companion"); ad(1238, "WorkspaceBay_CraneTrolley", "hall_trolley", "companion")
ad(1239, "CartShed_4m", "cart_shed")
ad(1240, "LookoutDeck_Roofed_4m", "lookout_roof")
def _parts(obj):
    """Copies of the moving parts at their place on the fixed part, for the pictures only."""
    import bpy, math; from mathutils import Matrix, Euler
    out = []; by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}
    for d, p, y in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Euler([math.radians(q) for q in (y if isinstance(y, tuple) else (0, 0, y))]).to_matrix().to_4x4(); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of a front show it with its panes, leaves and flaps in place."""
    import bpy
    fp, cu = core.frame_preview, core.closeup
    def preview(objs, path, **k): c = _parts(objs[0]); fp(list(objs) + c, path, **k); [bpy.data.objects.remove(o) for o in c]
    def close(obj, path, **k):
        c = _parts(obj)
        if c:                                              # one joined copy, because closeup() shows a single object
            q = obj.copy(); q.data = obj.data.copy(); bpy.context.scene.collection.objects.link(q)
            for o in c: o.data = o.data.copy()
            bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in [q] + c]; bpy.context.view_layer.objects.active = q; bpy.ops.object.join(); q.data.update(); cu(q, path, **k); bpy.data.objects.remove(q)
        else: cu(obj, path, **k)
    core.frame_preview, core.closeup = preview, close
def main():
    _with_parts(); _sr = core.setup_render; core.setup_render = lambda w=960, h=600, samples=24, threads=2: _sr(w, h, samples, threads); return B.run()
if __name__ == "__main__": main()
