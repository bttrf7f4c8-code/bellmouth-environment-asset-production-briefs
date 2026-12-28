"""V5, workshops after years of heavy use: ORRA-2321 to 2330."""
from ws_base import *


def dent_fn(spots):
    """Dents (u, v, radius, depth) for a sheet seen from the front."""
    return lambda u, v: sum(d * math.exp(-(((u - a) ** 2 + (v - c) ** 2) / r ** 2) * 1.4) for a, c, r, d in spots)
def dented_leaf(b, fr, w, h, t, mat, seed, spots, rim=.012, nu=22, nv=40):
    """Sheet-iron door on the frame fr = (origin lower left, axes): folded edge, dents pressed inwards."""
    O, R = A(fr[0], float), A(fr[1], float); f = dent_fn(spots); G = A([[O + R @ A([u, v, -f(u, v)]) for v in np.linspace(0, h, nv)] for u in np.linspace(0, w, nu)]); slab_grid(b, G, t, mat, seed, grime=.7)
    K = {**IP, "grime": .7}; [beam(b, O + R @ A(p), O + R @ A(q), rim, .016, mat, key_seed(seed, i), up=R[:, 2], **K) for i, (p, q) in enumerate((((0, .008, -.008), (w, .008, -.008)), ((0, h - .008, -.008), (w, h - .008, -.008)), ((.006, 0, -.008), (.006, h, -.008)), ((w - .006, 0, -.008), (w - .006, h, -.008))))]; return b

def battered_bench(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy, H, t = .98, .33, .82, .125; fn = bowl_fn([(-.55, -.18, .22, .12, .014), (.10, -.20, .30, .13, .011), (.62, .05, .18, .16, .010), (-.1, .15, .5, .08, .006)] + [(g.uniform(-.9, .9), g.uniform(-.28, .28), .035, .030, .006) for _ in range(16)])
    planks(b, -hx, hx, -hy, hy, H, t, 2, s("top"), TIMBER, HW, fn, .035, .006, (1.25, 1.)); fz = top_of(b)                               # two thick slabs on log legs
    for x in (-.72, .72):
        for k in (-1, 1): q = [(x * 1.06, k * .30, 0), (x * 1.02, k * .27, .35), (x, k * .22, H - t + .02)]; tube(b, path(s("lg", x, k), q, .003, 12), np.interp(np.linspace(0, 1, 12), [0, .5, 1], [.062, .056, .060]), BARK_OAK, 16, s("l", x, k))
        rod(b, (x * 1.03, -.29, .26), (x * 1.03, .29, .26), .024, TIMBER, s("rg", x), 12)
    rod(b, (-.76, .0, .262), (.76, .0, .262), .026, TIMBER, s("rl"), 12); [beam(b, (-.70, y, .300), (.72, y + .02, .300), .15, .024, TIMBER, s("sh", y), **HW) for y in (-.17, .0, .17)]
    for i, x in enumerate((-.93, -.90, -.86, -.80, -.795, -.74, .79, .84, .86, .92)): L = (.05, .11, .07, .03, .14, .06, .09, .04, .12, .06)[i]; yy = -hy + .003; zz = float(fz(x, yy + .02)[2]); kerf(b, x, yy - .004, zz - .001, L, min(.07, L * .8), s("k", i), .0038, g.uniform(-.12, .12))
    [spot(b, fz, x, y, rx, ry, s("st", i), m) for i, (x, y, rx, ry, m) in enumerate(((-.28, .10, .055, .045, CHAR), (.35, .17, .075, .05, CHAR), (.46, -.24, .05, .035, P_GREEN), (-.42, -.10, .032, .028, CREAM), (.02, .02, .025, .02, P_GREEN), (.80, .20, .06, .04, CREAM), (-.74, .20, .045, .04, CHAR)))]
    for x, y in ((-.30, .001), (.52, .001)): q = PBuf(); sweep(q, [(-.075, 0, .0), (-.074, 0, .010), (-.04, 0, .013), (.04, 0, .013), (.074, 0, .010), (.075, 0, .0)], Y, Z, .012, .008, IRON, s("dg", x), 8, 4.); b.merge(q.xform(rot("z", 1.571), A([x, y + .035, float(fz(x, .05)[2]) + .001])))                                  # iron dogs hold the split between the slabs
    bench_vise(b, (.80, -.17, H - .003), s("vi"), 0., .95); block(b, (.20, .16, .012), (.80, -.17, H - .004), np.eye(3), IRON, s("vp"), **IP)
    put(b, t_axe, (-.62, .06, float(fz(-.6, .06)[2]) + .030), unit([1, .35, 0]), Z, s("ax")); put(b, t_hammer, (-.05, -.12, float(fz(-.05, -.12)[2]) + .026), unit([1, -.4, 0]), Z, s("ha")); [bent_nail(b, (g.uniform(-.2, .4), g.uniform(-.1, .2)), fz, s("n", i)) for i in range(9)]
    [block(b, (g.uniform(.10, .22), .06, .035), (x, y, .020), rot("z", yw), TNEW, s("oc", i), **UW) for i, (x, y, yw) in enumerate(((-.85, -.42, .4), (.40, -.46, 1.9), (.25, .02, .2)))]; sawdust(b, (-.80, -.44, 0), .24, .11, .02, s("sd"))
    return res(b, [box_hull(-hx, hx, -hy, hy, H - t, H), box_hull(-.84, -.64, -.36, .36, 0, H - t), box_hull(.64, .84, -.36, .36, 0, H - t), box_hull(-.72, .74, -.25, .25, .25, .33), box_hull(.69, .91, -.36, -.02, H, H + .17)], pivot=FLOOR, view=dict(WV, az=-118, fill=.86), close=dict(at=(-.35, -.18, H), dist=1.15, az=-112, pitch=32), connections=[clearance(-.85)],
               notes="Old bench of two thick slabs on log legs, 1.96 x 0.66 m, top at 0.82 m: hollows where people have worked for years, saw cuts along the front edge, burn marks, paint, iron dogs over the split, an iron vise. Hollows are modelled, up to 14 mm deep. Collision is flat at 0.82 m.")
def bent_nail(b, p, fz, seed): g = np.random.default_rng(seed); a = g.uniform(0, 6.28); d = A([math.cos(a), math.sin(a), 0]); e = A([-d[1], d[0], 0]); o = A(p + (0,), float); o[2] = fz(*p)[2] + .0035; return tube(b, [o, o + d * .022, o + d * .040 + e * .010], .0019, IRON, 6, seed)

def scuffed_locker(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H = .92, .46, 1.86; hx = W / 2; f = -D; K = {**IP, "grime": .75}
    for k in (-1, 1): fd = dent_fn(((-.30, .5, .10, .010), (-.16, 1.2, .14, .012 if k > 0 else .004), (-.34, 1.55, .08, .008))); G = A([[(k * (hx - fd(y, z)), y, z) for z in np.linspace(.08, H, 36)] for y in (np.linspace(-D, 0, 16) if k > 0 else np.linspace(0, -D, 16))]); slab_grid(b, G, .003, GIRON, s("sd", k), grime=.7)
    prism(b, [(-hx, .08), (hx, .08), (hx, H), (-hx, H)], (A([0, -.004, 0]), YS), .003, GIRON, s("bk"), grime=.7); [prism(b, [(-hx, -D), (hx, -D), (hx, 0), (-hx, 0)], (A([0, 0, z]), X3), .003, GIRON, s("tb", z), grime=.8) for z in (.105, H + .002)]
    [beam(b, (-hx, y, z), (hx, y, z), .022, .024, GIRON, s("fh", y, z), **K) for y in (-D + .010, -.012) for z in (.09, H - .010)]; [beam(b, (x, y, 0), (x, y, H), .024, .024, GIRON, s("fv", x, y), up=X, **K) for x in (-hx + .011, hx - .011) for y in (-D + .011, -.013)]; beam(b, (0, -D + .012, .09), (0, -D + .012, H), .030, .014, GIRON, s("md"), up=X, **K)
    [prism(b, [(-hx + .01, -D + .03), (hx - .01, -D + .03), (hx - .01, -.012), (-hx + .01, -.012)], (A([0, 0, z]), X3), .003, LEAD, s("sh", z), grime=.9) for z in (.52, .94, 1.34)]; [beam(b, (-hx + .01, -D + .032, z - .008), (hx - .01, -D + .032, z - .008), .003, .018, LEAD, s("sl", z), up=Z, **K) for z in (.52, .94, 1.34)]
    w = hx - .026; h = H - .13; dL = ((.10, .30, .10, .012), (.30, .22, .07, .009), (.20, .95, .09, .011), (.33, 1.35, .06, .007)); dR = ((.12, .12, .13, .020), (.30, .40, .09, .013), (.08, .85, .07, .008), (.27, 1.50, .10, .010))
    dented_leaf(b, ((-hx + .022, -D - .004, .110), YS), w, h, .0030, GIRON, s("dl"), dL); a = -1.12; e = A([-math.cos(a), math.sin(a), 0]); R = np.stack([-e, Z, np.cross(-e, Z)], 1); Oh = A([hx - .022, -D - .006, .112]); dented_leaf(b, (Oh + e * w, R), w, h, .0030, GIRON, s("dr"), dR)                            # left door shut, right door hangs open
    for O, Q in ((A([-hx + .022, -D - .004, .110]), YS), (Oh + e * w, R)):
        for j in range(5): z = h - .16 - .032 * j; q = lambda u, v, d: O + Q @ A([u, v, d]); sweep(b, [q(.10, z, .001), q(.12, z, .006), q(w - .12, z, .006), q(w - .10, z, .001)], Q[:, 1], Q[:, 2], .016, .004, GIRON, s("vt", j, O[0]), 8, 3.)
    [lathe(b, [(0, -.030), (.0075, -.030), (.0075, .030), (0, .030)], (k * (hx - .012), -D - .010, z), Z, 12, IRON, s("hg", k, z), closed=False) for k in (-1, 1) for z in (.28, .98, 1.66)]
    beam(b, (-.055, -D - .008, 1.02), (.035, -D - .008, 1.02), .004, .034, IRON, s("hs"), up=Z, **K); loop(b, (.022, -D - .020, 1.02), .013, .004, X, IRON, s("lp"), 18, 8); beam(b, (-hx + .06, -D - .0065, 1.50), (-hx + .17, -D - .0065, 1.50), .001, .055, PAPER, s("lb"), up=Z, r=.0004, step=.05, amp=0.)
    for i, (k, x, z, r, hh) in enumerate(((GREENGLZ, .10, .94, .050, .13), (LEAD, .22, .94, .045, .11), (BRASS, .34, .94, .038, .16), (LEAD, .30, 1.34, .055, .14), (CREAM, .13, 1.34, .045, .10))): preserve_tin_(b, (x, -.20 - .05 * (i % 2), z + .0008), r, hh, s("tn", i), k)
    [folded(b, (.20, -.22, .522 + .04 * i), .30, .24, .042, 3, s("rg", i), (CANVAS, FLAX)[i]) for i in range(2)]; coil(b, (.20, -.22, .108), .13, .011, 4, 2, s("cl")); put(b, t_pliers, (.08, -.36, .948), unit([1, .2, 0]), Z, s("pl")); [bolt(b, (x, y, H + .004), Z, .007, seed) for x in (-.4, 0, .4) for y in (-.06, -D + .05)]
    crate(b, (-.16, -.22, H + .006), .42, .30, .18, .12, s("cr")); [rod(b, (-.26 + .06 * i, -.30, H + .03), (-.20 + .05 * i, -.10, H + .25), .011, (TIMBER, IRON, TNEW)[i % 3], s("cs", i), 10) for i in range(4)]
    return res(b, [box_hull(-hx, hx, -D, 0, 0, H), box_hull(hx - .10, hx + .22, -D - .42, -D, .08, H), box_hull(-.38, .06, -.38, -.06, H, H + .20)], pivot="floor, middle of the back edge, which stands against a wall", view=dict(WV, az=-122, fill=.86), close=dict(at=(.10, -D, 1.10), dist=1.25, az=-112, pitch=8), connections=[clearance(-1.15)],
               notes="Sheet-iron locker for tools and rags, green paint worn down to the metal, doors dented where carts have hit them; the right door hangs open and does not close any more. 0.92 x 0.46 m, 1.86 m high, 2.1 m with the crate on top. The open door reaches 0.45 m into the room. Doors do not move.")
def preserve_tin_(b, c, r, h, seed, mat): return rnd(b, [(0, 0), (r * .94, 0), (r, .004), (r, h - .003), (r * .97, h), (r * .93, h), (r * .93, .008), (0, .008)], c, mat, seed, 26, grime=.8)

def smith_rail(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx = .80; g = np.random.default_rng(seed)
    [beam(b, (-hx + g.uniform(-.02, .02), -.012, z), (hx + g.uniform(-.02, .02), -.012, z), .024, .172, TIMBER, s("bd", z), up=Z, **HW) for z in (.09, .27, .45, .63, .81)]; [beam(b, (x, -.027, .0), (x, -.027, .90), .018, .060, IRON, s("st", x), up=X, **IP) for x in (-.62, 0, .62)]; [bolt(b, (x, -.030, z), -Y, .010, seed) for x in (-.62, 0, .62) for z in (.09, .27, .45, .63, .81)]
    for z in (.76, .34): beam(b, (-hx, -.100, z), (hx, -.100, z), .008, .034, IRON, s("rl", z), up=Z, **IP); [beam(b, (x, -.034, z), (x, -.104, z), .010, .030, IRON, s("rb", x, z), up=Z, **IP) for x in (-.62, 0, .62)]                                                                       # two flat rails the tools hang on
    for i, x in enumerate((-.72, -.555, -.40, -.25)): q = PBuf(); t_tongs(q, s("tg", i), .46 + .04 * (i % 3)); b.merge(q.xform(np.stack([-Z, X, -Y], 1) if i % 2 else np.stack([-Z, -X, Y], 1), A([x, -.117, .785])))
    for i, (x, fn, L) in enumerate(((-.08, t_hammer, .34), (.10, t_hammer, .30), (.28, t_mallet, .32))): put(b, fn, (x, -.128, .46), Z, X if i % 2 else -X, s("hm", i), L=L); [rod(b, (x + e * .020, -.100, .740), (x + e * .020, -.158, .744), .0045, IRON, s("hk", i, e), 8) for e in (-1, 1)]
    for i, x in enumerate((.40, .50, .60, .70)): punch(b, (x, -.121, .765), .22 + .03 * (i % 3), s("pn", i), i)
    for i, x in enumerate((-.70, -.60, -.50)): put(b, t_file, (x, -.114, .36), -Z, -Y, s("fl", i), L=.24 + .03 * i); [hook_ring(b, x, .345, s("hr", i))]
    put(b, t_caliper, (-.26, -.112, .345), -Z, -Y, s("ca"), R=.075); lathe(b, [(0, 0), (.060, 0), (.062, .004), (.062, .008), (.012, .010), (0, .010)], (.0, -.106, .245), -Y, 26, STEELW, s("dc"), closed=False); rod(b, (0, -.100, .335), (0, -.108, .245), .004, IRON, s("dh"), 8)
    leather_apron(b, (.44, -.112, .352), s("ap")); grease = [(-.6, .55, .10, .16), (.05, .60, .12, .12), (.45, .60, .10, .15), (.0, .20, .16, .06)]
    for i, (x, z, rx, rz) in enumerate(grease): q = PBuf(); stain(q, (0, 0, 0), rx, rz, s("gr", i), STOVE, .0006, 30); b.merge(q.xform(YS, A([x, -.0275, z])))
    return res(b, [box_hull(-hx - .02, hx + .02, -.03, 0, 0, .90), box_hull(-hx, hx, -.15, -.03, .28, .80), box_hull(.24, .64, -.17, -.10, -.36, .36)], pivot="wall plane, middle of the lower edge; hang it with that edge at 0.95 m", view=hung(.32, 60, .84, .30, az=-108), close=dict(at=(-.25, -.08, .58), dist=.95, az=-108, pitch=4),
               notes="Tool wall of a smithy: sooty boards, two flat iron rails polished by use, tongs, hammers, punches, files and a leather apron hung straight on the iron. 1.6 m wide, 0.9 m high, the apron hangs 0.35 m lower. Black smears mark where greasy hands reach.")
def punch(b, p, L, seed, i): p = A(p, float); lathe(b, [(0, 0), (.0085, .001), (.0085, L * .5), (.0062, L * .62), ((.0025, .0060, .0036, .0050)[i], L), (0, L)], p, -Z, 10, IRON, seed, closed=False, grime=.6); return loop(b, p + A([0, .010, -.002]), .013, .0028, Z, IRON, seed + 1, 16, 6)
def hook_ring(b, x, z, seed): return loop(b, (x, -.110, z + .002), .012, .0026, X, IRON, seed, 16, 6)
def leather_apron(b, p, seed):
    p = A(p, float); u = np.linspace(-1, 1, 21); v = np.linspace(0, 1, 24); G = A([[(q * np.interp(w, [0, .16, .30, .40, 1], [.05, .11, .13, .19, .20]) + .006 * math.sin(w * 8), -.010 - .018 * w * (1 + math.sin(q * 6 + w * 2)) * .8, .005 - .70 * w - .02 * q * q * w) for w in v] for q in u]); sheet(b, (G + p)[::-1], BROWNL, seed, .0042, grime=.75)
    [tube(b, path(seed, [p + A([k * .045, -.012, 0]), p + A([k * .030, .0, .030]), p + A([0, .013, .046])], 0, 12), .0035, BROWNL, 7, seed + 2 + k) for k in (-1, 1)]; return b

def triple_sawbuck(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); HK = {**HW, "chips": .018}
    for i, x in enumerate((-.52, .02, .50)):
        for k in (-1, 1): z1 = .96 - .05 * g.random(); p0, p1 = A([x + .042 * k, k * .36, 0]), A([x + .042 * k, -k * .23, z1]); beam(b, p0, p1, .080, .080, TIMBER, s("x", i, k), up=X, **HK); hacks(b, p0, p1, k, s("hc", i, k), g)
        rod(b, (x - .10, 0, .562), (x + .10, 0, .562), .016, IRON, s("bo", i), 12); [lathe(b, [(0, 0), (.030, 0), (.030, .005), (0, .005)], (x + q * .083, 0, .562), X * q, 16, IRON, s("ws", i, q), closed=False) for q in (-1, 1)]
    [beam(b, (-.62, y, z), (.60, y, z + .01), .042, .095, TIMBER, s("rl", y), up=Z, **HK) for y, z in ((-.292, .20), (.292, .20))]; tube(b, [(-.60, .10, .335), (0, .103, .330), (.58, .098, .338)], .032, BARK_PALE, 12, s("pl"))
    L = PBuf(); tube(L, [(x, .008 * math.sin(x * 4), 0) for x in np.linspace(-.95, .80, 18)], .092 * (1 + .05 * np.sin(np.linspace(0, 11, 18))), BARK_PINE, 20, s("lg")); [cut_end(L, (x, .008 * math.sin(x * 4), 0), d, .089, s("ce", x)) for x, d in ((-.95, -1), (.80, 1))]; b.merge(L.xform(rot("y", .012), A([.0, 0, .742])))
    [sawdust(b, (x, y, 0), rx, ry, h, s("sd", x)) for x, y, rx, ry, h in ((-.78, -.03, .30, .26, .07), (.74, .02, .24, .22, .05))]
    for i in range(20): a = g.uniform(0, 6.28); x, y = g.uniform(-.95, .95), g.uniform(-.55, .55); block(b, (g.uniform(.05, .13), g.uniform(.025, .05), .010), (x, y, .008), rot("z", a), BARK_PINE if i % 3 else TNEW, s("bk", i), r=.002, step=.05, amp=.001)
    for i, (x, y, yaw, h) in enumerate(((-1.05, .38, .5, .22), (-1.20, .05, 1.8, .26))): q = PBuf(); tube(q, [(0, 0, 0), (0, 0, h * .5), (0, 0, h)], .100, BARK_PINE, 18, s("rd", i)); up_end(q, (0, 0, h), .097, s("re", i)); b.merge(q.xform(rot("z", yaw), A([x, y, 0])))
    return res(b, [box_hull(-.65, .65, -.36, .36, 0, .62), box_hull(-.95, .80, -.23, .23, .62, .92), box_hull(-1.30, -.95, -.05, .48, 0, .24)], pivot=FLOOR, view=dict(WV, az=-64, fill=.86), close=dict(at=(.35, -.12, .70), dist=1.05, az=-72, pitch=20), connections=[clearance(-.90)],
               notes="Sawbuck with three crosses for heavy logs, hacked by years of careless sawing: cuts on the upper arms, edges splintered, bark and sawdust all round. 1.25 m wide, 0.96 m high, log 1.75 m. Stand on either long side.")
def hacks(b, p0, p1, k, seed, g):
    """Saw cuts across the upper arm of a cross, on the edge that faces the log."""
    d = unit(p1 - p0); n = unit(np.cross(X, d)); n = n if n[1] * p1[1] < 0 else -n; u = unit(np.cross(d, n))
    for i in range(6): c = p1 - d * g.uniform(.05, .28) + n * .0402; w = g.uniform(.0025, .004); prism(b, ccw([(-.040, -w), (.040, -w + g.uniform(-.008, .008)), (.040, w + g.uniform(-.004, .004)), (-.040, w)]), (c, np.stack([X, np.cross(n, X), n], 1)), .001, SOOTB, seed + i)
def cut_end(b, c, d, r, seed): return lathe(b, [(0, -.012), (r * .985, -.012), (r * .985, -.001), (r * .95, .002), (0, .003)], A(c, float) + X * d * .003, X * d, 26, TNEW, seed, closed=False, grime=.45)
def up_end(b, c, r, seed): return lathe(b, [(0, -.012), (r * .985, -.012), (r * .985, -.001), (r * .95, .002), (0, .003)], A(c, float) + Z * .003, Z, 26, TNEW, seed, closed=False, grime=.45)

def dense(P, n): P = A(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, d[-1], n); return np.stack([np.interp(t, d, P[:, i]) for i in range(3)], 1)
def taut(Q):
    """Rope pulled tight over the points (y, z), down to the bearers on both sides."""
    H = [(-.012, .10)]
    for q in Q + [(.672, .10)]:
        while len(H) > 1 and (H[-1][0] - H[-2][0]) * (q[1] - H[-2][1]) - (H[-1][1] - H[-2][1]) * (q[0] - H[-2][0]) >= 0: H.pop()
        H.append(q)
    return H
def odd_boards(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); z = .11; M = (TIMBER, PINE, OILED, TIMBER, P_GREEN, TIMBER, PINE)
    [beam(b, (x, .0, .055), (x + .03, .66, .055), .12, .11, TIMBER, s("be", x), **HW) for x in (-.95, .0, .92)]; top = {}
    for j in range(5):
        y = .02 + g.uniform(0, .04); t = g.uniform(.026, .044); i = 0
        while y < .60 - .05 * j: w = g.uniform(.12, .20); L = g.uniform(1.7, 2.7); o = g.uniform(-.16, .16); R = rot("z", g.normal(0, .012)); block(b, (L, w, t - .004), (o, y + w / 2, z + t / 2), R, M[(j * 3 + i) % 7], s("b", j, i), **{**HW, "step": (.16, .05, .05), "bow": .006, "r": .006, "amp": .0016}); top[(j, i)] = (o, y + w / 2, z + t); y += w + .008; i += 1
        z += t
    fz = top_of(b)
    for i in range(11): x, y = g.uniform(-.75, .75), g.uniform(.10, .36); spot(b, fz, x, y, g.uniform(.02, .06), g.uniform(.012, .026), s("mo", i), (LIME, LIME, CREAM)[i % 3], .0012, 18)                                                   # mortar and paint from the last job
    for i in range(12): x, y = g.uniform(-.8, .8), g.uniform(.10, .38); p = A(fz(x, y)); e = g.normal(0, .35, 2); rod(b, p - Z * .004, p + A([e[0] * .02, e[1] * .02, .022]), .0016, IRON, s("nl", i), 6); lathe(b, [(0, 0), (.0042, 0), (.0042, .0014), (0, .0016)], p + A([e[0] * .02, e[1] * .02, .022]), Z, 8, IRON, s("nh", i), closed=False)
    for i, (x, L, a) in enumerate(((-.55, 2.3, .20), (.62, 1.9, .24))): beam(b, (x, -.42, .012), (x + .04, -.015, .43), .16, .032, (PINE, TIMBER)[i], s("ln", i), up=unit([0, -1, 1]), **HW)
    for x in (-.45, .55): P = [(x, *q) for q in taut([(y, float(fz(x, y)[2]) + .0095) for y in np.linspace(.03, .64, 40)])]; tube(b, dense(P, 46), .008, ROPE, 8, s("r", x))
    return res(b, [box_hull(-1.35, 1.35, .0, .68, 0, z), box_hull(-.66, .75, -.45, .02, 0, .30)], pivot="ground level, middle of the front edge of the stack", view=dict(WV, az=-116, fill=.88), close=dict(at=(.1, .10, z), dist=1.15, az=-106, pitch=26),
               notes="Stack of boards that have been used before: odd lengths and widths, mortar and paint on them, nails still standing up, tied down with two ropes on three beams. About 2.7 x 0.7 m, 0.30 m high, two boards lean in front. The nails are not walkable ground.")

def kicked_offcuts(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); q = PBuf(); W, D, H = .56, .40, .30
    for i, z in enumerate((.055, .155, .250)): [beam(q, (-W / 2, y, z), (W / 2, y, z), .012, .078, TIMBER, s("a", y, i), up=Z, **HW) for y in (D / 2 - .006,)]; i != 1 and beam(q, (-W / 2, -D / 2 + .006, z), (W / 2 - (.20 if i == 2 else 0), -D / 2 + .006, z), .012, .078, TIMBER, s("f", i), up=Z, **HW); beam(q, (-W / 2 + .006, -D / 2, z), (-W / 2 + .006, D / 2, z), .012, .078, TIMBER, s("l", i), up=Z, **HW)
    [beam(q, (x, y, .01), (x, y, H), .030, .030, TIMBER, s("p", x, y), up=X, **HW) for x in (-W / 2 + .028, W / 2 - .02) for y in (-D / 2 + .027, D / 2 - .027)]; [beam(q, (-W / 2, y, .009), (W / 2, y, .009), .085, .014, TIMBER, s("bt", y), **HW) for y in (-.15, -.05, .05, .15)]; b.merge(q.xform(rot("z", .22), A([-.14, .06, 0])))
    [beam(b, p, p1, .012, .078, TIMBER, s("br", i), up=Z if i else unit([0, .5, 1]), **HW) for i, (p, p1) in enumerate((((.20, -.02, .042), (.34, .24, .040)), ((.10, -.36, .007), (.55, -.44, .007))))]                                                                                           # the end that was kicked out
    M = (TIMBER, PINE, OILED, TIMBER, TNEW, P_GREEN); RR = rot("z", .22)
    for i in range(16): L = g.uniform(.18, .42); x, y = g.uniform(-.14, .10), g.uniform(-.12, .12); z = .045 + .040 * (i // 3); block(b, (L, g.uniform(.03, .065), g.uniform(.02, .034)), RR @ A([x, y, z]) + A([-.14, .06, 0]), RR @ rot("z", g.normal(0, .10)) @ rot("y", g.normal(0, .06)), M[i % 6], s("in", i), **{**HW, "r": .004, "amp": .0012, "step": (.09, .04, .04)})
    fall = [(.34, .10, .4), (.46, -.06, 1.2), (.40, .28, 2.4), (.60, .10, .1), (.30, -.22, 2.9), (.66, .32, 1.7), (.74, -.14, .7), (.02, -.36, .3), (.84, .14, 2.2)]
    for i, (x, y, a) in enumerate(fall): L = g.uniform(.16, .36); h = g.uniform(.022, .034); block(b, (L, g.uniform(.035, .07), h), (x, y, h / 2 + .001), rot("z", a), M[(i + 2) % 6], s("ot", i), **{**HW, "r": .004, "amp": .0012, "step": (.09, .04, .04)})
    [beam(b, p, p1, .05, .026, m, s("tp", i), up=Z, **HW) for i, (p, p1, m) in enumerate((((.28, .02, .055), (.62, .20, .046), TIMBER), ((.36, .30, .050), (.58, -.02, .044), PINE)))]; curls(b, .2, .8, -.3, .3, 0, 5, s("cu")); [bent_nail(b, (g.uniform(.1, .8), g.uniform(-.3, .3)), lambda x, y: (x, y, .0), s("nl", i)) for i in range(7)]
    return res(b, [box_hull(-.46, .20, -.24, .34, 0, .32), box_hull(.20, .92, -.26, .38, 0, .07)], pivot="on the floor, middle of the heap", view=small(.16, 54, .86, .42, az=-122), close=dict(at=(.20, -.02, .10), dist=.95, az=-112, pitch=30),
               notes="Crate of offcuts that somebody has kicked over: one end is broken out, pieces with old paint and nails lie across the floor. 1.4 x 0.85 m, crate 0.30 m high. One mesh; the pieces cannot be picked up singly.")

def bottle_kiln(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); H = 3.15; Z_ = [0, .25, 1.15, 1.6, 2.1, 2.55, 2.95, 3.15]; R_ = [1.10, 1.13, 1.12, 1.00, .72, .50, .43, .46]; Rz = lambda z: float(np.interp(z, Z_, R_)); f = -np.pi / 2; ha = .30; zd = 1.02
    door = lambda a, z: abs((a - f + np.pi) % (2 * np.pi) - np.pi) < ha * math.sqrt(max(0., 1 - (max(0., z - .72) / (zd - .72 + .001)) ** 2)) and z < zd
    zs = np.r_[np.arange(0, H, .035), H]; th = np.linspace(0, 2 * np.pi, 161)[:-1]; G = A([[((Rz(z) - (.26 if door(a, z) else .012)) * math.cos(a), (Rz(z) - (.26 if door(a, z) else .012)) * math.sin(a), z) for z in zs] for a in np.r_[th, th[:1]]])
    shell_(b, G, s("co"), [[door(a, z) or door(a + th[1], z) or door(a, z + .035) or door(a + th[1], z + .035) for z in zs[:-1]] for a in th])                                                                                               # mortar core; the doorway is a deep niche
    S, P, F = [], [], []; gl = np.random.default_rng(s("li"))                                                                                                              # fire-brick lining of that niche: back wall, jambs, arch
    for i in range(int(zd / .074) + 1):
        z = (i + .5) * .074
        for a in np.arange(f - ha - .13 + .118 * (i % 2), f + ha + .14, .236): e = A([math.cos(a), math.sin(a), 0]); S.append((.200, .06, .063)); P.append(e * (.866 + gl.normal(0, .002)) + Z * z); F.append(np.stack([np.cross(Z, e), -e, Z], 1))
        for sg in (-1, 1) if z < .72 else ():
            a = f + sg * (ha + .004); e = A([math.cos(a), math.sin(a), 0]); t = np.cross(Z, e)
            for c_, w_ in ((.985, .205),) if i % 2 else ((.935, .100), (1.045, .100)): S.append((w_, .05, .063)); P.append(e * c_ + t * gl.normal(0, .0015) + Z * z); F.append(np.stack([e, t, Z], 1))
    for q in np.linspace(0, np.pi, 14): a, z = f + (ha + .006) * math.cos(q), .72 + .306 * math.sin(q); e = A([math.cos(a), math.sin(a), 0]); d = unit(np.cross(Z, e) * math.cos(q) + Z * math.sin(q)); S.append((.05, .205, .066)); P.append(e * .985 + Z * z); F.append(np.stack([d, e, np.cross(d, e)], 1))
    lobox(b, A(S), A(P), A(F), SOOTB, s("li"), .003, .5)
    S, P, F, M_ = [], [], [], []; h = .074; n_ = int(H / h)
    for i in range(n_):
        z = (i + .5) * h; r = Rz(z); n = max(8, int(round(2 * np.pi * r / .232))); sl = math.atan2(Rz(z - .05) - Rz(z + .05), .10)
        for j in range(n):
            a = (j + .5 * (i % 2)) * 2 * np.pi / n
            if door(a, z) or door(a + .07 / r, z) or door(a - .07 / r, z): continue
            e = A([math.cos(a), math.sin(a), 0]); t = A([-e[1], e[0], 0]); u = Z * math.cos(sl) + -e * math.sin(sl); S.append((2 * np.pi * r / n - .011, .09, h - .011)); P.append(e * (r - .040 + g.normal(0, .0025)) + Z * z); F.append(np.stack([t, np.cross(u, t), u], 1)); M_.append(g.random() < np.interp(z, [1.5, 2.9], [.02, .85]) + (.75 if z > .85 and z < 1.75 and abs((a - f + np.pi) % (2 * np.pi) - np.pi) < .42 else 0))
    S, P, F, M_ = A(S), A(P), A(F), A(M_); [lobox(b, S[k], P[k], F[k], mt, s("br", i), .003, .5) for i, (k, mt) in enumerate(((~M_, BRICK), (M_, SOOTB)))]
    for i, t in enumerate(np.linspace(0, np.pi, 12)):                                                                                                                                              # ring of upright bricks round the door
        a, z = f + (ha + .055) * math.cos(t), .72 + .36 * math.sin(t); e = A([math.cos(a), math.sin(a), 0]); r = Rz(z); d = unit(A([-e[1], e[0], 0]) * math.cos(t) + Z * math.sin(t)); lobox(b, A([[.115, .11, .062]]), (e * (r - .020) + Z * z)[None], np.stack([d, -e, np.cross(d, -e)], 1)[None], SOOTB if 2 < i < 9 else BRICK, s("ar", i), .003, .5)
    sill = Rz(.0) - .05; [brick_loose(b, (-.24 + .235 * (i % 2) + .115 * (j % 2) + g.normal(0, .004), -(sill - .10) + g.normal(0, .004), .036 + .073 * j), g.normal(0, .02), s("dp", i, j), (BRICK, SOOTB)[int(g.random() < .3)]) for j in range(6) for i in range(3) if -.30 < -.24 + .235 * i + .115 * (j % 2) < .30 and (j < 4 or i == 0)]                                    # door half bricked up
    for z in (.42, 1.20, 1.72): r = Rz(z) + .012; band(b, r, z - .030, z + .030, .008, s("bd", z), (0, 0, 0), Z, 72, IRON) if z > 1.1 else hoop_gap(b, r, z, f, ha + .10, s("bg")); a = f + .72; e = A([math.cos(a), math.sin(a), 0]); t = A([-e[1], e[0], 0]); [block(b, (.016, .050, .058), e * (r + .026) + t * q + Z * z, np.stack([-t, e, Z], 1), IRON, s("lg", z, q), **IP) for q in (-.045, .045)]; rod(b, e * (r + .034) - t * .085 + Z * z, e * (r + .034) + t * .085 + Z * z, .010, IRON, s("ty", z), 10)
    for i, a in enumerate((f - 1.15, f + 1.15)): fire_mouth(b, a, Rz(.2), s("fm", i))
    band(b, .478, H - .05, H + .02, .02, s("cp"), (0, 0, 0), Z, 48, SOOTB); lathe(b, [(.468, H + .012), (.375, H + .012), (.355, 2.72), (.44, 2.45), (0, 2.30)], (0, 0, 0), Z, 48, SOOTB, s("fl"), closed=False, grime=.9)                    # sooty flue inside the neck
    for i in range(16):                                                                                                                                                                           # glaze that ran down beside the door
        a = f + (1 if i % 3 else -1) * g.uniform(.44, .74); z0 = g.uniform(.72, 1.05); L = g.uniform(.08, .42); zz = np.linspace(z0, z0 - L, 9); aa = a + .010 * np.sin(zz * 30 + i); Q = A([[(Rz(z) + .0085) * math.cos(q), (Rz(z) + .0085) * math.sin(q), z] for q, z in zip(aa, zz)]); tube(b, Q, np.r_[.004, np.full(7, g.uniform(.0035, .006)), .0085], (GREENGLZ, GREENGLZ, CREAM)[i % 3], 7, s("gl", i))
    for i, (x, y, w, dz) in enumerate(((1.02, -1.10, .36, 0), (1.03, -1.09, .35, .052), (1.01, -1.11, .36, .104))): block(b, (w, .30, .030), (x, y, .017 + dz), rot("z", .3 + .05 * i), CLAYT, s("sh", i), r=.004, step=(.06, .06, .03), amp=.001); [block(b, (.03, .03, .022), (x + p * .13, y + q * .10, .043 + dz), np.eye(3), CLAYT, s("st", i, p, q), r=.002, step=.03, amp=.0) for p in (-1, 1) for q in (-1, 1) if i < 2]          # kiln shelves with their props
    [ware_drip(b, x, y, z, s("wd", i), i) for i, (x, y, z) in enumerate(((.98, -1.10, .136), (1.12, -1.05, .136)))]; sawdust_ash(b, (-.88, -1.24, 0), .26, .18, .07, s("as")); [brick_loose(b, (x, y, z), a, s("lb", i)) for i, (x, y, z, a) in enumerate(((.30, -1.36, .034, .3), (.52, -1.30, .034, 1.2), (.40, -1.34, .100, .7)))]; split_logs(b, (-1.42, -.62, 0), .42, s("wl"), 3, .055)
    return res(log_ends(b, TIMBER), [disc_hull(1.14, 0, 1.6, 12), disc_hull(.88, 1.6, 2.1, 12), disc_hull(.60, 2.1, H, 10), box_hull(.80, 1.24, -1.30, -.90, 0, .22)], pivot="centre of the kiln at ground level; the door looks to -Y (Unreal: +Y)", view=dict(WV, az=-108, fill=.88), close=dict(at=(.10, -1.05, .80), dist=1.9, az=-102, pitch=10), connections=[clearance(-2.1), ("smoke", (0, 0, H), (0, 0, 1))],
               notes="Bottle-shaped kiln that has been fired for many years: soot above the door and on the neck, glaze runs, three tightened iron bands, two fire mouths, a sooty brick lining behind the doorway, the doorway half closed with loose bricks. 3.17 m high, 2.3 m across, 3.2 x 2.6 m with the shelves, bricks and wood beside it. It is not hot and has no light in it. The doorway is a niche 0.25 m deep, not a room.")
def shell_(b, G, seed, dark):
    """Mortar core; the cells inside the doorway get the sooty material."""
    n, m = G.shape[0] - 1, G.shape[1] - 1; D = A(dark); q = PBuf(); slab_free(q, G, seed); q.mats = q.mats + [SOOTB]; q.M[-1] = np.where(D.ravel(), len(q.mats) - 1, q.M[-1]); return b.merge(q)
def slab_free(q, G, seed):
    n, m = G.shape[0] - 1, G.shape[1] - 1; V = G.reshape(-1, 3); I = np.arange(len(V)).reshape(n + 1, m + 1); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); a = np.linspace(0, 6.8, n + 1); z = np.cumsum(np.r_[0, np.linalg.norm(np.diff(G[0], axis=0), axis=1)]); W = np.stack(np.meshgrid(a, z, indexing="ij"), -1).reshape(-1, 2); return q.add(V, F, W[F], vcol(V, seed, .6), GRIT)
def brick_loose(b, c, yaw, seed, mat=BRICK): return block(b, (.215, .10, .062), c, rot("z", yaw), mat, seed, r=.004, step=(.05, .05, .03), amp=.0015, grime=.5)
def hoop_gap(b, r, z, a0, w, seed):
    """Iron band that stops at both sides of the doorway, held by a bolt plate."""
    a = np.linspace(a0 + w, a0 + 2 * np.pi - w, 72); P = np.stack([r * np.cos(a), r * np.sin(a), 0 * a + z], 1); sweep(b, P, Z, np.stack([np.cos(a), np.sin(a), 0 * a], 1), .060, .012, IRON, seed, 8, 5., .6); return [block(b, (.05, .014, .11), P[k] + unit(P[k] * A([1, 1, 0])) * .006, rot("z", a[k] + np.pi / 2), IRON, seed + i, **IP) for i, k in enumerate((0, -1))]
def fire_mouth(b, a, r, seed):
    """Brick box in front of the kiln wall with an iron door."""
    e = A([math.cos(a), math.sin(a), 0]); t = A([-e[1], e[0], 0]); R = np.stack([t, e, Z], 1); R = R if np.linalg.det(R) > 0 else np.stack([-t, e, Z], 1); q = PBuf(); g = np.random.default_rng(seed); S, P = [], []
    for j in range(6):
        for x in (-.20, .20): [(S.append((.10, .215, .062)), P.append((x, .02 + .115 + .225 * i - .11 * (j % 2), .036 + .073 * j))) for i in range(2)]
    [(S.append((.24, .30, .062)), P.append((x, .06, .036 + .073 * 6))) for x in (-.125, .125)]; lobox(q, A(S), A(P), np.repeat(np.eye(3)[None], len(S), 0), BRICK, seed, .003, .5); block(q, (.32, .20, .40), (0, .02, .22), np.eye(3), SOOTB, seed + 1, r=.01, step=.08, amp=.002)
    prism(q, [(-.145, .06), (.145, .06), (.145, .36), (-.145, .36)], (A([0, .155, 0]), np.stack([-X, Z, Y], 1)), .010, IRON, seed + 2, grime=.7); [beam(q, (-.16, .160, z), (.13, .160, z), .010, .030, IRON, seed + 3, up=Z, **IP) for z in (.13, .29)]; rod(q, (.08, .165, .21), (.08, .215, .21), .008, IRON, seed + 4, 10); lathe(q, [(0, -.004), (.018, .002), (.018, .012), (0, .018)], (.08, .21, .21), Y, 14, IRON, seed + 5, closed=False)
    prism(q, [(-.15, .0), (.15, .0), (.15, .06), (-.15, .06)], (A([0, .13, 0]), np.stack([-X, Z, Y], 1)), .02, CHAR, seed + 6); return b.merge(q.xform(R, e * (r - .02)))
def ware_drip(b, x, y, z, seed, i): (vessel(b, (x, y, z), .055, .14, .006, GREENGLZ, seed, n=26) if i else crock(b, (x, y, z), .06, .15, seed, CREAM, None))
def sawdust_ash(b, c, rx, ry, h, seed): q = PBuf(); sawdust(q, c, rx, ry, h, seed); q.mats = [LIME if m == DUST else m for m in q.mats]; return b.merge(q)

def mud_wheel(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); W, D, H = 1.30, .84, .72; hx, hy = W / 2, D / 2; cx = .16; K = {**HW, "grime": .8}
    [beam(b, (x, y, 0), (x, y, H + (.13 if x < 0 else 0)), .085, .085, TIMBER, s("lg", x, y), up=X, **K) for x in (-hx + .05, hx - .05) for y in (-hy + .05, hy - .05)]; [beam(b, (-hx, y, z), (hx, y, z), .045, .10, TIMBER, s("rl", y, z), up=Z, **K) for y in (-hy + .05, hy - .05) for z in (.12, H - .06)]; [beam(b, (x, -hy, z), (x, hy, z), .045, .10, TIMBER, s("rc", x, z), up=Z, **K) for x in (-hx + .05, hx - .05) for z in (.22, H - .16)]; beam(b, (cx, -hy, .115), (cx, hy, .115), .11, .07, TIMBER, s("sl"), **K)
    rnd(b, [(0, .215), (.395, .220), (.415, .232), (.420, .300), (.405, .318), (0, .325)], (cx, 0, 0), LIME, s("fw"), 56, grime=.7)                                                                 # stone flywheel, kicked with the foot
    rod(b, (cx, 0, .14), (cx, 0, H + .02), .022, IRON, s("sh"), 16); zt = H + .055; rnd(b, [(0, zt - .045), (.155, zt - .042), (.160, zt - .036), (.160, zt - .006), (.154, zt), (0, zt)], (cx, 0, 0), OILED, s("hd"), 44, grime=.7)
    for i, (y0, y1) in enumerate(((-hy, -.185), (.185, hy))): planks(b, cx - .30, hx, y0, y1, H, .030, 2, s("tb", i), TIMBER, K)
    [beam(b, (x, -.185, H - .015), (x, .185, H - .015), w, .030, TIMBER, s("tc", x), **K) for x, w in ((cx - .235, .13), (hx - .07, .14))]; [beam(b, p, q, .026, .15, TIMBER, s("sb", i), up=Z, **K) for i, (p, q) in enumerate((((cx - .30, hy - .012, H + .075), (hx, hy - .012, H + .075)), ((hx - .012, hy - .03, H + .075), (hx - .012, -hy + .05, H + .075))))]                                    # splash boards behind and on the right
    seat = PBuf(); block(seat, (.34, .70, .045), (0, 0, 0), np.eye(3), TIMBER, s("se"), **{**K, "step": .06}); b.merge(seat.xform(rot("y", .16), A([-hx + .10, 0, H + .165])))                      # sloping seat board
    [beam(b, (-hx + .05, y, H + .125), (-hx + .28, y, H + .088), .05, .05, TIMBER, s("sb2", y), up=Z, **K) for y in (-hy + .05, hy - .05)]; beam(b, (-.22, -.26, .36), (-.22, .26, .36), .07, .05, TIMBER, s("fr"), **K); [beam(b, (-hx + .05, y, .36), (-.19, y, .36), .05, .05, TIMBER, s("fa", y), up=Z, **K) for y in (-.24, .24)]                                    # foot rest
    lathe(b, [(0, 0), (.098, 0), (.105, .02), (.088, .07), (.052, .125), (.02, .140), (0, .134)], (cx, 0, zt - .001), Z, 44, CLAY, s("lp"), closed=False, wet=.7); fz = top_of(b)
    for i in range(34):                                                                                                                                                                          # slip thrown off the wheel: rings on the table, runs on the boards
        a = g.uniform(0, 6.28); r = g.uniform(.19, .40); x, y = cx + r * math.cos(a), r * math.sin(a)
        if x < hx - .05 and x > cx - .28 and abs(y) < hy - .05 and abs(y) > .21: spot(b, fz, x, y, g.uniform(.012, .055), g.uniform(.010, .035), s("sp", i), CLAY, .0022, 14)
    for i in range(13): x = g.uniform(cx - .25, hx - .08); z = H + g.uniform(.07, .145); L = g.uniform(.03, .10); tube(b, [(x, hy - .0275, z), (x + .003, hy - .0275, z - L * .5), (x, hy - .0275, z - L)], [.003, .004, .006], CLAY, 6, s("rn", i)); q = PBuf(); stain(q, (0, 0, 0), g.uniform(.012, .035), g.uniform(.010, .025), s("rs", i), CLAY, .002, 12); b.merge(q.xform(YS, A([x, hy - .0255, z])))
    for i in range(12): a = g.uniform(-2.6, -.5); q = PBuf(); stain(q, (0, 0, 0), g.uniform(.012, .04), g.uniform(.010, .03), s("fs", i), CLAY, .002, 12); b.merge(q.xform(t=A([cx + .30 * math.cos(a) * g.uniform(.4, 1.2), .28 * math.sin(a) * g.uniform(.4, 1.2), .3215])))
    vessel(b, (hx - .16, -hy + .14, H + .0002), .085, .13, .006, LEAD, s("wb"), n=30); water_disc(b, (hx - .16, -hy + .14, H + .095), .075, s("wa"), 22); blob(b, (cx + .02, -hy + .11, H + .022), (.045, .032, .024), CLAY, s("c1"), 2, .12, 2.); [blob(b, (hx - .13 + .02 * i, hy - .15 - .11 * i, H + .045), (.062, .055, .050), CLAY, s("c2", i), 2, .10, 2., wet=.4) for i in range(2)]
    stain(b, (cx - .1, -.62, 0), .34, .13, s("fl"), CLAY, .003, 34); stain(b, (cx + .45, -.58, 0), .10, .06, s("f2"), CLAY, .003, 20)
    return res(b, [box_hull(-hx, hx, -hy, hy, .10, .24), box_hull(cx - .30, hx, -hy, hy, H - .10, H + .02), box_hull(-hx - .08, -hx + .28, -.35, .35, H + .10, H + .22)] + [box_hull(x - .05, x + .05, y - .05, y + .05, 0, H + .10) for x in (-hx + .05, hx - .05) for y in (-hy + .05, hy - .05)] + [disc_hull(.42, .21, .33, 12, (cx, 0)), disc_hull(.16, H, H + .17, 10, (cx, 0))], pivot="floor, middle of the frame; the potter sits on the board at -X and looks along +X", view=dict(WV, az=-122, fill=.86), close=dict(at=(cx, -.05, H + .06), dist=1.2, az=-116, pitch=28), connections=[("potter", (-hx + .10, 0, H + .19), (1, 0, 0))],
               notes="Kick wheel in a heavy timber frame: the potter sits on the sloping board and turns the stone wheel below with the foot. Clay everywhere: splashed boards, runs, a dried puddle on the floor. 1.36 m long, 0.84 m deep, wheel head at 0.775 m, seat about 0.89 m. Nothing turns.")

def clay_rack(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy, H = .78, .21, 1.86; K = {**HW, "grime": .8}; lv = (.22, .62, 1.02, 1.42)
    for x in (-hx, hx):
        [beam(b, (x, y, 0), (x + g.uniform(-.012, .012), y, H + g.uniform(-.02, .02)), .055, .062, TIMBER, s("up", x, y), up=X, **K) for y in (-hy, hy)]; [beam(b, (x, -hy - .06, z - .026), (x, hy + .06, z - .026), .040, .052, TIMBER, s("cr", x, z), up=Z, **K) for z in lv]
    [beam(b, (-hx - .05, hy + .045, z), (hx + .05, hy + .045, z + dz), .022, .085, TIMBER, s("bk", z), up=Z, **K) for z, dz in ((.42, .02), (1.72, -.015))]; beam(b, (-hx, hy + .068, .30), (hx, hy + .068, 1.62), .022, .075, TIMBER, s("br"), up=unit([-1, 0, 1.2]), **K)
    sag = {}
    for i, z in enumerate(lv):
        for j, y in enumerate((-.125, .125)):
            if (i, j) == (2, 0): continue
            d = (.030, .045, .038, .022)[i] * (1.15 if j else .9); q = PBuf(); block(q, (1.80, .235, .026), (0, 0, .013), np.eye(3), TIMBER, s("bd", i, j), **{**K, "step": (.10, .05, .03)}); fn = lambda x, d=d, z=z: z - d * np.clip(1 - (x / hx) ** 2, -.35, 1); b.merge(q.deform(lambda V, fn=fn, y=y: np.stack([V[:, 0], V[:, 1] + y, V[:, 2] + fn(V[:, 0])], 1))); sag[(i, j)] = fn
    q = PBuf(); block(q, (1.80, .235, .026), (0, 0, .013), np.eye(3), TIMBER, s("bx"), **{**K, "step": (.10, .05, .03)}); b.merge(q.xform(rot("y", .585), A([.03, -.345, .510])))                                            # this board has slipped off and leans on the floor
    kinds = [("bowl", .9), ("jug", .9), ("cup", 1.), ("crock", .8), ("plate", 1.), ("bottle", .9)]
    for (i, j), fn in sag.items():
        x = -.66 + g.uniform(0, .05)
        while x < .64:
            k, sc = kinds[int(g.integers(0, 6))]; w = dict(bowl=.20, jug=.15, cup=.11, crock=.17, plate=.23, bottle=.12)[k] * sc
            if g.random() < .72: pot(b, k, (x + w / 2, (-.125, .125)[j] + g.uniform(-.012, .012), float(fn(x + w / 2)) + .0262), sc, s("po", i, j, int(x * 100)), (TERRA, CLAYT, TERRA, CREAMW)[int(g.integers(0, 4))], 22)
            x += w + g.uniform(.01, .05)
    fz = top_of(b)
    for i in range(30):                                                                                                                                                                         # crusts of clay along the front edges
        iz = (0, 1, 3)[int(g.integers(0, 3))]; x = g.uniform(-.80, .80); z = float(sag[(iz, 0)](x)); q = PBuf(); stain(q, (0, 0, 0), g.uniform(.02, .07), g.uniform(.008, .012), s("cr", i), CLAY, .003, 14); b.merge(q.xform(YS, A([x, -.2435, z + .013]))); g.random() < .5 and tube(b, [(x, -.2445, z + .008), (x + .002, -.2445, z - .010), (x, -.2440, z - .012 - .03 * g.random())], [.0040, .0035, .0050], CLAY, 6, s("cd", i))
    for i in range(16): a = g.uniform(0, 6.28); r = .10 + .24 * g.random(); shard(b, (-.62 + r * math.cos(a), -.62 + r * .8 * math.sin(a), 0), g.uniform(.03, .075), s("sd", i), (TERRA, CLAYT, CREAMW)[i % 3])
    stain(b, (.40, -.50, 0), .30, .14, s("pd"), CLAY, .003, 34)
    return res(b, [box_hull(-hx - .05, hx + .05, -hy - .08, hy + .08, 0, H), bar_hull((-.72, -.345, 1.0), (.78, -.345, .02), .24, .04)], pivot="floor, middle of the rack; back towards +Y", view=dict(WV, az=-112, fill=.86), close=dict(at=(-.15, -.20, .72), dist=1.25, az=-104, pitch=12), connections=[clearance(-1.10)],
               notes="Drying rack that has carried too much: boards sag by 2 to 5 cm, dried clay hangs from their edges, one board has slipped and leans on the floor, shards of the pots that were on it lie in front. 1.8 m wide, 0.55 m deep, 1.88 m high, 0.7 m more in front for the fallen board. Shards are not walkable.")
def shard(b, c, r, seed, mat):
    g = np.random.default_rng(seed); n = int(g.integers(4, 6)); t = np.sort(g.uniform(0, 1, n)) * .5 + np.arange(n) / n; P = [(r * g.uniform(.5, 1) * math.cos(6.28 * q), r * g.uniform(.5, 1) * math.sin(6.28 * q)) for q in t]; q = PBuf(); prism(q, ccw(P), (A([0, 0, .006]), X3), .006, mat, seed); return b.merge(q.deform(lambda V: V + np.stack([0 * V[:, 0], 0 * V[:, 0], (V[:, 0] / r) ** 2 * r * .22], 1)).xform(rot("z", g.uniform(0, 6)), A(c, float)))

def needle_table(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy, H = 1.25, .52, .80; fn = bowl_fn([(-.5, -.40, .40, .14, .006), (.5, -.40, .36, .13, .005)] + [(g.uniform(-1.1, 1.1), g.uniform(-.4, .4), .04, .03, .003) for _ in range(12)]); planks(b, -hx, hx, -hy, hy, H, .045, 5, s("top"), OILED, {**UW, "grime": .55}, fn, .06, .003); fz = top_of(b)
    for x in (-.86, .86):
        [beam(b, (x + k * .02, k * .40, 0), (x, k * .13, H - .045), .075, .060, OILED, s("lg", x, k), up=X, **HW) for k in (-1, 1)]; beam(b, (x, -.44, H - .075), (x, .44, H - .075), .080, .060, OILED, s("hd", x), **HW); beam(b, (x, -.30, .26), (x, .30, .26), .055, .070, OILED, s("lw", x), up=Z, **HW)
    beam(b, (-.92, 0, .30), (.92, 0, .30), .040, .10, OILED, s("st"), up=Z, **HW); [beam(b, (x + e * .045, 0, .24), (x + e * .045, 0, .37), .022, .018, TIMBER, s("wd", x, e), up=X, **HW) for x in (-.86, .86) for e in (1 if x > 0 else -1,)]
    for i in range(26): x, y = g.uniform(-1.1, 1.0), g.uniform(-.42, .40); a = g.choice([0., .12, 1.57, .8]) + g.normal(0, .06); L = g.uniform(.08, .42); cut_line(b, fz, x, y, a, min(L, (1.2 - abs(x)) if a < .5 else (.5 - abs(y))), s("cu", i))
    P = [(g.normal(-.45 if i % 2 else .5, .20), g.normal(-.28, .10)) for i in range(150)]; [prick(b, fz, x, y, s("pr", i)) for i, (x, y) in enumerate(P) if abs(x) < 1.2 and -.47 < y < .47]
    [spot(b, fz, x, y, r, r * .8, s("wx", i), WAX, .0022, 14) for i, (x, y, r) in enumerate(((-.98, .16, .040), (-.90, .20, .018), (-1.03, .22, .014), (-.84, .10, .012), (.18, -.10, .014), (.26, -.14, .010), (.95, .28, .020)))]
    z = lambda x, y: float(fz(x, y)[2]); lathe(b, [(0, 0), (.052, 0), (.060, .010), (.056, .014), (.020, .010), (0, .010)], (-.98, .18, z(-.98, .18) + .002), Z, 26, LEAD, s("cs"), closed=False); rnd(b, [(0, 0), (.013, 0), (.012, .05), (.010, .056), (0, .052)], (-.98, .18, z(-.98, .18) + .012), WAX, s("cn"), 14)
    block(b, (.075, .050, .030), (-.60, .12, z(-.60, .12) + .015), rot("z", .4), WAX, s("bw"), r=.006, step=.02, amp=.0012); put(b, t_shears, (.10, .14, z(.10, .14) + .010), unit([1, -.3, 0]), Z, s("sh"), L=.28); put(b, t_mallet, (.72, .22, z(.72, .22) + .045), unit([.3, 1, 0]), Z, s("ml")); [spool(b, (.40 + .09 * i, .30, z(.40 + .09 * i, .30)), (4, 0, 2)[i], 1.1, s("sp", i)) for i in range(3)]
    for i, (x, y, w, h, m, a) in enumerate(((-.22, .30, .26, .15, CANVAS, .3), (-.10, .24, .18, .12, SAIL, -.5), (.98, -.10, .22, .16, CANVAS, .9), (.82, -.22, .15, .10, SAIL, .1))): scrap(b, fz, x, y, w, h, a, m, s("sc", i))
    [rod(b, (x, y, z(x, y) + .002), (x + dx, y + .02, z(x, y) + .003), .0016, IRON, s("nd", i), 6) for i, (x, y, dx) in enumerate(((-.40, -.14, .11), (-.38, -.11, .12), (.55, -.16, .10)))]; palm_(b, (.62, -.10, z(.62, -.10)), s("pm"))
    planks(b, -.95, .95, -1.02, -.76, .44, .036, 2, s("bn"), OILED, UW); [beam(b, (x * 1.04, -.89 + k * .11, 0), (x, -.89 + k * .06, .405), .050, .042, OILED, s("bl", x, k), up=X, **HW) for x in (-.74, .74) for k in (-1, 1)]; beam(b, (-.74, -.89, .20), (.74, -.89, .20), .030, .050, OILED, s("br"), up=Z, **HW)
    [scrap(b, lambda x, y: (x, y, 0.), x, y, w, w * .6, a, CANVAS, s("fs", i)) for i, (x, y, w, a) in enumerate(((.55, -.30, .20, .4), (-.70, -.55, .16, 1.9), (1.10, -.62, .24, .9)))]
    return res(b, [box_hull(-hx, hx, -hy, hy, H - .11, H), box_hull(-.95, -.77, -.44, .44, 0, H - .11), box_hull(.77, .95, -.44, .44, 0, H - .11), box_hull(-.95, .95, -1.02, -.76, 0, .44)], pivot=FLOOR, view=dict(WV, az=-120, fill=.88), close=dict(at=(-.42, -.22, H), dist=1.10, az=-110, pitch=34), connections=[clearance(-1.45)],
               notes="Old sail loft table: thousands of needle pricks and knife cuts, wax spots round a burnt-down candle, scraps of canvas, palm, needles and shears; bench in front. Table 2.5 x 1.04 m, top at 0.80 m, bench 1.9 m long, seat at 0.44 m. Keep 0.6 m free behind the bench. No flame.")
def cut_line(b, fz, x, y, a, L, seed, w=.0016):
    d = A([math.cos(a), math.sin(a)]); n = A([-d[1], d[0]]); t = np.linspace(-.5, .5, 7); G = A([[(x + d[0] * L * q + n[0] * w * k * (1 - (2 * abs(q)) ** 4), y + d[1] * L * q + n[1] * w * k * (1 - (2 * abs(q)) ** 4)) for k in (-1, 1)] for q in t]); H = A([[(*p, fz(*p)[2] + .0005) for p in r] for r in G]); return film_(b, H, SOOTB, seed)
def film_(b, G, mat, seed):
    n, m = G.shape[0], G.shape[1]; V = G.reshape(-1, 3); I = np.arange(n * m).reshape(n, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); return b.add(V, F, V[F][..., [(1, 2), (0, 2), (0, 1)][int(np.argmax(np.abs(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 0]]).sum(0))))]], vcol(V, seed, .5), mat)
def prick(b, fz, x, y, seed): r = .0022; z = fz(x, y)[2] + .0005; V = A([(x + r * math.cos(q), y + r * math.sin(q), z) for q in (0, 1.571, 3.1416, 4.712)]); return b.add(V, A([[0, 1, 2, 3]]), V[A([[0, 1, 2, 3]])][..., :2], vcol(V, seed, .5), CHAR)
def scrap(b, fz, x, y, w, h, a, mat, seed):
    g = np.random.default_rng(seed); c, q = math.cos(a), math.sin(a); u = np.linspace(-.5, .5, 9); G = A([[(p * w * (1 + .1 * v), v * h * (1 + .15 * p), .0045 + .010 * max(0, math.sin(p * 5 + v * 4 + seed % 6))) for v in np.linspace(-.5, .5, 7)] for p in u]); W = np.stack([x + c * G[..., 0] - q * G[..., 1], y + q * G[..., 0] + c * G[..., 1], G[..., 2]], -1); W[..., 2] += A([[fz(*p[:2])[2] for p in r] for r in W]); return sheet(b, W, mat, seed, .0022)
def palm_(b, p, seed):
    q = PBuf(); a = np.linspace(.5, 5.8, 26); sweep(q, np.stack([.042 * np.cos(a), .034 * np.sin(a), 0 * a + .014], 1), Z, np.stack([np.cos(a), np.sin(a), 0 * a], 1), .026, .0035, BROWNL, seed, 8, 3., .4); lathe(q, [(0, 0), (.011, 0), (.011, .004), (0, .005)], (-.044, 0, .014), -X, 14, IRON, seed + 1, closed=False); return b.merge(q.xform(rot("z", 1.1), A(p, float)))
