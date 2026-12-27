#!/usr/bin/env python3
"""ORRA Batch_068 - Local wildlife: in shelter (V4, ORRA-1921 to 1940), by the water (V5, ORRA-2421 to 2440), other rest poses (V6, ORRA-2921 to 2940).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 1934,2434  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import csv, importlib, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import orra_core as core
from orra_core import *
from orra_fittings import *
from pose_base import *
core.settle = lambda buf, **k: buf                          # fur and feathers are thousands of loose locks: nothing to settle

WILD = "Local wildlife and environmental life"
JOINTS, NOW = {}, [""]
def named(fn, tag):
    """Remembers which asset is being built, so that the joint list carries asset names."""
    def call(seed, **kw): NOW[0] = tag; return fn(seed, **kw)
    return call
def auto_close(b):
    """Close-up that fills the picture whatever the size of the piece."""
    V = b.arrays()[0]; lo, hi = V.min(0), V.max(0); return dict(at=tuple((lo + hi) / 2), dist=float(np.linalg.norm(hi - lo)) * 1.35, az=-62, pitch=18)

def beast(fn, zm, lens=60, fill=.80, az=-62, hulls=None, up=.18, notes="", close=None, pivot="between the feet at ground level, looking along +X", **v):
    """Common record for an animal: collision from simple boxes, camera from the front side."""
    def build(seed, **kw):
        d = fn(seed, **kw); V = np.concatenate(d["buf"].V); JOINTS.update({NOW[0]: d["joints"]} if d.get("joints") else {}); lo, hi = V.min(0), V.max(0); h = hulls or d.get("hulls") or [box_hull(lo[0], hi[0], lo[1], hi[1], max(lo[2], 0), hi[2])]; return res(d["buf"], h, pivot=pivot, view=dict(small(zm, lens, fill, up, az=az), **v), close=close or auto_close(d["buf"]), notes=notes, joints=d.get("joints"))
    return build
B = FBatch("Batch_068", "Local wildlife: in shelter, by the water, other rest poses", __file__, grid=.05)
NAMES = ["Small shorebird resting mesh", "Long-legged marsh bird static mesh", "River duck resting mesh", "Forest songbird perched mesh", "Moth resting wing mesh", "Large twilight butterfly mesh", "Dragonfly resting mesh", "Coastal crab model", "Freshwater fish neutral model", "School of small fish visual mesh",
         "Small snail shell cluster", "Lizard resting mesh", "Hare neutral pose mesh", "Small fox neutral pose mesh", "Grazing goat analogue neutral mesh", "Pack animal neutral base mesh", "Tidepool anemone analogue", "Clam shell pair", "Bird nest prop", "Burrow entrance ground prop"]
MODULES = ("rest_birds", "rest_wings", "rest_nests", "rest_beasts", "rest_herd", "rest_scaly", "rest_shells")      # each has ROWS = [(number, "ShortName", mesh function, dict for beast(...), dict(role="companion", keyword arguments of the function))]
for m in MODULES:
    if not os.path.exists(f"{HERE}/{m}.py"): continue
    for num, desc, fn, look, more in importlib.import_module(m).ROWS:
        more = dict(more); more.update(more.pop("kw", {})); role = more.pop("role", "primary"); nm = NAMES[(num - 421) % 500]; B.add(num, desc, nm, WILD, beast(fn, **look), role=role, priority="P3_Lore_Wildlife", lod="see README: Nanite for the still mesh, own LODs when rigged", **more)
for it in B.items: it["fn"] = named(it["fn"], f"ORRA-{it['num']:04d}_{it['desc']}")
def main():
    JOINTS.clear(); r = B.run()
    if JOINTS and not B.a.only: json.dump(dict(note="Suggested joint positions in metres, axes as in the FBX file (X forward, Z up); left side only, mirror them in Y where the pose is symmetric. The meshes are not skinned.", assets=dict(sorted(JOINTS.items()))), open(os.path.join(B.out, "rig_joints.json"), "w"), indent=1)
    return r
if __name__ == "__main__": main()
