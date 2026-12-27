"""Enamel, fig bark and lavender spikes for the still-life pieces."""
from sl_base import *
from orra_flora import limb, leaves, nrm as fnrm, LEAF2, UP

def tex_enamel(out, n=1024):
    """Cream enamel on sheet steel, 0.4 m: smooth glass skin with a slight orange peel, a few pin holes and scuffs."""
    lo, mid, fine = fbm(n, 4, 4, 5, 7441), fbm(n, 24, 24, 4, 7442), fbm(n, 90, 90, 3, 7443); O = np.ones((n, n, 3), np.float32); pin = sstep(.075, .045, worley(n, 15, 7444)[0]) * (worley(n, 15, 7444)[2] > .955); scuff = sstep(.30, .62, fbm(n, 7, 90, 4, 7445)) * sstep(.05, .5, lo); rgb = mix(col(.800, .760, .650) * O, col(.845, .810, .705) * O, np.clip(.5 + .8 * lo, 0, 1)); rgb = mix(rgb, col(.120, .085, .060) * O, pin); finish(out, "Enamel", .4, rgb, .05 * mid + .045 * fine - .30 * pin, .13 + .05 * np.abs(mid) + .22 * scuff + .5 * pin, 0., ao_px=(2, 5))
ENAM = register_material("M_BM_Enamel", .4, tex_enamel); ENAMB = tint_instance(ENAM, "RimBlue", (.17, .30, .50))
def tex_bark_fig(out, n=1024):
    """Smooth silver-grey bark of a fig tree, 0.8 m: faint folds along the limb (U), pale breathing pores, grey-green lichen film."""
    lo, mid, fine = fbm(n, 4, 4, 5, 7451), fbm(n, 22, 14, 5, 7452), fbm(n, 170, 170, 2, 7453); fold = fbm(n, 5, 34, 4, 7454); f1, _, cid = worley(n, 40, 7455); pore = sstep(.16, .07, f1) * (cid > .35); crack = sstep(.045, .0, np.abs(fbm(n, 4, 13, 4, 7456))) * sstep(.05, .35, lo); O = np.ones((n, n, 3), np.float32); t = np.clip(.52 + .26 * lo + .20 * mid + .10 * fold + .07 * fine, 0, 1)
    rgb = ramp(t, [(0, (.330, .315, .285)), (.45, (.480, .465, .425)), (.8, (.590, .575, .530)), (1, (.670, .655, .610))]); rgb = mix(rgb, col(.660, .610, .520) * O, .55 * pore); rgb = mix(rgb, col(.430, .470, .370) * O, .42 * sstep(.12, .50, fbm(n, 6, 6, 5, 7457))); rgb = mix(rgb, col(.250, .225, .195) * O, .55 * crack); finish(out, "BarkFig", .8, rgb, 1.1 * fold + .7 * mid + .3 * fine + .5 * pore - 1.2 * crack, .80 + .06 * mid, 0., ao_px=(3, 10))
BARK_FIG = register_material("M_BM_BarkFig", .8, tex_bark_fig)

def tex_zinc(out, n=1024):
    """Galvanised zinc sheet, 0.5 m: faint spangle, dull grey, white bloom and dark handling marks."""
    d1, d2, cid = worley(n, 26, 7461); lo, mid, fine = fbm(n, 4, 4, 5, 7462), fbm(n, 30, 30, 4, 7463), fbm(n, 200, 200, 2, 7464); O = np.ones((n, n, 3), np.float32); t = np.clip(.5 + .16 * (cid - .5) + .22 * lo + .12 * mid + .05 * fine, 0, 1); rgb = ramp(t, [(0, (.350, .365, .370)), (.5, (.490, .510, .515)), (1, (.610, .630, .635))]); bl = sstep(.22, .55, fbm(n, 9, 9, 5, 7465)); dk = sstep(.28, .60, fbm(n, 5, 16, 5, 7466)); rgb = mix(rgb, col(.640, .650, .630) * O, .55 * bl); rgb = mix(rgb, col(.210, .200, .185) * O, .55 * dk); finish(out, "ZincSheet", .5, rgb, .10 * mid + .05 * fine, np.clip(.40 + .10 * mid + .30 * bl + .12 * dk + .05 * cid, .2, .95), np.clip(1 - .8 * bl - .3 * dk, 0, 1), ao_px=(2, 6))
ZINC = register_material("M_BM_ZincSheet", .5, tex_zinc); BROWNT = tint_instance(TIMBER, "MarketBrown", (.70, .54, .41))

def tex_washlinen(out, n=1024):
    """Clean washed linen, 0.4 m: fine plain weave with uneven threads, faint waves, no stains."""
    y, x = np.mgrid[0:n, 0:n] / n; j1, j2 = fbm(n, 6, 80, 3, 7471) * .0016, fbm(n, 80, 6, 3, 7472) * .0016; w1, w2 = np.sin(2 * np.pi * (x + j2) * 150), np.sin(2 * np.pi * (y + j1) * 150); w = np.where(w1 * w2 > 0, np.abs(w1), np.abs(w2)); lo, mid = fbm(n, 3, 3, 4, 7473), fbm(n, 14, 14, 4, 7474); sl = np.clip(fbm(n, 5, 150, 3, 7475), 0, 1) + np.clip(fbm(n, 150, 5, 3, 7476), 0, 1); t = np.clip(.62 + .22 * (w - .6) + .07 * lo + .10 * sl, 0, 1); finish(out, "WashLinen", .4, ramp(t, [(0, (.660, .645, .600)), (.6, (.815, .800, .760)), (1, (.895, .885, .850))]), .10 * w + .10 * sl + 1.5 * lo + .55 * mid, .88 + .03 * mid, 0., ao_px=(2, 5))
WLIN = register_material("M_BM_WashLinen", .4, tex_washlinen); WLINB = tint_instance(WLIN, "Blue", (.40, .53, .70), False)

def lav_spikes(b, paths, ls, seed, cells, r=.0042, whorls=7, petals=6, size=(.0082, .0074), phase=None, sway=.9, core="petal_purple", shade=.06):
    """Flower heads on the upper ends (length ls) of the stalks in paths: a knobbly core with rings of small florets standing out from it, one ring apart below."""
    g = np.random.default_rng(seed); P, D, Up, L, C, SH, PH = [], [], [], [], [], [], []
    for i, q in enumerate(paths):
        q = np.asarray(q, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; l = ls * g.uniform(.75, 1.2); at = lambda h: A([np.interp(s[-1] - l + h, s, q[:, j]) for j in range(3)]); ax = unit(q[-1] - q[-2]); f = 0. if phase is None else float(phase[i]); k = 2 * whorls + 1; t = np.linspace(.12, 1.05, k); pt = A([at(min(l, l * x)) + ax * max(0, l * (x - 1)) for x in t]); rr = r * np.interp(t, [.12, .3, .75, 1.05], [.75, 1., .80, .16]) * np.where(np.arange(k) % 2 == 1, 1.12, .52); limb(b, pt, rr, ATLAS, key_seed(seed, i), seg=4, cell=CELL[core], k_sp=99, sp=(.02, .05), sway=(.8 * sway, sway), phase=f, tip="open")
        x = unit(np.cross(ax, Z + .013 * X)); y = np.cross(ax, x)
        for j, h in enumerate(np.r_[-.10, np.linspace(.17, .96, whorls)]):
            w = np.interp(h, [0, .3, .8, 1], [.9, 1., .82, .55]); m = petals if j else 4; a0 = g.uniform(0, 6.28); c = at(l * h)
            for a in range(m): an = a0 + a * 6.283 / m + g.normal(0, .2); o = x * math.cos(an) + y * math.sin(an); P.append(c + o * r * .45 * w); D.append(unit(o * 1. + ax * g.uniform(.25, .95))); Up.append(unit(ax - o * .3)); L.append(w * g.uniform(.8, 1.2)); C.append(CELL[cells[g.integers(len(cells))]]); SH.append(shade * g.random()); PH.append(f)
    L = A(L); return leaves(b, A(P), A(D), A(Up), size[0] * L, size[1] * L, np.array(C), LEAF2, .15, None, .5, A(SH), sway, A(PH), None, .1)
