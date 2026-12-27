#!/usr/bin/env python3
"""ORRA-1741..1760, 2241..2260 and 2741..2760 - water, energy and town utilities: roofed for wet weather (V4), worn by the coast (V5), old with replacement parts (V6).

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 1741,2241 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from uc_base import *
for _m in ("uc_cover_a", "uc_cover_b", "uc_coast_a", "uc_coast_b", "uc_mended_a", "uc_mended_b"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
CAT = "Water, energy and town utilities"
PARTS = {}                                                 # fixed mesh -> [(added mesh, position, yaw in degrees)] for previews and scenes
B = Batch("Batch_054", "Water, energy and town utilities: roofed, coastal and repaired versions", __file__)
NAMES = ["Stone public drinking fountain", "Hand water pump housing", "Covered public well", "Cast ceramic water jar", "Large stone cistern housing", "Elevated timber water tank", "Water pipe straight section", "Water pipe elbow section", "Decorative shutoff valve housing", "Wooden rain collection barrel",
         "Simple roof catchment trough", "Small wind-driven utility rotor facade", "Wind-powered generator housing", "Solar-side collector panel frame", "Street lamp post", "Wall-mounted hooded lantern", "Utility service cabinet", "Public waste bin", "Stone storm-drain outlet", "Water treatment shed exterior"]
def add(num, desc, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, NAMES[(num - 241) % 500], CAT, globals()[fn], role=role, priority="P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
C = "companion"
# V4: covered wet-weather installation
add(1741, "AlcoveFountain_SlateHood", "alcove_fountain")
add(1742, "PumpShelter_LeanTo", "pump_shelter", parts=[("PumpShelter_Lever", (.12, .181, 1.30), 0)])
add(1742, "PumpShelter_Lever", "pump_shelter_lever", C)
add(1743, "WellHouse_HatchGable", "closed_well")
add(1744, "JarRack_TiledHood", "jar_hood")
add(1745, "CisternHouse_TapPorch", "cistern_porch")
add(1746, "WaterTower_BoardedIn", "boarded_tower")
add(1747, "CasedPipe_Straight2m", "boxed_pipe")
add(1748, "CasedPipe_Elbow90", "boxed_elbow")
add(1749, "CasedPipe_ValveKiosk", "valve_kiosk")
add(1750, "RainButt_SlattedBooth", "rain_booth")
add(1751, "CoveredGutter_LeafGuard2m", "leaf_gutter")
add(1751, "CoveredGutter_SettlingBox", "settling_box", C)
add(1752, "ShroudRotor_GableHood", "shroud_frame", parts=[("ShroudRotor_Fan", (0, -.30, 0), 0)])
add(1752, "ShroudRotor_Fan", "shroud_fan", C)
add(1753, "WindTurret_LouvredHouse", "wind_turret", parts=[("WindTurret_Drum", (0, 0, 2.552), 0)])
add(1753, "WindTurret_Drum", "turret_drum", C)
add(1754, "SunBench_GlazedLeanTo", "sun_bench")
add(1755, "CanopyLamp_TwinEave", "canopy_lamp")
add(1756, "PenticeLantern_ShingleHood", "pentice_lantern")
add(1757, "MeterAlcove_TiledPent", "meter_alcove")
add(1758, "SwingBin_CopperHood", "swing_bin", parts=[("SwingBin_Flap", (0, -.281, .998), 0)])
add(1758, "SwingBin_Flap", "swing_flap", C)
add(1759, "CulvertMouth_CoveredChannel", "culvert_mouth")
add(1760, "FilterShed_Verandah", "filter_shed")
# V5: coastal weathered installation
add(2241, "QuayFountain_WaveWornBlock", "quay_fountain")
add(2242, "QuayPump_StoneJacket", "quay_pump", parts=[("QuayPump_Lever", (0, .155, 1.46), 0)])
add(2242, "QuayPump_Lever", "quay_lever", C)
add(2243, "DuneWell_WindWall", "dune_well")
add(2244, "NettedJar_StoneCradle", "netted_jar")
add(2245, "HeadlandCistern_SlabDome", "slab_cistern")
add(2246, "QuayTank_HoseArm", "quay_tank", parts=[("QuayTank_Arm", (0, -.98, 2.62), 0)])
add(2246, "QuayTank_Arm", "hose_arm", C)
add(2247, "StavePipe_Straight2m", "stave_pipe")
add(2248, "StavePipe_ThrustBend90", "thrust_bend")
add(2249, "TideValve_Chest", "tide_valve")
add(2250, "LashedCask_CanvasFunnel", "lashed_cask")
add(2251, "DugoutGutter_2m", "dugout_gutter")
add(2251, "DugoutGutter_EndSpout", "dugout_end", C)
add(2252, "ReefedRotor_WallSpar", "reef_frame", parts=[("ReefedRotor_Sails", (0, -.62, 0), 0)])
add(2252, "ReefedRotor_Sails", "reef_sails", C)
add(2253, "DrumTurbine_StoneBase", "drum_base", parts=[("DrumTurbine_Rotor", (0, 0, 2.06), 0)])
add(2253, "DrumTurbine_Rotor", "drum_rotor", C)
add(2254, "SaltGlassFrame_StoneWeights", "salt_frame")
add(2255, "QuayLamp_FenderPost", "quay_lamp")
add(2256, "LeeLantern_WindShield", "lee_lantern")
add(2257, "QuaySwitchChest_OnPiers", "switch_chest")
add(2258, "NetBin_StoneFoot", "net_bin")
add(2259, "SeaOutfall_FlapGate", "sea_outfall", parts=[("SeaOutfall_Flap", (0, -.36, .86), 0)])
add(2259, "SeaOutfall_Flap", "outfall_flap", C)
add(2260, "TarredFilterShed_RopedRoof", "tarred_shed")
# V6: maintained older installation with replacement panels
add(2741, "HexFountain_TwoNewSlabs", "hex_fountain")
add(2742, "BoardedPump_NewCheeks", "boarded_pump", parts=[("BoardedPump_Lever", (.0, .20, 1.46), 0)])
add(2742, "BoardedPump_Lever", "boarded_lever", C)
add(2743, "OldWell_SplicedPosts", "spliced_well")
add(2744, "StapledJar_IronCradle", "stapled_jar")
add(2745, "OldCistern_RebuiltCorner", "rebuilt_cistern")
add(2746, "OldTank_NewStaves", "old_tank")
add(2747, "MendedPipe_SleeveStraight2m", "mended_pipe")
add(2748, "MendedPipe_RivetedElbow90", "mended_elbow")
add(2749, "MendedPipe_ValveBypass", "mended_valve")
add(2750, "OldBarrel_NewHoops", "old_barrel")
add(2751, "MendedGutter_ThreeLengths2m", "mended_gutter")
add(2752, "OddBladeRotor_Yoke", "odd_yoke", parts=[("OddBladeRotor_Wheel", (0, -.42, 0), 0)])
add(2752, "OddBladeRotor_Wheel", "odd_wheel", C)
add(2753, "PostMill_NewWeatherboards", "post_mill", parts=[("PostMill_Sails", (0, -1.62, 4.62), 0)])
add(2753, "PostMill_Sails", "post_sails", C)
add(2754, "OldSunFrame_OddPanes", "odd_panes")
add(2755, "SleevedLamp_NewShaft", "sleeved_lamp")
add(2756, "OldLantern_NewPanels", "old_lantern")
add(2757, "BrickCabinet_OddDoors", "brick_cabinet")
add(2758, "OldBin_NewSlats", "old_bin")
add(2759, "OldOutfall_NewLintel", "old_outfall")
add(2760, "OldFilterShed_NewPanels", "old_shed")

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
