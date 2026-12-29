#!/usr/bin/env python3
"""ORRA Batch_089 - the kitchen above the roofs: ochre plaster walls, wide opening with tall folding glass doors, balcony over the harbour roofs, cast stove with a copper flue, sea-green cupboard, shelves with ware and trailing plants, plank table with net mending, window seat, after the kitchen concept picture.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only KitchenStove_ArchedFireDoor --previews
"""
import csv, importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import orra_core; _view = orra_core.frame_preview          # the plain preview camera: some modules put their own in its place while they load
from np_base import *
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
B = FBatch("Batch_089", "The kitchen above the roofs: ochre plaster walls, wide opening with tall folding glass doors, iron balcony, cast stove with copper flue, sea-green cupboard, shelves with ware and trailing plants, plank table with net mending, window seat", __file__, grid=.05)
for _m in ("kt_roofs", "kt_room", "kt_balcony", "kt_hearth", "kt_ware", "kt_plants", "kt_table", "kt_cloth"):
    if not os.path.exists(f"{HERE}/{_m}.py"): continue
    m = importlib.import_module(_m)
    for num, desc, fn in m.ROWS: t, c, p = ROWS.get(num, (desc, m.CAT, "P2_Settlement_Detail")); B.add(num, desc, t, c, fn, role="companion", priority=p)
def water_info(folder):
    """Names the shader maps of the water slots and their vertex colours in the manifest (they are no base-colour textures, so the batch class leaves them out)."""
    p = f"{folder}/manifest.json"
    if not os.path.exists(p): return
    m = json.load(open(p, encoding="utf-8")); T = "textures/T_BM_"; E = {"M_BM_WaterSurface": (dict(N=T + "WaterRipple_N.png", FOAM=T + "WaterFoam_M.png", EDGE=T + "HarborEdgeMask_M.png"), "Water shader, see README. N = DirectX ripple normal (1 m tile), FOAM = linear foam height, 2 m tile, sample at UV0 x 0.5, threshold at 1 - G; EDGE = harbour edge mask, only used by ORRA-0146. No base colour map."),
        "M_BM_WaterfallSheet": (dict(N=T + "WaterRipple_N.png", FOAM=T + "WaterfallStreaks_M.png"), "Falling water: streak height, U runs down the fall (2 m tile), threshold at 1 - G. Pan along +U. Ripple normal at UV0 x 2."), "M_BM_WaterFilm": (dict(N=T + "WaterRipple_N.png"), "Smooth channel water: ripple normal (1 m tile), pan along +U. Its vertex colours are the usual ones (wet, moss, grime, random), not depth and foam.")}; W = []
    for x in m["materials"]:
        if x["name"] in E: x.update(kind="water", texture_px=1024, textures={}, shader_maps=E[x["name"]][0], notes=E[x["name"]][1]); W += [x["name"]] if x["name"] != "M_BM_WaterFilm" else []
    if W: m["water_vertex_color"] = dict(name="Col", applies_to=W, R="depth, 0 = shoreline, 1 = about 0.45 m or more", G="foam / edge mask", B="flow speed 0..1", A="unused (0.5)")
    json.dump(m, open(p, "w", encoding="utf-8"), indent=1)
import ft_base; ft_base._fp = _view; orra_core.frame_preview = ft_base.far_preview
def main(): r = B.run(); water_info(B.out); return r
if __name__ == "__main__": main()
