"""Cross float and link plate for the pontoon ORRA-0088, corner and end of the railing ORRA-0097."""
from hc_base import *
from harbor_kit import cleat

def cross_float(seed):
    """Square float whose four sides are all joints: makes T, L and X shapes out of straight pontoons."""
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); D = .40; X = 1.5; F_ = .15
    for s in (-1, 1):                                                           # frame timbers, top flush with the planks: two run through, two lie between
        tb(b, FL, -X + .004, X - .004, *sorted((s * X - s * .004, s * (X - F_))), D - .20, D - .002, TIMBER, key_seed(seed, "f", s), "u", checks=2, r=.012, wear=.010, grime=.55)
        tb(b, FL, *sorted((s * X - s * .004, s * (X - F_))), -X + F_ + .003, X - F_ - .003, D - .20, D - .002, TIMBER, key_seed(seed, "g", s), "v", checks=2, r=.012, wear=.010, grime=.55)
    jy = (-1.03 - .30, -1.03 + .30, -.36, .36, 1.03 - .30, 1.03 + .30); I = X - F_
    planks(b, -I + .003, I - .003, -I + .004, I - .004, key_seed(seed, "dk"), "v", D, .045, .115, .150, .013, joists=[y * .97 for y in jy], rag=.0, moss=.10)
    for y in jy: tb(b, FL, -I, I, y - .055, y + .055, D - .165, D - .047, TIMBER, key_seed(seed, "j", y), "u", checks=1, grime=.7)
    for y in (-1.03, 1.03):
        for i, x in enumerate((-.96, 0, .96)):
            cask(b, (x, y, -.065), .30, .90, key_seed(seed, "ck", x, y), moss=.1)
            for dx in (-.26, .26): t = np.linspace(math.radians(22), math.radians(-202), 22); tube(b, np.vstack([[(x + dx, y + .285, .27)], np.c_[0 * t + x + dx, y + .312 * np.cos(t), -.065 + .312 * np.sin(t)], [(x + dx, y - .285, .27)]]), .011, IRON, 7, key_seed(seed, "sp", x, dx, y), grime=.9)
    for x in (-1.24, -.48, .48, 1.24): tb(b, FL, x - .05, x + .05, -1.42, 1.42, .135, .235, TIMBER, key_seed(seed, "c", x), "v", checks=1, grime=.8)
    for sx in (-1, 1):
        for sy in (-1, 1):                                                      # iron corner shoes
            flat(b, FL, [(sx * (X - .32), sy * (X - .02)), (sx * (X - .02), sy * (X - .02)), (sx * (X - .02), sy * (X - .32)), (sx * (X - .13), sy * (X - .32)), (sx * (X - .13), sy * (X - .13)), (sx * (X - .32), sy * (X - .13))], D + .006, .008, seed=key_seed(seed, "sh", sx, sy), grime=.75); [bolt(b, (sx * (X - a), sy * (X - c), D + .006), (0, 0, 1), .010, 3) for a, c in ((.075, .075), (.27, .075), (.075, .27))]
    cleat(b, (-1.08, 0, D), math.pi / 2, key_seed(seed, "cl", 0)); cleat(b, (1.08, 0, D), math.pi / 2, key_seed(seed, "cl", 1))
    b.paint(tide(off=MEAN - .28)); b.paint(lambda V_, C: np.c_[C[:, 0] * (V_[:, 2] < .16), C[:, 1] * (V_[:, 2] < .10), C[:, 2:]]); q, N = [], []; g = np.random.default_rng(seed + 3)
    for y in (-1.03, 1.03):
        for x in (-.96, 0, .96):
            for _ in range(12): t = math.radians(g.choice([g.uniform(165, 215), g.uniform(-35, 15)])); q.append((x + g.uniform(-.38, .38), y + .295 * math.cos(t), -.065 + .295 * math.sin(t))); N.append((0, math.cos(t), math.sin(t)))
    q, N = np.repeat(q, 5, 0) + g.normal(0, .018, (len(q) * 5, 3)) * (1, 0, 0), np.repeat(N, 5, 0); fronds(b, q, N, .20, .024, seed + 4)
    ctx.hbox(-X, X, -X, X, .13, D); [ctx.hbox(-1.42, 1.42, y - .30, y + .30, -.365, .14) for y in (-1.03, 1.03)]
    return hdone(ctx, wet=False, module=(3, 3, 0), pivot="centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40", connections=[("x-", (-X, 0, D), (-1, 0, 0)), ("x+", (X, 0, D), (1, 0, 0)), ("y-", (0, -X, D), (0, -1, 0)), ("y+", (0, X, D), (0, 1, 0))], view=dict(az=-120, eye=1.9, fill=1.0), close=dict(at=(-1.2, -1.2, .35), az=-125, pitch=28, dist=1.8),
        notes="Square float, 3 x 3 m, deck 0.40 m above the water like ORRA-0088, 1588 and 2088. All four sides are joints 3 m wide without fenders, so pontoons meet it in a line, at an angle, as a T or as a cross. Rough buoyancy check: six casks displace about 0.75 t at this draught against roughly 0.6 t of timber and iron. It has no guide posts of its own: every arm needs at least one pontoon with its collars on two posts. Cover the joints with FloatingPontoon_LinkPlate.")

def link_plate(seed):
    """Hinged tread plate and couplings over the joint of two floats."""
    ctx = Ctx(seed); b = ctx.b; W = 1.10; n = 13; x = np.linspace(-.27, .27, n); z = .012 + .020 * np.cos(x / .27 * math.pi / 2) ** 1.2; t = .008
    P = np.stack([np.c_[x, np.full(n, y), z] for y in np.linspace(-W / 2, W / 2, 9)], 1); slab_grid(b, P, t, IRON, seed, grime=.55)
    for i in range(1, n - 1):                                                   # diagonal tread ribs
        for k in range(12):
            y = -W / 2 + .05 + k * (W - .10) / 11; s = 1 if (i + k) % 2 else -1; a = s * .7; c = V(x[i], y, z[i]); d = V(math.cos(a) * .019, math.sin(a) * .019, 0); zf = lambda q: .012 + .020 * math.cos(q / .27 * math.pi / 2) ** 1.2
            if abs(y) > W / 2 - .03: continue
            p0, p1 = c - d, c + d; p0[2], p1[2] = zf(p0[0]) + .0015, zf(p1[0]) + .0015; sweep(b, [p0, p1], .006, .005, np.cross(p1 - p0, (0, 0, 1.)), IRON, key_seed(seed, i, k), .3)
    for s in (-1, 1):
        for y in (-.42, .42): lathe(b, [(0, 0), (.017, 0), (.015, .006), (.008, .009), (0, .010)], (s * .235, y, zf(.235)), n=12, seed=7)
    for y in (-1.04, 1.04):                                                     # eye plates on both floats with a short chain between them
        chain(b, [(-.075, y, .040), (0, y, .022), (.075, y, .040)], .0070, key_seed(seed, "ch", y))
        for s in (-1, 1): flat(b, FL, rect(s * .130 - .055, s * .130 + .055, y - .035, y + .035), .008, .008, seed=key_seed(seed, "ep", s, y), grime=.7); loop(b, (s * .105, y, .034), .026, .008, (0, 1, 0), IRON, key_seed(seed, "ey", s), 20, 8, grime=.6); [bolt(b, (s * .130 + u * .040, y + v * .018, .008), (0, 0, 1), .007, 3) for u in (-1, 1) for v in (-1, 1)]
    ctx.hulls.append([(q, y, h) for q, h in ((-.27, 0), (.27, 0), (-.13, .034), (.13, .034), (-.27, .014), (.27, .014)) for y in (-W / 2, W / 2)])
    return hdone(ctx, wet=False, pivot="middle of the joint, z = 0 at the deck: place it on the `x+` point of a float (0.40 above the waterline)", connections=[("float a", (0, 0, 0), (-1, 0, 0)), ("float b", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, eye=1.5, ground_z=0, fill=.9), close=dict(at=(0, -.2, .02), az=-60, pitch=34, dist=1.2), lod="Nanite on, or plain mesh with 2 auto LODs", notes="Ribbed iron plate, 1.10 x 0.54 m, slightly arched so that two floats can move under it, with the two short chains and their eye plates that couple them at the sides (1.04 m from the middle). The highest point is 40 mm above the deck, so nobody has to step over anything. Leave it out where a gangway lands.")

def rail_post(b, x, y, seed, arms=((1, 0), (-1, 0))):
    """Post of ORRA-0097 with shoe and rope eyes."""
    tb(b, FL, x - .0475, x + .0475, y - .0475, y + .0475, .012, .985, BLEACH, key_seed(seed, "p"), "w", checks=2, r=.010, wear=.008, grime=.5); hplate(b, [(x - .085, y - .085, .012), (x + .085, y - .085, .012), (x + .085, y + .085, .012), (x - .085, y + .085, .012)], (0, 0, 1), .012, seed=key_seed(seed, "s"), grime=.8)
    [bolt(b, (x + u * .068, y + v * .068, .012), (0, 0, 1), .009) for u in (-1, 1) for v in (-1, 1)]
    for dx, dy in arms:
        n = V(dx, dy, 0); s = V(-dy, dx, 0); c = V(x, y, 0) + n * .0485; hplate(b, [c + s * u * .035 + V(0, 0, z) + n * .008 for u, z in ((-1, .014), (1, .014), (1, .17), (-1, .17))], n, .008, seed=key_seed(seed, dx, dy), grime=.8); bolt(b, c + n * .008 + V(0, 0, .125), n, .010); [loop(b, c + V(0, 0, z), .021, .005, n, IRON, 5, 16, 6) for z in (.36, .68)]
def rope(b, p0, p1, z, low, seed):
    """Half a bay of rope: at the joint it hangs at its lowest point like the neighbour, at the post it is at full height."""
    t = np.linspace(0, 1, 12); p0, p1 = V(*p0, 0), V(*p1, 0); P = p0 + (p1 - p0) * t[:, None]; P[:, 2] = z - .028 * np.sin(np.pi / 2 * (1 - t if low else t)) ** 2; tube(b, P, .0135, ROPE, 9, seed, caps=False, grime=.5)
def rail_corner(seed, turn=1):
    """turn = 1: corner of a pier or quay that juts out; -1: inner corner."""
    ctx = Ctx(seed); b = ctx.b; yp = .075; cx = .5 - .075 * turn; e = V(0, turn, 0); C = V(cx, yp, 0); L2 = .5 - .075 * turn; E = C + e * L2
    rail_post(b, cx, yp, seed, ((-1, 0), (0, turn)))
    for z, w, h, k in ((1.0145, .125, .071, "top"), (.115, .034, .15, "toe")):    # hand rail and toe board, mitred at the corner
        for i, (p, d, l) in enumerate(((V(0, yp, z), V(1, 0, 0), cx), (E + V(0, 0, z), -e, L2))):
            s = np.cross((0, 0, 1.), d); g = Buf(); ext = w / 2; tb(g, FL, .002, l + ext, -w / 2, w / 2, -h / 2, h / 2, BLEACH, key_seed(seed, k, i), "u", checks=1 if k == "top" else 0, r=.012 if k == "top" else .006, wear=.006, grime=.45)
            side = turn * (1 if i == 0 else -1)                                  # push the end back along the mitre
            g.deform(lambda V_: np.c_[np.where(V_[:, 0] > l - ext - .002, np.minimum(V_[:, 0], l - side * V_[:, 1] - .001), V_[:, 0]), V_[:, 1:]]); b.merge(g.xform(np.stack([d, s, V(0, 0, 1)], 1), p))
    nails(b, [(cx + u * .03, yp + v * .03, 1.049) for u, v in ((-1, 1), (1, -1), (-1, -1), (1, 1))], seed=seed)
    for z in (.36, .68): rope(b, (-.02, yp), (cx - .065, yp), z, True, key_seed(seed, z)); rope(b, (C + e * .065)[:2], (E + e * .02)[:2], z, False, key_seed(seed, z, 1))
    for z in (.36, .68): tube(b, [C + V(-.07, 0, z), C + V(-.066, turn * .052, z), C + V(-.052, turn * .066, z), C + V(0, turn * .07, z)], .0135, ROPE, 9, key_seed(seed, "r", z), grime=.5)          # the rope passes round the inside of the post
    b.paint(lambda V_, C_: C_ + np.stack([0 * V_[:, 0], .2 * sstep(.2, .0, V_[:, 2]), .25 * sstep(.25, 0, V_[:, 2]), 0 * V_[:, 0]], 1))
    ctx.hbox(0, cx + .06, .012, .138, 0, 1.05); ctx.hbox(cx - .063, cx + .063, *sorted((yp - turn * .063, float(E[1]))), 0, 1.05); end = (.5, .5 * turn, 0)
    return hdone(ctx, wet=False, clips=[((0, 0, 0), (-1, 0, 0), True), (end, tuple(e), True)], pivot="start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", end, tuple(e))], view=dict(az=-125 if turn > 0 else -60, ground_z=0, fill=.85), close=dict(at=(cx, yp, .85), az=-125, pitch=26, dist=1.3), lod="Nanite on, or plain mesh with 2 auto LODs",
        notes=f"{'Outer' if turn > 0 else 'Inner'} corner for the railing ORRA-0097: half a metre along each edge with one post at the corner, so the posts on both sides stay about 1 m apart. Hand rail and toe board are mitred, the ropes run on from the neighbour and pass round the post. The next rail is turned by {'+' if turn > 0 else '-'}90 degrees in Blender axes ({'-' if turn > 0 else '+'}90 in Unreal).")
def rail_end(seed):
    ctx = Ctx(seed); b = ctx.b; yp = .075; x = .42; rail_post(b, x, yp, seed, ((-1, 0),))
    tb(b, FL, .002, x + .11, yp - .0625, yp + .0625, .979, 1.050, BLEACH, key_seed(seed, "top"), "u", checks=1, r=.013, wear=.008, grime=.45); tb(b, FL, .002, x - .0475, yp - .016, yp + .018, .04, .19, BLEACH, key_seed(seed, "toe"), "u", checks=0, r=.006, grime=.6); nails(b, [(x + u * .025, yp + v * .02, 1.0495) for u, v in ((-1, -1), (1, 1))], seed=seed)
    for k, z in enumerate((.36, .68)):                                           # ropes are made fast with a few turns round the post
        rope(b, (-.02, yp), (x - .065, yp), z, True, key_seed(seed, z)); a = np.linspace(math.pi, math.pi + 2 * math.pi * 3.25, 90); q = np.maximum(np.abs(np.cos(a)), np.abs(np.sin(a))); rr = np.minimum(.0475 / q, .0600) + .0135; tube(b, np.c_[x + rr * np.cos(a), yp + rr * np.sin(a), z + .029 * (a - math.pi) / (2 * math.pi)], .0135, ROPE, 9, key_seed(seed, "t", z), grime=.5)
        e = V(x + rr[-1] * math.cos(a[-1]), yp + rr[-1] * math.sin(a[-1]), z + .029 * 3.25); tube(b, [e, e + (-.030, -.010, -.010), e + (-.044, -.014, -.060), e + (-.040, -.013, -.15 - .03 * k)], .0125, ROPE, 8, key_seed(seed, "e", z), grime=.55)
    b.paint(lambda V_, C_: C_ + np.stack([0 * V_[:, 0], .2 * sstep(.2, .0, V_[:, 2]), .25 * sstep(.25, 0, V_[:, 2]), 0 * V_[:, 0]], 1)); ctx.hbox(0, x + .11, .012, .138, 0, 1.05)
    return hdone(ctx, wet=False, clips=[((0, 0, 0), (-1, 0, 0), True)], pivot="on the `end` point of the last rail: y = 0 deck edge, z = 0 walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(az=-60, ground_z=0, fill=.85), close=dict(at=(x, yp, .70), az=-60, pitch=20, dist=1.2), lod="Nanite on, or plain mesh with 2 auto LODs",
        notes="End post for a run of ORRA-0097: the ropes are wound round the post and tied off, the hand rail stops 6 cm behind it. For the other end of the run turn it by 180 degrees and move it 0.15 m inwards, because the rail stands 0.075 m inside the edge.")
