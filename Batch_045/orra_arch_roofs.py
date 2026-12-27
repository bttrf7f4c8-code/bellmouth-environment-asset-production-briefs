"""Bellmouth roofs, floors, stairs, galleries, chimneys, rainwater goods and piles."""
from orra_arch_parts import *

# ---------------------------------------------------------------- roof coverings (instanced template tiles)
def _tpl_pantile(w=.23, ln=.40):
    n = 6; x = np.linspace(-w / 2 - .008, w / 2 + .012, n + 1); t = (x + w / 2) / w; z = -.010 * np.sin(np.pi * np.clip(t / .58, 0, 1)) + .040 * np.sin(np.pi * np.clip((t - .56) / .46, 0, 1)) ** .8
    V = np.vstack([np.c_[x, 0 * x - .012, z + .034], np.c_[x, 0 * x + ln - .012, z + .014], np.c_[x, 0 * x - .012, z + .018]]); i = np.arange(n); m = n + 1
    F = np.vstack([np.stack([i, i + 1, i + 1 + m, i + m], 1), np.stack([i + 2 * m, i + 1 + 2 * m, i + 1, i], 1)]); s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]
    U = np.vstack([np.c_[s, 0 * s], np.c_[s, 0 * s + ln], np.c_[s, 0 * s - .016]]); return V, F, U, np.r_[np.full(m, .15), np.full(m, .75), np.full(m, .9)]
def _tpl_slate(w=1., ln=.42, th=.011, lift=.013):
    V = np.array([(-w / 2, 0, lift + th), (w / 2, 0, lift + th), (w / 2, ln, th * .6), (-w / 2, ln, th * .6), (-w / 2, 0, lift), (w / 2, 0, lift), (w / 2, ln, 0), (-w / 2, ln, 0)]); F = np.array([(0, 1, 2, 3), (4, 5, 1, 0), (5, 6, 2, 1), (7, 4, 0, 3)])
    return V, F, np.c_[V[:, 0] + np.sign(V[:, 0]) * np.repeat([0, .012], 4), V[:, 1] + V[:, 2]], np.array([.15, .15, .6, .6, .9, .9, .9, .9])

def stamp(b, tpl, fr, A, Cc, mat, seed, sx=None, jit=(.006, .010, .003), wet=0., moss=0., ang=.018, uvrot=False, sy=None):
    """Vectorised instancing of one small template on a roof plane; every copy gets its own offset, tilt, UV shift and tint."""
    V, F, U, cav = tpl; n = len(A); r = np.random.default_rng(seed); m = len(V); P = np.repeat(V[None], n, 0)
    if sx is not None: P[:, :, 0] *= np.asarray(sx)[:, None]
    if sy is not None: P[:, :, 1] *= np.asarray(sy)[:, None]
    a = r.normal(0, ang, n); c, s = np.cos(a)[:, None], np.sin(a)[:, None]; P = np.stack([P[..., 0] * c - P[..., 1] * s, P[..., 0] * s + P[..., 1] * c, P[..., 2] + np.abs(r.normal(0, jit[2], n))[:, None]], -1)
    P += np.stack([A + r.normal(0, jit[0], n) * .5, Cc + r.normal(0, jit[1], n) * .6, 0 * A], 1)[:, None]; O, R = fr; W = P.reshape(-1, 3) @ R.T + O
    G = (F[None] + (np.arange(n) * m)[:, None, None]).reshape(-1, 4); uo = r.random((n, 2)); UU = np.repeat(U[None], n, 0)
    if sx is not None: UU[:, :, 0] = V[:, 0] * np.asarray(sx)[:, None] + (U[:, 0] - V[:, 0])
    if sy is not None: UU[:, :, 1] *= np.asarray(sy)[:, None]
    if uvrot: UU = UU[..., ::-1]
    UU = (UU / TILE_M[mat] + uo[:, None]).reshape(-1, 2); mo = np.clip(moss * (.4 + 1.2 * noise3(np.c_[A * .9, Cc * .9, 0 * A + seed % 97], 5)), 0, 1)
    C = np.stack([np.full(n * m, wet), (mo[:, None] * (.35 + cav[None])).ravel(), np.tile(cav, n) * .75, np.repeat(np.clip(r.normal(.5, .24, n), 0, 1), m)], 1); b.add(W, G, UU[G], np.clip(C, 0, 1), mat)

def span_at(poly, c):
    q = clip_poly(clip_poly(poly, (0, 1), c + 1e-4), (0, -1), -(c - 1e-4)); return None if q is None else (q[:, 0].min(), q[:, 0].max())

def copper_tray(b, p, fr, a0, a1, c0, c1, seed, th=.012):
    """One sheet between two standing seams, painted darker along the seams and towards the eave (vertex colour B)."""
    O, R = fr; rg = np.random.default_rng(seed); o = rg.random(2); base, rnd = rg.uniform(.10, .24), rg.random(); m = min(.06, (a1 - a0) / 4); T = TILE_M[COPPER]
    def col_(q): d = np.minimum(q[:, 0] - a0, a1 - q[:, 0]); return np.clip(np.stack([0 * d + .05, 0 * d, base + .42 * (1 - np.clip(d / .06, 0, 1)) + .30 * (1 - np.clip((q[:, 1] - c0) / .55, 0, 1)), 0 * d + rnd], 1), 0, 1)
    A = [a0 - .01, a0 + m, a1 - m, a1 + .01]; C = np.r_[c0 - .01, c0 + .18, c0 + .55, c1 + .01] if c1 - c0 > .8 else np.r_[c0 - .01, c1 + .01]
    for x0, x1 in zip(A[:-1], A[1:]):
        for y0, y1 in zip(C[:-1], C[1:]):
            q = p
            for n_, d_ in (((1, 0), x1), ((-1, 0), -x0), ((0, 1), y1), ((0, -1), -y0)): q = None if q is None else clip_poly(q, n_, d_)
            if q is None or len(q) < 3: continue
            k = np.arange(1, len(q) - 1); f = np.stack([0 * k, k, k + 1], 1); u = np.stack([-q[:, 1], q[:, 0]], 1) / T + o; b.add(np.c_[q, np.full(len(q), th)] @ R.T + O, f, u[f], col_(q), COPPER)
    n = len(p); i = np.arange(n); j = (i + 1) % n; s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(p, -1, 0) - p, axis=1))]; V = np.stack([np.c_[p, np.full(n, th)][i], np.c_[p, np.zeros(n)][i], np.c_[p, np.zeros(n)][j], np.c_[p, np.full(n, th)][j]], 1).reshape(-1, 3); U = np.stack([np.c_[0 * i, s[i]], np.c_[0 * i + th, s[i]], np.c_[0 * i + th, s[i + 1]], np.c_[0 * i, s[i + 1]]], 1) / T + o; b.add(V @ R.T + O, np.arange(4 * n).reshape(-1, 4), U, [.05, 0, .55, rnd], COPPER)

def cover(ctx, fr, poly, kind, seed):
    """Lay tiles, slates, shingles or standing-seam copper over a convex roof polygon in plane coordinates (a along eave, c up-slope)."""
    b = ctx.b; r = np.random.default_rng(seed); lo, hi = poly.min(0), poly.max(0); sh = 1 - float(np.clip(fr[1][:, 2] @ ctx.sun * 1.2, 0, 1)); ms = .10 + .55 * sh
    if kind == "copper":
        n = max(1, int(round((hi[0] - lo[0]) / .52))); e = np.linspace(lo[0], hi[0], n + 1); O, R = fr
        for i in range(n):
            p = clip_poly(clip_poly(poly, (1, 0), e[i + 1] - .001), (-1, 0), -e[i] - .001)
            if p is not None: copper_tray(b, p, fr, e[i], e[i + 1], lo[1], hi[1], ctx.sd("cu"))
        for x in np.clip(e, lo[0] + .016, hi[0] - .016):          # the outer seams sit on the sheet, clear of the bargeboard
            q = clip_poly(clip_poly(poly, (1, 0), x + .012), (-1, 0), -(x - .012))
            if q is not None and q[:, 1].max() - q[:, 1].min() > .1: bx(b, fr, x - .012, x + .012, q[:, 1].min(), q[:, 1].max(), .008, .048, COPPER, ctx.sd("seam"), "v", r=.003, grime=.4)
        return
    ex = dict(clay=.33, slate=.21, shingle=.18)[kind]; n = max(1, int(math.ceil((hi[1] - lo[1]) / ex))); ex = (hi[1] - lo[1]) / n; A, C, S = [], [], []; ncol = max(1, int(round((hi[0] - lo[0]) / .23))); cw = (hi[0] - lo[0]) / ncol
    for j in range(n):
        c = lo[1] + j * ex; sp = span_at(poly, min(c + ex * .5, hi[1] - 1e-3))
        if sp is None: continue
        if kind == "clay": a = lo[0] + (np.arange(ncol) + .5) * cw; a = a[(a > sp[0] - cw * .1) & (a < sp[1] + cw * .1)]; A += list(a); C += [c] * len(a)
        else:
            if sp[1] - sp[0] < .06: continue
            w = split_len(sp[1] - sp[0], .22, .34, r) if kind == "slate" else split_len(sp[1] - sp[0], .10, .20, r); x = sp[0] + np.cumsum(w) - w / 2; A += list(x); C += [c] * len(x); S += list(w * .985)
    A, C = np.array(A), np.array(C); top = np.full(len(A), 1e9)
    for p, q in zip(poly, np.roll(poly, -1, 0)):                       # height of the roof edge above each tile: tiles end at the hip or ridge
        if p[0] - q[0] > 1e-6: top = np.minimum(top, p[1] + (A - p[0]) / (q[0] - p[0]) * (q[1] - p[1]))
    ln = ex + .07 if kind == "clay" else ex * 2.05; sy = np.clip((top + .015 - C) / ln, .12, 1)
    S = np.array(S) if S else np.ones(len(A)); new = np.zeros(len(A), bool); Wp = np.c_[A, C + ex / 2, 0 * A] @ fr[1].T + fr[0]
    for q in getattr(ctx, "tile_patch", ()): new |= (Wp[:, 0] > q["x"][0]) & (Wp[:, 0] < q["x"][1]) & (Wp[:, 1] > q["y"][0]) & (Wp[:, 1] < q["y"][1]) & (np.random.default_rng(seed + 5).random(len(A)) < q.get("share", 1.))          # tiles replaced in a repair
    for i, old in ((~new, True), (new, False)):
        if not i.any(): continue
        if kind == "clay": stamp(b, _tpl_pantile(cw, ln), fr, A[i], C[i], CLAY if old else CLAY_NEW, seed, moss=ms if old else ms * .15, sy=sy[i])
        else: stamp(b, _tpl_slate(1., ln, .011 if kind == "slate" else .016, .013 if kind == "slate" else .018), fr, A[i], C[i], (SLATE if old else SLATE_NEW) if kind == "slate" else TIMBER if old else TIMBER_NEW, seed, S[i], jit=(.002, .009, .0025), moss=ms if old else ms * .15, ang=.010, uvrot=kind == "shingle", sy=sy[i])

def ridge(ctx, p0, p1, kind, fall=0.):
    """Overlapping half-round ridge or hip tiles (or a folded copper cap) along p0 -> p1. fall = slope of the roof on either side: the edges reach down to it."""
    b = ctx.b; p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; y = np.cross((0, 0, 1), d); y /= np.linalg.norm(y); z = np.cross(d, y); mat = dict(clay=CLAY, slate=CLAY, shingle=COPPER, copper=COPPER)[kind]; ln = .40 if mat == CLAY else L; n = max(1, int(round(L / ln))); ln = L / n; rad = .115 if mat == CLAY else .075; th = np.linspace(-.15, math.pi + .15, 9); leg = max(0., rad * fall - .030)
    for k in range(n):
        o = p0 + d * ln * k + z * (.012 + .004 * (k % 2)); sg = np.random.default_rng(ctx.sd("rg")); R2 = np.stack([d, y, z], 1) @ rot("x", sg.normal(0, .02)); rr = np.array([[rad + .012, 0], [rad, ln + .03], [rad - .004, 0]])
        pr = lambda rq: ([(rq * 1.02, -leg - .01, th[0] - leg / rq)] if leg > .005 else []) + [(rq * math.cos(t), rq * math.sin(t) * .85, t) for t in th] + ([(-rq * 1.02, -leg - .01, th[-1] + leg / rq)] if leg > .005 else []); V = np.array([[x, y_, z_] for rq, x in rr for y_, z_, _ in pr(rq)]); m = len(pr(rad)); i = np.arange(m - 1); F = np.vstack([np.stack([i, i + 1, i + m + 1, i + m], 1), np.stack([i, i + 2 * m, i + 2 * m + 1, i + 1], 1)]); U = np.array([[x - (0 if g < 2 else .016), rq * t] for g, (rq, x) in enumerate(rr) for _, _, t in pr(rq)]) / TILE_M[mat] + sg.random(2)
        b.add(V @ R2.T + o, F, U[F], [.0, .25, .75, sg.random() * .6], mat)
        for end, xe in ((k == 0, .018), (k == n - 1, ln + .012)):          # mortar plug: the first and last tile are not open tubes
            if not end: continue
            q = np.array([[xe, y_, z_] for y_, z_, _ in pr(rad - .003)]); j = np.arange(1, len(q) - 1); f = np.stack([0 * j, j, j + 1], 1); sgn = np.cross(q[1] - q[0], q[len(q) // 2] - q[0])[0]; f = f if (sgn > 0) == (xe > .1) else f[:, ::-1]; b.add(q @ R2.T + o, f, (q[:, 1:] / TILE_M[GRIT])[f], [0, 0, .6, .5], GRIT if mat == CLAY else mat)

class Plane:
    """Roof plane: z = z0 + slope . (xy - o); frame has a along the eave and c up the slope."""
    def __init__(s, O, e, up, t):                      # O on the eave line, e eave direction, up = horizontal up-slope direction, t = tan(pitch)
        s.e, s.u, s.t = np.asarray(e, float), np.asarray(up, float), t; c = 1 / math.sqrt(1 + t * t); s.c = c; sv = np.r_[s.u * c, t * c]; s.R = np.stack([np.r_[s.e, 0], sv, np.cross(np.r_[s.e, 0], sv)], 1); s.O = np.asarray(O, float)
    def z(s, x, y): return s.O[2] + ((np.array([x, y]) - s.O[:2]) @ s.u) * s.t
    def local(s, xy): q = np.asarray(xy, float) - s.O[:2]; return np.c_[q @ s.e, (q @ s.u) / s.c]
    def lin(s): g = s.u * s.t; return g, s.O[2] - s.O[:2] @ g          # z = g.xy + k

DECK = .055
def lay_plane(ctx, pl, plan_poly, kind, hull=True, tails=None, rafters=False):
    """Deck boards + covering for one plane given its plan outline (CCW or CW list of xy)."""
    p = pl.local(plan_poly); p = p if poly_area(p) > 0 else p[::-1]; O, R = pl.O + pl.R[:, 2] * DECK, pl.R; prism(ctx.b, p, (O, R), DECK - .004, TIMBER, ctx.sd("deck"), 0, grime=.6); cover(ctx, (O, R), p, kind, ctx.sd("cover"))
    if hull: ctx.hulls.append([tuple(np.array([a, c, w]) @ R.T + O) for a, c in p for w in (-DECK, .05)])
    if tails:                                             # rafter feet carry the eaves, spaced like real rafters
        L = p[:, 0].max(); n = max(2, int(round(L / .6)))
        for i in range(n + 1):
            a = .06 + (L - .12) * i / n; sp = span_at(p, tails * .6)
            if not sp or not sp[0] + .03 < a < sp[1] - .03: continue
            top = tails
            if rafters: q = clip_poly(clip_poly(p, (1, 0), a + .035), (-1, 0), -(a - .035)); top = max(tails, min(q[q[:, 0] < a, 1].max(), q[q[:, 0] > a, 1].max()) - .02)          # stop under the hip or ridge
            bx(ctx.b, (O, R), a - .035, a + .035, .015, top, -DECK - .115, -DECK + .002, TIMBER, ctx.sd("raf"), "v", r=.005, grime=.5)

def pipe(b, *a, **k):
    """Tube whose texture runs along its length: rain streaks go down a copper pipe, not round it."""
    n = len(b.U); tube(b, *a, **k); b.U[n:] = [np.stack([u[..., 1], -u[..., 0]], -1) for u in b.U[n:]]; return b

def gutter(ctx, p0, p1, down=(), z_to=0., wall_off=None):
    """Half-round copper gutter with brackets, plus downpipes [(t, wall point)] to a shoe above the ground."""
    b = ctx.b; p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = (p1 - p0) / np.linalg.norm(p1 - p0); L = np.linalg.norm(p1 - p0); y = np.cross((0, 0, 1), d); rad = .065; th = np.linspace(math.pi, 2 * math.pi, 8); prof = [(rad * math.cos(t), rad * math.sin(t)) for t in th]; inn = [((rad - .006) * math.cos(t), (rad - .006) * math.sin(t)) for t in th][::-1]; P = np.array(prof + inn); m = len(P); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]
    V = np.vstack([o + P[:, :1] * y + P[:, 1:] * np.array([0, 0, 1.]) for o in (p0, p1)]); i = np.arange(m); j = (i + 1) % m; F = np.stack([i, i + m, j + m, j], 1); U = np.stack([np.c_[0 * i, s[i]], np.c_[0 * i + L, s[i]], np.c_[0 * i + L, s[i + 1]], np.c_[0 * i, s[i + 1]]], 1)
    n = np.cross(V[F[0, 1]] - V[F[0, 0]], V[F[0, 2]] - V[F[0, 0]]); out = P[0, 0] * y
    if n @ out < 0: F, U = F[:, ::-1], U[:, ::-1]
    b.add(V, F, U, [.15, .03, .35, .5], COPPER_DARK)
    for e, sg in ((p0, -1), (p1, 1)): f = (np.asarray(e), np.stack([y * -sg, (0, 0, 1), -np.cross(y * -sg, (0, 0, 1)) * -1], 1)); q = np.array(prof) * (-sg, 1); q = q if poly_area(q) > 0 else q[::-1]; prism(b, q, f, .006, COPPER_DARK, 5, grime=.4)
    for k in range(max(2, int(L / 1.1)) + 1): c = p0 + d * (.08 + (L - .16) * k / max(2, int(L / 1.1))); tube(b, [c + y * (rad + .007) * math.cos(t) + np.array([0, 0, (rad + .007) * math.sin(t)]) for t in np.linspace(math.pi * .98, 2.02 * math.pi, 6)], .007, IRON, 4, ctx.sd("gb"), caps=False, grime=.6)
    for t, w in down:
        g = p0 + d * L * t; w = np.asarray(w, float); a = g + np.array([0, 0, -rad]); dr = max(.16, 1.0 * np.hypot(*(w - g)[:2])); path = [a, a - (0, 0, .08), np.array([w[0], w[1], a[2] - .08 - dr]), np.array([w[0], w[1], (a[2] + z_to) / 2]), np.array([w[0], w[1], z_to + .22]), np.array([w[0], w[1], z_to + .16]) + np.array([(g - w)[0], (g - w)[1], 0]) / max(np.hypot(*(g - w)[:2]), 1e-6) * .13 - (0, 0, .06)]
        pipe(b, path, .038, COPPER_DARK, 9, ctx.sd("dp"), caps=True, grime=.40, wet=.1)
        for z in np.arange(z_to + .5, a[2] - .5, 1.4): tube(b, [np.array([w[0] + .043 * math.cos(q), w[1] + .043 * math.sin(q), z]) for q in np.linspace(0, 2 * math.pi, 10, endpoint=False)], .009, IRON, 5, ctx.sd("dc"), closed=True, grime=.7)

def bargeboard(ctx, p0, p1, seed_mat=TIMBER, up_n=(0, 0, 1)): strut(ctx.b, p0, p1, .032, .20, seed_mat, ctx.sd("brg"), up=up_n, r=.005, grime=.45)

def roof(ctx, x0, x1, y0, y1, ze, spec, abut=(), against=None, z_ground=0.):
    """Build one wing's roof. Returns {side: ZTop or None} giving the wall-top line above ze for S,E,N,W and the ridge height.
    abut = sides that meet another wing (no overhang); against = planes of the main roof to die into."""
    st, pitch, kind = spec.get("style", "gable"), math.radians(spec.get("pitch_deg", 38)), spec.get("cover", "clay"); T = math.tan(pitch); oe = {s: (0. if s in abut else spec.get("eave", .38)) for s in "SENW"}; ov = {s: (0. if s in abut else spec.get("verge", .22)) for s in "SENW"}
    W, D = x1 - x0, y1 - y0; axis = spec.get("axis", "x" if W >= D else "y"); tops = dict.fromkeys("SENW"); g_on = spec.get("gutters", kind != "shingle"); raf = spec.get("open_rafters", False); up = np.array([0, 0, 1.])
    dn = lambda q: q                                                  # plan helper kept explicit below
    side = {"S": (np.array([x0, y0]), np.array([1., 0]), np.array([0, 1.]), W, D), "E": (np.array([x1, y0]), np.array([0, 1.]), np.array([-1., 0]), D, W), "N": (np.array([x1, y1]), np.array([-1., 0]), np.array([0, -1.]), W, D), "W": (np.array([x0, y1]), np.array([0, -1.]), np.array([1., 0]), D, W)}
    prv, nxt = dict(S="W", E="S", N="E", W="N"), dict(S="E", E="N", N="W", W="S"); wo = .075
    def eave_line(s, a0, a1):
        o, e, u, L, _ = side[s]; z = ze - oe[s] * T; q = lambda a, off, zz: np.r_[o + e * a - u * off, zz]
        if s in abut: return
        strut(ctx.b, q(a0 + (.024 if st == "hip" else 0), oe[s] - .012, z - .03), q(a1, oe[s] - .012, z - .03), .024, .15, TIMBER, ctx.sd("fascia"), r=.004, grime=.45)
        if g_on:
            ds = [(.03, q(.16, -wo * 0 + wo, 0)[:2])] if L < 7 else [(.03, q(.16, wo, 0)[:2]), (.97, q(L - .16, wo, 0)[:2])]
            if not spec.get("downpipes", True) or oe[s] < .1: ds = []
            gutter(ctx, q(a0 + .02, oe[s] + .068, z + .015), q(a1 - .02, oe[s] + .068, z + .015), [(t, np.r_[w, 0]) for t, w in ds], z_ground)
    def clip_main(pl, poly):
        if against is None: return np.array(poly, float)
        p = np.array(poly, float); p = p if poly_area(p) > 0 else p[::-1]
        for m in against:
            g, k = pl.lin(); gm, km = m.lin(); p = clip_poly(p, gm - g, k - km)
        return p
    if st == "gable":
        sides = "SN" if axis == "x" else "EW"; gb = "EW" if axis == "x" else "SN"; run = (D if axis == "x" else W) / 2; zr = ze + run * T; planes = {}
        for s in sides:
            o, e, u, L, _ = side[s]; a0, a1 = -ov[prv[s]], L + ov[nxt[s]]; ext = 0.
            if against is not None: a0, a1 = a0 - (40. if prv[s] in abut else 0), a1 + (40. if nxt[s] in abut else 0)
            pl = Plane(np.r_[o - u * oe[s], ze - oe[s] * T], e, u, T); planes[s] = pl; pp = [o + e * a - u * oe[s] if k < 2 else o + e * a + u * run for k, a in enumerate((a0, a1, a1, a0))]; pp = clip_main(pl, pp)
            if pp is None: continue
            lay_plane(ctx, pl, pp, kind, tails=oe[s] / math.cos(pitch) + .25 if oe[s] else None, rafters=raf); q = pl.local(pp); eave_line(s, max(q[:, 0].min(), -9) + (a0 * 0), min(q[:, 0].max(), 99)) if against is None else eave_line(s, -ov[prv[s]], L + ov[nxt[s]])
        o, e, u, L, _ = side[sides[0]]; pr = lambda a: np.r_[o + e * a + u * run, zr + DECK / math.cos(pitch) + .01]; a0, a1 = -ov[prv[sides[0]]], L + ov[nxt[sides[0]]]
        if against is not None:
            for m in against:
                g, k = m.lin(); base = o + u * run; ge = g @ e
                if abs(ge) > 1e-6:
                    t = (zr - k - g @ base) / ge
                    if prv[sides[0]] in abut and ge < 0: a0 = min(a0, t)
                    if nxt[sides[0]] in abut and ge > 0: a1 = max(a1, t)
        ridge(ctx, pr(a0 - .01), pr(a1 + .01), kind, T)
        for s in gb:
            o, e, u, L, _ = side[s]; tops[s] = ZTop([(0, ze), (L / 2, zr), (L, ze)])
            if s not in abut:
                out = -u; f = lambda a, z: np.r_[o + e * a + out * (ov[s] + .004), z]; se = [oe[prv[s]], oe[nxt[s]]]; dz = -.045
                bargeboard(ctx, f(-se[0] - .03, ze - (se[0] + .03) * T + dz + .06), f(L / 2, zr + dz + .06), up_n=(0, 0, 1)); o2 = np.r_[out * .003, 0]; bargeboard(ctx, f(L + se[1] + .03, ze - (se[1] + .03) * T + dz + .06) + o2, f(L / 2, zr + dz + .06) + o2, up_n=(0, 0, 1)); bx(ctx.b, frame(f(L / 2, zr), (*out, 0)), -.075, .075, -.24, .095, -.028, .024, TIMBER, ctx.sd("apex"), "v", r=.006, grime=.5)          # block over the mitre
        return tops, zr, list(planes.values())
    if st == "hip":
        oe.update({s: -.075 for s in abut}); m = min(W, D) / 2; zr = ze + m * T; planes = []; c = lambda x, y: np.array([x, y])          # deck and slates stay inside a party line
        r0, r1 = (c(x0 + m, y0 + m), c(x1 - m, y0 + m)) if W >= D else (c(x0 + m, y0 + m), c(x0 + m, y1 - m)); tops_ = dict(S=[r1, r0], N=[r0, r1], E=[r1], W=[r0]) if W > D + 1e-3 else dict(S=[r0], N=[r1], E=[r1, r0], W=[r0, r1]) if D > W + 1e-3 else dict.fromkeys("SENW", [r0]); P = {}; hips = []
        for s in "SENW":                                  # where two eaves differ (party wall) the hip still runs at 45 degrees from the wall corner
            o, e, u, L, _ = side[s]; p_, n_ = prv[s], nxt[s]; lo_ = min(oe[s], oe[p_]); hi_ = min(oe[s], oe[n_]); q = [o - e * oe[p_] - u * oe[s], o + e * (L + oe[n_]) - u * oe[s]] if oe[s] >= max(oe[p_], oe[n_]) - 1e-6 else [o - e * lo_ - u * oe[s], o + e * (L + hi_) - u * oe[s]]
            if oe[s] > oe[n_] + 1e-6: q.append(o + e * (L + oe[n_]) - u * oe[n_])
            P[s] = q + tops_[s] + ([o - e * oe[p_] - u * oe[p_]] if oe[s] > oe[p_] + 1e-6 else []); m_ = min(oe[s], oe[n_]); h0, h1 = o + e * (L + m_) - u * m_, tops_[s][0]; k_ = .16 / np.linalg.norm(h1 - h0) if abs(oe[s] - oe[n_]) > .01 and m_ < .01 else 0; hips.append((h0 + (h1 - h0) * k_, h1, ze - m_ * T + (zr - ze + m_ * T) * k_))          # at a party wall the first hip tile stays on this side of the joint
        for s in "SENW":
            o, e, u, L, _ = side[s]; pl = Plane(np.r_[o - u * oe[s], ze - oe[s] * T], e, u, T); planes.append(pl); lay_plane(ctx, pl, P[s], kind, tails=oe[s] / math.cos(pitch) + .25 if oe[s] > 0 else None, rafters=raf); eave_line(s, -min(oe[prv[s]], oe[s]), L + min(oe[nxt[s]], oe[s]))
        for s in spec.get("party", ()):                   # the roof starts 75 mm inside a party line: a bedding course closes the wall head under it
            fp, L = (np.r_[side[s][0], 0.], np.stack([np.r_[side[s][1], 0], up, np.r_[-side[s][2], 0]], 1)), side[s][3]; bx(ctx.b, fp, .003, L - .003, ze - .03, ze + .075 * T + .012, -.30, -.003, LIME, ctx.sd("bed"), hewn=True, step=.5, r=.006, grime=.5)
        h = DECK / math.cos(pitch) + .012; cz = lambda q, z: np.r_[q, z + h]
        for a, b_, ez in hips: ridge(ctx, cz(a, ez), cz(b_, zr), kind, T * .7)
        if abs(W - D) > .05:
            ridge(ctx, cz(r0, zr), cz(r1, zr), kind, T)
            if kind in ("shingle", "copper"): [tube(ctx.b, [(*q, zr + h + z) for z in (-.10, -.02, .06, .105, .125)], np.array([.150, .140, .118, .070, .012]), COPPER, 14, ctx.sd("boss"), grime=.3) for q in (r0, r1)]          # beaten copper cap over the point where the hips meet the ridge
        elif spec.get("finial", True): tube(ctx.b, [(*r0, zr + z) for z in (.02, .10, .14, .30, .46)], np.array([.10, .07, .03, .035, .008]), COPPER, 10, ctx.sd("fin"), grime=.3)
        return tops, zr, planes
    if st == "shed":                                      # low = side of the low eave
        s = spec.get("low", "S"); o, e, u, L, dp = side[s]; opp = dict(S="N", N="S", E="W", W="E")[s]; far = dp + (oe[opp] if opp not in abut else .03); pl = Plane(np.r_[o - u * oe[s], ze - oe[s] * T], e, u, T); a0, a1 = -ov[prv[s]], L + ov[nxt[s]]; pp = [o + e * a0 - u * oe[s], o + e * a1 - u * oe[s], o + e * a1 + u * far, o + e * a0 + u * far]
        lay_plane(ctx, pl, pp, kind, tails=oe[s] / math.cos(pitch) + .25 if oe[s] else None, rafters=raf); eave_line(s, a0, a1); zh = ze + dp * T; tops[opp] = ZTop([(0, zh), (side[opp][3], zh)]); tops[prv[s]] = ZTop([(0, zh), (dp, ze)]) ; tops[nxt[s]] = ZTop([(0, ze), (dp, zh)])
        for q in (prv[s], nxt[s]):
            if q in abut: continue
            a = a0 - .004 if q == prv[s] else a1 + .004; f = lambda t: np.r_[o + e * a + u * t, ze + t * T + .015]; bargeboard(ctx, f(-oe[s] - .03), f(far))
        if opp not in abut: a = far + .012; strut(ctx.b, np.r_[o + e * a0 + u * a, ze + far * T - .02], np.r_[o + e * a1 + u * a, ze + far * T - .02], .024, .18, TIMBER, ctx.sd("fas"), r=.004)
        return tops, zh, [pl]
    if st == "flat":
        ph = spec.get("parapet", .90); b = ctx.b; field(b, x0 + .28, x1 - .28, y0 + .28, y1 - .28, .8, lambda X, Y: ze + .02 + 0 * X + .02 * (X - x0) / W, COPPER, lambda X, Y, Z: np.stack([0 * X + .25, 0 * X + .1, 0 * X + .45, 0 * X + .5], -1)); ctx.hbox(x0, x1, y0, y1, ze - .2, ze + .02)
        for s in "SENW": tops[s] = ZTop([(0, ze + ph), (side[s][3], ze + ph)])
        for s in "SENW":
            o, e, u, L, _ = side[s]; f = frame(np.r_[o, 0], np.r_[-u, 0]); n = max(1, int(round(L / .9)))
            for k in range(n): bx(b, f, L * k / n + (.0 if k else -.05), L * (k + 1) / n - .008 + (.05 if k == n - 1 else 0), ze + ph - .01, ze + ph + .09, -.36, .06, LIME, ctx.sd("cope"), hewn=True, step=.4, r=.014, moss=.2)
            fi = (f[0] + f[1] @ np.array([L, 0, -.30]), f[1] @ np.diag([-1, 1, -1.])); surf(ctx, fi, .28, L - .28, ze, ze + ph, [], spec.get("parapet_mat", PLASTER), .005, .5)
        return tops, ze + ph, []
    if st == "sawtooth":                                  # vertical north-side glazing: even light, no direct sun
        n = spec.get("teeth", 3); tw = W / n; h = spec.get("rise", 1.35); zl = ze; b = ctx.b; pts = []
        for i in range(n):
            a, c_ = x0 + tw * i, x0 + tw * (i + 1); lo_, hi_ = (c_, a) if spec.get("face", "W") == "W" else (a, c_); t = h / tw; uu = np.array([1., 0]) if hi_ > lo_ else np.array([-1., 0]); ee = np.array([0, -1.]) if uu[0] > 0 else np.array([0, 1.]); O = np.array([lo_, y1 + ov["N"] if uu[0] > 0 else y0 - ov["S"]])
            pl = Plane(np.r_[O, zl], ee, uu, t); yy = (y0 - ov["S"], y1 + ov["N"]); lay_plane(ctx, pl, [(lo_, yy[0]), (hi_ - uu[0] * .0, yy[0]), (hi_, yy[1]), (lo_, yy[1])], kind)
            f = frame((hi_, 0, 0), (uu[0], 0, 0)); u0 = y0 if uu[0] > 0 else -y1; m = max(2, int(round(D / 1.0)))
            for k in range(m): o_ = dict(type="window", x0=u0 + .15 + (D - .3) * k / m, x1=u0 + .15 + (D - .3) * (k + 1) / m, z0=zl + .12, z1=zl + h - .06, leaves=1, rows=2, cols=2); window(ctx, f, o_, spec.get("paint", P_SAGE), .0)
            bx(b, f, u0, u0 + D, zl - .02, zl + .13, -.10, .05, TIMBER, ctx.sd("sw")); bx(b, f, u0 - ov["S"], u0 + D + ov["S"], zl + h - .07, zl + h + .05, -.10, .06, TIMBER, ctx.sd("sw")); ridge(ctx, (hi_, yy[0], zl + h + DECK), (hi_, yy[1], zl + h + DECK), "copper"); pts.append((a, c_, uu[0]))
        tops["S"] = ZTop([q for a, c_, s_ in pts for q in (((a - x0, zl + h), (c_ - x0 - 1e-3, zl)) if s_ < 0 else ((a - x0, zl), (c_ - x0 - 1e-3, zl + h)))]); tops["N"] = ZTop([(W - u, z) for u, z in tops["S"].p[::-1]]); last = pts[-1]; tops["W" if last[2] < 0 else "E"] = None
        return tops, zl + h, []
    raise ValueError(f"unknown roof style {st!r}")

