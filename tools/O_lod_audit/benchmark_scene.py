#!/usr/bin/env python3
"""Writes the placement list of a small test street, so that everybody measures the same thing:   python tools/O_lod_audit/benchmark_scene.py [--out folder]

benchmark_scene.csv    five stages, each added to the one before: street, houses, street furniture, goods, planting. The difference between two stages is the cost of the later one.
benchmark_cameras.csv  five fixed views.
For an EMPTY level of a separate test project, never for Bellmouth. Positions are in Unreal centimetres (X = X, Y = -Y, yaw turned round), next to them in metres as in Blender."""
import argparse, csv, json, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); LONG, HALF = 80., 4.
HOUSES = [("Batch_005", "ORRA-0007_NarrowRowhouse"), ("Batch_005", "ORRA-0009_MerchantHouse"), ("Batch_018", "ORRA-0061_SailMerchant_Front"), ("Batch_005", "ORRA-0008_FishermansHouse"), ("Batch_005", "ORRA-0012_CouncilHall"), ("Batch_018", "ORRA-0064_Apothecary_Front")]
FURN = [("Batch_009", "ORRA-0268_PublicTimberBench"), ("Batch_009", "ORRA-0274_TallGlazedPlanter"), ("Batch_009", "ORRA-0262_CourtyardBollardLight")]
GOODS = [("Batch_013", "ORRA-0361_ProduceCrate"), ("Batch_014", "ORRA-0381_SmallCrate"), ("Batch_013", "ORRA-0362_FishBaskets"), ("Batch_014", "ORRA-0382_ShippingCrate"), ("Batch_015", "ORRA-0401_Handcart")]
TREES = [("Batch_007", "ORRA-0162_MatureBroadOak"), ("Batch_007", "ORRA-0165_TallNarrowSpruce"), ("Batch_007", "ORRA-0161_WindShapedOak")]


def turned(lo, hi, yaw):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); P = [(c * x - s * y, s * x + c * y) for x in (lo[0], hi[0]) for y in (lo[1], hi[1])]; return [min(p[i] for p in P) for i in (0, 1)], [max(p[i] for p in P) for i in (0, 1)]


def build(root=ROOT, seed=2027):
    r = random.Random(seed); M, rows, boxes = {}, [], []
    def info(b, n):
        if b not in M: M[b] = {a["name"]: a for a in json.load(open(os.path.join(root, b, "manifest.json"), encoding="utf-8"))["assets"]}
        return M[b][n]
    def box(b, n, x, y, yaw): a = info(b, n); l, h = turned(a["bounds_min_m"], a["bounds_max_m"], yaw); return x + l[0], y + l[1], x + h[0], y + h[1]
    def put(stage, b, n, x, y, z=0., yaw=0., solid=True, gap=.02):
        q = box(b, n, x, y, yaw)
        if solid:
            if any(q[0] < o[2] + gap and o[0] < q[2] + gap and q[1] < o[3] + gap and o[1] < q[3] + gap for o in boxes): return False
            boxes.append(q)
        rows.append(dict(stage=stage, batch=b, asset=n, ue_x_cm=round(x * 100, 1), ue_y_cm=round(-y * 100, 1) + 0., ue_z_cm=round(z * 100, 1), ue_yaw_deg=(-yaw) % 360, x_m=round(x, 3), y_m=round(y, 3), z_m=round(z, 3), yaw_deg=yaw % 360, triangles=info(b, n)["triangles"])); return True
    for i in range(int(LONG / 4)):
        for j in (-2, 2): put(1, "Batch_006", "ORRA-0101_CobbleRoad_Calm_" + "AB"[(i + (j > 0)) % 2], 2 + 4 * i, j, -.15, 0, False)
    for side, yaw in ((1, 0), (-1, 180)):                                        # fronts look at the street
        x, k = 0., 0 if side > 0 else 3
        while True:
            b, n = HOUSES[k % len(HOUSES)]; l, h = turned(info(b, n)["bounds_min_m"], info(b, n)["bounds_max_m"], yaw); w = h[0] - l[0]
            if x + w > LONG: break
            front = -l[1] if side > 0 else -h[1]; put(2, b, n, x - l[0], side * (HALF + .1) + front, 0., yaw); x += w + .25; k += 1
    for i in range(10): put(3, "Batch_009", "ORRA-0261_WroughtStreetLamp", 4 + 8 * i, 3.5 if i % 2 else -3.5, -.15, 180 if i % 2 else 0)
    n = 0
    while n < 20: b, a = FURN[n % 3]; s = r.choice((1, -1)); n += put(3, b, a, r.uniform(1.5, LONG - 1.5), s * 3.3, -.15, 0 if s > 0 else 180, gap=.4)
    n = t = 0
    while n < 60 and t < 5000: t += 1; b, a = GOODS[min(4, n // 13)]; s = r.choice((1, -1)); n += put(4, b, a, r.uniform(1, LONG - 1.5), s * r.uniform(2.3, 3.4), -.15, r.choice((0, 90, 180, 270)), gap=.05)
    n = 0
    while n < 16: b, a = TREES[n % 3]; s = r.choice((1, -1)); n += put(5, b, a, r.uniform(0, LONG), s * r.uniform(21, 34), 0., r.randrange(0, 360, 15), gap=.5)
    for i in range(800): s = r.choice((1, -1)); put(5, "Batch_007", "ORRA-0181_CoastalGrass", r.uniform(0, LONG), s * r.uniform(16, 36), 0., r.randrange(360), False)
    cams = [("1_street_eye_level", (2, 0, 1.55), (40, 0, 1.6)), ("2_shop_window", (23, -1.5, 1.6), (23, 6, 1.5)), ("3_goods_close", (30, 0, 1.4), (33, 3, .3)), ("4_over_the_roofs", (-18, -14, 17), (40, 0, 3)), ("5_planting", (40, 44, 2), (40, 20, 2))]; C = []
    for nm, e, t in cams:
        d = [q - p for p, q in zip(e, t)]; C.append(dict(name=nm, ue_x_cm=e[0] * 100, ue_y_cm=-e[1] * 100, ue_z_cm=round(e[2] * 100, 1), ue_yaw_deg=round(math.degrees(math.atan2(-d[1], d[0])), 2), ue_pitch_deg=round(math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))), 2), fov_deg=90))
    return rows, C


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--out", default=HERE); a = p.parse_args(); R, C = build()
    for f, X in (("benchmark_scene.csv", R), ("benchmark_cameras.csv", C)):
        with open(os.path.join(a.out, f), "w", newline="", encoding="utf-8") as h: w = csv.DictWriter(h, list(X[0])); w.writeheader(); w.writerows(X)
    for s in range(1, 6): q = [x for x in R if x["stage"] == s]; print(f"stage {s}: {len(q)} instances of {len({x['asset'] for x in q})} meshes, {sum(x['triangles'] for x in q):,} triangles")


if __name__ == "__main__": main()
