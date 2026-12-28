#!/usr/bin/env python3
"""Paints T_BM_TreeCards_BC/_N/_ORM.png: 16 pictures of finished trees of this library (8 kinds from two sides), drawn from their own meshes. Nothing comes from outside.

    python bake_tree_cards.py          needs the whole repository, about three minutes

BC = colour of leaves and bark, with masses of leaves about two metres across (bright tops, dark hollows, gaps at the rim), so that a crown keeps its form when it is only a few pixels high; alpha = outline. N = direction of these masses and of the leaves (DirectX). ORM = shade inside the crown, roughness, no metal.
tree_cards.json holds place and size of every picture in metres; the generator builds the cards from it."""
import json, math, os, sys, zlib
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


def box(a, r):
    for ax in (0, 1):
        p = np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode="edge"); c = np.cumsum(p, ax, dtype=np.float64); n = a.shape[ax]
        a = (np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), ax) - np.take(c, np.arange(n), ax)) / (2 * r + 1)
    return a
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))


def masses(m_px, seed, size=2.1):
    """Rounded masses of leaves, about `size` metres across, for a picture with m_px pixels to the metre: height 0..1 and slope to the right / upwards."""
    n = 512; y, x = np.mgrid[0:n, 0:n] / (size * m_px); g = np.random.default_rng(seed); wx, wy = (g.uniform(0, 6.28, 2) for _ in (0, 1)); x, y = x + .10 * np.sin(y * 2.3 + wx[0]) + .07 * np.sin(y * 5.1 + wx[1]), y * 1.22 + .10 * np.sin(x * 2.1 + wy[0]) + .07 * np.sin(x * 4.7 + wy[1]); h = np.zeros((n, n))
    for o in ((0, 0), (.5, .5)):                                                              # two layers of round bumps, irregular places and sizes
        i, j = np.floor(x + o[0]).astype(int), np.floor(y + o[1]).astype(int); rx, ry, rr = (np.random.default_rng([seed, k, int(o[0] * 2)]).random((64, 64)) for k in (1, 2, 3))
        for a in (-1, 0, 1):
            for b in (-1, 0, 1): p, q = (i + a) % 64, (j + b) % 64; d = np.hypot(x + o[0] - (i + a) - .2 - .6 * rx[p, q], y + o[1] - (j + b) - .2 - .6 * ry[p, q]) / (.52 + .30 * rr[p, q]); h = np.maximum(h, (.72 + .28 * rr[p, q]) * np.sqrt(np.maximum(1 - d * d, 0)))
    h = box(box(h, 3), 3); return h, -np.gradient(h, axis=1) * size * m_px * .62, np.gradient(h, axis=0) * size * m_px * .62


def paint(al, nm, sh, spread, m_px, seed, broad=True):
    al, nm, sh = (np.asarray(q, np.float64) for q in (al, nm, sh)); alpha = al[..., 3]; inn = (alpha > .5).astype(float); lum = sh[..., :3].mean(2) / .35; lum = np.clip(lum / max(float(np.percentile(lum[alpha > .5], 97)), 1e-3), 0, 1)
    rgb = al[..., :3]; L = (inn > .5) & (box(rgb[..., 1] * inn, 2) > 1.02 * box(rgb[..., 0] * inn, 2)); h, sx, sy = masses(m_px, seed); old = .74 + .26 * lum ** .8; crown = box(box(L.astype(float), int(.35 * m_px) + 1), int(.35 * m_px) + 1); edge = ss(.62, .28, crown)
    q = lambda a, p: float(np.percentile(a[L], p)); H = np.clip((h - q(h, 4)) / (q(h, 92) - q(h, 4)), 0, 1.1); k = np.where(L, ((.34 + .74 * H) if broad else (.70 + .32 * H)) * (.62 + .38 * lum) * (1 + .20 * np.clip(sy, -1, 1)), old); k = np.where(L, k * float(old[L].mean() / k[L].mean()), k)
    a2 = np.clip((alpha - .12) / .60, 0, 1) * np.where(L, 1 - edge * ss(.42, .20, H) , 1.) * np.where(L, 1 - ss(.16, .03, H) * ss(.55, .25, lum), 1.)
    if not broad: a2 = np.clip((alpha - .12) / .60, 0, 1)
    a2 = a2 * np.where(box((a2 > .5).astype(float), 3) > .22, 1., 0.) if broad else a2                                       # no single leaves in the air
    n = nm[..., :3] * 2 - 1; s = np.dstack([np.clip(sx, -1.6, 1.6), np.clip(sy, -1.6, 1.6), np.ones_like(sx)]); s /= np.linalg.norm(s, axis=2, keepdims=True); m = np.where(L[..., None], s * .72 + n * .28, n * [.55, .55, 1]); c = spread(np.clip(rgb * k[..., None], 0, 1), alpha); m = spread(m * .5 + .5, alpha) * 2 - 1; m[..., 2] = np.maximum(m[..., 2], .35); m /= np.linalg.norm(m, axis=2, keepdims=True)
    ao = np.where(L, lum * (.45 + .55 * H), lum); return c, a2, m, .35 + .65 * spread(np.repeat(np.clip(ao, 0, 1)[..., None], 3, 2), alpha)[..., 0]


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
            k = 2 * i + v; y, x = k // N * CELL, k % N * CELL; alpha = al[..., 3]; c_, a_, n_, o_ = paint(al, nm, sh, spread, CELL / size, zlib.crc32(key.encode()) % 9999 + v, key in ("oak", "young", "spread", "shrub")); q = (slice(y, y + CELL), slice(x, x + CELL))
            A[q] = np.dstack([c_, a_]); NM[q] = n_ * .5 + .5; OR[q] = np.dstack([o_, np.full(alpha.shape, .86), 0 * alpha])
            info[key]["views"].append(dict(cell=[k % N, k // N], size_m=round(size, 3), middle_m=round(mid, 3), top_m=round(zt * 1.02, 3), bottom_m=round(zt * 1.02 - size, 3), half_width_m=round((x1 - x0) / 2, 3), covered=round(float((alpha > .5).mean()), 3)))
        print(key, info[key]["views"], flush=True)
    u8 = lambda z: np.uint8(np.clip(z, 0, 1) * 255 + .5)
    for k, z in (("BC", A), ("N", NM), ("ORM", OR)): (png_rgba if k == "BC" else core.write_png)(f"{HERE}/textures/T_BM_TreeCards_{k}.png", u8(z))
    json.dump(dict(texture_px=CELL * N, cells=N, trees=info), open(f"{HERE}/tree_cards.json", "w"), indent=1)


if __name__ == "__main__": main()
