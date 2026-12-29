"""Goods of the market picture: bin with big mackerel on lump ice, crate with large pears, wicker baskets, brown paper bag, brass weight, small stave pail."""
from mp_cloth import *
import mp_fish as MF, orra_market as om
from orra_fittings import WILLOW, BRASS, small
from np_gear import wicker, plait, ring_
from orra_flora import leaves, CELL, LEAF_LONG, ATLAS
import mp_leaf as ML
from orra_cargo import JUTE
CAT = "Markets and food supplies"
BOARD = tint_instance(TIMBER, "CrateGrey", (.54, .47, .40)); core.TILE_M.setdefault(BOARD, TILE_M[TIMBER]); KB = dict(step=(.12, .05, .05), r=.007, amp=.0024, chips=.010, grime=.62)
def tex_blue(out, n=2048):
    """Skin of a fresh mackerel: steel-blue back with dark waves, bright silver flank with a violet sheen, white belly. Upper 64 %: side of the body, u = nose to tail, v = belly (bottom) to back (top). Bottom strip: fin with rays (left), eye (right)."""
    y, x = np.mgrid[0:n, 0:n] / n; v = 1 - y; s = np.clip((v - .36) / .64, 0, 1); lo, mid, fine = fbm(n, 5, 9, 5, 8731), fbm(n, 36, 60, 4, 8732), fbm(n, 300, 200, 2, 8733); O = np.ones((n, n, 3), np.float32); c = lambda *q: col(*q) * O
    row = np.floor(s * 58); sc = np.abs(np.sin(np.pi * (x * 120 + .5 * (row % 2)))) * np.abs(np.sin(np.pi * (s * 58 % 1)))
    edge = .490 + .022 * lo + .010 * np.sin(2 * np.pi * x * 7); back = sstep(-.030, .045, s - edge); rgb = mix(c(.800, .800, .775), c(.560, .625, .660), sstep(.12, .36, s + .05 * lo)); rgb = mix(rgb, c(.690, .600, .640), .40 * sstep(.09, .02, np.abs(s - .37 - .03 * lo))); rgb = mix(rgb, c(.200, .420, .520), .85 * sstep(.09, .01, np.abs(s - edge + .035)))
    top = mix(c(.045, .225, .330), c(.018, .100, .180), sstep(.58, .92, s + .06 * lo)); rgb = mix(rgb, top, back)
    w = x * 37 + .34 * np.sin(2 * np.pi * (s * 4.6 + .5 * lo + .15 * np.floor(x * 37))) + 1.1 * (s - .6) + .55 * lo + .25 * np.sin(2 * np.pi * x * 3.3); k = np.floor(w); r = np.random.default_rng(8734).random(80); low = .520 + .085 * r[np.clip(k.astype(int) % 80, 0, 79)]; bar = sstep(.10, .34, np.sin(2 * np.pi * w) + .22 * mid) * sstep(low - .012, low + .022, s) * sstep(.225, .275, x + .05 * lo); rgb = mix(rgb, c(.006, .016, .034), .95 * bar)
    head = sstep(.232, .205, x + .025 * np.cos((s - .45) * 5)); rgb = mix(rgb, mix(c(.640, .640, .600), c(.036, .130, .190), sstep(.52, .68, s + .06 * lo)), .86 * head); rgb = mix(rgb, c(.700, .640, .470), .5 * head * sstep(.16, .04, np.hypot((x - .150) * 2.2, s - .47)))
    arc = lambda x0, b_, w_: sstep(w_, w_ * .25, np.abs(x - x0 - b_ * np.cos((s - .46) * 4.4) + b_)) * sstep(.10, .16, s) * sstep(.86, .78, s); g1, g2 = arc(.232, .052, .0036), arc(.170, .030, .0020); mouth = sstep(.0085, .0025, np.abs(s - .47 + 1.35 * x)) * sstep(.092, .084, x); nos = sstep(.0075, .004, np.hypot((x - .062), (s - .640) * .16)); rgb = mix(rgb, c(.085, .080, .080), .80 * g1 + .45 * g2 * (1 - g1)); rgb = mix(rgb, c(.06, .05, .05), np.clip(.85 * mouth + .8 * nos, 0, 1)); rgb = mix(rgb, c(.10, .11, .12), .8 * sstep(.0245, .0200, np.hypot(x - .106, (s - .625) * .135)))
    rgb = rgb * (1 + .10 * lo + .07 * mid + .05 * fine + .10 * (sc - .4) * (1 - head))[..., None]
    fin = v < .345; pale = sstep(.735, .742, x); t = np.clip(v / .32, 0, 1); ray = .5 + .5 * np.sin(2 * np.pi * (x * 118 + .05 * np.sin(t * 5))); fc = mix(mix(c(.360, .400, .385), c(.130, .165, .175), sstep(.10, .90, t + .25 * lo)), c(.055, .070, .080), .55 * ray ** 3); fc = mix(fc, c(.420, .360, .190), .35 * sstep(.55, 1., t) * sstep(-.2, .5, lo)); fc = mix(fc, c(.560, .610, .600), .55 * pale); rgb = np.where(fin[..., None], fc, rgb)
    d = np.hypot(x - .95, v - .05) / .045; e = mix(c(.700, .660, .490), c(.420, .400, .320), sstep(.62, .90, d + .06 * mid)); e = mix(e, c(.012, .012, .014), sstep(.56, .52, d)); e = mix(e, c(.050, .055, .060), sstep(.90, .97, d)); eye_ = (x > .895) & (v < .105); rgb = np.where(eye_[..., None], e, rgb)
    H = np.where(fin, np.where(eye_, 0, .10 * ray), sc * .035 * (1 - head) - .45 * g1 - .16 * g2 - .35 * mouth - .2 * nos + .05 * mid); finish(out, "SkinMackerelBlue", .42, np.clip(rgb, .008, .95), H, np.where(eye_, .05, np.where(fin, .34, .17 + .05 * mid + .05 * back)), np.where(fin, 0., .38), ao_px=(2, 5))
BLUE = register_material("M_BM_SkinMackerelBlue", 1., tex_blue); core.PICTURES.add("M_BM_SkinMackerelBlue")
class fresh:
    """Inside this block fish get the blue skin and a fuller body."""
    def __enter__(s): s.o = (MF.SILVER, MF.TOP, MF.BOT, MF.WID); MF.SILVER, MF.TOP, MF.BOT, MF.WID = BLUE, s.o[1] * 1.13, s.o[2] * 1.12, s.o[3] * 1.10
    def __exit__(s, *a): MF.SILVER, MF.TOP, MF.BOT, MF.WID = s.o
DARKWEED = tint_instance(MF.WRACK, "Olive", (.66, .56, .40)); core.TILE_M.setdefault(DARKWEED, core.TILE_M[MF.WRACK])
def weed_over(b, pts, side, seed, spread, n=34):
    """Ragged bunch of dark bladder weed over an edge: narrow forked fronds of very different length, some lying across."""
    g = np.random.default_rng(seed); o, MF.WRACK = MF.WRACK, DARKWEED
    for i in range(3): k = (1., .72, .50)[i]; q = [A(p, float) for p in pts]; q[-1] = q[-2] + (q[-1] - q[-2]) * k; MF.wrack_over(b, [v + A([0, 0, .006 * i]) for v in q], side, .025 + .005 * i, n // 3, key_seed(seed, i), spread * (1., 1.25, .8)[i])
    MF.WRACK = o; return b
def tint_part(b, v): b.C[-1][:, 3] = v; return b

# ------------------------------------------------------------------ fish
BB = dict(W=1.50, D=.92, H=.84)
def box_of(b, W, D, H, z0, seed, rows=2, t=.030, posts=.055, floor=None):
    """Box of thick old boards between corner posts; a little gap between the boards, iron angles at the corners."""
    s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); h = (H - z0) / rows
    for i in range(rows):
        z = z0 + h * (i + .5)
        for e in (-1, 1): beam(b, (-W / 2, e * (D / 2 - t / 2), z), (W / 2, e * (D / 2 - t / 2), z + g.uniform(-.002, .002)), h - .008, t, BOARD, s("l", i, e), up=Y, **KB); tint_part(b, g.uniform(.2, .8)); beam(b, (e * (W / 2 - t / 2), -D / 2 + t + .001, z), (e * (W / 2 - t / 2), D / 2 - t - .001, z), h - .008, t, BOARD, s("s", i, e), up=X, **KB); tint_part(b, g.uniform(.2, .8))
    for e in (-1, 1):
        for f in (-1, 1): p = (e * (W / 2 - t - posts / 2), f * (D / 2 - t - posts / 2)); beam(b, (*p, z0 if floor is None else 0), (*p, H - .010), posts, posts, BOARD, s("p", e, f), up=X, **KB); [nails(b, [(p[0] + dx, f * D / 2, z0 + h * (i + .5) + dz) for i in range(rows) for dx, dz in ((-.012, -h * .26), (.012, h * .24))], Y * f, .0048, s("n", e, f), IRON)]
def fish_bin(seed):
    b = PBuf(); W, D, H = BB["W"], BB["D"], BB["H"]; s = lambda *k: key_seed(seed, *k); z0 = .50; t = .030; box_of(b, W, D, H, z0, s("box"), 2, t, .060, floor=1); g = np.random.default_rng(seed)
    for e in (-1, 1): beam(b, (-W / 2 + .09, e * (D / 2 - .06), .20), (W / 2 - .09, e * (D / 2 - .06), .20), .075, .028, BOARD, s("st", e), up=Y, **KB); beam(b, (e * (W / 2 - .06), -D / 2 + .09, .16), (e * (W / 2 - .06), D / 2 - .09, .16), .075, .028, BOARD, s("su", e), up=X, **KB)
    for i in range(4): y = -D / 2 + t + (D - 2 * t) * (i + .5) / 4; beam(b, (-W / 2 + t, y, .565), (W / 2 - t, y, .565), (D - 2 * t) / 4 - .003, .030, BOARD, s("fl", i), up=Z, **KB)
    x0, x1, y0, y1 = -W / 2 + t + .002, W / 2 - t - .002, -D / 2 + t + .002, D / 2 - t - .002; top = MF._bed(b, x0, x1, y0, y1, .582, .195, s("ice"), .040); F = []
    for r_, y in enumerate((.345, .235, .125, .015, -.095, -.205, -.315)):                      # seven rows along the bin, each fish a little further to the side than the one behind it
        for i in range(2 if r_ < 6 else 1): F.append((-.655 + .140 * (r_ % 2) + (.012 * r_ if r_ < 6 else .42) + .600 * i + g.normal(0, .012), y + g.normal(0, .008) + .020 * i, -.13 + .07 * g.uniform(-1, 1) + .05 * (r_ == 6), g.uniform(.485, .545)))
    with fresh():
        for i, (x, y, a, L) in enumerate(F): MF.lay_mackerel(b, top, x, y, a, L, s("f", i), g.uniform(.01, .07), sink=.004, roll=g.uniform(24, 38))
    seg = [(A([x, y]), A([x + L * math.cos(a), y + L * math.sin(a)]), .044 * L / .4) for x, y, a, L in F]; dist = lambda q: min(np.linalg.norm(q - (p + (r - p) * np.clip((q - p) @ (r - p) / ((r - p) @ (r - p)), 0, 1))) - w for p, r, w in seg)
    def free(g):
        for _ in range(30):
            q = A([g.uniform(x0 + .025, x1 - .025), g.uniform(y0 + .025, y1 - .025)])
            if dist(q) > .010: return q
        return q
    MF.lumps(b, top, free, 330, s("i"), (.013, .029)); MF.lumps(b, lambda x, y: top(x, y) + .026, lambda g: (g.uniform(.34, x1 - .04), y1 - .04 - abs(g.normal(0, .13))), 64, s("j"), (.015, .031)); MF.lumps(b, lambda x, y: top(x, y) + .020, lambda g: (g.uniform(x0 + .03, x1 - .03), y0 + .03 + abs(g.normal(0, .02))), 34, s("k"), (.013, .026))
    E = lambda x, sy: [(x, sy * (D / 2 - .20), top(x, sy * (D / 2 - .20)) + .024), (x, sy * (D / 2 - .07), H + .004), (x, sy * (D / 2 + .004), H + .018), (x, sy * (D / 2 + .030), H - .07), (x, sy * (D / 2 + .034), H - .27)]
    weed_over(b, E(-.58, -1), X, s("w0"), .11, 24); weed_over(b, E(.60, 1), X, s("w1"), .12, 21); q = lambda y: [(W / 2 - .22, y, top(W / 2 - .22, y) + .024), (W / 2 - .08, y, H + .004), (W / 2 + .004, y, H + .018), (W / 2 + .030, y, H - .07), (W / 2 + .036, y, H - .30)]; weed_over(b, q(.10), Y, s("w2"), .22, 33)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, H)], pivot="middle of the bin on the ground", view=dict(az=-116, eye=1.95, fill=1.02, ground_z=0.), close=dict(at=(-.12, -.05, .82), dist=.92, az=-108, pitch=32), notes="Old plank bin on legs, 1.50 x 0.92 m, edge at 0.84 m, with thirteen big fresh mackerel (54 to 60 cm with the tail, blue backs) on lump ice and bladder weed over three edges. Fits where ORRA-0362_FishCounter_SilverMackerelInLumpIce of Batch_082 stands. Customers at -Y (Unreal: +Y). M_BM_ClearIce is see-through; where that costs too much give the slot an opaque pale blue material with roughness 0.1.")
def one_fish(seed):
    """Single big mackerel on its side, middle line straight."""
    b = PBuf()
    with fresh(): q = MF.mackerel_mesh(.48, seed, .035, lambda t: .0285 - .006 * t, roll=math.radians(10))
    q = q.xform(np.eye(3), (-.25, 0, 0)); b.merge(q); lo = min(V[:, 2].min() for V in b.V); [V.__isub__((0, 0, lo)) for V in b.V]; return res(b, [box_hull(-.25, .28, -.045, .045, 0, .055)], pivot="under the middle of the fish, on what it lies on", view=dict(az=-100, refs=False, eye=.42, lens=62, fill=.9, ground_z=0.), close=dict(at=(-.13, 0, .03), dist=.34, az=-100, pitch=34), notes="One fresh mackerel, 0.53 m with its tail, back towards +Y (Unreal: -Y). For the pan of ORRA-0363_HangingScale_PanWithFish, a board or a basket.")

def pan_scale(seed):
    """Hanging scale for the hand: long chain, brass spring balance with a worn grip ring, three long chains, wide beaten brass pan with one mackerel."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); loop(b, (0, 0, -.030), .030, .0056, Y, IRON, s("r0"), 26, 8); chain(b, path(0, [(0, 0, -.056), (0, 0, -.470)], 0, 14), .0056, s("c0")); loop(b, (0, 0, -.494), .025, .0052, X, IRON, s("r1"), 22, 8)
    lathe(b, [(0, -.006), (.012, -.006), (.014, .010), (.0275, .014), (.0290, .020), (.0285, .062), (.0300, .066), (.0300, .074), (.0285, .078), (.0290, .142), (.0275, .148), (.012, .152), (.0085, .170), (0, .170)], (0, 0, -.698), Z, 30, BRASS, s("body"), closed=False, grime=.3); loop(b, (0, 0, -.520), .012, .0036, Y, IRON, s("r2"), 18, 7)
    prism(b, [(-.007, -.030), (.007, -.030), (.007, .030), (-.007, .030)], (A([0, -.0275, -.588]), np.stack([X, Z, -Y], 1)), .003, IRON, s("slot")); beam(b, (-.012, -.0318, -.594), (.012, -.0318, -.594), .004, .0024, BRASS, s("ptr"), up=Z, chips=0.)
    zr = -.742; loop(b, (0, 0, zr), .032, .0050, Y, IRON, s("r3"), 24, 8); loop(b, (0, 0, -.712), .010, .0034, X, IRON, s("r4"), 16, 7); zp, Rp = -1.330, .235; q = [(0, 0), (.090, .001), (.160, .010), (.208, .032), (.229, .056), (.2350, .0585), (.2385, .0555), (.2410, .0575), (.2385, .0635), (.2320, .0655), (.2260, .0625)]; inn = [(.204, .0365), (.157, .0140), (.089, .0045), (0, .0035)]
    lathe(b, q + inn, (0, 0, zp), Z, 60, BRASS, s("pan"), closed=False, grime=.28, rfn=lambda th, rr: rr * (1 + .006 * np.sin(5 * th + 1) * (rr > .1)))
    for k in range(3): a = math.radians(90 + 120 * k + 20); e = A([math.cos(a), math.sin(a), 0]); p0, p1 = A([0, 0, zr - .030]) + e * .009, e * (Rp - .001) + Z * (zp + .070); chain(b, path(0, [p0, p1], 0, 16), .0038, s("c", k)); loop(b, p1 - Z * .003, .0090, .0024, np.cross(Z, e), BRASS, s("e", k), 16, 6)
    bowl = lambda x, y: zp + .0045 + .052 * min(1.15, math.hypot(x, y) / .226) ** 3.
    with fresh(): MF.lay_mackerel(b, bowl, -.262, -.040, .10, .47, s("fish"), .05, sink=.001, roll=26.)
    return res(b, [disc_hull(.24, zp, zp + .065, 12), box_hull(-.035, .035, -.035, .035, -.75, 0)], pivot="top of the upper ring: hang it on a hook or a pole; the underside of the pan is 1.33 m below", view=dict(small(-.70, 58, .84, .12), az=-112, ground=False), close=dict(at=(0, 0, -1.24), dist=.80, az=-108, pitch=22), notes="Hanging scale with a long chain, brass spring balance and a wide beaten brass pan, 0.48 m across, with one mackerel in it. 1.33 m long. For a swinging scale rotate it about the pivot.")

# ------------------------------------------------------------------ pears and greens
def tex_pear(out, n=1024):
    """Skin of one ripe pear: U once round, V from the flower end (0) to the stalk (1). Golden, a breath of green by the stalk, russet specks and patches."""
    y, x = np.mgrid[0:n, 0:n] / n; v = 1 - y; lo, mid, fine = fbm(n, 4, 4, 5, 8741), fbm(n, 24, 24, 4, 8742), fbm(n, 200, 200, 2, 8743); d1 = sstep(.21, .10, worley(n, 70, 8744)[0]); d2 = sstep(.17, .08, worley(n, 130, 8745)[0]); t = np.clip(.52 + .34 * lo + .16 * mid, 0, 1)
    rgb = ramp(t, [(0, (.540, .505, .130)), (.45, (.720, .650, .195)), (1, (.840, .765, .310))]); rgb = mix(rgb, ramp(t, [(0, (.400, .420, .110)), (1, (.620, .640, .200))]), .55 * sstep(.55, .95, v + .25 * lo) + .20 * sstep(.1, .5, fbm(n, 3, 3, 4, 8746))); rgb = mix(rgb, col(.780, .400, .130) * np.ones((n, n, 3), np.float32), .22 * sstep(.05, .5, fbm(n, 2, 3, 4, 8747)) * sstep(.1, .4, v) * sstep(.9, .6, v))
    rus = np.clip(sstep(.90, .985, v + .05 * mid) + sstep(.10, .02, v - .03 * mid) + .8 * sstep(.38, .60, fbm(n, 7, 6, 5, 8748)), 0, 1); rgb = mix(rgb, ramp(np.clip(.5 + .5 * mid, 0, 1), [(0, (.330, .215, .100)), (1, (.560, .400, .200))]), .72 * rus); rgb = mix(rgb, col(.400, .270, .110) * np.ones((n, n, 3), np.float32), np.clip(.62 * d1 + .40 * d2, 0, 1))
    finish(out, "SkinPearGolden", .30, rgb * (.97 + .05 * fine)[..., None], .10 * mid + .16 * rus * fine - .06 * d1, np.clip(.44 + .06 * mid + .22 * rus + .10 * d1, .3, .9), 0., ao_px=(2, 4))
PEAR = register_material("M_BM_SkinPearGolden", 1., tex_pear); core.PICTURES.add("M_BM_SkinPearGolden")
def pear(b, c, r, seed, up, fine=False):
    """Large golden pear with the shape of orra_market.fruit and a skin of its own."""
    q = PBuf(); om.fruit(q, c, r, "pear", seed, up, 18, True, fine=fine); k = q.mats.index(om.FOODM)
    for i, M in enumerate(q.M):
        m = np.asarray(M) == k; U_ = np.asarray(q.U[i], float).copy(); U_[m] = np.stack([(U_[m][..., 0] - 2.5 / 8) / .077 + .65, (U_[m][..., 1] - .515) / .47], -1); q.U[i] = U_
    q.mats[k] = PEAR; return b.merge(q)
LETT = tint_instance(ML.CHARD, "Lettuce", (1.55, 1.38, 1.10)); core.TILE_M.setdefault(LETT, 1.)
def lettuce_head(b, c, R, seed, n=15):
    """Loose lettuce: a rosette of broad crinkled leaves, upright in the middle, lying open outside."""
    q = PBuf(); g = np.random.default_rng(seed); ph = g.random()
    for i in range(n): f = i / (n - 1); L = R * (.92 + .22 * f) * g.uniform(.88, 1.1); ML.big_leaf(q, (0, 0, 0), i * 2.399963 + g.normal(0, .2), .10 + 1.02 * f ** .9, .012, L, L * g.uniform(.86, 1.05), 1, key_seed(seed, i), droop=.35 + .5 * f, ruffle=g.uniform(.17, .27), ph=(ph + i * .13) % 1, nt=9, na=8, bend=.02)
    q.mats[q.mats.index(ML.CHARD)] = LETT; return b.merge(q.xform(np.eye(3), A(c, float)))
def lining(b, a, c, H, flare, seed, top=.012):
    """Sackcloth laid into a basket, turned over the rim in a few soft folds."""
    n = 72; f = lambda z: 1 + (flare - 1) * (z / H) ** .8; u = np.linspace(0, 2 * np.pi, n + 1); w = .012 * np.sin(u * 7 + seed % 5) + .007 * np.sin(u * 13 + 1); G_ = []
    for z, k, dz in ((.030, .955, 0), (H * .35, .955, 0), (H * .7, .957, 0), (H * .95, .965, 0), (H + top + .010, .985, .3), (H + top + .016, 1.02, .4), (H + top + .004, 1.055, .7), (H - .020, 1.07, 1.4)): G_.append(np.stack([a * f(min(z, H)) * k * np.cos(u), c * f(min(z, H)) * k * np.sin(u), z + dz * w], 1))
    G_ = A(G_).transpose(1, 0, 2); G_[-1] = G_[0]; slab_grid(b, G_[::-1], .0022, JUTE, seed, grime=.3); return b
def tex_bag(out, n=1024):
    """Strong brown paper that has been crumpled, 0.5 m: broad soft dents, sharp pale folds between them, fine fibres."""
    lo, mid, fine = fbm(n, 4, 4, 4, 8751), fbm(n, 18, 18, 4, 8752), fbm(n, 240, 60, 2, 8753); d1, d2 = worley(n, 9, 8754)[:2]; e1, e2 = worley(n, 21, 8755)[:2]; f1, f2 = np.abs(d2 - d1), np.abs(e2 - e1); fold = np.clip(.8 * sstep(.050, .0, f1) * sstep(-.35, .2, lo) + .5 * sstep(.045, .0, f2) * sstep(-.15, .3, mid + lo), 0, 1); dent = .9 * f1 + .45 * f2
    rgb = ramp(np.clip(.50 + .26 * lo + .14 * mid + .22 * (dent - .25), 0, 1), [(0, (.355, .275, .185)), (.5, (.480, .385, .270)), (1, (.590, .490, .360))]); rgb = mix(rgb, col(.660, .565, .440) * np.ones((n, n, 3), np.float32), .22 * fold); finish(out, "BagPaper", .5, rgb * (1 + .07 * fine)[..., None], 2.6 * dent + .9 * fold + .25 * mid + .05 * fine, .82 + .05 * mid, 0., ao_px=(3, 8))
BAGP = register_material("M_BM_BagPaper", .5, tex_bag)
def drop(b, seed, x0, x1, y0, y1, zf, n, r0, kind="pear", zmax=9., lie=.55, oval=None):
    """Lets fruit fall one after the other into the lowest free place. Returns the balls."""
    g = np.random.default_rng(seed); B = []; m = 60; k_ = 1.27 if kind == "pear" else 1.
    for i in range(n):
        r = r0 * g.uniform(.86, 1.08); P = np.c_[g.uniform(x0 + r * k_, x1 - r * k_, m), g.uniform(y0 + r * k_, y1 - r * k_, m)]
        if oval: P = P[[(p[0] / (oval[0] - r * k_)) ** 2 + (p[1] / (oval[1] - r * k_)) ** 2 < 1 for p in P]]
        if not len(P): continue
        z = np.array([zf(*p) + r for p in P])
        for (a, c, h, q) in B: d = np.hypot(P[:, 0] - a, P[:, 1] - c); w = (r + q) * .95; z = np.maximum(z, np.where(d < w, h + np.sqrt(np.maximum(w * w - d * d, 0)), -9))
        j = int(np.argmin(z + .10 * np.hypot(P[:, 0], P[:, 1])))
        if z[j] + r > zmax: continue
        B.append((P[j, 0], P[j, 1], z[j], r)); up = unit([g.normal(0, 1), g.normal(0, 1), g.normal(.25, .25)]) if g.random() < lie else unit([g.normal(0, .4), g.normal(0, .4), 1.]); pear(b, (P[j, 0], P[j, 1], z[j]), r, key_seed(seed, i), up)
    return B
def leaf_mix(b, top, seed, n, L=(.075, .105), W=(.040, .054)):
    """Pear leaves that lie on and between the fruit."""
    g = np.random.default_rng(seed); q = [top[int(g.integers(len(top)))] for _ in range(n)]; P = A([[x + g.normal(0, .02), y + g.normal(0, .02), z + r * .92] for x, y, z, r in q]); a = g.uniform(0, 6.283, n); D = np.stack([np.cos(a), np.sin(a), g.uniform(.02, .40, n)], 1); leaves(b, P, D, Z + .35 * D, g.uniform(*L, n), g.uniform(*W, n), CELL["orchard"], LEAF_LONG, .45, shade=.1, sway=0., curl=.08)
def pear_crate(seed):
    b = PBuf(); W, D, H = .74, .50, .25; box_of(b, W, D, H, .004, key_seed(seed, "b"), 2, .020, .036)
    for i in range(4): y = -D / 2 + .020 + (D - .04) * (i + .5) / 4; beam(b, (-W / 2 + .020, y, .012), (W / 2 - .020, y, .012), (D - .04) / 4 - .004, .015, BOARD, key_seed(seed, "f", i), up=Z, **KB)
    B = drop(b, key_seed(seed, "p"), -W / 2 + .022, W / 2 - .022, -D / 2 + .022, D / 2 - .022, lambda x, y: .020, 104, .052, zmax=.43); top = [q for q in B if q[2] > H - .05]; leaf_mix(b, top, key_seed(seed, "l"), 26)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, H), box_hull(-W / 2 + .08, W / 2 - .08, -D / 2 + .06, D / 2 - .06, H, .39)], pivot="middle of the underside", view=dict(az=-116, refs=False, eye=.95, lens=46, fill=.95, ground_z=0.), close=dict(at=(.05, -.05, .30), dist=.58, az=-110, pitch=24), notes="Old plank crate, 0.74 x 0.50 m, heaped with large ripe pears (about 13 cm long), leaves between them.")
def bask(b, a, c, H, seed, flare=1.25, n=30, m=13, r=.0044):
    """Oval willow basket: half axes a, c at the foot, wider at the rim. Returns the half axes at a height."""
    f = lambda z: 1 + (flare - 1) * (z / H) ** .8; C = lambda u, t: A([a * f(t * H) * math.cos(2 * math.pi * u), c * f(t * H) * math.sin(2 * math.pi * u), .012 + (H - .012) * t]); wicker(b, C, n, m, seed, r, WILLOW, 1.15, 5); u = np.linspace(0, 2 * np.pi, 60, endpoint=False); plait(b, np.stack([a * flare * np.cos(u), c * flare * np.sin(u), 0 * u + H + .004], 1), .0068, seed + 1); plait(b, np.stack([a * 1.0 * np.cos(u), c * 1.0 * np.sin(u), 0 * u + .012], 1), .0062, seed + 2)
    pr = np.stack([a * .985 * np.cos(u), c * .985 * np.sin(u)], 1); prism(b, pr, (A([0, 0, .018]), np.eye(3)), .012, WILLOW, seed + 3, grime=.8); return lambda z: (a * f(z), c * f(z))
def pear_basket(seed):
    b = PBuf(); H = .20; bask(b, .215, .165, H, seed); B = drop(b, key_seed(seed, "p"), -.27, .27, -.21, .21, lambda x, y: .022, 46, .050, zmax=.36, oval=(.235, .180)); leaf_mix(b, [q for q in B if q[2] > .16], key_seed(seed, "l"), 13)
    return res(b, [disc_hull(.27, 0, H, 14)], pivot="middle of the foot", view=dict(az=-116, refs=False, eye=.72, lens=52, fill=.92, ground_z=0.), close=dict(at=(.0, -.04, .24), dist=.46, az=-112, pitch=24), notes="Oval willow basket, 0.54 x 0.42 m, with large pears and leaves.")
def greens_basket(seed):
    b = PBuf(); H = .27; bask(b, .260, .200, H, seed, 1.30, 34, 17); lining(b, .260, .200, H, 1.30, seed); g = np.random.default_rng(seed)
    for i, (x, y, z) in enumerate([(-.21, -.06, .19), (-.07, -.13, .19), (.09, -.13, .19), (.22, -.05, .19), (-.14, .09, .19), (.02, .12, .19), (.16, .09, .19), (-.07, .0, .245), (.09, -.01, .245)]): lettuce_head(b, (x, y, z), .150 * g.uniform(.9, 1.12), key_seed(seed, i))
    prism(b, np.stack([.305 * np.cos(np.linspace(0, 2 * np.pi, 40, endpoint=False)), .235 * np.sin(np.linspace(0, 2 * np.pi, 40, endpoint=False))], 1), (A([0, 0, .185]), np.eye(3)), .010, JUTE, seed + 9, grime=1.)
    return res(b, [disc_hull(.33, 0, H + .10, 14)], pivot="middle of the foot", view=dict(az=-116, refs=False, eye=.85, lens=50, fill=.92, ground_z=0.), close=dict(at=(.0, -.06, .32), dist=.55, az=-112, pitch=24), notes="Willow basket lined with sackcloth, 0.68 x 0.52 m, with nine heads of loose lettuce.")

# ------------------------------------------------------------------ counter
def paper_bag(seed):
    """Bag of strong brown paper, crumpled in many folds, sunk together a little, its neck gathered by hand, the mouth open and ragged."""
    b = PBuf(); g = np.random.default_rng(seed); W, D, H = .27, .185, .315; n = 120; zs = np.r_[0., .004, np.linspace(.016, H, 34)]; a = np.arange(n + 1) * 2 * np.pi / n; K = lambda z, v: np.interp(z / H, [0, .02, .14, .34, .55, .70, .80, .90, 1.], v)
    q, kx, ky = K(zs, [7., 6., 5., 3.6, 2.8, 2.4, 2.2, 2.2, 2.3]), K(zs, [.88, .94, 1.08, 1.16, 1.06, .82, .66, .72, .88]), K(zs, [.84, .92, 1.10, 1.22, 1.08, .72, .44, .50, .66]); e = lambda f, p: np.sign(f) * np.abs(f) ** (2 / p); c, s_ = np.cos(a)[:, None], np.sin(a)[:, None]
    G_ = np.stack([e(c, q[None]) * W / 2 * kx[None], e(s_, q[None]) * D / 2 * ky[None], np.broadcast_to(zs[None], (n + 1, len(zs)))], -1).copy(); t_ = np.clip(zs / H, 0, 1)[None]; tri = lambda x: np.abs((x % 1) - .5) * 4 - 1; P = G_ * A([1., 1., .8]); f = 0 * G_[..., 0]
    for k in range(17):                                                                      # folds: sums of flat facets that meet in sharp lines, fading in and out
        d = nrm(g.normal(size=(1, 3)) * A([[1., 1., .75]]))[0]; l = [.115, .075, .046][k % 3]; m = sstep(-.25, .45, noise3((P * 9 + k * 7.3).reshape(-1, 3), 11 + k).reshape(f.shape)); f += [.0092, .0060, .0036][k % 3] * tri((P @ d) / l + g.random()) * m
    gather = sstep(.52, .78, t_) * sstep(1.08, .84, t_); f = f * (.35 + .65 * sstep(.0, .12, t_)) + .0105 * gather * tri(a[:, None] / (2 * np.pi) * 13 + .18 * np.sin(a[:, None] * 2 + 1) + .5 * t_) + .006 * sstep(.86, 1., t_) * np.sin(a[:, None] * 5 + 2.)
    N = nrm(np.stack([G_[..., 0] / (W / 2) ** 2, G_[..., 1] / (D / 2) ** 2, 0 * f], -1).reshape(-1, 3)).reshape(G_.shape); G_ += N * f[..., None]; G_[..., 0] += .026 * t_ ** 2 + .008 * np.sin(t_ * 7); G_[..., 1] += .034 * t_ ** 2.2; G_[..., 2] += (sstep(.80, 1., t_) * (.020 * np.sin(a * 2 + 1.1) + .012 * np.sin(a * 5 + .4) + .008 * np.sin(a * 11))[:, None] - .022 * sstep(.15, .6, t_) * np.cos(a - 2.4)[:, None] * t_)
    G_[..., 2] = np.maximum(G_[..., 2], np.minimum(zs[None], .001)); G_[-1] = G_[0]; slab_grid(b, G_, .0010, BAGP, seed, grime=.12); prism(b, np.stack([e(np.cos(a[:-1]), 6.) * W / 2 * .86, e(np.sin(a[:-1]), 6.) * D / 2 * .82], 1), (A([0, 0, .0035]), np.eye(3)), .0025, BAGP, seed + 1)
    prism(b, np.stack([e(np.cos(a[:-1]), 3.) * W / 2 * .86, e(np.sin(a[:-1]), 3.) * D / 2 * .84], 1), (A([.010, .010, .175]), np.eye(3)), .010, BAGP, seed + 2, grime=1.)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, H)], pivot="middle of the foot", view=dict(az=-112, refs=False, eye=.55, lens=56, fill=.9, ground_z=0.), close=dict(at=(.01, .01, .20), dist=.46, az=-108, pitch=18), notes="Brown paper bag, full, crumpled, its neck gathered and still open, 0.31 x 0.22 x 0.33 m. For counters, baskets and tables.")
def brass_weight(seed):
    """Heavy brass weight with a knob on a worn block."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); beam(b, (-.085, 0, .019), (.085, 0, .019), .13, .038, BOARD, s("b"), up=Z, **KB); lathe(b, [(0, .038), (.044, .038), (.0465, .041), (.0465, .050), (.0445, .053), (.0445, .108), (.0465, .111), (.0465, .119), (.044, .1225), (.030, .1245), (.014, .1275), (.0105, .134), (.0125, .141), (.0195, .147), (.0225, .156), (.0195, .165), (.0110, .1705), (0, .1715)], (0, 0, 0), Z, 40, BRASS, s("w"), closed=False, grime=.35)
    for i, (x, y, r, h) in enumerate(((.063, -.030, .0125, .026), (.066, .012, .0095, .020))): lathe(b, [(0, .038), (r * .94, .038), (r, .0395), (r, .038 + h * .62), (r * .92, .038 + h * .66), (r * .35, .038 + h * .72), (r * .30, .038 + h * .82), (r * .52, .038 + h * .92), (r * .42, .038 + h), (0, .038 + h)], (x, y, 0), Z, 22, BRASS, s("s", i), closed=False, grime=.3)
    return res(b, [box_hull(-.085, .085, -.065, .065, 0, .038), disc_hull(.047, .038, .17, 10)], pivot="middle of the underside", view=dict(az=-112, refs=False, eye=.34, lens=62, fill=.86, ground_z=0.), close=dict(at=(0, 0, .10), dist=.30, az=-108, pitch=20), notes="Brass weight with a knob, 0.13 m high, and two small ones on a worn wooden block. For the counter beside the scale.")
def pail(seed):
    """Small stave pail with willow hoops."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); n = 13; R0, R1, H, t = .082, .098, .170, .011; R = lambda z: R0 + (R1 - R0) * z / H
    for i in range(n):
        a0, a1 = 2 * np.pi * i / n + .006, 2 * np.pi * (i + 1) / n - .006; h = H + g.uniform(-.003, .003); aa = np.linspace(a0, a1, 5); V = []; F = []; zs = (0., .02, .085, .15, h)
        for z in zs: V += [(np.cos(q) * R(z), np.sin(q) * R(z), z) for q in aa] + [(np.cos(q) * (R(z) - t), np.sin(q) * (R(z) - t), z) for q in aa[::-1]]
        I = np.arange(50).reshape(5, 10); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); caps = np.vstack([[[I[-1, k], I[-1, k + 1], I[-1, 8 - k], I[-1, 9 - k]] for k in range(4)], [[I[0, 9 - k], I[0, 8 - k], I[0, k + 1], I[0, k]] for k in range(4)]]); F = np.vstack([F, caps]); V = A(V, float); ang = np.tile(np.r_[aa, aa[::-1]] * R0, 5); uv = np.stack([V[:, 2] + i * .23, ang + (np.tile(np.r_[np.zeros(5), np.ones(5)], 5)) * .02], 1) / TILE_M[BOARD]; b.add(V, F, uv[F], np.tile(A([.15, 0, .6, g.uniform(.2, .8)], float), (50, 1)), BOARD)
    prism(b, disc2(R(.018) - t + .003, 30), (A([0, 0, .022]), np.eye(3)), .010, BOARD, s("f"), grime=.9)
    for z in (.034, .046, .128, .140): u = np.linspace(0, 2 * np.pi, 48, endpoint=False); tube(b, np.stack([(R(z) + .0035) * np.cos(u), (R(z) + .0035) * np.sin(u), 0 * u + z + .0015 * np.sin(3 * u + z * 90)], 1), .0052, WILLOW, 7, s("h", z), closed=True, grime=.6)
    return res(b, [disc_hull(.104, 0, H, 12)], pivot="middle of the foot", view=dict(az=-112, refs=False, eye=.40, lens=60, fill=.88, ground_z=0.), close=dict(at=(0, 0, .12), dist=.32, az=-108, pitch=26), notes="Small stave pail with willow hoops, 0.20 m wide, 0.17 m high, empty. For bait, ice or brine beside the fish.")
def disc2(r, n): a = np.arange(n) * 2 * np.pi / n; return np.stack([r * np.cos(a), r * np.sin(a)], 1)
ROWS = [(362, "FishBin_BigMackerel", fish_bin), (362, "Mackerel_BigSingle", one_fish), (361, "PearCrate_LargePears", pear_crate), (364, "PearBasket_Willow", pear_basket), (364, "LettuceBasket_Willow", greens_basket), (368, "PaperBag_BrownOpen", paper_bag), (363, "ChainScale_WideBrassPan", pan_scale), (363, "BrassWeight_OnBlock", brass_weight), (386, "StavePail_Small", pail)]
