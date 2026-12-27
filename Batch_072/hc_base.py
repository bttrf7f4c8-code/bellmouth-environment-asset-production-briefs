"""Shared shapes of the third harbour kit: V4 worn by tide and damp, V5 old and repaired, V6 for calm inlets.

HARBOUR DATUM as in ORRA-0081..0100: z = 0 quay walking surface, high water -0.9, mean water -1.6, low water -2.4, sea bed -4.0. Calm inlet pieces reach -2.6 (shallow bed).
Runs start at x = 0 and go along +X, water on -Y, land on +Y. Floating pieces have z = 0 at the waterline."""
from harbor_parts import *
from harbor_parts import _slope as slope_it, _wet_paint as wet_paint
HARBOR_COURSES, tint_instance = hk.HARBOR_COURSES, tint_instance
INLET = -2.6                                               # bed of the sheltered inlets
E3 = np.eye(3)
FRESH = tint_instance(TIMBER, "Fresh", (1.30, 1.14, .92), False)           # new sawn repair timber, still pale
RUSTED = IRON
gau = lambda x, c, w: np.exp(-((np.asarray(x, float) - c) / w) ** 2)

def neck(b, p, z0, z1, r, seed, waist=.30, zc=MEAN, wz=.65, n=18, checks=4, lean=(0, 0), mat=TIMBER, **k):
    """Pile eaten thin between the tide marks. Returns the radius as a function of z for weed and hulls."""
    zs = np.linspace(z0, z1 - .02, max(7, int((z1 - z0) / .30))); rf = lambda z: r * (1 + .10 * (z1 - np.asarray(z, float)) / (z1 - z0)) * (1 - waist * gau(z, zc, wz) - .35 * waist * gau(z, zc + .55, .20)); ax = V(lean[0], lean[1], 1.)
    logwood(b, [(0, z0)] + [(float(rf(z)), z) for z in zs] + [(float(rf(z1)) * .86, z1), (0, z1 + .004)], seed, n=n, checks=checks, mat=mat, O=(p[0], p[1], 0), axis=ax, amp=.014, depth=.032, **k); return rf
def neck_growth(b, p, rf, seed, n=24, nb=80, lo=LOW - .5, hi=HIGH - .15, lean=(0, 0), blo=MEAN - .5):
    g = np.random.default_rng(seed)
    def at(k, za, zb, e): z = za + (zb - za) * g.random(k) ** e; a = g.uniform(0, 6.283, k); N = np.stack([np.cos(a), np.sin(a), 0 * a], 1); return np.c_[p[0] + lean[0] * z, p[1] + lean[1] * z, z] + N * (rf(z) * .97)[:, None], N
    P, N = at(n, lo, hi - .25, .8); q = np.repeat(P, 5, 0) + g.normal(0, .02, (n * 5, 3)) * (.5, .5, 1); fronds(b, q, np.repeat(N, 5, 0), .24, .026, seed); P, N = at(nb, blo, hi + .1, .7); return barnacles(b, P, N, seed + 1)
def pile_hull(ctx, x, y, r, z0, z1, n=6): ctx.hulls.append([(x + u, y + v, z) for u, v, z in disc_hull(r, z0, z1, n)])

def dished(b, size, c, dish, seed, R=E3, mat=LIME, cx=0., wx=.30, front=-1, step=.07, **k):
    """Stone step or slab trodden hollow: the top sinks in the middle, most at the front edge."""
    g = Buf(); block(g, size, (0, 0, 0), E3, mat, seed, **{**dict(r=.024, step=step, amp=.005, freq=6., chips=.030, moss=.12, grime=.55), **k}); sx, sy, sz = size
    for Q in g.V: f = np.clip((Q[:, 2] + sz / 2) / sz, 0, 1) ** 2 * gau(Q[:, 0], cx, wx * sx) * (.65 + .35 * sstep(.1, .5, front * Q[:, 1] / sy + .0)); Q[:, 2] -= dish * f
    return b.merge(g.xform(np.asarray(R, float), c))
def scored(b, size, c, grooves, seed, depth=.035, w=.018, mat=LIME, step=(.013, .05, .05), **k):
    """Edge stone with rope grooves worn into its front top edge (front = -Y)."""
    g = Buf(); block(g, size, (0, 0, 0), E3, mat, seed, **{**dict(r=.040, step=step, amp=.005, freq=6., chips=.022, moss=.08, grime=.5), **k}); sx, sy, sz = size
    for Q in g.V:
        d = np.hypot(Q[:, 1] + sy / 2, Q[:, 2] - sz / 2); m = sum(gau(Q[:, 0] + .10 * np.clip(Q[:, 1] + sy / 2, 0, .3) * s, x, w) * dd for x, dd, s in grooves) * np.clip(1 - d / .24, 0, 1) ** .7; Q[:, 1] += m * depth * .75; Q[:, 2] -= m * depth * .75
    return b.merge(g.xform(E3, c))
def coping(b, L_, seed, y0, y1, h, lo=.8, hi=1.3, z=0., skip=(), **k):
    """Edge stones along x with a repeating border; skip = indices left out. Returns the stone list."""
    st = courses(L_, [h], lo, hi, seed, 0, z - h, True, 0.)
    for i, (a, c, _, _, sid) in enumerate(st):
        if i not in skip: hew(b, (c - a - .010, y1 - y0, h - .002), ((a + c) / 2, (y0 + y1) / 2, z - h / 2), I3, LIME, sid, **{**dict(r=.026, amp=.005, chips=.024, moss=.10, grime=.5), **k})
    return st
def plates(b, p, n, seed, R=.17, kind="cross"):
    """Wall anchor on a tie rod: iron cross or round plate with its nut."""
    f = frame(p, n)
    if kind == "cross":
        for a in (math.pi / 4, -math.pi / 4): d = f[1] @ V(math.cos(a), math.sin(a), 0); up = f[1][:, 2]; ts(b, V(*p) - d * R + up * .020, V(*p) + d * R + up * .020, .060, .026, IRON, key_seed(seed, a), up=up, checks=0, r=.006, grime=.8)
        lathe(b, [(.0, 0), (.062, 0), (.062, .046), (.050, .052), (0, .053)], p, n, 16, IRON, seed, grime=.8)
    else: lathe(b, [(0, 0), (R, 0), (R, .012), (R * .82, .022), (.05, .030), (.05, .040), (0, .041)], p, n, 26, IRON, seed, grime=.8)
    lathe(b, [(0, .03), (.034, .03), (.034, .072), (.028, .078), (0, .080)], p, n, 6, IRON, seed + 1, grime=.8)
def along(b, poly, fr, depth, mat, seed, **k):
    """Extruded piece whose wood grain runs along the extrusion (prism() alone would wrap it round)."""
    g = Buf(); prism(g, poly, fr, depth, mat, seed, **k); g.U[-1] = np.asarray(g.U[-1])[..., ::-1]; return b.merge(g)
def scarf(b, p0, p1, r, seed, zj, h=.9, new=FRESH, lo=TIMBER, plates_=3):
    """Round post in two lengths joined by a long bolted half lap at height zj; new = timber of the upper length."""
    p0, p1 = V(*p0), V(*p1); d = unit(p1 - p0); B = basis(d); at = lambda z: p0 + d * ((z - p0[2]) / d[2]); n = 18; a = np.linspace(-math.pi / 2, math.pi / 2, n // 2 + 1); ch = r * .02
    for z0, z1, m, tag, full in ((p0[2], zj - h / 2, lo, "a", 1), (zj + h / 2, p1[2], new, "b", 1)): logwood(b, [(0, 0), (r * .99, 0), (r, .05), (r, z1 - z0 - .03), (r * (.90 if tag == "b" else 1.), z1 - z0), (0, z1 - z0)], key_seed(seed, tag), n=n, checks=3, mat=m, O=at(z0), axis=d, amp=.006)
    for s, m, tag in ((1, lo, "c"), (-1, new, "d")): q = np.stack([np.cos(a) * r * .995 * s, np.sin(a) * r * .995], 1); q[[0, -1], 0] = s * ch; q[:, 0] = np.where(np.abs(q[:, 0]) < ch, s * ch, q[:, 0]); along(b, ccw(q), (at(zj + h / 2 + .002), np.stack([B[:, 0], B[:, 1], B[:, 2]], 1)), h + .004, m, key_seed(seed, tag), grime=.6)
    for k in range(plates_): z = zj - h * .36 + h * .72 * k / max(1, plates_ - 1); band(b, r * 1.012, -.030, .030, .008, k, at(z), d, 34); bolt(b, at(z) + B[:, 1] * (r * 1.012 + .008), B[:, 1], .014, k)
    return at, B
def slats(b, x0, x1, y0, y1, seed, z=0., t=.045, w=(.09, .12), gap=.028, along="u", mat=BLEACH, moss=.35, joists=(), miss=(), rag=.0, r=.010):
    """Open deck: narrow boards with wide gaps that let the sea through."""
    g = np.random.default_rng(seed); A, B_ = (y0, y1) if along == "u" else (x0, x1); s = np.r_[A, A + np.cumsum(split_len(B_ - A, w[0] + gap, w[1] + gap, g))]; N = []
    for k, (a, c) in enumerate(zip(s[:-1], s[1:])):
        if k in miss: continue
        e0, e1 = g.uniform(-rag, rag, 2) if rag else (0, 0); dz = g.uniform(-.004, .002); q = (a + gap / 2, c - gap / 2); e = (x0 + e0, x1 + e1, *q) if along == "u" else (*q, y0 + e0, y1 + e1)
        tb(b, FL, *e, z - t + dz, z + dz, mat, key_seed(seed, "sl", k), along, checks=0, step=.6, r=r, wear=.008, grime=g.uniform(.45, .9), moss=moss * g.uniform(.4, 1.3)); m = (a + c) / 2
        for j in joists: N.append((j, m, z + dz) if along == "u" else (m, j, z + dz))
    if N: nails(b, N, r=.010, seed=seed)
    return s

# ---------------------------------------------------------------- light houses: boards, roofs, doors, windows
def plankwall(b, fr, u0, u1, lo, hi, seed, holes=(), mat=TIMBER, mats=(), w=(.13, .19), t=.022, rag=0., batten=.045, w0=0., cuts=(), grime=.5, moss=.1, skip=()):
    """Upright boards between the lines lo(u) and hi(u), cut round rectangular openings (u0, u1, v0, v1). mats = ((material, share), ...) of replaced boards."""
    r = np.random.default_rng(seed); O, R = fr; lo = lo if callable(lo) else (lambda u, q=lo: q); hi = hi if callable(hi) else (lambda u, q=hi: q); e = sorted({round(float(q), 4) for q in (u0, u1, *cuts, *[q for h in holes for q in h[:2]]) if u0 - 1e-6 <= q <= u1 + 1e-6}); n = 0
    for a, c in zip(e[:-1], e[1:]):
        s = a + np.r_[0, np.cumsum(split_len(c - a, *w, r))]
        for i, (p, q) in enumerate(zip(s[:-1], s[1:])):
            n += 1; m = (p + q) / 2; spans = [[None, None]]
            for h in sorted((h for h in holes if h[0] - 1e-6 < m < h[1] + 1e-6), key=lambda h: h[2]): spans[-1][1] = h[2]; spans.append([h[3], None])
            x = r.random(); mt = mat
            for m_, share in mats:
                if x < share: mt = m_; break
                x -= share
            for z0, z1 in spans:
                if n in skip: continue
                j = r.uniform(-.0015, .0015) + (.003 if mt is not mat else 0); g = r.uniform(0, rag, 2) if z0 is None else (0, 0); v = [lo(p) + g[0] if z0 is None else z0, lo(q) + g[1] if z0 is None else z0, hi(q) if z1 is None else z1, hi(p) if z1 is None else z1]
                if min(v[2] - v[1], v[3] - v[0]) < .03: continue
                prism(b, [(p + .0015, v[0]), (q - .0015, v[1]), (q - .0015, v[2]), (p + .0015, v[3])], (O + R[:, 2] * (w0 + t + j), R), t, mt, key_seed(seed, n, z0 or 0), math.pi / 2, grime=(.25 if mt is FRESH else grime * r.uniform(.6, 1.35)), moss=moss * r.uniform(.2, 1.6))
                if batten and i < len(s) - 2: h2 = batten / 2; prism(b, [(q - h2, max(v[0], v[1]) + .01), (q + h2, max(v[0], v[1]) + .01), (q + h2, v[2] - .004), (q - h2, v[2] - .004)], (O + R[:, 2] * (w0 + t + .015), R), .014, mt if mt is not FRESH else mat, key_seed(seed, n, z0 or 0, "b"), math.pi / 2, grime=grime, moss=moss)
def sheet(b, O, al, dn, n, W, L_, seed, mat=GIRON, pitch=.125, amp=.017, grime=.7, fix=(.12, .5, .9)):
    """Corrugated sheet laid on a slope: O = upper corner, al = along the ridge, dn = down the slope, n = normal."""
    O, al, dn, n = V(*O), V(*al), V(*dn), V(*n); xs = np.linspace(0, W, int(W / .021) + 1); us = np.linspace(0, L_, max(3, int(L_ / .25))); r = np.random.default_rng(seed); q = r.uniform(0, 6)
    G = np.array([[O + al * x + dn * u + n * (amp + .004 + amp * math.cos(x * 2 * math.pi / pitch) + .004 * math.sin(u * 5 + x * 3 + q)) for u in us] for x in xs]); G = G if np.cross(al, dn) @ n > 0 else G[::-1]; slab_grid(b, G, .003, mat, seed, grime=grime); nails(b, [O + al * x + dn * u * L_ + n * (2 * amp + .006) for x in np.arange(pitch, W, 2 * pitch) for u in fix], n, .010, seed)
def gable_roof(b, ctx, O, al, L_, half, pit, seed, cover=("shingle", "shingle"), rafters=(), rh=.10, over=(.18, .18), ox=.22, barge=TIMBER, cap="lead", moss=.3, mat=BLEACH, batt=.34, hull=True):
    """Pitched roof with rafters, battens and cover. O = point on the ridge line at the start of the run, at the height where the undersides of the rafters meet; al = unit vector along the ridge; half = half span to the wall face; covers are for the side al x z and its opposite."""
    al = V(*al); O = V(*O); sd = np.cross(al, (0, 0, 1.)); r = np.random.default_rng(seed); Lr = (half + ox) / math.cos(pit); top = O + V(0, 0, rh / math.cos(pit)); A = top - al * over[0]; W = L_ + over[0] + over[1]
    for k, s in enumerate((1, -1)):
        dn = sd * s * math.cos(pit) - V(0, 0, math.sin(pit)); n = sd * s * math.sin(pit) + V(0, 0, math.cos(pit))
        for i, x in enumerate(rafters): ts(b, top + al * x - n * rh / 2 + dn * .02, top + al * x - n * rh / 2 + dn * (Lr - .02), .07, rh, TIMBER, key_seed(seed, "r", s, i), up=n, checks=1, step=.8)
        m = max(3, int(round(Lr / batt)) + 1); [ts(b, A + n * .011 + dn * u, A + n * .011 + dn * u + al * W, .06, .022, TIMBER, key_seed(seed, "bt", s, i), up=n, checks=0, step=1.2) for i, u in enumerate(np.linspace(.08, Lr - .06, m))]; P = A + n * .023; c = cover[k]
        for part in (c if isinstance(c, (list, tuple)) else ((0., 1., c),)):
            f0, f1, kind = part; w = W * (f1 - f0); Q = P + al * W * f0; sid = key_seed(seed, "cv", s, f0)
            if kind == "shingle": shakes(b, Q, al, dn, w, Lr + .03, sid, mat, expo=.155, moss=moss)
            elif kind == "sheet": sheet(b, Q + n * .003, al, dn, n, w, Lr + .03, sid)
            elif kind == "boards":
                e = np.r_[0, np.cumsum(split_len(w, .15, .22, r))]; [ts(b, Q + al * (p + q) / 2 + n * .012, Q + al * (p + q) / 2 + n * .012 + dn * (Lr + r.uniform(-.02, .04)), q - p - .005, .022, FRESH, key_seed(sid, p), up=n, checks=0, step=.8, r=.003, grime=.3) for p, q in zip(e[:-1], e[1:])]
            elif kind: e = np.linspace(0, Lr, max(3, int(round(Lr / .17))) + 1); [ts(b, Q - n * .0105 + dn * (p + q) / 2, Q - n * .0105 + dn * (p + q) / 2 + al * w, q - p - .006, .014, TIMBER, key_seed(sid, 'sk', p), up=n, checks=0, step=1.2, r=.002, grime=.6) for p, q in zip(e[:-1], e[1:])]; up = -dn; a = np.cross(up, n); E = Q + dn * (Lr + .03) + (0 if a @ al > 0 else al * w); roofing(b, (E, np.stack([a, up, n], 1)), rect(0, w, 0, Lr + .03), kind, sid, moss=moss)
        if barge:
            for q, e_ in ((A - al * .012, -1), (A + al * (W + .012), 1)): ts(b, q + dn * .0 - n * .055, q + dn * (Lr + .02) - n * .055, .022, .17, barge, key_seed(seed, "bg", s, e_), up=n, checks=0, step=.8, r=.003)
        if hull: ctx.hulls.append([tuple(A + al * x + dn * u + n * z) for x in (0, W) for u in (0, Lr) for z in (-.02, .06)])
        if cap == "boards": ts(b, A + al * -.03 + dn * .06 + n * .065, A + al * (W + .03) + dn * .06 + n * .065, .15, .022, TIMBER, key_seed(seed, "cp", s), up=n, checks=0, step=1.)
    if cap == "lead": z = .055 + .0; a = np.linspace(-1, 1, 9); G = np.array([[A + al * x + sd * (.17 * math.cos(pit) * q) + V(0, 0, .085 - .17 * math.sin(pit) * abs(q) + .012 * math.cos(q * math.pi / 2) + .003 * math.sin(x * 5 + q)) for q in a] for x in np.linspace(-.02, W + .02, int(W / .2) + 2)]); G = G if np.cross(al, sd)[2] > 0 else G[::-1]; slab_grid(b, G, .004, LEAD, key_seed(seed, "lead"), grime=.5); tube(b, [A + al * -.02 + V(0, 0, .108), A + al * (W + .02) + V(0, 0, .108)], .022, LEAD, 9, 6)
def swing(b, ctx, O, normal, ang, ua, uc, z0, z1, seed, mat=P_DEEP, mats=(), t=.026, slat=0., ring_=True, hinge=IRON):
    """Boarded door leaf on ledges: O = hinge point, u from ua to uc in the plane turned by ang; boards on the outside."""
    R = rot("z", ang) @ frame((0, 0, 0), normal)[1]; fr = (V(O[0], O[1], 0), R); z2 = z0 + slat; s = 1 if uc > 1e-6 else -1; zs = [z2 + .16, z1 - .22]
    plankwall(b, fr, ua, uc, z2, z1, key_seed(seed, "bd"), mat=mat, mats=mats, t=t, batten=None, grime=.45, moss=.05)
    if slat: e = np.arange(ua + .06, uc - .03, .13); [tb(b, fr, q - .03, q + .03, z0, z2 + .10, -.024, -.001, mat, key_seed(seed, "sl", q), "v", checks=0, grime=.8, moss=.4) for q in e]; tb(b, fr, ua + .01, uc - .01, z0 + .10, z0 + .20, -.050, -.025, mat, key_seed(seed, "l0"), checks=0, moss=.4)
    for v in zs: tb(b, fr, ua + .03, uc - .03, v - .06, v + .06, -.030, -.001, mat, key_seed(seed, "lg", v), checks=0)
    h, f = (ua, uc) if s > 0 else (uc, ua); P = lambda u, v, w: fr[0] + R @ V(u, v, w); ts(b, P(h + s * .10, zs[0] + .06, -.016), P(f - s * .12, zs[1] - .06, -.016), .10, .028, mat, key_seed(seed, "br"), up=R[:, 2], checks=0)
    for v in zs: q = [(h - s * .02, v - .026), (h + s * .36 * abs(uc - ua) + s * .1, v - .015), (h + s * .36 * abs(uc - ua) + s * .16, v), (h + s * .36 * abs(uc - ua) + s * .1, v + .015), (h - s * .02, v + .026)]; flat(b, fr, ccw(q), t + .004, .006, hinge, 6); [bolt(b, P(h + s * k, v, t + .004), R[:, 2], .008, 4) for k in (.06, .20, .34)]
    if ring_: ring(b, P(f - s * .09, z0 + slat + 1.0, t + .022), .045, .007, R[:, 2] + V(0, 0, .001), n=18); lathe(b, [(0, 0), (.020, 0), (.016, .020), (0, .022)], P(f - s * .09, z0 + slat + 1.045, t + .001), R[:, 2], 10, IRON, 4)
    ctx.hulls.append([tuple(P(u, v, w)) for u in (ua, uc) for v in (z0, z1) for w in (-.03, t)])
def window(b, fr, u0, u1, v0, v1, nu, nv, seed, mat=P_DEEP, w0=-.05, w1=.03, s=.050, glass=True, sill=True, broken=()):
    """Glazed sash in its frame, set into a board or stone wall."""
    for q, (a, c, d, e, g) in enumerate(((u0, u0 + s, v0, v1, "v"), (u1 - s, u1, v0, v1, "v"), (u0 + s, u1 - s, v1 - s, v1, "u"), (u0 + s, u1 - s, v0, v0 + s, "u"))): tb(b, fr, a, c, d, e, w0, w1, mat, key_seed(seed, "f", q), g, checks=0, r=.004, step=.6)
    if sill: tb(b, fr, u0 - .04, u1 + .04, v0 - .035, v0, w0, w1 + .045, mat, key_seed(seed, "si"), checks=0, r=.006)
    U, V_ = np.linspace(u0 + s, u1 - s, nu + 1), np.linspace(v0 + s, v1 - s, nv + 1); wm = (w0 + w1) / 2; [tb(b, fr, q - .010, q + .010, v0 + s, v1 - s, wm - .014, wm + .014, mat, key_seed(seed, "u", q), "v", checks=0, r=.002, step=1.) for q in U[1:-1]]; [tb(b, fr, u0 + s, u1 - s, q - .010, q + .010, wm - .0135, wm + .0135, mat, key_seed(seed, "v", q), checks=0, r=.002, step=1.) for q in V_[1:-1]]; O, R = fr
    if glass: [glass_sheet(b, np.array([[O + R @ V(x, y, wm + .002) for y in (V_[j], V_[j + 1])] for x in (U[i], U[i + 1])]), key_seed(seed, i, j), .004) for i in range(nu) for j in range(nv) if (i, j) not in broken]

# ---------------------------------------------------------------- curved masonry (from the second harbour kit)
def ring_stone(b, a0, a1, r0, r1, rin, z0, z1, seed, mat=LIME, gap=.007, ch=.016, amp=.006, moss=.1, grime=.55, wet=0., na=3, inner=False):
    """Curved ashlar: outer face with worn edges, joint faces back to rin. r0, r1 = outer radius at the foot and the head."""
    rm = max(r0, r1); g, c = gap / 2 / rm, ch / rm; A = np.r_[a0 + g, np.linspace(a0 + g + c, a1 - g - c, na), a1 - g]; Z = np.r_[z0 + gap / 2, z0 + gap / 2 + ch, (z0 + z1) / 2, z1 - gap / 2 - ch, z1 - gap / 2]; na_, nz = len(A), len(Z); aa, zz = np.meshgrid(A, Z, indexing="ij"); rr = r0 + (r1 - r0) * (zz - z0) / max(z1 - z0, 1e-6)
    e = np.zeros_like(rr); e[[0, -1]] = 1; e[:, [0, -1]] = 1; rr = rr - e * ch * .75; P = np.stack([rr * np.cos(aa), rr * np.sin(aa), zz], -1).reshape(-1, 3); rr = rr + amp * noise3(P * 5 + seed % 17, 3).reshape(rr.shape); rg = np.random.default_rng(seed); o = rg.random(2); T = TILE_M[mat]; col_ = [wet, np.clip(moss * rg.uniform(.3, 1.7), 0, 1), np.clip(grime * rg.uniform(.7, 1.3), 0, 1), rg.random()]
    V_ = np.stack([rr * np.cos(aa), rr * np.sin(aa), zz], -1).reshape(-1, 3); I = np.arange(na_ * nz).reshape(na_, nz); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); uv = np.stack([(aa * rm).ravel(), zz.ravel()], 1) / T + o; b.add(V_, F, uv[F], col_, mat)
    rim = np.r_[I[:, 0], I[-1, 1:], I[::-1, -1][1:], I[0, ::-1][1:-1]]; m = len(rim); d = np.hypot(V_[rim, 0], V_[rim, 1]); q = np.r_[0, np.cumsum(np.linalg.norm(np.roll(V_[rim], -1, 0) - V_[rim], axis=1))]; W = V_[rim] * np.c_[rin / d, rin / d, np.ones(m)]; k = np.arange(m); k1 = (k + 1) % m
    b.add(np.vstack([V_[rim], W]), np.stack([k, k + m, k1 + m, k1], 1), np.stack([np.c_[q[k], 0 * q[k]], np.c_[q[k], d - rin], np.c_[q[k + 1], (d - rin)[k1]], np.c_[q[k + 1], 0 * q[k]]], 1) / T + o, col_, mat)
    if inner: n = na_; w = np.vstack([np.stack([rin * np.cos(A), rin * np.sin(A), 0 * A + Z[0]], 1), np.stack([rin * np.cos(A), rin * np.sin(A), 0 * A + Z[-1]], 1)]); k = np.arange(n - 1); f = np.stack([k + 1, k, k + n, k + n + 1], 1); u = np.stack([np.r_[A, A] * rin, np.r_[0 * A + Z[0], 0 * A + Z[-1]]], 1) / T + o; b.add(w, f, u[f], col_, mat)
def drum_wall(b, a0, a1, prof, hs, rin, seed, lo=.55, hi=.95, moss=.1, **k):
    """Courses of curved ashlar. prof(z) = outer radius."""
    z = prof[0]; f = prof[1]; full = a1 - a0 > 6.28
    for j, h in enumerate(hs):
        g = np.random.default_rng(key_seed(seed, j)); R = f(z); L_ = (a1 - a0) * R; s = np.r_[0, np.cumsum(split_len(L_, lo, hi, g))] / R + a0 + (g.uniform(0, 1) if full else 0)
        for i, (p, q) in enumerate(zip(s[:-1], s[1:])): ring_stone(b, p, q, f(z), f(z + h), rin, z, z + h, key_seed(seed, j, i), moss=moss, na=max(2, int((q - p) / .10) + 1), **k)
        z += h
    return z

