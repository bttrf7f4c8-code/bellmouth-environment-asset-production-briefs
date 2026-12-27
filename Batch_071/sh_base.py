"""Riveted ship hulls, sheered decks and deck gear for Batch_071. +X is the bow, z = 0 the waterline, s = +1 port (+Y)."""
from veh_ships import *

def ring(b, c, R, r, axis, mat=IRON, seed=0, n=16, seg=6, arc=None, **k):
    B = basis(axis); t = np.arange(n) * 2 * np.pi / n if arc is None else np.linspace(*arc, n); return tube(b, np.asarray(c, float) + R * (np.cos(t)[:, None] * B[:, 0] + np.sin(t)[:, None] * B[:, 1]), r, mat, seg, seed, closed=arc is None, grime=.7, **k)

class Steamer(Hull):
    """Hull of a small cargo steamer: straight raked stem, full middle body, round counter stern over a rudder. Sheered, so decks follow zs(t)."""
    k0 = .10                                                              # share of the length over which the keel rises to the counter
    def zk(h, t):
        t = np.asarray(t, float); a = np.clip((h.k0 * 2.1 - t) / (h.k0 * 2.1), 0, 1); return -h.draft + (h.draft + h.rocker[0]) * a ** 1.7 + h.rocker[1] * np.clip((t - .86) / .14, 0, 1) ** 2
    def plan(h, t, k):
        """Half width as a share of B / 2 at length t and height share k: round at the deck, sharp at the keel."""
        t = np.asarray(t, float); a = np.clip((.27 - t) / .27, 0, 1); f = np.clip((t - .56) / .44, 0, 1); return np.clip(1 - a ** (2.3 + .5 * k), 0, None) ** (.50 + .75 * (1 - k)) * np.clip(1 - f ** (1.75 + .55 * k), 0, None) ** (1.0 - .34 * k)
    def beam(h, t): return h.B / 2 * h.plan(t, 1.)
    def pt(h, t, q, s=1, out=0.):
        t, q = np.broadcast_arrays(np.asarray(t, float), np.asarray(q, float)); zs, zk = h.zs(t), h.zk(t); a = q * np.pi / 2; v = np.clip((t - .60) / .40, 0, 1) ** 1.3 + np.clip((.30 - t) / .30, 0, 1) ** 1.2 * .9
        z = zk + (zs - zk) * (1 - np.cos(a)) ** (h.full[1] + (.95 - h.full[1]) * v); k = np.clip((z - zk) / np.maximum(zs - zk, 1e-6), 0, 1); y = h.B / 2 * h.plan(t, k) * np.sin(a) ** (h.full[0] + (.85 - h.full[0]) * v)
        x = (t - .5) * h.L + h.sr * np.clip((t - .80) / .20, 0, 1) ** 2 * (k - .5) * 2 - h.ar * np.clip((.16 - t) / .16, 0, 1) ** 1.5 * k; P = np.stack([x, s * y, z], -1)
        return P + h.nrm(t, q, s) * np.asarray(out)[..., None] if np.any(out) else P
def tmap(u):
    """Even steps u in 0..1 become finer towards both rounded ends."""
    u = np.asarray(u, float); a, c = .22, .86; return np.where(u < a, a * .55 * (u / a) ** 2 + a * .45 * (u / a) ** 3 * 1., np.where(u > c, c + (1 - c) * (1 - (1 - (u - c) / (1 - c)) ** 1.6), u))
def quads(G): return G if np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0])[1] * np.sign(G[..., 1].mean()) > 0 else G[:, ::-1]
def rivets(b, P, N, r=.016, seed=0, mat=None):
    """Rivet heads as four-sided points, 4 triangles each: only a glint from 3 m on."""
    P, N = np.atleast_2d(A(P, float)), np.atleast_2d(A(N, float)); n = len(P)
    if not n: return b
    N = nrm_rows(np.broadcast_to(N, (n, 3))); ref = np.where(np.abs(N[:, 2:]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); a = nrm_rows(np.cross(ref, N)); c = np.cross(N, a); V = np.concatenate([(P + a * r * i + c * r * j - N * r * .15)[:, None] for i, j in ((1, 0), (0, 1), (-1, 0), (0, -1))] + [(P + N * r * .62)[:, None]], 1).reshape(-1, 3)
    o = np.arange(n) * 5; F = np.concatenate([np.stack([o + i, o + (i + 1) % 4, o + 4], 1) for i in range(4)]); U = np.tile(A([[[0, 0], [.03, 0], [.015, .02]]]), (len(F), 1, 1)) + np.random.default_rng(seed).random((len(F), 1, 2)); C = np.zeros((len(V), 4)); C[:, 2] = .75; C[:, 3] = .5; return b.add(V, F, U, C, mat or HULLB)
def shell(b, h, qs, mats, seed, t=.014, n=9, gates=(), qg=1., inner=(STOVE, WHITE), rz=-.4, rstep=.30):
    """Plates in and out: every second strake lies on its neighbours. gates = ranges of t left open above girth qg. inner = colour behind the plates below and above qg."""
    TG = np.unique(np.r_[tmap(np.linspace(0, 1, 76)), .24 * np.linspace(0, 1, 13) ** 1.5]); TG = TG[np.r_[True, np.diff(TG)[:-1] > 6e-4, True]]          # all strakes share these stations, so that they do not cut through each other on the curve
    for s in (-1, 1):
        for k in range(len(qs) - 1):
            odd = k % 2; dq = qs[k + 1] - qs[k]; a, c = qs[k] - (.15 * dq if odd else 0), min(1., qs[k + 1] + (.15 * dq if odd else 0)); e = tmap(np.linspace(0, 1, n + 1) + (np.r_[0, np.full(n - 1, .5 / n * (k % 4) / 2 - .02), 0])); cuts = list(zip(e[:-1], e[1:])); up = qs[k] >= qg - 1e-6
            if up:
                for g0, g1 in gates: cuts = [z_ for x0, x1 in cuts for z_ in ([(x0, x1)] if x1 <= g0 or x0 >= g1 else [p for p in ((x0, g0), (g1, x1)) if p[1] - p[0] > .002])]
            for i, (t0, t1) in enumerate(cuts):
                T = np.r_[t0, TG[(TG > t0 + .0012) & (TG < t1 - .0012)], t1 - .00008]; m = len(T); Q = np.linspace(a, c, 4 if k < 4 else 3); O = (t if odd else 0.) + t / 2; G = np.stack([h.pt(T, np.full(m, max(q, .004)), s, O) for q in Q], 1); slab_grid(b, quads(G), t, mats[k], key_seed(seed, s, k, i), grime=.40 + .25 * (k < len(qs) * .45))
                if odd or i:                                              # rivets: two rows on the lapped edges, one on each butt
                    x = np.arange(h.pt(t0, 1.)[0] + .15, h.pt(t1, 1.)[0] - .05, rstep); tt = np.clip(np.interp(x, h.pt(np.linspace(0, 1, 90), np.ones(90))[:, 0], np.linspace(0, 1, 90)), t0, t1); L_ = [(tt, np.full(len(tt), q)) for q in ((a + .055 * dq, c - .055 * dq) if odd else ())] + [(np.full(4, t0 + .0011), np.linspace(a + .12 * dq, c - .12 * dq, 4))]
                    for tq, qq in L_:
                        P = h.pt(tq, qq, s, t * (2 if odd else 1)); ok = (P[:, 2] > rz) & (tq > .012) & (tq < .985); ok.any() and rivets(b, P[ok], h.nrm(tq, qq, s)[ok], .017, seed + k, mats[k])
        gg = [g for r in gates for g in r]
        for (q0, q1), mt, brk in (((.03, qg), inner[0], ()), ((qg, 1.), inner[1], gg)):
            e = [0., *brk, 1.]
            for t0, t1 in zip(e[::2], e[1::2]): T = np.clip(tmap(np.linspace(0, 1, 60)), t0, t1); T = T[np.r_[True, np.diff(T) > 1e-6]]; G = np.stack([h.pt(T, np.full(len(T), q), s, -.060 if mt is inner[0] else -.016) for q in np.linspace(q0, q1, 14 if mt is inner[0] else 3)], 1); slab_grid(b, quads(G), .006, mt, key_seed(seed, "in", s, q0, t0), grime=.6)
    return b
def raised(b, h, x0, x1, H, mat, seed, slope=1.2, flare=.05, t=.014, inner=None):
    """Side plating of forecastle or poop above the sheer line; the inner end sweeps down over `slope` metres. x0 -> x1 runs from the end of the ship to the break. Returns height(x)."""
    sg = 1 if x0 > x1 else -1; X_ = h.pt(np.linspace(0, 1, 400), np.ones(400))[:, 0]; tt = lambda x: np.interp(x, X_, np.linspace(0, 1, 400)); hh = lambda x: H * np.clip(((x - x1) * sg + slope) / slope, 0, 1) ** .8 if slope else H + 0 * x
    u = tmap(np.linspace(0, 1, 90)); T = u[(u >= tt(x1 - slope) - 1e-9)] if sg > 0 else u[(u <= tt(x1 + slope) + 1e-9)]; T = np.unique(np.r_[T, tt(x1 - sg * slope), tt(x1), tt(x1 - sg * slope * .5), 1. if sg > 0 else 0.]); T = T[np.r_[True, np.diff(T)[:-1] > 4e-4, True]]                    # stations that nearly coincide would give triangles without area
    for s in (-1, 1):
        P = h.pt(T, np.ones(len(T)), s); N = nrm_rows(h.nrm(T, np.full(len(T), .985), s) * [1, 1, 0]); hx = np.maximum(hh(P[:, 0]), .02)
        for o, m in ((t / 2, mat), (-.016, inner or mat)): G = np.stack([P + Z * (hx * r)[:, None] + N * (o + flare * r * hx / H)[:, None] - Z * (.05 if r == 0 else 0) for r in (0, .5, 1)], 1); slab_grid(b, quads(G), t if o > 0 else .006, m, key_seed(seed, s, o), grime=.4)
        C = P + Z * hx[:, None] + N * (flare * hx / H)[:, None]; sweep(b, C + Z * .012, N, np.repeat(Z[None], len(T), 0), .10, .030, mat, key_seed(seed, "cap", s), 8, 5., .4); ok = hx > H * .3; ok[[0, -1]] = False; rivets(b, P[ok] + Z * .05 + N[ok] * t, N[ok], .017, seed, mat)
    return hh
def outline(h, z, x0, x1, inset=.02, up=None, n=60):
    """Half width of the hull as a function of x at height z(x), or at the sheer line where the deck lies above it."""
    T = tmap(np.linspace(0, 1, 240)); P = A([h.pt(t, h.q_at(t, min(float(z((t - .5) * h.L)), float(h.zs(t)) - 1e-4))) for t in T]); i = np.argsort(P[:, 0]); return lambda x: np.maximum(np.interp(x, P[i, 0], P[i, 1], 0., 0.) - inset, .003)
def sdeck(b, hw, z, x0, x1, seed, w=.165, mat=OILED, camber_=.05, B=4., th=.030, n=26, edge=STOVE):
    """Planked deck that follows the sheer z(x), cut to the half width hw(x), on a dark bed with an iron waterway at the side. z = walking surface at the centre."""
    xs = np.linspace(x0, x1, n); zz = lambda x, y: z(x) - camber_ * (np.asarray(y) / B) ** 2; v = np.linspace(-1, 1, 7); G = np.stack([np.stack([xs, y * hw(xs), zz(xs, y * hw(xs)) - th - .008], 1) for y in v], 1); slab_grid(b, G if np.cross(G[1, 3] - G[0, 3], G[0, 4] - G[0, 3])[2] > 0 else G[:, ::-1], .010, STOVE, seed)
    f = np.linspace(x0 + .01, x1 - .01, 160); m = int(hw(f).max() / w) + 1
    for i in range(-m, m + 1):
        y = i * w; ok = f[hw(f) - .17 > abs(y) + w / 2 - .02]
        if len(ok) < 4: continue
        u = np.linspace(ok[0], ok[-1], max(3, int((ok[-1] - ok[0]) / 1.1))); G = np.stack([np.stack([u, 0 * u + y + o, zz(u, y + o) - th / 2], 1) for o in (-w / 2 + .0025, w / 2 - .0025)], 1); slab_grid(b, G, th, mat, key_seed(seed, i), grime=.55)
    for s in (-1, 1): u = np.linspace(x0, x1, 40); G = np.stack([np.stack([u, s * np.maximum(hw(u) - o, .001), zz(u, hw(u)) - .012 + dz], 1) for o, dz in ((.0, .012), (.20, -.002))], 1); slab_grid(b, G if np.cross(G[20, 0] - G[19, 0], G[19, 1] - G[19, 0])[2] > 0 else G[:, ::-1], .010, edge, key_seed(seed, "w", s), grime=.7, wet=.2)
    return zz
def porthole(b, p, n, seed, r=.150, k=16, deadlight=False):
    """Brass-rimmed round light on a plate."""
    n = unit(n); lathe(b, [(r * .74, -.012), (r * 1.14, -.012), (r * 1.14, .012), (r * 1.02, .024), (r * .74, .014)], p, n, k, BRASS, seed); lathe(b, [(0, 0), (r * .80, 0), (r * .80, .006), (0, .006)], p, n, k, PANE, seed, closed=False); lathe(b, [(0, -.010), (r * .80, -.010), (r * .80, -.004), (0, -.004)], p, n, k, STOVE, seed, closed=False); return b
def sidelights(b, h, xs, z, seed, r=.150, out=.028):
    X_ = h.pt(np.linspace(0, 1, 400), np.full(400, .8))[:, 0]
    for s in (-1, 1):
        for x in xs: t = float(np.interp(x, X_, np.linspace(0, 1, 400))); p, nn = boat_side(b, h, t, z(x) if callable(z) else z, s, out + .012); porthole(b, p, nn, key_seed(seed, s, x), r)
def steelwall(b, p0, p1, z0, z1, seed, mat=WHITE, t=.04, every=1.45, doors=(), ports=(), pz=1.45, r=.150, windows=()):
    """Riveted steel wall seen from the right of p0 -> p1, base at z0. doors, ports, windows = distances along the wall. Doors stand closed."""
    p0, p1 = A([*p0, 0], float), A([*p1, 0], float); L = np.linalg.norm(p1 - p0); e = (p1 - p0) / L; n = np.cross(e, Z); M = np.stack([e, Z, n], 1); H = z1 - z0; at = lambda u, z, o=0.: p0 + e * u + Z * (z0 + z) + n * o
    ax = .002 if abs(e[0]) > .7 else 0.; prism(b, [(.002, ax), (L - .002, ax), (L - .002, H - ax), (.002, H - ax)], (at(0, 0, 0), M), t, mat, seed); m = max(1, round(L / every))
    for i in range(1, m): u = L * i / m; clear = all(abs(u - d) > .48 for d in doors) and all(abs(u - q) > .24 for q in ports) and all(abs(u - q) > .50 for q in windows); clear and beam(b, at(u, .10, .004), at(u, H - .06, .004), .075, .010, mat, key_seed(seed, i), up=e, r=.002, step=.6, amp=.0002) and rivets(b, [at(u + o, z, .009) for o in (-.022, .022) for z in np.arange(.2, H - .1, .24)], n, .013, seed, mat)
    beam(b, at(0, .06, .006), at(L, .06, .006), .10, .014, mat, seed + 1, r=.002, step=.8, amp=.0002, up=Z)
    for d in doors:
        w, hh = .36, min(1.86, H - .22); poly = lambda k, b0=.0: [(d - w - k, .10 - b0), (d + w + k, .10 - b0), (d + w + k, .10 + hh - .14 + k * .4), (d + w - .14 + k * .4, .10 + hh + k), (d - w + .14 - k * .4, .10 + hh + k), (d - w - k, .10 + hh - .14 + k * .4)]; F_ = lambda o: (at(0, 0, o), M)
        prism(b, poly(.055, .03), F_(.016), .020, mat, key_seed(seed, "df", d), uvang=math.pi / 2); prism(b, poly(0.), F_(.036), .022, VARN if d < 0 else mat, key_seed(seed, "d", d), uvang=math.pi / 2); porthole(b, at(d, .10 + hh * .76, .050), n, key_seed(seed, "dp", d), .120, 14); [rod(b, at(d - w + .05, z, .044), at(d - w + .05, z + .16, .044), .015, IRON, seed, 7) for z in (.42, 1.35)]; tube(b, [at(d + w - .09, 1.0, .036), at(d + w - .09, 1.0, .085), at(d + w - .20, 1.0, .085)], .010, BRASS, 7, seed)
    for q in ports: porthole(b, at(q, pz, .014), n, key_seed(seed, "p", q), r)
    for q in windows:
        for u0, u1, z_, zz_ in ((q - .36, q + .36, 1.05, 1.11), (q - .36, q + .36, 1.80, 1.86)): beam(b, at(u0, (z_ + zz_) / 2, .016), at(u1, (z_ + zz_) / 2, .016), .06, .045, VARN, key_seed(seed, "wh", q, z_), **KV)
        [beam(b, at(q + o, 1.08, .014), at(q + o, 1.83, .014), .050, .040, VARN, key_seed(seed, "wv", q, o), up=e, **KV) for o in (-.33, 0, .33)]; prism(b, [(q - .33, 1.10), (q + .33, 1.10), (q + .33, 1.82), (q - .33, 1.82)], (at(0, 0, .014), M), .005, PANE, seed); prism(b, [(q - .33, 1.10), (q + .33, 1.10), (q + .33, 1.82), (q - .33, 1.82)], (at(0, 0, .006), M), .003, STOVE, seed)
    return at
def house(b, x0, x1, hw, z0, z1, seed, mat=WHITE, front={}, back={}, side={}, top=True):
    """Closed deck house of steel walls; the walls stand z0(x) deep. Options per wall as in steelwall."""
    z = z0 if callable(z0) else (lambda x: z0); zl = min(z(x0), z(x1)); C = [(x1, -hw), (x1, hw), (x0, hw), (x0, -hw)]
    steelwall(b, C[0], C[1], z(x1), z1, key_seed(seed, "f"), mat, **front); steelwall(b, C[2], C[3], z(x0), z1, key_seed(seed, "b"), mat, **back); steelwall(b, C[3], C[0], zl, z1, key_seed(seed, "r"), mat, **side); steelwall(b, C[1], C[2], zl, z1, key_seed(seed, "l"), mat, **side)
    [beam(b, (x, y, z(x)), (x, y, z1), .07, .07, mat, key_seed(seed, "c", x, y), up=X, r=.025, step=.8, amp=.0002) for x, y in C]
    if top: prism(b, [(x0, -hw), (x1, -hw), (x1, hw), (x0, hw)], (A([0, 0, z1]), np.eye(3)), .03, mat, seed + 9)
    return [(x, y, w) for x, y in C for w in (z(x) - .1, z1)]
def boom(b, p0, p1, r, seed, mat=OCHRE):
    """Tapered spar with iron bands and a gooseneck at p0."""
    p0, p1 = A(p0, float), A(p1, float); d = unit(p1 - p0); L = np.linalg.norm(p1 - p0); lathe(b, [(0, 0), (r * .62, 0), (r * .85, L * .12), (r, L * .5), (r * .80, L * .85), (r * .58, L - .02), (r * .4, L), (0, L)], p0, d, 14, mat, seed, closed=False, along=True); [lathe(b, [(r * .5, z - .04), (r * 1.10 + .01, z - .04), (r * 1.10 + .01, z + .04), (r * .5, z + .04)], p0, d, 14, IRON, seed) for z in (L * .06, L * .94)]; return d, L
def block2(b, p, ax, seed, r=.10):
    """Rope block: two cheeks and a sheave."""
    ax = unit(ax)
    for s in (-1, 1): rnd(b, [(0, 0), (r, 0), (r * 1.03, .018), (0, .020)], A(p, float) + ax * (s * .030 - .010), OILED, key_seed(seed, s), 14, axis=ax)
    rnd(b, [(0, -.018), (r * .80, -.018), (r * .70, 0), (r * .80, .018), (0, .018)], p, BRASS, seed, 14, axis=ax); return b
def shrouds(b, h, top, xs, seed, z=lambda x: 0., r=.014, hw=None, rat=.40):
    """Rope shrouds from the mast top to the rail on both sides, with ratlines between them and turnbuckles at the foot."""
    for s in (-1, 1):
        F = [A([x, s * hw(x), z(x)]) for x in xs]; [tube(b, [f + (top - f) * .035, top], r, ROPE, 6, key_seed(seed, "s", s, i)) for i, f in enumerate(F)]; [rod(b, f, f + (top - f) * .040, .020, IRON, key_seed(seed, "t", s, i), 8) for i, f in enumerate(F)]; n = int(np.linalg.norm(top - F[0]) * .80 / rat)
        for k in range(1, n): u = .05 + .80 * k / n; a, c = F[0] + (top - F[0]) * u, F[-1] + (top - F[-1]) * u; tube(b, [a, (a + c) / 2 - Z * .015, c], .0075, ROPE, 5, key_seed(seed, "r", s, k))
    return b
def hatch(b, x0, x1, hw, z, seed, coam=.55, cover=True):
    """Cargo hatch: steel coaming, boards, tarpaulin held by battens and wedges."""
    zt = z + coam
    for s in (-1, 1): beam(b, (x0 - .03, s * hw, z + coam / 2 - .06), (x1 + .03, s * hw, z + coam / 2 - .06), .060, coam + .12, STOVE, key_seed(seed, "a", s), r=.008, step=.6, amp=.0004); [prism(b, [(0, 0), (.16, 0), (0, .36)], (A([x, s * (hw + .03), z + .05]), np.stack([Y * s, Z, np.cross(Y * s, Z)], 1)), .018, STOVE, key_seed(seed, "k", s, x)) for x in np.linspace(x0 + .3, x1 - .3, 4)]
    for x in (x0, x1): beam(b, (x, -hw, z + coam / 2 - .06), (x, hw, z + coam / 2 - .06), .060, coam + .12, STOVE, key_seed(seed, "e", x), up=Z, r=.008, step=.6, amp=.0004)
    n = 13; xs, ys = np.linspace(x0 - .05, x1 + .05, 15), np.r_[-hw - .052, np.linspace(-hw - .035, hw + .035, 11), hw + .052]; g = np.random.default_rng(seed); G = A([[(x, y, zt + .055 + .05 * (1 - (y / hw) ** 2) + .010 * math.sin(x * 9 + y * 3) * math.sin(y * 4.1 + x) - (.30 if abs(y) > hw + .04 else 0)) for y in ys] for x in xs]); cloth(b, G, .012, WAXED, seed + 1, .55)
    for x, e in ((x0, -1), (x1, 1)): G = A([[(x + e * (.045 + .010 * j), y, zt + .055 + .05 * (1 - (y / hw) ** 2) * (j == 0) - .30 * j) for j in (0, 1)] for y in ys[1:-1]]); G = G if np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0])[0] * e > 0 else G[:, ::-1]; slab_grid(b, G, .012, WAXED, key_seed(seed, "f", e), grime=.6); beam(b, (x + e * .066, -hw, zt - .14), (x + e * .066, hw, zt - .14), .07, .016, IRON, key_seed(seed, "bt", e), up=Z, **IK)
    [beam(b, (x0, s * (hw + .070), zt - .14), (x1, s * (hw + .070), zt - .14), .016, .07, IRON, key_seed(seed, "bs", s), **IK) for s in (-1, 1)]; [tube(b, [(x, -hw - .09, zt - .20), (x, -hw - .07, zt + .06), (x, 0, zt + .118), (x, hw + .07, zt + .06), (x, hw + .09, zt - .20)], .012, ROPE, 6, key_seed(seed, "rp", x)) for x in np.linspace(x0 + .5, x1 - .5, 3)]
    return box_hull(x0 - .07, x1 + .07, -hw - .07, hw + .07, z - .05, zt + .10)
def steam_winch(b, c, seed, yaw=0.):
    """Steam cargo winch: bed, two cylinders, gear wheels, drum with rope and two warping ends."""
    q = PBuf(); [beam(q, (-.62, y, .07), (.62, y, .07), .10, .14, GIRON, key_seed(seed, "b", y), **KG) for y in (-.52, .52)]; [beam(q, (x, -.56, .05), (x, .56, .05), .10, .10, GIRON, key_seed(seed, "c", x), **KG) for x in (-.5, .5)]
    for y in (-.52, .52): prism(q, [(-.20, .13), (.34, .13), (.18, .74), (-.02, .74)], (A([0, y + .025, 0]), XZY), .05, GIRON, key_seed(seed, "f", y)); lathe(q, [(0, 0), (.115, 0), (.115, .05), (.095, .07), (.095, .36), (.115, .38), (.115, .43), (0, .43)], (-.62, y * 1.28, .30), X, 16, GIRON, key_seed(seed, "y", y), closed=False); rod(q, (-.20, y * 1.28, .30), (.08, y * 1.28, .42), .020, BRASS, seed, 8); lathe(q, [(0, 0), (.24, 0), (.24, .035), (0, .035)], (.10, y * 1.28 - .017, .44), Y, 22, IRON, key_seed(seed, "cr", y), closed=False)
    rod(q, (.10, -.98, .62), (.10, .98, .62), .032, IRON, seed, 10); lathe(q, [(0, -.42), (.26, -.42), (.26, -.38), (.14, -.36), (.14, .36), (.26, .38), (.26, .42), (0, .42)], (.10, 0, .62), Y, 22, IRON, seed, closed=False); n = 22; a = np.linspace(0, n * 2 * np.pi, n * 12); tube(q, np.stack([.10 + .155 * np.cos(a), np.linspace(-.32, .32, len(a)), .62 + .155 * np.sin(a)], 1), .015, ROPE, 5, seed)
    [lathe(q, [(0, 0), (.14, 0), (.14, .02), (.085, .06), (.08, .16), (.13, .24), (.13, .26), (0, .26)], (.10, s * .72, .62), Y * s, 18, IRON, key_seed(seed, "w", s), closed=False) for s in (-1, 1)]; lathe(q, [(.30, -.03), (.36, -.03), (.36, .03), (.30, .03)], (.10, .62, .62), Y, 30, IRON, seed + 3); [beam(q, (.10, .62, .62), (.10 + .33 * math.cos(k), .62, .62 + .33 * math.sin(k)), .03, .05, IRON, key_seed(seed, "sp", k), up=Y, **IK) for k in np.arange(5) * 2 * np.pi / 5]
    tube(q, [(-.40, .72, .44), (-.40, .72, .62), (-.55, .72, .80), (-.55, .20, .80), (-.55, .20, .10)], .028, BROWNCOP, 8, seed); wheel(q, (-.55, .46, .86), Z, .10, seed + 4, 5, IRON, .008, .02); return b.merge(q.xform(rot("z", yaw), A(c, float)))
