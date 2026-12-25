#!/usr/bin/env python3
"""ORRA Batch_011 - Homes, textiles and interiors (ORRA-0301 to 0320) and workshop and trades (ORRA-0321 to 0340), variant V1.

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 301,334  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_rooms import *
from orra_textiles import *

HOME, TRADE = "Homes, textiles and interiors", "Workshop and trades"
HV = dict(az=-118, eye=1.5, fill=.78)

# =====================================================================================
# HOMES
# =====================================================================================
@lean(.65)
def single_bed(seed):
    b = PBuf(); L, W, zs = 2.02, .94, .36; hx, hy = L / 2, W / 2                             # head at -X
    for s in (-1, 1):
        for x, h in ((-hx + .035, .98), (hx - .035, .60)): beam(b, (x, s * (hy - .035), 0), (x, s * (hy - .035), h), .070, .070, OILED, key_seed(seed, s, x), up=X, **{**OK, "r": .008}); rnd(b, [(0, 0), (.026, 0), (.026, .012), (.016, .020), (.034, .042), (.036, .058), (.024, .078), (0, .084)], (x, s * (hy - .035), h - .002), OILED, key_seed(seed, "k", s, x), 22)
        beam(b, (-hx + .07, s * (hy - .032), zs - .035), (hx - .07, s * (hy - .032), zs - .035), .034, .150, OILED, key_seed(seed, "r", s), **OK); beam(b, (-hx + .08, s * (hy - .062), zs - .085), (hx - .08, s * (hy - .062), zs - .085), .028, .030, OILED, key_seed(seed, "c", s), **OK)
    n = 13; [beam(b, (x, -hy + .055, zs - .060), (x, hy - .055, zs - .060), .085, .018, OILED, key_seed(seed, "sl", i), bow=.002, **OK) for i, x in enumerate(np.linspace(-hx + .14, hx - .14, n))]
    for x, zz, top in ((-hx + .035, (.46, .90), True), (hx - .035, (.40, .54), False)):
        [beam(b, (x, -hy + .07, z), (x, hy - .07, z), .032, .075 if z > .45 else .060, OILED, key_seed(seed, "h", x, z), **OK) for z in zz]
        for y in np.linspace(-hy + .15, hy - .15, 6): z0, z1 = zz[0] + .028, zz[1] - .034; rnd(b, [(0, 0), (.010, 0), (.013, (z1 - z0) * .3), (.016, (z1 - z0) * .5), (.013, (z1 - z0) * .7), (.010, z1 - z0), (0, z1 - z0)], (x, y, z0), OILED, key_seed(seed, "sp", x, y), 14, along=True)
    s = np.linspace(-.30, .30, 40); tube(b, np.stack([0 * s - hx + .016, s, .90 + .016 * np.sin(s * 2 * np.pi / .15)], 1), .0055, OILED, 7, seed); return res(b, [box_hull(-hx, hx, -hy, hy, .24, zs + .04), box_hull(-hx, -hx + .07, -hy, hy, 0, .98), box_hull(hx - .07, hx, -hy, hy, 0, .60)], pivot="centre at floor level; the head end is on -X", connections=[("mattress", (0, 0, zs - .050), (0, 0, 1))], view=dict(HV), close=dict(at=(-.8, -.3, .6), dist=1.1), notes="Turned bed frame for a 90 x 190 cm mattress with 13 slats. The straw mattress is a separate mesh; put it on `mattress`.")
@lean(.65)
def mattress(seed, L=1.90, W=.84, H=.15, mat=None):
    b = PBuf(); mat = mat or STRIPE; pillow_body(b, (0, 0, H / 2), L, W, H, seed, mat, power=9., puff=.010, tuft=(6, 3)); return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, 0, H)], pivot="centre of the underside", view=dict(HV, eye=1.2), close=dict(at=(-.5, -.3, .12), dist=.8), notes="Ticking mattress, 190 x 84 x 15 cm, stuffed with straw and tied through in 18 places. For ORRA-0301.")
@lean(.65)
def double_bed(seed):
    b = PBuf(); L, W, zs = 2.12, 1.52, .40; hx, hy = L / 2, W / 2; cols = BLUE                # panelled box bed frame, painted
    for x, h in ((-hx + .04, 1.20), (hx - .04, .72)):
        for s in (-1, 1): beam(b, (x, s * (hy - .045), 0), (x, s * (hy - .045), h), .080, .090, cols, key_seed(seed, x, s), up=X, **{**OK, "r": .010}); rnd(b, [(0, 0), (.054, 0), (.056, .008), (.050, .016), (0, .020)], (x, s * (hy - .045), h), cols, key_seed(seed, "c", x, s), 24)
        n = 4; w = (W - .18) / n; z0 = .30; zr = [z0, h - .10]
        for z in zr: beam(b, (x, -hy + .09, z), (x, hy - .09, z), .040, .085, cols, key_seed(seed, "r", x, z), **OK)
        for i in range(n + 1): y = -hy + .09 + i * w; (beam(b, (x, y, z0 + .04), (x, y, h - .14), .038, .060, cols, key_seed(seed, "m", x, i), up=X, **OK) if 0 < i < n else None)
        [prism(b, [(-w / 2 + .02, 0), (w / 2 - .02, 0), (w / 2 - .02, h - .10 - z0), (-w / 2 + .02, h - .10 - z0)], (A([x + sx * .008, -hy + .09 + (i + .5) * w, z0]), np.stack([Y * sx, Z, X * sx], 1)), .009, cols, key_seed(seed, "p", x, i), uvang=np.pi / 2) for i in range(n) for sx in (-1, 1)]
        t = np.linspace(-1, 1, 25); top = h - .055 + .085 * np.cos(t * np.pi / 2) ** 1.2 * (1 if h > 1 else .5); q = [(-hy + .09, h - .06)] + [(hy - .09, h - .06)] + [(-u * (hy - .09), z) for u, z in zip(t, top)]; prism(b, [(y, z) for y, z in q], (A([x + .018, 0, 0]), np.stack([Y, Z, X], 1)), .036, cols, seed, uvang=0.); tube(b, np.stack([0 * t + x, t * (hy - .10), top + .006], 1), .014, cols, 9, seed)
    glyph(b, "wave", A([-hx + .062, 0, 1.165]), .16, seed, OILED, out=(1, 0, 0))
    for s in (-1, 1): beam(b, (-hx + .08, s * (hy - .040), zs - .06), (hx - .08, s * (hy - .040), zs - .06), .040, .190, cols, key_seed(seed, "s", s), **OK); beam(b, (-hx + .09, s * (hy - .072), zs - .100), (hx - .09, s * (hy - .072), zs - .100), .026, .032, OILED, key_seed(seed, "l", s), **OK)
    beam(b, (-hx + .08, 0, zs - .115), (hx - .08, 0, zs - .115), .060, .058, OILED, seed + 3, **OK); beam(b, (0, 0, 0), (0, 0, zs - .14), .06, .06, OILED, seed + 4, up=X, **OK); [beam(b, (x, -hy + .062, zs - .076), (x, hy - .062, zs - .076), .090, .018, OILED, key_seed(seed, "sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .16, hx - .16, 13))]
    return res(b, [box_hull(-hx, hx, -hy, hy, .20, zs + .035), box_hull(-hx, -hx + .08, -hy, hy, 0, 1.23), box_hull(hx - .08, hx, -hy, hy, 0, .75)], pivot="centre at floor level; the head end is on -X", connections=[("mattress", (0, 0, zs - .066), (0, 0, 1))], view=dict(HV), close=dict(at=(-.8, -.4, .8), dist=1.4), notes="Painted and panelled bed frame for a 140 x 195 cm mattress, headboard 1.23 m high. The mattress is a separate mesh; put it on `mattress`.")
@lean(.65)
def mattress_wide(seed): r = mattress(seed, 1.94, 1.38, .17, CANVAS); r["notes"] = "Canvas mattress, 194 x 138 x 17 cm, tied through in 18 places. For ORRA-0302."; return r

@lean(.7)
def rolled_mat(seed):
    b = PBuf(); W = .78; t = .016; turns = 4.1; a = np.linspace(0, turns * 2 * np.pi, 150); r = .034 + (t + .0015) * a / (2 * np.pi); R = r[-1] + t / 2; y, z = r * np.sin(a - a[-1] + np.pi), r * np.cos(a - a[-1] + np.pi); k = np.linspace(0, 1, 12)[1:]; Q = np.concatenate([np.stack([y, z], 1), np.stack([y[-1] - .085 * k, z[-1] + 0 * k], 1)]); xs = np.linspace(-W / 2, W / 2, 18); g = np.random.default_rng(seed)
    G = A([[(x + .004 * math.sin(i * .7), p[0], p[1] + R + .0005) for i, p in enumerate(Q)] for x in xs]); sheet(b, G, STRAW, seed, t * .82, grime=.35); [tube(b, np.stack([0 * Q[:, 0] + s * (W / 2 - .004), Q[:, 0], Q[:, 1] + R + .0005], 1)[::2], .0085, CANVAS, 6, seed + s, grime=.4) for s in (-1, 1)]
    for x in (-.21, .21): u = np.linspace(0, 2 * np.pi, 40)[:-1]; rr = R + .009 + .006 * (np.abs(((u + .3) % (2 * np.pi)) - .0) < .3); tube(b, np.stack([0 * u + x, rr * np.sin(u), R + rr * np.cos(u)], 1) - A([0, 0, .0]), .0055, LEATHER, 7, key_seed(seed, x), closed=True); c = A([x, -R * .52, R + R * .92]); loop(b, c, .016, .003, unit([0, -.5, .8]), BRASS, seed, 20, 6)
    h = np.linspace(0, 1, 18); tube(b, np.stack([-.21 + .42 * h, 0 * h - .0, 2 * R + .010 + .050 * np.sin(h * np.pi) ** .8], 1), .007, LEATHER, 8, seed); return res(b, [box_hull(-W / 2, W / 2, -R, R, 0, 2 * R)], pivot="centre of the resting line; the roll lies along X", view=dict(HV, **small(.10, 65)), close=dict(at=(.3, -.05, .1), dist=.6), notes="Straw mat, 78 cm wide, rolled and strapped with a carrying loop, 22 cm thick. The spiral is real geometry at both ends.")
@lean(.7)
def layered_blanket(seed):
    b = PBuf(); folded(b, (0, 0, 0), .56, .42, .085, 4, seed, WOOL); folded(b, (.010, .006, .087), .53, .40, .062, 3, seed + 1, STRIPE); return res(b, [box_hull(-.28, .28, -.21, .21, 0, .15)], pivot="centre of the underside; the folded edge faces -Y (Unreal: +Y)", view=dict(HV, **small(.07, 65)), close=dict(at=(-.1, -.15, .08), dist=.5), notes="Two folded blankets, a thick woven one with a diamond pattern below and a striped one on top, 56 x 42 x 15 cm. Every layer of the fold is modelled.")
@lean(.7)
def pillow(seed):
    b = PBuf(); pillow_body(b, (0, 0, .062), .62, .42, .135, seed, CANVAS, power=2.6, puff=.006, wrinkle=.006); a = np.linspace(-.5, .5, 2); [tube(b, [(s * .06, -.212, .064), (s * .085, -.232, .058), (s * .09, -.250, .030), (s * .10, -.262, .008)], .0026, CANVAS, 6, seed + s) for s in (-1, 1)]; return res(b, [box_hull(-.29, .29, -.19, .19, 0, .12)], pivot="centre of the underside", view=dict(HV, **small(.06, 68)), close=dict(at=(-.15, -.1, .07), dist=.5), notes="Feather pillow with creased corners and two tie ribbons, 62 x 42 x 13 cm.")

@lean(.6)
def wardrobe(seed):
    b = PBuf(); W, D, H = 1.24, .58, 2.02; hx, hy = W / 2, D / 2; zf = .14
    for x in (-hx + .04, hx - .04):
        for y in (-hy + .04, hy - .04): beam(b, (x, y, .075), (x, y, H - .08), .080, .080, OILED, key_seed(seed, x, y), up=Y, **{**OK, "r": .010}); rnd(b, [(0, 0), (.030, 0), (.046, .018), (.048, .044), (.034, .070), (.036, .080), (0, .080)], (x, y, 0), OILED, key_seed(seed, "f", x, y), 24)
        s = np.sign(x); [beam(b, (x, -hy + .07, z), (x, hy - .07, z), .040, .09, OILED, key_seed(seed, "r", x, z), **OK) for z in (zf + .04, 1.05, H - .13)]; [prism(b, [(-hy + .07, z0), (hy - .07, z0), (hy - .07, z1), (-hy + .07, z1)], (A([x + sx * .008, 0, 0]), np.stack([Y * sx, Z, X * sx], 1)) if sx > 0 else (A([x - .008, 0, 0]), np.stack([-Y, Z, -X], 1)), .008, OILED, key_seed(seed, "sp", x, z0), uvang=np.pi / 2) for z0, z1 in ((zf + .08, 1.01), (1.09, H - .17)) for sx in (-1, 1)]
    boards(b, (hx - .06, hy - .012, zf), (-hx + .06, hy - .012, zf), Z, H - .22, seed + 1, OILED, (.13, .19), .014); [beam(b, (-hx + .07, -hy + .04, z), (hx - .07, -hy + .04, z), .050, .085, OILED, key_seed(seed, "fr", z), **OK) for z in (zf + .035, .415, H - .125)]; prism(b, [(-hx + .04, -hy + .03), (hx - .04, -hy + .03), (hx - .04, hy - .02), (-hx + .04, hy - .02)], (A([0, 0, zf + .02]), X3), .02, OILED, seed); prism(b, [(-hx + .02, -hy + .02), (hx - .02, -hy + .02), (hx - .02, hy - .02), (-hx + .02, hy - .02)], (A([0, 0, H - .075]), X3), .02, OILED, seed)
    beam(b, (0, -hy + .038, zf + .07), (0, -hy + .038, .38), .05, .05, OILED, seed + 2, up=X, **OK)
    for s in (-1, 1): x0 = -hx + .083 if s < 0 else .028; w = hx - .111; f = -hy + .010; beam(b, (x0, f + .014, .275), (x0 + w, f + .014, .275), .028, .190, OILED, key_seed(seed, "dr", s), **{**OK, "r": .006}); beam(b, (x0 + .03, f - .002, .275), (x0 + w - .03, f - .002, .275), .010, .130, OILED, key_seed(seed, "dp", s), **{**OK, "r": .005}); c = A([x0 + w / 2, f - .007, .275]); [dome_boss(b, c + X * q * .042, -Y, .008, seed) for q in (-1, 1)]; a = np.linspace(0, np.pi, 14); tube(b, np.stack([c[0] + .042 * np.cos(a), c[1] - .010 - .010 * np.sin(a), c[2] - .028 * np.sin(a)], 1), .0035, BRASS, 7, seed)
    for s in (-1, 1):
        w = hx - .083; x0 = -hx + .082 if s < 0 else .001; z0, z1 = .462, H - .172; f = -hy + .012; h = z1 - z0; beam(b, (x0 + .042, f + .015, z0), (x0 + .042, f + .015, z1), .030, .084, OILED, key_seed(seed, "a", s), up=Y, **{**OK, "r": .004}) if False else None
        panel_door(b, (x0, f, z0), w, h, key_seed(seed, "d", s), OILED, .085, .030, knob=0); m = x0 + w / 2
        beam(b, (x0 + .08, f + .015, z0 + h * .42), (x0 + w - .08, f + .015, z0 + h * .42), .030, .085, OILED, key_seed(seed, "mid", s), **OK); arc_ = np.linspace(0, np.pi, 17); ww = w / 2 - .083; zt = z1 - .085; q = [(-ww, zt + .002), (-ww, zt - .09)] + [(-ww * math.cos(t), zt - .09 + .075 * math.sin(t)) for t in arc_[1:-1]] + [(ww, zt - .09), (ww, zt + .002)]
        for i in range(1, len(q) - 2): p0, p1 = q[i], q[i + 1]; prism(b, [(p0[0], p0[1]), (p1[0], p1[1]), (p1[0], zt + .002), (p0[0], zt + .002)], (A([m, f - .001, 0]), np.stack([X, Z, -Y], 1)), .026, OILED, seed)
        tube(b, np.stack([m - ww * np.cos(arc_), 0 * arc_ + f - .002, zt - .09 + .075 * np.sin(arc_)], 1), .0050, OILED, 7, seed); [beam(b, (s * (hx - .078), f - .002, z - .035), (s * (hx - .078), f - .002, z + .035), .016, .006, BRASS, key_seed(seed, z, s), up=X, **IK) for z in (.62, 1.65)]; dome_boss(b, (s * .040, f, 1.12), -Y, .014, seed)
    plate_ = A([.040, -hy + .011, 1.045]); prism(b, [(-.010, -.022), (.010, -.022), (.013, .006), (0, .026), (-.013, .006)], (plate_ - Y * .001, np.stack([X, Z, -Y], 1)), .003, BRASS, seed); rod(b, plate_ - Y * .001, plate_ - Y * .022, .003, IRON, seed); loop(b, plate_ - Y * .027 - Z * .000, .009, .0022, X, IRON, seed, 18, 6)
    z = H - .080
    for e, h in ((.010, .030), (.030, .024), (.055, .026)): beam(b, (-hx - e, -e / 2, z + h / 2), (hx + e, -e / 2, z + h / 2), D + e, h, OILED, key_seed(seed, "co", e), **{**OK, "r": .007}); z += h - .001
    return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy, 0, H)], pivot="centre at floor level; the doors are on -Y (Unreal: +Y)", view=dict(HV, eye=1.6, fill=.82), close=dict(at=(0, -.3, 1.2), dist=1.3), notes="Panelled wardrobe with arched door panels, two drawers and a moulded top, 1.24 x 0.58 m, 2.02 m high. Doors and drawers are closed and fixed; a key sits in the lock.")

@lean(.65)
def drawer_chest(seed):
    b = PBuf(); W, D, H = .96, .50, .92; hx, hy = W / 2, D / 2; f = -hy + .012; mat = GREEN
    for x in (-hx + .012, hx - .012): boards(b, (x, -hy + .02, .06), (x, hy, .06), Z, H - .10, key_seed(seed, x), mat, (.14, .18), .024)
    boards(b, (hx - .02, hy - .010, .06), (-hx + .02, hy - .010, .06), Z, H - .10, seed, OILED, (.13, .19), .014); top_boards(b, -hx - .025, hx + .025, -hy - .025, hy + .005, H, .034, 3, seed); q = [(-hx, 0), (-hx + .13, 0), (-hx + .19, .055), (hx - .19, .055), (hx - .13, 0), (hx, 0), (hx, .115), (-hx, .115)]
    [prism(b, p, (A([0, -hy + .010, 0]), np.stack([X, Z, -Y], 1)), .024, mat, seed) for p in ([(-hx, 0), (-hx + .13, 0), (-hx + .19, .055), (-hx + .19, .115), (-hx, .115)], [(-hx + .188, .055), (hx - .188, .055), (hx - .188, .115), (-hx + .188, .115)], [(hx - .19, .055), (hx - .13, 0), (hx, 0), (hx, .115), (hx - .19, .115)])]; z = .125; rows = (.225, .205, .175, .125)
    for i, h in enumerate(rows):
        beam(b, (-hx + .02, f + .012, z - .006), (hx - .02, f + .012, z - .006), .030, .012, mat, key_seed(seed, "ra", i), **IK); split = i == 3; cells = [(-hx + .027, -.004), (.004, hx - .027)] if split else [(-hx + .027, hx - .027)]
        for x0, x1 in cells:
            c = (x0 + x1) / 2; beam(b, (x0, f + .008, z + h / 2), (x1, f + .008, z + h / 2), .024, h - .008, mat, key_seed(seed, "d", i, x0), **{**OK, "r": .005}); e = .024; [beam(b, p, r, .006, .008, OILED, key_seed(seed, "b", i, x0, k), up=u, **{**OK, "r": .002}) for k, (p, r, u) in enumerate((((x0 + e, f - .006, z + e), (x1 - e, f - .006, z + e), Z), ((x0 + e, f - .006, z + h - e), (x1 - e, f - .006, z + h - e), Z), ((x0 + e, f - .006, z + e), (x0 + e, f - .006, z + h - e), X), ((x1 - e, f - .006, z + e), (x1 - e, f - .006, z + h - e), X)))]
            for xx in ((c,) if split else (c - W * .24, c + W * .24)): rnd(b, [(0, 0), (.009, 0), (.008, .010), (.017, .018), (.020, .026), (.014, .033), (0, .035)], (xx, f - .003, z + h / 2), CREAM, key_seed(seed, "kn", i, xx), 20, axis=-Y)
        z += h
    beam(b, (-hx + .02, f + .012, z + .002), (hx - .02, f + .012, z + .002), .030, .022, mat, seed + 4, **IK); return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy, 0, H)], pivot="centre at floor level; the drawers are on -Y (Unreal: +Y)", view=dict(HV, eye=1.4), close=dict(at=(-.1, -.25, .6), dist=.9), notes="Painted chest with three wide and two small drawers, glazed knobs, 1.0 x 0.53 m, 0.92 m high. Drawers are closed and fixed.")
@lean(.7)
def side_table(seed):
    b = PBuf(); H, R = .58, .235; rnd(b, [(0, H - .026), (R - .012, H - .026), (R - .002, H - .018), (R, H - .010), (R - .004, H - .002), (R - .012, H), (0, H)], (0, 0, 0), OILED, seed, 60, grime=.3); q = []
    lathe(b, [(0, 0), (.028, 0), (.045, .020), (.050, .045), (.036, .068), (.024, .080), (.030, .11), (.036, .17), (.030, .25), (.020, .31), (.024, .325), (.034, .335), (.040, .36), (.055, .374), (0, .374)], (0, 0, H - .40), n=30, mat=OILED, seed=seed + 1, closed=False, along=True, grime=.35); [beam(b, (-.15 * c, -.15 * s, H - .034), (.15 * c, .15 * s, H - .034), .05, .018, OILED, key_seed(seed, c), **OK) for c, s in ((1, 0), (0, 1))]
    for i in range(3): a = i * 2 * np.pi / 3 + .4; d = A([math.cos(a), math.sin(a), 0]); p = path(seed, [d * .030 + Z * .235, d * .090 + Z * .215, d * .165 + Z * .115, d * .215 + Z * .035, d * .245 + Z * .014], 0, 22); n = len(p); S_ = np.cross(Z, d); w = np.interp(np.linspace(0, 1, n), [0, .5, 1], [.021, .017, .015]); h = np.interp(np.linspace(0, 1, n), [0, .3, .85, 1], [.036, .028, .013, .013]); T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.cross(S_, T); sweep(b, p, S_, N, w, h, OILED, key_seed(seed, i))
    rnd(b, [(0, 0), (.016, 0), (.020, -.010), (.012, -.022), (0, -.026)][::-1], (0, 0, H - .400), OILED, seed + 5, 18); return res(b, [disc_hull(R, H - .03, H, 12), disc_hull(.055, .1, H - .03, 8), disc_hull(.24, 0, .06, 6)], view=dict(HV, eye=1.2, fill=.66), close=dict(at=(0, -.05, .35), dist=.8), notes="Round table on a turned column with three curved feet, 47 cm across, 58 cm high. Fits beside the beds or a chair.")
@lean(.7)
def woven_stool(seed):
    b = PBuf(); S, H = .38, .42; h = S / 2 - .02; P = [(-h, -h), (h, -h), (h, h), (-h, h)]
    for i, (x, y) in enumerate(P): lathe(b, [(0, 0), (.0135, 0), (.0175, .06), (.0195, .20), (.0185, H - .06), (.0170, H - .012), (.010, H), (0, H + .001)], (x, y, 0), n=16, mat=OILED, seed=key_seed(seed, i), closed=False, along=True, grime=.4)
    for i in range(4):
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % 4]; [bar(b, (x0, y0, z), (x1, y1, z), .0105, key_seed(seed, "r", i, z), OILED, 9, .001) for z in ((.12 + .03 * (i % 2)), (.22 + .03 * (i % 2)))]; bar(b, (x0, y0, H - .045), (x1, y1, H - .045), .0125, key_seed(seed, "s", i), OILED, 9, 0.)
    n = 17; r = .0062; zt = H - .045 + .0125 + r                                          # rush seat, wound from the four corners to the middle
    for k in range(n):
        d = h - .012 - k * (h - .012) / n; z = zt + .0035 * math.sin(k / n * np.pi)
        for i in range(4):
            c, s = (1, 0) if i % 2 == 0 else (0, 1); e = A([-s, c]) * (1 if i in (0, 1) else -1); o = -d if i in (0, 1) else d; hw = d; t = np.linspace(-1, 1, 9); u = t * hw; edge = np.abs(t) > .99; q = np.stack([u * c + (o * s if c == 0 else 0), u * s + (o * c if s == 0 else 0), 0 * u + z], 1); tube(b, q, r, RUSH, 6, key_seed(seed, "w", k, i), grime=.35)
    return res(b, [box_hull(-h - .02, h + .02, -h - .02, h + .02, 0, H)], view=dict(HV, eye=1.0, fill=.66), close=dict(at=(0, -.05, .38), dist=.65), notes="Turned stool with a wound rush seat, 38 x 38 cm, seat height 42 cm.")
@lean(.65)
def dining_chair(seed):
    b = PBuf(); W, D, hs, H = .44, .42, .455, .94; wx = W / 2 - .02; F, B_ = -D / 2 + .02, D / 2 - .02
    for s in (-1, 1): beam(b, (s * wx, F, 0), (s * wx, F, hs - .022), .036, .036, OILED, key_seed(seed, "f", s), up=X, **{**OK, "r": .006}); p = path(seed, [(s * wx * .94, B_ + .045, 0), (s * wx * .94, B_ + .002, .25), (s * wx * .94, B_, hs), (s * wx * .97, B_ + .035, .70), (s * wx, B_ + .085, H)], 0, 26); T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; sweep(b, p, X, np.cross(X, T), np.full(26, .030), np.interp(np.linspace(0, 1, 26), [0, .5, 1], [.034, .040, .026]), OILED, key_seed(seed, "b", s))
    for z in (hs - .055,): beam(b, (-wx, F, z), (wx, F, z), .022, .062, OILED, key_seed(seed, "a", z), **OK); beam(b, (-wx * .94, B_, z), (wx * .94, B_, z), .022, .062, OILED, key_seed(seed, "c", z), **OK); [beam(b, (s * wx, F, z), (s * wx * .94, B_, z), .022, .062, OILED, key_seed(seed, "d", s), **OK) for s in (-1, 1)]
    [beam(b, (s * wx, F, .165), (s * wx * .94, B_ + .012, .165), .018, .026, OILED, key_seed(seed, "e", s), **OK) for s in (-1, 1)]; beam(b, (-wx * .97, -.01, .165), (wx * .97, -.01, .165), .018, .026, OILED, seed + 2, **OK)
    n = 4; [beam(b, (-W / 2 - .004 + .006 * (i == 3), y, hs - .011), (W / 2 + .004 - .006 * (i == 3), y, hs - .011), (D - .02) / n - .003, .022, OILED, key_seed(seed, "st", i), **{**OK, "r": .005}) for i, y in enumerate(np.linspace(-D / 2 + (D - .02) / n / 2 - .015, D / 2 - .02 - (D - .02) / n / 2 - .015, n))]
    yb = lambda z: np.interp(z, [hs, .70, H], [B_, B_ + .035, B_ + .085])
    for z, h, dip in ((H - .055, .085, .030), (.60, .045, .022)): t = np.linspace(-1, 1, 15); G = A([[(u * wx * .985, yb(z) + dip * (1 - u * u) + .0, z + v * h / 2 * (1 + .18 * (1 - u * u) * (v > 0)) + (v * .0)) for v in (-1, -.33, .33, 1)] for u in t]); sheet(b, G, OILED, key_seed(seed, "bk", z), .018, swap=True)
    for i in range(5): u = (i - 2) / 2.7; z0, z1 = .618, H - .095; p0 = A([u * wx, yb(z0) + .022 * (1 - u * u), z0]); p1 = A([u * wx, yb(z1) + .030 * (1 - u * u), z1]); beam(b, p0, p1, .020, .010, OILED, key_seed(seed, "v", i), up=Y, **OK)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2 - .01, D / 2, 0, hs), [(x, y, z) for x in (-W / 2, W / 2) for y, z in ((B_ - .03, hs), (B_ + .05, hs), (B_ + .05, H), (B_ + .125, H))]], pivot="centre of the seat at floor level; it faces -Y (Unreal: +Y)", view=dict(HV, eye=1.3, fill=.74), close=dict(at=(0, 0, .6), dist=.9), notes="Kitchen chair with curved back legs, seat height 45.5 cm, 94 cm high. Goes with ORRA-0299.")
@lean(.7)
def bench_cushion(seed):
    b = PBuf(); L, W, H = 1.18, .40, .075; pillow_body(b, (0, 0, H / 2), L, W, H, seed, WOOL, power=10., puff=.012, tuft=(5, 2)); z = np.linspace(-1, 1, 2)
    for s in (-1, 1): a = np.arange(120) * 2 * np.pi / 120; x = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .16 * (L / 2 - .003); y = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .16 * (W / 2 - .003); tube(b, np.stack([x, y, 0 * a + H / 2 + s * H * .33], 1), .0048, LEATHER, 7, seed + s, closed=True)
    for sx in (-1, 1):
        for k in (-1, 1): p = A([sx * (L / 2 - .05), W / 2 - .01, .02]); tube(b, path(seed, [p + X * k * .012, p + A([k * .02, .03, -.005]), p + A([k * .035 + .01, .055, -.014 + .004 * k]), p + A([k * .05 + .012, .10, -.0165])], 0, 12), .0032, LEATHER, 6, key_seed(seed, sx, k))
    return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, 0, H)], pivot="centre of the underside; the ties are on +Y", view=dict(HV, **small(.05, 55, .78)), close=dict(at=(-.3, -.15, .06), dist=.6), notes="Buttoned bench cushion of blanket cloth with leather piping and ties, 118 x 40 x 7.5 cm. Fits the benches of Batch_009.")
