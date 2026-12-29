"""Hearth side of the kitchen: cast stove with an arched fire door and a copper flue, sea-green cupboard with a slate top, two dark shelves on forged brackets.

Rooms: z = 0 is the floor, the wall face is y = 0, everything opens to -Y (Unreal: +Y)."""
import bpy
from np_base import *
from np_base import EMBER
import orra_core as core
from orra_core import beam, tube, prism, box_hull, noise3, fbm, sstep, ramp, finish
from kit_base import STOVE, KCOP, arch_rim, arch_plate, arc_pts, cup_pull, split_logs, wall_bracket, nrm_rows
from home_base import slab
from orra_rooms import rnd
from orra_props import disc_hull, lathe
from orra_fittings import res, GLASS
from st_paving import SLAB
from kt_room import DARKT, P_DOOR, J_, T_
CAT = "Kitchen, bakery and dining"; A = np.array; WALLP = "on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y)"
CI = dict(r=.005, step=.09, amp=.0008, chips=.0015, grime=.40)                                 # cast iron with rounded arrises
def tex_flame(out, n=512):
    """Wood fire, 0.25 m high along V: pale yellow at the root, orange, red at the tips."""
    v = 1 - (np.arange(n) + .5) / n; u = (np.arange(n) + .5) / n; vv, uu = np.meshgrid(v, u, indexing="ij"); w = fbm(n, 9, 3, 4, 8921) * .16 + fbm(n, 26, 7, 3, 8922) * .07; t = np.clip(vv + w, 0, 1)
    rgb = ramp(t, [(0, (1., .62, .20)), (.18, (1., .74, .30)), (.45, (1., .47, .085)), (.75, (.93, .22, .022)), (1, (.55, .06, .006))]); finish(out, "WoodFlame", .25, rgb, 0 * t, .9 + 0 * t, ao_k=0.)
FLAME = register_material("M_BM_WoodFlame", .25, tex_flame)
from kit_tint import tint_instance
FLUE = tint_instance(KCOP, "OldFlue", (.60, .54, .56), False)                            # copper browned by years of heat
_gm0 = core.get_material
def _gm_fire(name, texdir):
    """Pictures only: the flame colour shines."""
    new = name not in bpy.data.materials; m = _gm0(name, texdir)
    if new and name == FLAME:
        nt = m.node_tree; p = next(q for q in nt.nodes if q.type == "BSDF_PRINCIPLED"); im = next(q for q in nt.nodes if q.type == "TEX_IMAGE" and q.image and q.image.name.startswith("T_BM_WoodFlame_BC")); [nt.links.remove(l) for l in list(p.inputs["Base Color"].links)]; p.inputs["Base Color"].default_value = (0, 0, 0, 1); nt.links.new(im.outputs[0], p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value = 1.9; p.inputs["Specular IOR Level"].default_value = 0.
    return m
core.get_material = _gm_fire
def tongue(b, p, h, w, seed, bend=.25):
    """One flame: a flattened, twisting tongue with a drawn-out tip."""
    g = np.random.default_rng(seed); p = A(p, float); t = np.linspace(0, 1, 15); r = w * np.interp(t, [0, .10, .28, .55, .8, 1], [.35, .82, 1., .60, .24, .012]); a0 = g.uniform(0, 6.28); sw = bend * h * (t ** 1.5) * np.sin(t * g.uniform(3.2, 5.2) + a0); s2 = bend * .5 * h * t * np.sin(t * 4 + a0 * 1.7)
    n = 10; th = np.arange(n) * 2 * np.pi / n; tw = t[:, None] * g.uniform(-1.6, 1.6) + g.uniform(-.5, .5); lx, ly = r[:, None] * np.cos(th), .48 * r[:, None] * np.sin(th); X_ = p[0] + sw[:, None] + lx * np.cos(tw) - ly * np.sin(tw); Y_ = p[1] + s2[:, None] + lx * np.sin(tw) + ly * np.cos(tw); Z_ = p[2] + (t * h)[:, None] + 0 * lx
    V = np.stack([X_, Y_, Z_], -1).reshape(-1, 3); V = np.vstack([V, [[*p[:2], p[2] - .002]], [[X_[-1].mean(), Y_[-1].mean(), Z_[-1, 0] + .003]]]); I = np.arange(15 * n).reshape(15, n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); c0, c1 = 15 * n, 15 * n + 1
    F = np.vstack([F, np.stack([J[0], I[0], 0 * I[0] + c0, 0 * I[0] - 1], 1), np.stack([I[-1], J[-1], 0 * I[0] + c1, 0 * I[0] - 1], 1)]); vv = np.clip((V[:, 2] - p[2]) / h, .01, .99); uv = np.stack([(np.arctan2(V[:, 1] - p[1], V[:, 0] - p[0]) / 6.283 * .3 + g.random()), vv], 1); C = np.zeros((len(V), 4)); C[:, 3] = .5
    return b.add(V, F, uv[np.where(F >= 0, F, F[:, :1])], C, FLAME)
def oct_plan(hx, y0, y1, c):
    """Plan with cut front corners: x from -hx to hx, front at y0, back at y1."""
    return [(-hx + c, y0), (hx - c, y0), (hx, y0 + c), (hx, y1), (-hx, y1), (-hx, y0 + c)]
UPW = np.stack([X, Y, Z], 1)
def plinth(b, hx, y0, y1, c, zt, t, seed, r=.006): return slab(b, oct_plan(hx, y0, y1, c), (A([0, 0, zt]), UPW), t, STOVE, seed, r)
def stove(seed):
    """0.64 m wide, hob at 0.93 m. Cut corners, stepped foot on four bowed legs, arched fire door with tracery, copper flue with iron collars."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); HX, YB, YF = .270, -.115, -.545; CC = .075; zb, zt = .245, .820
    # legs and foot
    for sx in (-1, 1):
        for yy, sy in ((YF + .055, -1), (YB - .050, 1)):
            q = path(K("leg", sx, sy), [(sx * (HX - .060), yy, .215), (sx * (HX - .012), yy + sy * .020, .170), (sx * (HX + .020), yy + sy * .034, .100), (sx * (HX + .012), yy + sy * .030, .045), (sx * (HX + .038), yy + sy * .044, .014)], 0, 16); tube(b, q, np.interp(np.linspace(0, 1, 16), [0, .25, .7, .88, 1], [.040, .036, .022, .019, .030]), STOVE, 12, K("lt", sx, sy), grime=.5); lathe(b, [(0, 0), (.032, 0), (.034, .006), (.026, .014), (0, .016)], (*q[-1][:2], 0), Z, 16, STOVE, K("ft", sx, sy), closed=False)
    plinth(b, HX + .050, YF - .045, YB + .020, CC + .012, .262, .040, K("p0"), .012); plinth(b, HX + .036, YF - .031, YB + .014, CC + .008, .224, .034, K("p1"), .009); plinth(b, HX + .022, YF - .018, YB + .008, CC + .004, .284, .024, K("p2"), .008)
    u = np.linspace(-(HX - CC + .02), HX - CC + .02, 31); lo = .196 - .030 * (np.abs(u) / u[-1]) ** 3 + .016 * np.exp(-(u / .05) ** 2) * -1; prism(b, [(x, z) for x, z in zip(u, lo)] + [(u[-1], .215), (u[0], .215)], (A([0, YF - .018, 0]), np.stack([X, Z, -Y], 1)), .014, STOVE, K("ap"), grime=.4)       # curved apron
    v = np.linspace(YF + .10, YB - .06, 17); [prism(b, ([(y, .196 - .030 * abs(2 * i / 16 - 1) ** 3) for i, y in enumerate(v)] + [(v[-1], .215), (v[0], .215)])[::(1 if s > 0 else -1)], (A([s * (HX + .006), 0, 0]), np.stack([Y, Z, X], 1) if s > 0 else np.stack([Y, Z, X], 1)), .012, STOVE, K("as", s), grime=.4) for s in (-1, 1)]
    # body: four sides, two cut corners, back
    z0, z1 = .284 - .004, zt; a = .1125; zg, zs, rs = .372, .610, .1125; hb = HX - CC
    arch_plate(b, YF, -hb, hb, z0, z1, 0, a + .004, zg - .004, zs, rs + .004, .014, STOVE, K("fp"), 18)
    for s in (-1, 1):
        beam(b, (s * (HX - .007), (YF + CC + YB) / 2, z0), (s * (HX - .007), (YF + CC + YB) / 2, z1), .014, YB - YF - CC, STOVE, K("sd", s), up=Y, **CI); e = unit(A([s, 1., 0])); m = A([s * (HX - CC / 2), YF + CC / 2, 0]) + unit(A([-s, 1., 0])) * .007
        beam(b, m + Z * z0, m + Z * z1, .014, CC * 1.414 + .004, STOVE, K("cc", s), up=e, **CI)                                        # cut corner, with a raised round-headed panel
        o = A([s * (HX - CC / 2), YF + CC / 2, 0]); n = unit(A([s, -1., 0])); t = np.linspace(np.pi, 0, 13); w = .026; P = [o + e * -w + Z * z for z in (z0 + .055, z1 - .10)] + [o + e * w * math.cos(q) + Z * (z1 - .10 + w * math.sin(q)) for q in t[1:-1]] + [o + e * w + Z * z for z in (z1 - .10, z0 + .055)]; tube(b, A(P) + n * .001, .0050, STOVE, 8, K("pn", s), closed=True, grime=.5)
        ys = [(YF + CC + .045, z0 + .06), (YB - .045, z0 + .06), (YB - .045, z1 - .055), (YF + CC + .045, z1 - .055)]; tube(b, [(s * (HX + .001), y, z) for y, z in ys], .0055, STOVE, 8, K("sp", s), closed=True, grime=.5); [lathe(b, [(0, 0), (.011, 0), (.009, .006), (0, .009)], (s * HX, y, z), (s, 0, 0), 12, STOVE, K("sr", s, y, z), closed=False) for y, z in ys]
    beam(b, (0, YB - .007, z0), (0, YB - .007, z1), .014, 2 * HX - .02, STOVE, K("bk"), up=X, **CI)
    # crown and hob
    plinth(b, HX + .014, YF - .012, YB + .006, CC + .003, zt + .016, .022, K("c0"), .006); plinth(b, HX + .030, YF - .026, YB + .012, CC + .008, zt + .044, .030, K("c1"), .013); plinth(b, HX + .046, YF - .040, YB + .018, CC + .014, zt + .072, .030, K("c2"), .008); plinth(b, HX + .034, YF - .030, YB + .012, CC + .012, zt + .086, .016, K("c3"), .006)
    # fire door: moulded frame, tracery, glass
    yd = YF - .014; arch_rim(b, yd, 0, a, zg, zs, rs, .038, .030, STOVE, K("d0"), 20, power=3.4); arch_rim(b, yd - .014, 0, a + .010, zg - .010, zs, rs + .010, .012, .012, STOVE, K("d1"), 20)
    prism(b, [(-a - .004, zg - .004)] + [tuple(p) for p in arc_pts(0, a + .004, zs, rs + .004, 18)] + [(a + .004, zg - .004)], (A([0, yd + .010, 0]), np.stack([X, Z, -Y], 1)), .004, GLASS, K("gl")); bar = dict(r=.0025, step=9., amp=0., grime=.45); yb = yd - .001; c = a / 3 + .002
    [beam(b, (x, yb, zg - .002), (x, yb, zs), .010, .009, STOVE, K("vb", x), up=Y, **bar) for x in (-c, c)]; [beam(b, (-a - .002, yb + .0012, z), (a + .002, yb + .0012, z), .009, .009, STOVE, K("hb", z), up=Z, **bar) for z in (zg + .082, zg + .162, zs)]
    t = np.linspace(np.pi, 0, 15); ri = c + .010; tube(b, np.stack([ri * np.cos(t), 0 * t + yb, zs + ri * 1.12 * np.sin(t)], 1), .0050, STOVE, 8, K("ia"))
    for q in (np.pi / 2, np.pi * .27, np.pi * .73): p0, p1 = A([ri * math.cos(q), yb, zs + ri * 1.12 * math.sin(q)]), A([(a + .003) * math.cos(q), yb, zs + (rs + .003) * math.sin(q)]); tube(b, [p0, p1], .0044, STOVE, 8, K("ra", q))
    lathe(b, [(0, 0), (.017, 0), (.017, .006), (.011, .011), (.006, .013), (0, .013)], (0, yd - .016, zs + rs + .036), -Y, 18, STOVE, K("ro"), closed=False)
    for z in (zg + .06, zs + .02): rod(b, (-a - .050, yd - .004, z - .026), (-a - .050, yd - .004, z + .026), .0095, STOVE, K("hg", z), 12); beam(b, (-a - .050, yd + .002, z), (-a - .018, yd - .006, z), .024, .008, STOVE, K("hl", z), up=Z, **bar)
    q = path(K("hd"), [(a + .030, yd - .012, zg + .175), (a + .030, yd - .040, zg + .176), (a + .034, yd - .052, zg + .158), (a + .036, yd - .052, zg + .098)], 0, 16); tube(b, q, np.interp(np.linspace(0, 1, 16), [0, .45, .6, .9, 1], [.0060, .0060, .0085, .0115, .0075]), IRON, 10, K("hh")); lathe(b, [(0, 0), (.016, 0), (.014, .005), (0, .006)], (a + .030, yd - .013, zg + .175), -Y, 16, STOVE, K("hr"), closed=False)
    beam(b, (-.105, YF - .008, .318), (.105, YF - .008, .318), .016, .040, STOVE, K("ash"), up=Z, **CI); [lathe(b, [(0, 0), (.0085, 0), (.0065, .010), (.0095, .016), (0, .020)], (x, YF - .016, .318), -Y, 12, STOVE, K("ak", x), closed=False) for x in (-.060, .060)]
    # fire room
    ym = (YF + YB) / 2; prism(b, [(-HX + .016, z0 + .004), (HX - .016, z0 + .004), (HX - .016, z1), (-HX + .016, z1)], (A([0, YB - .030, 0]), np.stack([X, Z, -Y], 1)), .014, OBRICK, K("fb"), grime=.95); [prism(b, ([(YF + CC + .02, z0 + .004), (YB - .046, z0 + .004), (YB - .046, z1), (YF + CC + .02, z1)])[::1], (A([s * (HX - .030), 0, 0]), np.stack([Y, Z, X], 1)), .012, OBRICK, K("fs", s), grime=.95) for s in (-1, 1)]
    beam(b, (-HX + .03, ym - .01, .338), (HX - .03, ym - .01, .338), YB - YF - .06, .012, STOVE, K("gr"), up=Z, **CI); g = np.random.default_rng(seed)
    for i in range(46): r = g.uniform(.014, .030); hot = g.random() < .62; blob(b, (g.uniform(-.165, .165), g.uniform(YF + .045, YB - .10), .352 + r * .5 + g.uniform(0, .022)), (r, r * .9, r * .75), EMBER if hot else STOVE, K("co", i), 1, .35)
    split_logs(b, (0, YF + .185, .385), .30, K("lg"), 3, .034)
    for i in range(17): x = g.uniform(-.135, .135); h = g.uniform(.10, .235) * (1 - .45 * (abs(x) / .135) ** 2); tongue(b, (x, YF + g.uniform(.055, .22), .392 + g.uniform(-.014, .010)), h, g.uniform(.014, .026) * (.6 + h * 2.2), K("fl", i))
    # flue
    fc = (0., YB - .125, 0.); zf = zt + .086; R = .093; lathe(b, [(0, zf - .002), (R + .028, zf - .002), (R + .030, zf + .008), (R + .016, zf + .018), (R + .006, zf + .024), (R + .003, zf + .13), (R + .010, zf + .134), (R + .010, zf + .160), (R - .004, zf + .164)], fc, n=36, mat=STOVE, seed=K("f0"), closed=False)
    lathe(b, [(R - .003, zf + .150), (R, zf + .150), (R, 2.93), (R - .003, 2.93)], fc, n=36, mat=FLUE, seed=K("f1"), closed=True, grime=.45)
    for z in (1.30, 1.78, 2.26, 2.74): lathe(b, [(R - .001, z - .016), (R + .006, z - .016), (R + .008, z - .010), (R + .0045, z), (R + .008, z + .010), (R + .006, z + .016), (R - .001, z + .016)], fc, n=36, mat=STOVE, seed=K("fc", z), closed=True, grime=.6)
    beam(b, (0, fc[1] + R, 1.78), (0, -.004, 1.78), .024, .007, IRON, K("wb"), up=X, **CI); beam(b, (0, -.004, 1.745), (0, -.004, 1.815), .050, .008, IRON, K("wp"), up=Y, **CI); [bolt(b, (0, -.008, z), -Y, .007, K("wn", z)) for z in (1.757, 1.803)]
    b.paint(lambda V, C: np.c_[C[:, :2], np.clip(C[:, 2] + .55 * np.exp(-np.maximum(V[:, 2] - 1.06, 0) / .16) * (V[:, 2] > 1.04), 0, 1), C[:, 3]])
    return res(b, [box_hull(-HX - .05, HX + .05, YF - .045, YB + .02, 0, .285), box_hull(-HX - .03, HX + .03, YF - .035, YB + .01, .285, zf), disc_hull(.10, zf, 2.93, 8, fc[:2])], pivot="on the floor at the wall face (y = 0), middle; the fire door looks to -Y (Unreal: +Y); the body stands 0.10 m off the wall", connections=[("flue", (*fc[:2], 2.93), (0, 0, 1)), ("fire", (0, YF + .12, .48), (0, -1, 0))], view=dict(az=-118, eye=1.45, fill=.86, lens=45), close=dict(at=(0, YF, .55), dist=1.05, az=-108, pitch=9), notes="Cast stove, 0.64 x 0.50 m, hob at 0.91 m, cut corners, arched glazed door with tracery, burning logs, copper flue of 0.19 m to 2.93 m for rooms with the 2.95 m ceiling. The fire is a still mesh with two glowing slots (M_BM_WoodFlame, M_BM_EmberGlow); put a flickering point light on the connection point \"fire\".")
from kit_base import BRICK as OBRICK
# ------------------------------------------------------------------ cupboard
SLATE = tint_instance(SLAB, "WorktopSlate", (.60, .52, .47)); core.TILE_M.setdefault(SLATE, TILE_M[SLAB])
def cupboard(seed):
    """1.24 x 0.52 m, worktop at 0.93 m: one wide drawer over two panelled doors, thick worn slate top."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); W, D, H = 1.20, .47, .875; hx = W / 2; f = -D - .02; G = P_DOOR; Q = dict(J_, r=.003)
    beam(b, (-hx + .02, f + .055, .040), (hx - .02, f + .055, .040), .022, .080, G, K("kick"), up=Z, **Q)
    for s in (-1, 1):
        beam(b, (s * (hx - .032), f + .022, .0), (s * (hx - .032), f + .022, H), .044, .064, G, K("st", s), up=X, **J_); beam(b, (s * (hx - .022), -.024, .0), (s * (hx - .022), -.024, H), .040, .044, G, K("sb", s), up=X, **J_)
        m = 4; ys = np.linspace(f + .044, -.044, m + 1); [beam(b, (s * (hx - .018), (p + q) / 2, .075), (s * (hx - .018), (p + q) / 2, H - .055), .016, q - p - .002, G, K("sd", s, i), up=Y, **Q) for i, (p, q) in enumerate(zip(ys[:-1], ys[1:]))]
        [beam(b, (s * (hx - .013), f + .042, z), (s * (hx - .013), -.042, z), .026, h, G, K("sr", s, z), up=Z, **Q) for z, h in ((.055, .070), (H - .034, .068))]
    zr = .655
    for i, (z, h) in enumerate(((.100, .052), (zr, .034), (H - .016, .032))): beam(b, (-hx + .062, f + .023, z), (hx - .062, f + .023, z), .042, h, G, K("r", i), up=Z, **J_)
    beam(b, (-hx + .03, -.010, .45), (hx - .03, -.010, .45), .012, .84, DARKT, K("bk"), up=Z, **Q); [beam(b, (-hx + .03, f / 2, z), (hx - .03, f / 2, z), D - .06, .016, DARKT, K("sh", z), up=Z, **Q) for z in (.120, .660)]
    x0, x1 = -hx + .066, hx - .066; z0, z1 = zr + .020, H - .035; yf = f + .010
    beam(b, (x0, yf, (z0 + z1) / 2), (x1, yf, (z0 + z1) / 2), .026, z1 - z0, G, K("dw"), up=Z, **dict(J_, r=.005)); beam(b, (x0 + .020, yf - .0135, (z0 + z1) / 2), (x1 - .020, yf - .0135, (z0 + z1) / 2), .006, z1 - z0 - .040, G, K("dp"), up=Z, **dict(Q, r=.002))
    for i, x in enumerate((-.255, .255)): cup_pull(b, (x, yf - .0165, (z0 + z1) / 2 - .012), K("cp", i), .092, .040, .030)
    zd0, zd1 = .128, zr - .019; wd = (x1 - x0) / 2 - .002; fr = .078
    for e, xa in ((-1, x0), (1, x0 + wd + .004)):
        for i, x in enumerate((xa + fr / 2, xa + wd - fr / 2)): beam(b, (x, yf, zd0), (x, yf, zd1), .026, fr, G, K("ds", e, i), up=X, **J_)
        for i, (z, h) in enumerate(((zd0 + .045, .090), (zd1 - fr / 2, fr))): beam(b, (xa + fr, yf, z), (xa + wd - fr, yf, z), .026, h, G, K("dr", e, i), up=Z, **J_)
        n = 3; w = (wd - 2 * fr) / n; [beam(b, (xa + fr + w * (k + .5), yf + .007, zd0 + .080), (xa + fr + w * (k + .5), yf + .007, zd1 - fr + .010), .012, w - .0025, G, K("pb", e, k), up=X, **Q) for k in range(n)]
        P = [(xa + fr, zd0 + .090), (xa + wd - fr, zd0 + .090), (xa + wd - fr, zd1 - fr), (xa + fr, zd1 - fr)]; [beam(b, (p[0], yf - .007, p[1]), (q[0], yf - .007, q[1]), .009, .009, G, K("be", e, k), up=Y, **dict(Q, chips=0.)) for k, (p, q) in enumerate(zip(P, P[1:] + P[:1]))]
        for z in (zd0 + .075, zd1 - .075): xh = x0 - .001 if e < 0 else x1 + .001; tube(b, [(xh, yf - .017, z - .028), (xh, yf - .017, z + .028)], .0052, BRASS, 10, K("hi", e, z))
    xk = x0 + wd + .002 - .032; lathe(b, [(0, 0), (.011, 0), (.007, .010), (.012, .020), (.010, .027), (0, .030)], (xk + .064, yf - .013, .45), -Y, 16, BRASS, K("kn"), closed=False); beam(b, (xk, yf - .0145, .435), (xk, yf - .0145, .475), .018, .003, BRASS, K("ky"), up=X, r=.001, step=.05, amp=0., grime=.4); tube(b, [(xk, yf - .014, .456), (xk, yf - .034, .456)], .0024, BRASS, 8, K("kb")); t = np.linspace(0, 2 * np.pi, 20)[:-1]; tube(b, np.stack([xk + 0 * t, yf - .041 + .009 * np.cos(t), .456 + .010 * np.sin(t)], 1), .0018, BRASS, 6, K("kr"), closed=True)
    x = np.linspace(-hx - .025, hx + .025, 27); g = np.random.default_rng(seed); yw = f - .030 + .004 * noise3(np.stack([x * 6, 0 * x, 0 * x], 1), 5) + .002 * g.normal(0, 1, 27); slab(b, [(p, q) for p, q in zip(x, yw)] + [(hx + .025, 0), (-hx - .025, 0)], (A([0, 0, H + .045]), UPW), .045, SLATE, K("top"), .007)
    return res(b, [box_hull(-hx, hx, f, 0, 0, H), box_hull(-hx - .025, hx + .025, f - .035, 0, H, H + .045)], pivot=WALLP, view=dict(az=-118, eye=1.35, fill=.84, lens=45), close=dict(at=(0, f, .66), dist=.95, az=-112, pitch=13), notes="Kitchen cupboard, 1.25 x 0.52 m, worktop at 0.92 m: sea-green paint worn to the timber, one wide drawer with two brass cup pulls, two doors with key and knob, worn stone top. Closed and fixed.")
# ------------------------------------------------------------------ shelves
def shelf(seed, L=1.30, D=.255, hooks=False):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); n = 23; x = np.linspace(-L / 2, L / 2, n); g = np.random.default_rng(seed); yw = -D + .004 * noise3(np.stack([x * 5, 0 * x, 0 * x], 1), 7) + .0018 * g.normal(0, 1, n); slab(b, list(zip(x, yw)) + [(L / 2 - .004, -.003), (-L / 2 + .003, -.003)], (A([0, 0, 0]), UPW), .036, DARKT, K("bd"), .006, grime=.5)
    xb = [-L / 2 + .17, L / 2 - .17] if L < 1.5 else [-L / 2 + .17, 0, L / 2 - .17]
    for i, xx in enumerate(xb): wall_bracket(b, xx, 0, -.036, D - .035, .235, K("br", i), IRON, .028)
    return res(b, [box_hull(-L / 2, L / 2, -D - .005, 0, -.036, 0)] + [box_hull(q - .016, q + .016, -D + .05, 0, -.27, -.036) for q in xb], pivot="on the wall face (y = 0), top of the board, middle of its length; the room is at -Y (Unreal: +Y)", view=dict(az=-122, eye=.35, fill=.80, lens=60, ground=False, refs=False), close=dict(at=(-L / 2 + .17, -.12, -.06), dist=.75, az=-138, pitch=2), notes=f"Shelf of one thick dark board, {L:g} x {D:g} m, with a hand-worked front edge, on forged iron brackets. z = 0 is the top of the board: things stand on it without any offset.")
ROWS = [(281, "KitchenStove_ArchedFireDoor", stove), (284, "KitchenCupboard_SeaGreenStoneTop", cupboard), (298, "KitchenShelf_DarkBoard1m3", shelf), (298, "KitchenShelf_DarkBoard0m75", lambda s: shelf(s, .75, .235))]
