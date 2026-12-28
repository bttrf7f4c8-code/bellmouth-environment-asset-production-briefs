#!/usr/bin/env python3
"""Paints T_BM_TreeCards_BC/_N/_ORM.png: 16 pictures of finished trees of this library (8 kinds from two sides), drawn from their own meshes. Nothing comes from outside.

    python bake_tree_cards.py          needs the whole repository, about three minutes

BC = colour of leaves and bark without light, a little darker inside the crown; alpha = outline. N = direction of the leaves seen from the card (DirectX, weakened). ORM = shade inside the crown, roughness, no metal.
tree_cards.json holds place and size of every picture in metres; the generator builds the cards from it."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path[:0] = [HERE, f"{ROOT}/tools/leaf_lod"]
import bpy, numpy as np
from mathutils import Matrix, Vector
import orra_core as core
from orra_flora import FBuf
import tree_base
from water_base import write_png_any as png_rgba            # the writer of orra_core knows three channels only
from leaf_lod import load, soup
TREES = (("oak", "Batch_007", "0162_MatureBroadOak"), ("spread", "Batch_007", "0168_LowSpreadingTree"), ("pale", "Batch_007", "0173_PaleShadeTree"), ("young", "Batch_030", "0662_SlimYoungOak"), ("rockpine", "Batch_030", "1164_RockPine_EightPads"), ("saltpine", "Batch_007", "0164_TwistedSaltPine"), ("cypress", "Batch_077", "0165_Cypress_SlimColumn"), ("shrub", "Batch_007", "0171_WetlandShrub"))
CELL, N = 512, 4; TEX = f"{ROOT}/Batch_081/textures"; TMP = os.environ.get("TMPDIR", "/tmp")


def switch(o, mode):
    """albedo / normal / shade as plain light, cut out by the alpha of the leaves."""
    for s in o.material_slots:
        T = s.material.node_tree; X, L = T.nodes, T.links; P = next(n for n in X if n.type == "BSDF_PRINCIPLED"); out = next(n for n in X if n.type == "OUTPUT_MATERIAL")
        for n in [n for n in X if n.name.startswith("bake")]: X.remove(n)
        def new(k): n = X.new(k); n.name = "bake"; return n
        if mode == "shade": sh = new("ShaderNodeBsdfDiffuse"); sh.inputs[0].default_value = (.35, .35, .35, 1)
        else:
            sh = new("ShaderNodeEmission")
            if mode == "albedo": L.new(P.inputs["Base Color"].links[0].from_socket, sh.inputs[0])
            else: g, t, m = new("ShaderNodeNewGeometry"), new("ShaderNodeVectorTransform"), new("ShaderNodeVectorMath"); t.vector_type = "NORMAL"; t.convert_from, t.convert_to = "WORLD", "CAMERA"; L.new(g.outputs["Normal"], t.inputs[0]); m.operation = "MULTIPLY_ADD"; m.inputs[1].default_value = (.5, -.5, -.5); m.inputs[2].default_value = (.5, .5, .5); L.new(t.outputs[0], m.inputs[0]); L.new(m.outputs[0], sh.inputs[0])
        a = P.inputs["Alpha"]
        if a.is_linked: c, mx = new("ShaderNodeBsdfTransparent"), new("ShaderNodeMixShader"); L.new(a.links[0].from_socket, mx.inputs[0]); L.new(c.outputs[0], mx.inputs[1]); L.new(sh.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
        else: L.new(sh.outputs[0], out.inputs[0])


def shot(s, name, view):
    s.view_settings.view_transform = view; p = f"{TMP}/bake_{os.getpid()}.png"; s.render.filepath = p; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(p); q = np.empty(CELL * CELL * 4, np.float32); im.colorspace_settings.name = "Non-Color"; im.pixels.foreach_get(q); bpy.data.images.remove(im); os.remove(p); return q.reshape(CELL, CELL, 4)[::-1]


def spread(rgb, a, n=60):
    """Colour of the outline carried outwards, so that small sizes of the texture get no dark rim."""
    c, w = rgb * (a > .5)[..., None], (a > .5).astype(float)
    for _ in range(n):
        s = sum(np.roll(c, d, x) for d, x in ((1, 0), (-1, 0), (1, 1), (-1, 1))); k = sum(np.roll(w, d, x) for d, x in ((1, 0), (-1, 0), (1, 1), (-1, 1))); m = (w == 0) & (k > 0); c[m] = s[m] / k[m][:, None]; w[m] = 1
    c[w == 0] = rgb[a > .5].mean(0) if (a > .5).any() else .3; return c


def main():
    A = np.zeros((CELL * N, CELL * N, 4)); NM = np.zeros((CELL * N, CELL * N, 3)); OR = np.zeros((CELL * N, CELL * N, 3)); info = {}
    for i, (key, batch, name) in enumerate(TREES):
        bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.use_denoising = False; s.cycles.max_bounces = 2; s.cycles.diffuse_bounces = 1; s.cycles.transparent_max_bounces = 24; s.render.film_transparent = True; s.render.threads_mode = "FIXED"; s.render.threads = 2; s.render.resolution_x = s.render.resolution_y = CELL; s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGBA"; s.cycles.pixel_filter_type = "BOX"
        w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); c = bpy.data.cameras.new("c"); c.type = "ORTHO"; cam = bpy.data.objects.new("c", c); s.collection.objects.link(cam); s.camera = cam
        a = load(f"{ROOT}/{batch}/meshes/ORRA-{name}.fbx"); lf = np.array([core.MAT_KIND.get(z) == "foliage" for z in a["slots"]]); b = FBuf(); b.mats = list(a["slots"]); q = soup(a, lf)
        for m in np.unique(q["M"]): j = np.nonzero(q["M"] == m)[0]; u, f = np.unique(q["F"][j], return_inverse=True); b.add(q["V"][u], f.reshape(-1, 3), q["U"][j], q["C"][u], a["slots"][m], q["N"][u], q["W"][u])
        o = bpy.data.objects.new("t", core.to_mesh("t", b, TEX)); s.collection.objects.link(o); V = a["V"]; zt = float(V[:, 2].max()); info[key] = dict(source=f"{batch}/ORRA-{name}", views=[])
        for v, az in enumerate((-90, 0)):
            d = Vector((math.cos(math.radians(az)), math.sin(math.radians(az)), 0)); r = Vector((-d.y, d.x, 0)); h = V[:, :2] @ np.array([r.x, r.y]); x0, x1 = float(h.min()), float(h.max()); size = max(x1 - x0, zt) * 1.04; mid = (x0 + x1) / 2; c.ortho_scale = size; cam.matrix_world = Matrix.Translation(r * mid + Vector((0, 0, zt * 1.02 - size / 2)) + d * 60) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4(); c.clip_end = 200
            s.cycles.samples = 48; switch(o, "albedo"); al = shot(s, "a", "Standard"); switch(o, "normal"); nm = shot(s, "n", "Raw"); s.cycles.samples = 64; switch(o, "shade"); sh = shot(s, "s", "Raw")
            k = 2 * i + v; y, x = k // N * CELL, k % N * CELL; alpha = al[..., 3]; lum = sh[..., :3].mean(2) / .35; lum = np.clip(lum / max(float(np.percentile(lum[alpha > .5], 97)), 1e-3), 0, 1); rgb = spread(np.clip(al[..., :3] * (.74 + .26 * lum[..., None] ** .8), 0, 1), alpha); n = spread(nm[..., :3], alpha); n = (n * 2 - 1) * [.55, .55, 1]; n[..., 2] = np.maximum(n[..., 2], .35); n /= np.linalg.norm(n, axis=2, keepdims=True)
            A[y:y + CELL, x:x + CELL] = np.dstack([rgb, np.clip((alpha - .12) / .60, 0, 1)]); NM[y:y + CELL, x:x + CELL] = n * .5 + .5; OR[y:y + CELL, x:x + CELL] = np.dstack([.35 + .65 * spread(np.repeat(lum[..., None], 3, 2), alpha)[..., 0], np.full(alpha.shape, .86), np.zeros(alpha.shape)])
            info[key]["views"].append(dict(cell=[k % N, k // N], size_m=round(size, 3), middle_m=round(mid, 3), top_m=round(zt * 1.02, 3), bottom_m=round(zt * 1.02 - size, 3), half_width_m=round((x1 - x0) / 2, 3), covered=round(float((alpha > .5).mean()), 3)))
        print(key, info[key]["views"], flush=True)
    u8 = lambda z: np.uint8(np.clip(z, 0, 1) * 255 + .5)
    for k, z in (("BC", A), ("N", NM), ("ORM", OR)): (png_rgba if k == "BC" else core.write_png)(f"{HERE}/textures/T_BM_TreeCards_{k}.png", u8(z))
    json.dump(dict(texture_px=CELL * N, cells=N, trees=info), open(f"{HERE}/tree_cards.json", "w"), indent=1)


if __name__ == "__main__": main()
