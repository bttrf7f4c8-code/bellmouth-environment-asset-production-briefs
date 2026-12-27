#!/usr/bin/env python3
"""ORRA Batch_065 - Vehicles and travel scenery: in service or waiting ORRA-1901 to 1920 (V4), wet-weather coast versions ORRA-2401 to 2420 (V5), old and mended versions ORRA-2901 to 2920 (V6).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 1901,2416  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trav_base import *
import trav_wait, trav_moor, trav_halt, trav_track, trav_wet, trav_storm, trav_old, trav_worn
for m_ in (trav_wait, trav_moor, trav_halt, trav_track, trav_wet, trav_storm, trav_old, trav_worn): globals().update({k: v for k, v in vars(m_).items() if not k.startswith("_")})
B = FBatch("Batch_065", CAT + ", waiting, wet weather and repaired", __file__, grid=.5)
NAMES = ["Two-wheeled wooden handcart", "Four-wheeled freight wagon", "Farm wheelbarrow", "Compact market pushcart", "Passenger ferry exterior model", "Open fishing skiff exterior", "Covered riverboat exterior", "Harbor rowboat exterior", "Boat oar set", "Boat wooden rudder model",
         "Cargo pallet module", "Rail station platform module", "Narrow-gauge rail straight visual section", "Narrow-gauge rail curved visual section", "Rail switch visual scenery", "Station waiting pavilion", "Station timetable board", "Small rail freight carriage exterior", "Station luggage trolley", "Coastal trail waystation shelter"]
M_ = lambda s: "M_BM_" + s
FEW = {  # few material slots per mesh: small areas take a similar material that the piece already has, in this order (old > new)
    1901: "CopperBrowned>BrassAged GlazedCeramic>GlazedCream ClothStriped>AwningStriped StovePolish>CastIron",
    1904: "ClothStriped>AwningStriped StovePolish>CastIron GlazedCeramic>GlazedCream PaintSlateBlue>PaintHullGreen",
    1905: "StovePolish>TimberWeathered_Tarred",
    1907: "LampGlass>PaneGlass GlazedCeramic>GlazedCream SailTanned>PaintRedClay SailCanvas_Oiled>SailCanvas TimberWeathered>KitchenTimber",
    1912: "StovePolish>CastIron", 1913: "JointGrit>TrackBallast IronPaintGreen>CastIron BrassAged>CastIron", 1915: "JointGrit>TrackBallast BrassAged>CastIron", 2415: "JointGrit>TrackBallast",
    1916: "LampGlass>PaneGlass PaintSlateBlue>GlazedCeramic PineRaw_Seasoned>KitchenTimber PaintBoneWhite>GlazedCream IronPaintGreen>PaintHullGreen",
    1917: "StovePolish>CastIron KitchenTimber>TimberVarnished IronPaintGreen>PaintHullGreen LampGlass>PaneGlass PineRaw_Seasoned>TimberVarnished",
    1920: "RopeFibre>WillowRod BrassAged>CopperBrowned", 2401: "RopeFibre>LeatherTan StovePolish>CastIron",
    2404: "GlazedCeramic>Terracotta PineRaw_Seasoned>TimberVarnished KitchenTimber>TimberVarnished TimberWeathered_Tarred>PaintHullGreen RopeFibre>SailCanvas_Oiled LampGlass>PaneGlass",
    2405: "LampGlass>PaneGlass StovePolish>TimberWeathered_Tarred", 2407: "LampGlass>PaneGlass", 2420: "LampGlass>PaneGlass", 2417: "LampGlass>PaneGlass KitchenTimber>TimberVarnished IronPaintGreen>PaintHullGreen",
    2904: "GlazedCeramic>Terracotta GlazedCream>Terracotta WaxedCanvas>SailCanvas_Oiled SailTanned_NewPatch>SailTanned PaintHullGreen>KitchenTimber LeatherTan>RopeFibre",
    2905: "LampGlass>PaneGlass HarborCopperPatina>CopperBrowned BrassAged>CopperBrowned LeatherTan>RopeFibre WaxedCanvas>SailCanvas SailCanvas_Oiled>SailCanvas StovePolish>TimberWeathered_Tarred IronPaintGreen>CastIron KitchenTimber>TimberVarnished",
    2906: "StrawPacked>WillowRod WaxedCanvas_Tarred>TimberWeathered_Tarred HarborCopperPatina>CopperBrowned BrassAged>CopperBrowned SailTanned_NewPatch>SailTanned StovePolish>CastIron",
    2907: "Terracotta>PaintRedClay HarborCopperPatina>CopperBrowned BrassAged>CopperBrowned SailTanned_NewPatch>SailTanned WaxedCanvas>SailCanvas_Oiled KitchenTimber>TimberWeathered",
    2916: "BrassAged>CopperBrowned BasaltSett>LimestoneWeathered PaintHullGreen>PaintSlateBlue KitchenTimber>TimberWeathered",
    2917: "StovePolish>CastIron RopeFibre>TimberWeathered GlazedCream>PaintBoneWhite PaintHullGreen>IronPaintGreen",
    2918: "HarborCopperPatina>CopperBrowned BrassAged>CopperBrowned SailTanned_NewPatch>SailCanvas RopeFibre>SackJute KitchenTimber>PineRaw_Seasoned",
    2919: "CopperBrowned>BrassAged IronPaintGreen>PaintHullGreen StovePolish>CastIron",
    2920: "PaintRedClay>PaintSlateBlue LeatherTan>RopeFibre HarborCopperPatina>CopperBrowned BrassAged>CopperBrowned BasaltSett>LimestoneWeathered KitchenTimber>TimberWeathered"}
def add(num, desc, fn, role="primary", **kw):
    fn_ = globals()[fn]; few = [tuple(M_(q) for q in w.split(">")) for w in FEW.get(num, "").split()] if role == "primary" else []
    def build(seed, **k): r = fn_(seed, **k); few and fewer(r["buf"], dict(few)); return r
    B.add(num, desc, NAMES[(num - 401) % 500], CAT, build, role=role, priority="P2_Settlement_Detail", **kw)
C = "companion"
add(1901, "Handcart_MarketStand", "cart_stall")
add(1902, "FreightWagon_LowBed_RampDown", "low_wagon")
add(1903, "Wheelbarrow_WickerTub", "wicker_barrow")
add(1904, "PushCart_CopperUrn", "urn_cart")
add(1909, "OarSet_RingStand", "oar_ring")
add(1910, "Rudder_OnSheerLegs", "rudder_sheers")
add(1905, "PassengerFerry_RopeHauled", "rope_ferry")
add(1905, "PassengerFerry_RopeHauled_Ramp", "ferry_ramp", C)
add(1905, "PassengerFerry_RopeHauled_Rope6m", "ferry_rope", C)
add(1905, "PassengerFerry_RopeHauled_ShorePost", "ferry_post", C)
add(1906, "FishingSkiff_OnTrestles", "skiff_trestles")
add(1907, "Riverboat_LanternRoof", "lantern_boat")
add(1907, "Riverboat_BoardingPlank", "boarding_plank", C)
add(1908, "HarborRowboat_Ready", "rowboat_ready")
add(1908, "HarborRowboat_Davits", "davits", C)
add(1913, "RailStraight_EndStop", "rail_stop")
add(1914, "RailCurve_FootCrossing", "curve_crossing")
add(1915, "RailSwitch_BranchLamp", "switch_lamp")
add(2413, "RailStraight_CrossDrain", "rail_drain")
add(2414, "RailCurve_CheckRailGutter", "curve_gutter")
add(2415, "RailSwitch_HoodedLever", "switch_hood")
add(2913, "RailStraight_ShortRails", "rail_short")
add(2914, "RailCurve_ShoredRail", "curve_shored")
add(2915, "RailSwitch_OldStub", "switch_stub")
add(1911, "CargoPallet_CollarsJars", "pallet_collars")
add(1912, "StationPlatform_BackStair", "platform_stair")
add(1916, "StationPavilion_KioskHalf", "pavilion_kiosk")
add(1917, "StationTimetable_RollerBlinds", "timetable_blinds")
add(1918, "RailCarriage_LouvredVan", "louvre_van")
add(1918, "RailCarriage_LoadingPlate", "loading_plate", C)
add(1919, "LuggageTrolley_BrassHoops", "hoop_trolley")
add(1920, "TrailShelter_SingleMast", "mast_shelter")
add(2401, "Handcart_LiddedBox", "box_cart")
add(2402, "FreightWagon_SheetedLoad", "sheeted_wagon")
add(2403, "Wheelbarrow_IronPan", "pan_barrow")
add(2404, "PushCart_GlassCase", "case_cart")
add(2405, "PassengerFerry_StormCabin", "storm_ferry")
add(2405, "PassengerFerry_StormDoor", "storm_door", C)
add(2406, "FishingSkiff_SprayHood", "hood_skiff")
add(2407, "Riverboat_RainCurtains", "curtain_boat")
add(2408, "HarborRowboat_KeelUp", "keel_up")
add(2409, "OarRack_Roofed", "oar_rack")
add(2410, "Rudder_CopperDropBlade", "drop_rudder")
add(2411, "CargoPallet_SheetedRaised", "raised_pallet")
add(2412, "StationPlatform_WeatherWall", "platform_drain")
add(2416, "StationPavilion_RainGlass", "glass_pavilion")
add(2417, "StationTimetable_HoodedPillar", "pillar_timetable")
add(2418, "RailCarriage_SheetedWagon", "tarp_wagon")
add(2419, "LuggageTrolley_FoldingHood", "hood_trolley")
add(2420, "TrailShelter_CrossWall", "cross_shelter")
add(2901, "Handcart_SpindleSides", "spindle_cart")
add(2902, "FreightWagon_LadderSides", "ladder_wagon")
add(2903, "Wheelbarrow_MendedPlank", "mended_barrow")
add(2904, "PushCart_CrutchLeg", "crutch_stall")
add(2905, "PassengerFerry_PatchedSail", "sail_ferry")
add(2906, "FishingSkiff_OnLegs", "legged_skiff")
add(2907, "Riverboat_PatchworkTunnel", "patchwork_boat")
add(2908, "HarborRowboat_Splinted", "splint_rowboat")
add(2909, "OarSet_MendingBench", "oar_bench")
add(2910, "Rudder_RepairFrame", "framed_rudder")
add(2911, "CargoPallet_MendedStack", "pallet_stack")
add(2912, "StationPlatform_TimberInfill", "patched_platform")
add(2916, "StationPavilion_ProppedShakes", "propped_pavilion")
add(2917, "StationTimetable_OldDoor", "door_timetable")
add(2918, "RailCarriage_SlattedVan", "slatted_van")
add(2919, "LuggageTrolley_OddWheels", "odd_trolley")
add(2920, "TrailShelter_BoatRoof", "boat_shelter")
PARTS = {"PassengerFerry_RopeHauled": [("PassengerFerry_RopeHauled_Ramp", (4.58, 0, .59), (0, 6, 0)), ("PassengerFerry_RopeHauled_Ramp", (-4.58, 0, .59), (0, -65, 180))], "HarborRowboat_Davits": [("HarborRowboat_Ready", (0, -.45, .58), (0, 0, 0))],
         "RailCarriage_LouvredVan": [("RailCarriage_LoadingPlate", (0, -.60, .90), (0, 0, 0))], "Riverboat_LanternRoof": [("Riverboat_BoardingPlank", (3.62, -.690, .932), (0, 0, -90))], "PassengerFerry_StormCabin": [("PassengerFerry_StormDoor", (-4.33, .485, .922), (0, 0, -168))]}               # mesh -> loose parts shown with it in previews and scenes: position, rotation in degrees
def _parts(obj):
    import bpy
    from mathutils import Matrix, Euler
    by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}; out = []
    for d, p, a in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Euler([math.radians(q) for q in a]).to_matrix().to_4x4(); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of the ferries, the van and the davits show them with their loose parts."""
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
