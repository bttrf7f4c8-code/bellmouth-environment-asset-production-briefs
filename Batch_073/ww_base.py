"""Shared parts of Batch_073 (water works): brick of the stack, the rising joint of cut bays, pipe collars, small helpers."""
from lm_base import *
A = np.array
def tex_slate_dark(out, n=1024):
    """Blackened iron with stove polish, 1 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 1021), fbm(n, 22, 22, 5, 1022), fbm(n, 160, 160, 2, 1023); w = sstep(.10, .5, lo + mid * .5); t = np.clip(.45 + .25 * lo + .2 * mid + .1 * fine, 0, 1); rgb = ramp(t, [(0, (.040, .041, .043)), (.6, (.082, .083, .085)), (1, (.150, .145, .140))]); finish(out, "StovePolish", 1., mix(rgb, col(.20, .125, .080), w * .28), mid * .35 + fine * .25, .44 + .16 * w + .05 * fine, .85 - .4 * w, ao_px=(2, 5))
def tex_varnish(out, n=1024):
    """Varnished cabin timber, warm red-brown, grain along U, duller where the sun has eaten the varnish, 1 m."""
    dv = (fbm(n, 2, 4, 3, 2401) * .020).astype(np.float32); g = warp(fbm(n, 2, 46, 4, 2402, .6), 0, dv); f = warp(fbm(n, 3, 210, 2, 2403), 0, dv); lo, mid = fbm(n, 3, 4, 5, 2404), fbm(n, 9, 26, 5, 2405); t = np.clip(.50 + .30 * g + .20 * f + .22 * lo, 0, 1); rgb = ramp(t, [(0, (.150, .066, .036)), (.5, (.330, .160, .082)), (1, (.500, .275, .145))]); dull = sstep(.22, .55, lo * .8 + mid * .5)
    finish(out, "TimberVarnished", 1., mix(rgb, col(.46, .33, .22), dull * .45), g * .22 + f * .12, .26 + .34 * dull + .05 * mid, ao_px=(2, 5))
VARN = register_material("M_BM_TimberVarnished", 1., tex_varnish)            # the same maps as in Batches 024 and 058
STOVE = register_material("M_BM_StovePolish", 1., tex_slate_dark)               # near-black iron and soot, the same maps as in Batches 010, 012 and 071
YS, SB, TOPZ = 6.85, -4.40, -.30                             # outer face of the sea base from the centre line of the hall, foot below the sea bed, underside of the ledge stones
HS_ = [.41] * 10; ZS_ = [round(SB + .41 * i, 4) for i in range(11)]
OR, OF = .46, .60                                            # outfall pipe: radius, flange radius
def fill(b, fr, r, w=0., t=.02): a, c, d, e = r; (c - a > .01 and e - d > .01) and prism(b, [(a, d), (c, d), (c, e), (a, e)], (at(fr, 0, 0, w), fr[1]), t, GRIT, 7, grime=.95)
def ledge_stones(b, xs, y0, y1, seed, z0=TOPZ, z1=0., moss=.2, along=0):
    """Covering stones between the joints xs; y0..y1 = depth. along = 1: the row runs along Y."""
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): p, q = ((c - a - .008, y1 - y0, z1 - z0), ((a + c) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); hew(b, p if not along else (p[1], p[0], p[2]), q if not along else (q[1], q[0], q[2]), I3, LIME, key_seed(seed, i), r=.030, amp=.007, chips=.026, moss=moss, grime=.55)
def mooring_ring(b, fr, u, v, seed, R=.15):
    ring(b, at(fr, u, v - .15, .11), R, .021, fr[1][:, 2] * .35 + V(0, 0, 1), IRON, seed, 24, 8); lathe(b, [(0, 0), (.09, 0), (.09, .02), (0, .035)], at(fr, u, v, .012), fr[1][:, 2], 14, IRON, seed + 1); ring(b, at(fr, u, v, .055), .045, .016, (0, 0, 1), IRON, seed + 2, 14, 6)
def rungs(b, fr, u, z0, z1, pitch=.30): [tube(b, [at(fr, u - .21, z, -.03), at(fr, u - .21, z, .15), at(fr, u - .19, z, .17), at(fr, u + .19, z, .17), at(fr, u + .21, z, .15), at(fr, u + .21, z, -.03)], .013, IRON, 7, 5) for z in np.arange(z0, z1, pitch)]
def spline3(P, n): return spline(P, n)
def main_flange_pair(b, c, d, seed, r=PR, R=FR_, n=12, **k):
    """Bolted joint in the middle of a run: two flanges face to face."""
    d = unit(d); flange(b, c, d, r, R, seed, n=n, bore=0, **k); flange(b, V(*c) + d * .001, -d, r, R, seed + 1, n=n, bore=0, **k)
