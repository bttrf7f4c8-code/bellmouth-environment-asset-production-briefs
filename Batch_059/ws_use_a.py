"""V4, workshops at work, with room to work: ORRA-1821 to 1826 and 1829 (timber and racks)."""
from ws_base import *

def bench_planing(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, H, t = 1.15, .34, .88, .075; g = np.random.default_rng(seed)
    planks(b, -hx, hx, -hy, hy - .11, H, t, 2, s("top"), OILED, {**UW, "r": .007}, bowl_fn(((-.1, -.2, .5, .14, .0025),))); [beam(b, (-hx, y, H - .012), (hx, y, H - .012), .022, .046, OILED, s("rim", y), **UW) for y in (hy - .098, hy - .011)]; beam(b, (-hx + .01, hy - .054, H - .060), (hx - .01, hy - .054, H - .060), .068, .018, OILED, s("well"), **UW)            # tool well at the back
    for k in (-1, 1):                                                                                                                         # two end frames on sled feet
        x = k * .80; beam(b, (x, -hy - .02, .038), (x, hy + .02, .038), .080, .076, OILED, s("ft", k), **UW); beam(b, (x, -hy + .02, H - t - .036), (x, hy - .03, H - t - .036), .080, .072, OILED, s("hd", k), **UW); [beam(b, (x, y, .074), (x, y * .86, H - t - .068), .080, .072, OILED, s("po", k, y), up=X, **UW) for y in (-.225, .225)]
    for y, z, h in ((-.225, .30, .11), (.225, .30, .11), (.20, .62, .09)): beam(b, (-.84, y * (1 - .14 * z / H), z), (.84, y * (1 - .14 * z / H), z), .034, h, OILED, s("rl", y, z), up=Z, **UW); [beam(b, (k * .875, y * (1 - .14 * z / H), z - .045), (k * .875, y * (1 - .14 * z / H), z + .050), .020, .028, TNEW, s("wd", y, z, k), up=X, **FR) for k in (-1, 1)]
    planks(b, -.76, .76, -.20, .20, .372, .018, 3, s("sh"), PINE); [beam(b, (-.62 + .05 * i, -.06 + .09 * i, .392 + .030 * (i % 2)), (.58 + .07 * i, -.05 + .08 * i, .392 + .030 * (i % 2)), .11, .024, PINE, s("st", i), **FR) for i in range(3)]
    zb = H + .0005; beam(b, (-.78, -.21, zb + .016), (.92, -.21, zb + .016), .155, .031, PINE, s("work"), **FR); block(b, (.034, .070, .052), (.945, -.21, H + .008), mat=OILED, seed=s("stop"), **UW)                                 # the board in work against its stop
    for x in (-.55, .62): rod(b, (x, -.075, H - .02), (x, -.075, H + .105), .010, IRON, s("hf", x), 12); sweep(b, path(s("hf", x), [(x, -.075, H + .10), (x + .004, -.100, H + .112), (x, -.140, H + .080), (x, -.150, zb + .036)], 0, 10), X, Z, np.linspace(.022, .034, 10), np.linspace(.018, .008, 10), IRON, s("ha", x))            # holdfasts
    put(b, t_plane, (.16, -.21, zb + .0315), unit([1, .03, 0]), Z, s("pl")); [shaving(b, (.20 + .020 * i, -.21 + .012 * (i % 3) - .012, zb + .086 + .010 * (i % 2)), s("su", i), .009, .028, 1.7) for i in range(3)]; stain(b, (.74, -.21, zb + .0318), .020, .012, s("pm"), SOOTB, .0006, 14)
    yw = hy - .054; zw = H - .050; put(b, t_square, (-.92, yw - .015, zw + .010), X, Z, s("sq")); put(b, t_mallet, (-.42, yw, zw + .036), unit([1, .05, 0]), Z, s("ma")); put(b, t_file, (.12, yw, zw + .014), X, Z, s("fi")); [put(b, t_chisel, (.52 + .012 * i, yw - .018 + .018 * i, zw + .016), unit([1, .03 * i, 0]), Z, s("ch", i), w=.012 + .010 * i) for i in range(3)]
    duckboard(b, (0, -.80, 0), 1.70, .62, s("dk")); curls(b, -.55, .65, -.98, -.58, .036, 15, s("cu")); curls(b, -.35, .6, -.44, -.36, .0, 5, s("cv")); sawdust(b, (.10, -.44, 0), .22, .07, .016, s("sd"))
    return res(b, [box_hull(-hx, hx, -hy, hy, H - t, H), box_hull(-.85, -.75, -hy - .02, hy + .02, 0, H - t), box_hull(.75, .85, -hy - .02, hy + .02, 0, H - t), box_hull(-.76, .76, -.23, .23, .25, .46), box_hull(-.85, .85, -1.11, -.49, 0, .036)], pivot=FLOOR, view=dict(WV, az=-116, fill=.86), close=dict(at=(.12, -.2, H + .06), dist=1.05, az=-112, pitch=26), connections=[clearance(-.80)],
               notes="Bench on two sled-foot frames with a board being planed: stop, two holdfasts, plane in mid stroke, tools kept in the well at the back. 2.30 x 0.68 m, top at 0.88 m. The duckboard in front, 1.70 x 0.62 m, marks the place of the worker: keep 1 m free there and 0.6 m at both ends for long boards.")

def tool_trolley(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, z0, z1 = .39, .24, .165, .86; w = .022; K = {**UW, "r": .004}
    for k in (-1, 1): beam(b, (k * (hx - w / 2), 0, z0), (k * (hx - w / 2), 0, z1), 2 * hy - .02, w, P_GREEN, s("sd", k), up=X, **K); [beam(b, (k * (hx + .001), y, z0 - .01), (k * (hx + .001), y, z1 + .02), .026, .026, OILED, s("cp", k, y), up=X, **K) for y in (-hy + .012, hy - .012)]
    beam(b, (0, hy - .010, z0 + .004), (0, hy - .010, z1 + .008), 2 * hx - .030, .016, P_GREEN, s("bk"), up=Y, **K); [beam(b, (-hx + .02, 0, z), (hx - .02, 0, z), 2 * hy - .03, .020, OILED, s("bt", z), **K) for z in (z0 + .010, z1 - .055)]
    f = (A([0, -hy + .010, 0]), YS); hts = (.150, .130, .110, .090, .072); z = z0 + .026; op = {1: .20, 3: .13}
    for i, h in enumerate(hts): drawer(b, f, -hx + .030, hx - .030, z, z + h, P_GREEN, s("dr", i), "cup", False, .020, op.get(i, 0.), .40); i in op and drawer_tools(b, z, h, op[i], hx, hy, s("dt", i)); beam(b, (-hx + .03, -hy + .014, z + h + .004), (hx - .03, -hy + .014, z + h + .004), .020, .007, OILED, s("rl", i), **OK); z += h + .008
    zt = z1 - .044; [beam(b, (-hx, y, z1 - .010), (hx, y, z1 - .010), .020, .070, OILED, s("ry", y), **K) for y in (-hy + .010, hy - .010)]; [beam(b, (k * (hx - .010), -hy + .02, z1 - .010), (k * (hx - .010), hy - .02, z1 - .010), .020, .070, OILED, s("rx", k), **K) for k in (-1, 1)]          # tray on top
    beam(b, (-hx + .03, .10, zt + .030), (hx - .03, .10, zt + .030), .055, .058, OILED, s("rk"), **K); [put(b, t_chisel, (x, .10, zt + .175), (0, 0, -1), -Y, s("rc", i), L=.24, w=.010 + .004 * (i % 5)) for i, x in enumerate(np.linspace(-hx + .07, hx - .30, 7))]; [put(b, t_file, (hx - .22 + .05 * i, .10, zt + .165), (0, 0, -1), -Y, s("rf", i), L=.26) for i in range(4)]
    put(b, t_plane, (-.20, -.10, zt + .001), unit([1, .1, 0]), Z, s("p")); put(b, t_mallet, (.02, -.14, zt + .036), unit([1, .10, 0]), Z, s("m")); put(b, t_pliers, (.10, -.02, zt + .008), unit([1, -.05, 0]), Z, s("pp"))
    for k in (-1, 1): sweep(b, path(s("h", k), [(hx - .03, k * (hy - .03), z1 + .010), (hx + .05, k * (hy - .03), z1 + .035), (hx + .115, k * (hy - .03), z1 + .040)], 0, 8), Y, Z, .026, .020, OILED, s("ha", k))
    rod(b, (hx + .105, -hy + .010, z1 + .040), (hx + .105, hy - .010, z1 + .040), .015, OILED, s("hb"), 16); [castor(b, (x, y, 0), s("c", x, y), .058, .5 + x * 3 + y) for x in (-hx + .07, hx - .07) for y in (-hy + .06, hy - .06)]
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, z1 + .03), box_hull(hx, hx + .12, -hy, hy, z1, z1 + .06), box_hull(-hx + .03, hx - .03, -hy - .20, -hy, .32, .46)], pivot=FLOOR, view=dict(WV, az=-124, fill=.82), close=dict(at=(0, -.12, .80), dist=.98, az=-108, pitch=34), connections=[clearance(-.75), ("bench side", (-hx, 0, 0), (-1, 0, 0))],
               notes="Tool trolley that stands beside the bench: chisels and files upright in a rack, plane and mallet in the tray, five drawers, two of them open with tools in felt-lined places. 0.78 x 0.48 m, 0.90 m high, push bar on +X. Pull-out drawers need 0.5 m in front. Drawers and wheels do not move.")
def drawer_tools(b, z, h, op, hx, hy, seed):
    y0 = -hy + .010 - op; zt = z + .020; beam(b, (-hx + .05, y0 + op / 2 + .012, zt), (hx - .05, y0 + op / 2 + .012, zt), op - .012, .006, FLAX, seed, r=.002, step=.06, amp=.0006, chips=0., grime=.3); fn = (t_pliers, t_tongs, t_file, t_chisel) if h > .1 else (t_chisel, t_chisel, t_file, t_file)
    for i, f in enumerate(fn): L = {t_tongs: .20, t_file: .20, t_chisel: .19}.get(f, .17); x = -hx + .080 + i * (2 * hx - .22) / 4; put(b, f, (x, y0 + .045 + .025 * (i % 2), zt + .018), unit([1, .10, 0]), Z, key_seed(seed, i), L=min(L, (2 * hx - .24) / 4))

def shadow_board(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H = 1.52, 1.04; hx = W / 2; f = -.022
    [beam(b, (-hx + .03, -.011, z), (hx - .03, -.011, z), .022, H / 6 - .002, P_CREAM, s("bd", z), up=Z, **{**UW, "grime": .3}) for z in (np.arange(6) + .5) * H / 6]; [beam(b, (-hx, -.015, z), (hx, -.015, z), .030, .044, P_GREEN, s("fh", z), up=Z, **UW) for z in (.0, H)]; [beam(b, (k * (hx - .02), -.015, .022), (k * (hx - .02), -.015, H - .022), .030, .044, P_GREEN, s("fv", k), up=X, **UW) for k in (-1, 1)]
    T = [(t_saw, (-.68, .86), (1, 0, 0), {}, .016, 1), (t_saw, (-.68, .67), (1, 0, .0), dict(L=.52, H=.11), .016, 1), (t_square, (-.66, .34), (1, 0, 0), {}, .012, 1), (t_hammer, (.10, .62), (0, 0, 1), {}, .020, 1), (t_hammer, (.24, .62), (0, 0, 1), dict(L=.30), .020, 0), (t_mallet, (.42, .60), (0, 0, 1), dict(L=.30), .042, 1), (t_pliers, (.60, .70), (0, 0, 1), {}, .012, 1),
         (t_brace, (-.30, .20), (0, 0, 1), {}, .030, 1), (t_spokeshave, (.17, .47), (1, 0, 0), {}, .020, 1), (t_drawknife, (.50, .47), (1, 0, 0), {}, .020, 0), (t_shears, (-.10, .12), (0, 0, 1), {}, .012, 1), (t_caliper, (-.66, .16), (1, 0, 0), dict(R=.075), .010, 1)]
    for i, (fn, (x, z), d, k, off, here) in enumerate(T):
        shadow(b, fn, (x, f, z), d, s("sh", i), **k); hook_at = [(0, .03)] if fn in (t_square, t_caliper) else [(.02, .0)]
        if here: put(b, fn, (x, f - off, z), d, -Y, s("tl", i), **k)
        [rod(b, (x + (u if d[0] else v), f + .004, z + (v if d[0] else .20 + u)), (x + (u if d[0] else v), f - off - .020, z + (v if d[0] else .20 + u) + .006), .0040, BRASS, s("hk", i, u), 8) for u, v in hook_at + [(.16, .012)]]
    for i, x in enumerate(np.linspace(.05, .64, 9)): c = (t_chisel, t_file)[i % 3 == 2]; shadow(b, c, (x, f, .325), (0, 0, -1), s("cs", i), L=.25); i != 5 and put(b, c, (x, f - .018, .325), (0, 0, -1), -Y, s("ct", i), L=.25)
    beam(b, (.01, f - .017, .215), (.68, f - .017, .215), .034, .012, OILED, s("cr"), up=Z, **UW); [beam(b, (.01, f - .017 - .0, z), (.68, f - .017, z), .0365, .012, OILED, s("cq", z), up=Z, **UW) for z in (.130,)]
    beam(b, (-hx + .05, -.062, -.050), (hx - .05, -.062, -.050), .090, .016, OILED, s("sf"), **UW); beam(b, (-hx + .05, -.105, -.034), (hx - .05, -.105, -.034), .010, .034, OILED, s("sl"), **UW); [wall_bracket(b, x, .0, -.060, .09, .10, s("wb", x)) for x in (-.5, .5)]
    [preserve_tin(b, (x, -.060, -.042), r, h, s("tn", x), m) for x, r, h, m in ((-.60, .034, .075, STEELW), (-.51, .030, .060, CREAM), (-.42, .036, .085, GREENGLZ))]; spool(b, (.40, -.058, -.042), 4, 1.25, s("co")); beam(b, (.0, -.055, -.032), (.17, -.055, -.032), .050, .020, BASALT, s("st"), **{**OK, "r": .004})
    return res(b, [box_hull(-hx, hx, -.075, 0, -.02, H + .02), box_hull(-hx + .05, hx - .05, -.11, 0, -.07, -.02)], pivot="wall plane, middle of the lower frame edge; hang it with that edge at 0.95 m", view=hung(.48, 48, .84, .30, az=-106), close=dict(at=(.30, 0, .58), dist=.95, az=-104, pitch=6),
               notes="Tool board with the outline of every tool painted on it, 1.52 x 1.04 m. Three outlines are empty: a hammer, a drawknife and one chisel are in use somewhere. A narrow shelf below holds tins, twine and a whetstone.")
def preserve_tin(b, c, r, h, seed, mat): return rnd(b, [(0, 0), (r * .94, 0), (r, .004), (r, h - .003), (r * .97, h), (r * .93, h), (r * .93, .008), (0, .008)], c, mat, seed, 26, grime=.6)

def foot_clamp_saw(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zc, R = .74, .105
    for x in (-.34, .34):
        for k in (-1, 1): beam(b, (x + .036 * k, k * .33, 0), (x + .036 * k, -k * .20, .94), .066, .066, TIMBER, s("x", x, k), up=X, **UW)
        rod(b, (x - .085, 0, .585), (x + .085, 0, .585), .013, IRON, s("bo", x), 12); [bolt(b, (x + q * .072, 0, .585), (q, 0, 0), .017, seed) for q in (-1, 1)]
    [beam(b, (-.42, y, z), (.42, y, z), .034, .075, TIMBER, s("r", y), up=Z, **UW) for y, z in ((-.255, .22), (.255, .22))]
    log = PBuf(); tube(log, [(x, .006 * math.sin(x * 5), 0) for x in np.linspace(-.66, .74, 16)], R * (1 + .04 * np.sin(np.linspace(0, 9, 16))), BARK_OAK, 20, s("lg")); [cut_end(log, (x, .006 * math.sin(x * 5), 0), d, R * .97, s("ce", x)) for x, d in ((-.66, -1), (.74, 1))]; b.merge(log.xform(t=(0, 0, zc + .036)))
    py, pz = .285, .40                                                                                                                        # clamp arm: pivots on the back rail, the pedal pulls it down on the log
    beam(b, (.0, .285, .20), (.0, .285, 1.02), .060, .060, OILED, s("po"), up=X, **UW); beam(b, (0, .32, .998), (0, -.13, .905), .056, .070, OILED, s("arm"), up=Z, **UW); [beam(b, (q * .034, .285, .94), (q * .034, .285, 1.05), .012, .050, IRON, s("fk", q), up=X, **IP) for q in (-1, 1)]; rod(b, (-.05, .285, 1.0), (.05, .285, 1.0), .009, IRON, s("pv"), 10)
    prism(b, [(-.055, 0), (.055, 0), (.055, .05), (.02, .02), (-.02, .02), (-.055, .05)][::-1], (A([0, -.012, .915]), np.stack([X, -Z, Y], 1)), .06, IRON, s("jaw")); rope_line(b, (0, -.125, .895), (0, -.36, .10), 0, .0065, s("ro")); [wrap(b, c, (0, -.25, -1), rr, .0065, 3, .013, s("wr", rr), ROPE) for c, rr in (((0, -.125, .905), .043),)]
    beam(b, (0, .10, .040), (0, -.50, .100), .110, .030, OILED, s("pd"), up=Z, **UW); beam(b, (-.12, .10, .020), (.12, .10, .020), .07, .040, TIMBER, s("ph"), **UW)
    q = PBuf(); t_bowsaw(q, s("sw"), .74); b.merge(q.xform(np.stack([unit(A([.05, -1, -.10])), unit(A([0, -.10, 1])), np.cross(unit(A([.05, -1, -.10])), unit(A([0, -.10, 1])))], 1), A([.50, .34, zc + .19]))); [beam(b, (.4985, y, zc + .036 + R + .001), (.4985, y + .001, zc + .036 + R - .055), .004, .1, SOOTB, s("kf"), up=X, r=.0004, step=9, amp=0.) for y in (.0,)]
    for i, (x, y, r, z, yaw) in enumerate(((.62, .42, .10, 0, .2), (.86, .36, .09, 0, 1.1), (.74, .40, .095, .19, .7), (.95, .02, .10, 0, 2.2))): q = PBuf(); L = .26; tube(q, [(u, 0, 0) for u in np.linspace(-L / 2, L / 2, 5)], r * A([.98, 1.02, 1, 1.03, .99]), BARK_OAK, 18, s("rd", i)); [cut_end(q, (d * L / 2, 0, 0), d, r * .97, s("rc", i, d)) for d in (-1, 1)]; b.merge(q.xform(rot("z", yaw), A([x, y, z + r])))
    sawdust(b, (.46, -.02, 0), .26, .20, .045, s("sd")); curls(b, .1, .8, -.35, -.10, 0, 3, s("cu"))
    return res(b, [box_hull(-.42, .42, -.33, .33, 0, .94), box_hull(-.66, .74, -.11, .11, .66, .90), box_hull(.52, 1.05, .28, .52, 0, .38), box_hull(-.055, .055, -.50, -.30, 0, .13)], pivot="centre between the two crosses at ground level; the worker stands on -Y (Unreal: +Y)", view=dict(WV, az=-62, fill=.84), close=dict(at=(.2, -.05, .86), dist=1.25, az=-70, pitch=24), connections=[clearance(-.80, .1), ("cut", (.50, 0, zc + .036), (0, 0, 1))],
               notes="Sawbuck for one person: a foot on the pedal pulls the arm down and holds the log, so both hands stay on the saw. A log of 1.4 m, the bow saw in its cut, three cut rounds and a fourth beside them. 0.84 m wide without the log, 1.05 m high. Keep 1 m free on the worker's side and 0.8 m beyond the end of the log.")
def cut_end(b, c, d, r, seed):
    """Sawn face of a log: pale wood, a little rough."""
    return lathe(b, [(0, -.012), (r * .985, -.012), (r * .985, -.001), (r * .95, .002), (0, .003)], A(c, float) + X * d * .003, X * d, 26, TNEW, seed, closed=False, grime=.35)

def stickered_stack(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); L = 2.6; xs = (-1.05, -.35, .35, 1.05)
    [beam(b, (x, .02, .045), (x, .78, .045), .10, .09, TIMBER, s("be", x), **OW) for x in xs]; z = .09; t = .034
    for j in range(6):
        n = 4 if j < 5 else 2; ws = g.uniform(.155, .185, n); y = .04 + g.uniform(0, .01)
        for i, w in enumerate(ws): o = g.uniform(-.05, .05); beam(b, (-L / 2 + o, y + w / 2, z + t / 2), (L / 2 + o * .6, y + w / 2 + g.uniform(-.006, .006), z + t / 2), w, t, PINE, s("p", j, i), **{**FR, "bow": .003}); y += w + .010
        z += t
        if j < 5: [beam(b, (x + g.uniform(-.012, .012), .03, z + .011), (x, .75, z + .011), .024, .022, TNEW, s("st", j, x), **FR) for x in xs]; z += .022
    zt = z
    w = PBuf(); O = A([.12, -.30, 0])                                                                                                           # the two trestles with the boards in work
    for x in (-.85, .80): beam(w, (x, -.80, .46), (x, -.36, .46), .070, .060, OILED, s("tr", x), **UW); [beam(w, (x + q * .10, y, 0), (x + q * .012, y * .985 - .006, .440), .040, .040, OILED, s("tl", x, q, y), up=Y, **UW) for q in (-1, 1) for y in (-.75, -.41)]; [beam(w, (x + q * .072, -.75, .16), (x + q * .072, -.41, .16), .022, .034, OILED, s("tb", x, q), **UW) for q in (-1, 1)]
    beam(w, (-1.30, -.66, .4905 + .017), (1.28, -.65, .4905 + .017), .172, t, PINE, s("w0"), **FR); beam(w, (-1.27, -.468, .4905 + .017), (1.30, -.475, .4905 + .017), .160, t, PINE, s("w1"), **FR); zb = .4905 + t
    put(w, t_square, (.18, -.735, zb + .010), Y, Z, s("sq")); beam(w, (.193, -.745, zb + .0008), (.193, -.572, zb + .0008), .0022, .0010, SOOTB, s("ln"), r=.0002, step=9, amp=0.); beam(w, (-.95, -.69, zb + .004), (.05, -.66, zb + .004), .034, .007, OILED, s("ru"), **OK); [beam(w, (-.95 + .1 * i, -.705 + .003 * i, zb + .0082), (-.95 + .1 * i, -.705 + .003 * i + (.030 if i % 5 == 0 else .016), zb + .0082), .0022, .0010, SOOTB, s("tk", i), r=.0002, step=9, amp=0.) for i in range(1, 10)]
    put(w, t_saw, (.36, -.50, zb + .014), unit([1, .10, 0]), Z, s("sa")); rod(w, (-.62, -.47, zb + .006), (-.52, -.455, zb + .006), .005, SOOTB, s("pc"), 8); sawdust(w, (.30, -.80, 0), .16, .10, .018, s("sd")); b.merge(w.xform(t=O))
    [beam(b, (-1.12 + .16 * i, .62 - .30 * i, zt + .018), (-1.12 + .16 * i + .42, .60 - .28 * i, zt + .018), .10, t, PINE, s("oc", i), **FR) for i in range(2)]
    return res(b, [box_hull(-L / 2, L / 2, .02, .78, 0, zt), box_hull(-1.18, 1.42, -1.05, -.69, .43, zb), box_hull(-.84, -.62, -1.10, -.66, 0, .43), box_hull(.81, 1.03, -1.10, -.66, 0, .43)], pivot="ground level, middle of the front edge of the stack; the trestles stand on -Y (Unreal: +Y)", view=dict(WV, az=-116, fill=.88), close=dict(at=(.2, -.75, .52), dist=1.25, az=-108, pitch=28), connections=[clearance(-1.55)],
               notes="Fresh planks stacked with strips of wood between the layers so that they dry, and two boards on low trestles being marked and cut to length. Stack 2.6 x 0.76 m, 0.41 m high; the whole layout is 1.9 m deep. Keep 0.9 m free in front of the trestles, where the worker stands; from the stack to the trestles it is one step.")

def offcut_sling(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); W = .46; a = np.linspace(-1.42, 1.42, 25); f = lambda th: A([.205 * math.sin(th) * (1 + .10 * abs(th)), .185 - .180 * math.cos(th) + (.05 * max(0, abs(th) - 1.0))])
    G = A([[(x, f(th)[0], f(th)[1] + .004 + .004 * math.sin(x * 22 + th * 3)) for th in a[::-1]] for x in np.linspace(-W / 2, W / 2, 15)]); sheet(b, G[::-1], SAIL, s("cl"), .0045, grime=.5)
    for x in (-W / 2, W / 2): tube(b, [(x, f(t)[0], f(t)[1] + .005) for t in a], .0055, ROPE, 7, s("rp", x))
    for k in (-1, 1): y, z = f(1.42 * k); tube(b, path(s("h", k), [(-.13, y, z - .06), (-.125, y + k * .004, z + .02), (-.10, y - k * .055, z + .15), (0, y - k * .085, z + .185), (.10, y - k * .055, z + .15), (.125, y + k * .004, z + .02), (.13, y, z - .06)], 0, 34), .0095, ROPE, 8, s("hd", k)); [grommet(b, (x, y + k * .004, z - .025), (0, k, .1), seed, .014) for x in (-.127, .127)]
    M = (PINE, TNEW, OILED, TIMBER, PINE, TNEW)
    for i in range(24):
        r, c = (i % 6 - 2.5) * .058, .040 + (i // 6) * .052; y = r * (1 - .10 * (3 - i // 6)); z = c + .020 * abs(r) / .15 + .014; L = g.uniform(.36, .64); x = g.uniform(-.06, .06); w, t = g.uniform(.026, .052), g.uniform(.020, .040); R = rot("z", g.normal(0, .035)) @ rot("y", g.normal(0, .025)) @ rot("x", g.uniform(-.5, .5)); block(b, (L, w, t), (x, y, z + .006), R, M[i % 6], s("st", i), **FR)
    [beam(b, (.30 + .07 * i, -.26 + .12 * i, .014 + .001 * i), (.62 - .06 * i, -.18 + .11 * i, .014), .045, .026, (PINE, TNEW)[i], s("lo", i), **FR) for i in range(2)]
    return res(b, [box_hull(-.32, .32, -.20, .20, 0, .26)], pivot="centre of the bundle on the floor; the sticks lie along X", view=small(.17, 56, .84, .40, az=-122), close=dict(at=(0, -.02, .20), dist=.85, az=-118, pitch=30),
               notes="Carrying cloth of old sail with two rope handles, filled with clean offcuts for the stove; two have dropped beside it. 0.46 m wide, sticks up to 0.64 m, 0.42 m high with the handles.")

def ware_rack_boards(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, H = .66, 1.62; zs = (.22, .56, .88, 1.18, 1.44)
    for k in (-1, 1):                                                                                                                         # two A-frames with rungs that carry loose boards
        [beam(b, (k * hx, q * .29, 0), (k * hx, q * .115, H), .045, .055, OILED, s("po", k, q), up=X, **UW) for q in (-1, 1)]
        for z in zs: d = .29 - .175 * z / H; beam(b, (k * (hx - .006), -d - .045, z - .020), (k * (hx - .006), d + .045, z - .020), .030, .040, OILED, s("ru", k, z), **UW); [rod(b, (k * (hx - .006), q * (d + .030), z - .004), (k * (hx - .006), q * (d + .030), z + .034), .006, OILED, s("pg", k, z, q), 8) for q in (-1, 1)]
    beam(b, (-hx, 0, H + .012), (hx, 0, H + .012), .26, .024, OILED, s("tp"), **UW); [beam(b, (-hx + .02, .262 * (1 - .4 * z / H), z), (hx - .02, .262 * (1 - .4 * z / H), z), .024, .060, OILED, s("br", z), up=Z, **UW) for z in (.09, .74)]; [rod(b, (-hx + .03, .262, .13), (hx - .03, .155, 1.38), .006, IRON, s("cr"), 8)]
    kinds = {.22: ("crock", .92, .19), .56: ("bowl", .92, .215), .88: ("cup", 1.25, .118), 1.18: ("jug", .72, .15)}; pull = {.56: .20}
    for z in zs[:4]:
        d = .29 - .175 * z / H; y = -pull.get(z, 0.); beam(b, (-hx - .10, y, z + .011), (hx + .10, y, z + .011), 2 * d * .92, .022, PINE, s("bo", z), **UW); kd, sc, dx = kinds[z]; rows = (0,) if kd in ("bowl", "crock") else (-d * .42, d * .42)
        for r in rows: ware(b, -hx + .06, hx - .06 - (.34 if z == .56 else 0), y + r, z + .0225, kd, sc, dx, s("wa", z, r))
    beam(b, (hx + .115, -.34, .03), (hx + .235, .02, 1.42), .20, .022, PINE, s("sp"), up=X, **UW); [pot(b, "cup", (hx + .30, -.42 + .11 * i, 0), 1.2, s("fl", i)) for i in range(2)]                                                                   # the empty board waits beside the rack
    over_flat(b, .10, .52, -.130, .130, H + .024, .34, .20, FLAX, s("cl"))
    return res(b, [box_hull(-hx - .03, hx + .03, -.31, .31, 0, .80), box_hull(-hx - .03, hx + .03, -.24, .24, .80, H + .03), box_hull(-hx - .1, hx + .1, -.44, .0, .55, .66), box_hull(hx + .08, hx + .26, -.42, .06, 0, 1.42)], pivot=FLOOR, view=dict(WV, az=-116, fill=.84), close=dict(at=(-.1, -.25, .84), dist=1.35, az=-112, pitch=16), connections=[clearance(-.95)],
               notes="Rack for loose ware boards between two A-frames, half filled: crocks, bowls, cups and small jugs still damp from the wheel. One board has been pulled 0.2 m forward to be unloaded, an empty one leans at the side. 1.52 m wide, 0.66 m deep, 1.65 m high. Leave 1.2 m in front for a person with a board in their arms.")
