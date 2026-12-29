"""Plants of the garden picture: an old fig with broad lobed leaves, a white climber on a house corner, tall rosemary in flower, a cushion of white flowers, a bright green shrub and a citrus tree in a clay pot."""
import bpy
from np_base import *
import orra_core as core
from orra_core import register_material, box_hull, tube, noise3, fbm, sstep, mix, ramp, col, finish, warp
from orra_flora import cell_uv, ball, hulls, BARK_OAK, root_flare, surface_roots
from orra_plants import path
from orra_fittings import res, TERRA, SOIL
from orra_props import disc_hull, lathe
CAT = "Understory and ground cover"
WHITE = tint_instance(ATLAS, "PetalWhite", (1.24, 1.27, 1.55)); BLUE = tint_instance(ATLAS, "PetalPaleBlue", (.32, .50, 1.70)); LIME_ = tint_instance(ATLAS, "LeafFresh", (.80, 1.02, .72)); CITR = tint_instance(ATLAS, "CitrusSkin", (1.45, 1.22, .55))
ROSE = tint_instance(ATLAS, "NeedleGreyGreen", (.42, .62, .66))
for q in (WHITE, BLUE, LIME_, CITR, ROSE): core.MAT_KIND[q] = "foliage"; core.TILE_M.setdefault(q, TILE_M[ATLAS])
_gmp = core.get_material
def _gm_thin(name, texdir):
    """Pictures only: petals and needles let little light through and keep its colour; the yellow light behind green leaves would turn blue petals cream."""
    old = bpy.data.materials.get(name); m = _gmp(name, texdir)
    if old is None and name in (WHITE, BLUE, ROSE):
        for n in m.node_tree.nodes:
            if n.type != "BSDF_TRANSLUCENT": continue
            for q in n.inputs[0].links[0].from_node.inputs:
                if q.type == "RGBA" and not q.links and q.default_value[0] > 2.: q.default_value = (1., 1., 1., 1.)
            n.outputs[0].links[0].to_node.inputs[0].default_value = .14
    return m
core.get_material = _gm_thin
# ------------------------------------------------------------------ fig leaf
OUT = A([(0, 1.0), (7, .975), (14, .87), (20, .68), (26, .50), (33, .62), (41, .83), (50, .92), (58, .85), (66, .66), (74, .46), (84, .52), (95, .64), (106, .65), (117, .56), (130, .42), (145, .30), (160, .19), (174, .09)], float)
VEIN = (0., 50., 101.)
def radius(phi): return np.interp(np.abs(phi), OUT[:, 0], OUT[:, 1])
SP, X0, Y0 = 1.50, -.75, -.40                                                          # the picture spans 1.5 leaf lengths
def tex_figleaf(out, n=1024):
    """One fig leaf: five lobes, pale palm-like ribs from the stalk, side ribs, fine net, rough dark green blade. Stalk point at the bottom middle, tip at the top."""
    yy, xx = np.meshgrid(1 - (np.arange(n) + .5) / n, (np.arange(n) + .5) / n, indexing="ij"); f1, f2, f3 = fbm(n, 5, 5, 5, 8871), fbm(n, 30, 30, 4, 8872), fbm(n, 160, 160, 2, 8873); x, y = X0 + SP * xx + .010 * f1, Y0 + SP * yy + .010 * f2; r = np.hypot(x, y); ph = np.degrees(np.arctan2(x, y)); k = np.abs(ph)
    i = np.argmin([np.abs(k - v) for v in VEIN], 0); base = np.asarray(VEIN)[i] * np.where(ph < 0, -1, 1); d = np.radians(ph - base); u, v = r * np.cos(d), r * np.sin(d); R = radius(ph); Lm = np.asarray([1., .92, .65])[i]; w = .0165 * np.clip(1.06 - u / Lm, .12, 1) * Lm ** .4; main = sstep(w * 1.25, w * .45, np.abs(v)) * (u > -.02)
    s = (u - .95 * np.abs(v) + .012 * f1) / Lm * 6.5 + np.where(v > 0, .5, 0); sd = np.abs(s % 1 - .5) * 2; side = sstep(.17, .05, sd) * sstep(.02, .10, u) * sstep(.40, .16, np.abs(v) / np.maximum(R, .2)); q = np.abs(warp(fbm(n, 24, 24, 2, 8874), f1 * .02, f2 * .008)); net = sstep(.10, .0, q); puff = (1 - main) * (1 - .7 * side) * np.clip(q * 2.6, 0, 1) ** .6
    g = np.clip(.30 + .20 * f1 + .10 * f2 + .30 * puff + .05 * f3, 0, 1); rgb = ramp(g, [(0, (.070, .105, .036)), (.4, (.120, .175, .056)), (.75, (.185, .255, .080)), (1, (.280, .345, .125))]); edge = sstep(.10, .0, R - r); rgb = mix(rgb, col(.330, .335, .120), .35 * edge * np.clip(.5 + f1, 0, 1)); rgb = mix(rgb, col(.330, .375, .170), .22 * net); rgb = mix(rgb, col(.400, .440, .215), .60 * side); rgb = mix(rgb, col(.560, .570, .330), main); bl = sstep(.30, .62, f1 + .45 * f2); rgb = mix(rgb, col(.330, .240, .095), .45 * bl)
    finish(out, "FigLeaf", .45, rgb * 1.45, 3.2 * puff - .9 * side + 2.2 * main + .25 * f3, .66 + .08 * f1 - .06 * main)
FIGL = register_material("M_BM_FigLeaf", 1., tex_figleaf, kind="foliage")
_a = np.r_[-OUT[::-1, 0], OUT[1:, 0]]; _r = radius(_a)
def fig_leaves(b, P, D, U, L, seed, sway=.6, ph=0., far=False):
    """Broad lobed leaves; P = end of the stalk, D = direction to the tip, U = upper side, L = length of the blade."""
    g = np.random.default_rng(seed); n = len(P); P, D = A(P, float), nrm(A(D, float)); Sx = nrm(np.cross(D, A(U, float))); Un = np.cross(Sx, D); a, r = (_a, _r) if not far else (_a[::1], _r[::1]); m = len(a); fr = (.0, .48, 1.) if not far else (.0, 1.)
    t = np.radians(a); T = np.concatenate([[[0, 0]]] + [np.stack([np.sin(t) * r * f, np.cos(t) * r * f], 1) for f in fr[1:]]); rr = np.hypot(*T.T); an = np.degrees(np.arctan2(T[:, 0], T[:, 1])); lob = np.cos(np.radians(np.abs(an) * 360 / 50.5)); fd = g.uniform(.05, .13, (n, 1)); dr = g.uniform(.12, .42, (n, 1)); sd = g.uniform(.10, .34, (n, 1)); tw = g.normal(0, .10, (n, 1)); wv = g.uniform(0, 6.28, (n, 1))
    z = -fd * rr[None] * lob[None] * .55 - dr * np.clip(T[None, :, 1], 0, 2) ** 2 - sd * T[None, :, 0] ** 2 + tw * T[None, :, 0] + .030 * rr[None] ** 2 * np.sin(np.radians(an)[None] * 5 + wv); L_ = np.broadcast_to(np.asarray(L, float), (n,))[:, None]
    V = P[:, None] + (Sx[:, None] * T[None, :, :1] + D[:, None] * T[None, :, 1:] + Un[:, None] * z[..., None]) * L_[..., None]; k = np.arange(m - 1); F = [np.stack([0 * k, 1 + k + 1, 1 + k], 1)] + [q for j in range(len(fr) - 2) for o in (1 + j * m,) for q in (np.stack([o + k, o + k + 1, o + m + k + 1], 1), np.stack([o + k, o + m + k + 1, o + m + k], 1))]; F = np.concatenate(F); nv = len(T)
    e1, e2 = V[:, F[:, 1]] - V[:, F[:, 0]], V[:, F[:, 2]] - V[:, F[:, 0]]; fn = np.cross(e1, e2); flip = (fn * Un[:, None]).sum(-1).mean() < 0; F = F[:, ::-1] if flip else F; fn = -fn if flip else fn; N = np.zeros_like(V)
    for j in range(3): np.add.at(N, (slice(None), F[:, j]), fn)
    N = nrm(nrm(N) * .85 + Un[:, None] * .3); uv = np.stack([(T[:, 0] * .985 - X0) / SP, (T[:, 1] * .985 - Y0) / SP], 1); G = (F[None] + (np.arange(n) * nv)[:, None, None]).reshape(-1, 3); C = np.stack([np.zeros((n, nv)), np.zeros((n, nv)), np.broadcast_to(np.clip(.45 - .4 * rr, 0, 1), (n, nv)), np.repeat(g.random((n, 1)), nv, 1)], -1).reshape(-1, 4); W = np.stack([np.repeat(np.broadcast_to(np.asarray(sway, float), (n,))[:, None], nv, 1) + .15 * rr[None], np.repeat(np.broadcast_to(np.asarray(ph, float), (n,))[:, None], nv, 1)], -1).reshape(-1, 2)
    return b.add(V.reshape(-1, 3), G, uv[F][None].repeat(n, 0).reshape(-1, 3, 2), C, FIGL, n=N.reshape(-1, 3), w=np.clip(W, 0, 1))
def fig_fruit(b, p, d, r, seed):
    """Dark purple fig with a short neck."""
    d = unit(d); B = basis(d); prof = [(0, 0), (.45, .03), (.80, .22), (1., .62), (.98, .95), (.78, 1.35), (.42, 1.72), (.20, 1.98), (.12, 2.18), (0, 2.2)]; q = PBuf(); lathe(q, [(r * a, r * z) for a, z in prof], A(p, float) - d * r * 2.2, d, 12, PLUM, seed, closed=False, grime=.25); b.merge(q)
PLUM = tint_instance(BARK_FIG, "FigSkin", (.30, .19, .27)); core.TILE_M.setdefault(PLUM, TILE_M[BARK_FIG])
BFIG = tint_instance(BARK_FIG, "OldBrown", (.60, .50, .41)); core.TILE_M.setdefault(BFIG, TILE_M[BARK_FIG])
def sprays(b, tips, dirs, seed, k=(3, 6), size=(.20, .34), Ls=(.10, .24), ph=0., sway=.55, out=None, hang=.42, fruit=.25):
    """Stout green shoots; the leaves stand round their ends on long stalks and turn their upper side to the light."""
    g = np.random.default_rng(seed); P, D, U, L_, SW, PH, FR = [], [], [], [], [], [], []; ph = np.broadcast_to(ph, (len(tips),))
    for i, (p, e) in enumerate(zip(tips, dirs)):
        e = unit(e + g.normal(0, .22, 3)); l = g.uniform(*Ls); q = A([p - e * .03, p + e * l * .5, p + e * l + Z * .02]); limb(b, q, A([.0075, .0065, .0048]), BFIG, key_seed(seed, i), seg=5, sway=(sway * .8, sway), phase=ph[i]); n = int(g.integers(*k)); a0 = g.uniform(0, 6.28); x = unit(np.cross(e, Z + .02 * X)); y = np.cross(e, x)
        for j in range(n):
            a = a0 + j * 2.4; c = p + e * l * (.25 + .78 * (j + 1) / n); o = unit(x * math.cos(a) + y * math.sin(a) + e * .30 + Z * .30); s = g.uniform(.07, .15); m = c + o * s * .6 + Z * .012; t = c + o * s - Z * .010; limb(b, A([c, m, t]), A([.0034, .0028, .0024]), ATLAS, key_seed(seed, i, j), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.03, .06), sway=(sway, sway + .05), phase=ph[i])
            h = nrm(A([o[0], o[1], 0]) + 1e-6); d = unit(h * g.uniform(.45, 1.) - Z * g.uniform(.15, 1.25) * hang * 1.5); u = unit(np.cross(np.cross(d, Z + .25 * h + g.normal(0, .28, 3)), d)); P.append(t); D.append(d); U.append(u); L_.append(g.uniform(*size)); SW.append(sway + .1); PH.append(ph[i])
            if g.random() < fruit and j < 3: fig_fruit(b, c - Z * .004 + o * .016, unit(Z * .7 - o * .55), g.uniform(.020, .027), key_seed(seed, "f", i, j))
    return fig_leaves(b, P, D, U, L_, seed + 1, A(SW), A(PH))
def fig_tree(seed):
    b = PBuf(); g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); C_ = [([(0, 0, -.35), (.02, 0, .35), (.12, .02, 1.15), (.36, .03, 1.90), (.66, .02, 2.36)], (.235, .165)), ([(.62, .02, 2.30), (1.10, -.02, 2.60), (1.70, .08, 2.78), (2.35, .02, 2.86), (3.00, -.12, 2.80), (3.60, -.22, 2.58)], (.150, .020)), ([(.55, .02, 2.22), (.95, .30, 2.98), (1.50, .60, 3.55), (2.15, .85, 3.92), (2.85, 1.05, 4.08)], (.125, .018)), ([(.42, .02, 2.02), (.28, -.35, 2.80), (.05, -.80, 3.48), (-.38, -1.25, 3.95)], (.105, .017)), ([(.36, .04, 1.90), (.0, .55, 2.65), (-.48, 1.05, 3.25), (-.98, 1.40, 3.52)], (.095, .016)), ([(1.38, .0, 2.69), (1.80, -.50, 2.80), (2.35, -1.05, 2.86), (2.90, -1.45, 2.70)], (.070, .014)), ([(1.90, .75, 3.79), (2.10, .35, 4.22), (2.50, -.10, 4.45)], (.050, .013))]
    TP, TD, TPH, H = [], [], [], []
    for k, (p, (r0, r1)) in enumerate(C_):
        n = 40 if k else 30; q = path(s("p", k), p, .05 if k else .02, n); r = r0 + (r1 - r0) * np.linspace(0, 1, n) ** (.75 if k else 1.); limb(b, q, r, BFIG, s("l", k), root_flare(.55, .32, 6, 1., .35) if k == 0 else None, moss=.30 if k == 0 else .18, rough=.13, sway=(0, .0 if k == 0 else .35), phase=k * .13, sp=(.035, .30)); H += hulls(q, r, np.arange(n), .05, .8) if k < 5 else []
        if k == 0: continue
        m = {1: 13, 2: 12, 3: 10, 4: 10, 5: 8, 6: 6}[k]
        for j in range(m):                                                             # side branches, thinner towards the end
            t = .22 + .78 * (j + .6) / m; i = min(int(t * (n - 1)), n - 2); e = unit(q[i + 1] - q[i]); sd = unit(np.cross(e, Z)) * (1 if j % 2 else -1); d = unit(e * .55 + sd * g.uniform(.35, .95) + Z * g.uniform(-.30, .55)); L = g.uniform(.28, .72) * (1.12 - .45 * t); w = path(s("w", k, j), [q[i], q[i] + d * L * .5 + Z * .04, q[i] + d * L - Z * .05 * L], .02, 9); limb(b, w, np.linspace(min(r[i] * .55, .022), .0075, 9), BFIG, s("b", k, j), moss=.05, sway=(.2, .5), phase=k * .13, seg=6)
            for v in (4, 8): dd = unit(w[v] - w[v - 1]); TP.append(w[v]); TD.append(dd + (sd * .5 if v == 4 else 0) + Z * .1); TPH.append((k * .13 + j * .07) % 1)
        TP.append(q[-1]); TD.append(q[-1] - q[-3]); TPH.append(k * .13)
    surface_roots(b, .20, s("rt"), 6, .6, BFIG, .35); sprays(b, A(TP), nrm(A(TD)), s("sp"), ph=A(TPH))
    return res(b, H, pivot="centre of the trunk at ground level (z = 0); the trunk goes 0.35 m below ground; the long limb reaches 3.6 m towards +X, 2.3 to 2.9 m above the ground", view=dict(az=-108, eye=1.65, fill=.92), close=dict(at=(2.9, -.3, 2.55), dist=1.7, az=-100, pitch=-14), notes="Old fig with a thick leaning trunk that forks at 2.0 m; the longest limb crosses a path. Broad five-lobed leaves of 20 to 34 cm, purple figs, smooth grey bark.")
# ------------------------------------------------------------------ white climber
def stars(b, P, N_, R, seed, mat, n=5, wide=.62, cup=.35, eye=True, sway=.5, ph=0.):
    """Small open flowers with n petals and a yellow eye."""
    g = np.random.default_rng(seed); P, N_ = A(P, float), nrm(A(N_, float)); m = len(P); x = nrm(np.cross(N_, g.normal(size=(m, 3)))); y = np.cross(N_, x); a = g.uniform(0, 6.283, (m, 1)) + np.arange(n)[None] * 2 * math.pi / n; d = x[:, None] * np.cos(a)[..., None] + y[:, None] * np.sin(a)[..., None] + N_[:, None] * cup; L = np.broadcast_to(np.asarray(R, float), (m,))[:, None] * g.uniform(.88, 1.10, (m, n)); p = np.repeat(P[:, None], n, 1).reshape(-1, 3); f = np.repeat(np.broadcast_to(ph, (m,)), n)
    leaves(b, p, nrm(d.reshape(-1, 3)), np.repeat(N_, n, 0), L.ravel(), L.ravel() * wide, CELL["petal_cream"], LEAF4, .25, None, .3, .05, sway, f); last_as(b, mat)
    if eye: leaves(b, P + N_ * .0015, x, N_, np.broadcast_to(np.asarray(R, float), (m,)) * .5, np.broadcast_to(np.asarray(R, float), (m,)) * .45, CELL["flower_eye"], LEAF2, 0., None, .3, .1, sway, np.broadcast_to(ph, (m,)))
def climber(seed):
    """Unfolded wall: s < 0 is the front (y = 0), s > 0 the side (x = 0) round the corner."""
    b = PBuf(); g = np.random.default_rng(seed); fold = lambda s, o, z: np.stack([np.where(s < 0, s + 0 * o, o), np.where(s < 0, -o, s), z], -1) if np.ndim(s) else A([s if s < 0 else o, -o if s < 0 else s, z], float); nrm_of = lambda s: np.where(np.asarray(s)[..., None] < 0, -Y, X)
    att = []; [att.append((s, z)) for s, z in zip(g.uniform(-2.3, 1.3, 5200), g.uniform(.15, 5.35, 5200)) if noise3(A([[s * .9, z * .7, 1.7]]), seed % 91)[0] + .55 * sstep(2.1, .3, abs(s + .35) - .10 * z * (z < 3)) - .30 * sstep(4.6, 5.4, z) > .22 - .10 * (z > 2.2)]; att = A(att); base = [(-.30, 0.), (-.18, 0.), (.16, 0.)]; Q = []
    for k in range(13):                                                                 # stems find their way up the corner and fan out
        s, z = base[k % 3]; s += g.normal(0, .05); tg = -2.0 + 3.1 * (k + .5) / 13; top = g.uniform(3.2, 5.3) * (1 - .22 * abs(tg + .3)); n = 34; t = np.linspace(0, 1, n); sp = s + (tg - s) * np.clip((t - .18) / .82, 0, 1) ** 1.5 + .09 * np.sin(t * 9 + k) * t; zp = -.12 + (top + .12) * t; o = .035 + .030 * np.abs(np.sin(t * 13 + 2 * k)) + .012 * (k % 3); o = np.where(np.abs(sp) < .07, np.maximum(o, .05), o); p = fold(sp, o, zp); cr = np.abs(sp) < .06; p[cr] = p[cr] + np.where(sp[cr, None] < 0, X, -Y) * .0; limb(b, p, np.linspace(.024 - .0008 * k, .0045, n), BARK_OAK, key_seed(seed, "s", k), rough=.08, moss=.15, grime=.5, sway=(0, .05), k_sp=4, seg=7); Q.append(np.c_[sp, zp])
    Q = np.vstack(Q); d2 = np.array([np.hypot(*(Q - a).T).min() for a in att]); keep = d2 < g.uniform(.12, .55, len(att)); att = att[keep]; m = len(att); th = .05 + .26 * np.clip(noise3(np.c_[att * 1.3, np.full(m, 4.)], 7) * .8 + .45, 0, 1); o = th * g.uniform(.35, 1., m); s = np.where(np.abs(att[:, 0]) < .02, -.02, att[:, 0]); pos = fold(s, o, att[:, 1]); out = nrm_of(s); d = nrm(out * .55 + UP * g.uniform(-.7, .5, m)[:, None] + g.normal(0, .5, (m, 3)))
    sprigs(b, pos, d, 7, .13, .062, .034, ("creeper", "orchard", "shrub", "willow"), seed + 1, None, LEAF4, 1 - o / th * .8, .35, g.random(m), upk=.35, light=.4, probs=(.40, .30, .20, .10)); j = np.argsort(-(o / th) + g.uniform(0, .5, m))[:int(m * .30)]
    fp = np.repeat(pos[j], 4, 0) + g.normal(0, .040, (4 * len(j), 3)) + np.repeat(out[j], 4, 0) * .055; fn = nrm(np.repeat(out[j], 4, 0) + UP * .35 + g.normal(0, .40, fp.shape)); stars(b, fp, fn, g.uniform(.020, .030, len(fp)), seed + 2, WHITE, sway=.35, ph=g.random(len(fp)))
    return res(b, [], pivot="corner of the house at ground level: the front wall is y = 0 (the plant covers x = -2.4 .. 0), the side wall is x = 0 (it reaches round to y = 1.3)", view=dict(az=-52, eye=1.7, fill=.92), close=dict(at=(-.2, -.2, 2.4), dist=1.5, az=-55, pitch=4), notes="Climber with white flowers on an outer house corner, 5.3 m high: thirteen old stems that rise at the corner and fan out over both walls. No collision. It needs a real corner of 90 degrees behind it.")
# ------------------------------------------------------------------ small plants
def rosemary(seed):
    b = PBuf(); g = np.random.default_rng(seed); PT, DT, S_, SH, FL = [], [], [], [], []; N0 = 64
    for k in range(N0):
        a = k * 2.4 + g.normal(0, .3); u = math.sqrt((k + .5) / N0); Hh = g.uniform(.82, 1.22) * (1 - .30 * u ** 2); q = arc(A([.22 * u * math.cos(a), .22 * u * math.sin(a), -.02]), a, .10 + .58 * u, -.50 * u + g.normal(0, .10), Hh, 11); f = g.random(); limb(b, q, np.linspace(.0090 - .003 * u, .0030, 11), BARK_OAK, key_seed(seed, k), k_sp=8, sp=(.06, .2), sway=(0, .6), phase=f, seg=4)
        for j in range(5, 10): e = q[j + 1] - q[j]; PT.append(q[j]); DT.append(unit(e)); S_.append(float(np.linalg.norm(e))); SH.append(.35); FL.append(f)
        for j in range(10): t = .30 + .70 * (j + 1) / 10; p = A([np.interp(t, np.linspace(0, 1, 11), q[:, c]) for c in range(3)]); e = unit(unit(q[-1] - q[-3]) * .6 + UP * .80 + g.normal(0, .38, 3)) if j < 9 else unit(q[-1] - q[-2]); l = g.uniform(.14, .25); spikes(b, [p], [p + e * l], .0022, CELL["stalk_green"], .3, .6, f, seed + k, 3); PT.append(p); DT.append(e); S_.append(l); SH.append(.45 * (1 - t)); FL.append(f)
    PT, DT, S_ = A(PT), A(DT), A(S_); needles(b, PT, DT, 46, .030, .0062, "needle_dwarf", seed + 3, S_, .95, (A([0, 0, .45]), A([.7, .7, .7])), A(SH), .65, A(FL), .30); last_as(b, ROSE); n = 520; j = g.choice(len(PT), n, p=S_ * np.clip(PT[:, 2], .1, 2) / (S_ * np.clip(PT[:, 2], .1, 2)).sum()); p = PT[j] + DT[j] * (S_[j] * g.uniform(.25, 1., n))[:, None]; o = nrm(g.normal(0, 1, (n, 3)) + UP * .6); stars(b, p + o * .016, o, g.uniform(.010, .0145, n), seed + 5, BLUE, 4, .72, .30, False, .6, g.random(n))
    return res(b, (), pivot="middle of the shrub at ground level", view=dict(az=-118, eye=1.3, fill=.92), close=dict(at=(.10, -.40, .85), dist=.70, az=-104, pitch=6), notes="Tall rosemary in flower: 64 upright woody stems, dense needles, some 520 pale blue flowers. About 1.4 m wide and 1.2 m high. Set several 0.9 m apart for a hedge.")
def cushion(seed):
    b = PBuf(); g = np.random.default_rng(seed); n = 210; a = g.uniform(0, 6.283, n); u = np.sqrt(g.random(n)); p = np.stack([.27 * u * np.cos(a), .24 * u * np.sin(a), 0 * u], 1); d = nrm(np.stack([u * np.cos(a), u * np.sin(a), .75 + 0 * u], 1) + g.normal(0, .25, (n, 3))); sprigs(b, p + UP * .02, d, 7, .16, .070, .017, ("willow", "pale", "orchard"), seed, None, LEAF4, .25, .4, g.random(n), hang=.6, stem=.002); FP, FN = [], []
    for i in range(46):
        a_, u_ = g.uniform(0, 6.283), math.sqrt(g.random()); q = arc(A([.20 * u_ * math.cos(a_), .18 * u_ * math.sin(a_), .02]), a_, .10 + .45 * u_, .25 * u_, g.uniform(.17, .33), 7); limb(b, q, np.linspace(.0022, .0014, 7), ATLAS, key_seed(seed, i), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .09), sway=(0, .7), phase=g.random())
        for j in range(int(g.integers(2, 5))): o = unit(g.normal(0, .55, 3) + UP + .5 * A([math.cos(a_), math.sin(a_), 0]) * u_); e = q[-1] + o * g.uniform(.010, .035); spikes(b, [q[-1]], [e], .0016, CELL["stalk_green"], .2, .7, 0., i * 7 + j, 3); FP.append(e); FN.append(o)
    stars(b, FP, FN, g.uniform(.021, .030, len(FP)), seed + 4, WHITE, 5, .74, .18, True, .7, 0.); return res(b, (), pivot="middle of the cushion at ground level", view=dict(small(.16, 55, .86, .35), az=-118), close=dict(at=(0, -.12, .24), dist=.42, az=-104, pitch=18), notes="Cushion of white garden flowers with narrow leaves, 0.6 m wide, 0.35 m high. For the edge of a stream or a path.")
def shrub_(seed):
    b = PBuf(); g = np.random.default_rng(seed); P, D, S_, PH = [], [], [], []
    for k in range(34):
        a, u = k * 2.4 + g.normal(0, .3), math.sqrt((k + .5) / 34); q = arc(A([.12 * u * math.cos(a), .12 * u * math.sin(a), -.03]), a, .10 + .58 * u, .20 * u + g.normal(0, .08), g.uniform(1.15, 1.72) * (1 - .30 * u ** 2), 12); f = g.random(); limb(b, q, np.linspace(.011 - .004 * u, .0034, 12), BARK_OAK, key_seed(seed, k), k_sp=8, sp=(.06, .25), sway=(0, .6), phase=f, seg=5)
        for t in np.linspace(.22, 1., 15): p = A([np.interp(t, np.linspace(0, 1, 12), q[:, c]) for c in range(3)]); P.append(p); D.append(unit(A([math.cos(a), math.sin(a), .55]) * .8 + g.normal(0, .55, 3) + UP * .3)); S_.append(.35 * (1 - t) + .02); PH.append(f)
    sprigs(b, A(P), A(D), 8, .20, .078, .040, ("orchard", "creeper", "succulent"), seed + 1, (A([0, 0, .75]), A([.75, .75, .95])), LEAF4, A(S_), .6, A(PH), upk=.5, light=.45, probs=(.45, .35, .20)); last_as(b, LIME_); return res(b, (), pivot="middle of the shrub at ground level", view=dict(az=-118, eye=1.5, fill=.92), close=dict(at=(.15, -.45, 1.05), dist=.85, az=-104, pitch=6), notes="Bright green garden shrub with many stems from the ground and oval leaves, 1.7 m high, 1.6 m wide.")
def citrus(seed):
    b = PBuf(); g = np.random.default_rng(seed); lathe(b, [(0, 0), (.150, 0), (.155, .006), (.200, .26), (.212, .275), (.212, .325), (.205, .335), (.186, .335), (.180, .300), (0, .300)], (0, 0, 0), Z, 36, TERRA, seed, closed=False, moss=.12, grime=.5); lathe(b, [(0, .292), (.100, .306), (.181, .296)][::-1], (0, 0, 0), Z, 24, SOIL, seed + 1, closed=False); q = path(seed, [(0, 0, .26), (.015, .01, .60), (-.01, .0, .92), (0, 0, 1.10)], .012, 14); limb(b, q, np.linspace(.022, .015, 14), BARK_OAK, seed, rough=.06, sway=(0, .2)); c, R = A([0, 0, 1.36]), A([.40, .40, .40]); P, D = [], []
    for k in range(20): u = g.normal(size=3); u[2] = abs(u[2]) * .9 - .25; u = unit(u); w = path(key_seed(seed, k), [q[-1] - Z * g.uniform(0, .10), c * .55 + (c + u * R) * .45 - Z * .05, c + u * R * .82], .02, 8); limb(b, w, np.linspace(.0095, .0035, 8), BARK_OAK, key_seed(seed, "b", k), seg=5, sway=(.15, .5), phase=k / 20)
    n = 520; u = nrm(g.normal(size=(n, 3))); r = g.uniform(.50, 1., n) ** .5 * (1 + .14 * noise3(u * 2.2, seed % 71)); p = c + u * r[:, None] * R; sprigs(b, p, nrm(u + UP * .3 + g.normal(0, .35, (n, 3))), 6, .10, .066, .031, ("orchard", "shrub", "creeper"), seed + 2, (c, R), LEAF4, np.clip(1.05 - r, .02, .6), .5, g.random(n), upk=.45, light=.35)
    for i in range(15): u_ = unit(g.normal(size=3) * A([1, 1, .7])); ball(b, c + u_ * R * .96 - Z * .03, .031, "fruit_gold", key_seed(seed, "f", i), 2, 1.08, .10, .3, .5); last_as(b, CITR)
    return res(b, [disc_hull(.20, 0, .335, 12), disc_hull(.05, .33, 1.05, 8)], pivot="middle of the pot on the floor", view=dict(az=-118, eye=1.4, fill=.92), close=dict(at=(0, -.30, 1.35), dist=.70, az=-104, pitch=6), notes="Small citrus tree in a clay pot, 1.8 m high with a round crown and fifteen orange fruits.")
ROWS = [(166, "FigTree_BroadLeavesOverPath", fig_tree), (197, "WhiteClimber_HouseCorner", climber), (188, "Rosemary_TallPaleBlue", rosemary), (193, "WhiteFlowers_Cushion", cushion), (171, "GardenShrub_FreshGreen", shrub_), (166, "CitrusTree_ClayPot", citrus)]
