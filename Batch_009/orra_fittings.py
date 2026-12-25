"""ORRA fittings: small-prop materials (soil, straw, willow, cloth, paint, glaze, brass, paper) and shared parts (lanterns, scrolls, poles, vegetables)."""
import json, math, os
import numpy as np, bpy
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_plants import *
from orra_plants import path

# =====================================================================================
# Batch materials
# =====================================================================================
def tex_soil(out, n=1024):
    """Dark crumbly tilled soil, 1 m."""
    F1, F2, I = worley(n, 34, 901); G1, G2, J = worley(n, 90, 902); lo, mid, fine = fbm(n, 4, 4, 5, 903), fbm(n, 16, 16, 5, 904), fbm(n, 200, 200, 2, 905); clod = np.clip(1 - F1 * 1.25, 0, 1) * (I > .35); crumb = np.clip(1 - G1 * 1.3, 0, 1) * (J > .3)
    H = clod * 9 + crumb * 3.2 + mid * 5 + lo * 3 + fine * .8; t = np.clip(.42 + .22 * mid + .18 * lo + .20 * (I - .5) + .14 * fine + .18 * crumb, 0, 1); rgb = ramp(t, [(0, (.105, .078, .055)), (.5, (.205, .155, .112)), (1, (.335, .265, .195))])
    straw = sstep(.965, .995, 1 - np.abs(warp(fbm(n, 22, 60, 2, 906), mid * .05, lo * .05))) * (fine > .1); finish(out, "SoilTilled", 1., mix(rgb, col(.46, .38, .24), straw * .7), H, .95 + .03 * fine, ao_px=(3, 8, 20))

def tex_straw(out, n=1024):
    """Pressed straw, strands mostly along U, 0.5 m."""
    a, b_, c = fbm(n, 5, 150, 3, 911, .55), fbm(n, 9, 260, 2, 912), fbm(n, 60, 24, 2, 913); lo, mid = fbm(n, 4, 4, 5, 914), fbm(n, 12, 20, 4, 915); a = warp(a, mid * .010, mid * .014); gap = sstep(-.12, -.42, a + b_ * .4); H = a * 2.4 + b_ * 1.2 - gap * 3 + mid * 1.4
    t = np.clip(.52 + .36 * a + .25 * b_ + .16 * lo + .08 * c, 0, 1); rgb = ramp(t, [(0, (.255, .185, .095)), (.4, (.475, .375, .205)), (.75, (.625, .520, .310)), (1, (.745, .660, .450))]); finish(out, "StrawPacked", .5, mix(rgb, col(.13, .095, .055), gap * .7), H, .86 + .06 * b_, ao_px=(2, 5, 12))

def tex_willow(out, n=512):
    """Peeled and unpeeled willow rod, along U, 0.25 m."""
    lo, g, f = fbm(n, 3, 6, 4, 921), fbm(n, 4, 40, 3, 922), fbm(n, 30, 120, 2, 923); node = sstep(.93, .99, 1 - np.abs(fbm(n, 7, 2, 2, 924))); t = np.clip(.5 + .32 * lo + .26 * g + .18 * f, 0, 1)
    rgb = ramp(t, [(0, (.185, .132, .082)), (.5, (.325, .245, .160)), (1, (.485, .390, .270))]); finish(out, "WillowRod", .25, mix(rgb, col(.12, .078, .045), node * .7), g * .25 + node * .5 + f * .1, .62 + .1 * g, ao_px=(2, 5))

def canvas(n, seed):
    x = np.arange(n); wx, wy = .5 + .5 * np.cos(2 * np.pi * x * 128 / n), .5 + .5 * np.cos(2 * np.pi * x * 128 / n); chk = ((x // (n // 256))[:, None] + (x // (n // 256))[None]) % 2; w = np.where(chk == 0, wx[None], wy[:, None]).astype(np.float32); return w, fbm(n, 4, 4, 5, seed), fbm(n, 14, 14, 5, seed + 1), fbm(n, 120, 160, 2, seed + 2)
def tex_canvas(out, n=1024):
    """Unbleached sailcloth, weathered, 1 m."""
    w, lo, mid, fine = canvas(n, 931); t = np.clip(.55 + .28 * lo + .22 * mid + .12 * fine, 0, 1); rgb = ramp(t, [(0, (.440, .400, .325)), (.5, (.610, .575, .490)), (1, (.735, .705, .620))]) * (.90 + .12 * w)[..., None]; stain = sstep(.18, .5, fbm(n, 5, 5, 5, 935)); finish(out, "SailCanvas", 1., mix(rgb, col(.41, .345, .25), stain * .40), w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_stripe(out, n=1024):
    """Slate-blue and natural striped cloth, stripes along U, 1 m."""
    w, lo, mid, fine = canvas(n, 941); v = (np.arange(n)[:, None] / n * 8 + mid * .012) % 1; s = sstep(.46, .50, v) * sstep(1., .96, v) + .0; thin = sstep(.20, .23, v) * sstep(.29, .26, v); k = np.clip(s + thin, 0, 1); a = ramp(np.clip(.5 + .3 * lo + .2 * mid, 0, 1), [(0, (.50, .465, .39)), (1, (.72, .69, .61))]); b_ = ramp(np.clip(.5 + .35 * lo + .25 * mid, 0, 1), [(0, (.150, .200, .235)), (1, (.300, .365, .395))])
    finish(out, "ClothStriped", 1., mix(a, b_, k) * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))

def painted(name, seed, stops, worn):
    def tex(out, n=1024):
        dv = (fbm(n, 2, 4, 3, seed) * .02).astype(np.float32); g = warp(fbm(n, 2, 60, 4, seed + 1, .6), 0, dv); f = warp(fbm(n, 3, 220, 2, seed + 2), 0, dv); lo, mid, fine = fbm(n, 3, 5, 5, seed + 3), fbm(n, 9, 40, 5, seed + 4, .6), fbm(n, 150, 150, 2, seed + 5)
        bare = sstep(worn, worn + .09, lo * .55 + mid * .55 + g * .30 + fine * .06); wood = ramp(np.clip(.5 + .4 * g + .35 * f, 0, 1), [(0, (.30, .255, .21)), (.5, (.46, .415, .36)), (1, (.62, .585, .53))]); p = ramp(np.clip(.5 + .35 * lo + .22 * g + .2 * fine, 0, 1), stops); H = g * .8 + f * .4 + (1 - bare) * .55 + fine * .1; finish(out, name, 1., mix(p, wood, bare), H, .56 + .28 * bare + .08 * mid, ao_px=(2, 5))
    tex.__doc__ = "Weathered paint over timber, grain along U, 1 m."; return tex

def tex_glaze(out, n=1024):
    """Slate-blue to grey-green running glaze with fine crackle; V runs up the pot, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 961), fbm(n, 20, 6, 4, 962), fbm(n, 160, 160, 2, 963); F1, F2, I = worley(n, 30, 964); cr = sstep(.045, .0, warp(F2 - F1, lo * .02, mid * .01)); run = fbm(n, 44, 3, 4, 965); t = np.clip(.50 + .30 * lo + .28 * run + .10 * fine, 0, 1)
    rgb = ramp(t, [(0, (.120, .195, .215)), (.45, (.215, .315, .325)), (.8, (.355, .445, .415)), (1, (.520, .560, .480))]); sp = (fbm(n, 90, 90, 2, 966) > .52).astype(np.float32); rgb = mix(rgb, col(.23, .15, .10), blur(sp, .7) * .7); finish(out, "GlazedCeramic", .5, mix(rgb, col(.10, .12, .12), cr * .45), lo * .4 + run * .3 - cr * .15, .20 + .07 * fine + .16 * cr, ao_px=(2, 5))
def tex_terracotta(out, n=1024):
    """Fired red clay with throwing marks along U and pale lime bloom, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 971), fbm(n, 6, 70, 3, 972), fbm(n, 180, 180, 2, 973); bl = sstep(.05, .55, lo + fbm(n, 12, 12, 5, 974) * .7); t = np.clip(.5 + .25 * mid + .2 * fine + .25 * lo, 0, 1); rgb = ramp(t, [(0, (.330, .170, .115)), (.5, (.480, .270, .190)), (1, (.605, .385, .285))]); finish(out, "Terracotta", .5, mix(rgb, col(.66, .56, .46), bl * .38), mid * .7 + fine * .2, .84 + .05 * fine, ao_px=(2, 6))
def tex_brass(out, n=512):
    """Old brass, brown in the hollows, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 981), fbm(n, 16, 16, 5, 982), fbm(n, 90, 140, 2, 983); tar = sstep(-.05, .45, lo * .7 + mid * .6); a = ramp(np.clip(.5 + .3 * mid + .2 * fine, 0, 1), [(0, (.455, .330, .150)), (1, (.680, .535, .290))]); finish(out, "BrassAged", .5, mix(a, col(.215, .155, .090), tar * .75), mid * .15 + fine * .08, .32 + .28 * tar + .05 * fine, .95 - .35 * tar, ao_px=(2, 4))
def tex_wax(out, n=256):
    lo, mid = fbm(n, 4, 4, 4, 986), fbm(n, 20, 20, 3, 987); finish(out, "CandleWax", .25, ramp(np.clip(.5 + .3 * lo + .2 * mid, 0, 1), [(0, (.62, .54, .40)), (1, (.80, .74, .61))]), lo * .3 + mid * .1, .42 + .06 * mid, ao_px=(2, 4))
def tex_paper(out, n=1024):
    """Four hand-written sheets, one per quadrant: abstract pen strokes and small drawings, no readable text. 0.6 m for the whole square."""
    r = np.random.default_rng(991); lo, mid, fine = fbm(n, 4, 4, 5, 992), fbm(n, 24, 24, 4, 993), fbm(n, 200, 200, 2, 994); ink = np.zeros((n, n), np.float32); h = n // 2; yy, xx = np.mgrid[0:h, 0:h]
    def line(q, x0, x1, y, amp, w=1.5):
        xs = np.arange(int(x0), int(x1)); ph = r.uniform(0, 6, 4); ys = y + amp * (np.sin(xs * .33 + ph[0]) * .6 + np.sin(xs * .71 + ph[1]) * .5 + np.sin(xs * .13 + ph[2]) * .35); gate = np.sin(xs * .058 + ph[3]) + np.sin(xs * .031 + ph[1]) > -1.05
        for x, yv, g in zip(xs, ys, gate):
            if g: a = int(yv); q[max(a - 1, 0):a + 2, x] = np.maximum(q[max(a - 1, 0):a + 2, x], np.exp(-((np.arange(max(a - 1, 0), a + 2) - yv) / (w * .6)) ** 2))
    for k in range(4):
        q = np.zeros((h, h), np.float32); m = 52; top = (90, 210, 90, 250)[k]
        if k == 1: q = np.maximum(q, sstep(2.2, .6, np.abs(np.hypot(xx - h / 2, (yy - 130) * 1.1) - 58))); [line(q, h / 2 - 90 + 20 * i, h / 2 + 90 - 20 * i, 118 + 22 * i, 5, 2.4) for i in range(3)]
        if k == 3: q = np.maximum(q, np.maximum(sstep(2.4, .6, np.abs(np.abs(xx - h / 2) * .9 + (yy - 150) * 1. - 40) + 20 * (yy > 190) + 20 * (yy < 95)), sstep(2.4, .6, np.maximum(np.abs(np.abs(xx - h / 2) - 62), 20. * ((yy < 160) | (yy > 215))))))
        if k in (0, 2): line(q, m + 60 * (k == 0), h - m - 60 * (k == 0), 56, 7, 3.0)
        y = top
        while y < h - 60: line(q, m, h - m - r.uniform(0, 1) ** 3 * 170, y, 4.2); y += (22, 26, 31, 24)[k]
        i, j = divmod(k, 2); ink[i * h:(i + 1) * h, j * h:(j + 1) * h] = q
    t = np.clip(.6 + .22 * lo + .15 * mid + .08 * fine, 0, 1); rgb = ramp(t, [(0, (.56, .49, .37)), (.6, (.735, .68, .56)), (1, (.82, .78, .67))]); damp = sstep(.15, .5, fbm(n, 6, 6, 5, 995)); rgb = mix(rgb, col(.52, .42, .28), damp * .35); finish(out, "NoticePaper", .6, mix(rgb, col(.13, .115, .125), ink * .82 * (1 - damp * .5)), mid * .1, .90 + .03 * fine, ao_px=(2, 4))

SOIL = register_material("M_BM_SoilTilled", 1., tex_soil); STRAW = register_material("M_BM_StrawPacked", .5, tex_straw); WILLOW = register_material("M_BM_WillowRod", .25, tex_willow); CANVAS = register_material("M_BM_SailCanvas", 1., tex_canvas); STRIPE = register_material("M_BM_ClothStriped", 1., tex_stripe)
BLUE = register_material("M_BM_PaintSlateBlue", 1., painted("PaintSlateBlue", 941, [(0, (.115, .165, .190)), (.5, (.190, .255, .280)), (1, (.300, .370, .385))], .14)); GREEN = register_material("M_BM_PaintSageGreen", 1., painted("PaintSageGreen", 951, [(0, (.150, .200, .145)), (.5, (.250, .310, .230)), (1, (.375, .435, .335))], .17))
GLAZE = register_material("M_BM_GlazedCeramic", .5, tex_glaze); TERRA = register_material("M_BM_Terracotta", .5, tex_terracotta); BRASS = register_material("M_BM_BrassAged", .5, tex_brass); WAX = register_material("M_BM_CandleWax", .25, tex_wax); PAPER = register_material("M_BM_NoticePaper", .6, tex_paper)
GLASS = register_material("M_BM_LampGlass", 1., kind="glass", color=(.86, .88, .80)); PANE = register_material("M_BM_PaneGlass", 1., kind="glass", color=(.74, .82, .78)); GLOW = register_material("M_BM_LampGlow", 1., kind="emissive", color=(1., .56, .22))
_get = core.get_material
def get_material(name, texdir):
    new = name not in bpy.data.materials; m = _get(name, texdir)
    if new and name == GLOW: p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Emission Color"].default_value = (1., .50, .18, 1); p.inputs["Emission Strength"].default_value = 9.
    if new and name in (GLASS, PANE): next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Alpha"].default_value = .35
    return m
core.get_material = get_material

# =====================================================================================
# Shared parts
# =====================================================================================
A = np.array; X, Y, Z = A([1., 0, 0]), A([0, 1., 0]), A([0, 0, 1.])
def small(zm, lens=70, fill=.72, up=.20, **k):
    """Camera for a prop smaller than half a metre, aimed at height zm."""
    return dict(dict(refs=False, lens=lens, eye=zm + up, target_z=zm, fill=fill), **k)
def hung(zm, lens=70, fill=.80, up=.08, **k): return small(zm, lens, fill, up, **{**dict(ground=False), **k})
KIT = dict(step=(.16, .05, .05), r=.006, amp=.0018, chips=.005, grime=.55)
def res(b, hulls=(), pivot="centre of the base at ground level", view=None, **k): v = dict(ground_z=0.); v.update(view or {}); return dict(buf=b, hulls=list(hulls), pivot=pivot, view=v, **k)
def weather(b, damp=.35, moss=.5, top=.4, seed=0):
    """Splash zone at the foot, moss on the side away from the fixed sun (-X, +Y). Call before leaves are added."""
    def fn(V, C): C = C.copy(); n = noise3(V * 3.1 + seed % 77, 5) * .5 + noise3(V * 11 + seed % 53, 6) * .25; k = sstep(top, 0, V[:, 2]); C[:, 2] = np.clip(C[:, 2] + .45 * k * (1 + n), 0, 1); C[:, 0] = np.maximum(C[:, 0], damp * k); C[:, 1] = np.clip(C[:, 1] + moss * k * (.35 + n), 0, .9); return C
    return b.paint(fn)
def sheet(b, G, mat, seed, t=.003, **k): return slab_grid(b, G, t, mat, seed, **{**dict(grime=.25), **k})
def bar(b, p0, p1, r, seed, mat=TIMBER, seg=9, wob=.01, taper=.15, n=None, **k):
    """Round pole with a slight natural bend and closed ends."""
    p0, p1 = A(p0, float), A(p1, float); L = np.linalg.norm(p1 - p0); n = n or max(4, int(L / .18)); q = path(seed, [p0, (p0 + p1) / 2 + np.random.default_rng(seed).normal(0, wob, 3), p1], wob, n); return tube(b, q, r * np.linspace(1 + taper / 2, 1 - taper / 2, n), mat, seg, seed, amp=r * .10, freq=9, **k)
def rope_line(b, p0, p1, sag, r, seed, mat=ROPE, n=22, seg=7): p0, p1 = A(p0, float), A(p1, float); t = np.linspace(0, 1, n); return tube(b, p0 + (p1 - p0) * t[:, None] - Z * (4 * sag * t * (1 - t))[:, None], r, mat, seg, seed)
def wrap(b, c, axis, R, r, turns, pitch, seed, mat=ROPE): B = basis(axis); a = np.linspace(0, turns * 2 * np.pi, int(turns * 14) + 1); return tube(b, A(c, float) + np.cos(a)[:, None] * B[:, 0] * R + np.sin(a)[:, None] * B[:, 1] * R + ((a / (2 * np.pi) - turns / 2) * pitch)[:, None] * B[:, 2], r, mat, 6, seed, grime=.6)
def flame(b, c, h, seed=0): return lathe(b, [(0, 0), (h * .16, h * .10), (h * .21, h * .28), (h * .15, h * .55), (h * .05, h * .85), (0, h)], c, n=10, mat=GLOW, seed=seed, closed=False)
def soil_disc(b, prof_r, z, seed, dome=.03, n=20, m=6, hole=0.):
    """Domed soil inside a round or oval rim. prof_r(theta) -> radius."""
    th = np.arange(n) * 2 * np.pi / n; R = prof_r(th); V = [(0, 0, z + dome)]; rg = np.random.default_rng(seed)
    for k in range(1, m + 1): f = k / m; V += [(R[i] * f * math.cos(th[i]), R[i] * f * math.sin(th[i]), z + dome * (1 - f * f) + (rg.uniform(-.012, .012) if k < m else 0)) for i in range(n)]
    V = A(V); F = [(0, 1 + i, 1 + (i + 1) % n, -1) for i in range(n)] + [(1 + (k - 1) * n + i, 1 + k * n + i, 1 + k * n + (i + 1) % n, 1 + (k - 1) * n + (i + 1) % n) for k in range(1, m) for i in range(n)]; F = A(F); q = np.where(F < 0, F[:, :1], F); return b.add(V, F, V[q][..., :2], [.15, 0, .3, .5], SOIL)
def hexlamp(b, c, R, h, seed, sides=6, roof=COPPER, mat=IRON, fl=.09, finial=True):
    """Glazed lantern: tray, corner bars, glass, burner, flame, vented roof. c = underside of the tray. Returns the top height."""
    c = A(c, float); ph = np.pi / sides if sides == 4 else 0; n = sides; a = np.arange(n) * 2 * np.pi / n; rim = lambda r, z: [(c[0] + r * math.cos(t), c[1] + r * math.sin(t), c[2] + z) for t in a]; z0, z1 = h * .10, h * .70
    def ring(prof, m, closed=False): return lathe(b, prof, c, n=n, mat=m, seed=seed, closed=closed, grime=.5)
    ring([(0, 0), (R * .55, 0), (R * .98, z0 * .55), (R * .98, z0), (0, z0)], mat); [beam(b, p, q, .013, .013, mat, key_seed(seed, i), r=.002, step=.2, amp=0.) for i, (p, q) in enumerate(zip(rim(R * .90, z0 - .003), rim(R * .90, z1 + .003)))]
    lathe(b, [(R * .80, z1), (R * .80, z0), (R * .82, z0), (R * .82, z1)], c, n=n, mat=GLASS, seed=seed, closed=True); ring([(0, z1), (R * 1.16, z1 - .004), (R * 1.16, z1 + .010), (R * .62, h * .86), (R * .40, h * .88), (R * .40, h * .93), (R * .52, h * .935), (R * .50, h * .95), (R * .10, h), (0, h)], roof)
    lathe(b, [(0, z0), (R * .30, z0), (R * .30, z0 + .028), (R * .12, z0 + .045), (R * .12, z0 + .055), (0, z0 + .055)], c, n=12, mat=BRASS, seed=seed, closed=False); flame(b, c + Z * (z0 + .052), fl, seed)
    if finial: lathe(b, [(0, h - .004), (.010, h - .004), (.008, h + .012), (.016, h + .024), (.009, h + .038), (0, h + .050)], c, n=10, mat=roof, seed=seed, closed=False)
    return c[2] + h
def glyph(b, kind, c, s, seed, mat=IRON, out=(0, -1, 0)):
    """Small raised pictograms of our own: wave, leaf, house, fish, bell, bread."""
    fr = frame(c, out); P = lambda pts, d=.006: prism(b, A(pts, float) * s, (fr[0] + fr[1][:, 2] * d, fr[1]), d + .002, mat, seed, grime=.3); el = lambda x, y, a, b_, r=0., n=14: [(x + a * math.cos(t) * math.cos(r) - b_ * math.sin(t) * math.sin(r), y + a * math.cos(t) * math.sin(r) + b_ * math.sin(t) * math.cos(r)) for t in np.arange(n) * 2 * np.pi / n]
    if kind == "wave":
        for k in range(3): t = np.linspace(-.5, .5, 15); q = np.stack([t, .10 * np.sin(t * 4 * np.pi) + (k - 1) * .28, 0 * t], 1) * s; tube(b, q @ fr[1].T + fr[0] + fr[1][:, 2] * .002, .045 * s, mat, 6, seed)
    if kind == "leaf": P(el(.05, .08, .42, .20, .8)); P([(-.45, -.42), (-.38, -.45), (-.16, -.12), (-.22, -.09)])
    if kind == "house": P([(-.32, -.42), (.32, -.42), (.32, .08), (-.32, .08)]); P([(-.46, .08), (.46, .08), (0, .48)])
    if kind == "fish": P(el(.06, 0, .36, .18)); P([(-.26, 0), (-.5, -.22), (-.42, 0), (-.5, .22)][::1] if False else [(-.24, 0), (-.5, .22), (-.5, -.22)])
    if kind == "bell": P([(-.30, -.28), (.30, -.28), (.20, .10), (.10, .30), (-.10, .30), (-.20, .10)]); P([(-.40, -.36), (.40, -.36), (.40, -.28), (-.40, -.28)]); P(el(0, .38, .08, .08)); P(el(0, -.42, .08, .06))
    if kind == "bread": P(el(0, 0, .44, .26)); [tube(b, (A([(x - .06, .16, 0), (x + .06, -.16, 0)]) * s) @ fr[1].T + fr[0] + fr[1][:, 2] * .007, .03 * s, mat, 5, seed) for x in (-.2, 0, .2)]
    return b

# ---- vegetables and garden plants ---------------------------------------------------
def cabbage(b, seed, c, R, cell="pale"):
    c = A(c, float); rosette(b, seed, 17, R * 1.05, R * 1.15, cell, FINE, (.40, 1.20), .35, .0, center=c, cup=.30, droop=.10, sizes=(.75, 1.1)); rosette(b, seed + 1, 8, R * .72, R * .78, "creeper", FINE, (.05, .42), -.35, .0, center=c + Z * R * .08, cup=.45, droop=-.30, sizes=(.9, 1.05)); ball(b, c + Z * R * .36, R * .36, "pale", seed, 2, .9)
def lettuce(b, seed, c, R): rosette(b, seed, 26, R, R * .90, "creeper", FINE, (.05, 1.15), .5, .0, center=A(c, float), cup=.22, droop=.35, sizes=(.6, 1.05))
def chard(b, seed, c, H): rosette(b, seed, 11, H * .62, H * .34, "dock", FINE, (.08, .62), .35, H * .45, center=A(c, float), cup=.12, droop=.35, stalkcell="stalk_red")
def carrots(b, seed, c, H): g = np.random.default_rng(seed); n = 8; az = g.uniform(0, 6.28, n); T = [arc(A(c, float), a, g.uniform(.05, .5), g.uniform(.3, .9), H * g.uniform(.7, 1.1), 6) for a in az]; [limb(b, q, np.linspace(.0022, .001, 6), ATLAS, seed + i, seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .7)) for i, q in enumerate(T)]; p = np.concatenate([q[2:] for q in T]); d = np.concatenate([np.gradient(q, axis=0)[2:] for q in T]); sprigs(b, p, nrm(d + g.normal(0, .3, d.shape)), 7, .07, .038, .012, ("fern",), seed + 9, (A(c, float) + Z * H * .4, (H * .5,) * 3), LEAF4, shade=.25)
def leeks(b, seed, c, H, n=9): g = np.random.default_rng(seed); spikes(b, [A(c, float) - Z * .02], [A(c, float) + Z * H * .5], .013, CELL["petal_cream"], .2, .0); blades(b, np.repeat([A(c, float) + Z * H * .12], n, 0), np.arange(n) * np.pi + g.normal(0, .15, n), g.uniform(.08, .45, n), g.uniform(.5, 1.4, n), H * g.uniform(.8, 1.1, n), .030, CELL["succulent"], seed, 5, twist=.1)
def mound(b, seed, c, R, H, cells, L, W, n, k=7, tpl=LEAF4):
    g = np.random.default_rng(seed); a = g.uniform(0, 6.283, n); u = g.uniform(0, 1, n) ** .55; d = nrm(np.stack([np.cos(a) * u, np.sin(a) * u, np.sqrt(1 - u * u * .92)], 1)); c = A(c, float); q = c + d * [R * .72, R * .72, H * .72]; [limb(b, [c - Z * .02, c + (p - c) * .5 + Z * H * .06, p], [.004, .003, .0018], BARK_OAK, seed + i, k_sp=99, sp=(.08, .2), sway=(0, .4)) for i, p in enumerate(q[::3])]; return sprigs(b, q, nrm(d + g.normal(0, .25, d.shape)), k, H * .32, L, W, cells, seed + 1, (c, (R, R, H)), tpl, shade=.22, hang=0.)
def spires(b, seed, c, R, H, n, cell="petal_purple", stalk="stalk_green"):
    """Flower spikes in a tuft of radius R round c."""
    t_ = PBuf(); T, D, PH = stalks(t_, seed, n, R, H, stalk, .0016); g = np.random.default_rng(seed)
    for q, f in zip(T, PH): t = np.linspace(.58, 1, 11); p = np.stack([np.interp(t, np.linspace(0, 1, len(q)), q[:, j]) for j in range(3)], 1); sprigs(t_, p, nrm(g.normal(0, 1, p.shape) + UP * .8), 5, .013, .016, .009, (cell,), key_seed(seed, f), None, LEAF2, sway=.85, phase=f)
    return b.merge(t_.xform(t=A(c, float)))
def at(b, c, fn, *a, R=None, **k): t = PBuf(); fn(t, *a, **k); return b.merge(t.xform(np.eye(3) if R is None else R, A(c, float)))

# ---- forged parts ---------------------------------------------------------------------
IK = dict(r=.002, step=.12, amp=.0006, grime=.6)
def twist(b, x, y, z0, z1, w, turns, seed, mat=IRON):
    """Square bar standing upright, twisted in its middle part."""
    q = Buf(); beam(q, (0, 0, z0), (0, 0, z1), w, w, mat, seed, up=X, r=.0025, step=.022, amp=.0004, grime=.6); s, e = z0 + .18 * (z1 - z0), z1 - .18 * (z1 - z0)
    def f(V): a = turns * 2 * np.pi * np.clip((V[:, 2] - s) / (e - s), 0, 1); c, n = np.cos(a), np.sin(a); return np.stack([V[:, 0] * c - V[:, 1] * n, V[:, 0] * n + V[:, 1] * c, V[:, 2]], 1)
    q.deform(f); return b.merge(q.xform(t=(x, y, 0)))
def scroll(b, c, u, v, R, turns, r, seed, mat=IRON, a0=0., tail=None):
    """Forged spiral in the plane (u, v) round c, thinner towards its eye. tail = point the outer end runs to."""
    a = np.linspace(0, turns * 2 * np.pi, int(26 * turns)); rr = R * (1 - .80 * a / a[-1]); q = A(c, float) + np.cos(a + a0)[:, None] * rr[:, None] * A(u, float) + np.sin(a + a0)[:, None] * rr[:, None] * A(v, float); w = np.linspace(1, .62, len(q)) * r
    if tail is not None: t = np.linspace(0, 1, 9)[:-1, None]; m = q[0] - (q[1] - q[0]) / np.linalg.norm(q[1] - q[0]) * np.linalg.norm(A(tail, float) - q[0]) * .45; T = A(tail, float); h = (1 - t) ** 2 * T + 2 * t * (1 - t) * m + t * t * q[0]; q = np.vstack([h, q]); w = np.r_[np.full(8, r), w]
    return tube(b, q, w, mat, 7, seed, grime=.6)
def octa(b, R, z0, z1, seed, mat=LIME, cham=.03, c=(0, 0, 0), **k): return lathe(b, [(0, z0), (R - .008, z0), (R, z0 + .008), (R, z1 - cham), (R - cham, z1), (0, z1)], c, n=8, mat=mat, seed=seed, closed=False, **{**dict(grime=.55, moss=.1), **k})
