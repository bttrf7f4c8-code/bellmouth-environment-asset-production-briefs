#!/usr/bin/env python3
"""How many triangles the lighter plants save in the finished layouts: every placed plant is counted at the level its distance from the camera asks for (lod_plan.json).

    python layout_saving.py          writes validation/layout_saving.csv

Counted are all placed pieces, also those behind the camera. Pieces without lighter levels count in full. This is arithmetic on placements, not a measurement in the engine."""
import csv, json, math, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H); P = {q["asset"]: q for q in json.load(open(f"{H}/lod_plan.json"))["plants"]}; rows = []
for b in ("Batch_079", "Batch_080"):
    d = f"{R}/{b}/validation/scenes"
    for n in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not os.path.exists(f"{d}/{n}/placements.csv") or (b == "Batch_079" and os.path.exists(f"{R}/Batch_080/validation/scenes/{n}/placements.csv")): continue
        eye = json.load(open(f"{d}/{n}/layout.json", encoding="utf-8"))["view"]["cameras"][0]["eye"]; full = now = plants = plants_now = 0; lev = [0, 0, 0]
        for q in csv.DictReader(open(f"{d}/{n}/placements.csv", encoding="utf-8-sig")):
            t = u = int(q["triangles"]); full += t
            if q["asset"] in P:
                z, s = P[q["asset"]], float(q["scale"] or 1); e = max(0., math.dist(eye, [float(q[k]) for k in ("x_m", "y_m", "z_m")])) / s; k = sum(e >= v["from_m"] for v in z["levels"]); lev[k] += 1; u = t if k == 0 else z["levels"][k - 1]["triangles"]; plants += t; plants_now += u
            now += u
        rows.append([n, b, round(full / 1e6, 2), round(plants / 1e6, 2), *lev, round(plants_now / 1e6, 2), round(now / 1e6, 2), round(100 * (1 - now / full))])
rows.sort(key=lambda r: -r[2]); f = lambda i: sum(r[i] for r in rows); rows.append(["all", "", round(f(2), 1), round(f(3), 1), f(4), f(5), f(6), round(f(7), 1), round(f(8), 1), round(100 * (1 - f(8) / f(2)))])
with open(f"{H}/validation/layout_saving.csv", "w", newline="") as o: w = csv.writer(o); w.writerow("layout,batch,million_triangles_before,of_these_the_41_plants,plants_at_level_0,at_level_1,at_level_2,the_41_plants_after,million_triangles_after,saved_percent".split(",")); w.writerows(rows)
for r in rows: print(*r)
