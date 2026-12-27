"""Shared helpers of the courtyard (V4), salt-exposed (V5) and repaired (V6) roof kit. Same axes as ORRA-0021 to 0040: x along the eave or the wall, fronts face -Y,
roofs have z = 0 on the wall head, everything else has z = 0 on the finished floor with the street 0.15 m lower."""
from nw_base import *
from nw_rain import shell_tile, turned_prof
from nw_decks import para_wall, clay_coping, deck_tiles
from nw_top import brick_course
from cs_materials import *

ks = key_seed; lin = np.linspace
def P3(fr, u, v, w=0.): return fr[0] + fr[1] @ np.array([u, v, w], float)
def off(fr, w): return fr[0] + fr[1][:, 2] * w, fr[1]
def south(x0, y, z, t): return Plane((x0, y, z), (1, 0), (0, 1), t)          # slope rising towards +y, a runs along +x from x0
def north(x1, y, z, t): return Plane((x1, y, z), (-1, 0), (0, -1), t)        # slope rising towards -y, a runs along -x from x1
def hole(hx, hy):
    """Rectangular opening for star_wall2: radius function and the angles of its corners."""
    return lambda an: np.minimum(hx / np.maximum(np.abs(np.cos(an)), 1e-9), hy / np.maximum(np.abs(np.sin(an)), 1e-9)), [math.atan2(s * hy, q * hx) for s in (-1, 1) for q in (-1, 1)]

# ---------------------------------------------------------------- roof slopes
def downhill(b, n0, mat):
    """Turns the texture of copper sheets added since n0 so that its streaks run down the slope."""
    for k in range(n0, len(b.U)):
        if mat in (COPPER, COPPER_DARK) and b.mats[b.M[k][0]] == mat: b.U[k] = np.stack([b.U[k][..., 1], -b.U[k][..., 0]], -1)
def slope(ctx, pl, a0, a1, cl, seed, raf=(), kind="clay", moss=.35, new=None, c0=0., rc=(.03, .05), hw=.042, dp=.115, tip=.03, faults=.03, fresh=(), hull=True, ex=None, nb=(.16, .23), box=None, fix=(), seg=1):
    """Rafters, boarding seen from below and covering of one plane between a0 and a1 (along the eave) and c0 and cl (up the slope). fresh = indices of replaced rafters, seg = lengths of the boarding (needed when the part is bent afterwards)."""
    b = ctx.b; fr = cov(pl); e = lin(a0, a1, seg + 1); [boards(b, fr, q0, q1, c0, cl - .015, -.036, -.006, "u", ks(seed, "bd"), *nb, .0015, cheap=True, grime=.5) for q0, q1 in zip(e[:-1], e[1:])]
    for k, a in enumerate(raf): tb(b, fr, a - hw, a + hw, c0 + rc[0], cl - rc[1], -DECK - dp, -.036, TIMBER_NEW if k in fresh else TIMBER, ks(seed, "rf", k), "v", step=1.1, fix=fix)
    if kind: roofing(b, fr, rect(a0, a1, c0 - .05, cl - tip), kind, ks(seed, "ti"), moss, faults, ex, None, box, new)
    if hull: ctx.hulls.append([tuple(np.array([a, c, w]) @ pl.R.T + fr[0]) for a, c in rect(a0, a1, c0, cl) for w in (-DECK, .05)])
    return fr
def barge(b, pts, x, seed, w=.25, t=.030, mat=TIMBER, step=.8, dz=-.035):
    """Verge boards along a line of points (y, z) in the plane x."""
    for k, (p, q) in enumerate(zip(pts[:-1], pts[1:])): ts(b, (x + .003 * (k % 2), p[0], p[1] + dz), (x + .003 * (k % 2), q[0], q[1] + dz), t, w, mat, ks(seed, k), (0, 0, 1), step=step)
class Sec:
    """Roof section given as points (y, z) from the eave to the ridge. pt(s, off) = point at arc length s, measured `off` outwards, with the slope angle there."""
    def __init__(s, pts): s.P = np.asarray(pts, float); d = np.diff(s.P, axis=0); s.s = np.r_[0, np.cumsum(np.linalg.norm(d, axis=1))]; s.ln = float(s.s[-1]); a = np.arctan2(d[:, 1], d[:, 0]); s.m = (s.s[1:] + s.s[:-1]) / 2; s.a = a
    def pt(s, q, o=0.): a = float(np.interp(q, s.m, s.a)); y, z = (float(np.interp(q, s.s, s.P[:, k])) for k in (0, 1)); return y - o * math.sin(a), z + o * math.cos(a), a
    def fr(s, q, o, x0=0.): y, z, a = s.pt(q, o); return np.array([x0, y, z]), np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    def at(s, y): return float(np.interp(y, s.P[:, 0], s.s))
def arc_sec(y0, z0, y1, a0, a1, n=60):
    """Section with a steadily changing slope: angle a0 at (y0, z0), a1 at y1 (degrees). a0 > a1 gives a bow, a0 < a1 a hollow, swept roof."""
    a0, a1 = math.radians(a0), math.radians(a1); t = lin(0, 1, n + 1); a = a0 + (a1 - a0) * (t[1:] + t[:-1]) / 2; y = np.r_[0, np.cumsum(np.cos(a))]; z = np.r_[0, np.cumsum(np.sin(a))]; k = (y1 - y0) / y[-1]; return np.c_[y0 + y * k, z0 + z * k]
def sec_boards(b, S, x0, x1, s0, s1, n, seed, w=.012, t=.024, mat=TIMBER):
    """Boards along x bent over the section; w = middle of the boards above the section line."""
    ss = lin(s0, s1, n + 1); W = x1 - x0
    for k in range(n): O, R = S.fr((ss[k] + ss[k + 1]) / 2, w + .0008 * (k % 2), x0); box(b, (W, ss[k + 1] - ss[k] + .003, t), O + np.array([W / 2, 0, 0]), R, mat, ks(seed, k), r=0, grime=.5)
def sec_slates(b, S, x0, x1, s0, s1, seed, moss=.3, ex=.20, wid=(.17, .27), w=.030, new=None, faults=.04):
    """Slates course by course over a curved section, the first course hangs 30 mm over the edge."""
    W = x1 - x0; r = np.random.default_rng(seed); m = int(round((s1 - s0) / ex)); ex = (s1 - s0) / m
    for j in range(m):
        s = s0 + j * ex; O, R = S.fr(s + .5 * ex, w, x0); fr = (O - R[:, 1] * (.5 * ex + (.03 if j == 0 else 0)), R); wd = split_len(W, *wid, r); A = np.cumsum(wd) - wd / 2; N = len(A); bad = (r.random(N) < faults) & (j > 0); ang = r.normal(0, .010, N) + bad * r.normal(0, .05, N); C = r.normal(0, .004, N) - bad * r.uniform(.008, .035, N); kk = r.choice(4, N, p=(.79, .07, .07, .07)); mo = np.clip(moss * (.35 + 1.3 * fbm3(np.c_[A * .8, 0 * A + s * .8, 0 * A + seed % 97], 5, 3) + .6 * (r.random(N) < .12)), 0, 1)
        fz = np.asarray(new(np.c_[x0 + A, 0 * A + O[1], 0 * A + O[2]]), bool) if new else np.zeros(N, bool); mo = np.where(fz, mo * .1, mo)
        for v in range(4):
            for q, mt in (((kk == v) & ~fz, SLATE), ((kk == v) & fz, SLATE_NEW)): [stamp2(b, g(slate_tpl(v, 1., ex * 1.75, .010, .016)), fr, A[q], C[q], mt, ks(seed, j, v), (wd * .985)[q], None, ang[q], 0 * A[q] + .002, moss=mo[q], spread=.20) for g in (lambda x: x, under)]
def sec_sheet(b, S, x0, x1, s0, s1, n, seed, mat, h=.038, w=.004, joints=2, half=True, roll=False, seams=True):
    """Metal pans bent over a curved section, standing seams (or timber rolls) between them. half = the module line runs through the middle of a pan."""
    r = np.random.default_rng(seed); p = (x1 - x0) / n; e = np.r_[x0, x0 + p / 2 + p * np.arange(n), x1] if half else x0 + p * np.arange(n + 1)
    def put(t): t.deform(lambda V: np.array([(lambda y, z, a: (v[0], y, z))(*S.pt(v[1], v[2])) for v in V])); b.merge(t)
    for i, (a, c) in enumerate(zip(e[:-1], e[1:])):
        g = 0 if half and i in (0, n) else i; js = [s0] + [s0 + (s1 - s0) * (k + 1) / (joints + 1) + r.uniform(-.10, .10) * (g > 0) + .12 * ((g % 2) - .5) for k in range(joints)] + [s1]
        for k, (q0, q1) in enumerate(zip(js[:-1], js[1:])):
            t = Buf(); drape(t, FL, a, c, q0 - (.025 if k else 0), q1, w + .0035 * (k > 0), mat, ks(seed, "pan", g, k), nu=3, nv=max(4, int((q1 - q0) / .14)), amp=.004, t=.003, grime=.30 + .25 * r.random()); downhill(t, 0, mat); sh = r.uniform(.25, .75) if g else .5
            t.paint(lambda V, C: np.c_[C[:, :3], np.full(len(C), sh)]); put(t)
    if seams:
        for k in range(n if half else n + 1):
            x = e[k + 1] if half else e[k]; s = lin(s0 + .005, s1 - .01, max(8, int((s1 - s0) / .16))); t = Buf(); hh = np.r_[.018, np.full(len(s) - 1, h)]; Q = np.array([(x, *S.pt(q, w + u / 2)[:2]) for q, u in zip(s, hh)])
            if roll: sweep(b, Q, .042, hh, (1, 0, 0), mat, ks(seed, "seam", k), .5, bevel=.45)
            else: sweep(b, Q, .013, hh, (1, 0, 0), mat, ks(seed, "seam", k), .5, bevel=.35); tube(b, np.array([(x, *S.pt(q, w + h - .003)[:2]) for q in s[1:]]), .0098, mat, 5, ks(seed, "roll", k), grime=.55)
def sec_hulls(ctx, S, x0, x1, ss, lo=-.02, hi=.06):
    for s0, s1 in zip(ss[:-1], ss[1:]): ctx.hulls.append([(x, *S.pt(s, o)[:2]) for x in (x0, x1) for s, o in ((s0, lo), (s0, hi), (s1, lo), (s1, hi))])
def gable(ctx, top, seed, t=.30, z0=0., mat=PLASTER, c=None, rad=None, ex=(), hull=True, line=LIME, inner=True):
    """Gable wall in the plane x = 0 (outer face looks to -x) under a line of points (y, z) from front to back, with an optional opening round (y, z) = c."""
    b = ctx.b; g = frame((0, 0, 0), (-1, 0, 0)); out = [(-top[0][0], z0)] + [(-y, z) for y, z in top] + [(-top[-1][0], z0)]; out = [p for k, p in enumerate(out) if k == 0 or math.hypot(p[0] - out[k - 1][0], p[1] - out[k - 1][1]) > 1e-6]; cf = gable_colour(seed); gi = frame((t, 0, 0), (1, 0, 0))
    if c is not None: lp = star_wall2(b, g, out, (-c[0], c[1]), rad, .008, mat, cf, .007, 7, seed, 56, ex); star_wall2(b, gi, [(-u, v) for u, v in out], c, rad, 0., PLASTER, cf, .004, 4, seed, 56, ex); tunnel(b, g, lp, .008, -t, line)
    else: m = (np.mean([p[0] for p in out]), z0 + (.5 * (top[0][1] - z0) if top[0][1] - z0 > .2 else .35 * (max(p[1] for p in out) - z0))); star_wall2(b, g, out, m, 1e-3, .008, mat, cf, .007, 7, seed); star_wall2(b, gi, [(-u, v) for u, v in out], (-m[0], m[1]), 1e-3, 0., PLASTER, cf, .004, 4, seed)
    tunnel(b, g, ccw(out)[::-1], .008, -t, GRIT)
    if hull: ctx.hulls += [[(x, y, z) for x in (0, t) for y, z in ((p[0], z0), (q[0], z0), p, q)] for p, q in zip(top[:-1], top[1:]) if q[0] - p[0] > .05]
    return g

# ---------------------------------------------------------------- timber: posts, scarfs, iron bands
def foot(b, x, y, s, seed, z1=ZS + .13, z0=ZS - .158, moss=.35): hew(b, (s, s, z1 - z0), (x, y, (z0 + z1) / 2), I3, LIME, seed, r=.022, chips=.014, amp=.004, moss=moss, wet=.2)
def post(b, x, y, z0, z1, s, seed, mat=TIMBER, checks=2, fix=(), step=.3): tb(b, FL, x - s / 2, x + s / 2, y - s / 2, y + s / 2, z0, z1, mat, seed, "w", checks=checks, step=step, r=.012, wear=.005, fix=fix)
def band(b, c, d, w, h, seed, bw=.045, t=.006, up=(0, 0, 1), mat=IRON, bolts=True):
    """Flat iron band round a member of section w x h at c; d = direction of the member."""
    x = unit(d); up = np.asarray(up, float); up = np.array([0, 1., 0]) if abs(x @ up) > .99 else up; y = unit(np.cross(up, x)); z = np.cross(x, y); c = np.asarray(c, float); R = np.stack([x, y, z], 1)
    for k, (o, s) in enumerate(((z * (h / 2 + t / 2), (bw, w + 2 * t, t)), (-z * (h / 2 + t / 2), (bw, w + 2 * t, t)), (y * (w / 2 + t / 2), (bw, t, h - .001)), (-y * (w / 2 + t / 2), (bw, t, h - .001)))): box(b, s, c + o, R, mat, ks(seed, k), r=.0015, grime=.8)
    if bolts: [bolt(b, c + y * q * (w / 2 + t), y * q, .010, seed % 97) for q in (-1, 1)]
def scarf(b, p0, p1, s, w, h, seed, lap=.55, up=(0, 0, 1), new=1, plate=True, checks=1, step=.5):
    """Member from p0 to p1 made of an old and a new length that meet in a long halved joint at distance s from p0. new = 1: the far end is new, 0: the near end."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L_ = np.linalg.norm(p1 - p0); x = (p1 - p0) / L_; up = np.asarray(up, float); y = unit(np.cross(up, x)); z = np.cross(x, y); at = lambda q, o=0.: p0 + x * q + z * o; A, B_ = (TIMBER, TIMBER_NEW) if new else (TIMBER_NEW, TIMBER); a, c = s - lap / 2, s + lap / 2; K = dict(up=z, step=step, r=.007)
    ts(b, at(0), at(a), w, h, A, ks(seed, 0), checks=checks, **K); ts(b, at(a - .004, -h / 4), at(c - .003, -h / 4), w - .002, h / 2 - .001, A, ks(seed, 1), checks=0, **K); ts(b, at(a + .003, h / 4), at(c + .004, h / 4), w - .008, h / 2 - .001, B_, ks(seed, 2), checks=0, **K); ts(b, at(c), at(L_), w - .006, h - .003, B_, ks(seed, 3), checks=0, **K)
    for q in (-1, 1): m = at(s + q * lap * .30); band(b, m, x, w, h, ks(seed, "b", q), up=z) if plate else [bolt(b, m + y * e * w / 2, y * e, .011, 3) for e in (-1, 1)]
def wedges(b, x, y, z, seed, w=.20, d=(1, 0)):
    """Pair of folding wedges under a prop."""
    d = np.r_[unit(d), 0.]; s = np.array([-d[1], d[0], 0])
    for k in (0, 1): P = np.array([(-w, 0), (w, 0), (w, .055), (-w, .012)]) * ((1, 1) if k == 0 else (-1, -1)) + (0, 0 if k == 0 else .068); prism(b, ccw(P), (np.array([x, y, z]) - s * .05, np.stack([d, (0, 0, 1), np.cross(d, (0, 0, 1))], 1)) if (np.cross(d, (0, 0, 1)) @ s) < 0 else (np.array([x, y, z]) + s * .05, np.stack([d, (0, 0, 1), np.cross(d, (0, 0, 1))], 1)), .10, TIMBER_NEW, ks(seed, k), grime=.4)

# ---------------------------------------------------------------- green iron
def col_iron(b, x, y, z0, z1, seed, r=.055, mat=GIRON):
    """Slim cast column with a moulded foot, a ring and a plain cushion head."""
    H = z1 - z0; prof = [(r * 1.9, 0), (r * 1.9, .05), (r * 1.5, .075), (r * 1.55, .12), (r * 1.15, .16), (r * 1.15, .62), (r * 1.35, .645), (r * 1.35, .675), (r, .70), (r * .86, H - .34), (r * 1.2, H - .325), (r * 1.2, H - .295), (r * .86, H - .28), (r * .92, H - .16), (r * 1.7, H - .06), (r * 1.7, H - .001)]; lathe(b, [(0, 0)] + prof + [(0, H - .001)], (x, y, z0), n=14, mat=mat, seed=seed, grime=.5, along=True); bx(b, FL, x - r * 2, x + r * 2, y - r * 2, y + r * 2, z1 - .035, z1, mat, seed, r=.005, grime=.5)
def brk_iron(b, p, d, w, h, seed, side=None, mat=GIRON, ringed=True):
    """Curved spandrel bracket: quarter arc from the column at p (its lower end) outwards along d and up to the beam, with a ring in the corner."""
    p, d = np.asarray(p, float), unit(d); side = np.cross(d, (0, 0, 1.)) if side is None else side; t = lin(0, math.pi / 2, 9); A = np.array([p + d * w * (1 - math.cos(a)) + (0, 0, h * math.sin(a)) for a in t]); sweep(b, A, .014, .030, side, mat, seed, .55, bevel=.25); sweep(b, [p + (0, 0, 0), p + (0, 0, h / 2), p + (0, 0, h)], .014, .012, side, mat, seed + 1, .55); sweep(b, [p + (0, 0, h - .006), p + d * w / 2 + (0, 0, h - .006), p + d * w + (0, 0, h - .006)], .014, .012, side, mat, seed + 2, .55)
    if ringed: q = min(w, h) * .19; ring(b, p + d * (q + .008) + (0, 0, h - q - .012), q, .0065, side, mat, seed + 3, 16, 5)
def rail_iron(ctx, a, c, seed, h=1.0, gap=.125, mat=GIRON, posts=(True, True), knob=True, mid=None):
    """Green iron railing on the walking line a -> c (may slope): flat handrail, two rails, square bars."""
    b = ctx.b; a, c = np.asarray(a, float), np.asarray(c, float); d = c - a; L_ = np.linalg.norm(d[:2]); u = np.r_[d[:2] / L_, 0.]; at = lambda s, z: a + d * s + (0, 0, z)
    for z, w, t in ((h - .006, .052, .014), (h - .13, .026, .010), (.10, .030, .012)): ts(b, at(0, z), at(1, z), w, t, mat, ks(seed, z), checks=0, r=.003, step=.8)
    n = max(1, int(round(L_ / gap)))
    for k in range(1, n): ts(b, at(k / n, .104), at(k / n, h - .010), .014, .014, mat, ks(seed, "b", k), up=u, checks=0, r=.002, step=9.)
    for q, on in zip((0., 1.), posts):
        if on: p = at(q, 0.); rod(b, p - (0, 0, .02), p + (0, 0, h + .010), .017, mat, ks(seed, "p", q), 9); (lathe(b, [(.017, 0), (.030, .012), (.034, .032), (.022, .052), (0, .060)], p + (0, 0, h + .008), n=10, mat=mat, seed=3) if knob else None); lathe(b, [(.040, 0), (.040, .010), (.020, .026), (.017, .030)], p, n=10, mat=mat, seed=4)
    rail_hull(ctx, a, c, h, .03)

# ---------------------------------------------------------------- plants
_LV = np.array([(0, 0, 0), (.46, 0, -.035), (1., 0, -.16), (.30, .27, .035), (.30, -.27, .035), (.66, .20, -.02), (.66, -.20, -.02)]); _LF = np.array([(0, 4, 1), (4, 6, 1), (6, 2, 1), (0, 1, 3), (3, 1, 5), (5, 1, 2)])
def leaves(b, P, D, size, seed, mat=LEAF, up=(0, 0, 1), wid=1.):
    """Folded leaves, both sides modelled. P = stalk ends, D = growing directions, size = length (scalar or per leaf)."""
    P, D = np.asarray(P, float), np.asarray(D, float); n = len(P)
    if not n: return
    r = np.random.default_rng(seed); D = D / np.linalg.norm(D, axis=1)[:, None]; U = np.asarray(up, float) + r.normal(0, .35, (n, 3)); S_ = np.cross(U, D); S_ /= np.linalg.norm(S_, axis=1)[:, None]; W = np.cross(D, S_); sz = np.broadcast_to(np.asarray(size, float), (n,)) * r.uniform(.75, 1.2, n); T = _LV * (1, wid, 1); X = P[:, None] + (T[None, :, :1] * D[:, None] + T[None, :, 1:2] * S_[:, None] + T[None, :, 2:] * W[:, None]) * sz[:, None, None]; Y = X - W[:, None] * .0012; m = len(_LV); V = np.stack([X, Y], 1).reshape(-1, 3); o = (np.arange(n) * 2 * m)[:, None, None]; F = np.concatenate([_LF[None] + o, _LF[None, :, ::-1] + o + m], 1).reshape(-1, 3); uv = np.concatenate([T[:, :2]] * 2)[None] * sz[:, None, None] / TILE_M[mat] + r.random((n, 1, 2)); C = np.stack([np.zeros(n * 2 * m), np.zeros(n * 2 * m), np.tile(np.r_[.45, .15, .1, .1, .1, .1, .1, .7, .6, .6, .6, .6, .6, .6], n), np.repeat(np.clip(r.normal(.5, .20, n), 0, 1), 2 * m)], 1); b.add(V, F, uv.reshape(-1, 2)[F], C, mat)
def shrub(b, c, rx, ry, h, n, seed, size=.055, droop=0., bloom=0):
    """Loose cushion of leaves on short stems; bloom = number of lavender spikes above it."""
    r = np.random.default_rng(seed); c = np.asarray(c, float); a = r.uniform(0, 2 * math.pi, n); q = np.sqrt(r.random(n)); z = h * (1 - .75 * q ** 2) * r.uniform(.25, 1., n); P = c + np.c_[rx * q * np.cos(a), ry * q * np.sin(a), z - droop * q ** 3 * h]; D = np.c_[np.cos(a) * (.4 + q), np.sin(a) * (.4 + q), .8 - .9 * q - droop * q + r.normal(0, .25, n)]; leaves(b, P, D, size, seed + 1)
    for k, j in enumerate(r.permutation(n)[:max(4, n // 24)]): tube(b, [c + (0, 0, -.01), c + (P[j] - c) * (.45, .45, .62), P[j]], np.array([.004, .0032, .002]), LEAF, 4, seed + 2 + k, grime=.5)
    if droop:                                                               # trailing stems from the rim to the lowest leaves
        for k, j in enumerate(np.argsort(P[:, 2])[:max(8, n // 9)]): d = P[j] - c; e = max(abs(d[0]) / rx, abs(d[1]) / ry, .3); tube(b, [c + (d[0] / e * .80, d[1] / e * .80, -.01), c + (d[0] * .97, d[1] * .97, .02), P[j]], np.array([.0035, .0030, .0018]), LEAF, 4, seed + 40 + k, grime=.5)
    for k in range(bloom):
        t = r.uniform(0, 2 * math.pi); q = math.sqrt(r.random()); p = c + (rx * q * math.cos(t), ry * q * math.sin(t), h * .55); e = p + (.07 * q * math.cos(t), .07 * q * math.sin(t), h * r.uniform(.55, .85)); rod(b, p, e, .0022, LEAF, seed + 60 + k, 4); lathe(b, [(.003, 0), (.010, .008), (.012, .030), (.008, .058), (0, .070)], e, e - p, 6, BLOOM, seed + 90 + k, grime=.35)
def vine(b, path, seed, r0=.016, leaf=.075, dens=34, side=(0, -1, 0), spread=.10, mat=TIMBER):
    """Climbing stem along a line of points, leaves turned to `side`."""
    r = np.random.default_rng(seed); P = np.asarray(path, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = max(6, int(s[-1] / .09)); q = lin(0, s[-1], m); X = np.stack([np.interp(q, s, P[:, k]) for k in range(3)], 1); X[1:-1] += r.normal(0, .010, (m - 2, 3)); tube(b, X, lin(r0, r0 * .3, m), mat, 6, seed, amp=.004, freq=14., grime=.6); n = int(s[-1] * dens); t = np.sort(r.uniform(.04, 1, n)) * s[-1]; A = np.stack([np.interp(t, q, X[:, k]) for k in range(3)], 1); sd = np.asarray(side, float); J = r.normal(0, 1, (n, 3)); J -= np.outer(J @ sd, sd); J /= .6 + np.linalg.norm(J, axis=1)[:, None]; A = A + J * spread * .45 * r.random((n, 1)) + sd * r.uniform(.01, .05, (n, 1)); leaves(b, A, J * .8 + sd * .55 + (0, 0, -.45), leaf, seed + 1, up=sd * 1.2 + (0, 0, .3))
def soil(b, x0, x1, y0, y1, z): bx(b, FL, x0, x1, y0, y1, z - .03, z, GRIT, 3, r=0, grime=1., moss=.35)
def arch_hole(hw, v0, vs, cv):
    """Arched opening for star_wall2 seen from (0, cv): half width hw, sill v0, springing vs, round head. Returns radius function, extra angles, arch loop height."""
    def rad(an):
        c, s = np.cos(an), np.sin(an); r = np.minimum(hw / np.maximum(np.abs(c), 1e-9), np.where(s < 0, (cv - v0) / np.maximum(-s, 1e-9), 1e9)); h = vs - cv; q = h * s; R = q + np.sqrt(np.maximum(q * q + hw * hw - h * h, 0)); return np.where(r * s > h, R, r)
    return rad, [math.atan2(v0 - cv, hw), math.atan2(v0 - cv, -hw), math.atan2(vs - cv, hw), math.atan2(vs - cv, -hw)]
def sqloft(b, prof, mat, seed, c=(0, 0, 0), grime=.5, wet=0., moss=0., yk=1., lid=True):
    """Four-sided roof or moulding: rings of (half width, z), hard mitres, optional lids. yk = depth as a share of the width."""
    r = np.random.default_rng(seed); P = np.asarray(prof, float); c = np.asarray(c, float); T = TILE_M[mat]; n = len(P); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; K = [wet, moss, grime]
    for k, (a, e) in enumerate((((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1)))):
        A, E = np.array(a) * (1, yk), np.array(e) * (1, yk); V = np.vstack([np.c_[P[:, :1] * A, P[:, 1:]], np.c_[P[:, :1] * E, P[:, 1:]]]) + c; i = np.arange(n - 1); F = np.stack([i, i + n, i + n + 1, i + 1], 1); q = 1. if k % 2 == 0 else yk; uv = np.vstack([np.c_[-P[:, 0] * q, s], np.c_[P[:, 0] * q, s]]) / T + r.random(2); b.add(V, F, uv[F], [*K, float(r.uniform(.3, .7))], mat)
    if lid:
        for j, rv in ((0, True), (n - 1, False)):
            if P[j, 0] > 1e-4: h = P[j, 0]; V = np.array([(-h, -h * yk, P[j, 1]), (h, -h * yk, P[j, 1]), (h, h * yk, P[j, 1]), (-h, h * yk, P[j, 1])]) + c; F = np.array([[0, 1, 2, 3]]); F = F[:, ::-1] if rv else F; b.add(V, F, (V[:, :2] / T)[F], [*K, .5], mat)

# ---------------------------------------------------------------- lattices, valleys, troughs, block steps
def lattice(b, fr, u0, u1, v0, v1, gap, mat, seed, w=.024, t=.010, wo=0., dia=True):
    """Two layers of slats, diagonal or upright and level, cut at the edges of a rectangle. Front of the front layer at wo."""
    W, H = u1 - u0, v1 - v0
    if dia:
        n = int((W + H) / gap)
        for q in (1, -1):
            for k in range(1, n + 1):
                s = (W + H) * k / (n + 1); a, c = (max(0., s - H), min(s, H)), (min(s, W), max(0., s - W)); a, c = (a[0] if q > 0 else W - a[0], a[1]), (c[0] if q > 0 else W - c[0], c[1])
                if math.hypot(a[0] - c[0], a[1] - c[1]) > .05: ts(b, P3(fr, u0 + a[0], v0 + a[1], wo - t * (.5 if q > 0 else 1.52)), P3(fr, u0 + c[0], v0 + c[1], wo - t * (.5 if q > 0 else 1.52)), t, w, mat, ks(seed, q, k), up=np.cross(fr[1][:, 2], fr[1] @ np.array([c[0] - a[0], c[1] - a[1], 0.])), checks=0, r=.002, step=3.)
    else:
        nu, nv = max(1, int(round(W / gap))), max(1, int(round(H / gap))); [tb(b, fr, u0 + W * k / nu - w / 2, u0 + W * k / nu + w / 2, v0, v1, wo - t, wo, mat, ks(seed, "u", k), "v", checks=0, r=.002, step=3.) for k in range(1, nu)]; [tb(b, fr, u0, u1, v0 + H * k / nv - w / 2, v0 + H * k / nv + w / 2, wo - 2.02 * t, wo - 1.02 * t, mat, ks(seed, "v", k), checks=0, r=.002, step=3.) for k in range(1, nv)]
def valley(b, top, bot, e0, e1, seed, w=.17, lift=.003, mat=LEAD, n=7):
    """Folded sheet along a valley line, one wing on each slope. e0, e1 = level directions away from the valley, one per slope."""
    A, B_ = np.asarray(bot, float), np.asarray(top, float); t = lin(0, 1, n)[:, None]; r = np.random.default_rng(seed)
    for k, e in enumerate((e0, e1)):
        e = np.r_[unit(e), 0.]; nn = np.cross(e, B_ - A); nn = nn / np.linalg.norm(nn); nn = nn if nn[2] > 0 else -nn; q = A + (B_ - A) * t + nn * lift; G = np.stack([q, q + e * w * .5 + nn * .004, q + e * w], 1); V = G.reshape(-1, 3); i, j = [x.ravel() for x in np.meshgrid(np.arange(n - 1), np.arange(2), indexing="ij")]; F = np.stack([i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3], 1); F = F if np.cross(e, B_ - A)[2] > 0 else F[:, ::-1]; L_ = np.linalg.norm(B_ - A); uv = np.stack([np.tile([0, w / 2, w], n), np.repeat(t[:, 0] * L_, 3)], 1) / TILE_M[mat] + r.random(2); b.add(V, F, uv[F], [.3, .15, .5, .4 + .1 * k], mat)
def troughbox(ctx, x0, x1, y0, y1, z0, z1, seed, t=.065, mat=LIME, plants=(), hull=True, moss=.25, size=.06, bloom=5):
    """Stone trough of four slabs and a floor, filled with soil. plants = (count, height, droop)."""
    b = ctx.b; c = ((x0 + x1) / 2, (y0 + y1) / 2); lng = x1 - x0 >= y1 - y0; h = z1 - z0
    for k, (sx, sy, cx, cy) in enumerate(((x1 - x0, t, c[0], y0 + t / 2), (x1 - x0, t, c[0], y1 - t / 2), (t, y1 - y0 - 2 * t - .004, x0 + t / 2 + .004, c[1]), (t, y1 - y0 - 2 * t - .004, x1 - t / 2 - .004, c[1]))): hew(b, (sx, sy, h - .003 * (k > 1)), (cx, cy, z0 + h / 2), I3, mat, ks(seed, k), r=.012, amp=.003, chips=.010, moss=moss, wet=.1, grime=.45)
    bx(b, FL, x0 + t * .6, x1 - t * .6, y0 + t * .6, y1 - t * .6, z0 + .012, z0 + .05, mat, 3, r=0, grime=.6); soil(b, x0 + t * .7, x1 - t * .7, y0 + t * .7, y1 - t * .7, z1 - .045)
    for n, hh, dr in plants:
        for j in range(n): q = (j + .5) / n; p = (x0 + (x1 - x0) * q, c[1]) if lng else (c[0], y0 + (y1 - y0) * q); shrub(b, (*p, z1 - .05), *(((x1 - x0) / n * .62, (y1 - y0) * .55) if lng else ((x1 - x0) * .55, (y1 - y0) / n * .62)), hh * (.85 + .3 * ((j * 7) % 3) / 2), 70, ks(seed, "pl", j, n), size, dr, bloom if j % 2 else 0)
    if hull: ctx.hbox(x0, x1, y0, y1, z0, z1)
def step(b, c, yaw, going, width, rise, seed, moss=.16, wet=0., wear=None, mat=LIME):
    """Block step, worn in the middle. c = middle of the tread surface, yaw = direction of ascent (degrees about Z), width across it."""
    r = np.random.default_rng(seed); t = Buf(); hew(t, (going + .055, width, rise + .012), (0, 0, 0), I3, mat, seed, r=.018, amp=.0035, chips=.018, grime=.42, moss=moss, wet=wet); wr = r.uniform(.006, .014) if wear is None else wear; t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - wr * np.exp(-(V[:, 1] / .30) ** 2) * (V[:, 2] > 0)]); b.merge(t.xform(rot("z", math.radians(yaw)), np.asarray(c, float) - (0, 0, (rise + .012) / 2 - r.uniform(-.002, .002))))
def shifted(ctx, fn, dx=0., dy=0., dz=0., R=None):
    """Runs a builder that works on a context and puts the result elsewhere."""
    c = Ctx(ctx.seed); fn(c); R = np.eye(3) if R is None else R; ctx.b.merge(c.b.xform(R, (dx, dy, dz))); ctx.hulls += [[tuple(R @ np.asarray(p, float) + (dx, dy, dz)) for p in h] for h in c.hulls]
def brick_patch(ctx, g, steps, seed, mat=BRICK_NEW, w=.020):
    """Rebuilt piece of wall with toothed edges. steps = (u0, u1, v0, v1) of rectangles side by side."""
    for k, (u0, u1, v0, v1) in enumerate(steps): surf(ctx, g, u0, u1, v0, v1, [], mat, .0, .3, None, w); bx(ctx.b, g, u0, u1, v0, v1, -.02, w - .001, PLASTER_NEW, ks(seed, k), r=0, grime=.4)
def rake_stones(b, p0, p1, w, seed, x=0., h=.085, ln=.62, mat=LIME, moss=.25):
    """Coping stones along a slope in a plane x = const; p0, p1 = (y, z) of the wall top."""
    a, c = np.array([x, *p0], float), np.array([x, *p1], float); L_ = np.linalg.norm(c - a); d = (c - a) / L_; n = max(1, int(round(L_ / ln))); R = np.stack([(1., 0, 0) if d[1] > 0 else (-1., 0, 0), d, np.cross((1., 0, 0) if d[1] > 0 else (-1., 0, 0), d)], 1); r = np.random.default_rng(seed)
    for k in range(n): hew(b, (w, L_ / n - .005, h), a + d * L_ * (k + .5) / n + R[:, 2] * (h / 2 + r.uniform(-.002, .003)), R, mat, ks(seed, k), r=.014, amp=.004, chips=.014, moss=moss, grime=.5)
def stay(b, p, q, seed, r=.009, mat=IRON):
    """Round iron stay with a flat eye plate at both ends."""
    p, q = np.asarray(p, float), np.asarray(q, float); d = unit(q - p); rod(b, p, q, r, mat, seed, 7); [ring(b, e + d * s * .018, .016, .006, np.cross(d, (0, 0, 1.)) if abs(d[2]) < .95 else (1, 0, 0), mat, seed, 10, 5) for e, s in ((p, 1), (q, -1))]
