"""Shared parts of the kitchen set: arched iron plates, flues, cup pulls, jars, pans, cut bread, trailing plants.

Rooms: z = 0 is the floor, y = 0 the wall face, everything opens to -Y (Unreal: +Y)."""
from orra_market import *
from orra_market import sack, open_sack, loaf, bottle, heap, fruit, tex_crust
from civ_base import *
from civ_base import shrub, lant, bell
import kit_tint
CAT = "Kitchen, bakery and dining"
KV = dict(az=-118, eye=1.5, fill=.80)
WALLP = "on the wall face (y = 0), room side to -Y (Unreal: +Y)"
def tex_crumb(out, n=512):
    """Open crumb of a sour bread, 0.25 m: cream with round pores."""
    lo, fine = fbm(n, 5, 5, 4, 2801), fbm(n, 90, 90, 2, 2802); a, c = worley(n, 34, 2803)[0], worley(n, 13, 2804)[0]; pore = np.clip(sstep(.34, .12, a) * .8 + sstep(.26, .10, c), 0, 1); t = np.clip(.62 + .16 * lo + .06 * fine - .38 * pore, 0, 1); rgb = ramp(t, [(0, (.36, .235, .115)), (.45, (.60, .455, .270)), (1, (.80, .690, .500))]); finish(out, "BreadCrumb", .25, rgb, -pore * 1.6 + fine * .2, .82 + .08 * pore, ao_px=(2, 5))
CRUMB = register_material("M_BM_BreadCrumb", .25, tex_crumb)
CK = dict(step=(.16, .06, .06), r=.004, amp=.0007, chips=.002, grime=.40)                       # painted kitchen joinery

# ------------------------------------------------------------------ iron and masonry openings
def arc_pts(cx, a, zs, rise, n=12): t = np.linspace(np.pi, 0, n + 1); return A([(cx + a * math.cos(q), zs + rise * math.sin(q)) for q in t])
def arch_plate(b, y, x0, x1, z0, z1, cx, a, zb, zs, rise, t, mat, seed, n=12, grime=.4):
    """Flat plate with an arched opening of half width a, front face at y, thickness t towards +Y."""
    P = lambda q: prism(b, q, (A([0, y, 0]), XZY), t, mat, seed, grime=grime); P([(x0, z0), (cx - a, z0), (cx - a, z1), (x0, z1)]); P([(cx + a, z0), (x1, z0), (x1, z1), (cx + a, z1)])
    if zb > z0 + 1e-4: P([(cx - a, z0), (cx + a, z0), (cx + a, zb), (cx - a, zb)])
    q = arc_pts(cx, a, zs, rise, n); [P([tuple(p), tuple(r), (r[0], z1), (p[0], z1)]) for p, r in zip(q[:-1], q[1:])]
def arch_rim(b, y, cx, a, zb, zs, rise, w, t, mat, seed, n=14, foot=True, power=5., grime=.45):
    """Moulded frame around an arched opening; w = width in the plane, t = thickness across it."""
    c = a + w / 2; th = np.linspace(np.pi, 0, n + 1); L = [(cx - c, y, z) for z in np.linspace(zb, zs, 4)[:-1]]; R = [(cx + c, y, z) for z in np.linspace(zs, zb, 4)[1:]]; p = L + [(cx + c * math.cos(q), y, zs + (rise + w / 2) * math.sin(q)) for q in th] + R; s = [(-1, 0, 0)] * 3 + [tuple(unit([math.cos(q), 0, math.sin(q)])) for q in th] + [(1, 0, 0)] * 3; sweep(b, p, s, (0, -1, 0), w, t, mat, seed, 10, power, grime)
    if foot: beam(b, (cx - a - w, y, zb - w / 2 + .001), (cx + a + w, y, zb - w / 2 + .001), t, w, mat, seed, r=.002, step=.1, amp=.0003, grime=grime)
def flue(b, c, z0, z1, r, mat, seed, collars=(), cmat=STOVE, n=30):
    c = A(c, float); lathe(b, [(r - .004, z0), (r, z0), (r, z1), (r - .004, z1)], c, n=n, mat=mat, seed=seed, closed=True, grime=.35); [band(b, r, z, z + .024, .005, key_seed(seed, z), c, n=n, mat=cmat) for z in collars]
def cup_pull(b, p, seed, w=.075, h=.030, d=.022, mat=BRASS):
    """Half-round brass pull on a drawer front, open at the bottom."""
    p = A(p, float); th = np.linspace(.10, np.pi - .10, 13); ph = np.linspace(0, np.pi / 2, 6); G = A([[(w / 2 * math.cos(t), -d * math.sin(t) ** .7 * math.sin(f) - .0012, h * math.sin(t) ** .7 * math.cos(f)) for f in ph] for t in th]); slab_grid(b, G + p, .0018, mat, seed, grime=.25); beam(b, p + A([-w / 2 - .008, -.001, .002]), p + A([w / 2 + .008, -.001, .002]), .002, .010, mat, seed, r=.0006, step=9, amp=0.); [nails(b, [p + A([s * (w / 2 + .004), -.003, .002])], -Y, .003, seed, mat) for s in (-1, 1)]
def embers(b, x0, x1, y0, y1, z, seed, fl=.10, n=16):
    """Glowing coals with small flames."""
    g = np.random.default_rng(seed)
    for i in range(n): r = g.uniform(.016, .030); blob(b, (g.uniform(x0, x1), g.uniform(y0, y1), z + r * .5), (r, r, r * .8), GLOW if g.random() < .45 else STOVE, key_seed(seed, i), 1, .3)
    [flame(b, (x0 + (x1 - x0) * (i + .5) / 4 + g.uniform(-.01, .01), (y0 + y1) / 2 + g.uniform(-.02, .02), z + .02), fl * g.uniform(.7, 1.25), seed + i) for i in range(4)]
def bark_log(b, poly, fr, depth, bark, seed, grime=.5):
    """Prism of bark whose two end faces are kept in b.late; `log_ends` turns them into sawn wood when the piece is complete (so the order of its materials stays)."""
    prism(b, poly, fr, depth, bark, seed, grime=grime); b.late = getattr(b, "late", []) + [(len(b.U) - k, bark, seed) for k in (3, 2)]; return b
def log_ends(b, wood=TIMBER):
    if wood not in b.mats: b.mats.append(wood)
    for i, bark, seed in b.late: b.U[i] = b.U[i] * (TILE_M[bark] / TILE_M[wood]) + np.random.default_rng(seed + 5).random(2); b.M[i] = np.full(len(b.F[i]), b.mats.index(wood)); b.C[i] = b.C[i] * A([1, 1, .5, 1])
    b.late = []; return b
def split_logs(b, c, L, seed, n=3, r=.045):
    g = np.random.default_rng(seed); c = A(c, float)
    for i in range(n): an = g.uniform(0, 6.28); bark_log(b, [(r * math.cos(an + t), r * .92 * math.sin(an + t)) for t in (0, 1.1, 2.2, 3.3, 4.9)], (c + A([-L / 2, (i - (n - 1) / 2) * r * 1.7, r * .9 + (i % 2) * r * .5]), np.stack([-Y, Z, -X], 1)), L * g.uniform(.9, 1.), BARK_OAK, key_seed(seed, "lg", i))
def wall_bracket(b, x, y, z, L, h, seed, mat=IRON, w=.022):
    """Forged shelf bracket: top strap, wall strap, curved brace; the shelf rests at height z."""
    beam(b, (x, y - .0035, z - h), (x, y - .0035, z - .001), w, .006, mat, seed, up=Y, **IK); beam(b, (x, y - .001, z - .004), (x, y - L, z - .004), w, .007, mat, seed + 1, **IK); flat(b, path(seed, [(x, y - .008, z - h * .90), (x, y - L * .42, z - h * .66), (x, y - L * .82, z - .012)], 0, 14), w * .7, .006, seed + 2, X, mat); [bolt(b, (x, y - .0065, z - h * q), -Y, .006, seed) for q in (.94, .30)]

# ------------------------------------------------------------------ pots, pans and jars
def pan(b, c, R, H, seed, mat, L=.26, yaw=0., t=.0028):
    """Pan hanging from the ring of its handle: c = hook point, the bottom faces the wall (+Y)."""
    q = PBuf(); vessel(q, (0, 0, 0), R, H, t, mat, seed); strap_handle(q, (R - .004, 0, H - .014), X, L, .028, .004, IRON if mat == STOVE else mat, seed); tip = A([R - .004 + L + .010, 0, H - .014 + .030])
    M = rot("z", yaw) @ np.stack([Z, -X, -Y], 1); return b.merge(q.xform(M, A(c, float) - M @ tip))
def ladle(b, c, seed, L=.34, r=.045, mat=KCOP):
    c = A(c, float); q = path(seed, [c, c - Z * L * .5 - Y * .004, c - Z * L * .92, c - Z * (L + .006) - Y * .012], 0, 20); tube(b, q, A(np.interp(np.linspace(0, 1, 20), [0, .5, 1], [.0042, .0032, .0040])), mat, 8, seed); loop(b, c + Z * .010, .010, .0028, Y, mat, seed, 16, 6); k = c - Z * (L + .004) - Y * (.012 + r - .001); lathe(b, [(0, -r), (r * .5, -r * .86), (r * .87, -r * .5), (r, 0), (r + .002, .003), (r - .002, .003), (r * .84, -r * .46), (r * .47, -r * .80), (0, -r * .93)], k, n=24, mat=mat, seed=seed, closed=False, grime=.3)
def bail(b, c, R, zp, H, r, seed, mat=IRON, grip=True, yaw=0., lean=0.):
    """Swinging handle over a pot of radius R: pivots at height zp, top at H."""
    t = np.linspace(0, np.pi, 25); q = np.stack([R * np.cos(t), 0 * t, (H - zp) * np.sin(t) ** .8], 1); M = rot("z", yaw) @ rot("x", lean); c = A(c, float) + Z * zp; tube(b, q @ M.T + c, r, mat, 9, seed); [rod(b, c + M @ A([s * (R - .008), 0, 0]), c + M @ A([s * (R + .010), 0, 0]), r * 1.6, mat, seed, 10) for s in (-1, 1)]
    if grip: u = np.linspace(-.24, .24, 9); g = np.stack([R * np.sin(u * 1.9), 0 * u, (H - zp) * np.cos(u * 1.9) ** .8], 1); tube(b, g @ M.T + c, A(.011 * np.sqrt(np.clip(1 - (u / .27) ** 2, .1, 1)) + .001), OILED, 12, seed + 1)
def jug(b, c, r, H, seed, mat=GLAZE, yaw=0., n=36):
    """Bellied jug with a pulled lip on +X and a strap handle on -X."""
    P = [(0, .004), (r * .62, .004), (r * .66, 0), (r * .74, 0), (r * .76, H * .03), (r * .97, H * .22), (r, H * .36), (r * .90, H * .54), (r * .64, H * .74), (r * .58, H * .84), (r * .66, H * .97), (r * .68, H), (r * .62, H), (r * .52, H * .84), (r * .56, H * .74), (r * .5, H * .6), (0, H * .58)]; q = PBuf(); rnd(q, P, (0, 0, 0), mat, seed, n, rfn=lambda t, rr, H=H: rr); q.deform(lambda V: np.stack([V[:, 0] + r * .30 * np.exp(-(np.arctan2(V[:, 1], V[:, 0]) / .38) ** 2) * np.clip((V[:, 2] / H - .84) / .16, 0, 1) ** 1.5, V[:, 1], V[:, 2] + .012 * np.exp(-(np.arctan2(V[:, 1], V[:, 0]) / .5) ** 2) * (V[:, 2] > H * .95)], 1))
    p = path(seed, [(-r * .60, 0, H * .90), (-r * 1.02, 0, H * .92), (-r * 1.42, 0, H * .74), (-r * 1.34, 0, H * .50), (-r * .93, 0, H * .36)], 0, 18); sweep(q, p, Y, nrm_rows(np.cross(Y, np.gradient(p, axis=0))), r * .30, r * .14, mat, seed + 1, 8, 2.4, .2); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def crock(b, c, r, H, seed, mat=CREAM, lid=OILED, ears=False):
    rnd(b, [(0, 0), (r * .88, 0), (r * .93, .006), (r, H * .12), (r * 1.01, H * .60), (r * .92, H * .80), (r * .74, H * .885), (r * .76, H * .93), (r * .64, H * .93), (0, H * .925)], c, mat, seed, 34, grime=.25); c = A(c, float)
    if lid: rnd(b, [(0, 0), (r * .80, 0), (r * .82, .004), (r * .80, .014), (r * .24, .018), (r * .16, .026), (r * .20, .036), (0, .040)], c + Z * H * .932, lid, seed + 1, 24)
    if ears:
        for s in (-1, 1): p = path(seed, [c + A([s * r * .94, 0, H * .76]), c + A([s * r * 1.22, 0, H * .72]), c + A([s * r * 1.02, 0, H * .56])], 0, 12); tube(b, p, r * .085, mat, 8, seed)
def preserve(b, c, r, H, kind, seed, lid=KCOP):
    """Glass jar with fruit in it and a copper lid."""
    c = A(c, float); g = np.random.default_rng(seed); rnd(b, [(0, .001), (r * .92, .001), (r, .007), (r, H * .80), (r * .80, H * .90), (r * .82, H), (r * .76, H), (r * .74, H * .90), (r * .955, H * .795), (r * .955, .010), (0, .006)], c, GLASS, seed, 26, grime=0.); fr = r * .36
    for k in range(4):
        for i in range(3): a = k * 1.05 + i * 2.094; fruit(b, c + A([math.cos(a) * r * .52, math.sin(a) * r * .52, .014 + fr + k * (H * .74 - 2 * fr) / 3]), fr, kind, key_seed(seed, k, i), unit(g.normal(0, 1, 3)), n=9, stem=False)
    rnd(b, [(0, 0), (r * .90, 0), (r * .92, .003), (r * .92, .014), (r * .86, .019), (0, .021)], c + Z * (H - .006), lid, seed + 2, 26)
def bowl(b, c, R, H, seed, mat=CREAM, t=.006, n=40, line=None):
    c = A(c, float); rnd(b, [(0, .003), (R * .38, .003), (R * .40, 0), (R * .48, 0), (R * .50, .008), (R * .80, H * .42), (R * .97, H * .88), (R, H), (R - t * .7, H + .001), (R - t * 1.3, H * .88), (R * .74, H * .46), (R * .44, .016), (0, .012)], c, mat, seed, n, grime=.2)
    if line: a = np.arange(48) * 2 * np.pi / 48; tube(b, np.stack([R * .955 * np.cos(a), R * .955 * np.sin(a), 0 * a + H * .80], 1) + c, .0018, line, 6, seed, closed=True, grime=.1)
def half_loaf(b, c, L, W, H, seed, yaw=0., cut=0.):
    """Loaf cut open across its length: crumb on the +X side."""
    q = PBuf(); loaf(q, (0, 0, 0), L, W, H, seed, 0., 3); V = q.V[-1]; F = q.F[-1]; x = V[:, 0].copy(); inn = x > cut; V[:, 0] = np.where(inn, cut + .0022 * noise3(V * 60, 7), x); k = inn[np.where(F >= 0, F, F[:, :1])].all(1); q.mats.append(CRUMB); q.M[-1] = np.where(k, len(q.mats) - 1, q.M[-1]); T = V[np.where(F >= 0, F, F[:, :1])]; q.U[-1][k] = T[k][..., 1:] / TILE_M[CRUMB]; return b.merge(q.xform(rot("z", yaw), A(c, float)))
def crumbs(b, c, R, n, seed, r=(.0012, .0045)):
    g = np.random.default_rng(seed); [blob(b, A(c, float) + A([a * math.cos(t), a * math.sin(t), q * .6]), (q, q * .8, q * .7), CRUMB if i % 3 else CRUST, seed + i, 0, .3) for i, (a, t, q) in enumerate(zip(R * np.sqrt(g.random(n)), g.uniform(0, 6.28, n), g.uniform(*r, n)))]

# ------------------------------------------------------------------ plants on shelves
def trail(b, seed, c, r, n, L, cell="ivy", leaf=(.050, .040), side=None, stem=.0018):
    """Hanging stems from a pot rim: c = middle of the soil, r = pot radius, L = (shortest, longest) drop, side = main direction."""
    g = np.random.default_rng(seed); c = A(c, float); PP, DD, UU = [], [], []
    for i in range(n):
        a = i * 2 * np.pi / n + g.normal(0, .2) if side is None else side + g.uniform(-1.15, 1.15); e = A([math.cos(a), math.sin(a), 0]); dl = g.uniform(*L); q = path(key_seed(seed, i), [c + e * r * .3, c + e * r * .8 + Z * .05, c + e * (r + .035) + Z * .015, c + e * (r + .050 + g.uniform(0, .02)) - Z * dl * .45 + np.cross(Z, e) * g.normal(0, .02), c + e * (r + .035 + g.uniform(0, .03)) - Z * dl + np.cross(Z, e) * g.normal(0, .04)], .004, 26); limb(b, q, np.linspace(stem, stem * .5, len(q)), BARK_OAK, key_seed(seed, "l", i), seg=5, k_sp=99, sp=(.02, .1), sway=(0, .4), cell=CELL["stalk_green"])
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; m = max(4, int(s[-1] / .030)); u = np.linspace(.10, 1, m) * s[-1]; p = np.stack([np.interp(u, s, q[:, k]) for k in range(3)], 1); sd = np.cross(Z, e); d = nrm_rows(sd * (np.where(np.arange(m) % 2, 1, -1)[:, None]) * .8 - Z * .55 + e * .35 + g.normal(0, .18, (m, 3))); PP.append(p + d * .010); DD.append(d); UU.append(nrm_rows(e + Z * .35 + g.normal(0, .15, (m, 3))))
    m = 26; a = g.uniform(0, 6.283, m); h = g.uniform(.03, .10, m); PP.append(c + np.stack([np.cos(a) * r * .8, np.sin(a) * r * .8, h], 1)); DD.append(nrm_rows(np.stack([np.cos(a), np.sin(a), g.uniform(-.2, .5, m)], 1))); UU.append(nrm_rows(np.stack([np.cos(a) * .3, np.sin(a) * .3, 1 + 0 * a], 1)))
    P, D, U = map(np.concatenate, (PP, DD, UU)); k = g.uniform(.65, 1.15, len(P)); leaves(b, P, D, U, leaf[0] * k, leaf[1] * k, CELL[cell], FINE, droop=.25, sway=.5); return b
def flowerpot(b, c, r, H, seed, mat=TERRA):
    c = A(c, float); rnd(b, [(0, 0), (r * .72, 0), (r * .74, .004), (r * .96, H * .80), (r * 1.06, H * .81), (r * 1.08, H * .98), (r * 1.03, H), (r * .94, H * .98), (r * .90, H * .86), (0, H * .86)], c, mat, seed, 34, grime=.35); rnd(b, [(0, H * .86), (r * .905, H * .86), (r * .905, H * .885), (0, H * .895)], c, SOIL, seed + 1, 24)
def herb(b, seed, c, R, H, cell="needle_a", n=34):
    """Upright kitchen herb with narrow leaves."""
    g = np.random.default_rng(seed); c = A(c, float); PP, DD = [], []
    for i in range(n): a = g.uniform(0, 6.283); q = arc(c + A([math.cos(a), math.sin(a), 0]) * R * .3 * g.random(), a, g.uniform(.05, .55), g.uniform(0, .4), H * g.uniform(.6, 1.), 8); limb(b, q, np.linspace(.0016, .0008, 8), BARK_OAK, key_seed(seed, i), seg=4, k_sp=99, sp=(.02, .1), sway=(0, .3), cell=CELL["stalk_green"]); t = np.linspace(.15, 1, 15); p = np.stack([np.interp(t, np.linspace(0, 1, 8), q[:, k]) for k in range(3)], 1); an = np.arange(15) * 2.4 + a; PP.append(p); DD.append(nrm_rows(np.stack([np.cos(an), np.sin(an), .9 + 0 * an], 1)))
    P, D = map(np.concatenate, (PP, DD)); k = g.uniform(.7, 1.2, len(P)); leaves(b, P, D, nrm_rows(np.cross(np.cross(D, Z), D) + 1e-6), .034 * k, .0065 * k, CELL[cell], LEAF4, sway=.4); return b
