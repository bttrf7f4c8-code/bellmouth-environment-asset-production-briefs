"""Height fields: noise, erosion, lines, routes and lossless pictures. Needs numpy only.

Every step that shapes the land uses + - * / and square root, never sin, exp or a random number generator of a library.
IEEE 754 fixes the result of these operations to the last bit, so the same spec gives the same heights.

A field is an array [row, column]; row 0 is the SOUTH edge (lowest y), column 0 the WEST edge. The files are written with
row 0 at the north edge, because Unreal's y axis points the other way (see README)."""
import heapq, math, struct, zlib
import numpy as np

# ---- noise ----
def _hash(i, j, seed):
    n = (i.astype(np.int64) * 374761393 + j.astype(np.int64) * 668265263 + int(seed) * 1442695041) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; n = ((n ^ (n >> 16)) * 2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 0xffffff) / 16777215.


DIRS = np.array([(1, 0), (.96, .28), (.8, .6), (.6, .8), (.28, .96), (0, 1), (-.28, .96), (-.6, .8), (-.8, .6), (-.96, .28), (-1, 0), (-.96, -.28), (-.8, -.6), (-.6, -.8), (-.28, -.96), (0, -1), (.28, -.96), (.6, -.8), (.8, -.6), (.96, -.28)])


def noise(X, Y, size, seed):
    """Smooth gradient noise, about -1 to 1; size = distance between two bumps in metres."""
    x, y = X / size, Y / size; i, j = np.floor(x), np.floor(y); u, v = x - i, y - j; i, j = i.astype(np.int64), j.astype(np.int64); p, q = u * u * u * (u * (u * 6 - 15) + 10), v * v * v * (v * (v * 6 - 15) + 10)
    def g(a, b): d = DIRS[(_hash(i + a, j + b, seed) * 19.999).astype(int)]; return d[..., 0] * (u - a) + d[..., 1] * (v - b)
    return ((g(0, 0) * (1 - p) + g(1, 0) * p) * (1 - q) + (g(0, 1) * (1 - p) + g(1, 1) * p) * q) * 1.5


def fractal(X, Y, size, seed, octaves=4, gain=.5, ridged=False):
    out, amp, total = 0., 1., 0.
    for o in range(octaves):
        c, s = ((1., 0.), (.8, .6), (.28, .96), (-.352, .936), (-.8432, .5376))[o % 5]          # each octave turned, so that the grid of the noise does not show
        n = noise(X * c - Y * s, X * s + Y * c, size / 2 ** o, seed + 101 * o); n = 1 - 2 * np.abs(n) if ridged else n
        out = out + amp * n; total += amp; amp *= gain
    return out / total


def smooth(t): t = np.clip(t, 0., 1.); return t * t * (3 - 2 * t)


# ---- lines ----
def curve(P, step=4.):
    """A smooth line through the given points (Catmull-Rom), as points about `step` metres apart."""
    P = [np.array(p, float) for p in P]
    if len(P) < 3:
        n = max(1, int(math.dist(P[0][:2], P[-1][:2]) / step)); return np.array([P[0] + (P[-1] - P[0]) * k / n for k in range(n + 1)])
    Q = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        n = max(1, int(math.dist(b[:2], c[:2]) / step))
        for k in range(n): t = k / n; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t))
    return np.array(out + [P[-1]])


def even(L, step):
    """The same line with points at equal distances; also returns the distance along the line."""
    L = np.asarray(L, float); s = np.concatenate([[0.], np.cumsum(np.sqrt(((L[1:, :2] - L[:-1, :2]) ** 2).sum(1)))]); n = max(1, int(round(s[-1] / step))); t = np.linspace(0, s[-1], n + 1)
    return np.stack([np.interp(t, s, L[:, k]) for k in range(L.shape[1])], 1), t


def to_line(X, Y, L):
    """For every sample: distance to the line, side (above 0 = left of it), distance along it."""
    L = np.asarray(L, float); best = np.full(X.shape, np.inf); side = np.zeros(X.shape); along = np.zeros(X.shape); s = 0.
    for (ax, ay), (bx, by) in zip(L[:-1, :2], L[1:, :2]):
        ux, uy = bx - ax, by - ay; q = ux * ux + uy * uy
        if q < 1e-12: continue
        l = math.sqrt(q); px, py = X - ax, Y - ay; t = np.clip((px * ux + py * uy) / q, 0, 1); dx, dy = px - t * ux, py - t * uy; d = dx * dx + dy * dy; m = d < best - 1e-9
        best = np.where(m, d, best); side = np.where(m, ux * py - uy * px, side); along = np.where(m, s + t * l, along); s += l
    return np.sqrt(best), side, along


def inside(X, Y, P):
    out = np.zeros(X.shape, bool)
    for (ax, ay), (bx, by) in zip(P, list(P[1:]) + [P[0]]):
        if ay != by: out ^= ((ay > Y) != (by > Y)) & (X < (bx - ax) * (Y - ay) / (by - ay) + ax)
    return out


def region(X, Y, P):
    """Signed distance to the edge of a polygon, above 0 inside."""
    d, _, _ = to_line(X, Y, np.array(list(P) + [P[0]], float)); return np.where(inside(X, Y, P), d, -d)


# ---- sampling ----
def sample(Z, x0, y0, step, x, y):
    """Height between the samples, the way two triangles or a bilinear patch give it."""
    u, v = (np.asarray(x) - x0) / step, (np.asarray(y) - y0) / step; h, w = Z.shape; i, j = np.clip(np.floor(u).astype(int), 0, w - 2), np.clip(np.floor(v).astype(int), 0, h - 2); u, v = np.clip(u - i, 0, 1), np.clip(v - j, 0, 1)
    return (Z[j, i] * (1 - u) + Z[j, i + 1] * u) * (1 - v) + (Z[j + 1, i] * (1 - u) + Z[j + 1, i + 1] * u) * v


def finer(A, k):
    """k times as many samples, by a cubic B-spline: no folds along the old samples."""
    for ax in (0, 1):
        A = np.moveaxis(A, ax, 0); n = len(A); E = np.concatenate([2 * A[:1] - A[1:2], A, 2 * A[-1:] - A[-2:-1]]); out = np.empty(((n - 1) * k + 1,) + A.shape[1:])
        for m in range(k):
            t = m / k; w = ((1 - t) ** 3 / 6, (3 * t ** 3 - 6 * t * t + 4) / 6, (-3 * t ** 3 + 3 * t * t + 3 * t + 1) / 6, t ** 3 / 6); c = n if m == 0 else n - 1
            F = np.concatenate([E, 2 * E[-1:] - E[-2:-1]]); out[m::k] = sum(w[q] * F[q:q + c] for q in range(4))
        A = np.moveaxis(out, 0, ax)
    return A


def blur(A, times=1):
    for _ in range(times):
        for ax in (0, 1): P = np.concatenate([np.take(A, [0], ax), A, np.take(A, [-1], ax)], ax); A = (np.take(P, range(0, P.shape[ax] - 2), ax) + 2 * np.take(P, range(1, P.shape[ax] - 1), ax) + np.take(P, range(2, P.shape[ax]), ax)) / 4
    return A


def gradient(Z, step):
    gy, gx = np.empty_like(Z), np.empty_like(Z)
    gx[:, 1:-1] = (Z[:, 2:] - Z[:, :-2]) / (2 * step); gx[:, 0] = (Z[:, 1] - Z[:, 0]) / step; gx[:, -1] = (Z[:, -1] - Z[:, -2]) / step
    gy[1:-1] = (Z[2:] - Z[:-2]) / (2 * step); gy[0] = (Z[1] - Z[0]) / step; gy[-1] = (Z[-1] - Z[-2]) / step
    return gx, gy


# ---- erosion ----
def _shift(A, dy, dx, fill=0.):
    B = np.full_like(A, fill); h, w = A.shape; B[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = A[max(-dy, 0):h - max(dy, 0), max(-dx, 0):w - max(dx, 0)]; return B


NEXT = ((0, 1), (0, -1), (1, 0), (-1, 0))


def rain(Z, step, turns, rounds=12, power=.05, creep=.06, hard=None, floor=None, wet=.01, dt=.12, W=None, F=None):
    """Rain falls, runs off over the ground (a shallow-water model on the grid) and cuts where much water runs fast: valleys, gullies and rills with side arms.

    hard: 0 = soft soil, 1 = rock that hardly wears; floor: nothing is cut below this height (the sea). Returns heights and how much water ran past."""
    Z = Z.copy(); W = np.zeros_like(Z) if W is None else W; F = [np.zeros_like(Z) for _ in NEXT] if F is None else F; soft = 1. if hard is None else 1. - .85 * hard; area = step * step; run = np.zeros_like(Z)
    for t in range(turns):
        run[:] = 0
        for r in range(rounds * (4 if t == 0 else 1)):
            W = W + wet * dt; H = Z + W; out = 0.
            for k, (dy, dx) in enumerate(NEXT): N = _shift(H, -dy, -dx, np.nan); N = np.where(np.isnan(N), Z - .02 * step, N); F[k] = np.maximum(0., F[k] * .97 + dt * 9.81 * step * (H - N)); out = out + F[k]          # at the edge of the site the water leaves
            K = np.minimum(1., W * area / (out * dt + 1e-12)); F = [f * K for f in F]; out = out * K; W = np.maximum(0., W + dt * (sum(_shift(F[k], dy, dx) for k, (dy, dx) in enumerate(NEXT)) - out) / area) * .998; run += out
        q = run / rounds / (wet * area); gx, gy = gradient(Z, step); g = np.sqrt(gx * gx + gy * gy); cut = np.minimum(power * soft * np.sqrt(q) * g * np.sqrt(step), .12 * step)
        if floor is not None: cut = np.where(Z > floor, cut, 0.)
        Z = Z - blur(cut); Z += creep * (blur(Z, 2) - Z) * soft; Z += np.minimum(.03, .15 * np.maximum(0., W - .25))          # worn round; still water fills up with silt
    return Z, run


def weather(Z, step, strength=1., hard=None, floor=None, scales=((4, 40), (2, 24), (1, 10)), steepest=.8):
    """Rain at several scales: first the valleys, then the gullies, then the rills. Every scale is a multiple of `step`.
    Returns heights, what was cut (-) or laid down (+), and the run-off between 0 and 1."""
    laid = np.zeros_like(Z); run = np.zeros_like(Z)
    for k, turns in scales:
        A = blur(Z, k)[::k, ::k] if k > 1 else Z; h = None if hard is None else hard[::k, ::k]; B, R = rain(A, step * k, max(1, int(turns * strength)), hard=h, floor=floor); B = slide(B, step * k, steepest, 12, hold=h); D = B - A; R = np.sqrt(R / max(1e-9, float(np.sort(R, None)[int(R.size * .995)])))
        if k > 1: D = finer(D, k); R = finer(R, k)
        Z = Z + D; laid += D; run = np.maximum(run, R)
    return Z, laid, np.clip(run, 0, 1)


def slide(Z, step, steepest, rounds=40, hold=None):
    """Loose ground slips down until nothing is steeper than `steepest` (rise over run, number or field). hold: 1 = stays."""
    Z = Z.copy(); lim = np.asarray(steepest) * step; keep = 1. if hold is None else 1. - hold
    for _ in range(rounds):
        move = np.zeros_like(Z)
        for dy, dx in ((0, 1), (1, 0)):
            d = Z - _shift(Z, -dy, -dx, 0.); ok = _shift(np.ones_like(Z), -dy, -dx) > 0; m = np.where(ok, np.sign(d) * np.maximum(0., np.abs(d) - lim), 0.) * .22 * keep; move -= m; move += _shift(m, dy, dx)
        Z += move
    return Z


# ---- routes ----
def route(Z, x0, y0, step, a, b, grade, shut=None, turn=.15):
    """The easiest way from a to b on a coarse grid: steps that are steeper than `grade` cost a lot, forbidden ground cannot be used."""
    h, w = Z.shape; go = [(i, j) for i in range(-2, 3) for j in range(-2, 3) if (i, j) != (0, 0) and math.gcd(i, j) == 1]
    cell = lambda p: (min(max(int(round((p[1] - y0) / step)), 0), h - 1), min(max(int(round((p[0] - x0) / step)), 0), w - 1)); A, B = cell(a), cell(b); best = {A: 0.}; back = {}; heap = [(0., A)]; Zl = Z.tolist(); S = None if shut is None else shut.tolist()
    while heap:
        c, (r, q) = heapq.heappop(heap)
        if (r, q) == B: break
        if c > best[r, q] + 1e-9: continue
        for dr, dq in go:
            n = (r + dr, q + dq)
            if not (0 <= n[0] < h and 0 <= n[1] < w) or (S and S[n[0]][n[1]]): continue
            l = step * math.sqrt(dr * dr + dq * dq); g = abs(Zl[n[0]][n[1]] - Zl[r][q]) / l; e = l * (1 + 2 * (g / grade) ** 2 + (30 * (g / grade - 1) if g > grade else 0)); t = c + e
            if t < best.get(n, 1e18): best[n] = t; back[n] = (r, q); heapq.heappush(heap, (t, n))
    if B not in back: raise ValueError("no way from %s to %s" % (a, b))
    P = [B]
    while P[-1] != A: P.append(back[P[-1]])
    P = [(x0 + q * step, y0 + r * step) for r, q in reversed(P)]; P[0], P[-1] = tuple(a), tuple(b); return P


def gentle(z, s, grade, fixed=(), fill=.35):
    """The heights along a road, changed as little as possible so that no part is steeper than `grade`. fixed: {index: height}; fill: 1 = only fill hollows, 0 = only cut hills."""
    z = np.array(z, float); s = np.asarray(s, float)
    for k, v in dict(fixed).items(): z = np.where(z < v - grade * np.abs(s - s[k]), v - grade * np.abs(s - s[k]), z)          # what the fixed points allow at all
    for k, v in dict(fixed).items(): z = np.where(z > v + grade * np.abs(s - s[k]), v + grade * np.abs(s - s[k]), z)
    lo, hi = z.copy(), z.copy()
    for k in range(1, len(z)): d = grade * (s[k] - s[k - 1]); lo[k] = max(lo[k], lo[k - 1] - d); hi[k] = min(hi[k], hi[k - 1] + d)
    for k in range(len(z) - 2, -1, -1): d = grade * (s[k + 1] - s[k]); lo[k] = max(lo[k], lo[k + 1] - d); hi[k] = min(hi[k], hi[k + 1] + d)
    return lo * fill + hi * (1 - fill)                                                               # lo only fills hollows, hi only cuts hills: both keep the grade, and so does any mixture


# ---- pictures without loss ----
def png(path, A):
    """Grey picture, 8 or 16 bits, no loss. A: rows from top to bottom."""
    A = np.ascontiguousarray(A); bits = 16 if A.dtype == np.uint16 else 8; B = np.ascontiguousarray(A.astype(">u2" if bits == 16 else "u1")); h, w = A.shape; raw = B.view(np.uint8).reshape(h, -1).astype(np.int16)
    bpp = bits // 8; up = np.concatenate([np.zeros((1, raw.shape[1]), np.int16), raw[:-1]]); sub = np.concatenate([np.zeros((h, bpp), np.int16), raw[:, :-bpp]], 1); rows = np.empty((h, raw.shape[1] + 1), np.uint8)
    opts = [((raw - p) & 255).astype(np.uint8) for p in (0, sub, up)]; cost = np.stack([np.minimum(o, 256 - o.astype(np.int16)).sum(1) for o in opts]); pick = cost.argmin(0); rows[:, 0] = pick
    for k in range(3): rows[pick == k, 1:] = opts[k][pick == k]
    c = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(path, "wb") as f: f.write(b"\x89PNG\r\n\x1a\n" + c(b"IHDR", struct.pack(">IIBBBBB", w, h, bits, 0, 0, 0, 0)) + c(b"IDAT", zlib.compress(rows.tobytes(), 9)) + c(b"IEND", b""))


def read_png(path):
    with open(path, "rb") as f: d = f.read()
    w, h, bits = struct.unpack(">IIB", d[16:25]); i = 8; raw = b""
    while i < len(d): n = struct.unpack(">I", d[i:i + 4])[0]; raw += d[i + 8:i + 8 + n] if d[i + 4:i + 8] == b"IDAT" else b""; i += n + 12
    b = bits // 8; R = np.frombuffer(zlib.decompress(raw), np.uint8).reshape(h, w * b + 1); out = np.zeros((h, w * b), np.uint8)
    for y in range(h):
        k, r = R[y, 0], R[y, 1:]
        if k == 0: out[y] = r
        elif k == 2: out[y] = r + (out[y - 1] if y else 0)
        elif k == 1: out[y] = np.cumsum(r.reshape(-1, b), 0, dtype=np.uint8).reshape(-1)
        else: raise ValueError("filter %d not used by png()" % k)
    return out.reshape(h, w, b).view(">u2")[:, :, 0].astype(np.uint16) if bits == 16 else out
