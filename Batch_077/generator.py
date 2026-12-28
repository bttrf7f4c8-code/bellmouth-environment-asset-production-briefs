#!/usr/bin/env python3
"""ORRA Batch_077 - near pieces of the concept pictures: trawler, balcony door, boiler range, wall pipes, cypresses, wisteria, creels, fenders.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only EelBasket_TwoThroats --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import csv, importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from np_base import *
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
B = FBatch("Batch_077", "Near pieces of the concept pictures: trawler, balcony door, boiler range, wall pipes, cypresses, wisteria, boat and fishing gear", __file__, grid=.05)
for _m in ("np_boat", "np_gear", "np_kitchen", "np_pipes", "np_green"):
    if not os.path.exists(f"{HERE}/{_m}.py"): continue
    m = importlib.import_module(_m)
    for num, desc, fn in m.ROWS:
        t, c, p = ROWS.get(num, (desc, m.CAT, "P2_Settlement_Detail")); B.add(num, desc, t, c, fn, role="companion", priority=p)
def main(): return B.run()
if __name__ == "__main__": main()
