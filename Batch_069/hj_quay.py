"""Quay corners, short lengths, a joint pier and a run-out for the walls ORRA-0082, 1582 and 2082.

Every piece is a run along the quay edge: it starts at the origin, goes along +X, has the water on its right (-Y) and the land on its left.
At its open ends it carries the very stones that straddle the joint of ORRA-0082, so the courses run on without a butt joint."""
from hc_base import *
from harbor_kit import HARBOR_COURSES
YW, CW, SW = .05, .62, 1.                                                        # wall face behind the edge, width of the coping, width with the paved strip
REF = courses(4., HARBOR_COURSES, .72, 1.25, 821, 0, BED, True, 0.)
COP, STR = courses(4., [.30], .8, 1.3, 822, 0, -.30, True, 0.), courses(4., [.14], .45, .75, 823, 0, -.14, True, 0.)

def ends(ref, L_):
    """The two stones of one course that straddle the joints, moved to a run of length L_."""
    a, e = min(ref), max(ref); return a, (e[0] - 4 + L_, e[1] - 4 + L_, *e[2:])
def fill(ref, L_, x0, x1, seed, lo, hi):
    """One course from x0 to x1; None = the joint of ORRA-0082 at that end. Returns (from, to, z0, z1, stone id)."""
    a, e = ends(ref, L_); out = []; z = a[2:4]
    if x0 is None: out.append(a); x0 = a[1]
    if x1 is None: out.append(e); x1 = e[0]
    if x1 - x0 > .02:
        n = [x1 - x0] if x1 - x0 < lo * 1.7 else split_len(x1 - x0, lo, hi, np.random.default_rng(seed))
        for k, l in enumerate(n): out.append((x0, x0 + l, *z, key_seed(seed, k))); x0 += l
    return out
def seam(ref, start):
    """The stone that straddles the joint, for a piece that begins there or, mirrored, for one that ends there."""
    a, _ = ends(ref, 4.); return (-a[1], -a[0], *a[2:]) if start else a
def rows(ref): return [[q for q in ref if abs(q[2] - z) < 1e-6] for z in sorted({q[2] for q in ref})]
def quadstone(b, Q, z0, z1, seed, gap=.010, fine=0., **k):
    """Dressed stone on any four-sided plan. Q runs counter-clockwise: front left, front right, back right, back left."""
    Q = np.asarray(Q, float); sx, sy = (np.linalg.norm(Q[1] - Q[0]) + np.linalg.norm(Q[2] - Q[3])) / 2, (np.linalg.norm(Q[3] - Q[0]) + np.linalg.norm(Q[2] - Q[1])) / 2; g = Buf(); k = {**dict(r=.022, amp=.004, chips=.020, moss=.12, grime=.5), **k}; s, c = (sx - gap, sy - .004, z1 - z0 - .004), (0, 0, (z0 + z1) / 2)
    block(g, s, c, I3, LIME, seed, step=(fine, .2, .15), freq=6, **k) if fine else hew(g, s, c, I3, LIME, seed, **k)
    def f(V): u, v = (V[:, 0] / sx + .5)[:, None], (V[:, 1] / sy + .5)[:, None]; return np.c_[(1 - u) * (1 - v) * Q[0] + u * (1 - v) * Q[1] + u * v * Q[2] + (1 - u) * v * Q[3], V[:, 2]]
    return b.merge(g.deform(f))
def arcstone(b, c, ri, ro, a0, a1, z0, z1, seed, gap=.010, fine=.12, **k):
    """Dressed stone in the plan of a ring, cut from radius ri to ro and from angle a0 to a1."""
    rm = (ri + ro) / 2; L_, D_ = rm * (a1 - a0), ro - ri; g = Buf(); k = {**dict(r=.022, amp=.004, chips=.020, moss=.12, grime=.5), **k}; block(g, (L_ - gap, D_ - gap, z1 - z0 - .006), (0, 0, (z0 + z1) / 2), I3, LIME, seed, step=(fine, .3, .2), freq=6, **k)
    def f(V): a, q = (a0 + a1) / 2 - V[:, 0] / rm, rm + V[:, 1]; return np.c_[c[0] + q * np.cos(a), c[1] + q * np.sin(a), V[:, 2]]
    return b.merge(g.deform(f))
def path(points):
    """Arms of a run: length, start, rotation, and the turn at each inner point (+ = to the left, an outer corner)."""
    P = np.asarray(points, float); d = np.diff(P, axis=0); L_ = np.linalg.norm(d, axis=1); d /= L_[:, None]; n = np.c_[-d[:, 1], d[:, 0]]; turn = [math.atan2(d[i, 0] * d[i + 1, 1] - d[i, 1] * d[i + 1, 0], d[i] @ d[i + 1]) for i in range(len(d) - 1)]
    return [(L_[i], np.r_[P[i], 0.], np.array([[d[i, 0], n[i, 0], 0], [d[i, 1], n[i, 1], 0], [0, 0, 1.]])) for i in range(len(d))], turn, P, d, n
def offset(points, w):
    arms, turn, P, d, n = path(points); out = [P[0] + n[0] * w]
    for i, t in enumerate(turn): out.append(P[i + 1] + n[i] * w - d[i] * w * math.tan(t / 2))
    return np.array(out + [P[-1] + n[-1] * w])
def run(ctx, points, seed, weeps=(), nw=16, nb=9, z1=0.):
    """Wall, coping, paved strip, core and hulls along the edge line `points`."""
    b = ctx.b; arms, turn, P, d, n = path(points); T_ = [math.tan(t / 2) for t in turn]; N = len(arms); sq = [abs(abs(t) - math.pi / 2) < .01 for t in turn]
    for i, (L_, O, R) in enumerate(arms):
        g = Buf(); st = []
        for c, ref in enumerate(rows(REF)):                                     # wall: long and short quoins take turns at an outer corner, at an inner one the faces take turns to run through
            q = lambda k, first: None if k < 0 or k >= len(turn) else YW * T_[k] + ((.95 if (c % 2 == 0) == first else .52) if turn[k] > 0 else -(.13 if (c % 2 == 0) == first else 0.))
            s, e = q(i - 1, False), q(i, True); st += fill(ref, L_, s, None if e is None else L_ - e, key_seed(seed, i, c), .60, 1.25)
        wall_face(g, frame((0, YW, 0), (0, -1, 0)), st, depth=.32, rr=.022, dome=.016, spacing=.045, amp=.007, chips=.018, moss=.12, joint=.012)
        for ref, y0, y1, h, lo, hi, kw in ((COP, .001, CW, .30, .75, 1.3, dict(r=.022, moss=.10)), (STR, CW + .004, SW - .002, .14, .45, .80, dict(r=.012, amp=.004, chips=.012, moss=.2, grime=.55))):
            def lim(k, y, start):
                """Where the row ends at a corner, at the depth y behind the edge."""
                if k < 0 or k >= len(turn): return None
                if not sq[k]: return y * T_[k] * (1 if start else -1) + (0. if start else L_)
                if turn[k] > 0: return ((SW if y0 > .5 else 0.) if start else L_ - CW)       # outer corner: one square stone (arm 1 keeps clear of it), the strip of arm 1 runs past
                return (-CW if y0 > .5 else 0.) if start else L_ + (SW if y0 > .5 else CW)
            f = lambda y: (lim(i - 1, y, True), lim(i, y, False)); (a0, e0), (a1, e1) = f(y0), f(y1)
            if turn and i and sq[i - 1] and turn[i - 1] > 0 and y0 < .5: a0 = a1 = CW
            m = fill(ref, L_, None if a0 is None else (a0 + a1) / 2, None if e0 is None else (e0 + e1) / 2, key_seed(seed, "c", i, y0 > .5), lo, hi); lo_, hi_ = min(q[0] for q in m), max(q[1] for q in m)
            for (a, c, _, _, sid) in m:
                A, B_ = ((a0, a1) if a0 is not None and a == lo_ else (a, a)), ((e0, e1) if e0 is not None and c == hi_ else (c, c)); quadstone(g, [(A[0], y0), (B_[0], y0), (B_[1], y1), (A[1], y1)], z1 - h, z1, sid, **kw)
        x0, x1 = (.05 if not i else .25), L_ - (.05 if i == N - 1 else .25); wall_growth(g, x0, x1, YW - .010, key_seed(seed, "g", i), int(nw * (x1 - x0)), int(nb * (x1 - x0)))
        for x, z in [w[1:] for w in weeps if w[0] == i]: hk.pipe(g, (x, .20, z + .012), (x, -.035, z), .062, .046, IRON, key_seed(seed, x), 18, grime=.8); rod(g, (x, .10, z + .006), (x, .09, z + .006), .05, GRIT, 3, 12, grime=1.)
        b.merge(g.xform(R, O))
    for k, t in enumerate(turn):
        if t <= 0: continue
        C = offset(points, YW - .012)[k + 1]                                     # quoins
        for c, ref in enumerate(rows(REF)):
            a, e = (.95, .52) if c % 2 == 0 else (.52, .95); a, e = a + .012 * T_[k] * 2, e + .012 * T_[k] * 2; quadstone(b, [C - d[k] * a, C, C + d[k + 1] * e, C - d[k] * a + d[k + 1] * e], ref[0][2] + .004, ref[0][3] - .004, key_seed(seed, "q", k, c), gap=.012, r=.040, amp=.007, chips=.030, moss=.12)
        if sq[k]: C = P[k + 1]; quadstone(b, [C - d[k] * CW, C, C + d[k + 1] * CW, C - d[k] * CW + d[k + 1] * CW], z1 - .30, z1, key_seed(seed, "cs", k), gap=.004, r=.045, amp=.006, chips=.035, moss=.1)
    A, B_ = offset(points, .10), offset(points, SW); cr = [np.vstack([[q[0] + d[0] * .012], q[1:-1], [q[-1] - d[-1] * .012]]) for q in (A, B_)]      # the core stops 8 mm before the joints: the end faces of the stones lie there
    prism(b, ccw(np.vstack([cr[0], cr[1][::-1]])), (np.array([0, 0, z1 - .12]), I3), -BED + z1 - .12, GRIT, 1, grime=.9)
    closed_ends(b, P, d); H0, H1 = offset(points, 0.), B_
    for i in range(N): ctx.hulls.append([(x, y, z) for z in (BED, z1) for x, y in (H0[i], H0[i + 1], H1[i + 1], H1[i])])
    return P, d, n
def closed_ends(b, P, d, both=True):
    """Cut faces just inside both joints, so that a free end shows sawn stone and filling instead of the hollow back of the facing."""
    for p, o, q in ((P[0], -d[0], d[0]), (P[-1], d[-1], d[-1]))[:1 + both]:
        O = V(*p, 0) - V(*o, 0) * .0035; fr = frame(O, (*o, 0)); s = float(np.sign(fr[1][:2, 0] @ np.array([-q[1], q[0]])))
        for c, ref in enumerate(rows(REF)): z0, z1 = ref[0][2:4]; g = Buf(); flat(g, fr, [(s * u, v) for u, v in ((YW + .012, z0 + .009), (.385, z0 + .009), (.385, z1 - .009), (YW + .012, z1 - .009))], 0., .004, LIME, key_seed(7, c), .5); b.merge(g)
        flat(b, fr, [(s * u, v) for u, v in ((.37, BED), (SW - .003, BED), (SW - .003, -.125), (.37, -.125))], -.0015, .003, GRIT, 3, .9)
def ends_of(P, d): return [((*P[0], 0), (*-d[0], 0), True), ((*P[-1], 0), (*d[-1], 0), True)]
def joints(P, d, *more): r = lambda v: tuple(round(float(q), 4) + 0. for q in v); return [("start", (*r(P[0]), 0), (*r(-d[0]), 0)), ("end", (*r(P[-1]), 0), (*r(d[-1]), 0))] + list(more)
PIV = "start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface"
S45 = math.sqrt(.5)
def corner(seed, points, text, view, close, weeps=()):
    ctx = Ctx(seed); P, d, n = run(ctx, points, seed, weeps); W = [(*(P[i] + d[i] * x), z - .03, 1.5, .10) for i, x, z in weeps]
    return hdone(ctx, clips=ends_of(P, d), spots=W, pivot=PIV, connections=joints(P, d), view=view, close=close, notes=text)
def outer90(seed): return corner(seed, [(0, 0), (2, 0), (2, 2)], "Outer corner, 90 degrees, 2 m along each side. Joins ORRA-0082, 1582 and 2082 at both ends without a visible joint: put the start on the `end` point of a wall, and the next wall on this piece's `end` point, turned by +90 degrees in Blender axes (-90 in Unreal). Long and short corner stones take turns, one large square stone closes the coping. Four metres high as the walls; back and base are plain core meant to be buried.", dict(az=-52, eye=3.6, fill=.95), dict(at=(2, 0, -.5), az=-50, pitch=16, dist=2.6), [(0, .95, -.70)])
def outer45(seed): return corner(seed, [(0, 0), (2, 0), (2 + 2 * S45, 2 * S45)], "Outer bend, 45 degrees, 2 m along each side. Two of them with one short wall between make a cut-off corner. The next wall is turned by +45 degrees in Blender axes (-45 in Unreal).", dict(az=-70, eye=3.4, fill=.95), dict(at=(2, 0, -.5), az=-66, pitch=16, dist=2.6))
def inner90(seed): return corner(seed, [(0, 0), (2, 0), (2, -2)], "Inner corner, 90 degrees, 2 m along each side, for docks, slips and stairs cut into a quay. The wall faces run through each other in turns, so the corner is closed in every course. The next wall is turned by -90 degrees in Blender axes (+90 in Unreal).", dict(az=-140, eye=3.6, fill=.95), dict(at=(2, 0, -.7), az=-135, pitch=14, dist=2.8))
def inner45(seed): return corner(seed, [(0, 0), (2, 0), (2 + 2 * S45, -2 * S45)], "Inner bend, 45 degrees, 2 m along each side. The next wall is turned by -45 degrees in Blender axes (+45 in Unreal).", dict(az=-120, eye=3.4, fill=.95), dict(at=(2, 0, -.6), az=-112, pitch=14, dist=2.8))
def short2(seed):
    r = corner(seed, [(0, 0), (2, 0)], "Two metres of the wall ORRA-0082, for runs that do not divide by four. Both ends interlock with the other walls.", dict(az=-122, eye=3.4, fill=.95), dict(at=(1., 0, -.6), az=-112, pitch=12, dist=2.4)); r["module"] = (2, 0, 0); return r

def round90(seed, R=1.5, s=.5):
    """The same 2 x 2 m corner with a radius, built straight and bent."""
    ctx = Ctx(seed); b = ctx.b; arc = R * math.pi / 2; L_ = 2 * s + arc; g = Buf(); st = []
    def bend(V):
        V = np.array(V, float); a = np.clip((V[:, 0] - s) / R, 0, math.pi / 2); q = R - V[:, 1]; x = np.where(V[:, 0] < s, V[:, 0], s) + q * np.sin(a) + 0.; y = R - q * np.cos(a) + np.maximum(V[:, 0] - s - arc, 0); return np.c_[x, y, V[:, 2]]
    for c, ref in enumerate(rows(REF)): st += fill(ref, L_, None, None, key_seed(seed, c), .60, 1.05)
    wall_face(g, frame((0, YW, 0), (0, -1, 0)), st, depth=.32, rr=.022, dome=.016, spacing=.045, amp=.007, chips=.018, moss=.12, joint=.012)
    for ref, y0, y1, h, lo, hi, kw in ((COP, .001, CW, .30, .75, 1.15, dict(r=.026, moss=.10)), (STR, CW + .004, SW - .002, .14, .55, .95, dict(r=.012, amp=.004, chips=.012, moss=.2, grime=.55))):
        for a, c, _, _, sid in fill(ref, L_, None, None, key_seed(seed, "c", h), lo, hi): quadstone(g, [(a, y0), (c, y0), (c, y1), (a, y1)], -h, 0, sid, fine=.10, **kw)
    wall_growth(g, .05, L_ - .05, YW - .010, seed, int(16 * L_), int(9 * L_)); b.merge(g.deform(bend))
    t = np.linspace(0, math.pi / 2, 13); arcp = lambda w: np.c_[s + (R - w) * np.sin(t), R - (R - w) * np.cos(t)]; A = np.vstack([[(.012, .10)], arcp(.10), [(2 - .10, 1.988)]]); B_ = np.vstack([[(.012, SW)], arcp(SW), [(2 - SW, 1.988)]]); prism(b, ccw(np.vstack([A, B_[::-1]])), (np.array([0, 0, -.12]), I3), -BED - .12, GRIT, 1, grime=.9)
    t = np.linspace(0, math.pi / 2, 5); q = [(0, 0), *arcp(0.)[::3], (2, 2)]; w = [(0, SW), *arcp(SW)[::3], (2 - SW, 2)]
    for i in range(len(q) - 1): ctx.hulls.append([(x, y, z) for z in (BED, 0.) for x, y in (q[i], q[i + 1], w[i + 1], w[i])])
    for a in (.45, 1.12):                                                       # iron rubbing bars where the ropes run round
        u = np.linspace(a - .10, a + .10, 7); P = np.c_[s + (R + .006) * np.sin(u), R - (R + .006) * np.cos(u), 0 * u - .11]; sweep(b, P, .05, .016, (0, 0, 1), IRON, key_seed(seed, a), .8, bevel=.3); [bolt(b, P[k] + (.006 * math.sin(u[k]), -.006 * math.cos(u[k]), 0), (math.sin(u[k]), -math.cos(u[k]), 0), .011, 3) for k in (1, 5)]
    P, d = np.array([(0, 0), (2, 0), (2, 2)], float), np.array([(1., 0), (0, 1.)])
    closed_ends(b, P, d); return hdone(ctx, clips=ends_of(P, d), spots=[(s + R * math.sin(a), R - R * math.cos(a), -.13, .7, .08) for a in (.45, 1.12)], pivot=PIV, connections=joints(P, d), view=dict(az=-50, eye=3.6, fill=.95), close=dict(at=(1.55, .45, -.4), az=-46, pitch=16, dist=2.6), notes="Rounded outer corner, radius 1.5 m, with the same start and end points as the sharp corner QuayWall_OuterCorner90, so the two can be exchanged. For harbour mouths and dock entrances where ropes and hulls slide round. Iron rubbing bars in the coping.")

def pier(seed):
    """Buttress in front of a joint between two walls that do not match."""
    ctx = Ctx(seed); b = ctx.b; z = -7.2; hs = [.62, .58, .56, .54, .56, .52, .54, .50, .52, .48, .50, .46, .48, .44]; r = np.random.default_rng(seed); top = z + sum(hs); W = lambda q: .80 - .17 * (q + 7.2) / 7.4; F = lambda q: -.92 + .50 * (q + 7.2) / 7.4
    for c, h in enumerate(hs):
        hw, f, y1 = W(z + h / 2), F(z + h / 2), .66; k = c % 2; xs = [-hw, hw * r.uniform(-.25, .25), hw] if k else [-hw, -hw + .55, hw - .52, hw]
        for i, (a, e) in enumerate(zip(xs[:-1], xs[1:])): hew(b, (e - a - .012, y1 - f, h - .010), ((a + e) / 2, (f + y1) / 2 + r.uniform(-.012, .012), z + h / 2), I3, LIME, key_seed(seed, c, i), r=.045, amp=.010, chips=.035, moss=.16, grime=.55)
        z += h
    ctx.hulls += [[(sx * W(q), y, q) for q in (-7.2, .10) for sx in (-1, 1) for y in (F(q), .66)], box_hull(-.66, .66, -.46, .70, .08, top + .52)]
    hw = .68; quadstone(b, [(-hw, -.50), (hw, -.50), (hw, .74), (-hw, .74)], top, top + .20, key_seed(seed, "cap"), r=.040, amp=.006, chips=.030, moss=.2)
    lathe(b, [(.0, .20), (.34, .20), (.33, .26), (.255, .32), (.235, .42), (.25, .50), (.285, .56), (.28, .62), (.20, .675), (0, .70)], (0, .12, top - .02), n=26, mat=LIME, seed=seed, grime=.55, moss=.12)
    q = clusters(34, 9, (.12, .05), (-.7, LOW - .6), (.7, HIGH - .15), seed); q = q[np.abs(q[:, 0]) < W(q[:, 1]) - .06]; P = np.c_[q[:, 0], F(q[:, 1]) - .004, q[:, 1]]; fronds(b, P, np.tile([0, -1., 0], (len(P), 1)), .26, .028, seed + 2)
    q = clusters(26, 13, (.09, .07), (-.7, MEAN - .7), (.7, HIGH + .06), seed + 3); q = q[np.abs(q[:, 0]) < W(q[:, 1]) - .05]; barnacles(b, np.c_[q[:, 0], F(q[:, 1]) - .003, q[:, 1]], np.tile([0, -1., 0], (len(q), 1)), seed + 4, .012)
    return hdone(ctx, pivot="on the quay edge, in the middle of the joint it covers; z = 0 quay level", connections=[("joint", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, eye=2.4, fill=.95), close=dict(at=(0, -.2, .35), az=-60, pitch=22, dist=2.6), notes="Buttress for joints between walls that do not fit each other, for example ORRA-0082 against the deep battered wall 1082 or the dry-stone bank 2582: set it on the quay edge over the joint. 1.3 m wide at the quay and 1.6 m at its foot, stands 0.5 m in front of the edge at the top and 0.9 m at the foot, reaches down to -7.2, and carries a round stone post for ropes. It covers different copings up to 0.7 m behind the edge and parapets up to 0.4 m high.")

def runout(seed, start=False):
    """End of a quay in a natural bank: the courses stop one after the other."""
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); g = Buf(); st = []; tops = []; R_ = rows(REF); n = len(R_); X = [1.55 + .47 * (n - 1 - c) + r.uniform(-.10, .10) for c in range(n)]
    for c, ref in enumerate(R_):
        a = seam(ref, start); x = a[1]; z0, z1 = ref[0][2:4]; e = X[c]; st.append(a); full = e - 1.05
        if full - x > .3:
            for k, l in enumerate(split_len(full - x, .5, 1.2, np.random.default_rng(key_seed(seed, c)))): st.append((x, x + l, z0, z1, key_seed(seed, c, k))); x += l
        while x < e - .25:                                                      # the stones near the stepped end are whole blocks, their tops can be seen
            l = min(r.uniform(.55, .85), e - x); l = e - x if e - x - l < .3 else l; w = r.uniform(.42, .56)
            for y0, y1, t in ((YW - .012, YW + w, 0), (YW + w, SW - r.uniform(0, .12), 1)): hew(b, (l - .014, y1 - y0 - .010, z1 - z0 - .010), (x + l / 2, (y0 + y1) / 2, (z0 + z1) / 2 + r.uniform(-.006, .004)), rot("z", r.uniform(-.02, .02) * t), LIME, key_seed(seed, "w", c, t, round(x, 3)), r=.040, amp=.010, chips=.034, moss=.35, grime=.55)
            x += l
        prism(b, rect(.012, full + .02, .20, SW - .02), (np.array([0, 0, z1 - .003]), I3), z1 - z0 - .006, GRIT, 3, grime=.9); ctx.hbox(0, e, 0, SW, z0, z1 + (.0 if c < n - 1 else 0))
    wall_face(g, frame((0, YW, 0), (0, -1, 0)), st, depth=.32, rr=.022, dome=.016, spacing=.045, amp=.007, chips=.018, moss=.12, joint=.012); wall_growth(g, .05, 3.4, YW - .010, seed + 5, 50, 26, top=lambda x: min(HIGH, -.30 - max(0., x - 1.0) * .98)); b.merge(g); ctx.hbox(0, 1.25, 0, SW, -.30, 0)
    for ref, y0, y1, h, x1, kw in ((COP, .001, CW, .30, 1.25, dict(r=.026, chips=.028, moss=.15)), (STR, CW + .004, SW - .002, .14, 1.10, dict(r=.012, amp=.004, chips=.012, moss=.3))):
        a = seam(ref, start); [quadstone(b, [(q[0], y0), (q[1], y0), (q[1], y1), (q[0], y1)], -h, 0, q[4], **kw) for q in [a] + ([(a[1], x1, 0, 0, key_seed(seed, h))] if x1 - a[1] > .25 else [])]
    for c in range(n - 1):                                                      # loose blocks lie on the steps, the largest ones at the foot
        z1 = R_[c][0][3]; x0, x1 = X[c + 1], X[c]
        for y, q in ((r.uniform(.22, .38), .9), (r.uniform(.70, .85), .75)):
            if r.random() < q: s = np.array([r.uniform(.34, min(.62, x1 - x0 + .16)), r.uniform(.32, .46), r.uniform(.24, .40)]); armour(b, (x0 + .02 + s[0] / 2 + r.uniform(0, .06), y, z1 + s[2] * .44), s, rot("z", r.uniform(-.35, .35)) @ rot("x", r.uniform(-.06, .06)), LIME, key_seed(seed, "ar", c, q), moss=.45)
    for k, (dx, y, sx) in enumerate(((.35, .15, .75), (.45, .80, .62), (1.05, -.10, .60), (.95, .55, .70), (.15, -.42, .52), (1.55, .30, .48))): s = np.array([sx, sx * r.uniform(.75, .95), sx * r.uniform(.6, .8)]); armour(b, (X[0] + dx, y, BED + s[2] * .40), s, rot("z", r.uniform(0, 3)) @ rot("x", r.uniform(-.12, .12)), LIME, key_seed(seed, "af", k), moss=.45)
    ctx.hbox(X[0] - .05, X[0] + 1.3, -.4, 1.15, BED, BED + .42)
    closed_ends(b, np.array([(0., 0)]), np.array([(1., 0)]), False); s = -1 if start else 1
    if start: b.xform(np.diag([-1., 1, 1])); ctx.hulls = [[(-x, y, z) for x, y, z in h] for h in ctx.hulls]
    return hdone(ctx, clips=[((0, 0, 0), (-s, 0, 0), True)], pivot=PIV if not start else "END of the run on the quay edge: y = 0 is the coping face, water on -Y; the piece lies on the side of -X", connections=[("end" if start else "start", (0, 0, 0), (-s, 0, 0))], view=dict(az=-90 - 18 * s, eye=3.0, fill=.95), close=dict(at=(1.7 * s, .3, -.7), az=-90 - 10 * s, pitch=26, dist=3.0), notes="Free end of a quay where it meets a natural bank or beach" + (", for the left end of a run as seen from the water: its origin goes on the start point of the first wall" if start else ", for the right end of a run as seen from the water: put it on the `end` point of the last wall") + ". The coping stops after 1.25 m, below it one course after the other ends, with loose blocks between the steps and the bank. The ground should fall by about 1 m per metre along the wall and cover the back.")
