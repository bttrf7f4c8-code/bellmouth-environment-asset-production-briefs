"""Street tram track flush with the paving (0913 to 0915, 1413 to 1415), tip wagon 0918 and tram 1418.

Street track: z = 0 is the street surface and the rail head. The bed goes down to -0.16 m. +X runs along the track, gauge 0.76 m.
Vehicles keep the height of the older set: their wheels stand on a rail head at z = 0.28 m, so on street track they go 0.28 m lower."""
from veh_ships import *
RY = .405                                                                                  # middle of a street rail from the centre line
GAP = 2.60                                                                                 # distance of two parallel tracks

def qsett(b, Q, top, depth, mat, seed, rnd_=.011, dome=.003, wear=.35):
    """One paving stone on the four ground points Q (counter-clockwise from above): rounded top, straight sides, closed bottom."""
    Q = A(Q, float)[:, :2]; g = np.random.default_rng(seed); c = Q.mean(0); e = [np.linalg.norm(Q[1] - Q[0]), np.linalg.norm(Q[3] - Q[0])]; r = min(rnd_, .28 * min(e)); u, v = ([0, r / max(e[k], 1e-6), 1 - r / max(e[k], 1e-6), 1] for k in (0, 1)); f = lambda a, w: (Q[0] * (1 - a) + Q[1] * a) * (1 - w) + (Q[3] * (1 - a) + Q[2] * a) * w; tl = g.normal(0, .0011, 3); V = []
    for i, a in enumerate(u):
        for j, w in enumerate(v): p = f(a, w); ed = (i in (0, 3)) + (j in (0, 3)); q = p if ed < 2 else p + (c - p) * r * .35 / max(np.linalg.norm(c - p), 1e-6); V.append((q[0], q[1], top + tl[0] + (0 if ed else dome) - (.0 if not ed else r * (.62 if ed == 1 else .85)) + g.normal(0, .0007)))
    ring = [0, 4, 8, 12, 13, 14, 15, 11, 7, 3, 2, 1]; V += [(V[i][0], V[i][1], top - depth) for i in ring]; F = [(4 * i + j, 4 * (i + 1) + j, 4 * (i + 1) + j + 1, 4 * i + j + 1) for i in range(3) for j in range(3)]; F += [(ring[k], 16 + k, 16 + (k + 1) % 12, ring[(k + 1) % 12]) for k in range(12)]; F += [(16 + 0, 16 + 11, 16 + 10, 16 + 9), (16 + 0, 16 + 9, 16 + 8, 16 + 1), (16 + 1, 16 + 8, 16 + 7, 16 + 2), (16 + 2, 16 + 7, 16 + 6, 16 + 3), (16 + 3, 16 + 6, 16 + 5, 16 + 4)]
    V = A(V); F = A(F, int); n0 = np.cross(V[F[4, 1]] - V[F[4, 0]], V[F[4, 2]] - V[F[4, 0]]); F = F if n0[2] > 0 else F[:, ::-1]; o = g.random(2); U = np.stack([V[:, 0] + .6 * V[:, 2], V[:, 1] - .8 * V[:, 2]], 1) / TILE_M[mat] + o; C = vcol(V, seed, wear); C[:16, 1] = np.where(np.isin(np.arange(16), ring), .35 * g.random(), 0) * (V[:16, 2] < top - .003); C[16:, 2] = .9; b.add(V, F, U[F], C, mat); return b
def pave(b, M, L, lo, hi, cor, seed, row=.118, wid=.165, mats=(BASALT,) * 7 + (LIME,), edge=.20, iron=None, dep=.125):
    """Setts in rows across the track. M maps (s, y) to the ground, lo(s) and hi(s) are the edges, cor(s) lists the rail corridors (y0, y1). Edge rows are longer pale stones. iron(s, y) True = cover plate instead of stone."""
    n = max(2, int(round(L / row))); S_ = np.linspace(0, L, n + 1); g = np.random.default_rng(seed); j = .0055
    def merged(s):
        z = sorted((max(a, lo(s)), min(c, hi(s))) for a, c in cor(s) if c > lo(s) and a < hi(s)); m = []
        for a, c in z:
            if m and a < m[-1][1] + .030: m[-1][1] = max(m[-1][1], c)
            else: m.append([a, c])
        y, I = lo(s), []
        for a, c in m: I.append((y, a)); y = c
        return I + [(y, hi(s))]
    for k in range(n):
        s0, s1 = S_[k], S_[k + 1]; sm = (s0 + s1) / 2; J = merged(sm); d = .5 * (s1 - s0)
        for i, (a, c) in enumerate(J):
            if c - a < .024: continue
            sh = lambda y, s: y                                                                   # the corridor edges slope with the rails
            def ed(y, s, up):
                if abs(y - lo(sm)) < 1e-9: return lo(s)
                if abs(y - hi(sm)) < 1e-9: return hi(s)
                e = [(q[1] if up else q[0]) for q in cor(s)]; v = min(e, key=lambda q: abs(q - y)); return y + float(np.clip(v - y, -.08, .08)) if abs(v - y) < .08 else y
            a0, a1, c0, c1 = ed(a, s0, True), ed(a, s1, True), ed(c, s0, False), ed(c, s1, False)
            if min(c0 - a0, c1 - a1) < .016: a0, a1, c0, c1 = a, a, c, c
            w = c - a; P = lambda f, e: (s0 if e == 0 else s1, (a0 + (c0 - a0) * f) if e == 0 else (a1 + (c1 - a1) * f)); eL = abs(a - lo(sm)) < 1e-9 and w > .30; eR = abs(c - hi(sm)) < 1e-9 and w > .30; cut = [0.]; q0 = edge / w if eL else 0; q1 = 1 - edge / w if eR else 1
            if eL: cut.append(q0)
            m = max(1, int(round((q1 - q0) * w / wid))); t = np.linspace(q0, q1, m + 1)[1:]; off = (.25 if k % 2 else -.25) / m * (q1 - q0) if m > 1 else 0; cut += [x + (off if x < q1 - 1e-6 else 0) for x in t]
            if eR: cut.append(1.)
            cut[-1] = 1.
            for v, (f0, f1) in enumerate(zip(cut[:-1], cut[1:])):
                if (eL and v == 0) or (eR and v == len(cut) - 2):
                    if k % 2 and k < n: continue                                                  # long edge stones span two rows
                    s2 = S_[min(k + 2, n)]; sgn = 0 if v == 0 and eL else 1; y0_, y1_ = ((lo(s0), lo(s0) + edge), (lo(s2), lo(s2) + edge)) if sgn == 0 else ((hi(s0) - edge, hi(s0)), (hi(s2) - edge, hi(s2))); q = [(s0 + j / 2, y0_[0]), (s2 - j / 2, y1_[0]), (s2 - j / 2, y1_[1]), (s0 + j / 2, y0_[1])]; q = [(x, y + (j / 2 if i_ in (0, 1) else -j / 2)) for i_, (x, y) in enumerate(q)]; qsett(b, [M(*p) for p in q], g.normal(0, .0011), dep, LIME, key_seed(seed, k, i, v)); continue
                p = [P(f0, 0), P(f0, 1), P(f1, 1), P(f1, 0)]; q = [(x + (j / 2 if i_ in (0, 3) else -j / 2), y + (j / 2 if i_ in (0, 1) else -j / 2)) for i_, (x, y) in enumerate(p)]; my = (p[0][1] + p[2][1]) / 2; pl = w < .075 or (iron and iron(sm, my)); qsett(b, [M(*x) for x in q], (-.002 if pl else g.normal(0, .0014)), dep, RAILI if pl else mats[int(g.integers(len(mats)))], key_seed(seed, k, i, v), *((.003, .0) if pl else ()))
            qsett(b, [M(s0, a0), M(s1, a1), M(s1, c1), M(s0, c0)], -.0135, dep + .0215, GRIT, key_seed(seed, "f", k, i), .001, .0, .8)
    return b
def groove_rail(b, P, inner, seed, i=0, cut=None, lipcut=None, base=True):
    """Street rail along the ground points P (middle of the head, z = 0): worn head, groove on the inner side (+1 = left of the direction), guard lip, foot. cut / lipcut (m,) booleans take out the head or the lip."""
    P = A(P, float); T_ = nrm_rows(np.gradient(P, axis=0, edge_order=2)); N = np.cross(Z, T_) * inner; keep = np.ones(len(P), bool) if cut is None else ~A(cut, bool); kl = np.ones(len(P), bool) if lipcut is None else ~A(lipcut, bool); e = .0006 * i
    def runs(m, step=6):
        k = np.flatnonzero(m); out = []
        if len(k):
            for r in np.split(k, np.flatnonzero(np.diff(k) > 1) + 1):
                if len(r) > 3: z = np.unique(np.r_[r[::step], r[-1]]); z = z if len(z) > 2 else np.array([r[0], r[len(r) // 2], r[-1]]); out.append(z)
        return out
    for q in runs(keep): sweep(b, P[q] - Z * (.028 + e), N[q], Z, .050, .056, RAILI, key_seed(seed, "h", int(q[0])), 8, 5., .6); sweep(b, P[q] - Z * (.0012 + e), N[q], Z, .040, .0040, STEELW, key_seed(seed, "s", int(q[0])), 6, 6., .1)
    for q in runs(kl): sweep(b, P[q] + N[q] * .0665 - Z * (.0275 + e), N[q], Z, .013, .049, RAILI, key_seed(seed, "l", int(q[0])), 6, 5., .7)
    if base: q = runs(np.ones(len(P), bool), 12)[0]; sweep(b, P[q] + N[q] * .022 - Z * (.0520 + e), N[q], Z, .124, .016, RAILI, key_seed(seed, "b"), 6, 6., .9); sweep(b, P[q] + N[q] * .022 - Z * (.108 + e), N[q], Z, .122, .096, GRIT, key_seed(seed, "g"), 6, 8., .8)
    return b
def corr(y, inner): return (y - .040, y + .088) if inner > 0 else (y - .088, y + .040)
def arcm(R, L): return lambda s, y: ((R - y) * math.sin(s / R), R - (R - y) * math.cos(s / R))
SV = dict(az=-128, eye=2.9, fill=.72, ground_z=-.16)
def slabs(M, L, lo, hi, n): e = np.linspace(0, L, n + 1); return [[(*M(s, y), z) for s in (a, c) for y in (lo(s), hi(s)) for z in (-.16, 0)] for a, c in zip(e[:-1], e[1:])]
def par_tracks(b, M, L, ys, lo, hi, seed, n):
    """Straight or curved parallel tracks with centre lines at the given offsets."""
    R_ = [(y + d * RY, -d) for y in ys for d in (-1, 1)]; pave(b, M, L, lo, hi, lambda s: [corr(y, i) for y, i in R_], seed)
    for k, (y, inn) in enumerate(R_): S_ = np.linspace(0, L, n * 6 + 1); groove_rail(b, [(*M(s, y), 0) for s in S_], inn, key_seed(seed, "r", k))
    return b
def cover(b, c, w, d, seed, n=4):
    """Iron cover plate in a frame, flush with the street, ribs for grip."""
    block(b, (w, d, .10), (c[0], c[1], -.0515), mat=RAILI, seed=seed, r=.003, step=.12, amp=.0003); [beam(b, (c[0] - w * .40, c[1] + (i - (n - 1) / 2) * d * .20, .0005), (c[0] + w * .40, c[1] + (i - (n - 1) / 2) * d * .20, .0005), .022, .008, RAILI, key_seed(seed, i), **IK) for i in range(n)]; [bolt(b, (c[0] + sx * w * .45, c[1] + sy * d * .42, -.001), Z, .009, seed) for sx in (-1, 1) for sy in (-1, 1)]; return b
NOTE = " z = 0 is the street surface and the rail head; the bed reaches 0.16 m down. Lay it into the street instead of the paving, not on top of it. Vehicles of this set are built for a rail head at 0.28 m: on this track place them 0.28 m lower."

@lean(.8)
def tram_straight(seed):
    b = PBuf(); L, W = 4.0, 1.0; M = lambda s, y: (s, y); par_tracks(b, M, L, (0,), lambda s: -W, lambda s: W, seed, 2)
    return res(b, [box_hull(0, L, -W, W, -.16, 0)], pivot="start of the piece on the centre line, on the street surface; the track runs along +X", view=SV, close=dict(at=(1.6, -.4, 0), dist=1.3, pitch=32), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], notes="Straight street track, 4 x 2 m: two grooved rails flush in dark setts, pale edge stones to the paving." + NOTE)
@lean(.8)
def tram_curve(seed):
    b = PBuf(); W = 1.0; L = RC * TURN; M = arcm(RC, L); par_tracks(b, M, L, (0,), lambda s: -W, lambda s: W, seed, 4); e = M(L, 0)
    return res(b, slabs(M, L, lambda s: -W, lambda s: W, 5), pivot="start of the piece on the centre line, on the street surface; it leaves along +X and turns to +Y (Unreal: -Y)", view=SV, close=dict(at=(2.2, -.1, 0), dist=1.5, pitch=32), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (round(e[0], 4), round(e[1], 4), 0), (round(math.cos(TURN), 4), round(math.sin(TURN), 4), 0))], notes="Curved street track, centre-line radius 12 m, 22.5 degrees, end point x 4.592, y 0.913 m: the same geometry as the ballast track ORRA-0414, so both sets can be planned on one grid." + NOTE)
@lean(.6)
def tram_double(seed):
    b = PBuf(); L, W = 4.0, 1.0; M = lambda s, y: (s, y); par_tracks(b, M, L, (0, GAP), lambda s: -W, lambda s: GAP + W, seed, 2)
    return res(b, [box_hull(0, L, -W, GAP + W, -.16, 0)], pivot="start of the piece on the centre line of the first track, on the street surface; the second track lies at y = +2.60 m (Unreal: -2.60 m)", view=dict(SV, eye=3.2), close=dict(at=(1.4, 1.0, 0), dist=1.9, pitch=30), connections=[("start 1", (0, 0, 0), (-1, 0, 0)), ("end 1", (L, 0, 0), (1, 0, 0)), ("start 2", (0, GAP, 0), (-1, 0, 0)), ("end 2", (L, GAP, 0), (1, 0, 0))], notes="Double street track, 4 x 4.6 m, track centres 2.60 m apart, enough for two trams 2.0 m wide to pass with 0.6 m between them." + NOTE)
@lean(.6)
def tram_double_curve(seed):
    b = PBuf(); W = 1.0; RA = RC + GAP; L = RA * TURN; M = arcm(RA, L); par_tracks(b, M, L, (0, GAP), lambda s: -W, lambda s: GAP + W, seed, 5); e, f = M(L, 0), M(L, GAP); d = (round(math.cos(TURN), 4), round(math.sin(TURN), 4), 0)
    return res(b, slabs(M, L, lambda s: -W, lambda s: GAP + W, 6), pivot="start of the piece on the centre line of the outer track, on the street surface; it turns to +Y (Unreal: -Y)", view=dict(SV, eye=3.4), close=dict(at=(2.6, 1.0, 0), dist=2.0, pitch=30), connections=[("start outer", (0, 0, 0), (-1, 0, 0)), ("end outer", (round(e[0], 4), round(e[1], 4), 0), d), ("start inner", (0, GAP, 0), (-1, 0, 0)), ("end inner", (round(f[0], 4), round(f[1], 4), 0), d)], notes="Curve of the double street track, 22.5 degrees: outer track on a radius of 14.60 m, inner track on 12 m. End of the outer track x %.3f, y %.3f m; of the inner track x %.3f, y %.3f m." % (*e, *f) + NOTE)

def junction(b, L, W0, W1, mains, branch, seed, tongues, iron=None):
    """Points and crossings in setts. mains = offsets of straight tracks; branch = (n, 3) centre line. Heads are cut where another rail's groove runs through."""
    M = lambda s, y: (s, y); x = np.linspace(0, L, int(L * 100) + 1); BT = nrm_rows(np.gradient(branch, axis=0, edge_order=2)); BN = np.cross(Z, BT); R_ = []
    for y in mains: R_ += [(np.stack([x, 0 * x + y + d * RY, 0 * x], 1), -d, "m") for d in (-1, 1)]
    for d in (-1, 1): R_.append((branch + BN * d * RY, -d, "b"))
    F = [(lambda q, P=P: float(np.interp(q, P[:, 0], P[:, 1]))) for P, _, _ in R_]; ang = lambda q: float(np.interp(q, branch[:, 0], np.arctan2(BT[:, 1], BT[:, 0])))
    def cor(s): return [corr(f(s), i) if k == "m" else tuple(np.add(f(s), np.subtract(corr(0, i), 0) / math.cos(ang(s)))) for f, (P, i, k) in zip(F, R_) if P[0, 0] - .01 <= s <= P[-1, 0] + .01]
    pave(b, M, L, W0, W1, cor, seed, .125, .175, iron=iron)
    for k, (P, inn, kind) in enumerate(R_):
        N = np.cross(Z, nrm_rows(np.gradient(P, axis=0, edge_order=2))) * inn; cut, lip = np.zeros(len(P), bool), np.zeros(len(P), bool)
        for m, (Q, i2, k2) in enumerate(R_):
            if m == k or (kind == "m" and k2 == "m") or (kind == "b" and k2 == "b"): continue
            QN = np.cross(Z, nrm_rows(np.gradient(Q, axis=0, edge_order=2))) * i2
            def rel(X_): j_ = np.clip(np.searchsorted(Q[:, 0], X_[:, 0]), 0, len(Q) - 1); return ((X_ - Q[j_]) * QN[j_]).sum(1), (X_[:, 0] >= Q[0, 0] - .02) & (X_[:, 0] <= Q[-1, 0] + .02)
            dc, ok = rel(P); dl, _ = rel(P + N * .0665); near = A([any(a <= v <= c for a, c in tongues) for v in P[:, 0]]); g_ = ok & (dc > .006) & (dc < .078); h_ = ok & (np.abs(dc) <= .052); cut |= (g_ | h_) if kind == "b" and k2 == "m" else (g_ & ~near); lip |= ok & (dl > -.034) & (dl < .062)
        groove_rail(b, P, inn, key_seed(seed, "j", k), k, cut, lip)
    return b
def tongue(b, P, N, i0, i1, seed):
    """Movable tongue lying in the groove, thin at its tip."""
    q = np.linspace(i0, i1, 14).astype(int); w = np.interp(np.arange(14), [0, 9, 13], [.007, .030, .034]); return sweep(b, P[q] + N[q] * (w / 2 + .026)[:, None] - Z * .021, N[q], Z, w, .038, STEELW, seed, 8, 5., .3)
@lean(.7)
def tram_point(seed):
    b = PBuf(); L, W = 6.0, 1.0; ext = 1.35; a = np.linspace(0, TURN, 471); C = np.stack([RC * np.sin(a), RC * (1 - np.cos(a)), 0 * a], 1); hd = A([math.cos(TURN), math.sin(TURN), 0]); ex = np.linspace(0, ext, 136)[1:]; C = np.vstack([C, C[-1] + hd * ex[:, None]]); e = C[-1]; hiB = np.interp; nW = A([-math.sin(TURN), math.cos(TURN), 0]); top = C + np.cross(Z, nrm_rows(np.gradient(C, axis=0, edge_order=2))) * W
    hi = lambda s: max(W, float(np.interp(s, top[:, 0], top[:, 1]))) if s <= top[-1, 0] else W; X_ = 5.45                               # the wide part ends at the branch end
    hi2 = lambda s: hi(min(s, top[-1, 0])); iron = lambda s, y: .30 < s < 1.90 and (.29 < abs(y) < .56)
    # branch end is cut square to the branch: the paving is clipped to x below that line
    junction(b, L, lambda s: -W, lambda s: hi2(s) if s < top[-1, 0] else max(W, float(np.interp(s, [top[-1, 0], (e - nW * W)[0]], [top[-1, 1], (e - nW * W)[1]]))) if s < (e - nW * W)[0] else W, (0,), C, seed, ((0, 2.2),), iron)
    N = np.cross(Z, nrm_rows(np.gradient(C, axis=0, edge_order=2))); tongue(b, C - N * RY, N, 40, 210, seed + 1); cover(b, (.95, -.76), .62, .34, seed + 2); lever = A([.95, -.76, .0]); rod(b, lever + A([.20, 0, -.01]), lever + A([.20, 0, .012]), .035, IRON, seed, 16)
    H = [box_hull(0, L, -W, W, -.16, 0)] + [[(*C[i][:2], z) for i in (p, q) for z in (-.16, 0)] + [(*top[i][:2], z) for i in (p, q) for z in (-.16, 0)] for p, q in ((200, 335), (335, 470), (470, 604))]
    return res(b, H, pivot="start of the piece on the centre line, on the street surface; the main track runs along +X, the branch leaves to +Y (Unreal: -Y)", view=dict(SV, az=-140, eye=3.2), close=dict(at=(4.3, .35, 0), dist=1.7, pitch=36, az=-150), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("main end", (L, 0, 0), (1, 0, 0)), ("branch end", tuple(np.round(e, 4)), (round(math.cos(TURN), 4), round(math.sin(TURN), 4), 0))], notes="Street point: main track 6 m, branch on a 12 m radius to 22.5 degrees plus 1.35 m straight, branch end x %.3f, y %.3f m, the same as the ballast switch ORRA-0415. One moving tongue, iron cover plates, a flush box for the setting iron. The tongue does not move; it is a visual piece." % (e[0], e[1]) + NOTE)
@lean(.45)
def tram_crossover(seed):
    b = PBuf(); L, W = 12.0, 1.0; st = (GAP - 2 * RC * (1 - math.cos(TURN))) / math.sin(TURN); Lx = 2 * RC * math.sin(TURN) + st * math.cos(TURN); x0 = (L - Lx) / 2; a = np.linspace(0, TURN, 471); C1 = np.stack([x0 + RC * np.sin(a), RC * (1 - np.cos(a)), 0 * a], 1); d = A([math.cos(TURN), math.sin(TURN), 0]); m = np.linspace(0, st, int(st * 100))[1:-1]; C2 = C1[-1] + d * m[:, None]; C3 = (A([L, GAP, 0]) - C1)[::-1]; C = np.vstack([C1, C2, C3])
    iron = lambda s, y: (x0 + .30 < s < x0 + 1.90 and .29 < abs(y) < .56) or (x0 + .30 < L - s < x0 + 1.90 and .29 < abs(y - GAP) < .56); junction(b, L, lambda s: -W, lambda s: GAP + W, (0, GAP), C, seed, ((x0 - .1, x0 + 2.2), (L - x0 - 2.2, L - x0 + .1)), iron); N = np.cross(Z, nrm_rows(np.gradient(C, axis=0, edge_order=2))); tongue(b, C - N * RY, N, 40, 210, seed + 1); tongue(b, (C + N * RY)[::-1], -N[::-1], 40, 210, seed + 2)
    for k, (xc, yc, s) in enumerate(((x0 + .95, GAP / 2, 1), (L - x0 - .95, GAP / 2, -1))):          # lever stands between the tracks, clear of both
        cover(b, (xc, yc), .62, .34, key_seed(seed, "cv", k)); [prism(b, [(-.15, 0), (.15, 0), (.045, .28), (-.045, .28)], (A([xc, yc + o + .006, 0]), XZY), .012, GIRON, key_seed(seed, "ck", k, o)) for o in (-.06, .06)]; rod(b, (xc, yc - .09, .24), (xc, yc + .09, .24), .018, IRON, seed, 14); pv = A([xc, yc, .24]); v = unit([.55 * s, 0, .84]); beam(b, pv - v * .22, pv + v * .80, .016, .040, IRON, key_seed(seed, "lv", k), up=np.cross(Y, v), **IK); rod(b, pv + v * .78, pv + v * .95, .018, OILED, seed, 12); lathe(b, [(0, -.075), (.075, -.075), (.085, -.06), (.085, .06), (.075, .075), (0, .075)], pv + v * .42, v, 24, RED, key_seed(seed, "wt", k), closed=False)
    return res(b, [box_hull(0, L, -W, GAP + W, -.16, 0)] + [box_hull(xc - .30, xc + .55 if s > 0 else xc + .30, yc - .10, yc + .10, 0, 1.0) if s > 0 else box_hull(xc - .55, xc + .30, yc - .10, yc + .10, 0, 1.0) for xc, yc, s in ((x0 + .95, GAP / 2, 1), (L - x0 - .95, GAP / 2, -1))], pivot="start of the piece on the centre line of the first track, on the street surface; the second track lies at y = +2.60 m (Unreal: -2.60 m)", view=dict(SV, eye=4.6, az=-140, fill=.80), close=dict(at=(x0 + 4.4, .5, 0), dist=2.4, pitch=36, az=-150), connections=[("start 1", (0, 0, 0), (-1, 0, 0)), ("end 1", (L, 0, 0), (1, 0, 0)), ("start 2", (0, GAP, 0), (-1, 0, 0)), ("end 2", (L, GAP, 0), (1, 0, 0))], notes="Crossover between the two tracks of the double street line, 12 x 4.6 m, so a tram can change to the other track at the end of the line: two points, two crossings, two levers with red weights. It replaces three pieces of ORRA-1413. The levers stand between the tracks, 1.30 m from each centre line; the tram ORRA-1418 passes them with 13 cm to spare at its steps." + NOTE)
