"""Shared by the utility, kitchen and interior batches (Batch_010 onwards): materials for clean indoor surfaces, pipes, doors, brickwork, turned legs, vessels."""
import math
import numpy as np
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_plants import *
from orra_plants import path
from orra_fittings import *

# =====================================================================================
# Materials
# =====================================================================================
def tex_crust(out, n=512):
    """Baked crust, golden to dark, floury, 0.25 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1001), fbm(n, 14, 14, 5, 1002), fbm(n, 110, 110, 2, 1003); fl = sstep(.12, .5, fbm(n, 6, 6, 5, 1004) + fine * .15); t = np.clip(.45 + .30 * lo + .25 * mid + .08 * fine, 0, 1); rgb = ramp(t, [(0, (.215, .105, .045)), (.45, (.450, .250, .105)), (.8, (.640, .420, .200)), (1, (.760, .570, .330))]); finish(out, "BreadCrust", .25, mix(rgb, col(.80, .74, .62), fl * .5), mid * 1.2 + fine * .3, .70 + .14 * fl, ao_px=(2, 5))
def tex_brickface(out, n=1024):
    """Face of soft red brick for modelled bricks, 0.5 m. No joints in the picture: every brick is geometry."""
    lo, mid, fine = fbm(n, 4, 4, 5, 1011), fbm(n, 18, 18, 5, 1012), fbm(n, 170, 170, 2, 1013); pit = sstep(.34, .52, fbm(n, 40, 40, 3, 1014)); t = np.clip(.5 + .26 * lo + .24 * mid + .10 * fine, 0, 1); rgb = ramp(t, [(0, (.275, .135, .095)), (.5, (.430, .235, .165)), (1, (.565, .365, .275))]); soot = sstep(.15, .55, fbm(n, 5, 5, 5, 1015)); rgb = mix(rgb, col(.17, .13, .115), soot * .35); finish(out, "OvenBrick", .5, mix(rgb, col(.18, .10, .075), pit * .6), mid * 1.1 - pit * 1.6 + fine * .3, .88 + .04 * fine, ao_px=(2, 5))
def tex_slate_dark(out, n=1024):
    """Blackened iron with stove polish, 1 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 1021), fbm(n, 22, 22, 5, 1022), fbm(n, 160, 160, 2, 1023); w = sstep(.10, .5, lo + mid * .5); t = np.clip(.45 + .25 * lo + .2 * mid + .1 * fine, 0, 1); rgb = ramp(t, [(0, (.040, .041, .043)), (.6, (.082, .083, .085)), (1, (.150, .145, .140))]); finish(out, "StovePolish", 1., mix(rgb, col(.20, .125, .080), w * .28), mid * .35 + fine * .25, .44 + .16 * w + .05 * fine, .85 - .4 * w, ao_px=(2, 5))
def tex_cream(out, n=1024):
    """Cream tin-style glaze with fine crackle and iron specks, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1031), fbm(n, 16, 16, 4, 1032), fbm(n, 160, 160, 2, 1033); F1, F2, I = worley(n, 26, 1034); cr = sstep(.040, .0, warp(F2 - F1, lo * .02, mid * .01)); sp = blur((fbm(n, 80, 80, 2, 1036) > .50).astype(np.float32), .7); t = np.clip(.55 + .30 * lo + .18 * mid, 0, 1); rgb = ramp(t, [(0, (.565, .510, .400)), (.6, (.725, .680, .570)), (1, (.800, .770, .680))]); rgb = mix(rgb, col(.33, .23, .15), sp * .55); finish(out, "GlazedCream", .5, mix(rgb, col(.47, .39, .29), cr * .35), lo * .4 - cr * .15, .22 + .06 * fine + .12 * cr, ao_px=(2, 5))
def tex_oiled(out, n=1024):
    """Scrubbed and oiled kitchen timber, grain along U, 1 m."""
    dv = (fbm(n, 2, 4, 3, 1041) * .022).astype(np.float32); g = warp(fbm(n, 2, 54, 4, 1042, .6), 0, dv); f = warp(fbm(n, 3, 230, 2, 1043), 0, dv); lo, mid = fbm(n, 3, 5, 5, 1044), fbm(n, 9, 20, 5, 1045); t = np.clip(.52 + .30 * g + .22 * f + .20 * lo, 0, 1); rgb = ramp(t, [(0, (.235, .140, .075)), (.5, (.420, .285, .170)), (1, (.585, .435, .285))]); cut = sstep(.955, .99, 1 - np.abs(warp(fbm(n, 60, 9, 2, 1046), mid * .02, lo * .02))) * (lo > .02); finish(out, "KitchenTimber", 1., mix(rgb, col(.66, .54, .39), cut * .4), g * .35 + f * .2 - cut * .4, .52 + .10 * mid, ao_px=(2, 5))

def tex_kcopper(out, n=1024):
    """Kitchen copper: scrubbed bright, darker where the scourer does not reach, 0.5 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1051), fbm(n, 14, 14, 5, 1052), fbm(n, 6, 260, 2, 1053); w = sstep(.02, .42, lo * .7 + mid * .5); t = np.clip(.52 + .26 * lo + .18 * mid + .10 * fine, 0, 1); rgb = ramp(t, [(0, (.300, .130, .075)), (.5, (.560, .285, .180)), (1, (.740, .440, .310))]); finish(out, "KitchenCopper", .5, mix(rgb, col(.200, .105, .075), w * .55), mid * .3 + fine * .15, .30 + .20 * w + .05 * fine, .95 - .15 * w, ao_px=(2, 5))

def tex_plaster(out, n=2048, size=4.0):
    """Lime plaster, 4 m. Same recipe as tools/A_building_generator, so the town and the kitchen share one texture."""
    lo, mid, fine = fbm(n, 3, 3, 6, 331), fbm(n, 12, 12, 6, 332, .55), fbm(n, 260, 260, 3, 333); sw = warp(fbm(n, 7, 16, 5, 334), mid * .05, lo * .05)
    ck = 1 - np.abs(warp(fbm(n, 4, 5, 6, 335, .56), mid * .03, lo * .04)); crack = sstep(.991, .999, ck) * sstep(.10, .42, lo); pin = worley(n, 260, 336); pits = sstep(.32, .1, pin[0]) * (pin[2] > .9)
    H = lo * 5 + mid * 2.2 + sw * 2.0 + fine * .35 - crack * 1.6 - pits * .8; t = np.clip(.55 + .30 * lo + .22 * mid + .18 * sw, 0, 1)
    rgb = ramp(t, [(0, (.50, .495, .47)), (.4, (.63, .625, .595)), (.75, (.71, .705, .675)), (1, (.77, .765, .735))]); rgb *= (1 + fine * .05)[..., None]
    thin = sstep(.10, .5, fbm(n, 6, 6, 6, 337, .6)); rgb = mix(rgb, col(.50, .48, .435), thin * .40)               # limewash worn thin over sandy render
    rgb = mix(rgb, col(.29, .275, .25), np.clip(crack * .45 + pits * .35, 0, 1)); finish(out, "LimePlaster", size, rgb, H, .88 + .05 * mid - .03 * thin, ao_k=.6, ao_px=(4, 14))

CRUST = register_material("M_BM_BreadCrust", .25, tex_crust); BRICK = register_material("M_BM_OvenBrick", .5, tex_brickface); STOVE = register_material("M_BM_StovePolish", 1., tex_slate_dark); CREAM = register_material("M_BM_GlazedCream", .5, tex_cream); OILED = register_material("M_BM_KitchenTimber", 1., tex_oiled); KCOP = register_material("M_BM_KitchenCopper", .5, tex_kcopper); PLASTER = register_material("M_BM_LimePlaster", 4., tex_plaster)

# =====================================================================================
# Shared parts
# =====================================================================================
UV_ = dict(az=-120, eye=1.6, fill=.80)
ST = dict(r=.020, step=.055, amp=.005, chips=.013, moss=.12)
PR = .055                                                                              # pipe radius of the water kit, flanges fit everywhere
def flange(b, p, n, r=PR, seed=0, mat=IRON, bolts=6):
    """Bolted pipe flange, face on the plane through p, body behind it."""
    p, n = A(p, float), unit(n); lathe(b, [(r * .92, -.016), (r + .042, -.016), (r + .045, -.013), (r + .045, -.0015), (r + .042, 0), (r * .92, 0)], p, n, 28, mat, seed, closed=True); lathe(b, [(r, -.050), (r + .012, -.030), (r + .014, -.015), (r, -.015)], p, n, 24, mat, seed, closed=True); B = basis(n)
    for i in range(bolts): a = (i + .5) * 2 * np.pi / bolts; bolt(b, p + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * (r + .027) - n * .016, -n, .0085, seed)
def cpipe(b, pts, r=PR, seed=0, mat=COPPER, seg=20, n=None): return tube(b, A(pts, float), r, mat, seg, seed, grime=.45)
def bend(p, d0, d1, R, n=12):
    """Quarter bend that starts at p along d0 and leaves along d1."""
    p, d0, d1 = A(p, float), unit(d0), unit(d1); a = np.linspace(0, np.pi / 2, n)[:, None]; return p + d0 * np.sin(a) * R + d1 * (1 - np.cos(a)) * R
def wheel(b, c, axis, R, seed, spokes=5, mat=IRON, r=.009, hub=.022):
    B = basis(axis); loop(b, c, R, r, axis, mat, seed, 40, 9); c = A(c, float); lathe(b, [(0, -.018), (hub, -.018), (hub + .003, 0), (hub, .018), (0, .018)], c, axis, 18, mat, seed, closed=False)
    for i in range(spokes): a = i * 2 * np.pi / spokes; d = B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a); t = np.linspace(0, 1, 7)[:, None]; tube(b, c + d * (hub * .8 + t * (R - hub * .8)) + B[:, 2] * np.sin(t * np.pi) * .012, r * .72, mat, 7, seed + i)
def tap(b, p, out, seed, mat=BRASS, s=1.):
    """Bib tap on a wall or post; water leaves 0.11 m in front."""
    p, o = A(p, float), unit(out); q = path(seed, [p, p + o * .06 * s, p + o * .10 * s - Z * .006 * s, p + o * .112 * s - Z * .045 * s], 0, 14); tube(b, q, .011 * s, mat, 10, seed); lathe(b, [(0, 0), (.024 * s, 0), (.024 * s, .006 * s), (.013 * s, .012 * s), (0, .012 * s)], p, o, 16, mat, seed, closed=False); c = p + o * .055 * s; lathe(b, [(0, 0), (.015 * s, 0), (.015 * s, .018 * s), (.007 * s, .024 * s), (.006 * s, .040 * s), (0, .040 * s)], c + Z * .008 * s, Z, 14, mat, seed, closed=False); w = unit(np.cross(o, Z)); beam(b, c + Z * .050 * s - w * .030 * s, c + Z * .050 * s + w * .030 * s, .010 * s, .008 * s, mat, seed, r=.003 * s, step=.05, amp=0.)
def dome_boss(b, c, n, r, seed, mat=BRASS): return lathe(b, [(0, 0), (r, 0), (r * .92, r * .35), (r * .5, r * .72), (0, r * .82)], c, n, 14, mat, seed, closed=False)
def panel_door(b, O, w, h, seed, mat, fr=.075, t=.030, inset=None, up=Z, along=X, knob=1):
    """Framed door leaf: O = lower left corner of its front face, front looks along along x up."""
    O, e, u = A(O, float), A(along, float), A(up, float); n = np.cross(e, u); m = O - n * t / 2; K = dict(r=.004, step=(.2, .05, .05), amp=.0006, grime=.35)
    for s in (fr / 2, w - fr / 2): beam(b, m + e * s, m + e * s + u * h, t, fr, mat, key_seed(seed, s), up=e, **K)
    for z in (fr / 2, h - fr / 2): beam(b, m + e * (fr - .002) + u * z, m + e * (w - fr + .002) + u * z, t, fr, mat, key_seed(seed, "r", z), up=u, **K)
    q = [(fr - .004, fr - .004), (w - fr + .004, fr - .004), (w - fr + .004, h - fr + .004), (fr - .004, h - fr + .004)]; prism(b, q, (O - n * .010, np.stack([e, u, n], 1)), t - .016, inset or mat, seed, uvang=np.pi / 2)
    if knob: dome_boss(b, O + e * (w - fr / 2 if knob > 0 else fr / 2) + u * h * .5, n, .013, seed)
def strap_hinge(b, p, along, n, L, seed, h=.030): p, e, n = A(p, float), unit(along), unit(n); beam(b, p + n * .003, p + e * L + n * .003, .006, h, IRON, seed, up=np.cross(n, e), r=.002, step=.1, amp=.0004, grime=.7) if abs(np.cross(n, e)[2]) > .5 else None; nails(b, [p + e * L * f + n * .006 for f in (.15, .5, .85)], n, .006, seed); rod(b, p - Z * .024, p + Z * .024, .007, IRON, seed)
def shake_cone(b, R, z0, z1, seed, rows=None, w=.13, over=.03, mat=TIMBER, moss=.5):
    """Conical roof of split shakes."""
    L = math.hypot(R, z1 - z0); rows = rows or int(L / .16); g = np.random.default_rng(seed); sl = math.atan2(z1 - z0, R); S_, P_, Q_ = [], [], []
    for k in range(rows):
        f = k / rows; rr = R * (1 - f); n = max(6, int(2 * np.pi * rr / w)); a0 = g.uniform(0, 6)
        for i in range(n): a = a0 + (i + g.uniform(-.06, .06)) * 2 * np.pi / n; d = A([math.cos(a), math.sin(a), 0]); up = unit(-d * R + Z * (z1 - z0)); s = A([-math.sin(a), math.cos(a), 0]); nn = np.cross(s, up); nn = nn if nn[2] > 0 else -nn; l = min(L / rows * 2.1, L * (1 - f) + .02); u2 = unit(up - nn * .055); n2 = np.cross(s, u2); n2 = n2 if n2[2] > 0 else -n2; S_.append((l, 2 * np.pi * rr / n * g.uniform(.90, .99), .016)); P_.append(d * rr + Z * (z0 + (z1 - z0) * f) + u2 * (l / 2 - g.uniform(0, .02)) + n2 * .020); Q_.append(np.stack([u2, np.cross(n2, u2), n2], 1))
    lobox(b, A(S_), A(P_), A(Q_), mat, seed, .003, .45, moss=moss); lathe(b, [(0, z0 - .02), (R - .01, z0 - .02), (R - .01, z0 + .004), (0, z1 - .012)], n=32, mat=mat, seed=seed, closed=False)

def water_disc(b, c, r, seed, n=32, mat=WATER): return lathe(b, [(0, -.002), (r, -.002), (r, 0), (0, .001)], c, n=n, mat=mat, seed=seed, closed=False)

# --- kitchen and furniture
OK = dict(step=(.14, .05, .05), r=.004, amp=.0008, chips=.002, grime=.35)                # clean kitchen timber
def bricks(b, O, eu, ev, L, H, seed, keep=None, size=(.215, .062), depth=.10, joint=.009, back=True, mat=None, k0=0, gap=None, off=0.):
    """Running bond of single bricks on the plane O + eu u + ev v. keep(u0, u1, v0, v1) leaves openings free. off = the mortar lies that much deeper (walls that meet need different values)."""
    O, eu, ev = A(O, float), unit(eu), unit(ev); n = np.cross(eu, ev); g = np.random.default_rng(seed); w, h = size[0] + joint, size[1] + joint; rows = max(1, int(round(H / h))); h = H / rows; S, P = [], []
    for k in range(rows):
        x = -((k + k0) % 2) * w / 2; run = []
        while x < L - .01:
            a, c = max(x, 0.), min(x + w, L); x += w
            hole = gap(k * h, (k + 1) * h) if gap else None                                 # opening in this course: bricks are cut at its edge
            for a, c in ([(a, min(c, hole[0])), (max(a, hole[1]), c)] if hole and a < hole[1] and c > hole[0] else [(a, c)]):
                if c - a < .035: continue
                if keep is not None and not keep(a, c, k * h, (k + 1) * h): continue
                S.append((c - a - joint, h - joint, depth)); P.append(O + eu * (a + c) / 2 + ev * (k + .5) * h + n * (g.uniform(-.003, .003) - depth / 2))
                if run and abs(run[-1][1] - a) < 1e-6: run[-1][1] = c
                else: run.append([a, c])
        if back:                                                                         # mortar behind the joints, 10 mm back from the face
            for a, c in run: e_ = .010 + (off and off + .00225); u0, u1 = a + (e_ if a < 1e-6 else 0), c - (e_ if c > L - 1e-6 else 0); v0, v1 = k * h + (off if k == 0 else 0), (k + 1) * h - (off if k == rows - 1 else 0); prism(b, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], (O - n * (.010 + off), np.stack([eu, ev, n], 1)), depth - .020, GRIT, key_seed(seed, "mortar", k, a), grime=.5)
    return lobox(b, A(S), A(P), np.stack([eu, ev, n], 1), mat or BRICK, seed, .0022, .5)
def top_boards(b, x0, x1, y0, y1, z, t, n, seed, mat=None, bow=.0015, ends=True):
    """Table or counter top from n boards along X, with breadboard ends."""
    e = .075 if ends else 0.; w = (y1 - y0) / n; mat = mat or OILED
    for i in range(n): beam(b, (x0 + e, y0 + (i + .5) * w, z - t / 2), (x1 - e, y0 + (i + .5) * w, z - t / 2), w - .002, t, mat, key_seed(seed, i), bow=bow, **OK)
    if ends: [beam(b, (x, y0, z - t / 2), (x, y1, z - t / 2), .073, t, mat, key_seed(seed, "e", x), **OK) for x in (x0 + e / 2, x1 - e / 2)]
def turned_leg(b, x, y, z0, z1, r, seed, mat=None):
    h = z1 - z0; lathe(b, [(0, 0), (r * .62, 0), (r * .70, .012), (r * .62, .030), (r * .55, .05), (r * .86, h * .30), (r * .98, h * .50), (r * .70, h * .655), (r * .60, h * .675), (r * .88, h * .695), (r * .88, h * .715), (r * .62, h * .735), (r * .62, h * .745), (0, h * .745)], (x, y, z0), n=22, mat=mat or OILED, seed=seed, closed=False, along=True, grime=.4); beam(b, (x, y, z0 + h * .738), (x, y, z1), r * 1.75, r * 1.75, mat or OILED, seed, up=X, **OK)
def rnd(b, prof, c, mat, seed, n=40, **k): return lathe(b, prof, c, n=n, mat=mat, seed=seed, closed=False, **{**dict(grime=.3), **k})
def vessel(b, c, R, H, t, mat, seed, prof=None, n=44, **k):
    """Open pot: straight wall, rounded foot, rolled rim."""
    q = [(0, 0), (R * .80, 0), (R * .93, H * .05), (R, H * .16), (R, H * .55), (R, H - .006), (R + .004, H - .004), (R + .005, H + .002), (R, H + .005), (R - t, H + .003), (R - t, H * .16), (R * .90 - t, H * .06 + t), (0, t + .002)]; return rnd(b, prof or q, c, mat, seed, n, **k)
def strap_handle(b, p, d, L, w, t, mat, seed, drop=.0, hook=True):
    """Flat pan handle that leaves p along d."""
    p, d = A(p, float), unit(d); s = np.linspace(0, 1, 9); s_ = np.cross(d, Z); q = p + d * (L * s)[:, None] + Z * (.030 * np.sin(s * 1.6) - drop * s)[:, None]; W = np.interp(s, [0, .15, .85, 1], [w * 1.25, w, w * .8, w * 1.05]); G = np.stack([q - s_ * W[:, None] / 2, q - Z * .0008, q + s_ * W[:, None] / 2], 1); sheet(b, G[:, ::-1] if np.cross(d, s_)[2] > 0 else G, mat, seed, t); nails(b, [p + d * .012 + s_ * k * .009 + Z * (t / 2 + .001) for k in (-1, 1)], Z, .0045, seed, mat)
    if hook: loop(b, p + d * (L + .010) + Z * (.030 * math.sin(1.6) - drop), .012, .0028, Z, mat, seed, 18, 6)
def hook(b, p, seed, h=.052, r=.0118):
    """S-hook over a rail of 9.5 mm radius; the lower bend carries the load h below."""
    p = A(p, float); a, c = np.linspace(2.9, -.1, 10), np.linspace(np.pi, 2 * np.pi + .5, 10); up = np.stack([0 * a, r * np.cos(a), r * np.sin(a)], 1) + p; lo = np.stack([0 * c, -r * np.cos(c), r * np.sin(c)], 1) + p - Z * (h - r); tube(b, np.vstack([up, lo]), .0030, IRON, 7, seed)
