"""Shared parts of Batch_034: green iron, second wall finish (timber frame with plaster), stone faces with openings, paving. Grid, heights and roof pitch are those of kit_build_a.py."""
from kit_build_b import *
from kit_build_b import _post
from orra_core import finish, fbm, sstep, mix, ramp as cramp, col, register_material
import orra_arch_parts as parts
def tex_iron_green(out, n=1024):
    """Many coats of dark green oil paint on rolled iron: soft brush relief, chalked patches, chips down to rust with brown run-off."""
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 14, 14, 5, 612, .6), fbm(n, 160, 160, 2, 613); br = fbm(n, 6, 90, 3, 614); zone = sstep(.02, .55, fbm(n, 4, 5, 4, 617) + .35 * mid)      # chips gather in a few worn zones
    flake = fbm(n, 26, 26, 5, 618, .72); small = fbm(n, 74, 74, 3, 619, .7); chip = np.clip(sstep(.0, .035, flake - .62 + .50 * zone) + .9 * sstep(.0, .05, small - .74 + .34 * zone), 0, 1)
    halo = np.clip(core.blur(chip.astype(np.float32), 7) * 1.4, 0, 1) * (1 - chip); run = np.clip(core.blur(np.roll(chip, 26, 0).astype(np.float32), 20) * 1.5, 0, 1) * (1 - chip)
    green = cramp(np.clip(.5 + .42 * lo + .22 * mid + .10 * br, 0, 1), [(0, (.150, .215, .190)), (.45, (.196, .280, .246)), (.8, (.252, .345, .302)), (1, (.330, .420, .368))])
    green = mix(green, col(.440, .505, .450), sstep(.25, .85, fbm(n, 5, 6, 5, 616) + .25 * fine) * .38); green = mix(green, col(.27, .205, .145), np.clip(halo * .55 + run * .35, 0, .60))
    rust = cramp(np.clip(.5 + .6 * mid + .5 * fine + .3 * small, 0, 1), [(0, (.150, .100, .075)), (.5, (.262, .168, .115)), (1, (.385, .260, .170))])
    finish(out, "IronPaintGreen", 1.0, mix(green, rust, chip), (1 - chip) * .42 + br * .07 + mid * .12 + fine * (.05 + .30 * chip), .40 + .10 * lo + .42 * chip + .16 * halo + .04 * fine, 0. * lo, ao_px=(2, 5))
GIRON = register_material("M_BM_IronPaintGreen", 1., tex_iron_green)
import orra_core as core
X_, Y_, Z_ = np.eye(3)
def I(b, u0, u1, v0, v1, w0, w1, seed, grain="u", f=FR, r=.003, mat=GIRON): T(b, u0, u1, v0, v1, w0, w1, mat, seed, grain, f, r=r, checks=0, wear=.0008, step=.6, grime=.45)
def ibar(b, p0, p1, side, h, w, seed, tw=.010, tf=.012):
    """Rolled I-section from p0 to p1; side = direction of the flange width, h = depth."""
    p0, p1, side = np.asarray(p0, float), np.asarray(p1, float), unit(side); up = np.cross(side, unit(p1 - p0)); ts(b, p0, p1, tw, h - 2 * tf + .002, GIRON, seed, up=up, checks=0, r=.002, wear=0)
    for s in (-1, 1): o = up * s * (h - tf) / 2; ts(b, p0 + o, p1 + o, w, tf, GIRON, seed + 1 + s, up=up, checks=0, r=.003, wear=0)
def rivets(b, P, n, seed, r=.008): [bolt(b, p, n, r, seed + i, GIRON) for i, p in enumerate(P)]
def cast_post(b, x, y, z0, h, seed, r=.045):
    """Slender cast post with foot, collars and capital."""
    lathe(b, [(0, 0), (r * 2.3, 0), (r * 2.3, .018), (r * 1.7, .045), (r * 1.45, .16), (r * 1.75, .18), (r * 1.75, .205), (r * 1.2, .225), (r, .30), (r * .95, h * .5), (r * .80, h - .24), (r * 1.25, h - .22), (r * 1.25, h - .195), (r * .85, h - .18), (r * 1.05, h - .10), (r * 1.7, h - .03), (r * 1.7, h), (0, h)], (x, y, z0), (0, 0, 1), 18, GIRON, seed)
def iron_rail(b, f, u0, u1, seed, h=1.05, z=0., step=.115, ball=True):
    """Railing of round bars between two flat rails, hand rail on top."""
    I(b, u0, u1, z + h - .030, z + h, -.028, .028, key_seed(seed, "h"), f=f, r=.010); I(b, u0, u1, z + h - .175, z + h - .155, -.010, .010, key_seed(seed, "m"), f=f); I(b, u0, u1, z + .075, z + .100, -.012, .012, key_seed(seed, "l"), f=f); n = max(2, int(round((u1 - u0) / step))); d = (u1 - u0) / n
    for k in range(n):
        x = u0 + (k + .5) * d; rod(b, P3(f, x, z + .096, 0), P3(f, x, z + h - .172, 0), .0075, GIRON, key_seed(seed, k), 7)
        if ball: ring(b, P3(f, x, z + h - .0925, 0), .055, .0060, f[1][:, 2], GIRON, key_seed(seed, "r", k), 14, 6)
def plaster_fill(b, f, poly, seed, w=-.034, t=.028): prism(b, ccw(poly), mv(f, w=w), t, PLASTER, seed, grime=.45)
def framed(b, L, H, seed, cols, girts, braces=(), holes=(), f=FR, w=(-TW + .004, -.0015), inner=True, post=.12):
    """Exposed oak frame with plaster panels. cols = middles of the inner posts; girts = (u0, u1, v); holes = openings (u0, u1, v0, v1) bounded by posts and girts; the plaster lies 34 mm behind the timber."""
    s = lambda *k: key_seed(seed, "xf", *k); K = dict(r=.008, wear=.006, step=.3); w0, w1 = w
    T(b, .0006, L - .0006, -.004, .150, w0, w1, TIMBER, s("sill"), "u", f, checks=2, moss=.08, **K); T(b, .0006, L - .0006, H - .16, H, w0 - .002, w1, TIMBER, s("plate"), "u", f, checks=2, **K)
    for i, x in enumerate(cols): T(b, x - post / 2, x + post / 2, .148, H - .158, w0 + .003, w1 - .002, TIMBER, s("p", i), "v", f, checks=2, **K); [peg(b, P3(f, x + (.022 if k else -.022), z, w1 - .004), f[1][:, 2], s("pg", i, k, z), .011) for k in (0, 1) for z in (.10, H - .11)]
    for e in (0, 1): a, c = ((.0008, .070), (L - .070, L - .0008))[e]; T(b, a, c, .148, H - .158, w0 + .003, w1 - .002, TIMBER, s("e", e), "v", f, checks=1, **K)
    for i, (a, c, v) in enumerate(girts): T(b, a, c, v - .055, v + .055, w0 + .006, w1 - .004, TIMBER, s("g", i), "u", f, checks=1, **K); [peg(b, P3(f, q, v, w1 - .0055), f[1][:, 2], s("gp", i, q), .010) for q in (a - .03, c + .03) if .03 < q < L - .03]
    for i, (p, q, bu) in enumerate(braces): brace(b, f, p, q, bu, w1 - .062, s("b", i), .115, .115, 11)
    us = sorted({.05, L - .05} | {q for h in holes for q in h[:2]})                      # plaster in upright strips round the openings
    for a, c in zip(us[:-1], us[1:]):
        vs = [(.10, H - .10)]
        for h in holes:
            if h[0] < (a + c) / 2 < h[1]: vs = [q for v0, v1 in vs for q in ((v0, h[2]), (h[3], v1)) if q[1] - q[0] > .03]
        for v0, v1 in vs:
            plaster_fill(b, f, [(a, v0), (c, v0), (c, v1), (a, v1)], s("pl", a, v0))
            if inner: O, R = f; g = (O + R @ np.array([0, 0, w0 + .040]), np.stack([-R[:, 0], R[:, 1], -R[:, 2]], 1)); prism(b, ccw([(-a, v0), (-c, v0), (-c, v1), (-a, v1)]), g, .02, PLASTER, s("pi", a, v0), grime=.35)
def clipped_courses(b, f, L, zs, w0, w1, seed, cut, lo=.20, hi=.46, amp=.010, moss=.12, first=True, x0=.001):
    """Courses of field stones over x0..L; cut(z0, z1) returns the list of (u0, u1) that stay free."""
    for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        c = sorted(cut(z0, z1)); us = [x0] + [q for p in c for q in p] + [L - .001]; m = moss * max(0., 1 - max(z0, 0) / 1.2) + .03; wt = max(0., .18 - max(z0, 0) * .15)
        for k in range(0, len(us), 2):
            a, e = us[k], us[k + 1]
            if e - a < .06: continue
            q = (.12 + .16 * (j % 2)) if first and k == 0 and e - a > .8 else None; rough_course(b, f, a, e, z0, z1, w0, w1, key_seed(seed, j, k), lo=min(lo, (e - a) * .9), hi=max(min(hi, e - a), lo), amp=amp, first=q, moss=m, wet=wt)
def basket(b, x0, x1, y0, y1, z, n, seed, mat=BRICK):
    """Bricks on edge in basket weave: n x m cells of three bricks."""
    r = np.random.default_rng(seed); d = (x1 - x0) / n; m = int(round((y1 - y0) / d)); e = (y1 - y0) / m
    for i in range(n):
        for j in range(m):
            for k in range(3):
                g = .0022; q = (x0 + i * d + g, x0 + (i + 1) * d - g, y0 + (j + k / 3) * e + g, y0 + (j + (k + 1) / 3) * e - g) if (i + j) % 2 else (x0 + (i + k / 3) * d + g, x0 + (i + (k + 1) / 3) * d - g, y0 + j * e + g, y0 + (j + 1) * e - g)
                bx(b, FL, *q, -.055, z - r.uniform(.0, .004), mat, key_seed(seed, i, j, k), "u" if (i + j) % 2 else "v", r=.004)
def plinth(b, W, D, seed, holes=((), (), (), ()), KW=.36, stairs=None):
    """Four faces of coursed stone with kerb stones on top, 1.00 m deep. holes per face (front, right, back, left): (u0, u1, course index); stairs = (x0, x1) leaves the front open there."""
    r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); e = .004; zs = [-.150, -.365, -.560, -.785, -1.0]
    bx(b, FL, .27, W - .27, .27, D - .27, -1.0, -.035, GRIT, 3, r=0, grime=1.)
    for k, (O, U, LN) in enumerate((((0, 0, 0), (1, 0, 0), W), ((W, 0, 0), (0, 1, 0), D), ((W, D, 0), (-1, 0, 0), W), ((0, D, 0), (0, -1, 0), D))):
        U = np.array(U, float); f = (np.array(O, float), np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1))
        for j, (z1, z0) in enumerate(zip(zs[:-1], zs[1:])):
            x = e + .264 * (j % 2); end = x + LN - 2 * e - .264; gaps = sorted([(a, c) for a, c, q in holes[k] if q == j] + ([stairs] if stairs and k == 0 else [])); us = [x] + [q for p in gaps for q in p] + [end]
            for m in range(0, len(us), 2):
                x = us[m]
                for i, l_ in enumerate(split_len(us[m + 1] - us[m], .34, .66, r)): bx(b, f, x + .003, x + l_ - .003, z0 + .003, z1 - .003, -.26, -e + r.uniform(-.006, 0), LIME, s("f", k, j, m, i), hewn=True, r=.020, amp=.007, chips=.016, moss=.10 + .12 * (j > 1), wet=.08 + .10 * j, grime=.5); x += l_
        for j, (z1, z0) in enumerate(zip(zs[:-1], zs[1:])):                    # dark backing right behind the joints, open where the holes are
            us = [.05] + [q for p in sorted([(a, c) for a, c, q in holes[k] if q == j] + ([stairs] if stairs and k == 0 else [])) for q in p] + [LN - .05]
            for m in range(0, len(us), 2): bx(b, f, us[m], us[m + 1], z0, z1 + (.10 if j == 0 else 0), -.275, -.045, GRIT, 7 + j, r=0, grime=1.)
        for a, c in ([(e, stairs[0]), (stairs[1], LN - KW)] if stairs and k == 0 else [(e, LN - KW)]):
            x = a
            for i, l_ in enumerate(split_len(c - a, .62, .98, r)): bx(b, f, x + .003, x + l_ - .003, -.147, -.0008 - r.uniform(0, .0015), -KW, -e, LIME, s("k", k, i, a), hewn=True, r=.018, amp=.004, chips=.014, moss=.08, grime=.45); x += l_
def paving(b, x0, x1, y0, y1, seed, lo=(.46, .44), hi=(.62, .92)):
    r = np.random.default_rng(seed); y = y0
    for j, h in enumerate(split_len(y1 - y0, lo[0], hi[0], r)):
        x = x0
        for i, l_ in enumerate(split_len(x1 - x0, lo[1], hi[1], r)): bx(b, FL, x + .004, x + l_ - .004, y + .004, y + h - .004, -.060, -.001 - r.uniform(0, .003), LIME, key_seed(seed, "p", j, i), hewn=True, r=.012, amp=.003, chips=.012, moss=.06, grime=.4); x += l_
        y += h
def wc(L, H=3.): return [("side_start", (0, 0, 0), (-1, 0, 0)), ("side_end", (L, 0, 0), (1, 0, 0)), ("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, H), (0, 0, 1))]
def cut_stone(b, f, a0, a1, e0, e1, z0, z1, w0, w1, seed, mat=LIME, **k):
    """Hewn stone with slanting ends: left edge from a0 (bottom) to a1 (top), right edge from e0 to e1."""
    W0, H0 = (e0 + e1 - a0 - a1) / 2, z1 - z0; q = Buf(); hew(q, (W0, H0, w1 - w0), (0, 0, 0), I3, mat, seed, **{**dict(r=.018, amp=.006, chips=.014, moss=.06, grime=.45), **k}); g = .004
    def D(V): s_, t_ = V[:, 0] / W0 + .5, V[:, 1] / H0 + .5; return np.c_[(1 - s_) * (a0 + g + (a1 - a0) * t_) + s_ * (e0 - g + (e1 - e0) * t_), z0 + .002 + t_ * (H0 - .005), V[:, 2] + (w0 + w1) / 2]
    x0 = q.V[0][:, 0].copy(); q.deform(D); dx = q.V[0][:, 0] - x0 - (q.V[0][:, 0] - x0).mean(); fc = q.F[0]; m = np.ravel(parts._HA) != 0; q.U[0][m, :, 0] += np.where(fc >= 0, dx[fc], 0)[m] / TILE_M[mat]        # the grain of the stone stays level on slanting ends
    q.xform(f[1], f[0]); b.merge(q)
def voussoirs(b, f, cx, cz, ri, ro, a0, a1, n, w0, w1, seed, mat=LIME):
    """Arch stones as tapered blocks in a wall plane."""
    for i in range(n):
        t0, t1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; m = (t0 + t1) / 2; key = i == n // 2 and n % 2; r1 = ro + (.05 if key else 0); O, R = f; e = R @ np.array([math.sin(m), -math.cos(m), 0]); n_ = R @ np.array([math.cos(m), math.sin(m), 0]); q = Buf(); wm = (t1 - t0) * (ri + r1) / 2; hew(q, (wm - .007, r1 - ri, w1 - w0 + (.02 if key else 0)), (0, 0, 0), I3, mat, key_seed(seed, i), r=.014, amp=.005, chips=.014, moss=.08, grime=.45)
        k = (t1 - t0) / wm; rm = (ri + r1) / 2; q.deform(lambda V: np.c_[V[:, 0] * (1 + V[:, 1] / rm), V[:, 1], V[:, 2]]); C = O + R @ np.array([cx + rm * math.cos(m), cz + rm * math.sin(m), (w0 + w1) / 2 + (.01 if key else 0)]); q.xform(np.stack([e, n_, np.cross(e, n_)], 1), C); b.merge(q)

def lattice(b, f, u0, u1, v0, v1, w, seed, d=.115, lw=.030, th=.010, mat=TIMBER):
    """Two layers of diagonal laths clipped to a rectangle."""
    for sg in (1, -1):
        n = np.array([math.sin(math.pi / 4), -sg * math.cos(math.pi / 4)]); q = [float(n @ c) for c in ((u0, v0), (u1, v0), (u0, v1), (u1, v1))]; k = min(q) + d * .5
        while k < max(q) - .01:
            p = np.array([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], float); p = clip_poly(p, n, k + lw / 2); p = None if p is None else clip_poly(p, -n, -(k - lw / 2))
            if p is not None and len(p) > 2 and poly_area(ccw(p)) > 4e-4: prism(b, ccw(p), mv(f, w=w + (th if sg > 0 else 0)), th, mat, key_seed(seed, sg, round(k, 3)), -math.atan2(sg, 1), grime=.5)
            k += d
def diag_boards(b, f, poly, seed, ang, lo=.14, hi=.19, w=0., t=.022, mat=TIMBER, gap=.0022, nails=True):
    """Boards at an angle, cut to a convex outline."""
    r = np.random.default_rng(seed); d = np.array([math.cos(ang), math.sin(ang)]); n = np.array([-d[1], d[0]]); P = np.asarray(poly, float); q = P @ n; k = q.min(); N = f[1][:, 2]
    for i, l_ in enumerate(split_len(q.max() - q.min(), lo, hi, r)):
        p = clip_poly(P, n, k + l_ - gap / 2); p = None if p is None else clip_poly(p, -n, -(k + gap / 2)); k += l_
        if p is None or len(p) < 3 or poly_area(ccw(p)) < 6e-4: continue
        prism(b, ccw(p), mv(f, w=w - r.uniform(0, .0015)), t, mat, key_seed(seed, i), -ang, grime=.45 * r.uniform(.6, 1.4))
        if nails:
            m = (k - l_ / 2); a = p @ d
            for e in (a.min() + .06, a.max() - .06): c = d * e + n * m; nail(b, P3(f, c[0], c[1], w - .0012), N, .006, key_seed(seed, "n", i, e))
def slat_leaf(b, f, w_, h_, seed, mat=P_SAGE, t=.034, st=.055, slat=.052, tilt=.62, mid=True):
    """Louvred shutter leaf: frame with slanted slats; lower left corner at (0, 0), front face at w = 0."""
    s = lambda *k: key_seed(seed, "lv", *k)
    for u0, u1 in ((0, st), (w_ - st, w_)): T(b, u0, u1, 0, h_, -t, 0, mat, s("s", u0), "v", f, r=.004, wear=.003)
    rl = [(0, .075), (h_ - .060, h_)] + ([(h_ * .5 - .028, h_ * .5 + .028)] if mid else [])
    for v0, v1 in rl: T(b, st - .003, w_ - st + .003, v0, v1, -t + .002, -.0015, mat, s("r", v0), "u", f, r=.004, wear=.003)
    q = sorted(rl); R = f[1] @ np.stack([(1., 0, 0), (0, math.cos(tilt), -math.sin(tilt)), (0, math.sin(tilt), math.cos(tilt))], 1)
    for (a0, a1), (c0, c1) in zip(q[:-1], q[1:]):
        n = max(1, int(round((c0 - a1) / slat)))
        for k in range(n): v = a1 + (c0 - a1) * (k + .5) / n; tim(b, (w_ - 2 * st + .010, .050, .0075), P3(f, w_ / 2, v, -t / 2), R, mat, s("l", k, a1), r=.002, wear=.001, checks=0)
def hand_rail_iron(b, P, seed, r=.021, posts=(), foot=0.): tube(b, np.array(P, float), r, GIRON, 12, seed, grime=.45)
# copper gutter, same section as the rainwater set of Batch_020
GR = .065
def gprof(r=GR, t=.0045, bead=True):
    a = np.linspace(math.pi, 2 * math.pi, 9); out = [(r * math.cos(q), r * math.sin(q)) for q in a]; inn = [((r - t) * math.cos(q), (r - t) * math.sin(q)) for q in a][::-1]
    if bead: out = out[:-1] + [(r, -.006), (r + .012, -.004), (r + .015, .006), (r + .007, .015), (r - .004, .010)]; inn = inn[1:]
    return np.array(out + inn)
def gbracket(b, p, d, seed, w=.024):
    """Forged bracket under the gutter with a tail nailed to the fascia behind it. d = running direction, outside on its right."""
    p, d = np.asarray(p, float), unit(d); rt = np.array([d[1], -d[0], 0.]); a = np.linspace(math.pi, 2 * math.pi + .25, 9); q = GR + .0045; pts = np.array([p + rt * q * math.cos(t) + (0, 0, q * math.sin(t)) for t in a]); sweep(b, pts, w, .005, d, IRON, seed, .7); back = p - rt * q; sweep(b, [back + (0, 0, -.105), back + (0, 0, -.02), back + (0, 0, .018)], w, .005, d, IRON, seed + 1, .7); [nail(b, back + (0, 0, z) + rt * .002, rt, .006, seed + k) for k, z in enumerate((-.085, -.060))]
def gcollar(b, p0, p1, seed): extr(b, [p0, p1], gprof(GR + .005, .006), COPPER_DARK, seed, .75, shade=.2)
