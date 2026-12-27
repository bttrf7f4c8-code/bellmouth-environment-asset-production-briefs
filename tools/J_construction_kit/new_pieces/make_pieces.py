#!/usr/bin/env python3
"""Makes the five joint covers of the construction kit: python tools/J_construction_kit/new_pieces/make_pieces.py [--previews] [--out folder]      Needs bpy.

KIT_JointLath_3m, _1m5     timber lath on the inside of two wall panels, over the joint of their end posts
KIT_JointMortar_3m, _1m5   mortar between the end stones of two stone wall panels; inside the wall, seen only in the bed joints
KIT_JointMortar_Gate       mortar between the pier of the hoop gate 1737 and a yard wall, which leave 49 mm between them
Writes meshes/*.fbx, manifest.json and previews/*.png. Same materials as the walls (M_BM_TimberWeathered, M_BM_TimberEndGrain, M_BM_JointGrit): nothing new to set up."""
import argparse, json, os, sys
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); sys.path.insert(0, os.path.join(ROOT, "tools", "A_building_generator")); ARGV, sys.argv = sys.argv[1:], sys.argv[:1]
import numpy as np, bpy
import orra_core as core
TIMBER, END, IRON, GRIT = "M_BM_TimberWeathered", "M_BM_TimberEndGrain", "M_BM_CastIron", "M_BM_JointGrit"; HALF = .045          # half width: covers the deepest gap between two end stones (41 mm)
UP = np.array([[0., 1, 0], [0, 0, 1], [1, 0, 0]])         # core.block runs its grain along local X: here X stands upright
JOINT = lambda h: [("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, h), (0, 0, 1))]


def lath(h, seed):
    b = core.Buf(); r = np.random.default_rng(seed); y0, y1 = .150, .196; core.block(b, (h - .022, 2 * HALF, y1 - y0), (0, (y0 + y1) / 2, (h - .004) / 2 + .003), UP, mat=TIMBER, seed=seed, r=.005, step=.30, amp=.0012, freq=4., grime=.45)
    for k, z in enumerate(np.linspace(.18, h - .22, 3 if h < 2 else 5)): core.tube(b, [(r.uniform(-.006, .006) + .022 * (-1) ** k, y1 - .004, z), (.022 * (-1) ** k, y1 + .0022, z)], .0055, mat=IRON, seg=8, seed=seed + k)          # nail heads
    return dict(buf=b, hulls=[core.box_hull(-HALF, HALF, y0, y1, .012, h - .011)], pivot="grid point between two wall panels, floor level", connections=JOINT(h), h=h,
                notes="Lath over the joint of two wall panels, on the inside: closes the slit between their end posts (up to 6 mm between timber panels, more beside stone and iron). Same grid point and same turn as the panel on its right. Stands 13 to 35 mm in front of the posts.")


def mortar(h, seed):
    b = core.Buf(); core.block(b, (h - .025, 2 * HALF, .176), (0, .150, h / 2 - .0025), UP, mat=GRIT, seed=seed, r=.004, step=.25, amp=.003, freq=6., grime=.7)
    return dict(buf=b, hulls=[core.box_hull(-HALF, HALF, .062, .238, .01, h - .015)], pivot="grid point between two stone wall panels, floor level", connections=JOINT(h), h=h,
                notes="Mortar between the end stones of two stone wall panels. It stands inside the wall, 62 mm behind the face, and closes the holes at the bed joints (up to 80 mm wide, one joint high). Same grid point and same turn as the panel on its right.")


def gate(h, seed):
    b = core.Buf(); core.block(b, (h + .30, .32, .14), (-.015, 0, (h - .30) / 2), np.array([[0., 0, 1], [0, 1, 0], [-1, 0, 0]]).T, mat=GRIT, seed=seed, r=.004, step=.25, amp=.003, freq=6., grime=.7)
    return dict(buf=b, hulls=[core.box_hull(-.085, .055, -.16, .16, -.30, h)], pivot="grid point between the gate and the yard wall, foot of the gate", connections=[("gate", (0, 0, 0), (-1, 0, 0)), ("wall", (0, 0, 0), (1, 0, 0))], h=h,
                notes="Mortar between the pier of the hoop gate ORRA-1737 and a yard wall. The pier ends 49 mm before the grid line; this fills the space, 4 to 5 cm behind the faces of the wall, from 0.30 m below the ground up to the cap of the pier. +X points from the gate to the wall.")


PIECES = [("KIT_JointLath_3m", "Joint lath for timber walls, storey", lath, 3.), ("KIT_JointLath_1m5", "Joint lath for timber walls, half storey", lath, 1.5), ("KIT_JointMortar_3m", "Joint mortar for stone walls, storey", mortar, 3.), ("KIT_JointMortar_1m5", "Joint mortar for stone walls, half storey", mortar, 1.5),
          ("KIT_JointMortar_Gate", "Joint mortar between gate pier and yard wall", gate, 1.355)]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--out", default=HERE); p.add_argument("--previews", action="store_true"); a = p.parse_args(ARGV); tex = os.path.join(ROOT, "Batch_018", "textures")
    for d in ("meshes", "previews"): os.makedirs(os.path.join(a.out, d), exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.unit_settings.system = "METRIC"; E, objs = [], []; r4 = lambda v: [round(float(x), 4) for x in v]
    for name, title, fn, h in PIECES:
        d = fn(h, core.key_seed(name)); me = core.to_mesh(name, d["buf"], tex); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); H = []
        for k, pts in enumerate(d["hulls"]): m = core.hull_mesh("UCX_%s_%02d" % (name, k), pts); q = bpy.data.objects.new(m.name, m); q.hide_render = True; sc.collection.objects.link(q); H.append(q)
        core.export_fbx(os.path.join(a.out, "meshes", name + ".fbx"), [o] + H); v, t, sha = core.mesh_stats(me); lo, hi = v.min(0), v.max(0); objs.append(o)
        E.append(dict(asset_id=name, name=name, asset_name=title, role="joint cover", category="Player settlement construction kit", kind="static_mesh", files=dict(fbx="meshes/%s.fbx" % name, preview="previews/%s.png" % name), dimensions_m=r4(hi - lo), bounds_min_m=r4(lo), bounds_max_m=r4(hi), snap=dict(grid_m=.5, module_m=None, tiles_along=[], connections=[dict(name=n, pos_m=list(c), dir=list(e)) for n, c, e in d["connections"]]),
                      pivot=d["pivot"], material_slots=list(d["buf"].mats), uv_sets=["UVMap"], triangles=t, vertices=len(v), geometry_sha256=sha, collision=dict(type="UCX convex hulls", hulls=len(H)), lod="Nanite on, no manual LODs", provenance=core.PROVENANCE, status="built", unverified=["Unreal Engine import and in-engine look"], notes=d["notes"])); print(name, t, "triangles", r4(hi - lo))
    with open(os.path.join(ROOT, "Batch_018", "manifest.json"), encoding="utf-8") as f: mats = [m for m in json.load(f)["materials"] if m["name"] in {n for e in E for n in e["material_slots"]}]
    for m in mats: m["textures"] = {k: "../../../Batch_018/" + v for k, v in m["textures"].items()}          # shared set, nothing copied
    with open(os.path.join(a.out, "manifest.json"), "w", encoding="utf-8") as f: json.dump(dict(schema="orra-batch-manifest/1", batch="J_construction_kit/new_pieces", title="Joint covers for the construction kit ORRA-0221 to 0240 (not in the asset list, so without row numbers)", units="m", axes="Blender Z-up, metres. FBX: centimetres, Y-up. Expected in Unreal: X = Blender X, Y = -Blender Y, Z = Z.", generator="make_pieces.py + tools/A_building_generator/orra_core.py", materials=mats, assets=E), f, indent=1)
    if a.previews:
        core.setup_render(600, 960, 24, 2)
        for o in objs: core.frame_preview([o], os.path.join(a.out, "previews", o.name + ".png"), az=62., fill=2.1, refs=False)


if __name__ == "__main__": main()
