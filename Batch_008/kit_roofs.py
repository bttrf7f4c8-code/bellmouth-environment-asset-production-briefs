"""ORRA-0021 to 0034: roof bays, ridge, rainwater goods, truss, lantern, chimney, cowl.
Roof grid: x runs along the eave in 4 m bays, the building is 8 m deep (y = 0 front wall face, y = 8 back wall face), z = 0 is the wall head."""
from orra_fittings import *

L, D, H2 = 4., 8., 4.
PITCH, EAVE = math.radians(38), .38; T38, C38 = math.tan(PITCH), math.cos(PITCH)     # same pitch and overhang as the building generator's default roof
RIDGE38 = H2 * T38 + DECK / C38 + .01                      # height of the ridge line above the wall head
GUT_Y, GUT_Z = EAVE + .068, -EAVE * T38 + .015             # gutter axis: outward from the wall face, height above the wall head
up2 = lambda s: (np.array([0., 1.]) if s == "S" else np.array([0., -1.]))

def two_planes(e, z0, t, x0=0., x1=L, d=D):
    """Front and back roof plane; a runs along the eave from the plane's own left end, c up the slope."""
    return [Plane((x0, -e, z0), (1, 0), (0, 1), t), Plane((x1, d + e, z0), (-1, 0), (0, -1), t)]
def cov(pl): return pl.O + pl.R[:, 2] * DECK, pl.R         # frame of the covering: w = 0 on top of the deck

def roll_cap(b, p0, p1, fall, mat=LEAD, seed=0, rad=.034, wing=.13, ln=1.1, dh=.0):
    """Lead (or clay) roll over a ridge or hip: round top, dressed wings, lapped joints. fall = slope beside the line."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); Lg = np.linalg.norm(p1 - p0); d = (p1 - p0) / Lg; y = unit(np.cross((0, 0, 1), d)); z = np.cross(d, y); n = max(1, int(round(Lg / ln))); R = np.stack([d, y, z], 1); th = np.linspace(-.35, math.pi + .35, 7); T = TILE_M[mat]
    pr = np.array([(wing, -wing * fall), (rad * 1.5, -rad * 1.5 * fall + .004)] + [(rad * math.cos(t), rad * (.55 + math.sin(t))) for t in th] + [(-rad * 1.5, -rad * 1.5 * fall + .004), (-wing, -wing * fall)]); m = len(pr); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]
    for k in range(n):
        r = np.random.default_rng(key_seed(seed, k)); a, c = Lg * k / n, Lg * (k + 1) / n + (.05 if k < n - 1 else 0); xs = np.linspace(a, c, 5); lift = np.linspace(.007 if k else 0., 0., 5) + dh; V = np.concatenate([np.c_[np.full(m, x), pr + r.normal(0, .0016, (m, 2)) + (0, q)] for x, q in zip(xs, lift)]); rim = np.c_[np.full(m, a + .003), pr + (0, lift[0] - .006)]; i, j = [q.ravel() for q in np.meshgrid(np.arange(4), np.arange(m - 1), indexing="ij")]
        F = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1], 1); U = np.stack([np.c_[xs[i], s[j]], np.c_[xs[i + 1], s[j]], np.c_[xs[i + 1], s[j + 1]], np.c_[xs[i], s[j + 1]]], 1) / T + r.random(2); col_ = [.05, .05, .4, r.uniform(.35, .65)]; b.add(V @ R.T + p0, F[:, ::-1], U[:, ::-1], col_, mat)
        j = np.arange(m - 1); q = np.vstack([V[:m], rim]); b.add(q @ R.T + p0, np.stack([j + m, j + 1 + m, j + 1, j], 1), np.stack([np.c_[s[j], 0 * j + .006], np.c_[s[j + 1], 0 * j + .006], np.c_[s[j + 1], 0 * j], np.c_[s[j], 0 * j]], 1) / T, col_, mat)
        for e in (0, m - 1):                              # dressed edges
            q = np.vstack([V[e::m], V[e::m] - (0, 0, .006)]); i = np.arange(4); f = np.stack([i, i + 5, i + 6, i + 1], 1); f = f if e else f[:, ::-1]; b.add(q @ R.T + p0, f, (np.c_[q[:, 0], q[:, 2]] / T)[f], col_, mat)

def roll_end(b, p, q, fall, mat=LEAD, rad=.034, wing=.13, drop=.024):
    """Lead dressed down over the open end of a roll_cap at p, from the profile to the slates; q = its other end."""
    p, q = np.asarray(p, float), np.asarray(q, float); d = unit(q - p); y = unit(np.cross((0, 0, 1), d)); z = np.cross(d, y); th = np.linspace(-.35, math.pi + .35, 7)
    top = np.array([(wing, -wing * fall), (rad * 1.5, -rad * 1.5 * fall + .004)] + [(rad * math.cos(t), rad * (.55 + math.sin(t))) for t in th] + [(-rad * 1.5, -rad * 1.5 * fall + .004), (-wing, -wing * fall)]) + (0, .001); u = np.array([wing, rad * 1.5, .9 * rad, .6 * rad, .3 * rad, 0, -.3 * rad, -.6 * rad, -.9 * rad, -rad * 1.5, -wing]); low = np.c_[u, -np.abs(u) * fall - drop]
    m = len(top); V = np.vstack([top, low]); i = np.arange(m - 1); F = np.stack([i, i + 1, i + 1 + m, i + m], 1); W = p + d * .002 + V[:, :1] * y + V[:, 1:] * z; F = F if np.cross(W[1] - W[0], W[m] - W[0]) @ d < 0 else F[:, ::-1]; b.add(W, F, (V / TILE_M[mat])[F], [.05, .05, .5, .5], mat)
def star_wall(b, fr, outline, c, rad, w, mat, cfn, amp=.007, rings=5, seed=0, n=56, uvo=(0, 0)):
    """Wall sheet with a round hole: outline must be visible from the hole's centre. Returns the hole ring in frame coordinates."""
    P = np.asarray(outline, float); P = P if poly_area(P) > 0 else P[::-1]; c = np.asarray(c, float); an = np.sort(np.unique(np.round(np.r_[np.linspace(-np.pi, np.pi, n, endpoint=False), np.arctan2(*(P - c).T[::-1])], 7))); d = np.stack([np.cos(an), np.sin(an)], 1); far = np.full(len(an), 9e9)
    for p, q in zip(P, np.roll(P, -1, 0)):
        e = q - p; nn = np.array([e[1], -e[0]]); den = d @ nn; k = den > 1e-9; far[k] = np.minimum(far[k], ((p - c) @ nn / den[k]))
    t = np.linspace(0, 1, rings + 1) ** 1.25; m = len(an); rr = rad + (far - rad)[None] * t[:, None]; X = c + d[None] * rr[..., None]; O, R = fr; nz = fbm3(np.c_[X.reshape(-1, 2) * 1.7, np.full(m * (rings + 1), seed % 77)], 4, 3) * amp; nz[:m] = 0; nz[-m:] = 0; V = np.c_[X.reshape(-1, 2), w + nz]; W = V @ R.T + O; i, j = [q.ravel() for q in np.meshgrid(np.arange(rings), np.arange(m), indexing="ij")]; j1 = (j + 1) % m
    F = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + j1, i * m + j1], 1); b.add(W, F, (V[:, :2] / TILE_M[mat] + np.asarray(uvo))[F], cfn(W), mat); return X[0]
def tunnel(b, fr, loop, w0, w1, mat, seed=0, grime=.45):
    """Inner face of an opening between depths w0 (front) and w1 (back)."""
    O, R = fr; P = np.asarray(loop, float); n = len(P); V = np.vstack([np.c_[P, np.full(n, w0)], np.c_[P, np.full(n, w1)]]); i = np.arange(n); j = (i + 1) % n; s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]; T = TILE_M[mat]; F = np.stack([i, j, j + n, i + n], 1); U = np.stack([np.c_[s[i], 0 * i], np.c_[s[i + 1], 0 * i], np.c_[s[i + 1], 0 * i + w0 - w1], np.c_[s[i], 0 * i + w0 - w1]], 1) / T; b.add(V @ R.T + O, F, U, [0, 0, grime, .5], mat)
def gable_colour(seed, zt=3.):
    def fn(P): n = fbm3(P * 1.3 + 5.1, seed % 991, 3); s = noise3(P * (4., 4., .4), seed % 97); return np.clip(np.stack([.04 + 0 * n, .10 * (n > .2), .20 + .25 * n + .25 * np.clip(s, 0, 1), 0 * n + .52], 1), 0, 1)
    return fn

def slope38(b, pl, a0, a1, seed, rafters=(), tiles=True, moss=.35, step=1.1):
    """One 38 degree clay slope between a0 and a1: rafters, boarding seen from below, pantiles with a few slipped ones."""
    fr = cov(pl); cl = (H2 + EAVE) / C38; boards(b, fr, a0, a1, .0, cl - .015, -.036, -.006, "u", key_seed(seed, "bd"), .16, .23, .0015, cheap=True, grime=.5)
    for k, a in enumerate(rafters): tb(b, fr, a - .042, a + .042, .03, cl - .045, -DECK - .115, -.036, TIMBER, key_seed(seed, "rf", k), "v", step=step, fix=((.16 + EAVE) / C38,))
    if tiles: roofing(b, fr, rect(a0, a1, -.05, cl - .03), "clay", key_seed(seed, "ti"), moss)
def slab_hull(ctx, pl, poly): O, R = cov(pl); ctx.hulls.append([tuple(np.array([a, c, w]) @ R.T + O) for a, c in poly for w in (-DECK, .05)])

# ---------------------------------------------------------------- 0021 clay gable roof
def clay_gable_bay(seed):
    ctx = Ctx(seed); b = ctx.b; cl = (H2 + EAVE) / C38; zr = H2 * T38
    for s, pl in enumerate(two_planes(EAVE, -EAVE * T38, T38)):
        slope38(b, pl, 0, L, key_seed(seed, s), [L / 12 + L / 6 * k for k in range(6)], moss=(.22, .60)[s]); fr = cov(pl); c = (2.0 + EAVE) / C38; tb(b, fr, 0, L, c - .07, c + .07, -DECK - .115 - .15, -DECK - .113, TIMBER, key_seed(seed, "pu", s), step=1.2); slab_hull(ctx, pl, rect(0, L, 0, cl))
        y = .17 if s == 0 else D - .17; tb(b, FL, 0, L, y - .08, y + .08, 0, .10, TIMBER, key_seed(seed, "pl", s), step=1.3, checks=1); y = -EAVE + .012 if s == 0 else D + EAVE - .012; tb(b, FL, 0, L, y - .012, y + .012, -EAVE * T38 - .105, -EAVE * T38 + .045, TIMBER, key_seed(seed, "fa", s), checks=0, step=1.)
    tb(b, FL, 0, L, H2 - .022, H2 + .022, zr - .26, zr + .01, TIMBER, key_seed(seed, "rb"), step=1.2); ridge(ctx, (0, H2, RIDGE38), (L, H2, RIDGE38), "clay", T38)
    for s in (-1, 1): ts(b, (0, H2 + s * .115, RIDGE38 - .115 * T38 - .012), (L, H2 + s * .115, RIDGE38 - .115 * T38 - .012), .05, .035, PLASTER, key_seed(seed, "mo", s), checks=0, wear=.004, r=.010, step=.25, moss=.3)      # mortar bed
    return done(ctx, module=(L, 0, 0), tiles=("x",), pivot="front left corner of the bay: x = 0 on the bay line, y = 0 on the front wall face, z = 0 on the wall head", connections=ROOF_PTS + [("gutter_front", (0, -GUT_Y, GUT_Z), (-1, 0, 0)), ("gutter_back", (L, D + GUT_Y, GUT_Z), (1, 0, 0)), ("ridge", (0, H2, RIDGE38), (-1, 0, 0)), ("truss_line", (0, 0, 0), (0, 0, -1))],
        view=dict(az=-52, eye=4.6, ground_z=-1.4), close=dict(at=(1.2, -.1, .1), az=-70, pitch=24, dist=2.6), notes="Bay for a building 8 m deep between the outer wall faces, 38 degrees. Repeats every 4 m along +X. Purlins end on the bay lines, where a truss (ORRA-0031) or a gable wall carries them. Rafters and boarding are modelled underneath, so the attic can stay open. No gutter included: ORRA-0028 snaps to the gutter points.")
ROOF_PTS = [("bay_start", (0, 0, 0), (-1, 0, 0)), ("bay_end", (L, 0, 0), (1, 0, 0))]

def clay_gable_end(seed):
    ctx = Ctx(seed); b = ctx.b; vg = .235; zr = H2 * T38; cl = (H2 + EAVE) / C38
    for s, pl in enumerate((Plane((-vg, -EAVE, -EAVE * T38), (1, 0), (0, 1), T38), Plane((0, D + EAVE, -EAVE * T38), (-1, 0), (0, -1), T38))):
        slope38(b, pl, 0, vg, key_seed(seed, s), moss=(.25, .6)[s]); slab_hull(ctx, pl, rect(0, vg, 0, cl)); y = -EAVE + .012 if s == 0 else D + EAVE - .012; tb(b, FL, -vg, 0, y - .012, y + .012, -EAVE * T38 - .105, -EAVE * T38 + .045, TIMBER, key_seed(seed, "fa", s), checks=0)
        q = lambda y_: np.array([-vg - .014, y_ if s == 0 else D - y_, y_ * T38 - .035]); ts(b, q(-EAVE - .02), q(H2 - .01), .030, .25, TIMBER, key_seed(seed, "ba", s), (0, 0, 1), step=.8, fix=(.35, 2.2, 4.6)); [nail(b, q(y_) + (-.015, 0, dz), (-1, 0, 0), .009, k) for k, (y_, dz) in enumerate(((.1, .04), (.13, -.05), (1.9, .04), (1.93, -.05), (3.7, .03)))]
        c = (2.0 + EAVE) / C38; fr = cov(pl); tb(b, fr, *((-.01, vg) if s == 0 else (0, vg + .01)), c - .07, c + .07, -DECK - .115 - .15, -DECK - .113, TIMBER, key_seed(seed, "pu", s), checks=0)
    f = frame((-vg - .030, H2, 0), (-1, 0, 0)); tb(b, f, -.055, .055, zr - .72, zr + .06, -.03, .022, TIMBER, key_seed(seed, "pend"), "v", checks=1, step=.3, fix=(zr - .2,)); flat(b, f, [(-.055, zr - .72), (-.03, zr - .80), (0, zr - .86), (.03, zr - .80), (.055, zr - .72)], .015, .04, TIMBER, 5); tb(b, f, -.95, .95, zr - 1.02, zr - .90, -.026, .004, TIMBER, key_seed(seed, "col"), step=.5, fix=(-.8, 0, .8)); [bolt(b, f[0] + f[1] @ np.array([u, zr - .96, .004]), (-1, 0, 0), .010, k) for k, u in enumerate((-.8, .8))]
    ridge(ctx, (-vg - .03, H2, RIDGE38), (-.045, H2, RIDGE38), "clay", T38); g = frame((0, 0, 0), (-1, 0, 0)); tri = [(0, 0), (-D, 0), (-H2, zr + .035)]; cz = 1.45; cf = gable_colour(seed); lp = star_wall(b, g, tri, (-H2, cz), .40, .008, PLASTER, cf, .008, 7, seed)
    gi = frame((.30, 0, 0), (1, 0, 0)); star_wall(b, gi, [(0, 0), (D, 0), (H2, zr + .035)], (H2, cz), .40, 0., PLASTER, cf, .004, 4, seed); tunnel(b, g, lp, .008, -.30, LIME); tunnel(b, g, ccw(tri)[::-1], .008, -.30, GRIT)      # 8 mm proud: the roof timbers of the bay end in the plane x = 0
    for k in range(16): a0, a1 = 2 * math.pi * k / 16 + .010, 2 * math.pi * (k + 1) / 16 - .010; ro = .56 if k % 4 else .61; wedge(b, [(-H2 + q * math.cos(t), cz + q * math.sin(t)) for q, t in ((.388, a0), (ro, a0), (ro, a1), (.388, a1))], g, .024, .14, LIME, key_seed(seed, "vo", k), r=.010, amp=.003, chips=.010, grime=.45)
    m = 12; ctx.hulls += [[(x, y, z) for x in (0, .30) for y, z in ((y0, 0), (y1, 0), (y0, min(y0, D - y0) * T38), (y1, min(y1, D - y1) * T38))] for y0, y1 in ((0, 4), (4, 8))]
    return done(ctx, module=None, pivot="same corner as the bay it closes: x = 0 on the bay line, y = 0 front wall face, z = 0 wall head", connections=[("bay", (0, 0, 0), (1, 0, 0)), ("round_window", (0, H2, cz), (-1, 0, 0))], view=dict(az=-140, eye=3., ground_z=-1.4), close=dict(at=(-.2, 4., 2.2), az=-160, pitch=8, dist=3.2),
        notes="Verge with barge boards, pendant and a plastered gable wall 0.30 m thick. The round opening is 0.80 m and takes ORRA-0051. For the other end of the row turn it by 180 degrees and put it at (4 n, 8, 0). The opening is empty without the window.")

def attic_wall(seed):
    """Low wall ring for the 4 x 8 m plan of ORRA-0007: lifts the roof so far that the stair of the house has headroom in the attic."""
    ctx = Ctx(seed); b = ctx.b; h = ATTIC_H; t = .30
    for q, (o, n, ln) in enumerate((((0, 0, 0), (0, -1, 0), L), ((L, 0, 0), (1, 0, 0), D), ((L, D, 0), (0, 1, 0), L), ((0, D, 0), (-1, 0, 0), D))):
        f = frame(o, n); wall(ctx, f, ln, .0, h, "plaster", [], il=t, ir=t, z_ground=-3., z_eave=h + .2)
        for z0, z1, g in ((h - .012, h, -.004), (0., .25, .014)): prism(b, [(g, g), (ln - g, g), (ln - t + g, t - g), (t - g, t - g)], (np.asarray(o, float) + (0, 0, z1), np.stack([f[1][:, 0], -np.asarray(n, float), np.array([0, 0, 1.])], 1)), z1 - z0, GRIT, key_seed(seed, "hd", q, z0), grime=.6)
        if q in (0, 2):                                    # string course over the joint, tie plates over the floor beams
            r = np.random.default_rng(key_seed(seed, "sc", q)); e = np.r_[0, np.sort(np.array([1., 2., 3.]) + r.uniform(-.14, .14, 3)), ln]; [hew(b, (x1 - x0 - .006, .13, .10), f[0] + f[1] @ np.array([(x0 + x1) / 2, .045, -.020]), I3, LIME, key_seed(seed, "st", q, k), r=.012, chips=.012, amp=.003, grime=.5, moss=.10 + .25 * (q == 2)) for k, (x0, x1) in enumerate(zip(e[:-1], e[1:]))]
            for x in (.95, 3.05): lathe(b, [(.105, .0), (.105, .010), (.094, .015), (.034, .018), (.034, .032), (.012, .040), (0, .041)], f[0] + f[1] @ np.array([x, .25, .0]), n, 20, IRON, 7, grime=.6)
    return done(ctx, module=None, pivot="front left corner of the plan: x = 0, y = 0 front wall face, z = 0 on the wall head of the house", connections=[("house", (0, 0, 0), (0, 0, -1)), ("roof_bay", (0, 0, h), (0, 0, 1))], view=dict(az=-52, eye=3.4, ground_z=-1.4), close=dict(at=(.9, 0, .25), az=-66, pitch=8, dist=2.0),
        notes=f"Wall ring 4 x 8 m, {h:.2f} m high, for the row house ORRA-0007 (Batch_005). Set it on the wall heads at z = 3.0 and the roof bay with its gable ends {h:.2f} m higher. Without it the slope leaves too little headroom at the stair head and the attic cannot be entered. Not needed under the curved roof ORRA-0026.")

# ---------------------------------------------------------------- 0022 standing-seam lean-to
ATTIC_H = .75
SEAM_PITCH, SEAM_RUN, SEAM_EAVE = math.radians(14), 3., .30
def seam_roof(seed):
    ctx = Ctx(seed); b = ctx.b; t = math.tan(SEAM_PITCH); c_ = math.cos(SEAM_PITCH); pl = Plane((0, -SEAM_EAVE, -SEAM_EAVE * t), (1, 0), (0, 1), t); fr = cov(pl); O, R = fr; cl = (SEAM_RUN + SEAM_EAVE) / c_; r = np.random.default_rng(seed); zh = SEAM_RUN * t
    boards(b, fr, .005, L - .005, .0, cl - .02, -.036, -.006, "u", key_seed(seed, "bd"), .15, .22, cheap=True)
    for k in range(6): a = L / 12 + L / 6 * k; tb(b, fr, a - .04, a + .04, .03, cl - .05, -DECK - .10, -.036, TIMBER, key_seed(seed, "rf", k), "v", step=1.)
    edges = np.r_[0, .25 + .5 * np.arange(8), L]
    for i, (a, c) in enumerate(zip(edges[:-1], edges[1:])):
        js = [-.035, 1.80, cl - .012] if i in (0, 8) else [-.035, 1.25 + .55 * (i % 3) + r.uniform(-.1, .1), cl - .012] if i % 4 != 2 else [-.035, .85, 2.3, cl - .012]      # the first and last half pan belong together
        for k, (q0, q1) in enumerate(zip(js[:-1], js[1:])):
            sh = r.uniform(.25, .75); n0 = len(b.C); drape(b, fr, a, c, q0, q1, .004, TERNE, key_seed(seed, "pan", i, k), nu=4 if c - a > .3 else 3, nv=max(4, int((q1 - q0) / .16)), amp=.0065, t=.003, grime=.30 + .25 * r.random(), fn=lambda X, Y, a=a, c=c: .006 * np.clip(np.abs((X - (a + c) / 2) / (c - a) * 2) ** 3, 0, 1) * ((a > 0) | (c < L)))
            for q in b.C[n0:]: q[:, 3] = sh
            if k: tb(b, fr, a + .006, c - .006, q0 - .004, q0 + .030, .006, .014, TERNE, key_seed(seed, "we", i, k), checks=0, r=.003, grime=.6)
    for k in range(8):                                    # folded seams, slightly out of line, with a flattened foot at the eave
        x = .25 + .5 * k; s = np.linspace(-.03, cl - .05, 9); lean_ = r.normal(0, .0025, 9); hh = np.r_[.018, np.full(8, .040)]; P = np.stack([x + lean_, s, .004 + hh / 2], 1) @ R.T + O; sweep(b, P, .013, hh, (1, 0, 0), TERNE, key_seed(seed, "seam", k), .5, bevel=.35); Q = P + R[:, 2] * (hh / 2 - .004)[:, None]; tube(b, Q[1:], .0098, TERNE, 5, key_seed(seed, "roll", k), grime=.55)
    drape(b, fr, 1.36, 1.68, 1.02, 1.36, .018, LEAD, key_seed(seed, "patch"), step=.08, amp=.003); [nail(b, O + R @ np.array([1.36 + .32 * u, 1.02 + .34 * v, .020]), R[:, 2], .006, 3) for u in (.06, .36, .66, .94) for v in (.06, .94)]
    tube(b, [O + R @ np.array([x, -.042, -.004]) for x in np.linspace(0, L, 9)], .013, TERNE, 7, key_seed(seed, "drip"), grime=.5, caps=True)
    tb(b, FL, 0, L, -SEAM_EAVE, -SEAM_EAVE + .024, -SEAM_EAVE * t - .10, -SEAM_EAVE * t + .044, TIMBER, key_seed(seed, "fa"), checks=0); tb(b, FL, 0, L, .08, .24, 0, .075, TIMBER, key_seed(seed, "pl"), checks=1, step=1.2); tb(b, FL, 0, L, SEAM_RUN - .07, SEAM_RUN - .002, zh - .30, zh - .10, TIMBER, key_seed(seed, "led"), checks=1, step=1.2, fix=(.4, 1.6, 2.6, 3.7)); [bolt(b, (x, SEAM_RUN - .07, zh - .2), (0, -1, 0), .014, 7) for x in (.4, 1.6, 2.6, 3.7)]
    for x0 in (.005, L - .028): tb(b, fr, x0, x0 + .023, .0, cl - .02, -DECK - .115, -.004, TIMBER, key_seed(seed, "side", x0), "v", checks=0, step=1.2)
    f = frame((0, SEAM_RUN - .002, 0), (0, -1, 0)); zf = zh + DECK / c_; drape(b, f, 0, L, zf - .01, zf + .17, .005, LEAD, key_seed(seed, "ups"), nu=17, nv=3, amp=.004); drape(b, fr, 0, L, cl - .20, cl + .018, .049, LEAD, key_seed(seed, "apr"), nu=33, nv=4, amp=.005, fn=lambda X, Y: -.034 * np.clip(np.abs(((X - .25) % .5) - .25) * -4 + 1, 0, 1) ** 1 * np.clip((cl - .02 - Y) / .10, 0, 1)); tb(b, f, 0, L, zf + .155, zf + .18, .0, .022, PLASTER, key_seed(seed, "pt"), checks=0, wear=.004, step=.4)
    slab_hull(ctx, pl, rect(0, L, 0, cl)); return done(ctx, module=(L, 0, 0), tiles=("x",), pivot="front left corner: x = 0 bay line, y = 0 outer face of the low front wall, z = 0 wall head", connections=ROOF_PTS + [("wall_line", (0, SEAM_RUN, zh), (0, 1, 0)), ("gutter_front", (0, -SEAM_EAVE - .068, -SEAM_EAVE * t + .015), (-1, 0, 0))], view=dict(az=-60, eye=3.4, ground_z=-1.2), close=dict(at=(1.5, .7, .3), az=-75, pitch=38, dist=1.9),
        notes="Lean-to roof, 14 degrees, 3 m deep, against a wall at y = 3. Repeats every 4 m along +X; the end pieces ORRA-0022 EndInfill close the triangle over a level side wall. The lead apron covers the joint with the wall.")

# ---------------------------------------------------------------- 0023 shallow hipped roof with flared eaves
HP1, HP2, HU, HE = math.tan(math.radians(12)), math.tan(math.radians(22)), .7, .50
hipz = lambda u: u * HP1 if u < HU else HU * HP1 + (u - HU) * HP2
HIPTOP = hipz(H2)
def hip_side(ctx, O, e, u, lower, upper, seed, moss):
    b = ctx.b
    for k, (poly, off, z, t) in enumerate(((lower, -HE, hipz(-HE), HP1), (upper, HU, hipz(HU), HP2))):
        pl = Plane(np.r_[np.asarray(O, float) + np.asarray(u, float) * off, z], e, u, t); p = pl.local(poly); p = p if poly_area(p) > 0 else p[::-1]; fr = cov(pl); prism(b, p, fr, DECK - .004, TIMBER, key_seed(seed, "dk", k), grime=.6); q = p.copy(); q[q[:, 1] < 1e-6, 1] -= .055; roofing(b, fr, q, "slate", key_seed(seed, "sl", k), moss, .035); slab_hull(ctx, pl, p)
def hip_eave(b, p0, p1, seed, ext=(0., 0.), sof=None):
    """Boxed eave: fascia, soffit and small shaped blocks. p0 -> p1 runs along the wall face with the outside on the right; ext = overhang at both ends."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = unit(p1 - p0); f = frame((*p0, 0), (d[1], -d[0], 0)); Lg = np.linalg.norm(p1 - p0); ze = hipz(-HE); a0, a1 = -ext[0], Lg + ext[1]
    tb(b, f, a0, a1, ze - .075, ze + .035, HE - .028, HE - .002, TIMBER, key_seed(seed, "f"), checks=0, step=1.2, r=.005); s0, s1 = sof or (a0 + .02, a1 - .02); boards(b, (f[0], f[1]), s0, s1, ze - .070, ze - .050, -.01, HE - .03, "u", key_seed(seed, "s"), cheap=True, lo=1., hi=2.); n = max(2, int(round(Lg / .5)))
    for k in range(n): x = Lg * (k + .5) / n; tb(b, f, x - .045, x + .045, ze - .17, ze - .068, -.01, HE - .13, TIMBER, key_seed(seed, "m", k), "w", checks=0, r=.010)
    bx(b, f, 0, Lg, ze - .30, ze - .17, -.01, .045, TIMBER, key_seed(seed, "fr"), "u", r=.008, grime=.45)
def hip_ceiling(b, x0, x1, seed): boards(b, FL, x0, x1, .30, D - .30, -.022, 0., "v", seed, .18, .26, cheap=True, grime=.35)
def hip_end(seed):
    ctx = Ctx(seed); b = ctx.b; e, m = HE, HU
    hip_side(ctx, (0, 0), (1, 0), (0, 1), [(-e, -e), (L, -e), (L, m), (m, m)], [(m, m), (L, m), (L, H2)], key_seed(seed, "S"), .22)
    hip_side(ctx, (0, D), (0, -1), (1, 0), [(-e, D + e), (-e, -e), (m, m), (m, D - m)], [(m, D - m), (m, m), (L, H2)], key_seed(seed, "W"), .40)
    hip_side(ctx, (L, D), (-1, 0), (0, -1), [(L, D + e), (-e, D + e), (m, D - m), (L, D - m)], [(L, D - m), (m, D - m), (L, H2)], key_seed(seed, "N"), .60); h = DECK + .030
    for s in (0, 1): c = lambda u: (u, u if s == 0 else D - u, hipz(u) + h); roll_cap(b, c(-e - .02), c(m + .02), HP1 * .7, LEAD, key_seed(seed, "h", s)); roll_end(b, c(-e - .02), c(m + .02), HP1 * .7); roll_cap(b, c(m - .03), c(L - .02), HP2 * .7, LEAD, key_seed(seed, "H", s), dh=.004)
    lathe(b, [(.30, -.30 * HP2 + .012), (.13, -.02), (.07, .035), (.0, .06)], (L, H2, HIPTOP + h + .02), n=9, mat=LEAD, seed=4, arc=(math.pi / 2, 1.5 * math.pi), ref=(0, 1, 0), grime=.4)
    hip_eave(b, (0, 0), (L, 0), key_seed(seed, "eS"), (HE, 0)); hip_eave(b, (0, D), (0, 0), key_seed(seed, "eW"), (HE, HE), (.0105, D - .0105)); hip_eave(b, (L, D), (0, D), key_seed(seed, "eN"), (0, HE)); hip_ceiling(b, .30, L, key_seed(seed, "c"))
    return done(ctx, module=None, pivot="front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head", connections=[("ridge_joint", (L, 0, 0), (1, 0, 0))], view=dict(az=-128, eye=4.2, ground_z=-1.4), close=dict(at=(.3, .2, .15), az=-125, pitch=26, dist=2.6),
        notes="Half of a hipped roof for a building 8 m deep: 22 degrees with a 12 degree flare at the eaves, 0.50 m overhang. Two ends, the second turned by 180 degrees at (8, 8, 0), cover an 8 x 8 m house. Put middle bays between them for longer houses. Boarded ceiling at wall-head level.")
def hip_mid(seed):
    ctx = Ctx(seed); b = ctx.b; e, m = HE, HU; hip_side(ctx, (0, 0), (1, 0), (0, 1), [(0, -e), (L, -e), (L, m), (0, m)], [(0, m), (L, m), (L, H2), (0, H2)], key_seed(seed, "S"), .22); hip_side(ctx, (L, D), (-1, 0), (0, -1), [(L, D + e), (0, D + e), (0, D - m), (L, D - m)], [(L, D - m), (0, D - m), (0, H2), (L, H2)], key_seed(seed, "N"), .60)
    roll_cap(b, (0, H2, HIPTOP + DECK + .030), (L, H2, HIPTOP + DECK + .030), HP2, LEAD, key_seed(seed, "r"))
    for p0, p1, k in (((0, 0), (L, 0), "a"), ((L, D), (0, D), "b")): hip_eave(b, p0, p1, key_seed(seed, k))
    hip_ceiling(b, 0, L, key_seed(seed, "c")); return done(ctx, module=(L, 0, 0), tiles=("x",), pivot="front left corner of the bay, z = 0 wall head", connections=ROOF_PTS, view=dict(az=-60, eye=4.2, ground_z=-1.4), close=dict(at=(2, 0, .1), az=-80, pitch=24, dist=2.4), notes="Middle bay between two hip ends. Repeats every 4 m along +X.")
