"""Gulls of the harbour and market pictures: standing, resting on its belly, gliding. A made-up kind: slate mantle, dark wing tips, ochre bill, dusky pink legs."""
from orra_birds import *
from orra_birds import pitch, wingfield, quillroom, scute, billroom, body_feathers, feathered, quills, foot
MANTLE = ((.215, .245, .285), (.300, .335, .380), (.390, .425, .470)); WHITE = ((.640, .625, .590), (.790, .780, .745), (.880, .870, .840))
CELLS = dict(quill=quillroom((.125, .125, .130), (.80, .79, .76), (.84, .83, .80), 90), grey=quillroom((.300, .335, .380), (.80, .79, .76), (.82, .81, .78), 90), tail=quillroom((.78, .77, .735), (.86, .85, .82), None, 80), bill=billroom((.62, .44, .16), (.70, .50, .19)), leg=scute((.50, .34, .30), 34, (.12, .10, .09)), web=lambda u, v: (shades(.45 + .25 * np.sin(v * 60) * .3 + .2 * v, (.36, .24, .21), (.52, .36, .315), (.62, .45, .40)), .1 * np.sin(v * 60), .5 + 0 * u))
EXTRA = (("quill", .026, .20), ("grey", .026, .16), ("tail", .026, .13), ("bill", .020, .06), ("leg", .016, .09), ("web", .05, .05))
def torso(s, T, H, neck):
    """Body and head, belly line at z = 0 of the body frame. T places the body, H the head."""
    T.ball(s, (-.015, 0, .078), (.150, .0730, .0720), .03); T.ball(s, (.075, 0, .086), (.078, .0680, .0680), .03); T.bone(s, (-.100, 0, .086), (-.205, 0, .100), .0520, .0140, .04, 1.15); s.chain(neck, (.0500, .0355, .0250), .030, .94, n=6)
    H.ball(s, (0, 0, 0), (.0420, .0310, .0305), .016); H.ball(s, (.022, 0, -.005), (.0260, .0200, .0190), .010); H.bone(s, (.034, 0, -.0055), (.082, 0, -.0070), .0112, .0060, .006); H.ball(s, (.0880, 0, -.0110), (.0085, .0046, .0092), .005); H.ball(s, (.074, 0, -.0165), (.0100, .0038, .0045), .005)
    for e in (-1, 1): bed(s, H(.0125, e * .0295, .0070), .0062, .004); s.ball(H(.056, e * .0082, -.0030), (.0055, .0013, .0012), .0012, neg=True)
class Frame:
    """Turns and shifts points: forward raised by a, then to the side by w, then moved to c."""
    def __init__(f, c=(0, 0, 0), a=0., w=0.): f.c = A(c, float); cw, sw = math.cos(w), math.sin(w); f.R = A([[cw, -sw, 0], [sw, cw, 0], [0, 0, 1.]]) @ pitch(a)
    def __call__(f, *p): return f.R @ A(p, float) + f.c
    def ball(f, s, c, r, k): return s.ball(f(*c), r, k, f.R)
    def bone(f, s, a, b, ra, rb, k, sq=1.): return s.bone(f(*a), f(*b), ra, rb, k, sq, side=f.R[:, 1])
    def back(f, P): return (P - f.c) @ f.R
def plumage(T, H, seed, neckx, wing=True):
    """Paint of the gull: white, slate wings and back, a ring of darker feathers behind the eye, red spot on the bill."""
    def paint(P, N, st, cl):
        Q, K, M = T.back(P), H.back(P), N @ T.R; n1 = fbm3(P * 24, seed, 3); AX = [T(.10, 0, .13), T(.075, 0, .086), T(0, 0, .078), T(-.10, 0, .086), T(-.21, 0, .100)]; h, e, rnd, sh, s_, th = body_feathers(P, [tuple(q) for q in AX], .0140, .0150, seed + 1, .075)
        c = shades(.60 + .35 * n1 + .10 * (rnd - .5), *WHITE); up = sstep(.35, .75, M[:, 2] + .10 * n1) * sstep(neckx, neckx - .03, Q[:, 0] + .008 * n1) * sstep(-.180, -.150, Q[:, 0]) * (Q[:, 2] > .07); c = lerp(c, shades(.5 + .4 * n1 + .14 * (rnd - .5), *MANTLE), up); c = feathered(c, h, e, lerp(rnd, .5, .7), st, light=.06, dark=.07, rim=(.62, .62, .61), rimw=.10)
        if wing:
            m, w, wh, we, wr, ws, u, v = wingfield((P - T.c) @ T.R, M, (-.040, 0, .098), .165, .050, .07, seed + 5); wc = shades(.5 + .35 * n1 + .16 * (wr - .5), *MANTLE); wc = over(wc, (.115, .115, .120), w[2] * sstep(-.72, -.86, u)); wc = feathered(wc, wh, we, lerp(wr, .5, .7), st, light=.08, dark=.12, rim=(.55, .58, .61), rimw=.26); wc = over(wc, (.84, .83, .80), sstep(.030, .012, np.abs(u + .66 - .05 * v)) * .85); c = lerp(c, wc, m); h = h * (1 - m) + wh * m * 1.2
        hd = sstep(-.050, -.030, K[:, 0]) * (np.linalg.norm(K, axis=1) < .12) * sstep(-.056, -.036, K[:, 2]); c = lerp(c, shades(.6 + .4 * n1 + .3 * (st - .5), *WHITE), hd * .9); c = over(c, (.42, .43, .44), near(K, (-.016, 0, .004), (.012, .040, .012), .8) * (np.abs(K[:, 1]) > .02) * .55 * (.6 + .6 * st))
        bl = sstep(.0405, .0430, K[:, 0] - .25 * np.abs(K[:, 1]) - .10 * np.abs(K[:, 2] + .006)) * (np.abs(K[:, 1]) < .020) * (np.abs(K[:, 2] + .008) < .024); bc = shades(.5 + .3 * n1, (.50, .35, .13), (.68, .48, .18), (.76, .58, .27)); bc = over(bc, (.52, .13, .08), near(K, (.074, 0, -.0170), (.0070, .009, .0050), .4) * .95); bc = over(bc, (.16, .11, .05), sstep(.0014, .0005, np.abs(K[:, 2] + .0098 + .05 * (K[:, 0] - .05))) * (np.abs(K[:, 1]) > .0022) * .8); c = lerp(c, bc, bl); c = rimpaint(c, K, (.0125, .0302, .0072), .0056, rim=(.44, .22, .12)); return c, (h * .40 + st * .06) * (1 - bl), .80 - .40 * bl
    return paint
def flows(T): return lambda P, N: BACK * 1. + A([0, 0, -.15])
T1, H1 = Frame((0, 0, .098), .10), Frame((.142, 0, .318), -.02, .16)
@animal("GullStanding", .0042, extra=EXTRA)
def gull_stand():
    s = Sculpt(); torso(s, T1, H1, [T1(.090, 0, .112), (.118, .002, .265), (.137, .002, .312)])
    for e in (-1, 1): T1.ball(s, (-.045, e * .0600, .0980), (.165, .0200, .0480), .008); s.ball((-.004, e * .031, .108), (.030, .0195, .034), .015)
    s.joint(body=(-.02, 0, .18), chest=(.075, 0, .19), neck=(.118, 0, .265), head=(.137, 0, .31), tail=(-.18, 0, .185), wing_l=(.08, .062, .20), leg_l=(-.004, .031, .095)); return s, plumage(T1, H1, 311, .085), flows(T1), dict(L=11, cells=CELLS)
def folded(b, B, T, seed):
    for e in (-1, 1): quills(b, B, "quill", [T(-.148, e * .0500, .098), T(-.176, e * .0300, .110)], [T.R @ A([-1, -e * .22, .00]), T.R @ A([-1, -e * .24, -.02])], T.R @ A([0, e * .60, .8]), 6, (.095, .125), .0235, 0, .0012, .02, key_seed(seed, "q", e), .0011)
    quills(b, B, "tail", [T(-.170, -.026, .096), T(-.170, .026, .096)], [T.R @ A([-1, -.16, .02]), T.R @ A([-1, .16, .02])], Z, 9, (.088, .088), .0245, 0, .0012, -.02, seed, .0004)
def gull_eyes(b, H, seed): [eye(b, H(.0125, e * .0288, .0072), .0061, H.R @ A([.30, e * .94, .08]), "pale", seed, 16) for e in (-1, 1)]
def standing(seed):
    B = gull_stand(); b = PBuf(); B.add(b, B.mat, seed, 0.); gull_eyes(b, H1, seed); folded(b, B, T1, seed)
    for e in (-1, 1): c = A([.010 + .012 * e, e * .034, .0]); twig(b, B, "leg", [A([-.004, e * .031, .105]), A([-.012 + .006 * e, e * .033, .058]), c + A([-.004, 0, .010])], (.0066, .0052, .0056), 9); foot(b, B, c + A([-.004, 0, .010]), e * .16, .050, .0036, .22, 30, "leg", "web")
    return dict(buf=b, joints=B.sc.joints)
T2, H2 = Frame((0, 0, -.006), .04), Frame((.112, 0, .172), -.06, -.42)
@animal("GullResting", .0042, extra=EXTRA)
def gull_rest():
    s = Sculpt(); torso(s, T2, H2, [T2(.080, 0, .100), (.102, -.002, .135), (.110, -.004, .165)])
    for e in (-1, 1): T2.ball(s, (-.050, e * .0590, .0960), (.160, .0200, .0450), .018)
    s.joint(body=(-.02, 0, .075), chest=(.075, 0, .08), neck=(.10, 0, .13), head=(.11, 0, .165), tail=(-.18, 0, .09), wing_l=(.08, .062, .10)); return s, plumage(T2, H2, 331, .080), flows(T2), dict(L=11, cells=CELLS)
def resting(seed): B = gull_rest(); b = PBuf(); B.add(b, B.mat, seed, 0.); gull_eyes(b, H2, seed); folded(b, B, T2, seed); return dict(buf=b, joints=B.sc.joints)
# gliding: the wing bones are flat rods, the vanes are single feathers in three rows
T3, H3 = Frame((0, 0, -.080), 0.), Frame((.176, 0, .030), -.16, .10); ARM = [(.070, .045, .032), (.036, .200, .078), (.092, .345, .092), (.020, .520, .066)]
@animal("GullGliding", .0044, extra=EXTRA)
def gull_glide():
    s = Sculpt(); torso(s, T3, H3, [(.100, 0, .020), (.140, 0, .030), (.166, 0, .032)])
    for e in (-1, 1): s.chain([(x, e * y, z) for x, y, z in ARM], (.0330, .0235, .0165, .0070), .022, .42, (0, -e * .22, 1.), n=12); s.chain([(x - .035, e * y, z - .001) for x, y, z in ARM[:3]], (.0420, .0330, .0160), .020, .24, (0, -e * .22, 1.), n=9); s.ball((-.120, e * .024, -.018), (.040, .0120, .0120), .012)
    s.joint(body=(0, 0, 0), neck=(.12, 0, .02), head=(.166, 0, .032), tail=(-.18, 0, .02), shoulder_l=ARM[0], elbow_l=ARM[1], wrist_l=ARM[2], tip_l=ARM[3]); body = plumage(T3, H3, 351, .080, False)
    def paint(P, N, st, cl):
        c, h, r = body(P, N, st, cl); y = np.abs(P[:, 1]); arm = sstep(.050, .085, y); f, e, rnd, sh = scallops(P[:, 0] * -1, y, .024, .020, 357)[:4]; top = shades(.5 + .18 * (rnd - .5) + .3 * (st - .5), *MANTLE); low = shades(.6 + .4 * (rnd - .5), *WHITE); w = lerp(low, top, sstep(-.05, .35, N[:, 2])); w = over(w, (.80, .79, .76), sstep(.35, .85, N[:, 0]) * .8); w = over(w, (.130, .130, .135), sstep(.44, .49, y) * .9); return lerp(c, feathered(w, f, e, rnd, st, light=.08, dark=.14, rim=(.56, .59, .62), rimw=.25), arm), h * (1 - arm) + f * arm * .35, r
    return s, paint, flows(T3), dict(L=11, cells=CELLS)
def gliding(seed):
    B = gull_glide(); b = PBuf(); B.add(b, B.mat, seed, 0.); gull_eyes(b, H3, seed); P = [A(p) for p in ARM]
    for e in (-1, 1):
        m = A([1., e, 1.]); up = A([0, -e * .20, 1.]); q = lambda c, r0, r1, d0, d1, n, L, W, off, tag: quills(b, B, c, [(r0 + A([0, 0, off])) * m, (r1 + A([0, 0, off])) * m], [A(d0) * m, A(d1) * m], up, n, L, W, 0, .0011, .05, key_seed(seed, tag, e), .0006 if e > 0 else .0006)
        q("grey", P[0] + A([-.050, .015, -.006]), P[1] + A([-.030, 0, -.004]), (-1, -.05, -.03), (-1, .04, -.02), 8, (.118, .122), .0290, 0., "s1"); q("grey", P[1] + A([-.030, .012, -.004]), P[2] + A([-.028, -.010, -.004]), (-1, .05, -.02), (-1, .30, -.02), 8, (.124, .138), .0275, 0., "s2"); q("quill", P[2] + A([-.022, .004, -.002]), P[3] + A([.000, -.012, 0]), (-1, .42, -.01), (-.50, 1, -.04), 10, (.150, .215), .0270, 0., "p")
        q("grey", P[0] + A([-.030, .020, .012]), P[2] + A([-.012, -.010, .007]), (-1, .02, -.10), (-1, .25, -.10), 14, (.072, .064), .0230, 0., "c")
    quills(b, B, "tail", [(-.165, -.024, .020), (-.165, .024, .020)], [(-1, -.36, -.01), (-1, .36, -.01)], Z, 11, (.120, .120), .0290, 0, .0012, .03, seed, .0004); [twig(b, B, "leg", [A([-.085, e * .024, -.024]), A([-.135, e * .024, -.024]), A([-.180, e * .023, -.014])], (.0056, .0046, .0030), 7) for e in (-1, 1)]; return dict(buf=b, joints=B.sc.joints)

def piece(fn, pivot, dist, up, **v):
    def make(seed):
        d = fn(seed); V = np.concatenate(d["buf"].V); lo, hi = V.min(0), V.max(0); c = (lo + hi) / 2
        return dict(buf=d["buf"], hulls=[box_hull(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])], pivot=pivot, notes="A gull of no particular real species. Not skinned; the joint positions for a rig are in the generator (dt_gull.py).", view=dict(ring=False, **v), close=dict(at=(c[0] + .05, 0, up), dist=dist, pitch=8, az=-52), joints=d["joints"], lod="Nanite, or 3 LODs; feathers are thin closed blades")
    return make
standing_piece = piece(standing, "between the feet at ground level, looking along +X", .85, .19, az=-55, fill=.62, eye=.42, refs=False, target_z=.17)
resting_piece = piece(resting, "under the body on the ground, looking along +X", .75, .10, az=-55, fill=.62, eye=.42, refs=False, target_z=.10)
gliding_piece = piece(gliding, "centre of the body, looking along +X, wings along Y", 1.15, .02, az=-40, fill=.62, eye=.85, refs=False, ground=False, target_z=0.)
