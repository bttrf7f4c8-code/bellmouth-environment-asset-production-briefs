"""Things around the garden path: the heavy gate with its ring latch, the rough stone pier it hangs on, the worn table, a slat chair, a two-faced clock on a scroll bracket and a mossy boulder for the stream."""
from np_base import *
import orra_core as core
from orra_core import beam, tube, prism, box_hull, split_len, noise3
from civ_iron import GIRON
from sf_base import P_CREAM, P_GREEN
from orra_props import lobox, disc_hull, lathe, nails
from orra_fittings import res
from town_stone import TOWN
from st_paving import SLAB
from water_base import rock
CAT = "Farms, orchards and gardens"
P_GATE = tint_instance("M_BM_PaintedTimber", "GateBlueGreen", (.076, .147, .144), True); TABLEW = tint_instance(TIMBER, "TableSilver", (.86, .80, .74)); core.TILE_M.setdefault(P_GATE, TILE_M[P_GREEN]); core.TILE_M.setdefault(TABLEW, TILE_M[TIMBER])
A = np.array
# ------------------------------------------------------------------ gate
GW, GH = 1.30, 1.96
def gate(seed):
    """Closed boards between two posts, three thick rails and a brace on the front; the boards stop below the top rail and show a gap between them."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); T = dict(step=(.12, .035, .035), r=.009, amp=.0026, chips=.007, grime=.65)
    for i, (x, h) in enumerate(((.065, 2.16), (GW - .055, 2.08))): w = .130 if i == 0 else .110; beam(b, (x, 0, .03), (x, 0, h), .105, w, P_GATE, K("post", i), up=X, **T); prism(b, [(x - w / 2 - .004, h - .004), (x + w / 2 + .004, h - .004), (x + w / 2 - .02, h + .022), (x - w / 2 + .02, h + .022)], (A([0, -.050, 0]), np.stack([X, Z, -Y], 1)), .100, P_GATE, K("cap", i))
    ZR = (.30, 1.02, 1.80)
    for i, z in enumerate(ZR): beam(b, (.128, -.020, z), (GW - .108, -.020, z), .050, (.150, .140, .150)[i], P_GATE, K("rail", i), up=Z, **T)
    n = 7; xs = np.linspace(.134, GW - .114, n + 1)
    for i in range(n): x = (xs[i] + xs[i + 1]) / 2; w = xs[i + 1] - xs[i] - g.uniform(.004, .011); beam(b, (x, .021, .085 + g.uniform(-.012, .012)), (x + g.normal(0, .0015), .021, 1.872), .028, w, P_GATE, K("b", i), up=X, **dict(T, r=.005))
    p, q = A([.165, -.018, ZR[0] + .10]), A([GW - .150, -.018, ZR[1] - .095]); beam(b, p, q, .044, .125, P_GATE, K("br", 0), up=np.cross(-Y, unit(q - p)), **T); p, q = A([.165, -.018, ZR[1] + .095]), A([GW - .150, -.018, ZR[2] - .10]); beam(b, p, q, .044, .125, P_GATE, K("br", 1), up=np.cross(-Y, unit(q - p)), **T)
    for i, z in enumerate((ZR[0], ZR[2])):                                              # strap hinges
        beam(b, (-.020, -.0495, z), (.74, -.0495, z), .008, .050, IRON, K("s", i), up=Z, r=.002, step=.1, amp=.0007, grime=.8); lathe(b, [(0, 0), (.036, 0), (.036, .008), (0, .008)], (.755, -.046, z), -Y, 18, IRON, K("e", i), grime=.8); [bolt(b, (x, -.054, z), -Y, .011, K("n", i, x)) for x in (.065, .24, .44, .64)]; tube(b, [(-.030, -.046, z - .042), (-.030, -.046, z + .042)], .0145, IRON, 14, K("k", i), grime=.8)
    zl, xl = 1.055, GW - .052; beam(b, (xl, -.056, zl - .085), (xl, -.056, zl + .085), .055, .007, IRON, K("pl"), up=Y, r=.002, step=.05, amp=.0007, grime=.8); [bolt(b, (xl, -.060, zl + e), -Y, .006, K("pn", e)) for e in (-.068, .068)]
    lathe(b, [(0, 0), (.019, 0), (.017, .018), (.021, .024), (.021, .036), (.010, .044), (0, .044)], (xl, -.058, zl + .030), -Y, 18, IRON, K("bo"), grime=.7); t = np.linspace(0, 2 * math.pi, 33)[:-1]; tube(b, np.stack([xl + .034 * np.sin(t), -.088 - .012 * (1 - np.cos(t)), zl + .030 - .058 * (1 - np.cos(t))], 1), .0078, IRON, 10, K("ri"), closed=True, grime=.7)
    beam(b, (xl - .20, -.052, zl - .030), (xl + .085, -.052, zl - .030), .010, .034, IRON, K("la"), up=Z, r=.002, step=.06, amp=.0006, grime=.8); [beam(b, (x, -.056, zl - .058), (x, -.056, zl - .002), .022, .010, IRON, K("lk", x), up=X, r=.002, step=.05, amp=.0005, grime=.8) for x in (xl - .150, xl + .043)]
    nails(b, [((xs[i] + xs[i + 1]) / 2 + e, -.0455, z + f) for i in range(n) for z in ZR for e, f in ((-.03, .035), (.03, -.035))], (0, -1, 0), .0052, seed, IRON); weather(b, .06, .08, .22, seed)
    return res(b, [box_hull(0, GW, -.055, .055, .03, 2.18)], pivot="hinge axis at the ground, the leaf runs along +X, rails and ring towards -Y (Unreal: +Y)", connections=[("hinge", (0, 0, 0), (-1, 0, 0)), ("latch", (GW, 0, zl), (1, 0, 0))], view=dict(az=-64, fill=.88, eye=1.45), close=dict(at=(GW - .14, -.04, 1.03), dist=.75, pitch=8, az=-60), notes="Heavy garden gate, 1.30 m wide, 2.16 m high, dark blue-green paint worn at the edges: two posts, three thick rails and two braces in front of seven boards, two strap hinges, slide latch and a ring. Turn it about its origin to open it. It hangs on ORRA-0215_GardenPier_RoughBlocks.")
# ------------------------------------------------------------------ pier
def pier(seed):
    """Square pier of rough blocks, two uneven rows of stones on each side, flat top stones."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); W, H = .62, 2.46; lobox(b, (W - .16, W - .16, H + .30), (0, 0, (H - .40) / 2 - .02), np.eye(3), GRIT, K("core"), .0, .9); z = -.35; j = 0
    while z < H - .16:
        g = np.random.default_rng(K("r", j)); h = min(g.uniform(.18, .33), H - .13 - z) if H - .13 - z > .22 else H - .13 - z
        if h < .05: break
        s = 1 if j % 2 else -1; cut = g.uniform(.30, .40)                                 # long and short stones change sides from course to course
        for i, (x0, x1, y0, y1) in enumerate(((-W / 2, -W / 2 + cut, -W / 2, W / 2 - .24), (-W / 2 + cut, W / 2, -W / 2, -W / 2 + .30), (W / 2 - .30, W / 2, -W / 2 + .30, W / 2), (-W / 2, W / 2 - .30, W / 2 - .24, W / 2)) if s > 0 else ((-W / 2, W / 2 - cut, -W / 2, -W / 2 + .26), (W / 2 - cut, W / 2, -W / 2, W / 2 - .28), (-W / 2 + .30, W / 2, W / 2 - .28, W / 2), (-W / 2, -W / 2 + .30, -W / 2 + .26, W / 2))):
            u = np.random.default_rng(K(j, i)); e = u.uniform(.006, .014, 3); o = u.uniform(-.016, .012, 2); c = A([(x0 + x1) / 2, (y0 + y1) / 2]); c = c + np.sign(c) * o * (np.abs(c) > .08); block(b, (x1 - x0 - e[0], y1 - y0 - e[1], h - e[2]), (c[0], c[1], z + h / 2), rot("z", u.normal(0, .012)), mat=[TOWN, SLAB, LIME, TOWN][int(u.integers(4))], seed=K(j, i, "s"), r=.036, step=(.055, .055, .055), amp=.016, freq=5, chips=.020, moss=.20 + .25 * (z < .3), wet=.05, grime=.55)
        z += h; j += 1
    for i, (x, w) in enumerate(((-.175, .37), (.185, .33))): block(b, (w, W + .10, .125), (x, 0, z + .058), rot("z", .01 * (i - .5)), mat=[TOWN, SLAB][i], seed=K("cap", i), r=.040, step=(.05, .05, .05), amp=.014, freq=5, chips=.020, moss=.45, grime=.6)
    for i, zz in enumerate((.30, 1.80)): beam(b, (W / 2 - .06, -.250, zz - .055), (W / 2 + .052, -.250, zz - .055), .030, .014, IRON, K("g", i), up=Z, r=.003, step=.04, amp=.0006, grime=.8); tube(b, [(W / 2 + .046, -.250, zz - .062), (W / 2 + .046, -.250, zz + .055)], .0085, IRON, 12, K("pin", i), grime=.8)
    return res(b, [box_hull(-W / 2 - .02, W / 2 + .02, -W / 2 - .02, W / 2 + .02, -.35, z + .12)], pivot="middle of the pier at ground level; the hinge pins stand on the +X side", connections=[("gate", (W / 2 + .076, -.204, 0), (1, 0, 0)), ("wall", (-W / 2, 0, 0), (-1, 0, 0))], view=dict(az=-52, fill=.9, eye=1.5), close=dict(at=(.28, -.25, 1.72), dist=1.0, pitch=6, az=-50), notes="Pier of rough stones, 0.62 m square and 2.5 m high with two flat top stones, 0.35 m below ground, with two iron pins for ORRA-0215_GardenGate_HeavyRingLatch. Put the origin of the gate at the connection point 'gate'.")
# ------------------------------------------------------------------ table, chair
TL, TW, TH_ = 2.00, .92, .755
def table(seed):
    """Boards along the table between two end boards, rounded corners, a deep apron and square legs."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); T = dict(step=(.10, .022, .02), r=.006, amp=.0016, chips=.005, grime=.55); t, e = .036, .115; ys = np.r_[-TW / 2, -TW / 2 + np.cumsum(split_len(TW, .125, .175, g))]; ys[-1] = TW / 2
    for i, (y0, y1) in enumerate(zip(ys[:-1], ys[1:])): beam(b, (-TL / 2 + e + .001, (y0 + y1) / 2, TH_ - t / 2 + g.uniform(-.0016, .0004)), (TL / 2 - e - .001, (y0 + y1) / 2, TH_ - t / 2 + g.uniform(-.0016, .0004)), y1 - y0 - g.uniform(.002, .005), t, TABLEW, K("p", i), up=Z, **T)
    def corner(V, s):
        """Round the two outer corners of an end board."""
        r = .070; x, y = (V[:, 0] * s - (TL / 2 - r)), np.abs(V[:, 1]) - (TW / 2 - r); k = (x > 0) & (y > 0); d = np.hypot(np.maximum(x, 0), np.maximum(y, 0)); m = np.maximum(x, y); f = np.where(k & (d > 1e-6), m / np.maximum(d, 1e-6), 1.); W_ = V.copy(); W_[:, 0] = np.where(k, s * (TL / 2 - r + x * f), V[:, 0]); W_[:, 1] = np.where(k, np.sign(V[:, 1]) * (TW / 2 - r + y * f), V[:, 1]); return W_
    for s in (-1, 1): q = PBuf(); beam(q, (s * (TL / 2 - e / 2), -TW / 2, TH_ - t / 2), (s * (TL / 2 - e / 2), TW / 2, TH_ - t / 2), e, t + .002, TABLEW, K("e", s), up=Z, **dict(T, step=(.016, .02, .018))); b.merge(q.deform(lambda V, s=s: corner(V, s)))
    lx, ly = TL / 2 - .155, TW / 2 - .105
    for sx in (-1, 1):
        for sy in (-1, 1): beam(b, (sx * lx, sy * ly, 0), (sx * lx, sy * ly, TH_ - t), .078, .078, TABLEW, K("l", sx, sy), up=X, **T)
        beam(b, (sx * lx, -ly + .040, TH_ - t - .062), (sx * lx, ly - .040, TH_ - t - .062), .028, .118, TABLEW, K("a", sx), up=Z, **T); beam(b, (sx * lx, -ly + .038, .200), (sx * lx, ly - .038, .200), .034, .062, TABLEW, K("r", sx), up=Z, **T)
    [beam(b, (-lx + .040, sy * ly, TH_ - t - .062), (lx - .040, sy * ly, TH_ - t - .062), .028, .118, TABLEW, K("b", sy), up=Z, **T) for sy in (-1, 1)]; beam(b, (-lx + .016, 0, .200), (lx - .016, 0, .200), .034, .058, TABLEW, K("st"), up=Z, **T)
    P = [(s * (TL / 2 - e / 2) + d, y, TH_ + .0006) for s in (-1, 1) for y in (ys[:-1] + ys[1:]) / 2 for d in (-.026,)]; nails(b, P, (0, 0, 1), .0055, seed, IRON); weather(b, .10, .06, .22, seed)
    return res(b, [box_hull(-TL / 2, TL / 2, -TW / 2, TW / 2, TH_ - .16, TH_)] + [box_hull(sx * lx - .04, sx * lx + .04, sy * ly - .04, sy * ly + .04, 0, TH_ - .16) for sx in (-1, 1) for sy in (-1, 1)], view=dict(az=-122, eye=1.35, fill=.92, lens=50), close=dict(at=(-.75, -.36, .74), dist=.80, az=-128, pitch=24), notes="Garden table of silver-grey oak: long boards between two end boards with rounded corners, deep apron, square legs with stretchers. 2.00 x 0.92 m, 0.755 m high. Nails show in the end boards.")
def chair(seed):
    """Slat-back chair without arms, for the table."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); T = dict(step=(.09, .018, .018), r=.005, amp=.0010, chips=.003, grime=.5); W, D, SH, H = .47, .45, .445, .92; lean_ = lambda z: D / 2 - .020 + .16 * max(0., (z - SH) / (H - SH)) ** 1.2 * .72
    for s in (-1, 1):
        x = s * (W / 2 - .020); beam(b, (x, -D / 2 + .020, 0), (x, -D / 2 + .020, SH - .022), .040, .040, TABLEW, K("f", s), up=X, **T); beam(b, (x, D / 2 + .035, 0), (x, lean_(SH), SH), .038, .044, TABLEW, K("h", s), up=X, **T); beam(b, (x, lean_(SH), SH - .010), (x, lean_(H), H - .03), .038, .044, TABLEW, K("u", s), up=X, **T)
        beam(b, (x, -D / 2 + .04, SH - .050), (x, D / 2 - .035, SH - .050), .024, .056, TABLEW, K("sr", s), up=Z, **T); beam(b, (x, -D / 2 + .04, .185), (x, D / 2 + .000, .185), .022, .034, TABLEW, K("sl", s), up=Z, **T)
    beam(b, (-W / 2 + .038, -D / 2 + .020, SH - .050), (W / 2 - .038, -D / 2 + .020, SH - .050), .024, .056, TABLEW, K("fr"), up=Z, **T); beam(b, (-W / 2 + .038, D / 2 - .012, SH - .050), (W / 2 - .038, D / 2 - .012, SH - .050), .024, .056, TABLEW, K("br"), up=Z, **T); beam(b, (-W / 2 + .032, .0, .185), (W / 2 - .032, .0, .185), .022, .032, TABLEW, K("cr"), up=Z, **T)
    n = 7; y = np.linspace(-D / 2 - .004, D / 2 - .052, n + 1); [beam(b, (-W / 2 - .006, (y[i] + y[i + 1]) / 2, SH - .010 - .010 * math.sin(math.pi * (i + .5) / n)), (W / 2 + .006, (y[i] + y[i + 1]) / 2, SH - .010 - .010 * math.sin(math.pi * (i + .5) / n)), y[i + 1] - y[i] - .010, .021, TABLEW, K("s", i), up=Z, **T) for i in range(n)]
    top = PBuf(); beam(top, (-W / 2 - .012, lean_(H - .045), H - .040), (W / 2 + .012, lean_(H - .045), H - .040), .030, .092, TABLEW, K("tr"), up=Z, **dict(T, step=(.03, .015, .02))); b.merge(top.deform(lambda V: np.c_[V[:, 0], V[:, 1] + .022 * (1 - (V[:, 0] / (W / 2)) ** 2), V[:, 2] + .012 * (1 - (V[:, 0] / (W / 2)) ** 2) * (V[:, 2] > H - .04)])); zb = SH + .085; beam(b, (-W / 2 + .036, lean_(zb), zb), (W / 2 - .036, lean_(zb), zb), .024, .046, TABLEW, K("bl"), up=Z, **T)
    [beam(b, (x, lean_(zb) + .002, zb + .018), (x, lean_(H - .08) + .016 * (1 - (x / (W / 2)) ** 2), H - .080), .042, .013, TABLEW, K("v", i), up=Y, **T) for i, x in enumerate(np.linspace(-W / 2 + .078, W / 2 - .078, 6))]
    weather(b, .10, .05, .20, seed); return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2 + .03, 0, SH + .01), [(x, yy + o, zz) for x in (-W / 2, W / 2) for yy, zz in ((lean_(SH), SH), (lean_(H), H)) for o in (-.02, .045)]], pivot="on the floor under the middle of the seat; the sitter looks towards -Y (Unreal: +Y)", connections=[("sit", (0, -.02, SH), (0, 0, 1))], view=dict(az=-58, eye=1.25, fill=.9, lens=55), close=dict(at=(0, .20, .70), dist=.85, az=-56, pitch=14), notes="Slat-back garden chair without arms, grey weathered oak like the table. 0.48 m wide, seat at 0.445 m, 0.92 m high.")
# ------------------------------------------------------------------ clock
def clock(seed):
    """Two-faced brass clock that hangs under a scrolled bracket arm; two round leaves stand on the case like ears."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); yc, R = -.60, .215; ax = X; c0 = A([0, yc, 0.])
    lathe(b, [(0, -.062), (R - .012, -.062), (R - .006, -.078), (R + .016, -.076), (R + .024, -.058), (R + .010, -.044), (R + .010, .044), (R + .024, .058), (R + .016, .076), (R - .006, .078), (R - .012, .062), (0, .062)], c0, ax, 48, BRASS, K(3), closed=False, grime=.5)
    for s in (-1, 1):
        d = ax * s; r_ = np.cross(Z, d); lathe(b, [(0, .0625), (R - .012, .0625), (R - .012, .0665), (0, .0665)], c0, d, 40, CREAM, K(4), closed=False, grime=.15); m = dict(r=.0006, step=.05, amp=.0, grime=.2)
        for k in range(12): a = k * math.pi / 6; e = r_ * math.sin(a) + Z * math.cos(a); L_ = .042 if k % 3 == 0 else .024; beam(b, c0 + d * .0675 + e * (R - .032 - L_), c0 + d * .0675 + e * (R - .032), .011 if k % 3 == 0 else .006, .0024, BLACKP, K(5, k), up=d, **m)
        for a, L_, w in ((math.radians(305), .098, .012), (math.radians(60), .145, .008)): e = r_ * math.sin(a) + Z * math.cos(a); beam(b, c0 + d * (.0705 + w * .1) - e * .028, c0 + d * (.0705 + w * .1) + e * L_, w, .0020, BLACKP, K(7, L_), up=d, **m)
        lathe(b, [(0, .066), (.012, .066), (.010, .076), (0, .077)], c0, d, 12, BRASS, K(8), closed=False)
    for s in (-1, 1):                                                                   # ears: round hollow leaves of brass
        q = math.radians(36) * s; e = Y * -math.sin(q) + Z * math.cos(q); c = c0 + e * (R + .062); n_ = X; u = np.cross(n_, e); B = np.stack([u, e, n_], 1); prof = [(0, .010), (.040, .013), (.060, .021), (.066, .023), (.067, .015), (.058, .006), (0, -.006)][::-1]; q_ = PBuf(); lathe(q_, prof, (0, 0, 0), Z, 26, BRASS, K(9, s), closed=False, grime=.5); q_.xform(np.diag([1., 1.18, 1.])); b.merge(q_.xform(B, c)); tube(b, [c0 + e * (R + .004), c0 + e * (R + .020)], .012, BRASS, 10, K(10, s))
    za = .0; beam(b, (0, -.008, -.30), (0, -.008, .16), .070, .014, GIRON, K("pl"), up=Y, r=.003, step=.05, amp=.0004, grime=.5); [bolt(b, (0, -.015, z), -Y, .010, K("bt", z)) for z in (-.27, .13)]; tube(b, [(0, -.010, za), (0, yc + R + .012, za)], .0135, GIRON, 12, K("arm"), grime=.5); lathe(b, [(0, 0), (.024, 0), (.024, .012), (.016, .022), (0, .022)], (0, yc + R + .030, za), Y, 16, GIRON, K("fl"), closed=False)
    P = path(1, [(0, -.018, -.255), (0, -.075, -.165), (0, -.190, -.075), (0, -.345, -.016)], 0, 18) if False else np.stack([0 * np.linspace(0, 1, 18), -(.018 + .335 * np.linspace(0, 1, 18) ** 1.25), -.255 + .240 * np.sin(np.linspace(0, 1, 18) * math.pi / 2)], 1); tube(b, P, .0095, GIRON, 10, K("br"), grime=.5)
    for cy, cz, r0, tn, s in ((-.105, -.060, .050, 1.6, 1), (-.055, .062, .042, 1.5, -1), (-.150, .040, .030, 1.4, 1)): t = np.linspace(0, tn * 2 * math.pi, 40); r = r0 * (1 - .78 * t / t[-1]); tube(b, np.stack([0 * t, cy + r * np.cos(t * s + 1.2), cz + r * np.sin(t * s + 1.2)], 1), .0062, GIRON, 8, K("sc", cy), grime=.5)
    return res(b, [box_hull(-.08, .08, yc - R - .025, yc + R + .025, -R - .025, R + .14), box_hull(-.035, .035, yc + R, 0, -.30, .16)], pivot="on the wall or post at the height of the clock's axis; the bracket reaches to -Y (Unreal: +Y)", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-33, eye=.22, ground=False, ground_z=-.8, fill=.92, lens=60), close=dict(at=(0, -.60, .06), az=-10, pitch=4, dist=.95), notes="Two-faced brass clock, 0.48 m across, with two round leaves on the case, on a green iron bracket with scrolls. Twelve strokes, no figures; both faces show the same time, the hands are part of the piece. Hang it 2.6 m or more above the floor. The dial of twelve hours is an assumption.")
def boulder(seed):
    """Big rounded boulder at the stream with a small one leaning on it."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); rock(b, 0, 0, -.02, .42, K(1), mat=TOWN, heading=.3, flat=(.78, .92), sink=.22, sub=5, amp=.20, facet=.020, moss=.45, wet=.05); rock(b, .47, -.14, -.03, .19, K(2), mat=LIME, heading=1.1, flat=(.75, .9), sink=.25, sub=4, amp=.18, facet=.014, moss=.55, wet=.10); rock(b, -.35, -.30, -.02, .13, K(3), mat=SLAB, heading=2., flat=(.75, .9), sink=.25, sub=3, amp=.18, facet=.012, moss=.60, wet=.15)
    return res(b, [disc_hull(.40, -.1, .30, 10), disc_hull(.30, .30, .52, 10)], pivot="middle of the large stone at ground level", view=dict(az=-60, eye=1.1, fill=.85), close=dict(at=(.05, -.35, .30), dist=1.0, az=-70, pitch=12), notes="Rounded boulder with moss, about 0.9 m across and 0.6 m high, with two small stones, for the bank of the garden stream.")
ROWS = [(215, "GardenGate_HeavyRingLatch", gate), (215, "GardenPier_RoughBlocks", pier), (271, "GardenTable_EndBoards2m", table), (310, "GardenChair_SlatBack", chair), (280, "BracketClock_RoundEars", clock), (141, "StreamBoulder_MossCap", boulder)]
