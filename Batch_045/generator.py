#!/usr/bin/env python3
"""ORRA-1521..1540, 2021..2040 and 2521..2540 - Bellmouth roofs, rainwater goods, balconies, galleries and outside stairs: courtyard (V4), salt-exposed (V5) and repaired (V6) versions.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 1521,2021 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
Same grids, pitches and connection points as Batch_008 (V1) and Batch_020 (V2, V3). Moving parts are separate meshes with the origin on the hinge, axle or slide line;
PARTS below lists where they sit on the fixed part.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cs_base import *
from yd_roofs import *
from yd_rain import *
from yd_decks import *
from st_roofs import *
from st_rain import *
from st_decks import *
from rp_roofs import *
from rp_rain import *
from rp_decks import *
CAT = "Roofs, galleries and structure"
PARTS = {}                                                 # fixed mesh -> [(moving or added mesh, position, turn about X, Y, Z in degrees)] for previews and scenes
B = Batch("Batch_045", "Roofs, rainwater goods, balconies, galleries and stairs: courtyard, salt-exposed and repaired", __file__)
def add(num, desc, name, fn, role="primary", parts=(), **kw):
    B.add(num, desc, name, CAT, globals()[fn], role=role, priority="P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
N = {k: n for k, n in zip(range(21, 41), ("Clay tile gable roof", "Weathered standing-seam metal roof", "Shallow hipped roof", "Sawtooth workshop roof", "Flat parapet roof", "Curved slate roof", "Ridge cap modular strip", "Rain gutter straight section", "Rain gutter corner section", "Downspout with drain shoe", "Timber roof truss", "Raised roof lantern skylight", "Masonry chimney stack", "Ventilated roof cowling", "Cantilevered wooden balcony", "Stone corbel balcony", "Shaded timber gallery module", "Louvered gallery screen", "Exterior timber staircase", "Exterior stone staircase"))}
def row(num, desc, fn, *more, parts=()):
    """One catalogue row: primary mesh, then companions as (description, function[, parts])."""
    nm = N[num % 100 if num % 100 > 20 else num % 100 + 20]; add(num, desc, nm, fn, parts=parts); [add(num, q[0], nm, q[1], role="companion", parts=q[2] if len(q) > 2 else ()) for q in more]
row(1521, "ClayGableRoof_YardCatslide4m", "catslide", ("ClayGableRoof_YardCatslideEnd", "catslide_end"))
row(1522, "SeamMetalRoof_YardVeranda4m", "veranda")
row(1523, "ShallowHipRoof_CloisterCorner", "cloister_corner", ("ShallowHipRoof_CloisterMid3m", "cloister_mid"))
row(1524, "SawtoothRoof_YardShed4m", "saw_yard", ("SawtoothRoof_YardShedEnd", "saw_yard_end"))
row(1525, "FlatParapetRoof_LightWell4m", "light_well")
row(1526, "CurvedSlateRoof_YardExedra", "exedra", ("CurvedSlateRoof_ExedraStraight2m", "exedra_straight"))
row(1527, "RidgeCap_YardPent2m", "pent_ridge", ("RidgeCap_YardPentEnd", "pent_ridge_end"))
row(1528, "RainGutter_YardClay2m", "clay_gutter", ("RainGutter_YardClayOutlet", "clay_outlet"), ("RainGutter_YardClayStop", "clay_stop"))
row(1529, "RainGutter_YardClayCatchCorner", "clay_corner")
row(1530, "Downspout_RainChainBasin", "rain_chain")
row(1531, "TimberTruss_YardHalfTruss4m", "half_truss")
row(1532, "RoofLantern_GreenVault", "vault")
row(1533, "ChimneyStack_YardHearth", "yard_hearth")
row(1534, "RoofCowl_LouvredCupola", "cupola", ("RoofCowl_CupolaVane", "cupola_vane"), parts=[("RoofCowl_CupolaVane", (0, 0, 1.98), (0, 0, 25))])
row(1535, "TimberBalcony_YardInnerCorner", "yard_balcony")
row(1536, "StoneCorbelBalcony_PlantedParapet", "planted_balcony")
row(1537, "TimberGallery_YardTwoStorey4m", "gallery2", ("TimberGallery_YardTwoStoreyEnd", "gallery2_end"), ("TimberGallery_YardTwoStoreyCorner", "gallery2_corner"))
row(1538, "GalleryScreen_VineTrellis", "vine_screen")
row(1539, "TimberStair_CoveredFlight", "covered_stair")
row(1540, "StoneStair_YardCornerTurn", "corner_stair")

row(2021, "ClayGableRoof_StormParapet4m", "storm_gable", ("ClayGableRoof_StormGableEnd", "storm_gable_end"))
row(2022, "SeamMetalRoof_ValleyDrain4m", "butterfly")
row(2023, "ShallowHipRoof_PolygonEnd", "poly_end")
row(2024, "SawtoothRoof_CurvedCopper4m", "saw_curved")
row(2025, "FlatParapetRoof_ScupperDeck4m", "lead_deck")
row(2026, "CurvedSlateRoof_SweptEave4m", "swept", ("CurvedSlateRoof_SweptGableEnd", "swept_end"))
row(2027, "RidgeCap_StoneSaddle2m", "stone_ridge", ("RidgeCap_StoneSaddleEnd", "stone_ridge_end"))
row(2028, "RainGutter_CastOgeeOverflow2m", "cast_gutter", ("RainGutter_CastOgeeOutlet", "cast_outlet"), ("RainGutter_CastOgeeStop", "cast_stop"))
row(2029, "RainGutter_OgeeCornerSpitter", "cast_corner")
row(2030, "Downspout_TwinYBranch", "twin_pipe")
row(2031, "TimberTruss_ScissorHoldDown8m", "scissor")
row(2032, "RoofLantern_StormDome", "storm_dome")
row(2033, "ChimneyStack_StormRound", "storm_chimney")
row(2034, "RoofCowl_HPipeStorm", "h_cowl")
row(2035, "TimberBalcony_RodHung", "rod_balcony")
row(2036, "StoneCorbelBalcony_LookoutBox", "lookout")
row(2037, "TimberGallery_StormBoarded4m", "storm_gallery", ("TimberGallery_StormBoardedEnd", "storm_gallery_end"))
row(2038, "GalleryScreen_TopHungStorm", "storm_frame", ("GalleryScreen_StormLeaf", "storm_leaf"), parts=[("GalleryScreen_StormLeaf", (0, -.066, 2.16), (-58, 0, 0))])
row(2039, "TimberStair_DogLegTower", "tower_stair")
row(2040, "StoneStair_CurvedRunnel", "curved_stair")
row(2521, "ClayGableRoof_SaggingRepair4m", "sag_bay", ("ClayGableRoof_SaggingRepairEnd", "sag_end"))
row(2522, "SeamMetalRoof_SteppedPatch4m", "step_seam")
row(2523, "ShallowHipRoof_HalfHipRepair", "half_hip")
row(2524, "SawtoothRoof_OddTeeth4m", "odd_teeth")
row(2525, "FlatParapetRoof_RebuiltCorner4m", "patched_deck", ("FlatParapetRoof_HatchLid", "hatch_lid"), parts=[("FlatParapetRoof_HatchLid", (3.512, 5.975, .415), (0, 0, 0))])
row(2526, "CurvedSlateRoof_ScarfedBow4m", "scarf_bow", ("CurvedSlateRoof_ScarfedBowEnd", "scarf_bow_end"))
row(2527, "RidgeCap_MixedRepair2m", "mixed_ridge")
row(2528, "RainGutter_SplicedPatch2m", "spliced", ("RainGutter_SplicedLogSpout", "spliced_end"))
row(2529, "RainGutter_DropBoxCorner", "drop_corner")
row(2530, "Downspout_PatchedBarrel", "barrel_pipe")
row(2531, "TimberTruss_ScarfedPropped8m", "propped_truss")
row(2532, "RoofLantern_ReclaimedSash", "old_sashes")
row(2533, "ChimneyStack_LeaningRebuilt", "lean_stack")
row(2534, "RoofCowl_HalfBarrelVent", "barrel_vent")
row(2535, "TimberBalcony_ExtendedProp", "ext_balcony")
row(2536, "StoneCorbelBalcony_BrokenSlab", "broken_balcony")
row(2537, "TimberGallery_ProppedBay4m", "propped_gallery")
row(2538, "GalleryScreen_PatchworkShutters", "patch_screen")
row(2539, "TimberStair_SplintedSteep", "splint_stair")
row(2540, "StoneStair_BridgedGap", "gap_stair")

def place(p, turn):
    """Matrix of a moving part: position and turn (degrees about X, Y, Z) on its fixed part."""
    from mathutils import Euler, Matrix
    return Matrix.Translation(p) @ Euler([math.radians(q) for q in turn]).to_matrix().to_4x4()
def _parts(obj):
    """Copies of the moving parts at their place on the fixed part, for the pictures only."""
    import bpy
    out = []; by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}
    for d, p, y in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ place(p, y); out.append(c)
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
