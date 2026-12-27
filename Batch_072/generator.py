#!/usr/bin/env python3
"""ORRA Batch_072 - street and shore pieces of the concept pictures: tram overhead line, bicycles, salt works, iron conservatory, braced timber footbridge, headland bell.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only Overhead_MastOneTrack --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import csv, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from cp_base import *
for _m in ("cp_tram", "cp_cycle", "cp_salt", "cp_glass", "cp_trestle", "cp_horn"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
class ConceptBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial)
        if any(WEED in a["material_slots"] for a in s.manifest["assets"]): s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)
B = ConceptBatch("Batch_072", "Street and shore pieces of the concept pictures: tram overhead line, bicycles, salt works, iron conservatory, timber footbridge, headland bell", __file__)
def add(num, desc, fn, **kw):
    if fn in globals(): t, c, p = ROWS.get(num, (desc, "Landmarks", "P2_Map_Variation")); B.add(num, desc, t, c, globals()[fn], role="companion", priority=p, **kw)
add(1413, "Overhead_MastOneTrack", "mast_arm")
add(1413, "Overhead_MastTwoTracks", "mast_long")
add(1413, "Overhead_MastPull", "mast_pull")
add(1413, "Overhead_WallRosette", "rosette")
add(1413, "Overhead_SpanWire8m", "span8")
add(1413, "Overhead_SpanWire11m", "span11")
add(1413, "Overhead_ContactWire20m", "contact20")
add(1414, "Overhead_ContactWire_Curve", "contact_curve")
add(1413, "Overhead_EndTension4m", "end_tension")
add(1413, "Overhead_SwitchPillar", "feeder")
add(1401, "Bicycle_TwoCrates", "bike_crates")
add(1401, "Bicycle_StepThrough", "bike_low")
add(1404, "CargoTricycle_BoxFront", "trike")
add(1401, "Bicycle_Stand5", "bike_stand")
add(1150, "SaltPan_Brine", "pan_brine")
add(1150, "SaltPan_Raked", "pan_raked")
add(1152, "SaltPan_Channel4m", "pan_channel")
add(1152, "SaltPan_ChannelGate", "pan_gate")
add(1239, "SaltShed_Bay4m", "salt_shed")
add(1239, "SaltShed_End", "salt_end")
add(1239, "SaltShed_Heap", "salt_heap")
add(1239, "SaltShed_ToolRack", "salt_tools")
add(1216, "Conservatory_Bay4m", "cons_bay")
add(1216, "Conservatory_DoorBay4m", "cons_door_bay")
add(1216, "Conservatory_DoorLeaf", "cons_leaf")
add(1216, "Conservatory_EndWall", "cons_end")
add(1216, "Conservatory_Steps", "cons_steps")
add(1216, "Conservatory_GardenChair", "cons_chair")
add(1280, "BracketClock_TwoHorns", "horn_clock")
add(1115, "TrestleWalk_Span5m", "tw_span")
add(1115, "TrestleWalk_Bent", "tw_bent")
add(1115, "TrestleWalk_BentBraced", "tw_braced")
add(1115, "TrestleWalk_LookoutBay5m", "tw_lookout")
add(1115, "TrestleWalk_Landing", "tw_land")
add(1096, "HeadlandBell_Drum", "hb_drum")
add(1096, "HeadlandBell_Horns", "hb_horns")
add(1096, "HeadlandBell_Bell", "hb_bell")
if __name__ == "__main__": B.run()
