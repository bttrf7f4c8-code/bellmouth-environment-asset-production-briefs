#!/usr/bin/env python3
"""Looks at the seams of a finished layout: do faces of two DIFFERENT pieces lie in the same plane, look the same way and cover each other? Such places flicker in Unreal.
    python tools/placement/layout_seams.py <folder with layout.json> [--area 20] [--near 0.02] [--json out.json]
layout_check.py works with the collision hulls and leaves joined pairs out. This one works with the visible meshes and looks at exactly those pairs too.
--area: smallest overlap in cm2 that is reported (sum per pair and plane); --near: only triangles this close to the box of the other piece are compared, in metres.
Changes nothing. Exit code 1 if something was found. Faces that are covered by a third body within 3 mm are not reported."""
import argparse, json, os, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools", "coplanar_check")]; sys.dont_write_bytecode = True
import orra_place as O
from orra_settle import overlaps


def mesh(path):
    """(points, triangles, material names per triangle) of the visible meshes of an FBX, metres, Blender axes."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); V, T, K, n = [], [], [], 0
    for o in bpy.data.objects:
        if o.type != "MESH" or o.name.startswith(("UCX_", "UBX_", "UCP_", "USP_")): continue
        me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get("vertices", t); k = np.empty(len(me.loop_triangles), int); me.loop_triangles.foreach_get("material_index", k)
        V.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); T.append(t.reshape(-1, 3) + n); K += [me.materials[i].name.replace("M_BM_", "") if len(me.materials) else "" for i in k]; n += len(V[-1])
    return (np.vstack(V), np.vstack(T), np.array(K)) if V else None


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("folder"); p.add_argument("--area", type=float, default=20.); p.add_argument("--near", type=float, default=.02); p.add_argument("--json", default=""); a = p.parse_args()
    D = json.load(open(os.path.join(a.folder, "layout.json"), encoding="utf-8")); lib, S, out, pairs = {}, [], [], 0
    for r in D["placements"]:
        n = r["asset"]
        if n not in lib: f = os.path.join(a.folder, "generated", n + ".fbx") if r["batch"] == "generated" else os.path.join(ROOT, r["batch"], "meshes", n + ".fbx"); lib[n] = mesh(f)
        if lib[n] is None: continue
        V, T, K = lib[n]; V = V * r["scale"] @ np.array(O.matrix(r["yaw_deg"], r["pitch_deg"], r["roll_deg"])).T + np.array([r["x_m"], r["y_m"], r["z_m"]]); S.append((r, V, T, K, V.min(0), V.max(0)))
    for i, (r, V, T, K, l0, h0) in enumerate(S):
        for q, W, U, L, l1, h1 in S[i + 1:]:
            lo, hi = np.maximum(l0, l1) - a.near, np.minimum(h0, h1) + a.near
            if (hi < lo).any(): continue
            c = lambda P, X: X[((P[X].max(1) >= lo) & (P[X].min(1) <= hi)).all(1)]; s = lambda P, X: ((P[X].max(1) >= lo) & (P[X].min(1) <= hi)).all(1); A, B = c(V, T), c(W, U)
            if not len(A) or not len(B): continue
            pairs += 1; X = np.vstack([V, W]); Y = np.vstack([A, B + len(V)]); N = np.r_[K[s(V, T)], L[s(W, U)]]; hit = [h for h in overlaps(X, Y) if (h[3] < len(A)) != (h[4] < len(A))]
            if not hit: continue
            bv = BVHTree.FromPolygons([tuple(p) for p in X], [tuple(map(int, t)) for t in Y]); G = {}
            for ar, at, nn, e, g in hit:
                if bv.ray_cast(Vector(at + nn * 4e-4), Vector(nn), .006)[0] is not None: continue
                k = tuple(np.round(nn, 1)) + (round(float(at @ nn), 2),); z = G.setdefault(k, [0., 0., at, nn, set()]); z[0] += ar; z[4] |= {N[e], N[g]}
                if ar > z[1]: z[1], z[2] = ar, at
            Z = sorted((z for z in G.values() if z[0] * 1e4 >= a.area), key=lambda z: -z[0])
            if Z: out.append(dict(a=r["id"], a_name=r["asset"], b=q["id"], b_name=q["asset"], places=[dict(cm2=round(z[0] * 1e4, 1), at=np.round(z[2], 3).tolist(), normal=np.round(z[3], 2).tolist(), materials=sorted(z[4])) for z in Z]))
    print("%s: %d pieces, %d pairs next to each other, %d pairs with faces in the same plane" % (D["name"], len(S), pairs, len(out)))
    for o in sorted(out, key=lambda o: -sum(z["cm2"] for z in o["places"]))[:40]: z = o["places"][0]; print("  ", o["a"], o["a_name"], "/", o["b"], o["b_name"], "%d places, %.0f cm2," % (len(o["places"]), sum(z["cm2"] for z in o["places"])), "largest %.0f cm2 at %s facing %s, %s" % (z["cm2"], [round(v, 2) for v in z["at"]], z["normal"], "/".join(z["materials"])))
    if a.json: json.dump(out, open(a.json, "w"), indent=1)
    sys.exit(1 if out else 0)


if __name__ == "__main__": main()
