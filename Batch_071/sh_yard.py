"""The timber ship on the stocks of Batch_071 with what stands round her: keel blocks, bilge shores, steam box and pole scaffolding.

Ground level is z = 0. The bow points to +X. Scaffold bays run along +X; the ship lies on their +Y side."""
from sh_base import *
def V(*p): return np.asarray(p, float)
I3 = np.eye(3)
def spline(P, n):
    """Smooth curve through the points P (Catmull-Rom), n points."""
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, len(P) - 1 - 1e-9, n); i = u.astype(int); f = (u - i)[:, None]; a, b_, c, d = (Q[i + k] for k in range(4)); return .5 * (2 * b_ + (c - a) * f + (2 * a - 5 * b_ + 4 * c - d) * f ** 2 + (3 * b_ - a - 3 * c + d) * f ** 3)

KEEL, SHORE, LIFT, BAY, WB = 1.00, 2.60, 2.10, 3.00, 1.50              # top of the keel blocks, height of the shore heads, scaffold lift, bay length, bay width

# ---------------------------------------------------------------- the ship
def stock_lines(): return Hull(21.0, 5.8, 1.75, 1.55, sheer=(.45, .95), rocker=(.55, .35), stern=.60, fine=(.60, .58), flare=.06, stem_rake=.60, stern_rake=.22, full=(.60, 1.05))
def board_on(b, h, q0, q1, t0, t1, mat, seed, t=.055, out=0., n=9, s=1):
    """One hull plank between the girths q0 and q1 from t0 to t1. out = distance off the frames, a number or one value per end."""
    T = np.linspace(t0, t1, n); o = np.linspace(*out, n) ** 1.0 if np.ndim(out) else np.full(n, float(out)); G = np.stack([h.pt(T, np.full(n, q), s, o + t / 2) for q in np.linspace(q0, q1, 3)], 1); return slab_grid(b, quads(G), t, mat, seed, grime=.45)
def stern_boards(b, h, seed, n=11, t=.060):
    """Flat stern of boards laid across, cut to the hull; two posts inside."""
    e = np.linspace(.02, 1, 60); P = h.pt(np.zeros(60), e); zz = np.linspace(P[0, 2], P[-1, 2] + .03, n + 1); y = lambda z: np.interp(z, P[:, 2], P[:, 1]) + .055; x = lambda z: np.interp(z, P[:, 2], P[:, 0]) - t / 2 - .001
    for i in range(n): G = A([[(x(z), max(y(z), .06) * v, z) for z in (zz[i] + .0015, (zz[i] + zz[i + 1]) / 2, zz[i + 1] - .0015)] for v in np.linspace(-1, 1, 7)]); c = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if c[0] < 0 else G[:, ::-1], t, WHITE if i >= n - 2 else PINE if i > 4 else RED, key_seed(seed, i), grime=.45)
    for s in (-1, 1): z = np.linspace(float(h.zk(0.)) + .7, float(h.zs(0.)), 4); sweep(b, np.stack([x(z) + t + .04, 0 * z + s * h.beam(0.) * .55, z], 1), Y, X, .14, .14, PINE, key_seed(seed, "p", s), 6, 6.)
    for i in range(n): z = (zz[i] + zz[i + 1]) / 2; w = y(z) - .05; v = np.r_[-w, -h.beam(0.) * .55, h.beam(0.) * .55, w] if w > h.beam(0.) * .7 else np.array([-w, w]); rivets(b, np.stack([0 * v + x(z) - t / 2, v, 0 * v + z], 1), -X, .014, i, PINE)
    return b
def stocks_hull(seed):
    """Timber hull in frame: planked to two thirds of its height, sheer strake on, deck beams going in forward."""
    b = PBuf(); g = np.random.default_rng(seed); h = stock_lines(); dz = KEEL + h.draft + .30; zb = -h.draft - .30; TS = np.linspace(.045, .945, 35); nq = 17; Q = np.r_[.006, np.linspace(.055, .70, nq - 4)]
    # keel, deadwoods, stem, stern
    x0, x1 = -h.L / 2 - .02, h.L / 2 - h.sr * .92; beam(b, (x0, 0, zb + .15), (x1, 0, zb + .15), .30, .30, OILED, key_seed(seed, "k"), **{**TM, "step": (.4, .08, .08)})
    for ta, tb, nm in ((0., .40, "a"), (.60, .999, "f")):
        T = np.linspace(ta, tb, 12); P = [(float(h.pt(t, 0.)[0]), float(h.zk(t)) + .05) for t in T]; lo = zb + .296; [prism(b, [(p[0], lo), (q[0], lo), q, p], (V(0, -.11, 0), np.stack([X, Z, -Y], 1)), .22, OILED, key_seed(seed, "dw", nm), grime=.5) for p, q in zip(P[:-1], P[1:]) if min(p[1], q[1]) > lo + .002]
    stem(b, h, .24, .34, OILED, key_seed(seed, "st"), up=.42, keel=False); stern_boards(b, h, key_seed(seed, "tr")); q = np.linspace(0, 1, 9); P = h.pt(np.zeros(9), q) * [1, 0, 1]; sweep(b, np.vstack([P[0] * [1, 0, 0] + V(0, 0, zb + .02), P[:7]]) - X * .085, Y, X, .22, .16, OILED, key_seed(seed, "sp"), 8, 6.)
    # frames, keelson, shelf, temporary battens
    frames(b, h, TS, .15, .17, PINE, key_seed(seed, "fr"), q1=1.0, inset=.001, n=14); T = np.linspace(.05, .93, 26); sweep(b, np.stack([h.pt(T, 0 * T)[:, 0], 0 * T, h.zk(T) + .40], 1), Y, Z, .26, .30, OILED, key_seed(seed, "ks"), 8, 6.)
    for s in (-1, 1):
        T = np.linspace(.04, .94, 30); P = h.pt(T, np.full(30, .895), s); N = h.nrm(T, np.full(30, .895), s); sweep(b, P - N * .235, np.cross(np.gradient(P, axis=0), N), N, .24, .10, PINE, key_seed(seed, "sh", s), 8, 6.)
        for i, qr in enumerate((.775, .850)): T = np.linspace(.03, .955, 30); P = h.pt(T, np.full(30, qr), s); N = h.nrm(T, np.full(30, qr), s); sweep(b, P + N * .027, np.cross(np.gradient(P, axis=0), N), N, .085, .050, PINE, key_seed(seed, "rb", s, i), 6, 6.)
    # planking
    for s in (-1, 1):
        for k in range(len(Q) - 1):
            qa, qb = Q[k], Q[k + 1] - .0012; c = np.sort(np.r_[.0, 1., [.22 + .09 * ((k * 2 + (s > 0)) % 5) - .1, .50 + .07 * ((k * 3 + 1) % 4) - .08, .80 - .05 * (k % 3)]]); c[-1] = .996
            for i, (ta, tc) in enumerate(zip(c[:-1], c[1:])):
                last = len(Q) - 2 - k
                if last == 0 and i in ((1, 3) if s > 0 else (0, 2)) or last == 1 and i == (3 if s > 0 else 2): continue
                m = RED if qb < .50 else PINE; board_on(b, h, qa, qb, ta + (.0006 if i else 0), tc - .0006, m, key_seed(seed, "pl", s, k, i), n=9 if tc > .8 or ta < .1 else 6, s=s)
                tf = TS[(TS > ta + .004) & (TS < tc - .004)]; tt = np.repeat(tf, 2); qq = np.tile([qa + (qb - qa) * .22, qa + (qb - qa) * .78], len(tf)); len(tf) and rivets(b, h.pt(tt, qq, s, .055), h.nrm(tt, qq, s), .013, seed + k, PINE if m == PINE else RED)
        for i, (ta, tc) in enumerate(((0., .33), (.33, .67), (.67, .996))): board_on(b, h, .925, 1.0, ta + .0006, tc - .0006, WHITE, key_seed(seed, "ss", s, i), n=11, s=s)
        T = np.linspace(.0, .99, 34); P = h.pt(T, np.ones(34), s, .02); sweep(b, P + Z * .030, nrm_rows(h.nrm(T, np.ones(34), s) * [1, 1, 0]), Z, .30, .060, PINE, key_seed(seed, "cap", s), 6, 7.)
    # a plank being bent on: fast at the bow, still standing off aft, held by two screw clamps and a strut
    qa, qb = Q[-2] if False else .705, .752; board_on(b, h, qa, qb, .60, .90, PINE, key_seed(seed, "bent"), out=(.62, .0), n=14, s=-1)
    for t in (.80, .86):
        o = .62 * (.90 - t) / .30; P = h.pt(t, (qa + qb) / 2, -1); N = h.nrm(t, (qa + qb) / 2, -1); C = [P + N * (o + .14) - Z * .02, P + N * (o + .14) + Z * .20, P - N * .24 + Z * .20, P - N * .24 - Z * .02]; tube(b, C, .016, IRON, 8, 5); rod(b, C[0] - N * .02, P + N * (o + .056), .011, IRON, 5, 8); rod(b, C[0] + N * .03 - X * .09, C[0] + N * .03 + X * .09, .008, IRON, 6, 6); rod(b, C[3] + N * .02, P - N * .165, .011, IRON, 7, 8)
    # deck beams forward, cross spalls aft, a gangway of three planks inside
    zd = lambda t: float(h.pt(t, .895)[2]) + .14
    for i, t in enumerate(np.linspace(.58, .90, 9)):
        y = h.half(t, zd(t)) - .20; x = (t - .5) * h.L; yy = np.linspace(-y, y, 9); sweep(b, np.stack([0 * yy + x + .085, yy, zd(t) + .10 * (1 - (yy / y) ** 2)], 1), X, Z, .13, .17, PINE, key_seed(seed, "db", i), 6, 6.)
    for i, t in enumerate((.08, .20, .32, .44)):
        y = h.half(t, float(h.zs(t)) - .02) - .02; x = (t - .5) * h.L + .10; z = float(h.zs(t)) + .078; beam(b, (x, -y - .16, z), (x, y + .16, z), .20, .032, PINE, key_seed(seed, "cs", i), **PK)
    for i in range(3): beam(b, (-6.4, -.27 + i * .27, .60 + zb + .30), (-1.0 + .3 * i, -.27 + i * .27, .60 + zb + .30), .25, .045, PINE, key_seed(seed, "gw", i), **PK)
    for x in (-6.0, -3.7, -1.4): beam(b, (x, -.62, zb + .85), (x, .62, zb + .85), .10, .055, PINE, key_seed(seed, "gb", x), **PK)
    b.xform(I3, V(0, 0, dz)); up = lambda p: tuple(np.asarray(p, float) + V(0, 0, dz)); H = [[up(p) for p in q] for q in hull_shell(h, 7, .20, -1.0)] + [box_hull(x0, x1, -.15, .15, KEEL, KEEL + .60)]
    con = [(f"keel block {i + 1}", (x, 0, 0), (0, 1, 0)) for i, x in enumerate(np.linspace(-9.4, 9.0, 11).round(2))]
    for s, nm in ((1, "port"), (-1, "starboard")):
        for i, t in enumerate((.20, .36, .52, .68, .82)): qz = h.q_at(t, SHORE - dz); p = h.pt(t, qz, s, .055); con.append((f"shore {nm} {i + 1}", (round(float(p[0]), 3), round(float(p[1]), 3), 0), (0, s, 0)))
    return res(b, H, pivot="on the ground under the middle of the keel; the bow points to +X; the underside of the keel lies 1.00 m above the pivot", view=dict(az=-130, eye=2.6, fill=.74, target_z=3.2), close=dict(at=(4.2, -2.6, 3.6), dist=5.2, pitch=12, az=-104),
               notes="Timber hull of a coasting vessel in building, 21 x 5.8 m, sheer 4.6 m above the ground amidships and 5.6 m at the bow. Planked to two thirds; one plank is being bent on at the starboard bow. Stands on Stocks_KeelBlocks (11 points along the keel) and Stocks_BilgeShore (5 points on each side, heads at 2.60 m).", connections=con)

def wedge(b, x, y0, y1, z, h0, h1, w, mat, seed):
    """Wedge that lies along Y: h0 high at y0, h1 at y1."""
    return prism(b, [(y0, z), (y1, z), (y1, z + max(h1, .004)), (y0, z + max(h0, .004))] if y1 > y0 else [(y1, z), (y0, z), (y0, z + max(h0, .004)), (y1, z + max(h1, .004))], (V(x + w / 2, 0, 0), np.stack([Y, Z, X], 1)), w, mat, seed, grime=.45)
def keel_blocks(seed):
    """Stack of baulks under the keel with folding wedges; the top is at 1.00 m."""
    b = PBuf(); K = dict(step=(.07, .05, .05), r=.012, amp=.004, chips=.012, grime=.75); g = np.random.default_rng(seed); z = 0.
    for i, (L, w, hh) in enumerate(((1.46, .36, .30), (1.18, .34, .27))): beam(b, (g.uniform(-.012, .012), -L / 2, z + hh / 2), (g.uniform(-.012, .012), L / 2, z + hh / 2), w, hh, TIMBER, key_seed(seed, i), **K); z += hh - .001
    for s in (-1, 1):                                                       # folding wedges: the upper one fills what the lower one leaves
        ln = lambda y: z + .068 - (y + .42) / .78 * .058; lo, hi = [(-.42, z), (.36, z), (.36, ln(.36)), (-.42, ln(-.42))], [(-.34, ln(-.34) + .001), (.44, ln(.44) + .001), (.44, z + .078), (-.34, z + .078)]
        for k, q in enumerate((lo, hi)): prism(b, q if s > 0 else [(-y_, z_) for y_, z_ in q][::-1], (V(s * .085 + .075, 0, 0), np.stack([Y, Z, X], 1)), .15, PINE, key_seed(seed, "w", s, k), grime=.45)
    zc = z + .078; beam(b, (0, -.46, (zc + KEEL) / 2), (0, .46, (zc + KEEL) / 2), .33, KEEL - zc, OILED, key_seed(seed, "cap"), **K)
    for s in (-1, 1):                                                       # iron dogs that hold the two lower baulks together
        p, q = V(s * .172, .36, .22), V(s * .172, .52, .40); d = X * s; tube(b, [p - d * .03, p + d * .022, p + d * .022 + (q - p) * .06, q + d * .022 - (q - p) * .06, q + d * .022, q - d * .03], .010, IRON, 6, 5)
    return res(b, [box_hull(-.18, .18, -.73, .73, 0, .30), box_hull(-.17, .17, -.59, .59, .30, .57), box_hull(-.165, .165, -.46, .46, .57, KEEL)], pivot="on the ground under the keel; the baulks lie along Y", view=dict(az=-140, eye=1.5, fill=1.0, target_z=.55), notes="Top at 1.00 m. One under each keel point of Stocks_TimberHull (every 1.84 m).", connections=[("keel", (0, 0, KEEL), (0, 0, 1))])
def bilge_shore(seed):
    """Raking prop that holds the hull upright: head pad at 2.60 m over the pivot, foot 1.55 m out to -Y."""
    b = PBuf(); hd = V(0, -.075, SHORE - .045); ft = V(0, -1.55, .165); d = unit(hd - ft); bar(b, ft, hd, .092, key_seed(seed, "p"), PINE, seg=12, wob=.012, taper=.12); n = d; e = np.cross(n, X); block(b, (.34, .27, .070), hd + d * .030, np.stack([X, e, n], 1), OILED, key_seed(seed, "h"), r=.010, step=.06, amp=.002, chips=.006, grime=.5)
    beam(b, (0, -2.02, .031), (0, -1.18, .031), .32, .062, OILED, key_seed(seed, "s"), **TM); beam(b, (-.15, -1.83, .088), (.15, -1.83, .088), .085, .052, OILED, key_seed(seed, "c"), **TM); nails(b, [(x, -1.83, .114) for x in (-.10, .10)], Z, .008, 5)
    for s in (-1, 1): wedge(b, s * .055, -1.72 if s > 0 else -1.36, -1.36 if s > 0 else -1.72, .061, .105, .020, .10, PINE, key_seed(seed, "w", s))
    beam(b, (0, -1.71, .122), (0, -1.39, .122), .24, .030, PINE, key_seed(seed, "pl"), **PK); m = ft + d * .55; wrap(b, m, d, .098, .0085, 3, .019, key_seed(seed, "r")); tube(b, path(seed, [m + V(.10, 0, 0), m + V(.13, -.02, -.25), m + V(.12, .02, -.42)], .004, 10), .008, ROPE, 6, 7)
    n_ = np.cross(X, d); H = [[tuple(p + X * x + n_ * y) for p in (ft - d * .03, hd + d * .06) for x in (-.10, .10) for y in (-.10, .10)], box_hull(-.16, .16, -2.02, -1.18, 0, .11)]
    return res(b, H, pivot="on the ground straight below the point where the head touches the hull; the foot stands out to -Y", view=dict(az=-150, eye=1.6, fill=.98, target_z=1.35), notes="Fits the shore points of Stocks_TimberHull. Turn it by 180 degrees for the port side.", connections=[("head", (0, 0, SHORE), (0, 1, 0))])
def steam_box(seed):
    """Long plank box in which hull timber is steamed soft, with its fire and copper boiler."""
    b = PBuf(); g = np.random.default_rng(seed); x0, x1, zc, w, hh, t = -2.35, 3.95, 1.16, .52, .42, .045
    for i, (y, z, a, c) in enumerate(((-w / 2 - t / 2, zc, t, hh), (w / 2 + t / 2, zc, t, hh), (0, zc - hh / 2 - t / 2, w + 2 * t, t), (0, zc + hh / 2 + t / 2, w + 2 * t, t))): beam(b, (x0, y, z), (x1, y, z), a, c, TIMBER, key_seed(seed, "b", i), wet=.35, **TM)
    beam(b, (x0 + .03, 0, zc - hh / 2), (x0 + .03, 0, zc + hh / 2), w, .05, TIMBER, key_seed(seed, "e"), up=X, **TM)
    for i, x in enumerate(np.linspace(x0 + .35, x1 - .25, 6)):
        for s in (-1, 1): beam(b, (x, s * (w / 2 + t + .032), zc - hh / 2 - .15), (x, s * (w / 2 + t + .032), zc + hh / 2 + .15), .07, .060, OILED, key_seed(seed, "c", i, s), up=X, **OK)
        for z in (zc - hh / 2 - t - .035, zc + hh / 2 + t + .035): beam(b, (x, -w / 2 - .19, z), (x, w / 2 + .19, z), .075, .066, OILED, key_seed(seed, "d", i, z), **OK)
    zt = zc - hh / 2 - t - .070
    for i, x in enumerate((x0 + .75, .85, x1 - .55)):
        beam(b, (x, -.46, zt - .06), (x, .46, zt - .06), .11, .12, TIMBER, key_seed(seed, "tb", i), **TM)
        for s in (-1, 1):
            for e in (-1, 1): beam(b, (x + e * .035, s * .34, zt - .10), (x + e * .26, s * .46, 0), .075, .075, TIMBER, key_seed(seed, "tl", i, s, e), up=X, **TM)
            beam(b, (x - .19, s * .425, .30), (x + .19, s * .425, .30), .030, .08, TIMBER, key_seed(seed, "tr", i, s), **TM)
    # the open end: hinged flap up, a plank sticking out, sacking stuffed round it
    H_ = V(x1 + .012, 0, zc + hh / 2 + t); d = unit((.62, 0, .78)); beam(b, H_ + d * .02, H_ + d * .50, .60, .040, TIMBER, key_seed(seed, "fl"), up=np.cross(d, Y), **TM); [strap_hinge(b, H_ + Y * s * .18 + np.cross(d, Y) * -.022, d, -np.cross(d, Y), .34, key_seed(seed, "hg", s)) for s in (-1, 1)]; rod(b, H_ + d * .42 + Y * .27, V(x1 - .30, .27, zc + hh / 2 + t + .06), .009, IRON, 5, 6)
    for i, (y, z, L) in enumerate(((-.10, zc - .13, .95), (.13, zc - .13, .62), (0., zc - .07, 1.20))): beam(b, (x1 - 1.5, y, z), (x1 + L, y, z), .22, .050, PINE, key_seed(seed, "pk", i), wet=.5, **PK)
    for i, (y, z, r) in enumerate(((-.18, zc + .07, .10), (.02, zc + .09, .12), (.19, zc + .05, .10), (.0, zc - .185, .035))): blob(b, (x1 + .005, y, z), (.075, r, r * .9), JUTE, key_seed(seed, "rg", i), 2, .30, 2.4, wet=.4, grime=.6)
    # fire box, boiler, pipe
    X_ = x0 - .78; Rb = .36; zf = .62; fr = [((X_ - .46, -.44, 0), X), ((X_ + .46, .44, 0), -X), ((X_ - .46, .44, 0), -Y), ((X_ + .46, -.44, 0), Y)]; lobox(b, (.72, .68, zf - .02), (X_, 0, zf / 2), I3, STOVE, 6, .001, .8)
    fire = lambda u0, u1, v0, v1: not (abs((u0 + u1) / 2 - .46) < .17 and .12 < (v0 + v1) / 2 < .40)
    for i, (O, e) in enumerate(fr): bricks(b, O, e, Z, .92 if i < 2 else .88, zf, key_seed(seed, "br", i), keep=fire if i == 0 else None, depth=.10)
    lathe(b, [(0, 0), (.50, 0), (.50, .045), (0, .045)], (X_, 0, zf), Z, 28, STOVE, 7); lathe(b, [(0, .04), (Rb, .04), (Rb + .012, .06), (Rb + .012, .09), (Rb, .11), (Rb, .60), (Rb + .012, .62), (Rb + .012, .66), (Rb, .68), (Rb * .92, .80), (Rb * .62, .92), (.10, .98), (.07, 1.03), (.07, 1.06), (0, 1.06)], (X_, 0, zf), Z, 32, BROWNCOP, key_seed(seed, "bo"), grime=.6)
    a = np.arange(18) * 2 * np.pi / 18; rivets(b, np.stack([X_ + (Rb + .012) * np.cos(a), (Rb + .012) * np.sin(a), 0 * a + zf + .64], 1), np.stack([np.cos(a), np.sin(a), 0 * a], 1), .012, 5, BROWNCOP)
    lobox(b, (.32, .020, .26), (X_, -.450, .26), I3, IRON, 6, .001, .7); [rod(b, V(X_ - .17, -.466, z), V(X_ + .02, -.466, z), .010, IRON, 5, 6) for z in (.18, .34)]; lobox(b, (.05, .03, .016), (X_ + .11, -.472, .27), I3, BRASS, 7, .0005, .5); [lobox(b, (.24, .006, .008), (X_, -.462, .165 + .03 * k), I3, STOVE, 8, .0003, .8) for k in range(3)]
    zp = zf + 1.06; tube(b, spline([(X_, 0, zp - .02), (X_, 0, zp + .16), (X_ + .09, 0, zp + .26), (X_ + .32, 0, zp + .27), (x0 - .10, 0, zp + .24), (x0 - .02, 0, zp + .12), (x0 + .04, 0, zc + hh / 2 + t)], 24), .036, BROWNCOP, 14, key_seed(seed, "pi"), grime=.5); flange(b, (x0 + .04, 0, zc + hh / 2 + t), Z, .036, 5, BRASS, 5); lathe(b, [(0, 0), (.028, 0), (.028, .05), (.05, .06), (.05, .085), (.016, .09), (.012, .13), (0, .13)], (X_ + .20, .02, zf + .86), unit((.55, .1, .83)), 14, BRASS, 6)
    gz = V(X_, -Rb - .01, zf + .50); lathe(b, [(0, -.03), (.060, -.03), (.066, .0), (.062, .012), (.056, .006), (0, .004)], gz - Y * .03, -Y, 22, BRASS, 7); lathe(b, [(0, .0045), (.055, .0045), (.055, .0055), (0, .0055)], gz - Y * .03, -Y, 22, PLASTER, 8); rod(b, gz - Y * .037 - X * .008, gz - Y * .037 + X * .026 + Z * .028, .0022, IRON, 9, 5)
    ch = V(X_ - .36, .22, zf + .04); tube(b, [ch, ch + Z * 1.0, ch + Z * 2.05], .075, STOVE, 16, 5, grime=.8); [ring(b, ch + Z * z, .080, .010, Z, STOVE, 5, n=18, seg=6) for z in (.03, .70, 1.38)]; lathe(b, [(0, .078), (.124, -.012), (.130, 0), (.02, .09), (0, .09)], ch + Z * 2.14, Z, 18, STOVE, 6); [rod(b, ch + Z * 2.03 + V(math.cos(q), math.sin(q), 0) * .072, ch + Z * 2.145 + V(math.cos(q), math.sin(q), 0) * .080, .005, IRON, 5, 5) for q in (0, 2.1, 4.2)]
    H = [box_hull(x0, x1, -.31, .31, zc - .27, zc + .27), box_hull(x1, x1 + 1.2, -.22, .22, zc - .17, zc - .04), box_hull(X_ - .47, X_ + .47, -.45, .45, 0, zf + .045), box_hull(X_ - .35, X_ + .35, -.35, .35, zf, zf + 1.0), box_hull(ch[0] - .08, ch[0] + .08, ch[1] - .08, ch[1] + .08, zf, zf + 2.2), *[box_hull(x - .28, x + .28, -.48, .48, 0, zt) for x in (x0 + .75, .85, x1 - .55)]]
    return res(b, H, pivot="on the ground near the middle of the box, which lies along X with its door at +X", view=dict(az=-118, eye=1.65, fill=.84), close=dict(at=(X_ + .2, 0, 1.05), dist=2.7, pitch=16, az=-118), notes="6.3 m long box on trestles; planks up to 5.5 m long go in at the +X end. No steam and no fire are modelled: use a particle effect at the door.")

# ---------------------------------------------------------------- pole scaffolding
def lash(b, p, ax, seed, r=.075, turns=3): return wrap(b, p, ax, r, .0075, turns, .016, seed)
def pole(b, p0, p1, seed, r=.050): return bar(b, p0, p1, r, seed, PINE, seg=8, wob=.008, taper=.10, n=max(3, int(math.dist(p0, p1) / .8)))
def sframe(b, x, seed, lifts=(LIFT, 2 * LIFT), H=5.45):
    """Two standards with the cross poles that carry the boards."""
    for y, s in ((-.055, 1), (-WB + .055, -1)):
        pole(b, (x, y, .040), (x, y, H), key_seed(seed, "st", x, s), .052); beam(b, (x - .17, y, .020), (x + .17, y, .020), .24, .040, TIMBER, key_seed(seed, "so", x, s), **TM)
        for z in lifts: lash(b, V(x, y, z - .145), Z, key_seed(seed, "l", x, s, z)); 
    for z in lifts: pole(b, (x + .105, -WB - .16, z - .100), (x + .105, .14, z - .100), key_seed(seed, "pu", x, z), .046)
def srails(b, x0, x1, z, seed, y=-WB + .055, toe=True):
    """Two rails and a toe board on the outer side, fixed to the inside of the standards."""
    for k, h_ in enumerate((.56, 1.06)): pole(b, (x0 - .06, y - .090, z + h_), (x1 + .06, y - .090, z + h_), key_seed(seed, "r", z, k), .034)
    toe and beam(b, (x0 + .006, y + .075, z + .096), (x1 - .006, y + .075, z + .096), .030, .185, TIMBER, key_seed(seed, "t", z), **TM)
def sledgers(b, z, seed, L=BAY):
    for y, s in ((-.055, 1), (-WB + .055, -1)): pole(b, (-.10, y + s * .100, z - .195), (L + .10, y + s * .100, z - .195), key_seed(seed, "le", z, s), .048)
def sboards(b, x0, x1, y0, y1, z, seed, n=None):
    """Loose planks side by side; tops at z."""
    n = n or max(1, round((y1 - y0) / .235)); w = (y1 - y0) / n; g = np.random.default_rng(seed)
    for i in range(n): y = y0 + (i + .5) * w; beam(b, (x0 + .006, y, z - .025 - g.uniform(0, .003)), (x1 - .006, y, z - .025 - g.uniform(0, .003)), w - g.uniform(.008, .020), .046, TIMBER if g.random() < .7 else PINE, key_seed(seed, i), **TM)
RUNS = lambda L=BAY: [("bay behind", (0, 0, 0), (-1, 0, 0)), ("next bay", (L, 0, 0), (1, 0, 0))]
def post_hulls(x, H=5.4): return [box_hull(x - .07, x + .07, y - .07, y + .07, 0, H) for y in (-.055, -WB + .055)]
def rail_hull(x0, x1, z, y=-WB): return box_hull(x0, x1, y - .06, y + .08, z, z + 1.10)
def scaffold_bay(seed):
    """Straight bay, 3 m long and 1.5 m wide, two working floors at 2.10 and 4.20 m."""
    b = PBuf(); sframe(b, 0., seed); H = post_hulls(0.)
    for z in (LIFT, 2 * LIFT): sledgers(b, z, seed); sboards(b, 0, BAY, -WB + .12, -.02, z, key_seed(seed, "bd", z)); srails(b, 0, BAY, z, seed); H += [box_hull(0, BAY, -WB, 0, z - .15, z), rail_hull(0, BAY, z)]
    pole(b, (.02, -WB - .055, .12), (BAY - .05, -WB - .055, LIFT - .05), key_seed(seed, "x"), .038)
    return res(b, H, pivot="on the ground at the inner corner of the bay's first frame; the bay runs along +X, the ship lies on the +Y side", view=dict(az=-130, eye=1.7, fill=1.22, target_z=2.75), close=dict(at=(0, -WB, LIFT + .1), dist=2.2, pitch=14, az=-120), notes="Carries its first frame only; the next bay or Scaffold_End brings the other one. The side towards the ship has no rail.", connections=RUNS())
def scaffold_end(seed):
    """Last frame of a run with rails across the end."""
    b = PBuf(); sframe(b, 0., seed); H = post_hulls(0.)
    for z in (LIFT, 2 * LIFT):
        for k, h_ in enumerate((.56, 1.06)): pole(b, (.085, -WB - .05, z + h_ + .07), (.085, .05, z + h_ + .07), key_seed(seed, "r", z, k), .034)
        H.append(box_hull(.02, .14, -WB, 0, z - .15, z + 1.10))
    return res(b, H, pivot="on the ground at the inner corner of the frame; the run comes from -X", view=dict(az=-140, eye=1.7, fill=1.15, target_z=2.75), notes="Closes a run at +X. For the other end turn a bay or use Scaffold_StairBay.", connections=[("last bay", (0, 0, 0), (-1, 0, 0))])
def flight(b, x0, x1, z0, z1, yc, w, seed):
    """Site stair of two strings and nailed treads."""
    p0, p1 = V(x0, yc, z0), V(x1, yc, z1); d = unit(p1 - p0); dn = V(d[2] * np.sign(x1 - x0), 0, -abs(d[0])); n = 10
    for s in (-1, 1): e = Y * s * (w / 2 - .022); beam(b, p0 + e + dn * .115 + d * (.13 if z0 > .1 else .21), p1 + e + dn * .115 - d * .02, .044, .165, TIMBER, key_seed(seed, "s", s), **TM)
    for i in range(1, n): q = p0 + (p1 - p0) * i / n; q = q - V(np.sign(x1 - x0) * .0, 0, .022); beam(b, q - Y * (w / 2 - .046), q + Y * (w / 2 - .046), .215, .042, PINE if i % 3 else TIMBER, key_seed(seed, "t", i), **TM)
    for s in (-1, 1):
        for i in range(1, n): q = p0 + (p1 - p0) * i / n + Y * s * (w / 2 - .066) - Z * .066; beam(b, q - X * .09, q + X * .09, .034, .044, TIMBER, key_seed(seed, "c", s, i), **PK)
    return [(x, y, z) for x, z in ((x0, z0), (x1, z1), (x1, z1 - .16), (x0 + np.sign(x1 - x0) * .17, z0)) for y in (yc - w / 2, yc + w / 2)]
def scaffold_stair(seed):
    """First bay of a run: two wide flights side by side, 42 degrees, with a landing at each turn."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); H = []; D, XA, XB, U, W = -2.60, -1.10, 1.60, 2.20, -.10; L1, L2 = LIFT, 2 * LIFT; ya, yb, yc = -.055, -WB + .055, D + .055     # U, W: foot and head of the upper flight
    for x, y, h in ((XA, ya, 5.45), (XA, yb, 5.45), (XA, yc, 5.45), (XB, ya, 5.45), (XB, yb, 5.45), (XB, yc, 5.45), (W, yc, 5.42), (BAY, yc, 3.42)):
        pole(b, (x, y, .040), (x, y, h), K("st", x, y), .052); beam(b, (x - .17, y, .020), (x + .17, y, .020), .24, .040, TIMBER, K("so", x, y), **TM); H.append(box_hull(x - .07, x + .07, y - .07, y + .07, 0, h))
    for x, y, z in [(x, y, L2 - .145) for x in (XA, XB) for y in (ya, yb)] + [(XA, yc, L2 - .145), (W, yc, L2 - .145), (XB, ya, L1 - .20), (XB, yb, L1 - .20), (XB, yc, L1 - .20), (BAY, yc, L1 - .20)]: lash(b, V(x, y, z), Z, K("l", x, y, z))
    # ledgers along the run, cross poles on them, boards on top
    for y, sg in ((ya, 1), (yb, -1), (yc, -1)): pole(b, (XB - .14, y + sg * .100, L1 - .195), (BAY + .10, y + sg * .100, L1 - .195), K("lo", y), .048); pole(b, (XA - .14, y + sg * .100, L2 - .195), ({yc: W + .14, yb: XB + .20, ya: BAY + .10}[y], y + sg * .100, L2 - .195), K("lu", y), .048)
    for x, y0, z in ((U + .07, D, L1), (BAY - .10, D, L1), (XA + .105, D, L2), (W - .07, D, L2), (XB + .105, -WB, L2), (.75, -WB, L2)): pole(b, (x, y0 - .13, z - .100), (x, .12, z - .100), K("pu", x, z), .046)
    sboards(b, U, BAY, D + .07, -.02, L1, K("b1")); sboards(b, XA - .05, W, D + .07, -.02, L2, K("b2")); sboards(b, W, BAY, -WB + .12, -.02, L2, K("b3")); H += [box_hull(U, BAY, D, 0, L1 - .15, L1), box_hull(XA - .05, W, D, 0, L2 - .15, L2), box_hull(W, BAY, -WB, 0, L2 - .15, L2)]
    w1, w2 = 1.10, .94; y1, y2 = -.71, (D + .055 - WB) / 2 - .01; H.append(flight(b, W, U, 0., L1, y1, w1, K("f1"))); H.append(flight(b, U, W, L1, L2, y2, w2, K("f2")))
    sl = LIFT / (U - W); z1 = lambda x: (x - W) * sl; z2 = lambda x: L1 + (U - x) * sl; hr = lambda xs, z, y: [(x, y + v, z(x) + h_) for x in xs for v in (-.04, .04) for h_ in (.05, 1.02)]
    pole(b, (XA - .06, yb + .090, z1(XA) + 1.02), (XB + .08, yb + .090, z1(XB) + 1.02), K("h1"), .032); pole(b, (XB + .08, yb - .090, z2(XB) + 1.00), (.30, yb - .090, z2(.30) + 1.00), K("h2"), .032); H += [hr((.05, XB), z1, yb + .05), hr((.30, XB), z2, yb - .05)]
    # rails: landing below, upper flight, landing above, upper floor
    for k, h_ in enumerate((.56, 1.06)):
        pole(b, (U - .06, yc - .090, L1 + h_), (BAY + .07, yc - .090, L1 + h_), K("ra", k), .034); pole(b, (U + .03, yc - .155, L1 + h_ + .01), (W - .02, yc - .155, L2 + h_ - .02), K("rs", k), .034); pole(b, (XA - .06, yc - .090, L2 + h_), (W + .06, yc - .090, L2 + h_), K("rb", k), .034)
        pole(b, (BAY + .085, D - .05, L1 + h_ + .07), (BAY + .085, -WB + .20, L1 + h_ + .07), K("rc", k), .034); pole(b, (XA - .085, D - .05, L2 + h_ + .07), (XA - .085, .05, L2 + h_ + .07), K("rd", k), .034)
    pole(b, (U + .02, yc - .085, L1 - .30), (U + .02, yc - .085, L1 + 1.16), K("up"), .036); srails(b, W + .12, BAY, L2, seed); H += [rail_hull(U, BAY, L1, D), rail_hull(XA, W, L2, D), rail_hull(W + .08, BAY, L2), box_hull(BAY + .02, BAY + .14, D, -WB + .05, L1, L1 + 1.12), box_hull(XA - .14, XA - .02, D, 0, L2, L2 + 1.12), hr((W, U), z2, D + .01)]
    for y in (D + .055 + .075,): beam(b, (U + .01, y, L1 + .096), (BAY - .01, y, L1 + .096), .030, .185, TIMBER, K("t1"), **TM); beam(b, (XA - .04, y, L2 + .096), (W - .01, y, L2 + .096), .030, .185, TIMBER, K("t2"), **TM)
    pole(b, (XA + .03, yc - .100, .12), (XB - .03, yc - .100, L1 - .12), K("x"), .038)
    return res(b, H, pivot="on the ground at the inner corner of the first standard bay grid; the lower flight starts at x = -0.10 and rises to +X", view=dict(az=-130, eye=1.7, fill=1.12, target_z=2.75), close=dict(at=(1.6, -1.5, 2.3), dist=4.6, pitch=8, az=-110), notes="First piece of a run. Walk up the inner flight (1.10 m wide) to the landing at 2.10 m; from there on to the first floor of the next bay, or turn and walk back up the outer flight (0.94 m) to 4.20 m. The stairs stand 1.1 m further out than the other bays and 1.2 m in front of them: leave 1.5 m free ground at the -X end. Needs a Scaffold_Bay3m at its +X end.", connections=[("next bay", (BAY, 0, 0), (1, 0, 0))])
