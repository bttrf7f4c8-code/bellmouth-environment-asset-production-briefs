"""Reads one piece from its FBX file: visible triangles with their material, and the UCX_ hulls. Metres, Z up, fronts face -Y, as in the manifests. Needs Blender's Python module (bpy) and numpy."""
import os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class Mesh:
    """V points, T triangles, M material number of every triangle, names of the materials, hulls [(points, faces)]."""
    def __init__(s, V, T, M, names, hulls): s.V, s.T, s.M, s.names, s.hulls = V, T, M, names, hulls
    @property
    def tris(s): return s.V[s.T]


def load(path):
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); V, T, M, names, hulls, n = [], [], [], [], [], 0
    for o in sorted((o for o in bpy.data.objects if o.type == "MESH"), key=lambda o: o.name):
        W = np.array(o.matrix_world); d = o.data; P = np.empty(len(d.vertices) * 3); d.vertices.foreach_get("co", P); P = P.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]
        if o.name.startswith("UCX"): hulls.append((P, [tuple(p.vertices) for p in d.polygons])); continue
        d.calc_loop_triangles(); t = np.empty(len(d.loop_triangles) * 3, int); d.loop_triangles.foreach_get("vertices", t); m = np.empty(len(d.loop_triangles), int); d.loop_triangles.foreach_get("material_index", m); own = [x.name if x else "none" for x in d.materials] or ["none"]
        for k in own:
            if k not in names: names.append(k)
        V.append(P); T.append(t.reshape(-1, 3) + n); M.append(np.array([names.index(k) for k in own])[m]); n += len(P)
    return Mesh(np.vstack(V), np.vstack(T), np.concatenate(M), names, hulls)
