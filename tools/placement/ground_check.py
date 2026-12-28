#!/usr/bin/env python3
"""Finds plants, trees and stones that hang in the air above the stand-in ground of a layout, or are buried in it.

    python ground_check.py <layout folder> [<layout folder> ...] [--above .35] [--below 1.6] [--list 20]

layout_check.py and pair_meshes.py look for pieces that stand IN each other; a stone 12 m up in the sky touches nothing and passes both. This compares the pivot of every plant, tree and stone with the height
grid in ground.json. A piece that rests on another mesh (ivy on a wall, a fern on a terrace, a bough) is listed too: the tool says where it stood off the ground, a person decides whether something carries it.
"held" = the collision body or the box of another placed piece lies under or behind the pivot, so these are listed last and marked. Layouts without a ground grid are named and skipped."""
import argparse, json, os
import orra_place as O
GROUPS = ("plants", "trees", "stones", "woods", "crops", "orchard", "lawn", "meadow", "rocks", "scrub", "forest", "goods")
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def height(G, x, y):
    Z = G["z"]; u, w = (x - G["x0"]) / G["step"], (y - G["y0"]) / G["step"]; i, j = int(u // 1), int(w // 1)
    if not (0 <= i < len(Z[0]) - 1 and 0 <= j < len(Z) - 1): return None
    u, w = u - i, w - j; return (Z[j][i] * (1 - u) + Z[j][i + 1] * u) * (1 - w) + (Z[j + 1][i] * (1 - u) + Z[j + 1][i + 1] * u) * w


def boxes(P):
    """Box of every piece that can carry something: its own axes, taken from the manifest."""
    dims, out = {}, []
    for b in {q["batch"] for q in P}:
        for a in json.load(open(os.path.join(ROOT, b, "manifest.json"), encoding="utf-8"))["assets"]: dims[(b, a["name"])] = (a["bounds_min_m"], a["dimensions_m"])
    for q in P:
        if q["group"] in GROUPS and q["group"] not in ("rocks", "stones"): continue
        d = dims.get((q["batch"], q["asset"]))
        if d: out.append((q, d, O.matrix(q["yaw_deg"], 0, 0)))
    return out


def held(q, B, reach=.35):
    for r, (lo, size), R in B:
        if r is q: continue
        d = (q["x_m"] - r["x_m"], q["y_m"] - r["y_m"]); s = r["scale"]; p = [(R[0][k] * d[0] + R[1][k] * d[1]) / s for k in (0, 1)] + [(q["z_m"] - r["z_m"]) / s]
        if all(lo[k] - reach / s <= p[k] <= lo[k] + size[k] + reach / s for k in range(3)): return r["asset"]
    return None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("folders", nargs="+"); p.add_argument("--above", type=float, default=.35); p.add_argument("--below", type=float, default=1.6); p.add_argument("--list", type=int, default=20); a = p.parse_args(); total = 0
    for f in a.folders:
        D = json.load(open(os.path.join(f, "layout.json"), encoding="utf-8")); g = D.get("view", {}).get("ground_file"); name = os.path.basename(os.path.normpath(f))
        if not g: print(f"{name}: no ground grid, not checked"); continue
        G = json.load(open(os.path.join(f, g), encoding="utf-8")); P = D["placements"]; B = boxes(P); free, on, n = [], 0, 0
        for i, q in enumerate(P):
            if q["group"] not in GROUPS: continue
            z = height(G, q["x_m"], q["y_m"])
            if z is None: continue
            n += 1; e = q["z_m"] - z
            if -a.below <= e <= a.above: continue
            h = held(q, B)
            if h: on += 1
            else: free.append((e, i, q))
        total += len(free); print(f"{name}: {n} plants and stones over the ground grid, {on} carried by another piece, {len(free)} hang free or are buried")
        for e, i, q in sorted(free, key=lambda t: -abs(t[0]))[:a.list]: print(f"    {e:+7.2f} m  {i:5d} {q['group']:8s} {q['asset']} at [{q['x_m']:.2f}, {q['y_m']:.2f}, {q['z_m']:.2f}]")
    return 1 if total else 0


if __name__ == "__main__": raise SystemExit(main())
