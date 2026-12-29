#!/usr/bin/env python3
"""ORRA-0521..0540 and ORRA-1021..1040 - Bellmouth roofs, rainwater goods, balconies, galleries and outside stairs: narrow (V2) and wide (V3) versions.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 521,1021 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
Fits the row houses of Batch_019 (0507: 3 x 9.5 m, 1007: 7 x 8 m) and the kit of Batch_008 (38 degree roofs, 0.30 m walls, 3 m storeys). Moving parts are separate
meshes with the origin on the hinge, axle or slide line; PARTS below lists where they sit on the fixed part.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from nw_base import *
for _m in ("nw_roofs", "nw_decks", "nw_rain", "nw_top", "nw_galleries", "nw_stairs"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
CAT = "Roofs, galleries and structure"
SEE = "Nanite off, 2 automatic LODs: the glass is see-through (UNREAL_IMPORT.md, 4c)"
PARTS = {}                                                 # fixed mesh -> [(moving or added mesh, position, yaw in degrees)] for previews and scenes
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_020", "Roofs, rainwater goods, balconies, galleries and stairs: narrow and wide", __file__)
def add(num, desc, name, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, name, CAT, globals()[fn], role=role, priority="P1_Map_Core" if num <= 1000 else "P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
add(521, "ClayGableRoof_SteepBay", "Clay tile gable roof", "steep_bay")
add(521, "ClayGableRoof_SteepGable", "Clay tile gable roof", "steep_gable", role="companion")
add(521, "ClayGableRoof_KneeWall3x9", "Clay tile gable roof", "steep_ring", role="companion")
add(522, "SeamMetalRoof_BracketCanopy", "Weathered standing-seam metal roof", "canopy_seam")
add(523, "ShallowHipRoof_Pavilion4x4", "Shallow hipped roof", "pavilion")
add(524, "SawtoothRoof_NarrowBay2m5", "Sawtooth workshop roof", "saw_narrow")
add(524, "SawtoothRoof_NarrowEndEave", "Sawtooth workshop roof", "saw_narrow_end", role="companion")
add(525, "FlatParapetRoof_TerraceHood", "Flat parapet roof", "terrace_narrow", parts=[("FlatParapetRoof_HoodDoor", (HDX + .062, HOOD[3] + .012, .175), 0)])
add(525, "FlatParapetRoof_HoodDoor", "Flat parapet roof", "hood_door", role="companion")
add(526, "CurvedSlateRoof_PointedBay2m", "Curved slate roof", "curved_narrow")
add(526, "CurvedSlateRoof_PointedGable", "Curved slate roof", "curved_narrow_end", role="companion")
add(527, "RidgeCap_NarrowComb2m", "Ridge cap modular strip", "ridge_narrow")
add(527, "RidgeCap_NarrowSpike", "Ridge cap modular strip", "ridge_narrow_end", role="companion")
add(528, "RainGutter_TimberTrough2m", "Rain gutter straight section", "trough_straight")
add(528, "RainGutter_TroughOutlet", "Rain gutter straight section", "trough_outlet", role="companion")
add(528, "RainGutter_TroughStop", "Rain gutter straight section", "trough_stop", role="companion")
add(529, "RainGutter_TroughOutsideCorner", "Rain gutter corner section", "trough_corner_out")
add(529, "RainGutter_TroughInsideCorner", "Rain gutter corner section", "trough_corner_in", role="companion")
add(530, "Downspout_SquareLeadShoe", "Downspout with drain shoe", "sq_shoe")
add(530, "Downspout_SquareNeck", "Downspout with drain shoe", "sq_neck", role="companion")
add(530, "Downspout_SquarePipe3m", "Downspout with drain shoe", "sq_pipe3", role="companion")
add(531, "TimberTruss_KingPost5m", "Timber roof truss", "king_truss")
add(532, "RoofLantern_Hexagon", "Raised roof lantern skylight", "hex_lantern")
add(533, "ChimneyStack_SlimBrick", "Masonry chimney stack", "slim_chimney")
add(534, "RoofCowl_RoundNeck", "Ventilated roof cowling", "neck_cowl", parts=[("RoofCowl_ElbowHood", (0, 0, NKZ), 35)])
add(534, "RoofCowl_ElbowHood", "Ventilated roof cowling", "elbow_hood", role="companion")
add(535, "TimberBalcony_NarrowBoarded", "Cantilevered wooden balcony", "balcony_narrow")
add(536, "StoneCorbelBalcony_BowFront", "Stone corbel balcony", "balcony_bow")
add(537, "TimberGallery_NarrowBay2m5", "Shaded timber gallery module", "gallery_narrow")
add(537, "TimberGallery_NarrowEnd", "Shaded timber gallery module", "gallery_narrow_end", role="companion")
add(538, "GalleryScreen_FoldingLeaf", "Louvered gallery screen", "fold_inner", parts=[("GalleryScreen_FoldingOuterLeaf", (.552, 0, 0), 28)])
add(538, "GalleryScreen_FoldingOuterLeaf", "Louvered gallery screen", "fold_outer", role="companion")
add(539, "TimberStair_Winding", "Exterior timber staircase", "stair_spiral")
add(540, "StoneStair_WallTreads", "Exterior stone staircase", "stair_treads")
add(1021, "ClayGableRoof_ShedDormer7m", "Clay tile gable roof", "wide_dormer_bay")
add(1021, "ClayGableRoof_KneeWall7x8", "Clay tile gable roof", "wide_ring", role="companion")
add(1022, "SeamMetalRoof_ClearSpan6m", "Weathered standing-seam metal roof", "seam_wide")
add(1022, "SeamMetalRoof_ClearSpanEnd", "Weathered standing-seam metal roof", "seam_wide_end", role="companion")
add(1023, "ShallowHipRoof_GabletEnd10m", "Shallow hipped roof", "gablet_end")
add(1023, "ShallowHipRoof_GabletMid5m", "Shallow hipped roof", "gablet_mid", role="companion")
add(1024, "SawtoothRoof_WideBay6m", "Sawtooth workshop roof", "saw_wide")
add(1024, "SawtoothRoof_WideEndEave", "Sawtooth workshop roof", "saw_wide_end", role="companion")
add(1025, "FlatParapetRoof_TerracePergola", "Flat parapet roof", "terrace_wide")
add(1026, "CurvedSlateRoof_SegmentBay5m", "Curved slate roof", "curved_wide")
add(1026, "CurvedSlateRoof_SegmentGable", "Curved slate roof", "curved_wide_end", role="companion")
add(1027, "RidgeCap_VentRidge3m", "Ridge cap modular strip", "ridge_vent")
add(1027, "RidgeCap_VentEndCap", "Ridge cap modular strip", "ridge_vent_end", role="companion")
add(1028, "RainGutter_LeadBox3m", "Rain gutter straight section", "box_straight")
add(1028, "RainGutter_BoxOutlet", "Rain gutter straight section", "box_outlet", role="companion")
add(1028, "RainGutter_BoxStop", "Rain gutter straight section", "box_stop", role="companion")
add(1029, "RainGutter_BoxOutsideCorner", "Rain gutter corner section", "box_corner_out")
add(1029, "RainGutter_BoxInsideCorner", "Rain gutter corner section", "box_corner_in", role="companion")
add(1030, "Downspout_CastBootDrain", "Downspout with drain shoe", "cast_shoe")
add(1030, "Downspout_HopperHead", "Downspout with drain shoe", "cast_hopper", role="companion")
add(1030, "Downspout_CastPipe3m", "Downspout with drain shoe", "cast_pipe3", role="companion")
add(1031, "TimberTruss_RodTied12m", "Timber roof truss", "rod_truss")
add(1032, "RoofLantern_Monitor2x4", "Raised roof lantern skylight", "monitor")
add(1033, "ChimneyStack_PartyWallSix", "Masonry chimney stack", "slab_chimney")
add(1034, "RoofCowl_RidgeVent", "Ventilated roof cowling", "long_vent")
add(1035, "TimberBalcony_Wide5m", "Cantilevered wooden balcony", "balcony_wide")
add(1036, "StoneCorbelBalcony_Balustrade", "Stone corbel balcony", "balcony_balustrade")
add(1037, "TimberGallery_WideBay5m", "Shaded timber gallery module", "gallery_wide")
add(1037, "TimberGallery_WideEnd", "Shaded timber gallery module", "gallery_wide_end", role="companion")
add(1038, "GalleryScreen_SlidingTrack", "Louvered gallery screen", "slide_track", parts=[("GalleryScreen_SlidingLeaf", (.55, LY, 0), 0)])
add(1038, "GalleryScreen_SlidingLeaf", "Louvered gallery screen", "slide_leaf", role="companion")
add(1039, "TimberStair_DoubleFlight", "Exterior timber staircase", "stair_double")
add(1040, "StoneStair_BroadLanding", "Exterior stone staircase", "stair_broad")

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
