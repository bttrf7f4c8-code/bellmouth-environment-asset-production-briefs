#!/usr/bin/env python3
"""ORRA-1541..1560 (V4, sheltered courtyard), ORRA-2041..2060 (V5, coast-facing) and ORRA-2541..2560 (V6, repaired legacy) - Bellmouth doors, windows, shutters and glazing.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 1541,2043 --previews
Fits walls 0.30 m thick with the outer face at y = 0 (Batch_005, 019, 044 and tools/A_building_generator). Moving parts are separate meshes with the origin on the hinge or
slide line; PARTS lists where they sit on the fixed part.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit_openings import *
for _m in ("kit_court_fittings", "kit_coast_doors", "kit_coast_windows", "kit_mended_doors", "kit_mended_windows"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"import {_m}; globals().update({{k: v for k, v in vars({_m}).items() if not k.startswith('__')}})")
CAT = "Doors, windows and glazing"
PARTS = {}                                                 # fixed mesh -> [(moving part, position, yaw or (x, y, z) angles in degrees)] for previews and scenes
B = Batch("Batch_047", "Doors, windows, shutters and glazing for courtyards, for the coast and with old repairs", __file__)
NAMES = ("Single plank cottage door", "Double timber warehouse doors", "Arched painted town door", "Iron-bound cellar hatch", "Sliding timber workshop door", "Recessed stone door frame", "Carved wood door frame", "Small shuttered kitchen window", "Wide merchant display window", "Tall narrow clerestory window",
         "Round attic window", "Arched leaded window", "Weathered casement window", "Open paired shutters", "Closed paired shutters", "Adjustable louver blind", "Window sill planter ledge", "Glass roof panel", "Window iron grille", "Timber transom window")
def add(num, desc, fn, parts=(), **kw):
    """The first mesh of a number is the primary one, every other one a companion. Only the name of the part function is given, so that a missing kit file is noticed at once."""
    role = "companion" if any(i["num"] == num for i in B.items) else "primary"; B.add(num, desc, NAMES[(num - 1) % 500 - 40], CAT, globals()[fn], role=role, priority="P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
# ---------------------------------------------------------------- V4, sheltered courtyard
add(1541, "CourtDoor_Frame", "court_frame", [("CourtDoor_LowerLeaf", (CX, SET - .006, 0), 0), ("CourtDoor_UpperLeaf", (CX, SET - .006, CZ), -58)])
add(1541, "CourtDoor_LowerLeaf", "court_low"); add(1541, "CourtDoor_UpperLeaf", "court_high")
add(1542, "SlattedYardDoor_Frame", "yard_frame", [("SlattedYardDoor_LeafLeft", (-YX, SET - .006, 0), 0), ("SlattedYardDoor_LeafRight", (YX, SET - .006, 0), 0)])
add(1542, "SlattedYardDoor_LeafLeft", "yard_left"); add(1542, "SlattedYardDoor_LeafRight", "yard_right")
add(1543, "TiledArchDoor_Frame", "tiled_frame", [("TiledArchDoor_Leaf", (AX, AY, 0), 0)]); add(1543, "TiledArchDoor_Leaf", "tiled_leaf")
add(1544, "BenchHatch_Box", "bench_box", [("BenchHatch_Lid", (-HL / 4, HY - .006, HZ), 0), ("BenchHatch_Lid", (HL / 4, HY - .006, HZ), (-60, 0, 0))]); add(1544, "BenchHatch_Lid", "bench_lid")
_gx = GI - GLW / 2
add(1545, "GlazedSlidingDoor_Frame", "screen_frame", [("GlazedSlidingDoor_Leaf", (-_gx + .42, GYA, .013), 0), ("GlazedSlidingDoor_Leaf", (_gx, GYB, .013), 0)]); add(1545, "GlazedSlidingDoor_Leaf", "screen_leaf", lod=SEE)
add(1546, "NichePortal", "niche_portal"); add(1547, "TrellisFrame", "trellis_frame")
add(1548, "ServingWindow_Frame", "serve_frame", [("ServingWindow_Counter", (0, -.050, -.032), 0), ("ServingWindow_ShutterLeft", (-KW / 2 - HGX, HGY, KZ), -168), ("ServingWindow_ShutterRight", (KW / 2 + HGX, HGY, KZ), 168)])
add(1548, "ServingWindow_Counter", "serve_counter"); add(1548, "ServingWindow_ShutterLeft", "serve_left"); add(1548, "ServingWindow_ShutterRight", "serve_right")
add(1549, "FoldingShopWindow_Frame", "folding_frame", [("FoldingShopWindow_FirstLeaf", (-FWI + .003, .046, FWZ[0] + .004), -72), ("FoldingShopWindow_SecondLeaf", (-FWI + .003 + (FWL + .001) * math.cos(math.radians(72)) + (.012 + FWT) * math.sin(math.radians(72)), .046 - (FWL + .001) * math.sin(math.radians(72)) + (.012 + FWT) * math.cos(math.radians(72)), FWZ[0] + .004), 72)], lod=SEE)
add(1549, "FoldingShopWindow_FirstLeaf", "folding_first", lod=SEE); add(1549, "FoldingShopWindow_SecondLeaf", "folding_second", lod=SEE)
add(1550, "LatticeClerestory", "lattice_clere"); add(1551, "PetalWindow", "petal_window"); add(1552, "BranchLeadedWindow", "branch_leaded")
add(1553, "InwardCasement_Frame", "inward_frame", [("InwardCasement_LeafLeft", (-IA + .003, .197, IZ[0] + .004), 0), ("InwardCasement_LeafRight", (IA - .003, .197, IZ[0] + .004), 0)]); add(1553, "InwardCasement_LeafLeft", "inward_left"); add(1553, "InwardCasement_LeafRight", "inward_right")
_vx = VW + 2 * HGX
add(1554, "ArchedLouverPair_Left", "arch_shut_left", [("ArchedLouverPair_Right", (_vx, 0, 0), 0)]); add(1554, "ArchedLouverPair_Right", "arch_shut_right"); add(1554, "ArchedLouverPair_LeafCatch", "leaf_catch")
add(1555, "PiercedShutter_Left", "pierced_left", [("PiercedShutter_Right", (PW + 2 * HGX, 0, 0), 0)]); add(1555, "PiercedShutter_Right", "pierced_right")
_ja = math.radians(JA); _jy, _jz = -.046 - .910 * math.sin(_ja), JH - .012 - .910 * math.cos(_ja); _jp = -math.degrees(math.atan2(-.043 - _jy, _jz - .300))
add(1556, "PushOutLouver_Head", "push_head", [("PushOutLouver_Screen", (0, -.046, JH - .012), (-JA, 0, 0))] + [("PushOutLouver_Prop", (q * (JW / 2 + .031), -.043, .300), (-_jp, 0, 0)) for q in (-1, 1)]); add(1556, "PushOutLouver_Screen", "push_screen"); add(1556, "PushOutLouver_Prop", "push_prop")
add(1557, "TileTroughLedge", "tile_trough")
add(1558, "RoofLantern_Body", "lantern_roof", [("RoofLantern_Flap", tuple(P3((np.array([0, -NL / 2, NE + .040]), np.stack([(1., 0, 0), (0, math.cos(NP), math.sin(NP)), (0, -math.sin(NP), math.cos(NP))], 1)), 0, .392, .035)), (-32, 0, 0))], lod=SEE); add(1558, "RoofLantern_Flap", "lantern_flap", lod=SEE)
add(1559, "ClimberGrille", "vine_grille"); add(1560, "FretTransom_Frame", "fret_frame", [("FretTransom_TurnPanel", (0, WSET + .036, (FZ0 + FZ1) / 2), 32)]); add(1560, "FretTransom_TurnPanel", "fret_panel")
# ---------------------------------------------------------------- V5, walls that face the water
add(2041, "StormDoor_Frame", "storm_frame", [("StormDoor_Leaf", (EX, SET - .006, 0), 0)]); add(2041, "StormDoor_Leaf", "storm_leaf")
_fb = [("SeaGateDoors_FloodBoard", (0, -.037, .012 + FBH * i), 0) for i in range(3)]
add(2042, "SeaGateDoors_Frame", "gate_frame", [("SeaGateDoors_LeafLeft", (-SX, SET - .006, 0), 0), ("SeaGateDoors_LeafRight", (SX, SET - .006, 0), 0), ("SeaGateDoors_Bar", (0, SET + ST_ + .036, SBZ), 0)] + _fb)
add(2042, "SeaGateDoors_LeafLeft", "gate_left"); add(2042, "SeaGateDoors_LeafRight", "gate_right"); add(2042, "SeaGateDoors_FloodBoard", "flood_board"); add(2042, "SeaGateDoors_Bar", "drop_bar")
add(2043, "SprayArchDoor_Frame", "spray_frame", [("SprayArchDoor_Leaf", (OX, SET - .006, 0), 0)]); add(2043, "SprayArchDoor_Leaf", "spray_leaf")
add(2044, "BattenedHatch_Coaming", "coaming", [("BattenedHatch_Cover", (QX / 2, 0, QZ - .040), 0), ("BattenedHatch_Cover", (-QX - .52, .10, .150), (0, -74, 0))]); add(2044, "BattenedHatch_Cover", "hatch_board"); add(2044, "BattenedHatch_Tarpaulin", "tarpaulin")
add(2045, "ClinkerSlider_Track", "slider_track", [("ClinkerSlider_Leaf", (.36, -NY, 0), 0)]); add(2045, "ClinkerSlider_Leaf", "slider_leaf")
add(2046, "SaltWornPortal", "worn_portal"); add(2047, "RopeCarvedFrame", "rope_frame")
add(2048, "HauledShutter_Window", "haul_frame", [("HauledShutter_Leaf", (0, RY, .62), 0)]); add(2048, "HauledShutter_Leaf", "haul_shutter")
add(2049, "StormBoardShop_Window", "stormshop_frame", [("StormBoardShop_Board", (0, -.050, UZ), 0), ("StormBoardShop_Board", (0, -.050, UZ + UBH), 0), ("StormBoardShop_Bar", (0, -.124, UBH * 1.5 + .010), 0)], lod=SEE); add(2049, "StormBoardShop_Board", "storm_board"); add(2049, "StormBoardShop_Bar", "storm_bar")
add(2050, "FinnedClerestory", "fin_clere"); add(2051, "DeadlightWindow_Ring", "deadlight_ring", [("DeadlightWindow_Lid", (YHX, YHY, 0), -118)], lod=SEE); add(2051, "DeadlightWindow_Lid", "deadlight_lid"); add(2052, "GuardedLeadedWindow", "guarded_leaded")
add(2053, "StormCasement_Window", "stormcase_frame", [("StormCasement_StormSash", (0, -.040, ZH + .045), 0)]); add(2053, "StormCasement_StormSash", "storm_sash", lod=SEE)
_mx = MW + 2 * HGX
add(2054, "StormShutterPair_Left", "storm_shut_left", [("StormShutterPair_Right", (_mx, 0, 0), 0)]); add(2054, "StormShutterPair_Right", "storm_shut_right"); add(2054, "StormShutterPair_WindHook", "wind_hook")
_ix = IBW + 2 * HGX
add(2055, "BarredShutter_Left", "barred_left", [("BarredShutter_Right", (_ix, 0, 0), 0), ("BarredShutter_Bar", (_ix / 2, -.023 - .019, IBZ), 0)]); add(2055, "BarredShutter_Right", "barred_right"); add(2055, "BarredShutter_Bar", "shutter_bar")
_ca = math.radians(42); _cx = CUA - .006 - .16
add(2056, "CopperLouver_Frame", "copper_louvre", [("CopperLouver_Blade", (0, CUY, CUZ0 + CUP * (k + .5)), (-42, 0, 0)) for k in range(CUN)] + [("CopperLouver_Link", (_cx, CUY + CUR * math.cos(_ca), CUZ0 + CUP * .5 - CUR * math.sin(_ca)), 0)]); add(2056, "CopperLouver_Blade", "copper_blade"); add(2056, "CopperLouver_Link", "copper_link")
add(2057, "WindbreakLedge", "windbreak_ledge"); add(2058, "StormGlassPanel", "storm_glass", lod=SEE); add(2059, "BasketGrille", "basket_grille")
add(2060, "HoodedTransom_Frame", "storm_transom", [("HoodedTransom_Flap", (0, WSET + .010, THZ[0] + .018), (-18, 0, 0))]); add(2060, "HoodedTransom_Flap", "transom_flap")

# ---- V6: repaired legacy frames with matching hardware
add(2541, "PatchedPlankDoor_Frame", "patched_frame", [("PatchedPlankDoor_Leaf", (VDX, SET - .006, 0), -24)]); add(2541, "PatchedPlankDoor_Leaf", "patched_leaf")
add(2542, "MendedWarehouseDoor_Frame", "ware_frame", [("MendedWarehouseDoor_LeafLeft", (-WDX, SET - .006, 0), 0), ("MendedWarehouseDoor_LeafRight", (WDX, SET - .006, 0), 0)]); add(2542, "MendedWarehouseDoor_LeafLeft", "ware_left"); add(2542, "MendedWarehouseDoor_LeafRight", "ware_right")
add(2543, "RestoredArchDoor_Frame", "restored_frame", [("RestoredArchDoor_Leaf", (RDX, RDY, 0), 0)]); add(2543, "RestoredArchDoor_Leaf", "restored_leaf", lod=SEE)
add(2544, "ReboardedHatch_Kerb", "hatch_kerb", [("ReboardedHatch_LeafLeft", KHP(-1), (KDEG, -62, 0, 'YXZ')), ("ReboardedHatch_LeafRight", KHP(1), (KDEG, 0, 0))]); add(2544, "ReboardedHatch_LeafLeft", "hatch_left"); add(2544, "ReboardedHatch_LeafRight", "hatch_right")
add(2545, "HalfRebuiltSlider_Track", "mixed_track", [("HalfRebuiltSlider_Leaf", (.55, -JY, 0), 0)]); add(2545, "HalfRebuiltSlider_Leaf", "mixed_leaf")
add(2546, "PiecedPortal", "pieced_portal"); add(2547, "SplicedCarvedFrame", "spliced_frame")
_h = lambda A, z, y=WSET - .006: [(-A + .003, y, z + .004), (A - .003, y, z + .004)]
add(2548, "ResizedKitchenWindow_Frame", "resized_frame", [("ResizedKitchenWindow_LeafOld", _h(QKA, QKZ[0])[0], 0), ("ResizedKitchenWindow_LeafNew", _h(QKA, QKZ[0])[1], 38)]); add(2548, "ResizedKitchenWindow_LeafOld", "resized_old", lod=SEE); add(2548, "ResizedKitchenWindow_LeafNew", "resized_new", lod=SEE)
add(2549, "ReglazedDisplay", "reglazed_display"); add(2550, "SplintedClerestory", "splinted_clere"); add(2551, "SegmentedRoundWindow", "segment_round"); add(2552, "MixedLeadedWindow", "mixed_leaded")
add(2553, "MendedCasement_Frame", "mendcase_frame", [("MendedCasement_LeafOld", _h(QSA, QSZ[0])[0], -30), ("MendedCasement_LeafOther", _h(QSA, QSZ[0])[1], 0)]); add(2553, "MendedCasement_LeafOld", "mendcase_old", lod=SEE); add(2553, "MendedCasement_LeafOther", "mendcase_other", lod=SEE)
_ox = QOW + 2 * HGX; _px = QPW + 2 * HGX
add(2554, "OddShutterPair_Left", "odd_left", [("OddShutterPair_Right", (_ox, 0, 0), 0)]); add(2554, "OddShutterPair_Right", "odd_right")
add(2555, "SplintedShutterPair_Left", "splint_left", [("SplintedShutterPair_Right", (_px, 0, 0), 0), ("SplintedShutterPair_Bar", (_px / 2, -.017 - .026, QPZ + .000), 0)]); add(2555, "SplintedShutterPair_Right", "splint_right"); add(2555, "SplintedShutterPair_Bar", "wooden_bar")
add(2556, "MendedBlind_Frame", "mendblind_frame", [("MendedBlind_BladeNew" if k in QBNEW else "MendedBlind_BladeOld", (0, QBY, QBZ0 + QBP * (k + .5)), (-52 + (14 if k in (4, 11) else 0), 0, 0)) for k in range(QBN)]); add(2556, "MendedBlind_BladeOld", "mendblade_old"); add(2556, "MendedBlind_BladeNew", "mendblade_new")
add(2557, "StrappedLedge", "strapped_ledge"); add(2558, "MixedGlassPanel", "mixed_glass", lod=SEE); add(2559, "CollaredGrille", "collared_grille")
add(2560, "RehungTransom_Frame", "rehung_frame", [("RehungTransom_Sash", (0, WSET - .006, QTZ[1] - .003), (-22, 0, 0))]); add(2560, "RehungTransom_Sash", "rehung_sash", lod=SEE)
def _parts(obj):
    """Copies of the moving parts at their place on the fixed part, for the pictures only."""
    import bpy, math; from mathutils import Matrix, Euler
    out = []; by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}
    for d, p, y in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Euler([math.radians(q) for q in (y[:3] if isinstance(y, tuple) else (0, 0, y))], y[3] if isinstance(y, tuple) and len(y) > 3 else 'XYZ').to_matrix().to_4x4(); out.append(c)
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
