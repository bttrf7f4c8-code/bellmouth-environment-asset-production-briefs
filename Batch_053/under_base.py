"""Ground plant helpers of Batch_031 (tuft, rosette, stalks, flower, ivy come from trees_young / Batch_007; the rest is new)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_base import *
GP = "centre of the plant at ground level (z = 0)"
WP = "wall face is y = 0 facing -Y (Unreal: +Y); z = 0 is the ground at the wall foot"
def V_(**k): return {**dict(az=-125, eye=.75, fill=.60), **k}
FINE = leaf_shape([.05, .16, .32, .52, .72, .88], [.20, .39, .50, .46, .30, .15], .16)
WAVY = leaf_shape([.05, .14, .24, .34, .45, .56, .68, .80, .92], [.20, .40, .44, .52, .45, .47, .34, .28, .12], .18)
STRAP = leaf_shape([.08, .25, .5, .75, .92], [.32, .44, .5, .42, .20], .22)

def disc_hull(r, z0, z1, n=8): return [(r * math.cos(a), r * math.sin(a), z) for z in (z0, z1) for a in np.arange(n) * 2 * math.pi / n]
def on_(q, t): q = A(q); return np.stack([np.interp(t, np.linspace(0, 1, len(q)), q[:, j]) for j in range(3)], -1)
def ring_dirs(a, up=0.): a = np.asarray(a, float); return np.stack([np.cos(a), np.sin(a), 0 * a + up], -1)
def stem(b, q, r0, r1, seed, cell="stalk_green", seg=4, sway=(0, .8), phase=None, k=99, sp=(.07, .15)):
    f = np.random.default_rng(seed).random() if phase is None else phase; limb(b, q, np.linspace(r0, r1, len(q)), ATLAS, seed, seg=seg, cell=CELL[cell], k_sp=k, sp=sp, sway=sway, phase=f); return f

def tuft(b, seed, n, R, H, cell="grass_coast", w=.006, tilt=.5, seg=3, at=(0, 0, 0), bend=(.3, 1.3), power=.5):
    g = np.random.default_rng(seed); p, a = disc(seed, n, R, power); blades(b, p + A(at) - UP * .01, a + g.normal(0, .6, n), g.uniform(.03, tilt, n), g.uniform(*bend, n), g.uniform(.5, 1.1, n) * H, g.uniform(.7, 1.3, n) * w, CELL[cell], seed + 1, seg)

def rosette(b, seed, n, L, W, cell, tpl, tilt, bend, stem_=.0, center=(0, 0, 0), cup=0., stalkcell="stalk_green", droop=.35, jitter=.18, sizes=(.7, 1.1), shade=.25, r=.0045):
    """Leaves from one root on curved stalks, inner ones upright."""
    g = np.random.default_rng(seed); c0 = np.asarray(center, float); pos, d, u, ln = [], [], [], []
    for k in range(n):
        a = k * GOLD + g.normal(0, jitter); f = k / max(n - 1, 1); th = np.interp(f, [0, 1], tilt) + g.normal(0, .06); sz = np.interp(f, [0, 1], sizes[::-1]) * g.uniform(.85, 1.12); S = stem_ * sz; h = unit(a)
        q = arc(c0 + h * .012, a, th, bend, S, 5) if S > .02 else A([c0 + h * .01] * 2); t = th + (bend if S > .02 else 0)
        if S > .02: limb(b, q, np.linspace(r, r * .67, 5) * (W / .12) ** .5, ATLAS, key_seed(seed, k), seg=4 if W < .3 else 6, cell=CELL[stalkcell], k_sp=99, sp=(.10, .2), sway=(0, .5), phase=k / n)
        pos.append(q[-1]); d.append(h * math.sin(t + .25) + UP * math.cos(t + .25)); u.append(UP * math.sin(t + .25) - h * math.cos(t + .25)); ln.append(sz)
    ln = A(ln); leaves(b, A(pos), A(d), A(u), L * ln, W * ln, CELL[cell], tpl, droop * g.uniform(.7, 1.3, n), A(d) * .3 + UP, .35, shade * (1 - np.linspace(1, 0, n) * .6), .45, np.arange(n) / n, g.random(n), curl=cup); return A(pos), A(d), ln

def stalks(b, seed, n, R, H, cell="stalk_green", r=.0016, tilt=.25, bend=.3, at=(0, 0, 0), seg=3, m=6):
    g = np.random.default_rng(seed); p, a = disc(seed, n, R); T, D, PH = [], [], []
    for k in range(n): c = arc(p[k] + A(at), a[k] + g.normal(0, .5), g.uniform(0, tilt), g.uniform(-.1, bend), g.uniform(*H), m); f = g.random(); limb(b, c, np.linspace(r, r * .6, m), ATLAS, key_seed(seed, k), seg=seg, cell=CELL[cell], k_sp=99, sp=(.07, .15), sway=(0, .85), phase=f); T.append(c); D.append(nrm(c[-1] - c[-2])); PH.append(f)
    return T, D, PH

def frame_of(up): up = nrm(np.asarray(up, float)); x = nrm(np.cross(up, [.2, .9, .1])); return up, x, np.cross(up, x)
def flower(b, c, up, R, n, cell, seed, eye=.25, tpl=LEAF8, cup=.45, phase=0., wide=.75, droop=.3, sway=.85, eyecell="flower_eye"):
    """Simple open flower: n petals round an ochre eye."""
    g = np.random.default_rng(seed); up, x, y = frame_of(up); a = np.arange(n) * 2 * np.pi / n + g.uniform(0, 6); o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; leaves(b, c + o * R * .10, nrm(o + up * cup), nrm(up - o * cup), R * g.uniform(.9, 1.08, n), R * wide, CELL[cell], tpl, droop, up, .4, .02, sway, phase, np.full(n, g.random()))
    if eye: ball(b, c + up * R * .10, R * eye, eyecell, seed, 1, .6, 0, phase, sway)
def bell(b, c, up, L, n, cell, seed, phase=0., open_=.5):
    """Hanging bell: n petals side by side round the axis `up` (points down)."""
    up, x, y = frame_of(up); a = np.arange(n) * 2 * np.pi / n; o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; leaves(b, c + o * L * .10, nrm(up + o * open_), nrm(o - up * open_), L, L * .78, CELL[cell], LEAF8, -.25, o, .4, .05, .9, phase, curl=.18); ball(b, c - up * L * .02, L * .17, "stalk_red", seed, 1, 1., 0, phase, .9)
def umbel(b, c, d, R, m, seed, phase=0., rise=.045, cell="petal_cream", n=5, L=.0085, sway=.85, tpl=LEAF4, sr=.0009):
    """Flat flower head: m rays from one point, n small petals on each."""
    g = np.random.default_rng(seed); d, x, y = frame_of(d); a = np.arange(m) * GOLD; q = np.sqrt((np.arange(m) + .5) / m); o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; e = c + d * (rise - rise * .31 * q[:, None] ** 2) + o * (q * R)[:, None]; spikes(b, np.repeat(A(c)[None], m, 0), e, sr, CELL["stalk_green"], .15, sway, phase, seed)
    an = np.arange(n) * 2 * np.pi / n; oo = x * np.cos(an)[:, None] + y * np.sin(an)[:, None]; leaves(b, np.repeat(e, n, 0) + np.tile(oo, (m, 1)) * L * .18, np.tile(oo, (m, 1)) + d * .3, d, L, L * .88, CELL[cell], tpl, .2, d, .5, .02, min(1., sway + .03), phase, np.repeat(g.random(m), n)); return e
def spire(b, c, t0, m, w, cell, seed, phase=0., open_=.55, L=1.35, W=.95, taper=.5):
    """Flowers up a stem c from t0 to the tip."""
    g = np.random.default_rng(seed); t = np.linspace(t0, 1., m); q = on_(c, t); a = np.arange(m) * GOLD; o = ring_dirs(a); s = w * (1.02 - (t - t0) / (1 - t0)) ** taper + w * .2; leaves(b, q + o * .002, nrm(o + UP * open_), nrm(UP * .8 - o * .3), s * L, s * W, CELL[cell], LEAF4, .25, o + UP * .4, .5, .08, .85, phase, g.random(m))
def seedspike(b, c, t0, m, seed, phase=0., r=.026, cell="seedhead", s=.0115):
    g = np.random.default_rng(seed); t = t0 + (1 - t0) * g.random(m) ** .85; p = on_(c, t); o = ring_dirs(g.uniform(0, 6.28, m)); q = .004 + r * (1 - t) ** .5 * g.random(m); leaves(b, p + o * q[:, None], nrm(o + UP * g.uniform(-.7, .4, m)[:, None]), nrm(UP + o * .3), s, s * .83, CELL[cell], LEAF4, .1, o, .4, .2, .6 + .3 * t, phase, g.random(m))

def ivy_leaves(b, seed, p, out, g, size=(.045, .085), phase=0., hang=.8, off=(.012, .035), cells=("ivy", "shrub"), sway=.4):
    n = len(p); out = np.broadcast_to(out, (n, 3)); s = np.cross(out, UP); lat = g.normal(0, .8, n)[:, None]; d = nrm(-UP * hang + s * lat + out * .35); L = g.uniform(*size, n); base = p + out * g.uniform(*off, n)[:, None] + g.normal(0, .02, (n, 3)) * (1 - np.abs(out)); spikes(b, p, base, .0011, CELL["stalk_green"], .3, .1, phase, seed); leaves(b, base, d, out + UP * .45 + g.normal(0, .22, (n, 3)), L, L * .92, np.where(g.random(n) < .9, CELL[cells[0]], CELL[cells[1]]), LEAF_IVY, .15, out + UP * .3, .4, .15, sway, phase, g.random(n))

def frond(b, root, a, tilt, bend, L, wmax, seed, m=20, cell="fern", stalk="stalk_green", phase=0., fall=1.5, r=.0045, t0=.17, droop=.22, shade=.45, tpl=PINNA, pw=.62):
    """Feathered fern leaf."""
    g = np.random.default_rng(seed); q = arc(root, a, tilt, bend, L, 14, fall); stem(b, q, r, r * .25, seed, stalk, 3, (0, .8), phase, 99, (.07, .12)); t = np.linspace(t0, .985, m); p = on_(q, t); T = nrm(np.gradient(p, axis=0)); S = A([-math.sin(a), math.cos(a), 0]); N = nrm(np.cross(T, np.broadcast_to(S, T.shape))); N = N * np.sign(N[:, 2:] + 1e-9) if abs(tilt + bend) < 2.2 else N * np.sign(N[0, 2] + 1e-9); w = wmax * np.sin(np.clip((t - t0 + .07) / (1.02 - t0 + .04), 0, 1) ** pw * np.pi) ** .9 + wmax * .06
    for sg in (-1, 1): leaves(b, p, nrm(S * sg + T * (.28 + .5 * t[:, None]) - N * .10), N, w * g.uniform(.92, 1.08, m), np.clip(w * .27, wmax * .05, wmax * .22), CELL[cell], tpl, droop, N * .4 + UP, .4, np.clip(shade - .5 * t, .03, 1), .2 + .55 * t, phase, g.random(m))
    return q
def crozier(b, a, L, seed, R=.034, root=(0, 0, 0), r=.005):
    """Young rolled fern leaf."""
    t = np.linspace(0, 1, 24); s = np.clip((t - .45) / .55, 0, 1); th = 4.4 * np.pi * s; h = unit(a); rr = R * (1 - .78 * s); c = A(root) + h * (R - rr * np.cos(th) * np.where(s > 0, 1, 1))[:, None] * np.where(s > 0, 1., 0.)[:, None] + UP * (np.minimum(t / .45, 1) * L + np.where(s > 0, rr * np.sin(th), 0))[:, None]; limb(b, c, np.linspace(r, r * .55, 24), ATLAS, seed, seg=5, cell=CELL["fern"], k_sp=3, sp=(.008, .06), sway=(0, .3))

def pad_leaf(b, c, up, fwd, R, seed, cell="shade", lobes=7, notch=.35, cup=.18, phase=0., nr=5, na=42, lob=.16, sway=.5, ribs=.02):
    """Big round lobed leaf held at the notch: a real curved surface instead of a card."""
    g = np.random.default_rng(seed); up = nrm(np.asarray(up, float)); f = nrm(np.asarray(fwd, float) - up * np.dot(fwd, up)); s = np.cross(up, f); a = np.linspace(-np.pi + .06, np.pi - .06, na); q = np.linspace(0, 1, nr + 1)[1:]; AA, Q = np.meshgrid(a, q, indexing="ij"); rim = (1 - lob * (.5 - .5 * np.cos(AA * lobes + np.pi * (lobes % 2 == 0) + np.pi)) ** 1.6) * (1 - notch * np.exp(-((np.pi - np.abs(AA)) / .38) ** 2)) * (1 + .03 * np.sin(AA * lobes * 4 + g.uniform(0, 6))); x = np.cos(AA) * Q * rim * R + .0; y = np.sin(AA) * Q * rim * R
    h = cup * R * (Q ** 1.6) - .10 * R * Q ** 3 * (1 + .6 * np.cos(AA)) + ribs * R * np.cos(AA * lobes) * Q ** 1.2 + .03 * R * np.sin(AA * 3 + g.uniform(0, 6)) * Q ** 2; P = A(c) + f * x[..., None] + s * y[..., None] + up * h[..., None]; V = np.vstack([A(c)[None], P.reshape(-1, 3)]); I = 1 + np.arange(na * nr).reshape(na, nr)
    F = [(0, I[i, 0], I[i + 1, 0]) for i in range(na - 1)] + [t for i in range(na - 1) for j in range(nr - 1) for t in ((I[i, j], I[i, j + 1], I[i + 1, j + 1]), (I[i, j], I[i + 1, j + 1], I[i + 1, j]))]; F = A(F); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V); [np.add.at(N, F[:, k], fn) for k in range(3)]; N = nrm(nrm(N) * .75 + UP * .25)
    tt = np.r_[.42, np.clip(.42 + .5 * (x / R).ravel(), .02, .98)]; ss = np.r_[0, np.clip(.47 * (y / R).ravel(), -.48, .48)]; b.add(V, F, cell_uv(CELL[cell], tt, ss)[F], np.stack([0 * tt, 0 * tt, np.r_[.35, (.22 * (1 - Q)).ravel()], 0 * tt + g.random()], 1), ATLAS, n=N, w=np.stack([sway + .2 * np.r_[0, Q.ravel()], 0 * tt + phase], 1)); return P

def surf_sheet(b, X_, Y_, Z_, mat, uvs=2.2, col=(.05, .9, .3, .5), flip=False):
    """Height field given as three grids."""
    V = np.stack([X_, Y_, Z_], -1).reshape(-1, 3); n, m = X_.shape; I = np.arange(n * m).reshape(n, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F = F[:, ::-1] if flip else F; b.add(V, F, V[F][:, :, :2] * uvs, np.broadcast_to(A(col), (len(V), 4)) if np.ndim(col) == 1 else col, mat)
def polar_patch(b, fz, R, seed, mat, na=48, nr=16, uvs=2.2, col=None, squash=1., wob=.12, dive=.10):
    """Round patch with an irregular rim that dives below the ground."""
    g = np.random.default_rng(seed); a = np.arange(na) * 2 * np.pi / na; q = np.linspace(0, 1, nr + 1)[1:]; AA, Q = np.meshgrid(a, q, indexing="ij"); p = g.uniform(0, 6, 4); rim = 1 + wob * np.sin(2 * AA + p[0]) + wob * .6 * np.sin(5 * AA + p[1]) + wob * .35 * np.sin(9 * AA + p[2]); x, y = np.cos(AA) * Q * rim * R, np.sin(AA) * Q * rim * R * squash; z = fz(x, y, Q) - dive * sstep(.86, 1., Q); V = np.vstack([[[0, 0, float(np.ravel(fz(np.zeros((1, 1)), np.zeros((1, 1)), np.zeros((1, 1))))[0])]], np.stack([x, y, z], -1).reshape(-1, 3)]); I = 1 + np.arange(na * nr).reshape(na, nr); J = np.roll(I, -1, 0)
    F = np.vstack([np.stack([0 * I[:, 0], I[:, 0], J[:, 0], 0 * I[:, 0] - 1], 1), np.stack([I[:, :-1], I[:, 1:], J[:, 1:], J[:, :-1]], -1).reshape(-1, 4)]); K = np.broadcast_to(A(col or (.05, .9, .3, .5)), (len(V), 4)); b.add(V, F, V[np.where(F >= 0, F, 0)][:, :, :2] * uvs, K, mat); return V, rim
def moss_ball(b, c, r, h, seed, R_=None, stalk=True, sub=None):
    V, F = C._ico(sub or (4 if r > .1 else 3)); g = np.random.default_rng(seed); N = V.copy(); keep = (V[F][:, :, 2] > -.25).any(1); F = F[keep]; u, inv = np.unique(F, return_inverse=True); V, N, F = V[u], N[u], inv.reshape(-1, 3); P = V * [r, r * g.uniform(.85, 1.1), h]; P *= (1 + .16 * noise3(N * 1.6 + (seed % 97), 3) + .05 * noise3(N * 9 + seed % 89, 4))[:, None]; P = P @ rot("z", g.uniform(0, 6)).T + A(c); b.add(P, F, P[F][:, :, :2] * 2.2 + (seed % 13) * .37, np.stack([0 * N[:, 0] + .05, 0 * N[:, 0] + .9, np.clip(.75 - .9 * N[:, 2], 0, 1), np.full(len(N), g.random())], 1), MOSS)
    if stalk: m = int(60 * r / .1); a, q = g.uniform(0, 6.283, m), np.sqrt(g.random(m)) * .72; p = A(c) + np.stack([np.cos(a) * q * r, np.sin(a) * q * r, h * np.sqrt(1 - q ** 2) * .97], 1); spores(b, p, seed)
def spores(b, p, seed, H=(.018, .034)):
    g = np.random.default_rng(seed); m = len(p); e = p + np.stack([g.normal(0, .006, m), g.normal(0, .006, m), g.uniform(*H, m)], 1); spikes(b, p, e, .0007, CELL["moss_stalk"], .1, .1, 0., seed % 999); leaves(b, e, nrm(UP + g.normal(0, .5, (m, 3))), [0, 1, .2], .0055, .003, CELL["seedhead"], LEAF4, 0, shade=.1, sway=.1)
def lichen(b, place, r, seed, cell, rings=1):
    """Raised lichen rosette. place(x, y, h) maps patch coordinates and height to the surface."""
    g = np.random.default_rng(seed); m = int(np.clip(r * 430, 18, 46)); a = np.arange(m) * 2 * np.pi / m; f = g.uniform(0, 6.283, 4); nl = int(g.integers(5, 9)) + int(r * 40); lob = 1 + .15 * np.sin(2 * a + f[0]) + .10 * np.sin(3 * a + f[1]) + .06 * np.sin(5 * a + f[2]) + .13 * (np.abs(np.sin(nl * a / 2 + f[3])) ** .6 - .6); Rr = [.45, .88, 1.02]; k_ = min(1., .35 + r * 9); hh = [.0022 * k_, .0030 * k_, -.003]; P = [place(A([0.]), A([0.]), A([.0012]))]
    for q_, h in zip(Rr, hh): P.append(place(np.cos(a) * r * q_ * lob, np.sin(a) * r * q_ * lob, h + g.normal(0, .0003, m)))
    P = np.concatenate(P); xy = np.concatenate([[[0, 0]]] + [np.stack([np.cos(a) * q_ * lob, np.sin(a) * q_ * lob], 1) for q_ in Rr]); I = 1 + np.arange(3 * m).reshape(3, m); J = np.roll(I, -1, 1); F = np.vstack([np.stack([0 * I[0], I[0], J[0]], 1)] + [np.stack([I[c], I[c + 1], J[c + 1]], 1) for c in (0, 1)] + [np.stack([I[c], J[c + 1], J[c]], 1) for c in (0, 1)]); b.add(P, F, cell_uv(CELL[cell], np.clip(.5 + xy[:, 1] * .42, 0, 1), np.clip(xy[:, 0] * .42, -.5, .5))[F], [0, 0, .15, g.random()], ATLAS)

def twig(b, seed, c, a, L, r, z=0., up=0., mat=BARK_OAK, side=1.):
    g = np.random.default_rng(seed); h = nrm(unit(a) + UP * up); s = nrm(np.cross(UP, h)); c = np.asarray(c, float); q = path(seed, [c, c + h * L * .35 + s * g.normal(0, .04) * L, c + h * L * .7 + s * g.normal(0, .08) * L, c + h * L + s * g.normal(0, .12) * L], .03 * L, 9); rr = np.linspace(r, r * .35, 9)
    if not up: q[:, 2] = z + rr * .9 + g.uniform(0, .02) * np.sin(np.linspace(0, np.pi, 9))
    limb(b, q, rr, mat, seed, rough=.12, k_sp=5, sp=(.03, .15), tip="dead_tan", base_cap=True, moss=.2, seg=8 if r > .018 else 6 if r > .008 else 5); E = []
    for k in range(int(L / .13 * side)): x = g.integers(2, 8); sg = 1 if k % 2 else -1; l = L * g.uniform(.12, .34); v = nrm(h * .8 + s * sg * .75 + UP * g.uniform(0, .25)); limb(b, [q[x], q[x] + v * l * .5, q[x] + v * l], [rr[x] * .6, rr[x] * .4, rr[x] * .15], mat, key_seed(seed, k), k_sp=8, sp=(.05, .15)); E.append((q[x] + v * l * .3, v, l))
    return q, E
def cone(b, c, d, L, seed):
    """Conifer cone: scales in spirals round a core."""
    g = np.random.default_rng(seed); d, x, y = frame_of(d); m = 46; t = (np.arange(m) + .5) / m; a = np.arange(m) * GOLD; o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; w = L * .21 * np.sin(np.pi * np.clip(.12 + .86 * t, 0, 1)) ** .6; limb(b, [A(c), A(c) + d * L * .5, A(c) + d * L * .97], [L * .10, L * .15, L * .02], ATLAS, seed, seg=6, cell=CELL["dead_brown"], k_sp=9, sp=(.02, .1)); leaves(b, A(c) + d * (t * L)[:, None] + o * (w * .45)[:, None], nrm(o + d * .55), nrm(d - o * .4), w * .95, L * .17, CELL["seedhead"], LEAF4, .1, o, .4, .15, 0., 0., g.random(m))

# --- added for Batch_053 -------------------------------------------------------------------------------------------------
WIND = X                                                                                    # the wind blows towards +X, as in Batch_052
def leafrow(b, q, t, seed, L, W, cell, tpl=LEAF8, lift=.5, droop=.2, sway=.5, phase=0., fwd=.45, two=True, shade=.15, out=None, curl=.05, stalk=0., rnd=.18):
    """Leaves in pairs or alternating along the line q at the stations t."""
    g = np.random.default_rng(seed); p = on_(q, t); T = nrm(on_(q, np.clip(t + .02, 0, 1)) - on_(q, np.clip(t - .02, 0, 1))); o = np.broadcast_to(UP if out is None else out, T.shape); S = nrm(np.cross(o, T)); n = len(t); L, W = np.broadcast_to(L, (n,)), np.broadcast_to(W, (n,))
    for sg in ((-1, 1) if two else (0,)):
        s = np.where(np.arange(n) % 2, 1., -1.) if sg == 0 else np.full(n, float(sg)); d = nrm(S * s[:, None] + T * fwd + o * lift * .5 + g.normal(0, rnd, (n, 3))); r = p + d * stalk
        if stalk: spikes(b, p, r, .0009, CELL["stalk_green"], .2, sway * t, phase, seed)
        leaves(b, r, d, o + g.normal(0, rnd, (n, 3)), L * g.uniform(.85, 1.12, n), W * g.uniform(.85, 1.12, n), CELL[cell] if isinstance(cell, str) else g.choice([CELL[c] for c in cell], n), tpl, droop * g.uniform(.6, 1.4, n), o, .35, shade, sway * t, phase, g.random(n), curl=curl)
def hang(seed, p0, L, out=(0, -1., 0), bulge=.03, wob=.02, n=10, drift=(0, 0, 0)):
    """Line that comes over an edge at p0 and hangs down L metres."""
    g = np.random.default_rng(seed); p0, o = A(p0, float), A(out, float); s = nrm(np.cross(o, UP)); return path(seed, [p0 - o * .10 - UP * .015, p0 + UP * .012, p0 + o * bulge - UP * .05, p0 + o * bulge * .8 + s * g.normal(0, wob) + A(drift, float) * .4 - UP * L * .55, p0 + o * bulge * .6 + s * g.normal(0, wob * 1.6) + A(drift, float) - UP * L], wob * .5, n)
def shell(b, seed, c, r, hz, mat, moss=.5, wet=0., sub=4, cut=-.30, rough=.16, f=1.6, uv=1.1, col=None):
    """Open half stone or mound: an ellipsoid with a noisy surface, open underneath. Returns surf(d) for placing things on it."""
    R = A([r[0], r[1], hz], float); c = A(c, float); s_ = seed % 97
    def surf(d): d = nrm(np.asarray(d, float)); q = d.reshape(-1, 3); k = 1 + rough * noise3(q * f + s_, 3) + rough * .35 * noise3(q * f * 3.3 + s_, 4) + rough * .08 * noise3(q * f * 11 + s_, 5); return c + d * R * k.reshape(d.shape[:-1])[..., None]
    V, F = C._ico(sub); keep = (V[F][:, :, 2] > cut).any(1); F = F[keep]; u, inv = np.unique(F, return_inverse=True); N, F = V[u], inv.reshape(-1, 3); P = surf(N); t = np.arccos(np.clip(N[:, 2], -1, 1)) * R.mean() / uv; ph = np.arctan2(N[:, 1], N[:, 0]); U = np.stack([t * np.cos(ph), t * np.sin(ph)], 1)[F] + s_ * .137   # flattened from the top: no texture seams
    K = np.stack([0 * N[:, 0] + wet, np.clip(moss * (.4 + .9 * N[:, 2]) * (.7 + noise3(P * 4, 3)), 0, 1), np.clip(.6 - .4 * N[:, 2], .1, .9), 0 * N[:, 0] + (s_ / 97)], 1) if col is None else col; b.add(P, F, U, K, mat); return surf
def normal_at(surf, d, e=.02): d = nrm(np.asarray(d, float)); x = nrm(np.cross(d, [.13, .21, 1.])); y = np.cross(d, x); p = surf(d[None])[0]; n = nrm(np.cross(surf((d + x * e)[None])[0] - p, surf((d + y * e)[None])[0] - p)); return p, n * np.sign(n @ d)
def floor_at(b, z=-.02): b.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], z)])
def capsule(b, c, d, r, L, seed, phase=0., cell="seedhead", rim=True):
    """Dry seed urn with a crown."""
    d, x, y = frame_of(d); c = A(c, float); limb(b, [c, c + d * L * .25, c + d * L * .6, c + d * L * .92, c + d * L], [r * .35, r * .9, r, r * .72, r * .80], ATLAS, seed, seg=7, cell=CELL[cell], k_sp=4, sp=(.003, .02), sway=(.7, .75), phase=phase, tip="dark_core")
    if rim: a = np.arange(7) * 2 * np.pi / 7; o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; leaves(b, c + d * L + o * r * .6, nrm(o + d * .5), d, r * .8, r * .7, CELL["dead_tan"], LEAF4, .2, d, .4, .1, .75, phase)
