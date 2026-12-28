"""Original sky panorama (equirectangular), low sun at the middle of the picture: broken violet cloud deck, amber light round the sun.  python make_sky.py out_BC.png [width]
Writes the picture (sRGB, highlights rolled off) and beside it out_HDR.hdr (Radiance, linear, half the width, sun disc up to 7) for a sky light."""
import sys, math, numpy as np
from PIL import Image
W = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; H = W // 2; SUN = math.radians(7.0)
def lattice(seed, n=256): return np.random.default_rng(seed).random((n, n)).astype(np.float32)
def noise(x, y, seed):
    L = lattice(seed); n = len(L); i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; u, v = u * u * u * (u * (u * 6 - 15) + 10), v * v * v * (v * (v * 6 - 15) + 10); i, j, i1, j1 = i % n, j % n, (i + 1) % n, (j + 1) % n
    return (L[j, i] * (1 - u) + L[j, i1] * u) * (1 - v) + (L[j1, i] * (1 - u) + L[j1, i1] * u) * v
def fbm(x, y, seed, oc, gain=.5, billow=False):
    s, a, t = 0., 1., 0.
    for k in range(oc):
        q = noise(x + 17.3 * k, y - 9.1 * k, seed + k); q = 1 - np.abs(2 * q - 1) if billow else q; s = s + a * q; t += a; a *= gain; x, y = 2.03 * (x * .8 - y * .6), 2.03 * (x * .6 + y * .8)
    return s / t
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); mix = lambda A, B, t: A + (B - A) * t[..., None]; C = lambda *v: np.array(v, np.float32)
out = np.zeros((H, W, 3), np.float32); az = (np.arange(W) + .5) / W * 2 * math.pi - math.pi
for r0 in range(0, H, 256):
    el = math.pi / 2 - (np.arange(r0, min(H, r0 + 256)) + .5) / H * math.pi; E, A = np.meshgrid(el, az, indexing="ij"); E, A = E.astype(np.float32), A.astype(np.float32); z = np.sin(E); x, y = np.cos(E) * np.cos(A), np.cos(E) * np.sin(A)          # x points at the sun
    cs = x * math.cos(SUN) + z * math.sin(SUN); ang = np.arccos(np.clip(cs, -1, 1)); near, wide = np.exp(-(ang / .30) ** 1.3), np.exp(-(ang / 1.05) ** 1.6); up = np.clip(z, 0, 1)
    sky = mix(mix(np.broadcast_to(C(.40, .29, .37), z.shape + (3,)), C(.185, .180, .34), sm(.02, .42, up)), C(.090, .105, .235), sm(.35, 1., up)); sky = mix(sky, C(1.05, .60, .30), .92 * wide * np.exp(-(up / .20) ** 1.2)); sky = mix(sky, C(1.5, .95, .46), .9 * near)
    zz = np.maximum(z, 0) + .075; u, v = x / zz, y / zz; warp, warp2 = fbm(u * .5, v * .5, 40, 3) - .5, fbm(u * 1.6, v * 1.6, 45, 3) - .5; uu, vv = u * .46 + .30 * warp + .10 * warp2, v * .40 - .26 * warp + .10 * warp2; k = np.maximum(np.hypot(x, y), .05)
    def dens(o, oc): a, b = uu + o * x / k, vv + o * y / k * .8; m = fbm(a, b, 3, 2, .5); return .56 * m + .28 * fbm(a * 3.1, b * 3.1, 7, oc, .56, True) + .16 * fbm(a * 9.7, b * 9.7, 11, oc, .6, True)
    d = dens(0., 5); big = fbm(u * .13 + 3, v * .13, 60, 2); thr = .548 - .22 * (big - .5) - .02 * sm(.45, .1, up) + .03 * sm(.6, 1., up); den = sm(thr - .02, thr + .055, d); lit = np.clip((d - dens(.11, 4)) * 5.5 + .40, 0, 1); lit2 = np.clip((d - dens(.035, 5)) * 9. + .45, 0, 1); lit = .55 * lit + .45 * lit2
    thick = sm(thr + .02, thr + .17, d); body = mix(np.broadcast_to(C(.25, .205, .335), z.shape + (3,)), C(.088, .088, .170), thick); glow = np.clip(.26 + .95 * wide + 1.1 * near, 0, 1.6); edge = mix(np.broadcast_to(C(.56, .41, .51), z.shape + (3,)), C(1.45, .74, .36), np.clip(1.15 * wide + .2 * near, 0, 1)); cl = mix(body, edge, np.clip(lit * (1 - .50 * thick) * (.35 + .80 * np.clip(glow, 0, 1)) * 1.15, 0, 1)); cl = mix(cl, C(1.5, .85, .42), .50 * near)
    sky = mix(sky, cl, den * (1 - .80 * np.exp(-(up / .035) ** 1.5)) * .97)
    q = fbm(u * .55 + .8 * warp + 8, v * 2.6 + 1.6 * warp, 80, 6, .6); st = sm(.52, .74, q) * sm(.42, .60, fbm(u * .22, v * .22, 90, 2)) * sm(.04, .16, up) * (1 - den); sky = mix(sky, mix(np.broadcast_to(C(.50, .38, .50), z.shape + (3,)), C(1.2, .66, .40), wide), .38 * st)                                   # thin high veils
    sky = sky + np.exp(-(ang / .016) ** 4)[..., None] * C(6., 4.3, 2.2) + np.exp(-(ang / .07) ** 1.4)[..., None] * C(.75, .45, .18)
    low = mix(np.broadcast_to(C(.40, .30, .36), z.shape + (3,)), C(.95, .56, .30), .9 * wide); sky = mix(sky, low, np.where(z < 0, 1., np.exp(-(up / .022) ** 1.2) * .85)); sky = np.where((z < 0)[..., None], low * (1 - .55 * sm(0, -.6, z))[..., None], sky); out[r0:r0 + len(el)] = sky
def write_hdr(path, a):
    """Radiance RGBE, flat scan lines."""
    a = np.maximum(a, 0); m = a.max(-1); f, e = np.frexp(np.maximum(m, 1e-9)); k = np.where(m > 1e-9, f * 256. / np.maximum(m, 1e-9), 0); px = np.concatenate([np.clip(a * k[..., None], 0, 255), (e + 128)[..., None]], -1).astype(np.uint8); px[m <= 1e-9] = 0
    with open(path, "wb") as fh: fh.write(b"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n" % a.shape[:2]); fh.write(px.tobytes())
write_hdr(sys.argv[1].replace("_BC.png", "_HDR.hdr"), out.reshape(H // 2, 2, W // 2, 2, 3).mean((1, 3)))
t = np.clip(out, 0, None); t = np.where(t > .8, .8 + .2 * (1 - np.exp(-(t - .8) / .2)), t); s = np.where(t <= .0031308, t * 12.92, 1.055 * np.power(np.maximum(t, 1e-6), 1 / 2.4) - .055); Image.fromarray((np.clip(s, 0, 1) * 255 + .5).astype(np.uint8)).save(sys.argv[1])
