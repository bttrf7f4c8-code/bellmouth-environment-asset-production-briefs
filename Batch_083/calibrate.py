#!/usr/bin/env python3
"""Measures every level of detail against level 0 at the distance where it takes over, and sets how much the remaining leaves grow.

    python calibrate.py                  all 76 plants, writes lod_table.json (then: generator.py, make_plan.py)
    python calibrate.py 0162,1195        some of them
    python calibrate.py missing          those that are not in the table yet

Picture scale: screen 1080 pixels high, 90 degrees wide. Level 0 and the reduced mesh are drawn in the same light from four sides at that scale; compared are
  cover   = pixels covered by the plant, reduced mesh / level 0 (wanted: 1.00)
  shape   = overlap of the two outlines (1 = the same pixels)
  colour  = difference of the mean colour, 0 to 255
The growth of the leaves is changed until cover is within 1.5 %."""
import json, math, os, sys
ONLY = [q for q in (sys.argv[1] if len(sys.argv) > 1 else "").split(",") if q]; sys.argv = sys.argv[:1]
import generator as G
import bpy, numpy as np
from mathutils import Vector, Matrix
from leaf_lod import load, reduce, soup
import orra_core as core
from orra_flora import FBuf
HERE = G.HERE; TABLE = f"{HERE}/lod_table.json"; DIRS = (20, 110, 200, 290); PX = 540.; TMP = os.environ.get("TMPDIR", "/tmp")


def buf(a, soups):
    b = FBuf(); b.mats = list(a["slots"])
    for q in soups:
        for m in np.unique(q["M"]): i = np.nonzero(q["M"] == m)[0]; u, f = np.unique(q["F"][i], return_inverse=True); b.add(q["V"][u], f.reshape(-1, 3), q["U"][i], q["C"][u], a["slots"][m], q["N"][u], q["W"][u])
    return b


def show(name, b):
    me = core.to_mesh(name, b, f"{HERE}/textures"); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.hide_render = True; return o


def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = 24; s.cycles.use_denoising = False; s.cycles.max_bounces = 3; s.cycles.transparent_max_bounces = 16; s.render.film_transparent = True; s.render.threads_mode = "FIXED"; s.render.threads = 2; s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGBA"; s.view_settings.view_transform = "Standard"; s.render.use_persistent_data = True
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.42, .46, .56, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.
    l = bpy.data.lights.new("sun", "SUN"); l.energy = 3.; l.color = (1, .78, .52); l.angle = .02; q = bpy.data.objects.new("sun", l); q.rotation_euler = (math.radians(74), 0, math.radians(35)); s.collection.objects.link(q)
    c = bpy.data.cameras.new("c"); c.type = "ORTHO"; o = bpy.data.objects.new("c", c); s.collection.objects.link(o); s.camera = o; return s, o


def shots(s, cam, o, lo, hi, d):
    """Pictures from four sides at the scale of distance d: (4, h, w, 4), alpha premultiplied, linear in the file values."""
    c = (lo + hi) / 2; r = float(np.linalg.norm((hi - lo)[:2])) * .56; hz = float(hi[2] - lo[2]) * .56; sc = PX / d; w, h = max(12, math.ceil(2 * r * sc)), max(12, math.ceil(2 * hz * sc)); s.render.resolution_x, s.render.resolution_y = w, h; s.render.resolution_percentage = 100; cam.data.ortho_scale = max(w, h) / sc; o.hide_render = False; out = []
    for a in DIRS:
        v = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), .10)).normalized(); cam.matrix_world = Matrix.Translation(Vector(c) + v * 60) @ v.to_track_quat("Z", "Y").to_matrix().to_4x4(); cam.data.clip_end = 200; p = f"{TMP}/lodcal_{os.getpid()}.png"; s.render.filepath = p; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(p); q = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(q); bpy.data.images.remove(im); out.append(q.reshape(h, w, 4))
    o.hide_render = True; os.remove(p); return np.stack(out)


def compare(x, y):
    a, b = x[..., 3], y[..., 3]; m = lambda z: (z[..., :3] * z[..., 3:]).sum((0, 1, 2)) / max(z[..., 3].sum(), 1e-6); return dict(cover=round(float(b.sum() / a.sum()), 3), shape=round(float(np.minimum(a, b).sum() / np.maximum(a, b).sum()), 3), colour=round(float(np.abs(m(x) - m(y)).max() * 255), 1))


def main():
    T = json.load(open(TABLE)) if os.path.exists(TABLE) else {}
    for batch, q in G.SOURCES.items():
        for k in q.split():
            if ONLY and not any(k.startswith(z) for z in ONLY) and not (ONLY == ["missing"] and k not in T): continue
            s, cam = scene(); a = load(f"{G.ROOT}/{batch}/meshes/ORRA-{k}.fbx"); o0 = show("L0", buf(a, [soup(a, np.array([G.leaf(z) for z in a["slots"]]))])); lo, hi = a["V"].min(0), a["V"].max(0); R = float(np.linalg.norm(hi - lo)) / 2; n0 = len(a["M"]); P = a["V"][a["L"][a["T"]]]; area = float(np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1).sum() / 4)
            d0 = PX * math.sqrt(area / n0 / 4.) * math.sqrt(2.); row = {}                              # distance at which a visible triangle of level 0 covers 4 pixels, half of them face the camera
            for n in (1, 2):
                base = dict(G.LEVELS[n], **G.SPECIAL.get((k[5:], n), {})); g, tried = 1., []
                for it in range(5):
                    r = reduce(a, G.leaf, seed=core.key_seed(core.catalog_ids(int(k[:4]))[0], f"{k[5:]}_LOD{n}") % 97, **dict(base, grow=g)); t = sum(len(z["F"]) for z in r); d = max(d0 / math.sqrt(t / n0), 4.); o = show("L", buf(a, r)); ref = row.get(("ref", round(d, 3)))
                    if ref is None: ref = row[("ref", round(d, 3))] = shots(s, cam, o0, lo, hi, d)
                    c = compare(ref, shots(s, cam, o, lo, hi, d)); me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me); tried.append((g, c, t, d))
                    if abs(c["cover"] - 1) <= .015: break
                    if len(tried) > 1 and abs(tried[-1][1]["cover"] - tried[-2][1]["cover"]) > 1e-4: (g1, c1, *_), (g2, c2, *_) = tried[-2:]; g = g2 + (1 - c2["cover"]) * (g2 - g1) / (c2["cover"] - c1["cover"])
                    else: g = g + (1 - c["cover"]) * 1.6
                    g = float(np.clip(g, 0., 2.2))
                g, c, t, d = min(tried, key=lambda z: abs(z[1]["cover"] - 1)); row[n] = dict(grow=round(g, 3), triangles=t, share=round(t / n0, 3), from_m=round(d, 1), screen_size=round(1.778 * R / d, 3), **c); print(k, n, row[n], flush=True)
            T = json.load(open(TABLE)) if os.path.exists(TABLE) else {}; T[k] = {str(n): row[n] for n in (1, 2)}; json.dump(dict(sorted(T.items())), open(TABLE, "w"), indent=1)


if __name__ == "__main__": main()
