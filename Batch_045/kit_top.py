"""ORRA-0027 to 0034: ridge strip, rainwater goods, truss, lantern, chimney, cowl."""
from kit_eaves import *

def extr(b, path, prof, mat, seed=0, grime=.4, wet=0., moss=0., caps=True, shade=None):
    """Closed profile (right-hand side, up) swept along a horizontal polyline with mitred corners."""
    P = np.asarray(path, float); Q = np.asarray(prof, float); Q = Q if poly_area(Q) > 0 else Q[::-1]; n, m = len(P), len(Q); d = np.diff(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; rt = np.stack([d[:, 1], -d[:, 0], 0 * d[:, 0]], 1); S = np.empty((n, 3)); S[0], S[-1] = rt[0], rt[-1]
    for i in range(1, n - 1): v = rt[i - 1] + rt[i]; S[i] = v / (v @ rt[i])
    V = np.concatenate([P[i] + Q[:, :1] * S[i] + Q[:, 1:] * (0, 0, 1.) for i in range(n)]); s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=1))]; a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; T = TILE_M[mat]; r = np.random.default_rng(seed); o = r.random(2); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")]; j1 = (j + 1) % m
    F = np.stack([i * m + j, i * m + j1, (i + 1) * m + j1, (i + 1) * m + j], 1); F = F[:, ::-1]; U = np.stack([np.c_[a[i + 1], s[j]], np.c_[a[i + 1], s[j + 1]], np.c_[a[i], s[j + 1]], np.c_[a[i], s[j]]], 1) / T + o; col_ = np.stack([np.full(n * m, wet), np.full(n * m, moss), np.clip(grime * (.5 + noise3(V * 6 + 3.3, seed % 97)), 0, 1), np.full(n * m, r.random() if shade is None else shade)], 1); b.add(V, F, U, col_, mat)
    if caps:                                               # both ends closed: the profile is hollow and concave, so it is cut into triangles
        from mathutils.geometry import tessellate_polygon
        from mathutils import Vector
        t = np.array([w for w in tessellate_polygon([[Vector((*q, 0)) for q in Q]])]); e = Q[t]; k = (e[:, 1, 0] - e[:, 0, 0]) * (e[:, 2, 1] - e[:, 0, 1]) - (e[:, 1, 1] - e[:, 0, 1]) * (e[:, 2, 0] - e[:, 0, 0]); t[k < 0] = t[k < 0][:, ::-1]; t = t[np.abs(k) > 1e-10]; uc = Q / T + o
        for q, w, c in ((t, V[:m], col_[:m]), (t[:, ::-1], V[-m:], col_[-m:])): b.add(w, q, uc[q], c, mat)
    return V[:m], V[-m:]

def ringplate(b, fr, outer, inner, t, mat, seed=0, grime=.5, moss=0.):
    """Flat plate with one hole; both loops need the same number of points, counter-clockwise, starting at the same side."""
    O, R = fr; A, B_ = np.asarray(outer, float), np.asarray(inner, float); n = len(A); i = np.arange(n); j = (i + 1) % n; T = TILE_M[mat]; o = np.random.default_rng(seed).random(3); V = np.vstack([np.c_[A, 0 * i], np.c_[B_, 0 * i], np.c_[A, 0 * i - t], np.c_[B_, 0 * i - t]]); uv = V[:, :2] / T + o[:2]; C = [0, moss, grime, o[2]]
    f = np.stack([i, j, j + n, i + n], 1); g = np.stack([i + 2 * n, i + 3 * n, j + 3 * n, j + 2 * n], 1); W = V @ R.T + O; b.add(W, np.vstack([f, g]), uv[np.vstack([f, g])], C, mat)
    for X, off, rv in ((A, 0, False), (B_, n, True)): s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(X, -1, 0) - X, axis=1))]; h = np.stack([i + off, i + off + 2 * n, j + off + 2 * n, j + off], 1); u = np.stack([np.c_[s[i], 0 * i], np.c_[s[i], 0 * i + t], np.c_[s[i + 1], 0 * i + t], np.c_[s[i + 1], 0 * i]], 1) / T + o[:2]; h, u = (h[:, ::-1], u[:, ::-1]) if rv else (h, u); b.add(W, h, u, C, mat)
    return b
circ = lambda c, r, n=20, a0=0.: np.stack([c[0] + r * np.cos(a0 + np.arange(n) * 2 * np.pi / n), c[1] + r * np.sin(a0 + np.arange(n) * 2 * np.pi / n)], 1)

# ---------------------------------------------------------------- 0028 / 0029 / 0030 rainwater goods
GR = .065
def gprof(r=GR, t=.0045, bead=True):
    a = np.linspace(math.pi, 2 * math.pi, 9); out = [(r * math.cos(q), r * math.sin(q)) for q in a]; inn = [((r - t) * math.cos(q), (r - t) * math.sin(q)) for q in a][::-1]
    if bead: out = out[:-1] + [(r, -.006), (r + .012, -.004), (r + .015, .006), (r + .007, .015), (r - .004, .010)]; inn = inn[1:]
    return np.array(out + inn)
def gbracket(b, p, d, seed, w=.024):
    """Forged bracket under the gutter with a tail nailed to the fascia behind it. d = running direction, outside on its right."""
    p, d = np.asarray(p, float), unit(d); rt = np.array([d[1], -d[0], 0.]); a = np.linspace(math.pi, 2 * math.pi + .25, 9); q = GR + .0045; pts = np.array([p + rt * q * math.cos(t) + (0, 0, q * math.sin(t)) for t in a]); sweep(b, pts, w, .005, d, IRON, seed, .7); back = p - rt * q; sweep(b, [back + (0, 0, -.105), back + (0, 0, -.02), back + (0, 0, .018)], w, .005, d, IRON, seed + 1, .7); [nail(b, back + (0, 0, z) + rt * .002, rt, .006, seed + k) for k, z in enumerate((-.085, -.060))]
def gcollar(b, p0, p1, seed): extr(b, [p0, p1], gprof(GR + .005, .006), COPPER_DARK, seed, .75, shade=.2)
GPTS = lambda L_: [("gutter_start", (0, 0, 0), (-1, 0, 0)), ("gutter_end", (L_, 0, 0), (1, 0, 0))]

DPY, DPR, DPJ = -.075, .038, 1.5                           # pipe axis in front of the wall, radius, height of the joint above the floor line
def clamp(b, z, seed, y=DPY, r=DPR, mat=IRON):
    ring(b, (0, y, z), r + .004, .0055, (0, 0, 1), mat, seed, 12, 5); [sweep(b, [(s * .05, y + .010, z), (s * .05, -.0, z)], .022, .006, (0, 0, 1), mat, seed + 1, .7) for s in (-1, 1)]; [rod(b, (s * (r + .001), y + .008, z), (s * .066, y + .008, z), .006, mat, seed + 3, 6) for s in (-1, 1)]; [bx(b, FR, s * .058 - .018, s * .058 + .018, z - .035, z + .035, -.002, .005, mat, seed + 4, r=.002, grime=.8) for s in (-1, 1)]

