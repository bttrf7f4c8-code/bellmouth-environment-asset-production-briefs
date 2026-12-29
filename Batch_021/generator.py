#!/usr/bin/env python3
"""ORRA-0581..0600 and ORRA-1081..1100 - Bellmouth harbour: compact shallow-water pieces for small craft (V2) and cargo-scale pieces (V3).

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 581,1081 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
Harbour datum of ORRA-0081..0100: z = 0 quay, high water -0.9, mean water -1.6, low water -2.4. Floating pieces have z = 0 at the waterline.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from harbor_base import *
for _m in ("hb_quay", "hb_access", "hb_boats", "hb_houses", "hb_marks"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
CAT = "Harbor and coastal structures"
PARTS = {}                                                 # fixed mesh -> [(added mesh, position, yaw in degrees)] for previews and scenes
class HarbourBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = HarbourBatch("Batch_021", "Harbor and coastal structures: small craft and cargo", __file__)
NAMES = ["Modular timber wharf deck", "Cut-stone quay wall", "Weathered mooring post", "Iron mooring ring assembly", "Timber bollard", "Harbor access gangway", "Harbor service staircase", "Small floating pontoon", "Stone slipway ramp", "Wooden boat cradle",
         "Covered net-drying rack", "Hand-powered cargo winch", "Harbor crane lattice frame", "Harbor storage shed module", "Ferry waiting shelter", "Harbor navigation marker", "Pier safety railing", "Wave-battered breakwater segment", "Coastal observation platform", "Fish-cleaning station"]
def add(num, desc, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, NAMES[(num - 81) % 500], CAT, globals()[fn], role=role, priority="P1_Map_Core" if num <= 1000 else "P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
C = "companion"
add(581, "WharfDeck_FingerJetty", "jetty_finger", parts=[("WharfDeck_PoleBent", (1.5, 0, 0), 0)])
add(581, "WharfDeck_PoleBent", "pole_bent", C)
add(582, "QuayWall_LowLanding", "quay_low")
add(583, "MooringPost_BoatStake", "boat_stake")
add(584, "MooringRing_TideRod", "tide_rod")
add(585, "TimberBollard_Kevel", "kevel")
add(586, "Gangway_BoardingPlank", "boarding_plank")
add(587, "ServiceStair_QuayLadder", "quay_ladder")
add(588, "FloatingPontoon_SkiffRaft", "skiff_raft")
add(589, "SlipwayRamp_HandLaunch", "hand_launch")
add(589, "SlipwayRamp_HandLaunchTidal", "hand_launch", C, tidal=True)
add(1081, "WharfDeck_CargoTrack6m", "deck_cargo", parts=[("WharfDeck_CargoBent", (1.5, 0, 0), 0), ("WharfDeck_CargoBent", (4.5, 0, 0), 0)])
add(1081, "WharfDeck_CargoBent", "cargo_bent", C)
add(1082, "QuayWall_DeepBattered6m", "quay_deep")
add(1083, "MooringPost_Dolphin", "dolphin")
add(1084, "MooringRing_ChainPocket", "chain_ring")
add(1085, "TimberBollard_TwinBitts", "twin_bitts")
add(1086, "Gangway_CargoBridge12m", "cargo_bridge")
add(1087, "ServiceStair_GrandLanding6m", "grand_landing")
add(1088, "FloatingPontoon_CargoFloat", "cargo_float")
add(1089, "SlipwayRamp_RailIncline", "rail_incline")
add(1089, "SlipwayRamp_RailInclineTidal", "rail_incline", C, tidal=True)
add(590, "BoatCradle_LaunchTrolley", "trolley")
add(591, "NetDryingRack_TwoPost", "net_post_small")
add(592, "CargoWinch_LogWindlass", "windlass")
add(593, "CraneLatticeFrame_DavitJib", "davit_jib", parts=[("CraneLatticeFrame_DavitFoot", (0, 0, 0), 0)])
add(593, "CraneLatticeFrame_DavitFoot", "davit_foot", C)
add(1090, "BoatCradle_RailCarriage", "rail_carriage")
add(1091, "NetDryingRack_DryingHall", "drying_hall")
add(1092, "CargoWinch_QuayCapstan", "capstan")
add(1093, "CraneLatticeFrame_Pedestal", "pedestal", C)
add(1093, "CraneLatticeFrame_QuayJib", "quay_jib", parts=[("CraneLatticeFrame_Pedestal", (0, 0, 0), 0)])
add(594, "StorageShed_TackleStore", "tackle_store")
add(595, "FerryShelter_WindHood", "wind_hood")
add(600, "FishCleaningStation_FoldingBoard", "fish_board")
add(1094, "StorageShed_TransitBay", "transit_shed", parts=[("StorageShed_TransitDoor", (2.52, -.02, 0), 0)])
add(1094, "StorageShed_TransitDoor", "shed_door", C)
add(1094, "StorageShed_TransitEnd", "shed_end", C)
add(1095, "FerryShelter_IronHall", "waiting_hall")
add(1100, "FishCleaningStation_CoveredRow", "fish_hall")
add(596, "NavigationMarker_WithyPerch", "withy_perch")
add(597, "PierRailing_RopeStanchion", "rope_rail")
add(598, "BreakwaterSegment_TimberGroyne", "groyne")
add(599, "ObservationPlatform_CrowsNest", "crows_nest")
add(1096, "NavigationMarker_BeaconTower", "beacon_tower")
add(1097, "PierRailing_PipeRail3m", "pipe_rail")
add(1097, "PierRailing_CargoGate", "cargo_gate", C)
add(1098, "BreakwaterSegment_Mole8m", "mole")
add(1099, "ObservationPlatform_StoneDrum", "drum_platform")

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
