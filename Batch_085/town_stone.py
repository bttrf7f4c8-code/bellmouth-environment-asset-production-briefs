"""Old town walling after the street picture: squared stone laid block by block with dark open joints, corner stones that turn the corner, brick mends,
stone balconies with iron rails. Used by building_generator.py as wall style "blocks" (Batch_085)."""
import math
import numpy as np
import orra_core as core
import civ_iron                                                 # registers the green iron paint
from orra_arch_materials import *
from orra_arch_materials import tint_instance
from orra_core import key_seed, noise3, fbm3, poly_area, clip_poly, inset_poly, split_len, TILE_M

# ---------------------------------------------------------------- textures
def tex_townstone(out, n=2048):
    """Old house stone, 2 m: warm grey limestone, hammer-dressed, with soot crust, iron stains and rain-washed patches wide enough that every block cut from it looks different."""
    s = capture(core.tex_limestone, n); lum = s["rgb"].mean(-1); lum = (lum - lum.mean()) / (lum.std() + 1e-6); lo, mid, hi, fine = fbm(n, 5, 5, 5, 8501), fbm(n, 18, 18, 5, 8502, .58), fbm(n, 60, 60, 4, 8503, .6), fbm(n, 220, 220, 2, 8504)
    F1, _, I = worley(n, 70, 8505); F1 = warp(F1, hi * .004, mid * .004); peck = sstep(.55, .10, F1) * (I > .35); t = np.clip(.46 + .17 * lum + .20 * lo + .12 * mid, 0, 1)
    rgb = ramp(t, [(0, (.330, .306, .272)), (.35, (.492, .462, .412)), (.65, (.622, .588, .528)), (1, (.760, .728, .664))]); O = np.ones((n, n, 3), np.float32)
    rgb = mix(rgb, col(.600, .490, .372) * O, .30 * sstep(.06, .46, fbm(n, 4, 4, 5, 8506)))                      # iron
    rgb = mix(rgb, col(.300, .284, .262) * O, .50 * sstep(.05, .42, fbm(n, 5, 4, 6, 8507, .58) + .14 * hi))       # soot crust
    rgb = mix(rgb, col(.745, .720, .662) * O, .36 * sstep(.14, .46, fbm(n, 6, 6, 6, 8508, .6)))                  # washed by the rain
    rgb = mix(rgb, col(.470, .478, .392) * O, .28 * sstep(.20, .46, fbm(n, 8, 8, 6, 8509, .62) + .10 * hi))      # lichen film
    rgb *= (1 + .10 * fine)[..., None]; rgb = mix(rgb, col(.235, .218, .192) * O, .40 * np.clip(peck * .55 + sstep(-.05, -.6, mid + .4 * hi) * .6, 0, 1))
    core.finish(out, "TownStone", 2.0, rgb * .86, s["H"] * .8 + 1.6 * mid + 1.3 * hi - 1.5 * peck, .84 + .08 * mid - .05 * lo)

def tex_townmasonry(out, n=2048, size=4.0):
    """The same stone as a finished wall, 4 m: squared blocks in uneven courses, dark recessed joints, a few brick-red replacements."""
    src = capture(tex_townstone, 1024); src["H"] = src["H"] * .8; src["rgb"] = src["rgb"][::1, ::1]; S = n / size; r = np.random.default_rng(8511); hs = split_len(size, .19, .33, r); zs = np.r_[0, np.cumsum(hs)]; zs[-1] = size; polys = []
    for k in range(len(hs)):
        ls = split_len(size, .28, .66, r); xs = r.uniform(0, .3) + np.r_[0, np.cumsum(ls)]; of = r.uniform(-.012, .012, len(ls) + 1); of[-1] = of[0]
        for i in range(len(ls)): a, c = xs[i], xs[i + 1]; polys.append(np.array([(a, zs[k]), (c, zs[k]), (c + of[i + 1], zs[k + 1]), (a + of[i], zs[k + 1])]) * S)
    def tint(q):
        v = q.uniform(.86, 1.12); return np.array([1.08, .80, .68], np.float32) * v if q.random() < .035 else np.array([1 + q.uniform(-.02, .05), 1, 1 - q.uniform(-.02, .07)], np.float32) * v
    rgb, H, mk = stamp_units(n, polys, 15., .020 * S, .040 * S, 8512, src, tint); mid, fine = fbm(n, 30, 30, 5, 8513), fbm(n, 300, 300, 2, 8514); mh = 1.0 + mid * 2.4 + fine
    mort = ramp(np.clip(.5 + .5 * mid + .4 * fine, 0, 1), [(0, (.235, .216, .188)), (1, (.455, .420, .362))]); H = np.where(mk > 0, np.maximum(H, mh - 1), mh); rgb = mix(mort, rgb, np.clip(mk, 0, 1))
    edge = np.clip((blur(H, 8) - H) / 5, 0, 1); rgb = mix(rgb, col(.150, .138, .118), edge * .62); st = sstep(.10, .5, warp(fbm(n, 14, 2, 5, 8515), mid * .01, 0 * mid)); rgb = mix(rgb, col(.200, .188, .170), .34 * st)           # rain streaks
    finish(out, "TownMasonry", size, rgb[::-1], H[::-1], (.87 + .06 * mid)[::-1], ao_k=.8, ao_px=(3, 10, 24))

def tex_wornslab(out, n=2048):
    """Street slabs worn by feet and carts, 2 m: smooth crowns with a dull shine, dark dirt left in the hollows, fine scratches."""
    lo, mid, hi, fine = fbm(n, 4, 4, 5, 8521), fbm(n, 15, 15, 5, 8522, .56), fbm(n, 52, 52, 4, 8523, .6), fbm(n, 230, 230, 2, 8524); sc = 1 - np.abs(warp(fbm(n, 60, 7, 4, 8525, .5), mid * .02, lo * .02)); scr = sstep(.985, .999, sc) * sstep(0, .3, fbm(n, 6, 6, 3, 8526)); F1, _, I = worley(n, 85, 8527); pit = sstep(.42, .10, warp(F1, hi * .005, mid * .005)) * (I > .66)
    hol = sstep(.02, -.42, mid + .35 * hi); H = lo * 1.8 + mid * 1.5 + hi * .45 + fine * .10 - pit * 1.1 - scr * .3; t = np.clip(.5 + .34 * lo + .26 * mid + .10 * hi, 0, 1); O = np.ones((n, n, 3), np.float32)
    rgb = ramp(t, [(0, (.252, .240, .226)), (.4, (.362, .348, .328)), (.75, (.470, .452, .424)), (1, (.575, .555, .520))]); rgb = mix(rgb, col(.410, .345, .268) * O, .20 * sstep(.10, .5, fbm(n, 5, 5, 5, 8528))); rgb = mix(rgb, col(.300, .312, .322) * O, .40 * sstep(.08, .5, fbm(n, 4, 4, 4, 8529)))
    dirt = np.clip(.62 * hol + .7 * pit + .3 * scr, 0, 1); rgb = mix(rgb, col(.150, .135, .115) * O, .60 * dirt) * (1 + .07 * fine)[..., None]
    finish(out, "WornSlab", 2.0, rgb, H, .47 + .10 * mid + .30 * dirt + .05 * hi)

TOWN = core.register_material("M_BM_TownStone", 2., tex_townstone); TOWNWALL = core.register_material("M_BM_TownMasonry", 4., tex_townmasonry); SLAB = core.register_material("M_BM_WornSlab", 2., tex_wornslab)
OLDMORTAR = tint_instance(PLASTER, "OldMortar", (.40, .345, .275), False)
P_TEAL = tint_instance(PAINT, "TownTeal", (.050, .150, .145), True)
BLACK = tint_instance("M_BM_IronPaintGreen", "Black", (.52, .40, .42), False)

# ---------------------------------------------------------------- block walling
from orra_arch_parts import *
import orra_arch_parts as AP
STYLES["blocks"] = (OLDMORTAR, .30, .010)
JD = .026                                                       # depth of the open joints
def _outline(p, r, seed, cut=(.012, .034)):
    """Polygon with knocked-off corners and slightly bent edges."""
    g = np.random.default_rng(seed); n = len(p); o = []
    for i in range(n):
        a, q, c = p[i - 1], p[i], p[(i + 1) % n]; la, lc = np.linalg.norm(a - q), np.linalg.norm(c - q); k = g.uniform(*cut)
        o += [q + (a - q) / max(la, 1e-6) * min(k, .3 * la), q + (c - q) / max(lc, 1e-6) * min(g.uniform(*cut), .3 * lc)]
        if lc > .20: m = (q + c) / 2; d = (c - q) / lc; o.append(m + np.array([d[1], -d[0]]) * g.uniform(-.007, .002))
    return np.array(o)
def pillow(b, p, fr, w0, seed, cfn, mat=TOWN, rr=.020, dome=.008, deep=JD, tilt=.02):
    """One dressed block seen from the front: joint side, rounded shoulder, slightly crowned face. About 50 triangles."""
    g = np.random.default_rng(seed); q = _outline(p, rr, seed); n = len(q); c = q.mean(0); d = q - c; R = np.hypot(*d.T); e = d / R[:, None]; rr = min(rr, .3 * R.min()); O, B = fr
    sl = g.uniform(-tilt, tilt, 2); rings = ((0., -deep - w0, .9), (.30 * rr, -.34 * rr, .55), (rr, .0, .12)); V, L, K = [], [], []
    for ins, w, cv in rings: x = c + e * (R - ins)[:, None]; V.append(np.c_[x, np.full(n, w)]); L.append(e * (R - ins + (rr - ins) * .6)[:, None]); K.append(np.full(n, cv))
    f = .45; x = c + e[::2] * (R[::2] * f)[:, None]; V.append(np.c_[x, np.full(len(x), dome)]); L.append(e[::2] * (R[::2] * f)[:, None]); K.append(np.zeros(len(x))); V, L, K = np.vstack(V), np.vstack(L), np.concatenate(K); m = n * 3; h = len(x)
    lift = V[:, 2] > -.5 * rr; V[:, 2] += lift * ((V[:, :2] - c) @ sl) + (V[:, 2] > -deep - w0 + 1e-6) * .0045 * noise3(np.c_[V[:, :2] * 9., np.full(len(V), .1)] + 3.3, seed % 9973) * 1.4; V[:, 2] += w0; i = np.arange(n); j = (i + 1) % n; F = [np.stack([i + n * k, j + n * k, j + n * (k + 1), i + n * (k + 1)], 1) for k in range(2)]
    T = []
    for a in range(n):                                          # shoulder ring to the inner ring with half as many points
        z = (a + 1) % n; ia, iz = m + a // 2, m + ((a + 1) // 2) % h
        T.append((2 * n + a, 2 * n + z, iz, ia) if ia != iz else (2 * n + a, 2 * n + z, ia, -1))
    F.append(np.array(T)); F = np.vstack(F); W = V @ B.T + O; o = g.random(2); rot_ = 1 if g.random() < .5 else -1; uv = (L * rot_ + (c if rot_ > 0 else -c)) / TILE_M[mat] + o; C = np.array(cfn(W), float)
    C[:, 2] = np.clip(C[:, 2] * .8 + K * .55, 0, 1); C[:, 1] = np.clip(C[:, 1] + K * .10 * (C[:, 1] > .05), 0, 1); C[:, 3] = g.random(); fan = np.array([(m, m + a, m + a + 1, -1) for a in range(1, h - 1)]); F = np.vstack([F, fan]) if len(fan) else F; U = uv[np.where(F >= 0, F, F[:, :1])]; b.add(W, F, U, C, mat)

def corner_len(key, j):
    g = np.random.default_rng(key_seed(key, "cl", j)); a, c = g.uniform(.44, .62), g.uniform(.25, .33); return (a, c) if j % 2 else (c, a)
def course_heights(key, H): return split_len(H, .20, .33, np.random.default_rng(key_seed(key, "h")))

def block_skin(ctx, fr, L, v0, v1, ops, ztop=None, cfn=None):
    """Stones, jambs, corner blocks and brick mends of one storey of one side. ctx.block = what build() knows about this side."""
    b, B = ctx.b, ctx.block; hs = course_heights(B["key"], v1 - v0); top = v1
    if ztop is not None:
        while top < ztop.p[:, 1].max(): hs = np.r_[hs, np.random.default_rng(key_seed(B["key"], "g", len(hs))).uniform(.20, .31)]; top += hs[-1]
    zs = v0 + np.r_[0, np.cumsum(hs)]; sd = key_seed(B["key"], B["side"]); rects, rings = [], []; O, R = fr; shade = 1 - sunlit(ctx, fr); low = B.get("low", -9.)
    for o in ops:
        x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; rise = o.get("arch", 0); zj = z1 - rise; rects.append((x0 - .010, x1 + .010, z0 - .01, zj + .01)); cuts = [z0] + [z for z in zs if z0 + .11 < z < zj - .11] + [zj]
        for side in (0, 1):
            for k, (d, e) in enumerate(zip(cuts[:-1], cuts[1:])):
                j = int(np.searchsorted(zs, (d + e) / 2)); g = np.random.default_rng(key_seed(sd, o["id"], side, k)); q = g.uniform(.30, .40) if (j + side) % 2 else g.uniform(.17, .22); a, c = (x0 - q, x0 + .012) if side == 0 else (x1 - .012, x1 + q)
                C = cfn(np.array([[(a + c) / 2, (d + e) / 2, 0]]) @ R.T + O)[0]; bx(b, fr, a, c, d + .006, e - .006, -.17, .016 + g.uniform(-.004, .010), TOWN, key_seed(sd, "j", o["id"], side, k), hewn=True, step=.30, r=.014, amp=.004, chips=.014, moss=C[1], wet=C[0], grime=.35 + .3 * C[2]); rects.append((a - .008, c + .008, d - .004, e + .004))
        if rise: h, c = (x1 - x0) / 2, (x0 + x1) / 2; Rr = (h * h + rise * rise) / (2 * rise); a0 = math.pi / 2 if abs(rise - h) < 1e-6 else math.asin(min(1, h / Rr)); rings.append((np.array([c, z1 - Rr]), Rr, Rr + o.get("ring", .24) * 1.05, a0))
        elif o["type"] != "opening" or True: rects.append((x0 - .25, x1 + .25, z1 - .02, z1 + .25))
        if o["sill"] > .1: rects.append((x0 - .14, x1 + .14, z0 - .11, z0 + .02))
    for f in B.get("bricks", ()):                                        # mends in brick: ragged at the sides, whole courses high
        g = np.random.default_rng(key_seed(sd, "mend", f["u"], f["v"]))
        for j in range(len(hs)):
            if not f["v"] <= (zs[j] + zs[j + 1]) / 2 <= f["v"] + f["h"]: continue
            a, c = f["u"] + g.uniform(-.16, .16), f["u"] + f["w"] + g.uniform(-.16, .16); n = max(1, int(round(hs[j] / .074))); ch = hs[j] / n; keep = [(p, q, d, e) for p, q, d, e in rects if q > a and p < c and e > zs[j] and d < zs[j + 1]]
            for i in range(n):
                z = zs[j] + i * ch; w = .232; o_ = -(i % 2) * w / 2; m = int(math.ceil((c - a - o_) / w))
                for q in range(m):
                    p0, p1 = max(a, a + o_ + q * w), min(c, a + o_ + (q + 1) * w)
                    if p1 - p0 < .05 or any(p1 > r_[0] and p0 < r_[1] and z + ch > r_[2] + .004 and z < r_[3] - .004 for r_ in keep): continue
                    bx(b, fr, p0 + .005, p1 - .005, z + .005, z + ch - .005, -.03, -.002 + g.uniform(-.004, .004), BRICKFACE, key_seed(sd, "bk", j, i, q), r=.005, jit=.002, grime=.35 + .3 * g.random(), moss=.05)
            rects.append((a - .006, c + .006, zs[j], zs[j + 1]))
    holes = [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in ops]; rects += B.get("cut", [])
    for j, h in enumerate(hs):
        z0, z1 = zs[j], zs[j + 1]; u0, u1 = 0., L
        if z1 <= low + .02: continue
        if j < B["n"] and z0 < v1 - .01:
            if B["left"]: u0 = corner_len(B["left"], j + B["j0"])[1]
            if B["right"]:
                la, lc = corner_len(B["right"], j + B["j0"]); u1 = L - la; pr = .014; g = np.random.default_rng(key_seed(B["right"], j, "p")); pr += g.uniform(-.004, .010); C = cfn(np.array([[L - .1, (z0 + z1) / 2, 0]]) @ R.T + O)[0]; ctr = O + R @ np.array([L + pr - (la + pr) / 2, (z0 + z1) / 2, pr - (lc + pr) / 2]); za = max(z0, low - .1)
                hew(b, (la + pr - .006, z1 - za - g.uniform(.008, .014), lc + pr - .006), ctr + np.array([0, 0, (za - z0) / 2]), R, TOWN, key_seed(B["right"], j), r=.020, amp=.006, chips=.022, grime=.40 + .3 * C[2], moss=C[1], wet=C[0])
        g = np.random.default_rng(key_seed(sd, "c", j)); ls = split_len(max(u1 - u0, .1), .26 if h < .25 else .32, .60 if h < .25 else .74, g) if u1 - u0 > .7 else [u1 - u0]; xs = u0 + np.r_[0, np.cumsum(ls)]; of = np.r_[0, g.uniform(-.010, .010, max(len(ls) - 1, 0)), 0]
        for i in range(len(ls)):
            a, c = xs[i], xs[i + 1]; parts = [np.array([(a, z0), (c, z0), (c + of[i + 1], z1), (a + of[i], z1)])]
            if g.random() < .10 and h > .26 and c - a > .3: m = (z0 + z1) / 2 + g.uniform(-.03, .03); parts = [np.array([(a, z0), (c, z0), (c, m), (a, m)]), np.array([(a, m), (c, m), (c + of[i + 1], z1), (a + of[i], z1)])]     # two thin stones in one course
            for q, p in enumerate(parts):
                if ztop is not None and p[:, 1].max() > min(ztop(max(a, 0)), ztop(min(c, L))) - .001:
                    for (ua, za), (uc, zc) in zip(ztop.p[:-1], ztop.p[1:]):
                        if uc - ua > .02 and p is not None and p[:, 0].max() > ua and p[:, 0].min() < uc: nn = np.array([-(zc - za), uc - ua]); nn = nn / np.linalg.norm(nn); p = clip_poly(p, nn, float(nn @ (ua, za)))
                if p is None: continue
                p = shave_(p, rects)
                ps = [p]
                for cc, ri, ro, a0 in rings: ps = [t for x in ps for t in cut_ring_many(x, cc, ri, ro, a0, .008)]
                for k_, p in enumerate(ps):
                    if p is None or len(p) < 3 or poly_area(p) < .004: continue
                    p = inset_poly(p, .0055 + .003 * g.random())
                    if p is None or len(p) < 3 or poly_area(p) < .003 or np.ptp(p, 0).min() < .045: continue
                    s_ = key_seed(sd, "s", j, i, q, *([k_] if len(ps) > 1 else [])); r = np.random.default_rng(s_); pillow(b, p, fr, r.uniform(-.006, .008) + (.008 if r.random() < .12 else 0), s_, cfn, rr=r.uniform(.014, .026), dome=r.uniform(.002, .010))
def shave_(p, rects):
    """Cuts a stone back to the nearest edge of each rectangle; what is hidden whole goes."""
    for a, c, d, e in rects:
        if p is None or len(p) < 3: return None
        lo, hi = p.min(0), p.max(0)
        if hi[0] <= a or lo[0] >= c or hi[1] <= d or lo[1] >= e: continue
        q = [clip_poly(p, n, k) for n, k in (((1, 0), a), ((-1, 0), -c), ((0, 1), d), ((0, -1), -e))]; q = [x for x in q if x is not None and len(x) > 2]; p = max(q, key=poly_area) if q else None
    return p
def cut_ring_(p, c, ri, ro, a0, gap):
    if p is None or len(p) < 3: return None
    d = p.mean(0) - c; u = np.hypot(*d); a = math.atan2(d[0], d[1]); D = np.hypot(*(p - c).T)
    if D.min() >= ro + gap or d[1] < ri * math.cos(a0) and abs(a) > a0: return p
    if u <= ro - .02: return None
    n = d / u; return clip_poly(p, -n, -(n @ c + ro + gap))

def cut_ring_many(p, c, ri, ro, a0, gap, deep=2):
    """Like cut_ring_, but gives every stone that fills the space beside the arch: a stone that would lose much to one straight cut is laid as two smaller ones."""
    if p is None or len(p) < 3: return []
    D = np.hypot(*(p - c).T); d = p.mean(0) - c; a = math.atan2(d[0], d[1])
    if D.min() >= ro + gap or d[1] < ri * math.cos(a0) and abs(a) > a0: return [p]
    lo, hi = p.min(0), p.max(0); G = np.stack(np.meshgrid(*[np.linspace(lo[i], hi[i], 25)[1::2] for i in (0, 1)], indexing="ij"), -1).reshape(-1, 2); e = np.roll(p, -1, 0) - p
    ins = np.all([e[i, 0] * (G[:, 1] - p[i, 1]) - e[i, 1] * (G[:, 0] - p[i, 0]) >= 0 for i in range(len(p))], 0); G = G[ins]; out = G[np.hypot(*(G - c).T) > ro + gap]
    if len(out) < 3: return []
    free = poly_area(p) * len(out) / len(G); n = out.mean(0) - c; n = n / np.hypot(*n); q = clip_poly(p, -n, -(n @ c + ro + gap)); left = free - (poly_area(q) if q is not None and len(q) > 2 else 0.)
    if left > .0045 and deep and hi[0] - lo[0] > .19:
        m = lo[0] + (hi[0] - lo[0]) * (.44 if (d[0] > 0) else .56); return [r for sg in (1, -1) for r in cut_ring_many(clip_poly(p, V2_(sg, 0), sg * m), c, ri, ro, a0, gap, deep - 1)]
    return [q] if q is not None and len(q) > 2 else []
V2_ = lambda *a: np.array(a, float)

# ---------------------------------------------------------------- balcony
def corbel(b, fr, u, v, wd, dep, h, mat, seed):
    """Scrolled stone bracket under a slab: S-shaped underside, sides flat."""
    O, R = fr; s = np.linspace(0, 1, 13); w = dep * (.18 + .82 * (s - .16 * np.sin(2 * math.pi * s))); z = -h * (1 - s ** 1.25) - .02; w[0] = dep * .16; P = np.c_[w, z]; n = len(P); g = np.random.default_rng(seed); V, F = [], []
    lay = lambda q: O + (np.c_[np.full(len(q), 0.), q[:, 1], q[:, 0]]) @ R.T
    for sg in (-1, 1): e = R[:, 0] * sg * wd / 2 + R[:, 0] * u; V += [lay(np.c_[P[:, 0], P[:, 1] + v]) + e, lay(np.c_[P[:, 0], np.full(n, v)]) + e]          # curve, top line
    root = [O + R @ np.array([u + sg * wd / 2, v + q, -.02]) for sg in (-1, 1) for q in (P[0, 1], 0.)]; V = np.vstack(V + [np.array(root)]); a, at, c, ct = 0, n, 2 * n, 3 * n; r0 = 4 * n
    for i in range(n - 1): F += [(a + i, a + i + 1, at + i + 1, at + i), (c + i, c + i + 1, ct + i + 1, ct + i)[::-1], (a + i, c + i, c + i + 1, a + i + 1)]
    F += [(r0, a, at, r0 + 1), (r0 + 2, c, ct, r0 + 3)[::-1], (r0, r0 + 2, c, a), (a + n - 1, c + n - 1, ct + n - 1, at + n - 1)]; F = np.array(F); Q = (V - O) @ R; T = TILE_M[mat]; U = np.zeros((len(F), 4, 2))
    for k, f in enumerate(F):
        q = Q[f]; nn = np.abs(np.cross(q[1] - q[0], q[2] - q[0])); ax = int(np.argmax(nn)); U[k] = np.delete(q, ax, 1) / T
    C = np.tile([.1, .12, .5, g.random()], (len(V), 1)); b.add(V, F, U + g.random(2), C, mat)

def balcony(ctx, fr, u0, u1, v, dep, seed, h=.98, n=3, mat=TOWN, iron=BLACK):
    """Stone slab on scrolled brackets with a rail of square iron bars; every fourth bar carries a collar."""
    b = ctx.b; O, R = fr; P = lambda u, y, w: R @ np.array([u, y, w]) + O; L = u1 - u0; m = max(1, int(round(L / 1.15)))
    for i in range(m): bx(b, fr, u0 + L * i / m + .003, u0 + L * (i + 1) / m - .003, v - .115, v, -.06, dep, mat, key_seed(seed, "sl", i), hewn=True, step=.30, r=.020, amp=.005, chips=.016, moss=.25, grime=.6)
    bx(b, fr, u0 + .05, u1 - .05, v - .185, v - .113, -.05, dep - .06, mat, key_seed(seed, "ml"), hewn=True, step=.35, r=.022, amp=.004, grime=.75, moss=.2)
    for i in range(n): corbel(b, fr, u0 + .22 + (L - .44) * i / max(n - 1, 1), v - .183, .17, dep - .14, .46, mat, key_seed(seed, "co", i))
    e = dep - .055; K = dict(r=.003, grime=.5)
    def run(p, q, first=True):
        d = q - p; l = np.linalg.norm(d); d = d / l; up = np.array([0, 0, 1.]); k = max(2, int(round(l / .115)))
        AP.strut(b, p + up * h, q + up * h, .044, .013, iron, key_seed(seed, "t", *np.round(p, 2)), up=up, **K); [AP.strut(b, p + up * z, q + up * z, .013, .030, iron, key_seed(seed, "b", z, *np.round(p, 2)), up=up, **K) for z in (.085, h - .13)]
        for i in range(0 if first else 1, k + 1):
            c = p + d * l * i / k; s = .026 if i in (0, k) else .013; AP.strut(b, c + up * (-.02 if i in (0, k) else .085), c + up * (h - .004), s, s, iron, key_seed(seed, "r", i, *np.round(p, 2)), up=d, **K)
            if i % 4 == 2: AP.box(b, (.030, .030, .034), c + up * (h * .5), np.stack([d, np.cross(up, d), up], 1), iron, key_seed(seed, "c", i), r=.006, grime=.4)
    run(P(u0 + .05, v, .0), P(u0 + .05, v, e)); run(P(u0 + .05, v, e), P(u1 - .05, v, e), False); run(P(u1 - .05, v, e), P(u1 - .05, v, .0), False)
    ctx.hull(fr, u0, u1, v - .19, v, 0, dep); ctx.hull(fr, u0 + .02, u1 - .02, v, v + h, e - .02, e + .02); ctx.hull(fr, u0 + .03, u0 + .07, v, v + h, 0, e); ctx.hull(fr, u1 - .07, u1 - .03, v, v + h, 0, e)

def remat(b, table):
    """Swaps material names of everything built so far."""
    new = [table.get(m, m) for m in b.mats]; uniq = list(dict.fromkeys(new)); mp = np.array([uniq.index(m) for m in new]); old = list(b.mats); b.M = [mp[m] for m in b.M]
    k = {i: TILE_M[o] / TILE_M[n] for i, (o, n) in enumerate(zip(old, new)) if TILE_M[o] != TILE_M[n]}
    b.mats[:] = uniq; return k
