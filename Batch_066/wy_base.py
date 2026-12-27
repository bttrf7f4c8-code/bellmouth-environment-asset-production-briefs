"""Shared parts of the wayfinding set in sheltered, weather-exposed and restored versions (ORRA-1981 to 3000): small roofs, hoods, posts, letters on an arch, glazed cases, old and new boards.

Street pieces: z = 0 is the ground, the sign faces -Y (Unreal: +Y). Wall pieces: y = 0 is the wall face."""
from ws_base import *
import sign_base as sg
from sign_base import (hip, arrow_board, digit_tile, column, lattice, arrowpts, outline, striped, bands, cap4, pier, rowfield, pennant, book3d, horns, words, steps8, planar, flag_grid, oval_link, frame4, footstone, civic, grass_tufts, flagcloth, FIELD, MAPSHEET, FLAG, SBLUE, SGREEN, core_)
from orra_letters import FONT, TRACK, W_, layout, raised, plane, word, word_width, pict
from orra_signs import _ring, SI, planks as sboards, field as card, SK as SGK
from orra_vehicle import RED as REDP
from sign_base import rock as frock, disc as sdisc
ring_pts = _ring
CAT = "Wayfinding and civic identity"
GND = "centre of the foot at ground level; the sign faces -Y (Unreal: +Y)"
WALL = "centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y)"
HUNG = "underside of the beam or vault, z = 0, middle of the piece; it hangs down from there"
SV = dict(az=-112, eye=1.55, fill=.84)
VW = dict(step=(.20, .06, .06), r=.004, amp=.0003, chips=.0006, grime=.24)                       # varnished, under a roof
SW = dict(step=(.16, .05, .05), r=.008, amp=.0022, chips=.007, grime=.55)                        # timber out in the weather
FRONT = lambda y, x=0., z=0.: (A([x, y, z], float), XZY)
SIDE = lambda x, y=0., z=0.: (A([x, y, z], float), YZX)
ROPETAR = tint_instance(ROPE, "Tarred", (.26, .24, .23), False)
ENAM = tint_instance(CREAM, "White", (1.22, 1.26, 1.32), False)                                  # white enamelled iron
def tex_stripe_yellow(out, n=1024):
    """Broad ochre-yellow and natural stripes, sun-bleached, stripes along U, two pairs on 1 m."""
    w, lo, mid, fine = canvas(n, 1941); v = (np.arange(n)[:, None] / n * 4 + mid * .008) % 1; k = sstep(.245, .262, v) * sstep(.755, .738, v); a = ramp(np.clip(.55 + .3 * lo + .2 * mid, 0, 1), [(0, (.56, .52, .43)), (1, (.78, .75, .67))]); y = ramp(np.clip(.5 + .38 * lo + .25 * mid, 0, 1), [(0, (.520, .335, .085)), (.5, (.660, .455, .145)), (1, (.770, .600, .290))])
    st = sstep(.20, .55, fbm(n, 5, 5, 5, 1945)); rgb = mix(mix(a, y, np.broadcast_to(k, (n, n))), col(.40, .32, .21), st * .28); finish(out, "ClothStripedYellow", 1., rgb * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
YELLOW = register_material("M_BM_ClothStripedYellow", 1., tex_stripe_yellow)
rect = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
def arch(w, z0, z1, n=17): r = w / 2; t = np.linspace(0, np.pi, n); return [(-r, z0), (r, z0)] + [(r * math.cos(a), z1 - r + r * math.sin(a)) for a in t]

# ------------------------------------------------------------------ posts, feet, plants
def post(b, x, y, z0, z1, w, seed, mat=OILED, d=None, K=SGK, **k): return beam(b, (x, y, z0), (x, y, z1), d or w, w, mat, seed, up=X, **{**K, "r": min(.014, w * .14), **k})
def foot(b, x, y, w, h, seed, d=None, sink=.10, moss=.3, mat=LIME): return block(b, (w, d or w, h + sink), (x, y, (h - sink) / 2), mat=mat, seed=seed, r=.018, step=.055, amp=.005, chips=.012, moss=moss)
def tufts(b, seed, P, H=.20, cell="grass_coast"): return grass_tufts(b, seed, P, H, 26, cell)
def cobbles(b, seed, P, moss=.45):
    for i, (x, y, r) in enumerate(P): frock(b, (x, y, r * .28), (r * 2.1, r * 1.7, r * 1.25), i * 1.3, .1, key_seed(seed, "pb", i), LIME if i % 3 else BASALT, moss)
    return b
def knee(b, x, z, dx, dz, w, seed, mat=OILED, y=0., K=SGK):
    """Brace in the plane of the front, from the post at (x, z - dz) to the beam at (x + dx, z)."""
    return beam(b, (x, y, z - dz), (x + dx, y, z), w, w * .8, mat, seed, up=Y, **K)

# ------------------------------------------------------------------ small roofs
def gable(b, x0, x1, yc, run, zr, k, seed, mat=TIMBER, deck=TIMBER, moss=.35, expo=.13, ridge=TIMBER, w=(.08, .15)):
    """Saddle roof with split shakes on a boarded deck, ridge along X at height zr; run = half the depth, k = slope. Returns the height of the eaves."""
    L = run * math.sqrt(1 + k * k)
    for s in (-1, 1):
        u, n = unit([0, s, -k]), unit([0, s * k, 1]); O = A([0, yc, zr]); nb = max(2, int(round(L / .16)))
        for i in range(nb): c = O + u * (L * (i + .5) / nb) + n * .008; beam(b, c + X * x0, c + X * x1, L / nb - .003, .016, deck, key_seed(seed, "dk", s, i), up=n, **SGK)
        shakes(b, A([x0 - .015, yc, zr]) + n * .010, X, u, x1 - x0 + .03, L + .02, key_seed(seed, "sh", s), mat, expo, w, moss)
        c = O + u * .040 + n * (.052 + .004 * s); beam(b, c + X * (x0 - .03), c + X * (x1 + .03), .115, .018, ridge, key_seed(seed, "rd", s), up=n, **{**SGK, "moss": moss * .6})
    return zr - k * run
def hood(b, x0, x1, y0, z0, y1, z1, seed, mat=COPPER, t=.006, n=4, lip=.028, moss=.1):
    """Pent roof of sheet metal with standing seams from the wall edge (y0, z0) down to the front edge (y1, z1)."""
    u = unit([0, y1 - y0, z1 - z0]); nn = unit(np.cross(X, u)); nn = nn if nn[2] > 0 else -nn; L = math.hypot(y1 - y0, z1 - z0); m = A([0, (y0 + y1) / 2, (z0 + z1) / 2])
    G = A([[A([x, y0, z0]) + u * L * v for v in (0, .34, .67, 1.)] + [A([x, y1, z1]) - Z * lip] for x in np.linspace(x0, x1, 2 * n + 1)]); slab_grid(b, G if y1 > y0 else G[::-1], t, mat, seed, grime=.35)
    for i, x in enumerate(np.linspace(x0, x1, n + 1)): beam(b, m + X * x - u * (L / 2 - .004) + nn * .012, m + X * x + u * (L / 2 + .004) + nn * .012, .010, .022, mat, key_seed(seed, "sm", i), up=nn, r=.003, step=.1, amp=.0004, grime=.4, moss=moss)
    return b
def pyramid(b, c, w, h, seed, mat=COPPER, over=.05, drip=.030, ball=BRASS):
    """Four-sided metal roof with a drip edge and a ball. c = centre of the underside."""
    c = A(c, float); hip(b, c, w + 2 * over, drip, .030, h, mat, seed); lathe(b, [(0, 0), (.022, 0), (.016, .012), (.030, .040), (.020, .066), (0, .074)], c + Z * (h + drip - .006), n=18, mat=ball, seed=seed + 1, closed=False)
    for a in range(4): t = math.pi / 4 + a * math.pi / 2; p = c + A([math.cos(t), math.sin(t), 0]) * (w / 2 + over) * math.sqrt(2) * .985 + Z * (drip + .002); q = c + A([math.cos(t), math.sin(t), 0]) * .022 + Z * (h + drip - .004); rod(b, p, q, .008, mat, key_seed(seed, "hp", a), 8)
    return c[2] + h + drip
def straw_cap(b, c, R, H, seed, n=70):
    """Pointed straw hat: a core of straw, a shaggy eave of loose stalks, two rope bindings."""
    c = A(c, float); g = np.random.default_rng(seed); f = lambda t, r: r * (1 + .030 * np.sin(9 * t + 1.3) + .022 * np.sin(23 * t))
    lathe(b, [(0, .030), (R * .55, .015), (R * .93, 0), (R, .012), (R * .90, .075), (R * .56, H * .48), (R * .24, H * .82), (R * .10, H * .97), (R * .07, H * 1.04), (0, H * 1.05)], c, n=54, mat=STRAW, seed=seed, closed=False, rfn=f)
    for i in range(n):
        a = i * 2 * math.pi / n + g.normal(0, .03); e = A([math.cos(a), math.sin(a), 0]); r0 = R * g.uniform(.86, .95); L = g.uniform(.05, .11); p = c + e * r0 + Z * g.uniform(.030, .062); tube(b, [p, p + e * L * .5 - Z * L * .42, p + e * L * .80 - Z * L * .95], g.uniform(.0028, .0048), STRAW, 5, key_seed(seed, "st", i))
    for z, k in ((H * .40, .640), (H * .74, .335)): wrap(b, c + Z * z, Z, R * k + .004, .0060, 2, .012, key_seed(seed, "rp", z))
    return c[2] + H * 1.05

# ------------------------------------------------------------------ letters and faces
def arcword(b, text, c, R, h, seed, mat=BRASS, t=None, w=W_, track=TRACK, y=-1):
    """Capitals along the crown of an arch with the radius R round c, upright towards the outside."""
    pl, W = layout(text, track); t = t or h * .075; q = PBuf(); c = A(c, float)
    for i, (ch, x) in enumerate(pl):
        a = math.pi / 2 - (x + FONT[ch][0] / 2 - W / 2) * h / R; M = plane(c + A([R * math.cos(a), 0, R * math.sin(a)]), (0, y, 0), h, a - math.pi / 2)
        for j, st in enumerate(FONT[ch][1]): raised(q, M, A(st, float) - [FONT[ch][0] / 2, .5], w * h, t, key_seed(seed, i, j), mat, .28, 8, .25 * t + .00025 * (j % 3), ch in "69" and j == 1)
    return b.merge(q)
def glaze(b, x0, x1, z0, z1, y, seed, mat=PANE, t=.004): return block(b, (x1 - x0, t, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), mat=mat, seed=seed, r=.001, step=.6, amp=0., grime=.1)
def case(b, W, H, D, c, seed, mat=VARN, t=.026, back=OILED, K=VW):
    """Open wall box with a boarded back, front edge at y = -D; c = (x, z) of the middle of the opening W x H."""
    x, z = c
    for s in (-1, 1):
        beam(b, (x - W / 2 - t, -D / 2, z + s * (H + t) / 2), (x + W / 2 + t, -D / 2, z + s * (H + t) / 2), D, t, mat, key_seed(seed, "h", s), up=Z, **K); beam(b, (x + s * (W + t) / 2, -D / 2, z - H / 2 + .0004), (x + s * (W + t) / 2, -D / 2, z + H / 2 - .0004), D - .002, t, mat, key_seed(seed, "v", s), up=X, **K)
    n = max(2, int(round(W / .16))); [beam(b, (x - W / 2 + W * (i + .5) / n, -.007, z - H / 2 - .010), (x - W / 2 + W * (i + .5) / n, -.007, z + H / 2 + .010), W / n + (.020 if i in (0, n - 1) else -.001), .012, back, key_seed(seed, "b", i), up=Y, **K) for i in range(n)]
    return b
def sash(b, W, H, seed, mat=VARN, fw=.045, t=.024, bars=0, glass=True, K=VW):
    """Glazed door leaf in the plane y = 0, hinge edge at x = 0, bottom at z = 0, leaf along +X."""
    for z in (fw / 2, H - fw / 2): beam(b, (0, 0, z), (W, 0, z), t, fw, mat, key_seed(seed, "r", z), **K)
    for x in (fw / 2, W - fw / 2): beam(b, (x, 0, fw + .0004), (x, 0, H - fw - .0004), fw, t - .002, mat, key_seed(seed, "s", x), up=Y, **K)
    for i in range(bars): z = fw + (H - 2 * fw) * (i + 1) / (bars + 1); beam(b, (fw, 0, z), (W - fw, 0, z), t * .7, .018, mat, key_seed(seed, "b", i), **K)
    return glaze(b, fw - .006, W - fw + .006, fw - .006, H - fw + .006, 0, seed + 9) if glass else b
def slotcard(b, x, z, y, w, h, seed, rail=BRASS):
    """Empty writing card held by two small rails."""
    card(b, (x, y - .0045, z), w, h, seed, t=.0035); [beam(b, (x - w / 2 - .004, y - .0040, z + s * (h / 2 + .002)), (x + w / 2 + .004, y - .0040, z + s * (h / 2 + .002)), .009, .008, rail, key_seed(seed, "r", s), **SI) for s in (-1, 1)]; return b
def plate(b, x, z, w, h, y, mat, seed, t=.012, r=.004, screws=IRON, m=.016):
    """Flat plate on the front plane y with four screw heads."""
    block(b, (w, t, h), (x, y - t / 2, z), mat=mat, seed=seed, r=r, step=(.05, .02, .05), amp=.0006, grime=.35)
    if screws: [lathe(b, [(0, 0), (.0062, 0), (.0050, .0028), (0, .0036)], (x + a * (w / 2 - m), y - t + .0004, z + c * (h / 2 - m)), -Y, 10, screws, key_seed(seed, a, c), closed=False) for a in (-1, 1) for c in (-1, 1)]
    return b
def drop_body(b, c, R, H, seed, mat=KCOP, n=40): z = np.linspace(0, 1, 26); r = R * np.sin(np.pi * np.clip(z, 0, 1) ** .62) ** .92 * (1 - .10 * z); return lathe(b, [(0, 0)] + [(max(.0012, q), H * k) for q, k in zip(r[1:-1], z[1:-1])] + [(0, H)], c, n=n, mat=mat, seed=seed, closed=False, grime=.3)

# ------------------------------------------------------------------ out in the weather
def openword(b, text, c, h, seed, mat=COPPER, d=.022, w=.15, track=.30, y=-1, fit=None):
    """Letters that stand free: every stroke is a closed flat bar of depth d round the plane through c; the back shows them mirrored. Returns the cap height used."""
    pl, W = layout(text, track); h = min(h, fit / (W + w)) if fit else h; M = plane(A(c, float) - A([0, y, 0]) * d / 2, (0, y, 0), h); q = PBuf()
    for i, (ch, x) in enumerate(pl):
        for j, st in enumerate(FONT[ch][1]): raised(q, M, A(st, float) + [x - W / 2, -.5], w * h, d - .0016 * (j % 3), key_seed(seed, i, j), mat, .10, 10, d / 2, ch in "69" and j == 1)
    b.merge(q); return h
def flange_foot(b, x, y, z, R, seed, mat=GIRON, H=.10, r=.05, bolts=6):
    """Cast foot plate with a socket and ribs, bolted down."""
    lathe(b, [(0, 0), (R, 0), (R, .012), (R - .006, .018), (r * 1.55, .024), (r * 1.30, .040), (r * 1.22, H - .012), (r * 1.34, H - .008), (r * 1.34, H), (0, H)], (x, y, z), n=36, mat=mat, seed=seed, closed=False, grime=.5)
    for i in range(bolts): a = (i + .5) * 2 * np.pi / bolts; dome_boss(b, (x + (R - .026) * math.cos(a), y + (R - .026) * math.sin(a), z + .015), Z, .011, key_seed(seed, "bo", i), IRON); a += np.pi / bolts; e = A([math.cos(a), math.sin(a), 0]); prism(b, [(r * 1.18, .016), (R - .022, .016), (r * 1.18, H * .72)], (A([x, y, z]) - np.cross(e, Z) * .004, np.stack([e, Z, np.cross(e, Z)], 1)), .008, mat, key_seed(seed, "rb", i))
    return z + H
def crack_row(b, x0, x1, y0, y1, z0, z1, seed, mat=LIME, wmin=.18, wmax=.42, moss=.25):
    """One course of dry-laid stones, both faces visible, joints open."""
    g = np.random.default_rng(seed); x = x0
    while x < x1 - .02:
        w = min(g.uniform(wmin, wmax), x1 - x); w = x1 - x if x1 - x - w < wmin * .6 else w; d = g.uniform(-.018, .018); block(b, (w - .012, y1 - y0 + g.uniform(-.02, .02), z1 - z0 - .006), (x + w / 2, (y0 + y1) / 2 + d, (z0 + z1) / 2), rot("z", g.uniform(-.02, .02)), mat, key_seed(seed, x), r=.022, step=.055, amp=.008, chips=.014, moss=moss); x += w
    return b

# ------------------------------------------------------------------ mended signs
def mixword(b, text, c, h, seed, mats, ts=None, n=(0, -1, 0), w=W_, track=TRACK, fit=None, tilts=None, kw=None):
    """Capitals of which every one may be of another material, thickness and slant: letters replaced over the years."""
    pl, W = layout(text, track); h = min(h, fit / (W + w)) if fit else h; c = A(c, float); nn = unit(n); e = unit(np.cross(Z, nn)); e = e if e @ np.cross(Z, nn) > 0 else -e
    for i, (ch, x) in enumerate(pl):
        t = (ts[i] if ts else .075) * h; a = tilts[i] if tilts else 0.; M = plane(c + e * (x + FONT[ch][0] / 2 - W / 2) * h, n, h, a); q = PBuf(); [raised(q, M, A(st, float) - [FONT[ch][0] / 2, .5], w * h, t, key_seed(seed, i, j), mats[i], .28, 8, .25 * t + .00025 * (j % 3), ch in "69" and j == 1) for j, st in enumerate(FONT[ch][1])]; b.merge(q)
    return h
def bowtie(b, c, n, e, L, w, seed, mat=OILED, t=.012):
    """Dovetail key let into two boards across the joint; e = its long direction, the face stands .8 mm proud."""
    n, e = unit(n), unit(e); u = np.cross(n, e); P = [(-L / 2, -w / 2), (0, -w * .24), (L / 2, -w / 2), (L / 2, w / 2), (0, w * .24), (-L / 2, w / 2)]
    for half in (P[:2] + P[4:], [P[1], P[2], P[3], P[4]]): prism(b, A(half), (A(c, float) + n * .0008, np.stack([e, u, n], 1)), t, mat, seed, 0., grime=.35)
    return b
def scarf_post(b, x, y, z0, zs, z1, w, seed, old=TIMBER, new=TNEW, d=None, bands=2, band_mat=IRON, L=.34):
    """Square post whose foot was replaced: slanting scarf joint of length L above zs, held by iron bands."""
    d = d or w; h = w / 2; K = dict(grime=.5)
    prism(b, ccw([(-h, z0), (h, z0), (h, zs), (-h, zs + L)]), (A([x, y - d / 2, 0]), XZY), d, new, key_seed(seed, "n"), np.pi / 2, grime=.35); prism(b, ccw([(h - .0004, zs + .002), (h, z1), (-h, z1), (-h, zs + L + .002)]), (A([x, y - d / 2 + .0012, 0]), XZY), d - .0024, old, key_seed(seed, "o"), np.pi / 2, grime=.55)
    for i in range(bands):
        z = zs + L * ((i + .5) / bands * .72 + .14); [beam(b, (x + s * (h + .003), y - d / 2 - .004, z), (x + s * (h + .003), y + d / 2 + .004, z), .006, .034, band_mat, key_seed(seed, "b", i, s), up=Z, **SI) for s in (-1, 1)]; [beam(b, (x - h - .006, y + s * (d / 2 + .003), z), (x + h + .006, y + s * (d / 2 + .003), z), .0062, .034, band_mat, key_seed(seed, "c", i, s), up=Z, **SI) for s in (-1, 1)]; dome_boss(b, (x, y - d / 2 - .006, z), -Y, .009, key_seed(seed, "d", i), band_mat)
    return b
def newpatch(b, x, z, w, h, y, mat, seed, t=.006, k=6, nail=IRON):
    """Metal or wooden patch nailed on a front face at y, k nails round the edge."""
    block(b, (w, t, h), (x, y - t / 2 + .0004, z), rot("y", (seed % 7 - 3) * .006), mat, seed, r=min(.0018, t * .3), step=.05, amp=.0008, grime=.4); P = [(a * (w / 2 - .012), c * (h / 2 - .012)) for a in np.linspace(-1, 1, max(2, k // 2)) for c in (-1, 1)]; [dome_boss(b, (x + a, y - t, z + c), -Y, .0042, key_seed(seed, a, c), nail) for a, c in P]; return b
