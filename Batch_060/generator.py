#!/usr/bin/env python3
"""ORRA Batch_060 - Farms, orchards and gardens: crops in use ORRA-1701 to 1720 (V4), wet-weather versions ORRA-2201 to 2220 (V5), harvested and repaired versions ORRA-2701 to 2720 (V6).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 1701,2216  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import agri_use, agri_wet, agri_done
from agri_base import *
for m_ in (agri_use, agri_wet, agri_done): globals().update({k: v for k, v in vars(m_).items() if not k.startswith("_")})
B = FBatch("Batch_060", CAT + ", in use, wet weather and harvested", __file__, grid=.5)
NAMES = ["Raised timber vegetable bed", "Raised stone herb bed", "Long furrowed field strip", "Harvested stubble field patch", "Mature grain row", "Young grain row", "Leafy vegetable row", "Climbing bean trellis", "Berry cane row", "Orchard support stake",
         "Primitive irrigation channel", "Watering trough garden", "Low orchard fence", "Woven field fence", "Farm field gate", "Small seedling greenhouse", "Compost bin module", "Farm tool shelter", "Fruit harvest basket", "Stacked hay bales"]
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 201) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
C = "companion"
add(1701, "LogCribBed_SquashRamp", "crib_bed")
add(1702, "LavenderWall_Curve45", "lavender_curve")
add(1702, "LavenderWall_Straight2m", "lavender_wall", C)
add(1703, "RidgeStrip_PotatoBloom", "potato_strip")
add(1704, "GrainEdge_ScytheSwath", "scythe_edge")
add(1705, "MaizeRow_RipeCobs", "maize_row")
add(1706, "YoungGrain_WheelHoe", "wheel_hoe")
add(1706, "YoungGrain_KneeHighPair", "knee_grain", C)
add(1707, "KaleRow_TallStems", "kale_row")
add(1708, "BeanStrings_HighMasts", "bean_strings")
add(1709, "BerryCage_Netted", "berry_cage")
add(1710, "PearBough_ForkedProps", "propped_pear")
add(1711, "BoardChannel_ThreeShutters", "shutter_channel")
add(1711, "BoardChannel_ThreeShutters_Water", "shutter_water", C)
add(1712, "IronTank_CanRail", "can_rail")
add(1713, "RailFence_StepStile", "step_stile")
add(1713, "RailFence_Plain2m", "rail_fence", C)
add(1714, "LivingWillow_Lattice", "willow_lattice")
add(1715, "PoleGate_Posts", "pole_gate")
add(1715, "PoleGate_Pole", "gate_pole", C)
add(1716, "SeedHouse_Octagon", "octagon_house")
add(1716, "SeedHouse_Octagon_DoorLeaf", "octagon_leaf", C)
add(1717, "CompostDrum_Trestle", "compost_drum")
add(1718, "FieldHut_OnWheels", "wheel_hut")
add(1719, "BackBasket_Pears", "back_basket")
add(1720, "HaySledge_RopedLoad", "hay_sledge")
add(2201, "PlankBed_RainHood", "rain_bed")
add(2202, "HerbFan_PebbleSplash", "herb_fan")
add(2203, "RidgeStrip_StandingWater", "wet_strip")
add(2203, "RidgeStrip_StandingWater_Water", "wet_strip_water", C)
add(2204, "StubblePatch_StrawCauseway", "straw_causeway")
add(2204, "StubblePatch_StrawCauseway_Water", "causeway_water", C)
add(2205, "GrainRow_StormLaid", "laid_grain")
add(2206, "YoungGrain_CrownedBeds", "crowned_beds")
add(2206, "YoungGrain_CrownedBeds_Water", "crowned_water", C)
add(2207, "LettuceRow_WaxedTunnel", "waxed_tunnel")
add(2207, "LettuceRow_WaxedTunnel_End", "tunnel_end", C)
add(2208, "BeanRack_SlantedRoof", "bean_rack")
add(2209, "CaneRow_RainCanopy", "cane_canopy")
add(2209, "CaneRow_RainCanopy_End", "canopy_end", C)
add(2210, "YoungTree_StormGuys", "storm_guys")
add(2211, "RubbleChannel_Spillway", "rubble_channel")
add(2211, "RubbleChannel_Spillway_Water", "rubble_water", C)
add(2212, "RainCatcher_ShakeRoof", "rain_catcher")
add(2213, "CrossRail_StoneFeet", "cross_rail")
add(2213, "CrossRail_StoneFeet_End", "cross_end", C)
add(2214, "WattleFence_ThatchCap", "thatch_wattle")
add(2215, "SillGate_StonePosts", "sill_gate")
add(2215, "SillGate_Leaf", "sill_leaf", C)
add(2216, "SeedHouse_HalfBoarded", "boarded_house")
add(2216, "SeedHouse_HalfBoarded_DoorLeaf", "boarded_leaf", C)
add(2217, "CompostBox_SlopedLid", "lid_compost")
add(2218, "ToolShelter_TurfRoof", "turf_shelter")
add(2219, "FruitHamper_WaxedCover", "waxed_hamper")
add(2220, "BaleStack_Tarpaulin", "tarp_bales")
add(2701, "KeyholeBed_NewBoards", "keyhole_bed")
add(2702, "HerbBed_DryingRail", "drying_bed")
add(2703, "RidgeStrip_PotatoesLifted", "lifted_strip")
add(2704, "StubbleField_HalfPloughed", "ploughed_stubble")
add(2704, "StubbleField_HandPlough", "hand_plough", C)
add(2705, "GrainRow_LastSheaves", "last_sheaves")
add(2706, "YoungGrain_NettedGap", "netted_gap")
add(2707, "CabbageRow_CutHeads", "cut_cabbage")
add(2708, "BeanRail_DryBunches", "dry_beans")
add(2709, "CaneRow_PrunedFans", "pruned_canes")
add(2710, "OldTree_BoltedSplints", "splinted_tree")
add(2711, "LogFlume_BoxedRepair", "boxed_flume")
add(2711, "LogFlume_BoxedRepair_Water", "boxed_water", C)
add(2712, "TroughPlanted_NewSpout", "planted_trough")
add(2713, "ZigzagRails_NewLengths", "zigzag_rails")
add(2713, "ZigzagRails_NewLengths_End", "zigzag_end", C)
add(2714, "WattleFence_PeeledPatch", "patched_wattle")
add(2715, "BattenGate_Posts", "batten_gate")
add(2715, "BattenGate_Leaf", "batten_leaf", C)
add(2716, "PitGlass_SashesOff", "pit_glass")
add(2717, "CompostBay_SieveHeap", "sieve_bay")
add(2717, "CompostBay_Barrow", "field_barrow", C)
add(2718, "ToolStore_AFrame", "aframe_store")
add(2719, "BasketStack_Mended", "mended_baskets")
add(2720, "HayRolls_PoleBed", "hay_rolls")
O3 = (0, 0, 0)
_h = A(agri_use._oct(agri_use.OR)[0]) * .985; OCT = (float(_h[0]) + .034, float(_h[1]), .012)
PARTS = {"PoleGate_Posts": [("PoleGate_Pole", (0, 0, 1.06), O3)], "BoardChannel_ThreeShutters": [("BoardChannel_ThreeShutters_Water", O3, O3)], "RidgeStrip_StandingWater": [("RidgeStrip_StandingWater_Water", O3, O3)], "StubblePatch_StrawCauseway": [("StubblePatch_StrawCauseway_Water", O3, O3)],
         "YoungGrain_CrownedBeds": [("YoungGrain_CrownedBeds_Water", O3, O3)], "RubbleChannel_Spillway": [("RubbleChannel_Spillway_Water", O3, O3)], "LogFlume_BoxedRepair": [("LogFlume_BoxedRepair_Water", O3, O3)],
         "SeedHouse_Octagon": [("SeedHouse_Octagon_DoorLeaf", OCT, (0, 0, -68))], "SillGate_StonePosts": [("SillGate_Leaf", (0, 0, .15), (0, 0, -24))], "SeedHouse_HalfBoarded": [("SeedHouse_HalfBoarded_DoorLeaf", (agri_wet.SL - 1.018, -.045, .012), (0, 0, -80))], "BattenGate_Posts": [("BattenGate_Leaf", (.155, -.04, 0), (0, 0, -20))]}               # fixed mesh -> loose parts shown with it in previews and scenes: position, rotation in degrees
def _parts(obj):
    import bpy
    from mathutils import Matrix, Euler
    by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}; out = []
    for d, p, a in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Euler([math.radians(q) for q in a]).to_matrix().to_4x4(); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of gate posts, green houses and water channels show them with their loose parts."""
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
def main(): _with_parts(); return B.run()
if __name__ == "__main__": main()
