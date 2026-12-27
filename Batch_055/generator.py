#!/usr/bin/env python3
"""ORRA-1721..1740, 2221..2240 and 2721..2740 - settlement construction kit: raised and sloping sites (V4), worn by the coast (V5), repaired (V6). Grid and connections of ORRA-0221..0240.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 1721,2221 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build, and those of Batch_018 and Batch_034)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kt_base import *
for _m in ("kt_slope_a", "kt_slope_b", "kt_coast_a", "kt_coast_b", "kt_mended_a", "kt_mended_b"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
CAT = "Player settlement construction kit"
PARTS = {}                                                 # fixed mesh -> [(added mesh, position, yaw in degrees)] for previews and scenes
B = Batch("Batch_055", "Settlement construction kit: sloping-site, coastal and repaired pieces", __file__)
NAMES = ["2m square timber floor panel", "4m square stone foundation tile", "Sloped wooden foundation ramp", "Half-height timber wall", "Full-height timber wall", "Full-height stone wall", "Windowed timber wall", "Doorway timber wall", "Triangular timber gable panel", "Angled wall corner module",
         "Roof eave extension", "Roof ridge modular joint", "Snap-aligned stair module", "Balcony floor module", "Timber fence section", "Stone perimeter wall section", "Open settlement gate frame", "Covered exterior workspace bay", "Storage lean-to shelter", "Small freestanding lookout deck"]
def add(num, desc, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, NAMES[(num - 221) % 500], CAT, globals()[fn], role=role, priority="P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
C = "companion"
# V4: raised floors and sloping ground
add(1721, "FloorPanel_PoleFoot_2m", "pole_floor", parts=[("FloorPanel_PoleStone", (1, 1, -1.5), 0)])
add(1721, "FloorPanel_PoleExtension", "pole_ext", C)
add(1721, "FloorPanel_PoleStone", "pole_stone", C)
add(1722, "FoundationTile_HillVault_4m", "vault_plinth")
add(1723, "FoundationRamp_Trestle_4m", "trestle_ramp")
add(1724, "HalfWall_SlopeBase_2m", "slope_half")
add(1725, "FullWall_HillSide_2m", "hill_wall")
add(1726, "StoneWall_Battered_2m", "battered_wall")
add(1726, "StoneWall_BatteredPier", "battered_pier", C)
add(1727, "WindowWall_HighBand_2m", "band_window")
add(1728, "DoorwayWall_HillSteps_2m", "step_door", parts=[("DoorwayWall_HillLeaf", (.452, .062, .006), 0)])
add(1728, "DoorwayWall_HillLeaf", "hill_leaf", C)
add(1729, "GablePanel_RaisedHeel_2m", "heel_gable")
add(1730, "AngledCorner_Bastion", "bastion_corner")
add(1731, "EaveExtension_LogGutter_2m", "log_eave")
add(1731, "RoofPanel_StepCheek", "step_cheek", C)
add(1732, "RidgeJoint_StepEnd_2m", "ridge_step")
add(1733, "StairModule_Terrace_2m", "terrace_stair")
add(1734, "BalconyModule_HillBridge_2m", "hill_bridge")
add(1734, "BalconyModule_HillAbutment", "hill_abutment", C)
add(1735, "FenceSection_RakedRails_2m", "raked_fence")
add(1735, "FenceSection_RakedEndPost", "raked_post", C)
add(1736, "PerimeterWall_Stepped_2m", "stepped_wall")
add(1737, "SettlementGate_HoopOnSteps_4m", "hoop_gate")
add(1738, "WorkspaceBay_StiltDeck_4m", "stilt_bay")
add(1739, "LeanToStore_TwoTier_2m", "two_tier_store", parts=[("LeanToStore_TierLeaf", (.152, -1.360, .02), 0)])
add(1739, "LeanToStore_TierLeaf", "tier_leaf", C)
add(1740, "LookoutDeck_HillCantilever", "cantilever_deck")
# V5: worn by the coast
add(2221, "FloorPanel_SpacedDeck_2m", "spaced_deck")
add(2222, "FoundationTile_SeaPlinth_4m", "sea_plinth")
add(2223, "FoundationRamp_BoatSkids_2m", "boat_ramp", parts=[("FoundationRamp_SkidRoller", (1, -1.0, -.25), 0)])
add(2223, "FoundationRamp_SkidRoller", "skid_roller", C)
add(2224, "HalfWall_BoatPlank_2m", "clinker_half")
add(2225, "FullWall_SilverShingle_2m", "shingle_wall")
add(2226, "StoneWall_SeaCobble_2m", "cobble_wall")
add(2226, "StoneWall_SeaCobblePier", "cobble_pier", C)
add(2227, "WindowWall_StormShutter_2m", "storm_window", parts=[("WindowWall_StormFlap", (1, -.052, 2.262), 0)])
add(2227, "WindowWall_StormFlap", "storm_flap", C)
add(2228, "DoorwayWall_FloodBoard_2m", "flood_door", parts=[("DoorwayWall_FloodBoards", (1, 0, 0), 0)])
add(2228, "DoorwayWall_FloodBoards", "flood_boards", C)
add(2229, "GablePanel_LouvreEye_2m", "eye_gable")
add(2230, "AngledCorner_WindFacets", "wind_corner")
add(2230, "AngledCorner_WindFloor", "wind_floor", C)
add(2231, "EaveExtension_StoneWeights_2m", "weighted_eave")
add(2232, "RidgeJoint_RopeNet_2m", "rope_ridge")
add(2233, "StairModule_RopeRail", "rope_stair")
add(2234, "BalconyModule_NetLoft_2m", "net_balcony")
add(2235, "FenceSection_SandFence_2m", "sand_fence")
add(2236, "PerimeterWall_SeaWall_2m", "sea_wall")
add(2237, "SettlementGate_ShipRibs_4m", "rib_gate")
add(2238, "WorkspaceBay_SailRoof_4m", "sail_bay")
add(2239, "LeanToStore_HalfBoat_2m", "half_boat")
add(2240, "LookoutDeck_MastTop", "mast_top")
# V6: repaired
add(2721, "FloorPanel_Patched_2m", "patched_floor")
add(2722, "FoundationTile_Underpinned_4m", "underpinned")
add(2723, "FoundationRamp_IronTracks_2m", "track_ramp")
add(2724, "HalfWall_OldDoors_2m", "door_half")
add(2725, "FullWall_ScarfedFeet_2m", "scarfed_wall")
add(2726, "StoneWall_BrickRepair_2m", "stitched_wall")
add(2727, "WindowWall_TwoSashes_2m", "two_sash")
add(2728, "DoorwayWall_ClosedCartDoor_2m", "cart_door", parts=[("DoorwayWall_PatchedLeaf", (.452, .062, .006), 0)])
add(2728, "DoorwayWall_PatchedLeaf", "patched_leaf", C)
add(2729, "GablePanel_StrappedRafter_2m", "strapped_gable")
add(2730, "AngledCorner_GuardStone", "guard_corner")
add(2731, "EaveExtension_SplicedTails_2m", "spliced_eave")
add(2732, "RidgeJoint_CopperWrap_2m", "wrapped_ridge")
add(2733, "StairModule_NewNosings", "nosed_stair")
add(2734, "BalconyModule_IronBrackets_2m", "bracket_balcony")
add(2735, "FenceSection_Mended_2m", "mended_fence")
add(2736, "PerimeterWall_Rebuilt_2m", "rebuilt_yard")
add(2737, "SettlementGate_StonePier_4m", "pier_gate")
add(2738, "WorkspaceBay_PatchedRoof_4m", "patched_bay")
add(2739, "LeanToStore_OldSashes_2m", "sash_store")
add(2740, "LookoutDeck_SplicedLegs", "spliced_deck")
def _parts(obj):
    """Copies of the moving parts at their place on the fixed part, for the pictures only."""
    import bpy, math; from mathutils import Matrix
    out = []; by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}
    for d, p, y in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z"); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of a fixed part show it with its moving parts in place."""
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
def main(): return B.run()
if __name__ == "__main__":
    _with_parts(); _sr = core.setup_render; core.setup_render = lambda w=960, h=600, samples=24, threads=2: _sr(w, h, samples, threads); objs = main()
