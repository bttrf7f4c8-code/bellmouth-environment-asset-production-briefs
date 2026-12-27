"""Open shipyard hall of the harbour (concept art): riveted green lattice arches of 24 m span, glass vault, open front towards the water. Bays of 6 m run along +Y."""
from lm_base import *
YV = Vault(12.0, 8.0, 8.4); YB = 6.0; HC = .42             # half depth of the lattice arch

def lattice_arch(b, V_, x, seed, z0=.62, hc=HC, w=.44, pitch=.92, mat=GIRON, rv=.30):
    """Arch of four angles with crossed flats, square to X at x."""
    P0, N0, _ = V_.line(z0, 0., 61, 12)
    for s in (-1, 1):
        P = P0 + N0 * s * hc; Q = np.c_[np.full(len(P), x), P]; sweep(b, Q, w, .022, (1, 0, 0), mat, key_seed(seed, "fl", s), .45, bevel=.006); Lq = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        for e in (-1, 1): sweep(b, np.c_[np.full(len(P), x + e * .075), P0 + N0 * s * (hc - .075)], .014, .13, (1, 0, 0), mat, key_seed(seed, "an", s, e), .5)
        q = np.arange(rv / 2, Lq[-1], rv); f = lambda A: np.stack([np.interp(q, Lq, A[:, k]) for k in range(A.shape[1])], 1); n = f(np.c_[np.zeros(len(P)), N0]) * s; n /= np.linalg.norm(n, axis=1)[:, None]; [rivets(b, f(Q) + n * .011 + V(e * .14, 0, 0), n, .017, key_seed(seed, "rv", s, e), mat) for e in (-1, 1)]
    _, _, L = V_.line(z0, 0., 61, 12); n = int(round(L[-1] / pitch)); q = np.linspace(0, L[-1], n + 1); (a, na), (c, nc) = V_.on(q[:-1], z0), V_.on(q[1:], z0); r = hc - .07
    for i in range(n):
        for e, k in ((-1, 1), (1, -1)): p0, p1 = V(x + e * .075, *(a[i] - na[i] * r * k)), V(x + e * .075, *(c[i] + nc[i] * r * k)); sweep(b, [p0, p1], .012, .085, (1, 0, 0), mat, key_seed(seed, "x", i, e), .5)
        if i % 4 == 0: m, nm = a[i], na[i]; lobox(b, (.17, .012, 2 * r), V(x, *m), np.stack([V(1, 0, 0), np.cross(V(0, *nm), V(1, 0, 0)), V(0, *nm)], 1), mat, key_seed(seed, "b", i), .0002, .5)
def arch_foot(b, ctx, V_, x, s, seed, z0=.62, hc=HC):
    """Stone block and cast shoe under an arch."""
    y = s * V_.HY; hew(b, (1.10, 1.46, .74), (x, y, .13), I3, LIME, key_seed(seed, "b"), r=.045, amp=.010, chips=.04, moss=.3); lobox(b, (.74, 1.12, .05), (x, y, .525), X3, GIRON, 5, .0004, .7); lobox(b, (.56, .96, .10), (x, y, .60), X3, GIRON, 6, .0004, .7); [lobox(b, (.03, .10, .30), (x + e * .16, y + g * .47, .74), X3, GIRON, 7, .0002, .6) for e in (-1, 1) for g in (-1, 1)]
    [bolt(b, (x + e * .30, y + g * .48, .55), UP, .030, 5, GIRON) for e in (-1, 1) for g in (-1, 1)]; ctx.hbox(x - .55, x + .55, y - .73, y + .73, 0, .55); ctx.hbox(x - .22, x + .22, y - .46, y + .46, .5, V_.SPZ)
def arch_hulls(ctx, V_, x0, x1, d0, d1, k=8):
    q = np.linspace(-V_.a0, V_.a0, k + 1); ctx.hulls += [[(x, (V_.R + d) * math.sin(p), V_.zc + (V_.R + d) * math.cos(p)) for x in (x0, x1) for d in (d0, d1) for p in (a, c)] for a, c in zip(q[:-1], q[1:])]
def skin(b, ctx, V_, x0, x1, off, zg, seed, bar=.75, row=.98, zp=1.05, ext=0.):
    """Glazed vault between x0 and x1: bars, panes, and corrugated iron on the lower wall between zp and zg."""
    P, N_, L = V_.line(zg, off); X = np.linspace(x0, x1, int(round((x1 - x0) / bar)) + 1)
    for i, x in enumerate(X): e = 1 if i == 0 else (-1 if i == len(X) - 1 else 0); sweep(b, np.c_[np.full(len(P), x + e * .0125), P], .024 if e else .040, .070, (1, 0, 0), GIRON, key_seed(seed, "gb", i), .5)
    x0, x1 = x0 - ext, x1 + ext                             # pieces that are cut to length run past the cut
    for j, q in enumerate(np.linspace(.03, L[-1] - .03, int(round(L[-1] / row)) + 1)): (y, z), (ny, nz) = V_.on(q, zg, off + .004); sweep(b, [(x0, y, z), (x1, y, z)], .034, .030, (0, nz, -ny), GIRON, key_seed(seed, "hb", j), .5)
    G = V_.line(zg, off + .040)[0]; glass_sheet(b, np.array([[(x, *p) for x in (x0, x1)] for p in G])[::-1], key_seed(seed, "gl"))
    for s in (-1, 1):
        y = s * (V_.HY + off); corrugated(b, lambda q, y=y, s=s: (y + s * .010, q, s, 0), x0, x1, zp, zg + .06, key_seed(seed, "co", s), ns=3) if s > 0 else corrugated(b, lambda q, y=y: (y - .010, zg + .06 + zp - q, -1, 0), x0, x1, zp, zg + .06, key_seed(seed, "co", s), ns=3)
        [sweep(b, [(x0, y - s * .045, z), (x1, y - s * .045, z)], .07, .06, (0, 1, 0), GIRON, key_seed(seed, "gr", s, z), .5) for z in (zp + .05, (zp + zg) / 2, zg)]

def yard_bay(seed):
    ctx = Ctx(seed); b = ctx.b; xm = YB / 2; lattice_arch(b, YV, xm, key_seed(seed, "la")); OF = HC + .34; ZG = 3.30; P, _, L = YV.line(0.)
    for s in (-1, 1): arch_foot(b, ctx, YV, xm, s, key_seed(seed, "ft", s))
    for k, q in enumerate(np.linspace(L[8] * .5, L[-1] - L[8] * .5, 21)):         # purlins: Z sections over the arches
        (y, z), (ny, nz) = YV.on(q, 0., HC + .15); n = V(0, ny, nz); ibar(b, [(x, y, z) for x in np.linspace(-.04, YB + .04, 5)], np.cross(n, V(1, 0, 0)), .22, .11, key_seed(seed, "pu", k), tw=.010, tf=.012)
        (y, z), _ = YV.on(q, 0., HC + .02); lobox(b, (.20, .16, .035), (xm, y, z), np.stack([V(1, 0, 0), np.cross(n, V(1, 0, 0)), n], 1), GIRON, 4, .0002, .6)
    for s in (-1, 1):
        y = s * YV.HY; ibar(b, [(x, y, YV.SPZ - .35) for x in np.linspace(-.04, YB + .04, 7)], (0, 1, 0), .56, .26, key_seed(seed, "eb", s), pitch=.30, r=.015, heads=(-1,)); ibar(b, [(x, y, 4.35) for x in np.linspace(-.04, YB + .04, 7)], (0, 1, 0), .34, .20, key_seed(seed, "mb", s), pitch=.30, r=.013, heads=(-1,))
        for d in (-1, 1): spandrel(b, V(xm + d * .23, y, YV.SPZ - .63), (d, 0, 0), 1.75, key_seed(seed, "sp", s, d), .07); spandrel(b, V(xm + d * .23, y, 4.18), (d, 0, 0), 1.05, key_seed(seed, "sq", s, d), .06)
        fo = frame((0 if s < 0 else YB, y + s * (OF + .10), 0), (0, s, 0)); fi = frame((YB if s < 0 else 0, y + s * (OF - .28), 0), (0, -s, 0)); [coursed(b, f, 0, YB, [.33, .32, .30], .6, 1.05, key_seed(seed, "pl", s, i), 0., periodic=True, depth=.18, spacing=.13, moss=.25) for i, f in enumerate((fo, fi))]
        x = 0.
        for i, l in enumerate(split_len(YB, .85, 1.3, np.random.default_rng(key_seed(seed, "cp", s)))): hew(b, (l - .006, .46, .12), (x + l / 2, y + s * (OF - .09), 1.01), I3, LIME, key_seed(seed, "cp", s, i), r=.026, amp=.006, moss=.3); x += l
        ctx.hbox(0, YB, *sorted((y + s * (OF - .28), y + s * (OF + .10))), 0, 1.07); ctx.hbox(0, YB, *sorted((y + s * (OF - .10), y + s * (OF + .06))), 1.07, YV.SPZ); ctx.hbox(0, YB, y - .13, y + .13, YV.SPZ - .64, YV.SPZ - .06); ctx.hbox(0, YB, y - .10, y + .10, 4.17, 4.53)
    skin(b, ctx, YV, 0., YB, OF, ZG, key_seed(seed, "sk"), ext=.04); t = float(YV.top(0, OF)) + .05                   # ridge ventilator
    for s in (-1, 1):
        [tb(b, FL, -.04, YB + .04, s * 1.25 - .05, s * 1.25 + .05, t + q, t + q + .014, GIRON, key_seed(seed, "lv", s, q), checks=0, r=.002) for q in (.08, .22, .36, .50, .64)]; [ts(b, (x, s * 1.25, t - .18), (x, s * 1.25, t + .82), .05, .07, GIRON, key_seed(seed, "vp", s, x), checks=0, r=.003) for x in (.12, 1.56, 3., 4.44, 5.88)]; lobox(b, (YB + .08, .20, .012), (xm, s * 1.36, t + .03), rot("x", -s * .14), GIRON, 5, .0002, .6)
    slab_grid(b, np.array([[(x, y, t + .80 + .42 * (1 - (y / 1.60) ** 2)) for x in (-.04, YB + .04)] for y in np.linspace(-1.60, 1.60, 13)])[::-1], .010, PATINA, 12, grime=.4, swap=True)
    arch_hulls(ctx, YV, 0, YB, OF - .10, OF + .10); arch_hulls(ctx, YV, xm - .22, xm + .22, -HC, HC)
    z = float(YV.top(0, -HC)); rod(b, (xm, 0, z - .9), (xm, 0, z), .020, GIRON, 5, 10); street_lantern(b, (xm, 0, z - .84), .30, 1.0, key_seed(seed, "lan"))
    ctx = turn_front(ctx)
    return udone(ctx, module=(0, YB, 0), clips=tile_clips(y0=0, y1=YB, cap=True), pivot="centre line of the hall at the front of the bay, z = 0 on the quay", connections=[("front", (0, 0, 0), (0, -1, 0)), ("back", (0, YB, 0), (0, 1, 0)), ("lamp", (0, xm, round(z - 1.5, 3)), (0, 0, -1))], view=dict(az=-58, eye=1.8, ground_z=0, fill=1.0), close=dict(at=(11.2, 3., 7.4), az=196, pitch=16, dist=9.), notes="One bay of the open shipyard hall: riveted lattice arch of 24 m span in the middle of the bay, 16.4 m to the crown, glass vault on a low wall, corrugated iron along the lower wall, ridge ventilator. Bays butt every 6 m along Y, as many as the ship needs. Clear width 22.5 m between the feet, clear height 15.9 m.")

def yard_portal(seed):
    """Heavy front arch with a second inner arch and a web of rods between them."""
    ctx = Ctx(seed); b = ctx.b; VO = YV; lattice_arch(b, VO, -.30, key_seed(seed, "o"), hc=.62, w=.52, pitch=1.15); VI = Vault(10.55, 7.4, 6.9)
    for s in (-1, 1):
        y = s * 12.; hew(b, (1.40, 1.90, .74), (-.30, y, .13), I3, LIME, key_seed(seed, "b", s), r=.05, amp=.010, chips=.04, moss=.3); lobox(b, (.86, 1.50, .06), (-.30, y, .53), X3, GIRON, 5, .0004, .7); lobox(b, (.66, 1.34, .10), (-.30, y, .60), X3, GIRON, 6, .0004, .7); [bolt(b, (-.30 + e * .36, y + g * .66, .56), UP, .032, 5, GIRON) for e in (-1, 1) for g in (-1, 1)]; ctx.hbox(-1.0, .40, y - .95, y + .95, 0, .56); ctx.hbox(-.58, -.02, y - .64, y + .64, .5, VO.SPZ)
    P, N_, L = VI.line(4.6, 0., 61, 8); Q = np.c_[np.full(len(P), -.30), P]; sweep(b, Q, .34, .022, (1, 0, 0), GIRON, key_seed(seed, "i"), .5, bevel=.006); sweep(b, np.c_[np.full(len(P), -.30), P + N_ * .10], .016, .20, (1, 0, 0), GIRON, key_seed(seed, "j"), .5)
    n = 44; q = np.linspace(0, L[-1], n + 1); (A, nA) = VI.on(q, 4.6, .18)                                                                      # ties from the inner to the outer arch
    B_ = np.array([p + m * _reach(VO, p, m, -.60) for p, m in zip(A, nA)]); [rod(b, V(-.30, *A[i]), V(-.30, *B_[i]), .030, GIRON, key_seed(seed, "r", i), 10) for i in range(n + 1)]
    for i in range(0, n): m = (A[i] + A[i + 1] + B_[i] + B_[i + 1]) / 4; R_ = min(np.linalg.norm(A[i] - A[i + 1]), np.linalg.norm(B_[i] - B_[i + 1])) * .46; ring(b, V(-.30, *m), min(R_, .46 * np.linalg.norm(A[i] - B_[i])), .020, (1, 0, 0), GIRON, 6, 24, 6)
    for s in (-1, 1): p = V(-.30, s * 10.55, 4.6); q_ = spline([p, p + V(0, s * .12, -.55), p + V(0, s * .80, -1.05)], 14); sweep(b, q_, .34, .022, (1, 0, 0), GIRON, 7, .5); lathe(b, [(0, -.42), (.05, -.38), (.12, -.24), (.13, -.12), (.07, -.04), (.17, .0), (.17, .04), (0, .04)], p, UP, 20, GIRON, 8)
    OF = HC + .34; Pf = YV.line(0.55, OF + .10, 61, 10)[0]; Pi = YV.line(0.55, .60, 61, 10)[0]          # closing strip between the arch and the skin of the first bay
    slab_grid(b, np.array([[V(-.012, *p), V(-.012, *q)] for p, q in zip(Pi, Pf)]), .012, GIRON, 9, grime=.5); sweep(b, np.c_[np.full(len(Pf), -.28), YV.line(.55, OF + .14, 61, 10)[0]], .56, .020, (1, 0, 0), GIRON, 10, .5, bevel=.005); rivets(b, np.c_[np.full(len(Pf), -.56), YV.line(.55, OF + .14, 61, 10)[0]], (-1, 0, 0), .02, 3)
    c = V(-.62, 0, float(YV.top(0, .10))); lathe(b, [(0, .10), (.92, .10), (.98, .06), (.98, 0), (.90, -.02), (0, -.02)][::-1], c + V(-.05, 0, 0), (-1, 0, 0), 48, GIRON, 11); ring(b, c + V(-.15, 0, 0), .82, .030, (1, 0, 0), BRASS, 12, 48, 8)                                    # plain round boss at the crown; the yard's mark can go here
    [rod(b, c + V(-.15, 0, 0) + V(0, math.cos(a), math.sin(a)) * .16, c + V(-.15, 0, 0) + V(0, math.cos(a), math.sin(a)) * .80, .018, BRASS, 13, 8) for a in np.arange(12) * math.pi / 6]; lathe(b, [(0, -.03), (.17, -.03), (.17, .03), (.10, .07), (0, .08)], c + V(-.13, 0, 0), (-1, 0, 0), 24, BRASS, 14)
    arch_hulls(ctx, VO, -.58, .0, -.64, .90); arch_hulls(ctx, VI, -.47, -.13, 0, .3); ctx = turn_front(ctx)
    return udone(ctx, module=None, pivot="centre line of the hall in the plane of the first bay, z = 0 on the quay", connections=[("bay", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, eye=1.8, ground_z=0, fill=1.0), close=dict(at=(9.6, -.3, 11.), az=-80, pitch=16, dist=9.), notes="Open front of the shipyard hall: heavy lattice arch, inner arch with rods and rings, round brass boss at the crown. Goes in front of the first YardHall_Bay6 at the same position. Clear opening 21 m wide and 14 m high.")
def _reach(V_, p, m, off):
    """Distance from p along m to the arch line with the given offset."""
    lo, hi = 0., 6.
    f = lambda t: (lambda q: (np.hypot(q[0], q[1] - V_.zc) - (V_.R + off)) if q[1] > V_.SPZ else abs(q[0]) - (V_.HY + off))(p + m * t)
    for _ in range(40): c = (lo + hi) / 2; lo, hi = (c, hi) if f(c) < 0 else (lo, c)
    return hi

def yard_gable(seed):
    """Glazed end wall behind the last bay."""
    ctx = Ctx(seed); b = ctx.b; OF = HC + .34; ho = YV.HY + OF; f = frame((.0, 0, 0), (1, 0, 0)); ZG = 3.30; tp = lambda y: float(YV.top(y, OF)) if abs(y) < math.sin(YV.a0) * (YV.R + OF) else YV.SPZ + (0 if abs(y) < ho else 0)
    top = lambda y: tp(min(abs(y), ho - 1e-6)); ys = np.linspace(-ho, ho, 33); n = 32
    for i, y in enumerate(ys):
        big = i % 4 == 0; z1 = max(top(y) - .06, ZG + .1); sweep(b, [(.10, y + (.02 if i == 0 else -.02 if i == n else 0), .55), (.10, y + (.02 if i == 0 else -.02 if i == n else 0), z1)], .16 if big else .06, .10 if big else .05, (1, 0, 0), GIRON, key_seed(seed, "m", i), .5)
    zz = [ZG, 4.35, 5.4, 6.45, 7.5, 8.55, 9.6, 10.65, 11.7, 12.75, 13.8, 14.85, 15.9]
    for z in zz:
        w = ho if z <= YV.SPZ else math.sqrt(max((YV.R + OF) ** 2 - (z - YV.zc) ** 2, 0)); w -= .04; w > .2 and sweep(b, [(.10, -w, z), (.10, w, z)], .10 if z in (ZG, 7.5) else .05, .16 if z in (ZG, 7.5) else .06, (1, 0, 0), GIRON, key_seed(seed, "t", z), .5)
    E = YV.line(ZG, OF - .02, 49)[0]; prism(b, ccw(E), (V(.115, 0, 0), f[1]), .005, CLEAR, 11, grime=.3); sweep(b, np.c_[np.full(len(E), .10), YV.line(ZG, OF - .02, 49)[0]], .24, .10, (1, 0, 0), GIRON, 12, .5, bevel=.006)
    slab = np.linspace(-ho, ho, 9); g = Buf(); corrugated(g, lambda q: (.0, q, 1, 0), -ho, ho, 1.05, ZG, key_seed(seed, "co"), ns=3); R_ = np.array([[0, 1., 0], [1., 0, 0], [0, 0, 1.]]); [None for _ in slab]
    b.merge(g.xform(np.array([[0, 1., 0], [-1., 0, 0], [0, 0, 1.]]), (.165, 0, 0)))
    fo, fi = frame((.36, -ho, 0), (1, 0, 0)), frame((.0, ho, 0), (-1, 0, 0)); [coursed(b, q, 0, 2 * ho, [.33, .32, .30], .6, 1.05, key_seed(seed, "pl", i), 0., depth=.18, spacing=.13, moss=.25) for i, q in enumerate((fo, fi))]
    y = -ho
    for i, l in enumerate(split_len(2 * ho, .85, 1.3, np.random.default_rng(key_seed(seed, "cp")))): hew(b, (.46, l - .006, .12), (.18, y + l / 2, 1.01), I3, LIME, key_seed(seed, "cp", i), r=.026, amp=.006, moss=.3); y += l
    for z in (4.35, 7.5): [ts(b, (.02, y0, z), (.02, y1, z), .10, .10, GIRON, key_seed(seed, "wb", z, y0), up=(1, 0, 0), checks=0, r=.004) for y0, y1 in zip(ys[::4][:-1], ys[::4][1:])]
    ctx.hbox(.0, .36, -ho, ho, 0, 1.07); ctx.hbox(.02, .22, -ho, ho, 1.07, YV.SPZ); q = np.linspace(-ho, ho, 9); [ctx.hulls.append([(x, a_, z) for x in (.02, .22) for a_, z in ((a, YV.SPZ - .1), (c, YV.SPZ - .1), (a, max(top(a), YV.SPZ)), (c, max(top(c), YV.SPZ)))]) for a, c in zip(q[:-1], q[1:])]
    ctx = turn_front(ctx)
    return udone(ctx, module=None, pivot="centre line of the hall in the plane where the last bay ends, z = 0 on the quay", connections=[("bay", (0, 0, 0), (0, -1, 0))], view=dict(az=122, eye=1.8, ground_z=0, fill=1.0), close=dict(at=(6., .2, 4.5), az=60, pitch=4, dist=8.), notes="Closed glass end wall of the shipyard hall. Goes behind the last YardHall_Bay6; its outer side looks towards +Y.")
