"""Insects, crab, fish, shells, anemone, nest and burrow of the wildlife set (ORRA-0425 to 0431, 0437 to 0440)."""
import functools, math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_flora import worley2
from orra_props import *
from orra_props import unit
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_creatures import *
from orra_animals import *
from orra_birds import scute, pitch

A = np.array; WINGS = "M_BM_DragonflyWing"; SHELL = "M_BM_SnailShell"; CLAM = "M_BM_ClamShell"; ANEM = "M_BM_Anemone"; EGG = "M_BM_EggShell"
class Rooms:
    """Named rooms (u0, v0, du, dv) on a texture that is not tied to one body, for twig() and blade()."""
    def __init__(s, mat, **r): s.mat, s.r = mat, r
    def cell(s, n, u, v): o = s.r[n]; return np.stack([o[0] + o[2] * np.asarray(u, float), o[1] + o[3] * np.asarray(v, float)], -1)
def wing(b, B, cell, hinge, span, lead, trail, dirs, t=.0004, n=17, m=9, cup=.0, seed=0, mat=None, wave=0.):
    """One insect wing. lead / trail = distance of the two edges from the span axis at even steps from hinge to tip; dirs = (span axis, forward axis, up)."""
    S_, F_, U_ = [unit(A(d, float)) for d in dirs]; q = np.linspace(0, 1, n); a = catmull(A(lead, float), q * (len(lead) - 1)); c = catmull(A(trail, float), q * (len(trail) - 1)); k_ = np.sqrt(np.clip(1 - np.clip((q - .74) / .262, 0, 1) ** 2.4, .0008, 1)); mid_ = (a + c) / 2; a, c = mid_ + (a - mid_) * k_, mid_ + (c - mid_) * k_; w = np.linspace(0, 1, m); G = A([[A(hinge) + S_ * span * s_ + F_ * (x0 + (x1 - x0) * k) + U_ * (cup * span * (s_ * (1 - s_) * 4 * .5 - (k - .5) ** 2 * .6) + wave * math.sin(k * 9) * s_) for k in w] for s_, x0, x1 in zip(q, a, c)]); return blade(b, B, cell, G, t, seed, .5, mat)
def feelers(b, B, cell, p, d, L, r, seed, barbs=0, club=False):
    for e in (-1, 1):
        o = A(p) * A([1, e, 1]); w = A(d) * A([1, e, 1]); P = path(seed, [o, o + w * L * .5 + A([0, 0, .06 * L]), o + w * L + A([0, e * .05 * L, 0])], 0, 9); twig(b, B, cell, P, (r, r * .8, r * (1.9 if club else .5)), 5)
        if barbs: T = unit(w); s_ = unit(np.cross(T, Z)); [twig(b, B, cell, [P[0] + (P[-1] - P[0]) * k + (P[4] - (P[0] + P[-1]) / 2) * 4 * k * (1 - k), P[0] + (P[-1] - P[0]) * k + (P[4] - (P[0] + P[-1]) / 2) * 4 * k * (1 - k) + (s_ * q + T * .55) * L * .16 * math.sin(math.pi * min(k + .12, 1)) ** .7], (r * .45, r * .25), 4) for k in np.linspace(.12, .96, barbs) for q in (-1, 1)]
def bugleg(b, B, P, r=.00035, cell="leg"): twig(b, B, cell, path(1, P, 0, 9), (r * 1.3, r, r * .6), 5)

# =====================================================================================
# 0425 MOTH, wings spread flat   0426 LARGE TWILIGHT BUTTERFLY
# =====================================================================================
def bands(u, v, seq, wav=.035, k=5): return sum(sstep(w * 1.5, w * .6, np.abs(v + wav * np.sin(u * k * 2 * np.pi + p) + .10 * (u - .5) ** 2 - c)) * s for c, w, s, p in seq)
def mothwing(hind):
    def fn(u, v):
        n1 = np.sin(u * 23 + 5 * np.sin(v * 9)) * np.sin(v * 31 + 3 * np.sin(u * 7)); vein = sstep(.05, .015, np.abs((u * 7 + .5 * v) % 1 - .5) * (1 - .3 * v)) * .5; c = shades(.5 + .22 * n1 + .25 * (v - .5), (.335, .300, .262), (.470, .425, .372), (.600, .555, .490)); dark = bands(u, v, [(.24, .012, .9, 0.), (.30, .006, .7, .6), (.62, .014, .95, 1.1), (.69, .006, .6, 1.8), (.87, .020, .35, 2.4)] if not hind else [(.45, .012, .7, 0.), (.72, .016, .8, 1.4)]); c = over(c, (.165, .140, .122), dark); c = over(c, (.69, .645, .565), bands(u, v, [(.655, .010, .8, 1.4)])); c = over(c, (.40, .300, .215), sstep(.46, .54, v) * sstep(.60, .52, v) * .45)
        if not hind: q = np.hypot((u - .34) * .42, v - .46); c = over(c, (.17, .145, .125), sstep(.050, .042, q)); c = over(c, (.315, .375, .415), sstep(.034, .028, q)); c = over(c, (.70, .655, .575), sstep(.010, .006, q))
        c = over(c, tuple(A((.16, .14, .125)) + .30), sstep(.955, .97, v)); c = np.where(((u * 11) % 1 < .38)[..., None] & (v > .955)[..., None], A((.20, .17, .15)), c); return c, vein * .05 + .02 * n1, .88 + 0 * u
    return fn
@animal("Moth", .00068, extra=(("fore", .024, .044), ("hind", .024, .030), ("leg", .0030, .014)))
def moth():
    s = Sculpt(); s.ball((.0070, 0, .0066), (.0090, .0064, .0056), .004); s.ball((.0165, 0, .0058), (.0038, .0040, .0036), .002); s.chain([(.001, 0, .0062), (-.012, 0, .0058), (-.0255, 0, .0042)], [.0052, .0050, .0014], .003, n=8)
    s.joint(body=(.005, 0, .0065), wing_fore_l=(.0095, .0045, .0082), wing_hind_l=(.0030, .0045, .0076))
    def paint(P, N, st, cl): x, y, z = P.T; n1 = fbm3(P * 260, 3, 2); c = shades(.5 + .4 * n1 + .5 * (st - .5), (.27, .235, .205), (.41, .37, .325), (.56, .515, .455)); c = over(c, (.19, .16, .14), sstep(.35, .75, np.sin(x * 1500)) * (x < .0) * .75); c = over(c, (.62, .57, .50), sstep(.0118, .0128, x) * sstep(.0150, .0140, x) * .8); return c, st * .05, .9 + 0 * x
    return s, paint, None, dict(L=6, cells=dict(fore=mothwing(0), hind=mothwing(1), leg=lambda u, v: (shades(.4 + .4 * np.sin(v * 30), (.20, .17, .15), (.42, .38, .33)), 0 * u, .8 + 0 * u)))
def moth_mesh(seed):
    B = moth(); b = PBuf(); B.add(b, B.mat, seed, 0.)
    for e in (-1, 1):
        wing(b, B, "hind", (.0020, e * .0035, .0054), .0300, [.0070, .0085, .0060, -.0010], [-.0060, -.0175, -.0180, -.0070], ((-.42, e * .905, -.02), (.905, e * .42, 0), Z), .00030, 13, 9, .05, seed); wing(b, B, "fore", (.0090, e * .0035, .0074), .0440, [.0030, .0062, .0066, .0050, .0006], [-.0060, -.0120, -.0165, -.0190, -.0105], ((-.26, e * .965, -.075), (.965, e * .26, 0), Z), .00034, 17, 9, .07, seed + 1)
        eye(b, (.0180, e * .0030, .0062), .0014, (.4, e * .9, .1), "dark", seed, 10); [bugleg(b, B, [(x, e * .0035, .0040), (x + dx * .5, e * .0080, .0052), (x + dx, e * .0115, .0003)], .00042) for x, dx in ((.0140, .0065),)]
    feelers(b, B, "leg", (.0190, .0016, .0072), (.55, .82, .10), .0150, .00030, seed, 13); locks(b, B, B.mat, seed + 1, 420, .0042, .0011, .55, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.004) & (P[:, 0] < .0155) & (P[:, 2] > .005)) * 1.); locks(b, B, B.mat, seed + 2, 90, .0050, .0011, .15, lambda P, N: BACK + 0 * P, lambda P: (P[:, 0] < -.021) * 1.); return dict(buf=b, joints=B.sc.joints)
def flywing(hind):
    def fn(u, v):
        fan = (u - .5) * 6.0 / (1 + .15 * v); cellv = np.abs(fan % 1 - .5); vein = sstep(.035, .012, np.abs(cellv - .5) * (.35 + .9 * v)) * (v > .22) + sstep(.012, .005, np.abs(np.hypot((u - .45) * .55, v - .20) - .17)) * .9; vein = np.clip(vein, 0, 1); n1 = np.sin(u * 31 + 4 * np.sin(v * 11)) * np.sin(v * 27); c = shades(.35 + .12 * n1 + .65 * (1 - v), (.100, .125, .165), (.165, .220, .285), (.255, .335, .400)); q = v + .03 * np.sin(fan * 2 * np.pi) + .12 * (u - .5) ** 2; c = over(c, (.640, .425, .200), sstep(.075, .045, np.abs(q - .66)) * sstep(.5, .32, cellv + .12) * .95); c = over(c, (.40, .225, .13), sstep(.012, .004, np.abs(np.abs(q - .66) - .055)) * .5)
        c = over(c, (.745, .700, .600), sstep(.10, .07, np.hypot(cellv * .62, (q - .84) * 1.5)))
        if hind: d = np.hypot((u - .70) * .60, v - .72); c = over(c, (.075, .085, .105), sstep(.100, .092, d)); c = over(c, (.56, .30, .17), sstep(.072, .066, d) * sstep(.036, .042, d)); c = over(c, (.42, .51, .56), sstep(.030, .024, d))
        c = over(c, (.055, .062, .078), vein * .9); c = over(c, (.055, .062, .078), sstep(.92, .955, q)); return c, vein * .08, .72 - .15 * vein
    return fn
@animal("Butterfly", .00085, extra=(("fore", .042, .074), ("hind", .046, .058), ("leg", .0030, .022)))
def butterfly():
    s = Sculpt(); s.ball((.0080, 0, .0165), (.0100, .0050, .0058), .003); s.ball((.0190, 0, .0170), (.0035, .0036, .0034), .002); s.chain([(.000, 0, .0165), (-.014, 0, .0160), (-.0315, 0, .0140)], [.0042, .0044, .0014], .003, n=9)
    s.joint(body=(.006, 0, .0165), wing_fore_l=(.0115, .0030, .0200), wing_hind_l=(.0045, .0030, .0195))
    def paint(P, N, st, cl): x, y, z = P.T; c = shades(.5 + .6 * (st - .5), (.085, .100, .130), (.140, .170, .215), (.23, .28, .33)); c = over(c, (.60, .42, .22), sstep(.5, .85, np.sin(x * 1100)) * (x < -.002) * .55); return c, st * .05, .85 + 0 * x
    return s, paint, None, dict(L=6, cells=dict(fore=flywing(0), hind=flywing(1), leg=lambda u, v: (shades(.3 + .5 * v, (.09, .10, .12), (.24, .26, .28)), 0 * u, .6 + 0 * u)))
def butterfly_mesh(seed, up=38.):
    """up = angle of the wings above the horizontal, 88 = closed."""
    B = butterfly(); b = PBuf(); B.add(b, B.mat, seed, 0.); a = math.radians(up); gap = .0009 if up > 80 else 0
    for e in (-1, 1):
        s1 = A([0, e * math.cos(a), math.sin(a)]); n1 = A([0, -e * math.sin(a), math.cos(a)]); mixd = lambda f, dz=0.: (s1 * math.sqrt(1 - f * f) + X * f, X * math.sqrt(1 - f * f) - s1 * f, n1); o = A([0, e * (.0030 + gap), 0])
        wing(b, B, "hind", o + A([.0040, 0, .0185]) - n1 * .0004, .0580, [.0090, .0190, .0205, .0150, .0010], [-.0080, -.0210, -.0265, -.0245, -.0085], mixd(-.50), .00042, 21, 13, .05, seed); wing(b, B, "fore", o + A([.0110, 0, .0192]) + n1 * .0004, .0760, [.0050, .0110, .0150, .0150, .0050], [-.0070, -.0190, -.0245, -.0215, -.0130], mixd(.30), .00046, 23, 13, .06, seed + 1)
        eye(b, (.0200, e * .0026, .0178), .0017, (.42, e * .88, .15), "dark", seed, 12); [bugleg(b, B, [(x, e * .0030, .0130), (x + dx * .45, e * .0100, .0135), (x + dx * .8, e * .0135, .0040), (x + dx, e * .0150, .0003)], .00045) for x, dx in ((.0140, .0085), (.0085, .0000), (.0040, -.0100))]
    feelers(b, B, "leg", (.0212, .0014, .0190), (.80, .42, .42), .0260, .00030, seed, 0, True); locks(b, B, B.mat, seed + 1, 260, .0036, .0010, .45, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.001) & (P[:, 0] < .0165)) * 1.); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0427 DRAGONFLY on a reed
# =====================================================================================
def close_v(a, band):
    """Lets a texture repeat top to bottom: towards both edges it is mixed with its own mirror image, half and half at the edge itself."""
    n = len(a); d = np.minimum(np.arange(n) + .5, n - .5 - np.arange(n)) / n; w = (.5 * sstep(band, 0, d)).reshape((n,) + (1,) * (a.ndim - 1)); return a * (1 - w) + a[::-1] * w
def tex_dragonwing(out, n=1024):
    """Two wings: upper half fore wing, lower half hind wing; u = across, v = hinge to tip. Alpha = opacity of the thin skin between the veins."""
    rgb = np.zeros((n, n, 3), np.float32); al = np.zeros((n, n), np.float32); H = np.zeros((n, n), np.float32)
    x, y = (np.arange(n) + .5) / n, 1 - (np.arange(n) + .5) / n; U, V = np.meshgrid(x, y); half = V > .5; v = np.where(half, V * 2 - 1, V * 2); d1, d2 = worley2(n, 26, 92, 991)[:2]; e = sstep(.10, .03, d2 - d1); long_ = np.max([sstep(.012, .005, np.abs(U - (c + k * np.sin(v * np.pi * .9) + .05 * v))) for c, k in ((.94, 0), (.86, .02), (.70, .05), (.46, .07), (.22, .05))], 0); rung = sstep(.10, .04, np.abs((v * 34) % 1 - .5) * 2) * (U > .86); rim = np.maximum(sstep(.03, .012, U), sstep(.97, .985, U)); ve = np.clip(np.maximum.reduce([e * .85, long_, rung * .7, rim]), 0, 1); st = (np.abs(v - .84) < .045) & (U > .875)
    c = ramp(np.clip(.5 + .3 * np.sin(U * 9 + v * 14), 0, 1), [(0, (.52, .57, .56)), (1, (.72, .72, .62))]); c = over(c, (.105, .095, .080), ve); c = np.where(st[..., None], A((.30, .165, .09)), c); c = over(c, (.50, .36, .18), sstep(.16, .02, v) * .7); a = np.maximum(.20 + .22 * sstep(.14, .02, v), ve * .95); a = np.where(st, .97, a)
    for k in (0, n // 2): c, a, ve = [np.roll(close_v(np.roll(q, k, 0), .03), -k, 0) for q in (c, a, ve)]                 # both wings: hinge and tip meet without a line
    finish(out, "DragonflyWing", .06, c, ve * .03, .22 + .3 * ve, ao_k=0.); write_png(f"{out}/T_BM_DragonflyWing_BC.png", (np.concatenate([np.clip(c, 0, 1), a[..., None]], -1) * 255 + .5).astype(np.uint8))
register_material(WINGS, .06, tex_dragonwing, kind="masked")
@animal("Dragonfly", .00075, extra=(("leg", .0030, .018),))
def dragonfly():
    s = Sculpt(); s.ball((.0060, 0, .0050), (.0085, .0050, .0064), .003); s.ball((.0165, 0, .0042), (.0030, .0030, .0032), .002); s.chain([(-.001, 0, .0058), (-.0100, 0, .0064), (-.034, 0, .0058), (-.0520, 0, .0050)], [.0034, .0023, .0021, .0017], .002, n=16); s.both(lambda e: s.bone((-.0530, e * .0008, .0050), (-.0570, e * .0016, .0052), .0008, .0003, .0008))
    s.joint(body=(.005, 0, .005), wing_fore_l=(.0085, .0026, .0106), wing_hind_l=(.0040, .0026, .0104), abdomen=(-.004, 0, .006))
    def paint(P, N, st, cl): x, y, z = P.T; f = (-(x + .004) / .0053) % 1; c = shades(.5 + .3 * fbm3(P * 300, 5, 2), (.13, .19, .20), (.205, .305, .315), (.30, .42, .42)); c = over(c, (.06, .07, .072), sstep(.20, .08, np.minimum(f, 1 - f)) * (x < -.005) * .9); c = over(c, (.60, .50, .26), sstep(.0006, .0002, np.abs(np.abs(y) - .0030 - .10 * (z - .005))) * (x > .000) * (x < .0135) * .85); c = over(c, (.60, .50, .26), sstep(.16, .08, np.abs(f - .5)) * sstep(.2, .6, np.abs(N[:, 1])) * (x < -.012) * .7); return c, 0 * x, .34 + 0 * x
    return s, paint, None, dict(L=4, cells=dict(leg=lambda u, v: (shades(.3 + 0 * v, (.05, .05, .05), (.16, .15, .13)), 0 * u, .4 + 0 * u)))
def dragonfly_mesh(seed, reed=True):
    B = dragonfly(); b = PBuf(); B.add(b, B.mat, seed, 0.); R = Rooms(WINGS, fore=(1., .5, -1., .5), hind=(1., 0., -1., .5))
    for e in (-1, 1):
        wing(b, R, "hind", (.0040, e * .0020, .0104), .0430, [.0022, .0034, .0040, .0042, .0010], [-.0060, -.0120, -.0098, -.0072, -.0022], ((-.16, e * .985, .10), (.985, e * .16, 0), Z), .00016, 15, 7, .03, seed, WINGS, .00025); wing(b, R, "fore", (.0092, e * .0020, .0106), .0460, [.0018, .0028, .0036, .0040, .0010], [-.0030, -.0072, -.0076, -.0062, -.0020], ((.10, e * .99, .14), (.99, -e * .10, 0), Z), .00016, 15, 7, .03, seed + 1, WINGS, .00025)
        eye(b, (.0172, e * .0022, .0050), .0026, (.45, e * .80, .35), "dark", seed, 14, .8, 3); [bugleg(b, B, [(x, e * .0030, .0014), (x + dx * .4, e * .0068, -.0010), (x + dx, e * .0024, -.0046)], .00038) for x, dx in ((.0118, .0052), (.0078, .0010), (.0040, -.0035))]
    if reed: P = path(seed, [(-.150, 0, -.0070), (-.05, 0, -.0066), (.03, 0, -.0068), (.095, .002, -.0075)], 0, 24); tube(b, P, np.linspace(.0030, .0019, 24), WILLOW, 8, seed)
    return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0428 COASTAL CRAB
# =====================================================================================
@animal("Crab", .0026)
def crab():
    s = Sculpt(); s.ball((0, 0, .0375), (.0440, .0560, .0195), .01); s.ball((.0130, 0, .0400), (.0340, .0470, .0170), .012); s.ball((-.004, 0, .0290), (.0360, .0440, .0140), .01); [s.ball((.0390 - .0035 * abs(k), k * .0092, .0385), (.0060, .0044, .0036), .004) for k in (-2, -1, 0, 1, 2)]
    [s.ball((.024 - .0092 * k, e * (.0495 + .0035 * math.sin(k * .8)), .0400), (.0050, .0052, .0030), .003) for k in range(4) for e in (-1, 1)]; s.both(lambda e: s.ball((-.012, e * .016, .0520), (.018, .0135, .0050), .010)); s.both(lambda e: s.ball((.016, e * .021, .0520), (.013, .0125, .0045), .008)); s.both(lambda e: s.ball((.0475, e * .0185, .0500), (.0066, .0070, .0062), .004, neg=True))          # shallow hollow in the front edge of the shell, wide enough for the grid of the mesh
    s.joint(body=(0, 0, .036))
    for e in (-1, 1):
        big = 1.12 if e > 0 else .92
        for k, (ax_, ay, r1) in enumerate(((.026, .100, 1.), (.004, .112, 1.05), (-.020, .106, 1.), (-.040, .086, .85))):
            o = A([.018 - .0135 * k, e * .040, .031]); t = A([ax_ * 1.35, e * ay, .0010]); m1 = o * .45 + t * .55 + A([0, 0, .040 * r1]); m2 = o * .20 + t * .80 + A([0, 0, .0225 * r1]); s.bone(o, m1, .0068 * r1, .0062 * r1, .006, .72, X); s.bone(m1, m2, .0055 * r1, .0044 * r1, .003, .75, X); s.bone(m2, t, .0040 * r1, .0011, .003, .75, X)
            if e > 0: s.joint(**{f"leg{k + 1}_root_l": o, f"leg{k + 1}_knee_l": m1, f"leg{k + 1}_foot_l": m2})
        o = A([.030, e * .036, .031]); m1 = A([.058, e * .062, .036]); w = A([.082, e * .050, .030]); s.bone(o, m1, .0085, .0090, .006); s.bone(m1, w, .0085, .0078, .004); d = unit(A([.80, -e * .60, -.05])); c = w + d * .017 * big; n_ = unit(A([.60, e * .80, 0])); s.bone(w + d * .004, w + d * .026 * big, .0088 * big, .0135 * big, .004, .72, Z)
        up_ = w + d * .030 * big; s.chain([up_ + n_ * .0068 * big, up_ + d * .016 * big + n_ * .0092 * big, up_ + d * .031 * big + n_ * .0018 * big], [.0072 * big, .0056 * big, .0014], .005, .8, Z, n=5); s.chain([up_ - n_ * .0066 * big, up_ + d * .015 * big - n_ * .0068 * big, up_ + d * .028 * big - n_ * .0010 * big], [.0064 * big, .0048 * big, .0014], .005, .8, Z, n=5)
        if e > 0: s.joint(claw_root_l=o, claw_elbow_l=m1, claw_wrist_l=w, claw_thumb_l=up_ + n_ * .0068)
    def disp(P): return .00045 * np.maximum(fbm3(P * 230, 7, 2), 0) * (P[:, 2] > .036)
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 34, 8, 3); n2 = fbm3(P * 230, 7, 2); bd = near(P, (0, 0, .037), (.048, .060, .024), .12); c = shades(.5 + .5 * n1 + .2 * n2, (.150, .185, .175), (.255, .305, .275), (.375, .405, .345)); c = over(c, (.545, .400, .270), sstep(.15, .55, n2 + .5 * n1) * .6); lg = shades(.5 + .4 * n1 + .3 * n2, (.330, .185, .130), (.480, .290, .200), (.585, .400, .285)); c = lerp(lg, c, bd); c = over(c, (.64, .575, .465), sstep(-.1, -.6, N[:, 2]) * .9); c = over(c, (.225, .245, .225), (1 - bd) * sstep(.45, .75, np.sin((np.abs(y) + .4 * z) * 210)) * .55 * (N[:, 2] > -.3)); c = over(c, (.12, .10, .092), sstep(.0145, .004, z) * (1 - bd) * .9)
        cl_ = near(P, (.118, .020, .029), (.020, .022, .016), .35) + near(P, (.112, -.024, .029), (.020, .022, .016), .35); c = over(c, (.70, .60, .47), np.clip(cl_, 0, 1) * .8); return c, n2 * .16 + .05 * st, .42 + .20 * np.clip(n2 + .3, 0, 1)
    return s, paint, None, dict(L=2, disp=disp)
def crabeye(b, T, M, k, seed, e, up=1.):
    """Eye on its stalk: the stalk is rooted in the shell, its end is a cup turned to where the eye looks, and the eyeball sits in the cup. T = map of points, M = turn, k = size."""
    c = T((.0452, e * .0182, .0412 + .0160 * up)); n = unit(M @ A([.60, e * .45, .66])); o = T((.0385, e * .0150, .0420)); f = c - .0022 * k * n; d = unit(f - o); L = np.linalg.norm(f - o); eye(b, c, .0034 * k, n, "dark", seed, 16, .95)
    lathe(b, [(0, 0), (.0036 * k, 0), (.0031 * k, .30 * L), (.0026 * k, .62 * L), (.0026 * k, .85 * L), (.0022 * k, L), (0, L)], o, d, 14, HORN, seed, closed=False)
    lathe(b, [(0, -.0040 * k), (.0020 * k, -.0036 * k), (.0033 * k, -.0022 * k), (.0038 * k, -.0004 * k), (.0037 * k, .0005 * k), (.0033 * k, .0008 * k), (.0030 * k, .0002 * k)], c, n, 16, HORN, seed + 1, closed=False)
def crab_mesh(seed):
    B = crab(); b = PBuf(); B.add(b, B.mat, seed, .1); [crabeye(b, lambda p: A(p, float), np.eye(3), 1., seed, e) for e in (-1, 1)]; return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0429 FRESHWATER FISH   0430 SCHOOL OF SMALL FISH
# =====================================================================================
def finroom(base, edge, rays=13, spot=None):
    def fn(u, v): f = np.abs((u * rays) % 1 - .5) * 2; ray = sstep(.45, .15, f); c = shades(.35 + .35 * ray + .25 * (1 - v), *[tuple(A(base) * k) for k in (.70, 1., 1.20)]); c = over(c, edge, sstep(.82, 1., v) * .7); c = over(c, spot, sstep(.35, .7, np.sin(v * 26) * np.sin(u * rays * 1.57)) * .7) if spot else c; return c, .25 * ray, .45 + 0 * u
    return fn
def fin(b, B, cell, root, tip, up_n, t, seed=0, sweep_=0., n=9, m=11, cup=0.):
    """Fin between a root line and a tip line (points in order), with a slightly toothed free edge."""
    R_, T_ = A(root, float), A(tip, float); k = np.linspace(0, len(R_) - 1, m); r = np.stack([catmull(R_[:, i], k) for i in range(3)], 1); k = np.linspace(0, len(T_) - 1, m); q = np.stack([catmull(T_[:, i], k) for i in range(3)], 1); q = r + (q - r) * (1 - .05 * (np.arange(m) % 2))[:, None]; s_ = np.linspace(0, 1, n)[:, None, None]; G = r[None] * (1 - s_) + q[None] * s_ + A(up_n, float) * cup * (s_ * (1 - s_) * 4 * .25); return blade(b, B, cell, G, t, seed, .35)
FSX = [(.165, 0, .002), (.12, 0, .002), (0, 0, 0), (-.10, 0, .002), (-.150, 0, .004)]
@animal("RiverFish", .0040, extra=(("tail", .060, .055), ("fin", .070, .045)))
def riverfish():
    s = Sculpt(); s.chain([(.128, 0, .000), (.075, 0, .003), (.010, 0, .002), (-.055, 0, .002), (-.110, 0, .003), (-.142, 0, .004)], [.0260, .0430, .0490, .0385, .0205, .0155], .02, .50, n=15); s.bone((.120, 0, -.001), (.158, 0, -.0035), .0250, .0095, .02, .62); s.bone((.120, 0, -.012), (.154, 0, -.0115), .0130, .0060, .01, .75); s.ball((.166, 0, -.0078), (.012, .012, .0016), .003, neg=True)
    s.both(lambda e: bed(s, (.1335, e * .0150, .0075), (.0070, .0050, .0070), .003)); s.both(lambda e: s.ball((.098, e * .0245, -.002), (.0085, .0040, .026), .004, pitch(.12)))
    s.joint(head=(.115, 0, 0), spine_1=(.05, 0, .002), spine_2=(-.02, 0, .002), spine_3=(-.09, 0, .003), tail=(-.142, 0, .004), pectoral_l=(.086, .023, -.018))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 26, 9, 3); n2 = fbm3(P * 120, 10, 2); h, edge, rnd, sh = scallops(.17 - x, z + .5 * np.abs(y), .0068, .0076, 9); body = sstep(.094, .088, x + .10 * z); up = z / .045 + .3 * n1; c = shades(sstep(-.75, 1.0, up), (.690, .655, .555), (.565, .520, .385), (.335, .340, .245), (.180, .200, .160)); c = over(c, (.105, .115, .095), sstep(.36, .52, n2 + .25 * n1) * sstep(-.15, .30, up) * .75); c = over(c, (.545, .345, .205), sstep(.0055, .002, np.abs(z - .001 - .002 * n1)) * body * .35); c = c * (1 - body * (.26 * edge - .10 * (rnd - .5)))[:, None]
        hd = 1 - body; gill = sstep(.0016, .0006, np.abs(np.hypot((x - .121) * .95, z + .002) - .0275)) * (x < .112) * hd; c = over(c, (.13, .125, .10), gill * .85); c = over(c, (.60, .47, .28), near(P, (.108, .02, -.006), (.012, .03, .014), .5) * .35); c = over(c, (.10, .09, .08), near(P, (.150, .008, .0075), (.0018, .006, .0014), .3) + near(P, (.150, -.008, .0075), (.0018, .006, .0014), .3)); return c, h * .22 * body - gill * .5, .30 + .10 * rnd * body
    return s, paint, None, dict(L=3, cells=dict(tail=finroom((.42, .375, .26), (.24, .22, .16), 17), fin=finroom((.50, .375, .235), (.36, .23, .145), 12, (.24, .20, .14))))
def riverfish_mesh(seed):
    B = riverfish(); b = PBuf(); B.add(b, B.mat, seed, 0.); [eye(b, (.1335, e * .0142, .0075), .0066, (.18, e * .97, .10), "pale", seed, 18, .7) for e in (-1, 1)]
    fin(b, B, "tail", [(-.140, 0, .0165), (-.146, 0, .004), (-.140, 0, -.0085)], [(-.205, 0, .049), (-.192, 0, .026), (-.180, 0, .004), (-.192, 0, -.018), (-.205, 0, -.041)], Y, .0022, seed, m=19, cup=.006); fin(b, B, "fin", [(.040, 0, .049), (.010, 0, .0495), (-.022, 0, .0455)], [(.018, 0, .083), (-.014, 0, .079), (-.044, 0, .062)], Y, .0020, seed + 1, m=15, cup=.004); fin(b, B, "fin", [(-.058, 0, -.034), (-.076, 0, -.028), (-.096, 0, -.019)], [(-.080, 0, -.062), (-.098, 0, -.052), (-.112, 0, -.035)], Y, .0018, seed + 2, cup=.003); fin(b, B, "fin", [(-.086, 0, .0285), (-.094, 0, .0265)], [(-.100, 0, .0440), (-.110, 0, .0370)], Y, .0024, seed + 3, n=5, m=5)
    for e in (-1, 1): fin(b, B, "fin", [(.0880, e * .0225, -.0135), (.0860, e * .0220, -.0200), (.0840, e * .0205, -.0255)], [(.0420, e * .0480, -.0140), (.0400, e * .0455, -.0250), (.0500, e * .0390, -.0350)], (0, e, .4), .0016, seed + 4, cup=.008); fin(b, B, "fin", [(.0120, e * .0120, -.0440), (.0000, e * .0110, -.0445)], [(-.0120, e * .0240, -.0700), (-.0260, e * .0200, -.0600)], (0, e, 0), .0016, seed + 5, m=7, cup=.003)
    return dict(buf=b, joints=B.sc.joints)
@animal("SmallFish", .0026, px=512, extra=(("tail", .016, .016), ("fin", .016, .012)))
def smallfish():
    s = Sculpt(); s.chain([(.026, 0, .000), (.012, 0, .0006), (-.006, 0, .0003), (-.024, 0, .0004), (-.032, 0, .0005)], [.0052, .0088, .0085, .0042, .0028], .004, .46, n=9); s.bone((.024, 0, 0), (.0320, 0, -.0005), .0050, .0024, .003, .7)
    def paint(P, N, st, cl): x, y, z = P.T; h, edge, rnd, sh = scallops(.04 - x, z + .5 * np.abs(y), .0021, .0024, 3); up = z / .008; c = shades(sstep(-.9, 1., up), (.720, .715, .665), (.640, .645, .600), (.330, .400, .400), (.165, .225, .240)); c = over(c, (.090, .115, .130), sstep(.0013, .0005, np.abs(z - .0012)) * sstep(.0215, .018, x) * .85); c = c * (1 - .16 * edge * (x < .017))[:, None]; e = near(P, (.0245, .0030, .0012), (.0024, .006, .0024), .12) + near(P, (.0245, -.0030, .0012), (.0024, .006, .0024), .12); c = over(c, (.72, .66, .46), np.clip(e, 0, 1)); q = near(P, (.0245, .0030, .0012), (.0014, .006, .0014), .15) + near(P, (.0245, -.0030, .0012), (.0014, .006, .0014), .15); c = over(c, (.03, .03, .03), np.clip(q, 0, 1)); return c, h * .06, .26 + 0 * x
    return s, paint, None, dict(L=2, cells=dict(tail=finroom((.46, .47, .42), (.30, .33, .33), 9), fin=finroom((.50, .50, .44), (.38, .40, .38), 7)))
def onefish(seed, bend=0., sz=1.):
    """One small fish, body curved like in a swimming stroke. UV2: x = how much this point swings (tail 1), y = its phase."""
    B = smallfish(); b = PBuf(); B.add(b, B.mat, seed, 0.); fin(b, B, "tail", [(-.0310, 0, .0030), (-.0325, 0, .0005), (-.0310, 0, -.0020)], [(-.0465, 0, .0098), (-.0400, 0, .0005), (-.0465, 0, -.0088)], Y, .0007, seed, n=4, m=7); fin(b, B, "fin", [(.002, 0, .0084), (-.009, 0, .0074)], [(-.0050, 0, .0158), (-.0140, 0, .0116)], Y, .0006, seed, n=4, m=5); fin(b, B, "fin", [(-.0100, 0, -.0062), (-.0180, 0, -.0045)], [(-.0155, 0, -.0118), (-.0215, 0, -.0080)], Y, .0006, seed, n=4, m=5)
    def curve(V): V = V.copy(); k = np.clip((.020 - V[:, 0]) / .06, 0, 1.2); V[:, 1] += bend * .012 * k ** 1.6; return V * sz
    b.deform(curve); ph = (seed % 97) / 97; b.W = [np.stack([np.clip((.020 * sz - v[:, 0]) / (.066 * sz), 0, 1) ** 1.5, np.full(len(v), ph)], 1) for v in b.V]; b.paint(lambda V, C: np.c_[C[:, :3], np.full(len(C), .25 + .5 * ph)]); return b
def school(seed, n=26):
    g = np.random.default_rng(seed); P = []; b = PBuf()
    while len(P) < n:
        p = g.uniform(-1, 1, 3)
        if np.linalg.norm(p) > 1: continue
        p = p * A([.56, .30, .19])
        if all(np.linalg.norm((p - q) * A([.75, 1.2, 1.4])) > .098 for q in P): P.append(p)
    for i, p in enumerate(P): yaw = .28 * math.sin(p[0] * 3.5) + g.normal(0, .10); f = onefish(key_seed(seed, i), g.uniform(-1, 1), g.uniform(.82, 1.18)); b.merge(f.xform(rot("z", yaw) @ pitch(g.normal(0, .09)), p + A([0, .10 * math.sin(p[0] * 3), 0])))
    return dict(buf=b)

# =====================================================================================
# 0431 SNAIL SHELLS   0438 CLAM   0437 ANEMONE
# =====================================================================================
def tex_snail(out, n=1024):
    """u = along the spiral (one tile per turn), v = round the tube. Growth lines and two dark spiral bands."""
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; L, F = fbm(n, 5, 3, 4, 921), fbm(n, 90, 5, 3, 922); v = 1 - y + .008 * L; c = ramp(np.clip(.5 + .35 * L + .25 * F, 0, 1), [(0, (.440, .345, .245)), (.5, (.600, .500, .375)), (1, (.735, .655, .530))]); bd = sum(sstep(w, w * .55, np.abs(v - c0)) for c0, w in ((.30, .035), (.52, .050), (.72, .022))); c = over(c, (.225, .140, .090), np.clip(bd * (.75 + .5 * F), 0, 1) * .85); gl = .5 + .5 * np.sin(2 * np.pi * (x * 34 + .6 * L)); c = c * (1 - .16 * sstep(.7, 1., gl))[..., None]; finish(out, "SnailShell", .04, c, .16 * gl + .10 * F, .34 + .12 * gl, ao_px=(2, 5))
def tex_clam(out, n=1024):
    """Left half: outside (u = round the shell, v = hinge to rim). Right half: inside, pale and smooth."""
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; L, F = fbm(n, 5, 4, 4, 931), fbm(n, 40, 40, 3, 932); u = (x * 2) % 1; o = x < .5
    def shell(v):
        """Colour and relief at the height v; beyond the rim (v > 1) the rings simply run on."""
        g = np.maximum(v + .010 * L, 0) ** 1.4 * 17; gl = .5 + .5 * np.cos(2 * np.pi * g); a = ramp(np.clip(.40 + .30 * gl + .35 * L + .15 * F, 0, 1), [(0, (.300, .275, .245)), (.5, (.520, .470, .400)), (1, (.720, .670, .580))]); a = over(a, (.245, .275, .290), sstep(.15, .5, L + .5 * np.sin(g * 1.3)) * .55); a = over(a, (.46, .30, .21), sstep(.16, .03, v) * .7); i = ramp(np.clip(.55 + .35 * L + .1 * F, 0, 1), [(0, (.62, .585, .54)), (1, (.83, .805, .755))]); i = over(i, (.355, .315, .365), sstep(.80, .95, v + .05 * L) * .65); s1 = np.hypot((u - .20) * .8, v - .55); s2 = np.hypot((u - .80) * .8, v - .55); i = over(i, (.70, .66, .62), sstep(.10, .07, np.minimum(s1, s2)) * .8); return np.where(o[..., None], a, i), np.where(o, .28 * gl + .12 * F, .02 * F)
    v = 1 - y; (c, H), (c1, H1), w = shell(v), shell(v + 1), sstep(.05, 0, v)                 # at the hinge the rim runs on, so the picture repeats top to bottom
    finish(out, "ClamShell", .10, c + (c1 - c) * w[..., None], H + (H1 - H) * w, np.where(o, .55 + .1 * F, .24), ao_px=(2, 5))
def tex_anemone(out, n=1024):
    """Left half: column (u round, v up). Middle: feelers from root to tip. Right: mouth disc from the rim to the centre."""
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; v = 1 - y; L, F = fbm(n, 6, 6, 4, 941), fbm(n, 60, 60, 3, 942)
    st = .5 + .5 * np.sin(x * 2 * np.pi * 48); a = ramp(np.clip(.45 + .3 * L + .25 * st + .2 * F, 0, 1), [(0, (.165, .195, .165)), (.5, (.285, .330, .270)), (1, (.430, .465, .375))]); a = over(a, (.52, .34, .27), sstep(.82, 1., v) * .6); t = ramp(np.clip(v + .06 * F, 0, 1), [(0, (.345, .315, .270)), (.35, (.560, .420, .345)), (.8, (.700, .505, .430)), (1, (.800, .700, .620))]); t = over(t, (.30, .24, .21), sstep(.35, .7, np.sin(v * 44)) * sstep(.7, .3, v) * .6); r = .5 + .5 * np.sin(x * 4 * 2 * np.pi * 24); q = ramp(np.clip(v + .15 * (r - .5) + .1 * F, 0, 1), [(0, (.50, .38, .315)), (.55, (.375, .385, .315)), (1, (.62, .405, .345))])
    c = close_v(np.where((x < .5)[..., None], a, np.where((x < .75)[..., None], t, q)), .08); finish(out, "Anemone", .10, c, .35 * F + .25 * st * (x < .5), .26 + .08 * F, ao_px=(2, 5))
register_material(SHELL, .04, tex_snail); register_material(CLAM, .10, tex_clam); register_material(ANEM, .10, tex_anemone)

def snail(b, c, R, M, seed, turns=4.1, per=26, k=14, high=.55, flat=1.):
    """Coiled shell: tube along a growing spiral, open mouth with a lip and a dark inside."""
    n = int(turns * per); th = np.linspace(0, turns * 2 * np.pi, n + 1); g = math.log(1.95) / (2 * np.pi); e = np.exp(g * (th - th[-1])); rt = .50 * R * e; ra = .62 * R * e; z = -high * 1.75 * R * e; V, U = [], []; a = np.arange(k) * 2 * np.pi / k
    for i in range(n + 1): er = A([math.cos(th[i]), math.sin(th[i]), 0]); V.append(er * ra[i] + A([0, 0, z[i]]) + np.outer(np.cos(a) * rt[i], er) + np.outer(np.sin(a) * rt[i] * 1.08 * flat, Z)); U.append(np.stack([np.full(k, th[i] / (2 * np.pi)), a / (2 * np.pi)], 1))
    er, o = A([math.cos(th[-1]), math.sin(th[-1]), 0]), V[-1].mean(0); T = unit(A([-er[1], er[0], -high * .5]))
    for s_, d in ((1.07, .03), (1.08, .06), (.93, .07), (.80, -.10), (.55, -.45)): V.append(o + (V[n] - V[n].mean(0)) * s_ + T * d * R); U.append(U[n] + A([d * .2, 0]))
    m = len(V); V, u = np.vstack(V), [q[0, 0] for q in U]; F, W = [], []
    for i in range(m - 1):
        for j in range(k): j1 = (j + 1) % k; F.append((i * k + j, (i + 1) * k + j, (i + 1) * k + j1, i * k + j1)); W.append([(u[i], j / k), (u[i + 1], j / k), (u[i + 1], (j + 1) / k), (u[i], (j + 1) / k)])
    q = len(V); V = np.vstack([V, V[-k:].mean(0)[None], V[:k].mean(0)[None]]); F += [((m - 1) * k + (j + 1) % k, (m - 1) * k + j, q, -1) for j in range(k)] + [(j, (j + 1) % k, q + 1, -1) for j in range(k)]; W += [[(.10, .10), (.14, .10), (.12, .13), (.10, .10)]] * (2 * k); C = np.zeros((len(V), 4)); C[:, 3] = .30 + .4 * np.random.default_rng(seed).random(); C[(m - 2) * k:, 2] = 1.; C[-1, 2] = 0; V = V - A([0, 0, z.min() * .5]); return b.add(A(c, float) + V @ np.asarray(M, float).T, A(F), A(W, float), C, SHELL)
def snails_mesh(seed):
    """Seven shells of different size and age, lying as the tide left them."""
    b = PBuf(); g = np.random.default_rng(seed)
    for i, (x, y, R, yaw, tilt, roll, hi) in enumerate(((0, 0, .0170, 20, 74, 10, .62), (.040, .012, .0125, 140, 66, -20, .55), (-.034, .022, .0140, 250, 78, 35, .80), (.012, -.036, .0110, 320, 10, 0, .50), (-.022, -.026, .0085, 80, 70, 60, .60), (.050, -.024, .0072, 200, 82, 5, .85), (-.052, -.008, .0062, 10, 24, 0, .55))):
        M = rot("z", math.radians(yaw)) @ rot("x", math.radians(tilt)) @ rot("z", math.radians(roll)); q = PBuf(); snail(q, (0, 0, 0), R, M, key_seed(seed, i), 3.8 if i % 2 else 4.4, high=hi, k=12 if R < .009 else 14); lo = np.concatenate(q.V)[:, 2].min(); b.merge(q.xform(t=(x, y, -lo - .0006)))
    return dict(buf=b)
def valve(b, M, o, W, seed, ribs=19, hollow=1.):
    """Half of a clam shell. Local frame: hinge at the origin, opening edge along +x, outside up (+z)."""
    n, m = 13, 41; ph = np.linspace(-1.42, 1.42, m); q = np.linspace(.0, 1, n) ** .8; R = W * .86 * (1 - .10 * (np.abs(ph) / 1.42) ** 2 + .05 * np.sin(ph + .4)) * (1 - .28 * sstep(1.05, 1.42, np.abs(ph))); g = np.random.default_rng(seed); V, UV = [[], []], [[], []]
    for i, r in enumerate(q):
        wav = 1 + .012 * np.sin(r * 58 + 1.5 * np.sin(ph * 2)) * r; h = W * .56 * r ** .55 * (1 - r ** 2.1) ** .62 * (1 - .20 * np.abs(ph / 1.42) ** 2); rb = .0042 * W / .05 * r ** .8 * np.cos(ph * ribs * 1.1) * .5
        for sd in (0, 1): t = (.0011 + .0008 * (1 - r)) * (-1 if sd else 1) * (1 if i < n - 1 else .35); k = 1. if sd == 0 else .985; V[sd].append(np.stack([np.cos(ph) * R * r * wav * k, np.sin(ph) * R * 1.12 * r * wav * k, h * k + (rb if sd == 0 else rb * .4) * (r > .1) + t], 1)); u = (ph / 1.42 * .48 + .5); UV[sd].append(np.stack([(u * .96 + .02) * .5 + .5 * sd, np.full(m, .02 + .96 * r)], 1))
    N0 = n * m; P = np.vstack([np.vstack(V[0]), np.vstack(V[1])]); T = np.vstack([np.vstack(UV[0]), np.vstack(UV[1])]); i = np.arange(N0).reshape(n, m); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); rim = np.r_[i[:, 0], i[-1, 1:], i[-2::-1, -1]]; a, c = rim[:-1], rim[1:]; F = np.vstack([f, f[:, ::-1] + N0, np.stack([c, a, a + N0, c + N0], 1)]); uv = T[F]; uv[len(f) * 2:, 2:] = uv[len(f) * 2:, 1::-1]; C = np.zeros((len(P), 4)); C[:, 3] = .5; return b.add(A(o, float) + P @ np.asarray(M, float).T, F, uv, C, CLAM)
def clam_mesh(seed, pair=True):
    """Open pair: one half on its back, the other leaning on the hinge."""
    b = PBuf(); dn = rot("x", math.pi); W = .050
    if pair: o = A([-.020, 0, .0240]); valve(b, dn, o, W, seed); th = math.radians(-62); valve(b, rot("y", th), o + A([-.0015, 0, .0012]), W, seed + 1); lathe(b, [(0, -.013), (.0016, -.012), (.0021, 0), (.0016, .012), (0, .013)], o + A([-.0004, 0, .0006]), Y, 10, HORN, seed, closed=False)
    else: valve(b, np.eye(3), (-.020, 0, .0004), W, seed)
    lo = min(v[:, 2].min() for v in b.V); return dict(buf=b.xform(t=(0, 0, -lo - .0005)))
def anemone_mesh(seed):
    """Group of three open anemones and a closed one. The feet are slightly sunk so they can sit on any rock."""
    b = PBuf(); R = Rooms(ANEM, col=(0, 0, .5, 1), feel=(.5, 0, .25, 1), disc=(.75, 0, .25, 1)); g = np.random.default_rng(seed)
    def turn(prof, c, room, seg=28, wob=.05, ph=0.):
        P = A(prof, float); n = len(P); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = L / L[-1]; a = np.arange(seg + 1) * 2 * np.pi / seg; V = np.vstack([A(c) + np.stack([r * (1 + wob * np.sin(3 * a + ph) + .035 * np.sin(12 * a) * (room == "col")) * np.cos(a), r * (1 + wob * np.sin(3 * a + ph) + .035 * np.sin(12 * a) * (room == "col")) * np.sin(a), np.full(seg + 1, z)], 1) for r, z in P]); i = np.arange(n * (seg + 1)).reshape(n, seg + 1); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); U = np.vstack([R.cell(room, np.clip(a / (2 * np.pi), .01, .99), np.full(seg + 1, .01 + .98 * l)) for l in L]); C = np.zeros((len(V), 4)); C[:, 3] = .5; C[:, 0] = .25; b.add(V, F, U[F], C, ANEM)
    for i, (x, y, r, h, op) in enumerate(((0, 0, .030, .052, 1), (.072, .030, .022, .036, 1), (.028, -.066, .018, .030, 1), (-.056, -.040, .017, .020, 0))):
        c = (x, y, -.004); ph = g.uniform(0, 6)
        if not op: turn([(r * 1.25, 0), (r * 1.08, h * .25), (r * 1.12, h * .55), (r * .90, h * .88), (r * .45, h * 1.05), (r * .20, h * 1.0), (.0004, h * .92)], c, "col", 24, .04, ph); [twig(b, R, "feel", path(1, [(x + r * .12 * math.cos(a), y + r * .12 * math.sin(a), h * .86), (x + r * .30 * math.cos(a), y + r * .30 * math.sin(a), h * 1.10 + .004)], 0, 5), (r * .07, r * .05, r * .02), 6) for a in np.arange(9) * 2 * math.pi / 9]; continue
        turn([(r * 1.18, 0), (r * .98, h * .10), (r * .86, h * .35), (r * .88, h * .65), (r * 1.02, h * .88), (r * 1.06, h * .97), (r * 1.00, h)], c, "col", 32, .04, ph); turn([(r * 1.00, h), (r * .75, h * 1.03), (r * .45, h * .99), (r * .22, h * 1.05), (r * .10, h * 1.02), (.0004, h * .90)], c, "disc", 32, .04, ph)
        for ring, (n, rr, L, el) in enumerate(((16, .92, 1.15, .30), (14, .74, 1.05, .75), (10, .56, .85, 1.12))):
            for k in range(n): a = (k + .5 * (ring % 2)) * 2 * math.pi / n + g.normal(0, .05); d = A([math.cos(a), math.sin(a), 0]); o = A([x, y, h * .985 - .004]) + d * r * rr; l = r * L * g.uniform(.85, 1.15); e = el + g.normal(0, .10); q = o + (d * math.cos(e) + Z * math.sin(e)) * l * .55; t = q + (d * math.cos(e - .75) + Z * math.sin(e - .75)) * l * .50 + np.cross(Z, d) * g.normal(0, .16) * l; twig(b, R, "feel", path(key_seed(seed, i, ring, k), [o - Z * .003, q, t], 0, 9), (r * .098, r * .088, r * .066, r * .036), 7)
    return dict(buf=b)

# =====================================================================================
# 0439 BIRD NEST   0440 BURROW ENTRANCE
# =====================================================================================
def tex_egg(out, n=512):
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; L, F, G_ = fbm(n, 4, 4, 3, 951), fbm(n, 28, 28, 3, 952), fbm(n, 70, 70, 2, 953); c = ramp(np.clip(.5 + .4 * L, 0, 1), [(0, (.480, .555, .520)), (1, (.640, .690, .635))]); k = sstep(.35, .80, 1 - y); c = over(c, (.42, .355, .29), sstep(.34 - .22 * k, .46 - .22 * k, F) * .8); c = over(c, (.22, .17, .135), sstep(.42 - .22 * k, .52 - .22 * k, G_) * .85); finish(out, "EggShell", .03, c, .02 * G_, .52 + 0 * L, ao_k=0.)
register_material(EGG, .03, tex_egg)
def egg(b, c, L, W, axis, seed):
    t = np.linspace(0, np.pi, 15); r = W / 2 * np.sin(t) * (1 + .14 * np.cos(t)); z = -np.cos(t) * L / 2; n, k = 15, 22; a = np.arange(k + 1) * 2 * np.pi / k; ax = unit(A(axis, float)); u = unit(np.cross(ax, (.3, .2, .9))); v = np.cross(ax, u); V = np.vstack([A(c) + ax * z[i] + r[i] * (np.outer(np.cos(a), u) + np.outer(np.sin(a), v)) for i in range(n)]); i = np.arange(n * (k + 1)).reshape(n, k + 1); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); U = np.stack([np.tile(a / (2 * np.pi), n), np.repeat(1 - t / np.pi, k + 1)], 1); F2 = [(f[0], f[2], f[3], -1) if f[0] < k + 1 else (f[0], f[1], f[2], -1) if f[2] >= (n - 1) * (k + 1) else tuple(f) for f in F]; F2 = A(F2); uv = U[np.where(F2 < 0, 0, F2)]; C = np.zeros((len(V), 4)); C[:, 3] = .35 + .3 * np.random.default_rng(seed).random(); return b.add(V, F2, uv, C, EGG)
def nest_mesh(seed, eggs=3):
    """Woven cup of twigs, 24 cm wide, with a soft lining."""
    b = PBuf(); g = np.random.default_rng(seed); lathe(b, [(0, .010), (.062, .012), (.090, .030), (.100, .058), (.096, .070), (.080, .066), (.066, .042), (.045, .028), (0, .024)], (0, 0, 0), n=40, mat=RUSH, seed=seed, closed=False, rfn=lambda th, r: r * (1 + .05 * np.sin(3 * th) + .03 * np.sin(7 * th + 1)))
    prof = [(.060, .008), (.088, .018), (.106, .036), (.112, .056), (.106, .074), (.092, .080), (.080, .070), (.070, .050)]
    for i in range(210):
        k = g.integers(0, len(prof)); r, z = prof[k]; a0 = g.uniform(0, 2 * np.pi); L = g.uniform(.45, 1.35); n = 8; t = np.linspace(-.5, .5, n); a = a0 + t * L; out_ = .010 * (2 * np.abs(t)) ** 3 * (g.random() < .35) * 3; dz = g.normal(0, .010) * t * 2; tube(b, path(key_seed(seed, i), np.stack([(r + out_ + g.normal(0, .0025)) * np.cos(a), (r + out_) * np.sin(a), np.maximum(z + dz + .003 * np.sin(t * 9 + i) + g.normal(0, .002), .002)], 1), 0, 9), np.linspace(1, .55, 9) * g.uniform(.0010, .0023), (BARK_OAK, BARK_PINE, WILLOW)[i % 3], 5, key_seed(seed, "t", i), grime=.35)
    for i in range(26): a0 = g.uniform(0, 2 * np.pi); P = [((.108 + .030 * q) * math.cos(a0 + .30 * q), (.108 + .030 * q) * math.sin(a0 + .30 * q), g.uniform(.03, .078) + .012 * q) for q in (0, .5, 1)]; tube(b, path(1, P, 0, 6), np.linspace(.0015, .0007, 6), BARK_OAK, 5, key_seed(seed, "o", i), grime=.35)
    m = 150; a = g.uniform(0, 2 * np.pi, m); rr = .066 * np.sqrt(g.random(m)); p = np.stack([rr * np.cos(a), rr * np.sin(a), .026 + .030 * (rr / .066) ** 3], 1); blades(b, p, a + 1.4 + g.normal(0, .5, m), g.uniform(1.0, 1.4, m), g.uniform(.1, .5, m), g.uniform(.035, .070, m), g.uniform(.0014, .0028, m), CELL["grass_coast"], seed, 4)
    for i in range(eggs): t = i * 2 * math.pi / 3 + .4; egg(b, (.0165 * math.cos(t), .0165 * math.sin(t), .0395), .0300, .0220, (math.cos(t + 2.0), math.sin(t + 2.0), .12), key_seed(seed, "e", i))
    return dict(buf=b)
def burrow_mesh(seed):
    """Turf mound with a dug entrance towards -Y, thrown-out earth in front, roots and grass."""
    s = Sculpt(); s.ball((-.18, .03, .02), (.62, .56, .40), .12); s.ball((-.42, -.22, .0), (.40, .34, .24), .12); s.ball((-.10, .32, .0), (.44, .32, .27), .12); s.ball((.44, .02, -.075), (.40, .33, .135), .14); s.ball((.62, .10, -.09), (.30, .26, .115), .10); s.ball((.27, 0, .330), (.12, .20, .055), .11); s.chain([(.62, 0, .235), (.36, 0, .175), (.10, .02, .150), (-.12, .08, .150)], [.155, .120, .115, .105], .035, 1.12, (0, 1, 0), n=9)
    s.p = [(k, q, kk, True if i >= len(s.p) - 9 else neg, lo, hi, c) for i, (k, q, kk, neg, lo, hi, c) in enumerate(s.p)]                         # the last chain is the tunnel
    D = Body(s, .0145, 2, disp=lambda P: .010 * fbm3(P * 9, 5, 3) + .004 * fbm3(P * 30, 6, 2)); b = PBuf(); V, F = D.V, D.F; F = F[(V[F][..., 2] > -.035).any(1)]; u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); V, N, F = V[u], D.N[u], r[F]; cn = V[F].mean(1); fn = nrm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]])); ax = np.abs(fn).argmax(1); U = np.stack([np.where((ax == 0)[:, None], V[F][..., 1], V[F][..., 0]), np.where((ax == 2)[:, None], V[F][..., 1], V[F][..., 2])], -1) / core.TILE_M[EARTH]
    tn = arclen(V, [(.62, 0, .235), (.36, 0, .175), (.10, .02, .150), (-.12, .08, .150)]); ins = sstep(.175, .13, tn[1]); C = np.zeros((len(V), 4)); C[:, 1] = np.clip(sstep(.25, .75, N[:, 2] + .3 * fbm3(V * 7, 9, 2)) * sstep(.42, .20, V[:, 0] + .10 * fbm3(V * 5, 8, 2)) * (1 - ins) * .95, 0, 1); C[:, 0] = np.clip(.25 + .75 * ins * sstep(.0, .45, tn[0]), 0, 1); C[:, 2] = np.clip(.2 + ins * sstep(.0, .35, tn[0]) + .2 * fbm3(V * 6, 4, 2), 0, 1); C[:, 3] = .5; b.add(V, F, U, C, EARTH); g = np.random.default_rng(seed)
    for i in range(11): y = -.13 + .026 * i + g.normal(0, .006); z = .155 + math.sqrt(max(.125 ** 2 - (y / 1.10) ** 2, 0)) + .030; P = path(key_seed(seed, "r", i), [(.10, y * 1.2, z + .06), (.28 + g.uniform(-.02, .02), y, z + .012), (.345 + g.uniform(-.02, .03), y + g.normal(0, .015), z - .030), (.36 + g.uniform(-.03, .05), y + g.normal(0, .03), z - g.uniform(.06, .15))], .10, 15); tube(b, P, np.linspace(1, .22, 15) * g.uniform(.0028, .0068), BARK_OAK, 6, key_seed(seed, "rt", i), grime=.5)
    top = lambda x, y: V[np.argmin((V[:, 0] - x) ** 2 + (V[:, 1] - y) ** 2 - .02 * V[:, 2])]; n = 0
    while n < 30:
        x, y = g.uniform(-.80, .36), g.uniform(-.55, .62); p = top(x, y)
        if (p[0] - x) ** 2 + (p[1] - y) ** 2 > .0006 or p[2] < .03 or (x > .22 and p[2] < .30): continue
        q = PBuf(); tuft(q, key_seed(seed, "g", n), 24, .035, g.uniform(.10, .20), "grass_coast" if n % 3 else "grass_river", .0055, .55); b.merge(q.xform(t=p - Z * .012)); n += 1
    for i in range(13): a = g.uniform(-1.3, 1.3); rr = g.uniform(.22, .44); x, y = .44 + rr * math.cos(a) * .8, rr * math.sin(a) * .9; p = top(x, y); sz = g.uniform(.014, .036); blob(b, (x, y, max(p[2], 0) + sz * .30), (sz * 1.3, sz, sz * .75), LIME, key_seed(seed, "s", i), 4)
    b.xform(rot("z", -math.pi / 2)); return dict(buf=b)
