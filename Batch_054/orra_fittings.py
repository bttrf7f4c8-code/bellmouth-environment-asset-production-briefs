"""Bellmouth fittings: worn timber members with end grain, ironwork, lead, tiles and glazing. Built on the town architecture parts.
Frames are (O, R): u right along the wall seen from outside, v up, w outward. Metres. Original procedural work."""
from orra_arch_roofs import *
import orra_core as core

ENDG, LEAD = "M_BM_TimberEndGrain", "M_BM_LeadSheet"
FR = frame((0, 0, 0), (0, -1, 0))                         # street face: u = +x, v = +z, w = -y
FL = (np.zeros(3), np.eye(3))                             # plan frame: u = x, v = y, w = z

# ---------------------------------------------------------------- two new materials
def tex_endgrain(out, n=1024):
    """Four sawn log ends on 0.5 m (one per quarter): growth rings, radial shakes, saw marks, weathered grey."""
    m = n // 2; rgb, H = np.zeros((n, n, 3), np.float32), np.zeros((n, n), np.float32); g = (np.arange(m) + .5) / m * .25 - .125; X, Y = np.meshgrid(g, g); wob, fine, blot = fbm(n, 6, 6, 5, 801), fbm(n, 220, 220, 2, 802), fbm(n, 5, 5, 4, 803)
    for k in range(4):
        r = np.random.default_rng(810 + k); i, j = divmod(k, 2); sl = np.s_[i * m:(i + 1) * m, j * m:(j + 1) * m]; c = r.uniform(-.035, .035, 2); dx, dy = X - c[0], Y - c[1]; q = np.hypot(dx, dy * r.uniform(.85, 1.1)) + wob[sl] * .006; a = np.arctan2(dy, dx); ph = q / r.uniform(.0034, .0048); ring = (ph % 1) ** 1.6 * (.6 + .4 * np.sin(ph * .37 + k)); sh = np.zeros((m, m), np.float32)
        for _ in range(9):
            t, w, l0, l1 = r.uniform(-np.pi, np.pi), r.uniform(.0005, .0016), r.uniform(0, .03), r.uniform(.05, .15); d = np.abs(np.angle(np.exp(1j * (a - t - wob[sl] * .10)))) * q; sh = np.maximum(sh, sstep(w, w * .35, d) * sstep(l0, l0 + .01, q) * sstep(l1, l1 * .5, q))
        saw = np.sin((X * np.cos(.5 + k) + Y * np.sin(.5 + k)) * 2 * np.pi / .0042 + wob[sl] * 5) * .5; t = np.clip(.52 + .28 * ring + .22 * blot[sl] + .12 * fine[sl] - .25 * sstep(.02, 0, q), 0, 1)
        rgb[sl] = mix(ramp(t, [(0, (.17, .135, .10)), (.45, (.345, .29, .23)), (1, (.56, .50, .42))]), col(.055, .045, .035), sh * .92); H[sl] = ring * .5 + saw * .22 + fine[sl] * .2 - sh * 4.5
    finish(out, "TimberEndGrain", .5, rgb, H, .90 + .05 * fine, ao_px=(2, 6))

def tex_lead(out, n=1024):
    """Old sheet lead: dull blue-grey with pale carbonate bloom, dressing marks and dark run lines."""
    lo, mid, fine = fbm(n, 3, 3, 5, 821), fbm(n, 14, 14, 5, 822, .58), fbm(n, 160, 160, 2, 823); run = warp(fbm(n, 40, 4, 4, 824), mid * .02, lo * .02); d = worley(n, 34, 825)[0]; bl = sstep(-.05, .45, lo * .6 + mid * .5 + run * .4)
    rgb = ramp(np.clip(.5 + .4 * mid + .3 * run, 0, 1), [(0, (.20, .205, .215)), (.5, (.285, .295, .305)), (1, (.37, .38, .385))]); rgb = mix(rgb, col(.50, .51, .505), bl * .24) * (1 + fine * .05)[..., None]
    finish(out, "LeadSheet", 1.0, rgb, lo * 1.2 + mid * .5 + fine * .08 - sstep(.5, .1, d) * .7, .56 + .20 * bl + .05 * fine, np.clip(.30 - bl * .3, 0, 1), ao_px=(3, 9))

def tex_terne(out, n=2048):
    """Tinned iron sheet after decades of paint and weather: calm grey with thin rust runs along V (down the slope) and dull repaint patches."""
    lo, mid, fine = fbm(n, 3, 2, 5, 841), fbm(n, 22, 18, 5, 842, .58), fbm(n, 300, 300, 2, 843); run = warp(fbm(n, 90, 3, 5, 844, .6), mid * .006, 0 * lo); rust = sstep(.20, .62, run + lo * .45 + mid * .22); pat = sstep(.02, .10, fbm(n, 5, 4, 5, 845) + mid * .08); pin = sstep(.30, .12, worley(n, 120, 846)[0]) * sstep(.05, .4, lo + mid * .4)
    rgb = ramp(np.clip(.5 + .30 * lo + .28 * mid + .10 * fine, 0, 1), [(0, (.265, .275, .275)), (.5, (.355, .365, .36)), (1, (.445, .45, .44))]); rgb = mix(rgb, col(.31, .335, .335), pat * .40); rgb = mix(rgb, col(.335, .215, .15), np.clip(rust * .62 + pin * .5, 0, .8))
    finish(out, "TernePlate", 2.0, rgb, lo * .9 + mid * .35 + fine * .10 + pat * .25 + rust * fine * .3, .54 + .26 * rust + .06 * pat + .04 * fine, 0., ao_px=(2, 6))
TERNE = "M_BM_TernePlate"
register_material(ENDG, .5, tex_endgrain); register_material(LEAD, 1., tex_lead); register_material(TERNE, 2., tex_terne)

# ---------------------------------------------------------------- worn timber
_SGN = np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)], float)
def tim(b, size, c=(0, 0, 0), R=I3, mat=TIMBER, seed=0, r=.006, wear=.003, checks=None, step=.5, fix=(), grime=.58, wet=0., moss=0., shade=None, bow=0.):
    """Timber member with grain along local X: worn arrises, drying checks cut into the faces and running out at the ends, sawn end grain,
    dark iron stains around `fix` (positions along X where metal touches it). Costs 60 to 300 triangles."""
    rg = np.random.default_rng(seed); a = np.asarray(size, float) / 2; ax, ay, az = a; r = min(r, .42 * min(ay, az)); T = TILE_M[mat]; e = min(max(r, .002), ax * .3); wear = min(wear, r * .75); bare = mat == TIMBER
    if checks is None: checks = int(rg.random() < .8) + int(rg.random() < .35) if bare and min(ay, az) > .032 and ax > .22 else 0
    f = np.asarray([q for s in fix for q in (s, s - .035, s + .035, s - .14, s + .14)], float); xs = np.concatenate([np.linspace(-ax + e, ax - e, max(1, int(round((2 * ax - 2 * e) / (step / core.DETAIL)))) + 1), f[np.abs(f) < ax - e - .012]]) if len(f) else np.linspace(-ax + e, ax - e, max(1, int(round((2 * ax - 2 * e) / (step / core.DETAIL)))) + 1); xs = np.sort(xs); xs = xs[np.r_[True, np.diff(xs) > .010]]; xs = np.r_[-ax, xs, ax]; S = len(xs)
    wide = np.argsort([-ay, -az, -ay, -az], kind="stable"); pick = {}
    for q in range(checks):
        s = int(wide[rg.integers(0, 4 if abs(ay - az) < .4 * max(ay, az) else 2)]); h = (ay, az, ay, az)[s]; x0 = -ax - .2 if rg.random() < .55 else rg.uniform(-ax, ax * .2); x1 = x0 + rg.uniform(.35, .85) * 2 * ax + .2; pick[s] = (rg.uniform(-.45, .45) * h, min(rg.uniform(.010, .024), .45 * min(ay, az)), x0, x1)
    P, N, K, kc = [], [], [], []                          # section points, inward notch direction, notch id (-1 none, -2 lip), corner
    for s, (p0, p1, n) in enumerate((((-ay + r, -az), (ay - r, -az), (0, 1)), ((ay, -az + r), (ay, az - r), (-1, 0)), ((ay - r, az), (-ay + r, az), (0, -1)), ((-ay, az - r), (-ay, -az + r), (1, 0)))):
        p0, p1, n = np.array(p0), np.array(p1), np.array(n, float); P.append(p0); N.append(n); K.append(-1); kc.append(s)
        if s in pick:
            o, dp, *_ = pick[s]; d = (p1 - p0) / np.linalg.norm(p1 - p0); m = (p0 + p1) / 2 + d * o; hw = dp * .20 + .0008
            for t, k in ((-hw, -2), (0, s), (hw, -2)): P.append(m + d * t); N.append(n); K.append(k); kc.append(-1)
        P.append(p1); N.append(n); K.append(-1); kc.append((s + 1) % 4)
    P, N, K, kc = np.array(P), np.array(N), np.array(K), np.array(kc); M = len(P); Q = np.repeat(P[None], S, 0); w4 = wear * rg.random((S, 4)) ** 2.2 * 1.9 + wear * .25; w4[[0, -1]] += wear * .6; cr = kc >= 0
    Q[:, cr] -= (_SGN[kc[cr]] * .7071)[None] * w4[:, kc[cr]][..., None]; Q[[0, -1]] *= (1 - .8 * e / ay, 1 - .8 * e / az); dark = np.zeros((S, M))
    for s, (o, dp, x0, x1) in pick.items(): j = np.nonzero(K == s)[0][0]; g = np.clip(np.minimum(xs - x0, x1 - xs) / (.22 * (x1 - x0)), 0, 1) * rg.uniform(.75, 1, S); Q[:, j] += N[j] * (dp * g)[:, None]; dark[:, j] = .9 * (g > .05)
    Q += (rg.normal(0, .0007, (S, 1, 2)) if ax > .3 else 0); Q[..., 1] += (bow * (1 - (xs / ax) ** 2))[:, None]; V = np.concatenate([np.repeat(xs[:, None, None], M, 1), Q], 2).reshape(-1, 3)
    i, j = [q.ravel() for q in np.meshgrid(np.arange(S - 1), np.arange(M), indexing="ij")]; j1 = (j + 1) % M; F = np.stack([i * M + j, i * M + j1, (i + 1) * M + j1, (i + 1) * M + j], 1); sp = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]; o = rg.random(2); U = np.stack([np.stack([xs[i], sp[j]], 1), np.stack([xs[i], sp[j + 1]], 1), np.stack([xs[i + 1], sp[j + 1]], 1), np.stack([xs[i + 1], sp[j]], 1)], 1) / T + o
    R = np.asarray(R, float); off = rg.uniform(-50, 50, 3); st = np.zeros(S); dn = -np.sign(R[2, 0]) if abs(R[2, 0]) > .3 else 0.
    for x in fix: d = xs - x; st = np.maximum(st, 1. * np.exp(-(d / .045) ** 2)); st = np.maximum(st, .8 * np.exp(-np.abs(d) / .17) * (d * dn > 0)) if dn else st
    sh = rg.random() if shade is None else shade; n8 = noise3(V * (1.6, 7, 7) + off, 8); gr = np.clip(grime * (.45 + 1.1 * n8) + (dark + st[:, None]).ravel(), 0, 1); mo = np.clip(moss * (.6 + 1. * noise3(V * 5 + off, 7)), 0, 1); C = np.stack([np.full(len(V), wet), mo, gr, np.full(len(V), sh)], 1); W = V @ R.T + np.asarray(c, float); b.add(W, F, U, C, mat)
    for k, rev in ((0, True), (S - 1, False)):            # sawn ends
        q = V[k * M:(k + 1) * M]; cv = np.vstack([q, [[q[0, 0] * (1 - .0012 / ax), 0, Q[k, :, 1].mean()]]]); f = np.stack([np.arange(M), (np.arange(M) + 1) % M, np.full(M, M)], 1); f = f[:, ::-1] if rev else f; yz = cv[:, 1:]
        if bare: sc = min(1., .115 / max(ay, az)); cell = rg.integers(0, 2, 2); jt = rg.uniform(-1, 1, 2) * np.maximum(.120 - sc * a[1:], 0); uv = ((cell + .5) * .25 + jt + yz * sc) / .5; mt = ENDG
        else: uv = yz / T + o; mt = mat
        b.add(cv @ R.T + np.asarray(c, float), f, uv[f], [wet, mo.mean() if moss else 0., np.clip(grime * 1.2, 0, 1), sh], mt)
    return b

def tb(b, fr, u0, u1, v0, v1, w0, w1, mat=TIMBER, seed=0, grain="u", fix=(), **k):
    """tim() spanning extents in a frame. fix = positions along the grain axis in frame coordinates."""
    O, R = fr; e = np.array([u1 - u0, v1 - v0, w1 - w0]); c = np.array([(u0 + u1) / 2, (v0 + v1) / 2, (w0 + w1) / 2]); G = _G2[grain]; s = {"u": 0, "v": 1, "w": 2}[grain]; sg = G[s, 0]; return tim(b, np.abs(G.T @ e), R @ c + O, R @ G, mat, seed, fix=[(q - c[s]) * sg for q in fix], **k)
_G2 = dict(u=np.eye(3), v=np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]), w=np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0.]]))

def ts(b, p0, p1, w, h, mat=TIMBER, seed=0, up=(0, 0, 1), **k):
    """tim() from p0 to p1, w sideways and h towards `up`. fix = distances from p0."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0; L = np.linalg.norm(d); x = d / L; up = np.asarray(up, float); up = np.array([0, 1., 0]) if abs(x @ up) > .999 * np.linalg.norm(up) else up
    y = np.cross(up, x); y /= np.linalg.norm(y); k["fix"] = [q - L / 2 for q in k.get("fix", ())]; return tim(b, (L, w, h), (p0 + p1) / 2, np.stack([x, y, np.cross(x, y)], 1), mat, seed, **k)

def sweep(b, pts, w, h, side, mat=TIMBER, seed=0, grime=.45, shade=None, moss=0., wet=0., bevel=0.):
    """Rectangular bar swept along a polyline (curved braces, ribs, scrolls). side = constant width direction; w across it, h in the plane of the curve (scalar or per point)."""
    pts = np.asarray(pts, float); side = np.asarray(side, float); side = side / np.linalg.norm(side); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; up = np.cross(side, t); up /= np.linalg.norm(up, axis=1)[:, None]; n = len(pts); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; r = np.random.default_rng(seed); o = r.random(2); hh = np.broadcast_to(np.asarray(h, float), (n,)); g = bevel
    q = np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)], float) if not g else np.array([(-1 + g, -1), (1 - g, -1), (1, -1 + g), (1, 1 - g), (1 - g, 1), (-1 + g, 1), (-1, 1 - g), (-1, -1 + g)]); m = len(q); V = (pts[:, None] + side * q[None, :, :1] * w / 2 + up[:, None] * q[None, :, 1:] * hh[:, None, None] / 2).reshape(-1, 3); H = float(hh.mean()); per = np.r_[0, np.cumsum(np.linalg.norm((np.roll(q, -1, 0) - q) * (w / 2, H / 2), axis=1))]; T = TILE_M[mat]
    i, j = [x.ravel() for x in np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")]; j1 = (j + 1) % m; F = np.stack([i * m + j, i * m + j1, (i + 1) * m + j1, (i + 1) * m + j], 1); U = np.stack([np.stack([s[i], per[j]], 1), np.stack([s[i], per[j + 1]], 1), np.stack([s[i + 1], per[j + 1]], 1), np.stack([s[i + 1], per[j]], 1)], 1) / T + o; sh = r.random() if shade is None else shade
    C = np.stack([np.full(n * m, wet), np.full(n * m, moss), np.clip(grime * (.6 + .7 * noise3(V * 4 + seed % 53, 8)), 0, 1), np.full(n * m, sh)], 1); b.add(V, F[:, ::-1], U[:, ::-1], C, mat); k = np.arange(1, m - 1); f = np.stack([0 * k, k, k + 1], 1); uv = q * (w / 2, H / 2) / T + o
    for e, rev in ((0, False), (n - 1, True)): ff = f[:, ::-1] if rev else f; b.add(V[e * m:(e + 1) * m], ff, uv[ff], C[e * m:(e + 1) * m], mat)
    return b

# ---------------------------------------------------------------- metal
def unit(v): v = np.asarray(v, float); return v / np.linalg.norm(v)
def basis(axis, ref=(0, 0, 1)): w = unit(axis); r = np.asarray(ref, float); r = np.array([1., 0, 0]) if abs(w @ r) > .95 else r; a = unit(np.cross(r, w)); return np.stack([a, np.cross(w, a), w], 1)
def turned_wood(m): return any(w in m for w in ("Timber", "Wood", "Plank", "Pine", "Oak", "Bleach", "Silver")) and "Shingle" not in m

def lathe(b, prof, O=(0, 0, 0), axis=(0, 0, 1), n=12, mat=IRON, seed=0, wet=0., moss=0., grime=.5, along=None, shade=None, ref=(0, 0, 1), arc=None, rfn=None):
    """Revolve an open (r, z) profile about `axis`; list it so that the outer wall runs upwards. arc = (a0, a1) for a part turn (left open)."""
    if along is None: q_ = np.asarray(prof, float); along = turned_wood(mat) and np.ptp(q_[:, 1]) > 4 * q_[:, 0].max()          # rods, poles and handles: grain runs lengthwise
    P = np.asarray(prof, float); m = len(P); n = max(5, int(round(n * max(core.DETAIL, .6)))); full = arc is None; th = np.linspace(*(arc or (0, 2 * np.pi)), n + 1); R = basis(axis, ref); rg = np.random.default_rng(seed); T = TILE_M[mat]; rr = np.repeat(P[None, :, 0], n + 1, 0); rr = rfn(th[:, None], rr) if rfn else rr; V = np.stack([rr * np.cos(th)[:, None], rr * np.sin(th)[:, None], np.repeat(P[None, :, 1], n + 1, 0)], -1)
    V = V[:n] if full else V; nn = len(V); V = V.reshape(-1, 3); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; rm = max(P[:, 0].mean(), .5 * P[:, 0].max()); o = rg.random(2); C = np.stack([np.full(len(V), wet), np.full(len(V), moss), np.clip(grime * (.55 + .6 * noise3(V * 9 + rg.uniform(-9, 9, 3), 3)), 0, 1), np.full(len(V), rg.random() if shade is None else shade)], 1); i = np.arange(n); W = V @ R.T + np.asarray(O, float)
    Fs, Us = [], []
    for j in range(m - 1):
        p0, p1 = P[j, 0] < 1e-6, P[j + 1, 0] < 1e-6
        if p0 and p1: continue
        q = np.stack([i * m + j, (i + 1) % nn * m + j, (i + 1) % nn * m + j + 1, i * m + j + 1], 1); c0, c1 = th[i] * rm, th[i + 1] * rm; u = np.stack([np.c_[c0, 0 * i + s[j]], np.c_[c1, 0 * i + s[j]], np.c_[c1, 0 * i + s[j + 1]], np.c_[c0, 0 * i + s[j + 1]]], 1)
        if along: u = u[..., ::-1] * (1, -1)
        if p0: q[:, 0] = j; q, u = np.c_[q[:, [0, 2, 3]], 0 * i - 1], np.concatenate([u[:, [0, 2, 3]], 0 * u[:, :1]], 1)
        elif p1: q[:, 2] = j + 1; q, u = np.c_[q[:, :3], 0 * i - 1], np.concatenate([u[:, :3], 0 * u[:, :1]], 1)
        Fs.append(q); Us.append(u / T + o)
    return b.add(W, np.vstack(Fs), np.concatenate(Us), C, mat)

def rod(b, p0, p1, r, mat=IRON, seed=0, n=8, **k):
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); e = min(r * .3, L * .2); return lathe(b, [(0, 0), (r - e, 0), (r, e), (r, L - e), (r - e, L), (0, L)], p0, p1 - p0, n, mat, seed, **k)
def nail(b, p, n, r=.007, seed=0): return lathe(b, [(r, 0), (r * .8, r * .55), (0, r * .75)], p, n, 6, IRON, seed, grime=.75)
def bolt(b, p, n, r=.012, seed=0, mat=IRON): return lathe(b, [(r * 1.7, 0), (r * 1.7, r * .3), (r, r * .32), (r * .95, r * .9), (0, r * 1.2)], p, n, 7, mat, seed, grime=.7)
def ring(b, c, R, r, axis, mat=IRON, seed=0, n=16, seg=6, arc=None, **k): B = basis(axis); t = np.arange(n) * 2 * np.pi / n if arc is None else np.linspace(*arc, n); return tube(b, np.asarray(c, float) + R * (np.cos(t)[:, None] * B[:, 0] + np.sin(t)[:, None] * B[:, 1]), r, mat, seg, seed, closed=arc is None, grime=.7, **k)
def flat(b, fr, pts, w, t=.006, mat=IRON, seed=0, grime=.6, **k): O, R = fr; p = np.asarray(pts, float); p = p if poly_area(p) > 0 else p[::-1]; return prism(b, p, (O + R[:, 2] * w, R), t, mat, seed, grime=grime, **k)
def gl(b, fr, poly, w, seed=0, t=.004): O, R = fr; p = np.asarray(poly, float); p = p if poly_area(p) > 0 else p[::-1]; return prism(b, p, (O + R[:, 2] * w, R), t, GLASS, seed, grime=.1)

def strap_hinge(b, fr, u, v, L, w, seed, knuckle=.011, h=.045, sg=1, nails=4):
    """Forged strap on a leaf face at height v, from the pivot side u inwards; spear tip, nails, rolled knuckle on the hinge line."""
    O, R = fr; P = lambda *q: R @ np.array(q, float) + O; k = h / 2; pts = [(u, v - k), (u + sg * L * .84, v - k * .55), (u + sg * L * .92, v - k * .95), (u + sg * L, v), (u + sg * L * .92, v + k * .95), (u + sg * L * .84, v + k * .55), (u, v + k)]
    flat(b, fr, [pts[i] for i in (0, 1, 5, 6)], w + .006, .006, seed=seed); flat(b, fr, [pts[i] for i in (1, 2, 3, 4, 5)], w + .006, .006, seed=seed)
    for i in range(nails): nail(b, P(u + sg * L * (.10 + .72 * i / max(1, nails - 1)), v + k * .3 * (-1) ** i, w + .006), R[:, 2], .007, seed + i)
    if knuckle: rod(b, P(u, v - k * 1.15, w + .001), P(u, v + k * 1.15, w + .001), knuckle, IRON, seed + 9, 8, grime=.8)

def pintle(b, fr, u, v, w, seed, r=.007, drop=.0): O, R = fr; P = lambda *q: R @ np.array(q, float) + O; rod(b, P(u, v - .055, w), P(u, v + .035, w), r, IRON, seed, 7, grime=.8)

def scroll(R0, turns, a0=0., n=22, shrink=.16):
    """Points of a flat spiral (u, v) starting at the outside."""
    t = np.linspace(0, 1, n); r = R0 * (1 - t * (1 - shrink)); a = a0 + t * turns * 2 * np.pi; return np.stack([r * np.cos(a), r * np.sin(a)], 1)

# ---------------------------------------------------------------- roof covering with faults
def slate_tpl(k, w=1., ln=.42, th=.010, lift=.013):
    """Slates with a clipped or broken corner: k = 0 square, 1 left corner gone, 2 right corner gone, 3 worn round, 4 rounded tail (flat clay tile)."""
    h = w / 2; f = {0: [(-h, 0), (h, 0)], 1: [(-h, .035), (-h * .72, .0), (h, 0)], 2: [(-h, 0), (h * .66, 0), (h, .05)], 3: [(-h, .02), (-h * .78, 0), (h * .8, 0), (h, .018)], 4: [(-h, .036), (-h * .62, .009), (0, 0), (h * .62, .009), (h, .036)]}[k]; p = np.array(f + [(h, ln), (-h, ln)]); m = len(p); z = np.interp(p[:, 1], [0, ln], [lift, 0]); V = np.vstack([np.c_[p, z + np.interp(p[:, 1], [0, ln], [th, th * .5])], np.c_[p, z]]); i = np.arange(m); j = (i + 1) % m
    F = [(i_, i_ + m, j_ + m, j_) for i_, j_ in zip(i, j) if not (i_ == m - 2)]; F += [(0, q, q + 1, -1) for q in range(1, m - 1)]; F = np.array(F); U = np.c_[V[:, 0] + np.sign(V[:, 0]) * np.repeat([0, .012], m), V[:, 1] + V[:, 2]]; return V, F, U, np.r_[np.where(p[:, 1] < .1, .15, .6), np.full(m, .9)]

def pantile_tpl(w, ln, n=8):
    """S-shaped clay tile: shallow trough, high roll, thick front edge with a returned lip."""
    x = np.linspace(-w / 2 - .008, w / 2 + .014, n + 1); t = (x + w / 2) / w; z = -.012 * np.sin(np.pi * np.clip(t / .58, 0, 1)) + .043 * np.sin(np.pi * np.clip((t - .55) / .47, 0, 1)) ** .8; m = n + 1; k = np.arange(n); th = .015
    V = np.vstack([np.c_[x, 0 * x - .010, z + .036], np.c_[x, 0 * x + ln * .45, z + .025], np.c_[x, 0 * x + ln - .010, z + .014], np.c_[x, 0 * x - .013, z + .036 - th], np.c_[x, 0 * x + .05, z + .034 - th]]); q = lambda a, c: np.stack([k + a * m, k + 1 + a * m, k + 1 + c * m, k + c * m], 1); F = np.vstack([q(0, 1), q(1, 2), q(3, 0), q(4, 3)]); s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]
    U = np.vstack([np.c_[s, 0 * s], np.c_[s, 0 * s + ln * .45], np.c_[s, 0 * s + ln], np.c_[s, 0 * s - .016], np.c_[s, 0 * s - .06]]); return V, F, U, np.r_[np.full(m, .15), np.full(m, .35), np.full(m, .8), np.full(m, .9), np.full(m, .95)]

def under(tpl, n=0, th=.015):
    """Back side of a tile template, for pieces at the open end of a module. n = segments of a pantile, 0 = slate."""
    V, F, U, cav = tpl
    if not n: m = len(V) // 2; f = [(m, m + q + 1, m + q, -1) for q in range(1, m - 1)] + [(m - 2, 2 * m - 2, 2 * m - 1, m - 1)]; return V, np.array(f), U, cav
    m = n + 1; k = np.arange(n); W = np.vstack([V[:3 * m], V[:3 * m] - (0, 0, th)]); g = lambda a, c: np.stack([k + c * m, k + 1 + c * m, k + 1 + a * m, k + a * m], 1); s = lambda i, r: [(i + r * m, i + (r + 1) * m, i + (r + 4) * m, i + (r + 3) * m)]
    f = np.vstack([g(3, 4), g(4, 5), [a for r in (0, 1) for a in s(0, r)], [(a[0], a[3], a[2], a[1]) for r in (0, 1) for a in s(n, r)]]); return W, f, np.vstack([U[:3 * m], U[:3 * m] + (.015, .015)]), np.r_[cav[:3 * m], np.full(3 * m, .95)]
def stamp2(b, tpl, fr, A, Cc, mat, seed, sx=None, sy=None, ang=None, dz=None, wet=0., moss=None, shade=None, uvrot=False, spread=.24):
    """Instancing of a tile template on a roof plane with per-piece angle, lift, moss and tint arrays. Triangles use -1 in slot 3."""
    V, F, U, cav = tpl; n, m = len(A), len(V)
    if n == 0: return
    r = np.random.default_rng(seed); one = np.ones(n); sx = one if sx is None else np.asarray(sx); sy = one if sy is None else np.asarray(sy); ang = r.normal(0, .010, n) if ang is None else np.asarray(ang); dz = np.abs(r.normal(0, .002, n)) if dz is None else np.asarray(dz); c, s = np.cos(ang)[:, None], np.sin(ang)[:, None]; X, Y = V[None, :, 0] * sx[:, None], V[None, :, 1] * sy[:, None]; P = np.stack([X * c - Y * s + A[:, None], X * s + Y * c + Cc[:, None], V[None, :, 2] + dz[:, None]], -1); O, R = fr
    G = np.where(F[None] >= 0, F[None] + (np.arange(n) * m)[:, None, None], -1).reshape(-1, 4); uo = r.random((n, 2)); UU = np.stack([V[None, :, 0] * sx[:, None] + (U[:, 0] - V[:, 0])[None], U[None, :, 1] * sy[:, None]], -1) if sx is not one else np.stack([np.repeat(U[None, :, 0], n, 0), U[None, :, 1] * sy[:, None]], -1); UU = UU[..., ::-1] if uvrot else UU; UU = (UU / TILE_M[mat] + uo[:, None]).reshape(-1, 2)
    mo = np.zeros(n) if moss is None else np.asarray(moss); sh = np.clip(r.normal(.5, spread, n), 0, 1) if shade is None else shade; C = np.stack([np.full(n * m, wet), (mo[:, None] * (.35 + cav[None])).ravel(), np.tile(cav, n) * .75, np.repeat(sh, m)], 1); b.add(P.reshape(-1, 3) @ R.T + O, G, UU[np.where(G >= 0, G, 0)], np.clip(C, 0, 1), mat)

def roofing(b, fr, poly, kind, seed, moss=.3, faults=.03, ex=None, wid=None, box=None, eave=False):
    """Clay pantiles, flat clay tiles, broken-edged slates or shingles over a convex polygon in plane coordinates (a along the eave, c up the slope). faults = share of slipped or tilted pieces; box = (low, high) corner of the tile grid when several outlines share one; eave = the lowest course of clay tiles has undersides, for eaves above eye level."""
    r = np.random.default_rng(seed); poly = np.asarray(poly, float); poly = poly if poly_area(poly) > 0 else poly[::-1]; lo, hi = (poly.min(0), poly.max(0)) if box is None else (np.array(box[0], float), np.array(box[1], float)); ex = ex or dict(clay=.33, slate=.20, shingle=.17, plain=.145)[kind]; n = max(1, int(math.ceil((hi[1] - lo[1]) / ex - .05))); ex = (hi[1] - lo[1]) / n; A, C, S = [], [], []; nc = max(1, int(round((hi[0] - lo[0]) / .235))); cw = (hi[0] - lo[0]) / nc
    for j in range(n):
        c = lo[1] + j * ex; sp = span_at(poly, min(c + ex * .5, hi[1] - 1e-3))
        if sp is None: continue
        if kind == "clay": a = lo[0] + (np.arange(nc) + .5) * cw; a = a[(a > sp[0] - cw * .1) & (a < sp[1] + cw * .1)]; A += list(a); C += [c] * len(a)
        elif kind == "plain":                              # flat clay tiles in half bond
            m_ = max(1, int(round((hi[0] - lo[0]) / .172))); e = np.unique(np.clip(lo[0] + (np.arange(m_ + 2) - .5 * (j % 2)) * (hi[0] - lo[0]) / m_, sp[0], sp[1])); w = np.diff(e); g = w > .03; A += list((e[:-1] + w / 2)[g]); C += [c] * int(g.sum()); S += list(w[g] * .975)
        elif sp[1] - sp[0] > .06: w = split_len(sp[1] - sp[0], *(wid or ((.20, .32) if kind == "slate" else (.09, .19))), r); x = sp[0] + np.cumsum(w) - w / 2; A += list(x); C += [c] * len(x); S += list(w * .985)
    A, C = np.array(A), np.array(C); top = np.full(len(A), 1e9)
    for p, q in zip(poly, np.roll(poly, -1, 0)):
        if p[0] - q[0] > 1e-6: top = np.minimum(top, p[1] + (A - p[0]) / (q[0] - p[0]) * (q[1] - p[1]))
    ln = ex + .07 if kind == "clay" else ex * 2.05; sy = np.clip((top + .012 - C) / ln, .12, 1); N = len(A); ang, dz = r.normal(0, .010 if kind != "clay" else .008, N), np.abs(r.normal(0, .0022, N)); bad = (r.random(N) < faults) & (C > lo[1] + .02); ang[bad] += r.normal(0, .05, bad.sum()); dz[bad] += r.uniform(.002, .007, bad.sum()); C2 = C + r.normal(0, .0045, N) * (C > lo[1] + .02); C2[bad] -= r.uniform(.01, .045, bad.sum())
    mo = np.clip(moss * (.35 + 1.3 * fbm3(np.c_[A * .8, C * .8, 0 * A + seed % 97], 5, 3) + .6 * (r.random(N) < .12)), 0, 1)
    if kind == "clay": stamp2(b, pantile_tpl(cw, ln), fr, A, C2, CLAY, seed, None, sy, ang, dz, moss=mo); near = (np.hypot(A[:, None] - A[bad][None], C[:, None] - C[bad][None]) < 1.2 * max(ex, cw)).any(1); q = (A < lo[0] + 1.2 * cw) | (A > hi[0] - 1.2 * cw) | near | (eave & (C < lo[1] + .5 * ex)); stamp2(b, under(pantile_tpl(cw, ln), 8), fr, A[q], C2[q], CLAY, seed, None, sy[q], ang[q], dz[q], moss=mo[q]); return
    S = np.array(S); k = r.choice(4, N, p=(.80, .07, .07, .06)) if kind == "slate" else r.choice([4, 1, 2], N, p=(.94, .03, .03)) if kind == "plain" else r.choice([0, 3], N, p=(.7, .3)); TM = dict(slate=SLATE, plain=CLAY, shingle=TIMBER)[kind]; th_, li_ = dict(slate=(.010, .013), plain=(.012, .014), shingle=(.016, .018))[kind]
    for v in range(5):
        q = k == v; [stamp2(b, f(slate_tpl(v, 1., ln, th_, li_)), fr, A[q], C2[q], TM, seed + v, S[q], sy[q], ang[q], dz[q], moss=mo[q], uvrot=kind == "shingle", spread=.20) for f in (lambda x: x, under)]

def drape(b, fr, u0, u1, v0, v1, w, mat, seed, step=.12, amp=.004, t=.004, nu=None, nv=None, grime=.4, wet=.05, moss=0., fn=None):
    """Thin metal sheet with hand-dressed unevenness, closed at the rim: flashings, pans, saddles. fn(U, V) adds to the height."""
    us, vs = np.linspace(u0, u1, nu or max(2, int(round((u1 - u0) / step)) + 1)), np.linspace(v0, v1, nv or max(2, int(round((v1 - v0) / step)) + 1)); X, Y = np.meshgrid(us, vs, indexing="ij"); O, R = fr; Z = w + amp * fbm3(np.stack([X.ravel() * 5, Y.ravel() * 5, 0 * X.ravel() + seed % 91], 1), 3, 3).reshape(X.shape) + (fn(X, Y) if fn else 0); a, c = X.shape; I = np.arange(a * c).reshape(a, c); T = TILE_M[mat]; o = np.random.default_rng(seed).random(3); V = np.stack([X, Y, Z], -1).reshape(-1, 3); col_ = [wet, moss, grime, .35 + .3 * o[2]]
    F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); b.add(V @ R.T + O, F, (V[:, :2] / T + o[:2])[F], col_, mat); rim = np.r_[I[:, 0], I[-1, 1:], I[-2::-1, -1], I[0, -2:0:-1]]; m = len(rim); q = np.vstack([V[rim], V[rim] - (0, 0, t)]); i = np.arange(m); j = (i + 1) % m; f = np.stack([i, i + m, j + m, j], 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(V[np.r_[rim, rim[0]]], axis=0), axis=1))]; u = np.stack([np.c_[s[i], 0 * i], np.c_[s[i], 0 * i + t], np.c_[s[i + 1], 0 * i + t], np.c_[s[i + 1], 0 * i]], 1) / T; b.add(q @ R.T + O, f, u, col_, mat)
    lo = V - (0, 0, t); b.add(lo @ R.T + O, F[:, ::-1], (V[:, :2] / T + o[:2])[F[:, ::-1]], [wet, 0, .8, .4], mat); return b

def ccw(p): p = np.asarray(p, float); return p if poly_area(p) > 0 else p[::-1]
def meet_ends(b, ax, L_, reach=.03, eps=1.2e-3, loose=(SLATE, CLAY, LIME, TIMBER, ENDG)):
    """Make the two cut faces of a repeating module identical: every point on the start face is paired with its counterpart on the end face and both move to the
    middle. Loose pieces without a counterpart (slates, tiles, stones, single boards) are pulled 1 mm back from the face. Returns what is left without a partner."""
    V, F, U, C, M = b.arrays(); o = [k for k in range(3) if k != ax]; mt = np.zeros(len(V), int)
    for k in range(4): q = F[:, k] >= 0; mt[F[q, k]] = M[q]
    grp = np.array([b.mats.index(TIMBER) if m == ENDG and TIMBER in b.mats else i for i, m in enumerate(b.mats)])[mt]; on = [np.abs(V[:, ax] - x) < eps for x in (0, L_)]; key = lambda i, s: (s, grp[i], *np.round(V[i, o], 5)); new = {}
    def pair(i, j):
        if key(i, 0) in new or key(j, 1) in new: return
        m = (V[i, o] + V[j, o]) / 2; new[key(i, 0)] = new[key(j, 1)] = m
    n = 0
    for v in b.V:                                            # same part, same order of points at both ends
        i, j = [np.flatnonzero(q[n:n + len(v)]) + n for q in on]; n += len(v)
        if len(i) and len(i) == len(j) and (np.linalg.norm(V[i][:, o] - V[j][:, o], axis=1) < reach).all() and (grp[i] == grp[j]).all(): [pair(p, q) for p, q in zip(i, j)]
    rest = [list({key(i, s): i for i in np.flatnonzero(on[s]) if key(i, s) not in new}.values()) for s in (0, 1)]
    if rest[0] and rest[1]:                                  # everything else: nearest first
        P, Q = V[rest[0]][:, o], V[rest[1]][:, o]; D = np.linalg.norm(P[:, None] - Q[None], axis=2) + 9. * (grp[rest[0]][:, None] != grp[rest[1]][None]); ii, jj = np.nonzero(D < reach); u0, u1 = set(), set()
        for k in np.argsort(D[ii, jj], kind="stable"):
            i, j = ii[k], jj[k]
            if i not in u0 and j not in u1: u0.add(i); u1.add(j); pair(rest[0][i], rest[1][j])
    left = {}; ok = {b.mats.index(m) for m in loose if m in b.mats}
    for s in (0, 1):
        for i in np.flatnonzero(on[s]):
            m = new.get(key(i, s))
            if m is not None: V[i, ax] = s * L_; V[i, o] = m
            elif grp[i] in ok or loose == "all": V[i, ax] = s * L_ + (.001 + eps if s == 0 else -.001 - eps)
            else: left.setdefault((b.mats[mt[i]], s), []).append(V[i, o].round(3).tolist())
    n = 0
    for k, v in enumerate(b.V): b.V[k] = V[n:n + len(v)]; n += len(v)
    return left
def age_timber(b, dark=.24, dirt=.14):
    """Bare timber greys and darkens outdoors: lower brightness value and more grime than painted wood."""
    k = [i for i, m in enumerate(b.mats) if m in (TIMBER, ENDG)]
    if not k: return
    V, F, U, C, M = b.arrays(); t = np.zeros(len(V), bool)
    for q in range(4): s = (F[:, q] >= 0) & np.isin(M, k); t[F[s, q]] = True
    C[t, 3] = np.clip(C[t, 3] - dark, 0, 1); C[t, 2] = np.clip(C[t, 2] + dirt, 0, 1); n = 0
    for i, c in enumerate(b.C): b.C[i] = C[n:n + len(c)]; n += len(c)
def done(ctx, **k):
    for a in k.get("tiles") or (): ctx.log["seam_" + a] = meet_ends(ctx.b, "xyz".index(a), k["module"]["xyz".index(a)], **({"loose": k.pop("loose")} if "loose" in k else {}))
    calm(ctx.b); age_timber(ctx.b); d = dict(buf=ctx.b, hulls=ctx.hulls, sharp=SHARP, clear=ctx.clear); d.update(k); return d
def boards(b, fr, u0, u1, v0, v1, w0, w1, along, seed, lo=.13, hi=.20, gap=.002, mat=TIMBER, jit=.0015, shade=None, cheap=False, **k):
    """A run of planks filling a rectangle in a frame, grain along u or v, with uneven widths."""
    r = np.random.default_rng(seed); A, B_ = (v0, v1) if along == "u" else (u0, u1); xs = np.r_[A, A + np.cumsum(split_len(B_ - A, lo, hi, r))]
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        j = r.uniform(-jit, jit); sh = None if shade is None else float(np.clip(shade + r.uniform(-.12, .12), 0, 1)); e = (u0, u1, a + gap, c - gap) if along == "u" else (a + gap, c - gap, v0, v1)
        if cheap: bx(b, fr, *e, w0 + j, w1 + j, mat, key_seed(seed, i), along, r=0, shade=sh, grime=k.get("grime", .45))
        else: tb(b, fr, *e, w0 + j, w1 + j, mat, key_seed(seed, i), along, checks=0, shade=sh, **k)
    return xs
