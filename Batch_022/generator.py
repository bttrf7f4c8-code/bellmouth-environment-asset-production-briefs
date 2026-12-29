#!/usr/bin/env python3
"""ORRA-0541..0560 (V2, narrow bays) and ORRA-1041..1060 (V3, wide openings with an altered frame) - Bellmouth doors, windows, shutters and glazing.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 541,1043 --previews
Fits the openings of the town houses in Batch_005 and Batch_019 and of tools/A_building_generator (walls 0.30 m thick, outer face y = 0). Moving parts are separate meshes with
the origin on the hinge or slide line; PARTS lists where they sit on the fixed part.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit_openings import *
for _m in ("kit_doors_a", "kit_doors_b", "kit_windows_a", "kit_windows_b", "kit_fittings"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"import {_m}; globals().update({{k: v for k, v in vars({_m}).items() if not k.startswith('__')}})")
CAT = "Doors, windows and glazing"
PARTS = {}                                                 # fixed mesh -> [(moving part, position, yaw or (x, y, z) angles in degrees)] for previews and scenes
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_022", "Doors, windows, shutters and glazing for narrow and wide openings", __file__)
SEAL = set()
def add(num, desc, name, fn, role="primary", parts=(), **kw):
    fn = sealed(globals()[fn]) if desc in SEAL else globals()[fn]
    B.add(num, desc, name, CAT, fn, role=role, priority="P1_Map_Core" if num < 1000 else "P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
O3 = (0, 0, 0); Q = -SET                                   # Q: a door frame stands 0.10 m behind the wall face
# ---------------------------------------------------------------- V2, narrow bays
add(541, "PivotDoor_Stops", "Single plank cottage door", "pivot_frame", parts=[("PivotDoor_Leaf", (PDX, PDY, .006), 0), ("PivotDoor_SpeakSlide", (PDX + SPK["u0"] - .012, PDY, .006 + SPK["v0"] - .010), 0)])
add(541, "PivotDoor_Leaf", "Single plank cottage door", "pivot_leaf", role="companion")
add(541, "PivotDoor_SpeakSlide", "Single plank cottage door", "speak_slide", role="companion")
add(542, "IronWarehouseDoor_Frame", "Double timber warehouse doors", "iron_frame", parts=[("IronWarehouseDoor_LeafWide", (-IWX, SET - .010, .010), 0), ("IronWarehouseDoor_LeafNarrow", (IWX, SET - .010, .010), 0)])
add(542, "IronWarehouseDoor_LeafWide", "Double timber warehouse doors", "iron_wide", role="companion")
add(542, "IronWarehouseDoor_LeafNarrow", "Double timber warehouse doors", "iron_narrow", role="companion")
add(543, "FrenchDoor_ArchedFrame", "Arched painted town door", "french_frame", parts=[("FrenchDoor_LeafLeft", (-FDX, FDY, 0), 0), ("FrenchDoor_LeafRight", (FDX, FDY, 0), 0)])
add(543, "FrenchDoor_LeafLeft", "Arched painted town door", "french_left", role="companion")
add(543, "FrenchDoor_LeafRight", "Arched painted town door", "french_right", role="companion")
add(544, "FlushHatch_Rim", "Iron-bound cellar hatch", "flush_frame", parts=[("FlushHatch_Flap", (0, FHY, .004), (-78, 0, 0)), ("FlushHatch_Prop", (FHX, *FHP), (FHA, 0, 0))])
add(544, "FlushHatch_Flap", "Iron-bound cellar hatch", "flush_flap", role="companion")
add(544, "FlushHatch_Prop", "Iron-bound cellar hatch", "flush_prop", role="companion")
add(545, "TelescopeDoor_Track", "Sliding timber workshop door", "tele_track", parts=[("TelescopeDoor_Leaf", (-.940 + .40, -TSA, 0), 0), ("TelescopeDoor_Leaf", (-.025 + .40, -TSB, 0), 0)])
add(545, "TelescopeDoor_Leaf", "Sliding timber workshop door", "tele_leaf", role="companion")
add(546, "ShoulderedStoneFrame", "Recessed stone door frame", "shoulder_portal")
add(547, "FlatCarvedFrame", "Carved wood door frame", "flat_carved")
add(548, "SlideKitchenWindow_Frame", "Small shuttered kitchen window", "slide_frame", parts=[("SlideKitchenWindow_Sash", (.1565, WSET + .0365, SKZ[0]), 0), ("SlideKitchenWindow_AwningShutter", (0, *AWH), (-AWG, 0, 0))] + [("SlideKitchenWindow_Stay", (q * (SKW / 2 + .024), *AWP), (-AWQ, 0, 0)) for q in (-1, 1)])
add(548, "SlideKitchenWindow_Sash", "Small shuttered kitchen window", "slide_sash", role="companion")
add(548, "SlideKitchenWindow_AwningShutter", "Small shuttered kitchen window", "awning_shutter", role="companion")
add(548, "SlideKitchenWindow_Stay", "Small shuttered kitchen window", "awning_stay", role="companion")
add(549, "ArchedDisplayWindow", "Wide merchant display window", "arched_display", lod=SEE)
add(550, "SlimClerestory_Frame", "Tall narrow clerestory window", "slim_clere", parts=[("SlimClerestory_TurnSash", (0, WSET + .028, SCZ[0] + .0165), 35)])
add(550, "SlimClerestory_TurnSash", "Tall narrow clerestory window", "turn_sash", role="companion")
add(551, "PortLight_Ring", "Round attic window", "port_frame", parts=[("PortLight_Leaf", (PRX, WSET - .008, 0), -28)])
add(551, "PortLight_Leaf", "Round attic window", "port_leaf", role="companion")
add(552, "TallLeadedWindow", "Arched leaded window", "tall_leaded")
add(553, "BoxSashWindow_Frame", "Weathered casement window", "box_frame", parts=[("BoxSashWindow_Upper", (0, WSET + .0095, BZM - .018), 0), ("BoxSashWindow_Lower", (0, WSET + .0530, BZ0 + .001), 0)])
add(553, "BoxSashWindow_Upper", "Weathered casement window", "upper_sash", role="companion")
add(553, "BoxSashWindow_Lower", "Weathered casement window", "lower_sash", role="companion")
_fx = .45 + HGX
add(554, "FoldShutter_LeftFirst", "Open paired shutters", "fold_l1", parts=[("FoldShutter_LeftSecond", (-FSL, -FSY, 0), -8), ("FoldShutter_RightFirst", (2 * _fx, 0, 0), 0), ("FoldShutter_RightSecond", (2 * _fx + FSL, -FSY, 0), 42)] + [("FoldShutter_WallPin", (x, 0, z), 0) for x in (0, 2 * _fx) for z in (.15, FSH - .15)])
add(554, "FoldShutter_LeftSecond", "Open paired shutters", "fold_l2", role="companion")
add(554, "FoldShutter_RightFirst", "Open paired shutters", "fold_r1", role="companion")
add(554, "FoldShutter_RightSecond", "Open paired shutters", "fold_r2", role="companion")
add(554, "FoldShutter_WallPin", "Open paired shutters", "wall_pin", role="companion")
add(555, "IronShutter_Left", "Closed paired shutters", "sheet_left", parts=[("IronShutter_Right", (2 * _fx, 0, 0), 0)] + [("FoldShutter_WallPin", (x, 0, z), 0) for x in (0, 2 * _fx) for z in (.16, ISH - .16)])
add(555, "IronShutter_Right", "Closed paired shutters", "sheet_right", role="companion")
add(556, "FinBlind_Frame", "Adjustable louver blind", "fin_frame", parts=[("FinBlind_Fin", (x, VFY, VFZ[0] + .004), 38) for x in VFX] + [("FinBlind_LinkBar", (-VFR * math.sin(math.radians(38)), VFY + VFR * math.cos(math.radians(38)), VFZ[0] + .040), 0)])
add(556, "FinBlind_Fin", "Adjustable louver blind", "fin", role="companion")
add(556, "FinBlind_LinkBar", "Adjustable louver blind", "fin_link", role="companion")
add(557, "PlanterBasket", "Window sill planter ledge", "basket")
add(558, "RoofLight_Kerb", "Glass roof panel", "light_kerb", parts=[("RoofLight_Sash", (RLW / 2, RLD + RLT + .006, RLK + .010), (-24, 0, 0))])
add(558, "RoofLight_Sash", "Glass roof panel", "light_sash", role="companion", lod=SEE)
add(559, "TwistGrille", "Window iron grille", "twist_grille")
add(560, "RowTransom_Frame", "Timber transom window", "row_frame", parts=[("RowTransom_Sash", (0, WSET + .002, TR1 - .002), 0)])
add(560, "RowTransom_Sash", "Timber transom window", "row_sash", role="companion")
# ---------------------------------------------------------------- V3, wide openings
add(1041, "SideLightDoor_Frame", "Single plank cottage door", "side_frame", parts=[("SideLightDoor_Leaf", (SLX, SET - .006, 0), 0)])
add(1041, "SideLightDoor_Leaf", "Single plank cottage door", "side_leaf", role="companion")
_wk = (CDX - (WKT["u0"] + .003), SET - .010, .010 + WKT["v0"] + .004)
add(1042, "CartDoor_Frame", "Double timber warehouse doors", "cart_frame", parts=[("CartDoor_LeafLeft", (-CDX, SET - .010, .010), 0), ("CartDoor_LeafRight", (CDX, SET - .010, .010), 0), ("CartDoor_Wicket", _wk, 0)])
add(1042, "CartDoor_LeafLeft", "Double timber warehouse doors", "cart_left", role="companion")
add(1042, "CartDoor_LeafRight", "Double timber warehouse doors", "cart_right", role="companion", parts=[("CartDoor_Wicket", (-(WKT["u0"] + .003), 0, WKT["v0"] + .004), 40)])
add(1042, "CartDoor_Wicket", "Double timber warehouse doors", "cart_wicket", role="companion")
add(1043, "FanLightDoor_Frame", "Arched painted town door", "fan_frame", parts=[("FanLightDoor_Leaf", (FLX, SET - .006, 0), 0)])
add(1043, "FanLightDoor_Leaf", "Arched painted town door", "fan_leaf", role="companion")
add(1044, "BarrelHatch_Kerb", "Iron-bound cellar hatch", "barrel_kerb", parts=[("BarrelHatch_Lid", (BHG[0], 0, BHG[1]), (0, 78, 0)), ("BarrelHatch_Lid", (-BHG[0], 0, BHG[1]), 180)])
add(1044, "BarrelHatch_Lid", "Iron-bound cellar hatch", "barrel_lid", role="companion")
add(1045, "PartingDoor_Rail", "Sliding timber workshop door", "part_rail", parts=[("PartingDoor_LeafLeft", (-.002 - .35, -PTC, 0), 0), ("PartingDoor_LeafRight", (.002 + .35, -PTC, 0), 0)])
add(1045, "PartingDoor_LeafLeft", "Sliding timber workshop door", "part_left", role="companion")
add(1045, "PartingDoor_LeafRight", "Sliding timber workshop door", "part_right", role="companion")
add(1046, "SeatPortal", "Recessed stone door frame", "seat_portal")
add(1047, "PostHoodFrame", "Carved wood door frame", "post_hood")
add(1048, "OffsetKitchenWindow_Frame", "Small shuttered kitchen window", "offset_frame", parts=[("OffsetKitchenWindow_Casement", (OKA - .003, WSET + .002, 0), 0), ("OffsetKitchenWindow_ShutterLeft", (-OKW / 2 - HGX, HGY, HGZ), -172), ("OffsetKitchenWindow_ShutterRight", (OKW / 2 + HGX, HGY, HGZ), 172)])
add(1048, "OffsetKitchenWindow_Casement", "Small shuttered kitchen window", "offset_casement", role="companion")
add(1048, "OffsetKitchenWindow_ShutterLeft", "Small shuttered kitchen window", "offset_shut_left", role="companion")
add(1048, "OffsetKitchenWindow_ShutterRight", "Small shuttered kitchen window", "offset_shut_right", role="companion")
add(1049, "GlassCaseWindow", "Wide merchant display window", "glass_case", lod=SEE)
_hp = [("BroadClerestory_Vent", (q * BCX, WSET + .026, BCV[2] + .0105), (-22 if q > 0 else 0, 0, 0)) for q in (-1, 1)]
add(1050, "BroadClerestory_Frame", "Tall narrow clerestory window", "broad_clere", parts=_hp)
add(1050, "BroadClerestory_Vent", "Tall narrow clerestory window", "hopper", role="companion")
add(1051, "HalfRoundWindow_Frame", "Round attic window", "half_frame", parts=[("HalfRoundWindow_LeafLeft", (-RQP, WSET - .002, 0), 0), ("HalfRoundWindow_LeafRight", (RQP, WSET - .002, 0), 0)])
add(1051, "HalfRoundWindow_LeafLeft", "Round attic window", "half_left", role="companion")
add(1051, "HalfRoundWindow_LeafRight", "Round attic window", "half_right", role="companion")
add(1052, "SunriseLeadedWindow", "Arched leaded window", "sunrise_window")
add(1053, "TripleCasement_Frame", "Weathered casement window", "triple_frame", parts=[("TripleCasement_LeafLeft", (-TCA + .003, WSET + .002, 0), 0), ("TripleCasement_LeafRight", (TCA - .003, WSET + .002, 0), 0)])
add(1053, "TripleCasement_LeafLeft", "Weathered casement window", "triple_left", role="companion")
add(1053, "TripleCasement_LeafRight", "Weathered casement window", "triple_right", role="companion")
_wx = .70 + HGX; _sg = {"Left": 1, "Right": -1}
_fm = lambda sg: sg * (.004 + WSW) / 2
add(1054, "FlapShutter_Left", "Open paired shutters", "flap_left", parts=[("FlapShutter_PushFlap", (_fm(1), -.021, WSF[1] - .002), (-28, 0, 0))])
add(1054, "FlapShutter_Right", "Open paired shutters", "flap_right", role="companion", parts=[("FlapShutter_PushFlap", (_fm(-1), -.021, WSF[1] - .002), 0)])
add(1054, "FlapShutter_PushFlap", "Open paired shutters", "push_flap", role="companion")
add(1055, "QuarterShutter_UpperLeft", "Closed paired shutters", "quad_ul", role="companion")
add(1055, "QuarterShutter_UpperRight", "Closed paired shutters", "quad_ur", role="companion")
add(1055, "QuarterShutter_LowerLeft", "Closed paired shutters", "quad_ll", parts=[("QuarterShutter_LowerRight", (2 * _wx, 0, 0), 0), ("QuarterShutter_UpperLeft", (0, 0, DLS), 0), ("QuarterShutter_UpperRight", (2 * _wx, 0, DLS), 0)])
add(1055, "QuarterShutter_LowerRight", "Closed paired shutters", "quad_lr", role="companion")
add(1056, "SlatRoller_Head", "Adjustable louver blind", "roll_head", parts=[("SlatRoller_Down", (0, RBY, .095), 0)])
add(1056, "SlatRoller_Down", "Adjustable louver blind", "roll_down", role="companion")
add(1056, "SlatRoller_Up", "Adjustable louver blind", "roll_up", role="companion")
add(1057, "StepLedge", "Window sill planter ledge", "step_ledge")
add(1058, "GlassRoofField_Vented", "Glass roof panel", "roof_field", lod=SEE, parts=[("GlassRoofField_VentFlap", ((RFV[0] + RFV[1]) / 2, RFV[3] + .016, RFZ + .010), (-22, 0, 0))])
add(1058, "GlassRoofField_VentFlap", "Glass roof panel", "roof_vent", role="companion", lod=SEE)
add(1059, "Balconet", "Window iron grille", "balconet")
add(1060, "RayTransom_Frame", "Timber transom window", "fan_window", parts=[("RayTransom_Sash", (0, WSET + .042, float(_fan_field()[0][:, 1].min()) + .003), 0)])
add(1060, "RayTransom_Sash", "Timber transom window", "fan_sash", role="companion")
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
