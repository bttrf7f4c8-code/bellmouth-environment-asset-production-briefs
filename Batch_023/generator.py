#!/usr/bin/env python3
"""ORRA-0741..0760 and ORRA-1241..1260 - water, energy and town utilities: small household pieces (V2) and large communal pieces (V3).

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 741,1241 --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from util_base import *
for _m in ("ut_pipes", "ut_water", "ut_tanks", "ut_rain", "ut_power", "ut_street", "ut_halls"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
CAT = "Water, energy and town utilities"
PARTS = {}                                                 # fixed mesh -> [(added mesh, position, yaw in degrees)] for previews and scenes
class UtilityBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = UtilityBatch("Batch_023", "Water, energy and town utilities: household and communal", __file__)
NAMES = ["Stone public drinking fountain", "Hand water pump housing", "Covered public well", "Cast ceramic water jar", "Large stone cistern housing", "Elevated timber water tank", "Water pipe straight section", "Water pipe elbow section", "Decorative shutoff valve housing", "Wooden rain collection barrel",
         "Simple roof catchment trough", "Small wind-driven utility rotor facade", "Wind-powered generator housing", "Solar-side collector panel frame", "Street lamp post", "Wall-mounted hooded lantern", "Utility service cabinet", "Public waste bin", "Stone storm-drain outlet", "Water treatment shed exterior"]
def add(num, desc, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, NAMES[(num - 241) % 500], CAT, globals()[fn], role=role, priority="P1_Map_Core" if num <= 1000 else "P2_Map_Variation", **kw)
    if parts: PARTS[desc] = list(parts)
C = "companion"
add(741, "WallSpout_ShellBasin", "wall_spout")
add(742, "SinkPump_StoneSink", "sink_pump", parts=[("SinkPump_Lever", (.87, -.26, 1.18), 0)])
add(742, "SinkPump_Lever", "sink_pump_lever", C)
add(1241, "WashFountain_TwinBasin6m", "wash_fountain")
add(1241, "WashFountain_ArcadeBay", "wash_arcade", C)
add(1241, "WashFountain_ArcadeEnd", "wash_arcade_end", C)
add(1242, "FlywheelPump_CastHouse", "flywheel_pump", parts=[("FlywheelPump_Wheel", (.546, 0, 1.24), 0)])
add(1242, "FlywheelPump_Wheel", "flywheel_wheel", C)
add(743, "YardWell_CurbAndLid", "yard_well")
add(1243, "WellHouse_Octagon", "well_house")
add(744, "FilterJar_TwoStage", "filter_jar")
add(1244, "JarBench_FourTaps", "jar_bench")
add(745, "CisternVault_Yard", "cistern_vault")
add(1245, "CisternDrum_DomeStair", "cistern_drum")
add(746, "HeaderTank_FourPost", "header_tank")
add(1246, "WaterTower_RivetedIron", "water_tower")
add(750, "RainKeg_WallBracket", "rain_keg")
add(1250, "RainVats_TwinTrough", "rain_vats")
add(751, "CatchTrough_ForkedPosts", "catch_trough")
add(1251, "Flume_TrestleBay3m", "flume_bay")
add(1251, "Flume_SpoutEnd", "flume_end", C)
add(759, "WallScupper_ClayPipe", "wall_scupper")
add(1259, "SluiceOutfall_TwoGates", "sluice_outfall")
add(752, "CupRotor_WallBracket", "cup_bracket", parts=[("CupRotor_Cups", (0, -.44, .80), 0)])
add(752, "CupRotor_Cups", "cup_rotor", C)
add(1252, "FanRotor_GableFrame", "fan_frame", parts=[("FanRotor_Head", (0, 0, 2.485), 0), ("FanRotor_Wheel", (0, -.36, 2.685), 0)])
add(1252, "FanRotor_Head", "fan_head", C)
add(1252, "FanRotor_Wheel", "fan_wheel", C)
add(753, "MastGenerator_Yard", "mast_yard", parts=[("MastGenerator_Head", (0, 0, 4.96), 0), ("MastGenerator_Rotor", (0, -.33, 5.13), 0)])
add(753, "MastGenerator_Head", "mast_head", C)
add(753, "MastGenerator_Rotor", "mast_rotor", C)
add(1253, "TowerMill_Stone", "tower_mill", parts=[("TowerMill_Cap", (0, 0, 7.10), 0), ("TowerMill_Sails", (0, -2.778, 7.852), 0)])
add(1253, "TowerMill_Cap", "mill_cap", C)
add(1253, "TowerMill_Sails", "mill_sails", C)
add(754, "SolarBox_BalconyTank", "solar_box")
add(1254, "SolarTrough_MirrorRow", "solar_trough")
add(755, "GardenLamp_TimberPost", "garden_lamp")
add(1255, "LampStandard_TwinArm", "lamp_standard")
add(756, "CageLamp_Bulkhead", "cage_lamp")
add(1256, "HoodedLantern_ScrollArm", "swan_lantern")
add(757, "MeterBox_Wall", "meter_box")
add(1257, "SwitchKiosk_RoundIron", "switch_kiosk")
add(758, "PostBin_WillowBasket", "post_bin")
add(1258, "SortingStation_ThreeBins", "sorting_station")
add(760, "SandFilter_YardHut", "filter_hut")
add(1260, "PumpHall_ArchedBay", "pump_bay")
add(1260, "PumpHall_EntranceGable", "pump_front", C)
add(1260, "PumpHall_EndWall", "pump_end", C)
add(1260, "PumpHall_WalkBay", "walk_bay", C)
add(1260, "PumpHall_WeirBay", "weir_bay", C)
add(1260, "PumpHall_PumpSet", "pump_set", C)
add(1260, "PumpHall_MainInlet", "main_inlet", C)
add(1260, "PumpHall_FloorBay", "floor_bay", C)
add(1260, "PumpHall_PendantLamp", "pendant", C)
add(747, "HousePipe_Straight1m", "house_straight")
add(747, "HousePipe_TapBranch", "house_tap", C)
add(748, "HousePipe_Elbow90", "house_elbow")
add(749, "HousePipe_StopcockBox", "stopcock_box")
add(1247, "MainPipe_Straight3m", "main_straight")
add(1247, "MainPipe_Saddle", "main_saddle", C)
add(1247, "MainPipe_WallBracket", "main_bracket", C)
add(1247, "MainPipe_BlankCover", "main_blank", C)
add(1248, "MainPipe_Elbow90", "main_elbow")
add(1248, "MainPipe_Outfall", "main_outfall", C)
add(1249, "MainPipe_SluiceValve", "main_valve")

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
