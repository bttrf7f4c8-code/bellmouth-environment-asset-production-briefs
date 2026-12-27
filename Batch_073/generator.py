#!/usr/bin/env python3
"""ORRA Batch_073 - water works of the concept pictures: sea base, outfall pipes and stack of the pump hall, long suspension bridge that carries the water main, platform at the spring.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only PipeBridge_Long_Tower --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ww_base import *
for _m in ("ww_sea", "ww_span", "ww_spring"):
    _q = __import__(_m); globals().update({k: v for k, v in vars(_q).items() if getattr(v, "__module__", "") == _m})          # only what the module itself defines: some library functions have the same names
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
class ConceptBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = ConceptBatch("Batch_073", "Water works of the concept pictures: sea base and outfall pipes of the pump hall, boiler stack, long pipe bridge, platform at the spring", __file__)
def add(num, desc, fn, **kw):
    if fn in globals(): t, c, p = ROWS.get(num, (desc, "Landmarks", "P2_Map_Variation")); B.add(num, desc, t, c, globals()[fn], role="companion", priority=p, **kw)
add(1260, "PumpHall_SeaBase_Bay4m", "sea_bay")
add(1260, "PumpHall_SeaBase_CulvertBay4m", "culvert_bay")
add(1260, "PumpHall_SeaBase_End", "sea_end")
add(1260, "PumpHall_OutfallPipe_Open", "pipe_open")
add(1260, "PumpHall_OutfallPipe_Drowned", "pipe_drowned")
add(1260, "PumpHall_OutfallWater", "outfall_water")
add(1260, "PumpHall_BoilerStack", "chimney")
add(1117, "PipeBridge_Long_Deck8m", "long_deck")
add(1117, "PipeBridge_Long_Cables_1of3", "cable1")
add(1117, "PipeBridge_Long_Cables_2of3", "cable2")
add(1117, "PipeBridge_Long_Cables_3of3", "cable3")
add(1117, "PipeBridge_Long_Tower", "tower")
add(1117, "PipeBridge_Long_TowerFarBank", "tower_far")
add(1117, "PipeBridge_Long_PierFoot4m", "pier_foot")
add(1117, "PipeBridge_Long_BackStay16m", "back_stay")
add(1117, "PipeBridge_Long_Anchor", "anchor")
add(1117, "PipeBridge_Long_AnchorFarBank", "anchor_far")
add(1117, "PipeBridge_Long_Approach8m", "approach")
add(1153, "SpringPlatform_StartBay3m", "sp_start")
add(1153, "SpringPlatform_Bay3m", "sp_bay")
add(1153, "SpringPlatform_StairBay3m", "sp_stair")
add(1153, "SpringPlatform_Landing", "sp_land")
add(1153, "SpringPlatform_SampleCase", "sp_case")
if __name__ == "__main__": B.run()
