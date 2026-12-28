#!/usr/bin/env python3
"""ORRA Batch_084 - third pass on the concept pictures: cabin boat of the harbour and what else the side by side comparison still showed as missing.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only CabinBoat11m_GreenHull --previews
"""
import csv, importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from np_base import *
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
B = FBatch("Batch_084", "Third pass on the concept pictures: cabin boat and further pieces that were still missing", __file__, grid=.05)
for _m in ("cb_boat", "cb_line", "cb_glass", "cb_hall", "cb_land", "cb_bridge", "cb_street", "cb_river"):
    m = importlib.import_module(_m)
    for num, desc, fn in m.ROWS: t, c, p = ROWS.get(num, (desc, m.CAT, "P2_Settlement_Detail")); B.add(num, desc, t, c, fn, role="companion", priority=p)
def main(): return B.run()
if __name__ == "__main__": main()
