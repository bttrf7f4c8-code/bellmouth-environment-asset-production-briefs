#!/usr/bin/env python3
"""ORRA-0061..0080 and 0221..0240 - Bellmouth shopfronts, facade details and the settlement construction kit (V1).

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 61,73 --previews
Fits the town architecture of Batch_005 (4 m bays, 3 m storeys, 0.30 m walls) and the roofs, doors and windows of Batch_008. Moving parts are separate meshes with the
origin on the hinge or slide line; PARTS lists where they sit on the fixed part. Panes of shop windows are separate meshes at the origin of their front.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit_shop import *
for _m in ("kit_fronts_a", "kit_fronts_b", "kit_facade", "kit_build_a", "kit_build_b"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"import {_m}; globals().update({{k: v for k, v in vars({_m}).items() if not k.startswith('__')}})")
SHOPS, BUILD = "Commerce and facade detail", "Player settlement construction kit"
PARTS = {}                                                 # fixed mesh -> [(moving or added mesh, position, yaw or (x, y, z) angles in degrees)] for previews and scenes
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_018", "Shopfronts, facade details and settlement construction kit", __file__)
SEAL = {"SailMerchant_Front", "SailMerchant_DoorLeaf", "ProvisionsStore_Front", "ProvisionsStore_DoorLeft", "ProvisionsStore_DoorRight", "BakerWindow_Hatch", "Apothecary_Front", "Apothecary_DoorLeaf", "Tailor_Front", "Tailor_DoorLeaf", "FishStall_Front", "FishStall_Flap",
        "TeaHouse_Front", "TeaHouse_Screen", "ToolKiosk_Flap", "CarpenterShop_LeftFirst", "CarpenterShop_LeftSecond", "CarpenterShop_RightFirst", "CarpenterShop_RightSecond", "CoopCounter_Body", "VendorBooth_Hooped", "DisplayShelf_Case", "HalfWall_2m", "WindowWall_2m", "DoorwayWall_2m"}      # joints of these get tongues (kit_shop.seal)
def add(num, desc, name, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    fn = sealed(globals()[fn]) if desc in SEAL else globals()[fn]
    B.add(num, desc, name, SHOPS if num <= 80 else BUILD, fn, role=role, priority="P2_Settlement_Detail" if num <= 80 else "P1_Map_Core", **kw)
    if parts: PARTS[desc] = list(parts)
O3 = (0, 0, 0)
add(61, "SailMerchant_Front", "Sailcloth merchant storefront", "sail_front", parts=[("SailMerchant_Glass", O3, 0), ("SailMerchant_DoorLeaf", (SD["x0"] + .002, SD["set"] - .006, 0), 0)])
add(61, "SailMerchant_Glass", "Sailcloth merchant storefront", "sail_glass", role="companion", lod=SEE)
add(61, "SailMerchant_DoorLeaf", "Sailcloth merchant storefront", "sail_leaf", role="companion", lod=SEE)
add(62, "ProvisionsStore_Front", "Provisions store facade", "prov_front", parts=[("ProvisionsStore_Glass", O3, 0), ("ProvisionsStore_DoorLeft", (PC[0] + .002, .994, 0), 0), ("ProvisionsStore_DoorRight", (L4 - PC[0] - .002, .994, 0), 0)])
add(62, "ProvisionsStore_Glass", "Provisions store facade", "prov_glass", role="companion", lod=SEE)
add(62, "ProvisionsStore_DoorLeft", "Provisions store facade", "prov_left", role="companion", lod=SEE)
add(62, "ProvisionsStore_DoorRight", "Provisions store facade", "prov_right", role="companion", lod=SEE)
_bx = (-.26 + .03 + BW / 2 - WPL - .055) / 2
add(63, "BakerWindow_Hatch", "Baker's serving window", "baker_window", lod=SEE, parts=[("BakerWindow_Sash", (_bx, .129, .024), 0)])
add(63, "BakerWindow_Sash", "Baker's serving window", "baker_sash", role="companion", lod=SEE)
add(64, "Apothecary_Front", "Apothecary storefront", "apo_front", parts=[("Apothecary_Glass", O3, 0), ("Apothecary_DoorLeaf", (2.587, .094, 0), 0)])
add(64, "Apothecary_Glass", "Apothecary storefront", "apo_glass", role="companion", lod=SEE)
add(64, "Apothecary_DoorLeaf", "Apothecary storefront", "apo_leaf", role="companion")
add(65, "Tailor_Front", "Tailoring storefront", "tail_front", parts=[("Tailor_Glass", O3, 0), ("Tailor_DoorLeaf", (TX[1][0] + .002, .069, 0), 0)])
add(65, "Tailor_Glass", "Tailoring storefront", "tail_glass", role="companion", lod=SEE)
add(65, "Tailor_DoorLeaf", "Tailoring storefront", "tail_leaf", role="companion", lod=SEE)
add(66, "FishStall_Front", "Fish stall facade", "fish_front", parts=[("FishStall_Flap", (x, -.030, FHZ), (-96, 0, 0)) for x in _ffx()] + [("FishStall_FlapStay", (x, .0094, 1.5283), (46, 0, 0)) for x in _fsx()])
add(66, "FishStall_Flap", "Fish stall facade", "fish_flap", role="companion")
add(66, "FishStall_FlapStay", "Fish stall facade", "fish_stay", role="companion")
add(67, "TeaHouse_Front", "Tea house frontage", "tea_front", parts=[("TeaHouse_Screen", (1.65 - .30, .232, 0), 0), ("TeaHouse_Screen", (2.35, .232, 0), 0)])
add(67, "TeaHouse_Screen", "Tea house frontage", "tea_screen", role="companion", lod=SEE)
add(68, "PotteryShop_Front", "Pottery shop frontage", "pottery_front")
add(69, "ToolKiosk_Body", "Tool repair kiosk exterior", "kiosk", parts=[("ToolKiosk_Flap", (0, -.010, KO[3] + .002), (-100, 0, 0)), ("ToolKiosk_FlapStay", (-.675, .0457, KO[2] + .4206), (50.8, 0, 0)), ("ToolKiosk_FlapStay", (.675, .0457, KO[2] + .4206), (50.8, 0, 0))])
add(69, "ToolKiosk_Flap", "Tool repair kiosk exterior", "kiosk_flap", role="companion")
add(69, "ToolKiosk_FlapStay", "Tool repair kiosk exterior", "kiosk_stay", role="companion")
add(70, "CarpenterShop_Front", "Carpenter storefront", "carp_front", parts=fold_parts(62, 1) + fold_parts(0, -1))
for _n, _f in (("LeftFirst", "carp_la"), ("LeftSecond", "carp_lb"), ("RightFirst", "carp_ra"), ("RightSecond", "carp_rb")): add(70, "CarpenterShop_" + _n, "Carpenter storefront", _f, role="companion")
add(71, "CoopCounter_Body", "Cooperative supply counter", "counter", parts=[("CoopCounter_Flap", (GXF + .004, .360, GZ), 0)])
add(71, "CoopCounter_Flap", "Cooperative supply counter", "counter_flap", role="companion")
add(72, "VendorBooth_Hooped", "Covered street vendor booth", "booth")
add(73, "RetractAwning_Box", "Retractable canvas awning", "awn_box", parts=[("RetractAwning_Arms", (0, *RP), (62, 0, 0)), ("RetractAwning_ClothOut", O3, 0), ("RetractAwning_Valance", (0, *RBAR), 0)])
add(73, "RetractAwning_Arms", "Retractable canvas awning", "awn_arms", role="companion")
add(73, "RetractAwning_ClothOut", "Retractable canvas awning", "awn_cloth", role="companion")
add(73, "RetractAwning_Valance", "Retractable canvas awning", "awn_valance", role="companion")
add(74, "StripedAwning_Dome", "Fixed striped awning", "dome")
add(75, "SignBracket_Timber", "Timber shop sign bracket", "sign_bracket", parts=[("SignBracket_Board", (0, -.72, .800), 0)])
add(75, "SignBracket_Board", "Timber shop sign bracket", "sign_board", role="companion")
add(76, "StonePilaster_Mid", "Stone storefront pilaster", "pilaster")
add(76, "StonePilaster_Corner", "Stone storefront pilaster", "pilaster_corner", role="companion")
add(77, "TileBorder_1m", "Decorative glazed tile border", "border")
add(77, "TileBorder_Corner", "Decorative glazed tile border", "border_corner", role="companion")
add(77, "TileBorder_End", "Decorative glazed tile border", "border_end", role="companion")
add(78, "NumberPlaque_Relief", "Recessed ceramic number plaque", "plaque")
add(78, "NumberPlaque_Blank", "Recessed ceramic number plaque", "plaque_blank", role="companion")
add(79, "DisplayShelf_Case", "Display shelf behind glass", "showcase", parts=[("DisplayShelf_Goods", O3, 0), ("DisplayShelf_Door", (-VW / 2 + WPL + .055 + .003 - .002, .078, WPT + .063), 0)])
add(79, "DisplayShelf_Door", "Display shelf behind glass", "showcase_door", role="companion", lod=SEE)
add(79, "DisplayShelf_Goods", "Display shelf behind glass", "showcase_goods", role="companion")
add(80, "ShiftIndicator_Box", "Night-shift shutter indicator", "indicator", parts=[("ShiftIndicator_Blind", (0, -.0735, -.078), 0)])
add(80, "ShiftIndicator_Blind", "Night-shift shutter indicator", "indicator_blind", role="companion")
SHUT = [((.742, -.044, SHZ), -.48), ((1.258, -.044, SHZ), .48)]; WS = [("WindowWall_SlideShutter", SHUT[0][0], 0), ("WindowWall_SlideShutter", (1.258 + .48, -.044, SHZ), 0)]      # closed place and way of each shutter; the picture shows one open
add(221, "FloorPanel_2m", "2m square timber floor panel", "floor_panel")
add(221, "FloorPanel_Footing", "2m square timber floor panel", "footing", role="companion")
add(222, "FoundationTile_4m", "4m square stone foundation tile", "foundation")
add(223, "FoundationRamp_2m", "Sloped wooden foundation ramp", "ramp")
add(224, "HalfWall_2m", "Half-height timber wall", "half_wall")
add(225, "FullWall_2m", "Full-height timber wall", "full_wall")
add(225, "CornerPost_3m", "Full-height timber wall", "corner_post", role="companion")
add(225, "CornerPost_1m5", "Full-height timber wall", "corner_post_half", role="companion")
add(226, "StoneWall_2m", "Full-height stone wall", "stone_wall")
add(226, "StoneWall_CornerPier", "Full-height stone wall", "corner_pier", role="companion")
add(227, "WindowWall_2m", "Windowed timber wall", "window_wall", parts=WS)
add(227, "WindowWall_SlideShutter", "Windowed timber wall", "slide_shutter", role="companion")
add(228, "DoorwayWall_2m", "Doorway timber wall", "door_wall", parts=[("DoorwayWall_LowerLeaf", (DLX, -.0465, .02), 0), ("DoorwayWall_UpperLeaf", (DLX, -.0465, 1.13), -75)])
add(228, "DoorwayWall_LowerLeaf", "Doorway timber wall", "half_low", role="companion")
add(228, "DoorwayWall_UpperLeaf", "Doorway timber wall", "half_top", role="companion")
add(229, "GablePanel_2m", "Triangular timber gable panel", "gable")
add(230, "AngledCorner_Wall", "Angled wall corner module", "angled", parts=[("AngledCorner_Floor", O3, 0)])
add(230, "AngledCorner_Floor", "Angled wall corner module", "angled_floor", role="companion")
add(231, "EaveExtension_2m", "Roof eave extension", "eave")
add(231, "RoofPanel_2m", "Roof eave extension", "roof_panel", role="companion")
add(231, "RoofVerge_Left", "Roof eave extension", "verge", role="companion")
add(231, "RoofVerge_Right", "Roof eave extension", "verge_r", role="companion")
add(231, "RoofVerge_LeftEave", "Roof eave extension", "verge_eave", role="companion")
add(231, "RoofVerge_RightEave", "Roof eave extension", "verge_eave_r", role="companion")
add(232, "RidgeJoint_2m", "Roof ridge modular joint", "ridge_joint")
add(232, "RidgeJoint_End", "Roof ridge modular joint", "ridge_end", role="companion")
add(233, "StairModule_2m", "Snap-aligned stair module", "stair_module", parts=[("StairModule_Rail", O3, 0)])
add(233, "StairModule_Rail", "Snap-aligned stair module", "stair_rail", role="companion")
add(233, "StairModule_Landing", "Snap-aligned stair module", "landing", role="companion")
add(234, "BalconyModule_2m", "Balcony floor module", "balcony", parts=[("BalconyModule_EndRail", O3, 0)])
add(234, "BalconyModule_EndRail", "Balcony floor module", "balcony_end", role="companion")
add(235, "FenceSection_2m", "Timber fence section", "fence", parts=[("FenceSection_EndPost", (2., 0, 0), 0)])
add(235, "FenceSection_EndPost", "Timber fence section", "fence_end", role="companion")
add(236, "PerimeterWall_2m", "Stone perimeter wall section", "yard_wall")
add(236, "PerimeterWall_EndPier", "Stone perimeter wall section", "yard_pier", role="companion")
add(237, "SettlementGate_4m", "Open settlement gate frame", "gate")
add(238, "WorkspaceBay_4m", "Covered exterior workspace bay", "workbay")
add(239, "LeanToStore_2m", "Storage lean-to shelter", "store", parts=[("LeanToStore_Side", O3, 0), ("LeanToStore_Firewood", (1.0, -.40, .147), 0)])
add(239, "LeanToStore_Side", "Storage lean-to shelter", "store_side", role="companion")
add(239, "LeanToStore_Firewood", "Storage lean-to shelter", "firewood", role="companion")
add(240, "LookoutDeck_2m", "Small freestanding lookout deck", "lookout")
add(240, "LookoutDeck_StairTrestle", "Small freestanding lookout deck", "trestle", role="companion")
add(240, "LookoutDeck_Ladder", "Small freestanding lookout deck", "ladder", role="companion")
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
# Delivered before orra_settle.py was used here. They have no faces in one plane that anybody sees, so they stay exactly as they are.
AS_BUILT = ("BakerWindow_Hatch", "FishStall_Front", "TeaHouse_Screen", "CoopCounter_Body", "RetractAwning_Valance", "StonePilaster_Corner", "TileBorder_1m", "TileBorder_Corner", "TileBorder_End", "ShiftIndicator_Box", "FoundationTile_4m", "WindowWall_SlideShutter",
            "DoorwayWall_LowerLeaf", "DoorwayWall_UpperLeaf", "AngledCorner_Floor", "EaveExtension_2m", "RoofVerge_Left", "SettlementGate_4m")
def main():
    for it in B.items: it["as_built"] = it["desc"] in AS_BUILT
    import cut_caps; cut_caps.wrap(B, ("ProvisionsStore_Front", "CarpenterShop_Front"))          # closed end faces at the two sides of the facade
    _with_parts(); _sr = core.setup_render; core.setup_render = lambda w=960, h=600, samples=24, threads=2: _sr(w, h, samples, threads); return B.run()
if __name__ == "__main__": main()
