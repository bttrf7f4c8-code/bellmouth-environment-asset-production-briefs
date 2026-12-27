#!/usr/bin/env python3
"""ORRA Batch_071 - Ship, shipyard and aeroplane of the concept pictures (companion pieces, no catalogue rows of their own).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only CargoSteamer,Plane_Body  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib
from sh_base import *
for m_ in ("sh_steamer", "sh_yard", "sh_plane"):
    if os.path.exists(os.path.join(HERE, m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_071", "Ship, shipyard and aeroplane of the concept pictures", __file__, grid=.5)
FAM = {1405: ("Passenger ferry exterior model", "Vehicles and travel scenery"), 1090: ("Wooden boat cradle", "Harbor and coastal structures"), 1412: ("Rail station platform module", "Vehicles and travel scenery")}
def add(num, desc, fn, **kw):
    if fn in globals(): B.add(num, desc, *FAM[num], globals()[fn], role="companion", priority="P2_Map_Variation" if num == 1090 else "P2_Settlement_Detail", **kw)
add(1405, "CargoSteamer", "cargo_steamer")
add(1405, "CargoSteamer_Lifeboat", "ship_lifeboat")
add(1090, "Stocks_TimberHull", "stocks_hull")
add(1090, "Stocks_KeelBlocks", "keel_blocks")
add(1090, "Stocks_BilgeShore", "bilge_shore")
add(1090, "Stocks_SteamBox", "steam_box")
add(1090, "Scaffold_Bay3m", "scaffold_bay")
add(1090, "Scaffold_End", "scaffold_end")
add(1090, "Scaffold_StairBay", "scaffold_stair")
add(1412, "Plane_Body", "plane_body")
add(1412, "Plane_WingLeft", "wing_left")
add(1412, "Plane_WingRight", "wing_right")
add(1412, "Plane_Propeller", "plane_propeller")
add(1412, "Plane_CockpitFront", "cockpit_front")
add(1412, "Plane_WheelChocks", "wheel_chocks")
add(1412, "Plane_BoardingSteps", "boarding_steps")
def main(): return B.run()
if __name__ == "__main__": main()
