"""Iron conservatory after the garden picture: terrace behind green iron columns, cream glazed screen, curved glass roof against a house wall. Runs along X, y = 0 is the face of the house wall, z = 0 the floor."""
from cp_base import *
LB, YC, YS, ZE, ZW_ = 4.0, -4.50, -2.70, 3.30, 5.35      # bay, column axis, screen, eave, top of the roof at the wall
AY, AZ = -YC, ZW_ - ZE
def rp(t, off=0.):
    """Roof line: t = 0 at the eave, pi / 2 at the house wall; off = distance outwards."""
    t = np.asarray(t, float); y, z = -AY * np.cos(t), ZE + AZ * np.sin(t); n = np.stack([-np.cos(t) / AY, np.sin(t) / AZ], -1); n /= np.linalg.norm(n, axis=-1)[..., None]; return y + n[..., 0] * off, z + n[..., 1] * off
def rz(y, off=0.): T = np.linspace(0, math.pi / 2, 181); a, c = rp(T, off); return np.interp(y, a, c)
T_ = np.r_[0, np.arccos(np.clip(1 - np.linspace(0, 1, 25)[1:] ** 1.5, 0, 1))]
def rline(x, off, t=None): y, z = rp(T_ if t is None else t, off); return np.c_[np.full(len(y), x), y, z]
def rib(b, x, h, w, seed, off=0., mat=GIRON): return sweep(b, rline(x, off - h / 2), w, h, (1, 0, 0), mat, seed, .5, bevel=.10)
def roof(b, ctx, x0, x1, seed, ribs=True, ext=.0):
    """Curved glass on ribs every metre, five glazing purlins, gutter in front, lead flashing at the wall."""
    n = int(round(x1 - x0))
    for i in range(n + 1):
        x = x0 + i; e = 1 if i == 0 else (-1 if i == n else 0); main = i % 2 == 1; rib(b, x, .13 if main else .055, .055 if main else .036, key_seed(seed, "r", i))
        if main: q = T_[2:-1]; p, N0 = rline(x, .004, np.arccos(np.clip(1 - np.linspace(.06, .97, 22) ** 1.5, 0, 1))), None; nn = rline(x, 1., np.arccos(np.clip(1 - np.linspace(.06, .97, 22) ** 1.5, 0, 1))) - p; [rivets(b, p + V(s * .017, 0, 0), nn, .006, key_seed(seed, i, s)) for s in ()]
    a, c = x0 - ext, x1 + ext; G = rline(0, .012); g = np.array([[(x, p[1], p[2]) for x in (a, c)] for p in G])[::-1]; glass_sheet(b, g, key_seed(seed, "gl"), .006)
    for k, t in enumerate((.20, .42, .66, .92, 1.22)): y, z = rp(t, .012 + .016); m = rp(t, 1.); nv = unit(V(0, m[0] - y, m[1] - z)); sweep(b, [(a, y, z), (c, y, z)], .030, .026, np.cross(nv, V(1, 0, 0)), GIRON, key_seed(seed, "pu", k), .5)
    y, z = rp(0.); pr = [(.0, -.02), (-.05, -.075), (-.12, -.078), (-.165, -.035), (-.172, .030), (-.160, .030), (-.152, -.026), (-.112, -.064), (-.055, -.061), (-.010, -.012)]; extr(b, [(a, y - .015, z - .02), (c, y - .015, z - .02)], ccw([(-u, v) for u, v in pr])[::1], PATINA, 9, .6)
    slab_grid(b, np.array([[(x, q, w_) for q, w_ in ((-.34, rz(-.34) + .034), (-.17, rz(-.17) + .040), (-.02, rz(-.02) + .050), (-.006, ZW_ + .19))] for x in np.linspace(a, c, 5)]), .004, LEAD, 10, grime=.5)
def wall_plate(b, x0, x1, seed): tb(b, FL, x0, x1, -.11, -.005, ZW_ - .24, ZW_ - .07, P_CREAM, seed, checks=0)
def front(b, ctx, x0, x1, xs, seed, ext=.0):
    """Row of cast columns with arched brackets under an iron beam."""
    a, c = x0 - ext, x1 + ext; zb = 2.98
    ibar(b, [(x, YC, zb + .13) for x in np.linspace(a, c, 7)], (0, 1, 0), .24, .15, key_seed(seed, "bm"), pitch=.20, r=.009, heads=(-1,)); lobox(b, (c - a, .19, .045), ((a + c) / 2, YC, zb + .272), I3, GIRON, 5, .0002, .5); lobox(b, (c - a, .025, .034), ((a + c) / 2, YC - .088, zb + .040), I3, GIRON, 6, .0002, .5)
    for i, x in enumerate(xs):
        cast_column(b, (x, YC, 0), zb, key_seed(seed, "c", i), r=.072, base=.62, cap=.16); ctx.hulls.append(disc_hull(.10, 0, zb, 8, (x, YC))); ctx.hbox(x - .13, x + .13, YC - .13, YC + .13, 0, .30)
        for d in (-1, 1): spandrel(b, V(x + d * .085, YC, zb), (d, 0, 0), .86, key_seed(seed, "s", i, d), .05, drop=.72)
        lathe(b, [(0, 0), (.050, 0), (.060, .012), (.040, .030), (0, .034)], (x, YC - .012, zb + .13), (0, -1, 0), 16, GIRON, 7)
    ctx.hbox(x0, x1, YC - .10, YC + .10, zb, ZE)
def floor(b, ctx, x0, x1, seed, y0=-4.86):
    """Flagged floor on a low stone plinth that shows 0.60 m above the garden."""
    pave(b, I3, 0., key_seed(seed, "fl"), [(x0, y0 + .42), (x1, y0 + .42), (x1, 0), (x0, 0)], h=.52, lo=.55, hi=.95, moss=.06); bx(b, FL, x0 + .004, x1 - .004, y0 + .16, -.002, -.70, -.07, GRIT, 3, r=0, grime=.9); f = frame((x0, y0 + .03, 0), (0, -1, 0)); coursed(b, f, 0, x1 - x0, [.24, .22, .20], .40, .80, key_seed(seed, "pl"), -.80, periodic=True, depth=.16, spacing=.11, moss=.25); s = x0
    for i, l in enumerate(split_len(x1 - x0, .75, 1.2, np.random.default_rng(key_seed(seed, "cp")))): hew(b, (l - .006, .43, .13), (s + l / 2, y0 + .21, -.065), I3, LIME, key_seed(seed, "cp", i), r=.022, amp=.005, chips=.02, moss=.15); s += l
    ctx.hbox(x0, x1, y0, 0, -.80, 0)
def pane(b, x0, x1, z0, z1, y=YS): return lobox(b, (x1 - x0, .006, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), I3, CLEAR, 3, .0, .1)
def bar(b, x0, x1, z0, z1, seed, y=YS, d=.05, mat=P_CREAM): v = z1 - z0 > x1 - x0; return tb(b, FL, x0, x1, y - d / 2, y + d / 2, z0, z1, mat, seed, "w" if v else "u", checks=0, r=.003, grime=.3)
Z1, Z2, Z3 = .78, 2.42, 3.24                           # top of the panels, transom, head beam
def field_(b, x0, x1, seed, low=True, fan=True):
    """One field between two posts (clear width): boarded panel, large pane with one bar, fan light, upper pane up to the roof."""
    r = np.random.default_rng(seed); m = (x0 + x1) / 2
    if low:
        n = max(3, int(round((x1 - x0) / .13))); w = (x1 - x0) / n; [tb(b, FL, x0 + i * w + .001, x0 + (i + 1) * w - .001, YS - .012, YS + .012, .10, Z1 - .06, P_CREAM, key_seed(seed, "pb", i), "w", checks=0, r=.003, grime=.45) for i in range(n)]; bar(b, x0, x1, .0, .10, key_seed(seed, "a"), d=.075); bar(b, x0, x1, Z1 - .06, Z1, key_seed(seed, "b"), d=.085); pane(b, x0, x1, Z1, Z2); bar(b, m - .012, m + .012, Z1, Z2, key_seed(seed, "c"), d=.032); bar(b, x0, x1, 1.92, 1.944, key_seed(seed, "d"), d=.030)
    if fan:
        R = (x1 - x0) / 2 - .004; q = np.linspace(0, math.pi, 25); H_ = min(R, Z3 - Z2 - .09) / R; sweep(b, np.c_[m - (R - .015) * np.cos(q), np.full(25, YS), Z2 + .005 + (R - .015) * H_ * np.sin(q)], .036, .030, (0, 1, 0), P_CREAM, key_seed(seed, "arc"), .3)
        for a in (math.pi / 4, math.pi / 2, 3 * math.pi / 4): ts(b, (m - .10 * math.cos(a), YS, Z2 + .01 + .10 * H_ * math.sin(a)), (m - (R - .02) * math.cos(a), YS, Z2 + .01 + (R - .02) * H_ * math.sin(a)), .020, .022, P_CREAM, key_seed(seed, "ray", a), up=(0, 1, 0), checks=0, r=.002)
        sweep(b, np.c_[m - .10 * np.cos(q[::3]), np.full(9, YS), Z2 + .005 + .10 * H_ * np.sin(q[::3])], .024, .026, (0, 1, 0), P_CREAM, key_seed(seed, "hub"), .3)          # small arch where the rays start
    pane(b, x0, x1, Z2, Z3)
    zt = rz(YS) - .055; pane(b, x0, x1, Z3 + .12, zt - .08); bar(b, m - .014, m + .014, Z3 + .12, zt - .06, key_seed(seed, "u"), d=.032)
def screen(b, ctx, x0, x1, posts, seed, door=None, ext=0.):
    """Cream timber screen between terrace and room. posts = x of the posts, door = (x0, x1) clear opening."""
    a, c = x0 - ext, x1 + ext; zt = rz(YS) - .055; w = .035; bar(b, a, c, Z3, Z3 + .12, key_seed(seed, "hd"), d=.13); bar(b, a, c, zt - .08, zt, key_seed(seed, "tp"), d=.10); [lobox(b, (c - a, .020, .026), ((a + c) / 2, YS + s * .073, Z3 + .100), I3, P_CREAM, 5, .0002, .3) for s in (-1, 1)]
    P = [(x + w * (x == x0), w if x in (x0, x1) else 2 * w) for x in posts]
    for i, x in enumerate(posts): u0, u1 = x - (ext if x == x0 else w), x + (ext if x == x1 else w); bar(b, u0, u1, 0, zt - .08, key_seed(seed, "po", i), d=.085)
    for i, (p, q) in enumerate(zip(posts[:-1], posts[1:])):
        u0, u1 = p + w, q - w; dr = door and abs(p - door[0]) < .1; bar(b, u0, u1, Z2 - .035, Z2 + .035, key_seed(seed, "tr", i), d=.095)
        if dr: field_(b, u0, u1, key_seed(seed, "f", i), low=False)
        else: field_(b, u0, u1, key_seed(seed, "f", i)); ctx.hbox(p, q, YS - .05, YS + .05, 0, Z2)
    ctx.hbox(x0, x1, YS - .06, YS + .06, Z2 - .03, zt)
def roof_hulls(ctx, x0, x1): t = np.linspace(0, math.pi / 2, 6); ctx.hulls += [[(x, *p) for x in (x0, x1) for q in (u, v) for p in [tuple(float(k) for k in rp(q, o)) for o in (-.03, .05)]] for u, v in zip(t[:-1], t[1:])]
CON = lambda: [("bay start", (0, YC, 0), (-1, 0, 0)), ("bay end", (LB, YC, 0), (1, 0, 0)), ("house wall", (LB / 2, 0, 0), (0, 1, 0)), ("steps", (LB / 2, -4.86, 0), (0, -1, 0))]
def bay_common(seed, posts, door):
    ctx = Ctx(seed); b = ctx.b; e = .03; floor(b, ctx, 0, LB, key_seed(seed, "f")); front(b, ctx, 0, LB, (1.0, 3.0), key_seed(seed, "c"), e); roof(b, ctx, 0, LB, key_seed(seed, "r"), ext=e); wall_plate(b, -e, LB + e, 4); screen(b, ctx, 0, LB, posts, key_seed(seed, "s"), door, e); roof_hulls(ctx, 0, LB)
    for x in (1.0, 3.0): z = float(rz(-1.35)) - .14; street_lantern(b, (x, -1.35, z), .13, .40, key_seed(seed, "l", x)) if x == 1.0 else None
    return ctx
NB = "Terrace 1.8 m deep behind the columns, room 2.7 m deep behind the screen, curved glass roof from 3.30 m at the gutter to 5.35 m at the wall. The back is open: it needs a plain house wall at least 5.6 m high above this floor. The floor lies 0.60 m above the garden."
def cons_bay(seed):
    ctx = bay_common(seed, [0., 1., 2., 3., 4.], None)
    return udone(ctx, module=(LB, 0, 0), clips=tile_clips(x0=0, x1=LB, cap=True), pivot="on the floor at the start of the bay, on the face of the house wall; the garden side looks to -Y (Unreal: +Y)", connections=CON(), view=dict(az=-58, eye=1.7, ground_z=-.60, fill=1.0), close=dict(at=(2., -4.5, 2.5), az=-60, pitch=2, dist=2.8), notes="Closed bay, 4 m long. " + NB)
def cons_door_bay(seed):
    ctx = bay_common(seed, [0., 1., 3., 4.], (1., 3.))
    return udone(ctx, module=(LB, 0, 0), clips=tile_clips(x0=0, x1=LB, cap=True), pivot="on the floor at the start of the bay, on the face of the house wall; the garden side looks to -Y (Unreal: +Y)", connections=CON() + [("hinge left", (1.045, YS - .0, .012), (0, -1, 0)), ("hinge right", (2.955, YS - .0, .012), (0, -1, 0))], view=dict(az=-58, eye=1.7, ground_z=-.60, fill=1.0), close=dict(at=(1.05, -2.7, 2.35), az=-62, pitch=2, dist=2.0), notes="Bay with a double door, clear opening 1.91 x 2.37 m. Hang the door leaf twice: on 'hinge left' as it is, on 'hinge right' turned by 180 degrees. " + NB)
def cons_leaf(seed):
    """Door leaf, both sides alike, so that one mesh serves left and right."""
    ctx = Ctx(seed); b = ctx.b; W, H, t = .945, 2.355, .045; g = lambda *a, s=0, d=t: tb(b, FL, a[0], a[1], -d / 2, d / 2, a[2], a[3], P_CREAM, key_seed(seed, *a), "w" if a[3] - a[2] > a[1] - a[0] else "u", checks=0, r=.003, grime=.4)
    g(0, .085, 0, H); g(W - .085, W, 0, H); g(.085, W - .085, 0, .17); g(.085, W - .085, .70, .80); g(.085, W - .085, H - .09, H); g(.085, W - .085, .17, .70, d=.018)
    for s in (-1, 1): [sweep(b, [p, q], .016, .010, V(0, 1, 0), P_CREAM, 5, .4) for p, q in (((.10, s * .013, .185), (W - .10, s * .013, .185)), ((.10, s * .013, .685), (W - .10, s * .013, .685)), ((.10, s * .013, .185), (.10, s * .013, .685)), ((W - .10, s * .013, .185), (W - .10, s * .013, .685)))]
    lobox(b, (W - .17, .006, H - .89), (W / 2, 0, (.80 + H - .09) / 2), I3, CLEAR, 3, .0, .1); g(W / 2 - .012, W / 2 + .012, .80, H - .09, d=.030); [g(.085, W - .085, z - .012, z + .012, d=.030) for z in (1.29, 1.78)]
    for s in (-1, 1): lobox(b, (.036, .005, .20), (W - .043, s * (t / 2 + .002), 1.02), I3, BRASS, 6, .0001, .5); rod(b, (W - .043, s * t / 2, 1.05), (W - .043, s * (t / 2 + .050), 1.05), .008, BRASS, 7, 10); tube(b, bez([(W - .043, s * (t / 2 + .046), 1.05), (W - .10, s * (t / 2 + .050), 1.052), (W - .155, s * (t / 2 + .044), 1.040)], 5), .0085, BRASS, 8, 8)
    [rod(b, (-.004, 0, z - .05), (-.004, 0, z + .05), .009, BRASS, 9, 10) for z in (.25, 1.18, 2.10)]; ctx.hbox(0, W, -t / 2, t / 2, 0, H)
    return udone(ctx, module=None, pivot="axis of the hinges at the lower edge; the closed leaf runs along +X", connections=[("hinge", (0, 0, 0), (-1, 0, 0))], view=dict(az=-60, eye=1.5, ground_z=0, fill=1.0), close=dict(at=(.8, 0, 1.05), az=-60, pitch=5, dist=1.2), notes="Glazed door leaf of the conservatory, 0.945 x 2.355 m, the same on both faces: turned by 180 degrees it is the right-hand leaf. Turn it round local Z to open; both directions are free.")
def cons_end(seed):
    """End wall, the same seen from both sides: iron arch over the terrace, cream glazed wall at the room."""
    ctx = Ctx(seed); b = ctx.b; h = .075; ys = [YS, YS / 2, 0.]
    f = frame((h * 0, YC + .36 - .72, 0), (1, 0, 0))
    bx(b, FL, -h + .02, h - .02, -4.80, -.01, -.70, -.012, GRIT, 3, r=0, grime=.9); [coursed(b, fr, 0, 4.86, [.24, .22, .20], .42, .85, key_seed(seed, "pl", i), -.80, depth=.07, spacing=.12, moss=.25, rr=.016, dome=.010) for i, fr in enumerate((frame((h, -4.86, 0), (1, 0, 0)), frame((-h, 0, 0), (-1, 0, 0))))]; s = -4.86
    for i, l in enumerate(split_len(4.86, .7, 1.1, np.random.default_rng(key_seed(seed, "cp")))): hew(b, (l - .006, 2 * h + .02, .13), (0, s + l / 2, -.065), rot("z", math.pi / 2), LIME, key_seed(seed, "cp", i), r=.018, amp=.004, chips=.016, moss=.15); s += l
    cast_column(b, (0, YC, 0), 2.98, key_seed(seed, "c"), r=.072, base=.62); lobox(b, (.15, .19, .32), (0, YC, 3.14), I3, GIRON, 5, .0002, .5); spandrel(b, V(0, YC + .085, 2.98), (0, 1, 0), .82, key_seed(seed, "sp"), .05, drop=.72); ctx.hbox(-h, h, YC - .13, YC + .13, 0, ZE); ibar(b, [(0, y, 3.11) for y in np.linspace(YC + .09, YS - .05, 7)], (1, 0, 0), .24, .12, key_seed(seed, "tb"), pitch=.20, r=.008, heads=(-1,)); ctx.hbox(-h, h, YC, YS, 2.98, 3.24)
    rib(b, 0, .16, .12, key_seed(seed, "rb"), off=.040); q = np.arccos(np.clip(1 - np.linspace(.05, .97, 24) ** 1.5, 0, 1)); p = rline(0, .040, q); nn = rline(0, 1.04, q) - p; [rivets(b, p + V(e * .040, 0, 0), nn, .008, key_seed(seed, "rv", e)) for e in (-1, 1)]
    for i, y in enumerate((-4.05, -3.60, -3.15)): sweep(b, [(0, y, 3.24), (0, y, float(rz(y, -.13)))], .030, .034, (1, 0, 0), GIRON, 6 + i, .5)       # glazed fan over the terrace arch
    Y = np.linspace(YC + .12, YS, 9); slab_poly(b, [(YC + .12, 3.24), (YS - .04, 3.24)] + [(y, float(rz(y, -.11))) for y in Y[::-1]], .006, CLEAR, 8)
    X = lambda y0, y1, z0, z1, sd, d=.05: tb(b, YF, y0, y1, z0, z1, -d / 2, d / 2, P_CREAM, key_seed(seed, "w", sd), "v" if z1 - z0 > y1 - y0 else "u", checks=0, r=.003, grime=.3)
    for i, (y0, y1) in enumerate(((YS - .045, YS + .045), (YS / 2 - .035, YS / 2 + .035), (-.075, -.004))): X(y0, y1, 0, float(rz((y0 + y1) / 2, -.13)) , i, .10)
    for i, (y0, y1) in enumerate(((YS + .045, YS / 2 - .035), (YS / 2 + .035, -.075))):
        n = 9; w = (y1 - y0) / n; [X(y0 + k * w + .001, y0 + (k + 1) * w - .001, .10, Z1 - .06, ("b", i, k), .024) for k in range(n)]; X(y0, y1, 0, .10, ("s", i), .085); X(y0, y1, Z1 - .06, Z1, ("r", i), .09); X(y0, y1, Z2 - .035, Z2 + .035, ("t", i), .09); X(y0, y1, Z3, Z3 + .12, ("h", i), .10); m = (y0 + y1) / 2; [X(m - .012 + o, m + .012 + o, Z1, Z2 - .035, ("m", i, o), .03) for o in (-.21, .21)]; X(m - .012, m + .012, Z2 + .035, Z3, ("m2", i), .03); X(m - .012, m + .012, Z3 + .12, float(rz(m, -.13)), ("m3", i), .03)
        slab_poly(b, [(y0, Z1), (y1, Z1), (y1, Z3), (y0, Z3)], .006, CLEAR, 9); slab_poly(b, [(y0, Z3 + .12), (y1, Z3 + .12)] + [(y, float(rz(y, -.11))) for y in np.linspace(y0, y1, 5)[::-1]], .006, CLEAR, 10)
    ctx.hbox(-h, h, -4.86, 0, -.80, 0); ctx.hbox(-.06, .06, YS, 0, 0, Z3 + .12); ctx.hulls.append([(x, y, z) for x in (-.06, .06) for y, z in [(YS, Z3), (0, Z3), (0, ZW_)] + [(float(y), float(rz(y))) for y in (YS, -1.8, -.9)]])
    return udone(ctx, module=None, pivot="on the floor in the plane of the joint, on the face of the house wall", connections=[("bay on the right", (h, YC, 0), (1, 0, 0)), ("bay on the left", (-h, YC, 0), (-1, 0, 0))], view=dict(az=-30, eye=1.7, ground_z=-.60, fill=1.0), close=dict(at=(0, -3.6, 3.2), az=-20, pitch=2, dist=2.6), notes="End of the conservatory, 0.15 m thick and the same on both faces: it closes the left and the right end without turning. The terrace passes through under the iron arch (1.7 m wide, 2.26 m high at the bracket, 2.98 m in the middle), the room behind the screen is closed.")
YF = (V(0, 0, 0), np.stack([V(0, 1, 0), V(0, 0, 1), V(1, 0, 0)], 1))                         # u = y, v = z, w = x
def slab_poly(b, P, t, mat, seed): return prism(b, ccw(P), (V(t / 2, 0, 0), YF[1]), t, mat, seed, grime=.1)
def cons_steps(seed):
    """Three broad steps between low cheeks, from the garden up to the terrace."""
    ctx = Ctx(seed); b = ctx.b; W, r, g = 2.0, .20, .34
    for i in range(3):
        y1 = -i * g; z = -.60 + (3 - i) * r - r if False else -i * r - r; xs = np.linspace(-W / 2, W / 2, 3 if i % 2 else 2); [hew(b, (c - a - .006, g + .05, r + .04), ((a + c) / 2, y1 - g / 2 + .0, z + (r - r) - (r + .04) / 2 + .0), I3, LIME, key_seed(seed, i, a), r=.024, amp=.006, chips=.028, moss=.2) for a, c in zip(xs[:-1], xs[1:])]; ctx.hbox(-W / 2, W / 2, y1 - g, y1, -.75, z)
    bx(b, FL, -W / 2 + .02, W / 2 - .02, -.62, -.01, -.70, -.46, GRIT, 3, r=0, grime=.9)
    for s in (-1, 1): hew(b, (.26, 1.16, .72), (s * (W / 2 + .13), -.58, -.44), I3, LIME, key_seed(seed, "ck", s), r=.03, amp=.007, chips=.03, moss=.3); hew(b, (.36, .36, .10), (s * (W / 2 + .13), -.98, -.03), I3, LIME, key_seed(seed, "cp", s), r=.024, amp=.005, chips=.02, moss=.25); ctx.hbox(*sorted((s * W / 2, s * (W / 2 + .26))), -1.16, 0, -.80, -.02)
    return udone(ctx, module=None, pivot="middle of the upper edge, level with the terrace floor, on the front of the plinth", connections=[("terrace", (0, 0, 0), (0, 1, 0)), ("garden", (0, -1.02, -.60), (0, -1, 0))], view=dict(az=-60, eye=1.6, ground_z=-.60, fill=1.0), close=dict(at=(.4, -.5, -.3), az=-60, pitch=24, dist=1.8), notes="Two broad stone treads and the garden itself make three risers of 20 cm up to the terrace, 2.0 m wide between low cheeks. The flat stones on the cheeks carry a plant pot of up to 34 cm.")
def cons_chair(seed):
    """Slatted garden armchair with a flat cushion."""
    ctx = Ctx(seed); b = ctx.b; W, D_ = .60, .58; M = TIMBER; sd = lambda *a: key_seed(seed, *a); lean_ = .20
    for s in (-1, 1):
        x = s * (W / 2 - .024); ts(b, (x, -D_ / 2 + .025, 0), (x, -D_ / 2 + .025, .635), .046, .046, M, sd("f", s), checks=0, r=.005); sweep(b, bez([(x, D_ / 2 + .02, 0), (x, D_ / 2 - .045, .22), (x, D_ / 2 - .040, .42), (x, D_ / 2 + .10, .95)], 6), .042, .050, (1, 0, 0), M, sd("b", s), .45, bevel=.12); ts(b, (x, -D_ / 2 - .03, .655), (x, D_ / 2 + .035, .645), .070, .028, M, sd("a", s), checks=0, r=.008); [ts(b, (x, -D_ / 2 + .05, z), (x, D_ / 2 - .055, z - .01), .026, h, M, sd("r", s, z), checks=0, r=.003) for z, h in ((.385, .070), (.150, .036))]
    ts(b, (-W / 2 + .05, -D_ / 2 + .025, .385), (W / 2 - .05, -D_ / 2 + .025, .385), .026, .070, M, sd("fr"), checks=0, r=.003); ts(b, (-W / 2 + .05, D_ / 2 - .05, .375), (W / 2 - .05, D_ / 2 - .05, .375), .026, .070, M, sd("br"), checks=0, r=.003); ts(b, (-W / 2 + .05, 0, .150), (W / 2 - .05, 0, .150), .026, .034, M, sd("st"), checks=0, r=.003)
    for i, y in enumerate(np.linspace(-D_ / 2 + .035, D_ / 2 - .095, 7)): lobox(b, (W - .10, .058, .018), (0, y, .430 - .010 * i / 6), I3, M, sd("s", i), .0006, .45)
    p = lambda z: D_ / 2 - .040 + .14 * (z - .42) / .53; tl = math.atan2(.14, .53); [ts(b, (-W / 2 + .05, p(z), z), (W / 2 - .05, p(z), z), .024, h, M, sd("bk", z), up=(0, math.sin(tl), math.cos(tl)), checks=0, r=.003) for z, h in ((.905, .080), (.520, .046))]; [ts(b, (x, p(.545), .545), (x, p(.865), .865), .046, .014, M, sd("v", x), up=(0, 1, 0), checks=0, r=.002) for x in np.linspace(-.205, .205, 6)]
    u, v = np.linspace(-1, 1, 15), np.linspace(-1, 1, 15); se = lambda a: 1 - np.abs(a) ** 5; top_ = np.array([[(x * (W / 2 - .065), -.020 + y * .235, .443 + .046 * (se(x) * se(y)) ** .42 + .004 * math.sin(x * 9) * math.sin(y * 8)) for y in v] for x in u]); slab_grid(b, top_, .012, CANVAS, sd("cu"), grime=.3); q = (W / 2 - .067, .237); tube(b, [(q[0] * a, -.020 + q[1] * c, .448) for a, c in [(math.copysign(abs(math.cos(t)) ** .3, math.cos(t)), math.copysign(abs(math.sin(t)) ** .3, math.sin(t))) for t in np.linspace(0, 2 * math.pi, 41)[:-1]]], .0075, CANVAS, 6, 5, closed=True)
    ctx.hbox(-W / 2, W / 2, -D_ / 2 - .03, D_ / 2, 0, .49); ctx.hulls.append([(x, y + o, z) for x in (-W / 2, W / 2) for y, z in ((p(.45), .45), (p(.95), .95)) for o in (-.03, .03)]); [ctx.hbox(*sorted((s * (W / 2 - .06), s * W / 2)), -D_ / 2 - .03, D_ / 2, .49, .67) for s in (-1, 1)]
    return udone(ctx, module=None, pivot="on the floor under the middle of the seat; faces -Y (Unreal: +Y)", connections=[("sit", (0, -.02, .49), (0, 0, 1))], view=dict(az=-60, eye=1.4, ground_z=0, fill=1.0), close=dict(at=(0, 0, .55), az=-50, pitch=20, dist=1.2), notes="Slatted garden armchair with a flat canvas cushion, 0.60 m wide, seat at 0.49 m, for the terrace of the conservatory. The cushion is part of the piece.")
def horn_clock(seed):
    """Two-faced clock on a scrolled wall bracket, two leaf-shaped horns on top."""
    ctx = Ctx(seed); b = ctx.b; yc, zc, R = -.62, 0., .235; ax = V(1, 0, 0)
    lathe(b, [(0, -.075), (R - .010, -.075), (R - .004, -.090), (R + .018, -.088), (R + .024, -.070), (R + .012, -.055), (R + .012, .055), (R + .024, .070), (R + .018, .088), (R - .004, .090), (R - .010, .075), (0, .075)], (0, yc, zc), ax, 48, BRASS, 3, grime=.5)
    for s in (-1, 1):
        d = ax * s; prism(b, [((R - .012) * math.cos(q), (R - .012) * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 41)[:-1]], (V(0, yc, zc) + d * .078, np.stack([np.cross(UP, d), UP, d], 1)), .006, PLASTER, 4, grime=.15); lathe(b, [(0, .083), (R - .006, .083), (R * .7, .096), (R * .35, .104), (0, .106)], (0, yc, zc), d, 36, CLEAR, 5, grime=.1); r_ = np.cross(UP, d)
        for k in range(12): a = k * math.pi / 6; e = r_ * math.sin(a) + UP * math.cos(a); L_ = .044 if k % 3 == 0 else .026; ts(b, V(0, yc, zc) + d * .079 + e * (R - .030 - L_), V(0, yc, zc) + d * .079 + e * (R - .030), .012 if k % 3 == 0 else .007, .003, BLACKP, k, up=d, checks=0, r=.0005)
        for a, L_, w in ((math.radians(305), .115, .013), (math.radians(60), .165, .009)): e = r_ * math.sin(a) + UP * math.cos(a); ts(b, V(0, yc, zc) + d * .082 - e * .03, V(0, yc, zc) + d * .082 + e * L_, w, .002, BLACKP, 7, up=d, checks=0, r=.0005)
        lathe(b, [(0, .078), (.012, .078), (.010, .084), (0, .085)], (0, yc, zc), d, 12, BRASS, 8)
    for s in (-1, 1): t = np.linspace(0, 1, 13); C = np.c_[np.zeros(13), yc + s * (.070 + .115 * np.sin(t * 1.35)), zc + R + .012 + .205 * t]; w = np.interp(t, [0, .10, .35, .65, .9, 1], [.022, .036, .062, .054, .022, .003]); shell(b, C, key_seed(seed, "h", s), lambda i, a, k=1., g=0.: ((w[i] + g) * math.cos(a), (.018 * (w[i] / .062) ** .5 + g) * math.sin(a)), PATINA, 14, .004, grime=.4)
    sweep(b, [(0, yc - .11, zc + R + .010), (0, yc + .11, zc + R + .010)], .070, .022, (1, 0, 0), BRASS, 9)
    lobox(b, (.10, .016, .56), (0, -.008, -.13), I3, GIRON, 10, .0002, .5); [lathe(b, [(0, .014), (.013, .014), (.010, .024), (0, .026)], (0, 0, z), (0, -1, 0), 8, IRON, 11) for z in (.10, -.36)]; z = -.02; rod(b, (0, -.012, z), (0, yc + R + .010, z), .016, GIRON, 12, 12); F = (V(0, 0, 0), np.stack([V(0, -1, 0), V(0, 0, 1), V(-1, 0, 0)], 1)); sweep(b, np.c_[np.zeros(16), -spline([(.014, -.36), (.08, -.20), (.22, -.09), (.36, -.035)], 16)], .024, .010, (1, 0, 0), GIRON, 13) if False else sweep(b, np.array([(0, -u, v) for u, v in spline([(.014, -.36), (.08, -.20), (.22, -.09), (.36, -.035)], 16)]), .024, .010, (1, 0, 0), GIRON, 13); scrollwork(b, F, [(.115, -.105, .068, 1.4, -.6, 1), (.215, -.062, .032, 1.2, -.6, 1)], .008, GIRON, 14)
    ctx.hbox(-.10, .10, yc - R - .03, yc + R + .03, -R - .03, R + .22); ctx.hbox(-.05, .05, yc + R, 0, -.40, .15)
    return udone(ctx, module=None, pivot="on the wall face at the height of the clock's axis; the bracket reaches to -Y (Unreal: +Y)", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-35, eye=.25, ground=False, ground_z=-.8, fill=1.0), close=dict(at=(0, -.62, .05), az=-10, pitch=4, dist=1.1), notes="Small two-faced clock on a scrolled bracket, 0.52 m across, crowned by two copper leaves that repeat the horns of the clock tower. Hands are part of the piece and show the same time on both faces. Twelve strokes, no figures. Hang it 2.6 m or more above the floor.")
