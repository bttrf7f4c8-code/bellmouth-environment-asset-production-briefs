"""Freight at the hangar: flat trolley loaded with crates, crate stacks for the hangar floor."""
from af_base import *
CAT = "Vehicles and travel"
def stack(b, seed, cells, base):
    """cells = (x, y, level z, width, depth, height, yaw in degrees)."""
    top = []
    for i, (x, y, z, w, d, h, a) in enumerate(cells):
        if z: z = max(t for X_, Y_, W_, D_, t in top if abs(x - X_) < W_ / 2 and abs(y - Y_) < D_ / 2) + .0145          # on the lid battens of the crate below
        top.append((x, y, w, d, z + h)); fcrate(b, V(x, y, base + z), w, d, h, math.radians(a), key_seed(seed, "c", i))
def trolley(seed):
    """Flat four-wheeled trolley; front axle on a turntable with a draw bar."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); L_, W_, zt = 2.10, 1.06, .52; n = 7; w = W_ / n; Q = dict(r=.005, step=.10, amp=.0018, chips=.004, grime=.55)
    [beam(b, (-L_ / 2, -W_ / 2 + w * (i + .5), zt - .018), (L_ / 2 + .004 * (i % 3), -W_ / 2 + w * (i + .5), zt - .018), w - .005, .036, OILED, K("d", i), **Q) for i in range(n)]
    [beam(b, (-L_ / 2 + .03, s * .34, zt - .081), (L_ / 2 - .03, s * .34, zt - .081), .070, .090, OILED, K("l", s), **Q) for s in (-1, 1)]; [beam(b, (x, -W_ / 2 + .02, zt - .162), (x, W_ / 2 - .02, zt - .162), .090, .072, OILED, K("x", x), **Q) for x in (-.72, .72)]
    [lobox(b, (.040, W_ + .010, .006), (s * (L_ / 2 - .025), 0, zt + .003), I3, IRON, K("e", s), .0008, .6) for s in (-1, 1)]; [bolt(b, (s * (L_ / 2 - .025), y, zt + .005), Z, .009, K("eb", s, y)) for s in (-1, 1) for y in np.linspace(-.46, .46, 5)]
    lathe(b, [(0, -.008), (.17, -.008), (.17, .008), (0, .008)], (.72, 0, zt - .206), Z, 30, IRON, K("t1")); lathe(b, [(0, -.007), (.15, -.007), (.15, .007), (0, .007)], (.72, 0, zt - .221), Z, 30, IRON, K("t2")); R = .165
    for x in (-.72, .72):
        z0 = zt - .198 if x < 0 else zt - .228; [beam(b, (x, s * .30, z0), (x, s * .30, R - .02), .070, .030, IRON, K("h", x, s), up=Y, r=.003, step=.06, amp=.0004, grime=.6) for s in (-1, 1)]; beam(b, (x, -.33, z0 - .014), (x, .33, z0 - .014), .080, .028, OILED, K("hb", x), **Q); rod(b, (x, -.50, R), (x, .50, R), .015, STEELW, K("a", x), 12)
        for s in (-1, 1):
            c = V(x, s * .43, R); lathe(b, [(R - .034, -.030), (R - .004, -.032), (R, -.026), (R, .026), (R - .004, .032), (R - .034, .030)], c, Y, 34, RUB, K("ty", x, s), grime=.7); lathe(b, [(0, -.040), (.034, -.040), (.034, -.012), (R - .030, -.020), (R - .030, .020), (.034, .012), (.034, .040), (0, .040)], c, Y, 30, GIRON, K("wh", x, s), grime=.6); lathe(b, [(0, 0), (.022, 0), (.020, .016), (0, .020)], c + Y * s * .040, Y * s, 14, BRASS, K("cap", x, s))
    p0, p1 = V(.86, 0, zt - .235), V(1.62, 0, .30); [beam(b, (.74, s * .13, zt - .241), p1 + V(-.52, s * .035, .045 - .02), .030, .024, IRON, K("db", s), **{**Q, "chips": 0., "amp": .0006}) for s in (-1, 1)]; rod(b, (1.04, 0, .305), p1 + V(.10, 0, .02), .016, IRON, K("dr"), 12); rod(b, p1 + V(.10, -.17, .02), p1 + V(.10, .17, .02), .015, IRON, K("dh"), 12); [blob(b, p1 + V(.10, s * .172, .02), (.021,) * 3, IRON, K("dk", s), 1, amp=.0) for s in (-1, 1)]
    stack(b, K("st"), ((-.70, -.23, 0, .60, .46, .34, 2), (-.72, .25, 0, .58, .44, .36, -3), (-.06, -.24, 0, .58, .46, .34, -2), (-.05, .26, 0, .60, .44, .36, 1), (.60, -.22, 0, .62, .46, .30, 3), (.62, .27, 0, .56, .42, .36, -2), (-.64, -.21, .345, .56, .42, .30, -5), (-.66, .23, .365, .50, .40, .28, 6), (.02, -.20, .345, .52, .42, .30, 4), (.05, .25, .365, .54, .40, .30, -4)), zt + .006)
    g = [V(x, y, z) for x, y, z in ((-.36, -W_ / 2 - .012, zt - .03), (-.36, -.50, zt + .40), (-.36, -.44, zt + .672), (-.36, 0, zt + .690), (-.36, .44, zt + .672), (-.36, .515, zt + .40), (-.36, W_ / 2 + .012, zt - .03))]; tube(b, spline(A(g), 40), .008, ROPE, 8, K("r1")); [ring(b, p - Z * .012, .016, .004, X, IRON, K("ri", i), 14, 6) for i, p in enumerate((g[0], g[-1]))]
    return res(b, [box_hull(-L_ / 2, L_ / 2, -W_ / 2, W_ / 2, 0, zt), box_hull(-1.02, .95, -.52, .52, zt, zt + .37), box_hull(-.95, .35, -.46, .46, zt + .37, zt + .68)], pivot="middle of the trolley on the ground; the draw bar points to +X", view=dict(az=-125, eye=1.5, fill=.82), close=dict(at=(.3, -.4, .75), dist=1.9, az=-120, pitch=14), notes="Flat trolley with ten crates under a rope, draw bar down. Deck 2.10 x 1.06 m, 0.52 m high.")
def tall(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); C_ = ((-1.10, .40, 0, .90, .66, .62, 0), (-.12, .42, 0, .88, .70, .66, 2), (.86, .38, 0, .92, .64, .60, -2), (-1.08, .42, .625, .84, .60, .56, -2), (-.14, .40, .665, .82, .60, .54, 3), (.80, .42, .605, .70, .56, .46, 5), (-.98, .40, 1.19, .70, .52, .44, 4), (-.18, .42, 1.21, .60, .48, .40, -6), (-.66, -.36, 0, .72, .54, .46, 9), (.20, -.34, 0, .60, .50, .40, -7), (-.62, -.36, .465, .52, .42, .34, -4)); stack(b, seed, C_, .10)
    for y in (.16, .66): beam(b, (-1.62, y, .05), (1.40, y, .05), .090, .100, OILED, K("s", y), r=.006, step=.12, amp=.002, chips=.005, grime=.6)
    for y in (-.54, -.18): beam(b, (-1.08, y, .05), (.56, y, .05), .090, .100, OILED, K("t", y), r=.006, step=.12, amp=.002, chips=.005, grime=.6)
    return res(b, [box_hull(-1.62, 1.40, .04, .78, 0, .72), box_hull(-1.56, 1.18, .08, .74, .72, 1.28), box_hull(-1.36, .16, .10, .70, 1.28, 1.74), box_hull(-1.08, .54, -.66, -.06, 0, .56), box_hull(-.90, -.34, -.60, -.12, .56, .92)], pivot="middle of the stack on the floor, the wall lies at y = 0.80", view=dict(az=-110, eye=1.6, fill=.80), close=dict(at=(-.3, -.4, .8), dist=2.6, az=-105, pitch=10), notes="Eleven freight crates of different size on bearers, stacked against a wall, 1.75 m high.")
def low(seed):
    b = PBuf(); C_ = ((-.52, .10, 0, .92, .70, .60, 4), (.50, .16, 0, .84, .64, .56, -8), (-.44, .10, .605, .66, .52, .44, -10), (.56, -.62, 0, .56, .44, .36, 22)); K = lambda *k: key_seed(seed, *k); stack(b, seed, C_, 0.); q = spline(A([(-.80, -.42, .012), (-.60, -.62, .012), (-.30, -.52, .014), (-.40, -.36, .016), (-.66, -.40, .030), (-.62, -.56, .030), (-.42, -.54, .030), (-.38, -.42, .032), (-.10, -.44, .012), (.10, -.52, .012)]), 60); tube(b, q, .010, ROPE, 8, K("r"))
    return res(b, [box_hull(-1.0, -.04, -.28, .48, 0, .60), box_hull(.04, .96, -.22, .54, 0, .56), box_hull(-.80, -.08, -.20, .40, .60, 1.05), box_hull(.24, .88, -.88, -.36, 0, .36)], pivot="middle of the group on the ground", view=dict(az=-115, eye=1.6, fill=.74), close=dict(at=(0, -.1, .5), dist=2., az=-110, pitch=14), notes="Four crates as they were set down, with a length of rope on the ground.")
from af_plane import RUB
ROWS = [(402, "AirFreight_TrolleyTenCrates", trolley), (1382, "AirFreight_CrateStackAtWall", tall), (1382, "AirFreight_CratesSetDown", low)]
