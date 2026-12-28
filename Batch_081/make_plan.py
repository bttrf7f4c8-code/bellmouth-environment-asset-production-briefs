#!/usr/bin/env python3
"""Writes lod_plan.json (for attach_lods.py) and validation/lod_compare.csv from lod_table.json and the finished meshes. Run it after generator.py.

Screen size as Unreal counts it: 1.778 * radius / distance at 90 degrees and 16:9, radius = farthest point of level 0 from the middle of its box."""
import csv, json, os, sys
import generator as G
import bpy, numpy as np
from leaf_lod import load
T = json.load(open(f"{G.HERE}/lod_table.json")); M = {a["name"]: a for a in json.load(open(f"{G.HERE}/manifest.json", encoding="utf-8"))["assets"]}; plan, rows = [], []
bpy.ops.wm.read_factory_settings(use_empty=True)
for batch, q in G.SOURCES.items():
    src = {a["name"]: a for a in json.load(open(f"{G.ROOT}/{batch}/manifest.json", encoding="utf-8"))["assets"]}
    for k in q.split():
        n = "ORRA-" + k; a = load(f"{G.ROOT}/{batch}/meshes/{n}.fbx"); V = a["V"]; c = (V.min(0) + V.max(0)) / 2; R = float(np.linalg.norm(V - c, axis=1).max()); lv = []
        for i in (1, 2):
            z, m = T[k][str(i)], M[f"{n}_LOD{i}"]; assert abs(m["triangles"] - z["triangles"]) <= 5, (k, i, m["triangles"], z["triangles"]); z = dict(z, triangles=m["triangles"])          # the file counts: the export may drop a needle triangle
            s = round(1.778 * R / z["from_m"], 3); lv.append(dict(level=i, mesh=f"{n}_LOD{i}", triangles=z["triangles"], from_m=z["from_m"], screen_size=s))
            rows.append([batch, n, i, src[n]["triangles"], z["triangles"], round(z["triangles"] / src[n]["triangles"], 3), z["from_m"], s, z["cover"], z["shape"], z["colour"], z["grow"]])
        plan.append(dict(asset=n, batch=batch, triangles=src[n]["triangles"], radius_m=round(R, 3), levels=lv))
json.dump(dict(schema="orra-lod-plan/1", rule="a level starts where a visible triangle of it covers 4 pixels: screen 1080 pixels high, 90 degrees wide", plants=plan), open(f"{G.HERE}/lod_plan.json", "w"), indent=1)
os.makedirs(f"{G.HERE}/validation", exist_ok=True)
with open(f"{G.HERE}/validation/lod_compare.csv", "w", newline="") as f: w = csv.writer(f); w.writerow("source_batch,asset,lod,triangles_level0,triangles,share,from_distance_m,unreal_screen_size,cover,shape,colour_difference,growth".split(",")); w.writerows(rows)
print(len(plan), "plants,", len(rows), "levels")
