"""Shared parts of the used, washed and worn kitchen pieces (ORRA-1781 to 2800): cloths over rails, plates, cutlery, dough, food, oven domes, hinged doors.

Rooms: z = 0 is the floor, y = 0 the wall face, everything opens to -Y (Unreal: +Y). Table pieces: z = 0 is the table top."""
from sf_base import *
from kit_base import *
from kit_base import trail, WALLP
TB = "centre of the base, resting on a table"
FC = "centre on the floor; the front looks to -Y (Unreal: +Y)"
WF = "on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y)"
BL = STOVE                                                                                 # black-leaded iron
WASH = tint_instance(LIME, "Limewash", (1.62, 1.60, 1.52)); SOOTB = tint_instance(BRICK, "Sooted", (.34, .30, .29)); CHAR = tint_instance(TIMBER, "Charred", (.17, .15, .145)); SCRUB = tint_instance(OILED, "Scrubbed", (1.42, 1.46, 1.44))
CREAMW = tint_instance(CREAM, "White", (1.22, 1.26, 1.32)); SLATEB = tint_instance(CREAM, "SlateBlue", (.30, .43, .56)); BLACKCU = tint_instance(CUP, "Smoked", (.30, .30, .33))
SK_ = dict(step=(.16, .06, .06), r=.004, amp=.0007, chips=.002, grime=.40)
WN = dict(step=(.12, .05, .05), r=.007, amp=.0020, chips=.006, grime=.65)                   # worn kitchen timber

def tb_view(zm, lens=66, fill=.86, up=.28, **k): return dict(KV, **{**small(zm, lens, fill, up), **k})
def towel(b, x0, x1, y, z, L1, L2, mat, seed, r=.012, amp=.006, folds=2.2):
    """Cloth over a rail along X: front end hangs L1 to -Y, back end L2 to +Y."""
    a = np.linspace(np.pi, 0, 9); P = [(-r - .001, -q) for q in np.linspace(L1, .012, 12)] + [(r * math.cos(t), r * math.sin(t)) for t in a] + [(r + .001, -q) for q in np.linspace(.012, L2, 9)]; u = np.linspace(0, 1, 25); g = np.random.default_rng(seed); ph = g.uniform(0, 6)
    return sheet(b, A([[(x0 + (x1 - x0) * (.5 + (q - .5) * (1 - .06 * min(1, abs(dz) / .2))), y + dy * (1 + .15 * math.sin(q * 5)) + (amp * math.sin(q * folds * 6.283 + ph) * min(1, abs(dz) / .10) if dz < 0 else 0) * (1 if dy > 0 else 1), z + dz + (.006 * math.sin(q * 4 + ph) if j in (0, len(P) - 1) else 0)) for j, (dy, dz) in enumerate(P)] for q in u]), mat, seed, .0026)
def lay(b, hgt, x, y, mat, seed, t=.0024, R=None, c=(0, 0, 0), swap=False):
    """Cloth lying on a surface: hgt(x, y) over the grid x, y."""
    G = A([[(p, q, hgt(p, q)) for q in y] for p in x]); G = G if R is None else G @ np.asarray(R).T; return slab_grid(b, G + A(c, float), t, mat, seed, grime=.25, swap=swap)
def dish(b, c, R, seed, mat=CREAM, H=.024, line=None, n=48, well=.62):
    """Dinner plate with foot ring, well and rim."""
    rnd(b, [(0, .004), (R * .50, .004), (R * .52, 0), (R * .58, 0), (R * .60, .004), (R * .70, H * .42), (R * .97, H * .90), (R, H), (R * .98, H * 1.06), (R * .72, H * .66), (R * well, H * .42), (0, H * .38)], c, mat, seed, n, grime=.18)
    for r, z in (line or ()): a = np.arange(48) * 2 * np.pi / 48; tube(b, np.stack([R * r * np.cos(a), R * r * np.sin(a), 0 * a + H * z], 1) + A(c, float), .0011, GLAZE, 5, seed, closed=True, grime=.1)
def cup(b, c, R, H, seed, mat=CREAM, handle=0., fill=None, n=30):
    c = A(c, float); rnd(b, [(0, .003), (R * .55, .003), (R * .58, 0), (R * .70, 0), (R * .86, H * .16), (R, H * .55), (R * 1.02, H - .001), (R * .985, H), (R * .93, H - .002), (R * .90, H * .55), (R * .60, H * .16), (0, H * .12)], c, mat, seed, n, grime=.2)
    if fill: rnd(b, [(R * .915, H * .80), (0, H * .802)], c, fill, seed, n)
    if handle is not None: e = A([math.cos(handle), math.sin(handle), 0]); tube(b, path(seed, [c + e * R * .96 + Z * H * .80, c + e * R * 1.45 + Z * H * .80, c + e * R * 1.50 + Z * H * .45, c + e * R * .86 + Z * H * .26], 0, 12), R * .10, mat, 8, seed)
def spoon(b, c, yaw, L, seed, mat=OILED, r=.022, w=.010, tilt=0.):
    """Spoon lying on its back: bowl towards +X of its own frame, c = middle of the handle end."""
    q = PBuf(); p = path(seed, [(0, 0, .006), (L * .35, 0, .007), (L * .68, 0, .011), (L - r * 1.75, 0, .016)], 0, 20); sweep(q, p, Y, nrm_rows(np.cross(np.gradient(p, axis=0), Y)), np.interp(np.linspace(0, 1, 20), [0, .1, .6, 1], [w * 1.3, w * 1.1, w * .72, w * .85]), w * .62, mat, seed, 10, 2.3, .25); s = PBuf(); lathe(s, [(0, -r * .62), (r * .45, -r * .56), (r * .80, -r * .34), (r * .98, -r * .05), (r, .0006), (r * .93, .0012), (r * .74, -r * .26), (r * .38, -r * .44), (0, -r * .48)], (0, 0, 0), Z, 28, mat, seed, closed=False, grime=.2); s.deform(lambda V: V * [1.28, .92, 1.]); q.merge(s.xform(t=(L - r * .75, 0, .0165))); return b.merge(q.xform(rot("z", yaw) @ rot("y", -tilt), A(c, float)))
def knife(b, c, yaw, L, seed, h=.034, grip=OILED, lie=True, Lh=.105, tip=.6, R3=None):
    """Kitchen knife lying flat: c = middle of the blade root, blade towards +X of its own frame."""
    q = PBuf(); B = L - Lh; P = [(0, -h * .55), (B * tip, -h * .55), (B * .86, -h * .30), (B, h * .30), (B * .55, h * .45), (0, h * .45)]; prism(q, ccw(P), (A([0, 0, .0036]), X3_), .0019, STEELW, seed, grime=.25); lathe(q, [(0, -.004), (.0075, -.004), (.0085, .010), (.0105, Lh * .5), (.0095, Lh * .85), (.0060, Lh - .003), (0, Lh)], (0, 0, 0), -X, 18, grip, seed + 1, closed=False, along=True); q.V[-1][:, 2] = q.V[-1][:, 2] * .72 + .0075; [rod(q, (-x, 0, .0002), (-x, 0, .0157), .0022, BRASS, seed, 8) for x in (Lh * .3, Lh * .7)]
    return b.merge(q.xform(R3 if R3 is not None else rot("z", yaw), A(c, float)))
def fork(b, c, yaw, L, seed, mat=STEELW):
    q = PBuf(); p = path(seed, [(0, 0, .003), (L * .4, 0, .004), (L * .66, 0, .009), (L * .72, 0, .008)], 0, 16); sweep(q, p, Y, nrm_rows(np.cross(np.gradient(p, axis=0), Y)), np.interp(np.linspace(0, 1, 16), [0, .15, .7, 1], [.011, .008, .005, .016]), .0024, mat, seed, 8, 2.6, .2); [tube(q, path(seed, [(L * .71, y * .8, .008), (L * .85, y, .0055), (L, y, .010)], 0, 8), np.linspace(.0016, .0008, 8), mat, 5, seed) for y in (-.0065, 0, .0065)]; return b.merge(q.xform(rot("z", yaw), A(c, float)))
def tex_dough(out, n=512):
    """Raw wheat dough, 0.25 m: smooth cream skin, a few small blisters, a breath of flour."""
    lo, mid, fine = fbm(n, 4, 4, 4, 5701), fbm(n, 14, 14, 3, 5702), fbm(n, 120, 120, 2, 5703); a = worley(n, 8, 5704)[0]; bl = sstep(.10, .02, a); fl = sstep(.10, .75, mid + .35 * fine); t = np.clip(.52 + .22 * lo + .10 * mid - .10 * bl, 0, 1); rgb = ramp(t, [(0, (.770, .680, .545)), (.5, (.850, .775, .645)), (1, (.900, .845, .735))]); rgb = mix(rgb, col(.93, .91, .87), fl * .38); finish(out, "BreadDough", .25, rgb, bl * .5 + lo * .7 + fine * .03, .58 + .22 * fl - .05 * bl, ao_px=(3, 8))
DOUGH = register_material("M_BM_BreadDough", .25, tex_dough)
def dough(b, c, rx, ry, h, seed, yaw=0., mat=DOUGH, n=40, k=2.4):
    """Soft lump: flat below, full at the sides."""
    q = PBuf(); a = np.linspace(-1.05, np.pi / 2, 12); P = [(0, 0)] + [(max(math.cos(t), 0) ** (2 / k), .5 + .5 * math.sin(t)) for t in a]; P = [(r, z * h - (h * .5 * (1 + math.sin(a[0])) if i else 0)) for i, (r, z) in enumerate(P)]; P[-1] = (0, P[-1][1]); lathe(q, P, n=n, mat=mat, seed=seed, closed=False, grime=.1, rfn=lambda t, r: r * (1 + .022 * np.cos(3 * t + seed % 7) + .012 * np.cos(5 * t + seed % 5))); q.U[-1] = q.U[-1] * ((rx + ry) / 2); q.deform(lambda V: V * [rx, ry, 1.]); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def dust(b, c, rx, ry, seed, n=26, mat=FLOUR, z=.0009):
    """Thin film of flour on a board."""
    g = np.random.default_rng(seed); a = np.arange(n) * 2 * np.pi / n; k = 1 + .16 * np.cos(3 * a + g.uniform(0, 6)) + .10 * np.cos(7 * a + g.uniform(0, 6)); c = A(c, float); lathe(b, [(1., 0), (.95, z), (0, z * 1.1)], c, n=n, mat=mat, seed=seed, closed=False, grime=.05); b.U[-1] = b.U[-1] * ((rx + ry) / 2); V = b.V[-1] - c; t = np.arctan2(V[:, 1], V[:, 0]); b.V[-1] = c + V * np.stack([rx * np.interp(t, a - np.pi, np.roll(k, n // 2), period=2 * np.pi), ry * np.interp(t, a - np.pi, np.roll(k, n // 2), period=2 * np.pi), 1 + 0 * t], 1)
def plank_door(b, O, w, h, yaw, seed, mat, t=.026, n=4, ledge=True, pull=1, hinge=1, km=IRON):
    """Boarded door hinged at O (lower corner); yaw turns the leaf about Z, its closed direction is +X, its face -Y."""
    q = PBuf(); g = np.random.default_rng(seed); x = np.linspace(0, w, n + 1); [beam(q, ((p + r) / 2, -t / 2, 0), ((p + r) / 2, -t / 2, h), r - p - .002, t, mat, key_seed(seed, i), up=Y, **SK_) for i, (p, r) in enumerate(zip(x[:-1], x[1:]))]
    if ledge: [beam(q, (.02, .010, z), (w - .02, .010, z), .070, .020, mat, key_seed(seed, "l", z), up=Y, **SK_) for z in (h * .14, h * .86)]
    [beam(q, (.0, -t - .002, z), (w * .55, -t - .002, z), .024, .004, km, key_seed(seed, "h", z), up=Y, **IK) for z in (h * .14, h * .86)] if hinge else None; pull and lathe(q, [(0, 0), (.006, 0), (.006, .010), (.014, .016), (.015, .024), (.010, .030), (0, .031)], (w - .035, -t, h * .52), -Y, 18, BRASS, seed, closed=False); return b.merge(q.xform(rot("z", yaw), A(O, float)))
def oven_dome(b, R, z0, H, seed, mat, hole=None, n=64, m=18, amp=.010, k=2.3, c=(0, 0), t=.10):
    """Rounded oven shell over a circle of radius R; hole = (azimuth, half width in rad, height) stays open at the foot."""
    a = np.linspace(0, 2 * np.pi, n + 1); e = np.linspace(0, np.pi / 2, m); g = np.random.default_rng(seed); o = g.uniform(-9, 9, 3); C, S = np.cos(e) ** (2 / k), np.sin(e) ** (2 / k)
    def P(r, h, i, j): return A([c[0] + r * C[j] * math.cos(a[i]), c[1] + r * C[j] * math.sin(a[i]), z0 + h * S[j]])
    skip = lambda i, j: hole is not None and abs((((a[i] + a[i + 1]) / 2 - hole[0] + np.pi) % (2 * np.pi)) - np.pi) < hole[1] * math.sqrt(max(0., 1 - (S[j] * H / hole[2]) ** 2)) if hole is not None and S[j] * H < hole[2] else False
    V, F = [], []; id_ = {}
    def vid(L, i, j):
        i = i % n; j_ = j; key = (L, 0 if j_ == m - 1 else i, j_)
        if key not in id_: r, h = (R, H) if L == 0 else (R - t, H - t); p = P(r, h, i, j_); id_[key] = len(V); V.append(p + (unit(p - A([c[0], c[1], z0 - .1])) * amp * noise3((p * 5 + o)[None], seed % 97)[0] if L == 0 else 0))
        return id_[key]
    for i in range(n):
        for j in range(m - 1):
            if skip(i, j): continue
            q = [vid(0, i, j), vid(0, i + 1, j), vid(0, i + 1, j + 1), vid(0, i, j + 1)]; r = [vid(1, i, j), vid(1, i, j + 1), vid(1, i + 1, j + 1), vid(1, i + 1, j)]
            for f in (q, r): d = list(dict.fromkeys(f)); F.append(tuple(d) if len(d) == 4 else (*d, -1))
            for (i2, j2), (p1, p2) in (((i - 1, j), ((i, j + 1), (i, j))), ((i + 1, j), ((i + 1, j), (i + 1, j + 1))), ((i, j - 1), ((i, j), (i + 1, j)))):
                if (j2 >= 0 and skip(i2 % n, j2)): F.append((vid(0, *p2), vid(0, *p1), vid(1, *p1), vid(1, *p2)))
    V = A(V); F = A(F, int); I = np.where(F >= 0, F, F[:, :1]); Q = V[I]; ang = np.arctan2(Q[..., 1] - c[1], Q[..., 0] - c[0]); ang = np.where(ang - ang[:, :1] > np.pi, ang - 2 * np.pi, np.where(ang - ang[:, :1] < -np.pi, ang + 2 * np.pi, ang)); U = np.stack([ang * R, Q[..., 2] * 1.25], -1) / TILE_M[mat]; return b.add(V, F, U, vcol(V, seed, .5), mat)
def slices(b, c, r, n, seed, kind="carrot", yaw=0., gap=.007, h=.004):
    """Row of root slices that fell over one another."""
    k = FOOD.index(kind); g = np.random.default_rng(seed)
    for i in range(n):
        q = PBuf(); rr = r * (1 - .025 * i); lathe(q, [(0, 0), (rr, 0), (rr, h), (0, h)], n=14, mat=FOODM, seed=seed, closed=False, grime=.1); cu, cv = (k % 8 + .5) / 8, 1 - (k // 8) * .5; V = q.V[-1]; F_ = q.F[-1]; T = V[np.where(F_ >= 0, F_, F_[:, :1])]; q.U[-1] = np.stack([cu + .035 * T[..., 0] / r, cv - .25 + .05 * T[..., 1] / r], -1); b.merge(q.xform(rot("z", yaw + g.normal(0, .12)) @ rot("y", -.62 if i else 0.), A(c, float) + rot("z", yaw) @ A([i * gap, g.normal(0, .0012), .001 if i == 0 else .0045])))
def rack_wires(b, x0, x1, y0, y1, z, nx, ny, r, seed, mat=STEELW, feet=.02):
    """Cooling grid of wire on feet."""
    tube(b, A([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]), r * 1.5, mat, 7, seed, closed=True); [rod(b, (x, y0, z), (x, y1, z), r, mat, key_seed(seed, i), 6) for i, x in enumerate(np.linspace(x0, x1, nx + 2)[1:-1])]; [rod(b, (x0, y, z - r * 1.6), (x1, y, z - r * 1.6), r * 1.2, mat, key_seed(seed, "y", i), 6) for i, y in enumerate(np.linspace(y0, y1, ny + 2)[1:-1])]; [rod(b, (x, y, z - feet), (x, y, z), r * 1.5, mat, seed, 6) for x in (x0, x1) for y in (y0, y1)] if feet else None
from orra_cargo import YZX
def cheese(b, c, R, H, k, seed, cut=0., yaw=0., bulge=.05):
    """Wheel of cheese, atlas quarter k (0 red wax, 1 washed, 2 grey bloom). cut > 0 leaves out a wedge of that angle, whose faces show the paste."""
    q = PBuf(); a0, a1 = cut / 2, 2 * np.pi - cut / 2; n = 44 if cut else 48; th = np.linspace(a0, a1, n + 1) if cut else np.linspace(0, 2 * np.pi, n + 1); e = min(.012, H * .12); P = [(0, 0), (R * .5, 0), (R - e, 0), (R - e * .2, e * .35), (R + H * bulge * .6, H * .25), (R + H * bulge, H * .5), (R + H * bulge * .6, H * .75), (R - e * .2, H - e * .35), (R - e, H), (R * .5, H), (0, H)]
    qx, qy = (k % 2) * .5, .5 - (k // 2) * .5; ou = np.random.default_rng(seed).uniform(0, 1, 2); m = len(P); sc = np.r_[0, np.cumsum([math.dist(P[i], P[i + 1]) for i in range(m - 1)])]
    V = A([[(r * math.cos(t), r * math.sin(t), z) for r, z in P] for t in th]); I, J = np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij"); I, J = I.ravel(), J.ravel(); F = np.stack([I * m + J, (I + 1) * m + J, (I + 1) * m + J + 1, I * m + J + 1], 1)
    C = [(F[:, c_] // m, F[:, c_] % m) for c_ in range(4)]; flatf = (J <= 1) | (J >= m - 3); T = np.stack([np.where(flatf[:, None], np.stack([A([p[0] for p in P])[j] * np.cos(th[i]) / .5 + .5, A([p[0] for p in P])[j] * np.sin(th[i]) / .5 + .5], 1), np.stack([th[i] * R / .5, sc[j] / .5], 1)) for i, j in C], 1); T = T + ou * .1
    side = ~flatf; lo = np.floor(T[side][:, :, 0].min(1)); T[side, :, 0] = np.where((lo.astype(int) % 2 == 0)[:, None], T[side][:, :, 0] - lo[:, None], 1 - (T[side][:, :, 0] - lo[:, None])); T = np.clip(T, 0, 1) * .96 + .02; U = np.stack([qx + T[..., 0] * .5, qy + T[..., 1] * .5], -1); ok = np.ones(len(F), bool); F = np.where((J == 0)[:, None], np.stack([F[:, 0], F[:, 2], F[:, 3], 0 * J - 1], 1), F); U = np.where((J == 0)[:, None, None], np.stack([U[:, 0], U[:, 2], U[:, 3], U[:, 3]], 1), U); last = J == m - 2; F = np.where(last[:, None], np.stack([F[:, 0], F[:, 1], F[:, 2], 0 * J - 1], 1), F)
    q.add(V.reshape(-1, 3), F, U, vcol(V.reshape(-1, 3), seed, .35), CHEESE)
    if cut:                                                                                  # two cut faces, a quarter of the atlas shows the paste
        for t, s in ((a0, -1), (a1, 1)): W = A([(r * math.cos(t), r * math.sin(t), z) for r, z in P[1:-1]] + [(0, 0, H), (0, 0, 0)]); u_ = A([(r, z) for r, z in P[1:-1]] + [(0, H), (0, 0)]) / .5 * .95 + .02; k_ = len(W); f = A([(k_ - 1, i, i + 1, -1) if s < 0 else (k_ - 1, i + 1, i, -1) for i in range(k_ - 2)]); u_ = np.stack([.5 + u_[:, 0] * .5, u_[:, 1] * .5], 1); q.add(W, f, u_[np.where(f >= 0, f, f[:, :1])], vcol(W, seed, .1), CHEESE)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def wedge(b, c, R, H, k, seed, ang, yaw, M=np.eye(3)): q = PBuf(); cheese(q, (0, 0, 0), R, H, k, seed, 2 * np.pi - ang, 0., .05); return b.merge(q.xform(rot("z", yaw) @ rot("z", np.pi) @ A(M, float), A(c, float)))
def egg(b, c, r, seed, axis=Z, mat=CREAM): a = np.linspace(-np.pi / 2, np.pi / 2, 11); return lathe(b, [(r * math.cos(t) * (1 - .10 * math.sin(t)) if abs(t) < 1.57 else 0, r * 1.30 * math.sin(t)) for t in a], c, unit(A(axis, float)), 18, mat, seed, closed=False, grime=.12)
def shell(b, c, r, seed, M, mat=CREAM):
    """Half an egg shell with a broken edge, open towards +Z of its own frame."""
    q = PBuf(); a = np.linspace(-np.pi / 2, .10, 7); o = [(r * math.cos(t), r * 1.25 * math.sin(t)) for t in a]; o[0] = (0, o[0][1]); i = [(max(x - .0008, 0), z + .0008) for x, z in o[::-1]]; i[-1] = (0, i[-1][1]); lathe(q, o + i, (0, 0, 0), Z, 18, mat, seed, closed=False, grime=.1); q.deform(lambda V: V + np.c_[0 * V[:, :2], (V[:, 2] > -.002) * .0022 * np.sin(np.arctan2(V[:, 1], V[:, 0]) * 5 + seed % 6)]); return b.merge(q.xform(M, A(c, float)))
def whisk(b, p, d, L, seed, n=7, R=.030, side=X):
    """Wire whisk: p = end of the grip, d = towards the wires."""
    d = unit(A(d, float)); u = unit(A(side, float) - d * (A(side, float) @ d)); v = np.cross(d, u); p = A(p, float); lathe(b, [(0, 0), (.008, 0), (.011, .015), (.0085, L * .40), (.010, L * .46), (0, L * .47)], p, d, 16, OILED, seed, closed=False, along=True); band(b, .0098, L * .43, L * .47, .001, seed, p, d, 18, BRASS); t = np.linspace(0, 1, 23)
    for i in range(n): a = np.pi * i / n; e = u * math.cos(a) + v * math.sin(a); s = np.sin(np.pi * t); w = np.cos(np.pi * t) * (.22 + .78 * s ** .7) * R * 1.05; h = L * .45 + L * .55 * np.sin(np.pi * t) ** .75; tube(b, p + d * h[:, None] + e * w[:, None], .0011, STEELW, 5, key_seed(seed, i))
def plaited(b, c, L, R, seed, yaw=0., k=.30):
    """Plaited loaf: three strands of dough that thin out towards the ends."""
    q = PBuf(); t = np.linspace(0, 1, 34); w = np.sin(np.pi * np.clip(t * .94 + .03, 0, 1)) ** .5
    for i in range(3): a = t * 2 * np.pi * 1.8 + i * 2.094; P = np.stack([(t - .5) * L, R * .56 * w * np.sin(a), R * .78 + R * k * w * np.sin(2 * a)], 1); T_ = nrm_rows(np.gradient(P, axis=0)); S = nrm_rows(np.cross(Z, T_)); sweep(q, P, S, np.cross(T_, S), R * .98 * w, R * 1.05 * w, CRUST, key_seed(seed, i), 10, 2.3, .25)
    z = min(float(v[:, 2].min()) for v in q.V); return b.merge(q.xform(rot("z", yaw), A(c, float) - A([0, 0, z])))
