"""ORRA-0048 to 0060: windows, shutters, blind, planter, roof glazing, grille, transom.
Origin of a window: middle of the opening width, outer wall face, z = 0 on the sill. Frames are 40 mm narrower and 30 mm lower than the opening and stand 0.12 m behind the face.
Shutters hang outside: hinge line 5 mm beside the opening and 34 mm in front of the wall, clear of a 22 mm proud stone surround."""
from kit_doors import *

WSET, WPL, WPT, WDEP = .12, .020, .015, .075               # frame front behind the face, play at jambs, play at head and sill, frame depth
HGX, HGY, HGZ = .005, -.052, .016                          # shutter hinge line: outside the opening edge, in front of a surround up to 30 mm proud; height over the sill
wf = lambda set_=WSET: (FR[0] - FR[1][:, 2] * set_, FR[1])
P3 = lambda f, *q: f[0] + f[1] @ np.array(q, float)

def putty(b, f, u0, u1, v0, v1, w, seed, mat, t=.009):
    """Old putty fillet around a pane, painted over in the colour of the frame."""
    for k, (a, c, d) in enumerate((((u0, v0), (u1, v0), (0, 1)), ((u0, v1), (u1, v1), (0, -1)), ((u0, v0), (u0, v1), (1, 0)), ((u1, v0), (u1, v1), (-1, 0)))):
        a, c, d = np.array(a, float), np.array(c, float), np.array(d, float); V = np.array([(*a, w - .0015), (*c, w - .0015), (*(c + d * t), w - .0015), (*(a + d * t), w - .0015), (*a, w + t * .9), (*c, w + t * .9)]); F = np.array([(0, 3, 2, 1), (4, 5, 2, 3), (0, 1, 5, 4), (0, 4, 3, -1), (1, 2, 5, -1)]); e = c - a; F = F if e[0] * d[1] - e[1] * d[0] > 0 else np.array([(1, 2, 3, 0), (3, 2, 5, 4), (4, 5, 1, 0), (3, 4, 0, -1), (5, 2, 1, -1)]); l = np.linalg.norm(e); s_ = np.array([0, l, l, 0, 0, l]); p_ = np.array([0, 0, 1, 1, -.9, -.9]) * t; U = np.stack([s_, p_], 1)[F]; U[3:] = np.array([(0, 0), (t, 0), (0, t), (0, 0)]); b.add(V @ f[1].T + f[0], F, U / TILE_M[mat] + (seed % 97) * .13 + k * .31, [0, 0, .7, .45], mat)
def sash(b, f, u0, u1, v0, v1, w, mat, seed, st=.042, rt=.042, rb=.060, cols=2, rows=3, t=.034, bar=.018, grime=.5, crack=None):
    """Glazed leaf: stiles through, rails between, glazing bars and one pane per light. w = front face."""
    for k, (a, c) in enumerate(((u0, u0 + st), (u1 - st, u1))): tb(b, f, a, c, v0, v1, w - t, w, mat, key_seed(seed, "s", k), "v", checks=0, step=.4, r=.004, wear=.002, grime=grime)
    for k, (a, c) in enumerate(((v0, v0 + rb), (v1 - rt, v1))): tb(b, f, u0 + st, u1 - st, a, c, w - t + .0006, w - .0006, mat, key_seed(seed, "r", k), checks=0, step=.4, r=.004, wear=.002, grime=grime)
    U, V = np.linspace(u0 + st, u1 - st, cols + 1), np.linspace(v0 + rb, v1 - rt, rows + 1)
    for u in U[1:-1]: tb(b, f, u - bar / 2, u + bar / 2, V[0], V[-1], w - t + .006, w - .004, mat, key_seed(seed, "bv", u), "v", checks=0, step=9., r=.004, wear=.001, grime=grime)
    for v in V[1:-1]:
        for a, c in zip(U[:-1], U[1:]): tb(b, f, a + (bar / 2 if a > U[0] else 0), c - (bar / 2 if c < U[-1] else 0), v - bar / 2, v + bar / 2, w - t + .0065, w - .0045, mat, key_seed(seed, "bh", v, a), checks=0, step=9., r=.004, wear=.001, grime=grime)
    r = np.random.default_rng(seed)
    for i, (a, c) in enumerate(zip(U[:-1], U[1:])):
        for j, (d, e) in enumerate(zip(V[:-1], V[1:])): g = bar / 2 - .002; q = (a + (g if i else -.003), c - (g if i < cols - 1 else -.003), d + (g if j else -.003), e - (g if j < rows - 1 else -.003)); gl(b, f, rect(*q), w - t * .55 + r.uniform(-.0006, .0006), key_seed(seed, "g", i, j), .003); putty(b, f, q[0] + .003, q[1] - .003, q[2] + .003, q[3] - .003, w - t * .55, seed, mat)
def wframe(ctx, W, H, seed, mat, fw=.048, sillp=.075, f=None, dep=WDEP, mullion=False, stop=True, hull=True):
    """Fixed window frame with a sloping sill board. Returns half width and height range of the clear light."""
    b = ctx.b; wall = f is None; f = f or wf(); a = W / 2 - WPL; z0, z1 = WPT, H - WPT
    for s in (-1, 1): tb(b, f, *sorted((s * a, s * (a - fw))), z0, z1, -dep, 0, mat, key_seed(seed, "j", s), "v", checks=0, step=.35, r=.005, wear=.003)
    tb(b, f, -a + fw, a - fw, z1 - fw, z1, -dep + .001, -.001, mat, key_seed(seed, "h"), checks=0, step=.4, r=.005); t = Buf(); tb(t, f, -a + .002, a - .002, z0, z0 + fw + .006, -dep - .012, sillp, mat, key_seed(seed, "s"), checks=0, step=.2, r=.006, wear=.004); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .20 * np.clip(WSET - .010 - V[:, 1], 0, 1) * (V[:, 2] > z0 + fw * .5)]); b.merge(t)
    if mullion: tb(b, f, -.024, .024, z0 + fw + .006, z1 - fw, -dep + .001, -.001, mat, key_seed(seed, "m"), "v", checks=0, r=.005)
    if stop: [bx(b, f, *q, -dep + .003, -dep + .020, mat, key_seed(seed, "st", k), g, r=.002, grime=.55) for k, (q, g) in enumerate((((-a + fw - .006, -a + fw + .012, z0 + fw, z1 - fw), "v"), ((a - fw - .012, a - fw + .006, z0 + fw, z1 - fw), "v"), ((-a + fw + .012, a - fw - .012, z1 - fw - .012, z1 - fw + .006), "u"), ((-a + fw + .012, a - fw - .012, z0 + fw, z0 + fw + .018), "u")))]
    if wall: packing(b, W, H, .166, WSET + dep - .007, key_seed(seed, "pk"), bottom=WPT)
    if hull: ctx.hull(f, -a, a, z0, z1, -dep, 0)
    return a - fw, z0 + fw + .006, z1 - fw

CLZ = 2.20 - WPT - .050 - .46 + .016                       # hinge height of the clerestory vent

# ---------------------------------------------------------------- shutters
def shutter(b, f, sg, W, H, seed, kind, mat, w=0., t=.032):
    """Shutter leaf running from the hinge line (u = 0) towards sg; front face w."""
    u = lambda a, c: sorted((sg * a, sg * c)); r = np.random.default_rng(seed)
    if kind == "plank":
        a0, a1 = u(.004, W); cut_planks(b, f, a0, a1, 0, lambda q: H, w - t + .012, w, key_seed(seed, "p"), .11, .16, mat=mat, checks=0, grime=.5)
        for z in ((.12, H - .12) if H < 1 else (.16, H / 2, H - .16)): tb(b, f, *u(.030, W - .030), z - .040, z + .040, w - t - .010, w - t + .013, mat, key_seed(seed, "l", z), checks=0, r=.005, step=.4)
    else:
        st = .055
        for k, (a, c) in enumerate(((.004, .004 + st), (W - st, W))): tb(b, f, *u(a, c), 0, H, w - t, w, mat, key_seed(seed, "s", k), "v", checks=0, step=.35, r=.005, wear=.003)
        rl = (0, .085), (H * .46, H * .46 + .060), (H - .065, H); [tb(b, f, *u(.004 + st, W - st), a, c, w - t + .0007, w - .0007, mat, key_seed(seed, "r", k), checks=0, r=.005) for k, (a, c) in enumerate(rl)]
        for z0, z1 in ((rl[0][1], rl[1][0]), (rl[1][1], rl[2][0])):
            n = int(round((z1 - z0) / .040)); p = (z1 - z0) / n; uu = u(.004 + st - .004, W - st + .004)
            for k in range(n): box(b, (uu[1] - uu[0], .046, .0075), P3(f, (uu[0] + uu[1]) / 2, z0 + p * (k + .5), w - t / 2), f[1] @ rot("x", math.radians(-50) + r.normal(0, .025)), mat, key_seed(seed, "l", z0, k), r=.0018, grime=.5)
def shutter_iron(b, f, sg, W, zs, seed, w=0., L_=None):
    """Strap hinges with the knuckle on the hinge line, plus the pintle eye."""
    for z in zs: strap_hinge(b, f, 0, z, L_ or W * .62, w, key_seed(seed, "h", z) % 999, .0085, .032, sg, 3)
def shutter_pin(b, x, z, seed, dirx): 
    rod(b, (x, HGY, z - .040), (x, HGY, z + .022), .0058, IRON, seed, 7, grime=.8); sweep(b, [(x, HGY, z - .034), (x + dirx * .020, HGY + .012, z - .034), (x + dirx * .030, .004, z - .034)], .012, .010, (0, 0, 1), IRON, seed + 1, .8)
HF = lambda w=0.: (np.array([0, 0, 0.]), FR[1])

# ---------------------------------------------------------------- 0048 kitchen window with small shutters
KW, KH = .80, .80
def kitchen_window(seed):
    ctx = Ctx(seed); b = ctx.b; a, z0, z1 = wframe(ctx, KW, KH, seed, P_CREAM); sash(b, wf(WSET + .012), -a + .003, a - .003, z0 + .002, z1 - .003, 0, P_CREAM, key_seed(seed, "sa"), cols=2, rows=2, rb=.055); f = wf(WSET + .012); flat(b, f, [(a - .034, .36), (a - .012, .36), (a - .012, .44), (a - .034, .44)], .004, .004, IRON, 3); sweep(b, [P3(f, a - .023, .40, .004), P3(f, a - .023, .40, .024), P3(f, a - .030, .345, .028)], .010, .008, f[1][:, 0], IRON, 4, .7)
    [shutter_pin(b, s * (KW / 2 + HGX), z, 5, s) for s in (-1, 1) for z in (HGZ + .09, HGZ + KH - .024 - .11)]; return done(ctx, module=None, pivot=WPIV, connections=[("hinge_left", (-KW / 2 - HGX, HGY, HGZ), (0, 0, 1)), ("hinge_right", (KW / 2 + HGX, HGY, HGZ), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.95), close=dict(at=(0, 0, .42), az=-64, pitch=8, dist=1.25), notes="For an opening of 0.80 x 0.80 m. Four lights, iron catch, pins for the two small shutters.")
WPIV = "middle of the opening width on the outer wall face, z = 0 on the sill"
def _kshut(seed, sg):
    ctx = Ctx(seed); b = ctx.b; W, H, t = KW / 2 + HGX - .002, KH - .024, .032; f = HF(); u = lambda a, c: sorted((sg * a, sg * c)); m0, m1 = .138, .270; c = (sg * (m0 + m1) / 2, H * .50); k = .030; O, R = f
    for q, e in enumerate(((.004, m0), (m1, W))): cut_planks(b, f, *u(*e), 0, lambda z: H, -t + .012, 0, key_seed(seed, "p", q), .11, .16, mat=P_CREAM, checks=0)
    x0, x1 = u(m0 + .0015, m1 - .0015); out = np.array([(x1, c[1]), (x1, H - .001), (c[0], H - .001), (x0, H - .001), (x0, c[1]), (x0, .002), (c[0], .002), (x1, .002)]); inn = np.array([c + k * np.array(p) for p in ((.8, 0), (.4, .65), (0, 1.3), (-.4, .65), (-.8, 0), (-.4, -.65), (0, -1.3), (.4, -.65))]); G = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]); ringplate(b, (O + R[:, 2] * .0008, R @ G), out @ G[:2, :2], inn @ G[:2, :2], .021, P_CREAM, seed)            # board with a cut-out, grain upright
    for z in (.12, H - .12): tb(b, f, *u(.030, W - .030), z - .040, z + .040, -t - .010, -t + .013, P_CREAM, key_seed(seed, "l", z), checks=0, r=.005, step=.4)
    shutter_iron(b, f, sg, W, (.09, H - .11), seed, 0.); ctx.hbox(*sorted((0, sg * W)), 0, .042, 0, H); return done(ctx, module=None, pivot="hinge line at the lower edge, modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-62, ground_z=-.9, pad=1.15), close=dict(at=(sg * .2, -.01, .4), az=-66, pitch=8, dist=.95), notes=("Left" if sg > 0 else "Right") + " leaf seen from the street. Swings outwards by 0 to 175 degrees.")
kshut_left, kshut_right = (lambda seed: _kshut(seed, 1)), (lambda seed: _kshut(seed, -1))

# ---------------------------------------------------------------- 0049 merchant display window
MW, MH, MP, MF = 2.40, 2.15, .46, .80                      # opening, projection, half width of the front
def display_window(seed):
    ctx = Ctx(seed); b = ctx.b; mat = P_SAGE; W = MW / 2 - .030; plan = [np.array(p) for p in ((-W, .10), (-W, -.030), (-MF, -MP), (MF, -MP), (W, -.030), (W, .10))]; zb, zg, zh = .030, .115, MH - .30; off = lambda e: [(-W - e, .0 if e else .10), (-W - e, -.030 - e * .4), (-MF - e * .55, -MP - e), (MF + e * .55, -MP - e), (W + e, -.030 - e * .4), (W + e, .0 if e else .10)]
    def slab(e, z0, z1, m, sd, in_=.10):
        p = off(e); q = [(x, y) for x, y in p] if e else p; prism(b, np.array(q), (np.array([0, 0, z1]), I3), z1 - z0, m, sd, grime=.5)
    [bx(b, FR, *q, -.092, -.030, mat, key_seed(seed, "pk", k), g, r=0, grime=.6) for k, (q, g) in enumerate((((-MW / 2 - .002, -W + .002, -.002, MH + .002), "v"), ((W - .002, MW / 2 + .002, -.002, MH + .002), "v"), ((-W + .002, W - .002, -.002, zb + .003), "u"), ((-W + .002, W - .002, MH - .032, MH + .002), "u")))]      # packers that close the mounting play
    slab(0, zb, zg - .030, mat, 3); slab(.045, zg - .032, zg, mat, 4); slab(0., zh + .045, MH - .030, mat, 5); slab(.030, zh, zh + .050, mat, 6); slab(.055, MH - .075, MH - .020, mat, 7); slab(.075, MH - .022, MH + .012, mat, 8)
    for k, (p, q) in enumerate(((plan[1], plan[2]), (plan[2], plan[3]), (plan[3], plan[4]))):          # glazed sides
        d = q - p; L_ = np.linalg.norm(d); d = d / L_; n = np.array([d[1], -d[0]]); f = (np.array([*p, zg]), np.stack([(*d, 0), (0, 0, 1), (*n, 0)], 1).astype(float)); H_ = zh - zg; cols = 5 if k == 1 else 2; U = np.linspace(.035, L_ - .035, cols + 1); rows = [0.05, .62, 1.17, H_ - .04]
        tb(b, f, .02, L_ - .02, -.012, .05, -.055, -.004, mat, key_seed(seed, "b", k), checks=0, step=.5); tb(b, f, .02, L_ - .02, H_ - .04, H_ + .012, -.055, -.004, mat, key_seed(seed, "t", k), checks=0, step=.5)
        for u in U[1:-1]: tb(b, f, u - .011, u + .011, .05, H_ - .04, -.044, -.010, mat, key_seed(seed, "m", k, u), "v", checks=0, r=.004)
        for a_ in (-.002, L_ - .046): tb(b, f, a_, a_ + .048, .048, H_ - .038, -.050, -.008, mat, key_seed(seed, "st", k, a_), "v", checks=0, step=.5, r=.004)      # stiles close the joint between glass and corner post
        for z in rows[1:-1]: [tb(b, f, a_ + .011 * (a_ > U[0]), c_ - .011 * (c_ < U[-1]), z - .010, z + .010, -.0435, -.0105, mat, key_seed(seed, "h", k, z, a_), checks=0, r=.004) for a_, c_ in zip(U[:-1], U[1:])]
        for i, (a_, c_) in enumerate(zip(U[:-1], U[1:])):
            for j, (z0, z1) in enumerate(zip(rows[:-1], rows[1:])): gl(b, f, rect(a_ + .004, c_ - .004, z0 + (.004 if j else -.004), z1 - (.004 if j < 2 else -.004)), -.026, key_seed(seed, "g", k, i, j), .004); putty(b, f, a_ + .011, c_ - .011, z0 + (.010 if j else 0), z1 - (.010 if j < 2 else 0), -.026, 3 + i, mat)
        fz = (np.array([*p, zh + .050]), f[1]); (tb(b, fz, .045, L_ - .045, .012, MH - .075 - zh - .050 - .012, -.004, .012, mat, key_seed(seed, "fb", k), checks=0, step=.5, r=.004), panel(b, fz, .070, L_ - .070, .032, MH - .075 - zh - .050 - .032, .014, mat, key_seed(seed, "fa", k), bev=.018, rise=.008, depth=.02), mould(b, fz, .062, L_ - .062, .026, MH - .075 - zh - .050 - .026, .015, mat, key_seed(seed, "fn", k), .012)) if k != 1 else (tb(b, fz, .05, L_ - .05, .016, MH - .075 - zh - .050 - .016, -.004, .020, P_CREAM, key_seed(seed, "fas"), checks=0, step=.5, r=.006), mould(b, fz, .05, L_ - .05, .016, MH - .075 - zh - .050 - .016, .022, mat, key_seed(seed, "fm"), .016))
    for k, p in enumerate(plan[1:5]): c = p * (1, 1) + np.array([0, .028]) * (1 if k in (1, 2) else 0) + np.array([-math.copysign(.02, p[0]), 0]); lathe(b, [(0, 0), (.040, 0), (.040, .09), (.026, .10), (.022, .14), (.026, .60), (.023, zh - zg - .16), (.030, zh - zg - .14), (.038, zh - zg - .10), (.038, zh - zg), (0, zh - zg)], (*c, zg), n=8, mat=mat, seed=key_seed(seed, "po", k) % 999, grime=.5, along=True, ref=(1, 0, 0))
    for s in (-1, 1): tb(b, wf(0), *sorted((s * W, s * (W - .055))), zb, MH - .03, -.10, .0, mat, key_seed(seed, "ja", s), "v", checks=0, step=.5)
    top = [np.array([*p, MH + .012]) for p in off(.085)]; back = [np.array([-W - .085, -.002, MH + .135]), np.array([W + .085, -.002, MH + .135])]             # lead roof
    for k, q in enumerate(([top[1], top[2], back[0]], [top[2], top[3], back[1], back[0]], [top[3], top[4], back[1]])): V = np.array(q); u_ = unit(V[1] - V[0]); nn = unit(np.cross(V[1] - V[0], V[-1] - V[0])); vv = np.cross(nn, u_); uv = np.stack([(V - V[0]) @ u_, (V - V[0]) @ vv], 1); m = len(q); W_ = np.vstack([V, V - (0, 0, .012)]); i = np.arange(m); j = (i + 1) % m; b.add(W_, np.stack([i, i + m, j + m, j], 1), np.stack([uv[i], uv[i] + (0, .012), uv[j] + (0, .012), uv[j]], 1), [.05, .1, .45, .5], LEAD); b.add(V, [list(range(m)) + [-1] * (4 - m)], uv[list(range(m)) + [0] * (4 - m)][None], [.05, .1, .45, .5], LEAD)
    prism(b, rect(-W - .080, W + .080, MH + .002, MH + .134), frame((0, -.0003, 0), (0, 1, 0)), .01, LEAD, 3, back=False)       # back of the little roof
    for s, t_ in ((-1, top[2]), (1, top[3])): roll_cap(b, t_ + (0, 0, .004), back[0 if s < 0 else 1] + (0, 0, .004), .2, LEAD, 5, rad=.012, wing=.035, ln=2.)
    drape(b, frame((0, -.003, 0), (0, -1, 0)), -W - .085, W + .085, MH + .12, MH + .20, .005, LEAD, 9, nu=13, nv=3, amp=.003)
    for x in (-.72, 0, .72): sweep(b, curve((x, -.004, -.36), (x, -.03, -.03), (x, -MP + .06, .034), 9), .075, np.linspace(.06, .085, 9), (1, 0, 0), mat, key_seed(seed, "br", x), .5, bevel=.12); tb(b, FL, x - .045, x + .045, -.034, -.002, -.44, .030, mat, key_seed(seed, "bp", x), "w", checks=0, r=.008); lathe(b, [(0, 0), (.022, .008), (.026, .022), (.014, .038), (0, .042)], (x, -.018, -.44), (0, 0, -1), 9, mat, 6)
    for k, (y0, y1, z) in enumerate(((-.36, -.10, .30), (-.10, .10, .52))): tb(b, FL, -W + .12 + (.24 if k == 0 else 0), W - .12 - (.24 if k == 0 else 0), y0, y1, z - .022, z, TIMBER, key_seed(seed, "sh", k), checks=1, step=.5, r=.004); [tb(b, FL, x - .012, x + .012, y0 + .01, y1 - .01, zg, z - .022, TIMBER, key_seed(seed, "sl", k, x), "w", checks=0, r=.003) for x in ((-.70, 0, .70) if k == 0 else (-1.025, -.35, .35, 1.025))]          # the shelf ends stay behind the slanting panes
    ctx.hulls.append([(*p, z) for p in plan for z in (zb, MH)]); return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-52, ground_z=-.70), close=dict(at=(.75, -.4, .45), az=-55, pitch=12, dist=1.9), notes="Canted display window for the shopfront opening of the building generator (2.40 x 2.15 m, sill 0.55 m). Projects 0.46 m over the street, blank cream fascia without lettering, two display steps inside, open to the room at the back. Needs 0.45 m of plain wall below the sill. Glass: use the see-through material, Nanite off and 2 automatic LODs, because the goods must be visible.")

# ---------------------------------------------------------------- 0050 clerestory
def clerestory(seed):
    ctx = Ctx(seed); b = ctx.b; W, H = .60, 2.20; a, z0, z1 = wframe(ctx, W, H, seed, P_SAGE, fw=.050, stop=False); zt = z1 - .46; f = wf(); tb(b, f, -a - .006, a + .006, zt - .045, zt, -WDEP + .001, .012, P_SAGE, key_seed(seed, "tr"), checks=0, r=.006); f2 = wf(WSET + .014); V = np.linspace(z0, zt - .045, 5); tb(b, f2, -.010, .010, z0, zt - .045, -.030, -.002, P_SAGE, key_seed(seed, "cb"), "v", checks=0, r=.004)
    for j, (d, e) in enumerate(zip(V[:-1], V[1:])):
        if j: [tb(b, f2, *q, d - .010, d + .010, -.0295, -.0025, P_SAGE, key_seed(seed, "h", j, q[0]), checks=0, r=.004) for q in ((-a - .006, -.010), (.010, a + .006))]
        for q in ((-a, -.010), (.010, a)): g0, g1 = d + (.010 if j else 0), e - (.010 if j < 3 else 0); gl(b, f2, rect(q[0] - (.010 if q[0] < -.1 else .004), q[1] + (.010 if q[1] > .1 else .004), g0 - .004, g1 + .004), -.018, key_seed(seed, "g", j, q[0]), .003); putty(b, f2, *q, g0, g1, -.018, 3 + j, P_SAGE)
    for z in V[1:-1:2]: rod(b, P3(f2, -a - .01, z, -.042), P3(f2, a + .01, z, -.042), .006, IRON, 4, 6)
    bx(b, f, -a, a, zt, zt + .014, -WDEP + .003, -.052, P_SAGE, 6, r=.002); [bx(b, f, *q, -.0145, -.002, P_SAGE, key_seed(seed, "fs", k), g, r=.002, grime=.5) for k, (q, g) in enumerate((((-a, -a + .012, zt, z1), "v"), ((a - .012, a, zt, z1), "v"), ((-a + .012, a - .012, z1 - .012, z1), "u")))]      # stops in front of the vent, which opens inwards
    return done(ctx, module=None, pivot=WPIV, connections=[("hinge", (0, WSET + .050, zt + .016), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.4), close=dict(at=(0, .1, 1.75), az=-64, pitch=4, dist=1.4), notes="For a tall opening of 0.60 x 2.20 m, meant for high walls, halls and workshops. Eight fixed lights and a hopper vent on top.")
def clere_vent(seed):
    ctx = Ctx(seed); b = ctx.b; a = .60 / 2 - WPL - .050 - .004; H = .46 - .020; f = (np.array([0, -.034, 0.]), FR[1]); sash(b, f, -a, a, 0, H, 0, P_SAGE, seed, st=.038, rt=.040, rb=.045, cols=2, rows=1); [rod(b, P3(f, x - .03, .0, -.036), P3(f, x + .03, .0, -.036), .006, IRON, 3, 7) for x in (-a + .08, a - .08)]; lathe(b, [(.012, 0), (.012, .010), (.006, .014), (.006, .026), (.011, .030), (.011, .036), (0, .037)], P3(f, 0, H - .018, -.034), -f[1][:, 2], 8, IRON, 4); ring(b, P3(f, 0, H - .034, -.062), .016, .003, (1, 0, 0), IRON, 5, 12, 5); ctx.hbox(-a, a, -.034, 0, 0, H)
    return done(ctx, module=None, pivot="hinge line, middle of the lower edge on the room side", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-62, ground_z=-1.2, pad=1.2), close=dict(at=(0, 0, .22), az=-64, pitch=8, dist=.8), notes="Hopper vent: turns about the X axis, upper edge up to 35 degrees into the room.")

# ---------------------------------------------------------------- 0051 round attic window
RO = .40
def round_frame(seed):
    ctx = Ctx(seed); b = ctx.b; ro, ri = RO - .015, RO - .068; O = (0, WSET, 0); lathe(b, [(ri + .004, -.075), (ro, -.075), (ro, -.002), (ro - .006, .0), (ri + .010, .004), (ri, -.004), (ri, -.050), (ri, -.071), (ri + .004, -.075)], O, (0, -1, 0), 32, P_BLUE, seed, grime=.5)
    lathe(b, [(ro - .006, -.068), (RO + .003, -.068), (RO + .003, -.044), (ro - .006, -.044), (ro - .006, -.068)], O, (0, -1, 0), 32, PLASTER, seed + 1, grime=.7)      # mortar packing
    for s, y in ((1, .005), (-1, .058)): t = np.radians(np.linspace(9, 171, 20)) * s; sweep(b, [(math.cos(q) * (ri - .003), WSET + y, math.sin(q) * (ri - .003)) for q in t], .011, .016, (0, 1, 0), P_BLUE, seed + 2, .5)      # stops: upper half in front of the sash, lower half behind it
    [lathe(b, [(0, 0), (.020, 0), (.020, .006), (.010, .012), (0, .013)], (s * (ri + .026), WSET - .003, 0), (0, -1, 0), 10, IRON, 4) for s in (-1, 1)]
    n = 12; ctx.hulls += [[(q * math.cos(t), y, q * math.sin(t)) for q in (ri, ro) for t in (2 * math.pi * k / n, 2 * math.pi * (k + 1) / n) for y in (WSET, WSET + .075)] for k in range(n)]
    return done(ctx, module=None, pivot="centre of the round opening on the outer wall face", connections=[("pivot", (0, WSET + .028, 0), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-1.0), close=dict(at=(0, .1, 0), az=-64, pitch=6, dist=1.15), notes="Ring frame for a round opening of 0.80 m, as in ORRA-0021 GableEnd.")
def round_sash(seed):
    ctx = Ctx(seed); b = ctx.b; ro = RO - .068 - .005; ri = ro - .046; f = HF(); lathe(b, [(ri, -.017), (ro - .003, -.017), (ro, -.014), (ro, .014), (ro - .003, .017), (ri + .008, .017), (ri, .010), (ri, -.017)], (0, 0, 0), (0, -1, 0), 32, P_BLUE, seed, grime=.5); m = 28; gl(b, f, [((ri + .006) * math.cos(t), (ri + .006) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, m, endpoint=False)], .001, 3, .003)
    for k, (u, h) in enumerate(((-.095, math.sqrt(ri ** 2 - .095 ** 2)), (.095, math.sqrt(ri ** 2 - .095 ** 2)))): tb(b, f, u - .010, u + .010, -h, h, -.013, .013, P_BLUE, key_seed(seed, "v", k), "v", checks=0, r=.004)
    for v in (-.095, .095): h = math.sqrt(ri ** 2 - v ** 2); [tb(b, f, a, c, v - .010, v + .010, -.0125, .0125, P_BLUE, key_seed(seed, "h", v, a), checks=0, r=.004) for a, c in ((-h, -.105), (-.085, .085), (.105, h))]
    [rod(b, (s * (ro - .004), 0, 0), (s * (ro + .014), 0, 0), .009, IRON, 5, 8) for s in (-1, 1)]; sweep(b, [(0, .014, -ri + .004), (0, .042, -ri + .004), (0, .057, -ri - .006)], .014, .008, (1, 0, 0), IRON, 6, .7); lathe(b, [(.009, 0), (.014, .010), (.010, .024), (0, .027)], (0, .055, -ri - .004), (0, 1, 0), 8, IRON, 7); ctx.hulls.append([(ro * math.cos(t), y, ro * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False) for y in (-.017, .017)])
    return done(ctx, module=None, pivot="horizontal axle through the centre", connections=[("pivot", (0, 0, 0), (1, 0, 0))], view=dict(az=-62, ground_z=-1.0, pad=1.15), close=dict(at=(0, 0, 0), az=-64, pitch=8, dist=.95), notes="Pivots about the X axis: lower edge outwards by up to 60 degrees.")

# ---------------------------------------------------------------- 0052 arched leaded window
LW, LHH, LR = 1.10, 1.70, .55
def leaded(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); a, H = LW / 2 - WPL, LHH - WPT; fw, dep = .060, .085; rs = LR - WPL; zs = H - rs; f = wf(); [tb(b, f, *sorted((s * a, s * (a - fw))), WPT, zs, -dep, 0, TIMBER, key_seed(seed, "j", s), "v", checks=1, step=.3, r=.006, grime=.6) for s in (-1, 1)]; arch_ring(b, f, -a, a, zs, rs, fw, -dep, 0, TIMBER, key_seed(seed, "ar"), 22, .6, slim=.012); packing(b, LW, LHH, .166, WSET + dep - .007, key_seed(seed, "pk"), LR, bottom=WPT); t = Buf(); tb(t, f, -a + .003, a - .003, WPT, WPT + .070, -dep - .01, .085, TIMBER, key_seed(seed, "si"), checks=1, step=.2, r=.008, grime=.65, moss=.1); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .22 * np.clip(WSET - .01 - V[:, 1], 0, 1) * (V[:, 2] > WPT + .035)]); b.merge(t)
    ai, zb = a - fw, WPT + .070; out = np.array([(-ai, zb), (ai, zb)] + [tuple(p) for p in arch_pts(a, zs, rs, fw, 23)[::-1]]); big = np.array([(-ai - .008, zb - .006), (ai + .008, zb - .006)] + [tuple(p) for p in arch_pts(a, zs, rs, fw - .008, 23)[::-1]]); w0 = -.045; tb(b, f, -.022, .022, zb, H - fw + .004, -dep + .004, -.004, TIMBER, key_seed(seed, "mu"), "v", checks=1, step=.3, r=.007, grime=.6)      # mullion
    px, pz = .1345, .182; d1, d2 = unit((px, pz)), unit((px, -pz)); n1, n2 = np.array([-d1[1], d1[0]]), np.array([d2[1], -d2[0]]); O, R = f
    for i in range(-7, 24):                                 # quarries, each set at a slightly different angle, a few in sea-green or amber glass tint by brightness only
        for j in range(-21, 14):
            c = np.array([0., zb]) + (i + .5) * np.array([px / 2, pz / 2]) + (j + .5) * np.array([px / 2, -pz / 2]) + (0, .02); q = np.array([c + (0, pz / 2), c - (px / 2, 0), c - (0, pz / 2), c + (px / 2, 0)])
            if q[:, 1].max() < zb or np.abs(c[0]) > ai + px: continue
            for e0, e1 in zip(big, np.roll(big, -1, 0)):
                d = e1 - e0; q = clip_poly(q, (d[1], -d[0]), d[1] * e0[0] - d[0] * e0[1]) if q is not None else None
                if q is None or len(q) < 3: break
            if q is None or len(q) < 3 or poly_area(q) < 2e-5: continue
            tl = r.normal(0, .010, 2); V = np.c_[q, w0 + (q - q.mean(0)) @ tl]; m = len(q); k = np.arange(1, m - 1); F = np.stack([0 * k, k, k + 1], 1); u = q / TILE_M[GLASS] + r.random(2); sh = r.random(); b.add(V @ R.T + O, F, u[F], [0, 0, .1, sh], GLASS); b.add((V - (0, 0, .003)) @ R.T + O, F[:, ::-1], u[F[:, ::-1]], [0, 0, .1, sh], GLASS)
    for fam, n in ((1, n1), (2, n2)):
        c0 = n @ np.array([0., zb + .02]); step = px * pz / math.hypot(px, pz)
        for k in range(-20, 21):
            e = _chord(out, n, c0 + step * k)
            if e is None or np.linalg.norm(e[1] - e[0]) < .03: continue
            ts(b, P3(f, *e[0], w0 - .0015 + .0004 * fam), P3(f, *e[1], w0 - .0015 + .0004 * fam), .0075, .0085, LEAD, key_seed(seed, "c", fam, k), up=R[:, 2], checks=0, r=.002, wear=.0004, step=9., grime=.5)
    for z in (.42, .76, 1.10, 1.40): h = min(ai, math.sqrt(max((rs - fw) ** 2 - max(z - zs, 0) ** 2, 0))); [rod(b, P3(f, s * .02, z, w0 - .014), P3(f, s * (h + .006), z, w0 - .014), .0055, IRON, 5, 6, grime=.7) for s in (-1, 1)]
    ctx.hull(f, -a, a, WPT, zs, -dep, 0); ctx.hulls.append([tuple(P3(f, *p, w)) for p in arch_pts(a, zs, rs, 0, 9) for w in (0, -dep)]); return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(.12, .1, 1.15), az=-66, pitch=6, dist=1.25), notes="Fixed two-light window for a round-arched opening of 1.10 x 1.70 m. Every quarry is its own piece of glass and leans a little, so reflections break up.")
def _chord(poly, n, c):
    """Ends of the line n . p = c inside a convex polygon."""
    P = []
    for p, q in zip(poly, np.roll(poly, -1, 0)):
        a, b_ = n @ p - c, n @ q - c
        if a * b_ < 0: P.append(p + (q - p) * a / (a - b_))
    return np.array(P[:2]) if len(P) >= 2 else None

# ---------------------------------------------------------------- 0053 casement
CSW, CSH = 1.00, 1.30; CSA = CSW / 2 - WPL - .048; CSZ = WPT + .054
def casement_frame(seed):
    ctx = Ctx(seed); b = ctx.b; a, z0, z1 = wframe(ctx, CSW, CSH, seed, P_RED); f = wf(); [bx(b, f, *((a - .012, a + .006) if s > 0 else (-a - .006, -a + .012)), z - .035, z + .035, -.006, .003, IRON, 3, "v", r=.001, grime=.8) for s in (-1, 1) for z in (z0 + .16, z1 - .16)]; [rod(b, P3(f, s * (a - .003), z - .035, .004), P3(f, s * (a - .003), z + .035, .004), .0055, IRON, 4, 7) for s in (-1, 1) for z in (z0 + .16, z1 - .16)]
    return done(ctx, module=None, pivot=WPIV, connections=[("hinge_left", (-CSA + .003, WSET + .004, CSZ + .003), (0, 0, 1)), ("hinge_right", (CSA - .003, WSET + .004, CSZ + .003), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(0, .1, .65), az=-64, pitch=6, dist=1.5), notes="Frame for the standard window opening of 1.00 x 1.30 m.")
def _casement(seed, sg):
    ctx = Ctx(seed); b = ctx.b; W = CSA - .003 - .0025; H = CSH - 2 * WPT - .048 - .054 - .007; f = HF(); u = sorted((0, sg * W)); sash(b, f, u[0], u[1], 0, H, 0, P_RED, seed, st=.040, rt=.045, rb=.075, cols=1, rows=3, t=.036); tb(b, f, u[0] + .004, u[1] - .004, .004, .034, -.002, .024, P_RED, key_seed(seed, "wb"), checks=0, r=.010)                 # weather bar
    if sg > 0: tb(b, f, W - .010, W + .016, .002, H - .002, -.0, .012, P_RED, key_seed(seed, "cv"), "v", checks=0, r=.004, step=.5); z = H * .46; sweep(b, [P3(f, W - .018, z, -.036), P3(f, W - .018, z, -.058), P3(f, W - .018, z - .012, -.066), P3(f, W - .018, z - .075, -.064)], .012, .009, f[1][:, 0], IRON, 4, .7, bevel=.2); [rod(b, P3(f, W - .018, a_, -.040), P3(f, W - .018, c_, -.040), .0045, IRON, 5, 6) for a_, c_ in ((.02, z - .01), (z + .01, H - .02))]
    ctx.hbox(u[0], u[1], 0, .036, 0, H); return done(ctx, module=None, pivot="hinge line at the lower edge, modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-62, ground_z=-.9), close=dict(at=(sg * .2, 0, .5), az=-66, pitch=6, dist=1.15), notes=("Left leaf with cover strip and bolt, opens first. " if sg > 0 else "Right leaf. ") + "Opens outwards by up to 95 degrees; shutters of ORRA-0054 must lie open on the wall, and it stays shut behind ORRA-0055, 0056 or 0059.")
casement_left, casement_right = (lambda seed: _casement(seed, 1)), (lambda seed: _casement(seed, -1))

# ---------------------------------------------------------------- 0054 / 0055 paired shutters for 1.00 x 1.30 m
SHW, SHH = CSW / 2 + HGX - .002, CSH - .024
def _open_shutter(seed, sg):
    """Louvred leaf modelled open: it lies beside the opening, back side to the street."""
    ctx = Ctx(seed); b = ctx.b; f = HF(); shutter(b, f, sg, SHW, SHH, seed, "louvre", P_BLUE, w=.016, t=.032); shutter_iron(b, f, sg, SHW, (.15, SHH - .15), seed, .016, SHW * .42); bx(b, f, *sorted((sg * (SHW - .040), sg * (SHW - .012))), SHH * .46 + .005, SHH * .46 + .055, .016, .021, IRON, 3, "v", r=.001, grime=.8); ring(b, P3(f, sg * (SHW - .026), SHH * .46 + .018, .025), .014, .0035, f[1] @ np.array([0, .3, .95]), IRON, 4, 12, 5); ctx.hbox(*sorted((0, sg * SHW)), -.016, .016, 0, SHH); return done(ctx, module=None, pivot="hinge line at the lower edge, modelled open against the wall", connections=[("hinge", (0, 0, 0), (0, 0, 1)), ("holdback", (sg * SHW, -HGY, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(sg * .28, 0, .8), az=-66, pitch=8, dist=1.15), notes=("Right" if sg > 0 else "Left") + " leaf for an opening of 1.00 x 1.30 m, 0 degrees = open flat on the wall. 180 degrees about Z closes it; 0.50 m of free wall is needed beside the opening.")
def shutter_pintle(seed):
    """Wall hook for one hinge of a paired shutter: pin on the hinge line, shank driven into the masonry."""
    ctx = Ctx(seed); b = ctx.b; rod(b, (0, 0, -.040), (0, 0, .024), .0058, IRON, 3, 8, grime=.8); lathe(b, [(0, 0), (.0058, 0), (.0035, .004), (0, .005)], (0, 0, .0235), (0, 0, 1), 8, IRON, 4); sweep(b, [(0, 0, -.034), (0, .020, -.034), (0, -HGY - .004, -.034), (0, -HGY + .050, -.034)], .013, .011, (0, 0, 1), IRON, 5, .75, bevel=.25)
    f = frame((0, -HGY - .030, -.034), (0, -1, 0)); lathe(b, [(0, -.004), (.017, -.004), (.017, .001), (.009, .004)], f[0], f[1][:, 2], 10, IRON, 6); ctx.hbox(-.012, .012, -.008, -HGY, -.045, .028)
    return done(ctx, module=None, pivot="hinge line, at the height of the strap hinge", connections=[("wall", (0, -HGY, -.034), (0, 1, 0)), ("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-55, ground_z=-.4, pad=1.6), close=dict(at=(0, .02, -.01), az=-50, pitch=16, dist=.36), notes="Hook for one strap of the shutters ORRA-0054 and ORRA-0055: two per leaf. The hinge line lies 52 mm in front of the wall, so the leaf clears a stone surround of up to 30 mm.")
oshut_left, oshut_right = (lambda seed: _open_shutter(seed, -1)), (lambda seed: _open_shutter(seed, 1))
def shutter_holdback(seed):
    ctx = Ctx(seed); b = ctx.b; sweep(b, [(0, .06, 0), (0, -.040, 0), (0, -.080, 0)], .014, .014, (0, 0, 1), IRON, 3, .8, bevel=.25); lathe(b, [(0, 0), (.022, 0), (.022, .004), (.010, .007)], (0, -.0, 0), (0, -1, 0), 10, IRON, 4); f = frame((0, -.082, 0), (0, -1, 0)); p = scroll(.030, .62, -math.pi / 2, 10, .5); sweep(b, [P3(f, u, .078 + v, 0) for u, v in p][::-1] + [P3(f, 0, .03, 0), P3(f, 0, -.055, 0)], .012, .010, f[1][:, 2], IRON, 5, .7, bevel=.2); lathe(b, [(.0, -.010), (.014, -.008), (.018, .004), (.012, .016), (0, .019)], P3(f, 0, -.058, 0), (0, 0, -1), 9, IRON, 6); rod(b, P3(f, 0, 0, -.008), P3(f, 0, 0, .010), .009, IRON, 7, 8); ctx.hbox(-.03, .03, -.094, 0, -.08, .11)
    return done(ctx, module=None, pivot="wall face on the axis of the hook", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-55, ground_z=-.5, pad=1.5), close=dict(at=(0, -.04, .01), az=-50, pitch=14, dist=.42), notes="Turning hook that keeps an open shutter on the wall. Put it 12 mm beside the outer edge of the open leaf, 0.6 m above the sill; turn it about Y to release.")
def _closed_shutter(seed, sg):
    ctx = Ctx(seed); b = ctx.b; f = HF(); shutter(b, f, sg, SHW, SHH, seed, "plank", P_RED); shutter_iron(b, f, sg, SHW, (.16, SHH - .16), seed, .0); [nail(b, P3(f, sg * x, z + d, .0), f[1][:, 2], .005, 3) for z in (SHH / 2,) for x, d in ((.09, .02), (.20, -.02), (.32, .02), (.43, -.02))]; x = sg * (SHW * .50); [bx(b, f, x - .016, x + .016, .575 + q - .010, .575 + q + .010, -.0, .028, IRON, 4, r=.002, grime=.8) for q in (-.034, .034)]; bx(b, f, x - .016, x + .016, .531, .619, .0, .005, IRON, 5, "v", r=.001, grime=.8); bx(b, f, x - .016, x + .016, .531, .619, .024, .029, IRON, 6, "v", r=.001, grime=.8) if sg > 0 else None
    if sg > 0: tb(b, f, SHW - .014, SHW + .024, .004, SHH - .004, .0, .012, P_RED, key_seed(seed, "cv"), "v", checks=0, r=.004, step=.4)
    ctx.hbox(*sorted((0, sg * SHW)), 0, .044, 0, SHH); return done(ctx, module=None, pivot="hinge line at the lower edge, modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1)), ("bar", (x, 0, .575), (0, -1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(sg * .25, 0, .6), az=-66, pitch=8, dist=1.1), notes=("Left leaf with cover strip. " if sg > 0 else "Right leaf. ") + "For an opening of 1.00 x 1.30 m; swings outwards up to 170 degrees once the bar is off.")
cshut_left, cshut_right = (lambda seed: _closed_shutter(seed, 1)), (lambda seed: _closed_shutter(seed, -1))
def shutter_bar(seed): ctx = Ctx(seed); b = ctx.b; f = HF(); sweep(b, [P3(f, u, 0, .0145 + .0015 * math.sin(u * 9)) for u in np.linspace(-.42, .42, 9)], .010, .036, f[1][:, 2], IRON, 3, .7, bevel=.2); lathe(b, [(0, 0), (.022, .0), (.022, .012), (0, .013)], P3(f, .40, 0, .018), f[1][:, 2], 10, IRON, 4); sweep(b, [P3(f, -.42, 0, .015), P3(f, -.44, .012, .022), P3(f, -.445, .035, .026)], .012, .010, f[1][:, 2], IRON, 5, .7); ctx.hbox(-.45, .42, -.03, -.008, -.02, .04); return done(ctx, module=None, pivot="middle of the bar, front face of the closed shutters", connections=[("shutter", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.6, pad=1.2), close=dict(at=(.2, 0, 0), az=-60, pitch=14, dist=.8), notes="Loose iron bar that lies in the four staples. Lift or hide it before the leaves move.")

# ---------------------------------------------------------------- 0056 adjustable louvre blind
BLN, BLP = 17, .066
BLY = -.004 + .0225                                        # axle depth behind the wall face
BLZ = [WPT + .098 + BLP * k for k in range(BLN)]
def blind_frame(seed):
    ctx = Ctx(seed); b = ctx.b; f = wf(-.004); a, H = CSW / 2 - WPL, CSH - WPT; fw = .050
    for s in (-1, 1): tb(b, f, *sorted((s * a, s * (a - fw))), WPT, H, -.045, 0, P_SAGE, key_seed(seed, "j", s), "v", checks=0, step=.35, r=.005, wear=.003); [lathe(b, [(.0095, 0), (.0095, .003), (.004, .005), (0, .005)], P3(f, s * (a - fw + .0005), z, -.0225), (-s, 0, 0), 7, IRON, 3) for z in BLZ]
    tb(b, f, -a + fw, a - fw, WPT, WPT + .060, -.0445, -.0005, P_SAGE, key_seed(seed, "b"), checks=0, step=.4, r=.005); tb(b, f, -a + fw, a - fw, H - .060, H, -.0445, -.0005, P_SAGE, key_seed(seed, "t"), checks=0, step=.4, r=.005); [bolt(b, P3(f, s * (a - .025), z, 0), f[1][:, 2], .007, 4) for s in (-1, 1) for z in (.10, CSH / 2, CSH - .10)]; [ctx.hull(f, *q, -.045, 0) for q in ((-a, -a + fw, WPT, H), (a - fw, a, WPT, H), (-a, a, WPT, WPT + .06), (-a, a, H - .06, H))]
    return done(ctx, module=None, pivot=WPIV, connections=[(f"blade_{k + 1:02d}", (0, BLY, z), (1, 0, 0)) for k, z in enumerate(BLZ)] + [("tilt_rod", (0, *BLROD), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(-.1, .05, .55), az=-64, pitch=12, dist=1.2), notes=f"Frame that stands flush with the wall face in the 1.00 x 1.30 m opening and clears the window sill of ORRA-0053 behind it. {BLN} blades turn on the `blade` points.")
BLA = math.radians(38)                                     # slope of a blade as modelled
BLROD = (BLY - .040 * math.cos(BLA) - .0095, BLZ[0] - .040 * math.sin(BLA))       # y, z of the lowest staple of the tilt rod
def blind_blade(seed):
    ctx = Ctx(seed); b = ctx.b; W = 2 * (CSW / 2 - WPL - .050) - .012; f = HF(); R = f[1]; h = np.array([-.036, -.026, 0, .026, .036]); t_ = np.array([.0025, .0048, .0058, .0048, .0025]); V = np.array([(x, y, s * q) for x in (-W / 2, W / 2) for s in (1, -1) for y, q in zip(h, t_)]); i = np.arange(4); F = np.vstack([np.stack([i, i + 10, i + 11, i + 1], 1), np.stack([i + 5, i + 6, i + 16, i + 15], 1), [[0, 5, 15, 10], [4, 14, 19, 9]], [[q, q + 1, q + 6, q + 5] for q in range(4)], [[q + 10, q + 15, q + 16, q + 11] for q in range(4)]]); U = np.c_[V[:, 0] + V[:, 2], V[:, 1] + V[:, 2]] / TILE_M[P_SAGE]; Rb = R @ rot("x", -(math.pi / 2 - BLA)); b.add(V @ Rb.T, F, U[F], [0, 0, .5, .5], P_SAGE); [rod(b, (s * (W / 2 - .001), 0, 0), (s * (W / 2 + .010), 0, 0), .0035, IRON, 3, 6) for s in (-1, 1)]; e = Rb @ np.array([0, -.036, 0]); ring(b, e + Rb @ np.array([0, -.004, 0]), .0045, .0014, (1, 0, 0), IRON, 4, 8, 4); ctx.hulls.append([tuple(Rb @ np.array(p)) for p in box_hull(-W / 2, W / 2, -.036, .036, -.006, .006)])
    return done(ctx, module=None, pivot="axle in the middle of the blade, modelled at the usual slope", connections=[("axle", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-.6, pad=1.2), close=dict(at=(.25, 0, 0), az=-55, pitch=20, dist=.7), notes=f"One blade, 38 degrees from horizontal. Use one mesh for all {BLN} positions. Turn about X: -38 degrees = level and open, +45 degrees = shut.")
def blind_rod(seed): ctx = Ctx(seed); b = ctx.b; L_ = BLP * (BLN - 1); tb(b, FL, -.008, .008, -.007, .007, -.030, L_ + .025, P_SAGE, key_seed(seed, "r"), "w", checks=0, r=.003, step=.5); [ring(b, (0, .0095, BLP * k), .0045, .0014, (1, 0, 0), IRON, 3, 8, 4) for k in range(BLN)]; lathe(b, [(0, 0), (.009, .004), (.012, .014), (.007, .026), (.004, .034)], (0, 0, -.064), n=8, mat=IRON, seed=4); ctx.hbox(-.01, .01, -.01, .01, -.06, L_ + .03); return done(ctx, module=None, pivot="lowest staple", connections=[("blade_edge", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.9), close=dict(at=(0, 0, .15), az=-60, pitch=10, dist=.6), notes="Tilt rod in front of the blades. When the blades turn by an angle it follows their front edge (radius 40 mm).")

# ---------------------------------------------------------------- 0057 planter ledge
def leaf_blob(b, p, n, seed, R_=.09, size=.030, up=.5, mat=MOSS, shade=.5):
    """Cluster of small closed leaves (8 triangles each)."""
    r = np.random.default_rng(seed); d = r.normal(size=(n, 3)); d[:, 2] = np.abs(d[:, 2]) * up + .15; d /= np.linalg.norm(d, axis=1)[:, None]; c = np.asarray(p) + d * R_ * r.uniform(.35, 1, (n, 1)) ** .7; T = np.array([(0, 0, 0), (.45, .32, .10), (1, 0, -.04), (.45, -.32, .10), (.45, 0, .02), (.45, 0, -.05)]); F = np.array([(0, 3, 4), (3, 2, 4), (2, 1, 4), (1, 0, 4), (3, 0, 5), (2, 3, 5), (1, 2, 5), (0, 1, 5)])
    x = d + r.normal(0, .45, (n, 3)); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross((0, 0, 1.), x); y /= np.linalg.norm(y, axis=1)[:, None] + 1e-9; z = np.cross(x, y); s = size * r.uniform(.6, 1.3, n); V = (c[:, None] + s[:, None, None] * (T[None, :, :1] * x[:, None] + T[None, :, 1:2] * y[:, None] + T[None, :, 2:] * z[:, None])).reshape(-1, 3); G = (F[None] + (np.arange(n) * 6)[:, None, None]).reshape(-1, 3); U = (np.tile(T[:, :2] * size, (n, 1)) + np.repeat(r.random((n, 2)), 6, 0)) / TILE_M[mat]; h = np.clip((V[:, 2] - p[2]) / R_, 0, 1); b.add(V, G, U[G], np.stack([0 * h, 0 * h, .55 * (1 - h), np.repeat(np.clip(r.normal(shade, .15, n), 0, 1), 6)], 1), mat)
def planter(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); X, Y0, Y1, H = .50, -.235, -.012, .185; f = frame((0, Y0, 0), (0, -1, 0)); g = frame((0, Y1, 0), (0, 1, 0)); tb(b, f, -X, X, .0, H, -.022, 0, P_SAGE, key_seed(seed, "f"), checks=0, step=.25, wear=.004, r=.005, grime=.55); tb(b, g, -X, X, .0, H, -.022, 0, P_SAGE, key_seed(seed, "b"), checks=0, step=.4, r=.005); [tb(b, FL, *sorted((s * (X - .004), s * (X - .026))), Y0 + .020, Y1 - .020, .002, H - .002, P_SAGE, key_seed(seed, "e", s), "v", checks=0, r=.004) for s in (-1, 1)]; tb(b, FL, -X + .026, X - .026, Y0 + .02, Y1 - .02, .004, .024, TIMBER, 5, checks=0)
    for k in range(4): x0, x1 = -X + .05 + .225 * k + .008, -X + .05 + .225 * (k + 1) - .008; mould(b, f, x0, x1, .035, H - .038, .003, P_SAGE, key_seed(seed, "m", k), .010)
    tb(b, FL, -X - .012, X + .012, Y0 - .016, Y0 + .028, H - .002, H + .018, P_SAGE, key_seed(seed, "rim"), checks=0, step=.25, r=.007, wear=.004); tb(b, FL, -X - .05, X + .05, Y0 - .03, .0, -.036, -.004, TIMBER, key_seed(seed, "led"), checks=1, step=.25, r=.008, moss=.2, fix=(-.36, .36)); fld = lambda X_, Y_: H - .040 + .016 * np.sin(X_ * 13 + 1) * np.sin(Y_ * 31) + .010 * np.sin(X_ * 37); field(b, -X + .022, X - .022, Y0 + .018, Y1 - .018, .06, fld, GRIT, lambda X_, Y_, Z: np.stack([0 * X_ + .35, 0 * X_ + .10, 0 * X_ + .85, 0 * X_ + .4], -1))
    for k, x in enumerate(np.linspace(-.42, .42, 8)): y = (Y0 + Y1) / 2 + r.uniform(-.035, .035); leaf_blob(b, (x, y, H - .035), 46, key_seed(seed, "l", k), r.uniform(.085, .125), .034, .9, shade=r.uniform(.25, .75))
    for k in range(7): x = r.uniform(-.44, .44); s = Y0 - .02; leaf_blob(b, (x, s, H - .02 - r.uniform(0, .06)), 16, key_seed(seed, "t", k), .065, .026, -.6, shade=.35)     # trailing over the rim
    for k in range(20):                                      # small pale blossoms on stalks
        p = np.array([r.uniform(-.44, .44), r.uniform(Y0 + .03, Y1 - .03), H - .02]); h = r.uniform(.10, .19); t = p + np.array([r.normal(0, .025), r.normal(-.015, .02), h]); tube(b, [p, (p + t) / 2 + (r.normal(0, .008), 0, 0), t], .0018, MOSS, 5, k, caps=False); n = unit(np.array([r.normal(0, .5), -.6, .7])); lathe(b, [(0, -.003), (.010, .003), (.0125, .007), (.004, .003), (0, .007)], t, n, 6, PLASTER, k, grime=.65, shade=.6)
    for x in (-.36, .36): sweep(b, [(x, -.003, -.20), (x, -.006, -.040)], .030, .006, (1, 0, 0), IRON, 3, .7); sweep(b, curve((x, -.006, -.19), (x, -.03, -.055), (x, Y0 + .02, -.042), 8), .022, .008, (1, 0, 0), IRON, 4, .7); [bolt(b, (x, -.007, z), (0, -1, 0), .008, 5) for z in (-.17, -.075)]
    ctx.hbox(-X - .05, X + .05, Y0 - .03, 0, -.036, H + .02); return done(ctx, module=None, pivot="wall face in the middle, z = 0 on top of the ledge board", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("sill", (0, 0, .30), (0, 0, 1))], view=dict(az=-58, ground_z=-.8), close=dict(at=(.12, -.15, .14), az=-60, pitch=24, dist=.95), notes="Ledge with box, soil and herbs for a 1.00 m window. Put it 0.30 m below the sill. Shutters that open outwards pass over it. Leaves are closed little bodies, no alpha cards and no wind weights.")

# ---------------------------------------------------------------- 0058 glass roof panel
def glass_panel(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); W, D_ = 1.0, 2.0
    for k, x in enumerate((.0, 1 / 3, 2 / 3, 1.)): w = .020 if k in (0, 3) else .034; x0 = {0: .002, 3: W - .022}.get(k, x - .017); bx(b, FL, x0, x0 + w, 0, D_, .0, .006, IRON, key_seed(seed, "fl", k), "v", r=.001, grime=.7); xm = {0: .0045, 3: W - .0045}.get(k, x); bx(b, FL, xm - .004, xm + .004, 0, D_, -.045, .030, IRON, key_seed(seed, "wb", k), "v", r=.001, grime=.7); bx(b, FL, max(xm - .014, 0), min(xm + .014, W), .004, D_ - .004, .030, .036, LEAD, key_seed(seed, "cp", k), "v", r=.002, grime=.5)
    for y in (.0, 1.0, D_ - .010): bx(b, FL, .008, W - .008, y, y + .010, -.045, -.001, IRON, key_seed(seed, "cr", y), r=.001, grime=.75)
    n = 4; L_ = D_ / n
    for k in range(3):
        x0, x1 = k / 3 + (.012 if k == 0 else .006), (k + 1) / 3 - (.012 if k == 2 else .006)
        for j in range(n):                                   # panes lap like slates
            y0, y1 = L_ * j - .022, L_ * (j + 1) - .002; dz = math.atan2(.0052, y1 - y0); R = rot("x", -dz); f = (np.array([0, y0, .0142]), R); gl(b, f, rect(x0, x1, 0, y1 - y0), 0, key_seed(seed, "g", k, j), .004)
            if j == 0: [bx(b, FL, x - .009, x + .009, -.027, -.010, .006, .021, LEAD, 3, r=.002) for x in (x0 + .06, x1 - .06)]
        for s, x in ((1, x0), (-1, x1)): ts(b, (x + s * .004, .01, .0155), (x + s * .004, D_ - .01, .0155), .010, .013, PLASTER, key_seed(seed, "pu", k, s), checks=0, r=.004, wear=.002, step=.4, grime=.7, moss=.3)
    ctx.hbox(0, W, 0, D_, -.045, .036); return done(ctx, module=(W, D_, 0), tiles=("x", "y"), pivot="lower left corner; the panel lies in the XY plane, water runs towards -Y", connections=[("lower_edge", (W / 2, 0, 0), (0, -1, 0)), ("upper_edge", (W / 2, D_, 0), (0, 1, 0))], view=dict(az=-55, eye=1.9, ground_z=-.9), close=dict(at=(.45, .5, .01), az=-70, pitch=34, dist=1.3), notes="Iron-barred glazing 1.0 x 2.0 m with lapped panes. Repeats along X and up the slope; the lowest panes hang 22 mm over the lower edge and lap the panel below. Turn the whole panel about X to the roof pitch (15 to 45 degrees). No supporting rafters below: it needs a purlin every 2 m. Glass: use the see-through material, Nanite off and 2 automatic LODs, because one looks through it from below.")

# ---------------------------------------------------------------- 0059 window grille
def grille(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); X, z0, z1 = CSW / 2 + .07, -.09, CSH + .08; belly = lambda z: .055 + .135 * np.exp(-((z - .26) / .30) ** 2)
    zs = np.array([z0 - .035, z0 + .05, .06, .16, .28, .42, .60, .85, 1.10, z1 + .035]); xs = np.linspace(-X + .085, X - .085, 7)
    for k, x in enumerate(xs): P = np.array([(x + r.normal(0, .0015), -belly(z), z) for z in zs]); sweep(b, P, .014, .014, (1, 0, 0), IRON, key_seed(seed, "v", k) % 9999, .7, bevel=.2); [lathe(b, [(.0085, 0), (.013, .010), (.009, .026), (0, .052)], p, d, 7, IRON, k) for p, d in ((P[-1], (0, 0, 1)), (P[0], (0, 0, -1)))]
    for q, z in enumerate((z0 + .05, .28, .72, z1 - .03)):   # flat bands bent round to the wall
        y = -belly(z); _band(b, [(-X, .070), (-X, -.004), (-X + .003, y + .024), (-X + .024, y - .003), (-X * .5, y - .010), (0, y - .010), (X * .5, y - .010), (X - .024, y - .003), (X - .003, y + .024), (X, -.004), (X, .070)], z, .030, .007, key_seed(seed, "h", q) % 9999)
        for s in (-1, 1): lathe(b, [(.030, 0), (.026, .005), (.010, .009)], (s * X, -.0005, z), (0, -1, 0), 9, LEAD, 4)
        [nail(b, (x, y - (.0135 if abs(x) < X * .5 else .0085), z), (0, -1, 0), .007, 5) for x in xs]
    zc, gap = 1.035, (xs[1] - xs[0]) / 2 - .007; yb = lambda z: -np.interp(z, zs, belly(zs)) - .001; unit_ = scroll(1., 1.15, math.pi / 2, 20, .24); R_ = (gap - .002) / -unit_[:, 0].min()
    for k in range(6):                                       # S-scrolls: each one touches the bar on its left and on its right
        low = unit_ * R_ + (0, -R_); p = np.vstack([-low[:0:-1], low]) * (-1 if k % 2 else 1, 1); xm = (xs[k] + xs[k + 1]) / 2; sweep(b, [(xm + u, yb(zc + v), zc + v) for u, v in p], .012, .006, (0, 1, 0), IRON, key_seed(seed, "s", k) % 9999, .7)
    for k, x in enumerate(xs): z = zc + (R_ if k % 2 else -R_); y = yb(z); lo, hi = (x - (.017 if k else .010), x + (.017 if k < 6 else .010)); tb(b, FL, lo, hi, y - .0115, y + .0115, z - .010, z + .010, IRON, key_seed(seed, "co", k), checks=0, r=.003)      # forged collars tie scrolls and bar together
    ctx.hbox(-X, X, -.20, 0, z0, .60); ctx.hbox(-X, X, -.08, 0, .60, z1); return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-55, ground_z=-.9), close=dict(at=(.05, -.1, .95), az=-62, pitch=6, dist=1.45), notes="Bellied iron grille over a 1.00 x 1.30 m opening, let into the wall 70 mm beside it. Leaves room for a flower pot on the sill. Not usable together with outside shutters.")
def _band(b, plan, z, h, t, seed):
    """Flat iron bent on edge along a plan line (x, y), height h, thickness t outwards."""
    P = np.asarray(plan, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([d[:, 1], -d[:, 0]], 1); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = len(P); O_, I_ = P + n * t / 2, P - n * t / 2; V = np.vstack([np.c_[X, np.full(m, z + s * h / 2)] for X in (O_, I_) for s in (-1, 1)]); i = np.arange(m - 1); g = lambda a, c: np.stack([a * m + i, a * m + i + 1, c * m + i + 1, c * m + i], 1); F = np.vstack([g(0, 1), g(1, 3), g(3, 2), g(2, 0), [[0, m, 3 * m, 2 * m], [m - 1, 3 * m - 1, 4 * m - 1, 2 * m - 1]]]); U = np.c_[np.tile(q, 4) + np.repeat([0, 0, t, t], m), V[:, 2] + np.repeat([0, 0, t, t], m)] / TILE_M[IRON] + np.random.default_rng(seed).random(2); b.add(V, F, U[F], [.05, 0, .7, .5], IRON)

# ---------------------------------------------------------------- 0060 transom window
TW, TH_ = 1.12, .45
TRZ = (WPT + .052 + TH_ - WPT - .046) / 2                   # axle height of the tilting sash
def transom_frame(seed):
    ctx = Ctx(seed); b = ctx.b; a, z0, z1 = wframe(ctx, TW, TH_, seed, TIMBER, fw=.046, sillp=.030, stop=False); f = wf(); f2 = wf(WSET + .014); xm = .195
    for s in (-1, 1): tb(b, f, *sorted((s * xm, s * (xm + .036))), z0, z1, -WDEP + .001, -.001, TIMBER, key_seed(seed, "m", s), "v", checks=0, r=.005); q = sorted((s * (xm + .036), s * a)); gl(b, f2, rect(q[0] - .010, q[1] + .010, z0 - .008, z1 + .008), -.018, key_seed(seed, "g", s), .003); putty(b, f2, q[0], q[1], z0, z1, -.018, 3, TIMBER); [ts(b, P3(f2, u0, v0, -.012), P3(f2, u1, v1, -.012), .014, .016, TIMBER, key_seed(seed, "x", s, u0), up=f2[1][:, 2], checks=0, r=.003, step=9.) for (u0, v0), (u1, v1) in (((q[0], z0), (q[1], z1)), ((q[0], z1), (q[1], z0)))]
    bx(b, f, -xm, xm, z1 - .012, z1, -.0105, -.002, TIMBER, key_seed(seed, "sa"), r=.002, grime=.5); bx(b, f, -xm, xm, z0, z0 + .012, -WDEP + .003, -.0495, TIMBER, key_seed(seed, "sb"), r=.002, grime=.5)      # stops: head in front, foot behind
    zm = (z0 + z1) / 2; [bx(b, f, *sorted((s * (xm + .004), s * (xm - .009))), *q, TIMBER, key_seed(seed, "sc", s, q[0]), "v", r=.002, grime=.5) for s in (-1, 1) for q in ((zm + .030, z1 - .012, -.0105, -.002), (z0 + .012, zm - .030, -WDEP + .003, -.0495))]
    [lathe(b, [(0, 0), (.010, 0), (.010, .004), (0, .005)], P3(f, s * (xm + .0005), (z0 + z1) / 2, -.030), (-s, 0, 0), 8, IRON, 3) for s in (-1, 1)]; return done(ctx, module=None, pivot=WPIV, connections=[("pivot", (0, WSET + .030, (z0 + z1) / 2), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-2.3), close=dict(at=(0, .1, .22), az=-64, pitch=2, dist=1.2), notes="For a light of 1.12 x 0.45 m above a door. Two fixed fields with crossed bars, tilting sash in the middle.")
def transom_sash(seed):
    ctx = Ctx(seed); b = ctx.b; a = .195 - .003; h = (TH_ - 2 * WPT - .046 - .052) / 2 - .003; f = HF(); sash(b, f, -a, a, -h, h, .017, TIMBER, seed, st=.034, rt=.034, rb=.034, cols=2, rows=1, t=.034); [rod(b, (s * (a - .002), 0, 0), (s * (a + .008), 0, 0), .006, IRON, 3, 7) for s in (-1, 1)]; ring(b, P3(f, 0, h - .017, -.026), .014, .003, (1, 0, 0), IRON, 4, 12, 5); ctx.hbox(-a, a, -.017, .017, -h, h); return done(ctx, module=None, pivot="horizontal axle through the middle", connections=[("pivot", (0, 0, 0), (1, 0, 0))], view=dict(az=-62, ground_z=-1.2, pad=1.3), close=dict(at=(0, 0, 0), az=-64, pitch=6, dist=.65), notes="Tilts about the X axis by up to 40 degrees, upper edge into the room.")
