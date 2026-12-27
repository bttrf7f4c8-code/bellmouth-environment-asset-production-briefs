"""Shared parts of the second home set: cloths, rugs and pictures drawn for it, and the shapes several pieces use.

Rooms: z = 0 is the floor, y = 0 the wall face, everything opens to -Y (Unreal: +Y)."""
from kit_base import *
from kit_base import cloak
from orra_textiles import *
import kit_tint
from kit_tint import tint_instance
CAT = "Homes, textiles and interiors"
HV = dict(az=-118, eye=1.5, fill=.80)
FLOOR = "centre at floor level; it opens to -Y (Unreal: +Y)"
XZY = np.stack([X, Z, -Y], 1)                                                                   # front frame: u = +X, v = +Z, w = towards -Y

# =====================================================================================
# Cloths, rugs, pictures (all drawn here)
# =====================================================================================
OAT, RED, SLATE_, SAGE_, OCH = [(.42, .365, .275), (.66, .60, .49)], [(.235, .095, .068), (.415, .195, .140)], [(.100, .135, .160), (.215, .270, .300)], [(.150, .205, .155), (.290, .355, .270)], [(.360, .235, .095), (.560, .405, .190)]
def _pal(c, t, cols): rgb = np.zeros((*c.shape, 3), np.float32); [rgb.__setitem__(c == i, ramp(t, [(0, s[0]), (1, s[1])])[c == i]) for i, s in enumerate(cols)]; return rgb
def tex_quilt(out, n=1024):
    """Patchwork quilt, 6 x 6 patches of 15 cm that turn into a running tide line, hand quilted along the seams, 0.9 m."""
    y, x = np.mgrid[0:n, 0:n] / n; w, lo, mid, fine = canvas(n, 3501); i, j = (x * 6).astype(int), (y * 6).astype(int); u, v = x * 6 % 1, y * 6 % 1; flip = (i + j) % 2 == 0; up = np.where(flip, u + v < 1, u > v); g = np.random.default_rng(3502); a = g.permutation(np.r_[np.zeros(12, int), np.ones(8, int), np.full(8, 2), np.full(8, 3)]).reshape(6, 6); c = np.where(up, 0, a[j, i]); c = np.where(up & ((i + 2 * j) % 5 == 0), 4, c)
    e = np.minimum(np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)), np.abs(np.where(flip, u + v - 1, u - v)) / 1.414) * 150; puff = sstep(0, 26, e); st = np.abs(e - 9) < 1.1; dash = np.sin(2 * np.pi * np.where(flip, u - v, u + v) * 13) > 0; rgb = _pal(c, np.clip(.5 + .28 * lo + .22 * mid + .08 * fine, 0, 1), [OAT, RED, SLATE_, SAGE_, OCH]); rgb *= (.90 + .12 * w)[..., None]; rgb = mix(rgb, col(.70, .64, .53), (st & dash) * .75); rgb *= (.80 + .20 * sstep(0, 3, e))[..., None]
    finish(out, "QuiltPatch", .9, rgb, puff * 5.0 - st * .7 + w * .25 + mid * .6, .93 + .02 * fine, ao_px=(3, 10))
def tex_check(out, n=1024):
    """Woollen blanket cloth in a broad check of slate, oat and a thin ochre line, 1 m."""
    y, x = np.mgrid[0:n, 0:n] / n; w, lo, mid, fine = canvas(n, 3511); b = lambda t: ((t * 5) % 1 < .5).astype(float); l = lambda t: np.maximum(sstep(.030, .022, np.abs((t * 5) % 1 - .25)), 0); k = b(x) + b(y); A_, B_, C_ = (ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), [(0, s[0]), (1, s[1])]) for s in (OAT, SLATE_, OCH)); rgb = mix(A_, B_, k / 2 * .92); tw = .5 + .5 * np.sin(2 * np.pi * (x + y) * 128); rgb = mix(rgb, C_, np.clip(l(x) + l(y), 0, 1) * (.55 + .35 * (tw > .5)))
    fuzz = fbm(n, 90, 90, 3, 3512); finish(out, "WoolCheck", 1., rgb * (.88 + .10 * tw + .10 * fuzz)[..., None], tw * .35 + fuzz * .9 + mid * .5, .95 + .02 * fine, ao_px=(2, 5))
def tex_oat(out, n=1024):
    """Plain undyed linen with slubs, 1 m; dyed cloths are tinted instances of it."""
    y, x = np.mgrid[0:n, 0:n] / n; w, lo, mid, fine = canvas(n, 3521); sl = sstep(.25, .6, fbm(n, 6, 150, 4, 3522)); t = np.clip(.52 + .16 * lo + .12 * mid + .10 * fine + .18 * sl, 0, 1); rgb = ramp(t, [(0, (.47, .425, .34)), (1, (.74, .69, .585))]); finish(out, "LinenOat", 1., rgb * (.90 + .12 * w)[..., None], w * .4 + sl * .3 + mid * .3, .90 + .03 * fine, ao_px=(2, 4))
def tex_rug_hall(out, n=2048):
    """One whole rug, 3.2 x 2.3 m on the unit square: rows of shells of the tide on slate, a border of sails."""
    y, x = np.mgrid[0:n, 0:n] / n; W_, H_ = 3.2, 2.3; lo, mid, fine = fbm(n, 3, 3, 5, 3531), fbm(n, 18, 18, 5, 3532), fbm(n, 230, 260, 2, 3533); w = .5 + .5 * np.sin(2 * np.pi * x * 376) * np.sin(2 * np.pi * y * 354); q = lambda v, s: np.floor(v / s) * s; X_, Y_ = q(x * W_ + mid * .003, .0085), q(y * H_ + lo * .003, .0100); e = np.minimum(np.minimum(X_, W_ - X_), np.minimum(Y_, H_ - Y_)); side = np.minimum(X_, W_ - X_) <= np.minimum(Y_, H_ - Y_); u = np.where(side, Y_, X_); c = np.full((n, n), 2)
    f = e >= .36; cx, cy = X_ - W_ / 2, Y_ - H_ / 2; P = .31; row = np.floor(cy / .155).astype(int); best = np.full((n, n), 9.); idx = np.zeros((n, n), int)
    for k in (0, 1): r_ = row + k; cxo = ((cx + (r_ % 2) * P / 2 + P / 2) % P) - P / 2; d = np.hypot(cxo, cy - r_ * .155) / .172; take = (d < 1) & (best > 1); best = np.where(take, d, best); idx = np.where(take, r_, idx)            # overlapping fans, the upper row on top
    ring = np.where(best < .22, 1, np.where(best < .32, 0, np.where(best < .56, 2, np.where(best < .66, 0, np.where(best < .90, np.where(idx % 3 == 0, 3, np.where(idx % 3 == 1, 1, 4)), 0))))); c = np.where(f, np.where(best <= 1, ring, 2), c)
    c[e < .040] = 1; c[(e >= .040) & (e < .060)] = 0; b_ = (e >= .060) & (e < .270); s = ((u + .0) / .23) % 1; h = (e - .060) / .21; sail = np.where(s < .5, h < .10 + 1.7 * s, h < .10 + 1.7 * (1 - s) * .55); c = np.where(b_, np.where(sail & (h > .10), np.where(s < .5, 0, 4), 3), c); c[(e >= .270) & (e < .290)] = 0; c[(e >= .290) & (e < .335)] = 1; c[(e >= .335) & (e < .36)] = 0
    rgb = _pal(c, np.clip(.5 + .30 * lo + .25 * mid, 0, 1), [OAT, RED, SLATE_, SAGE_, OCH]); abr = 1 + .06 * fbm(n, 1, 56, 3, 3534)[..., None]; wear = sstep(.10, .5, fbm(n, 4, 3, 5, 3535)); rgb = mix(rgb * abr, col(.45, .40, .32), wear * .20); finish(out, "RugShells", 2.7, rgb * (.82 + .24 * w)[..., None], w * 1.1 + mid * .4 + fine * .3, .95 + .02 * fine, ao_px=(2, 5))
def tex_rug_braid(out, n=1024):
    """Round rug of one long plait wound into a disc, 1.1 m on the unit square, 17 turns."""
    y, x = np.mgrid[0:n, 0:n] / n; dx, dy = (x - .5) * 2, (y - .5) * 2; r, th = np.hypot(dx, dy), np.arctan2(dy, dx); lo, mid, fine = fbm(n, 4, 4, 5, 3541), fbm(n, 24, 24, 4, 3542), fbm(n, 170, 170, 2, 3543); N = 17; t = r * N; k = np.floor(t).astype(int); v = t - k; m = np.maximum(np.round((k + .5) * 2 * np.pi * 1.15), 6); s = th / (2 * np.pi) * m; a = np.abs((s + .5 * (v - .5) * 1.4) % 1 - .5) * 2; bl = np.abs((s - .5 * (v - .5) * 1.4 + .5) % 1 - .5) * 2; strand = np.where(v < .5, a, bl); H = np.sqrt(np.clip(1 - (2 * v - 1) ** 2, 0, 1)) * (.55 + .45 * np.sqrt(np.clip(1 - strand ** 2, 0, 1)))
    seq = np.array([1, 1, 0, 3, 3, 0, 2, 2, 2, 0, 4, 1, 1, 0, 3, 2, 2, 2, 2]); c = seq[np.clip(k, 0, 18)]; mixd = (np.floor(s + (v > .5) * .5) % 3 == 0) & (c != 0); c = np.where(mixd, 0, c); rgb = _pal(c, np.clip(.5 + .28 * lo + .24 * mid + .10 * fine, 0, 1), [OAT, RED, SLATE_, SAGE_, OCH]) * (.55 + .50 * H)[..., None]; finish(out, "RugBraided", 1.1, rgb, H * 4. + mid * .5 + fine * .3, .94 + .02 * fine, ao_px=(3, 8))
def _sky(x, y, br, g, sun=(.74, .47), hz=.52, asp=1.33):
    sky = ramp(np.clip(1 - y / hz + br * .8 + .12 * g(1, 3, 7), 0, 1), [(0, (.82, .58, .32)), (.25, (.72, .53, .38)), (.6, (.44, .42, .45)), (1, (.235, .265, .325))]); s = np.exp(-(((x - sun[0]) * asp) ** 2 + (y - sun[1]) ** 2) / .0030); sky = mix(sky, col(.97, .78, .44), np.clip(s, 0, 1)); cl = sstep(.12, .42, g(2, 4, 12) + .2 * (y - .2)); return mix(sky, mix(col(.34, .33, .38) * np.ones((*x.shape, 3)), col(.78, .54, .36) * np.ones((*x.shape, 3)), np.clip(1.2 - np.abs(x - sun[0]) * 1.6, 0, 1)), cl * .55)
def _poly(x, y, P):
    P = np.asarray(P, float); m = np.ones(x.shape, bool); d0, d1 = P[1] - P[0], P[2] - P[1]; s = np.sign(d0[0] * d1[1] - d0[1] * d1[0]); [np.logical_and(m, ((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])) * s > 0, out=m) for a, b in zip(P, np.roll(P, -1, 0))]; return m
def _boat(rgb, x, y, c, s, asp, br, sail=(.40, .165, .105), hull=(.150, .205, .155)):
    """Little work boat with one lug sail, painted flat."""
    u, v = (x - c[0]) * asp / s, (y - c[1]) / s; k = (1 + br * 4)[..., None]
    for P, cl in ((((-1, 0), (1, -.10), (.72, .34), (-.78, .34)), hull), (((-.98, -.02), (1, -.12), (.96, -.03), (-.95, .07)), (.62, .55, .42)), (((-.05, -.10), (.02, -.10), (.02, -2.2), (-.05, -2.2)), (.20, .15, .10)), (((-.62, -.35), (.72, -.45), (.42, -1.95), (-.22, -2.25)), sail)): rgb = np.where(_poly(u, v, P)[..., None], col(*cl) * k, rgb)
    return rgb
def tex_panorama(out, n=2048):
    """Painted bay in one wide picture, 2.4 x 0.8 m on the unit square: headland town, bridge, boats, low sun. Three panels show a third each."""
    y, x = np.mgrid[0:n, 0:n] / n; g = lambda s, fx=6, fy=4, o=5: fbm(n, fx, fy, o, 3550 + s); br = g(3, 160, 24, 3) * .06 + g(4, 60, 90, 3) * .05; asp = 3.; rgb = _sky(x, y, br, g, (.60, .455), .50, asp); L = lambda pts: np.interp(x[0], *zip(*pts))
    sea = ramp(np.clip((y - .5) / .42 + .30 * g(5, 14, 60, 4) + br, 0, 1), [(0, (.50, .44, .36)), (.4, (.245, .280, .290)), (1, (.110, .155, .180))]); glit = sstep(.05, .22, g(6, 40, 110, 4) - np.abs(x - .60) * 2.0) * (y > .5) * (y < .88); rgb = np.where((y > .5)[..., None], mix(sea, col(.90, .68, .40), glit * .75), rgb)
    for h, c, s, low in ((L([(0, .47), (.2, .45), (.42, .49), (.5, .51), (.78, .50), (.88, .44), (1, .42)]), (.36, .35, .37), 7, .503), (L([(0, .36), (.10, .33), (.24, .40), (.36, .47), (.44, .53), (1, .53)]), (.22, .225, .215), 8, .515), (L([(0, .60), (.70, .60), (.80, .52), (.90, .44), (1, .39)]), (.255, .245, .19), 9, .60)): p = h + .012 * g(s, 24, 9)[0]; m = (y > p[None]) & (y < low); rgb = np.where(m[..., None], np.array(c)[None, None] * (1 + br * 4 + .15 * g(s + 20, 50, 20))[..., None], rgb)
    r = np.random.default_rng(3559)
    for i in range(30):                                                             # the town on the left headland, warm walls and red or slate roofs
        hx = .035 + i * .0128 + r.uniform(-.003, .003); base = np.interp(hx, [0, .10, .24, .36, .44], [.44, .43, .475, .505, .512]) - (i % 3) * .020; hw, hh = r.uniform(.010, .017), r.uniform(.030, .058); m = (np.abs(x - hx) < hw / 2) & (y < base) & (y > base - hh); rf = (y < base - hh) & (y > base - hh - .022 * (1 - np.abs(x - hx) / (hw * .62))) & (np.abs(x - hx) < hw * .62); wn = m & (np.abs((x - hx) / hw) < .28) & (np.abs((x - hx) / hw * 6 % 1 - .5) < .22) & (np.abs((base - y) / .017 % 1 - .5) < .22); rgb = np.where(m[..., None], col(.60, .52, .41) * (1 + br * 3)[..., None] * r.uniform(.85, 1.08), rgb); rgb = np.where(rf[..., None], (col(.37, .18, .125) if i % 4 else col(.20, .23, .255)) * (1 + br * 3)[..., None], rgb); rgb = np.where(wn[..., None], col(.86, .62, .30) if i % 5 == 0 else col(.17, .165, .16), rgb)
    for k in range(4): cx = .765 + k * .034; m = (y > .505) & (y < .56) & (np.abs(x - cx) < .017); a = ((x - cx) * asp / .040) ** 2 + ((y - .565) / .045) ** 2 < 1; rgb = np.where((m & ~a)[..., None], col(.50, .45, .37) * (1 + br * 4)[..., None], rgb)              # stone bridge to the right shore
    for c, s, sl in (((.47, .60), .030, (.40, .165, .105)), ((.545, .555), .018, (.52, .43, .31)), ((.665, .66), .044, (.40, .165, .105)), ((.33, .70), .036, (.55, .41, .20))): rgb = _boat(rgb, x, y, c, s, asp, br, sl)
    sh = L([(0, .80), (.18, .84), (.4, .93), (.7, .97), (.9, .90), (1, .86)]) + .012 * g(10, 24, 8)[0]; m = y > sh[None]; rgb = np.where(m[..., None], ramp(np.clip(.4 + .5 * g(11, 60, 40) + br * 3, 0, 1), [(0, (.115, .130, .080)), (.6, (.245, .245, .135)), (1, (.45, .39, .21))]), rgb); finish(out, "PaintedPanorama", 1.4, np.clip(rgb, .02, .98), br * 6 + g(12, 200, 30, 2) * .4, .58 + .08 * g(13, 9, 9), ao_px=(2, 4))
def tex_smallpics(out, n=1024):
    """Atlas of four small pictures: a red-sailed boat, a fern on paper, evening hills, a jug with two fruits."""
    m = n // 2; y, x = np.mgrid[0:m, 0:m] / m; g = lambda s, fx=4, fy=4, o=5: fbm(m, fx, fy, o, 3570 + s); br = g(3, 60, 26, 3) * .06 + g(4, 24, 60, 3) * .05; k = (1 + br * 3)[..., None]
    a = _sky(x, y, br, g, (.30, .50), .58, 1.); a = np.where((y > .56)[..., None], ramp(np.clip((y - .56) / .4 + .3 * g(5, 6, 50, 4), 0, 1), [(0, (.50, .44, .36)), (.5, (.23, .27, .285)), (1, (.11, .155, .18))]), a); a = _boat(a, x, y, (.56, .68), .24, 1., br)
    b = ramp(np.clip(.6 + .2 * g(6) + br, 0, 1), [(0, (.56, .50, .40)), (1, (.78, .73, .62))]) ; sx = .50 + .10 * (y - .5) ** 2 * 2 - .02; stem = (np.abs(x - sx) < .006) & (y > .12) & (y < .92); b = np.where(stem[..., None], col(.20, .23, .13), b); t = (y - .14) / .74
    for s_ in (-1, 1):
        q = ((y + .42 * np.abs(x - sx) - .16) * 17); i = np.floor(q); f = q - i; reach = .33 * np.sin(np.clip((i + 1) / 13.5, 0, 1) * np.pi * .86 + .32); d = (x - sx) * s_; leaf = (d > 0) & (d < reach) & (i >= 0) & (i < 12) & (np.abs(f - .5) < .40 * np.sqrt(np.clip(1 - d / np.maximum(reach, 1e-3), 0, 1))); b = np.where(leaf[..., None], mix(col(.155, .215, .115) * np.ones((m, m, 3)), col(.33, .38, .19) * np.ones((m, m, 3)), np.clip(.5 + g(7, 12, 12) + (f - .5), 0, 1)), b)
    c = _sky(x, y, br, g, (.66, .40), .52, 1.)
    for h0, am, s, cl in ((.44, .06, 11, (.40, .36, .38)), (.54, .07, 12, (.27, .285, .27)), (.68, .08, 13, (.21, .245, .15)), (.84, .05, 14, (.33, .29, .16))): p = h0 + am * np.sin(x[0] * 5 + s) + .02 * g(s, 8, 8)[0]; c = np.where((y > p[None])[..., None], np.array(cl)[None, None] * (1 + br * 4 + .18 * g(s + 6, 20, 20))[..., None], c)
    d = ramp(np.clip(.4 + .35 * g(15) + br * 2 - .5 * (x - .5), 0, 1), [(0, (.12, .135, .125)), (1, (.30, .29, .235))]); d = np.where((y > .70)[..., None], col(.44, .30, .17) * k * (1 + .2 * g(16, 3, 40))[..., None], d); yy = np.clip((y - .22) / .56, 0, 1); rad = np.interp(yy, [0, .06, .22, .45, .72, 1], [.095, .075, .065, .150, .175, .105]); u = (x - .42) / rad; jug = (np.abs(u) < 1) & (y > .22) & (y < .78); d = np.where(jug[..., None], ramp(np.clip(.75 - .55 * np.abs(u + .35) + br * 2, 0, 1), [(0, (.10, .15, .175)), (1, (.50, .56, .55))]), d); hd = np.hypot((x - .60) / .11, (y - .42) / .15); d = np.where(((np.abs(hd - 1) < .16) & (x > .50))[..., None], col(.22, .29, .31) * k, d)
    for cx, r, cl in ((.70, .085, (.62, .32, .12)), (.83, .070, (.42, .13, .085))): e = np.hypot(x - cx, y - .745 + r * .2) / r; d = np.where((e < 1)[..., None], np.array(cl) * (1.35 - .75 * np.hypot((x - cx) / r + .35, (y - .745) / r + .45))[..., None], d)
    v = np.vstack([np.hstack([a, b]), np.hstack([c, d])]); finish(out, "PaintedSmall", .6, np.clip(v, .02, .98).astype(np.float32), np.tile(br, (2, 2)) * 6, .60 + .06 * np.tile(g(17), (2, 2)), ao_px=(2, 4))
def tex_screen(out, n=2048):
    """Painted folding screen, 2.6 x 1.3 m on the unit square: a marsh at the coast in flat painted steps, a low sun, reeds, grey waders. Five leaves show a fifth each."""
    y, x = np.mgrid[0:n, 0:n] / n; asp = 2.; g = lambda s, fx=6, fy=4, o=5: fbm(n, fx, fy, o, 3590 + s); br = g(1, 120, 60, 3); hz = .585; r = np.random.default_rng(3599); sd = np.hypot((x - .37) * asp, y - hz)
    k = np.clip((hz - y) / hz * .72 + sd * .22 + .05 * g(2, 3, 5), 0, 1) * 7; k = (np.floor(k) + sstep(.80, 1., k % 1)) / 7; rgb = ramp(k, [(0, (.83, .63, .38)), (.18, (.74, .54, .38)), (.45, (.53, .47, .44)), (.72, (.385, .40, .435)), (1, (.27, .31, .36))]) * (1 + .10 * br)[..., None]          # evening sky in flat painted steps
    rgb = np.where((sd < .115)[..., None], col(.90, .73, .43) * (1 + .06 * br)[..., None], rgb); cl = (np.abs(y - .20 - .030 * np.sin(x * 7 + 1) - .02 * g(3, 5, 3)) < .016 * np.clip(np.sin(x * 9.4 + .6), 0, 1)) | (np.abs(y - .345 - .018 * np.sin(x * 11)) < .011 * np.clip(np.sin(x * 12.6 + 3.2), 0, 1)); rgb = np.where(cl[..., None], col(.76, .56, .42) * (1 + .1 * br)[..., None], rgb)
    for pts, c, s_ in (([(0, .47), (.10, .50), (.22, .565), (.27, .60), (.60, .60), (.70, .555), (.84, .50), (1, .47)], (.40, .385, .405), 5), ([(0, .52), (.07, .535), (.15, .60), (.78, .60), (.90, .55), (1, .53)], (.275, .31, .285), 6)): p = np.interp(x[0], *zip(*pts)) + .008 * g(s_, 20, 9)[0]; m = (y > p[None]) & (y < hz + .004); rgb = np.where(m[..., None], np.array(c)[None, None] * (1 + .15 * br)[..., None], rgb)
    wat = y > hz; dp = np.clip((y - hz) / (1 - hz), 0, 1); rgb = np.where(wat[..., None], ramp(np.clip(dp * .9 + .12 * g(7, 5, 30) + .1 * br, 0, 1), [(0, (.56, .47, .37)), (.35, (.31, .345, .335)), (1, (.165, .215, .225))]), rgb)
    for i in range(330):                                                            # short level strokes on the water, bright under the sun
        v = r.random() ** .8; y0 = hz + .012 + v * (.985 - hz); near = r.random() < .45; x0 = r.normal(.37, .035 + .05 * v) if near else r.random(); L = r.uniform(.008, .030) * (1 + v); m = (np.abs(x - x0) < L) & (np.abs(y - y0) < (.0016 + .0026 * v) * np.sqrt(np.clip(1 - ((x - x0) / L) ** 2, 0, 1))); rgb = np.where(m[..., None], col(.84, .64, .38) if near else col(*((.44, .47, .44) if i % 2 else (.115, .165, .18))), rgb)
    for i in range(74):                                                             # reeds in clumps
        cl = r.choice([.03, .10, .55, .62, .90, .97]); x0 = cl + r.normal(0, .022); H = r.uniform(.28, .62); base = .86 + r.uniform(-.05, .10); bnd = r.normal(0, .05); t = np.clip((base - y) / H, 0, 1); cx = x0 + bnd * t ** 2; m = (y < base) & (y > base - H) & (np.abs(x - cx) < .0016 * (1.2 - t * .7)); c = col(*((.165, .205, .130) if i % 3 else (.29, .29, .16))); rgb = np.where(m[..., None], c, rgb)
        if i % 3 == 0: m = (np.abs(x - cx) < .0040) & (y > base - H) & (y < base - H + .055); rgb = np.where(m[..., None], col(.27, .165, .095), rgb)
        else: s_ = r.choice([-1, 1]); y1 = base - H * r.uniform(.3, .7); d = (x - (x0 + bnd * ((base - y1) / H) ** 2)) * s_ * asp; yl = y1 - .55 * d + 2.6 * d ** 2; m = (d > 0) & (d < .20) & (np.abs(y - yl) < .0085 * np.sqrt(np.clip(d / .03, 0, 1)) * np.clip(1 - d / .20, 0, 1)); rgb = np.where(m[..., None], c * 1.15, rgb)
    for bx, by, s, f in ((.205, .66, .115, 1), (.305, .72, .095, -1), (.445, .69, .125, 1), (.765, .67, .135, -1), (.835, .73, .100, 1)):             # grey waders with a rust breast
        u, v = (x - bx) * asp / s * f, (y - by) / s; body = (u / .52) ** 2 + ((v + .10 * u) / .27) ** 2 < 1; wing = (u < -.18) & (((u + .30) / .50) ** 2 + ((v - .02 + .16 * u) / .17) ** 2 < 1); nk = np.linspace(0, 1, 60); nx, ny = .40 + .24 * nk + .05 * np.sin(nk * 5.5), -.08 - .62 * nk; box = (np.abs(u) < 1.2) & (v > -1.5) & (v < 1.6); near = np.full(x.shape, 9.); idx = np.nonzero(box); near[idx] = np.min(np.hypot(u[idx][:, None] - nx, v[idx][:, None] - ny) / (.150 - .070 * nk), 1)
        head = ((u - nx[-1] - .06) / .13) ** 2 + ((v - ny[-1]) / .085) ** 2 < 1; beak = (u > nx[-1] + .14) & (u < nx[-1] + .56) & (np.abs(v - ny[-1] - .10 * (u - nx[-1] - .14)) < .032 * (1 - (u - nx[-1] - .14) / .42)); legs = ((np.abs(u + .02 - .06 * v) < .020) | (np.abs(u - .16 + .10 * (v - .6)) < .020)) & (v > .15) & (v < 1.05); breast = body & (u > .10 - .5 * v)
        rgb = np.where(legs[..., None], col(.24, .18, .125), rgb); rgb = np.where((body | (near < 1) | head)[..., None], col(.42, .455, .455) * (1 + .10 * br - .16 * np.clip(v, -.3, .4))[..., None], rgb); rgb = np.where(wing[..., None], col(.205, .235, .25), rgb); rgb = np.where(breast[..., None], col(.50, .30, .185) * (1 + .12 * br)[..., None], rgb); rgb = np.where(beak[..., None], col(.185, .155, .125), rgb)
    finish(out, "PaintedScreen", 1.8, np.clip(rgb, .02, .98), br * .25 + g(9, 220, 220, 2) * .15, .66 + .06 * g(8, 9, 9), ao_px=(2, 4))
QUILT = register_material("M_BM_QuiltPatch", .9, tex_quilt); CHECK = register_material("M_BM_WoolCheck", 1., tex_check); FLAX = register_material("M_BM_LinenOat", 1., tex_oat); RUGH = register_material("M_BM_RugShells", 2.7, tex_rug_hall); RUGR = register_material("M_BM_RugBraided", 1.1, tex_rug_braid); PANO = register_material("M_BM_PaintedPanorama", 1.4, tex_panorama); PICS = register_material("M_BM_PaintedSmall", .6, tex_smallpics); SCREEN = register_material("M_BM_PaintedScreen", 1.8, tex_screen)
SAGEL = tint_instance(FLAX, "Sage", (.49, .60, .63), False); SLATEL = tint_instance(FLAX, "Slate", (.34, .47, .56), False); OCHL = tint_instance(FLAX, "Ochre", (.90, .62, .30), False)

# =====================================================================================
# Shapes
# =====================================================================================
def face(o, out):
    """Frame of a vertical front: u to the right seen from outside, v up, w outwards."""
    n = unit(out); return A(o, float), np.stack([np.cross(Z, n), Z, n], 1)
from orra_core import cap_tris
def slab(b, poly, fr, t, mat, seed, r=.006, uvang=0., grime=.35, rings=3):
    """Shaped board with rounded edges: poly in the frame's u v plane, front at w = 0, body to -t."""
    p = A(poly, float); p = p if poly_area(p) > 0 else p[::-1]; n = len(p); d = np.roll(p, -1, 0) - p; nn = np.stack([d[:, 1], -d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None]; m = nn + np.roll(nn, 1, 0); m = m / np.maximum((m * nn).sum(1), .35)[:, None]; a = np.linspace(0, np.pi / 2, rings); R_ = []
    for q in a: R_.append(np.c_[p - m * r * (1 - math.sin(q)), np.full(n, -r * (1 - math.cos(q)))])
    for q in a[::-1]: R_.append(np.c_[p - m * r * (1 - math.sin(q)), np.full(n, -t + r * (1 - math.cos(q)))])
    V = np.concatenate(R_); k = len(R_); i = np.arange(n); j = (i + 1) % n; F = [np.stack([e * n + i, (e + 1) * n + i, (e + 1) * n + j, e * n + j], 1) for e in range(k - 1)]; s = np.r_[0, np.cumsum(np.linalg.norm(d, axis=1))]; T = TILE_M[mat]; g = np.random.default_rng(seed); o = g.random(2); ca, sa = math.cos(uvang), math.sin(uvang); W_ = A([[ca, sa], [-sa, ca]]); U = []
    hz = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A([q[0] for q in R_]), axis=0), axis=1))]
    for e in range(k - 1): U.append(np.stack([np.c_[s[i], 0 * i + hz[e]], np.c_[s[i], 0 * i + hz[e + 1]], np.c_[s[i + 1], 0 * i + hz[e + 1]], np.c_[s[i + 1], 0 * i + hz[e]]], 1) / T + o)
    c = p.mean(0); V = np.vstack([V, [[*c, 0], [*c, -t]]]); u2 = np.vstack([p, c[None]]) @ W_ / T + o; f0 = np.stack([i, j, 0 * i + k * n, 0 * i - 1], 1); f1 = np.stack([(k - 1) * n + j, (k - 1) * n + i, 0 * i + k * n + 1, 0 * i - 1], 1); U += [np.stack([u2[i], u2[j], u2[0 * i + n], u2[i]], 1), np.stack([u2[j], u2[i], u2[0 * i + n], u2[j]], 1)]
    q = R_[0][:, :2] - c; q1 = np.roll(q, -1, 0)
    if (q[:, 0] * q1[:, 1] - q[:, 1] * q1[:, 0]).min() < 1e-9: h = np.asarray(cap_tris(R_[0][:, :2]))[:, :3].astype(int); z = 0 * h[:, 0] - 1; V = V[:-2]; f0 = np.c_[h, z]; f1 = np.c_[(k - 1) * n + h[:, ::-1], z]; U = U[:-2] + [u2[h[:, [0, 1, 2, 0]]], u2[h[:, [2, 1, 0, 2]]]]      # outline with inward corners: cut into triangles instead of a fan
    V = V @ A(fr[1], float).T + A(fr[0], float); return b.add(V, np.vstack(F + [f0, f1]), np.concatenate(U), vcol(V, seed, grime), mat)
def halfround(R, n=18, a0=np.pi, a1=2 * np.pi): return [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(a0, a1, n)]
def superell(a, c, p=3., n=36): t = np.arange(n) * 2 * np.pi / n; return np.stack([a * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** (2 / p), c * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** (2 / p)], 1)
def drawer(b, fr, u0, u1, v0, v1, mat, seed, pull="cup", bead=True, t=.024, open_=0., depth=.36, fill=None):
    """Drawer front with a scratch bead and brass pulls; open_ > 0 pulls it out and shows the box."""
    O, R = A(fr[0], float) + A(fr[1], float)[:, 2] * open_, A(fr[1], float); P = lambda u, v, w=0.: O + R @ A([u, v, w]); n = R[:, 2]; ex, w, h = R[:, 0], u1 - u0, v1 - v0; beam(b, P(u0, (v0 + v1) / 2, .004), P(u1, (v0 + v1) / 2, .004), t, h, mat, seed, **{**CK, "r": .006})
    if bead: e = .024; w0 = .0165; [beam(b, P(*p, w0), P(*q, w0), .006, .008, mat, key_seed(seed, "bd", i), up=(R[:, 1] if i < 2 else ex), **{**OK, "r": .002, "amp": 0.}) for i, (p, q) in enumerate((((u0 + e, v0 + e), (u1 - e, v0 + e)), ((u0 + e, v1 - e), (u1 - e, v1 - e)), ((u0 + e, v0 + e), (u0 + e, v1 - e)), ((u1 - e, v0 + e), (u1 - e, v1 - e))))]
    xs = [(u0 + u1) / 2] if w < .62 else [u0 + w * .24, u1 - w * .24]
    for x in xs:
        p = P(x, (v0 + v1) / 2, .016)
        if pull == "cup": q = PBuf(); cup_pull(q, (0, 0, 0), key_seed(seed, x)); b.merge(q.xform(np.stack([ex, -n, R[:, 1]], 1), p))
        else: rnd(b, [(0, 0), (.009, 0), (.008, .010), (.017, .018), (.020, .026), (.014, .033), (0, .035)], p, OILED if pull == "wood" else CREAM, key_seed(seed, "kn", x), 18, axis=n)
    if open_ > 0:
        L = open_ + .02
        for u in (u0 + .014, u1 - .014): beam(b, P(u, (v0 + v1) / 2 - .01, -.008), P(u, (v0 + v1) / 2 - .01, -L), h - .035, .012, OILED, key_seed(seed, "si", u), up=ex, **OK)
        beam(b, P((u0 + u1) / 2, v0 + .012, -.008), P((u0 + u1) / 2, v0 + .012, -L), w - .03, .010, OILED, seed + 5, up=R[:, 1], **OK)
        if fill: q = PBuf(); folded(q, (0, 0, 0), w - .06, L - .01, h * .62, 3, seed + 6, fill); b.merge(q.xform(np.stack([ex, -n, R[:, 1]], 1), P((u0 + u1) / 2, v0 + .018, -L / 2 - .004)))
def louvre(b, fr, u0, u1, v0, v1, mat, seed, st=.052, t=.026, pitch=.040, tilt=.62):
    """Louvred light in a door: frame and slanting slats, front at w = 0."""
    O, R = A(fr[0], float), A(fr[1], float); P = lambda u, v, w: O + R @ A([u, v, w]); K = {**CK, "r": .004}
    for u in (u0 + st / 2, u1 - st / 2): beam(b, P(u, v0, -t / 2), P(u, v1, -t / 2), t, st, mat, key_seed(seed, u), up=R[:, 0], **K)
    for v in (v0 + st / 2, v1 - st / 2): beam(b, P(u0 + st - .002, v, -t / 2), P(u1 - st + .002, v, -t / 2), t, st, mat, key_seed(seed, "r", v), up=R[:, 1], **K)
    n = int((v1 - v0 - 2 * st) / pitch); up_ = R[:, 1] * math.cos(tilt) - R[:, 2] * math.sin(tilt); [beam(b, P(u0 + st - .006, v, -t / 2), P(u1 - st + .006, v, -t / 2), .007, pitch * 1.28, mat, key_seed(seed, "l", i), up=up_, **{**K, "r": .002, "step": (.25, .05, .05), "amp": .0004}) for i, v in enumerate(v0 + st + (np.arange(n) + .5) * (v1 - v0 - 2 * st) / n)]
def bed_cover(b, hx, hy, z, drop, seed, mat, x0, foot=True, r=.045, t=.012, amp=.012, puff=.0045, patch=.15, nx=54, ny=46):
    """Quilt lying on a mattress (half sizes hx, hy, top at z) from x0 to the foot at +X, hanging down over the sides and the foot."""
    dr = lambda d, o=0.: np.where(d <= 0, 0, np.where(d < r * np.pi / 2, r * np.sin(np.clip(d / r, 0, np.pi / 2)), r)), ; S = drop + r * (np.pi / 2 - 1); ex, ey = hx - r + .006, hy - r + .006; u = np.linspace(x0, ex + (S if foot else r * .2), nx); v = np.linspace(-ey - S, ey + S, ny); U_, V_ = np.meshgrid(u, v, indexing="ij"); dx, dy = np.maximum(U_ - ex, 0), np.maximum(np.abs(V_) - ey, 0); d = np.hypot(dx, dy); d_ = np.maximum(d, 1e-9); ux, uy = dx / d_, dy / d_ * np.sign(V_); q = np.clip(d / r, 0, np.pi / 2); out_ = r * np.sin(q); dn = r * (1 - np.cos(q)) + np.maximum(d - r * np.pi / 2, 0)
    per = np.where(dx > dy, V_, U_ * np.sign(V_)); k = np.clip(dn / max(drop, .05), 0, 1); wv = amp * k * (np.sin(per * 17 + seed % 7) + .5 * np.sin(per * 31 + 1)) + .014 * k; out_ = out_ + np.where(d > 0, wv + .004, 0); xx = np.minimum(U_, ex) + ux * out_; yy = np.clip(V_, -ey, ey) + uy * out_; pf = puff * np.sqrt(np.abs(np.sin(U_ * np.pi / patch) * np.sin(V_ * np.pi / patch))) + .006 * noise3(np.stack([U_ * 3, V_ * 3, 0 * U_ + seed % 50], -1).reshape(-1, 3), 5).reshape(U_.shape); zz = z - dn + pf * (1 - k) + t / 2; xx, yy = xx + ux * pf * k, yy + uy * pf * k
    G = np.stack([xx, yy, zz], -1); m = len(b.V); slab_grid(b, G, t, mat, seed, grime=.25); T = TILE_M[mat]; F_ = b.F[-1]; n_ = nx * ny; uv = np.stack([U_, V_], -1).reshape(-1, 2) / T; uv = np.vstack([uv, uv]); b.U[-1] = uv[F_ - F_.min()]; return b
def frame_ring(b, W, H, prof, mat, seed, y=0., c=(0, 0)):
    """Mitred picture frame in the wall plane y: W x H = opening, prof = (outwards from the picture, out of the wall)."""
    c4 = [(c[0] - W / 2, c[1] - H / 2), (c[0] + W / 2, c[1] - H / 2), (c[0] + W / 2, c[1] + H / 2), (c[0] - W / 2, c[1] + H / 2)]; T = TILE_M[mat]
    for i in range(4):
        p0, p1 = A(c4[i], float), A(c4[(i + 1) % 4], float); d = unit(p1 - p0); o = A([d[1], -d[0]]); L = np.linalg.norm(p1 - p0); m = len(prof); V = A([(lambda q: (q[0], y - z_, q[1]))(p + o * a + d * a * (1 if e else -1)) for e, p in ((0, p0), (1, p1)) for a, z_ in prof]); F = A([(j, (j + 1) % m, m + (j + 1) % m, m + j) for j in range(m)]); ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A(prof + prof[:1]), axis=0), axis=1))]; U = A([[(0, ln[j]), (0, ln[j + 1]), (L, ln[j + 1]), (L, ln[j])] for j in range(m)]) / T + i * .31
        q = V[F]; sg = (np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) * (q.mean(1) - V.mean(0))).sum() > 0; F, U = (F, U) if sg else (F[:, ::-1], U[:, ::-1]); b.add(V, F, U, vcol(V, key_seed(seed, i), .4), mat)
def frame_oval(b, a, h, prof, mat, seed, y=0., c=(0, 0), n=44):
    """The same moulding bent round an ellipse with half axes a and h."""
    t = np.arange(n) * 2 * np.pi / n; P = np.stack([a * np.cos(t), h * np.sin(t)], 1); N = np.stack([np.cos(t) / a, np.sin(t) / h], 1); N /= np.linalg.norm(N, axis=1)[:, None]; m = len(prof); V = A([(c[0] + p[0] + k[0] * q, y - z_, c[1] + p[1] + k[1] * q) for p, k in zip(P, N) for q, z_ in prof]); T = TILE_M[mat]; s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]; ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A(prof + prof[:1]), axis=0), axis=1))]
    F = A([(i * m + j, i * m + (j + 1) % m, ((i + 1) % n) * m + (j + 1) % m, ((i + 1) % n) * m + j) for i in range(n) for j in range(m)]); U = A([[(s[i], ln[j]), (s[i], ln[j + 1]), (s[i + 1], ln[j + 1]), (s[i + 1], ln[j])] for i in range(n) for j in range(m)]) / T; q = V[F]; ctr = A([(c[0] + p[0] + k[0] * .02, y - .01, c[1] + p[1] + k[1] * .02) for p, k in zip(P, N)])[np.repeat(np.arange(n), m)]; sg = (np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) * (q.mean(1) - ctr)).sum() > 0; F, U = (F, U) if sg else (F[:, ::-1], U[:, ::-1]); b.add(V, F, U, vcol(V, seed, .4), mat)
def picture(b, P, y, mat, crop, seed, t=.005):
    """Flat canvas with a painted picture: P = outline (x, z), crop = (u0, v0, u1, v1) of the texture that covers its bounding box."""
    P = A(P, float); P = P if poly_area(P) > 0 else P[::-1]; n = len(P); lo, hi = P.min(0), P.max(0); q = (P - lo) / (hi - lo); uv = np.stack([crop[0] + q[:, 0] * (crop[2] - crop[0]), crop[1] + q[:, 1] * (crop[3] - crop[1])], 1); V = np.vstack([np.c_[P[:, 0], np.full(n, y - t), P[:, 1]], np.c_[P[:, 0], np.full(n, y), P[:, 1]]]); k = np.arange(1, n - 1); f = np.stack([0 * k, k, k + 1, 0 * k - 1], 1); i = np.arange(n); j = (i + 1) % n
    F = np.vstack([f, np.where(f[:, [0, 2, 1, 3]] >= 0, f[:, [0, 2, 1, 3]] + n, -1), np.stack([i + n, j + n, j, i], 1)]); m2 = np.vstack([uv, uv]); U = m2[np.where(F >= 0, F, F[:, :1])]; U[-n:] = uv[0] + (U[-n:] - uv[0]) * .02; b.add(V, F, U, vcol(V, seed, .1), mat)
def tied(b, x0, x1, xt, zt, zb, kt, y, seed, mat, wt=.13, wb=.42, folds=9, t=.004, amp=.030, ymax=-.008, full=None, nz_=40):
    """Curtain gathered to one side: top from x0 to x1, waist of width wt at xt and height fraction kt, hem of width wb. full scales the top (1 = spread)."""
    k = np.linspace(0, 1, nz_); u = np.linspace(0, 1, folds * 8 + 1); G = np.zeros((len(u), nz_, 3)); g = np.random.default_rng(seed); ph = g.uniform(0, 6.28)
    for j, q in enumerate(k):
        e = sstep(0, kt, np.array(q)); d = sstep(kt, 1., np.array(q)); xm = (x0 + x1) / 2 * (1 - e) + xt * e + .04 * d * np.sign((x0 + x1) / 2 - xt); w = (x1 - x0) * (1 - e) ** 1.0 + wt * e if q <= kt else wt + (wb - wt) * d ** .8; am = np.interp(q, [0, kt * .7, kt, 1], [amp * .8, amp * 1.2, amp * 1.1, amp * 1.5]); f = np.sin(u * folds * 2 * np.pi + ph + .5 * math.sin(3 * q)); sag = .05 * np.sin(np.pi * np.clip(q / kt, 0, 1)) * (4 * u * (1 - u)) if q < kt else 0 * u; G[:, j] = np.stack([xm + (u - .5) * w, y + am * f, zt + (zb - zt) * q - sag + .006 * np.sin(u * folds * 2 * np.pi) * d], 1)
    G[..., 1] = np.minimum(G[..., 1], ymax); return sheet(b, G[:, ::-1], mat, seed, t)
def tieback(b, x, y, z, wx, wy, seed, mat=ROPE, out=1, r=.008):
    """Cord round a gathered curtain with a tassel, caught on a brass hook in the wall."""
    a = np.arange(26) * 2 * np.pi / 26; tube(b, np.stack([x + wx * np.cos(a), y + wy * np.sin(a), z + .014 * np.cos(a) * out], 1), r, mat, 7, seed, closed=True); p = A([x + out * wx * .98, y + .0, z + .014]); w = A([x + out * (wx + .030), -.002, z + .035]); tube(b, path(seed, [p, (p + w) / 2 + A([0, 0, -.004]), w + A([0, -.018, 0])], 0, 9), r * .7, mat, 6, seed); rnd(b, [(0, 0), (.015, 0), (.015, .004), (.005, .007), (.005, .022), (.010, .026), (.009, .031), (0, .033)], w, BRASS, seed, 14, axis=-Y)
    q = A([x - out * wx * .4, y - wy - r, z - .012]); tassel(b, q, .13, seed, mat)
def tassel(b, p, L, seed, mat=ROPE, r=.013): p = A(p, float); rnd(b, [(0, 0), (r * .75, -L * .02), (r, -L * .10), (r * .85, -L * .20), (r * .55, -L * .25), (r * .55, -L * .29), (0, -L * .29)][::-1], p, mat, seed, 12); g = np.random.default_rng(seed); [tube(b, [p + A([r * .4 * math.cos(a), r * .4 * math.sin(a), -L * .27]), p + A([r * .8 * math.cos(a), r * .8 * math.sin(a), -L * .6]), p + A([r * .85 * math.cos(a), r * .85 * math.sin(a), -L * g.uniform(.92, 1.05)])], .0024, mat, 5, key_seed(seed, i)) for i, a in enumerate(np.linspace(0, 2 * np.pi, 10)[:-1])]
def rush_seat(b, x0, x1, y0, y1, z, seed, r=.0052, rail=.0125):
    """Rush seat as it is really wound: every strand runs over its rail and stops at the diagonal seams. z = rail axis; the rails lie on the edges."""
    hx, hy = (x1 - x0) / 2, (y1 - y0) / 2; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R_ = rail + r; g = np.random.default_rng(seed); s = r * 1.92
    for ax in (0, 1):
        h, w = (hy, hx) if ax == 0 else (hx, hy); m = int((2 * w - .044) / s)
        for i in range(m):
            q = -w + .022 + (i + .5) * (2 * w - .044) / m; end = max(0., h - (w - abs(q)))                                # distance of the seam from the middle line
            if h - end < .010: continue
            for sg in (-1, 1):
                a = np.linspace(-1.9, np.pi / 2, 6); o = np.r_[h + R_ * np.cos(a), np.linspace(h - .006, end, 4)[1:]]; zz = np.r_[z + R_ * np.sin(a), z + R_ - .0035 * np.linspace(0, 1, 4)[1:] ** 2 * min(1, (h - end) / .1)] + g.uniform(-.0006, .0006); P = np.stack([np.full(len(o), q), sg * o, zz], 1) if ax == 0 else np.stack([sg * o, np.full(len(o), q), zz], 1); tube(b, P + A([cx, cy, 0]), r * g.uniform(.93, 1.05), RUSH, 5, key_seed(seed, ax, i, sg), grime=.35)
    prism(b, [(x0 + .012, y0 + .012), (x1 - .012, y0 + .012), (x1 - .012, y1 - .012), (x0 + .012, y1 - .012)], (A([0, 0, z + rail - .003]), X3), .012, RUSH, seed, grime=.9)
def mat_roll(b, W, seed, turns=4.1, t=.016, mat=STRAW, edge=CANVAS, tail=.05):
    """Rolled sleeping mat along X resting on z = 0; returns its radius."""
    a = np.linspace(0, turns * 2 * np.pi, int(turns * 30)); r = .030 + (t + .0015) * a / (2 * np.pi); R = r[-1] + t / 2; Q = np.stack([r * np.sin(a - a[-1] + np.pi), r * np.cos(a - a[-1] + np.pi)], 1); k = np.linspace(0, 1, 6)[1:]; Q = np.concatenate([Q, np.stack([Q[-1, 0] - tail * k, Q[-1, 1] + .012 * k ** 2 + .0005], 1)]); xs = np.linspace(-W / 2, W / 2, 7); G = A([[(x + .004 * math.sin(i * .7), p[0], p[1] + R + .0005) for i, p in enumerate(Q)] for x in xs]); sheet(b, G, mat, seed, t * .82, grime=.35)
    [tube(b, np.stack([0 * Q[:, 0] + s * (W / 2 - .004), Q[:, 0], Q[:, 1] + R + .0005], 1)[::2], .0080, edge, 6, seed + s, grime=.4) for s in (-1, 1)]
    for x in (-W * .27, W * .27): girdle(b, (0, 0, R), X, x, .0020, LEATHER, key_seed(seed, x), .09, w=.022, zmin=.0025, keep=lambda V: np.hypot(V[:, 1], V[:, 2]) < R + .0025)
    return R
def boot(b, p, yaw, H, seed, mat=LEATHER):
    """Leather boot standing at p, toe towards local -Y."""
    q = PBuf(); a = np.arange(16) * 2 * np.pi / 16; lv = [(0., .040, .052, .010), (.05, .040, .050, .008), (.10, .039, .046, .010), (.16, .044, .050, .012), (H * .7, .050, .056, .010), (H - .01, .053, .059, .008), (H, .055, .061, .008), (H, .049, .055, .008), (H * .72, .045, .051, .010)]; G = A([[(rx * math.cos(t), dy + ry * math.sin(t), z + .018) for t in np.r_[a, a[:1]]] for z, rx, ry, dy in lv]); sheet(q, G[:, ::-1], mat, seed, .0025, grime=.5)
    s = np.linspace(0, 1, 14); pt = np.stack([0 * s, .055 - .245 * s, np.interp(s, [0, .25, .5, .8, 1], [.058, .062, .058, .043, .036])], 1); sweep(q, pt, X, Z, np.interp(s, [0, .08, .3, .6, .85, 1], [.050, .072, .070, .088, .078, .040]), np.interp(s, [0, .1, .3, .5, .8, 1], [.070, .090, .092, .078, .050, .030]), mat, seed + 1, 14, 2.4, .5)
    so = [(.036 * math.cos(t) * (1.18 if math.sin(t) < 0 else 1.), .0 + (.200 if math.sin(t) < 0 else .066) * math.sin(t)) for t in np.arange(26) * 2 * np.pi / 26]; so = [(x * (1 + .22 * math.exp(-((y + .10) / .06) ** 2)), y) for x, y in so]; prism(q, so, (A([0, 0, .015]), X3), .015, STOVE, seed + 2, grime=.6); prism(q, [(-.030, .012), (.030, .012), (.030, .062), (-.030, .062)], (A([0, 0, .016]), X3), .016, STOVE, seed + 3); loop(q, (0, .064, H + .014), .012, .003, X, mat, seed, 14, 5); return b.merge(q.xform(rot("z", yaw), A(p, float)))
def straw_hat(b, c, R, seed, M=None):
    """Broad straw hat, brim plane at c; M turns it."""
    q = PBuf(); p = [(0, .108), (.050, .106), (.078, .092), (.088, .050), (.092, .010), (.100, .002), (R * .7, -.004), (R - .004, .006), (R, .010), (R - .003, .014), (R * .7, .003), (.102, .008), (.097, .014), (.092, .052), (.082, .096), (.052, .111), (0, .113)]; rnd(q, p, (0, 0, 0), STRAW, seed, 44, rfn=lambda th, r: r * (1 + .012 * np.sin(2 * th + 1) * (r > .1))); band(q, .0935, .012, .036, .0025, seed, n=36, mat=LINEN); return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))
def basket_oval(b, c, a, k, H, seed, yaw=0., r=.0062):
    q = PBuf(); oval_weave(q, lambda t: a * (.84 + .16 * A(t)), H, 22, seed, k, r); prism(q, [(a * .85 * math.cos(t), a * .85 * k * math.sin(t)) for t in np.arange(24) * 2 * np.pi / 24], (A([0, 0, .012]), X3), .010, WILLOW, seed); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def shelf_books(b, x0, x1, y, z, hmax, seed, lean_end=True, depth=.20, hs=(.185, .205, .225, .245, .265), dens=1.):
    """Row of books on a shelf, spines on the plane y facing -Y; the last one may lean."""
    g = np.random.default_rng(seed); x = x0; k = 0
    while True:
        t, h, d = g.uniform(.018, .050), min(hmax, g.choice(hs) + g.uniform(-.006, .006)), g.uniform(.72, .95) * depth; dye = int(g.choice(8, p=[.18, .12, .10, .16, .18, .12, .06, .08]))
        if x + t > x1 - (.075 if lean_end else 0): break
        book(b, (x + t / 2, y + g.uniform(-.004, .006), z), X3, h, d, t - .001, dye, key_seed(seed, k)); x += t; k += 1
    if lean_end: h, t = min(hmax, .215), .028; a = math.asin(min(.35, .050 / h * 1.35)); R = rot("y", -a); book(b, (x + t / 2 * math.cos(a) + h * math.sin(a) + .003, y, z + t / 2 * math.sin(a) + .0005), R, h, .75 * depth, t, 3, key_seed(seed, "l"))
    return x

# ------------------------------------------------------------------ taut cords and straps
def girdle(b, c, axis, s, r, mat, seed, band_=.018, n=48, w=None, zmin=None, frm=0, keep=None):
    """Cord (radius r) or strap (width w) drawn tight round everything in b near the plane c + axis * s: follows the convex outline."""
    ax = unit(axis); B = basis(ax); V = np.concatenate(b.V[frm:]) - A(c, float); V = V[np.abs(V @ ax - s) < band_]; V = V if keep is None else V[keep(V)]; P = np.stack([V @ B[:, 0], V @ B[:, 1]], 1); P = P[np.lexsort((P[:, 1], P[:, 0]))]
    def half(Q):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    H = A(half(P) + half(P[::-1])); H = np.vstack([H, H[:1]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(H, axis=0), axis=1))]; t = np.arange(n) * L[-1] / n; Q = np.stack([np.interp(t, L, H[:, i]) for i in (0, 1)], 1); T_ = np.roll(Q, -1, 0) - np.roll(Q, 1, 0); N_ = np.stack([T_[:, 1], -T_[:, 0]], 1); N_ /= np.linalg.norm(N_, axis=1)[:, None]; W = A(c, float) + ax * s + (Q + N_ * r * .8) @ B[:, :2].T
    if zmin is not None: W[:, 2] = np.maximum(W[:, 2], zmin)
    if w is None: return tube(b, W, r, mat, 7, seed, closed=True)
    N3 = N_ @ B[:, :2].T; q = np.arange(n + 1) % n; return sweep(b, W[q], np.tile(ax, (n + 1, 1)), N3[q], w, r * 2, mat, seed, 8, 6.)

_plain_boards = boards
def boards(b, p0, p1, up, h, seed, mat=BLEACH, w=(.14, .19), t=.024, tongue=True, **k):
    """Vertical boarding with tongued joints: a thin sheet in the middle of the thickness closes the gaps between the boards."""
    _plain_boards(b, p0, p1, up, h, seed, mat, w, t, **k); p0, p1 = A(p0, float), A(p1, float); L = np.linalg.norm(p1 - p0); e = (p1 - p0) / L
    if tongue and not set(k) & {"zlo", "zhi", "skip", "rake"}: beam(b, (p0 + p1) / 2 + Z * .008, (p0 + p1) / 2 + Z * (h - .012), t * .28, L - .003, mat, key_seed(seed, "tongue"), up=e, r=.0008, step=9, amp=0., chips=0., grime=.6)
    return b
