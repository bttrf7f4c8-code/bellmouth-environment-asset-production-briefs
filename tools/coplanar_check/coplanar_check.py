"""Finds faces that lie in the same plane, look the same way and cover each other: they flicker in Unreal and render black in Blender.
    python tools/coplanar_check/coplanar_check.py Batch_0NN [--only name|number,...] [--area 2] [--depth .0002] [--json out.json]
Reads the FBX files of a batch, changes nothing. --area: smallest overlap in cm2 that is reported (sum per mesh and plane); --depth: how far apart
two planes may lie and still count as one, in metres. Exit code 1 if something was found.
Two faces that look at each other (a box standing on another) are hidden and are not reported; nor is an overlap that is buried under a third body: the
tool shoots a short ray outwards and drops points that are covered within 3 mm."""
import argparse, glob, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from orra_settle import overlaps

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("batch"); ap.add_argument("--only", default=""); ap.add_argument("--area", type=float, default=2.); ap.add_argument("--depth", type=float, default=2e-4); ap.add_argument("--json", default=""); a = ap.parse_args(); import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
    root = a.batch if os.path.isdir(a.batch) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", a.batch); fs = sorted(glob.glob(os.path.join(root, "meshes", "ORRA-*.fbx"))); w = [x for x in a.only.split(",") if x]; fs = [f for f in fs if not w or any(x in os.path.basename(f) for x in w)]; bad = 0; out = {}
    for f in fs:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f); name = os.path.splitext(os.path.basename(f))[0]
        for ob in bpy.data.objects:
            if ob.type != "MESH" or ob.name.startswith(("UCX_", "UBX_", "UCP_", "USP_")): continue
            me = ob.data; me.calc_loop_triangles(); M = np.array(ob.matrix_world); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); V = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get("vertices", t); T = t.reshape(-1, 3); mi = np.empty(len(T), int); me.loop_triangles.foreach_get("material_index", mi); R = overlaps(V, T, a.depth)
            if not R: continue
            bv = BVHTree.FromPolygons([tuple(p) for p in V], [tuple(map(int, q)) for q in T]); G = {}
            for ar, p, N, i, j in R:
                if bv.ray_cast(Vector(p + N * 4e-4), Vector(N), .006)[0] is not None: continue          # covered by something else
                k = (tuple(np.round(p / .15).astype(int)), tuple(np.round(N, 1))); g = G.setdefault(k, [0., 0., p, N, set()]); g[0] += ar; g[4] |= {me.materials[mi[i]].name, me.materials[mi[j]].name}
                if ar > g[1]: g[1], g[2] = ar, p
            L = sorted((g for g in G.values() if g[0] * 1e4 >= a.area), key=lambda g: -g[0]); tot = sum(g[0] for g in L)
            if L:
                bad += 1; out[name] = [dict(cm2=round(g[0] * 1e4, 1), at=np.round(g[2], 3).tolist(), normal=np.round(g[3], 2).tolist(), materials=sorted(g[4])) for g in L]
                print(f"{name}: {len(L)} places, {tot * 1e4:.0f} cm2 | " + " | ".join(f"{g[0] * 1e4:.0f} cm2 at {np.round(g[2], 2).tolist()} facing {np.round(g[3], 1).tolist()} {'/'.join(x.replace('M_BM_', '') for x in sorted(g[4]))}" for g in L[:3]), flush=True)
    print(f"{os.path.basename(os.path.normpath(root))}: {len(fs)} files, {bad} with faces in the same plane")
    if a.json: json.dump(out, open(a.json, "w"), indent=1)
    sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
