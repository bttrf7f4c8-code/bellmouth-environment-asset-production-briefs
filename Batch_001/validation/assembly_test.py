#!/usr/bin/env python3
"""Snap test: re-imports the exported FBX files (not the source meshes) and places them on the documented grid.

    python validation/assembly_test.py [--samples 48] [--threads 2]
Writes previews/_assembly_street.png, _assembly_street_eye.png and validation/assembly_report.json (gap/step at every joint).
"""
import os, sys, json, math, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, ROOT)
import bpy, numpy as np
from mathutils import Matrix, Vector
import orra_core as K
ap = argparse.ArgumentParser(); ap.add_argument("--samples", type=int, default=48); ap.add_argument("--threads", type=int, default=2); ap.add_argument("--no-render", action="store_true"); a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:])
man = {e["name"].split("_", 1)[1]: e for e in json.load(open(f"{ROOT}/manifest.json"))["assets"]}
bpy.ops.wm.read_factory_settings(use_empty=True); cache, placed = {}, []


def textured(name):
    """The importer creates bare materials with the slot names; rename them away so the textured ones can take the names."""
    m = bpy.data.materials.get(name)
    if m and not m.get("orra"): m.name = "imported_" + name
    t = K.get_material(name, f"{ROOT}/textures"); t["orra"] = 1; return t

def put(desc, x, y, z=0., deg=0.):
    me = cache.get(desc)
    if me is None:
        before = set(bpy.data.objects); bpy.ops.wm.fbx_import(filepath=f"{ROOT}/{man[desc]['files']['fbx']}"); new = [o for o in bpy.data.objects if o not in before]; o = next(o for o in new if not o.name.startswith("UCX_")); me = o.data; me.transform(o.matrix_world); names = [m.name for m in me.materials]
        for q in new: bpy.data.objects.remove(q)
        for i, slot in enumerate(man[desc]["material_slots"]): me.materials[i] = textured(slot)
        cache[desc] = me
    o = bpy.data.objects.new(f"{desc}_{len(placed)}", me); bpy.context.scene.collection.objects.link(o); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(deg), 4, "Z"); placed.append((desc, o)); return o

# carriageway: cobbles, crossing, gravel
for i, x in enumerate((-8, -4, 4, 8)): put("CobbleRoad_A" if i % 2 else "CobbleRoad_B", x, 0)
put("WetSettsCrossing", 0, 0); put("WetSettsCrossing_Puddles", 0, 0)
# north side (+Y): curb on y = 2, ramp at the crossing, pavement at +0.12
for x in (-10, -8, -6, -4): put("CurbStraight_2m", x, 2)
put("CurbCutRamp", -2, 2)
for x in (2, 4, 6): put("CurbStraight_2m", x, 2)
for i, x in enumerate((-9, -7, -5, -3, 3, 5, 7)): put("FlagPath_B" if i % 3 == 1 else "FlagPath_A", x, 3, .12)
for i, x in enumerate((-9, -7, -5, -3, -1, 1, 3, 5, 7)): put("FlagPath_A" if i % 3 else "FlagPath_B", x, 5, .12)
# street corner at the east end, curb turning north
put("CurvedCurb_R2Outer", 8, 2); a45 = man["CurvedCurb_R2Outer"]["snap"]["connections"][1]["pos_m"]; put("CurvedCurb_R2Outer", 8 + a45[0], 2 + a45[1], 0, 45); put("FlagPath_QuarterR2", 8, 4, .12, -90); put("FlagPath_A", 9, 5, .12); put("CurbStraight_2m", 10, 4, 0, 90)
# retaining wall with a mossy flight through it (both rise 0.8 m)
for i, x in enumerate((-10, -8, -6, -4, -2)): put("LowRetainingWall_B" if i % 2 else "LowRetainingWall_A", x, 6, .12)
put("MossySteps", 1, 6, .12, 90)
for i, x in enumerate((2, 4, 6, 8)): put("LowRetainingWall_A" if i % 2 else "LowRetainingWall_B", x, 6, .12)
# south side (-Y): drainage channel with a grate, curb, pavement (turned 180 degrees)
for x in (10, 8, 6, 4, 1.5, -.5, -2.5, -4.5, -6.5): put("DrainageChannel", x, -2, 0, 180)
put("DrainGrate", 2, -2, 0, 180)
for x in range(10, -9, -2): put("CurbStraight_2m", x, -2.5, 0, 180)
for i, x in enumerate(range(-9, 10, 2)): put("FlagPath_A" if i % 2 else "FlagPath_B", x, -3.5, .12, 180)
bpy.context.view_layer.update()

# joints: for each pair of neighbours compare the walking surface on both sides of the shared edge
from mathutils.bvhtree import BVHTree
def ray(objs, x, y):
    best = None
    for o in objs:
        inv = o.matrix_world.inverted(); h = o.ray_cast(inv @ Vector((x, y, 3)), (inv.to_3x3() @ Vector((0, 0, -1))).normalized())
        if h[0]: z = (o.matrix_world @ h[1]).z; best = z if best is None else max(best, z)
    return best
solid = [o for d, o in placed if "Puddles" not in d]; rep = []
def joint(name, pts, nrm, e=.03):
    st, miss = [], 0
    for q in pts:
        x, y, *n = q; n = n or nrm
        z0, z1 = ray(solid, x - n[0] * e, y - n[1] * e), ray(solid, x + n[0] * e, y + n[1] * e)
        if z0 is None or z1 is None: miss += 1
        else: st.append(abs(z1 - z0))
    rep.append(dict(joint=name, samples=len(pts), holes=miss, median_step_mm=round(1000 * float(np.median(st)), 1) if st else None, p95_step_mm=round(1000 * float(np.percentile(st, 95)), 1) if st else None)); print(rep[-1])
ys = np.linspace(-1.8, 1.8, 60)
joint("cobble B|A x=-6", [(-6, y) for y in ys], (1, 0)); joint("cobble A|setts crossing x=-2", [(-2, y) for y in ys], (1, 0)); joint("setts crossing|cobble B x=2", [(2, y) for y in ys], (1, 0)); joint("cobble B|A x=6", [(6, y) for y in ys], (1, 0))
joint("curb|pavement y=2", [(x, 2) for x in np.linspace(-9.8, -2.2, 80)], (0, 1)); joint("pavement|pavement x=-8", [(-8, y) for y in np.linspace(2.1, 5.9, 60)], (1, 0)); joint("ramp|pavement y=4", [(x, 4) for x in np.linspace(-1.9, 1.9, 60)], (0, 1)); joint("ramp|pavement x=2", [(2, y) for y in np.linspace(2.1, 3.9, 40)], (1, 0))
joint("road|channel y=-2", [(x, -2) for x in np.linspace(-8, 9.5, 90)], (0, -1), .02); joint("curb|pavement y=-2.5", [(x, -2.5) for x in np.linspace(-8, 9.5, 90)], (0, -1)); joint("curved curb|quarter paving", [(8 + 2 * math.sin(t), 4 - 2 * math.cos(t), math.sin(t), -math.cos(t)) for t in np.linspace(.1, 1.45, 40)], (0, 1), .02)
json.dump(dict(source="re-imported FBX", placed=len(placed), unit="mm", joints=rep), open(f"{HERE}/assembly_report.json", "w"), indent=1)
if not a.no_render:
    K.setup_render(1600, 900, a.samples, a.threads); s = bpy.context.scene
    for n in ("PV_Cube1m",): bpy.data.objects[n].hide_render = True
    bpy.data.objects["PV_Ground"].location = (0, 0, -.13); bpy.data.objects["PV_Figure"].location = (2.9, 3.0, .125); cam = bpy.data.objects["PV_Cam"]
    # stand-in soil behind the wall so the scene is readable; preview only
    for nm, x0, x1 in (("soilW", -10, 0), ("soilE", 2, 10)): me = bpy.data.meshes.new(nm); me.from_pydata([(x0, 6.38, .90), (x1, 6.38, .90), (x1, 14, 1.3), (x0, 14, 1.3)], [], [[0, 1, 2, 3]]); me.materials.append(bpy.data.materials["PV_Grey"]); o = bpy.data.objects.new(nm, me); s.collection.objects.link(o)
    for nm, p, t, l in (("_assembly_street", (13.5, -8.5, 5.2), (0, 1.6, .2), 34), ("_assembly_street_eye", (9.2, -1.1, 1.65), (-2.5, 2.6, .55), 30)): cam.data.lens = l; cam.location = p; cam.rotation_euler = (Vector(t) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); s.render.filepath = f"{ROOT}/previews/{nm}.png"; bpy.ops.render.render(write_still=True)
