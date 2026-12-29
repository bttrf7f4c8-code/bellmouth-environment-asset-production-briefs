#!/usr/bin/env python3
"""ORRA Batch_024 - Vehicles and travel scenery, compact versions (ORRA-0901 to 0920) and larger versions (ORRA-1401 to 1420).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 901,1406  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
from veh_base import *
MODS = ["veh_carts", "veh_hull", "veh_boats", "veh_ships", "veh_rail", "veh_tram", "veh_station", "veh_trail"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = FBatch("Batch_024", CAT + ", compact and larger versions", __file__, grid=.5)
NAMES = ["Two-wheeled wooden handcart", "Four-wheeled freight wagon", "Farm wheelbarrow", "Compact market pushcart", "Passenger ferry exterior model", "Open fishing skiff exterior", "Covered riverboat exterior", "Harbor rowboat exterior", "Boat oar set", "Boat wooden rudder model",
         "Cargo pallet module", "Rail station platform module", "Narrow-gauge rail straight visual section", "Narrow-gauge rail curved visual section", "Rail switch visual scenery", "Station waiting pavilion", "Station timetable board", "Small rail freight carriage exterior", "Station luggage trolley", "Coastal trail waystation shelter"]
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 401) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(901, "HandTruck_ToePlate", "hand_truck")
add(902, "PullWagon_RedWheels", "pull_wagon")
add(903, "SlabBarrow_PlankWheel", "slab_barrow")
add(904, "TrayCart_StripedShade", "tray_cart")
add(911, "HalfPallet_RopeGrips", "half_pallet")
add(919, "PortersBarrow_TwoWheel", "porter_barrow")
add(1401, "LongDray_FourPerson", "dray")
add(1402, "TiltWagon_CanvasHoops", "tilt_wagon")
add(1403, "HayBarrow_StaveRacks", "two_wheel_barrow")
add(1404, "StallWagon_CounterAwning", "stall_wagon")
add(1411, "CraneTray_FourChains", "crane_tray")
add(1419, "PlatformTrolley_Long", "platform_trolley")
add(905, "FerryLaunch_GreenHull", "launch")
add(906, "Dory_FlatBottom", "dory")
add(907, "CanopyPunt_CrateLoad", "canopy_punt")
add(908, "PramTender_TwoTransoms", "pram")
add(909, "PaddleRack_WallMounted", "paddle_rack")
add(910, "YokeRudder_LiftOut", "yoke_rudder")
add(1405, "SteamFerry_TwoDecks", "steam_ferry")
add(1406, "Workboat_LoadingBoom", "workboat")
add(1407, "CargoBarge_HoopedCover", "cargo_barge")
add(1408, "PullingGig_SixOars", "gig")
add(1409, "SweepTrestle_TenOars", "sweep_trestle")
add(1410, "ShipRudder_OnBaulks", "ship_rudder")
add(913, "StreetTrack_InSetts", "tram_straight")
add(914, "StreetTrack_Curve12m", "tram_curve")
add(915, "StreetPoint_OneTongue", "tram_point")
add(1413, "StreetTrack_Double", "tram_double")
add(1414, "StreetTrack_DoubleCurve", "tram_double_curve")
add(1415, "StreetCrossover_TwoLevers", "tram_crossover")
add(918, "TipWagon_StoneLoad", "tip_wagon")
add(1418, "StreetTram_GreenCream", "street_tram")
add(912, "TramStopIsland", "tram_island")
add(912, "TramStopIsland_RampEnd", "tram_island_end", role="companion")
add(1412, "CargoPlatform", "cargo_platform")
add(1412, "CargoPlatform_CartRamp", "cargo_ramp", role="companion")
add(916, "TramShelter_GlassRoof", "tram_shelter")
add(1416, "StationCanopy_Butterfly", "butterfly_canopy")
add(917, "TramStopPole", "stop_pole")
add(1417, "LineBoard_TwoSided", "line_board")
add(920, "RainNiche_DryStone", "rain_niche")
add(1420, "TrailHut_Veranda", "trail_hut")
def main(): return B.run()
if __name__ == "__main__": main()
