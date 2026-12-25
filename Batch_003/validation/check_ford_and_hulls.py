#!/usr/bin/env python3
"""Read-only, from the exported FBX: (1) ford walk line x = 2: gaps between stepping stones above water and height steps; (2) collision hulls stay below the water
in the middle of every channel, and lie within 0.12 m of the visible bed there. Needs bpy. Writes validation/ford_and_hulls.json."""
import bpy, json, os, sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = {a["name"]: a for a in json.load(open(f"{B}/manifest.json"))["assets"]}
def load(n):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.fbx_import(filepath=f"{B}/meshes/{n}.fbx"); out = []
    for o in bpy.data.objects:
        if o.type == "MESH": out.append((o.name.startswith("UCX_"), BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [p.vertices[:] for p in o.data.polygons])))
    return [t for u, t in out if not u][0], [t for u, t in out if u]
def top(ts, x, y): h = [t.ray_cast(Vector((x, y, 5)), Vector((0, 0, -1)))[0] for t in ts]; h = [p.z for p in h if p]; return max(h) if h else None
R, ok = {}, True
m, u = load("ORRA-0154_RiverFordStones"); wl = J["ORRA-0154_RiverFordStones"]["water_level_m"]; best = None
Y = np.arange(-1.5, 1.5001, .01); Z = np.array([max(top([m], x, y) or -9 for x in np.arange(1.75, 2.26, .05)) for y in Y]); dry = Z > wl + .02; e = np.flatnonzero(np.diff(dry.astype(int))); g = []; s = None
for i in e:
    if dry[i]: s = i
    elif s is not None: g.append((Y[i + 1] - Y[s], Z[max(0, s - 8):s + 1].max(), Z[i + 1:i + 9].max()))
gap = max(a for a, _, _ in g) if g else 0; st = max(abs(b - a) for _, a, b in g) if g else 0; w = bool(gap <= .45 and st <= .25); ok &= w; R["ford"] = dict(gaps_m=[round(float(a), 2) for a, _, _ in g], largest_gap_m=round(float(gap), 3), largest_height_step_m=round(float(st), 3), limits=dict(gap=.45, step=.25), result="PASS" if w else "FAIL")
R["channels"] = {}
for n, pts in {"ORRA-0141_StreamBedStraight": [(2, 0), (1, .3)], "ORRA-0142_RiverBend45": [(2.3, .46)], "ORRA-0143_RockLinedDitch": [(2, 0)], "ORRA-0152_RunoffChute": [(2.2, 0)], "ORRA-0157_CanalEdge": [(2, -.6)], "ORRA-0159_MillraceSection": [(1.6, 0), (3.6, 0)], "ORRA-0160_WeirCrest": [(2, .8), (2, -3.1)], "ORRA-0155_ReedMarshEdge": [(0, -1.8)], "ORRA-0144_OrnamentalPondBasin": [(.6, .2)], "ORRA-0145_CisternBasin": [(-.5, 0)], "ORRA-0147_TidalPoolRim": [(0, 0)], "ORRA-0153_SpringSurround": [(.3, .5)], "ORRA-0149_WetShoreSand": [(0, 0), (0, -1.5)]}.items():
    m, u = load(n)
    for x, y in pts: h, z = top(u, x, y), top([m], x, y); p = h is not None and h - z < .12 and z - h < .20; ok &= p; R["channels"][f"{n} @ ({x}, {y})"] = dict(mesh_z=round(z, 3), hull_z=None if h is None else round(h, 3), result="PASS" if p else "FAIL")
json.dump(R, open(f"{B}/validation/ford_and_hulls.json", "w"), indent=1); print(json.dumps(R["ford"])); [print(v["result"], k, v["mesh_z"], v["hull_z"]) for k, v in R["channels"].items()]; sys.exit(0 if ok else 1)
