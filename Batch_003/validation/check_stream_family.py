#!/usr/bin/env python3
"""Read-only check that the stream-family modules fit each other, from the exported FBX files (not from the generator).

Compares the open cut edge of every outlet with every inlet: ORRA-0141, 0142 (45 degree exit), 0154 and the 0158 rock inlet.
Reports the worst nearest-vertex distance both ways and the worst difference in the masks (wetness, moss, grime).
    python validation/check_stream_family.py            (needs bpy; also: blender -b -P ... )
Writes validation/stream_family_seams.json. Exit code 1 on failure (> 1 mm or > 0.05 mask difference).
"""
import bpy, json, math, os, sys
import numpy as np
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TOL, CTOL = .001, .05

def load(name):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.fbx_import(filepath=f"{B}/meshes/{name}.fbx"); o = bpy.data.objects[name]; me = o.data
    v = np.array([o.matrix_world @ x.co for x in me.vertices]); a = me.color_attributes[0]; c = np.zeros((len(v), 4)); n = np.zeros(len(v)); d = np.empty(len(a.data) * 4, np.float32); a.data.foreach_get("color", d); d = d.reshape(-1, 4)
    if a.domain == "CORNER": li = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", li); np.add.at(c, li, d); np.add.at(n, li, 1); c /= np.maximum(n, 1)[:, None]
    else: c = d
    return v, c

def edge(v, c, origin, heading):
    """Vertices on the cut plane, expressed as (lateral, z)."""
    h = np.array([math.cos(heading), math.sin(heading)]); r = v[:, :2] - origin; m = (np.abs(r @ h) < 2e-4) & (np.abs(r @ np.array([-h[1], h[0]])) < 1.51); return np.c_[r[m] @ np.array([-h[1], h[0]]), v[m, 2]], c[m]

R, A = 6., math.pi / 4; outs, ins = {}, {}
for name, ex in (("ORRA-0141_StreamBedStraight", ((4, 0), 0)), ("ORRA-0142_RiverBend45", ((R * math.sin(A), R - R * math.cos(A)), A)), ("ORRA-0154_RiverFordStones", ((4, 0), 0)), ("ORRA-0158_CliffRock", None)):
    v, c = load(name); ins[name] = edge(v, c, np.zeros(2), 0)
    if ex: outs[name] = edge(v, c, np.array(ex[0]), ex[1])
rows, ok = [], True
for a, (p, cp) in outs.items():
    for b, (q, cq) in ins.items():
        D = np.hypot(p[:, None, 0] - q[None, :, 0], p[:, None, 1] - q[None, :, 1]); g = max(D.min(1).max(), D.min(0).max())
        m = D < TOL; best = np.array([np.abs(cq[m[i]][:, :3] - cp[i, :3]).max(1).min() if m[i].any() else 0 for i in range(len(p))]); good = bool(g <= TOL and best.max() <= CTOL and len(p) > 60); ok &= good
        rows.append(dict(outlet=a, inlet=b, outlet_vertices=len(p), inlet_vertices=len(q), worst_gap_mm=round(float(g) * 1000, 4), worst_mask_difference=round(float(best.max()), 4), result="PASS" if good else "FAIL")); print(rows[-1])
json.dump(dict(check="stream family cross-module seams", tolerance_mm=TOL * 1000, mask_tolerance=CTOL, passed=ok, pairs=rows), open(f"{B}/validation/stream_family_seams.json", "w"), indent=1); sys.exit(0 if ok else 1)
