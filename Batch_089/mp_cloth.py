"""Market cloth that lets the low sun through: ochre stripes and cream canvas, with the helpers for sheets and ties."""
from mp_fish import *
def creases(n, seed):
    """Soft broken folds and wrinkles as height, -1 to 1: ridged noise in two directions, no closed lines."""
    r = lambda a, b, k: 1 - np.abs(fbm(n, a, b, 3, k)) * 2.6
    return np.clip(.55 * r(3, 14, seed) * sstep(-.25, .35, fbm(n, 4, 4, 3, seed + 1)) + .45 * r(9, 4, seed + 2) * sstep(-.1, .4, fbm(n, 5, 5, 3, seed + 3)), -1, 1).astype(np.float32)
def tex_stripes_ochre(out, n=1024):
    """Sewn widths of golden-yellow and natural cloth, 0.25 m each, stripes along U, 1 m: seams, soft wrinkles, a few water stains."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 4, 4, 5, 8711), fbm(n, 22, 22, 4, 8712), fbm(n, 220, 220, 2, 8713); w = .5 + .25 * np.sin(2 * np.pi * x * 256) + .25 * np.sin(2 * np.pi * y * 256); v = (y * 4 + .010 * mid) % 1; k = (np.floor(y * 4 + .010 * mid) % 2); cr = creases(n, 8714)
    a = ramp(np.clip(.60 + .30 * lo + .18 * mid, 0, 1), [(0, (.680, .625, .515)), (.5, (.805, .765, .665)), (1, (.880, .850, .760))]); c = ramp(np.clip(.55 + .34 * lo + .20 * mid, 0, 1), [(0, (.690, .455, .110)), (.5, (.840, .605, .170)), (1, (.905, .710, .285))]); seam = sstep(.026, .006, np.minimum(v, 1 - v)); st = np.abs(np.sin(2 * np.pi * x * 90)) * sstep(.014, .004, np.abs(np.minimum(v, 1 - v) - .022))
    rgb = mix(a, c, k); rgb = mix(rgb, col(.360, .285, .180) * np.ones((n, n, 3), np.float32), np.clip(.22 * seam + .20 * st + .10 * np.clip(-cr, 0, 1) + .16 * sstep(.28, .62, fbm(n, 5, 4, 5, 8715)), 0, 1)); finish(out, "ClothStripesOchre", 1., rgb * (.94 + .07 * w + .03 * fine)[..., None], w * .20 + .5 * seam + .35 * mid + 1.6 * cr, .90 + .03 * fine, 0., ao_px=(2, 5))
def tex_market_canvas(out, n=1024):
    """Old cream canvas, 1 m: coarse weave, wrinkles, pale rain marks."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 3, 3, 5, 8721), fbm(n, 20, 20, 4, 8722), fbm(n, 200, 200, 2, 8723); w = .5 + .25 * np.sin(2 * np.pi * x * 200) + .25 * np.sin(2 * np.pi * y * 200); cr = creases(n, 8724); run = sstep(.18, .5, fbm(n, 2, 26, 4, 8729)) * sstep(-.1, .4, lo)
    rgb = ramp(np.clip(.58 + .32 * lo + .20 * mid, 0, 1), [(0, (.720, .675, .590)), (.5, (.840, .802, .722)), (1, (.910, .880, .808))]); rgb = mix(rgb, col(.400, .325, .230) * np.ones((n, n, 3), np.float32), np.clip(.10 * np.clip(-cr, 0, 1) + .14 * run + .20 * sstep(.32, .64, fbm(n, 6, 6, 5, 8730)), 0, 1)); finish(out, "MarketCanvas", 1., rgb * (.94 + .08 * w + .03 * fine)[..., None], w * .32 + .4 * mid + 2.0 * cr, .92 + .03 * fine, 0., ao_px=(2, 5))
STRIPES = register_material("M_BM_ClothStripesOchre", 1., tex_stripes_ochre); CREAMY = register_material("M_BM_MarketCanvas", 1., tex_market_canvas); THIN = {STRIPES: .46, CREAMY: .50}
_gm = core.get_material
def get_material(name, texdir):
    """Pictures only: part of the light comes through the cloth (in Unreal: shading model Two Sided Foliage, see the import notes)."""
    import bpy
    new = name not in bpy.data.materials; m = _gm(name, texdir)
    if new and name in THIN:
        N, L = m.node_tree.nodes, m.node_tree.links; P = next(q for q in N if q.type == "BSDF_PRINCIPLED"); out = next(q for q in N if q.type == "OUTPUT_MATERIAL"); T = N.new("ShaderNodeBsdfTranslucent"); M = N.new("ShaderNodeMixShader"); M.inputs[0].default_value = THIN[name]; S_ = P.inputs["Base Color"].links[0].from_socket; L.new(S_, T.inputs["Color"]); L.new(P.outputs[0], M.inputs[1]); L.new(T.outputs[0], M.inputs[2]); L.new(M.outputs[0], out.inputs["Surface"])
    return m
core.get_material = get_material
def cloth(b, G, mat, seed, t=.0030, up=Z, vo=0., grime=.3):
    """Sheet through the grid G[i across, j down]. Stripes run down the cloth: V is measured along the upper edge, U down the cloth."""
    G = A(G, float); n = np.cross(G[1:, :-1] - G[:-1, :-1], G[:-1, 1:] - G[:-1, :-1]).reshape(-1, 3).sum(0); T_ = TILE_M[mat]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G[:, 0], axis=0), axis=1))]; d = np.concatenate([np.zeros((len(G), 1)), np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=-1), 1)], 1); uv = np.stack([d, np.broadcast_to(s[:, None], d.shape)], -1) / T_ + A([0, vo])
    if n @ A(up, float) < 0: G, uv = G[::-1], uv[::-1]
    slab_grid(b, G, t, mat, seed, grime=grime); m = 2 * (G.shape[0] - 1) * (G.shape[1] - 1); F = b.F[-1][:m] - b.F[-1].min(); b.U[-1][:m] = np.concatenate([uv.reshape(-1, 2)] * 2)[F]; return b
def hem(b, P, mat, seed, r=.0055): return tube(b, P, r, mat, 6, seed, grime=.35)
def tie(b, p, axis, r, seed, tail=.10):
    """Cord round a round pole of radius r with its middle at p, knot below, two loose ends."""
    p = A(p, float); ax = unit(A(axis, float)); B = basis(ax); a = np.linspace(0, 2 * np.pi, 21); tube(b, p + np.cos(a)[:, None] * B[:, 0] * (r + .008) + np.sin(a)[:, None] * B[:, 1] * (r + .008) + ax * (.004 * np.sin(a))[:, None], .0045, ROPE, 6, seed, closed=True); g = np.random.default_rng(seed)
    q = p - Z * (r + .010); [tube(b, path(0, [q, q + A([e * .012, .004, -.035]) , q + A([e * .024, -.006, -tail * g.uniform(.6, 1.2)])], 0, 8), .0040, ROPE, 6, key_seed(seed, e)) for e in (-1, 1)]; return b
