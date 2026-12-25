#!/usr/bin/env python3
"""Joints of the two repeating plants, measured on the exported FBX.   python validation/joint_check.py
Hedge: two modules side by side; rays along Y must be blocked as often around the joint as in the middle of a module.
Vine: every stem that leaves the module at x = 2 must continue at x = 0 (distance between the centres of the open end rings, and their direction)."""
import bpy, json, os, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = {}
def load(n):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{D}/meshes/{n}.fbx"); o = [x for x in bpy.data.objects if x.type == "MESH" and not x.name.startswith("UCX")][0]; return np.array([o.matrix_world @ v.co for v in o.data.vertices]), [list(p.vertices) for p in o.data.polygons], [o.data.materials[p.material_index].name for p in o.data.polygons]
V, F, _ = load("ORRA-0180_WindbreakHedge_2m"); k = len(V); T = BVHTree.FromPolygons([Vector(v) for v in np.r_[V, V + [2, 0, 0]]], F + [[i + k for i in f] for f in F]); r = np.random.default_rng(1)
def blocked(x0, x1): p = np.c_[r.uniform(x0, x1, 4000), r.uniform(.45, 1.65, 4000)]; return float(np.mean([T.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))[0] is not None for x, z in p]))
def depth(x0, x1): p = np.c_[r.uniform(x0, x1, 4000), r.uniform(.45, 1.65, 4000)]; h = [T.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))[0] for x, z in p]; return float(np.median([q.y for q in h if q]))
R["ORRA-0180_WindbreakHedge_2m"] = dict(blocked_at_joint=blocked(1.85, 2.15), blocked_mid_module=blocked(.85, 1.15), median_front_y_joint_m=round(depth(1.85, 2.15), 3), median_front_y_mid_m=round(depth(.85, 1.15), 3))
V, F, M = load("ORRA-0197_RailingVine_2m"); key = {}; V = V.round(5); ids = np.array([key.setdefault(tuple(v), len(key)) for v in V]); C = np.array(list(key)); E = {}
for f, m in zip(F, M):
    if "Bark" in m:
        for a, b in zip(f, f[1:] + f[:1]): e = tuple(sorted((ids[a], ids[b]))); E[e] = E.get(e, 0) + 1
adj = {}
for (a, b), n in E.items():
    if n == 1: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
rings, seen = [], set()
for a in adj:
    if a in seen: continue
    st, c = [a], []
    while st:
        q = st.pop()
        if q not in seen: seen.add(q); c.append(q); st += adj[q]
    P = C[c]; w = np.linalg.svd(P - P.mean(0))[2][2]; rings.append((P.mean(0), w * np.sign(w[0]), len(c)))
A = [q for q in rings if q[0][0] < .1]; B = [q for q in rings if q[0][0] > 1.9]; J = []
for c, w, n in B: d = [np.linalg.norm(c - [2, 0, 0] - q[0]) for q in A]; i = int(np.argmin(d)); J.append(dict(centre_gap_mm=round(d[i] * 1000, 2), direction_change_deg=round(float(np.degrees(np.arccos(min(1, abs(w @ A[i][1]))))), 1), edges=n))
R["ORRA-0197_RailingVine_2m"] = dict(stems_start=len(A), stems_end=len(B), joints=J)
h = R["ORRA-0180_WindbreakHedge_2m"]; ok = abs(h["blocked_at_joint"] - h["blocked_mid_module"]) < .01 and len(A) == len(B) == 3 and all(j["centre_gap_mm"] < 1.5 and j["direction_change_deg"] < 12 for j in J)
R["result"] = "PASS" if ok else "FAIL"; json.dump(R, open(f"{D}/validation/joint_report.json", "w"), indent=1); print(json.dumps(R, indent=1))
