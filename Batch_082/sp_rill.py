"""Garden stream between a stone kerb and mossy boulders, laid along the flag path ORRA-0102: a straight piece of 2 m and the inside of the bend CurveR4_22.
Both are worked out straight; the curved one is then bent like the path. Section across the path (y from its middle line): kerb 1.00 to 1.27, water to 1.86, bank of boulders to 2.55."""
from water_base import *
from water_base import RSTONE, RPEB, MOSS, WSURF, FOAM, pfield, n2, pn, rock, rings, stone_box, moss_tufts, wetline, wres
from orra_core import LIME, courses, key_seed, sstep, Buf
import numpy as np, math
A = np.array; WL, ZB = -.115, -.30; R_, PHI = 4., math.pi / 8; ARC = R_ * PHI; K0, K1, W1, B1 = 1.0, 1.27, 1.86, 2.55
def bend(V): f = V[:, 0] / R_; q = R_ - V[:, 1]; return np.stack([np.sin(f) * q, R_ - np.cos(f) * q, V[:, 2]], 1)
def bed(L, seed=7401):
    """Height of the stream bed and its bank; equal at both ends of every piece."""
    def z(x, y):
        x, y = np.broadcast_arrays(A(x, float), A(y, float)); n = pn(x, y, L, 3., seed, 3); m = pn(x, y, L, 9., seed + 1, 2)
        return ZB + .022 * n + .010 * m + (.34 + .05 * n) * sstep(1.72, 2.06, y + .05 * m) + .05 * sstep(2.05, 2.30, y) - .12 * sstep(2.36, B1, y)
    return z
def stream(curved):
    L = ARC if curved else 2.0
    def fn(seed):
        b, g, z = Buf(), np.random.default_rng(seed), bed(L); s = lambda *k: key_seed(seed, *k); mp = (lambda x, y: (*bend(A([[x, y, 0.]]))[0][:2], x / R_)) if curved else (lambda x, y: (x, y, 0.)); sx = lambda y: (R_ - y) / R_ if curved else 1.; q = Buf()
        for x0, x1, _, _, sid in courses(L, [.3], .36 if curved else .34, .62 if curved else .55, s("k"), 0, 0, False, 0.):                  # kerb of rough dressed stones, a little uneven in height and line
            h = np.random.default_rng(key_seed(seed, "kh", sid)); stone_box(q, x0, x1, K0 + .006 + h.uniform(0, .008), K1 + h.uniform(-.014, .012), -.40, .125 + h.uniform(-.014, .012), s("ks", sid), r=.026, step=.045, amp=.008, chips=.02, moss=.30, grime=.45)
        x = np.linspace(0, L, int(L / .035) + 1)[:, None]; y = np.linspace(K1 - .05, B1, 45)[None]; X, Y = np.broadcast_arrays(x, y); Z = z(X, Y); bank = sstep(1.86, 2.02, Y); e = np.concatenate([bank[:-1, :-1].ravel()]) > .5
        pfield(q, X, Y, Z, np.stack([.55 - .42 * bank, .12 + .6 * bank * np.clip(.5 + 1.2 * pn(X, Y, L, 5., 7410, 2), 0, 1), .62 + 0 * X, .5 + 0 * X], -1), [RPEB, "M_BM_EarthPacked"], e.astype(int), UV=np.stack([X, Y], -1)); b.merge(q.deform(bend) if curved else q)
        r_ = lambda lo, hi: g.uniform(lo, hi); ob = []; keep = lambda x, r, y: r / sx(y) < x < L - r / sx(y)
        for i in range(int(70 * L / 2)):                                   # stones on the bed
            r = r_(.016, .050); y = r_(K1 + r, 1.80); x = r_(0, L)
            if keep(x, r * 1.05, y): px, py, w = mp(x, y); rock(b, px, py, float(z(x, y)), r, s("p", i), heading=w, wet=.9, moss=.1)
        for i, (u, y, r) in enumerate(((.22, 1.40, .085), (.48, 1.66, .110), (.36, 1.74, .062), (.62, 1.36, .070), (.80, 1.68, .095), (.92, 1.40, .066)) if not curved else ((.28, 1.38, .080), (.52, 1.70, .070), (.74, 1.48, .100))):
            x = u * L; px, py, w = mp(x, y); t = rock(b, px, py, float(z(x, y)) + .03, r * r_(.95, 1.1), s("m", i), LIME if i % 2 else RSTONE, w, flat=(.85, 1.0), sink=.18, wet=.45, moss=.45); ob.append((x, y, t[2], r / sx(y) ** .5))
        row = [(1.955, .15, .24), (2.31, .12, .20)]; n = 0                       # boulders of the bank in two loose rows
        for y0, lo, hi in row:
            x = .02
            while True:
                r = r_(lo, hi) * (.80 if curved else 1.); w_ = r / sx(y0); x += w_ * r_(1., 1.1); y = y0 + r_(-.04, .05)
                if x + w_ * 1.02 > L: break
                px, py, w = mp(x, y); rock(b, px, py, float(z(x, y)), r, s("b", n), (LIME, RSTONE, LIME)[n % 3], w + r_(-.3, .3), flat=(.62, .95), sink=.26, wet=.10, moss=.62, facet=.40); n += 1; x += w_ * .92
        moss_tufts(b, int(26 * L / 2), s("t"), (.08, L - .08, 1.92, 2.45), z, .035, .085, mp=mp)
        x = np.linspace(0, L, int(L / .016) + 1)[:, None]; y = np.linspace(K1 - .012, 1.98, 47)[None]; X, Y = np.broadcast_arrays(x, y); a, c = pn(X, Y * 1.6, L, 2.2, 7420, 3), pn(X, Y * 1.4, L, 6.5, 7421, 2); w = win(X, L, .25); c_ = np.abs((Y - 1.56) / .30)
        streak = np.sin(2 * np.pi * 5 * X / L + 7 * a + 4 * c_) * np.exp(-c_); Zw = WL + .0085 * a + .0045 * c + .0040 * streak; fo = np.zeros(X.shape)
        for x_, y_, top, r in ob: d = np.hypot((X - x_) * sx(y_), Y - y_) / r; Zw = Zw + .014 * np.exp(-((d - 1.05) / .30) ** 2) * (X > x_) - .012 * np.exp(-((d - 1.4) / .5) ** 2) * (X < x_)
        fo = np.clip(rings(X, Y, ob, WL, (-1., 0.)) * 1.25 + .95 * sstep(.02, .42, a + .30 * streak + .5 * c) + .35 * sstep(.92, 1.05, c_) * np.clip(.4 + c, 0, 1), 0, .92); C = np.stack([np.clip((Zw - z(X, Y)) / .45, 0, 1), fo, .7 + 0 * X, .5 + 0 * X], -1); q = Buf(); pfield(q, X, Y, Zw, C, [WSURF], UV=np.stack([X, Y], -1), keep=Zw - z(X, Y) > -.03); b.merge(q.deform(bend) if curved else q)
        stat = [(0, 0, 0), (L, 0, 0)] if not curved else [(*bend(A([[t, 0., 0.]]))[0][:2], t / R_) for t in (0, L / 2, L)]
        end = (L, 0., 0.) if not curved else tuple(np.round(bend(A([[L, 0., 0.]]))[0], 4)); dn = (1, 0, 0) if not curved else (round(math.cos(PHI), 5), round(math.sin(PHI), 5), 0); at = tuple(mp(L / 2, 1.6)[:2])
        return wres(b, "middle line of the path beside it: start edge of the flag path, z = 0 at its walking surface; water flows from the end to the start (-X)", WL, [("start", (0, 0, 0), (-1, 0, 0)), ("end", end, dn)],
            ("Inside of the path bend ORRA-0102_FlagPath_CurveR4_22: put it at the same place with the same yaw. " if curved else "Two metres of garden stream for the left side of a straight 2 m flag path. ") + "Kerb of rough stones 0.27 m wide and 0.12 m above the path, shallow quick water with stones, bank of mossy boulders. Straight and curved pieces join in any order; the bed and the water are equal at every end. The water comes towards you when you walk out along the path.",
            hulls=yz_hulls([[(K0, -.40), (K0, .12), (K1, .12), (K1, -.40)], [(K1, -.42), (K1, ZB), (1.8, ZB), (1.8, -.42)], [(1.8, -.42), (1.8, ZB), (2.02, .06), (2.45, .14), (B1, -.05), (B1, -.42)]], stat), module=None if curved else (2, 0, 0), bed_z=ZB, view=dict(az=-118, eye=1.3, lens=40, ring=False, refs=False), close=dict(at=(*at, -.05), dist=1.5, pitch=30, az=-120))
    return fn
straight, curve = stream(False), stream(True)
