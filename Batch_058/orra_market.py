"""Food, market and civic materials and shapes for Batch_013: fruit, roots, fish, cheese, sacks, baskets, bottles, slates, a globe map. Everything is drawn by code; no outside images."""
import math
import numpy as np
from orra_core import *
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, register_material
from orra_flora import *
from orra_props import *
from orra_plants import path
from orra_fittings import *
from orra_rooms import *
from orra_textiles import *
from orra_textiles import vcol, grid_faces

# =====================================================================================
# Materials
# =====================================================================================
FOOD = ["apple", "greenapple", "pear", "plum", "quince", "onion", "potato", "beet", "carrot", "turnip", "squash", "fig", "garlic", "pepper", "tomato", "dried"]
def tex_food(out, n=1024):
    """Skins of 16 kinds of fruit and roots, 8 x 2 cells: stem end at the top of a cell, bottom end at its foot."""
    y, x = np.mgrid[0:n, 0:n] / n; c = np.minimum((x * 8).astype(int), 7) + 8 * (y >= .5); v = 1 - (y * 2) % 1; u = (x * 8) % 1; lo, mid, fine = fbm(n, 9, 9, 5, 1301), fbm(n, 48, 28, 4, 1302), fbm(n, 230, 230, 2, 1303); strk = fbm(n, 150, 6, 3, 1304); dots = sstep(.16, .08, worley(n, 120, 1305)[0]); rgb = np.zeros((n, n, 3), np.float32); H = np.zeros((n, n), np.float32); rough = np.full((n, n), .5, np.float32)
    def cell(k, stops, t, h=0., r=.45, speck=0., sc=(.62, .54, .36)):
        nonlocal rgb, H, rough
        m = c == k; q = ramp(np.clip(t, 0, 1), stops); q = mix(q, col(*sc) * np.ones((n, n, 3)), dots * speck); rgb = np.where(m[..., None], q, rgb); H = np.where(m, h, H); rough = np.where(m, r + .06 * mid, rough)
    top, bot = sstep(.80, 1., v), sstep(.18, .0, v); base = .5 + .30 * lo + .16 * mid
    cell(0, [(0, (.62, .52, .24)), (.35, (.56, .27, .14)), (.7, (.42, .105, .075)), (1, (.27, .055, .05))], base + .25 * strk + .15 - .55 * top - .3 * bot, .1 * mid, .36, .35)
    cell(1, [(0, (.30, .33, .13)), (.5, (.44, .48, .20)), (1, (.60, .60, .29))], base + .12 * strk - .2 * top, .1 * mid, .38, .30)
    cell(2, [(0, (.35, .26, .12)), (.5, (.53, .48, .21)), (1, (.66, .58, .29))], base + .2 * mid - .25 * bot, .1 * mid, .48, .50, (.33, .24, .13))
    cell(3, [(0, (.075, .055, .10)), (.5, (.165, .095, .17)), (1, (.32, .27, .36))], base + .35 * lo, .05 * mid, .46)
    cell(4, [(0, (.42, .32, .10)), (.5, (.66, .50, .17)), (1, (.74, .62, .33))], base + .25 * lo - .3 * top, .2 * mid, .62, .15)
    cell(5, [(0, (.34, .16, .07)), (.5, (.56, .32, .15)), (1, (.72, .52, .30))], .5 + .6 * strk + .2 * lo, .35 * strk, .40)
    cell(6, [(0, (.25, .18, .11)), (.5, (.44, .34, .21)), (1, (.57, .47, .32))], base + .22 * mid, .5 * mid - .6 * dots, .85, .55, (.22, .16, .10))
    cell(7, [(0, (.13, .045, .055)), (.5, (.24, .07, .09)), (1, (.38, .17, .17))], base + .3 * strk * (v < .4), .3 * mid, .72)
    ring = np.maximum.reduce([sstep(.010, .003, np.abs(v - a - .01 * lo)) * (np.sin(u * 9 + a * 40) > -.2) for a in (.15, .27, .36, .48, .55, .66, .74, .85, .92)])
    cell(8, [(0, (.40, .17, .05)), (.5, (.66, .30, .09)), (1, (.76, .42, .17))], base + .2 * mid - .5 * ring, -1.0 * ring, .58)
    cell(9, [(0, (.36, .14, .22)), (.30, (.52, .25, .32)), (.42, (.74, .68, .58)), (1, (.80, .76, .66))], .95 - 1.1 * sstep(.45, .85, v) + .15 * lo, .1 * mid, .50)
    rib = .5 + .5 * np.cos(u * 2 * np.pi * 3); cell(10, [(0, (.20, .20, .09)), (.45, (.58, .32, .10)), (1, (.72, .47, .18))], base + .22 * (rib - .5) - .35 * top, 1.2 * rib, .55)
    cell(11, [(0, (.14, .085, .055)), (.5, (.27, .17, .11)), (1, (.40, .29, .20))], base + .4 * strk, .8 * strk, .78)
    cell(12, [(0, (.50, .40, .36)), (.4, (.68, .61, .52)), (1, (.80, .76, .68))], .6 + .5 * strk + .15 * lo - .3 * bot, .4 * strk, .70)
    cell(13, [(0, (.21, .035, .025)), (.6, (.46, .085, .045)), (1, (.60, .22, .09))], base + .15 * strk, .25 * strk, .30)
    cell(14, [(0, (.42, .27, .08)), (.4, (.58, .15, .07)), (1, (.48, .09, .05))], base + .15 - .4 * top, .05 * mid, .28)
    cell(15, [(0, (.36, .20, .09)), (.5, (.60, .41, .20)), (1, (.74, .59, .36))], base + .25 * mid - .35 * sstep(.35, .5, np.abs(v - .5)), .6 * mid, .80)
    finish(out, "FoodSkins", 1., np.clip(rgb * (1 + .05 * fine)[..., None], .01, .95), H, rough, ao_px=(2, 4))
def tex_fish(out, n=1024):
    """Four fish skins, one per quarter of the height: u = nose to tail, v = belly (bottom) to back (top)."""
    y, x = np.mgrid[0:n, 0:n] / n; k = np.minimum((y * 4).astype(int), 3); v = 1 - (y * 4) % 1; lo, mid, fine = fbm(n, 7, 9, 5, 1311), fbm(n, 40, 40, 4, 1312), fbm(n, 220, 220, 2, 1313); sc = np.abs(np.sin(2 * np.pi * (x * 60 + .25 * np.floor(v * 24) % 1)) * np.sin(np.pi * ((v * 24) % 1))); back = sstep(.42, .72, v + .10 * lo)
    S = [((.60, .60, .56), (.115, .155, .165)), ((.56, .50, .40), (.185, .165, .125)), ((.62, .55, .47), (.30, .165, .115)), ((.60, .47, .29), (.36, .24, .13))]; rgb = np.zeros((n, n, 3), np.float32); met = np.zeros((n, n), np.float32)
    for i, (b_, t_) in enumerate(S): q = mix(col(*b_) * np.ones((n, n, 3)), col(*t_) * np.ones((n, n, 3)), back); rgb = np.where((k == i)[..., None], q, rgb)
    bars = sstep(.1, .5, np.sin(x * 2 * np.pi * 13 + 6 * lo) * (v > .60)); rgb = np.where((k == 0)[..., None], mix(rgb, col(.045, .065, .075) * np.ones((n, n, 3)), bars * .75), rgb); sp = sstep(.22, .10, worley(n, 34, 1314)[0]) * (v > .45); rgb = np.where((k == 1)[..., None], mix(rgb, col(.33, .20, .09) * np.ones((n, n, 3)), sp * .8), rgb); rgb = rgb * (1 + .12 * (sc - .4) * (k < 3) + .16 * lo + .10 * mid + .05 * fine)[..., None]
    gill = sstep(.006, .001, np.abs(x - .20 - .05 * np.sin(np.pi * v))) * (v > .15) * (v < .8); eye = sstep(.012, .009, np.hypot(x - .085, (v - .62) * .25)); ew = sstep(.019, .015, np.hypot(x - .085, (v - .62) * .25)); rgb = mix(rgb, col(.10, .08, .07) * np.ones((n, n, 3)), gill * .7); rgb = mix(rgb, col(.52, .46, .30) * np.ones((n, n, 3)), ew); rgb = mix(rgb, col(.015, .015, .018) * np.ones((n, n, 3)), eye)
    finish(out, "FishSkins", 1., np.clip(rgb, .01, .9), sc * .35 * (k < 3) - gill * .8 + mid * .25, np.where(k < 3, .30, .72) + .08 * mid, met, ao_px=(2, 4))
def tex_cheese(out, n=1024):
    """2 x 2 atlas: waxed red rind, washed ochre rind | grey bloomy rind, cut paste with small holes. Each quarter covers 0.5 m."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 5, 5, 5, 1321), fbm(n, 26, 26, 5, 1322), fbm(n, 210, 210, 2, 1323); f1 = worley(n, 34, 1324)[0]; crk = sstep(.05, .0, np.abs(fbm(n, 16, 16, 4, 1325))); t = np.clip(.5 + .3 * lo + .22 * mid + .06 * fine, 0, 1); R = lambda s: ramp(t, s); q = [R([(0, (.235, .055, .040)), (.5, (.36, .085, .055)), (1, (.50, .165, .095))]), R([(0, (.42, .25, .10)), (.5, (.60, .40, .18)), (1, (.72, .54, .29))]), mix(R([(0, (.36, .33, .27)), (.5, (.55, .52, .45)), (1, (.72, .70, .64))]), col(.27, .25, .19) * np.ones((n, n, 3)), crk * .5), R([(0, (.66, .53, .28)), (.5, (.74, .62, .37)), (1, (.80, .70, .47))])]
    hol = sstep(.22, .15, f1) * (fbm(n, 9, 9, 3, 1326) > -.05); q[3] = mix(q[3], col(.50, .37, .17) * np.ones((n, n, 3)), hol * .8); k = (x >= .5).astype(int) + 2 * (y >= .5); rgb = np.zeros((n, n, 3), np.float32)
    for i in range(4): rgb = np.where((k == i)[..., None], q[i], rgb)
    H = np.select([k == 0, k == 1, k == 2], [mid * .2, mid * .8, mid * .9 - crk * .7], -hol * 2.4 + mid * .2); finish(out, "CheeseAtlas", 1., rgb, H, np.select([k == 0, k == 1, k == 2], [.34, .62, .88], .58) + .05 * mid, ao_px=(2, 5))
def tex_grain(out, n=1024):
    """Heap of dry grain, 0.2 m."""
    d1, d2, cid = worley(n, 46, 1331); lo = fbm(n, 4, 4, 4, 1332); fine = fbm(n, 190, 190, 2, 1333); t = np.clip(.25 + .55 * cid + .15 * lo + .08 * fine, 0, 1); g = sstep(.0, .30, d2 - d1); rgb = mix(col(.20, .13, .06) * np.ones((n, n, 3)), ramp(t, [(0, (.42, .28, .12)), (.5, (.60, .44, .21)), (1, (.74, .60, .35))]), g); finish(out, "GrainHeap", .2, rgb, g * 2.2 * (1 - d1), .66 + .06 * fine, ao_px=(3, 8))
def tex_flour(out, n=512):
    """Flour: soft lumps, 0.4 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 1336), fbm(n, 22, 22, 5, 1337), fbm(n, 120, 120, 2, 1338); t = np.clip(.5 + .3 * lo + .3 * mid + .1 * fine, 0, 1); finish(out, "FlourHeap", .4, ramp(t, [(0, (.60, .55, .46)), (.5, (.73, .69, .61)), (1, (.81, .78, .71))]), mid * 1.8 + fine * .3, .94 + .02 * fine, ao_px=(3, 8))
def tex_jute(out, n=1024):
    """Coarse sack cloth, 0.4 m."""
    y, x = np.mgrid[0:n, 0:n] / n; j = fbm(n, 8, 60, 3, 1341) * .004; w1, w2 = np.sin(2 * np.pi * (x + j) * 96), np.sin(2 * np.pi * (y + j.T) * 96); w = np.where(w1 * w2 > 0, np.abs(w1), np.abs(w2)); lo, mid = fbm(n, 3, 3, 5, 1342), fbm(n, 70, 70, 3, 1343); t = np.clip(.34 + .30 * w + .24 * lo + .22 * mid, 0, 1); finish(out, "SackJute", .4, ramp(t, [(0, (.205, .150, .090)), (.5, (.395, .305, .195)), (1, (.560, .460, .320))]), w * .9 + mid * .3, .90 + .03 * mid, ao_px=(2, 4))
def tex_school_slate(out, n=2048):
    """One school board, 1.60 x 1.00 m on the unit square: wiped chalk, a drawn tide curve, sun line, a boat and tally marks. No letters."""
    y, x = np.mgrid[0:n, 0:n] / n; X_, Y_ = x * 1.6, y * 1.0; lo, mid, fine = fbm(n, 3, 3, 5, 1351), fbm(n, 12, 12, 5, 1352), fbm(n, 300, 300, 2, 1353); wipe = sstep(-.05, .45, fbm(n, 3, 14, 4, 1354) + .3 * lo); rgb = ramp(np.clip(.4 + .3 * lo + .2 * mid + .08 * fine, 0, 1), [(0, (.050, .057, .058)), (.6, (.088, .098, .098)), (1, (.135, .148, .145))]); rgb = mix(rgb, col(.34, .35, .335) * np.ones((n, n, 3)), wipe * .24); ck = np.zeros((n, n), np.float32); grain = np.clip(.72 + .9 * fbm(n, 380, 380, 2, 1355), 0, 1)
    def stroke(f, w=.0034): nonlocal ck; ck = np.maximum(ck, sstep(w, w * .45, f))
    seg = lambda a, b_: np.hypot(X_ - (a[0] + (b_[0] - a[0]) * (h := np.clip(((X_ - a[0]) * (b_[0] - a[0]) + (Y_ - a[1]) * (b_[1] - a[1])) / ((b_[0] - a[0]) ** 2 + (b_[1] - a[1]) ** 2), 0, 1))), Y_ - (a[1] + (b_[1] - a[1]) * h)); box = lambda f, x0, x1: np.where((X_ > x0) & (X_ < x1), f, 9.)
    stroke(seg((.14, .20), (.14, .62))); stroke(seg((.10, .58), (.92, .585))); cur = .42 - .13 * np.sin((X_ - .14) * 2 * np.pi / .36) * (1 - .2 * X_); stroke(box(np.abs(Y_ - cur) / np.hypot(1, 2.0 * np.cos((X_ - .14) * 2 * np.pi / .36)), .145, .90)); [stroke(seg((.14 + .09 * i, .57), (.14 + .09 * i, .60)), .0028) for i in range(1, 9)]; [stroke(seg((.125, .22 + .08 * i), (.155, .22 + .08 * i)), .0028) for i in range(5)]
    B_ = [(1.05, .42), (1.13, .50), (1.35, .50), (1.44, .41), (1.05, .42)]; [stroke(seg(p, q)) for p, q in zip(B_[:-1], B_[1:])]; stroke(seg((1.24, .41), (1.24, .16))); stroke(seg((1.24, .17), (1.39, .37))); stroke(seg((1.24, .37), (1.39, .37))); stroke(seg((1.22, .21), (1.11, .37))); stroke(seg((1.11, .37), (1.22, .37))); [stroke(box(np.abs(Y_ - .54 - .035 * i - .010 * np.sin(X_ * 42 + i)), 1.02 + .04 * i, 1.48 - .05 * i), .003) for i in range(3)]
    [stroke(seg((.16 + .035 * i + .05 * (i // 5), .75), (.165 + .035 * i + .05 * (i // 5), .83))) for i in range(14) if i % 5 != 4]; [stroke(seg((.145 + .225 * i, .82), (.30 + .225 * i, .76))) for i in range(2)]; cx = [(.86 + .11 * i, .80, .038 - .004 * i) for i in range(5)]; [stroke(np.abs(np.hypot(X_ - a, Y_ - b_) - r)) for a, b_, r in cx]; [stroke(box(np.where(Y_ > .5, seg((a, b_ - r), (a, b_ + r)), 9.), a - r, a + r)) for a, b_, r in cx[1::2]]
    rgb = mix(rgb, col(.76, .75, .70) * np.ones((n, n, 3)), np.clip(ck * grain, 0, 1) * .9); finish(out, "SchoolSlate", 1.6, rgb, ck * grain * .25 + mid * .12, .62 + .25 * np.clip(ck + wipe * .4, 0, 1), ao_px=(2, 4))
def tex_globe(out, n=1024):
    """Study globe, equirectangular on the unit square: invented coastlines, a day side in pale sand and green, a night side in slate blue, and the twilight ring between them. Illustration only, not a map of the game world."""
    y, x = np.mgrid[0:n, 0:n] / n; lat, lon = (.5 - y) * np.pi, (x - .5) * 2 * np.pi; P = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1).reshape(-1, 3); f = lambda s, k, o: fbm3(P * k, s, o).reshape(n, n).astype(np.float32); h = f(1361, 1.6, 5) + .12 * f(1362, 6., 4); day = P[:, 0].reshape(n, n); land = sstep(.055, .062, h); coast = sstep(.012, .004, np.abs(h - .058)); tone = f(1363, 9., 3); pap = fbm(n, 60, 60, 3, 1364)
    sea = ramp(np.clip(.5 + .5 * day + .1 * tone, 0, 1), [(0, (.105, .150, .185)), (.45, (.225, .315, .320)), (.62, (.400, .470, .430)), (1, (.560, .585, .480))]); gr = ramp(np.clip(.5 + .5 * day + .18 * tone, 0, 1), [(0, (.330, .345, .350)), (.42, (.300, .335, .245)), (.60, (.420, .420, .250)), (1, (.680, .560, .345))]); rgb = mix(sea, gr, land); rgb = mix(rgb, col(.13, .095, .06) * np.ones((n, n, 3)), coast * .8); hill = sstep(.30, .42, h); rgb = mix(rgb, col(.42, .31, .22) * np.ones((n, n, 3)), hill * .55)
    gl = lambda v, k, w: sstep(w, w * .3, np.abs(((v * k + .5) % 1) - .5) / k); lines = np.maximum(gl(x, 12, .0011), gl(y, 6, .0014)); rgb = mix(rgb, col(.20, .15, .10) * np.ones((n, n, 3)), lines * .45); tw = sstep(.030, .022, np.abs(day)); rgb = mix(rgb, col(.55, .30, .12) * np.ones((n, n, 3)), sstep(.008, .003, np.abs(np.abs(day) - .10)) * .7 + tw * 0.); rgb = np.clip(rgb * (1 + .07 * pap)[..., None], .01, .9); finish(out, "StudyGlobe", 1.1, rgb, lines * -.1 + pap * .05, .42 + .05 * pap, ao_px=(2, 4))
FOODM = register_material("M_BM_FoodSkins", 1., tex_food); FISHM = register_material("M_BM_FishSkins", 1., tex_fish); CHEESE = register_material("M_BM_CheeseAtlas", 1., tex_cheese); GRAIN = register_material("M_BM_GrainHeap", .2, tex_grain); FLOUR = register_material("M_BM_FlourHeap", .4, tex_flour); JUTE = register_material("M_BM_SackJute", .4, tex_jute); BOARD = register_material("M_BM_SchoolSlate", 1.6, tex_school_slate); GLOBE = register_material("M_BM_StudyGlobe", 1.1, tex_globe)
WHITE = register_material("M_BM_PaintBoneWhite", 1., painted("PaintBoneWhite", 961, [(0, (.44, .415, .355)), (.5, (.585, .56, .49)), (1, (.695, .675, .61))], .42))

# =====================================================================================
# Shapes
# =====================================================================================
def _lathe_uv(q, fn):
    """Rewrites the UVs of the last part of q from the corner positions: fn(points) -> (u, v); faces that cross the back seam are kept in one piece."""
    V, F = q.V[-1], q.F[-1]; P = V[np.where(F >= 0, F, F[:, :1])]; q.U[-1] = fn(P)
PROF = dict(apple=[(0, .10), (.45, .02), (.80, .22), (1., .75), (.98, 1.15), (.72, 1.62), (.35, 1.72), (.10, 1.58), (0, 1.50)], pear=[(0, .06), (.42, 0), (.82, .25), (1., .78), (.90, 1.25), (.58, 1.80), (.38, 2.25), (.26, 2.50), (0, 2.55)], plum=[(0, 0), (.45, .10), (.85, .50), (1., 1.05), (.88, 1.65), (.45, 2.05), (0, 2.08)], onion=[(0, 0), (.30, .02), (.85, .35), (1., .80), (.86, 1.25), (.40, 1.62), (.12, 1.90), (.07, 2.35), (0, 2.40)], potato=[(0, 0), (.50, .10), (.90, .55), (1., 1.20), (.92, 1.85), (.55, 2.40), (0, 2.55)], beet=[(0, -1.0), (.05, -.6), (.18, -.10), (.70, .28), (1., .85), (.88, 1.35), (.45, 1.68), (.18, 1.75), (0, 1.75)], carrot=[(0, 0), (.10, .15), (.40, 2.2), (.75, 5.), (1., 7.4), (.92, 7.95), (.45, 8.15), (0, 8.1)], squash=[(0, .16), (.40, .04), (.85, .22), (1., .62), (.88, 1.02), (.45, 1.24), (.14, 1.16), (0, 1.14)], garlic=[(0, 0), (.55, .03), (.95, .35), (1., .70), (.72, 1.15), (.30, 1.60), (.14, 2.10), (.10, 2.6), (0, 2.65)], pepper=[(0, 0), (.12, .3), (.42, 1.5), (.62, 3.0), (.80, 4.2), (.70, 4.7), (.25, 4.9), (0, 4.9)], slice=[(0, 0), (.95, 0), (1., .08), (.95, .16), (0, .16)])
KIND = dict(apple=("apple", "apple"), greenapple=("apple", "greenapple"), pear=("pear", "pear"), plum=("plum", "plum"), quince=("apple", "quince"), onion=("onion", "onion"), potato=("potato", "potato"), beet=("beet", "beet"), carrot=("carrot", "carrot"), turnip=("beet", "turnip"), squash=("squash", "squash"), fig=("onion", "fig"), garlic=("garlic", "garlic"), pepper=("pepper", "pepper"), tomato=("apple", "tomato"), dried=("slice", "dried"))
def fruit(b, c, r, kind, seed, axis=(0, 0, 1), n=12, stem=True, squash=1., mid=True, fine=False):
    """One fruit or root: r = largest radius, c = its middle (or the lower end with mid=False), axis = towards the stem."""
    shape, skin = KIND[kind]; g = np.random.default_rng(seed); P = A(PROF[shape], float) * r; P = np.vstack([P[:1], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2)[1:-1], P[-1:]]) if fine else P; n = max(n, 22) if fine else n; k = FOOD.index(skin); q = PBuf(); lathe(q, P, n=n, mat=FOODM, seed=seed, closed=False, grime=.15, rfn=(lambda t, rr: rr * (1 + .09 * np.abs(np.cos(t * 4.5)) - .05)) if shape == "squash" else None)
    z0, z1 = P[:, 1].min(), P[:, 1].max(); cu, cv = (k % 8 + .5) / 8, 1 - (k // 8) * .5
    if shape == "slice": _lathe_uv(q, lambda Q: np.stack([cu + .045 * Q[..., 0] / r, cv - .25 + .20 * Q[..., 1] / r], -1))
    else:
        def uv(Q): a = np.arctan2(Q[..., 1], Q[..., 0]); a = np.where(a - a[:, :1] > np.pi, a - 2 * np.pi, np.where(a - a[:, :1] < -np.pi, a + 2 * np.pi, a)); rr = np.hypot(Q[..., 0], Q[..., 1]) / r; tri = np.abs(((a + .11) / np.pi) % 2 - 1); return np.stack([cu + (tri - .5) * .10, cv - .485 + .47 * np.clip((Q[..., 2] - z0) / (z1 - z0) * .92 + .04 + .04 * (1 - rr) * np.sign(Q[..., 2] - (z0 + z1) / 2), 0, 1)], -1)
        _lathe_uv(q, uv)
    amp = dict(potato=.16, beet=.05, squash=.03, garlic=.05, slice=.05, carrot=.04).get(shape, .04); o = g.uniform(-9, 9, 3); q.deform(lambda V: V * (1 + amp * noise3(V / r * .9 + o, seed % 53))[:, None] * A([1, squash, 1]))
    if stem and shape in ("apple", "pear", "plum"): t = P[-1, 1]; tube(q, [(0, 0, t - r * .10), (r * .05, 0, t + r * .25), (r * .16, r * .05, t + r * .50)], .045 * r + .0004, TIMBER, 5, seed)
    if stem and shape == "squash": t = P[-1, 1]; tube(q, [(0, 0, t - r * .1), (.02 * r, 0, t + r * .16), (r * .14, 0, t + r * .32)], [.12 * r, .09 * r, .11 * r], TIMBER, 7, seed)
    if stem and shape in ("beet",): t = P[-1, 1]; [tube(q, [(0, 0, t - r * .15), (r * .15 * math.cos(p), r * .15 * math.sin(p), t + r * .4), (r * .45 * math.cos(p), r * .45 * math.sin(p), t + r * (.9 + .2 * i))], .06 * r, FOODM, 5, seed + i) for i, p in enumerate((.3, 2.4, 4.4))]
    if mid: q.deform(lambda V: V - A([0, 0, (z0 + z1) / 2]))
    return b.merge(q.xform(basis(unit(axis)) @ rot("z", g.uniform(0, 6.28)), A(c, float)))
def heap(b, seed, top, R, kinds, layers, spread=1., oval=1., jit=.25, fine=False):
    """Fruit piled in layers: layers = [(height of the centres, radius of the ring, count)], sizes from kinds = [(kind, r, weight)]."""
    g = np.random.default_rng(seed); w = A([k[2] for k in kinds], float); w /= w.sum(); out = []
    for i, (z, Rr, n) in enumerate(layers):
        a0 = g.uniform(0, 6.28)
        for j in range(n): a = a0 + j * 2 * np.pi / max(n, 1); k = kinds[g.choice(len(kinds), p=w)]; p = A([Rr * math.cos(a) * oval, Rr * math.sin(a), top + z]) + g.normal(0, .003, 3); fruit(b, p, k[1] * g.uniform(.92, 1.06), k[0], key_seed(seed, i, j), unit(A([g.normal(0, jit * 2), g.normal(0, jit * 2), 1. if g.random() < .7 else -.3])), fine=fine); out.append(p)
    return out
def fish(b, p, d, up, L, kind, seed, bend_=.0, n=16, m=10, dry=False):
    """One whole fish: p = nose, d = towards the tail, up = side that shows (it lies on the opposite side). kind 0 mackerel-like, 1 flat, 2 deep-bodied, 3 dried."""
    d, up = unit(d), A(up, float); up = unit(up - d * (up @ d)); s = np.cross(up, d); t = np.linspace(0, 1, n) ** .9; hk = dict([(0, .105), (1, .30), (2, .165), (3, .15)])[kind]; wk = dict([(0, .080), (1, .035), (2, .085), (3, .028)])[kind]; prof = np.interp(t, [0, .04, .12, .28, .5, .75, .88, .95, 1], [.06, .34, .68, .97, 1., .60, .26, .20, .20]); th = np.arange(m) * 2 * np.pi / m; g = np.random.default_rng(seed); q = PBuf()
    cx = np.stack([t * L, bend_ * L * np.sin(t * np.pi * .9) + 0 * t, 0 * t], 1); hs, ws = hk * L * prof / 2 * 1.0, wk * L * prof / 2 * np.interp(t, [0, .8, 1], [1, .8, .35]); V = np.stack([cx[:, None, 0] + 0 * th, cx[:, None, 1] + hs[:, None] * np.sin(th)[None], ws[:, None] * np.cos(th)[None]], -1).reshape(-1, 3); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], j[1:], j[:-1]], -1).reshape(-1, 4)
    uv = np.stack([np.repeat(.02 + .96 * t, m), 1 - (kind + .5) / 4 + .115 * np.tile(np.sin(th + .12), n)], 1); caps = [(I[0, 0], I[0, k], I[0, k + 1], -1) for k in range(1, m - 1)] + [(I[-1, 0], I[-1, k + 1], I[-1, k], -1) for k in range(1, m - 1)]; F = np.vstack([F, A(caps)]); Uc = uv[np.where(F >= 0, F, F[:, :1])]; Uc[-len(caps):, :, 0] += .012 * np.cos(np.where(F >= 0, F, F[:, :1])[-len(caps):] % m * 2 * np.pi / m); q.add(V, F, Uc, vcol(V, seed, .1), FISHM)
    def fin(pts, base=.75):                                                                  # flat fin of 1.6 mm, coloured by the darker back
        P = A([(x * L, y * L) for x, y in pts], float); a_ = .5 * sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))); P = P if a_ > 0 else P[::-1]; w = .0008; k = len(P); V = np.vstack([np.c_[P, np.full(k, w)], np.c_[P, np.full(k, -w)]]); f = [(0, i, i + 1, -1) for i in range(1, k - 1)] + [(k, k + i + 1, k + i, -1) for i in range(1, k - 1)] + [(i, k + i, k + (i + 1) % k, (i + 1) % k) for i in range(k)]; f = A(f); loc = np.stack([.62 + .05 * V[:, 0] / L + .1 * V[:, 2] / w * .02, 1 - (kind + .5) / 4 + .06 + .15 * np.clip(V[:, 1] / L, -.25, .25) + .004 * V[:, 2] / w], 1); q.add(V, f, loc[np.where(f >= 0, f, f[:, :1])], vcol(V, seed, .2), FISHM)
    yb = bend_ * math.sin(np.pi * .9); y_ = lambda x: bend_ * math.sin(x * np.pi * .9); tl = .13 if kind != 1 else .10; fin([(.965, yb - .012), (1.0, yb - .02), (1 + tl, yb - tl * .85), (1 + tl * .72, yb - .01), (1.0, yb + .004), (.965, yb + .004)]); fin([(.965, yb), (1.0, yb), (1 + tl * .72, yb + .01), (1 + tl, yb + tl * .85), (1.0, yb + .02), (.965, yb + .012)])
    hf = lambda x: hk / 2 * np.interp(x, t, prof)
    if kind == 1: fin([(.14, y_(.14) + hf(.14) * .9), (.86, y_(.86) + hf(.86) * .9), (.66, y_(.6) + hf(.6) + .035), (.36, y_(.4) + hf(.4) + .045)]); fin([(.20, y_(.2) - hf(.2) * .9), (.86, y_(.86) - hf(.86) * .9), (.66, y_(.6) - hf(.6) - .035), (.36, y_(.4) - hf(.4) - .045)])
    else: fin([(.36, y_(.36) + hf(.36) * .92), (.50, y_(.5) + hf(.5) * .92), (.49, y_(.5) + hf(.5) + .012), (.39, y_(.4) + hf(.4) + .050)]); fin([(.64, y_(.64) - hf(.64) * .92), (.76, y_(.76) - hf(.76) * .92), (.76, y_(.76) - hf(.76) - .008), (.67, y_(.67) - hf(.67) - .040)]); fin([(.60, y_(.6) + hf(.6) * .92), (.74, y_(.74) + hf(.74) * .92), (.73, y_(.73) + hf(.73) + .010), (.63, y_(.63) + hf(.63) + .032)])
    return b.merge(q.xform(np.stack([d, s, up], 1) if np.linalg.det(np.stack([d, s, up], 1)) > 0 else np.stack([d, -s, up], 1), A(p, float)))
def oval_weave(b, prof, H, n, seed, k=1., r=.0085, mat=WILLOW, z0=.0, layers=None, c=(0, 0)):
    """Oval basket wall: prof(t) = half length in X, k = width / length. Stakes, woven rods, twisted rim."""
    th = np.arange(n) * 2 * np.pi / n; tt = np.linspace(0, 1, 6); xy = lambda R, a: (c[0] + R * np.cos(a), c[1] + k * R * np.sin(a)); m = layers or int(H / (r * 1.95)); a = np.linspace(0, 2 * np.pi, n * 3 + 1)[:-1] + np.pi / n / 3
    for i, t0 in enumerate(th): X_, Y_ = xy(prof(tt), t0); tube(b, np.stack([X_, Y_, z0 + tt * H], 1), r * .85, mat, 5, i)
    for j in range(m): t = (j + .5) / m; R = prof(A([t]))[0] + (1 if j % 2 else -1) * r * 1.4 * np.cos(a * n / 2); X_, Y_ = xy(R, a); tube(b, np.stack([X_, Y_, np.full(len(a), z0 + t * H) + .0015 * np.sin(a * 3 + j)], 1), r, mat, 5, key_seed(seed, j), closed=True, grime=.5)
    R = float(prof(A([1.]))[0]); a = np.linspace(0, 2 * np.pi, 79)[:-1]
    for i, p in enumerate((0, 2.09, 4.19)): X_, Y_ = xy(R + .010 * np.cos(13 * a + p), a); tube(b, np.stack([X_, Y_, z0 + H + .008 * np.sin(13 * a + p)], 1), r * 1.05, mat, 6, seed + i, closed=True, grime=.5)
    a = np.linspace(0, 2 * np.pi, 33)[:-1]; R0 = float(prof(A([0.]))[0]); X_, Y_ = xy(R0 + .004, a); V = np.vstack([np.stack([X_, Y_, np.full(32, z0 + .016)], 1), np.stack([X_, Y_, np.full(32, z0 + .004)], 1)]); F = [(0, i, i + 1, -1) for i in range(1, 31)] + [(32, 32 + i + 1, 32 + i, -1) for i in range(1, 31)] + [(i, 32 + i, 32 + (i + 1) % 32, (i + 1) % 32) for i in range(32)]; F = A(F); U = (V[:, :2] + V[:, 2:] * .7) / TILE_M[mat]; b.add(V, F, U[np.where(F >= 0, F, F[:, :1])], vcol(V, seed, .6), mat); return b
def twist_handle(b, pts, seed, r=.0075, R=.0075, mat=WILLOW, n=26):
    c = path(seed, pts, 0, n); T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; S_ = np.cross(T_, A([.31, .83, .47])); S_ /= np.linalg.norm(S_, axis=1)[:, None]; N = np.cross(T_, S_); a = np.arange(n) * .85
    for i, p in enumerate((0, np.pi)): tube(b, c + R * (np.cos(a + p)[:, None] * S_ + np.sin(a + p)[:, None] * N), r, mat, 6, seed + i, grime=.5)
def sack(b, c, L, W, H, seed, yaw=0., mat=JUTE, sag=0., tie=True, lying=True):
    """Filled sack lying down with two sewn ears and a tied neck at +X; its underside is flattened."""
    q = PBuf(); g = np.random.default_rng(seed); o = g.uniform(-9, 9, 3); n, m = 30, 22; t = np.linspace(0, 1, n); th = np.arange(m) * 2 * np.pi / m; pr = np.interp(t, [0, .03, .10, .35, .70, .86, .93, .965, 1], [.30, .62, .88, 1., .96, .62, .26, .22, .34]); wd = np.interp(t, [0, .03, .10, .35, .70, .86, .93, .965, 1], [.92, .96, .98, 1., .97, .70, .24, .20, .32]); P = np.zeros((n, m, 3))
    P[..., 0] = (t[:, None] - .5) * L; sn, cs = np.sin(th), np.cos(th); P[..., 1] = wd[:, None] * W / 2 * np.sign(cs) * np.abs(cs) ** .85; P[..., 2] = H / 2 + pr[:, None] * H / 2 * np.sign(sn) * np.abs(sn) ** .80; P += (.020 * noise3(P.reshape(-1, 3) * 7 + o, seed % 61) + .008 * noise3(P.reshape(-1, 3) * 19 + o, seed % 67)).reshape(n, m)[..., None] * np.stack([0 * P[..., 0], cs[None] + 0 * P[..., 0], sn[None] + 0 * P[..., 0]], -1); neck = np.interp(t, [0, .80, .93, 1], [0, 0, 1, 1])[:, None]; P[..., 1:] += neck[..., None] * np.stack([.012 * np.sign(cs)[None] * np.cos(th * 9)[None] * np.ones((n, 1)), .012 * np.sin(th * 9)[None] * np.ones((n, 1))], -1); P[..., 2] -= sag * H * neck[:, :1][:, 0][:, None] ** 1 * .35; P[..., 2] = np.maximum(P[..., 2], .002 + .10 * np.maximum(P[..., 2], 0))
    I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], j[1:], j[:-1]], -1).reshape(-1, 4)[:, ::-1]; V = P.reshape(-1, 3); st = np.linspace(0, L * 1.05, n); per = np.pi * (W + H) / 2; U = np.stack([np.stack([st[I0 // m], (I0 % m + b_) * per / m], -1) for I0, b_ in ((F[:, 0], 1), (F[:, 1], 1), (F[:, 2], 0), (F[:, 3], 0))], 1) / TILE_M[mat] + g.random(2); caps = [(I[0, 0], I[0, k + 1], I[0, k], -1) for k in range(1, m - 1)] + [(I[-1, 0], I[-1, k], I[-1, k + 1], -1) for k in range(1, m - 1)]; capA = A(caps); F = np.vstack([F, capA]); U = np.concatenate([U, V[np.where(capA >= 0, capA, capA[:, :1])][..., 1:] / TILE_M[mat]]); q.add(V, F, U, vcol(V, seed, .35), mat)
    for s in (-1, 1): blob(q, (-L / 2 + .008, s * W * .42, H * .5), (.030, .022, .020), mat, seed + s, 2, .1)
    if tie: x = -.5 * L + .945 * L; R = .5 * W * .235; tube(q, np.stack([0 * th + x, (R + .010) * np.cos(th), H / 2 - sag * H * .35 + (.5 * H * .25 + .010) * np.sin(th)], 1), .0055, ROPE, 6, seed, closed=True); tube(q, path(seed, [(x, -R * .8, H / 2 + .02), (x + .03, -R - .035, H * .42), (x + .035, -R - .05, H * .25)], 0, 10), .0045, ROPE, 6, seed)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def open_sack(b, c, R, H, seed, fill=GRAIN, mat=JUTE, dome=.05):
    """Standing sack with a rolled-down mouth, filled to the brim."""
    g = np.random.default_rng(seed); q = PBuf(); n, prof = 40, [(0, .003), (R * .78, .003), (R * .96, .03), (R * 1.04, .14 * H / .45), (R * 1.02, .55 * H), (R * .96, H * .86), (R * 1.05, H * .87), (R * 1.09, H * .92), (R * 1.06, H * .985), (R * .97, H), (R * .90, H * .97), (R * .90, H * .90), (0, H * .88)]; o = g.uniform(-9, 9, 3); lathe(q, prof, n=n, mat=mat, seed=seed, closed=False, grime=.35, rfn=lambda t, r: r * (1 + .018 * np.cos(11 * t + 1.) + .022 * np.cos(4 * t + 2 + seed % 7))); q.deform(lambda V: V + (.014 * noise3(V * 8 + o, seed % 59) * (V[:, 2] > .01))[:, None] * np.c_[V[:, :2] / (np.hypot(V[:, 0], V[:, 1])[:, None] + 1e-6), 0 * V[:, 0]])
    b.merge(q.xform(t=A(c, float))); r = R * .905; lathe(b, [(r, H * .905), (r * .75, H * .93 + dome * .45), (r * .4, H * .93 + dome * .85), (0, H * .93 + dome)], c, n=30, mat=fill, seed=seed, closed=False, grime=.1); return b
def bottle(b, c, r, H, seed, mat=CREAM, shape=0, cork=True, label=True, yaw=0., n=26):
    """Apothecary bottle in one of four shapes with cork and a blank label."""
    S = [[(0, 0), (.90, 0), (1, .04), (1, .62), (.86, .74), (.40, .82), (.36, .94), (.46, .95), (.46, 1.), (.30, 1.)], [(0, 0), (.85, 0), (1, .05), (1, .74), (.92, .82), (.62, .86), (.60, .94), (.70, .95), (.70, 1.), (.52, 1.)], [(0, 0), (.62, 0), (.80, .04), (1, .28), (.94, .48), (.50, .66), (.28, .78), (.26, .94), (.36, .95), (.36, 1.), (.18, 1.)], [(0, 0), (.95, 0), (1, .05), (.94, .5), (.88, .80), (.70, .88), (.66, .95), (.76, .955), (.76, 1.), (.56, 1.)]][shape]
    P = [(x * r, z * H) for x, z in S]; ri = P[-1][0]; P += [(ri, H * .90), (0, H * .895)]; rnd(b, P, c, mat, seed, n); c = A(c, float)
    if cork: rnd(b, [(0, H * .93), (ri * .97, H * .93), (ri * 1.05, H + .010), (ri * .98, H + .014), (0, H + .014)], c, TIMBER, seed + 1, 14)
    if label: a = np.linspace(-.75, .75, 9) - np.pi / 2 + yaw; z0, z1 = ((.18, .50) if shape != 2 else (.16, .34)); rr = r * np.interp(np.linspace(z0, z1, 3), [s[1] for s in S], [s[0] for s in S]) + .0008; G = A([[(rr[i] * math.cos(t), rr[i] * math.sin(t), H * z) for i, z in enumerate(np.linspace(z0, z1, 3))] for t in a]); sheet(b, G + c, PAPER, seed + 2, .0008)
def chalkboard(b, O, w, h, seed, crop=(0., 0., 1., 1.), t=.010, along=X, up=Z):
    """Slate panel with the board picture on its front: O = lower left corner, crop = part of the picture."""
    O, e, u = A(O, float), A(along, float), A(up, float); n = np.cross(e, u); x0, y0, x1, y1 = crop; V = A([O, O + e * w, O + e * w + u * h, O + u * h]); V = np.vstack([V, V - n * t]); F = A([(0, 1, 2, 3), (5, 4, 7, 6), (4, 5, 1, 0), (1, 5, 6, 2), (2, 6, 7, 3), (4, 0, 3, 7)]); f = [(x0, 1 - y1), (x1, 1 - y1), (x1, 1 - y0), (x0, 1 - y0)]; b_ = [(.02, .02), (.98, .02), (.98, .12), (.02, .12)]; ed = [(.02, .02), (.3, .02), (.3, .03), (.02, .03)]; return b.add(V, F, A([f, b_, ed, ed, ed, ed], float), vcol(V, seed, .3), BOARD)
def cloak(b, p, W, H, seed, mat, hood=True):
    """Child's cloak hanging from a peg at p: pleated front, folds that open downwards, hood fallen to the back."""
    n, m = 40, 18; th = np.linspace(0, 2 * np.pi, n + 1)[:-1]; k = np.linspace(0, 1, m); g = np.random.default_rng(seed); ph = g.uniform(0, 6); P = np.zeros((n, m, 3))
    for j, q in enumerate(k): rx = np.interp(q, [0, .05, .16, .4, 1], [.022, .060, .125, .150, .5 * W]); ry = np.interp(q, [0, .05, .16, .4, 1], [.018, .032, .052, .060, .085]); f = 1 + np.interp(q, [0, .2, 1], [.10, .10, .20]) * np.cos(9 * th + ph + 1.2 * q); P[:, j] = np.stack([rx * f * np.cos(th), ry * f * np.sin(th) - ry * .6 - .008, 0 * th - q * H + .010 * np.cos(9 * th + ph)], 1)
    P = np.concatenate([P, P[:1]]); G = P[::-1] + A(p, float); sheet(b, G, mat, seed, .0035)
    if hood: q = PBuf(); pillow_body(q, (0, 0, 0), .20, .22, .070, seed, mat, 2.4, .010, .008); b.merge(q.xform(rot("x", 1.32), A(p, float) + A([0, -.075, -.115])))
    return b
def feather(b, p, d, L, W, seed, up=(0, 0, 1), mat=CREAM):
    """Quill: tapered shaft, two vanes with a few splits."""
    d = unit(d); up = A(up, float); up = unit(up - d * (up @ d)); s = np.cross(up, d); t = np.linspace(0, 1, 22); c = A(p, float) + d * (t * L)[:, None] + up * (.07 * L * np.sin(t * np.pi * .8))[:, None]; tube(b, c, np.interp(t, [0, .04, .3, 1], [.0006, .0016, .0018, .0005]), mat, 6, seed)
    for sg, wk in ((1, 1.), (-1, .55)):
        k = np.linspace(.30, 1., 26); w = W * wk * np.interp(k, [.30, .36, .6, .9, 1.], [.25, .8, 1., .7, .06]) * (1 - .30 * (np.arange(26) % 9 == 5)); q = np.stack([np.interp(k, t, c[:, i]) for i in range(3)], 1); G = np.stack([q + s * (sg * w * v)[:, None] + d * (L * .07 * v) + up * (-.10 * w * v * v)[:, None] for v in (0, .5, 1.)], 1); sheet(b, G if sg > 0 else G[:, ::-1], mat, seed + sg, .0007)
    return b
def loaf(b, c, L, W, H, seed, yaw=0., cuts=3, tilt=0., round_=False, cut=1.):
    """One hand-shaped loaf with slashes that opened in the oven."""
    n, m = 40, 22; u = np.linspace(-1, 1, n); th = np.arange(m) * 2 * np.pi / m; g = np.random.default_rng(seed); prof = np.sqrt(np.clip(1 - np.abs(u) ** (2.0 if round_ else 2.6), 0, 1)); G = np.zeros((n, m, 3)); uu, tt = np.meshgrid(u, th, indexing="ij"); pr = np.maximum(prof, .02)[:, None]
    x = uu * L / 2; y = np.cos(tt) * W / 2 * pr; z = np.sin(tt) * H / 2 * pr; z = np.where(z < 0, z * .55, z * 1.35); d = np.zeros_like(x)
    for k in range(cuts): c0 = (k - (cuts - 1) / 2) * L / (cuts + .6); s = (x - c0) - y * .55; e = np.exp(-(s / (L * .035)) ** 2) * (z > 0) * np.clip(1 - np.abs(y) / (W * .40), 0, 1) ** .5; ri = np.exp(-((np.abs(s) - L * .065) / (L * .025)) ** 2) * (z > 0) * np.clip(1 - np.abs(y) / (W * .40), 0, 1) ** .5; d += -.012 * e + .006 * ri
    P = np.stack([x, y, z + d * cut], -1); P = P * (1 + .035 * cut * noise3(P.reshape(-1, 3) * 14, seed % 991).reshape(n, m))[..., None]; P[..., 2] -= P[..., 2].min(); R = rot("z", yaw) @ rot("x", tilt); V = P.reshape(-1, 3) @ R.T + A(c, float); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], j[1:], j[:-1]], -1).reshape(-1, 4); st = np.r_[0, np.cumsum(np.full(n - 1, L / n))]; U = np.stack([np.stack([st[a // m], (a % m + b_) * np.pi * W / m], -1) for a, b_ in ((F[:, 0], 0), (F[:, 1], 0), (F[:, 1], 1), (F[:, 0], 1))], 1) / TILE_M[CRUST] + g.random(2)
    caps = [(I[0, 0], I[0, k + 1], I[0, k], -1) for k in range(1, m - 1)] + [(I[-1, 0], I[-1, k], I[-1, k + 1], -1) for k in range(1, m - 1)]; F = np.vstack([F[:, ::-1], np.array(caps)]); U = np.concatenate([U[:, ::-1], P.reshape(-1, 3)[np.array(caps)][..., 1:] / TILE_M[CRUST]]); C = np.tile([0., 0., .2, g.random()], (n * m, 1)); C[:, 2] = np.clip(.18 + .4 * (P.reshape(-1, 3)[:, 2] < .012), 0, 1); return b.add(V, F, U, C, CRUST)
SLATE = STOVE                                                                            # honed dark slate, the same surface as the stove plates
