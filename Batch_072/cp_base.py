"""Shared parts of Batch_072: porcelain insulators, tapered street masts, tyre rubber, sea salt and brine."""
from lm_base import *
A = np.array
def tex_leather(out, n=1024):
    """Vegetable-tanned leather, worn, .5 m."""
    d1, d2, cid = worley(n, 90, 1221); g = sstep(.0, .35, d2 - d1); lo, mid, fine = fbm(n, 3, 3, 5, 1222), fbm(n, 14, 14, 5, 1223), fbm(n, 150, 150, 2, 1224); t = np.clip(.5 + .30 * lo + .24 * mid + .10 * g + .08 * fine, 0, 1); rgb = ramp(t, [(0, (.110, .062, .036)), (.5, (.215, .125, .072)), (1, (.350, .225, .140))]); finish(out, "LeatherTan", .5, rgb, g * .16 + mid * .3 + fine * .05, .56 + .12 * mid + .06 * (1 - g), ao_px=(2, 4))
LEATHER = register_material("M_BM_LeatherTan", .5, tex_leather)                     # the same maps as in Batch_012

def tex_rubber(out, n=512):
    """Old tyre rubber: dark grey, dusty, finely crazed."""
    lo, mid, fine = fbm(n, 3, 6, 4, 7111), fbm(n, 16, 50, 4, 7112), fbm(n, 90, 90, 3, 7113); finish(out, "TyreRubber", .5, ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), [(0, (.028, .027, .026)), (.5, (.050, .048, .045)), (1, (.105, .100, .090))]), mid * .3 + fine * .3, .80 + .08 * mid, ao_px=(2, 5))
RUB = register_material("M_BM_TyreRubber", .5, tex_rubber)
def tex_salt(out, n=1024):
    """Coarse wet sea salt: grey-white grains, a faint rose tint from the brine, darker damp hollows."""
    w, lo, mid, fine = canvas(n, 1801); g = fbm(n, 150, 150, 2, 1802); cl = fbm(n, 34, 34, 3, 1803); t = np.clip(.55 + .20 * lo + .22 * cl + .22 * g, 0, 1); rgb = ramp(t, [(0, (.42, .39, .37)), (.45, (.63, .605, .585)), (1, (.80, .785, .765))]); rgb = mix(rgb, col(.66, .50, .46), sstep(.10, .5, fbm(n, 5, 5, 4, 1804)) * .35); finish(out, "SeaSalt", 1., rgb, cl * .8 + g * .7, .60 - .18 * np.clip(g, 0, 1) + .12 * lo, ao_px=(2, 6))
SALT = register_material("M_BM_SeaSalt", 1., tex_salt)
def tex_brine(out, n=1024):
    """White salt floor of a pan under a finger of brine: pale rose-grey, rafts of salt, almost mirror-smooth."""
    w, lo, mid, fine = canvas(n, 1811); r = fbm(n, 6, 6, 5, 1812); raft = sstep(.10, .30, fbm(n, 9, 9, 5, 1813)) * sstep(-.15, .15, fbm(n, 40, 40, 3, 1814)); t = np.clip(.5 + .5 * lo + .15 * mid, 0, 1); rgb = ramp(t, [(0, (.520, .420, .415)), (.5, (.610, .505, .495)), (1, (.690, .595, .580))]); rgb = mix(rgb, col(.56, .47, .43), sstep(.1, .4, r) * .4); rgb = mix(rgb, col(.84, .80, .765), raft * .72); finish(out, "BrinePan", 2., rgb, raft * .22 + fine * .02, .07 + .34 * raft + .02 * lo, ao_px=(2, 4))
BRINE = register_material("M_BM_BrinePan", 2., tex_brine)

WIRE, SPAN = 4.90, 20.0                              # height of the contact wire at a clip above the rail head, distance of the masts
OFF, GAP = 2.60, 2.60                                # mast from the track centre, distance of two tracks (street track ORRA-1413)
EYE = 5.72                                           # height of the eyes that carry span wires
def insulator(b, p, d, seed, k=1.):
    """Brown porcelain strain insulator between two iron caps; p = middle, d = pull direction. Length .22 k."""
    d = unit(d); h = .075 * k; n = 3; pr = [(0, -h)]; [pr.extend([(.020 * k, -h + (i + .1) * 2 * h / n), (.043 * k, -h + (i + .35) * 2 * h / n), (.041 * k, -h + (i + .55) * 2 * h / n), (.020 * k, -h + (i + .9) * 2 * h / n)]) for i in range(n)]; pr.append((0, h)); lathe(b, pr, p, d, 14, GLAZE, seed, grime=.5)
    for s in (-1, 1): lathe(b, [(0, h - .012), (.026 * k, h - .012), (.026 * k, h + .012), (.010 * k, h + .035), (0, h + .035)], p, d * s, 12, IRON, seed + 1, grime=.7)
def ear(b, x, y, z, seed, yaw=0.):
    """Clip that holds the contact wire from above: two bronze cheeks under a bell insulator. z = underside of the wire."""
    lathe(b, [(0, .105), (.034, .105), (.050, .120), (.056, .150), (.040, .172), (.044, .195), (.028, .212), (0, .214)], (x, y, z), UP, 18, GLAZE, seed, grime=.5); lobox(b, (.17, .022, .030), (x, y, z + .024), rot("z", yaw), BRASS, seed, .0002, .6); lobox(b, (.060, .030, .080), (x, y, z + .068), rot("z", yaw), BRASS, seed + 1, .0002, .6)
    lathe(b, [(0, .205), (.022, .205), (.022, .240), (.011, .250), (0, .250)], (x, y, z), UP, 10, IRON, seed + 2, grime=.7)
def cable(b, P, r, seed, mat=IRON, n=6): return tube(b, A(P, float), r, mat, n, seed, grime=.6)
def sagged(p0, p1, sag, n=13): p0, p1 = A(p0, float), A(p1, float); t = np.linspace(0, 1, n)[:, None]; return p0 + (p1 - p0) * t - V(0, 0, 1) * 4 * sag * t * (1 - t)
def turnbuckle(b, p, d, seed, L_=.30):
    d = unit(d); B = basis(d); [rod(b, p - d * L_ * .30 + B[:, 0] * s * .020, p + d * L_ * .30 + B[:, 0] * s * .020, .007, IRON, key_seed(seed, s), 8) for s in (-1, 1)]; [lathe(b, [(0, -.03), (.026, -.03), (.026, .03), (0, .03)], p + d * L_ * .30 * s, d, 6, IRON, seed, grime=.7) for s in (-1, 1)]; [rod(b, p + d * L_ * .5 * s, p + d * L_ * .16 * s, .009, IRON, seed, 8) for s in (-1, 1)]
def mast(b, ctx, seed, h=6.55, r=.112, stone=True):
    """Cast and fluted street mast on a stone block; axis at x = y = 0, z = 0 on the street."""
    if stone: hew(b, (.66, .66, .52), (0, 0, -.16), I3, LIME, key_seed(seed, "st"), r=.035, amp=.007, chips=.03, moss=.25); ctx.hbox(-.33, .33, -.33, .33, -.42, .10)
    z = .10; facet(b, 8, [(r * 2.15, 0), (r * 2.15, .07), (r * 1.95, .11), (r * 1.80, .14), (r * 1.70, .74), (r * 1.88, .78), (r * 1.88, .84), (r * 1.55, .90)], (0, 0, z), GIRON, key_seed(seed, "b"), math.pi / 8, .6)
    lathe(b, [(0, .88), (r * 1.55, .88), (r * 1.62, .93), (r * 1.25, 1.02), (r * 1.18, 1.05), (r * 1.18, 1.10), (r, 1.14), (0, 1.14)], (0, 0, z), n=24, mat=GIRON, seed=seed, grime=.5)
    fl = lambda th, rr: rr - .010 * np.clip(np.sin(th * 12), 0, 1) ** .7 * (rr > r * .5); lathe(b, [(0, 1.14), (r, 1.14), (r * .97, 1.75), (r * .945, 2.35), (r * .92, 2.95), (0, 2.95)], (0, 0, z), n=72, mat=GIRON, seed=key_seed(seed, "f"), rfn=fl, grime=.55)
    q = lambda t: r * (.92 - .30 * t); H = h - z; lathe(b, [(0, 2.95), (r * .92, 2.95), (r * 1.22, 2.98), (r * 1.22, 3.05), (q(.03), 3.09), (q(.95), H - .16), (q(.95) * 1.5, H - .13), (q(.95) * 1.5, H - .09), (.040, H - .05), (.026, H - .02), (.058, H + .03), (.062, H + .06), (.040, H + .10), (0, H + .115)], (0, 0, z), n=24, mat=GIRON, seed=key_seed(seed, "s"), grime=.5)
    for k in range(4): a = k * math.pi / 2 + math.pi / 4; bolt(b, (r * 1.9 * math.cos(a) * 1.08, r * 1.9 * math.sin(a) * 1.08, z + .068), UP, .014, k, GIRON)
    ctx.hulls.append(disc_hull(r * 2.0, .10, 1.05, 8)); ctx.hulls.append(disc_hull(r, 1.05, h, 8)); return lambda zz: q(float(np.clip((zz - 3.) / 3.4, 0, 1)))
def collar(b, r, z, seed, h=.10): lathe(b, [(r - .02, -h / 2), (r + .022, -h / 2), (r + .026, -h * .3), (r + .026, h * .3), (r + .022, h / 2), (r - .02, h / 2)], (0, 0, z), n=20, mat=GIRON, seed=seed, grime=.6)
def eye(b, p, d, seed, R=.032, r=.0085):
    """Ring at the end of a bolt that points along d; the hole looks along the third axis."""
    d = unit(d); ax = unit(np.cross(d, UP)) if abs(d[2]) < .9 else V(1, 0, 0); loop(b, A(p, float), R, r, ax, IRON, seed, 16, 6); rod(b, A(p, float) - d * (R + .07), A(p, float) - d * (R - .004), r * 1.1, IRON, seed, 8)
