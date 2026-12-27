#!/usr/bin/env python3
"""ORRA-1581..1600, 2081..2100 and 2581..2600 - Bellmouth harbour in three conditions: worn by tide and damp (V4), old with visible repairs (V5), calm inlets (V6).

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 1581,2081 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
Harbour datum of ORRA-0081..0100: z = 0 quay, high water -0.9, mean water -1.6, low water -2.4. Floating pieces have z = 0 at the waterline.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from hc_base import *
for _m in ("hc_quay", "hc_access", "hc_boats", "hc_houses", "hc_marks"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
CAT = "Harbor and coastal structures"
PARTS = {}                                                 # fixed mesh -> [(added mesh, position, yaw in degrees)] for previews and scenes
class HarbourBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = HarbourBatch("Batch_046", "Harbor and coastal structures: tide-worn, repaired and inlet versions", __file__)
NAMES = ["Modular timber wharf deck", "Cut-stone quay wall", "Weathered mooring post", "Iron mooring ring assembly", "Timber bollard", "Harbor access gangway", "Harbor service staircase", "Small floating pontoon", "Stone slipway ramp", "Wooden boat cradle",
         "Covered net-drying rack", "Hand-powered cargo winch", "Harbor crane lattice frame", "Harbor storage shed module", "Ferry waiting shelter", "Harbor navigation marker", "Pier safety railing", "Wave-battered breakwater segment", "Coastal observation platform", "Fish-cleaning station"]
def add(num, desc, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, NAMES[(num - 81) % 500], CAT, globals()[fn], role=role, priority="P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
C = "companion"
# V4: tidal or damp abrasion
add(1581, "WharfDeck_HalfTideLanding", "half_tide_deck")
add(1582, "QuayWall_Scoured4m", "quay_scoured")
add(1583, "MooringPost_TideNecked", "post_necked")
add(1584, "MooringRing_RopeWornEdge", "ring_ropeworn")
add(1585, "TimberBollard_SaltSplit", "bollard_split")
add(1586, "Gangway_TidalGrating", "gangway_tidal")
add(1587, "ServiceStair_WornWallSteps", "stair_wallsteps")
add(1588, "FloatingPontoon_IronTanks", "pontoon_tanks")
add(1589, "SlipwayRamp_WashedOut", "slip_washed")
add(1590, "BoatCradle_ScrubbingGrid", "scrubbing_grid")
add(1591, "NetDryingRack_WindScreen", "rack_screen")
add(1592, "CargoWinch_HoodedCrab", "winch_hooded")
add(1593, "CraneLatticeFrame_SheerLegs", "sheer_legs")
add(1594, "StorageShed_PiledStore", "shed_piled")
add(1595, "FerryShelter_SprayWall", "shelter_spray")
add(1596, "NavigationMarker_TideStaff", "tide_staff")
add(1597, "PierRailing_StoneChain", "rail_chain")
add(1598, "BreakwaterSegment_Slumped", "breakwater_slumped")
add(1599, "ObservationPlatform_RockLedge", "platform_rock")
add(1600, "FishCleaningStation_TideBasins", "fish_basins")
# V5: older repaired structure with visible replacements
add(2081, "WharfDeck_Patched4m", "deck_patched", parts=[("WharfDeck_SplicedBent", (2, -1, 0), 90), ("WharfDeck_SplicedBent", (2, -3, 0), 90)])
add(2081, "WharfDeck_SplicedBent", "bent_spliced", C)
add(2082, "QuayWall_BrickPatched4m", "quay_repaired")
add(2083, "MooringPost_ScarfedHead", "post_scarfed")
add(2084, "MooringRing_CrampedStone", "ring_replaced")
add(2085, "TimberBollard_IronSleeve", "bollard_sleeved")
add(2086, "Gangway_TrussRodRepair", "gangway_trussed")
add(2087, "ServiceStair_TimberOverStone", "stair_overbuilt")
add(2088, "FloatingPontoon_OddFloats", "pontoon_odd")
add(2089, "SlipwayRamp_Relaid", "slip_relaid")
add(2090, "BoatCradle_KeelBlocksShores", "keel_blocks")
add(2091, "NetDryingRack_OldSpars", "rack_spars")
add(2092, "CargoWinch_RebuiltFrame", "winch_rebuilt")
add(2093, "CraneLatticeFrame_TimberDerrick", "derrick")
add(2094, "StorageShed_MixedRepairs", "shed_mixed")
add(2095, "FerryShelter_OldWheelhouse", "shelter_wheelhouse")
add(2096, "NavigationMarker_ShipsMast", "marker_mast")
add(2097, "PierRailing_MixedLengths", "rail_mixed")
add(2098, "BreakwaterSegment_CribRepair", "breakwater_crib")
add(2099, "ObservationPlatform_OldPier", "platform_pier")
add(2100, "FishCleaningStation_HatchTable", "fish_hatch")
# V6: sheltered inlet placement
add(2581, "WharfDeck_InletLanding", "deck_inlet")
add(2582, "QuayWall_DryStoneBank4m", "bank_drystone")
add(2583, "MooringPost_PaintedInlet", "post_painted")
add(2584, "MooringRing_StandingStone", "ring_standing")
add(2585, "TimberBollard_SeatStump", "bollard_stump")
add(2586, "Gangway_CamberedBridge", "gangway_camber")
add(2587, "ServiceStair_WaterSteps", "stair_water")
add(2588, "FloatingPontoon_RowboatDock", "pontoon_dock")
add(2589, "SlipwayRamp_LogRollers", "slip_rollers")
add(2590, "BoatCradle_TwoTierRack", "boat_rack")
add(2591, "NetDryingRack_LeanTo", "rack_leanto")
add(2592, "CargoWinch_PostWinch", "winch_post")
add(2593, "CraneLatticeFrame_SlipGantry", "gantry")
add(2594, "StorageShed_Boathouse", "boathouse")
add(2595, "FerryShelter_CallPavilion", "shelter_pavilion")
add(2596, "NavigationMarker_InletLantern", "marker_lantern")
add(2597, "PierRailing_BenchRail", "rail_bench")
add(2598, "BreakwaterSegment_LogBoom", "log_boom")
add(2599, "ObservationPlatform_ReedLookout", "platform_reed")
add(2600, "FishCleaningStation_GabledSink", "fish_gabled")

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
