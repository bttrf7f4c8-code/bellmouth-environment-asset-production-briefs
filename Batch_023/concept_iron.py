"""Green painted, riveted iron: the material and the building parts that carry the look of the Bellmouth concept art (halls, columns, pipes, railings).

Shared by the harbour kit and the batches after it. Everything is original geometry; the concept pictures only set colour, proportion and character."""
from nw_base import *
import orra_core as core
from orra_core import fbm, worley, sstep, ramp, mix, col, warp, finish, register_material, noise3
from orra_arch_materials import tint_instance, PAINT, GLASS as WGLASS
import harbor_kit as _hk
from harbor_kit import nails, lobox

def tex_iron_green(out, n=1024):
    """Many coats of dark green oil paint on rolled iron: soft brush relief, chalked patches, chips down to rust with brown run-off."""
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 14, 14, 5, 612, .6), fbm(n, 160, 160, 2, 613); br = fbm(n, 6, 90, 3, 614); zone = sstep(.02, .55, fbm(n, 4, 5, 4, 617) + .35 * mid)      # chips gather in a few worn zones
    flake = fbm(n, 26, 26, 5, 618, .72); small = fbm(n, 74, 74, 3, 619, .7); chip = np.clip(sstep(.0, .035, flake - .62 + .50 * zone) + .9 * sstep(.0, .05, small - .74 + .34 * zone), 0, 1)
    halo = np.clip(core.blur(chip.astype(np.float32), 7) * 1.4, 0, 1) * (1 - chip); run = np.clip(core.blur(np.roll(chip, 26, 0).astype(np.float32), 20) * 1.5, 0, 1) * (1 - chip)
    green = ramp(np.clip(.5 + .42 * lo + .22 * mid + .10 * br, 0, 1), [(0, (.150, .215, .190)), (.45, (.196, .280, .246)), (.8, (.252, .345, .302)), (1, (.330, .420, .368))])
    green = mix(green, col(.440, .505, .450), sstep(.25, .85, fbm(n, 5, 6, 5, 616) + .25 * fine) * .38); green = mix(green, col(.27, .205, .145), np.clip(halo * .55 + run * .35, 0, .60))
    rust = ramp(np.clip(.5 + .6 * mid + .5 * fine + .3 * small, 0, 1), [(0, (.150, .100, .075)), (.5, (.262, .168, .115)), (1, (.385, .260, .170))])
    finish(out, "IronPaintGreen", 1.0, mix(green, rust, chip), (1 - chip) * .42 + br * .07 + mid * .12 + fine * (.05 + .30 * chip), .40 + .10 * lo + .42 * chip + .16 * halo + .04 * fine, 0. * lo, ao_px=(2, 5))
def tex_brass(out, n=512):
    """Old brass, brown in the hollows, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 981), fbm(n, 16, 16, 5, 982), fbm(n, 90, 140, 2, 983); tar = sstep(-.05, .45, lo * .7 + mid * .6); a = ramp(np.clip(.5 + .3 * mid + .2 * fine, 0, 1), [(0, (.455, .330, .150)), (1, (.680, .535, .290))]); finish(out, "BrassAged", .5, mix(a, col(.215, .155, .090), tar * .75), mid * .15 + fine * .08, .32 + .28 * tar + .05 * fine, .95 - .35 * tar, ao_px=(2, 4))
BRASS = register_material("M_BM_BrassAged", .5, tex_brass)
GIRON = register_material("M_BM_IronPaintGreen", 1., tex_iron_green)
BLACKP = tint_instance(GIRON, "Black", (.52, .40, .42), False)                         # the same paint in near-black, for cranes and machines
P_DEEP = tint_instance(PAINT, "DeepGreen", (.095, .150, .118), True)                       # joinery in the same family of green

V3 = lambda *a: np.array(a, float)
def rivets(b, P, N, r=.012, seed=0, mat=GIRON): return nails(b, P, N, r, seed, mat)
def ibar(b, P, side, h, w, seed=0, tw=.012, tf=.016, mat=GIRON, pitch=.0, r=.011, offs=(-.32, .32), heads=(1,)):
    """Riveted I-section along a curve. P = centre line, side = constant direction across the web, h = depth in the plane of the curve, w = flange width."""
    P = np.asarray(P, float); side = unit(side); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; up = np.cross(side, t); hh = np.broadcast_to(np.asarray(h, float), (len(P),))[:, None]
    sweep(b, P, tw, hh[:, 0] - tf, side, mat, seed, .45)
    for s in (-1, 1): sweep(b, P + up * s * (hh / 2 - tf / 2), w, tf, side, mat, seed + s + 2, .45, bevel=tf * .3)
    if pitch:
        s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.arange(pitch / 2, s_[-1], pitch); f = lambda A: np.stack([np.interp(q, s_, A[:, k]) for k in range(3)], 1); C, U_, H = f(P), f(up), np.interp(q, s_, hh[:, 0])[:, None]; U_ /= np.linalg.norm(U_, axis=1)[:, None]
        for e in heads: rivets(b, np.vstack([C + U_ * e * H / 2 + side * o * w for o in offs]), np.vstack([U_ * e] * len(offs)), r, seed)
    return b
def cast_column(b, c, h, seed, r=.065, base=.42, mat=GIRON, cap=.16):
    """Cast-iron column: square plinth, turned base, slender shaft with a slight taper, ring collar and flared capital. h = height to the top of the capital."""
    x, y, z = c; lobox(b, (r * 3.7, r * 3.7, .05), (x, y, z + .025), _hk.X3, mat, seed, .0004, .7)
    pr = [(r * 1.72, .05), (r * 1.72, .10), (r * 1.52, .125), (r * 1.52, base * .72), (r * 1.66, base * .76), (r * 1.66, base * .82), (r * 1.22, base * .90), (r * 1.30, base), (r * 1.02, base + .03), (r, base + .10), (r * .86, h - .46), (r * 1.18, h - .445), (r * 1.18, h - .405), (r * .88, h - .39), (r * .88, h - .22), (r * 1.10, h - .20), (r * 1.10, h - .175), (r * 1.6, h - .06), (r * 1.6, h - .045)]
    lathe(b, [(0, .05)] + pr + [(0, h - .045)], (x, y, z), n=18, mat=mat, seed=seed, grime=.5); lobox(b, (r * 3.6, r * 3.6, .045), (x, y, z + h - .0225), _hk.X3, mat, seed + 1, .0004, .5)
    for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)): bolt(b, (x + s * r * 1.60, y + t * r * 1.60, z + .05), (0, 0, 1), .008, seed, mat)
def spandrel(b, p, d, R, seed, w=.045, mat=GIRON, drop=None):
    """Arched bracket in the corner between a post and a beam, with a ring in the angle. p = inner corner, d = horizontal direction away from the post, R = reach, drop = height."""
    d = unit(d); up = V3(0, 0, 1); side = np.cross(up, d); H = drop or R; a = np.linspace(0, math.pi / 2, 13); arc = lambda q: p + d * R * (1 - math.cos(q)) - up * H * (1 - math.sin(q))
    P = np.array([arc(q) for q in a]); sweep(b, P, w, .018, side, mat, seed, .5); sweep(b, P, .010, .046, side, mat, seed + 1, .5); m = min(R, H); c = p + (d - up) * .148 * m; ring(b, c, .137 * m, .0085, side, mat, seed, n=22, seg=6); u = unit(d - up); rod(b, c + u * .137 * m, arc(math.pi / 4), .0085, mat, seed, 6)
def ball_rail(b, p0, p1, seed, z=(.55, 1.05), post=1.5, r=.026, rp=.030, mat=GIRON, foot=True, ends=(True, True), cap=False):
    """Pipe railing with ball joints and flanged feet between two points on the floor."""
    p0, p1 = V3(*p0), V3(*p1); L_ = np.linalg.norm(p1 - p0); d = (p1 - p0) / L_; n = max(1, int(round(L_ / post))); up = V3(0, 0, 1); X = [k for k in range(n + 1) if (k or ends[0]) and (k < n or ends[1])]
    for q in z: rod(b, p0 + up * q, p1 + up * q, r, mat, seed + int(q * 100), 12, grime=.35)
    for k in X:
        c = p0 + d * L_ * k / n; lathe(b, [(rp * .0, 0), (rp * 2.4, 0), (rp * 2.4, .014), (rp * 1.5, .022), (rp * 1.35, .06), (rp, .075), (rp * .94, z[-1])] + [(0, z[-1])] * cap, c, n=14, mat=mat, seed=seed + k, grime=.5)
        for q in z: lathe(b, [(0, -r * 1.75), (r * 1.0, -r * 1.55), (r * 1.6, -r * .8), (r * 1.78, 0), (r * 1.6, r * .8), (r * 1.0, r * 1.55), (0, r * 1.75)], c + up * q, n=14, mat=mat, seed=seed + k, grime=.35); [lathe(b, [(r * 1.0, 0), (r * 1.28, .002), (r * 1.28, .016), (r * 1.0, .018)], c + up * q + d * s * r * 1.62, d * s, n=12, mat=mat, seed=k) for s in (-1, 1) if (k or s > 0) and (k < n or s < 0)]
        if foot: [bolt(b, c + (*(rot("z", a)[:2, :2] @ d[:2] * rp * 1.95), .014), (0, 0, 1), .007, seed, mat) for a in (.785, 2.356, 3.927, 5.498)]
def hand_wheel(b, c, R, axis, seed, r=.014, n=5, mat=IRON, hub=.03):
    B = basis(axis); c = V3(*c); ring(b, c, R, r, axis, mat, seed, n=32, seg=8); lathe(b, [(0, -.03), (hub, -.03), (hub, .03), (0, .03)], c, axis, 12, mat, seed); [rod(b, c + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * hub * .8, c + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * R, r * .8, mat, seed, 8) for a in np.arange(n) * 2 * math.pi / n]
