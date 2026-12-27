"""Tool E, part 2: three trim sheets (limestone, timber, iron with copper), 2 m x 2 m, 2048 x 2048 pixels, computed with numpy. No photos, scans or outside pictures.

    python tools/E_material_library/trim_sheets.py [--out tools/E_material_library/trims] [--only TrimLimestone]

A trim sheet is a stack of strips ("bands"). Every band repeats along U (left to right, 2 m) and must NOT repeat along V. Between two bands lie 16 pixels that only continue the colour of their neighbour, so that small mip levels do not mix two bands.
Writes T_BM_<Sheet>_BC / _N (DirectX green) / _ORM and <Sheet>.json with the place of every band in pixels, UV and metres.
"""
import argparse, json, os, struct, sys, zlib
import numpy as np

PX, SIZE = 2048, 2.0; MM = SIZE * 1000 / PX; GUT = 8                                  # MM = millimetres per pixel (0.977), GUT = continued pixels on each side of a band
HERE = os.path.dirname(os.path.abspath(__file__))


# ---- small tools ---------------------------------------------------------------------------------------------------------------------------------------------
def write_png(path, a):
    a = np.asarray(a, np.uint8); h, w, c = a.shape; f = np.empty((h, w * c + 1), np.uint8); f[:, 0] = 2; f[0, 0] = 0; b = a.reshape(h, -1); f[0, 1:] = b[0]; f[1:, 1:] = b[1:] - b[:-1]          # filter "up": smaller files
    k = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(path, "wb") as o: o.write(b"\x89PNG\r\n\x1a\n" + k(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, {1: 0, 3: 2}[c], 0, 0, 0)) + k(b"IDAT", zlib.compress(f.tobytes(), 9)) + k(b"IEND", b""))


def sstep(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): return a + (b - a) * np.asarray(t)[..., None]
def C(*c): return np.array(c, np.float32)
def ramp(t, stops): x = [s[0] for s in stops]; return np.stack([np.interp(t, x, [s[1][k] for s in stops]) for k in range(3)], -1).astype(np.float32)


def noise(X, Y, fx, fy, seed):
    """Gradient noise with fx x fy cells on the sheet, repeating in both directions, at any points X, Y (0..1)."""
    r = np.random.default_rng(seed); a = r.random((fy, fx)) * 2 * np.pi; gx, gy = np.cos(a).astype(np.float32), np.sin(a).astype(np.float32); x, y = X * fx, Y * fy; xi, yi = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32); xf, yf = (x - xi).astype(np.float32), (y - yi).astype(np.float32); xi %= fx; yi %= fy; x1, y1 = (xi + 1) % fx, (yi + 1) % fy
    u, v = xf ** 3 * (xf * (xf * 6 - 15) + 10), yf ** 3 * (yf * (yf * 6 - 15) + 10); g = lambda j, i, dx, dy: gx[j, i] * dx + gy[j, i] * dy
    p, q = g(yi, xi, xf, yf), g(yi, x1, xf - 1, yf); s, t = g(y1, xi, xf, yf - 1), g(y1, x1, xf - 1, yf - 1); return ((p + (q - p) * u) * (1 - v) + (s + (t - s) * u) * v) * 1.5


class Band:
    """One strip: coordinates and noise in its own window. u = millimetres along, v = millimetres from the upper edge (held at the edge inside the gutter), h = height in mm, d = distance to the nearer long edge."""
    def __init__(s, y0, h, seed):
        s.y0, s.px, s.seed = y0, h, seed; Y = np.arange(y0 - GUT, y0 + h + GUT) + .5; s.X, s.Y = np.meshgrid((np.arange(PX, dtype=np.float32) + .5) / PX, (Y / PX).astype(np.float32)); s.u = s.X * SIZE * 1000; s.h = h * MM; s.v = np.clip((s.Y * PX - y0) * MM, 0, s.h); s.d = np.minimum(s.v, s.h - s.v)
    def fbm(s, fx, fy, octs, k, gain=.5, du=0., dv=0.):
        o, amp, tot = 0, 1., 0; out = np.zeros_like(s.X); X, Y = s.X + du, s.Y + dv
        while o < octs and max(fx, fy) << o <= PX // 2: out += amp * noise(X, Y, fx << o, fy << o, (s.seed * 1000 + k) * 131 + o); tot += amp; amp *= gain; o += 1
        return out / tot
    def cells(s, f, k, du=0., dv=0.):
        """Nearest random points, f x f on the sheet: distance to the nearest and second nearest in cell widths, and one random number per cell."""
        r = np.random.default_rng(s.seed * 1000 + k); px, py, idn = (r.random((f, f)).astype(np.float32) for _ in range(3)); x, y = (s.X + du) * f, (s.Y + dv) * f; xi, yi = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32); xf, yf = x - xi, y - yi; A = np.full(x.shape, 9., np.float32); B_, I = A.copy(), np.zeros_like(A)
        for oy in (-1, 0, 1):
            for ox in (-1, 0, 1): j, i = (yi + oy) % f, (xi + ox) % f; d = np.hypot(px[j, i] + ox - xf, py[j, i] + oy - yf); m = d < A; B_ = np.where(m, A, np.minimum(B_, d)); I = np.where(m, idn[j, i], I); A = np.where(m, d, A)
        return A, B_, I
    def zeros(s): return np.zeros_like(s.X)
    def flat(s, *c): return np.broadcast_to(C(*c), (*s.X.shape, 3)).copy()


def around(u, p, period=2000.): return (u - p + period / 2) % period - period / 2          # signed distance along the sheet, over the seam


def blur(a, sig):
    """Gauss blur, repeating left-right and mirrored at the top and bottom."""
    n = min(int(sig * 3 + 1), a.shape[0] - 1); b = np.pad(a, ((n, n), (0, 0)), "reflect").astype(np.float32); fy, fx = np.fft.fftfreq(b.shape[0])[:, None], np.fft.rfftfreq(b.shape[1])[None]
    return np.fft.irfft2(np.fft.rfft2(b) * np.exp(-2 * (np.pi * sig) ** 2 * (fx ** 2 + fy ** 2)), s=b.shape).astype(np.float32)[n:n + a.shape[0]]


def profile(b, pts, round_px=1.6):
    """Moulding from the points (mm from the upper edge, height in mm, how to get there: 'l' line, 'o' S-curve, 'c' hollow, 'b' bulge)."""
    v = b.v[:, 0]; H = np.full(v.shape, pts[0][1], np.float32)
    for (a, ha, *_), (c, hc, *k) in zip(pts, pts[1:]):
        t = np.clip((v - a) / max(c - a, 1e-6), 0, 1); how = k[0] if k else "l"; e = {"l": t, "o": .5 - .5 * np.cos(np.pi * t), "c": 1 - np.sqrt(np.clip(1 - t * t, 0, 1)) if hc > ha else np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)), "b": np.sqrt(np.clip(1 - (1 - t) ** 2, 0, 1)) if hc > ha else 1 - np.sqrt(np.clip(1 - t * t, 0, 1))}[how]; H = np.where(v >= a, ha + (hc - ha) * e, H)
    n = int(round_px * 3) + 1; k = np.exp(-.5 * (np.arange(-n, n + 1) / round_px) ** 2); H = np.convolve(np.pad(H, n, "edge"), k / k.sum(), "valid"); return np.repeat(H[:, None].astype(np.float32), PX, 1)


def pieces(b, cuts, k, joint=5., wob=.8):
    """Stones or sheets between the cuts (mm along U): distance to the joint line, a random number per piece, position inside the piece -1..1."""
    cuts = sorted(cuts); r = np.random.default_rng(b.seed * 77 + k).random(len(cuts)); w = b.u + wob * b.fbm(40, 40, 3, 900 + k) * 2; D = np.min([np.abs(around(w, c)) for c in cuts], 0) - joint / 2; e = np.array(cuts + [cuts[0] + 2000.]); q = (w - e[0]) % 2000 + e[0]; i = np.clip(np.searchsorted(e, q, "right") - 1, 0, len(cuts) - 1); return D, r[i].astype(np.float32), ((q - e[i]) / (e[i + 1] - e[i]) * 2 - 1).astype(np.float32)


# ---- limestone -----------------------------------------------------------------------------------------------------------------------------------------------
WARM = [(0, (.365, .335, .290)), (.5, (.560, .524, .460)), (1, (.722, .688, .614))]; MORTAR = C(.600, .575, .520); LICH, OCHRE = C(.640, .650, .590), C(.600, .480, .235)


def stone(b, I=0., rough=1.):
    """Dressed limestone: bedding, small pits and solution hollows. Heights in mm."""
    lo, mid, hi, fine = b.fbm(3, 3, 5, 1), b.fbm(14, 14, 6, 2, .58), b.fbm(48, 48, 5, 3, .6), b.fbm(200, 200, 3, 4); bed = b.fbm(2, 18, 5, 5, dv=mid * .012); F, _, R = b.cells(190, 6, .0022 * hi, .0022 * b.fbm(60, 60, 3, 9)); q = .14 + .34 * ((R * 7.3) % 1); pits = sstep(q, q * .45, F) * (R > .84) * sstep(-.2, .5, bed + mid); hol = sstep(.33, .56, b.fbm(26, 60, 4, 7, .55) + .25 * bed)
    H = (lo * .35 + mid * .55 + bed * .3 + hi * .40 + fine * .22) * rough - pits * .7 - hol * 1.3; t = np.clip(.52 + .42 * lo + .34 * mid + .26 * bed + .20 * hi + .20 * (I - .5), 0, 1); rgb = ramp(t, WARM); rgb = mix(rgb, C(.560, .470, .360), sstep(.15, .5, b.fbm(6, 6, 4, 8)) * .30); rgb = rgb * (1 - .30 * np.maximum(pits, hol))[..., None]; return rgb, H, .84 + .06 * hi + .05 * hol, mid, hi


def joint(rgb, H, R, D, deep=2.6):
    m = sstep(.6, -.4, D); rgb = mix(rgb, MORTAR, m); rgb = rgb * (1 - .30 * sstep(3.5, 0, D) * (1 - m))[..., None]; return rgb, H - deep * m - 1.2 * sstep(3., 0., D), R + (.92 - R) * m


def chips(b, edge, reach, k, f=26, g=0):
    """Small lost flakes along a hard edge: 0..1. edge = distance to it in mm."""
    n = b.fbm(f, g or f, 5, k, .6); return sstep(0, 1.6, reach * np.clip(n * 1.7 - .05, 0, 1) - edge + .4) * (n > .03)


def growth(b, k, amount, f=9): return sstep(.30, .42, b.fbm(f, f, 6, k, .62) + amount)


def mossy(b, rgb, g, k=0):
    """Moss over a colour: yellow-green tips, dark hollows, thin at the rim."""
    n = b.fbm(150, 150, 3, 800 + k); t = np.clip(.45 + .9 * n + .35 * b.fbm(30, 30, 3, 801 + k), 0, 1); return mix(rgb, ramp(t, [(0, (.120, .130, .060)), (.5, (.225, .240, .105)), (1, (.375, .370, .165))]), g * (.62 + .3 * t))


def runs(b, start, k, f=80):
    """Dark lines that rain has drawn downwards; every line starts at its own height below `start` mm."""
    return sstep(.06, .50, b.fbm(f, 2, 4, k)) * sstep(0, 90, b.v - start - 45 * (1 + b.fbm(f, 1, 2, k + 1)))


def plinth(b):
    cuts = [70, 560, 1010, 1520]; D, I, U = pieces(b, cuts, 1); rgb, H, R, mid, hi = stone(b, I); dj = D + 2.5; e = np.minimum(np.minimum(dj, b.v - 26), b.h - b.v); field = sstep(20, 25, e); tool = np.sin((b.u * .72 + b.v) * 2 * np.pi / 9.5 + 3 * mid) * (.6 + .5 * hi); H = H * (.6 + .6 * field) + field * (5.5 + 1.6 * b.fbm(30, 30, 4, 20) + .42 * tool); line = np.sin(b.u * 2 * np.pi / 4.2) * (1 - field) * (b.v > 26); H += .14 * line
    rgb = rgb * (1 + .04 * tool * field - .10 * sstep(6, 0, np.abs(e - 22)))[..., None]; rgb, H, R = joint(rgb, H, R, D); c = chips(b, np.abs(b.v - 26), 10, 30) * .8; rgb = mix(rgb, C(.680, .650, .585), c * .5); H -= c * 2.2
    damp = sstep(150, 40, b.h - b.v + 70 * b.fbm(5, 5, 4, 31)); rgb = rgb * (1 - .30 * damp)[..., None]; g = growth(b, 32, -.30 + .46 * sstep(90, 0, b.h - b.v) + .30 * sstep(8, 0, D), 22); rgb = mossy(b, rgb, g); H += g * 1.0; return rgb, H, R - .06 * damp + .04 * g, 0., .7


def quoin(b):
    cuts = [0, 290, 560, 850, 1140, 1410, 1710]; D, I, U = pieces(b, cuts, 2, 4.); rgb, H, R, mid, hi = stone(b, I); e = np.minimum(np.minimum(D + 2, b.v), b.h - b.v); field = sstep(24, 30, e); F, _, r = b.cells(170, 21, du=.002 * hi, dv=.002 * mid); q = .16 + .34 * ((r * 7.3) % 1); peck = sstep(q, q * .4, F) * (r > .2); H = H + field * (4.2 - 1.3 * peck + .8 * mid) + (1 - field) * .12 * np.sin(e * 2 * np.pi / 4.); rgb = rgb * (1 - .09 * peck * field - .10 * sstep(5, 0, np.abs(e - 27)))[..., None]
    rgb, H, R = joint(rgb, H, R, D); c = chips(b, b.v, 15, 33, 18); rgb = mix(rgb, C(.690, .660, .595), c * .6); H -= c * 3.5; hand = sstep(70, 10, b.v) * (1 - c); return mix(rgb, rgb * C(1.03, 1.0, .94), hand * .5), H, R - .10 * hand, 0., .8


def coping(b):
    cuts = [180, 830, 1530]; D, I, U = pieces(b, cuts, 3); rgb, H, R, mid, hi = stone(b, I, 1.2); use = sstep(150, 40, b.h - b.v + 60 * b.fbm(4, 4, 4, 34)); back = 1 - use; H = H * (1 - .55 * use) - use * 1.2 * (.6 + .4 * np.cos(U * np.pi)); rgb = mix(rgb, rgb * 1.10, use * .7)
    rgb, H, R = joint(rgb, H, R, D); L = growth(b, 35, -.16 + .16 * back, 11) * (1 - .85 * use); O = growth(b, 36, -.24 + .14 * back, 16) * (1 - .9 * use) * (1 - L); rgb = mix(rgb, LICH * (1 + .10 * hi[..., None]), L * .80); rgb = mix(rgb, OCHRE, O * .75); H += (L + O) * .35; g = growth(b, 37, -.42 + .62 * sstep(10, 0, D) + .25 * sstep(40, 0, b.v), 24); rgb = mossy(b, rgb, g); H += g * 1.3; c = chips(b, b.h - b.v, 9, 38); H -= c * 2.4; rgb = mix(rgb, C(.700, .672, .605), c * .5); return rgb, H, R - .20 * use + .03 * g, 0., 1.


def cornice(b):
    cuts = [420, 1420]; D, I, U = pieces(b, cuts, 4, 4.); rgb, H, R, mid, hi = stone(b, I, .7); P = profile(b, [(0, 92), (24, 92), (25, 84), (32, 84), (98, 40, "o"), (99, 34), (108, 34), (109, 26), (160, 5, "c"), (161, 0), (170, 0), (188, 9, "b"), (200, 0, "b"), (b.h, 0)]); P = P - 92 * (1 - b.v / b.h); H = H + P; rgb, H, R = joint(rgb, H, R, D, 2.)
    shel = np.clip((blur(P, 26) - P) / 16, 0, 1); dirt = shel * sstep(-.5, .3, b.fbm(12, 5, 5, 40)); rgb = mix(rgb, rgb * C(.60, .57, .52), dirt * .75); run = runs(b, 0, 41) * (1 - shel); rgb = rgb * (1 - .15 * run)[..., None]; g = growth(b, 42, -.42 + .45 * sstep(22, 0, b.v), 20); rgb = mossy(b, rgb, g); c = chips(b, np.abs(b.v - 24), 7, 43); H -= c * 3; rgb = mix(rgb, C(.700, .672, .605), c * .6); return rgb, H, R + .03 * dirt, 0., .55


def string(b):
    cuts = [300, 1180]; D, I, U = pieces(b, cuts, 5, 4.); rgb, H, R, mid, hi = stone(b, I, .7); P = profile(b, [(0, 0), (124, 0), (126, -8, "b"), (134, -8), (136, 0, "c"), (b.h, 0)]); H = H + P; rgb, H, R = joint(rgb, H, R, D, 2.); top = sstep(38, 28, b.v); L = growth(b, 45, -.22 + .22 * top, 12); rgb = mix(rgb, LICH, L * .7 * (b.v < 116)); under = sstep(108, 122, b.v); rgb = rgb * (1 - .22 * under * (.7 + .8 * b.fbm(16, 16, 4, 46)))[..., None]
    run = runs(b, -20, 47) * (1 - under); rgb = rgb * (1 - .15 * run)[..., None]; g = growth(b, 48, -.40 + .45 * top, 22); rgb = mossy(b, rgb, g); c = chips(b, np.abs(b.v - 110), 7, 49); H -= c * 3; rgb = mix(rgb, C(.700, .672, .605), c * .6); return rgb, H, R, 0., .6


def nosing(b):
    """Front part of a stair tread, worn hollow in the middle where people walk. The dressing lines survive only at the sides."""
    D, I, U = pieces(b, [0], 6, 4.); rgb, H, R, mid, hi = stone(b, .6); w = around(b.u, 1000.) / 470; walk = np.exp(-(w * w) * 1.35) * sstep(-20, 90, b.v) ; walk = np.clip(walk + .12 * mid * (walk > .05), 0, 1); tread = sstep(136, 130, b.v); front = sstep(128, 140, b.v); dress = np.sin(b.v * 2 * np.pi / 7.5 + .8 * mid) * tread * sstep(60, 66, b.v) * sstep(.55, .15, walk)
    H = H * (1 - .75 * walk) - 8.5 * walk ** 1.3 * (.55 + .45 * sstep(20, 130, b.v)) + .55 * dress; rgb = mix(rgb, C(.585, .560, .505) * (1 + .06 * mid[..., None]), walk * .55); rgb = rgb * (1 + .06 * dress)[..., None]; rgb, H, R = joint(rgb, H, R, D); c = chips(b, np.abs(b.v - 150), 16, 50, 16) * sstep(1., .5, walk); H -= c * 3.6; rgb = mix(rgb, C(.700, .672, .605), c * .55); dirt = sstep(30, 0, b.v) * (1 - walk) + .5 * front * sstep(160, 195, b.v); rgb = rgb * (1 - .32 * dirt * sstep(-.5, .4, b.fbm(12, 12, 4, 51)))[..., None]
    g = growth(b, 52, -.50 + .40 * sstep(24, 0, b.v) + .25 * np.abs(w).clip(0, 1) ** 3, 24) * (1 - walk); rgb = mossy(b, rgb, g); return rgb, H + g, R - .34 * walk + .02 * dirt, 0., 1.


def reveal(b):
    cuts = [240, 760, 1330, 1790]; D, I, U = pieces(b, cuts, 7, 4.); rgb, H, R, mid, hi = stone(b, I); e = np.minimum(np.minimum(D, b.v), b.h - b.v); comb = np.sin(b.u * 2 * np.pi / 5.2 + 2 * mid) * sstep(12, 16, e); H = H + .28 * comb; rgb = rgb * (1 + .035 * comb)[..., None]; rgb, H, R = joint(rgb, H, R, D); c = np.maximum(chips(b, b.v, 6, 53), chips(b, b.h - b.v, 6, 54)); H -= c * 2.2; return mix(rgb, C(.700, .672, .605), c * .5), H, R, 0., 1.


def soffit(b):
    D, I, U = pieces(b, [650, 1650], 8, 4.); rgb, H, R, mid, hi = stone(b, I); H = H + profile(b, [(0, 0), (b.h - 42, 0), (b.h - 40, -11, "b"), (b.h - 28, -11), (b.h - 26, 0, "c"), (b.h, 0)]); groove = sstep(16, 6, np.abs(b.v - b.h + 34)); rgb = rgb * (1 - .28 * groove)[..., None]; wet = sstep(40, 0, b.h - b.v + 26 * b.fbm(8, 8, 4, 55)); rgb = mix(rgb, rgb * C(.72, .74, .62), wet * .7); lime = growth(b, 56, -.24 + .30 * groove, 30); rgb = mix(rgb, C(.735, .720, .675), lime * .7); H += lime * .8; rgb, H, R = joint(rgb, H, R, D); return rgb, H, R, 0., .8


# ---- timber --------------------------------------------------------------------------------------------------------------------------------------------------
OAK = [(0, (.235, .205, .170)), (.5, (.430, .385, .325)), (1, (.620, .580, .515))]; DARK = [(0, (.130, .095, .070)), (.5, (.250, .180, .128)), (1, (.385, .285, .205))]; VARN = [(0, (.175, .080, .040)), (.5, (.350, .165, .080)), (1, (.510, .265, .135))]; BARE = [(0, (.300, .255, .200)), (.5, (.470, .410, .330)), (1, (.620, .560, .470))]
GREEN = [(0, (.135, .205, .180)), (.5, (.190, .280, .247)), (1, (.262, .362, .322))]; CREAM = [(0, (.600, .570, .490)), (.5, (.720, .692, .610)), (1, (.790, .765, .690))]


def wood(b, stops, k=0, knots=(), density=70, crack=1.):
    """Grain along U. knots = [(u mm, v mm, radius mm)]. Returns colour, height in mm, grain and cracks."""
    bend = b.fbm(3, 7, 3, k + 1) * .010 + b.fbm(9, 16, 3, k + 2) * .003; kn = b.zeros(); core = b.zeros()
    for ku, kv, kr in knots: x, y = around(b.u, ku), b.v - kv; r = np.hypot(x / 2.2, y); bend = bend - np.sign(y) * .020 * np.exp(-(r / (kr * 1.7)) ** 2) * sstep(0, kr * .6, np.abs(y)); q = np.hypot(x / 1.25, y) + 1.5 * b.fbm(40, 40, 3, k + 3); core = np.maximum(core, sstep(kr, kr * .72, q)); kn = np.maximum(kn, sstep(kr * 1.25, kr * .9, q))
    g = b.fbm(2, density, 4, k + 4, .6, dv=bend); f = b.fbm(10, 430, 2, k + 5, dv=bend * .6); lo = b.fbm(3, 9, 4, k + 6); ck = 1 - np.abs(b.fbm(3, 46, 3, k + 7, dv=bend)); ck = sstep(.984, .997, ck) * sstep(.08, .32, b.fbm(4, 10, 4, k + 8)) * crack; rgb = ramp(np.clip(.5 + .60 * g + .22 * f + .35 * lo, 0, 1), stops); rgb = mix(rgb, rgb * C(.52, .43, .36), kn * .8); rgb = mix(rgb, rgb * .35, core * .45 * (.5 + .5 * np.sin(b.fbm(60, 60, 2, k + 9) * 14))); rgb = rgb * (1 - .72 * ck)[..., None]
    return rgb, g * .55 + f * .20 + lo * .5 - ck * 3.2 + core * .5, g, ck


def painted(b, stops, bare, k, base=BARE, thick=.45, density=70):
    """Paint on wood. bare = 0..1, how much the place is rubbed or weathered (use and exposure); the grain decides where the paint goes first."""
    w, Hw, g, ck = wood(b, base, k, density=density, crack=.8); n = .30 * g + .26 * b.fbm(34, 90, 4, k + 11) + .16 * b.fbm(8, 12, 4, k + 12); m = bare + n; off = sstep(.50, .56, m); lift = sstep(.40, .50, m) * (1 - off); lo = b.fbm(4, 6, 4, k + 13); p = ramp(np.clip(.5 + .42 * lo + .16 * g + .12 * b.fbm(120, 160, 2, k + 14), 0, 1), stops); p = mix(p, p * 1.28 + .02, np.clip(lift * .5 + bare * .25, 0, 1)); brush = b.fbm(4, 300, 2, k + 15); p = p * (1 + .05 * brush)[..., None]
    rgb = mix(p, w * .92, off); H = Hw * (.35 + .65 * off) + (1 - off) * (thick + .12 * brush + .25 * lift) - ck * .6 * (1 - off); return rgb, H, .50 + .10 * lo + .16 * lift + .34 * off, off


def beam_old(b):
    rgb, H, g, ck = wood(b, OAK, 0, [(330, 90, 17), (1240, 170, 21), (1700, 60, 12)]); pegs = [(120, 60), (170, 190), (1120, 60), (1170, 190)]; r = np.min([np.hypot(around(b.u, x), b.v - y) for x, y in pegs], 0); peg = sstep(13, 12, r); ring = sstep(2.2, .6, np.abs(r - 13)); rgb = mix(rgb, ramp(np.clip(.45 + .5 * b.fbm(90, 90, 3, 60), 0, 1), OAK) * .92, peg); rgb = rgb * (1 - .6 * ring)[..., None]; H = H * (1 - peg) + peg * 1.4 - ring * 1.5; adze = b.fbm(16, 5, 3, 61); H += adze * .9; c = np.maximum(chips(b, b.v, 6, 62, 9, 90), chips(b, b.h - b.v, 6, 63, 9, 90)); H -= c * 2.; rgb = mix(rgb, rgb * 1.08, c); return rgb, H, .82 + .06 * g + .06 * ck, 0., 1.


def beam_dark(b):
    rgb, H, g, ck = wood(b, DARK, 0, [(640, 150, 19), (1510, 70, 15)], 60, .7); hand = sstep(50, 5, b.h - b.v) * sstep(-.2, .3, b.fbm(5, 5, 3, 64)); rgb = mix(rgb, ramp(np.clip(.6 + .5 * g, 0, 1), DARK) * 1.25, hand * .5); c = chips(b, b.h - b.v, 6, 65, 10, 90); H -= c * 1.6; rgb = mix(rgb, C(.36, .265, .185), c * .5); return rgb, H, .62 + .08 * g - .20 * hand, 0., 1.


def end_grain(b):
    """Eight sawn beam ends, 0.25 m square each. Rings around an off-centre pith, cracks that run outwards, a bevelled and darker rim."""
    k = np.floor(b.u / 250).astype(int) % 8; r0 = np.random.default_rng(66); P = r0.uniform(-60, 60, (8, 2)) + np.array((0, 40)); x, y = b.u % 250 - 125, b.v - b.h / 2; e = 125 - np.maximum(np.abs(x), np.abs(y)); n = b.fbm(12, 12, 4, 67); dx, dy = x - P[k, 0].astype(np.float32), y - P[k, 1].astype(np.float32); r = np.hypot(dx, dy) * (1 + .05 * n) + 3 * b.fbm(30, 30, 3, 68); wide = r0.uniform(4.2, 7., 8).astype(np.float32)[k]; ring = np.abs((r / wide + .35 * np.sin(r / 23.)) % 1 * 2 - 1); a = np.arctan2(dy, dx); rays = sstep(.35, .75, b.fbm(220, 220, 2, 69))
    A = r0.uniform(-np.pi, np.pi, (8, 5)); L = r0.uniform(40, 130, (8, 5)); ck = b.zeros()
    for i in range(5): t = (a - A[k, i] + .10 * n + np.pi) % (2 * np.pi) - np.pi; ck = np.maximum(ck, sstep(1.9, .5, np.abs(t) * r * (1 + .012 * r)) * sstep(L[k, i], L[k, i] * .7, r) * (np.abs(t) < .6))
    I = r0.random(8).astype(np.float32)[k]; rgb = ramp(np.clip(.40 + .20 * ring + .28 * n + .22 * (I - .5) + .10 * rays, 0, 1), OAK); rgb = mix(rgb, C(.300, .262, .215), sstep(26, 4, e + 10 * n) * .5); rgb = rgb * (1 - .78 * ck)[..., None]; saw = np.sin((x * .35 + y) * 2 * np.pi / 6.5 + n * 2) * .10; H = ring * .30 + n * .5 + saw - ck * 3.5 - 5 * sstep(6, 0, e) + rays * .08; return rgb, H, .88 + .05 * n, 0., 1.


def board_edges(b):
    """Four sawn or worn board edges, 27 mm thick with 5 mm of shadow between them. Take one of the four for the edge of a board."""
    k = np.clip((b.v / (b.h / 4)).astype(int), 0, 3); c = (k + .5) * b.h / 4; y = b.v - c; e = 13.6 - np.abs(y); rgb, H, g, ck = wood(b, OAK, 0, (), 130, .5); rgb = rgb * C(1.02, 1.0, .97) * np.array((1., .90, 1.08, .82), np.float32)[k][..., None]; c2 = chips(b, e, 5, 70, 20); H = H * .8 - 1.8 * sstep(3.2, 0, e) - c2 * 1.5; gap = sstep(.4, -.6, e); H -= gap * 6; rgb = mix(rgb, rgb * 1.15, c2 * .7); rgb = rgb * (1 - .82 * gap)[..., None]; return rgb, H, .84 + .05 * g, 0., 1.


def rail_varnished(b):
    rgb, H, g, ck = wood(b, VARN, 0, (), 60, 0.); P = profile(b, [(0, 0), (8, 0), (20, 12, "b"), (30, 12), (31, 8), (66, 2, "o"), (67, 6), (76, 6), (82, 0, "b"), (b.h, 0)]); dull = np.clip((blur(P, 10) - P) / 3, 0, 1); worn = sstep(10, 13, P) * sstep(.05, .35, b.fbm(6, 6, 4, 71)); rgb = mix(rgb, rgb * .55, dull * .7); rgb = mix(rgb, ramp(np.clip(.6 + .5 * g, 0, 1), BARE) * C(1.0, .86, .70), worn * .55); return rgb, H * .35 + P, .30 + .06 * g + .22 * dull + .30 * worn, 0., .8


def handrail(b):
    """Top of a rail that hands have polished: dark and smooth in the middle, grey and rough towards the sides."""
    rgb, H, g, ck = wood(b, OAK, 0, (), 80, .5); hand = np.exp(-((b.v - b.h / 2) / (b.h * .30)) ** 2) * (1 + .25 * b.fbm(5, 5, 3, 72)); hand = np.clip(hand, 0, 1); rgb = mix(rgb, ramp(np.clip(.5 + .5 * g, 0, 1), [(0, (.215, .150, .100)), (.5, (.345, .245, .165)), (1, (.480, .355, .245))]), hand * .85); return rgb, H * (1 - .8 * hand), .84 - .50 * hand + .04 * g, 0., 1.


def plank(b):
    rgb, H, g, ck = wood(b, [(0, (.290, .272, .240)), (.5, (.470, .446, .400)), (1, (.640, .612, .560))], 0, [(420, 60, 11), (1530, 95, 9)], 85); nail = [(60, 30), (60, 110), (1060, 30), (1060, 110)]; r = np.min([np.hypot(around(b.u, x), b.v - y) for x, y in nail], 0); n = sstep(4.6, 3.8, r); st = np.max([np.exp(-(around(b.u, x) / 3.2) ** 2) * sstep(-2, 4, b.v - y) * np.exp(-np.clip(b.v - y, 0, 999) / 22) for x, y in nail], 0); rgb = mix(rgb, C(.20, .165, .14), st * .55); rgb = mix(rgb, C(.17, .115, .085), n); H = H + n * .3 - sstep(1.5, .3, np.abs(r - 4.6)) * .5; return rgb, H, .86 - .10 * n, 0., 1.


def green_frame(b):
    """Stile or rail of a door or shutter: paint rubbed off along both edges and round a hand's height of the lock side."""
    edge = sstep(9, 0, b.d); hand = np.exp(-(around(b.u, 1050) / 210) ** 2) * sstep(70, 10, b.h - b.v); rgb, H, R, off = painted(b, GREEN, .62 * edge + .42 * hand - .10, 0); H = H - 1.6 * sstep(3.5, 0, b.d); grease = hand * (1 - off); return rgb * (1 - .10 * grease)[..., None], H, R - .12 * grease, 0., 1.


def green_louvre(b):
    """Ten slats of a shutter, 31 mm each, leaning outwards at the bottom. Paint goes first at the lower lip of a slat, where rain hangs, and fades on its outer face."""
    s = b.h / 10; k = np.clip((b.v / s).astype(int), 0, 9); y = b.v - k * s; I = np.random.default_rng(73).random(10).astype(np.float32)[k]; lip = sstep(7, 1, s - y); rgb, H, R, off = painted(b, GREEN, .50 * lip * (.8 + .5 * I) - .12, 0, density=90); P = np.interp(y, [0, 5, 6.5, s - 3.5, s - 1, s], [-9, -9, 0, 9, 8.4, 3]).astype(np.float32); shade = sstep(9, 1, y); rgb = rgb * (1 - .55 * shade)[..., None] * (1 + .08 * (I - .5))[..., None]; sun = sstep(8, 26, y) * (1 - off); rgb = mix(rgb, rgb * 1.10 + .012, sun * .6); dust = sstep(12, 5, y) * sstep(-.2, .5, b.fbm(9, 9, 4, 74)); rgb = mix(rgb, C(.27, .255, .215), dust * .35); return rgb, blur(P, 1.1) + H * .8, R + .10 * dust, 0., .55


def moulding(b, stops, P):
    top = np.clip((P - blur(P, 9)) / 2.2, 0, 1); shel = np.clip((blur(P, 9) - P) / 2.2, 0, 1); rgb, H, R, off = painted(b, stops, .52 * top * sstep(-.25, .3, b.fbm(5, 5, 4, 75)) + .10 * top - .08, 0, density=90); rgb = mix(rgb, rgb * C(.66, .63, .58), shel * .6); return rgb, H * .7 + P, R + .10 * shel, 0., .8


def green_moulding(b): return moulding(b, GREEN, profile(b, [(0, 14), (14, 14), (15, 10), (44, 2, "c"), (45, 5), (52, 5), (60, 10, "b"), (68, 5, "b"), (69, 0), (b.h, 0)]))
def cream_moulding(b): return moulding(b, CREAM, profile(b, [(0, 0), (12, 0), (13, 4), (48, 15, "o"), (62, 15), (63, 10), (74, 10), (84, 0, "b"), (b.h, 0)]))


# ---- iron, copper, brass -------------------------------------------------------------------------------------------------------------------------------------
IRONG = [(0, (.140, .225, .200)), (.5, (.196, .306, .272)), (1, (.268, .392, .348))]; RUST = [(0, (.190, .105, .068)), (.5, (.345, .188, .105)), (1, (.480, .290, .160))]; STEEL = C(.560, .553, .540); PRIMER = C(.225, .135, .105)
COP = [(0, (.300, .160, .105)), (.45, (.520, .300, .205)), (1, (.735, .470, .350))]; BRIGHT = C(.870, .610, .480); VERD = [(0, (.215, .345, .300)), (.5, (.320, .490, .430)), (1, (.480, .640, .565))]; BRS = [(0, (.355, .255, .130)), (.5, (.600, .455, .235)), (1, (.780, .625, .365))]


def iron(b, wear, rust, drip=0., cast=.35, k=0):
    """Green painted iron. wear = rubbed by use (paint, then red primer, then bright metal), rust = where water stands (0..1), drip = rust stains that run down over the paint."""
    lo, mid, hi, fine = b.fbm(4, 4, 4, k + 1), b.fbm(18, 18, 5, k + 2), b.fbm(70, 70, 4, k + 3), b.fbm(230, 230, 3, k + 4); n = .30 * mid + .28 * hi; p = ramp(np.clip(.5 + .40 * lo + .20 * mid + .10 * fine, 0, 1), IRONG); chalk = sstep(.1, .6, b.fbm(7, 7, 4, k + 5)); p = mix(p, p * 1.14 + .015, chalk * .5); off = sstep(.46, .52, wear + n); metal = sstep(.50, .74, wear + n + .10 * fine); corr = sstep(.44, .56, rust + n); blister = sstep(.34, .44, rust + n) * (1 - corr); stain = sstep(.20, .46, rust + n) * (1 - corr); r = ramp(np.clip(.5 + .55 * hi + .35 * fine + .3 * mid, 0, 1), RUST)
    rgb = mix(p, C(.420, .250, .150), np.clip(np.asarray(drip) * (.7 + .9 * hi) + .30 * stain, 0, 1) * .62); rgb = mix(rgb, PRIMER * (1 + .2 * mid[..., None]), off * .9); rgb = mix(rgb, STEEL * (1 + .10 * hi[..., None]), metal); rgb = mix(rgb, r, corr); H = cast * (.5 * hi + .35 * fine) + .22 * (1 - off) * (1 - corr) + blister * .45 + corr * (.35 * hi + .45 * fine - .25); m = metal * (1 - corr); return rgb, H, np.clip(.46 + .10 * lo + .10 * chalk + .16 * off - .20 * m + .42 * corr + .05 * blister, 0, .95), m


def dome(b, r, R, h): return h * np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1)) ** .8


def rivets(b, rows, pitch, R, h, k):
    """Rows of rivet heads: height, foot ring, crown mask, rust that runs down from every head."""
    H, ring, crown, drip = b.zeros(), b.zeros(), b.zeros(), b.zeros(); N = int(round(2000 / pitch))
    for j, (vr, off) in enumerate(rows): i = np.floor((b.u - off) / pitch).astype(int) % N; g = np.random.default_rng(b.seed * 31 + k * 7 + j); jt = g.normal(0, .5, (N, 2)); sz = 1 + g.normal(0, .025, N); q = g.random(N).astype(np.float32)[i]; x = (b.u - off) % pitch - pitch / 2 - jt[i, 0].astype(np.float32); y = b.v - vr - jt[i, 1].astype(np.float32); r = np.hypot(x, y) / sz[i].astype(np.float32); H = np.maximum(H, dome(b, r, R, h)); ring = np.maximum(ring, sstep(3.5, .5, np.abs(r - R))); crown = np.maximum(crown, sstep(R * .95, R * .45, r) * (.25 + .85 * q)); w = 3. + .035 * np.clip(y, 0, 200); drip = np.maximum(drip, np.exp(-(x / w) ** 2) * sstep(R * .4, R, y) * np.exp(-np.clip(y - R, 0, 999) / (25 + 90 * q)) * sstep(.25, .9, q))
    return H, ring, crown, drip


def flange(b):
    e = np.minimum(b.v, b.h - b.v); rows = [(48, 0.), (b.h - 48, 50.)]; H, ring, crown, drip = rivets(b, rows, 100., 14.5, 9.5, 1); lap = profile(b, [(0, 0), (92, 0), (93.5, 7), (b.h - 93.5, 7), (b.h - 92, 0), (b.h, 0)], 1.2); line = np.maximum(sstep(5, 0, np.abs(b.v - 91)), sstep(5, 0, np.abs(b.v - b.h + 91))); under = sstep(26, 0, b.v - (b.h - 91)) * (b.v > b.h - 92) * sstep(.05, .5, b.fbm(26, 2, 4, 80)); rgb, h, R, m = iron(b, .34 * sstep(9, 0, e) + .60 * crown + .30 * sstep(3, 0, np.abs(b.v - 95)) * sstep(-.1, .3, b.fbm(9, 9, 3, 81)), .40 * ring * sstep(-.3, .3, b.fbm(9, 9, 4, 82)) + .46 * line + .30 * sstep(7, 0, b.h - b.v), np.maximum(drip, under * .8)); rgb = rgb * (1 - .30 * np.maximum(ring * .8, line * .6))[..., None]; return rgb, h * (1 - .4 * crown) + H + lap - 1.8 * sstep(4, 0, e), R, m, .8


def plate(b):
    e = b.d; run = sstep(.25, .6, b.fbm(38, 2, 4, 83)) * sstep(240, 20, b.v); rgb, H, R, m = iron(b, .30 * sstep(12, 0, e), .34 * sstep(40, 0, b.h - b.v) + .16 * sstep(20, 0, b.v), run * .45); return rgb, H + .8 * b.fbm(3, 3, 3, 84), R, m, .8


def angle(b):
    """Angle iron or lap joint: a single row of rivets, 80 mm apart, on a plate that lies over the next one."""
    H, ring, crown, drip = rivets(b, [(46, 0.)], 80., 12., 8., 2); lap = profile(b, [(0, 8), (92, 8), (93.5, 0), (b.h, 0)], 1.2); line = sstep(5, 0, np.abs(b.v - 95)); rgb, h, R, m = iron(b, .40 * sstep(8, 0, b.v) + .58 * crown + .34 * sstep(3, 0, np.abs(b.v - 91)) * sstep(-.2, .3, b.fbm(10, 10, 3, 85)), .38 * ring * sstep(-.3, .3, b.fbm(9, 9, 4, 86)) + .42 * line, np.maximum(drip, sstep(28, 0, b.v - 95) * (b.v > 95) * sstep(.05, .5, b.fbm(30, 2, 4, 87)) * .9)); rgb = rgb * (1 - .30 * np.maximum(ring * .8, line * .7))[..., None]; return rgb, h * (1 - .4 * crown) + H + lap, R, m, .8


def plate_edge(b):
    """Cut edge of a plate, 47 mm for the full strip; use a part of it for thin plates. Paint survives only in the hollows."""
    lines = np.sin(b.u * 2 * np.pi / 3.1 + 5 * b.fbm(20, 6, 3, 88)); rgb, H, R, m = iron(b, .36 + .20 * sstep(7, 0, b.d), .14 + .12 * sstep(.0, .4, b.fbm(11, 11, 3, 89))); return rgb, H + .12 * lines - 1.4 * sstep(3.5, 0, b.d), R, m, 1.


def bolts(b):
    """Hexagon bolts with washers, 125 mm apart (16 on 2 m), on a painted strip. The corners of the nuts are bright from the spanner."""
    i = np.floor(b.u / 125).astype(int) % 16; g = np.random.default_rng(90); a = g.uniform(0, np.pi / 3, 16).astype(np.float32)[i]; q = g.random(16).astype(np.float32)[i]; x, y = b.u % 125 - 62.5, b.v - b.h / 2; r = np.hypot(x, y); t = np.arctan2(y, x) + a; hx = r * np.cos((t + np.pi / 6) % (np.pi / 3) - np.pi / 6); nut = sstep(16.8, 15.6, hx); face = nut * 13 - nut * np.clip(r - 14.5, 0, 9) * .9; end = dome(b, r, 8., 5) + 4 * sstep(8.4, 7.6, r); wash = 2.5 * sstep(26.5, 25.5, r); H0 = np.maximum(wash, np.where(nut > 0, face, 0)) + np.where(r < 8.4, end, 0); foot = np.maximum(sstep(4, .5, np.abs(hx - 17)), sstep(4, .5, np.abs(r - 26.5)))
    drip = np.exp(-(x / 7) ** 2) * sstep(18, 26, y) * np.exp(-np.clip(y - 26, 0, 99) / 30) * sstep(.3, .9, q); corner = nut * sstep(16.2, 18.2, r); rgb, H, R, m = iron(b, .62 * corner + .42 * sstep(7, 0, r) * q + .34 * sstep(7, 0, b.d), .36 * foot * (.5 + q) + .22 * sstep(8, 0, b.h - b.v), drip); rgb = rgb * (1 - .32 * foot)[..., None]; return rgb, H + H0 - 1.6 * sstep(4, 0, b.d), R, m, .7


def flutes(b):
    """Seven flutes along U: the shaft of a cast column stands along U. Hands and barrels rub the ridges."""
    s = b.h / 7; y = b.v % s; t = (y - s / 2) / (s / 2 * .84); P = np.where(np.abs(t) < 1, -9.5 * np.sqrt(np.clip(1 - t * t, 0, 1)), 0).astype(np.float32); P = blur(P, 1.3); ridge = sstep(-1.6, -.2, P); rub = np.exp(-(around(b.u, 1150) / 330) ** 2); rgb, H, R, m = iron(b, ridge * (.20 + .34 * rub), .20 * (1 - ridge) * sstep(.1, .5, b.fbm(5, 9, 4, 91)), 0., .5); shade = np.clip(-P / 9.5, 0, 1); rgb = rgb * (1 - .16 * shade)[..., None]; return rgb, H + P, R, m, .7


def rail_iron(b):
    """Iron handrail. Upper image edge = crown of the rail, lower edge = underside: lay the band twice round the tube, mirrored. Bright where hands slide, paint left below."""
    hand = np.exp(-(b.v / (b.h * .52)) ** 2); rgb, H, R, m = iron(b, .55 * hand + .30 * sstep(b.h * .9, b.h * .5, b.v), .16 * sstep(12, 0, b.h - b.v)); n = b.fbm(20, 40, 4, 102); skin = ramp(np.clip(hand + .25 * n, 0, 1), [(0, (.235, .205, .180)), (.45, (.360, .335, .310)), (1, (.600, .592, .575))]); bare = sstep(.40, .47, hand + .22 * n) ; rgb = mix(rgb, skin, bare); m = np.maximum(m * (1 - bare), bare * sstep(.25, .8, hand)); return rgb, H * (1 - .7 * hand) - .2 * bare, R * (1 - bare) + bare * (.62 - .38 * hand + .05 * n), m, 1.


def copper(b, green, bright=0., k=0, stops=COP):
    """Copper: brown skin, bright where it is rubbed, green where water runs or stands."""
    lo, mid, hi, fine = b.fbm(4, 4, 4, k + 1), b.fbm(13, 13, 5, k + 2), b.fbm(55, 55, 4, k + 3), b.fbm(240, 240, 2, k + 4); t = np.clip(.52 + .42 * lo + .40 * mid + .20 * hi, 0, 1); rgb = ramp(t, stops); br = np.clip(np.asarray(bright) * (1 + .5 * mid), 0, 1); rgb = mix(rgb, BRIGHT if stops is COP else C(.850, .705, .440), br * .85); v = sstep(.42, .60, green + .30 * mid + .26 * hi); g = ramp(np.clip(.5 + .55 * hi + .25 * fine + .3 * mid, 0, 1), VERD); edge = sstep(.32, .42, green + .30 * mid + .26 * hi) * (1 - v); rgb = mix(rgb, rgb * .55, edge * .6); rgb = mix(rgb, g, v)
    return rgb, .8 * lo + .25 * mid + .05 * hi + v * (.18 + .12 * fine), np.clip(.40 - .12 * t + .08 * hi - .12 * br + .42 * v + .10 * edge, .16, .95), (1 - v) * (1 - .15 * edge)


def gutter(b):
    """Front of a copper gutter: rolled lip on top, seam every metre, green runs below the seams and along the lower edge."""
    P = profile(b, [(0, 4), (4, 9, "b"), (16, 17, "b"), (28, 4, "b"), (30, 0), (b.h - 14, 0), (b.h - 6, 5, "b"), (b.h, 0, "b")], 1.); D = np.min([np.abs(around(b.u, c)) for c in (500, 1500)], 0); band = sstep(17, 15.5, D); sol = sstep(4, 0, np.abs(D - 16)); drops = np.exp(-(D / 24) ** 2) * sstep(24, 50, b.v); run = sstep(.10, .5, b.fbm(64, 2, 4, 92)); rgb, H, R, m = copper(b, .14 + .30 * drops * (.5 + run) + .26 * run * sstep(40, 110, b.v) + .30 * sstep(16, 2, b.h - b.v) + .20 * sol, .55 * sstep(12, 16.5, P)); rgb = rgb * (1 - .35 * sstep(5, 0, np.abs(b.v - 31)))[..., None]; return rgb, H + P + 1.6 * band * (b.v > 30), R, m, .7


def seam_copper(b):
    """Roof copper with one standing seam along U in the middle, folded to one side, and cross folds every metre."""
    c = b.h / 2; P = profile(b, [(0, 0), (c - 8, 0), (c - 6.5, 16), (c + 6, 17, "l"), (c + 7.5, 9), (c + 10, 0), (b.h, 0)], 1.2); D = around(b.u, 1000); cr = sstep(12, 11, np.abs(D - 6)) * 1.4 * (np.abs(b.v - c) > 12); fold = sstep(3, 0, np.abs(D + 6)); run = sstep(.0, .5, b.fbm(46, 3, 4, 93)); foot = sstep(26, 4, np.abs(b.v - c)) * (P < 8); rgb, H, R, m = copper(b, .16 + .34 * foot * (.4 + run) + .28 * fold + .16 * run, .40 * sstep(13, 17, P)); rgb = rgb * (1 - .35 * np.maximum(fold, foot * .5))[..., None]; return rgb, H + 1.2 * b.fbm(5, 4, 3, 94) + .9 * b.fbm(16, 20, 3, 103) + P + cr, R, m, .7


def pipe(b):
    """Wall of a copper pipe with two soldered joints; one turn = the full height of the band (0.25 m, pipe of 80 mm)."""
    D = np.min([np.abs(around(b.u, c)) for c in (350, 1350)], 0); sock = sstep(31, 29, D) * 2.2; rim = sstep(6, 1, np.abs(D - 31)); under = np.exp(-(np.clip(D - 28, 0, 999) / 26)) * (D > 28); seamv = np.minimum(b.v, b.h - b.v); rgb, H, R, m = copper(b, .10 + .40 * rim + .22 * under * sstep(-.2, .4, b.fbm(9, 9, 4, 95)), .30 * sstep(.2, .6, b.fbm(4, 4, 4, 96))); sold = rim * sstep(-.2, .3, b.fbm(30, 30, 3, 97)); rgb = mix(rgb, C(.50, .49, .47), sold * .45); H = H * .6 + .55 * b.fbm(22, 22, 3, 104) + sock + sold * .5; return rgb, H, R, m, .8


def brass(b):
    """Flat brass strip with rounded edges and countersunk screws every 250 mm. Bright along the middle from hands and cloths, brown at the edges and round the screws."""
    x = (b.u % 250) - 125; y = b.v - b.h / 2; r = np.hypot(x, y); g = np.random.default_rng(98).uniform(0, np.pi, 8).astype(np.float32)[np.floor(b.u / 250).astype(int) % 8]; head = sstep(7.6, 7., r); slot = sstep(1.3, .7, np.abs(x * np.sin(g) - y * np.cos(g))) * (r < 6.8); mid = np.exp(-(y / (b.h * .27)) ** 2) * (1 - sstep(14, 7, r)); rgb, H, R, m = copper(b, .02 + .26 * sstep(5, 0, np.abs(r - 7.6)) + .22 * sstep(6, 0, b.d), .85 * mid * (.8 + .3 * b.fbm(5, 5, 3, 99)), 0, BRS); rgb = rgb * (1 - .55 * slot - .30 * sstep(2.4, 0, np.abs(r - 7.6)))[..., None]; hair = b.fbm(3, 420, 2, 100); return rgb, H * .3 + .10 * hair + .5 * head - 1.6 * slot - .7 * sstep(1.6, .2, np.abs(r - 7.6)) - 2.2 * sstep(4.5, 0, b.d), R + .03 * hair, m, .9


def collar(b):
    """Turned brass collar for taps, rails and column rings."""
    P = profile(b, [(0, 0), (6, 0), (7, 4), (12, 4), (20, 13, "b"), (30, 13), (31, 9), (38, 9), (39, 13), (43, 13), (50, 4, "b"), (56, 4), (57, 0), (b.h, 0)], 1.1); hi_ = np.clip((P - blur(P, 7)) / 2.5, 0, 1); lo_ = np.clip((blur(P, 7) - P) / 2.5, 0, 1); rgb, H, R, m = copper(b, .04 + .30 * lo_ * sstep(-.2, .3, b.fbm(7, 7, 3, 101)), .75 * hi_, 0, BRS); return rgb * (1 - .30 * lo_)[..., None], H * .2 + P, R + .08 * lo_, m, .8


# ---- the sheets: (function, height in pixels, baked depth in mm, what it is for, dict of extra notes) ---------------------------------------------------------
SHEETS = {
    "TrimLimestone": (11, [
        (plinth, 400, 0, "Base course of a wall: blocks with a smooth margin and a tooled field, damp and moss at the bottom", dict(zones_mm=dict(bevel=[0, 25], face=[25, 390.6]), cuts_u_m=[.07, .56, 1.01, 1.52], up="image top")),
        (quoin, 336, 0, "One face of a corner built of dressed blocks. U runs UP the corner, the upper image edge lies on the corner line", dict(cuts_u_m=[0, .29, .56, .85, 1.14, 1.41, 1.71], up="image right")),
        (coping, 336, 0, "Top of a parapet, bench or trough. Lower image edge = front, rubbed smooth by people who sit and lean; lichen and moss at the back", dict(cuts_u_m=[.18, .83, 1.53], up="faces up")),
        (cornice, 240, 20, "Moulded cornice for ONE tilted strip that comes 92 mm forward on 234 mm of height", dict(strip="tilted: 92 mm out on 234 mm of height", cuts_u_m=[.42, 1.42], up="image top")),
        (string, 160, 8, "String course: sloping top, flat face, underside with a drip groove", dict(zones_mm=dict(slope=[0, 35], face=[35, 113], underside=[113, 156.3]), cuts_u_m=[.30, 1.18], up="image top")),
        (nosing, 200, 8.5, "Front of a stone step, hollowed in the middle (U = 0.5) by feet. Zones from the top: tread 0 to 130 mm, rounded nose 130 to 165 mm, riser below", dict(cuts_u_m=[0], zones_mm=dict(tread=[0, 130], nose=[130, 165], riser=[165, 195.3]), up="faces up, then outwards")),
        (reveal, 120, 0, "Narrow dressed face: sides of doors and windows, ends of copings, bevels", dict(cuts_u_m=[.24, .76, 1.33, 1.79], up="any")),
        (soffit, 128, 11, "Underside of a cornice, sill or balcony with a drip groove near the lower image edge (= front)", dict(cuts_u_m=[.65, 1.65], up="faces down"))]),
    "TrimTimber": (12, [
        (beam_old, 256, 0, "Face of an old grey beam with pegs and cracks", dict(up="any")),
        (beam_dark, 240, 0, "Face of a dark oiled beam indoors, polished along the lower edge", dict(up="any")),
        (end_grain, 256, 5, "Eight sawn beam ends, 0.25 m square each. Map ONE cell on one beam end; do not run it as a strip", dict(cells=8, cell_u=.125, up="any")),
        (board_edges, 128, 0, "Four board edges, 27 mm each with a gap between them. Use one of them", dict(sub_bands_mm=[[2.0, 29.3], [33.3, 60.5], [64.5, 91.8], [95.8, 123.0]], up="any")),
        (rail_varnished, 96, 12, "Moulded rail, varnished red-brown: dado, cabin and chair rails", dict(up="image top")),
        (handrail, 80, 0, "Top of a wooden handrail, polished by hands", dict(up="faces up")),
        (plank, 144, 0, "Grey plank with nails every metre: benches, crates, landing stages", dict(up="image top")),
        (green_frame, 160, 0, "Dark green painted stile or rail, paint rubbed off at the edges and at the hand side (U = 0.525)", dict(up="any")),
        (green_louvre, 320, 18, "Ten slats of a dark green shutter", dict(sub_period_mm=31.25, up="image top")),
        (green_moulding, 96, 14, "Dark green moulding for panels, shop fronts and frames", dict(up="image top")),
        (cream_moulding, 96, 15, "Cream moulding for windows and doors", dict(up="image top"))]),
    "TrimIronCopper": (13, [
        (flange, 256, 16.5, "Dark green iron with a raised strip and two rows of rivets, 100 mm apart: girders, pipe flanges, hall ribs", dict(period_u_m=.1, up="image top")),
        (plate, 304, 0, "Plain dark green iron plate with rust from the lower edge", dict(up="image top")),
        (angle, 128, 16, "Angle iron or lap joint with one row of rivets, 80 mm apart", dict(period_u_m=.08, up="image top")),
        (plate_edge, 48, 0, "Edge of a plate, paint mostly gone. Use a part of the height for thin plates", dict(up="any")),
        (bolts, 128, 22, "Hexagon bolts with washers, 125 mm apart", dict(period_u_m=.125, up="image top")),
        (flutes, 208, 9.5, "Fluted shaft of a cast column. U runs UP the column; seven flutes on 0.2 m, repeat the band round the shaft", dict(up="image right")),
        (rail_iron, 64, 0, "Iron handrail, bright where hands slide. Upper image edge = crown, lower edge = underside; lay it twice round a tube of 40 mm, mirrored", dict(up="image top")),
        (gutter, 144, 17, "Front of a copper gutter with rolled lip and a seam every metre", dict(cuts_u_m=[.5, 1.5], up="image top")),
        (seam_copper, 192, 17, "Roof copper with a standing seam in the middle", dict(cuts_u_m=[1.0], up="faces up")),
        (pipe, 256, 0, "Copper pipe with soldered joints every metre; the band goes once round a pipe of 80 mm", dict(cuts_u_m=[.35, 1.35], up="any")),
        (brass, 64, 0, "Brass strip with a screw every 250 mm: door plates, stair edges, boat trim", dict(period_u_m=.25, up="any")),
        (collar, 64, 13, "Turned brass collar", dict(up="any"))])}


def finish(b, rgb, H, rough, metal, ao_k):
    """Colour, normal (DirectX green) and ORM of one band with its gutter, as bytes."""
    H = np.asarray(H, np.float32); K = np.pad(H, ((1, 1), (0, 0)), "edge"); dx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) / (2 * MM); dy = (K[2:] - K[:-2]) / (2 * MM); s = np.hypot(dx, dy); f = np.minimum(1, 2.2 / np.maximum(s, 1e-6)); dx, dy = dx * f, dy * f; nz = 1 / np.sqrt(dx * dx + dy * dy + 1); N = np.stack([-dx * nz, -dy * nz, nz], -1); ao = np.ones_like(H)
    for q in (3, 14, 40): ao *= 1 - np.clip((blur(H, q) - H) / (q * MM) * ao_k, 0, .55)
    B = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8); return B(rgb), B(N * .5 + .5), B(np.stack([ao, np.clip(rough, .06, .96) * np.ones_like(H), np.asarray(metal) * np.ones_like(H)], -1))


def build(name, only=None):
    """(BC, N, ORM, layout) of one sheet. only = names of bands (for tests); the rest stays grey."""
    seed, rows = SHEETS[name]; out = [np.full((PX, PX, 3), 128, np.uint8) for _ in range(3)]; y = 0; bands = []; assert sum(r[1] + 2 * GUT for r in rows) == PX, name
    for i, (fn, h, depth, use, extra) in enumerate(rows):
        y0 = y + GUT; y += h + 2 * GUT; bn = fn.__name__
        if only is None or bn in only:
            b = Band(y0, h, seed * 100 + i)
            for a, p in zip(out, finish(b, *fn(b))): a[y0 - GUT:y0 + h + GUT] = p
        bands.append(dict(name=bn, use=use, pixels=[y0, y0 + h], v_unreal=[round(y0 / PX, 6), round((y0 + h) / PX, 6)], v_blender=[round(1 - y0 / PX, 6), round(1 - (y0 + h) / PX, 6)], height_m=round(h * MM / 1000, 4), relief_in_normal_map_mm=depth, **extra))
    layout = dict(schema="orra-trim-sheet/1", material="M_BM_" + name, textures={s: "T_BM_%s_%s.png" % (name, s) for s in ("BC", "N", "ORM")}, size_px=PX, size_m=SIZE, px_per_m=PX / SIZE, repeats="U only", gutter_px=GUT, channels=dict(BC="base colour, sRGB on", N="normal, DirectX green, sRGB off", ORM="R occlusion, G roughness, B metallic, sRGB off"),
        notes=["pixels and v_unreal count from the upper image edge, v_blender from the lower one. The FBX files hold v_blender; Unreal turns it round on import.", "relief_in_normal_map_mm: depth of the moulding that is already in the normal map. Put such a band on a flat or tilted strip. If you model the moulding, use a band with 0 instead, or the light sees it twice."], bands=bands)
    return (*out, layout)


def overview(path, im, layout):
    """Picture of a sheet with the names and sizes of the bands: colour, the same lit from above left, normal and ORM."""
    from PIL import Image, ImageDraw, ImageFont
    bc, nm, orm = (np.asarray(Image.fromarray(a).resize((1024, 1024), Image.Resampling.BOX)) for a in im); n = nm / 127.5 - 1; light = np.array((-.45, -.62, .64)); lit = (bc / 255.) ** 2.2 * (np.clip(n @ light, 0, None)[..., None] * 1.35 + .18 * (orm[..., :1] / 255.)); lit = (np.clip(lit, 0, 1) ** (1 / 2.2) * 255 + .5).astype(np.uint8)
    top, left, gap = 34, 348, 10; cols = [("base colour, 2 m", bc), ("lit from above left", lit[:, :400]), ("normal", nm[:, :180]), ("AO / rough / metal", orm[:, :180])]; w = left + sum(c.shape[1] + gap for _, c in cols); out = Image.new("RGB", (w, 1024 + top + 8), (24, 26, 27)); D = ImageDraw.Draw(out); f, g = ImageFont.load_default(size=16), ImageFont.load_default(size=13); x = left
    for t, c in cols: D.text((x, 8), t, fill=(225, 225, 218), font=f); out.paste(Image.fromarray(c), (x, top)); x += c.shape[1] + gap
    D.text((10, 8), layout["material"][5:], fill=(240, 205, 140), font=f)
    for b in layout["bands"]:
        y0, y1 = (top + q / 2 for q in b["pixels"]); D.line((left - 8, y0, left - 8, y1), fill=(127, 196, 166), width=3); t = "%.3f m high, %d to %d px" % (b["height_m"], *b["pixels"]); one = y1 - y0 < 34; m = (y0 + y1) / 2
        D.text((left - 16, m if one else m - 9), b["name"] + ("   " + "%.3f m" % b["height_m"] if one else ""), fill=(240, 238, 230), font=f, anchor="rm"); one or D.text((left - 16, m + 10), t, fill=(170, 176, 172), font=g, anchor="rm")
    sys.path.insert(0, os.path.dirname(HERE)); from small_previews import small; small(out).save(path, optimize=True)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0]); p.add_argument("--out", default=os.path.join(HERE, "trims")); p.add_argument("--only", default=""); a = p.parse_args(argv); os.makedirs(os.path.join(a.out, "textures"), exist_ok=True)
    for n in SHEETS:
        if a.only and n not in a.only.split(","): continue
        *im, L = build(n)
        for s, x in zip(("BC", "N", "ORM"), im): write_png(os.path.join(a.out, "textures", "T_BM_%s_%s.png" % (n, s)), x)
        with open(os.path.join(a.out, n + ".json"), "w", encoding="utf-8", newline="\n") as f: json.dump(L, f, indent=1)
        os.makedirs(os.path.join(a.out, "previews"), exist_ok=True); overview(os.path.join(a.out, "previews", n + "_bands.png"), im, L); print(n, len(L["bands"]), "bands")


if __name__ == "__main__": main()
