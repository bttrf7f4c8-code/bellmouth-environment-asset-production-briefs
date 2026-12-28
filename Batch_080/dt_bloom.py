"""Lavender in full bloom for the garden picture: a hedge and a mound that read as violet from a distance."""
from orra_props import PBuf
from orra_flora import *
from orra_flora import limb, leaves, spikes, blades, arc, ball, disc, nrm, LEAF2, UP
from orra_fittings import small, res
import orra_core as core
from kit_tint import tint_instance
LILAC = tint_instance(ATLAS, "LavenderBlue", (1.12, 1.42, 2.35)); core.MAT_KIND[LILAC] = "foliage"          # the petals of the wisteria of Batch_077, bluer
A = np.array; X, Y, Z = A([1., 0, 0]), A([0, 1., 0]), A([0, 0, 1.])
def unit(v): v = np.asarray(v, float); return v / max(float(np.linalg.norm(v)), 1e-12)
def lav_spikes(b, paths, ls, seed, cells, r=.0042, whorls=7, petals=6, size=(.0082, .0074), phase=None, sway=.9, core="petal_purple", shade=.06):
    """Flower heads on the upper ends (length ls) of the stalks in paths: a knobbly core with rings of small florets standing out from it, one ring apart below."""
    g = np.random.default_rng(seed); P, D, Up, L, C, SH, PH = [], [], [], [], [], [], []
    for i, q in enumerate(paths):
        q = np.asarray(q, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; l = ls * g.uniform(.75, 1.2); at = lambda h: A([np.interp(s[-1] - l + h, s, q[:, j]) for j in range(3)]); ax = unit(q[-1] - q[-2]); f = 0. if phase is None else float(phase[i]); k = 2 * whorls + 1; t = np.linspace(.12, 1.05, k); pt = A([at(min(l, l * x)) + ax * max(0, l * (x - 1)) for x in t]); rr = r * np.interp(t, [.12, .3, .75, 1.05], [.75, 1., .80, .16]) * np.where(np.arange(k) % 2 == 1, 1.12, .52); limb(b, pt, rr, ATLAS, key_seed(seed, i), seg=4, cell=CELL[core], k_sp=99, sp=(.02, .05), sway=(.8 * sway, sway), phase=f, tip="open")
        x = unit(np.cross(ax, Z + .013 * X)); y = np.cross(ax, x)
        for j, h in enumerate(np.r_[-.10, np.linspace(.17, .96, whorls)]):
            w = np.interp(h, [0, .3, .8, 1], [.9, 1., .82, .55]); m = petals if j else 4; a0 = g.uniform(0, 6.28); c = at(l * h)
            for a in range(m): an = a0 + a * 6.283 / m + g.normal(0, .2); o = x * math.cos(an) + y * math.sin(an); P.append(c + o * r * .45 * w); D.append(unit(o + ax * g.uniform(.55, 1.7))); tw = g.uniform(-1.25, 1.25); Up.append(unit((ax - o * .5) * math.cos(tw) + np.cross(ax, o) * math.sin(tw))); L.append(w * g.uniform(.8, 1.2)); C.append(CELL[cells[g.integers(len(cells))]]); SH.append(shade * g.random()); PH.append(f)
    L = A(L); return leaves(b, A(P), A(D), A(Up), size[0] * L, size[1] * L, np.array(C), LEAF2, .15, None, .5, A(SH), sway, A(PH), None, .1)
def cushion(b, C, R0, H0, seed, n, m, stretch=(1., 1.)):
    """One plant: stalks fan out of a grey-green cushion, a flower spike on every stalk. C = centre on the ground."""
    g = np.random.default_rng(seed); a = g.uniform(0, 6.283, n); u = np.sqrt(g.random(n)); Q, F = [], []; f = g.random()
    for i in range(n):
        d = A([math.cos(a[i]) * stretch[0], math.sin(a[i]) * stretch[1]]); tl = .06 + .92 * u[i] ** 1.3 + g.normal(0, .07); L = H0 * g.uniform(.84, 1.10) * (1 - .10 * u[i]); root = C + A([R0 * .75 * u[i] * d[0], R0 * .75 * u[i] * d[1], .03 + .10 * (1 - u[i])]); q = arc(root, math.atan2(d[1], d[0]) + g.normal(0, .14), max(tl, .02) * .85, .30 * u[i] + g.normal(0, .06), L, 5); limb(b, q, np.linspace(.0016, .0010, 5), ATLAS, key_seed(seed, i), seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.07, .15), sway=(0, .9), phase=f); Q.append(q); F.append(f)
    q = PBuf(); lav_spikes(q, Q, .125, seed + 5, ("petal_purple",), r=.0078, whorls=6, petals=5, size=(.0125, .0125), phase=F, shade=.05); q.mats = [LILAC if m == ATLAS else m for m in q.mats]; b.merge(q)
    a = g.uniform(0, 6.283, m); u = np.sqrt(g.random(m)); root = C + np.stack([R0 * 1.18 * u * np.cos(a) * stretch[0], R0 * 1.18 * u * np.sin(a) * stretch[1], g.uniform(0, .20, m) * (1 - u ** 2)], 1); blades(b, root, a + g.normal(0, .5, m), .15 + .95 * u + g.normal(0, .14, m), g.uniform(-.1, .5, m), g.uniform(.13, .27, m), .0055, np.where(g.random(m) < .62, CELL["pale"], CELL["willow"]), seed + 6, 2, .4, shade=.32, sway=.5); ball(b, C + A([0, 0, .07]), R0 * .62, "hedge", seed + 7, 2, .55, .2)
def mound(seed):
    b = PBuf(); cushion(b, A([0, 0, 0.]), .28, .62, seed, 380, 1500)
    return res(b, (), pivot="middle of the plant at ground level", view=dict(small(.38, 50, .84, .60), az=-118), close=dict(at=(.10, -.35, .55), dist=.62, az=-104, pitch=8), notes="Lavender mound in full bloom, 1.2 m wide and 0.75 m high: 380 long flower spikes that close to a violet cushion. For the garden of the concept picture; keep ORRA-0194_LavenderClump_InFlower for the time before and after.")
def hedge(seed):
    b = PBuf(); g = np.random.default_rng(seed)
    for k, x in enumerate((.25, .75, 1.25, 1.75)): cushion(b, A([x + g.normal(0, .02), .45 + g.normal(0, .03), 0.]), .27, .60 * g.uniform(.94, 1.07), key_seed(seed, "p", k), 260, 850, (1.15, .95))
    return res(b, (), pivot="start of the row on the path side, at ground level (the row runs along +X, 0.9 m deep)", module=(2., 0, 0), connections=[("start", (0, .45, 0), (-1, 0, 0)), ("end", (2., .45, 0), (1, 0, 0))], view=dict(small(.38, 50, .80, .60), az=-112), close=dict(at=(.9, -.05, .55), dist=.85, az=-100, pitch=10), notes="Two metres of lavender hedge in full bloom, four plants with 1040 flower spikes. Repeat every 2 m; the ends grow into each other. Leans out 0.15 m over the edge of the path.")
