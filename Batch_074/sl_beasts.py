"""Sleeping cat, swallows and their mud nests (kitchen window and stone arch bridge of the concept pictures)."""
from pose_base import *
from beasts_fur import hlids, paw
from orra_birds import pitch, wingfield, feathered, quillroom, scute, billroom, quills, rimpaint, scaled as _scaled
from orra_flora import EARTH
from sl_base import small
core.settle = lambda buf, **k: buf

# ------------------------------------------------------------------ cat, rolled up on a seat cushion
pol = lambda a, r, z: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)
CH = Head((-.050, -.074, .059), aim(9, -72, 8), 1.)
TRUNK = [pol(-34, .098, .060), pol(24, .104, .068), pol(84, .104, .067), pol(142, .098, .061)]
CNECK = [pol(150, .094, .062), pol(188, .088, .060), (-.066, -.050, .062)]
CTAIL = [(.100, -.072, .046), (.098, -.130, .024), (.040, -.171, .0165), (-.030, -.177, .0150), (-.096, -.158, .0140)]
CFORE = {1: [(-.060, .044, .046), (-.082, -.014, .028), (-.056, -.066, .018), (-.018, -.098, .0135)], -1: [(-.084, .040, .046), (-.112, -.016, .026), (-.100, -.066, .018), (-.070, -.108, .0135)]}
CHIND = [(.104, -.046, .036), (.066, -.086, .018), (.012, -.112, .0120)]
SPINE = np.vstack([A(TRUNK), A(CNECK)])
def cathead(s, H):
    B_ = lambda p, r, kk, **o: s.ball(H(*p), A(r), kk, R=H.M, **o); b_ = lambda p, q, ra, rb, kk, sq=1.: s.bone(H(*p), H(*q), ra, rb, kk, sq, H.M[:, 1])
    B_((0, 0, 0), (.043, .0405, .0355), .020); s.both(lambda e: B_((.010, e * .0215, -.0120), (.0250, .0200, .0185), .012)); b_((.016, 0, .0095), (.0465, 0, -.0035), .0145, .0075, .010); B_((.0400, 0, -.0140), (.0165, .0170, .0125), .009); s.both(lambda e: B_((.0455, e * .0072, -.0145), (.0100, .0092, .0082), .004)); B_((.0405, 0, -.0245), (.0100, .0095, .0066), .006); B_((.0545, 0, -.0070), (.0038, .0052, .0034), .002)
    for e in (-1, 1):
        P, r, f = [H(-.004, e * .0225, .018), H(-.008, e * .0290, .0345), H(-.011, e * .0330, .0500)], [.0190, .0135, .0024], H.dir(.84, e * .50, .16)
        s.chain(P, r, .009, .34, f, n=6); B_((.0050, e * .0300, .0335), (.0062, .0088, .0140), .005, neg=True); web(s, P, r, .009, .34, f, 6); B_((.0285, e * .0180, .0042), (.0098, .0074, .0066), .005)                 # closed eye: only the bulge of the ball under the lid, the slit is painted
@animal("CatTabby", .0044, px=2048, split=True)
def cat():
    s = Sculpt(); s.chain(TRUNK, [.059, .060, .061, .056], .02, .94, n=14, side=(0, 0, 1.)); s.ball(pol(-30, .104, .056), (.060, .050, .052), .03, R=rot("z", math.radians(60))); s.ball(pol(138, .098, .052), (.056, .046, .048), .03, R=rot("z", math.radians(48))); s.ball((.006, -.006, .040), (.078, .062, .040), .03); s.chain(CNECK, [.050, .044, .038], .03, .95, n=8)
    for e, L in CFORE.items(): s.chain(L, [.0300, .0190, .0128, .0118], .014, n=9); d = unit(A(L[3]) - A(L[2])) * A([1, 1, 0]); M = np.stack([unit(d), np.cross(Z, unit(d)), Z], 1); paw(s, L[3], M, .74)
    s.ball(A(CHIND[0]) + A([-.004, .018, .016]), (.046, .040, .044), .02); s.chain(CHIND, [.0230, .0140, .0122], .014, n=8); d = unit((A(CHIND[2]) - A(CHIND[1])) * A([1, 1, 0])); paw(s, CHIND[2], np.stack([d, np.cross(Z, d), Z], 1), .80, True)
    s.chain(CTAIL, [.0195, .0175, .0160, .0150, .0085], .012, .98, n=18); cathead(s, CH); s.joint(pelvis=TRUNK[0], spine=TRUNK[1], chest=TRUNK[3], neck=CNECK[1], head=tuple(CH.O), tail_1=CTAIL[0], tail_3=CTAIL[2])
    def paint(P, N, st, cl):
        K = CH.back(P.copy()); n1, n2 = fbm3(P * 16, 611, 3), fbm3(P * 46, 612, 2); t, _ = arclen(P, SPINE); tt, dt = arclen(P, CTAIL); onT = (dt < .024) & (P[:, 1] < -.095) & (P[:, 2] < .055); hd = sstep(.058, .048, np.linalg.norm(K / A([1.25, 1., 1.2]) - A([.006, 0, .008]), axis=1))
        c = shades(.5 + .30 * n1 + .22 * n2, (.300, .235, .170), (.430, .345, .255), (.540, .450, .345)); dark = (.098, .078, .062); w = .5 + .5 * np.sin(2 * np.pi * t / .037 + 3.4 * n1 + 1.2 * n2); up = sstep(-.35, .75, N[:, 2]); gap = sstep(-.42, .10, fbm3(P * 30, 613, 2) + .55 * up); band = sstep(.52, .90, w) * sstep(-.72, -.10, N[:, 2]) * gap; body = over(c, dark, band * (.52 + .26 * up)); body = over(body, (.600, .510, .400), sstep(.32, .06, w) * .25); body = over(body, (.700, .625, .520), sstep(-.25, -.75, N[:, 2] + .2 * n1) * .8)
        lr = np.full(len(P), 9.); lt = np.zeros(len(P))
        for L in (*CFORE.values(), CHIND): q, d = arclen(P, L); k = d < lr; lr[k], lt[k] = d[k], q[k]
        legs = sstep(.027, .019, lr) * (P[:, 2] < .040); body = over(body, over(c * 1.10, dark, sstep(.66, .86, .5 + .5 * np.sin(2 * np.pi * lt / .021 + 1.8 * n1)) * .75), legs)
        body = np.where(onT[:, None], over(over(c, dark, sstep(.55, .80, .5 + .5 * np.sin(2 * np.pi * tt / .034 + 1.2 * n1)) * .92), dark, sstep(.236, .262, tt)), body)
        x, y, z = K.T; h = c * 1.04; m = sstep(.50, .82, .5 + .5 * np.cos(2 * np.pi * np.abs(y) / .0118 + .7 * n2)) * sstep(.010, .020, z) * sstep(.036, .020, x); h = over(h, dark, m * .70); q = np.abs(y) - .0245; ck = sstep(.50, .80, .5 + .5 * np.sin(2 * np.pi * (z + .45 * x) / .0135 + .6 * n2)) * sstep(-.006, .006, q) * sstep(.024, .004, x) * sstep(.012, .002, z); h = over(h, dark, ck * .62)
        h = over(h, (.760, .695, .600), near(K, (.043, 0, -.017), (.016, .0165, .0125), .45)); h = over(h, (.700, .620, .510), sstep(-.016, -.028, z)); 
        for e in (-1, 1): h = over(h, (.560, .470, .365), near(K, (.031, e * .0185, .0105), (.010, .0085, .0034), .7) * .55); h = over(h, (.560, .420, .365), near(K, (.005, e * .0298, .0335), (.008, .0082, .0140), .3) * sstep(-.1, .3, N @ CH.dir(.84, e * .50, .16)))
        lid = .0014 + 30 * np.square(np.clip(x - .0300, -.012, .012)); h = over(h, (.060, .045, .040), sstep(.0013, .0005, np.abs(z - lid)) * sstep(.0112, .0092, np.abs(x - .0300)) * sstep(.008, .011, np.abs(y)) * .95); h = over(h, dark, sstep(.0016, .0006, np.abs(z - .0020 - .30 * (.0190 - x))) * (x < .0190) * (x > .004) * sstep(.015, .020, np.abs(y)) * .6); c = lerp(body, h, hd); c, hh, r = coat(c, st, cl, .40, .25); c = over(c, (.115, .080, .070), hd * (sstep(.0011, .0004, np.abs(y)) * sstep(-.0105, -.0125, z) * (z > -.021) * (x > .040) + sstep(.0013, .0005, np.abs(z + .0205 - .25 * np.abs(y))) * (x > .036) * (np.abs(y) < .0125)) * .9)
        w_ = near(K, (.0548, 0, -.0068), (.0042, .0056, .0038), .25) * hd; return over(c, (.470, .270, .235), w_), hh * (1 - w_), r * (1 - w_) + .45 * w_
    def flow(P, N):
        S_ = np.stack([catmull(SPINE[:, i], np.linspace(0, len(SPINE) - 1, 40)) for i in range(3)], 1); i = np.linalg.norm(P[:, None] - S_[None, :-1], axis=2).argmin(1) if len(P) < 60000 else np.concatenate([np.linalg.norm(q[:, None] - S_[None, :-1], axis=2).argmin(1) for q in np.array_split(P, len(P) // 40000 + 1)]); d = -nrm(S_[i + 1] - S_[i]); K = CH.back(np.array(P, float)); hd = sstep(.058, .048, np.linalg.norm(K / A([1.25, 1., 1.2]) - A([.006, 0, .008]), axis=1))[:, None]; tt, dt = arclen(P, CTAIL); T_ = A(CTAIL); j = np.linalg.norm(P[:, None] - T_[None, :-1], axis=2).argmin(1); on = ((dt < .024) & (P[:, 1] < -.095) & (P[:, 2] < .055))[:, None]
        return np.where(on, nrm(T_[j + 1] - T_[j]), d * (1 - hd) + CH.dir(-1, 0, .25) * hd) + A([0, 0, -.15])
    return s, paint, flow, dict(L=9)
def cat_mesh(seed):
    B = cat(); b = PBuf(); B.add(b, B.mat, seed); hd = lambda P: np.linalg.norm(CH.back(np.array(P, float)) / A([1.25, 1., 1.2]) - A([.006, 0, .008]), axis=1)
    locks(b, B, B.mat, seed + 1, 6400, .0105, .0030, .075, B.flow, lambda P: sstep(.046, .060, hd(P)) * sstep(.004, .016, P[:, 2])); locks(b, B, B.mat, seed + 2, 420, .0085, .0024, .12, B.flow, lambda P: near(CH.back(np.array(P, float)), (.004, .032, -.012), (.018, .012, .014), .5) + near(CH.back(np.array(P, float)), (.004, -.032, -.012), (.018, .012, .014), .5))
    for e in (-1, 1): [rod(b, CH(.0480, e * (.0085 + .001 * i), -.0140 - .0016 * i), CH(.040 - .010 * i, e * (.052 + .004 * i), -.012 - .006 * i), .00024, HORN, seed, 4) for i in range(4)]
    return dict(buf=b, joints=B.sc.joints, hulls=[disc_hull(.172, 0, .125, 10)])

# ------------------------------------------------------------------ swallow: slate blue back, clay-red throat, pale belly, forked tail
SW_UP, SW_THROAT, SW_BELLY = (.095, .125, .170), (.400, .185, .120), (.720, .660, .560)
def swallow_paint(O, ax):
    def paint(P, N, st, cl):
        n1 = fbm3(P * 90, 621, 3); q = (P - O); c = shades(.5 + .30 * n1, (.070, .095, .135), SW_UP, (.140, .180, .225)); up = N @ A([-ax[2], 0, ax[0]]); l = q @ A(ax); tr = sstep(.0185, .0150, np.abs(P[:, 1])); c = over(c, SW_BELLY, sstep(.02, -.30, up + .12 * n1) * tr); c = over(c, (.300, .315, .330), sstep(.05, -.40, up) * (1 - tr)); c = over(c, SW_THROAT, sstep(-.004, .004, l + .010) * sstep(.05, -.25, up + .1 * n1) * tr); c = over(c, SW_THROAT, near(P, O + A(ax) * .0125 + A([0, 0, .0040]), (.0050, .0080, .0045), .4)); c = over(c, SW_UP, sstep(.0035, .001, np.abs(l + .0165)) * sstep(.20, -.10, up)); return over(c, (.03, .03, .035), 0 * l), st * .05, .52 + .25 * sstep(.1, -.25, up)
    return paint
SWC = dict(quill=quillroom((.105, .118, .135), (.060, .070, .085)), tail=quillroom((.095, .110, .130), (.060, .070, .085)), bill=billroom((.075, .070, .068), (.040, .038, .037)), leg=scute((.120, .095, .080), 12))
SWX = [("quill", .013, .125), ("tail", .012, .110), ("bill", .012, .012), ("leg", .010, .020)]
@animal("Swallow", .0020, px=1024, extra=SWX)
def swallow_fly():
    s = Sculpt(); O = A([.0525, 0, .0075]); s.chain([(-.052, 0, -.001), (-.018, 0, .001), (.012, 0, .002), (.036, 0, .005)], [.0062, .0150, .0168, .0140], .006, 1., n=9); s.ball(O, (.0158, .0140, .0135), .007); s.bone(O + A([.010, 0, -.001]), O + A([.0190, 0, -.0022]), .0066, .0030, .004, .8, (0, 0, 1.))
    for e in (-1, 1): s.chain([(.030, e * .008, .011), (.044, e * .034, .0165), (.034, e * .062, .0190), (.020, e * .082, .0185)], [.0066, .0050, .0042, .0032], .005, .46, (0, 0, 1.), n=12); s.ball(O + A([.0070, e * .0125, .0018]), .0020, .0015, neg=True)
    return s, swallow_paint(O, (1., 0, 0)), lambda P, N: A([-1., 0, 0]) + 0 * P, dict(O=O, L=6, cells=SWC)
def swallow_wing(b, B, e, seed, T, sweep_=0.):
    """Open wing: hand feathers fan from the tip inwards, arm feathers lie close to the body, two rows of coverts above."""
    p = lambda x, y, z: T(A([x, e * y, z])); d = lambda x, y, z: T(A([x, e * y, z])) - T(A([0, 0, 0])); up = unit(d(0, 0, 1)); s = lambda k: key_seed(seed, k, e)
    quills(b, B, "quill", [p(.020, .080, .0175), p(.036, .050, .0160)], [d(-.46 - sweep_, .89, 0), d(-.97, .24, -.02)], up, 9, (.128, .064), .0150, 0, .0007, .010, s("p"), .0004, .06); quills(b, B, "quill", [p(.035, .046, .0150), p(.014, .011, .0100)], [d(-.98, .19, -.02), d(-1., .02, -.03)], up, 8, (.058, .050), .0140, 0, .0007, .02, s("s"), .0004)
    quills(b, B, "quill", [p(.026, .078, .0200), p(.038, .046, .0190)], [d(-.60 - sweep_, .80, 0), d(-.97, .24, 0)], up, 8, (.044, .030), .0120, 0, .0006, .03, s("c"), .0004); quills(b, B, "quill", [p(.040, .044, .0185), p(.020, .012, .0140)], [d(-.98, .17, 0), d(-1., .02, 0)], up, 7, (.030, .026), .0120, 0, .0006, .03, s("d"), .0004)
    [quills(b, B, "quill", [p(*a_), p(*b_)], [d(*c_), d(*d_)], up, n_, (l_, l_), .0100, 0, .0006, .10, s(k_), .0003) for k_, n_, l_, a_, b_, c_, d_ in (("e", 10, .021, (.0245, .0830, .0212), (.0475, .0350, .0205), (-.66 - sweep_, .74, -.02), (-.97, .24, -.05)), ("f", 7, .019, (.0480, .0330, .0205), (.0360, .0100, .0170), (-.97, .20, -.05), (-1., .02, -.06)))]
def swallow_tail(b, B, seed, root=(-.050, 0, .0015), d=(-1., 0, 0), side=1., L=1.):
    d = unit(A(d, float)); up = unit(A([-d[2], 0, d[0]]) * -1 if d[0] < 0 else A([0, 0, 1.])); up = up if up[2] > 0 else -up; Y_ = np.cross(up, d); r = A(root, float)
    for e in (-1, 1): D = lambda a: unit(d + Y_ * e * a * side); quills(b, B, "tail", [r + Y_ * e * .0010, r + Y_ * e * .0045], [D(.05), D(.17)], up, 4, (.040 * L, .058 * L), .0105, 0, .0006, 0., key_seed(seed, "t", e), .0004); quills(b, B, "tail", [r + Y_ * e * .0052] * 2, [D(.21)] * 2, up, 1, (.106 * L, .106 * L), .0072, 0, .0006, .0, key_seed(seed, "o", e), .0028)
def swallow_head(b, B, O, seed, ax=(1., 0, 0)):
    M = np.stack([unit(A(ax, float)), A([0, 1., 0]), np.cross(unit(A(ax, float)), A([0, 1., 0]))], 1); q = lambda x, y, z: O + M @ A([x, y, z])
    for e in (-1, 1): eye(b, q(.0070, e * .0121, .0018), .0024, M @ A([.32, e * .93, .10]), "dark", seed, 12)
    twig(b, B, "bill", [q(.0150, 0, -.0016), q(.0195, 0, -.0024), q(.0240, 0, -.0040)], (.0030, .0020, .0004), 8)
def swallow_glide(seed):
    B = swallow_fly(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]; [swallow_wing(b, B, e, seed, lambda v: v) for e in (-1, 1)]; swallow_tail(b, B, seed); swallow_head(b, B, O, seed); return dict(buf=b, joints=B.sc.joints, hulls=[])
def swallow_bank(seed):
    """The same bird in a tight turn: wings drawn back, body rolled over by 52 degrees, tail spread."""
    B = swallow_fly(); q = PBuf(); B.add(q, B.mat, seed, 0.); O = B.o["O"]
    for e in (-1, 1): a = .16 * e; R = rot("x", a); c = A([.030, e * .010, .012]); swallow_wing(q, B, e, seed + 3, lambda v, R=R, c=c: c + R @ (v - c) if abs(v).sum() else v * 0 + c - R @ c, .34)
    swallow_tail(q, B, seed + 3, side=1.9); swallow_head(q, B, O, seed); b = PBuf(); b.merge(q.xform(rot("z", .10) @ rot("y", -.12) @ rot("x", .90))); return dict(buf=b, hulls=[])
@animal("SwallowAtRest", .0025, px=1024, extra=SWX)
def swallow_sit():
    a = .92; M = pitch(a); O = A([.0170, 0, .0800]); s = Sculpt(); s.ball((-.002, 0, .0450), (.0330, .0178, .0180), .008, M); s.ball((.0055, 0, .0560), (.0200, .0170, .0165), .008, M); s.bone((-.014, 0, .029), (-.028, 0, .0090), .0110, .0045, .010, 1.1); s.bone((.010, 0, .063), O, .0150, .0130, .008); s.ball(O, (.0160, .0140, .0135), .007); s.bone(O + A([.0095, 0, -.001]), O + A([.0182, 0, -.0020]), .0062, .0030, .004, .8, (0, 0, 1.))
    for e in (-1, 1): s.ball((-.0065, e * .0145, .0440), (.0290, .0055, .0120), .004, pitch(.98)); s.ball(O + A([.0070, e * .0125, .0018]), .0020, .0015, neg=True); s.bone((.003, e * .0065, .026), (.0030, e * .0070, .0100), .0052, .0022, .005)
    ax = (math.cos(a), 0, math.sin(a)); base = swallow_paint(O, (1., 0, 0))
    def paint(P, N, st, cl):
        n1 = fbm3(P * 90, 623, 3); c = shades(.5 + .30 * n1, (.070, .095, .135), SW_UP, (.140, .180, .225)); bk = N @ A([-ax[2], 0, ax[0]]); y, z = P[:, 1], P[:, 2]; c = over(c, SW_BELLY, sstep(.30, .02, bk + .12 * n1) * sstep(.080, .070, z)); hd = sstep(.066, .074, z + .3 * (P[:, 0] - .012)); K = P - O; h = over(c, SW_THROAT, sstep(-.0010, -.0040, K[:, 2]) * sstep(-.010, .002, K[:, 0])); h = over(h, SW_THROAT, near(K, (.0135, 0, .0035), (.0050, .0080, .0045), .4)); h = over(h, SW_UP, near(K, (-.004, 0, .006), (.014, .016, .009), .3) * (1 - near(K, (.0135, 0, .0035), (.0045, .0075, .0040), .4))); c = lerp(c, h, hd); c = over(c, SW_THROAT, near(P, (.0225, 0, .066), (.010, .012, .008), .5)); return c, st * .05, .60 + 0 * z
    return s, paint, lambda P, N: A([-.6, 0, -.8]) + 0 * P, dict(O=O, L=6, cells=SWC)
def swallow_rest(seed):
    """Sitting upright on a wire or a ledge; wings folded, crossed over the root of the tail."""
    B = swallow_sit(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]
    for e in (-1, 1):
        quills(b, B, "quill", [(-.0175, e * .0175, .0400), (-.0225, e * .0120, .0360)], [(-.62, -e * .115, -.78), (-.64, -e * .20, -.75)], (-.50, e * .74, .45), 6, (.098, .058), .0088, 0, .0006, .0, key_seed(seed, "q", e), .0005); quills(b, B, "quill", [(-.0050, e * .0195, .0470), (-.0165, e * .0130, .0500)], [(-.58, -e * .05, -.81), (-.62, -e * .10, -.78)], (-.45, e * .80, .42), 5, (.040, .032), .0098, 0, .0006, .02, key_seed(seed, "c", e), .0005)
        P = A([.0010, e * .0072, .0036]); twig(b, B, "leg", [(.0030, e * .0070, .0135), (.0022, e * .0072, .0080), P, P + A([-.0008, 0, -.0032])], (.0013, .0011, .0011, .0013), 7); r = .0052
        for oy, s_ in ((-.0030, 1), (0, 1), (.0030, 1), (0, -1)): t = np.linspace(0, 1, 8); a_ = np.radians(92 - s_ * (8 + (118 if s_ > 0 else 104) * t)); twig(b, B, "leg", np.stack([(r + .0007) * np.cos(a_), e * .0072 + oy * np.minimum(t * 3, 1), (r + .0007) * np.sin(a_) - r], 1), (.0009, .0008, .0007, .0003), 6)
    swallow_tail(b, B, seed, (-.0265, 0, .0110), (-.60, 0, -.80), .55, .92); swallow_head(b, B, O, seed); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.05, .035, -.02, .02, 0, .092)])

# ------------------------------------------------------------------ nests of mud pellets
def mud_cup(b, c, R, H, seed, yaw=0., depth=.86, wall=.016, straw=16, n=100, m=36):
    """Half bowl of mud pellets against a wall (y = 0, the wall lies at +Y). c = middle of the rim on the wall."""
    q = PBuf(); g = np.random.default_rng(seed); t = np.linspace(0, np.pi, n); v = np.linspace(0, 1, m); prof = lambda k: np.sin(k * np.pi / 2) ** .92; th, vv = np.meshgrid(t, v); rr = R * (.05 + .95 * prof(vv)); lean_ = 1 + .05 * fbm3(np.stack([np.cos(th), np.sin(th), vv], -1).reshape(-1, 3) * 1.4 + seed % 17, 5, 3).reshape(th.shape)
    zrim = .010 * fbm3(np.stack([np.cos(t) * 1.6, np.sin(t) * 1.6, 0 * t], 1) + seed % 13, 7, 3); X_ = rr * lean_ * np.cos(th); Y_ = -rr * lean_ * np.sin(th) * depth; Z_ = -H * np.cos(vv * np.pi / 2) + zrim * vv; G = np.stack([X_, Y_, Z_], -1)
    du = np.cumsum(np.r_[0, np.linalg.norm(np.diff(G[-1], axis=0), axis=1)]); s_ = np.interp(th, t, du) * (rr / R); w_ = np.cumsum(np.vstack([np.zeros(n), np.linalg.norm(np.diff(G, axis=0), axis=2)]), 0); p = .0125; row = np.floor(w_ / (p * .80)); u = s_ / p + .5 * (row % 2) + .22 * np.sin(row * 2.3); col_ = np.floor(u); h1 = np.random.default_rng(seed + 1).random((400, 400)); r1 = h1[(row.astype(int) * 7) % 400, (col_.astype(int) * 13 + row.astype(int)) % 400]; fu, fv = (u - col_) * 2 - 1, (w_ / (p * .80) - row) * 2 - 1; bump = np.sqrt(np.maximum(1 - .82 * (fu ** 2 + fv ** 2) / (.85 + .4 * r1), 0)); N_ = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); N_ = N_ / np.maximum(np.linalg.norm(N_, axis=-1, keepdims=True), 1e-9); N_ = np.where((N_ * (G * A([1, 1, .3]))).sum(-1, keepdims=True) < 0, -N_, N_); G = G + N_ * (.0056 * bump * (.6 + .7 * r1))[..., None]; G[:, 0, 1] = G[:, -1, 1] = .012
    k = np.r_[1., .97, .88, .70, .46, .20]; ins = np.stack([np.stack([(R * a - wall) * np.cos(t), -(R * a - wall) * depth * np.sin(t) * 1., zrim + z], 1) for a, z in zip(k, (-.004, -.012, -H * .36, -H * .56, -H * .68, -H * .72))]); ins[:, 0, 1] = ins[:, -1, 1] = .012; ins = np.where(np.abs(ins) < 1e-4, 0, ins); W = np.concatenate([G, ins]); M_ = len(W); I = np.arange(M_ * n).reshape(M_, n); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); Q = W.reshape(-1, 3); fn = np.cross(Q[F[:, 2]] - Q[F[:, 0]], Q[F[:, 3]] - Q[F[:, 1]]); i = (m - 2) * (n - 1) // 2 + (n - 1) // 2; F = F if fn[i] @ A([0, -1, 0]) > 0 else F[:, ::-1]
    L1 = np.cumsum(np.vstack([np.zeros(n), np.linalg.norm(np.diff(W, axis=0), axis=2)]), 0).ravel(); L0 = np.tile(du, M_); U = np.stack([L0, L1], 1); C = np.zeros((len(Q), 4)); C[:, 2] = np.r_[np.tile(.12 + .85 * (1 - bump.ravel()) ** 1.5, 1), np.full(len(ins) * n, .75)]; C[:, 3] = np.r_[(.25 + .5 * r1).ravel(), np.full(len(ins) * n, .4)]; q.add(Q, F, U[F] / core.TILE_M[EARTH], C, EARTH)
    for i in range(straw):
        a = g.uniform(.12, np.pi - .12); r = (R - wall * .5) * g.uniform(.92, 1.02); o = A([r * math.cos(a), -r * depth * math.sin(a), g.uniform(-.014, .004)]); d = unit(A([math.cos(a) * g.uniform(-.2, 1), -math.sin(a) * g.uniform(-.2, 1), g.uniform(-.5, .6)]) + .8 * A([-math.sin(a), -math.cos(a), 0]) * g.choice([-1, 1])); l = g.uniform(.018, .046); tube(q, path(key_seed(seed, i), [o - d * .012, o + d * l * .5 + Z * .003, o + d * l - Z * g.uniform(0, .012)], .001, 7), .0008, STRAW, 5, seed + i)
    for i in range(22):                                                                       # lining: stalks bent round the hollow
        a0, r = g.uniform(.1, 2.2), (R - wall) * g.uniform(.45, .84); a = a0 + np.linspace(0, g.uniform(.5, 1.1), 6); a = np.minimum(a, np.pi - .06); tube(q, np.stack([r * np.cos(a), -r * depth * np.sin(a), np.full(6, -H * (.70 - .42 * (r / (R - wall)) ** 3) + .0035 + g.uniform(0, .004))], 1), .0009, STRAW, 5, seed + 90 + i)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
NEST_VIEW = dict(small(-.04, 78, .84, .1), az=-62, eye=.13, ground_z=-.20)
def nest_one(seed): b = PBuf(); mud_cup(b, (0, 0, 0), .074, .086, seed, straw=20); return dict(buf=b, hulls=[box_hull(-.08, .08, -.07, .01, -.09, .008)])
def nest_three(seed):
    b = PBuf(); [mud_cup(b, c, R, H, key_seed(seed, i), straw=k) for i, (c, R, H, k) in enumerate((((-.150, 0, .014), .070, .080, 14), ((0, 0, -.012), .080, .096, 18), ((.146, 0, .022), .058, .062, 9)))]
    g = np.random.default_rng(seed + 9)                                                       # begun and given up: two rows of pellets on the stone
    for i in range(34): t = (i % 17) / 16; x = .235 + .085 * t; blob(b, (x, -.0015 - .003 * (i > 16), -.034 - .026 * math.sin(t * np.pi) + .0085 * (i > 16) + .0012 * g.normal()), (.0056, .0050, .0052), EARTH, seed + 30 + i, 1, .25)
    return dict(buf=b, hulls=[box_hull(-.235, .215, -.075, .01, -.125, .03)])
