"""Field grass on cards: one texture with sixteen painted tufts, 0.8 m each, and patches made of it."""
from af_base import *
from sp_cards import scatter, noise
import orra_flora as _fl
CAT = "Understory, flowers and fungi"; CELLM = .80
def _blades(img, al, cx, n, h, lean, wd, dark, light, g, tip=0., head=None, spread=.42, stiff=.5):
    """Draws n blades of grass into one cell, the darkest first. h = height in cells (mean, spread); returns the tips."""
    m = al.shape[0]; T = []
    for i in range(n):
        q = i / max(n - 1, 1); H = np.clip(g.normal(*h), .10, .965) * (m - 6); x0 = cx + np.clip(g.normal(0, spread * .5), -spread, spread) * m * .96; y = np.arange(int(H)); s = y / H; k = g.normal(0, lean) * m; x = x0 + k * (stiff * s + (1 - stiff) * s ** 2.4); w = g.uniform(*wd) * np.clip((1 - s) / (1 - .35), 0, 1) ** .6 * (.75 + .25 * np.minimum(s * 8, 1))
        ok = (x > 7) & (x < m - 7); c0 = mix(dark, light, np.full((1,), np.clip(q * .75 + g.uniform(0, .3), 0, 1)))[0]; t = np.clip(s * 1.15 - .1, 0, 1)[:, None]; c = c0 * (.42 + .72 * t); c = c + (col(.62, .56, .30) - c) * (tip * t ** 3)
        for d in range(-int(w.max()) - 1, int(w.max()) + 2):
            xi = np.round(x).astype(int) + d; a = np.clip(w - np.abs(xi - x) + .5, 0, 1) * ok; r = m - 1 - y; j = np.clip(xi, 0, m - 1); f = a[:, None]; img[r, j] += (c * (1. + .22 * d / max(w.max(), 1)) - img[r, j]) * f; al[r, j] = np.maximum(al[r, j], a)
        e = len(y) - 1; ok[e] and T.append((x[e], m - 1 - y[e], c0))
    return T
def _dab(img, al, x, y, rx, ry, c, a=1.):
    m = al.shape[0]; x0, x1, y0, y1 = int(x - rx - 2), int(x + rx + 3), int(y - ry - 2), int(y + ry + 3)
    if x0 < 6 or y0 < 4 or x1 > m - 6 or y1 > m - 1: return
    yy, xx = np.mgrid[y0:y1, x0:x1]; d = np.hypot((xx - x) / rx, (yy - y) / ry); f = np.clip((1 - d) * min(rx, ry) + .5, 0, 1) * a; s = 1.05 - .28 * (yy - y) / ry; img[y0:y1, x0:x1] += (np.asarray(c)[None, None] * s[..., None] - img[y0:y1, x0:x1]) * f[..., None]; al[y0:y1, x0:x1] = np.maximum(al[y0:y1, x0:x1], f)
def tex_fieldgrass(out, n=2048):
    """Sixteen tufts: short turf, tall seeding grass, white umbels, lupins, daisies, buttercups, dry grass, low herbs."""
    m = n // 4; G0, G1 = col(.165, .215, .070), col(.420, .470, .170); S0, S1 = col(.270, .275, .110), col(.570, .545, .270); B0, B1 = col(.130, .195, .070), col(.300, .390, .140); RGB = np.zeros((n, n, 3), np.float32) + col(.29, .335, .120); AL = np.zeros((n, n), np.float32)
    for k in range(16):
        r, c = divmod(k, 4); img, al, g = np.zeros((m, m, 3), np.float32) + col(.29, .335, .120), np.zeros((m, m), np.float32), np.random.default_rng(9100 + k); cx = m / 2
        if r == 0: _blades(img, al, cx, 230, (.27 + .05 * c, .08), .14, (1.2, 2.3), G0, G1, g, .25)                                     # turf
        elif r == 1:                                                                                                # seeding grass
            _blades(img, al, cx, 165, (.45, .12), .16, (1.3, 2.4), G0, G1, g, .35)
            for x, y, q in _blades(img, al, cx, 22 + 7 * c, (.80, .10), .13, (.7, 1.1), S0, S1, g, .8):
                for j in range(26): _dab(img, al, x + g.normal(0, 3.6) * (1 - j / 34), y + j * 2.5 - 6, 1.6, 2.6, (col(.52, .44, .25), col(.44, .34, .27), col(.50, .47, .26), col(.46, .36, .30))[c] * g.uniform(.8, 1.15))
        elif k in (8, 9):                                                                                           # white umbels
            _blades(img, al, cx, 150, (.40, .11), .15, (1.3, 2.5), G0, G1, g, .2)
            for x, y, q in _blades(img, al, cx, 9, (.76, .11), .10, (1.0, 1.5), B0, B1, g, 0., spread=.36):
                R = g.uniform(17, 30); [_dab(img, al, x + u * R, y + 3 + abs(u) ** 2 * R * .22 + g.normal(0, 1.8), 2.6, 2.1, col(.80, .79, .70) * g.uniform(.82, 1.08)) for u in g.uniform(-1, 1, 60)]
        elif k in (10, 11):                                                                                         # lupins
            _blades(img, al, cx, 145, (.38, .10), .14, (1.3, 2.6), G0, G1, g, .15)
            for x, y, q in _blades(img, al, cx, 11, (.82, .09), .06, (1.2, 1.8), B0, B1, g, 0., spread=.36):
                L_ = g.uniform(105, 165); C_ = (col(.300, .175, .480), col(.390, .220, .520), col(.235, .180, .455))[int(g.integers(3))]; [_dab(img, al, x + g.normal(0, 1) * (2.2 + 4.6 * t ** .7), y + t * L_, 3.4, 2.9, mix(C_, col(.62, .50, .72), np.full(1, g.uniform(0, .5)))[0] * g.uniform(.75, 1.15)) for t in np.sort(g.random(170))]
        elif k == 12:                                                                                               # daisies
            _blades(img, al, cx, 175, (.30, .08), .14, (1.2, 2.2), G0, G1, g, .2)
            for x, y, q in _blades(img, al, cx, 17, (.46, .09), .10, (.8, 1.2), B0, B1, g, 0., spread=.40): R = g.uniform(7, 10); [_dab(img, al, x + math.cos(a) * R * .62, y + math.sin(a) * R * .34, 3.4, 2.0, col(.84, .82, .76)) for a in np.linspace(0, 6.28, 11)]; _dab(img, al, x, y - .5, R * .36, R * .24, col(.70, .48, .07))
        elif k == 13:                                                                                               # buttercups
            _blades(img, al, cx, 175, (.33, .09), .15, (1.2, 2.2), G0, G1, g, .2)
            for x, y, q in _blades(img, al, cx, 20, (.52, .12), .13, (.7, 1.1), B0, B1, g, 0., spread=.40): _dab(img, al, x, y, 5.2, 3.4, col(.78, .60, .075)); _dab(img, al, x, y - 1, 2.0, 1.4, col(.62, .40, .04))
        elif k == 14: _blades(img, al, cx, 190, (.42, .13), .20, (1.1, 2.1), S0, S1, g, .7)                              # dry grass
        else:                                                                                                       # low herbs with round leaves
            _blades(img, al, cx, 70, (.24, .07), .14, (1.2, 2.2), G0, G1, g, .1)
            for x, y, q in _blades(img, al, cx, 60, (.22, .08), .12, (.8, 1.2), B0, B1, g, 0., spread=.40): c_ = mix(B0 * 1.3, B1 * 1.25, np.full(1, g.random()))[0]; [_dab(img, al, x + e * 5, y + abs(e) * 2 + 1, 5.2, 3.6, c_ * g.uniform(.85, 1.1)) for e in (-1, 0, 1)]
        al[:4] = 0; al[:, :5] = 0; al[:, -5:] = 0; RGB[r * m:(r + 1) * m, c * m:(c + 1) * m] = img; AL[r * m:(r + 1) * m, c * m:(c + 1) * m] = al
    f = fbm(n, 60, 60, 3, 9130); finish(out, "FieldGrass", 4 * CELLM, np.clip(RGB, 0, 1), .8 * f + RGB[..., 1] * 3., .78 + .06 * f, 0., ao_k=.2, ao_px=(2,)); q = lambda v: (np.clip(v, 0, 1) * 255 + .5).astype(np.uint8); core.write_png(f"{out}/T_BM_FieldGrass_BC.png", np.dstack([q(RGB), q(AL)]))
FGRASS = register_material("M_BM_FieldGrass", 4 * CELLM, tex_fieldgrass, kind="masked"); core.PICTURES.add(FGRASS)
_before = core.get_material
def _material(name, texdir):
    """Pictures only: cut out at 0.4 of the alpha, sun through the blades (Unreal: Masked, Two Sided Foliage)."""
    old = bpy.data.materials.get(name); m = _before(name, texdir)
    if old is None and name == FGRASS:
        N, L = m.node_tree.nodes, m.node_tree.links; P = next(n for n in N if n.type == "BSDF_PRINCIPLED"); O = next(n for n in N if n.type == "OUTPUT_MATERIAL"); al = P.inputs["Alpha"].links[0].from_socket; L.remove(P.inputs["Alpha"].links[0]); src = P.inputs["Base Color"].links[0].from_socket
        [L.remove(l) for l in list(P.inputs["Normal"].links)]; g = N.new("ShaderNodeMix"); g.data_type = "RGBA"; g.blend_type = "MULTIPLY"; g.inputs[0].default_value = 1.; L.new(src, g.inputs[6]); g.inputs[7].default_value = (1.6, 1.5, .9, 1); T = N.new("ShaderNodeBsdfTranslucent"); L.new(g.outputs[2], T.inputs[0]); M = N.new("ShaderNodeMixShader"); M.inputs[0].default_value = .42; L.new(P.outputs[0], M.inputs[1]); L.new(T.outputs[0], M.inputs[2])
        c = N.new("ShaderNodeMath"); c.operation = "GREATER_THAN"; c.inputs[1].default_value = .4; L.new(al, c.inputs[0]); X_ = N.new("ShaderNodeBsdfTransparent"); K = N.new("ShaderNodeMixShader"); L.new(c.outputs[0], K.inputs[0]); L.new(X_.outputs[0], K.inputs[1]); L.new(M.outputs[0], K.inputs[2]); L.new(K.outputs[0], O.inputs[0])
    return m
core.get_material = _material
bpy = _fl.bpy
def tufts(b, P, cells, S_, yaw, seed, sink=.03, up=.86):
    """One upright card per point: P (n x 3) feet, cells 0..15, S_ size of the whole cell in metres, yaw in radians. Front and back lie 6 mm apart; the normals look upward, so the grass takes the light of the ground."""
    P = np.asarray(P, float); n = len(P); g = np.random.default_rng(seed); S_ = np.broadcast_to(np.asarray(S_, float), (n,)); cells = np.asarray(cells, int); r = np.stack([np.cos(yaw), np.sin(yaw), 0 * yaw], 1); f = np.stack([r[:, 1], -r[:, 0], 0 * yaw], 1); cy, cx = np.divmod(cells, 4); le = g.normal(0, .10, n); H_ = np.where(cells < 4, .62, np.where(cells == 15, .60, 1.)); V_, U, N_, K = [], [], [], []; rnd_ = g.random(n)
    for sg in (1, -1):
        Q = [((-.5, 0.), (0, 0)), ((.5, 0.), (1, 0)), ((.5, 1.), (1, 1)), ((-.5, 1.), (0, 1))]; Q = Q if sg > 0 else [Q[1], Q[0], Q[3], Q[2]]
        for (u, z), (a, t) in Q:
            hh = z * H_; V_.append(P + r * (u * .97 * S_)[:, None] + Z * (hh * S_ - sink)[:, None] + f * (sg * .003 + z * le * S_)[:, None]); U.append(np.stack([(cx + .015 + .97 * a) / 4, 1 - (cy + 1 - (.002 + .996 * hh)) / 4], 1)); N_.append(nrm_rows(f * sg * (1 - up) + r * (u * .35) + Z * up)); K.append(np.stack([0 * rnd_, 0 * rnd_, 0 * rnd_, .25 + .5 * rnd_], 1))
    k = len(V_); V_, U, N_, K = (np.stack(q, 1) for q in (V_, U, N_, K)); W = np.stack([np.tile([0., 0, .6, .6] * 2, (n, 1)), np.repeat(rnd_[:, None], k, 1)], -1); F = np.arange(n * k).reshape(-1, 4); return b.add(V_.reshape(-1, 3), F, U.reshape(-1, 2)[F], K.reshape(-1, 4), FGRASS, n=N_.reshape(-1, 3), w=W.reshape(-1, 2))
def patch(mixs, d=(.27, .40), R=3.3, size=(.62, .95), text="", clump=None):
    """Round patch of grass with a ragged rim; mixs = {cell: share}."""
    def fn(seed):
        b = PBuf(); g = np.random.default_rng(seed); s = seed % 91; P = scatter(g, lambda x, y: np.hypot(x, y) < R * (.93 + .22 * noise(x, y, .55, s)), (-R * 1.15, R * 1.15) * 2, *d); n = len(P); ks, ps = list(mixs), A([mixs[k] for k in mixs], float); c = g.choice(ks, n, p=ps / ps.sum())
        if clump:
            hot = noise(P[:, 0], P[:, 1], .42, s + 7) > clump[1]; fl = np.isin(c, clump[0]); c = np.where(hot & (g.random(n) < .62), g.choice(clump[0], n), np.where(fl & ~hot & (g.random(n) < .85), g.choice([k for k in ks if k not in clump[0]], n), c))
        e = np.hypot(P[:, 0], P[:, 1]) / R; tufts(b, np.c_[P, 0 * P[:, 0]], c, g.uniform(*size, n) * (1.05 - .25 * e), g.uniform(0, math.pi, n), key_seed(seed, "t"))
        return res(b, (), pivot="middle of the patch on the ground", view=dict(az=-60, pitch=13, fill=.70), close=dict(at=(0, -1.2, .25), dist=2.4, az=-80, pitch=10), notes=text + f" {n} cards on one masked material (T_BM_FieldGrass), front and back 6 mm apart, {n * 4} triangles; no collision. The blades sink 3 cm into the ground. Wind: vertex map UVW1, U = sway, V = phase.")
    return fn
TURF, TALL = {0: .22, 1: .24, 2: .20, 3: .14, 15: .12, 14: .08}, {2: .16, 3: .18, 4: .16, 5: .16, 6: .12, 7: .12, 14: .10}
ROWS = [(200, "FieldGrass_Turf6m6", patch(TURF, (.24, .34), size=(.50, .80), text="Short turf of an open field, up to 0.3 m high, 6.6 m across.")),
        (200, "FieldGrass_Seeding6m6", patch(TALL, text="Uncut field grass with seed heads, up to 0.8 m high, 6.6 m across.")),
        (200, "FieldGrass_WhiteUmbels6m6", patch({**TALL, 8: .16, 9: .16, 12: .10}, clump=([8, 9], .02), text="Field grass with drifts of white umbels and a few daisies.")),
        (200, "FieldGrass_Lupins6m6", patch({**TALL, 10: .16, 11: .16, 13: .06}, clump=([10, 11], .02), text="Field grass with drifts of violet lupins and a few buttercups.")),
        (200, "FieldGrass_DaisiesButtercups6m6", patch({**TURF, 12: .30, 13: .22}, (.25, .36), size=(.55, .85), clump=([12, 13], -.05), text="Low turf with daisies and buttercups."))]
