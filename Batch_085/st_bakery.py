"""Bakery of the street picture: painted timber front with an open serving counter, brick oven with a fire in it, shelves, floury loaves, towel, sagging awning."""
from ak_shop import *
from ak_shop import skin, ring, glazed, stall, fascia, cornice, T, W, pot, done, knob
from ak_fittings import lathe, rod, sweep
from orra_core import tube, prism, block, blob, key_seed, noise3, fbm, sstep, ramp, mix, col, finish, warp, register_material, box_hull, inset_poly, rect, split_len, poly_area, rot
from orra_rooms import bricks, BRICK as OVENB
from orra_market import CRUST
from np_base import EMBER, PBuf
from town_stone import P_TEAL, TOWN, BLACK
from st_loaf import country_loaf
import orra_core as core
nrm_ = lambda v: v / (np.linalg.norm(v) + 1e-12)
CAT = "Shops and signage"; V3 = lambda *a: np.array(a, float); Z3 = V3(0, 0, 1); CANVAS = "M_BM_SailCanvas"
def tex_floured(out, n=1024):
    """Dark sourdough crust with rings of flour from the proving basket, 0.45 m; rings run along V."""
    lo, mid, hi, fine = fbm(n, 4, 4, 5, 8541), fbm(n, 16, 16, 5, 8542), fbm(n, 60, 60, 4, 8543), fbm(n, 220, 220, 2, 8544); u = np.arange(n)[None] / n; wob = .5 + .5 * np.sin(2 * math.pi * (u * 9 + lo * .60 + mid * .16)); fl = np.clip(.75 * sstep(.30, 1., wob) * sstep(-.30, .45, lo + .7 * hi) + .45 * sstep(.0, .5, mid + .5 * hi), 0, 1)
    t = np.clip(.45 + .32 * lo + .24 * mid + .10 * hi, 0, 1); rgb = ramp(t, [(0, (.170, .078, .032)), (.4, (.345, .175, .072)), (.75, (.520, .305, .135)), (1, (.655, .440, .225))]); rgb = mix(rgb, col(.815, .765, .660), fl * .60) * (1 + .06 * fine)[..., None]
    finish(out, "FlouredCrust", .45, rgb, mid * 1.6 + hi * .9 + fine * .3 + fl * .5, .66 + .22 * fl, ao_px=(2, 6))
def tex_towel(out, n=1024):
    """Linen kitchen towel, 0.60 m: three blue stripes across the weave near U = 0.12."""
    v, u = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij"); w = np.sin(2 * math.pi * 150 * u) * .5 + np.sin(2 * math.pi * 150 * v) * .5; lo, fine = fbm(n, 5, 5, 5, 8551), fbm(n, 200, 200, 2, 8552); st = sum(sstep(h_, h_ * .75, np.abs(u - c)) for c, h_ in ((.085, .011), (.120, .005), (.155, .011)))
    rgb = ramp(np.clip(.6 + .3 * lo + .12 * w, 0, 1), [(0, (.500, .470, .410)), (1, (.760, .730, .660))]); rgb = mix(rgb, col(.115, .165, .275), np.clip(st, 0, 1) * (.82 + .1 * w)) * (1 + .05 * fine)[..., None]; finish(out, "StripedTowel", .60, rgb, .25 * w + .15 * fine, .88 + .04 * lo, ao_px=(2, 4))
FLOURED = register_material("M_BM_FlouredCrust", .45, tex_floured); TOWEL = register_material("M_BM_StripedTowel", .60, tex_towel)
def big_loaf(b, c, L, Wd, H, seed, yaw=0., cuts=2, tilt=0., n=30, m=20, mat=FLOURED):
    """Heavy country loaf: flat foot, high crown, long scores with raised ears."""
    g = np.random.default_rng(seed); u = np.linspace(-1, 1, n); th = np.arange(m) * 2 * np.pi / m; pr = np.maximum(np.sqrt(np.clip(1 - np.abs(u) ** 2.3, 0, 1)), .03)[:, None]; uu, tt = np.meshgrid(u, th, indexing="ij"); x = uu * L / 2; y = np.cos(tt) * Wd / 2 * pr; z = np.sin(tt) * H * pr; z = np.where(z < 0, z * .22, z * .92); a = g.uniform(-.35, .35); d = 0
    for k in range(cuts): s = (x * math.sin(a) + y * math.cos(a)) - (k - (cuts - 1) / 2) * Wd * .30; f = (z > .2 * H) * np.clip(1 - (np.abs(uu) / .72) ** 4, 0, 1); d = d - .016 * np.exp(-(s / .014) ** 2) * f + .011 * np.exp(-((s - .026) / .012) ** 2) * f
    P = np.stack([x, y, z + d], -1); P = P * (1 + .040 * noise3(P.reshape(-1, 3) * 9, seed % 991).reshape(n, m))[..., None]; P[..., 2] -= P[..., 2].min(); R = rot("z", yaw) @ rot("x", tilt); V = P.reshape(-1, 3) @ R.T + np.asarray(c, float); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], j[:-1], j[1:], I[1:]], -1).reshape(-1, 4); s_ = np.linspace(0, L, n); q = lambda i, k: np.stack([s_[i], k * math.pi * Wd / m], -1); ii, kk = [e.ravel() for e in np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")]; U = np.stack([q(ii, kk), q(ii, kk + 1), q(ii + 1, kk + 1), q(ii + 1, kk)], 1) / TILE_M[mat] + g.random(2)
    C = np.tile([0., 0., .15, g.random()], (n * m, 1)); C[:, 2] = np.clip(.10 + .5 * (P.reshape(-1, 3)[:, 2] < .02), 0, 1); b.add(V, F, U, C, mat); caps = [(I[0, 0], I[0, k + 1], I[0, k]) for k in range(1, m - 1)] + [(I[-1, 0], I[-1, k], I[-1, k + 1]) for k in range(1, m - 1)]; caps = np.array(caps); b.add(V, caps, P.reshape(-1, 3)[caps][..., 1:] / TILE_M[mat], C, mat); return b
def small_loaf(b, c, seed, yaw=0., k=1.): return big_loaf(b, c, .30 * k, .17 * k, .115 * k, seed, yaw, 1, 0., 18, 12)

LW, HO, FLO = 5.60, 3.25, .02                                                       # width and height of the opening in the wall, floor level inside
XA, XB = 1.36, 4.20                                                                 # serving counter between these posts
OX, OY, OZ, HW = 0., 0., 1.10, .86                                                  # oven in its own axes: middle of the mouth, brick face, hearth height, half width of the breast
OF, OC = .35, 1.31                                                                  # its place: brick face at x = 0.35 looking along the counter (+X), middle at y = 1.31
TURN = rot("z", math.pi / 2)                                                        # own axes -> room
def slab_(b, x0, x1, y0, y1, z0, z1, mat, seed, **k): return bx(b, FR, x0, x1, z0, z1, -y1, -y0, mat, seed, r=0, **k)
def oven(b, s):
    """Brick breast with the mouth of the oven: two rings of bricks, stone hearth, lit vault behind it, wood store below."""
    a, zs, rise, dp = .47, OZ + .10, .42, .86; x0, x1 = OX - HW, OX + HW; Rr = (a * a + rise * rise) / (2 * rise); cz = zs + rise - Rr; a0 = math.asin(min(1, a / Rr)); r1, r2, r3 = Rr, Rr + .195, Rr + .40; wa, wh = .42, .62
    def keep(u0, u1, v0, v1):
        x, z = x0 + (u0 + u1) / 2 - OX, FLO + (v0 + v1) / 2; q = math.hypot(x, z - cz); t = abs(math.atan2(x, z - cz))
        if q < r3 - .03 and t < a0 + .02 and z > cz: return False
        if abs(x) < a - .02 and OZ - .14 < z < zs + .02: return False
        if abs(x) < .79 and OZ - .135 < z < OZ: return False
        return not (abs(x) < wa and z < FLO + wh + .02)
    bricks(b, (x0, OY, FLO), (1, 0, 0), (0, 0, 1), x1 - x0, 2.95, s("face"), keep, depth=.11, mat=OVENB); [bricks(b, (x, y, FLO), e, (0, 0, 1), .60, 2.95, s("side", x), None, depth=.11, mat=OVENB) for x, y, e in ((x0, OY + .60, (0, -1, 0)), (x1, OY, (0, 1, 0)))]
    for ri, ro, pr, n in ((r1, r2 - .006, .020, int(round(2 * a0 * r1 / .072))), (r2 + .004, r3 - .006, .032, int(round(2 * a0 * r2 / .074)))):
        for k in range(n):
            t0, t1 = -a0 + 2 * a0 * k / n + .004 / ri, -a0 + 2 * a0 * (k + 1) / n - .004 / ri; q = np.array([(OX + r * math.sin(t), cz + r * math.cos(t)) for r, t in ((ri, t1), (ri, t0), (ro, t0), (ro, t1))]); prism(b, q if poly_area(q) > 0 else q[::-1], (V3(0, OY - pr, 0), FR[1]), .22, OVENB, s("ring", ri, k), grime=.55 + .3 * (abs(t0) < .5))
    for e in (-1, 1):                                                                # jamb bricks below the springing
        for k in range(2): h = (zs - OZ) / 2; bx(b, FR, *sorted((OX + e * (a - .002), OX + e * (a + .20))), OZ + k * h + .004, OZ + (k + 1) * h - .003, -OY - .12, -OY + .012, OVENB, s("jb", e, k), r=.003, grime=.7)
    xs = np.linspace(-.80, .80, 4); [block(b, (xs[i + 1] - xs[i] - .006, .62, .13), (OX + (xs[i] + xs[i + 1]) / 2, OY + .08, OZ - .066), mat=TOWN, seed=s("he", i), r=.018, step=(.12, .12, .06), amp=.004, chips=.012, grime=.7) for i in range(3)]; slab_(b, OX - a - .3, OX + a + .3, OY + .20, OY + dp, OZ - .12, OZ - .012, OVENB, 5, grime=.9)
    nu, nv = 25, 15; ang = np.linspace(-math.pi / 2, math.pi / 2, nu); dz = np.linspace(0, 1, nv)                                     # vault: wider than the mouth, closes to the back
    G = np.stack([np.stack([OX + (a + .20 * min(1, 3 * t)) * math.sqrt(max(1 - t ** 3.2, .0004)) * np.sin(ang), np.full(nu, OY + .10 + dp * t), OZ - .01 + (zs + rise - OZ + .02) * math.sqrt(max(1 - t ** 3.2, .0004)) * np.cos(ang) ** .75], -1) for t in dz], 1); I = np.arange(nu * nv).reshape(nu, nv); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); Vv = G.reshape(-1, 3); q = Vv[F]; nn = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); inw = V3(OX, OY + .6, OZ + .1) - q.mean(1); F = np.where((nn * inw).sum(1)[:, None] < 0, F[:, ::-1], F)
    uv = np.stack([np.tile(np.linspace(0, 1.9, nu)[:, None], (1, nv)), np.tile(dz[None] * dp, (nu, 1))], -1).reshape(-1, 2) / TILE_M[OVENB]; b.add(Vv, F, uv[F], [0, 0, .5, .5], OVENB)
    cx, cy, cz_ = a + .27, (OY + .125, OY + .10 + dp + .03), (OZ - .16, zs + rise + .10)                                             # brick casing round the vault, open towards the mouth
    for q in ([(-cx, 1, 0), (cx, 1, 0), (cx, 1, 1), (-cx, 1, 1)], [(-cx, 0, 0), (-cx, 1, 0), (-cx, 1, 1), (-cx, 0, 1)], [(cx, 1, 0), (cx, 0, 0), (cx, 0, 1), (cx, 1, 1)], [(-cx, 0, 1), (-cx, 1, 1), (cx, 1, 1), (cx, 0, 1)], [(-cx, 1, 0), (-cx, 0, 0), (cx, 0, 0), (cx, 1, 0)]):
        Q = np.array([(OX + x, cy[j], cz_[k]) for x, j, k in q]); n = np.cross(Q[1] - Q[0], Q[2] - Q[0]); f = np.array([[0, 1, 2, 3]]); f = f if n @ (Q.mean(0) - V3(OX, np.mean(cy), np.mean(cz_))) > 0 else f[:, ::-1]; e1 = nrm_(Q[1] - Q[0]); e2 = nrm_(np.cross(n, Q[1] - Q[0])); b.add(Q, f, (np.stack([(Q - Q[0]) @ e1, (Q - Q[0]) @ e2], 1) / TILE_M[OVENB])[f], [0, 0, .6, .5], OVENB)
    g = np.random.default_rng(s("fire"))                                             # embers and flames towards the back left, bread space in front
    for k in range(64): x, y = OX + g.normal(-.06, .18), OY + .42 + abs(g.normal(.14, .16)); r = g.uniform(.022, .050); blob(b, (np.clip(x, OX - .46, OX + .44), min(y, OY + .80), OZ + r * .45), (r * 1.3, r, r * .75), EMBER if g.random() < .70 else IRON, s("em", k), 0, .4)
    for k in range(5): x = OX - .36 + .15 * k; q = V3(x, OY + .46 + .05 * (k % 2), OZ + .055 + .05 * (k % 2)); rod(b, q, q + V3(.24 + .1 * (k % 3), .22 * (-1) ** k, .06), .036, TIMBER, s("log", k), 9, grime=1.)
    for k in range(15):
        c = V3(OX + g.uniform(-.38, .30), OY + g.uniform(.46, .74), OZ + .03); h = g.uniform(.14, .33) * (1 - .45 * abs(c[0] - OX + .08) / .4); lean = g.uniform(-.05, .05); t = np.linspace(0, 1, 7); P = c + np.stack([lean * t ** 1.5 + .020 * np.sin(t * 6 + k), 0 * t, h * t], 1); tube(b, P, h * np.array([.10, .165, .17, .135, .085, .040, .004]), GLOW, 7, s("fl", k))
    bx(b, FR, OX - wa, OX + wa, FLO, FLO + wh, -OY - .75, -OY - .70, OVENB, 5, r=0, grime=1.)                                                           # wood store
    for e in (-1, 1): bx(b, FR, *sorted((OX + e * wa, OX + e * (wa + .06))), FLO, FLO + wh + .02, -OY - .75, -OY - .10, OVENB, 6, r=0, grime=1.)
    bx(b, FR, OX - wa - .06, OX + wa + .06, FLO + wh, FLO + wh + .08, -OY - .75, -OY + .012, IRON, 7, r=.003, grime=.9)
    y = [(OX - wa + .075 + .13 * i + (.065 if j % 2 else 0), FLO + .065 + .112 * j) for j in range(4) for i in range(6 - j % 2)]; [rod(b, (x, OY + .10 + g.uniform(-.03, .03), z), (x, OY + .62, z), g.uniform(.050, .062), TIMBER, s("w", i), 9, grime=.6) for i, (x, z) in enumerate(y) if g.random() < .93]
    rod(b, (OX - .72, OY - .035, 2.12), (OX + .72, OY - .035, 2.12), .009, IRON, 9, 8); [rod(b, (OX + x, OY + .02, 2.12), (OX + x, OY - .045, 2.12), .009, IRON, 9, 8) for x in (-.66, 0, .66)]
def shelves(b, s, x0, x1, y, zs, dep=.30, kinds=()):
    """Timber rack with crocks and loaves."""
    g = np.random.default_rng(s("sh", x0)); [T(b, x - .022, x + .022, FLO, zs[-1] + .30, -y - .0, -y + dep, TIMBER, s("st", x), "v", r=.004) for x in (x0, x1)]
    for j, z in enumerate(zs):
        T(b, x0 + .022, x1 - .022, z - .026, z, -y, -y + dep, TIMBER, s("bd", x0, z), "u", r=.004); x = x0 + .13; kind = kinds[j]
        while x < x1 - .11:
            c = V3(x, y - dep * .52, z)
            if kind == "loaf": small_loaf(b, c, s("lo", j, x), g.uniform(-.3, .3) + 1.35, g.uniform(.92, 1.08)); x += g.uniform(.20, .24)
            elif kind == "crock": r = g.uniform(.070, .092); pot(b, c, r * g.uniform(2.1, 2.7), r, CREAM if g.random() < .8 else GLAZE, s("cr", j, x), "crock" if g.random() < .6 else "lidded", 16); x += 2 * r + g.uniform(.02, .06)
            else: r = g.uniform(.085, .105); pot(b, c, r * .85, r, CREAM, s("bo", j, x), "bowl", 18); pot(b, c + Z3 * .030, r * .85, r, CREAM, s("bo2", j, x), "bowl", 18); x += 2 * r + g.uniform(.02, .05)
def front(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed)
    xs = np.r_[0, np.cumsum(split_len(LW, .8, 1.3, g))]; [bx(b, FR, a + .003, c - .003, -.42, .20 + g.uniform(-.004, .004), -.28, .055 + g.uniform(-.006, .006), TOWN, s("pl", a), hewn=True, step=.3, r=.022, amp=.006, chips=.02, moss=.3, wet=.15, grime=.65) for a, c in zip(xs[:-1], xs[1:])]
    for k, (a, c) in enumerate(((.0, .20), (XA - .14, XA), (XB, XB + .14), (LW - .20, LW))):         # posts and corner pilasters
        T(b, a, c, .20, 2.70, -.10, .045, P_TEAL, s("po", k), "v", r=.007); e = .018; T(b, a - e * (a > .01), c + e * (c < LW - .01), .20, .44, .0, .068, P_TEAL, s("pb", k), "v", r=.008); T(b, a - e * (a > .01), c + e * (c < LW - .01), 2.58, 2.67, .0, .075, P_TEAL, s("pc", k), "u", r=.010); mould(b, FR, a + .035, c - .035, .56, 2.50, .047, P_TEAL, s("pm", k), .011)
    fascia(b, .0, LW, 2.69, 3.13, s("fa"), P_TEAL, P_TEAL, .012, .19, cons=False, lead=None); T(b, -.04, LW + .04, 3.205, 3.243, -.12, .235, TIMBER, s("ld"), "u", r=.008, grime=.6); T(b, 0, LW, 2.54, 2.70, -.16, -.02, TIMBER, s("li"), "u", r=.006)
    for k, (a, c, n) in enumerate(((.20, XA - .14, 1), (XA, XB, 3), (XB + .14, LW - .20, 1))): stall(b, FR, a, c, .20, 1.02, P_TEAL, s("sr", k), n, w=.028, st=.085); bx(b, FR, a, c, .20, 1.02, -.060, -.024, TIMBER, 5, r=0, grime=.9)
    T(b, XA + .003, XB - .003, 1.022, 1.078, -.62, .155, TIMBER, s("ct"), "u", r=.010, step=.35, grime=.45); [T(b, a, c, 1.022, 1.062, -.14, .085, TIMBER, s("sl", a), "u", r=.007) for a, c in ((.18, XA - .12), (XB + .12, LW - .18))]
    for k, (a, c) in enumerate(((.20, XA - .14), (XB + .14, LW - .20))):                             # fixed lights with 2 x 4 panes, two display boards behind each
        glazed(b, b, FR, a, c, 1.063, 2.69, P_TEAL, s("gl", k), 2, (.25, .5, .75), .060, .070, .060, .046, .024, -.018)
        for j, z in enumerate((1.063, 1.45, 1.86, 2.27)):
            T(b, a - .05, c + .05, z - .022, z, -.52, -.139, TIMBER, s("db", k, j), "u", r=.004); x = a + .16
            while x < c - .10: small_loaf(b, (x, .33, z + (0 if j else .0)), s("dl", k, j, x), 1.45 + g.uniform(-.25, .25), g.uniform(.95, 1.15)); x += g.uniform(.21, .26)
        [T(b, x - .018, x + .018, 1.02, 2.64, -.52, -.47, TIMBER, s("du", x), "v", r=.003) for x in (a - .03, c + .03)]
    X0, X1, Y0, YB, ZC = -.18, LW + .18, .12, 3.12, 3.21; Y1 = YB + .08; slab_(b, X0, X1, Y0 - .10, Y1, FLO - .07, FLO - .025, TIMBER, 4, grime=.9); ys = np.r_[.02, .02 + np.cumsum(split_len(Y1 - .02, .16, .22, g))]                                       # room behind the front
    for a, c in zip(ys[:-1], ys[1:]): T(b, X0, X1, FLO - .024, FLO, -c + .002, -a - .002, TIMBER, s("fb", a), "u", r=.003, step=1.2)
    slab_(b, X0, X1, YB, YB + .08, FLO - .02, ZC, PLASTER, 5, grime=.55); [slab_(b, a, c, Y0, Y1, FLO - .02, ZC, PLASTER, 6, grime=.5) for a, c in ((X0 - .05, X0), (X1, X1 + .05))]; slab_(b, X0, X1, -.0, Y1, ZC - .03, ZC + .02, TIMBER, 7, grime=.8)
    [slab_(b, x - .06, x + .06, .02, YB, ZC - .17, ZC - .03, TIMBER, s("bm", x), grain="w", grime=.6) for x in np.linspace(.35, LW - .35, 6)]
    q = PBuf(); oven(q, s); b.merge(q.xform(TURN, V3(OF, OC, 0))); q = PBuf(); shelves(q, s, -.155, .155, .0, (.62, .98, 1.32, 1.66, 2.00, 2.34), .24, ("crock", "crock", "crock", "crock", "crock", "crock")); b.merge(q.xform(TURN, V3(1.30, .32, 0)))          # narrow rack at the post
    shelves(b, s, 1.42, 3.40, YB - .01, (.62, .98, 1.32, 1.66, 2.00, 2.36), .30, ("loaf", "bowl", "loaf", "crock", "crock", "bowl")); shelves(b, s, 3.62, X1 - .10, YB - .01, (.62, .98, 1.32, 1.66, 2.00, 2.36), .30, ("crock", "loaf", "bowl", "loaf", "crock", "crock"))
    T(b, 1.95, 3.85, .86, .92, -2.32, -1.62, TIMBER, s("tt"), "u", r=.010, step=.35, grime=.3); [T(b, x - .04, x + .04, FLO, .86, -y - .04, -y + .04, TIMBER, s("tl", x, y), "v", r=.006) for x in (2.05, 3.75) for y in (1.72, 2.22)]; [T(b, 2.05, 3.75, .74, .86, -y - .018, -y + .018, TIMBER, s("ta", y), "u", r=.004) for y in (1.72, 2.22)]          # kneading table with loaves that wait
    for k in range(7): small_loaf(b, (2.15 + .24 * k, 1.92 + .12 * (-1) ** k, .92), s("tk", k), g.uniform(-.5, .5) + 1.2, g.uniform(.95, 1.1))
    for x, y in ((2.15, 1.35), (4.30, 1.25)): c = V3(x, y, 2.05); rod(b, c + Z3 * .16, V3(x, y, ZC - .03), .006, BRASS, 5, 6); lathe(b, [(.0, .17), (.030, .165), (.036, .13), (.150, .035), (.158, .0), (.150, .004), (.034, .122), (0, .13)][::-1], c, Z3, 22, BRASS, 6); lathe(b, [(0, -.055), (.030, -.045), (.042, -.010), (.032, .035), (.0, .060)], c + Z3 * .02, Z3, 14, GLOW, 7); rod(b, c + Z3 * .062, c + Z3 * .150, .015, BRASS, 5, 10)
    p0, p1 = V3(OF + .34, OC + .86, FLO), V3(OF + .045, OC + .80, 2.03); rod(b, p0, p0 + (p1 - p0) * .80, .015, TIMBER, s("pe"), 9); u = (p1 - p0) / np.linalg.norm(p1 - p0); sd = np.cross(u, (1, 0, 0)); sd /= np.linalg.norm(sd); f = (p0 + (p1 - p0) * .80, np.stack([sd, u, np.cross(sd, u)], 1)); t = np.linspace(0, 2 * math.pi, 22, endpoint=False); prism(b, [(.14 * math.cos(q), .20 + .22 * math.sin(q)) for q in t], (f[0], f[1]), .010, TIMBER, 7)          # peel leaning on the breast
    ctx.hulls += [box_hull(0, LW, -.05, .30, -.42, 1.02), box_hull(XA, XB, -.155, .62, .95, 1.08), box_hull(0, LW, -.10, .16, 2.69, 3.24), box_hull(X0, X1, .02, Y1, -.10, FLO), box_hull(X0, OF, OC - HW, OC + HW, FLO, 2.97), box_hull(X0, X1, YB - .30, Y1, FLO, ZC), box_hull(1.30, 1.54, .16, .48, FLO, 2.64), box_hull(1.95, 3.85, 1.62, 2.32, FLO, .92)] + [box_hull(a, c, -.05, .10, .2, 2.70) for a, c in ((.0, XA), (XB, LW))]
    return done(ctx, module=(LW, 0., HO), pivot="left end of the 5.60 m wall opening on the wall face (front faces -Y), z = 0 = shop floor; the street side stands 0.18 m lower", connections=[("opening_left", (0, 0, 0), (-1, 0, 0)), ("opening_right", (LW, 0, 0), (1, 0, 0)), ("counter", ((XA + XB) / 2, -.155, 1.08), (0, -1, 0)), ("awning", (LW / 2, 0, 2.76), (0, -1, 0))], view=dict(az=-68, ground_z=-.18, eye=1.6, lens=34, fill=1.0, ring=False), close=dict(at=(1.9, .8, 1.40), az=-38, pitch=3, dist=3.0),
        notes="Whole bakery front for the 5.60 x 3.25 m opening of ORRA-1063_BakeryHouse_StoneBrick: stone footing, teal pilasters, panelled counter front, open serving counter 2.84 m wide, two fixed lights with 2 x 4 panes and loaves on boards, blank fascia with a timber ledge, and the room behind it (3.1 m deep) with floor, ceiling beams, shelves, a kneading table, two lamps and, on the end wall, a brick oven with embers and flames that looks along the counter, so that it is seen from the street at a slant. The customers stay outside: there is no door in this front. Ember and lamp material glow; put a warm point light at (0.10, 1.31, 1.35) in the oven (flickering) and at both lamps (2.15, 1.35, 2.0), (4.30, 1.25, 2.0). See-through panes: " + SEE + ".")
def loaves(seed):
    b = Buf(); g = np.random.default_rng(seed); L_ = ((0, .02, .44, .31, .180, .35, 0), (.47, -.02, .49, .34, .195, -.22, 1), (.92, .06, .41, .30, .175, .70, 0), (1.36, -.01, .52, .35, .205, .10, 1), (.70, .33, .40, .29, .165, 2.7, 0))
    for i, (x, y, L, w, h, yaw, c) in enumerate(L_): country_loaf(b, (x, y, 0), L, w, h, key_seed(seed, i), yaw, c)
    return dict(buf=b, hulls=[box_hull(-.24, 1.56, -.18, .46, 0, .18)], pivot="under the first loaf on the counter; the row runs along +X", view=dict(ground_z=0., az=-70, eye=.62, lens=50, fill=1.02, refs=False), close=dict(at=(.45, 0, .09), az=-70, pitch=34, dist=.95), notes="Five heavy country loaves with flour rings and open scores, laid as a row for the serving counter of ORRA-1063_BakeryFront_TealOven: place at (1.72, 0.10, 1.08) of the front.")
def towel(seed):
    b = Buf(); nu, nv = 20, 44; w = .42; s_ = np.linspace(0, .80, nv); g = np.random.default_rng(seed); G = np.zeros((nu, nv, 3)); y0 = .155; top = .22                                         # lies on the counter, then hangs over the edge
    for i, u in enumerate(np.linspace(-.5, .5, nu)):
        for j, q in enumerate(s_):
            if q < top: y, z = (top - q), .004 + .003 * math.sin(u * 17 + q * 20) + .003
            elif q < top + .03: a = (q - top) / .03 * math.pi / 2; y, z = -.019 * math.sin(a), .007 - .019 * (1 - math.cos(a))
            else: d = q - top - .03; y, z = -.019 - .004 - .020 * (1 + math.sin(u * 15 + .6)) * min(1, d * 4) - .008 * math.sin(u * 31 + 2) * min(1, d * 3), -.012 - d
            G[i, j] = (u * w * (1 - .10 * max(0, q - top)) + .012 * math.sin(q * 7) * (q > top) + .03 * u * (q > top) * (q - top), -y0 + y, z)
    uv = np.stack(np.meshgrid(np.linspace(0, w, nu), .80 - s_ + .0, indexing="ij"), -1)[..., ::-1]; skin(b, G[:, ::-1], TOWEL, 5, .0028, .3, shade=.55, uv=uv[:, ::-1])
    return dict(buf=b, hulls=[], pivot="middle of the towel on the counter top; the street edge of the counter lies at y = -0.155", view=dict(ground_z=-.75, az=-60, eye=.6, lens=50, fill=1.05, refs=False), close=dict(at=(0, -.17, -.25), az=-60, pitch=8, dist=.95), notes="Linen kitchen towel with three blue stripes, thrown over the edge of the counter. Place at (2.45, 0, 1.08) of ORRA-1063_BakeryFront_TealOven.")
AW, AR, AD = 4.70, 1.40, .62                                                          # awning: width, reach, drop
def awning(seed):
    """Origin: middle of the awning on the wall face at the height of the roller."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); a = AW / 2; F = V3(0, -AR, -AD); ph = g.uniform(0, 6.28, 8)
    rod(b, (-a - .03, -.105, 0), (a + .03, -.105, 0), .034, TIMBER, 5, 14); [bx(b, FR, x - .02, x + .02, -.055, .055, 0, .115, IRON, 5, "w", r=.003) for x in (-a - .045, -a / 3, a / 3, a + .045)]; rod(b, F + (-a - .05, 0, 0), F + (a + .05, 0, 0), .017, IRON, 6, 12); [lathe(b, [(0, 0), (.024, 0), (.028, .012), (.020, .030), (0, .036)], F + (e * (a + .05), 0, 0), (e, 0, 0), 12, IRON, 6) for e in (-1, 1)]
    for e in (-1, 1):
        x = e * (a + .022); q = V3(x, -.035, -.98); rod(b, q, F + (x, 0, 0), .0125, IRON, 7, 10); bx(b, FR, x - .024, x + .024, -1.10, -.86, 0, .034, IRON, 7, "v", r=.003); rod(b, V3(x, -.05, -.02), F + (x, .0, .0), .008, IRON, 8, 8); m = q + (F + V3(x, 0, 0) - q) * .52; rod(b, V3(x, -.035, -.34), m, .008, IRON, 8, 8)
    nx, nv = 95, 25; X_ = np.linspace(-a, a, nx); v = np.linspace(0, 1, nv); y0, z0, y1, z1 = -.110, .034, F[1] - .018, F[2] + .019; P = np.zeros((nx, nv, 3))
    for i, x in enumerate(X_):
        e = min(a - abs(x), 1.); m = np.sin(v * np.pi); sag = (.075 + .055 * (1 - math.exp(-e / .5)) + .018 * math.sin(x * 2.3 + ph[0])) * m ** .85; fold = (.011 * math.sin(x * 6.1 + ph[1]) + .008 * math.sin(x * 11.3 + ph[2]) + .006 * math.sin(x * 19 + ph[3])); P[i] = np.c_[np.full(nv, x) - np.sign(x) * .030 * m * math.exp(-e / .25), y0 + (y1 - y0) * v, z0 + (z1 - z0) * v - sag + fold * m ** .6 * (.35 + .75 * v)]
    def cloth(P, k, up): n = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]); skin(b, P if n @ V3(*up) > 0 else P[::-1], CANVAS, s(k) % 999, .0034, .62, shade=.5, swap=True, moss=.04)
    cloth(P, "cl", (0, -.3, 1)); E = P[:, -1] - V3(0, .002, .002); W_ = np.linspace(0, 1, 11); hh = .235 + .022 * np.sin(X_ * 1.9 + ph[4]) + .012 * np.sin(X_ * 5.3 + ph[5]); amp = .022 * np.sin(X_ * 5.7 + ph[6]) + .014 * np.sin(X_ * 13.1 + ph[7]) + .007 * np.sin(X_ * 27)
    G = np.stack([E + np.stack([0 * X_, -.004 - amp * w ** 1.2 * .9 - .010 * w, -hh * w + .004], 1) for w in W_], 1); cloth(G, "va", (0, -1, 0)); tube(b, G[:, -1], .0050, CANVAS, 6, 5, grime=.8)
    for e in (-1, 1):                                                                 # short side pieces, as in the picture
        i = 0 if e < 0 else -1; k = np.arange(8, nv); top = P[i][k]; dpt = .235 * ((v[k] - v[8]) / (1 - v[8])) ** .8; S_ = np.stack([top + np.stack([e * (.003 + .010 * np.sin(v[k] * 14 + e) * w), 0 * k, -dpt * w - .003], 1) for w in np.linspace(0, 1, 7)], 1); cloth(S_, f"sd{e}", (e, 0, 0))
    ctx.hulls.append([(x, y, z) for x in (-a, a) for y, z in ((-.02, .05), (-.02, -.05), (F[1] - .02, F[2] + .03), (F[1] - .02, F[2] - .06))])
    return done(ctx, module=None, pivot="middle of the awning on the wall face at the height of the roller", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-58, ground_z=-2.78, eye=1.55, fill=1.05, ring=False), close=dict(at=(1.6, -1.2, -.4), az=-50, pitch=4, dist=2.2), notes="Old cream canvas awning, 4.70 m wide, reach 1.40 m: the cloth sags between its bars, short side pieces, plain valance, two iron arms with stays. Place at (2.80, 0, 2.76) of ORRA-1063_BakeryFront_TealOven. Lower edge of the valance 1.90 m above the shop floor; where the pavement lies 0.18 m lower a figure of 2.05 m passes under it.")
ROWS = ((1063, "BakeryFront_TealOven", front), (1073, "BakeryAwning_SaggingCanvas", awning), (1288, "BakeryLoaves_FlouredRow", loaves), (1284, "BakeryTowel_BlueStripes", towel))
