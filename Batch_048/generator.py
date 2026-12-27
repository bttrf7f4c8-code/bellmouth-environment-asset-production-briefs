#!/usr/bin/env python3
"""ORRA Batch_048 - Roads, stairs and bridges: wet coastal versions ORRA-1601 to 1620 (V4), hillside versions ORRA-2101 to 2120 (V5) and mended versions ORRA-2601 to 2620 (V6).
13 of these rows already have a finished model in Batch_006 or Batch_011; their new constructions here are marked role = alternate (see DONE).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 1601,2116  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from way_more import *
for m_ in ("way_wet", "way_slope", "way_mended"):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_048", CAT + ", wet, hillside and mended versions", __file__, grid=.5)
NAMES = ["Uneven cobblestone road tile", "Flat stone pedestrian path tile", "Wet setts street crossing", "Compacted gravel lane tile", "Packed earth footpath tile", "Mossy stairs path tile", "Curved curb segment", "Corner curb segment", "Curb cut accessibility ramp",
         "Roadside drainage channel", "Cast drainage grate", "Covered culvert entrance", "Low retaining wall", "Tall terraced retaining wall", "Timber boardwalk section", "Stone footbridge span", "Suspended footbridge deck", "Covered bridge entrance",
         "Switchback trail landing", "Public stair rest landing"]
DONE = {1602, 1607, 1609, 1610, 1611, 2101, 2102, 2103, 2107, 2109, 2110, 2111, 2115}          # counted before, in Batch_006 and Batch_011
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 101) % 500], CAT, globals()[fn], role="alternate" if role == "primary" and num in DONE else role, priority="P2_Map_Variation", **kw)
C = "companion"
add(1601, "SeaRoad_DiagonalGutter", "sea_road")
add(1602, "FlagWalk_PiercedSpine", "pierced_walk")
add(1603, "WetCrossing_DryTable", "dry_table")
add(1604, "GravelLane_RubbleDrain", "rubble_lane")
add(1604, "GravelLane_RubbleDrain_End", "rubble_lane", C, end=True)
add(1605, "EarthPath_FascineBank", "fascine_path")
add(1606, "WetSteps_SideRunnel", "runnel_steps")
add(1607, "KerbCurve_ScupperR3", "scupper_kerb", R=3.)
add(1607, "ScupperKerb_Straight2m", "scupper_kerb", C)
add(1608, "CornerKerb_GullyMouth", "gully_corner")
add(1609, "CurbCut_BridgedGutter", "bridged_cut")
add(1610, "VeeChannel_SiltPot", "vee_channel")
add(1610, "VeeChannel_Plain2m", "vee_channel", C, pot=False)
add(1611, "DrainGrate_DomeGully", "dome_gully")
add(1612, "Outfall_TideFlap", "tide_outfall")
add(1612, "Outfall_TideFlap_Flap", "tide_flap", C)
add(1612, "Outfall_TideFlap_Chain", "flap_chain", C)
add(1613, "SeaWall_CurledCoping", "sea_wall")
add(1613, "SeaWall_EndPier", "sea_pier", C)
add(1614, "HarbourWall_WaterStair", "water_stair")
add(1614, "HarbourWall_Plain2m", "harbour_wall", C)
add(1615, "SplashWalk_LongSlats", "splash_walk")
add(1616, "TideCauseway_ThreeMouths", "causeway")
add(1617, "ChainBridge_GratingDeck", "chain_bridge")
add(1618, "StormPorch_BarrelRoof", "storm_porch")
add(1618, "StormPorch_BarrelBay2m", "storm_bay", C)
add(1619, "Hairpin_RockGutter", "rock_hairpin")
add(1620, "HarbourStair_LandingDrain", "drain_landing")
add(2101, "BendRoad_R6_Left", "bend_road")
add(2101, "BendRoad_R6_Right", "bend_road", C, side=-1)
add(2101, "SlopeRoad_Foot2m", "slope_road", C)
add(2101, "SlopeRoad_Crest2m", "slope_road", C, crest=True)
add(2102, "LapFlags_Grade10", "lap_flags")
add(2103, "SlopeCrossing_LevelTable", "level_table")
add(2104, "SidehillLane_CutAndFill", "sidehill_lane")
add(2105, "FootPath_RootLadder", "root_ladder")
add(2106, "QuarterTurn_WindingSteps", "winding_steps")
add(2107, "KerbCurve_RisingInner", "rising_kerb")
add(2107, "KerbCurve_RisingOuter", "rising_kerb", C, outer=True)
add(2108, "CornerKerb_FanSteps", "fan_steps")
add(2108, "HighKerb_Straight2m", "high_kerb", C)
add(2108, "HighKerb_RunOut", "high_kerb", C, run=True)
add(2109, "CurbCut_AlongTheKerb", "along_kerb")
add(2110, "StepChannel_Cascade", "step_channel")
add(2111, "CrossGrate_FullWidth", "cross_grate")
add(2112, "Culvert_DropInlet", "drop_inlet")
add(2113, "RakeWall_SteppedCoping", "rake_wall")
add(2113, "RakeWall_EndPillar", "rake_pillar", C)
add(2114, "TerraceWall_ThreeBeds", "three_beds")
add(2115, "TrestleRamp_Cleated", "trestle_ramp")
add(2115, "TrestleRamp_Bent", "trestle_bent", C)
add(2116, "RampantBridge_Steps", "rampant_bridge")
add(2117, "SlopeBridge_RungDeck", "slope_bridge")
add(2118, "HillGate_SteppedRoofs", "hill_gate")
add(2118, "HillGate_Bay", "hill_bay", C)
add(2119, "Hairpin_Bastion", "bastion")
add(2120, "ForkStair_TwinFlights", "fork_stair")
add(2601, "CobbleRoad_TrenchAndPatch", "mended_cobbles")
add(2601, "CobbleRoad_LooseSetts", "sett_heap", C)
add(2602, "FlagPath_CrampedFlags", "cramped_flags")
add(2602, "FlagPath_SpareFlags", "spare_flags", C)
add(2603, "SettCrossing_FilledRails", "filled_rails")
add(2604, "GravelLane_FilledHoles", "filled_lane")
add(2605, "EarthPath_BoardedMud", "boarded_mud")
add(2606, "MendedSteps_OddTreads", "mended_steps")
add(2607, "KerbCurve_OddStonesR2", "odd_kerb")
add(2607, "KerbRun_OddStones2m", "odd_kerb", C, R=0)
add(2608, "CornerKerb_StrappedQuoin", "strapped_corner")
add(2609, "CurbCut_PlatedRamp", "plated_cut")
add(2610, "Channel_PipeSplice", "spliced_channel")
add(2611, "DrainGrate_RivetedHalf", "half_grate")
add(2612, "Culvert_ProppedArch", "propped_culvert")
add(2613, "LowWall_BrickBreach", "brick_breach")
add(2614, "TerraceWall_TiePlates", "tied_wall")
add(2614, "TerraceWall_RakingShore", "raking_shore", C)
add(2615, "Boardwalk_OddBoards", "odd_boards")
add(2615, "Boardwalk_BoardStack", "board_stack", C)
add(2616, "Footbridge_IronMiddle", "iron_middle")
add(2617, "RopeDeck_ProppedSpan", "propped_span")
add(2618, "CoveredBridge_HalfReroofed", "half_reroofed")
add(2618, "CoveredBridge_ReroofedBay2m", "half_reroofed", C, bay=True)
add(2619, "Hairpin_SlumpCrib", "slump_crib")
add(2620, "StairLanding_TimberFlight", "timber_flight")
PARTS = {"Outfall_TideFlap": [("Outfall_TideFlap_Flap", HINGE, (-14, 0, 0)), ("Outfall_TideFlap_Chain", HINGE, (0, 0, 0))]}               # fixed mesh -> loose parts shown with it in previews and scenes
def _parts(obj):
    import bpy
    from mathutils import Matrix, Euler
    by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}; out = []
    for d, p, a in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Euler([math.radians(q) for q in a]).to_matrix().to_4x4(); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of the outfall show it with its flap 14 degrees open."""
    import bpy
    fp, cu = core.frame_preview, core.closeup
    def preview(objs, path, **k): c = _parts(objs[0]); fp(list(objs) + c, path, **k); [bpy.data.objects.remove(o) for o in c]
    def close(obj, path, **k):
        c = _parts(obj)
        if not c: return cu(obj, path, **k)
        q = obj.copy(); q.data = obj.data.copy(); bpy.context.scene.collection.objects.link(q)
        for o in c: o.data = o.data.copy()
        bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in [q] + c]; bpy.context.view_layer.objects.active = q; bpy.ops.object.join(); q.data.update(); cu(q, path, **k); bpy.data.objects.remove(q)
    core.frame_preview, core.closeup = preview, close
def main():
    _with_parts(); import cut_caps; cut_caps.wrap(B, ("WetCrossing_DryTable", "GravelLane_RubbleDrain", "GravelLane_RubbleDrain_End", "CurbCut_BridgedGutter", "VeeChannel_Plain2m", "VeeChannel_SiltPot", "StormPorch_BarrelRoof", "LapFlags_Grade10", "SidehillLane_CutAndFill", "FootPath_RootLadder", "CurbCut_AlongTheKerb", "SettCrossing_FilledRails", "CoveredBridge_HalfReroofed", "StairLanding_TimberFlight"))
    return B.run()
if __name__ == "__main__": main()
