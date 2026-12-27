"""end_rays.py <batch folder> [names,comma] : looks into the ends of the finished FBX files with straight rays, 1 cm apart, and measures the area where the first thing seen is the INSIDE of a stone, beam or other body.

open_ends.py searches outlines; this check does not know outlines at all, so a mistake there does not repeat here. Ground sheets, leaves, glass and water are not counted (they are single sheets by design).
Prints one line per piece with more than --min cm2 (default 30) at one of its four ends."""
import argparse, collections, glob, os, sys
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from open_ends import GROUND, SHEETS


def measure(path, step=.01, depth=.6):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path)
    o = next(x for x in bpy.data.objects if x.type == "MESH" and not x.name.startswith("UCX")); me = o.data; mw = o.matrix_world; R = mw.to_3x3(); V = [mw @ v.co for v in me.vertices]; A = np.array(V); lo, hi = A.min(0), A.max(0)
    tree = BVHTree.FromPolygons(V, [tuple(p.vertices) for p in me.polygons]); names = [m.name for m in me.materials]; skip = [any(k in n for k in GROUND + SHEETS) for n in names]; out = {}
    for ax in (0, 1):
        for side, face in ((-1, lo[ax]), (1, hi[ax])):
            c = collections.Counter(); d = Vector((0, 0, 0)); d[ax] = -side
            for u in np.arange(lo[1 - ax] + step / 2, hi[1 - ax], step):
                for z in np.arange(lo[2] + step / 2, hi[2], step):
                    p = Vector((0, 0, z)); p[ax] = face + side * .01; p[1 - ax] = u; h = tree.ray_cast(p, d, depth)
                    if h[0] is None: continue
                    f = me.polygons[h[2]]
                    if (R @ f.normal).normalized()[ax] * side < -.02 and not skip[f.material_index]: c[names[f.material_index]] += 1
            out["XY"[ax] + ("-" if side < 0 else "+")] = {k: round(n * step * step * 1e4) for k, n in c.items()}
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("batch"); a.add_argument("names", nargs="?", default=""); a.add_argument("--min", type=float, default=30.); a.add_argument("--step", type=float, default=.01, help="distance between the rays in m"); a = a.parse_args(); want = set(filter(None, a.names.split(","))); n = bad = 0
    for p in sorted(glob.glob(os.path.join(a.batch, "meshes", "*.fbx"))):
        k = os.path.basename(p)[:-4]
        if want and k.partition("_")[2] not in want: continue
        n += 1; r = {e: m for e, m in measure(p, a.step).items() if sum(m.values()) >= a.min}
        if r: bad += 1; print("INSIDE", k, " | ".join(f"{e} {sum(m.values())} cm2 " + ", ".join(f"{q[5:]} {w}" for q, w in sorted(m.items(), key=lambda t: -t[1])[:3]) for e, m in r.items()), flush=True)
    print(n, "files,", bad, "with a view into a body")
