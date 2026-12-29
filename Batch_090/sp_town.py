"""Loose hillside town for the distance: short rows of houses along winding lanes, trees, terrace walls and stairs between them."""
from sp_cards import *
from ft_base import Quads, house, GLOW as FGLOW
WALLS = ("cream", "lime", "lime", "grey", "cream", "lime", "rose", "lime"); ROOFS = ("clay", "clay", "slate", "clay", "slate", "clay", "clay")
TOWNMIX = (("oak", .34, (6.5, 9.5)), ("young", .20, (6., 9.)), ("spread", .16, (5., 7.)), ("pale", .08, (6., 9.)), ("cypress", .10, (7., 10.)), ("shrub", .12, (2.2, 3.6)))
def sg(x): return 1 if x > 0 else -1
class Lanes:
    """Ground with one lane per level: flat lane and house plots, a planted bank and a terrace wall below the next lane."""
    def __init__(s, W, ys, lv, top, depth, seed, wave=3.2, front=4.4, back=9.6, wall=2.3, fade=.80, foot=-4., quay=0.):
        s.W, s.ys, s.lv, s.top, s.D, s.seed, s.wave, s.front, s.back, s.wall, s.fade, s.foot, s.quay = W, ys, lv, top, depth, seed, wave, front, back, wall, fade, foot, quay
    def w(s, k, x): x = np.asarray(x, float); return s.wave * noise(x, 0 * x + 9. * k, .021, s.seed + 1) * (0. if k == 0 else 1.)
    def y(s, k, x): return s.ys[k] + s.w(k, x)
    def e(s, x): return sstep(1., s.fade, np.abs(np.asarray(x, float)) / (s.W / 2))
    def z(s, k, x): x = np.asarray(x, float); return s.lv[k] * s.e(x) - 2.2 * (1 - s.e(x)) + (0 if k == 0 else 1.) * 1.1 * noise(x, 0 * x + 5. * k, .013, s.seed + 2) * s.e(x)
    def column(s, x):
        P = [(-9., s.foot) if not s.quay else (s.y(0, x) - s.front + .30, -s.quay - .8), (s.y(0, x) - s.front, s.z(0, x) - .02)]; n = len(s.ys)
        for k in range(n):
            y, z = float(s.y(k, x)), float(s.z(k, x)); P += [(y - s.front + .03, z), (y - .4, z), (y + 4., z + .1), (y + s.back, z + .25)]
            if k < n - 1:
                y1, z1 = float(s.y(k + 1, x)) - s.front, float(s.z(k + 1, x)); zb = max(z + .4, z1 - s.wall * float(s.e(x))); y0 = y + s.back
                for t in (.22, .48, .75): P.append((y0 + (y1 - y0) * t, z + .25 + (zb - z - .25) * (t ** 1.15) + .35 * float(noise(x, y0 + t * 9, .15, s.seed + 4))))
                P.append((y1, zb))
        y0, z0 = P[-1]; zt = s.top * float(s.e(x)) * (1 + .16 * float(noise(x, 0., .018, s.seed + 5))) - 2.2 * (1 - float(s.e(x)))
        for t in (.08, .18, .30, .43, .57, .72, .88, 1.): P.append((y0 + (s.D - y0) * t, z0 + (zt - z0) * math.sin(t * math.pi / 2) + (1.7 * float(noise(x, y0 + 60 * t, .07, s.seed + 6)) if t < 1 else 0)))
        return A(P)
    def build(s, b, nx):
        s.xs = np.linspace(-s.W / 2, s.W / 2, nx); s.G = np.stack([s.column(x) for x in s.xs]); X = np.repeat(s.xs[:, None], s.G.shape[1], 1); ft.ground(b, X, s.G[..., 0], s.G[..., 1], tint=.5, moss=.75); return s
    def at(s, x, y):
        i = min(max((x + s.W / 2) / s.W * (len(s.xs) - 1), 0), len(s.xs) - 1.001); j = int(i); f = i - j; return (1 - f) * np.interp(y, *s.G[j].T) + f * np.interp(y, *s.G[j + 1].T)
def strip(q, P0, P1, row, u, v=(0., 1.), tint=.4, grime=.35): L = float(np.linalg.norm(A(P1[0]) - A(P0[0]))); q.quad([P0[0], P1[0], P1[1], P0[1]], row, u, u + L, *v, tint, grime); return u + L
def village(seed, W, ys, lv, top, depth, gap=(4., 12.), runs=(1, 4), nx=None, quay=0., stairs=(), wide=(2, 5), fl=(2, 4), fade=.80, bank=5.2, cypress=6, **k):
    b, q, g = PBuf(), Quads(), np.random.default_rng(seed); s = Lanes(W, ys, lv, top, depth, seed % 97, fade=fade, foot=-6., quay=quay, **k).build(b, nx or int(W / 2.6)); n = len(ys); taken, free = [], []; xf = W / 2 * (fade + .05)
    for m in range(n):                                                                                   # houses
        x = -xf + g.uniform(0, 7); last = (0, "", "")
        while x < xf - 7:
            stair = [a for a in stairs if a[0] == m and a[1] - 8 < x < a[1] + 2.6]
            if stair: x = stair[0][1] + 2.8; continue
            x_ = x; nxt = min([a[1] - 2.2 for a in stairs if a[0] == m and a[1] > x] + [xf]); cnt = int(g.integers(*runs))
            for i in range(cnt):
                nb = int(g.integers(*wide)); w = 3. * nb
                if x + w > nxt: break
                xc = x + w / 2; yaw = math.degrees(math.atan((s.y(m, xc + 3) - s.y(m, xc - 3)) / 6)); dep = g.uniform(6.8, 8.4)
                while True:
                    wa, ro, f_ = WALLS[int(g.integers(8))], ROOFS[int(g.integers(7))], int(g.integers(*fl)) + (g.random() < .22)
                    if f_ != last[0] or (wa != last[1] and ro != last[2]): break
                last = (f_, wa, ro); p = (xc, float(s.y(m, xc)) + g.uniform(.1, 1.6), float(s.z(m, xc)) + .05); hip = nb > 2 and g.random() < .30
                house(q, p, yaw + g.uniform(-2.5, 2.5) * (cnt == 1), nb, dep, f_, wa, ro, key_seed(seed, m, x_, i), drop=2.6, chim=1 + int(g.random() < .5), lit=.13, bal=.35, awn=.25 if m == 0 else .06, dorm=int(g.random() < .25) * (nb - 1), side=(int(g.random() < .6), int(g.random() < .6)), hip=hip, pitch=.38 + .2 * g.random(), shop=m == 0 or g.random() < .3)
                taken.append((xc, p[1] + dep / 2, w / 2 + .9, dep / 2 + 1.2)); x += w * math.cos(math.radians(yaw)) + .04
            d = g.uniform(*gap); free.append((m, x, min(x + d, xf))); x += d
    q.at((0, 0, 0)); xs = np.arange(-xf - 6, xf + 6.1, 3.)
    for m in range(n):                                                                                   # lanes and terrace walls
        u = 0.
        for a, c in zip(xs[:-1], xs[1:]):
            ya, yc, za, zc = float(s.y(m, a)), float(s.y(m, c)), float(s.z(m, a)), float(s.z(m, c))
            for i in range(3): t0, t1 = (-s.front + .2 + 1.4 * i for i in (i, i + 1)); strip(q, ((a, ya + t0, za + .07), (a, ya + t1, za + .07)), ((c, yc + t0, zc + .07), (c, yc + t1, zc + .07)), "p_lime", u + 7.3 * i, tint=.35 + .08 * (i % 2), grime=.6)
            h = s.wall if m else quay
            if h and (m == 0 or s.e(a) * s.e(c) > .5):
                fa, fc = ya - s.front, yc - s.front; nn = max(1, round(h / 1.1)); [strip(q, ((a, fa, za - h + h * i / nn - (.6 if i == 0 else 0)), (a, fa, za - h + h * (i + 1) / nn)), ((c, fc, zc - h + h * i / nn - (.6 if i == 0 else 0)), (c, fc, zc - h + h * (i + 1) / nn)), "p_lime", u + 5.1 * i, tint=.42, grime=.7 if i == 0 else .4) for i in range(nn)]
                H = .95 if m else .30; cut = [z for z in stairs if z[0] == m - 1 and a < z[1] + 1.4 and c > z[1] - 1.4]
                if not cut:
                    strip(q, ((a, fa, za), (a, fa, za + H)), ((c, fc, zc), (c, fc, zc + H)), "p_lime", u + 3, tint=.5); strip(q, ((a, fa, za + H), (a, fa + .42, za + H)), ((c, fc, zc + H), (c, fc + .42, zc + H)), "p_lime", u + 9, tint=.75); strip(q, ((c, fc + .42, zc), (c, fc + .42, zc + H)), ((a, fa + .42, za), (a, fa + .42, za + H)), "p_lime", u + 1, tint=.45)
            u += math.hypot(c - a, yc - ya)
    for m, x in stairs:                                                                                  # stairs from lane to lane
        y0, y1, z0, z1 = float(s.y(m, x)) + .5, float(s.y(m + 1, x)) - s.front + .5, float(s.z(m, x)), float(s.z(m + 1, x)); ns = 16; r = 1.25
        for i in range(ns):
            a, c, t = y0 + (y1 - y0) * i / ns, y0 + (y1 - y0) * (i + 1) / ns, z0 + (z1 - z0) * (i + 1) / ns; tb = t - (z1 - z0) / ns; q.quad([(x - r, a, tb), (x + r, a, tb), (x + r, a, t), (x - r, a, t)], "p_lime", i * 3.1, i * 3.1 + 2 * r, 0, .5, .35, .5); q.quad([(x - r, a, t), (x + r, a, t), (x + r, c, t), (x - r, c, t)], "p_lime", i * 2.3, i * 2.3 + 2 * r, 0, .8, .62, .4)
            for e in (-1, 1):
                X = x + e * r; P = [(X, c, max(tb - 2.6, z0 - .6)), (X, a, max(tb - 2.6, z0 - .6)), (X, a, t + .75), (X, c, t + .75)]; q.quad(P if e < 0 else [P[1], P[0], P[3], P[2]], "p_lime", i * 1.1, (i + 1) * 1.1, 0, 1, .45, .4); Xi = X - e * .3; P = [(Xi, a, tb), (Xi, c, tb), (Xi, c, t + .75), (Xi, a, t + .75)]; q.quad(P if e < 0 else [P[1], P[0], P[3], P[2]], "p_lime", i * 1.1, (i + 1) * 1.1, 0, 1, .4, .4)
                lo, hi = sorted((X, Xi)); q.quad([(lo, a, t + .75), (hi, a, t + .75), (hi, c, t + .75), (lo, c, t + .75)], "p_lime", i * 1.1, i * 1.1 + .3, 0, .3, .7, .3)
        taken.append((x, (y0 + y1) / 2, r + 1., (y1 - y0) / 2 + .5))
    for m, a, c in free:                                                                                 # vegetable beds in some gaps
        if c - a > 6.5 and g.random() < .55:
            for i in range(4):
                xm = (a + c) / 2; y = float(s.y(m, xm)) + 2.2 + 1.35 * i; z = max(s.at(a + 1., y), s.at(c - 1., y)); q.box(a + .8, c - .8, y, y + .55, z - .2, z + .42, "green", .15 + .14 * (i % 3), .2)
            taken.append(((a + c) / 2, float(s.y(m, (a + c) / 2)) + 4.4, (c - a) / 2 - .5, 3.))
    q.out(b)
    def ok(x, y):
        r = np.abs(x) < W / 2 - 5
        for cx, cy, w, d in taken: r &= ~((np.abs(x - cx) < w + .6) & (np.abs(y - cy) < d + .6))
        for m in range(n): d = y - s.y(m, x); r &= ~((d > -s.front - .9) & (d < .6)); r &= (m > 0) | (d > -s.front - .9)
        return r
    P = scatter(g, lambda x, y: ok(x, y) & (y < ys[-1] + 12), (-W / 2 + 4, W / 2 - 4, -6., ys[-1] + 12), bank, bank * 1.5); k_, H = pick(g, len(P), TOWNMIX); front = A([min([y - s.y(m, x) for m in range(n) if y > s.y(m, x) - 6] + [99]) for x, y in P]); bankd = A([min([s.y(m, x) - s.front - y for m in range(n) if s.y(m, x) - s.front > y] + [99]) for x, y in P]); H = H * np.where(bankd < 5., .62, 1.)          # low growth right below a lane: the houses stay in view
    T = scatter(g, lambda x, y: ok(x, y) & (y > ys[-1] + 12) & (noise(x, y, .030, s.seed + 9) > -.16 - .3 * (y > depth - 14)), (-W / 2 + 4, W / 2 - 4, ys[-1] + 12, depth - 2), 4.6, 7.); k2, H2 = pick(g, len(T)); Q = np.concatenate([P, T]); K = list(k_) + list(k2); HH = np.concatenate([H, H2 * .82]); cards(b, np.c_[Q, [s.at(x, y) - .25 for x, y in Q]], K, HH, g.uniform(0, 6.28, len(Q)), .26 + .42 * g.random(len(Q)))
    return b, len([1 for t in taken]), len(Q), s
TEXT = "Backdrop only, not enterable: keep it at least 80 m from the player. "
def hillside(seed):
    b, h, t, s = village(seed, 176., (8., 29., 50., 71.), (0., 8.2, 16.6, 24.6), 43., 124., stairs=((0, -31.), (1, 6.), (2, -14.), (0, 44.), (2, 41.)))
    return res(b, (), pivot="middle of the front, on the lowest lane (z = 0); the hill rises towards +Y", connections=[("lane", (0, 8. - 4.4, 0), (0, -1, 0))], view=dict(az=-95, pitch=9, fill=.96, ring=False), close=dict(at=(-14, 30, 14), dist=74, az=-94, pitch=5),
        notes=f"Loose hillside town, 176 x 124 m, 43 m high: single houses and short rows along four winding lanes, terrace walls, stairs, vegetable beds and {t} trees made of crossed cards, wood and meadow above. The ends run out into the slope, so it can stand between wooded hills (ORRA-1140). For a closed town front use the ORRA-1010 hillside blocks. " + TEXT)
def shore(seed):
    b, h, t, s = village(seed, 200., (7., 24., 41.), (0., 3.4, 7.6), 17., 74., gap=(2.4, 7.5), runs=(2, 5), quay=4.4, stairs=((0, -12.), (1, 34.), (0, 52.)), front=5.2, back=8.4, wall=1.5, fade=.86, bank=4.6, wave=2.2)
    return res(b, (), pivot="middle of the front lane at quay level (z = 0); the quay wall goes down 4.4 m; the ground rises towards +Y", connections=[("quay", (0, 7. - 5.2, 0), (0, -1, 0))], view=dict(az=-95, pitch=7, fill=.96, ring=False), close=dict(at=(10, 14, 6), dist=62, az=-94, pitch=4),
        notes=f"Low town along the water, 200 x 74 m, 17 m high, three lanes behind a quay wall with {t} trees between the houses. For the coast behind the farm and the airfield; wooded hills (ORRA-1140) close it at the back and at both ends. " + TEXT)
def flat(seed):
    b, h, t, s = village(seed, 190., (8., 25., 42., 59., 76.), (0., .7, 1.5, 2.2, 2.8), 3.4, 92., gap=(2.5, 9.), runs=(2, 5), wall=0., fade=.88, bank=5.6, wave=2.6)
    return res(b, (), pivot="middle of the front, on the first lane (z = 0)", connections=[("lane", (0, 8. - 4.4, 0), (0, -1, 0))], view=dict(az=-95, pitch=14, fill=.96, ring=False), close=dict(at=(10, 20, 5), dist=66, az=-94, pitch=9),
        notes=f"Flat quarter of the town, 190 x 92 m, five lanes on almost level ground with {t} trees between the houses; roofs stay below 16 m. For views from above, with the sea behind it: airfield, bell tower, hilltops. " + TEXT)
