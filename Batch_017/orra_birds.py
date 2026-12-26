"""Birds of the wildlife set (ORRA-0421 to 0424) and the nest (0439). Feathers are painted row by row; flight feathers, tails, legs and bills are modelled."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_plants import path
from orra_creatures import *
from orra_animals import *

A = np.array
def pitch(a): c, s = math.cos(a), math.sin(a); return np.stack([A([c, 0, s]), A([0, 1., 0]), A([-s, 0, c])], 1)          # columns: forward (raised by a), left, up
def wingfield(P, N, c, L, H, a, seed, k=1., low=-.15):
    """Folded wing: mask, zone colours' weights (coverts, greater coverts, flight feathers), feather height, edge, random, shaft."""
    M = pitch(a); q = (P - A(c, float)) @ M; u, v = q[:, 0] / L, q[:, 2] / H; m = sstep(1.10, .97, np.hypot(u, v)) * sstep(low, low + .3, np.abs(N[:, 1])); s, t = (1 - u) * L, q[:, 2] - .22 * (1 - u) * H
    f1, f2, f3 = scallops(s, t, L * .105 * k, L * .115 * k, seed), scallops(s + .02 * L, t, L * .24 * k, L * .11 * k, seed + 1), scallops(s, t + .05 * s, L * .62, L * .070 * k, seed + 2); z1 = sstep(.78, .72, s / L); z3 = sstep(1.12, 1.20, s / L); w = (z1, (1 - z1) * (1 - z3), z3); mixf = [sum(a_ * b_ for a_, b_ in zip(w, (f1[i], f2[i], f3[i]))) for i in range(4)]; return (m, w, *mixf, u, v)
def body_feathers(P, axis, p, w, seed, R): return scaled(P, axis, p, w, seed, R)
def feathered(c, h, e, rnd, st, light=.16, dark=.30, rim=None, rimw=.5):
    """Feather shading: every feather a little different, darker towards the root, light or dark rim, fine barbs."""
    c = c * (1 - dark * (1 - h) + light * (rnd - .5) + .10 * (st - .5))[:, None]; return over(c, rim, e * rimw) if rim is not None else c * (1 - .30 * e)[:, None]
def quillroom(base, edge, tipc=None, barb=70, eye_=None):
    """Room for one flight feather: u across, v from root to tip."""
    def fn(u, v): a = np.abs(u - .5) * 2; bb = .5 + .5 * np.sin((v * barb + a * 9) * 2 * np.pi * .5); c = shades(.5 + .22 * (bb - .5) + .25 * (v - .5), *[tuple(A(base) * k) for k in (.72, 1., 1.22)]); c = over(c, edge, sstep(.72, .92, np.where(u < .5, a, a * .80)) * .85); c = over(c, tipc if tipc else edge, sstep(.93, .985, v) * .8); c = over(c, tuple(A(edge) * .8 + .05), sstep(.055, .02, a) * (v < .95) * .8); return c, .10 * bb + .35 * sstep(.07, .02, a), .62 + 0 * u
    return fn
def scute(base, rings=30, claw=(.10, .09, .08)):
    """Room for a bare leg or toe: rings of small plates, dark claw at the tip."""
    def fn(u, v): f = (v * rings) % 1; g = sstep(.0, .22, f) * sstep(1., .80, f); k = sstep(.90, .955, v); c = shades(.25 + .55 * g + .2 * np.sin(u * 2 * np.pi), *[tuple(A(base) * q) for q in (.60, .95, 1.20)]); return over(c, claw, k), .20 * g * (1 - k), .55 - .2 * k
    return fn
def billroom(base, tip, split=.0): return lambda u, v: (over(over(shades(.4 + .5 * np.abs(np.sin(u * np.pi)) + .1 * np.sin(v * 40), *[tuple(A(base) * q) for q in (.75, 1., 1.15)]), tip, sstep(.45, .95, v)), tuple(A(base) * .30), sstep(.035, .012, np.minimum(np.abs(u - .25), np.abs(u - .75))) * (v < .97) * .9), 0 * u, .34 + 0 * u)
def quills(b, B, cell, root, d, up, n, L, W, spread, t=.0009, bend=.0, seed=0, stack=.0007, curve=0.):
    """A fan of flight feathers. root = first and last root point, d = first and last direction, up = normal of the fan."""
    r0, r1 = A(root[0], float), A(root[1], float); d0, d1 = unit(A(d[0], float)), unit(A(d[1], float)); up = unit(A(up, float)); g = np.random.default_rng(seed)
    for i in range(n):
        k = i / max(n - 1, 1); p = r0 + (r1 - r0) * k + up * stack * i; dd = unit(d0 + (d1 - d0) * k); l = L[0] + (L[1] - L[0]) * k; side = unit(np.cross(up, dd)); v = np.linspace(0, 1, 9); hw = W * np.interp(v, [0, .12, .55, .85, 1.], [.22, .42, .50, .40, .06]); G = np.stack([[p + dd * l * q + side * (h * a + curve * l * q * q) + up * (-(a * 2) ** 2 * W * .06 - bend * l * q * q) for a in (-1, -.5, 0, .5, 1)] for q, h in zip(v, hw)]); blade(b, B, cell, G, t, seed + i)
def foot(b, B, c, yaw, L, r, back=.55, spread=34, cell="leg", web=None, z=.0012):
    """Three toes forward, one back; web = room for the skin between them."""
    c = A(c, float); tips = []
    for i, a in enumerate((-spread, 0, spread, 180)):
        l = L * (1.12 if i == 1 else 1. if i < 3 else back); w = yaw + math.radians(a); d = A([math.cos(w), math.sin(w), 0]); P = [c, c + d * l * .30 + A([0, 0, r * .9 - c[2] * .35]), A([*(c + d * l * .68)[:2], r * 1.05 + z]), A([*(c + d * l)[:2], r * .5])]; twig(b, B, cell, path(3, P, 0, 9), (r * 1.25, r, r * .85, r * .32), 7); tips.append(A([*(c + d * l * .93)[:2], r * .55]))
    if web:
        for i in (0, 1): p, q = tips[i], tips[i + 1]; o = A([c[0], c[1], r * .8]); G = A([[o + (p - o) * s * (1 - t) + (q - o) * s * t - (unit(p + q - 2 * o)) * (s * L * .20 * 4 * t * (1 - t) * .8) for t in np.linspace(0, 1, 7)] for s in np.linspace(.12, 1, 6)]); blade(b, B, web, G, .0012, i)

# =====================================================================================
# 0421 SHOREBIRD, sitting on the sand
# =====================================================================================
SBX = [(.092, 0, .096), (.066, 0, .088), (.040, 0, .062), (0, 0, .048), (-.050, 0, .048), (-.115, 0, .054)]
@animal("Shorebird", .00225, extra=(("quill", .012, .060), ("tail", .012, .045), ("bill", .012, .034)))
def shorebird():
    s = Sculpt(); s.ball((-.004, 0, .0440), (.072, .0435, .0435), .02); s.ball((.036, 0, .0500), (.041, .0385, .0410), .02); s.bone((-.045, 0, .049), (-.108, 0, .0555), .0300, .0060, .02, 1.15); s.bone((.050, 0, .070), (.064, 0, .090), .0275, .0215, .018); O = A([.0705, 0, .0985]); s.ball(O, (.0225, .0198, .0192), .012); s.bone(O + A([.012, 0, -.002]), O + A([.0245, 0, -.0035]), .0095, .0045, .008)
    for e in (-1, 1): s.ball((-.012, e * .0335, .0540), (.068, .0125, .0265), .006, pitch(.06)); bed(s, O + A([.0065, e * .0178, .0030]), .0036, .0025)
    s.joint(body=(-.01, 0, .045), chest=(.036, 0, .052), neck=(.052, 0, .072), head=tuple(O - A([.006, 0, 0])), tail=(-.095, 0, .054), wing_l=(.045, .036, .062))
    def paint(P, N, st, cl):
        x, y, z = P.T; K = P - O; n1 = fbm3(P * 45, 63, 3); h, e, rnd, sh, s_, th = body_feathers(P, SBX, .0082, .0095, 7, .040); up = sstep(-.10, .30, N[:, 2] + .15 * n1); hd = sstep(-.024, -.010, K[:, 0] + .005 * n1) * sstep(.066, .084, z + .010 * n1); back = shades(.5 + .5 * n1 + .5 * (rnd - .5), (.270, .230, .190), (.385, .335, .275), (.470, .415, .345)); c = over((.780, .755, .690) + 0 * P, back, up * sstep(.078, .060, x + .02 * n1)); c = feathered(c, h, e, rnd, st, rim=(.66, .61, .53), rimw=.40)
        m, w, wh, we, wr, ws, u, v = wingfield(P, N, (-.012, 0, .054), .068, .0265, .06, 11); wc = back * (.92 + .1 * w[0] - .28 * w[2])[:, None]; wc = feathered(wc, wh, we, wr, st, rim=(.72, .67, .585), rimw=.62); c = lerp(c, wc, m); h = h * (1 - m) + wh * m * 1.3
        c = over(c, (.225, .215, .215), sstep(.0075, .0045, np.abs((x - .052) * .75 + (z - .064) * .70 + .004 * n1)) * (x < .075) * sstep(.3, .9, np.abs(y) / .030) * (1 - m) * .85)                    # half collar, open at the front
        hc = shades(.5 + .5 * n1 + .3 * (st - .5), (.27, .23, .19), (.385, .335, .275), (.46, .41, .345)); hc = over(hc, (.79, .765, .70), np.maximum(sstep(-.0035, -.0080, K[:, 2]), near(K, (.019, 0, .006), (.007, .012, .005), .3))); hc = over(hc, (.79, .765, .70), sstep(.0022, .0008, np.abs(K[:, 2] - .0100)) * sstep(-.006, .002, K[:, 0]) * .8); hc = over(hc, (.165, .150, .140), sstep(.0032, .0014, np.abs(K[:, 2] - .0020)) * sstep(-.018, -.006, K[:, 0]) * (np.abs(y) > .006) * .9); c = lerp(c, hc, hd); c = eyepaint(c, K, (.0065, .0180, .0030), .0033); return c, h * .30 * (1 - hd) + st * .06, .82 + 0 * x
    return s, paint, None, dict(O=O, L=8, cells=dict(quill=quillroom((.235, .205, .180), (.62, .57, .49)), tail=quillroom((.31, .27, .225), (.70, .655, .575)), bill=billroom((.20, .185, .165), (.075, .07, .066))))
def shorebird_mesh(seed):
    B = shorebird(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]
    for e in (-1, 1): eye(b, O + A([.0065, e * .0172, .0032]), .0037, (.28, e * .95, .10), "dark", seed, 14); quills(b, B, "quill", [(-.040, e * .0375, .0590), (-.052, e * .0325, .0660)], [(-1, -e * .22, .04), (-1, -e * .30, -.02)], (0, e * .94, .34), 5, (.074, .054), .0088, 0, .0007, .03, key_seed(seed, "q", e), .0006)
    quills(b, B, "tail", [(-.086, -.010, .0565), (-.086, .010, .0565)], [(-1, -.20, .03), (-1, .20, .03)], Z, 7, (.040, .040), .0105, 0, .0007, .02, seed, .0002)
    twig(b, B, "bill", [O + A([.0215, 0, -.0035]), O + A([.034, 0, -.0050]), O + A([.0475, 0, -.0085])], (.0040, .0028, .0011), 8); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0422 LONG-LEGGED MARSH BIRD, standing
# =====================================================================================
MN = [(.095, 0, .590), (.165, 0, .632), (.176, 0, .690), (.150, 0, .755), (.158, 0, .815), (.196, 0, .846)]; MBX = MN[::-1] + [(0, 0, .560), (-.10, 0, .530), (-.21, 0, .490)]
@animal("MarshBird", .0062, extra=(("quill", .036, .17), ("tail", .036, .11), ("bill", .032, .13), ("leg", .024, .42), ("plume", .012, .12)))
def marshbird():
    s = Sculpt(); s.chain([(-.165, 0, .506), (-.06, 0, .545), (.045, 0, .578), (.100, 0, .592)], [.030, .072, .076, .056], .04, .92, n=9); s.chain(MN, [.056, .037, .0275, .0235, .0215, .0205], .03, .92, n=14); O = A([.212, 0, .852]); s.ball(O, (.0380, .0215, .0235), .015); s.bone(O + A([.015, 0, -.003]), O + A([.042, 0, -.0045]), .0150, .0105, .012)
    for e in (-1, 1): s.ball((-.040, e * .0600, .562), (.160, .0185, .0600), .012, pitch(.30)); s.bone((-.005, e * .036, .520), (.012, e * .038, .412), .036, .0125, .02); bed(s, O + A([.0140, e * .0185, .0045]), .0060, .004)
    s.joint(body=(-.03, 0, .555), neck_1=MN[1], neck_2=MN[3], head=tuple(O - A([.02, 0, 0])), tail=(-.15, 0, .51), wing_l=(.08, .058, .605), hip_l=(-.005, .036, .52), knee_l=(-.012, .040, .245), hip_r=(-.005, -.036, .52), knee_r=(.022, -.040, .250))
    def paint(P, N, st, cl):
        x, y, z = P.T; K = P - O; n1 = fbm3(P * 16, 73, 3); h, e, rnd, sh, s_, th = body_feathers(P, MBX, .020, .020, 17, .055); neck = sstep(.595, .635, z) * (x > .06); slate = shades(.5 + .45 * n1 + .5 * (rnd - .5), (.225, .262, .290), (.325, .368, .398), (.420, .462, .488)); c = over(slate, (.62, .595, .53), sstep(-.1, -.6, N[:, 2]) * (z < .60) * .85); c = feathered(c, h, e, rnd, st, rim=(.47, .50, .515), rimw=.35)
        m, w, wh, we, wr, ws, u, v = wingfield(P, N, (-.040, 0, .562), .160, .060, .30, 21); wc = slate * (1.02 - .06 * w[0] - .38 * w[2])[:, None]; wc = over(wc, (.40, .285, .215), sstep(.80, 1.0, u) * .8); c = lerp(c, feathered(wc, wh, we, wr, st, rim=(.55, .57, .57), rimw=.45), m); h = h * (1 - m) + wh * m * 1.2
        nk = shades(.5 + .5 * n1 + .3 * (st - .5), (.52, .49, .435), (.645, .61, .54), (.74, .705, .63)); front = sstep(.25, .75, N[:, 0] + .25 * n1); nk = over(nk, (.335, .225, .165), front * sstep(.50, .72, cl) * .95); nk = over(nk, tuple(A([.325, .368, .398])), sstep(.0, -.55, N[:, 0]) * .8); c = lerp(c, nk, np.maximum(neck, near(P, (.13, 0, .60), (.05, .045, .04), .5)))
        hd = sstep(-.036, -.022, K[:, 0]) * (z > .82); hc = shades(.5 + .4 * n1, (.60, .57, .51), (.72, .69, .62)); hc = over(hc, (.125, .140, .155), sstep(.0035, .0075, K[:, 2] + .10 * np.maximum(-K[:, 0], 0) * .5)); hc = over(hc, (.50, .47, .29), near(K, (.030, 0, .001), (.016, .020, .006), .35)); c = lerp(c, hc, hd); c = eyepaint(c, K, (.014, .0190, .0045), .0050); return c, h * .55 * (1 - np.maximum(neck, hd)) + st * .14, .80 + 0 * x
    fl = lambda P, N: over(BACK + 0 * P, (0, 0, -1.), sstep(.60, .64, P[:, 2]) * (P[:, 0] > .08) * (P[:, 0] < .185))
    return s, paint, fl, dict(O=O, L=12, cells=dict(quill=quillroom((.150, .170, .190), (.36, .39, .41)), tail=quillroom((.25, .285, .31), (.46, .485, .50)), bill=billroom((.52, .405, .215), (.20, .175, .14)), leg=scute((.355, .345, .235), 46), plume=quillroom((.115, .130, .145), (.16, .18, .20), barb=30)))
def marshbird_mesh(seed):
    B = marshbird(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]
    for e in (-1, 1): eye(b, O + A([.0140, e * .0178, .0048]), .0062, (.38, e * .90, .06), "pale", seed, 16); quills(b, B, "quill", [(-.105, e * .066, .520), (-.130, e * .054, .552)], [(-1, -e * .20, -.42), (-1, -e * .28, -.50)], (0, e * .90, .42), 7, (.165, .120), .026, 0, .0013, .05, key_seed(seed, "q", e), .0013)
    quills(b, B, "tail", [(-.140, -.020, .512), (-.140, .020, .512)], [(-1, -.16, -.42), (-1, .16, -.42)], (-.35, 0, .94), 7, (.095, .095), .026, 0, .0013, .03, seed, .0005); twig(b, B, "bill", [O + A([.034, 0, -.0040]), O + A([.085, 0, -.0100]), O + A([.155, 0, -.0230])], (.0108, .0072, .0014), 10)
    [quills(b, B, "plume", [O + A([-.022, e * .004, .0165])] * 2, [(-1, e * .10, -.05)] * 2, (0, 0, 1), 1, (.118, .118), .0085, 0, .0009, .22, seed) for e in (-1, 1)]
    for e, k, f in ((1, -.012, -.004), (-1, .022, .052)):
        hip = A([.012, e * .038, .425]); kn = A([k, e * .040, .248]); an = A([f, e * .040, .020]); twig(b, B, "leg", np.vstack([path(seed, [hip, hip * .5 + kn * .5 + A([.002, 0, 0]), kn], 0, 9)[:-1], path(seed, [kn, kn * .5 + an * .5, an], 0, 10)]), (.0100, .0072, .0068, .0070, .0094, .0068, .0060, .0062, .0070), 9); foot(b, B, (an[0], an[1], .014), e * .06, .068, .0046)
    locks(b, B, B.mat, seed + 1, 210, .062, .0065, .22, lambda P, N: A([-.10, 0, -1.]) + 0 * P, lambda P: near(P, (.155, 0, .600), (.045, .045, .040), .4), mid=True, sag=.05, nw=.5); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0423 RIVER DUCK, resting; floats when it is sunk to the water line
# =====================================================================================
DBX = [(.225, 0, .216), (.150, 0, .228), (.125, 0, .165), (.085, 0, .100), (0, 0, .085), (-.10, 0, .090), (-.215, 0, .128)]
@animal("RiverDuck", .0047, extra=(("quill", .030, .11), ("tail", .030, .085)))
def riverduck():
    s = Sculpt(); s.ball((-.010, 0, .0800), (.160, .0920, .0800), .03); s.ball((.090, 0, .0900), (.082, .0800, .0760), .03); s.bone((-.105, 0, .092), (-.200, 0, .124), .0640, .0170, .04, 1.2); s.bone((.112, 0, .130), (.130, 0, .200), .0510, .0360, .04, .95); O = A([.146, 0, .230]); s.ball(O, (.0450, .0345, .0370), .02); s.bone(O + A([.030, 0, -.006]), O + A([.075, 0, -.0165]), .0165, .0095, .014, 1.45); s.ball(O + A([.079, 0, -.0175]), (.0230, .0165, .0066), .010)
    for e in (-1, 1): s.ball((-.032, e * .0730, .1010), (.142, .0250, .0510), .010, pitch(.10)); bed(s, O + A([.0120, e * .0315, .0080]), .0070, .005); s.ball(O + A([.056, e * .0075, -.0045]), (.0036, .0018, .0014), .0015, neg=True)
    s.joint(body=(-.02, 0, .09), chest=(.09, 0, .10), neck=(.118, 0, .155), head=tuple(O - A([.01, 0, 0])), bill=tuple(O + A([.036, 0, -.008])), tail=(-.17, 0, .115), wing_l=(.09, .075, .115))
    def paint(P, N, st, cl):
        x, y, z = P.T; K = P - O; n1 = fbm3(P * 22, 83, 3); h, e, rnd, sh, s_, th = body_feathers(P, DBX, .0165, .0175, 27, .080); fine = .5 + .5 * np.sin((s_ + .003 * np.sin(th * 26)) * 1150); flank = shades(.35 + .5 * fine + .2 * n1, (.36, .345, .325), (.52, .50, .47), (.64, .62, .585)); back = shades(.5 + .5 * n1 + .5 * (rnd - .5), (.185, .160, .140), (.275, .240, .208), (.365, .325, .285)); c = lerp(flank, back, sstep(.25, .75, N[:, 2])); chest = shades(.5 + .5 * n1 + .6 * (rnd - .5), (.265, .165, .125), (.375, .245, .180), (.46, .315, .235)); c = lerp(c, chest, sstep(.075, .110, x + .02 * n1) * (z < .20)); c = over(c, (.115, .110, .108), sstep(-.150, -.172, x)); c = over(c, (.70, .68, .62), sstep(-.35, -.8, N[:, 2]) * (x < .06) * .8); c = feathered(c, h, e, rnd, st, rim=(.60, .55, .48), rimw=.28)
        m, w, wh, we, wr, ws, u, v = wingfield(P, N, (-.032, 0, .101), .142, .051, .10, 31); wc = shades(.5 + .5 * n1 + .5 * (wr - .5), (.255, .225, .195), (.355, .315, .275), (.445, .40, .35)); mir = sstep(.10, .02, np.abs(u + .52) - .17) * sstep(.10, -.10, v); wc = over(wc, (.185, .285, .385), mir * .95); wc = over(wc, (.76, .735, .67), sstep(.035, .012, np.abs(np.abs(u + .52) - .215)) * sstep(.10, -.10, v) * .9); c = lerp(c, feathered(wc, wh, we, wr, st, rim=(.60, .555, .485), rimw=.40), m); h = h * (1 - m) + wh * m * 1.2
        hz = K[:, 2] + .35 * np.minimum(K[:, 0] + .02, 0); green = shades(.5 + .5 * n1 + .5 * (st - .5), (.085, .120, .112), (.135, .195, .175), (.195, .270, .235)); nx = sstep(.066, .084, x); nk = sstep(.162, .168, z + .10 * (.125 - x) + .002 * n1) * nx; c = lerp(c, green, nk); c = over(c, (.76, .735, .67), sstep(.0068, .0044, np.abs(z + .10 * (.125 - x) + .002 * n1 - .163)) * nx); bl = sstep(.036, .041, K[:, 0] + .10 * np.abs(K[:, 1])) * (z > .19); bc = shades(.5 + .3 * n1, (.41, .375, .235), (.555, .50, .30)); bc = over(bc, (.11, .10, .09), near(K, (.099, 0, -.0165), (.008, .007, .009), .3)); bc = over(bc, (.20, .175, .12), sstep(.0016, .0007, np.abs(K[:, 2] + .0115 + .20 * (K[:, 0] - .05))) * (np.abs(y) > .008) * .8)
        c = lerp(c, bc, bl); c = eyepaint(c, K, (.012, .0325, .0080), .0058, rim=(.05, .06, .055)); return c, (h * .45 + fine * .05) * (1 - nk) + st * .10 * (1 - bl), .78 - .16 * nk - .25 * bl
    fl = lambda P, N: over(BACK + 0 * P, (-.4, 0, -1.), sstep(.15, .18, P[:, 2]) * (P[:, 0] < .185)); return s, paint, fl, dict(O=O, L=10, cells=dict(quill=quillroom((.205, .180, .160), (.50, .46, .40)), tail=quillroom((.50, .475, .43), (.70, .675, .61))))
def riverduck_mesh(seed):
    B = riverduck(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]
    for e in (-1, 1): eye(b, O + A([.0120, e * .0305, .0083]), .0070, (.30, e * .94, .10), "brown", seed, 16); quills(b, B, "quill", [(-.095, e * .078, .108), (-.120, e * .064, .128)], [(-1, -e * .30, .16), (-1, -e * .42, .10)], (0, e * .90, .44), 5, (.108, .080), .0200, 0, .0013, .02, key_seed(seed, "q", e), .0012)
    quills(b, B, "tail", [(-.172, -.030, .117), (-.172, .030, .117)], [(-1, -.34, .26), (-1, .34, .26)], (.25, 0, 1), 9, (.070, .070), .0215, 0, .0013, -.06, seed, .0004); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0424 FOREST SONGBIRD, perched. The origin is the point on the twig between its feet
# =====================================================================================
SGX = [(.050, 0, .074), (.026, 0, .078), (.014, 0, .060), (0, 0, .042), (-.022, 0, .026), (-.045, 0, .008)]
@animal("Songbird", .00165, extra=(("quill", .0085, .042), ("tail", .0085, .055), ("bill", .008, .012), ("leg", .005, .030)))
def songbird():
    a = .80; M = pitch(a); s = Sculpt(); s.ball((-.001, 0, .0425), (.0345, .0225, .0225), .01, M); s.ball((.0085, 0, .0480), (.0230, .0215, .0205), .01, M); s.bone((-.016, 0, .029), (-.036, 0, .0130), .0150, .0050, .012, 1.2); O = A([.0215, 0, .0765]); s.bone((.013, 0, .060), O, .0185, .0155, .01); s.ball(O, (.0178, .0158, .0156), .008); s.bone(O + A([.010, 0, -.001]), O + A([.0190, 0, -.0022]), .0072, .0036, .006)
    for e in (-1, 1): s.ball((-.0085, e * .0178, .0400), (.0300, .0068, .0140), .004, pitch(.86)); bed(s, O + A([.0062, e * .0142, .0022]), .0026, .002); s.bone((.004, e * .0085, .026), (.0050, e * .0095, .0135), .0072, .0026, .006)
    s.joint(body=(-.002, 0, .042), chest=(.008, 0, .05), neck=(.016, 0, .064), head=tuple(O - A([.004, 0, 0])), tail=(-.033, 0, .0155), wing_l=(.010, .019, .058), hip_l=(.004, .0085, .026), ankle_l=(.005, .0095, .0135))
    def paint(P, N, st, cl):
        x, y, z = P.T; K = P - O; n1 = fbm3(P * 90, 93, 3); h, e, rnd, sh, s_, th = body_feathers(P, SGX, .0046, .0050, 37, .020); bk = N @ A([-math.sin(a), 0, math.cos(a)]); back = shades(.5 + .5 * n1 + .5 * (rnd - .5), (.180, .190, .158), (.265, .280, .228), (.350, .362, .298)); br = shades(.5 + .5 * n1 + .5 * (rnd - .5), (.440, .310, .200), (.580, .425, .275), (.675, .530, .37)); c = lerp(br, back, sstep(-.05, .40, bk + .15 * n1)); c = over(c, (.74, .705, .63), sstep(.034, .022, z + .006 * n1) * sstep(.1, -.3, bk)); c = feathered(c, h, e, rnd, st, dark=.18)
        m, w, wh, we, wr, ws, u, v = wingfield(P, N, (-.0085, 0, .040), .030, .0140, .86, 41, 1.2); wc = back * (.95 - .40 * w[1] - .42 * w[2])[:, None]; wc = over(wc, (.74, .70, .61), (sstep(.05, .02, np.abs(u - .235)) + sstep(.045, .02, np.abs(u + .135))) * .85); c = lerp(c, feathered(wc, wh, we, wr, st, rim=(.46, .46, .38), rimw=.5), m); h = h * (1 - m) + wh * m * 1.2
        hd = sstep(.062, .068, z + .35 * (x - .015)); hc = over(br * .98, (.105, .108, .108), sstep(.0010, .0035, K[:, 2] - .10 * K[:, 0] + .0008 * n1)); hc = over(hc, (.72, .685, .61), near(K, (.004, 0, -.0045), (.012, .018, .0030), .4) * (np.abs(y) > .004)); hc = over(hc, (.105, .108, .108), near(K, (.0165, 0, -.0090), (.0075, .0070, .0045), .4)); c = lerp(c, hc, hd); c = eyepaint(c, K, (.0062, .0146, .0022), .0024); return c, h * .16 * (1 - hd) + st * .05, .82 + 0 * x
    fl = lambda P, N: A([-.72, 0, -.70]) + 0 * P; return s, paint, fl, dict(O=O, L=7, cells=dict(quill=quillroom((.150, .152, .135), (.44, .44, .365)), tail=quillroom((.165, .168, .150), (.36, .365, .305)), bill=billroom((.145, .135, .125), (.06, .056, .054)), leg=scute((.225, .185, .150), 14)))
def songbird_mesh(seed, perch=True):
    B = songbird(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]
    for e in (-1, 1): eye(b, O + A([.0062, e * .0136, .0023]), .0028, (.34, e * .93, .08), "dark", seed, 14); quills(b, B, "quill", [(-.0205, e * .0195, .0285), (-.0265, e * .0145, .0300)], [(-.70, -e * .16, -.72), (-.74, -e * .22, -.66)], (-.45, e * .80, .42), 5, (.034, .024), .0062, 0, .0005, .02, key_seed(seed, "q", e), .0004)
    quills(b, B, "tail", [(-.0315, -.0045, .0165), (-.0315, .0045, .0165)], [(-.68, -.07, -.73), (-.68, .07, -.73)], (-.73, 0, .68), 6, (.052, .052), .0075, 0, .0005, .0, seed, .0002); twig(b, B, "bill", [O + A([.0165, 0, -.0020]), O + A([.0225, 0, -.0030]), O + A([.0290, 0, -.0050])], (.0036, .0025, .0006), 8); r = .0048
    for e in (-1, 1):
        an = A([.0010, e * .0100, .0040 + .0012]); twig(b, B, "leg", [(.0050, e * .0095, .0150), (.0040, e * .0098, .0100), an, an + A([-.0008, 0, -.0048])], (.0014, .0012, .0013, .0015), 7)
        for i, (oy, s_) in enumerate(((-.0036, 1), (0, 1), (.0036, 1), (0, -1))): t = np.linspace(0, 1, 8); a_ = np.radians(96 - s_ * (12 + (118 if s_ > 0 else 104) * t)); twig(b, B, "leg", np.stack([(r + .0009) * np.cos(a_), e * .0100 + oy * np.minimum(t * 3, 1), (r + .0009) * np.sin(a_) - r], 1), (.0012, .0010, .0009, .0004), 6)
    if perch:
        g = np.random.default_rng(seed); limb(b, path(seed, [(.012, -.105, -.018), (.004, -.055, -.008), (0, 0, -r), (.0, .055, -r - .001), (.010, .125, .010)], .0, 26), np.linspace(.0060, .0040, 26), BARK_OAK, seed, rough=.10); limb(b, path(seed + 1, [(.001, .070, -r - .001), (.018, .095, .012), (.026, .120, .034)], 0, 12), np.linspace(.0030, .0012, 12), BARK_OAK, seed + 1, rough=.1); P = A([(.010, .125, .010), (.026, .120, .034), (.020, .100, .018), (.012, -.105, -.018), (.006, .098, .004)]); leaves(b, P, A([(.3, .8, .4), (.4, .2, .9), (.8, .3, .1), (.2, -.8, .5), (-.6, .5, .5)]), Z, A([.036, .040, .034, .038, .032]), A([.017, .019, .016, .018, .015]), CELL["orchard"], LEAF8, .15)
    return dict(buf=b, joints=B.sc.joints)
