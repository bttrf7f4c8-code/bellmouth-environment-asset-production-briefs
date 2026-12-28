"""Working parts shared by the third harbour kit: sheaves, hooks, nets, corrugated sheet, tilted assemblies, slip paint."""
from harbor_base import *
plate = hplate
TANNED = tint_instance(ROPE, "Tanned", (.50, .235, .150), False)           # nets boiled with bark
def as_green(g, mat=GIRON):
    """Paint the iron of a sub-assembly."""
    g.mats[:] = [mat if m == IRON else m for m in g.mats]; return g
def sheave(b, c, R, axis, seed, mat=IRON, w=1.):
    lathe(b, [(.02, -.022 * w), (R * .28, -.028 * w), (R * .28, -.012 * w), (R * .72, -.010 * w), (R * .80, -.028 * w), (R, -.030 * w), (R, -.022 * w), (R * .86, 0), (R, .022 * w), (R, .030 * w), (R * .80, .028 * w), (R * .72, .010 * w), (R * .28, .012 * w), (R * .28, .028 * w), (.02, .022 * w)], c, axis, 32, mat, seed, grime=.6); a = unit(axis); rod(b, V(*c) - a * .07 * w, V(*c) + a * .07 * w, max(.012, R * .11), IRON, seed, 10)
HOOK = np.array([(0, 0, 0), (0, 0, -.06), (.01, 0, -.11), (.052, 0, -.150), (.080, 0, -.205), (.066, 0, -.262), (.010, 0, -.292), (-.050, 0, -.270), (-.078, 0, -.222), (-.076, 0, -.190)])
def hook(b, p, seed, k=1., yaw=0.):
    """Swivel weight and hook hanging from p."""
    lathe(b, [(0, -.24 * k), (.028 * k, -.24 * k), (.066 * k, -.20 * k), (.080 * k, -.12 * k), (.070 * k, -.05 * k), (.034 * k, -.01 * k), (.022 * k, 0), (0, 0)], p, n=18, mat=IRON, seed=seed, grime=.6); tube(b, HOOK * k @ rot("z", yaw).T + p - V(0, 0, .22 * k), np.array([.017, .017, .019, .023, .026, .027, .026, .021, .014, .006]) * k, IRON, 10, seed, grime=.4); return V(*p) - V(0, 0, .50 * k)
def net(b, fn, U, vs, m, seed, mat=ROPE, r=.0033, hems=(0, -1), cork=.30):
    """Diamond netting with real openings: zigzag strands that meet at every knot. fn(u, v) places the sheet, vs = rows of knots."""
    nu = int(U / m); j = np.arange(len(vs)); K = []
    for i in range(-1, nu + 1):
        for e in (0, 1):
            u = -U / 2 + (i + 1 + .4925 * np.where((j + e) % 2 == 0, 1, -1)) * m
            if u.min() < -U / 2 - .01 or u.max() > U / 2 + .01: continue
            P = fn(u, vs); tube(b, P, r, mat, 5, key_seed(seed, i, e), grime=.75); K.append(P)
    K = np.vstack(K); _, k = np.unique(np.round(K / .02).astype(int), axis=0, return_index=True); P = K[k]; o = np.array([(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]) * r * 2.4; f = np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)])
    Q = (P[:, None] + o).reshape(-1, 3); F = (f[None] + np.arange(len(P))[:, None, None] * 6).reshape(-1, 3); b.add(Q, F, Q[F][..., [0, 2]] * 8, [0, 0, .7, .4], mat)
    for h in hems:
        ue = np.linspace(-U / 2, U / 2, max(20, int(U * 24))); e = fn(ue, np.full(len(ue), vs[h])); tube(b, e, .0075, mat, 7, key_seed(seed, "hem", h), grime=.6)
        for q in (np.linspace(2, len(ue) - 4, max(2, int(U / cork))).astype(int) if cork else ()): d = unit(e[q + 1] - e[q - 1]); lathe(b, [(0, 0), (.022, 0), (.030, .012), (.031, .055), (.022, .068), (0, .068)], e[q] - d * .034, d, 10, BLEACH, key_seed(seed, "ck", h, q), grime=.9)
def over_pole(x0, y0, z0, pr, spread=.10, sway=1., phase=0.):
    """Net hung over a pole along x, gathered in soft folds."""
    def fn(u, v):
        s = np.abs(v); sg = np.sign(v); arc = pr * math.pi / 2; k = np.clip(s / arc, 0, 1) * math.pi / 2; t = np.clip((s - arc) / .8, 0, 1); y = np.where(s < arc, pr * np.sin(k), pr + spread * np.clip((s - arc) / 1.4, 0, 1) ** .8 + sway * (.055 * np.sin(u * 7.1 + sg * 1.3 + phase) + .03 * np.sin(u * 15 + sg + phase)) * t); hem = 1 + .055 * np.sin(u * 3.1 + sg + phase) + .03 * np.sin(u * 8 + 2 * sg + phase)
        return np.stack([x0 + u * (1 - .055 * np.clip(s / 1.4, 0, 1)) + .012 * np.sin(v * 9 + u * 4), y0 + sg * y, z0 + np.where(s < arc, pr * np.cos(k), -(s - arc) * hem)], -1)
    return fn
FLOAT = HIGH - .05                                         # tide paint for floating pieces: the wet line sits at z = +0.05
def tilt(b, g, ang, p=(0, 0, 0)): return b.merge(g.xform(rot("y", ang), p))
def tilt_hull(ctx, ang, p, x0, x1, y0, y1, z0, z1): R = rot("y", ang); ctx.hulls.append([tuple(R @ np.array(q) + np.asarray(p, float)) for q in box_hull(x0, x1, y0, y1, z0, z1)])
def _slope(ctx, S_, hulls):
    ctx.b.deform(lambda Q: np.c_[Q[:, :2], Q[:, 2] - Q[:, 0] * S_]); ctx.hulls = [[(x, y, z - x * S_) for x, y, z in h] for h in hulls]
def _wet_paint(tidal, L_):
    def fn(Q, C):
        m = pnoise_xy(Q[:, 0], Q[:, 1], L_, 6, 896, 3, 4.); C = C.copy()
        if tidal: C[:, 0] = np.maximum(C[:, 0], .85); C[:, 1] = np.clip(C[:, 1] + .35 + .7 * m, 0, .9); C[:, 2] = np.clip(C[:, 2] + .4, 0, 1)
        else: C[:, 0] = np.clip(C[:, 0] + .12 + .3 * m, 0, 1); C[:, 1] = np.clip(C[:, 1] + .05 + .4 * m, 0, .7); C[:, 2] = np.clip(C[:, 2] + .15, 0, 1)
        return C
    return fn
CLEAR = register_material("M_BM_HallGlass", 1., None, kind="glass", color=(.84, .90, .87))        # thin reeded roof glass; the reeds are a normal-map option in the README
def glass_sheet(b, G, seed, t=.005): return slab_grid(b, G, t, CLEAR, seed, grime=.15)
def corrugated(b, fn, x0, x1, s0, s1, seed, pitch=.125, amp=.018, ns=None, mat=GIRON, t=.003, grime=.5):
    """Corrugated sheet, waves along x. fn(s) -> (y, z, ny, nz) of the surface line at arc length s."""
    n = int(round((x1 - x0) / pitch * 6)); xs = np.linspace(x0, x1, n + 1); S_ = np.linspace(s0, s1, ns or max(2, int((s1 - s0) / .35) + 2)); r = np.random.default_rng(seed); lift = np.linspace(.0, .010, len(S_))[::-1]
    G = np.zeros((n + 1, len(S_), 3)); w = amp * np.cos((xs) / pitch * 2 * math.pi)
    for j, q in enumerate(S_): y, z, ny, nz = fn(q); G[:, j] = np.stack([xs, y + ny * (w + lift[j]), z + nz * (w + lift[j])], 1)
    return slab_grid(b, G, t, mat, seed, grime=grime)
