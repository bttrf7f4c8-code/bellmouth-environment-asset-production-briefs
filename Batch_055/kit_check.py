#!/usr/bin/env python3
"""Measures how every piece meets its neighbours on the grid.     python kit_check.py [name part,...]      Needs bpy.   Writes validation/joints.txt.

For every piece with a module size the finished FBX is read and, at each side that has a connection point, two numbers are taken:
  gap   how far the visible mesh stays away from the end plane (it should be 0 to a few millimetres),
  over  how far it goes past the end plane (posts, rails and shingles that are meant to lie in the neighbour do that; the text says so).
Walls, gables and storeys are also measured at the wall head. Nothing is changed."""
import json, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__))
import bpy, numpy as np
def verts(f):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f); P = []
    for o in bpy.data.objects:
        if o.type == "MESH" and not o.name.startswith("UCX"): M = np.array(o.matrix_world); v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); P.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])
    return np.vstack(P)
SIDES = ("start", "end", "side_start", "side_end", "edge_x0", "edge_x1", "edge_y0", "edge_y1", "head", "floor", "wall", "top", "outer_end", "access")
L = ["Gap and overlap at the connection planes, in millimetres. Measured on the FBX files.", ""]
for a in json.load(open(f"{HERE}/manifest.json"))["assets"]:
    if not a["snap"].get("module_m") or (PICK and not any(p in a["name"] for p in PICK)): continue
    P = verts(f"{HERE}/{a['files']['fbx']}"); r = []
    for c in a["snap"]["connections"]:
        if c["name"] not in SIDES: continue
        d = np.array(c["dir"], float); d = d / np.linalg.norm(d); k = (P - np.array(c["pos_m"])) @ d; m = k.max(); r.append(f"{c['name']} {'gap ' + format(-m * 1000, '.1f') if m <= 0 else 'over ' + format(m * 1000, '.1f')}")
    L.append(f"{a['name']}: " + ", ".join(r)); print(L[-1], flush=True)
if not PICK: os.makedirs(f"{HERE}/validation", exist_ok=True); open(f"{HERE}/validation/joints.txt", "w").write("\n".join(L) + "\n")
