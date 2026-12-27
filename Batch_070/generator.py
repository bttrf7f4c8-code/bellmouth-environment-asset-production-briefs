#!/usr/bin/env python3
"""ORRA Batch_070 - landmarks of the concept pictures: horned clock tower, iron arch bridge, shipyard hall, airfield.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only ClockTower_Base --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lm_base import *
for _m in ("lm_tower", "lm_bridge", "lm_yard", "lm_field"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
class LandmarkBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = LandmarkBatch("Batch_070", "Landmarks of the concept pictures: horned clock tower, iron arch bridge, shipyard hall, airfield", __file__)
def add(num, desc, fn, **kw):
    if fn in globals(): B.add(num, desc, *ROWS.get(num, (desc, "Landmarks")), globals()[fn], role="companion", priority="P2_Settlement_Detail" if num in (1280, 1412) else "P2_Map_Variation", **kw)
add(1280, "ClockTower_Base", "tower_base")
add(1280, "ClockTower_Shaft46", "tower_shaft")
add(1280, "ClockTower_ClockStorey", "tower_clock")
add(1280, "ClockTower_HornCrown", "tower_crown")
add(1280, "ClockTower_Bell", "tower_bell")
add(1280, "ClockTower_HandHour", "hand_hour")
add(1280, "ClockTower_HandMinute", "hand_minute")
add(1116, "ArchBridge_Span24", "arch_span")
add(1116, "ArchBridge_TowerHead", "tower_head")
add(1116, "ArchBridge_TowerFoot", "tower_foot")
add(1116, "ArchBridge_LandArch8m", "land_arch")
add(1094, "YardHall_Bay6", "yard_bay")
add(1094, "YardHall_Portal", "yard_portal")
add(1094, "YardHall_GlassGable", "yard_gable")
add(1412, "Hangar_Bay5", "hangar_bay")
add(1412, "Hangar_Front", "hangar_front")
add(1412, "Hangar_DoorLeaf", "hangar_leaf")
add(1412, "Hangar_Back", "hangar_back")
add(1412, "Windsock_Mast", "wind_mast")
add(1412, "Windsock_Sock", "wind_sock")
add(1412, "Runway_SlabPlain", "runway_plain")
add(1412, "Runway_SlabEdgeLine", "runway_edge")
add(1412, "Runway_SlabThreshold", "runway_bars")
add(1412, "Runway_SlabCracked", "runway_cracked")
add(1246, "Hangar_CopperTank", "spirit_tank")
if __name__ == "__main__": B.run()
