#!/usr/bin/env python3
"""ORRA-0021..0060 - Bellmouth roofs, galleries, stairs, doors, windows and glazing (V1).

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 41,53 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
    python fit_test.py                                     doors and windows in a wall opening, moving parts through their range
Fits the town architecture of Batch_005 (4 m bays, 3 m storeys, 0.30 m walls, 38 degree roofs). Moving parts are separate meshes with the
origin on the hinge, axle or slide line; PARTS below lists where they sit on the fixed part.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit_roofs import *
for _m in ("kit_eaves", "kit_top", "kit_galleries", "kit_doors", "kit_windows"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
ROOFS, OPENINGS = "Roofs, galleries and structure", "Doors, windows and glazing"
SEE = "Nanite off, 2 automatic LODs: the glass is see-through (UNREAL_IMPORT.md, 4c)"
PARTS = {}                                                 # fixed mesh -> [(moving or added mesh, position, yaw in degrees)] for previews and scenes
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_008", "Roofs, galleries, doors, windows and glazing", __file__)
def add(num, desc, name, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, name, ROOFS if num <= 40 else OPENINGS, globals()[fn], role=role, **kw)
    if parts: PARTS[desc] = list(parts)
add(21, "ClayGableRoof_Bay4m", "Clay tile gable roof", "clay_gable_bay")
add(21, "ClayGableRoof_GableEnd", "Clay tile gable roof", "clay_gable_end", role="companion")
add(21, "ClayGableRoof_AtticWall4x8", "Clay tile gable roof", "attic_wall", role="companion")
add(22, "SeamMetalRoof_LeanTo4m", "Weathered standing-seam metal roof", "seam_roof")
add(22, "SeamMetalRoof_EndInfill", "Weathered standing-seam metal roof", "seam_end", role="companion")
add(23, "ShallowHipRoof_End", "Shallow hipped roof", "hip_end")
add(23, "ShallowHipRoof_Mid4m", "Shallow hipped roof", "hip_mid", role="companion")
add(24, "SawtoothRoof_Bay4m", "Sawtooth workshop roof", "sawtooth")
add(24, "SawtoothRoof_VentSash", "Sawtooth workshop roof", "saw_sash", role="companion")
add(24, "SawtoothRoof_EndEave", "Sawtooth workshop roof", "saw_end", role="companion")
add(25, "FlatParapetRoof_Bay4m", "Flat parapet roof", "flat_roof")
add(25, "FlatParapetRoof_SideParapet", "Flat parapet roof", "flat_side", role="companion")
add(25, "FlatParapetRoof_LanternBay4m", "Flat parapet roof", "flat_lantern", role="companion", parts=[("RoofLantern", (LTX, LTY, .145), 0), ("RoofLantern_VentSash", (LTX + .73, LTY, .985), 0), ("RoofLantern_VentSash", (LTX - .73, LTY, .985), 180)])
add(26, "CurvedSlateRoof_Bay4m", "Curved slate roof", "curved_bay")
add(26, "CurvedSlateRoof_GableEnd", "Curved slate roof", "curved_end", role="companion")
add(27, "RidgeCap_CrestedStrip2m", "Ridge cap modular strip", "ridge_strip")
add(27, "RidgeCap_EndFinial", "Ridge cap modular strip", "ridge_finial", role="companion")
add(28, "RainGutter_Straight2m", "Rain gutter straight section", "gutter_straight")
add(28, "RainGutter_Outlet", "Rain gutter straight section", "gutter_outlet", role="companion")
add(28, "RainGutter_StopEnd", "Rain gutter straight section", "gutter_stop", role="companion")
add(29, "RainGutter_OutsideCorner", "Rain gutter corner section", "gutter_corner_out")
add(29, "RainGutter_InsideCorner", "Rain gutter corner section", "gutter_corner_in", role="companion")
add(30, "Downspout_DrainShoe", "Downspout with drain shoe", "down_shoe")
add(30, "Downspout_SwanNeck", "Downspout with drain shoe", "swan", role="companion")
add(30, "Downspout_Pipe3m", "Downspout with drain shoe", "down_pipe", role="companion")
add(31, "TimberTruss_QueenPost8m", "Timber roof truss", "queen_truss")
add(32, "RoofLantern", "Raised roof lantern skylight", "lantern", parts=[("RoofLantern_VentSash", (.73, 0, .84), 0), ("RoofLantern_VentSash", (-.73, 0, .84), 180)])
add(32, "RoofLantern_VentSash", "Raised roof lantern skylight", "lantern_sash", role="companion")
add(33, "ChimneyStack_Ridge", "Masonry chimney stack", "chimney_stack")
add(34, "RoofCowl_Base", "Ventilated roof cowling", "cowl_base", parts=[("RoofCowl_Hood", (0, 0, .98), 35)])
add(34, "RoofCowl_Hood", "Ventilated roof cowling", "cowl_hood", role="companion")
add(35, "TimberBalcony_3m", "Cantilevered wooden balcony", "balcony_timber")
add(36, "StoneCorbelBalcony", "Stone corbel balcony", "balcony_stone")
add(37, "TimberGallery_Bay4m", "Shaded timber gallery module", "gallery_bay")
add(37, "TimberGallery_End", "Shaded timber gallery module", "gallery_end", role="companion")
add(38, "GalleryScreen_Louvered", "Louvered gallery screen", "louvre_screen")
add(39, "TimberStair_QuarterTurn", "Exterior timber staircase", "stair_timber")
add(40, "StoneStair_WallFlight", "Exterior stone staircase", "stair_stone")
add(41, "PlankDoor_Frame", "Single plank cottage door", "plank_frame", parts=[("PlankDoor_Leaf", (DHX, SET + .012, .006), 0)])
add(41, "PlankDoor_Leaf", "Single plank cottage door", "plank_leaf", role="companion")
add(42, "WarehouseDoor_Frame", "Double timber warehouse doors", "ware_frame", parts=[("WarehouseDoor_LeafLeft", (-WHX, SET + .010, .008), 0), ("WarehouseDoor_LeafRight", (WHX, SET + .010, .008), 0)])
add(42, "WarehouseDoor_LeafLeft", "Double timber warehouse doors", "ware_left", role="companion")
add(42, "WarehouseDoor_LeafRight", "Double timber warehouse doors", "ware_right", role="companion")
add(43, "TownDoor_ArchedFrame", "Arched painted town door", "town_frame", parts=[("TownDoor_Leaf", (AHX, SET + .014, .006), 0)])
add(43, "TownDoor_Leaf", "Arched painted town door", "town_leaf", role="companion")
add(44, "CellarHatch_Kerb", "Iron-bound cellar hatch", "hatch_kerb", parts=[("CellarHatch_LeafLeft", hatch_hinge(-1), 0), ("CellarHatch_LeafRight", hatch_hinge(1), 0)])
add(44, "CellarHatch_LeafLeft", "Iron-bound cellar hatch", "hatch_left", role="companion")
add(44, "CellarHatch_LeafRight", "Iron-bound cellar hatch", "hatch_right", role="companion")
add(45, "SlidingDoor_Track", "Sliding timber workshop door", "slide_track", parts=[("SlidingDoor_Leaf", (0, -.067, SLZ), 0)])
add(45, "SlidingDoor_Leaf", "Sliding timber workshop door", "slide_leaf", role="companion")
add(46, "StoneDoorFrame_Recessed", "Recessed stone door frame", "stone_portal")
add(47, "CarvedDoorFrame", "Carved wood door frame", "carved_frame")
add(48, "KitchenWindow", "Small shuttered kitchen window", "kitchen_window", parts=[("KitchenWindow_ShutterLeft", (-KW / 2 - HGX, HGY, HGZ), -118), ("KitchenWindow_ShutterRight", (KW / 2 + HGX, HGY, HGZ), 118)])
add(48, "KitchenWindow_ShutterLeft", "Small shuttered kitchen window", "kshut_left", role="companion")
add(48, "KitchenWindow_ShutterRight", "Small shuttered kitchen window", "kshut_right", role="companion")
add(49, "DisplayWindow_Canted", "Wide merchant display window", "display_window", lod=SEE)
add(50, "ClerestoryWindow", "Tall narrow clerestory window", "clerestory", parts=[("ClerestoryWindow_Vent", (0, WSET + .050, CLZ), 0)])
add(50, "ClerestoryWindow_Vent", "Tall narrow clerestory window", "clere_vent", role="companion")
add(51, "RoundWindow_Frame", "Round attic window", "round_frame", parts=[("RoundWindow_Sash", (0, WSET + .028, 0), 0)])
add(51, "RoundWindow_Sash", "Round attic window", "round_sash", role="companion")
add(52, "ArchedLeadedWindow", "Arched leaded window", "leaded")
add(53, "CasementWindow_Frame", "Weathered casement window", "casement_frame", parts=[("CasementWindow_LeafLeft", (-CSA + .003, WSET + .004, CSZ + .003), 0), ("CasementWindow_LeafRight", (CSA - .003, WSET + .004, CSZ + .003), 0)])
add(53, "CasementWindow_LeafLeft", "Weathered casement window", "casement_left", role="companion")
add(53, "CasementWindow_LeafRight", "Weathered casement window", "casement_right", role="companion")
_hx = CSW / 2 + HGX
add(54, "LouveredShutter_OpenLeft", "Open paired shutters", "oshut_left", parts=[("LouveredShutter_OpenRight", (2 * _hx, 0, 0), 0), ("LouveredShutter_Holdback", (-SHW - .012, -HGY, .60), 0), ("LouveredShutter_Holdback", (2 * _hx + SHW + .012, -HGY, .60), 0)] + [("Shutter_Pintle", (x, 0, z), 0) for x in (0, 2 * _hx) for z in (.15, SHH - .15)])
add(54, "LouveredShutter_OpenRight", "Open paired shutters", "oshut_right", role="companion")
add(54, "LouveredShutter_Holdback", "Open paired shutters", "shutter_holdback", role="companion")
add(54, "Shutter_Pintle", "Open paired shutters", "shutter_pintle", role="companion")
add(55, "PlankShutter_ClosedLeft", "Closed paired shutters", "cshut_left", parts=[("PlankShutter_ClosedRight", (2 * _hx, 0, 0), 0), ("PlankShutter_Bar", (_hx, 0, .575), 0)] + [("Shutter_Pintle", (x, 0, z), 0) for x in (0, 2 * _hx) for z in (.16, SHH - .16)])
add(55, "PlankShutter_ClosedRight", "Closed paired shutters", "cshut_right", role="companion")
add(55, "PlankShutter_Bar", "Closed paired shutters", "shutter_bar", role="companion")
add(56, "LouverBlind_Frame", "Adjustable louver blind", "blind_frame", parts=[("LouverBlind_Blade", (0, BLY, z), 0) for z in BLZ] + [("LouverBlind_TiltRod", (0, *BLROD), 0)])
add(56, "LouverBlind_Blade", "Adjustable louver blind", "blind_blade", role="companion")
add(56, "LouverBlind_TiltRod", "Adjustable louver blind", "blind_rod", role="companion")
add(57, "WindowPlanterLedge", "Window sill planter ledge", "planter")
add(58, "GlassRoofPanel_1x2m", "Glass roof panel", "glass_panel", lod=SEE)
add(59, "WindowGrille_Bellied", "Window iron grille", "grille")
add(60, "TransomWindow_Frame", "Timber transom window", "transom_frame", parts=[("TransomWindow_Sash", (0, WSET + .030, TRZ), 0)])
add(60, "TransomWindow_Sash", "Timber transom window", "transom_sash", role="companion")

def _parts(obj):
    """Copies of the moving parts at their place on the fixed part, for the pictures only."""
    import bpy, math; from mathutils import Matrix
    out = []; by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}
    for d, p, y in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z"); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of a frame show it with its leaves, sashes and blades in place."""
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
if __name__ == "__main__":
    _with_parts(); _sr = core.setup_render; core.setup_render = lambda w=960, h=600, samples=24, threads=2: _sr(w, h, samples, threads); objs = B.run()
