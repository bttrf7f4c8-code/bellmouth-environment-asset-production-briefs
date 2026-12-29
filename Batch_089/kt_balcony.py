"""Balcony of the kitchen: worn boards on iron brackets, railing of square bars, nets hung over the rail, two-tier wicker pot, net floats.

The wall line is y = 0, the balcony lies at -Y (Unreal: +Y) and 0.10 m above the kitchen floor, which is z = 0."""
from np_base import *
import orra_core as core
from orra_core import beam, tube, box_hull, noise3, split_len
from orra_props import nails, disc_hull, lathe, lobox
from orra_rooms import rnd
from orra_fittings import res, WILLOW
from kt_room import J_, T_, OX0, OX1
CAT = "Rooflines, galleries and structural pieces"; A = np.array
ZD, BW, BD = .100, 2.60, .92                                                                   # deck level, width, depth of the balcony
RT = ZD + .98                                                                                   # top of the handrail
YR = -BD + .045                                                                                 # line of the front railing
DECKT = tint_instance(TIMBER, "BalconyGrey", (.88, .82, .76)); core.TILE_M.setdefault(DECKT, TILE_M[TIMBER])
RAILM = tint_instance("M_BM_IronPaintGreen", "Black", (.52, .40, .42)); core.TILE_M.setdefault(RAILM, TILE_M["M_BM_IronPaintGreen"])
RK = dict(r=.0035, step=.22, amp=.0010, chips=.0015, grime=.55)
def deck(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx = BW / 2; ys = np.r_[0, np.cumsum(split_len(BD - .004, .125, .165, g))]; N_ = []; xj = (-hx + .10, -.42, .42, hx - .10)
    for i, (p, q) in enumerate(zip(ys[:-1], ys[1:])):
        y = -.004 - (p + q) / 2; z = ZD - .019 - g.uniform(0, .0022); e = g.uniform(-.008, .008, 2); beam(b, (-hx + e[0], y, z), (hx + e[1], y, z), q - p - g.uniform(.004, .008), .038, DECKT, K("b", i), up=Z, step=(.14, .035, .035), r=.0055, amp=.0022, chips=.007, grime=.55); N_ += [(x + g.uniform(-.004, .004), y + s * (q - p) * .28, z + .0192) for x in xj for s in (-1, 1)]
    nails(b, N_, (0, 0, 1), .0052, K("n"), IRON); zj = ZD - .040
    for i, x in enumerate(xj): beam(b, (x, 0, zj - .055), (x, -BD + .035, zj - .055), .080, .108, TIMBER, K("j", i), up=Z, **T_)
    beam(b, (-hx + .02, -BD + .020, zj - .055), (hx - .02, -BD + .020, zj - .055), .036, .118, TIMBER, K("fb"), up=Z, **T_)
    for i, x in enumerate((-.42 - .52, .42 + .52)):                                              # two iron brackets under the joists carry a cross bearer
        beam(b, (x, -.006, zj - .165), (x, -.006, zj - .86), .045, .012, RAILM, K("w", i), up=X, **RK); beam(b, (x, 0, zj - .172), (x, -BD + .13, zj - .172), .045, .012, RAILM, K("t", i), up=Z, **RK); q = path(K("c", i), [(x, -.012, zj - .80), (x, -.17, zj - .66), (x, -.50, zj - .37), (x, -BD + .17, zj - .182)], 0, 22); tube(b, q, .0135, RAILM, 10, K("cu", i), grime=.6); t = np.linspace(0, 2 * np.pi, 27)[:-1]; tube(b, np.stack([x + 0 * t, -.150 + .088 * np.cos(t), zj - .284 + .088 * np.sin(t)], 1), .0085, RAILM, 8, K("ri", i), closed=True, grime=.6); [bolt(b, (x, -.012, zj - z), -Y, .011, K("bo", i, z)) for z in (.225, .52, .83)]
    beam(b, (-hx + .12, -BD + .22, zj - .137), (hx - .12, -BD + .22, zj - .137), .075, .056, TIMBER, K("cb"), up=Z, **T_); beam(b, (-hx + .12, -.045, zj - .137), (hx - .12, -.045, zj - .137), .075, .056, TIMBER, K("cw"), up=Z, **T_)
    return res(b, [box_hull(-hx, hx, -BD, 0, ZD - .038, ZD), box_hull(-hx + .05, hx - .05, -BD, 0, ZD - .17, ZD - .040)] + [box_hull(x - .025, x + .025, -.20, 0, zj - .87, zj - .17) for x in (-.94, .94)], pivot="middle of the opening on the outer wall face, level with the floor of the room (the deck lies 0.10 m higher); the balcony is at -Y (Unreal: +Y)", connections=[("railing", (0, 0, ZD), (0, -1, 0)), ("door", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, eye=1.7, fill=.80, lens=45, ground=False), close=dict(at=(.5, -BD, ZD), dist=1.3, az=-62, pitch=22), notes=f"Balcony, {BW:g} x {BD:g} m: worn grey boards on joists, carried by two forged iron brackets on the wall. The deck lies 0.10 m above the kitchen floor, level with the threshold of ORRA-0543_FoldingDoor_Frame.")
def bar_(b, x, y, z0, z1, seed, knob=True):
    """Square upright with small collars below the handrail and above the lower rail."""
    s = .0215; beam(b, (x, y, z0), (x, y, z1), s, s, RAILM, seed, up=Y, **dict(RK, step=.9))
    if knob: P = A([(x, y, z + .011) for z in (z1 - .052, ZD + .150)]); lobox(b, 0 * P + A([s + .013, s + .013, .022]), P, np.eye(3), RAILM, seed + 1, .0002, .6)
def railing(seed):
    """Three sides, 0.98 m above the deck; flat handrail, square bars 0.125 m apart, uprights on feet at the corners."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); hx = BW / 2 - .045; zt = RT; zl = ZD + .135
    P = [(-hx, -.002), (-hx, YR), (hx, YR), (hx, -.002)]
    for i, (p, q) in enumerate(zip(P[:-1], P[1:])):
        p, q = A(p), A(q); d = unit(q - p); e = .026; h0, h1 = (p + d * (0 if i == 0 else -e), q + d * (0 if i == 2 else e)) if i == 1 else ((p, q - d * .0262) if i == 0 else (p + d * .0262, q)); beam(b, (*h0, zt - .0075), (*h1, zt - .0075), .052, .015, RAILM, K("h", i), up=Z, **dict(RK, r=.0055)); beam(b, (*(p + d * .010 * (i > 0)), zl), (*(q - d * .010 * (i < 2)), zl), .012, .034, RAILM, K("l", i), up=Z, **RK); beam(b, (*(p + d * .010 * (i > 0)), zt - .021), (*(q - d * .010 * (i < 2)), zt - .021), .026, .013, RAILM, K("u", i), up=Z, **RK)
        L = np.linalg.norm(q - p); n = int(round(L / .128)); [bar_(b, *(p + d * L * k / n), ZD + .062, zt - .026, K("b", i, k)) for k in range(1, n)]
    for i, (x, y) in enumerate(((-hx, YR), (hx, YR))):
        beam(b, (x, y, ZD + .008), (x, y, zt - .014), .030, .030, RAILM, K("c", i), up=Y, **dict(RK, r=.005)); beam(b, (x, y, ZD), (x, y, ZD + .010), .084, .084, RAILM, K("f", i), up=Y, **RK); [bolt(b, (x + a * .028, y + c * .028, ZD + .010), Z, .0065, K("fb", i, a, c)) for a in (-1, 1) for c in (-1, 1)]
    for s in (-1, 1):
        beam(b, (s * hx, -.014, ZD + .008), (s * hx, -.014, zt - .014), .024, .024, RAILM, K("we", s), up=Y, **RK); [(beam(b, (s * hx, -.004, z - .032), (s * hx, -.004, z + .032), .064, .008, RAILM, K("wp", s, z), up=Y, **RK), [bolt(b, (s * (hx + a * .021), -.008, z + a * .018), -Y, .0055, K("wb", s, z, a)) for a in (-1, 1)]) for z in (ZD + .20, zt - .10)]
        beam(b, (s * hx / 3, YR, ZD + .008), (s * hx / 3, YR, ZD + .064), .030, .030, RAILM, K("m", s), up=Y, **RK); beam(b, (s * hx / 3, YR, ZD), (s * hx / 3, YR, ZD + .010), .070, .070, RAILM, K("mf", s), up=Y, **RK)
    return res(b, [box_hull(-hx - .03, hx + .03, YR - .026, YR + .026, ZD, zt), box_hull(-hx - .026, -hx + .026, YR, 0, ZD, zt), box_hull(hx - .026, hx + .026, YR, 0, ZD, zt)], pivot="same as the balcony: middle of the opening on the outer wall face, floor level of the room", view=dict(az=-60, eye=1.7, fill=.80, lens=45, ground=False), close=dict(at=(.6, YR, RT - .1), dist=.85, az=-66, pitch=14), notes="Balcony railing of black-painted iron on three sides, 0.98 m above the deck, for ORRA-0536_KitchenBalcony_WornBoards: flat handrail, square bars with collars, 0.13 m apart; feet on the deck and plates on the wall.")
def nets(seed):
    """Skeins of net rope over the handrail, a net tied up at two places so that it hangs in one deep bag to the deck, a float on its cord. The room side is +Y."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); top, y0 = RT, YR
    for h, (xh, n_, a0, c0) in enumerate(((.905, 9, .50, .40), (.765, 8, .44, .36), (.600, 6, .56, .44))):                    # a = drop on the room side, c = drop outside
        for i in range(n_):
            x = xh + (i - (n_ - 1) / 2) * .0125; w = g.uniform(.030, .085); a, c = a0 * g.uniform(.62, 1.05), c0 * g.uniform(.7, 1.05); yf, yb = .042 + .0070 * (i % 3), .042 + .0070 * ((i + 1) % 3); xl, xr = x - w / 2 + g.normal(0, .014), x + w / 2 + g.normal(0, .014); u0, u1 = x - .003, x + .003; zt = top + .0060 + .0048 * (i % 2); m = (xl + xr) / 2
            P = [(xl, yf, -.60 * a), (.5 * xl + .5 * u0, yf, -.25 * a), (u0, .036, -.030), (u0, .017, None), (u0, -.017, None), (u0, -.036, -.030), (xl, -yb, -.5 * c), (xl + .1 * w, -yb, -.94 * c), (m, -yb, -c), (xr - .1 * w, -yb, -.94 * c), (xr, -yb, -.5 * c), (u1, -.036, -.030), (u1, -.017, None), (u1, .017, None), (u1, .036, -.030), (.5 * xr + .5 * u1, yf, -.25 * a), (xr, yf, -.60 * a), (xr - .1 * w, yf, -.94 * a), (m, yf, -a), (xl + .1 * w, yf, -.94 * a), (xl, yf, -.60 * a)]
            tube(b, path(K(h, i), [(px, y0 + py, zt if pz is None else top + pz) for px, py, pz in P], .0024, 84)[:-1], .0052, ROPE, 6, K("h", h, i), closed=True)
        if h != 1: q = np.linspace(0, 2 * np.pi, 25)[:-1]; [tube(b, np.stack([xh + .066 * np.cos(q), y0 + .052 + .021 * np.sin(q), top - .115 - .0095 * k + .005 * np.sin(q + k)], 1), .0050, ROPE, 6, K("t", h, k), closed=True) for k in range(4)]
    XA, XB = .43, -.20                                                                         # the two ties of the net
    def fn(u, v):
        s_ = 4 * u * (1 - u); x = XA + (XB - XA) * u; pinch = 1 - .72 * np.exp(-v / .16) * 0; e = np.exp(-(u / .16) ** 2) + np.exp(-((1 - u) / .16) ** 2); drop = .035 + .50 * s_ ** .8 * (1 - v) ** 1.1 + v * (.62 + .22 * s_ - .06 * e) + .030 * math.sin(u * 19 + 2.) * v; fold = .020 * math.sin(u * 23 + 1.) * (1 - .4 * v) + .012 * math.sin(u * 41 + 3 * v)
        y = .038 + .060 * v * s_ + .035 * v ** 2 + abs(fold) * .9 + .018 * v; x += (u - .5) * -.10 * (1 - v) * 0 + .05 * math.sin(v * 5 + u * 9) * v + (.10 * (.5 - u)) * v; z = top + .002 - min(drop, RT - ZD - .012 + 0 * y)
        if drop > RT - ZD - .012: y += (drop - (RT - ZD - .012)) * .9
        return A([x, y0 + max(y, .036), z])
    net_on(b, fn, 26, 34, K("net"), .0021, border=(lambda t: (t, 0.), lambda t: (0., t), lambda t: (1., t), lambda t: (t, 1.)), seg=4)
    for k, x in enumerate((XA, XB)): a = np.linspace(0, 2 * np.pi, 24)[:-1]; [tube(b, np.stack([x + dx + .006 * np.sin(a * 2 + k), y0 + .037 * np.cos(a), top - .016 + .031 * np.sin(a)], 1), .0050, ROPE, 7, K("tie", k, dx), closed=True) for dx in (-.007, .006)]
    r = .062; c = A([.485, y0 + .046 + r, top - .345]); WHITE, RED = "M_BM_PaintBoneWhite", "M_BM_PaintRedClay"                                                     # float: red upper half, cream lower half
    t0 = np.linspace(.22, np.pi / 2 - .12, 8); lathe(b, [(0, -r)] + [(r * math.sin(t), -r * math.cos(t)) for t in t0], c, Z, 30, WHITE, K("fw"), closed=False, grime=.75); t1 = np.linspace(np.pi / 2 - .12, np.pi - .20, 9); lathe(b, [(r * math.sin(t), -r * math.cos(t)) for t in t1] + [(r * .16, r * 1.0), (r * .15, r * 1.07), (0, r * 1.07)], c, Z, 30, RED, K("fr"), closed=False, grime=.75)
    tube(b, path(0, [c + Z * (r * 1.04), c + Z * (r + .12) + Y * -.020, (c[0] + .012, y0 + .042, top - .03), (c[0] + .014, y0 + .018, top + .012), (c[0] + .014, y0 - .018, top + .012), (c[0] + .014, y0 - .040, top - .06)], 0, 32), .0050, ROPE, 7, K("fc"))
    return res(b, [box_hull(.50, 1.0, YR - .06, YR + .07, RT - .52, RT + .02), box_hull(-.24, .47, YR + .02, YR + .20, ZD, RT)], pivot="same as the balcony and its railing: middle of the opening on the outer wall face, floor level of the room", view=dict(az=112, eye=1.1, fill=.84, lens=60, ground=False, refs=False), close=dict(at=(.42, YR + .05, RT - .30), dist=.80, az=104, pitch=6), notes="Nets drying on the balcony rail: three skeins of net rope, a net with real knotted meshes that hangs in one bag from two ties down to the deck, a red and cream float. Made for ORRA-0536_KitchenBalcony_Railing (handrail 52 mm wide, 1.08 m above the room's floor).")
def wicker_pot(seed):
    """Lobster pot of whole willow rods in two storeys: a drum below, a dome with an open throat on top. Every rod is a mesh."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); n = 22; H = .47
    zc = [0, .025, .11, .205, .225, .245, .33, .40, .445, H]; rc = [.235, .250, .262, .252, .246, .250, .232, .188, .150, .142]; R = lambda z: np.interp(z, zc, rc)
    for i in range(n): a = 2 * np.pi * i / n + g.normal(0, .02); z = np.linspace(.004, H - .004, 17); w = a + .035 * np.sin(z * 9 + g.uniform(0, 6)) ; r = R(z) + g.normal(0, .0015, 17); tube(b, np.stack([r * np.cos(w), r * np.sin(w), z], 1), .0056 * g.uniform(.85, 1.15), WILLOW, 6, K("s", i), grime=.6)
    a = np.linspace(0, 2 * np.pi, 133)[:-1]
    def hoop(z, m, k, r=.0056): [tube(b, np.stack([(R(z + .010 * j) + (1 if (j + q) % 2 else -1) * .0068 * np.cos(a * n / 2)) * np.cos(a), (R(z + .010 * j) + (1 if (j + q) % 2 else -1) * .0068 * np.cos(a * n / 2)) * np.sin(a), z + .010 * j + .0022 * np.sin(a * 3 + j + k)], 1), r, WILLOW, 5, K("h", k, j), closed=True, grime=.6) for j in range(m) for q in (0,)]
    for k, (z, m) in enumerate(((.012, 3), (.078, 1), (.130, 1), (.178, 1), (.212, 4), (.288, 1), (.332, 1), (.372, 1), (.408, 1), (.432, 2))): hoop(z, m, k)
    for i, p in enumerate((0, 2.09, 4.19)): tube(b, np.stack([(R(H) + .010 * np.cos(15 * a + p)) * np.cos(a), (R(H) + .010 * np.cos(15 * a + p)) * np.sin(a), H + .006 + .008 * np.sin(15 * a + p)], 1), .0060, WILLOW, 6, K("rm", i), closed=True, grime=.6)
    for i in range(13): x = -.21 + .42 * i / 12; h = math.sqrt(max(.240 ** 2 - x * x, .002)); tube(b, [(x, -h, .010), (x + g.normal(0, .003), 0, .014 + .007 * (i % 2)), (x, h, .010)], .0052, WILLOW, 6, K("bt", i), grime=.7)
    for i in range(16): t0 = 2 * np.pi * i / 16; tube(b, path(K("th", i), [((R(H) - .006) * math.cos(t0), (R(H) - .006) * math.sin(t0), H - .004), (.092 * math.cos(t0 + .2), .092 * math.sin(t0 + .2), H - .085), (.070 * math.cos(t0 + .3), .070 * math.sin(t0 + .3), H - .185)], .002, 9), .0042, WILLOW, 5, K("tr", i), grime=.6)      # throat inside
    q = np.linspace(0, 2 * np.pi, 41)[:-1]; [tube(b, np.stack([.085 * np.cos(q), .085 * np.sin(q), H - .105 - .009 * j + .001 * np.sin(q * 5)], 1), .0040, WILLOW, 5, K("tq", j), closed=True, grime=.6) for j in range(2)]
    tube(b, path(K("lp"), [(.150, .02, H + .004), (.172, .05, H - .06), (.225, .055, H - .13), (.262, .03, H - .20), (.272, -.01, H - .30), (.300, -.03, .10), (.345, -.02, .010), (.42, .05, .006), (.38, .13, .006), (.31, .14, .006)], .003, 60), .0050, ROPE, 7, K("rp"))
    return res(b, [disc_hull(.262, 0, .235, 10), disc_hull(.235, .235, .40, 10), disc_hull(.165, .40, H + .02, 10)], pivot="centre of the base on the ground", view=dict(az=-115, eye=.75, fill=.80, lens=60), close=dict(at=(0, -.2, .32), dist=.72, az=-108, pitch=18), notes="Wicker lobster pot in two storeys, 0.53 m wide and 0.48 m high, open throat at the top, a tail of rope. Every rod is modelled; no alpha cards.")
ROWS = [(536, "KitchenBalcony_WornBoards", deck), (536, "KitchenBalcony_Railing", railing), (91, "BalconyNets_SkeinsAndBag", nets), (862, "LobsterPot_TwoStorey", wicker_pot)]
