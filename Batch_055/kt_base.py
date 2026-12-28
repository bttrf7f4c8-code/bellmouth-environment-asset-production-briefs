"""Shared parts of the third construction kit: V4 for raised and sloping sites, V5 worn by the coast, V6 repaired.

Same grid as Batch_018 and Batch_034: 2.00 m in plan, storey 3.00 m, half storey 1.50 m, roof pitch 3 : 4, outer wall face on the grid line, floors at z = 0. New for sloping sites: one SITE STEP is 0.50 m of fall per
grid length of 2.00 m (slope 1 : 4, the slope of FoundationRamp_2m)."""
from uc_base import *
from kit_more import *
from kit_build_b import _post
from hc_base import window as wsash
from kit_build_a import frame2 as frame2
STEP = .5
def rake(q, fall, x0=0., ax=0):
    """Shears a buffer so that it follows a slope: fall metres down per metre along the axis."""
    return q.deform(lambda V_: V_ - np.outer(V_[:, ax] - x0, (0, 0, fall)))
def sub(fn):
    """Runs fn on a fresh buffer and returns it."""
    q = Buf(); fn(q); return q
def yf(y): return mv(FR, w=-y)                               # wall plane at depth y, facing -Y
FB = (np.zeros(3), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1))                  # plane y = 0 seen from behind (+Y): u = -x
def back(y): return (np.array([0, y, 0.]), FB[1])
def sf2(x): return (np.array([x, 0, 0.]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1))      # side plane facing -X: u = -y
def edge(n, p):                                              # connection by name of the kit
    return (n, p, dict(edge_x0=(-1, 0, 0), edge_x1=(1, 0, 0), edge_y0=(0, -1, 0), edge_y1=(0, 1, 0), foot=(0, 0, -1), head=(0, 0, 1), side_start=(-1, 0, 0), side_end=(1, 0, 0), start=(-1, 0, 0), end=(1, 0, 0), ground=(0, 0, -1)).get(n, (0, -1, 0)))
def tedge(L=2., D=2.): return [edge("edge_x0", (0, D / 2, 0)), edge("edge_x1", (L, D / 2, 0)), edge("edge_y0", (L / 2, 0, 0)), edge("edge_y1", (L / 2, D, 0))]
def pad(b, x, y, z, s, h, seed, mat=LIME, moss=.25, wet=.12): hew(b, (s, s * .94, h), (x, y, z - h / 2), I3, mat, seed, r=.026, amp=.009, chips=.018, moss=moss, wet=wet)
def P(b, x, y, z0, z1, a, seed, mat=TIMBER, **k): T(b, x - a / 2, x + a / 2, z0, z1, -y - a / 2, -y + a / 2, mat, seed, "v", **{**dict(r=.010, wear=.006, checks=2, step=.4, grime=.55), **k})
def B_(b, p0, p1, w, h, seed, mat=TIMBER, up=(0, 0, 1), **k): ts(b, p0, p1, w, h, mat, seed, up=up, **{**dict(r=.007, wear=.004, checks=1, step=.5), **k})
def pegs(b, pts, n, seed, r=.012): [peg(b, p, n, key_seed(seed, i), r) for i, p in enumerate(pts)]
def zsplit(z0, z1, lo, hi, seed, down=True):
    """Course heights from z0 up to z1, the higher courses below."""
    h = split_len(z1 - z0, lo, hi, np.random.default_rng(seed)); h = np.sort(h)[::-1] if down else h; return np.r_[z0, z0 + np.cumsum(h)]
def stonewall(b, L, zs, t, seed, cut=None, thr=(), moss=.12, y0=0., core=.05, inner=True, lo=.20, hi=.46, x0=0.):
    """Two-faced stone wall between y0 and y0 + t; cut(z0, z1) = free intervals in x, seen from outside."""
    cut = cut or (lambda a, c: []); f = yf(y0); fb = (np.array([0, y0 + t, 0.]), FB[1])
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
        free = sorted(cut(a, c)); us = [x0 + .001] + [q for p in free for q in p] + [x0 + L - .001]; m = moss * max(0., 1 - max(a - zs[0], 0) / 1.6) + .03; wt = max(0., .18 - max(a - zs[0], 0) * .12)
        for k in range(0, len(us), 2):
            p, q = us[k], us[k + 1]
            if q - p < .06: continue
            l0, l1 = min(lo, (q - p) * .9), max(min(hi, q - p), lo); fi = (.12 + .16 * (j % 2)) if q - p > .8 else None
            if j in thr and not free: rough_course(b, f, p, q, a, c, -t + .001, -.001, key_seed(seed, j), .34, .62, .006, m, wt); continue
            rough_course(b, f, p, q, a, c, (-t * .5 + .004) if inner else -t, -.001, key_seed(seed, j, k), l0, l1, first=fi, moss=m, wet=wt)
            if inner: rough_course(b, fb, -q, -p, a, c, -t * .5 + .004, -.001, key_seed(seed, j, k, "b"), l0, l1, first=fi, moss=m, wet=wt)
            if q - p > .16: bx(b, f, p + .04, q - .04, a - .004, c + .004 if j < len(zs) - 2 else c - .03, -t + core, -core, GRIT, 3, r=0, grime=1.)
def skirt(b, z0, t, seed, moss=.28, lo=.22, hi=.46):
    """The part of a stone wall below the floor, 2.00 m long, as a plinth: 8 mm in front of the wall outside, 2.5 cm behind its face inside. No foundation stone, floor or wall below has a face in these planes. Its top lies 5 mm inside the first course above."""
    zs = zsplit(z0, -.004, .19, .30, key_seed(seed, "sk")); r = np.random.default_rng(key_seed(seed, "r"))
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
        for i, (f, d) in enumerate(((yf(0), -.0064), ((np.array([2., t, 0.]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)), .0255))):
            x = .001
            for k, l_ in enumerate(np.r_[.13 + .15 * (j % 2), split_len(1.998 - .13 - .15 * (j % 2), lo, hi, r)]): bx(b, f, x + .003, x + l_ - .003, a + .002, (c - .002 - r.uniform(0, .006)) if j < len(zs) - 2 else .006 - r.uniform(0, .002), -.115, -d - r.uniform(0, .0006), LIME, key_seed(seed, "st", j, i, k), hewn=True, r=.022, amp=.0010, chips=.016, moss=moss * r.uniform(.7, 1.3) + .03, wet=max(0., .18 - (a - z0) * .12), grime=.5); x += l_
    bx(b, yf(0), .046, 1.954, z0 + .02, .03, -t + .055, -.055, GRIT, 3, r=0, grime=1.)
def arch_cut(b, f, cx, zc, R, x0, x1, zs, w0, w1, seed, moss=.12, lo=.24, hi=.5):
    """Courses above the springing of an arch: the stones beside the ring have slanting ends that follow it."""
    h = lambda z: math.sqrt(max(R * R - max(z - zc, 0.) ** 2, 0.))
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
        for sg in (-1, 1):
            e0, e1 = cx + sg * h(a), cx + sg * max(h(c), h(a) - .34); far = x0 if sg < 0 else x1; L_ = abs(far - e0); n = max(0., L_ - .42); k = key_seed(seed, j, sg); K = dict(moss=moss * .6)
            if sg < 0: cut_stone(b, f, x0 + n, x0 + n, e0, e1, a, c, w0, w1, k, **K); n > .08 and rough_course(b, f, x0, x0 + n, a, c, w0, w1, k + 1, min(lo, n * .9), max(min(hi, n), lo), moss=moss * .6)
            else: cut_stone(b, f, e0, e1, x1 - n, x1 - n, a, c, w0, w1, k, **K); n > .08 and rough_course(b, f, x1 - n, x1, a, c, w0, w1, k + 1, min(lo, n * .9), max(min(hi, n), lo), moss=moss * .6)
    n = 16
    for i in range(n):                                       # mortar behind the slanting ends
        a, c = cx - R + 2 * R * i / n, cx - R + 2 * R * (i + 1) / n; m = min(abs(a - cx), abs(c - cx)); z = zc + math.sqrt(max(R * R - m * m, 0)) - .02
        if zs[-1] - .012 - z > .02: bx(b, f, a, c, z, zs[-1] - .012, w0 + .02, w1 - .03, GRIT, 3 + i, r=0, grime=1.)
def lapsides(b, f, u0, u1, z0, z1, n, seed, **k): lap_boards(b, f, u0, u1, z0, z1, seed, n, **k)
def rail_run(b, f, u0, u1, z, posts, seed, h=1.05, bars=(.35, .68), mat=TIMBER, w=0., a=.07, zfoot=-.16):
    """Plain post-and-rail guard: posts at u, bars, hand rail on top."""
    for i, u in enumerate(posts): T(b, u - a / 2, u + a / 2, z + zfoot, z + h - .040, w - a / 2, w + a / 2, mat, key_seed(seed, "p", i), "v", f, r=.007, wear=.005, checks=1)
    T(b, u0, u1, z + h - .050, z + h, w - .048, w + .048, mat, key_seed(seed, "h"), "u", f, r=.014, wear=.007, checks=1)
    for q in bars: T(b, u0 + .002, u1 - .002, z + q - .045, z + q + .045, w - .014, w + .014, mat, key_seed(seed, "b", q), "u", f, r=.005, wear=.003, checks=1)
def floor_struct(b, seed, L=2., D=2., bd=None, joists=(.070, .70, 1.30, 1.930), z=0.):
    """Floor on joists as in FloorPanel_2m, 0.19 m thick."""
    s = lambda *k: key_seed(seed, "fs", *k); (bd or (lambda: floor_boards(b, .003, L - .003, .003, D - .003, z, s("bd"), t=.034, nails=(.07, .70, 1.30, 1.93), moss=.06)))(); bx(b, FL, .0006, L - .0006, .0006, D - .0006, z - .046, z - .036, TIMBER, 3, r=0, grime=1.)
    for x in joists: T(b, x - .045, x + .045, .102, D - .102, z - .170, z - .044, TIMBER, s("jo", x), "v", FL, r=.006)
    for y0, y1 in ((.042, .106), (D - .106, D - .042)): T(b, .026, L - .026, y0, y1, z - .190, z - .0345, TIMBER, s("rim", y0), "u", FL, r=.007, wear=.004)
