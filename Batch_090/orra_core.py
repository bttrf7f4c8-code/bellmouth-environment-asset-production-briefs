#!/usr/bin/env python3
"""ORRA / Bellmouth shared asset core (textures, stone/timber/terrain primitives, materials, FBX, manifest, previews).

Every batch folder carries its own copy next to generator.py, so a batch runs on its own. Needs only Blender 5.2 LTS
(bpy + bundled numpy). Deterministic: every random stream is seeded from asset IDs with crc32.
Conventions: metres, Z up, +X = travel / module length, z = 0 = walking grade at the module entry.
Original procedural work: no external meshes, scans, photos or third-party textures are read.
"""
import bpy, bmesh, sys, os, json, math, zlib, struct, argparse, hashlib
import numpy as np
from orra_settle import settle
from mathutils import Matrix, Vector

CORE_VERSION = "1.0.5"

# =====================================================================================
# 1. TILEABLE TEXTURE SYNTHESIS (numpy only, all periodic)
# =====================================================================================

def write_png(path, a):
    a = np.ascontiguousarray(a, np.uint8)
    h, w, c = a.shape
    raw = np.empty((h, w * c + 1), np.uint8)
    # "Up" filter: good compression for noise-like maps and trivially vectorised
    b = a.reshape(h, w * c)
    raw[:, 0] = 2
    raw[0, 1:] = b[0]
    raw[1:, 1:] = b[1:] - b[:-1]
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2 if c == 3 else 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw.tobytes(), 9)) + chunk(b"IEND", b""))

def sstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)

def tnoise(n, fx, fy, seed):
    """Tileable gradient noise, n x n, fx/fy lattice cells across the tile. Range about -1..1."""
    r = np.random.default_rng(seed)
    ang = r.random((fy, fx)) * 2 * np.pi
    gx, gy = np.cos(ang).astype(np.float32), np.sin(ang).astype(np.float32)
    x = np.arange(n, dtype=np.float32) * fx / n; y = np.arange(n, dtype=np.float32) * fy / n
    xi, yi = x.astype(int), y.astype(int)
    xf, yf = (x - xi)[None, :], (y - yi)[:, None]
    x1, y1 = (xi + 1) % fx, (yi + 1) % fy
    u, v = xf ** 3 * (xf * (xf * 6 - 15) + 10), yf ** 3 * (yf * (yf * 6 - 15) + 10)
    def g(yy, xx, dx, dy):
        ix = np.ix_(yy, xx)
        return gx[ix] * dx + gy[ix] * dy
    a = g(yi, xi, xf, yf); b = g(yi, x1, xf - 1, yf)
    c = g(y1, xi, xf, yf - 1); d = g(y1, x1, xf - 1, yf - 1)
    return ((a + (b - a) * u) * (1 - v) + (c + (d - c) * u) * v) * 1.5

def fbm(n, fx, fy, octs, seed, gain=.5):
    out = np.zeros((n, n), np.float32); amp = 1.; tot = 0
    for o in range(octs):
        if max(fx, fy) << o > n // 2: break
        out += amp * tnoise(n, fx << o, fy << o, seed * 131 + o); tot += amp; amp *= gain
    return out / tot

def warp(img, du, dv):
    """Bilinear wrapped lookup of img displaced by du, dv (in tile fractions)."""
    n = img.shape[0]
    yy, xx = np.meshgrid(np.arange(n, dtype=np.float32), np.arange(n, dtype=np.float32), indexing="ij")
    x, y = xx + du * n, yy + dv * n
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - x0, y - y0
    x0 %= n; y0 %= n; x1 = (x0 + 1) % n; y1 = (y0 + 1) % n
    return (img[y0, x0] * (1 - fx) + img[y0, x1] * fx) * (1 - fy) + (img[y1, x0] * (1 - fx) + img[y1, x1] * fx) * fy

def worley(n, f, seed):
    """Tileable cellular noise: F1, F2 (cell units) and a per-cell random value."""
    r = np.random.default_rng(seed)
    px, py = r.random((f, f)).astype(np.float32), r.random((f, f)).astype(np.float32)
    rid = r.random((f, f)).astype(np.float32)
    x = np.arange(n, dtype=np.float32) * f / n
    xi = x.astype(int); xf = x - xi
    F1 = np.full((n, n), 9., np.float32); F2 = F1.copy(); I = np.zeros((n, n), np.float32)
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            ix = np.ix_((xi + oy) % f, (xi + ox) % f)
            d = np.hypot(px[ix] + ox - xf[None, :], py[ix] + oy - xf[:, None])
            m = d < F1
            F2 = np.where(m, F1, np.minimum(F2, d)); I = np.where(m, rid[ix], I); F1 = np.where(m, d, F1)
    return F1, F2, I

def blur(a, sigma):
    n = a.shape[0]
    fy = np.fft.fftfreq(n)[:, None]; fx = np.fft.rfftfreq(n)[None, :]
    return np.fft.irfft2(np.fft.rfft2(a) * np.exp(-2 * (np.pi * sigma) ** 2 * (fx ** 2 + fy ** 2)), s=a.shape).astype(np.float32)

def pebble_layer(n, count, rmin, rmax, seed, H, ID, sink=.35, flat=.7, power=2.0):
    """Max-composite irregular pebbles into height H (pixels) and per-pebble random ID. Wraps."""
    r = np.random.default_rng(seed); B = H.copy()
    for _ in range(count):
        cx, cy = r.random(2) * n
        R = rmin + (rmax - rmin) * r.random() ** power
        asp = r.uniform(.6, 1.); th = r.uniform(0, np.pi); k = int(R * 1.25) + 2
        xs = np.arange(int(cx) - k, int(cx) + k + 1); ys = np.arange(int(cy) - k, int(cy) + k + 1)
        dx, dy = (xs - cx)[None, :], (ys - cy)[:, None]
        a = (dx * np.cos(th) + dy * np.sin(th)) / R; b = (-dx * np.sin(th) + dy * np.cos(th)) / (R * asp)
        ph, ph2 = r.uniform(0, 6.28, 2); t = np.arctan2(b, a)
        rad = np.hypot(a, b) * (1 + .10 * np.sin(2 * t + ph) + .07 * np.sin(3 * t + ph2))
        rad = (np.abs(a) ** 2.5 + np.abs(b) ** 2.5) ** .4 * .5 + rad * .5
        h = np.sqrt(np.clip(1 - rad ** 2, 0, 1)) * R * flat * asp - sink * R
        h += r.uniform(-.12, .12) * a * R
        h += B[int(cy) % n, int(cx) % n]
        ix = np.ix_(ys % n, xs % n); cur = H[ix]; m = (rad < 1) & (h > cur)
        H[ix] = np.where(m, h, cur); ID[ix] = np.where(m, r.random(), ID[ix])
    return H, ID

def col(*c): return np.array(c, np.float32)
def mix(a, b, t): return a + (b - a) * t[..., None]
def ramp(t, stops):
    """Piecewise-linear sRGB colour ramp."""
    xs = [s[0] for s in stops]
    return np.stack([np.interp(t, xs, [s[1][k] for s in stops]) for k in range(3)], -1).astype(np.float32)

def finish(out, name, size_m, rgb, H_mm, rough, metal=0., ao_k=1.0, ao_px=(3, 14, 40)):
    """H_mm = height in millimetres. Writes BaseColor, Normal (DirectX, -Y) and ORM."""
    n = H_mm.shape[0]; px_mm = size_m * 1000 / n
    dx = (np.roll(H_mm, -1, 1) - np.roll(H_mm, 1, 1)) / (2 * px_mm)
    dy = (np.roll(H_mm, -1, 0) - np.roll(H_mm, 1, 0)) / (2 * px_mm)
    nz = 1 / np.sqrt(dx * dx + dy * dy + 1)
    N = np.stack([-dx * nz, -dy * nz, nz], -1)                   # row axis points down => DirectX green
    ao = np.ones_like(H_mm)
    for s in ao_px:
        ao *= 1 - np.clip((blur(H_mm, s) - H_mm) / (s * px_mm) * ao_k, 0, .55)
    q = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    write_png(f"{out}/T_BM_{name}_BC.png", q(rgb))
    write_png(f"{out}/T_BM_{name}_N.png", q(N * .5 + .5))
    write_png(f"{out}/T_BM_{name}_ORM.png", q(np.stack([ao, np.clip(rough, .04, 1), np.broadcast_to(metal, ao.shape)], -1)))

def tex_limestone(out, n=2048):
    lo, mid, fine = fbm(n, 3, 3, 5, 11), fbm(n, 14, 14, 6, 12, .58), fbm(n, 200, 200, 3, 13)
    hi = fbm(n, 48, 48, 5, 10, .6); wx, wy = fbm(n, 60, 60, 3, 101) * .006, fbm(n, 60, 60, 3, 102) * .006
    bed = warp(fbm(n, 2, 18, 5, 14), mid * .02, lo * .05)
    F1, _, I = worley(n, 150, 15); F1, I = warp(F1, wx, wy), warp(I, wx, wy)
    pits = sstep(.34 + .2 * mid, .10, F1) * (I > .80) * sstep(-.2, .4, bed)
    vugs = sstep(.30, .52, warp(fbm(n, 26, 60, 4, 16, .55), wx, wy) + .25 * bed)          # solution hollows follow the bedding
    cr = 1 - np.abs(warp(fbm(n, 4, 4, 6, 17, .55), lo * .05, mid * .03)); crack = sstep(.986, .998, cr) * sstep(.26, .48, lo)
    H = lo * 1.6 + mid * 2.2 + bed * 1.2 + hi * .9 + fine * .30 - pits * .7 - vugs * 1.7 - crack * 1.8
    t = np.clip(.5 + .50 * lo + .38 * mid + .28 * bed + .22 * hi, 0, 1)
    rgb = ramp(t, [(0, (.335, .325, .305)), (.35, (.445, .435, .41)), (.65, (.54, .53, .50)), (1, (.655, .64, .605))])
    rgb = mix(rgb, col(.50, .415, .31), sstep(.1, .6, fbm(n, 5, 5, 4, 18)) * .22)           # iron staining
    rgb *= (1 + fine * .10)[..., None]
    lf = sstep(.16, .34, warp(fbm(n, 9, 9, 6, 19, .62), wx, wy) + .10 * hi)
    rgb = mix(rgb, mix(np.broadcast_to(col(.60, .615, .575), rgb.shape), col(.52, .485, .34), sstep(-.1, .2, fbm(n, 4, 4, 3, 103))), lf * .42)  # crustose lichen
    H += lf * .2
    dirt = np.clip(pits * .45 + vugs * .65 + crack * .8 + sstep(.0, -.6, mid + .4 * hi) * .45, 0, 1)
    rgb = mix(rgb, col(.20, .19, .165), dirt * .72)
    finish(out, "LimestoneWeathered", 2.0, rgb, H, .80 + .10 * mid - .06 * lo + .08 * dirt)

def tex_basalt(out, n=1024):
    lo, mid, fine = fbm(n, 3, 3, 5, 21), fbm(n, 12, 12, 6, 22, .58), fbm(n, 128, 128, 2, 23)
    hi = fbm(n, 40, 40, 4, 27, .6); wx, wy = fbm(n, 60, 60, 3, 104) * .008, fbm(n, 60, 60, 3, 105) * .008
    F1, _, I = worley(n, 90, 24); ves = sstep(.34, .10, warp(F1, wx, wy)) * (warp(I, wx, wy) > .86) * sstep(-.1, .4, mid)
    H = lo * 1.0 + mid * 1.5 + hi * .7 + fine * .22 - ves * .7
    t = np.clip(.5 + .45 * lo + .42 * mid + .30 * hi, 0, 1)
    rgb = ramp(t, [(0, (.205, .212, .225)), (.5, (.295, .303, .315)), (1, (.415, .418, .420))])
    rgb *= (1 + fine * .20)[..., None]
    rgb = mix(rgb, col(.35, .29, .22), sstep(.10, .7, fbm(n, 6, 6, 5, 26)) * .38)
    rgb = mix(rgb, col(.13, .13, .135), np.clip(ves * .6 + sstep(.1, -.6, mid) * .4, 0, 1))
    finish(out, "BasaltSett", 1.0, rgb, H, .62 + .12 * mid + .10 * ves - .05 * lo)

def tex_grit(out, n=1024):
    lo, fine = fbm(n, 4, 4, 6, 31), fbm(n, 170, 170, 2, 32)
    H = lo * 6; ID = np.zeros((n, n), np.float32) - 1
    H, ID = pebble_layer(n, 9000, 1.6, 5, 33, H, ID, .3); H, ID = pebble_layer(n, 420, 5, 13, 34, H, ID, .45)
    stone = ID >= 0
    soil = ramp(np.clip(.5 + .6 * lo + .3 * fine, 0, 1), [(0, (.225, .19, .15)), (.6, (.345, .30, .24)), (1, (.45, .40, .325))])
    peb = ramp(np.clip(ID, 0, 1), [(0, (.30, .29, .275)), (.4, (.47, .44, .39)), (.75, (.56, .52, .45)), (1, (.42, .345, .27))])
    rgb = np.where(stone[..., None], peb * (1 + fine * .12)[..., None], soil)
    green = sstep(-.02, .35, fbm(n, 5, 5, 5, 35)) * np.where(stone, .25, .8)
    rgb = mix(rgb, ramp(np.clip(.5 + fine * .8, 0, 1), [(0, (.16, .20, .09)), (1, (.31, .36, .16))]), green * .7)
    finish(out, "JointGrit", 1.0, rgb, H * 1000 / n * .75 + fine * .3, np.where(stone, .78, .94), ao_k=.8)

def tex_gravel(out, n=2048):
    lo, mid, fine = fbm(n, 3, 3, 5, 41), fbm(n, 24, 24, 5, 42), fbm(n, 256, 256, 2, 43)
    H = lo * 9 + mid * 5; ID = np.zeros((n, n), np.float32) - 1
    H, ID = pebble_layer(n, 14000, 2.5, 7, 44, H, ID, .30); H, ID = pebble_layer(n, 5200, 6, 15, 45, H, ID, .42)
    H, ID = pebble_layer(n, 620, 14, 27, 46, H, ID, .55)
    stone = ID >= 0; fines = sstep(.05, .55, fbm(n, 7, 7, 5, 47))
    peb = ramp(np.clip(ID, 0, 1), [(0, (.33, .33, .33)), (.25, (.47, .455, .43)), (.5, (.57, .54, .48)), (.7, (.645, .61, .54)), (.85, (.50, .40, .30)), (1, (.39, .355, .32))])
    peb = peb * (1 + fine * .14 + mid * .08)[..., None]
    soil = ramp(np.clip(.5 + .5 * mid + .3 * fine, 0, 1), [(0, (.27, .235, .19)), (.6, (.385, .34, .275)), (1, (.49, .44, .36))])
    rgb = np.where(stone[..., None], mix(peb, soil, fines * .55), soil)
    finish(out, "GravelCompacted", 2.0, rgb, blur(H, .6) * 2000 / n * .7 + fine * .3, np.where(stone, .80, .93) + .03 * mid, ao_k=.8)

def tex_earth(out, n=2048):
    lo, mid, fine = fbm(n, 3, 3, 6, 51), fbm(n, 18, 18, 6, 52), fbm(n, 256, 256, 2, 53)
    w1, w2 = fbm(n, 8, 8, 4, 54) * .03, fbm(n, 8, 8, 4, 55) * .03
    F1, F2, _ = worley(n, 15, 56); ck = warp(F2 - F1, w1, w2); cracks = sstep(.030, .006, ck) * sstep(.42, .75, fbm(n, 4, 4, 4, 57)) * .6
    H = lo * 7 + mid * 6 + fine * .8; ID = np.zeros((n, n), np.float32) - 1
    H, ID = pebble_layer(n, 1500, 2.5, 8, 58, H, ID, .55); H, ID = pebble_layer(n, 130, 8, 22, 59, H, ID, .62)
    stone = ID >= 0; H = np.where(stone, H, H - cracks * 5)
    rgb = ramp(np.clip(.5 + .45 * lo + .45 * mid + .12 * fine, 0, 1), [(0, (.175, .140, .105)), (.4, (.265, .215, .160)), (.7, (.345, .285, .215)), (1, (.44, .375, .29))])
    rgb = mix(rgb, col(.15, .115, .085), cracks * .8)
    peb = ramp(np.clip(ID, 0, 1), [(0, (.38, .36, .33)), (.5, (.53, .49, .42)), (1, (.44, .36, .28))]) * (1 + fine * .1)[..., None]
    rgb = np.where(stone[..., None], mix(peb, rgb, np.full((n, n), .25, np.float32)), rgb)
    # scattered dry stems / root hairs pressed into the soil
    r = np.random.default_rng(60)
    for _ in range(420):
        L, th = r.uniform(18, 90), r.uniform(0, 6.283); x, y = r.random(2) * n; k = r.uniform(-.012, .012)
        t = np.arange(0, L, .5); a = th + k * t; xs = (x + np.cumsum(np.cos(a)) * .5).astype(int) % n; ys = (y + np.cumsum(np.sin(a)) * .5).astype(int) % n
        c = col(.50, .42, .29) * r.uniform(.6, 1.1)
        for o in (0, 1): rgb[(ys + o) % n, xs] = c; H[(ys + o) % n, xs] += 1.2
    finish(out, "EarthPacked", 2.0, rgb, blur(H, .7) * 2000 / n * .8, .90 + .05 * mid - .05 * stone, ao_k=.8)

def tex_timber(out, n=2048):
    """Grain runs along U."""
    base1, base2 = fbm(n, 2, 96, 4, 61, .6), fbm(n, 3, 420, 2, 62, .6)
    yy, xx = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij")
    dv = fbm(n, 2, 3, 4, 63) * .018; knot = np.zeros((n, n), np.float32); ring = knot.copy()
    r = np.random.default_rng(64)
    for _ in range(22):
        cx, cy = r.random(2); s = r.uniform(.006, .015)
        dx = (xx - cx + .5) % 1 - .5; dy = (yy - cy + .5) % 1 - .5
        e = np.exp(-((dx / (s * 5)) ** 2 + (dy / (s * 2.2)) ** 2))
        dv = dv - np.sign(dy) * s * 1.1 * e * (1 - np.exp(-(dy / (s * .5)) ** 2))
        q = np.hypot(dx / 1.35, dy) / s
        knot = np.maximum(knot, sstep(1.0, .75, q)); ring = np.where(q < 1, np.sin(q * 16) * .5, ring)
    dv = dv.astype(np.float32)
    g1, g2 = warp(base1, 0, dv), warp(base2, 0, dv)
    ck = 1 - np.abs(warp(fbm(n, 2, 60, 3, 65, .5), 0, dv)); lo = fbm(n, 3, 10, 5, 66)
    checks = sstep(.955, .995, ck) * sstep(-.05, .3, warp(fbm(n, 3, 24, 3, 67), 0, dv)) * (1 - knot)
    H = g1 * 1.1 + g2 * .55 + lo * .6 - checks * 3.0 + knot * (.5 + ring * .3)
    t = np.clip(.5 + .42 * g1 + .28 * g2 + .30 * lo, 0, 1)
    rgb = ramp(t, [(0, (.235, .205, .17)), (.35, (.375, .34, .295)), (.65, (.495, .46, .41)), (1, (.625, .595, .545))])
    rgb = mix(rgb, col(.46, .335, .215), sstep(-.1, .55, fbm(n, 3, 14, 4, 68)) * .42)       # remaining warm heartwood under silvering
    rgb = mix(rgb, col(.20, .145, .10), knot * (.62 + ring * .3)); rgb = mix(rgb, col(.085, .07, .055), checks * .85)
    finish(out, "TimberWeathered", 2.0, rgb, H, .80 + .08 * g1 + .10 * checks, ao_px=(2, 6, 14))

def tex_iron(out, n=1024):
    lo, mid, fine = fbm(n, 4, 4, 5, 71), fbm(n, 20, 20, 5, 72), fbm(n, 150, 150, 2, 73)
    F1, _, I = worley(n, 90, 74); wx, wy = fine * .004, mid * .008; pit = sstep(.38, .08, warp(F1, wx, wy)) * (warp(I, wx, wy) > .72)
    rust = np.clip(sstep(-.05, .45, lo + mid * .6) * .85 + pit * .5, 0, 1)
    H = mid * .35 + fine * .12 - pit * .45 + rust * fine * .35
    iron = ramp(np.clip(.5 + .5 * mid, 0, 1), [(0, (.27, .27, .275)), (1, (.40, .395, .39))])
    rc = ramp(np.clip(.5 + .6 * mid + .5 * fine, 0, 1), [(0, (.20, .115, .075)), (.5, (.36, .205, .12)), (1, (.50, .31, .175))])
    finish(out, "CastIron", 1.0, mix(iron, rc, rust), H, .52 + .36 * rust + .06 * fine, np.clip(1 - rust * 1.15, 0, 1), ao_px=(2, 6))

def tex_moss(out, n=1024):
    lo, mid = fbm(n, 5, 5, 5, 81), fbm(n, 22, 22, 4, 82)
    F1, _, I = worley(n, 96, 83); F1b, _, Ib = worley(n, 210, 84)
    tuft = np.clip(1 - F1, 0, 1) ** 1.4; leaf = np.clip(1 - F1b, 0, 1)
    H = lo * 6 + mid * 4 + tuft * 4.5 + leaf * 1.8
    t = np.clip(.30 * tuft + .42 * leaf + .25 * mid + .16 * lo + .10 * (Ib - .5) + .08, 0, 1)
    rgb = ramp(t, [(0, (.085, .105, .04)), (.35, (.19, .235, .08)), (.65, (.32, .375, .13)), (1, (.50, .53, .23))])
    rgb = mix(rgb, col(.40, .33, .17), sstep(.15, .6, fbm(n, 7, 7, 4, 85)) * .45)
    finish(out, "Moss", 1.0, rgb, H, .93 - .06 * leaf, ao_k=.7)

def tex_rope(out, n=512):
    """V = once around the circumference, U = 0.25 m of length. Three-strand lay. The tone follows one strand through three lengths, so it repeats without a step."""
    v, u = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij")
    ph = (3 * v + 5 * u) % 1; strand = np.sqrt(np.clip(1 - (2 * ph - 1) ** 2, 0, 1)); sid = np.floor(3 * v + 5 * u) % 3
    fib = warp(fbm(n, 4, 90, 2, 91), 0 * u, (-2.2 * u % 1).astype(np.float32)).astype(np.float32); fine = fbm(n, 60, 60, 2, 92)
    H = strand * 2.4 + fib * .5 + fine * .2
    rgb = ramp(np.clip(.32 + .42 * strand + .35 * fib + .08 * np.cos(2 * np.pi * (sid + u) / 3), 0, 1), [(0, (.20, .165, .115)), (.5, (.44, .375, .275)), (1, (.64, .565, .43))])
    finish(out, "RopeFibre", .125, rgb, H.astype(np.float32) * .5, .90 + 0 * u, ao_px=(3, 10))

TEXTURE_BUILDERS = dict(LimestoneWeathered=tex_limestone, BasaltSett=tex_basalt, JointGrit=tex_grit, GravelCompacted=tex_gravel,
                        EarthPacked=tex_earth, TimberWeathered=tex_timber, CastIron=tex_iron, Moss=tex_moss, RopeFibre=tex_rope)

# =====================================================================================
# 2. NOISE, 2D POLYGON AND LAYOUT HELPERS
# =====================================================================================
DETAIL = 1.0            # tessellation multiplier, set with set_detail()

def set_detail(v):
    global DETAIL
    DETAIL = float(v)

def key_seed(*k):
    """Stable 31-bit seed from any key (Python's hash() is salted, so it is not used)."""
    return zlib.crc32("|".join(map(str, k)).encode()) & 0x7fffffff

def noise3(p, seed=0, wrap=None):
    """Vectorised 3D gradient noise, about -1..1. wrap=(kx,ky,kz) makes the lattice periodic (None = not)."""
    p = np.asarray(p, float).reshape(-1, 3)
    i = np.floor(p).astype(np.int64); f = p - i
    u = f * f * f * (f * (f * 6 - 15) + 10); M = 0xffffffff; s = (seed * 2654435761) & M
    out = 0
    for cx in (0, 1):
        for cy in (0, 1):
            for cz in (0, 1):
                c = [i[:, 0] + cx, i[:, 1] + cy, i[:, 2] + cz]
                if wrap: c = [a if w is None else a % w for a, w in zip(c, wrap)]
                n = ((c[0] * 73856093) ^ (c[1] * 19349663) ^ (c[2] * 83492791) ^ s) & M
                n = (((n >> 15) ^ n) * 0x2c1b3c6d) & M; n = (((n >> 12) ^ n) * 0x297a2d39) & M; n = (n >> 15) ^ n
                g = np.stack([(n & 1023), (n >> 10) & 1023, (n >> 20) & 1023], 1) / 511.5 - 1
                w = np.where(cx, u[:, 0], 1 - u[:, 0]) * np.where(cy, u[:, 1], 1 - u[:, 1]) * np.where(cz, u[:, 2], 1 - u[:, 2])
                out = out + w * ((g * (f - (cx, cy, cz))).sum(1))
    return out * 1.25

def fbm3(p, seed=0, octs=3, gain=.5, wrap=None):
    out, a, tot, p = 0, 1., 0., np.asarray(p, float).reshape(-1, 3)
    for o in range(octs):
        out = out + a * noise3(p * 2 ** o, seed * 17 + o, None if wrap is None else tuple(None if w is None else w * 2 ** o for w in wrap)); tot += a; a *= gain
    return out / tot

def pnoise_xy(x, y, L, cells, seed=0, octs=2, Ly=None):
    """2D noise periodic with length L in x (and Ly in y when given). cells = lattice cells per L."""
    x, y = np.asarray(x, float), np.asarray(y, float); fy = cells / L if Ly is None else max(1, round(cells * Ly / L)) / Ly
    p = np.stack([x.ravel() * cells / L, y.ravel() * fy, np.full(x.size, .37)], 1)
    return fbm3(p, seed, octs, wrap=(cells, None if Ly is None else max(1, round(cells * Ly / L)), None)).reshape(x.shape)

def rect(x0, x1, y0, y1): return np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)

def clip_poly(poly, n, d):
    """Convex clip: keep points with p.n <= d."""
    if poly is None or len(poly) < 3: return None
    s = poly @ np.asarray(n, float) - d; out = []
    for k in range(len(poly)):
        a, b, sa, sb = poly[k - 1], poly[k], s[k - 1], s[k]
        if (sa <= 0) != (sb <= 0): out.append(a + (b - a) * (sa / (sa - sb)))
        if sb <= 0: out.append(b)
    if len(out) < 3: return None
    out = np.array(out); keep = np.linalg.norm(out - np.roll(out, 1, 0), axis=1) > 1e-6
    return out[keep] if keep.sum() >= 3 else None

def poly_area(p): return .5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])

def poly_centroid(p):
    q = np.roll(p, -1, 0); c = p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]
    return ((p + q) * c[:, None]).sum(0) / (3 * c.sum())

def inset_poly(poly, d):
    """Shrink a convex CCW polygon by d on every side."""
    out = poly
    for k in range(len(poly)):
        a, b = poly[k], poly[(k + 1) % len(poly)]; e = b - a; L = np.hypot(*e)
        if L < 1e-9: continue
        n = np.array([e[1], -e[0]]) / L
        out = clip_poly(out, n, a @ n - d)
        if out is None: return None
    return out

def smooth_outline(poly, corner, spacing, min_n=8):
    """Resample a polygon to an even point count with its corners rounded by about `corner` metres."""
    P = np.vstack([poly, poly[:1]]); seg = np.linalg.norm(np.diff(P, axis=0), axis=1); cum = np.r_[0, np.cumsum(seg)]; L = cum[-1]
    m = 96; t = np.arange(m) * L / m; q = np.stack([np.interp(t, cum, P[:, k]) for k in (0, 1)], 1)
    it = int(np.clip((corner / (L / m)) ** 2, 0, 60))
    for _ in range(it): q = .25 * np.roll(q, 1, 0) + .5 * q + .25 * np.roll(q, -1, 0)
    N = max(min_n, int(round(L / spacing / 2)) * 2)
    Q = np.vstack([q, q[:1]]); s = np.linalg.norm(np.diff(Q, axis=0), axis=1); c = np.r_[0, np.cumsum(s)]; t = np.arange(N) * c[-1] / N
    return np.stack([np.interp(t, c, Q[:, k]) for k in (0, 1)], 1)

def periodic_cells(L, pitch, seed, relax=3, fixed=None, free_band=.55, var_seed=None):
    """Hand-laid looking Voronoi cobble layout, periodic over L x L centred on 0.
    With var_seed, only cells deeper than free_band inside the border are re-shuffled, so variants still tile with each other.
    Returns [(polygon, stable_id)], including the wrapped copies that cross the border."""
    r = np.random.default_rng(seed); n = int(round(L / pitch)); g = (np.arange(n) + .5) * L / n - L / 2
    X, Y = np.meshgrid(g, g); X = X + (np.arange(n) % 2)[:, None] * L / n * .5
    P = np.stack([X.ravel(), Y.ravel()], 1) + r.uniform(-.30, .30, (n * n, 2)) * L / n
    P = (P + L / 2) % L - L / 2
    ids = np.arange(n * n)
    def cells(P):
        off = np.array([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)], float) * L
        A = (P[None] + off[:, None]).reshape(-1, 2); out = []
        A = A[(np.abs(A) < L / 2 + 5 * pitch).all(1)]
        for p in P:
            d = np.hypot(*(A - p).T); o = np.argsort(d)[1:19]; c = rect(p[0] - pitch * 1.6, p[0] + pitch * 1.6, p[1] - pitch * 1.6, p[1] + pitch * 1.6)
            for q in A[o]:
                e = q - p; c = clip_poly(c, e, (q + p) @ e / 2)
            out.append(c)
        return out
    for _ in range(relax): P = P + (np.array([poly_centroid(c) for c in cells(P)]) - P) * .7
    if var_seed is not None:
        r2 = np.random.default_rng(var_seed); inner = (np.abs(P) < L / 2 - free_band).all(1)
        P[inner] += r2.uniform(-.9, .9, (inner.sum(), 2)) * L / n; ids = np.where(inner, ids + 100000 * (var_seed % 97 + 1), ids)
        for _ in range(relax + 1): P = np.where(inner[:, None], P + (np.array([poly_centroid(c) for c in cells(P)]) - P) * .7, P)
    out = []
    for c, i in zip(cells(P), ids):
        for ox in (-L, 0, L):
            for oy in (-L, 0, L):
                q = c + (ox, oy)
                if q[:, 0].max() > -L / 2 and q[:, 0].min() < L / 2 and q[:, 1].max() > -L / 2 and q[:, 1].min() < L / 2: out.append((q, int(i)))
    return out

def split_len(total, lo, hi, rng):
    """Random lengths in lo..hi that sum exactly to total."""
    n = max(1, int(round(total / ((lo + hi) / 2)))); a = rng.uniform(lo, hi, n); return a * total / a.sum()

def courses(L, heights, lo, hi, seed, var_seed=0, z0=0., periodic=True, x0=0.):
    """Coursed masonry as (x0,x1,z0,z1,stone_id). Periodic: one stone per course straddles the module seam
    (emitted at both ends, same id), so neighbouring modules and variants interlock without a visible butt joint."""
    out = []; z = z0
    for ci, h in enumerate(heights):
        r = np.random.default_rng(key_seed(seed, ci)); v = np.random.default_rng(key_seed(seed, ci, var_seed))
        if periodic:
            w = r.uniform(lo, hi); s = r.uniform(.3, .7) * w; sid = key_seed(seed, ci, "seam")
            out += [(x0 - s, x0 + w - s, z, z + h, sid), (x0 + L - s, x0 + L + w - s, z, z + h, sid)]
            x = x0 + w - s; ls = split_len(L - w, lo, hi, v)
        else: x = x0; ls = split_len(L, lo, hi, v)
        for k, l in enumerate(ls): out.append((x, x + l, z, z + h, key_seed(seed, ci, var_seed, k))); x += l
        z += h
    return out

# =====================================================================================
# 3. MESH BUFFER AND PRIMITIVES
# Vertex colour "Col": R = wetness, G = moss/organic, B = grime/cavity, A = random value per piece.
# =====================================================================================
TILE_M = dict(M_BM_LimestoneWeathered=2., M_BM_BasaltSett=1., M_BM_JointGrit=1., M_BM_GravelCompacted=2., M_BM_EarthPacked=2.,
              M_BM_TimberWeathered=2., M_BM_CastIron=1., M_BM_Moss=1., M_BM_RopeFibre=.125, M_BM_WaterFilm=1.)
LIME, BASALT, GRIT, GRAVEL, EARTH, TIMBER, IRON, MOSS, ROPE, WATER = list(TILE_M)

class Buf:
    """Accumulates geometry. Faces are index quads (-1 in slot 3 = triangle); UVs are per face corner."""
    def __init__(s): s.V, s.F, s.U, s.C, s.M, s.n, s.mats = [], [], [], [], [], 0, []
    def add(s, v, f, uv, c, mat):
        v = np.asarray(v, float); f = np.asarray(f, np.int64)
        if f.shape[1] == 3: f = np.c_[f, np.full(len(f), -1)]; uv = np.concatenate([uv, uv[:, :1] * 0], 1)
        if mat not in s.mats: s.mats.append(mat)
        c = np.broadcast_to(np.asarray(c, float), (len(v), 4)).copy()
        s.V.append(v); s.F.append(np.where(f >= 0, f + s.n, -1)); s.U.append(np.asarray(uv, float)); s.C.append(c)
        s.M.append(np.full(len(f), s.mats.index(mat))); s.n += len(v); return s
    def arrays(s): return (np.concatenate(s.V), np.concatenate(s.F), np.concatenate(s.U), np.concatenate(s.C), np.concatenate(s.M))
    def deform(s, fn):
        """fn(V) -> V over everything added so far."""
        s.V = [fn(v) for v in s.V]; return s
    def paint(s, fn):
        """fn(V, C) -> C over everything added so far."""
        s.C = [np.clip(fn(v, c), 0, 1) for v, c in zip(s.V, s.C)]; return s
    def lay_uv(s, k=.05):
        """Faces without any area in the UV map (rims of thin sheets, needle ends) get a small flat patch around the same spot, so that Unreal can compute tangents."""
        for i, (v, f, u, m) in enumerate(zip(s.V, s.F, s.U, s.M)):
            o = sum(len(q) for q in s.V[:i]); q = v[np.where(f >= 0, f, f[:, :1]) - o]; w = np.where(f[..., None] >= 0, u, u[:, :1]); cr = lambda x, y: x[:, 0] * y[:, 1] - x[:, 1] * y[:, 0]
            tri = lambda a, b, c: np.abs(cr(w[:, b] - w[:, a], w[:, c] - w[:, a])); n4 = f[:, 3] >= 0; low = tri(0, 1, 2); low = np.where(n4, np.minimum(np.minimum(low, tri(0, 2, 3)), np.minimum(tri(0, 1, 3), tri(1, 2, 3))), low); T = np.array([TILE_M[s.mats[z]] for z in m]); n = np.cross(q[:, 2] - q[:, 0], np.where(n4[:, None], q[:, 3], q[:, 1]) - q[:, 1]); n = np.where(n4[:, None], n, np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0])); A_ = np.linalg.norm(n, axis=1); bad = low < 1e-4 * A_ / T ** 2
            if not bad.any(): continue
            n = n[bad] / np.maximum(A_[bad], 1e-30)[:, None]; e = np.where(np.abs(n[:, 2:]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); x = np.cross(e, n); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross(n, x); d = q[bad] - q[bad].mean(1, keepdims=True); r = np.stack([(d * x[:, None]).sum(-1), (d * y[:, None]).sum(-1)], -1) * (k / T[bad])[:, None, None]; s.U[i] = u.copy(); s.U[i][bad] = w[bad].mean(1, keepdims=True) + r
        return s
    def xform(s, R=np.eye(3), t=(0, 0, 0)):
        R = np.asarray(R, float); s.V = [v @ R.T + np.asarray(t, float) for v in s.V]
        if np.linalg.det(R) < 0: s._flip()
        return s
    def _flip(s):
        for k, (f, u) in enumerate(zip(s.F, s.U)):
            q = f[:, 3] >= 0; o = np.where(q[:, None], [[3, 2, 1, 0]], [[2, 1, 0, 3]])
            s.F[k] = np.take_along_axis(f, o, 1); s.U[k] = np.take_along_axis(u, o[..., None], 1)
    def merge(s, b):
        for v, f, u, c, m in zip(b.V, b.F, b.U, b.C, b.M):
            base = f[f >= 0].min() if len(f) else 0
        off = s.n
        if not b.V: return s
        V, F, U, C, M = b.arrays(); remap = []
        for m in b.mats:
            if m not in s.mats: s.mats.append(m)
            remap.append(s.mats.index(m))
        s.V.append(V); s.F.append(np.where(F >= 0, F + off, -1)); s.U.append(U); s.C.append(C); s.M.append(np.array(remap)[M]); s.n += len(V); return s

def rot(axis, a):
    c, s = math.cos(a), math.sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]], "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis], float)

def frame(origin, out, up=(0, 0, 1)):
    """(O, R) for a plane whose local axes are u = right along the wall, v = up, w = outward normal `out`."""
    w = np.asarray(out, float); w = w / np.linalg.norm(w); u = np.cross(up, w); u /= np.linalg.norm(u); v = np.cross(w, u)
    return np.asarray(origin, float), np.stack([u, v, w], 1)

GROUND = (np.zeros(3), np.eye(3))

def stone(b, poly, fr=GROUND, w0=0., depth=.10, mat=LIME, seed=0, spacing=.024, rr=.02, dome=.006, amp=.003, freq=16., corner=None,
          tilt=0., wob=.05, back=True, wet=0., moss=0., grime=.9, uvang=None, chips=0.):
    """One stone from a convex CCW outline in the (u,v) plane of `fr`; its worn face looks along +w at height w0,
    sides run back by `depth`. rr = shoulder radius, dome = crown height, chips = spalled edges. UVs are continuous over face and sides."""
    r = np.random.default_rng(seed); sp = spacing / DETAIL; c = poly_centroid(poly)
    q = smooth_outline(poly, rr * .8 if corner is None else corner, sp); N = len(q); d = q - c; R = np.hypot(*d.T); e = d / R[:, None]
    off = r.uniform(-50, 50, 3); th = np.arctan2(d[:, 1], d[:, 0])
    if wob: R = R * (1 + wob * .5 * noise3(np.stack([np.cos(th) * 1.6, np.sin(th) * 1.6, 0 * th], 1) + off, 3))
    rr = min(rr, R.min() * .6, depth * .8); rings = []           # (radius per point, w, arc length for UV, cavity)
    rings.append((R * .97, np.full(N, -depth), R + depth + .57 * rr, 1.)); rings.append((R, np.full(N, -rr), R - rr + 1.57 * rr, .9))
    for a, cv in ((.55, .5), (1.05, .18)): rings.append((R - rr * (1 - math.cos(a)), np.full(N, -rr + rr * math.sin(a)), R - rr + rr * (1.57 - a), cv))
    R1 = R - rr
    fr_in = (1., .72, .42) if R1.min() > sp * 2.2 else (1., .5)
    for f in fr_in: rings.append((R1 * f, dome * (1 - f * f) + 0 * R, R1 * f, .02))
    V, L, cav, idx = [], [], [], []; n = 0
    for k, (rad, w, ln, cv) in enumerate(rings):
        sub = slice(None, None, 2) if k == len(rings) - 1 and N >= 8 else slice(None)
        p = np.c_[c + e[sub] * rad[sub][:, None], w[sub]]; V.append(p); L.append(e[sub] * ln[sub][:, None]); cav.append(np.full(len(p), cv)); idx.append(np.arange(n, n + len(p))); n += len(p)
    V.append([[c[0], c[1], dome]]); L.append([[0, 0]]); cav.append([.02]); top = n; n += 1
    if back: V.append([[c[0], c[1], -depth]]); L.append([[0, 0]]); cav.append([1.]); bot = n; n += 1
    V, L, cav = np.vstack(V), np.vstack(L), np.concatenate(cav)
    # displacement: coherent lumps, stronger on the worn face, plus spalled shoulders
    nrm = np.zeros_like(V); dd = V[:, :2] - c; dl = np.maximum(np.hypot(*dd.T), 1e-6); side = np.clip(-V[:, 2] / max(rr, 1e-6), 0, 1); nrm[:, :2] = dd / dl[:, None] * side[:, None]; nrm[:, 2] = 1 - side * .9
    Vn = V - [c[0], c[1], 0]                                      # stone-local, so wrapped copies get identical lumps
    nz = noise3(Vn * freq + off, 1) + .5 * noise3(Vn * freq * 2.3 + off, 2); fade = np.where(V[:, 2] < -depth * .7, .2, 1.)
    V = V + nrm * (nz * amp * fade)[:, None]
    if chips:
        shoulder = np.exp(-((V[:, 2] + rr * .4) / (rr * 1.1)) ** 2) * (dl > .55 * R.min()); ch = sstep(.18, .55, noise3(Vn * 9 + off, 5)) * shoulder * chips
        V[:, 2] -= ch * .8; V[:, :2] -= dd / dl[:, None] * ch[:, None]
    if tilt: tx, ty = r.uniform(-tilt, tilt, 2); V[:, 2] += (V[:, 0] - c[0]) * tx + (V[:, 1] - c[1]) * ty
    V[:, 2] += w0
    F = []
    for k in range(len(rings) - 2): a, bb = idx[k], idx[k + 1]; F.append(np.stack([a, np.roll(a, -1), np.roll(bb, -1), bb], 1))
    a, bb = idx[-2], idx[-1]
    if len(bb) == len(a) // 2:
        a0, a1, a2 = a[0::2], a[1::2], np.roll(a, -2)[0::2]; b0, b1 = bb, np.roll(bb, -1); z = np.full(len(bb), -1)
        F += [np.stack([a0, a1, b0, z], 1), np.stack([a1, b1, b0, z], 1), np.stack([a1, a2, b1, z], 1)]
    else: F.append(np.stack([a, np.roll(a, -1), np.roll(bb, -1), bb], 1))
    F.append(np.stack([bb, np.roll(bb, -1), np.full(len(bb), top), np.full(len(bb), -1)], 1))
    if back: a = idx[0]; F.append(np.stack([np.roll(a, -1), a, np.full(N, bot), np.full(N, -1)], 1))
    F = np.vstack(F); ua = r.uniform(0, 6.283) if uvang is None else uvang; ca, sa = math.cos(ua), math.sin(ua)
    T = TILE_M[mat]; uv = (L @ np.array([[ca, sa], [-sa, ca]])) / T + r.random(2)
    U = uv[np.where(F >= 0, F, 0)]
    C = np.stack([np.full(len(V), wet), np.clip(moss * (.35 + .9 * cav) + (.25 * moss) * noise3(Vn * 14 + off, 7), 0, 1), np.clip(cav * grime + .10 * noise3(Vn * 10 + off, 8), 0, 1), np.full(len(V), r.random())], 1)
    O, Rm = fr
    return b.add(V @ Rm.T + O, F, U, np.clip(C, 0, 1), mat)

def _axis(L, r, step):
    a = L / 2; r = min(r, a * .49); n = max(1, int(round((L - 2 * r) / (step / DETAIL)))); inner = np.linspace(-a + r, a - r, n + 1)
    return np.r_[-a, -a + .3 * r, inner, a - .3 * r, a], r

def block(b, size, center=(0, 0, 0), R=np.eye(3), mat=LIME, seed=0, r=.012, step=.06, amp=.003, freq=9., chips=0., bow=0., skip="",
          wet=0., moss=0., grime=.6, uv_off=None, taper=0.):
    """Rounded box, long axis = local X (timber grain runs along X). step may be a scalar or (sx,sy,sz).
    bow = slow warp for planks (m), chips = spalled arrises (m), skip = faces to omit, e.g. "z-" or "z-,y+"."""
    if min(size) < .0035: r = min(r, .30 * min(size)); amp = min(amp, .08 * min(size))      # paper, pen strokes: thinner than the usual rounding
    rg = np.random.default_rng(seed); st = (step,) * 3 if np.isscalar(step) else step
    ax = [_axis(size[k], r, st[k]) for k in range(3)]; cs = [a[0] for a in ax]; n = [len(c) for c in cs]; T = TILE_M[mat]
    sx, sy, sz = size; o = rg.random(2) if uv_off is None else np.asarray(uv_off, float); gid = lambda i, j, k: (i * n[1] + j) * n[2] + k
    Fs, Us = [], []
    def face(axis, sgn):
        A, B = {0: (1, 2), 1: (2, 0), 2: (0, 1)}[axis]            # A x B = +axis
        ia, ib = np.meshgrid(np.arange(n[A]), np.arange(n[B]), indexing="ij"); fix = n[axis] - 1 if sgn > 0 else 0
        g = [None] * 3; g[A], g[B], g[axis] = ia, ib, np.full_like(ia, fix); G = gid(*g)
        x, y, z = cs[0][g[0]], cs[1][g[1]], cs[2][g[2]]
        # unrolled strip front(y-) -> top(z+) -> back(y+) -> bottom(z-), continuous over the long arrises
        if axis == 2: uv = (x, y + sy / 2 + sz) if sgn > 0 else (x, sz * 2 + sy + (sy / 2 - y))
        elif axis == 1: uv = (x, z + sz / 2) if sgn < 0 else (x, sz + sy + (sz / 2 - z))
        else: uv = (y * sgn + 3.1, z + 1.7)
        uv = np.stack(uv, -1) / T + o
        q = np.stack([G[:-1, :-1], G[1:, :-1], G[1:, 1:], G[:-1, 1:]], -1).reshape(-1, 4); w = np.stack([uv[:-1, :-1], uv[1:, :-1], uv[1:, 1:], uv[:-1, 1:]], 2).reshape(-1, 4, 2)
        if sgn < 0: q, w = q[:, ::-1], w[:, ::-1]
        Fs.append(q); Us.append(w)
    for axis, nm in enumerate("xyz"):
        for sgn, sn in ((1, "+"), (-1, "-")):
            if nm + sn not in skip: face(axis, sgn)
    F = np.vstack(Fs); U = np.concatenate(Us); used, inv = np.unique(F, return_inverse=True); F = inv.reshape(F.shape)
    i, rem = np.divmod(used, n[1] * n[2]); j, k = np.divmod(rem, n[2]); P = np.stack([cs[0][i], cs[1][j], cs[2][k]], 1)
    h = np.array([size[q] / 2 - ax[q][1] for q in range(3)]); rad = np.array([ax[q][1] for q in range(3)]); Q = np.clip(P, -h, h)
    d = (P - Q) / rad; nr = d / np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; V = Q + nr * rad
    off = rg.uniform(-50, 50, 3); nz = noise3(V * freq + off, 1) + .45 * noise3(V * freq * 2.4 + off, 2); edge = 1 - np.abs(nr).max(1)
    V = V + nr * (nz * amp)[:, None]
    if chips: V = V - nr * (sstep(.12, .6, noise3(V * 7 + off, 5) + .4 * noise3(V * 19 + off, 6)) * np.clip(edge * 2.4, 0, 1) * chips)[:, None]
    if taper: V[:, 1:] *= (1 - taper * (V[:, :1] / sx + .5))
    if bow:
        t = V[:, 0] / max(sx, 1e-6); ph = rg.uniform(-1, 1, 4); V[:, 2] += bow * (ph[0] * (4 * t * t - .33) + ph[1] * t * .8); V[:, 1] += bow * .6 * ph[2] * (4 * t * t - .33)
        a = ph[3] * bow / max(sy, sz) * t; V[:, 1], V[:, 2] = V[:, 1] - a * V[:, 2], V[:, 2] + a * V[:, 1]
    C = np.stack([np.full(len(V), wet), np.clip(moss * (.6 + .8 * noise3(V * 6 + off, 7)), 0, 1), np.clip(grime * (.35 + .6 * noise3(V * 5 + off, 8) + .5 * edge), 0, 1), np.full(len(V), rg.random())], 1)
    return b.add(V @ np.asarray(R, float).T + np.asarray(center, float), F, U, np.clip(C, 0, 1), mat)

def beam(b, p0, p1, w, h, mat=TIMBER, seed=0, up=(0, 0, 1), **k):
    """Timber/stone bar from p0 to p1, width w (sideways) and height h (towards `up`)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0; L = np.linalg.norm(d); x = d / L
    if abs(x @ np.asarray(up, float)) > .999: up = (1, 0, 0)
    y = np.cross(up, x); y /= np.linalg.norm(y); z = np.cross(x, y); k.setdefault("step", (.16, .06, .06)); k.setdefault("r", .008); k.setdefault("amp", .0015)
    return block(b, (L, w, h), (p0 + p1) / 2, np.stack([x, y, z], 1), mat, seed, **k)

def tube(b, path, radius, mat=ROPE, seg=10, seed=0, caps=True, amp=0., freq=8., closed=False, v_rep=None, wet=0., moss=0., grime=.4):
    """Swept round section. radius scalar or per point. closed=True joins the ends into a ring."""
    P = np.asarray(path, float); n = len(P); rad = np.broadcast_to(np.asarray(radius, float), (n,)); seg = max(5, int(round(seg * max(DETAIL, .6)))); rg = np.random.default_rng(seed)
    T = np.roll(P, -1, 0) - np.roll(P, 1, 0) if closed else np.gradient(P, axis=0)
    T = T / np.linalg.norm(T, axis=1)[:, None]; a = np.array([0, 0, 1.]) if abs(T[0, 2]) < .9 else np.array([1., 0, 0]); X = np.cross(a, T[0]); X /= np.linalg.norm(X); Xs = [X]
    for t in T[1:]: X = Xs[-1] - t * (Xs[-1] @ t); Xs.append(X / np.linalg.norm(X))
    Xs = np.array(Xs); Ys = np.cross(T, Xs); th = np.arange(seg) * 2 * np.pi / seg
    N = Xs[:, None] * np.cos(th)[None, :, None] + Ys[:, None] * np.sin(th)[None, :, None]; V = (P[:, None] + N * rad[:, None, None]).reshape(-1, 3); off = rg.uniform(-50, 50, 3)
    if amp: V = V + N.reshape(-1, 3) * (noise3(V * freq + off, 1) * amp)[:, None]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Tm = TILE_M[mat]; circ = 2 * np.pi * float(rad.mean())
    vr = (1. if mat == ROPE else circ / Tm) if v_rep is None else v_rep; us = s / Tm / (1 if mat != ROPE else max(.4, circ / .126)); o = rg.random(2)
    m = n if closed else n - 1; i, j = np.meshgrid(np.arange(m), np.arange(seg), indexing="ij"); i, j = i.ravel(), j.ravel(); i1 = (i + 1) % n; j1 = (j + 1) % seg
    F = np.stack([i * seg + j, i * seg + j1, i1 * seg + j1, i1 * seg + j], 1); ue = np.r_[us, us[-1] + (us[1] - us[0] if n > 1 else 0)]
    U = np.stack([np.stack([ue[i], j / seg * vr], 1), np.stack([ue[i], (j + 1) / seg * vr], 1), np.stack([ue[i + 1], (j + 1) / seg * vr], 1), np.stack([ue[i + 1], j / seg * vr], 1)], 1) + o
    rnd = rg.random(); C = np.stack([np.full(len(V), wet), np.clip(moss + 0 * V[:, 0], 0, 1), np.clip(grime * (.5 + noise3(V * 6 + off, 8)), 0, 1), np.full(len(V), rnd)], 1); b.add(V, F, U, np.clip(C, 0, 1), mat)
    if caps and not closed:
        for e, sg in ((0, -1), (n - 1, 1)):
            ring = V[e * seg:(e + 1) * seg]; cv = np.vstack([ring, P[e:e + 1]]); jj = np.arange(seg); f = np.stack([jj, (jj + 1) % seg, np.full(seg, seg)], 1); uvv = np.vstack([np.stack([np.cos(th), np.sin(th)], 1) * rad[e], [[0, 0]]]) / Tm + o
            if sg < 0: f = f[:, ::-1]
            b.add(cv, f, uvv[f], np.r_[[np.clip([wet, 0, grime * .6, rnd], 0, 1)]], mat)
    return b

_ICO = {}
def _ico(sub):
    if sub not in _ICO:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.); bm.verts.ensure_lookup_table()
        _ICO[sub] = (np.array([v.co[:] for v in bm.verts]), np.array([[v.index for v in f.verts] for f in bm.faces])); bm.free()
    return _ICO[sub]

def blob(b, pos, radii, mat=LIME, seed=0, sub=2, amp=.18, freq=1.3, R=None, flat_bottom=None, wet=0., moss=0., grime=.5, facet=0., spin=True):
    """Boulder / pebble / moss cushion: displaced icosphere. amp is relative to radius. facet > 0 planes the surface like broken rock.
    flat_bottom = local z (fraction of rz) below which faces are dropped (buried part)."""
    r = np.random.default_rng(seed); V, F = _ico(max(1, sub - (1 if DETAIL < .6 else 0))); off = r.uniform(-50, 50, 3); N = V.copy()
    if facet:
        d = np.full(len(V), 9.)
        for _ in range(int(9 + 5 * sub)):
            nn = r.normal(size=3); nn /= np.linalg.norm(nn); d = np.minimum(d, r.uniform(1 - facet, 1.) / np.maximum(N @ nn, 1e-3))
        V = N * np.minimum(1., d)[:, None]
    V = V * (1 + amp * noise3(N * freq + off, 1) + amp * .45 * noise3(N * freq * 2.6 + off, 2) + amp * .2 * noise3(N * freq * 6 + off, 3))[:, None]
    if flat_bottom is not None:
        keep = (V[F][:, :, 2] > flat_bottom).any(1); F = F[keep]; used, inv = np.unique(F, return_inverse=True); F = inv.reshape(-1, 3); V, N = V[used], N[used]
    rad = np.broadcast_to(np.asarray(radii, float), (3,)); P = V * rad; T = TILE_M[mat]
    # box-projected UVs, one axis per triangle
    tri = P[F]; fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); k = np.abs(fn).argmax(1); sg = np.sign(fn[np.arange(len(F)), k]); a, c = (k + 1) % 3, (k + 2) % 3; ii = np.arange(len(F))[:, None]; jj = np.arange(3)[None]
    U = np.stack([tri[ii, jj, a[:, None]] * sg[:, None], tri[ii, jj, c[:, None]]], -1) / T + r.random(2) + (k * .37)[:, None, None]
    up = np.clip(N[:, 2], 0, 1); C = np.stack([np.full(len(P), wet), np.clip(moss * (up * 1.1 + .3 * noise3(N * 3 + off, 7)), 0, 1), np.clip(grime * (.9 - .75 * up) + .1 * noise3(N * 4 + off, 8), 0, 1), np.full(len(P), r.random())], 1)
    Rm = np.eye(3) if R is None else np.asarray(R, float)
    if spin: Rm = Rm @ rot("z", r.uniform(0, 6.283))
    return b.add(P @ Rm.T + np.asarray(pos, float), F, U, np.clip(C, 0, 1), mat)

def field(b, x0, x1, y0, y1, step, zfn, mat, cfn=None, uv_off=(0, 0), skirt=0., xs=None, ys=None, seed=0):
    """Heightfield grid. zfn(X,Y)->Z; cfn(X,Y,Z)->(...,4) vertex colour; skirt = depth of a downward border wall."""
    xs = np.linspace(x0, x1, max(1, int(round((x1 - x0) / step * DETAIL))) + 1) if xs is None else xs; ys = np.linspace(y0, y1, max(1, int(round((y1 - y0) / step * DETAIL))) + 1) if ys is None else ys
    X, Y = np.meshgrid(xs, ys, indexing="ij"); Z = np.broadcast_to(np.asarray(zfn(X, Y), float), X.shape); V = np.stack([X, Y, Z], -1).reshape(-1, 3); nx, ny = X.shape
    C = np.broadcast_to(np.array([0, 0, .3, .5]), (len(V), 4)) if cfn is None else np.asarray(cfn(X, Y, Z), float).reshape(-1, 4)
    I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); T = TILE_M[mat]; uv = V[:, :2] / T + np.asarray(uv_off, float)
    b.add(V, F, uv[F], np.clip(C, 0, 1), mat)
    if skirt:
        for e in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]):
            top = V[e]; lo = top - (0, 0, skirt); m = len(e); s = np.r_[0, np.cumsum(np.hypot(*np.diff(top[:, :2], axis=0).T))]; k = np.arange(m - 1); f = np.stack([k + m, k + m + 1, k + 1, k], 1)
            uu = np.vstack([np.c_[s, top[:, 2]], np.c_[s, lo[:, 2]]]) / T; b.add(np.vstack([top, lo]), f, uu[f], np.vstack([C[e], C[e]]), mat)
    return b

def cap_tris(p):
    """Triangles of a flat outline: a fan for convex shapes, ear cutting (shortest cut first) when there is an inward corner."""
    n = len(p); k = np.arange(1, n - 1); fan = np.stack([0 * k, k, k + 1], 1); x2 = lambda u, v: u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]; s = 1. if x2(p, np.roll(p, -1, 0)).sum() >= 0 else -1.
    if n < 4 or (s * x2(p - np.roll(p, 1, 0), np.roll(p, -1, 0) - p)).min() > -1e-9: return fan
    ix, out = list(range(n)), []
    while len(ix) > 3:
        best = None
        for m in range(len(ix)):
            i, j, l = ix[m - 1], ix[m], ix[(m + 1) % len(ix)]
            if s * x2(p[j] - p[i], p[l] - p[j]) <= 1e-12: continue
            q = p[[o for o in ix if o not in (i, j, l)]]; e = np.stack([s * x2(p[b_] - p[a_], q - p[a_]) for a_, b_ in ((i, j), (j, l), (l, i))])
            if (e > -1e-12).all(0).any(): continue
            d = float(np.hypot(*(p[l] - p[i])))
            if best is None or d < best[0]: best = (d, m, (i, j, l))
        if best is None: return fan
        out.append(best[2]); del ix[best[1]]
    return np.array(out + [tuple(ix)])

def prism(b, poly, fr, depth, mat, seed=0, uvang=0., wet=0., moss=0., grime=.4, back=True, uv_off=None):
    """Plain extruded polygon (sharp edges, inward corners allowed): cores, hidden backing, panes, cut boards. Front at w=0, body towards -w."""
    p = np.asarray(poly, float); p = p if poly_area(p) > 0 else p[::-1]; n = len(p); O, R = fr; T = TILE_M[mat]; rg = np.random.default_rng(seed); o = rg.random(2) if uv_off is None else np.asarray(uv_off, float); ca, sa = math.cos(uvang), math.sin(uvang); W = np.array([[ca, sa], [-sa, ca]]); c = np.array([wet, moss, grime, rg.random()])
    cap = np.c_[p, np.zeros(n)]; f = cap_tris(p); u = (p @ W) / T + o; b.add(cap @ R.T + O, f, u[f], c, mat)
    if back: b.add((cap - (0, 0, depth)) @ R.T + O, f[:, ::-1], u[f[:, ::-1]], c, mat)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(p, -1, 0) - p, axis=1))]; i = np.arange(n); j = (i + 1) % n
    V = np.stack([np.c_[p, np.zeros(n)][i], np.c_[p, np.full(n, -depth)][i], np.c_[p, np.full(n, -depth)][j], np.c_[p, np.zeros(n)][j]], 1).reshape(-1, 3); f = np.arange(4 * n).reshape(-1, 4)
    u = np.stack([np.c_[s[i], 0 * i], np.c_[s[i], 0 * i - depth], np.c_[s[i + 1], 0 * i - depth], np.c_[s[i + 1], 0 * i]], 1) / T + o
    return b.add(V @ R.T + O, f, u, c, mat)

def wall_face(b, fr, stones, depth=.2, joint=.012, clip=None, mat=LIME, proud=.006, rr=.018, dome=.012, amp=.005, chips=.010, spacing=.034, moss=0., wet=0., min_area=.004, **k):
    """Lay courses() output on a wall plane. clip(poly)->poly|None trims stones around arches, slopes and openings."""
    for x0, x1, z0, z1, sid in stones:
        p = rect(x0, x1, z0, z1)
        if clip is not None: p = clip(p)
        if p is None: continue
        r = np.random.default_rng(sid); p = inset_poly(p, joint / 2 * r.uniform(.6, 1.5))
        if p is None or poly_area(p) < min_area: continue
        stone(b, p, fr, r.uniform(-proud, proud), depth, mat, sid, spacing, rr=rr * r.uniform(.7, 1.3), dome=dome * r.uniform(.4, 1.3), amp=amp, chips=chips, tilt=.02, wet=wet, moss=moss, **k)
    return b

# =====================================================================================
# 4. MATERIALS (Blender preview graph mirrors the Unreal recipe in the README)
# =====================================================================================
MAT_KIND = {}            # name -> "surface" (default) | "water" | "glass" | "masked"
MAT_COLOR = {}           # flat colour for texture-less materials

FITTED = set()                                              # sheets that fill one field (UV 0 to 1) instead of tiling
PICTURES = FITTED                                          # the same set under the name used by Batch_076 and Batch_082
def register_material(name, tile_m, builder=None, kind="surface", color=(.5, .5, .5)):
    """Add a batch-specific material. builder(out_dir) must write T_BM_<X>_BC/N/ORM.png for a material called M_BM_<X>."""
    TILE_M[name] = float(tile_m); MAT_KIND[name] = kind; MAT_COLOR[name] = color
    if builder: TEXTURE_BUILDERS[name.replace("M_BM_", "", 1)] = builder
    return name

register_material(WATER, 1., kind="water", color=(.02, .035, .035))

def tex_files(mat): k = mat.replace("M_BM_", "", 1); return {s: f"T_BM_{k}_{s}.png" for s in ("BC", "N", "ORM")} if k in TEXTURE_BUILDERS else {}

def get_material(name, texdir):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; P = next(n for n in N if n.type == "BSDF_PRINCIPLED"); kind = MAT_KIND.get(name, "surface"); files = tex_files(name)
    m.diffuse_color = (*MAT_COLOR.get(name, (.5, .5, .5)), 1)
    if not files:
        P.inputs["Base Color"].default_value = (*MAT_COLOR.get(name, (.5, .5, .5)), 1); P.inputs["Roughness"].default_value = .06 if kind in ("water", "glass") else .7
        if kind in ("water", "glass"): P.inputs["Transmission Weight"].default_value = .97 if kind == "glass" else .55; P.inputs["IOR"].default_value = 1.333 if kind == "water" else 1.45
        return m
    def img(f, srgb):
        n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(texdir, f), check_existing=True); n.image.colorspace_settings.name = "sRGB" if srgb else "Non-Color"; return n
    def math_(op, a, b=None, clamp=False):
        n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        for i, x in enumerate((a, b)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: L.new(x, n.inputs[i])
        return n.outputs[0]
    def mixc(f, a, b, mode="MIX"):
        n = N.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = mode
        for s, x in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)):
            if hasattr(x, "links") or hasattr(x, "is_output"): L.new(x, s)
            else: s.default_value = x
        return n.outputs[2]
    bc, nm, orm = img(files["BC"], True), img(files["N"], False), img(files["ORM"], False)
    vc = N.new("ShaderNodeVertexColor"); vc.layer_name = "Col"; sep = N.new("ShaderNodeSeparateColor"); L.new(vc.outputs[0], sep.inputs[0]); wet, moss, grime = sep.outputs; rnd = vc.outputs[1]
    so = N.new("ShaderNodeSeparateColor"); L.new(orm.outputs[0], so.inputs[0])
    tint = math_("ADD", math_("MULTIPLY", rnd, .42), .78); c = mixc(1., bc.outputs[0], tint, "MULTIPLY"); c = mixc(math_("MULTIPLY", grime, .55, True), c, mixc(1., c, (.42, .36, .29, 1), "MULTIPLY"))
    rough = so.outputs[1]
    if "Moss" in TEXTURE_BUILDERS and name != MOSS and os.path.exists(os.path.join(texdir, "T_BM_Moss_BC.png")):
        mb = img("T_BM_Moss_BC.png", True); lum = N.new("ShaderNodeRGBToBW"); L.new(mb.outputs[0], lum.inputs[0])
        mk = math_("MULTIPLY", math_("SUBTRACT", math_("ADD", moss, math_("MULTIPLY", lum.outputs[0], 1.6)), .42), 3.2, True); mk = math_("MULTIPLY", mk, math_("GREATER_THAN", moss, .02)); c = mixc(mk, c, mb.outputs[0])
    c = mixc(math_("MULTIPLY", wet, .62, True), c, mixc(1., c, (.36, .36, .38, 1), "MULTIPLY"))
    ao = mixc(.7, (1, 1, 1, 1), so.outputs[0]); c = mixc(1., c, ao, "MULTIPLY"); L.new(c, P.inputs["Base Color"])
    L.new(math_("SUBTRACT", rough, math_("MULTIPLY", wet, .62), True), P.inputs["Roughness"]); L.new(so.outputs[2], P.inputs["Metallic"])
    sn = N.new("ShaderNodeSeparateColor"); L.new(nm.outputs[0], sn.inputs[0]); cn = N.new("ShaderNodeCombineColor"); L.new(sn.outputs[0], cn.inputs[0]); L.new(math_("SUBTRACT", 1., sn.outputs[1]), cn.inputs[1]); L.new(sn.outputs[2], cn.inputs[2])
    nn = N.new("ShaderNodeNormalMap"); L.new(cn.outputs[0], nn.inputs["Color"]); L.new(nn.outputs[0], P.inputs["Normal"])      # DirectX green flipped back for Blender
    if kind == "masked": L.new(bc.outputs[1], P.inputs["Alpha"])
    return m

# =====================================================================================
# 5. BLENDER OBJECTS, CLIPPING, COLLISION, FBX
# =====================================================================================
def to_mesh(name, buf, texdir, clips=(), sharp=52.):
    """clips = [(point, outward_normal, cap_bool)]: geometry on the outward side is removed; cap closes cut stones."""
    V, F, U, C, M = buf.arrays(); me = bpy.data.meshes.new(name); tri = F[:, 3] < 0
    me.from_pydata(V.tolist(), [], [f[:3] if t else f for f, t in zip(F.tolist(), tri)])
    keep = np.ones(F.shape, bool); keep[tri, 3] = False; lv = F[keep]
    me.uv_layers.new(name="UVMap").data.foreach_set("uv", U[keep].astype(np.float32).ravel())
    me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER").data.foreach_set("color", C[lv].astype(np.float32).ravel())
    for m in buf.mats: me.materials.append(get_material(m, texdir))
    me.polygons.foreach_set("material_index", M.astype(np.int32)); me.polygons.foreach_set("use_smooth", np.ones(len(M), bool))
    bm = bmesh.new(); bm.from_mesh(me); uvl, cl = bm.loops.layers.uv["UVMap"], bm.loops.layers.float_color["Col"]
    for co, no, cap in clips:
        no = Vector(no).normalized(); co = Vector(co)
        g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=2e-6, plane_co=co, plane_no=no, clear_outer=True)
        if cap:
            ed = _closed_loops([e for e in g["geom_cut"] if isinstance(e, bmesh.types.BMEdge) and e.is_boundary])     # one open chain (a ground sheet) makes edgeloop_fill refuse every loop
            if ed:
                res = bmesh.ops.edgeloop_fill(bm, edges=ed); ax = no.orthogonal().normalized() if abs(no.z) > .9 else Vector((0, 0, 1)); bx = no.cross(ax)
                for f in res["faces"]:
                    if f.normal.dot(no) < 0: f.normal_flip()
                    nb = next((o for e in f.edges for o in e.link_faces if o is not f), None); f.smooth = True
                    if nb: f.material_index = nb.material_index
                    T = TILE_M[buf.mats[f.material_index]]
                    for l in f.loops:
                        l[uvl].uv = (l.vert.co.dot(bx) / T, l.vert.co.dot(ax) / T); src = next((k for k in l.vert.link_loops if k.face is not f), None)
                        if src: l[cl] = src[cl]
            for lo in _position_loops([e for e in g["geom_cut"] if e.is_valid and isinstance(e, bmesh.types.BMEdge) and e.is_boundary]):       # sharp boxes: their sides do not share corner points
                ax = no.orthogonal().normalized() if abs(no.z) > .9 else Vector((0, 0, 1)); bx = no.cross(ax); f = bm.faces.new([bm.verts.new(v.co) for v in lo]); f.normal_update(); f.smooth = False; f.material_index = lo[0].link_faces[0].material_index; T = TILE_M[buf.mats[f.material_index]]
                for l, v in zip(f.loops, lo): l[uvl].uv = (v.co.dot(bx) / T, v.co.dot(ax) / T); l[cl] = v.link_loops[0][cl]
                if f.normal.dot(no) < 0: f.normal_flip()
    bmesh.ops.dissolve_degenerate(bm, dist=2e-5, edges=bm.edges[:]); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bad = [f for f in bm.faces if f.calc_area() < 1e-9]
    if bad: bmesh.ops.delete(bm, geom=bad, context="FACES")
    loose = [v for v in bm.verts if not v.link_faces]
    if loose: bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bm.to_mesh(me); bm.free(); me.set_sharp_from_angle(angle=math.radians(sharp)); me.update(); no_zero_normals(me); return me

def no_zero_normals(me, custom=None):
    """The FBX exporter splits quads, and where smooth shading cancels out at a sharp fold a corner then gets a normal of length 0. This does the same split on a copy, and shades the faces round such corners flat. custom = corner normals to put back afterwards."""
    for _ in range(4):
        t = me.copy(); bm = bmesh.new(); bm.from_mesh(t); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.to_mesh(t); bm.free(); n = np.empty(len(t.loops) * 3, np.float32); t.corner_normals.foreach_get("vector", n); v = np.empty(len(t.loops), np.int32); t.loops.foreach_get("vertex_index", v); bpy.data.meshes.remove(t)
        bad = set(v[~(np.linalg.norm(n.reshape(-1, 3), axis=1) > .05)].tolist())
        if not bad: break
        for q in me.polygons:
            if q.use_smooth and not bad.isdisjoint(q.vertices): q.use_smooth = False
        if custom is not None: me.normals_split_custom_set(custom)
        me.update()

def _position_loops(edges, tol=5e-5):
    """Closed outlines among cut edges whose end points lie on each other without being joined. Returns lists of vertices in order; outlines that touch another one are left out."""
    out = []; by = {}
    for e in edges: by.setdefault(e.link_faces[0].material_index, []).append(e)
    for es in by.values():
        vs = list({v for e in es for v in e.verts}); P = np.array([v.co[:] for v in vs]); node = {}
        if len(vs) < 3: continue
        o = np.argsort(P @ np.array([.531, .627, .570])); first = np.arange(len(vs)); k = P @ np.array([.531, .627, .570])
        for a in range(len(o)):
            for c in range(a + 1, len(o)):
                if k[o[c]] - k[o[a]] > 2 * tol: break
                if np.abs(P[o[a]] - P[o[c]]).max() < tol: first[o[c]] = first[o[a]]
        for i, v in enumerate(vs):
            while first[i] != first[first[i]]: first[i] = first[first[i]]
            node[v] = int(first[i])
        adj = {}
        for e in es:
            a, c = (node[v] for v in e.verts)
            if a != c: adj.setdefault(a, []).append(c); adj.setdefault(c, []).append(a)
        seen = set()
        for s in adj:
            if s in seen: continue
            lo, st = [], [s]; seen.add(s)
            while st:
                a = st.pop(); lo.append(a)
                for c in adj[a]:
                    if c not in seen: seen.add(c); st.append(c)
            if len(lo) < 3 or any(len(adj[a]) != 2 for a in lo): continue
            r = [s, adj[s][0]]
            while len(r) < len(lo): r.append(next(c for c in adj[r[-1]] if c != r[-2]))
            out.append([vs[a] for a in r])
    return out

def _closed_loops(edges):
    """The edges that belong to closed outlines (every vertex joins exactly two of them)."""
    adj = {}
    for e in edges:
        for v in e.verts: adj.setdefault(v, []).append(e)
    seen, out = set(), []
    for v0 in adj:
        if v0 in seen: continue
        st, comp = [v0], []; seen.add(v0)
        while st:
            v = st.pop(); comp.append(v)
            for e in adj[v]:
                w = e.other_vert(v)
                if w not in seen: seen.add(w); st.append(w)
        if all(len(adj[v]) == 2 for v in comp): out += [e for v in comp for e in adj[v] if e.verts[0] is v]
    return out

def tile_clips(x0=None, x1=None, y0=None, y1=None, cap=False):
    out = []
    if x0 is not None: out.append(((x0, 0, 0), (-1, 0, 0), cap))
    if x1 is not None: out.append(((x1, 0, 0), (1, 0, 0), cap))
    if y0 is not None: out.append(((0, y0, 0), (0, -1, 0), cap))
    if y1 is not None: out.append(((0, y1, 0), (0, 1, 0), cap))
    return out

def box_hull(x0, x1, y0, y1, z0, z1): return [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]

def hull_mesh(name, pts):
    """Convex hull as a mesh. Blender's hull operator breaks on nearly flat point sets, so the result is measured and, if a point sticks out, made again with the points moved by up to a millimetre."""
    P = np.asarray(pts, float); g = np.random.default_rng(len(P)); best = None
    for k in range(14):
        bm = bmesh.new(); [bm.verts.new(p) for p in P + (g.uniform(-1, 1, P.shape) * min(.0002 + .0001 * k, .001) if k else 0)]; bm.verts.ensure_lookup_table(); r = bmesh.ops.convex_hull(bm, input=bm.verts[:])
        bmesh.ops.delete(bm, geom=list({v for v in r["geom_interior"] + r["geom_unused"] if isinstance(v, bmesh.types.BMVert)}), context="VERTS"); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.normal_update()
        fs = [(np.array(f.verts[0].co), np.array(f.normal)) for f in bm.faces if f.calc_area() > 1e-7]; dev = max((float(((P - p) @ n).max()) for p, n in fs), default=9.) + (9. if any(len(e.link_faces) != 2 for e in bm.edges) else 0.); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
        if best is None or dev < best[0]:
            if best: bpy.data.meshes.remove(best[1])
            best = (dev, me)
        else: bpy.data.meshes.remove(me)
        if best[0] < .002: break
    best[1].name = name; return best[1]

def export_fbx(path, objs):
    """Metres in Blender -> centimetres in the file with identity node transforms (what Unreal expects)."""
    bpy.ops.object.select_all(action="DESELECT"); keep = [(o, o.matrix_world.copy()) for o in objs]
    for o in objs: o.hide_set(False); o.matrix_world = Matrix.Identity(4); o.select_set(True)
    cut = []                                                          # an image wired straight into the shader would put this computer's folder path into the FBX: unplug, export, plug in again
    for m in {q.material for o in objs for q in o.material_slots if q.material and q.material.node_tree}:
        T = m.node_tree; cut += [(T, l.from_socket, l.to_socket) for l in T.links if l.to_node.type == "BSDF_PRINCIPLED"]; [T.links.remove(l) for l in list(T.links) if l.to_node.type == "BSDF_PRINCIPLED"]
    bpy.context.view_layer.objects.active = objs[0]; bpy.context.view_layer.update()
    bpy.ops.export_scene.fbx(filepath=path, check_existing=False, use_selection=True, object_types={"MESH"}, apply_unit_scale=True, apply_scale_options="FBX_SCALE_NONE", global_scale=1.,
        use_space_transform=True, bake_space_transform=True, axis_forward="-Z", axis_up="Y", use_mesh_modifiers=True, mesh_smooth_type="FACE", use_triangles=True, use_tspace=False,
        colors_type="LINEAR", prioritize_active_color=True, use_custom_props=False, bake_anim=False, path_mode="STRIP", embed_textures=False, use_metadata=False, batch_mode="OFF")
    for T, a, b in cut: T.links.new(a, b)
    for o, m in keep: o.matrix_world = m

def mesh_stats(me):
    n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); me.calc_loop_triangles(); t = len(me.loop_triangles); ti = np.empty(t * 3, np.int32); me.loop_triangles.foreach_get("vertices", ti)
    h = hashlib.sha256(np.round(v * 1e4).astype(np.int64).tobytes() + ti.tobytes()).hexdigest()
    return v, t, h

# =====================================================================================
# 6. PREVIEWS
# =====================================================================================
def setup_render(w=1280, h=800, samples=40, threads=2):
    """Fixed-sun look: low amber key from +X/-Y, cool sky fill. Preview only, not an in-engine capture."""
    s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.cycles.transparent_max_bounces = 48; s.cycles.seed = 1
    s.render.threads_mode = "FIXED"; s.render.threads = threads; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100; s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"; s.view_settings.exposure = .75
    w_ = bpy.data.worlds.new("W"); s.world = w_; w_.use_nodes = True; nt = w_.node_tree; bg = next(n for n in nt.nodes if n.type == "BACKGROUND"); gc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); rp = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(gc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs[0]); e = rp.color_ramp.elements
    e[0].position, e[0].color = .0, (.66, .55, .46, 1); e[1].position, e[1].color = .55, (.22, .33, .50, 1); bg.inputs[1].default_value = .85
    if "PV_Sun" not in bpy.data.objects:
        l = bpy.data.lights.new("PV_Sun", "SUN"); l.energy = 6.0; l.angle = math.radians(1.6); l.color = (1., .74, .48); o = bpy.data.objects.new("PV_Sun", l); s.collection.objects.link(o); o.rotation_euler = Vector((-.62, .55, -.42)).to_track_quat("-Z", "Y").to_euler()
        cam = bpy.data.objects.new("PV_Cam", bpy.data.cameras.new("PV_Cam")); cam.data.lens = 32; s.collection.objects.link(cam); s.camera = cam
        g = Buf(); field(g, -60, 60, -60, 60, 120, lambda X, Y: 0 * X, EARTH); me = bpy.data.meshes.new("PV_Ground"); me.from_pydata(g.V[0].tolist(), [], g.F[0].tolist()); m = bpy.data.materials.new("PV_Grey"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.20, .20, .185, 1); p.inputs["Roughness"].default_value = .95; me.materials.append(m); o = bpy.data.objects.new("PV_Ground", me); s.collection.objects.link(o)
        # 1.75 m scale figure and 1 m cube, neutral grey
        r = Buf(); TILE_M["PV"] = 1.; tube(r, [(0, 0, z) for z in np.linspace(0, 1.46, 30)], np.interp(np.linspace(0, 1.46, 30), [0, .1, .85, 1.0, 1.35, 1.46], [.10, .12, .16, .15, .19, .07]), "PV", 28); blob(r, (0, 0, 1.62), (.095, .10, .13), "PV", 1, 4, amp=0.)
        q = Buf(); block(q, (1, 1, 1), (0, 0, .5), mat="PV", r=.004, amp=0., step=.5)
        for nm, bb in (("PV_Figure", r), ("PV_Cube1m", q)):
            V, F, *_ = bb.arrays(); me = bpy.data.meshes.new(nm); me.from_pydata(V.tolist(), [], [[i for i in f if i >= 0] for f in F.tolist()]); me.shade_smooth(); me.set_sharp_from_angle(angle=.9); mm = bpy.data.materials.get("PV_Ref") or bpy.data.materials.new("PV_Ref"); mm.use_nodes = True; next(n for n in mm.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].default_value = (.32, .33, .35, 1); me.materials.append(mm); o = bpy.data.objects.new(nm, me); s.collection.objects.link(o)

def frame_preview(objs, path, az=-125., eye=1.65, lens=32, ground=True, refs=True, ground_z=None, fill=.80, target_z=None, bounds=None):
    """Eye-level render of objs only. az = camera azimuth in degrees around the asset (0 = +X). refs places the 1.75 m figure and 1 m cube."""
    s = bpy.context.scene; show = set(o.name for o in objs); lo, hi = np.full(3, 9e9), np.full(3, -9e9)
    for o in objs:
        for c in o.bound_box: p = np.array(o.matrix_world @ Vector(c)); lo, hi = np.minimum(lo, p), np.maximum(hi, p)
    if bounds: lo, hi = (np.array(q, float) + np.array(objs[0].matrix_world.translation) for q in bounds)      # given in the coordinates of the piece itself
    c, ext = (lo + hi) / 2, hi - lo; gz = lo[2] if ground_z is None else ground_z
    for o in s.objects:
        if o.type == "MESH": o.hide_render = not (o.name in show or (ground and o.name == "PV_Ground") or (refs and o.name in ("PV_Figure", "PV_Cube1m")))
    G = bpy.data.objects["PV_Ground"]; G.location = (c[0], c[1], gz); a = math.radians(az); d = np.array([math.cos(a), math.sin(a)]); side = np.array([-d[1], d[0]]); rad = np.hypot(ext[0], ext[1]) / 2; edge = abs(ext[0] / 2 * side[0]) + abs(ext[1] / 2 * side[1])
    bpy.data.objects["PV_Figure"].location = (*(c[:2] + side * (edge + .35)), gz); q = bpy.data.objects["PV_Cube1m"]; q.location = (*(c[:2] - side * (edge + .75)), gz); q.rotation_euler = (0, 0, a)
    cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; half_w = edge + (1.35 if refs else .1); half_h = max(ext[2], 1.8 if refs else .1) / 2; asp = s.render.resolution_y / s.render.resolution_x; tanh = 18 / lens
    dist = max(half_w / tanh, half_h / (tanh * asp)) * fill + (abs(ext[0] / 2 * d[0]) + abs(ext[1] / 2 * d[1])); dist = max(dist, .6); tz = (lo[2] + ext[2] * (.45 if ext[2] < 2.2 else .49) if ext[2] > .5 else hi[2]) if target_z is None else target_z
    if not refs and not bounds:                                     # step back until the whole piece is inside the picture
        q = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
        for _ in range(60):
            p = np.array([*(c[:2] + d * dist), gz + eye]); f = np.array([c[0], c[1], tz]) - p; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); w = (q - p) @ f; h = (q - p) @ r / w / tanh; v = (q - p) @ np.cross(r, f) / w / (tanh * asp)
            if w.min() > 0 and max(np.abs(h).max(), np.abs(v).max()) < .97: break
            tz += .3 * (v.max() + v.min()) / 2 * dist * tanh * asp; dist *= 1.02
    pos = Vector((*(c[:2] + d * dist), gz + eye)); cam.location = pos; cam.rotation_euler = (Vector((c[0], c[1], tz)) - pos).to_track_quat("-Z", "Y").to_euler(); s.render.filepath = path; bpy.ops.render.render(write_still=True)

def closeup(obj, path, az=-125., dist=1.5, pitch=32., at=None, lens=40):
    """Material/bevel inspection view of one object. at = local point to look at (default: top centre of the bounds)."""
    s = bpy.context.scene
    for o in s.objects:
        if o.type == "MESH": o.hide_render = o is not obj
    bb = np.array([c[:] for c in obj.bound_box]); p = np.array([*(bb.min(0) + bb.max(0))[:2] / 2, bb.max(0)[2]]) if at is None else np.asarray(at, float); t = obj.matrix_world @ Vector(p); a, e = math.radians(az), math.radians(pitch)
    cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.location = t + Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * dist; cam.rotation_euler = (t - cam.location).to_track_quat("-Z", "Y").to_euler(); s.render.filepath = path; bpy.ops.render.render(write_still=True)

def contact_sheet(paths, out, cols=4, w=480, h=300):
    rows = math.ceil(len(paths) / cols); S = np.full((rows * h, cols * w, 3), 28, np.uint8)
    for i, p in enumerate(paths):
        im = bpy.data.images.load(p, check_existing=False); im.scale(w, h); a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1, :, :3]; r, c = divmod(i, cols); S[r * h:(r + 1) * h, c * w:(c + 1) * w] = (np.clip(a, 0, 1) * 255).astype(np.uint8); bpy.data.images.remove(im)
    write_png(out, S)

# =====================================================================================
# 7. BATCH DRIVER
# =====================================================================================
PROVENANCE = "Original procedural work generated by generator.py + orra_core.py (numpy/bpy). No external meshes, scans, photos, fonts or third-party textures."
UNVERIFIED = ["Unreal Engine import, Nanite build, collision and in-engine look (no Unreal in the build environment)"]

def catalog_ids(n):
    """ORRA number -> (asset_id, family_id, variant_id); the catalog is 500 families x 6 variants in blocks of 500."""
    return f"ORRA-{n:04d}", f"F{(n - 1) % 500 + 1:03d}", f"V{(n - 1) // 500 + 1}"

class Batch:
    """Usage: b = Batch("Batch_001", "title", __file__); b.add(101, "CobbleRoad_A", "Catalog name", "Category", fn, ...); b.run()
    fn(seed) returns dict(buf=Buf, clips=[...], hulls=[point lists], module=(x,y,z)|None, tiles=("x","y"), connections=[(name,pos,dir)], pivot=str, notes=str, view=dict)"""
    def __init__(s, batch, title, file, grid=.5):
        s.batch, s.title, s.grid, s.items = batch, title, grid, []; a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ([] if bpy.app.background and sys.argv[0].endswith("blender") else sys.argv[1:])
        p = argparse.ArgumentParser(); p.add_argument("--out", default=os.path.dirname(os.path.abspath(file))); p.add_argument("--only", default=""); p.add_argument("--skip-textures", action="store_true"); p.add_argument("--detail", type=float, default=1.); p.add_argument("--previews", action="store_true"); p.add_argument("--closeups", action="store_true"); p.add_argument("--no-fbx", action="store_true"); p.add_argument("--samples", type=int, default=40); p.add_argument("--threads", type=int, default=2)
        s.a = p.parse_args(a); set_detail(s.a.detail); s.out = os.path.abspath(s.a.out)
        for d in ("source", "meshes", "textures", "previews", "validation", "licences"): os.makedirs(f"{s.out}/{d}", exist_ok=True)
    def add(s, num, desc, asset_name, category, fn, role="primary", priority="P1_Map_Core", lod="Nanite on, no manual LODs", **kw):
        s.items.append(dict(num=num, desc=desc, asset_name=asset_name, category=category, fn=fn, role=role, priority=priority, lod=lod, kw=kw))
    def textures(s, mats):
        for m in sorted(set(mats) | {MOSS}):
            f = tex_files(m)
            if f and not (s.a.skip_textures and all(os.path.exists(f"{s.out}/textures/{x}") for x in f.values())): print("texture", m, flush=True); TEXTURE_BUILDERS[m.replace("M_BM_", "", 1)](f"{s.out}/textures")
    def run(s):
        bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.unit_settings.system = "METRIC"; sc.unit_settings.scale_length = 1.
        only = {int(x) for x in s.a.only.split(",") if x.strip().isdigit()}; names = {x.strip() for x in s.a.only.split(",") if x.strip() and not x.strip().isdigit()}; items = [i for i in s.items if not (only or names) or i["num"] in only or i["desc"] in names]
        built = []
        for it in items:
            aid, fam, var = catalog_ids(it["num"]); it["name"] = f"{aid}_{it['desc']}"; it["seed"] = key_seed(aid, it["desc"]); d = it["fn"](it["seed"], **it["kw"]); built.append((it, d))
        s.textures([m for _, d in built for m in d["buf"].mats]); td = f"{s.out}/textures"; entries = []; cx = 0.; objs = {}
        if not only and not names:
            q = Buf(); TILE_M.setdefault("PV", 1.); block(q, (1, 1, 1), (0, 0, .5), mat=next((m for m in (LIME, TIMBER, "M_BM_KitchenTimber") if os.path.exists(f"{td}/{tex_files(m)['BC']}")), LIME), r=.001, step=1., amp=0., grime=0.); me = to_mesh("ORRA_REF_Cube1m", q, td); o = bpy.data.objects.new(me.name, me); sc.collection.objects.link(o); export_fbx(f"{s.out}/meshes/ORRA_REF_Cube1m.fbx", [o]); bpy.data.objects.remove(o)
        for it, d in built:
            nm = it["name"]; aid, fam, var = catalog_ids(it["num"]); me = to_mesh(nm, settle(d["buf"], log=nm, edges=[("xyz".index(a), v) for a in d.get("tiles") or () for v in (0., d["module"]["xyz".index(a)])]), td, d.get("clips", ()), d.get("sharp", 52.)); o = bpy.data.objects.new(nm, me); col_ = bpy.data.collections.new(nm); sc.collection.children.link(col_); col_.objects.link(o); hs = []
            for k, pts in enumerate(d.get("hulls", ())): hm = hull_mesh(f"UCX_{nm}_{k:02d}", pts); h = bpy.data.objects.new(hm.name, hm); h.display_type = "WIRE"; h.hide_render = True; col_.objects.link(h); hs.append(h)
            v, t, gh = mesh_stats(me); lo, hi = v.min(0), v.max(0)
            if not np.isfinite(v).all(): raise ValueError(f"{nm}: mesh has invalid coordinates")
            if not s.a.no_fbx: export_fbx(f"{s.out}/meshes/{nm}.fbx", [o] + hs)
            cx += 0 if not entries else .8; dx = cx - float(lo[0])
            for q in [o] + hs: q.location = (dx, 0, 0)
            bpy.context.view_layer.update()                          # without this the first preview of a run could be off-centre
            cx += float(hi[0] - lo[0]); objs[nm] = o; r4 = lambda a: [round(float(x), 4) for x in a]
            entries.append(dict(asset_id=aid, family_id=fam, variant_id=var, role=it["role"], name=nm, asset_name=it["asset_name"], category=it["category"], priority=it["priority"], kind="static_mesh",
                files=dict(fbx=f"meshes/{nm}.fbx", blend=f"source/{s.batch}.blend", preview=f"previews/{nm}.png"), dimensions_m=r4(hi - lo), bounds_min_m=r4(lo), bounds_max_m=r4(hi),
                snap=dict(grid_m=d.get("grid", s.grid), module_m=list(d["module"]) if d.get("module") else None, tiles_along=list(d.get("tiles", ())), connections=[dict(name=n, pos_m=list(p), dir=list(q)) for n, p, q in d.get("connections", ())]),
                pivot=d.get("pivot", "module origin at z = 0 grade"), material_slots=list(d["buf"].mats), uv_sets=["UVMap"], triangles=t, vertices=len(v), geometry_sha256=gh, collision=dict(type="UCX convex hulls" if hs else "none", hulls=len(hs)), lod=d.get("lod", it["lod"]), provenance=PROVENANCE, seed=it["seed"], status="generated", unverified=UNVERIFIED, notes=d.get("notes", "")))
            print(f"{nm}: {t} tris, dims {r4(hi - lo)}, hulls {len(hs)}", flush=True)
        s.write(entries, bool(only or names))
        if not only and not names:
            for i in bpy.data.images:
                if i.filepath: i.filepath = "//../textures/" + os.path.basename(i.filepath)
            bpy.ops.wm.save_as_mainfile(filepath=f"{s.out}/source/{s.batch}.blend", compress=True, check_existing=False)
        if s.a.previews:
            setup_render(samples=s.a.samples, threads=s.a.threads)
            for it, d in built: frame_preview([objs[it["name"]]], f"{s.out}/previews/{it['name']}.png", **d.get("view", {})); print("preview", it["name"], flush=True)
            if s.a.closeups:
                for it, d in built: closeup(objs[it["name"]], f"{s.out}/previews/{it['name']}_detail.png", **d.get("close", {}))
            ps = [f"{s.out}/previews/{e['name']}.png" for e in s.manifest["assets"]]; ps = [p for p in ps if os.path.exists(p)]; contact_sheet(ps, f"{s.out}/previews/_contact_sheet.png")
        return objs
    def write(s, entries, partial):
        mp = f"{s.out}/manifest.json"
        if partial and os.path.exists(mp):
            old = json.load(open(mp, encoding="utf-8"))["assets"]; new = {e["name"]: e for e in entries}; entries = [new.pop(e["name"], e) for e in old] + list(new.values()); order = {f"{catalog_ids(i['num'])[0]}_{i['desc']}": k for k, i in enumerate(s.items)}; entries = sorted([e for e in entries if e["name"] in order], key=lambda e: order[e["name"]])
        mats = sorted({m for e in entries for m in e["material_slots"]}); ML = []
        for m in mats:
            f = tex_files(m); px = 0
            if f and os.path.exists(f"{s.out}/textures/{f['BC']}"):
                with open(f"{s.out}/textures/{f['BC']}", "rb") as fh: px = struct.unpack(">I", fh.read(20)[16:20])[0]
            ML.append(dict(name=m, kind=MAT_KIND.get(m, "surface"), tile_size_m=None if m in FITTED else TILE_M[m], texture_px=px, textures={k: f"textures/{v}" for k, v in f.items()}, notes=("One sheet per field (UV 0 to 1), does not tile. " if m in FITTED else "") + "BC sRGB on; N DirectX (Normalmap compression, sRGB off); ORM = AO/Roughness/Metallic (Masks, sRGB off)" if f else "No textures: build in Unreal per README"))
        s.manifest = dict(schema="orra-batch-manifest/1", batch=s.batch, title=s.title, generator=dict(file="generator.py", core="orra_core.py", core_version=CORE_VERSION, blender=bpy.app.version_string, detail=DETAIL, command="python generator.py --previews   (or: blender -b --factory-startup -P generator.py -- --previews)"), units="m",
            axes="Blender Z-up, metres. FBX: centimetres, Y-up, identity node transforms. Expected in Unreal: X = Blender X, Y = -Blender Y, Z = Z.", vertex_color=dict(name="Col", R="wetness", G="moss/organic", B="grime/cavity", A="per-piece random"), materials=ML, assets=entries)
        json.dump(s.manifest, open(mp, "w", encoding="utf-8"), indent=1, default=lambda o: o.item()); import csv
        with open(f"{s.out}/status.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow("asset_id name role priority status triangles fbx unreal".split()); [w.writerow([e["asset_id"], e["name"], e["role"], e["priority"], e["status"], e["triangles"], e["files"]["fbx"], "unverified"]) for e in entries]
        open(f"{s.out}/licences/PROVENANCE.md", "w", encoding="utf-8").write(f"# Provenance - {s.batch}\n\n{PROVENANCE}\n\nThird-party content used: none.\n")
