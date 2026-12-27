"""Water, growth, salt, wear and repair for the surfaces of Batch_064, and the layouts that several of them share. Everything is computed with numpy; no photos, scans or outside images.
Rows of an image run DOWN the wall. Lengths in metres, heights in millimetres, masks 0..1."""
from surface_tools import *

def grow(n, s, M, f=16, soft=.55): """Growth that follows the mask M in soft uneven patches."""; return np.clip((M * 1.25 - .10) * (1 + 1.5 * fbm(n, f, f, 5, s)) + soft * .5 * fbm(n, f * 4, f * 4, 3, s + 1) * (M > .02), 0, 1)
def pores(n, s, k=1.): """Uneven pores and small shell hollows in stone, 0..1."""; return np.clip(sstep(.30, .52, warp(fbm(n, 80, 95, 3, s), fbm(n, 20, 20, 3, s + 1) * .006, 0 * grid(n)[0])) * sstep(-.10, .28, fbm(n, 7, 7, 4, s + 2)) * k, 0, 1)
def bands(n, s, k=1.): """Five noise bands from broad to fine."""; return tuple(fbm(n, max(2, int(f * k)), max(2, int(f * k)), o, s + i) for i, (f, o) in enumerate(((3, 5), (6, 5), (15, 5), (62, 4), (230, 2))))
def runs(src, steps, step, grow=1.3, s0=2., seed=77):
    """Run-off: the mask is drawn down the wall row by row, every column to its own length (about steps * step pixels), a little wider and paler on the way. Wraps round the tile."""
    n = src.shape[0]; rate = 1. / (steps * step) * (.65 + 1.9 * np.clip(fbm(n, 46, 2, 4, seed)[0] + .5, .02, 1)); s = np.zeros(n, np.float32); out = np.zeros_like(src); q = blur(src, s0 * .5)
    for _ in range(2):
        for y in range(n): s = .97 * s + .015 * (np.roll(s, 1) + np.roll(s, -1)); s = np.maximum(s - rate, q[y]); out[y] = s
    return np.clip(out, 0, 1)
def wetten(rgb, W, dark=.60, sat=1.20): """Water in the pores: wet stone, earth or wood sends back about half the light of the dry surface."""; dark = .42 + .55 * dark; g = rgb.mean(-1, keepdims=True); d = np.clip(g + (rgb - g) * sat, 0, 1) * dark; return mix(rgb, d, np.clip(W, 0, 1))
def tint(rgb, c, t): return mix(rgb, rgb * col(*c), np.clip(t, 0, 1))
def over(rgb, stops, t, m): return mix(rgb, ramp(np.clip(t, 0, 1), stops), np.clip(m, 0, 1))
def pool(H, lvl, soft=.5): """Fills everything below lvl with still water: new height and mask."""; return np.maximum(H, lvl), sstep(lvl + soft, lvl - soft, H)
def beads(n, count, seed, rmin, rmax, keep=None):
    """Drops that sit on a sealed surface: height 0..1 and the mask of the wetted spots."""
    it = [d for d in drops(n, count, seed, rmin, rmax, 3.) if keep is None or keep[int(d[1]) % n, int(d[0]) % n] > d[3]]
    return stamp(n, it, lambda x, y, i: np.sqrt(np.clip(1 - (x / i[2]) ** 2 * (1 + .3 * i[4]) - (y / i[2]) ** 2 * (1 - .25 * i[4]) - .12 * (y / i[2]) * i[5], 0, 1)) * min(1., .35 + i[2] / rmax))
def trails(n, count, seed, length, w):
    """Tracks of running drops: thin film lines that wander down and end in a fat drop. Returns film and drop height."""
    g = np.random.default_rng(seed); M = np.zeros((n, n), np.float32); B = M.copy()
    for _ in range(count):
        x, y0, L = g.uniform(0, n), g.uniform(0, n), g.uniform(*length) * n; m = max(8, int(L / 1.5)); t = np.linspace(0, 1, m); px = x + np.cumsum(g.normal(0, .35, m)) + 3 * np.sin(t * g.uniform(3, 9) + g.uniform(0, 6)); ww = w * g.uniform(.6, 1.2); k = int(ww) + 2; o = np.arange(-k, k + 1)
        for i in range(m): yy = int(y0 + t[i] * L) % n; a = sstep(ww * (.35 + .5 * t[i]) + .6, ww * (.35 + .5 * t[i]) - .6, np.abs(np.floor(px[i]) + o + .5 - px[i])) * (.35 + .65 * t[i]); ix = (int(px[i]) + o) % n; M[yy, ix] = np.maximum(M[yy, ix], a)
        R = ww * 1.25; k = int(R * 2) + 2; o = np.arange(-k, k + 1); cy = y0 + L; ix = np.ix_((int(cy) + o) % n, (int(px[-1]) + o) % n); d = np.hypot((o / R)[None], np.where(o < 0, o / (R * 1.7), o / R)[:, None]); B[ix] = np.maximum(B[ix], np.sqrt(np.clip(1 - d ** 2, 0, 1)))
    return M, B
def lichens(n, count, seed, rmin, rmax, keep=None):
    """Lichen rosettes with lobed rims. Returns mask, distance 0 middle .. 1 rim, random value."""
    it = [d for d in drops(n, count, seed, rmin, rmax, 2.2) if keep is None or keep[int(d[1]) % n, int(d[0]) % n] > d[3]]; M = np.zeros((n, n), np.float32); E = M + 1; I = M.copy(); nz = fbm(n, 60, 60, 4, seed + 1)
    for d in sorted(it, key=lambda q: -q[2]):
        k = int(d[2] * 1.3) + 2; o = np.arange(-k, k + 1); ix = np.ix_((int(d[1]) + o) % n, (int(d[0]) + o) % n); x, y = o[None, :], o[:, None]; t = np.arctan2(y, x); r = np.hypot(x, y) / d[2] * (1 + .09 * np.sin(2 * t + 6 * d[3]) + .06 * np.sin((3 + int(4 * d[4])) * t + 6 * d[4]) + .04 * np.sin((9 + int(9 * d[5])) * t + 6 * d[5])) + .75 * nz[ix]; m = sstep(1., .86, r); up = m > .5; M[ix] = np.maximum(M[ix], m); E[ix] = np.where(up, np.clip(r, 0, 1), E[ix]); I[ix] = np.where(up, d[3], I[ix])
    return M, E, I
def moss_pads(n, count, seed, rmin, rmax, keep=None):
    """Cushions of moss: height 0..1 with a stubbly skin, mask."""
    it = [d for d in drops(n, count, seed, rmin, rmax, 1.6) if keep is None or keep[int(d[1]) % n, int(d[0]) % n] > d[3]]; nz, nf = fbm(n, 40, 40, 4, seed + 1), fbm(n, 200, 200, 2, seed + 2)
    h = stamp(n, it, lambda x, y, i: np.sqrt(np.clip(1 - (np.hypot(x, y * (1 + .4 * i[4])) / i[2]) ** 2, 0, 1)) * (.5 + .5 * i[2] / rmax)); h = np.clip(h + (nz * .9 + nf * .45) * (h > 0), 0, 1.2); return h, sstep(.10, .22, h)
MOSS_ = [(0, (.050, .062, .026)), (.35, (.105, .132, .050)), (.7, (.185, .215, .085)), (1, (.300, .320, .150))]
ALGAE = [(0, (.085, .105, .055)), (.5, (.165, .195, .100)), (1, (.270, .300, .175))]
SALT = [(0, (.62, .60, .55)), (1, (.82, .81, .77))]
RUSTC = [(0, (.130, .062, .036)), (.4, (.270, .132, .070)), (.75, (.400, .215, .110)), (1, (.500, .305, .165))]
VERDI = [(0, (.140, .230, .200)), (.5, (.235, .345, .300)), (1, (.385, .485, .425))]
BROWNCU = [(0, (.105, .064, .046)), (.5, (.225, .132, .088)), (1, (.400, .235, .152))]
STONE_ = [(0, (.330, .302, .260)), (.35, (.450, .416, .356)), (.7, (.556, .518, .445)), (1, (.640, .606, .532))]
WOODG = [(0, (.170, .155, .137)), (.4, (.325, .306, .278)), (.75, (.450, .432, .398)), (1, (.556, .540, .505))]
CLAYR = [(0, (.215, .110, .075)), (.35, (.345, .180, .118)), (.7, (.470, .262, .170)), (1, (.580, .360, .245))]

def stripes(n, size, w0, w1, seed, vertical=True):
    """Boards across the tile. Returns board number, random per board, distance to the joint (m), -1..1 across, edges (m)."""
    X, Y = grid(n); x = (X if vertical else Y) * size; g = np.random.default_rng(seed); w = np.array(split_len(size, w0, w1, g)); e = np.r_[0, np.cumsum(w)]; e *= size / e[-1]; c = np.clip(np.searchsorted(e, x, "right") - 1, 0, len(w) - 1); return c, g.random(len(w)).astype(np.float32)[c], np.minimum(x - e[c], e[c + 1] - x), (x - e[c]) / (e[c + 1] - e[c]) * 2 - 1, e
def timber(n, seed, c, I, vertical=True, fx=90, along=3, knots=0, e=None, size=1.):
    """Grain that follows the boards, with knots that bend it. Returns grain, fine grain, knot 0..1, drying cracks."""
    X, Y = grid(n); g = np.random.default_rng(seed); kn = []
    for i in range(knots): b = g.integers(0, len(e) - 1); a = (e[b] + (e[b + 1] - e[b]) * g.uniform(.3, .7)) / size * n; q = g.uniform(0, n); kn.append((a, q) if vertical else (q, a))
    r = .010 / size * n; K = stamp(n, [(x, y, r * 4, r * g.uniform(.7, 1.4)) for x, y in kn], lambda x, y, i: np.exp(-((x / (1.9 if not vertical else 1)) ** 2 + (y / (1.9 if vertical else 1)) ** 2) / i[3] ** 2).astype(np.float32)) if kn else np.zeros((n, n), np.float32)
    f = (fx, along) if vertical else (along, fx); sw = fbm(n, 6, 6, 4, seed + 2) * .010 + K * .020; G = warp(fbm(n, *f, 4, seed + 1), sw if vertical else 0 * X, 0 * X if vertical else sw); C = warp(fbm(n, *((fx // 2, along) if vertical else (along, fx // 2)), 3, seed + 4), sw if vertical else 0 * X, 0 * X if vertical else sw); q = (I * 3.999).astype(int); ax = 0 if vertical else 1; G = np.choose(q, [np.roll(G, int(k * .27 * n), ax) for k in range(4)]); C = np.choose(q, [np.roll(C, int(k * .27 * n), ax) for k in range(4)])
    return G, fbm(n, *((fx * 3, along * 2) if vertical else (along * 2, fx * 3)), 2, seed + 3), K, sstep(.36, .52, C)
def roof_rows(n, K, C, seed, jit=.10, skew=.06):
    """Flat tiles in rows, broken bond. Returns u, v 0..1 (v = 1 at the visible lower edge), four random values per tile, distance to the side joint (tile widths)."""
    X, Y = grid(n); g = np.random.default_rng(seed); T = g.random((K, C, 4)).astype(np.float32); off = (np.arange(K) % 2) * .5 + g.uniform(-.04, .04, K); out = None; r0 = np.floor(Y * K).astype(int)
    for k in (0, -1):
        r = r0 + k; x = X * C - off[r % K]; c = np.floor(x).astype(int); u = x - c; q = T[r % K, c % C]; v = Y * K - r; edge = 1 + jit * q[..., 0] + skew * (q[..., 1] - .5) * (u - .5); m = v < edge
        if k == 0: out = [u, v / edge, q]
        else: out = [np.where(m if a.ndim == 2 else m[..., None], b, a) for a, b in zip(out, (u, v / edge, q))]
    u, v, q = out; return u, np.clip(v, 0, 1), q, np.minimum(u, 1 - u)
def weave(n, m, seed, slack=.22):
    """Plain weave of m threads. Returns height 0..1, thread value 0..1 for the colour, gaps 0..1."""
    X, Y = grid(n); a, b = fbm(n, 6, 6, 3, seed) * slack, fbm(n, 6, 6, 3, seed + 1) * slack; x, y = X * m + a, Y * m + b; ci, ri = np.floor(x).astype(int), np.floor(y).astype(int); fu, fv = x % 1 - .5, y % 1 - .5; g = np.random.default_rng(seed + 2); w1, w2 = g.random(m).astype(np.float32)[ci % m], g.random(m).astype(np.float32)[ri % m]; up = (ci + ri) % 2 == 0
    A_, B_ = np.sqrt(np.clip(1 - (fu / (.42 + .08 * w1)) ** 2, 0, 1)), np.sqrt(np.clip(1 - (fv / (.42 + .08 * w2)) ** 2, 0, 1)); ha, hb = A_ * (.55 + .45 * np.cos(np.pi * fv) * np.where(up, 1, -1)), B_ * (.55 + .45 * np.cos(np.pi * fu) * np.where(up, -1, 1)); top = ha > hb; tw = np.sin(2 * np.pi * np.where(top, y * 1.5 + fu * 1.2, x * 1.5 + fv * 1.2)) * .06; h = np.maximum(ha, hb) + tw; return h.astype(np.float32), np.where(top, w1, w2), sstep(.22, .06, h)
def laid(n, K, T, Ny, seed, strands=3):
    """K ropes that run left to right, T turns each. Returns height 0..1, yarn shade -1..1, strand groove 0..1, random per rope, -1..1 across."""
    X, Y = grid(n); wb = fbm(n, 3, 3, 3, seed) * .05; v = (Y * K + wb) % 1 * 2 - 1; r = np.floor(Y * K + wb).astype(int) % K; g = np.random.default_rng(seed); I = g.random(K).astype(np.float32)[r]; body = np.sqrt(np.clip(1 - v ** 2, 0, 1)); th = np.arcsin(np.clip(v, -.999, .999)) / (2 * np.pi); s = (X * T + th * 1.15 + I) * strands; f = s % 1 - .5; st = np.sqrt(np.clip(1 - (f / .52) ** 2, 0, 1)); al = X * T * strands - th * strands * .6; y = (f * Ny * .9 + al * 2.) ; yn = np.cos(2 * np.pi * y); fib = fbm(n, 90, 90, 3, seed + 1); h = body * (.62 + .30 * st + .035 * yn * st) + .02 * fib * body; return h.astype(np.float32), (yn * .6 + fib * .9).astype(np.float32), sstep(.34, .49, np.abs(f)) * body, I, v
def strata(n, H, seed, amp=.02):
    """Bedded rock: H = relative thickness of the beds from top to bottom. Returns bed number, -1..1 in the bed, random per bed, distance to the bedding plane (tile units), warped height."""
    X, Y = grid(n); e = np.r_[0, np.cumsum(H)]; e = e / e[-1]; y = (Y + amp * fbm(n, 2, 2, 4, seed) + amp * .25 * fbm(n, 9, 9, 4, seed + 1)) % 1; c = np.clip(np.searchsorted(e, y, "right") - 1, 0, len(H) - 1); g = np.random.default_rng(seed); return c, (y - e[c]) / (e[c + 1] - e[c]) * 2 - 1, g.random(len(H)).astype(np.float32)[c], np.minimum(y - e[c], e[c + 1] - y), y
