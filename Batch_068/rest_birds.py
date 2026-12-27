"""Birds of Batch_068: out of the wind (ORRA-1921 to 1924), by the water (ORRA-2421 to 2424), other rest poses (ORRA-2921 to 2924).

Every bird is sculpted from its own joints; the feathers of the species come from the neutral birds of Batch_017 through `Repose`."""
from pose_base import *
from orra_flora import EARTH, BARK_OAK, CELL, blades, leaves
from orra_birds import *
from orra_birds import pitch, wingfield, quillroom, scute, billroom, shorebird, marshbird, riverduck, songbird
from birds_ages import Place, songbody, mb_body, heron_leg, perch_feet, toe_down, branch, SG_O, MB_O

SAND = "M_BM_JointGrit"; WATER = "M_BM_WaterFilm"; ROCK = "M_BM_LimestoneWeathered"
fur_locks = locks
def locks(b, body, mat, seed, n, L, w, lift, flow, mask=None, **o):
    """Feather tips: the shared fur locks, but their undersides get corners and normals of their own. The shared ones take the normal of the skin all round, so raised or hanging feathers were black from below."""
    q = type(b)(); fur_locks(q, body, mat, seed, n, L, w, lift, flow, mask, turn=False, **o); V, F, U, C, N = q.V[0], q.F[0].copy(), q.U[0], q.C[0], q.N[0]; k = 2 if o.get("mid") else 1; under = np.zeros((n, 3 * k), bool); under[:, 1::3] = True; under = under.ravel()
    G = F[under]; fn = nrm(np.cross(V[G[:, 1]] - V[G[:, 0]], V[G[:, 2]] - V[G[:, 0]])); u = np.unique(G[G >= 0]); new = np.full(len(V), -1); new[u] = len(V) + np.arange(len(u)); nn = np.zeros((len(V), 3)); [np.add.at(nn, G[G[:, j] >= 0, j], fn[G[:, j] >= 0]) for j in range(4)]; F[under] = np.where(G >= 0, new[np.maximum(G, 0)], -1)
    return b.add(np.vstack([V, V[u]]), F, U, np.vstack([C, C[u]]), mat, n=np.vstack([N, nrm(nn[u])]))
def seated(B, c, n, r, out=.45):
    """Place of an eyeball whose dome stands out of the feathers by the part `out` of its radius, however thick the feathers are there."""
    c, n = A(c, float), unit(A(n, float)); q = B.V - c; t = q @ n; d = np.linalg.norm(q - t[:, None] * n, axis=1); k = (d > 1.1 * r) & (d < 2. * r) & (t > -r) & (t < 8 * r) & (B.N @ n > .2); return c + n * max(0., float(np.median(t[k])) - (.62 - out) * r)
def held(fn):
    """Mesh function whose collision boxes are drawn in to the surface that lies inside them."""
    def go(*a, **k):
        d = fn(*a, **k); V = np.vstack(d["buf"].V)
        if d.get("hulls"):
            H = []
            for h in d["hulls"]:
                lo, hi = A(h, float).min(0), A(h, float).max(0); q = V[((V >= lo) & (V <= hi)).all(1)]
                if len(q): a_, c_ = q.min(0), q.max(0); H.append(box_hull(a_[0], c_[0], a_[1], c_[1], a_[2], c_[2]))
            d["hulls"] = H
        return d
    go.__name__, go.__doc__ = fn.__name__, fn.__doc__; return go
def repaint(P, c, st, at, radii, col, pick): return lerp(c, A(col) * (.86 + .28 * st + .16 * fbm3(P * 70, 5, 3))[:, None], np.clip(near(P, at, radii, .35) * pick(c), 0, 1))          # pick(c) = which colours give way
def bough(b, seed, P, r, twigs=(), leaf=(), size=.036, bark=BARK_OAK):
    """Round twig with closed ends, side twigs and a few leaves."""
    n = 30; limb(b, path(seed, P, .0, n), np.linspace(*r, n), bark, seed, rough=.10, seg=16, base_cap=True); [limb(b, path(seed + i, t, 0, 12), np.linspace(*q, 12), bark, seed + i, rough=.1, seg=9) for i, (t, q) in enumerate(twigs, 1)]
    if len(leaf): L = A(leaf, float); g = np.random.default_rng(seed); n = len(L); leaves(b, L[:, :3], L[:, 3:], Z, g.uniform(.85, 1.15, n) * size, g.uniform(.44, .52, n) * size, CELL["orchard"], LEAF8, .15)
def turn(roll=0., pit=0., yaw=0.):
    """Body frame in degrees: roll > 0 = right side up, pit > 0 = breast up, yaw > 0 = to the left."""
    return rot("z", math.radians(yaw)) @ pitch(math.radians(pit)) @ rot("x", math.radians(roll))
def boulder(b, seed, solids, h, moss=.2, wet=.1, amp=1., mat=ROCK, base=0., soak=None):
    """Water-worn limestone of smoothly joined lumps; solids = (centre, radii, blend). Cut off flat a little under z = base. soak(V) = how wet it is."""
    s = Sculpt(); [s.ball(c, r, k) for c, r, k in solids]; sc = max(max(r) for _, r, _ in solids) / .15
    D = Body(s, h, 2, disp=lambda P: amp * sc * (.0060 * fbm3(P * 11 / sc, seed % 97, 3) - .0035 * np.abs(noise3(P * A([8, 8, 21]) / sc, seed % 89)) + .0012 * fbm3(P * 60 / sc, seed % 83, 2))); V, F = D.V, D.F; F = F[(V[F][..., 2] > base - .02 * sc).any(1)]; u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); V, N, F = V[u].copy(), D.N[u], r[F]; V[:, 2] = np.maximum(V[:, 2], base - .02 * sc)
    fn = np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]); keep = np.linalg.norm(fn, axis=1) > 1e-10; F, fn = F[keep], nrm(fn[keep]); ax = np.abs(fn).argmax(1); U = np.stack([np.where((ax == 0)[:, None], V[F][..., 1], V[F][..., 0]), np.where((ax == 2)[:, None], V[F][..., 1], V[F][..., 2])], -1) / core.TILE_M[mat]
    C = np.zeros((len(V), 4)); C[:, 0] = np.clip(soak(V) if soak else wet, 0, 1); C[:, 1] = np.clip(moss * 1.7 * sstep(.15, .75, N[:, 2] + .5 * fbm3(V * 9 / sc, 9, 3)), 0, 1); C[:, 2] = np.clip(.28 + .35 * fbm3(V * 10 / sc, 4, 2) - .25 * N[:, 2], 0, 1); C[:, 3] = .5; b.add(V, F, U, C, mat); return V
def floor(b, seed, rx, ry, h, mat=SAND, wet=lambda x, y: .4 + 0 * x, nr=26, na=80, wob=.07, dive=.010, grime=.12):
    """Oval piece of ground with the surface h(x, y); its rim dives under z = 0."""
    a = np.arange(na) * 2 * np.pi / na; w = 1 + wob * (np.sin(3 * a + seed % 7) * .5 + np.sin(5 * a + seed % 5) * .3 + np.sin(11 * a + 1) * .2); t = np.linspace(0, 1, nr + 1)[1:] ** .85; x = (t[:, None] * rx * w * np.cos(a)).ravel(); y = (t[:, None] * ry * w * np.sin(a)).ravel(); tt = np.repeat(t, na); z = h(x, y) * (1 - tt ** 6) - dive * tt ** 6
    V = np.vstack([[[0, 0, float(h(A([0.]), A([0.]))[0])]], np.stack([x, y, z], 1)]); i = 1 + np.arange(nr * na).reshape(nr, na); j = np.roll(i, -1, 1); F = np.vstack([np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4), np.stack([np.zeros(na, int), i[0], j[0], np.full(na, -1)], 1)]); C = np.zeros((len(V), 4)); C[:, 0] = np.clip(wet(V[:, 0], V[:, 1]), 0, 1); C[:, 2] = grime; C[:, 3] = .5; U = V[:, :2] / core.TILE_M[mat]; return b.add(V, F, U[np.where(F < 0, F[:, :1], F)], C, mat)
def film(b, seed, c, rx, ry, z, na=56):
    """Thin sheet of still water, one plane that faces up; its rim lies inside the ground."""
    a = np.arange(na) * 2 * np.pi / na; w = 1 + .07 * np.sin(3 * a + seed % 7) + .04 * np.sin(5 * a + seed % 5); V = np.vstack([[[c[0], c[1], z]]] + [np.stack([c[0] + t * rx * w * np.cos(a), c[1] + t * ry * w * np.sin(a), z + 0 * a], 1) for t in (.5, 1.)]); i = 1 + np.arange(na); j = np.roll(i, -1)
    F = np.vstack([np.stack([0 * i, i, j, 0 * i - 1], 1), np.stack([i, i + na, j + na, j], 1)]); U = V[:, :2]; return b.add(V, F, U[np.where(F < 0, F[:, :1], F)], (1, 0, 0, .5), WATER)
def soaked(b, n0, fn):
    """Sets the wetness of everything that was added since n0 buffers: fn(V) -> 0..1."""
    for k in range(n0, len(b.V)): C = np.array(np.broadcast_to(b.C[k], (len(b.V[k]), 4)), float); C[:, 0] = np.maximum(C[:, 0], np.clip(fn(b.V[k]), 0, 1)); b.C[k] = C
def footing(b, B, c, R, k, L, r, **o): q = PBuf(); foot(q, B, (0, 0, k), 0., L, r, **o); b.merge(q.xform(R, A(c, float) - R @ A([0, 0, k])))            # foot that stands on, or hangs from, any plane
def lidded(H, p, r, col, line):
    """Closed eye: an even lid with one dark line, painted over the ring of the open eye."""
    def go(P, c):
        K = H.back(P)
        for e in (-1, 1): q = K - A(p) * A([1, e, 1]); w = np.linalg.norm(q / A([1.25 * r, 2.4 * r, 1.0 * r]), axis=1); c = over(c, col, sstep(1.25, .95, w)); c = over(c, line, sstep(.16 * r, .06 * r, np.abs(q[:, 2] + .28 * r - .30 * q[:, 0] ** 2 / r)) * sstep(1.1, .9, np.abs(q[:, 0]) / r) * (np.abs(q[:, 1]) < 2 * r))
        return c
    return go

def shank(b, B, hip, an, f, r, cell="leg", k=8):
    """Bare leg: straight from the feathers to the ankle, straight on to the foot, with a knob at the joint. r = (at the feathers, thin, ankle, thin, foot)."""
    hip, an, f = A(hip, float), A(an, float), A(f, float); t = A([0, .5, .84, 1.])[:, None]; q = A([.16, .5, 1.])[:, None]; P = np.vstack([hip + (an - hip) * t, an + (f - an) * q]); return twig(b, B, cell, P, (r[0], r[1], r[1] * 1.12, r[2], r[3] * 1.12, r[3], r[4]), k)

# =====================================================================================
# SHOREBIRD   1921 crouched behind a stone   2421 long bill in wet sand   2921 stretching a wing and a leg
# =====================================================================================
WT = [(-.108, 0, .0555), (-.045, 0, .049), (0, 0, .048), (.045, 0, .056)]; WR = A([.0085, .0365, .0440, .0405]); WN = [(.044, 0, .060), (.055, 0, .077), (.0645, 0, .090)]; WNR = [.034, .0262, .0215]; WO = (.0705, 0, .0985); WWING = [(.045, 1, .062), (-.012, 1, .054), (-.070, 1, .056)]
def along(old, ro, new, rn):
    """The neutral limb with as many joints as the new one, at the same parts of its length; arguments 2 to 4 of Repose.chain."""
    d = lambda P: np.r_[0, np.cumsum(np.linalg.norm(np.diff(A(P, float), axis=0), axis=1))]; t, q = d(old), d(new); t, q = t / t[-1], q / q[-1]; return np.stack([np.interp(q, t, A(old, float)[:, i]) for i in range(3)], 1), rn, np.interp(q, t, ro)
def wader(T, H, NK, nr, flat=1., wide=1., wings=(-1, 1), hips={}, muz=1., eyes={}):
    """Body of the shorebird. NK, nr = neck; wide, flat = girth across and up; hips = {side: (hip, end of the feathered thigh)}."""
    s = Sculpt(); m = Repose(); k = T.k; q = A([1, wide, flat]); T.ball(s, (-.004, 0, .0440), A((.072, .0440, .0440)) * q, .02); T.ball(s, (.033, 0, .0510), A((.042, .0395, .0420)) * q, .02); T.bone(s, (-.045, 0, .049), (-.108, 0, .0555), .0300 * flat, .0060, .02, 1.15 * wide / flat); s.chain(NK, nr, .018 * k, n=9); s.ball(H(0, 0, 0), A((.0225, .0198, .0192)) * H.k, .012, R=H.M); s.bone(H(.012, 0, -.002), H(.0245 * muz, 0, -.0035), .0095 * H.k, .0045 * H.k, .008)
    for e in (-1, 1): s.ball(A(eyes[e][0]) - unit(A(eyes[e][1])) * .0012 if eyes else H(.0065, e * .0178, .0030), .0036 * H.k, .0025, neg=True)          # eyes = {side: (point on the skin, direction)} where fluffed feathers bury the usual place
    for e in wings: T.ball(s, (-.012, e * .0335 * wide, .0540), (.068, .0125, .0265 * flat), .006, pitch(.06))
    for e, (a, c) in hips.items(): s.bone(a, c, .0150 * k, .0052 * k, .012 * k); m.chain([a, c], [(.002, e * .010, .030), (.002, e * .010, .008)], [.0150 * k, .0052 * k], [.015, .006], gain=.85)
    m.chain([T(*p) for p in WT], WT, WR * k * (flat + wide) / 2, WR, ref=T.d(Y)); m.chain(NK, *along(WN, WNR, NK, nr), ref=T.d(Y), gain=1.05); m.head(H, (-.004, 0, 0), (.020, 0, -.003), .0185, 1.45)
    s.joint(body=T(-.01, 0, .045), chest=T(.036, 0, .052), neck=NK[1], head=H(-.006, 0, 0), tail=T(-.095, 0, .054), wing_l=T(.045, .036 * wide, .062), **{f"hip_{'l' if e > 0 else 'r'}": h[0] for e, h in hips.items()}); return s, m
def wader_bits(b, B, T, H, seed, sides=(-1, 1), wide=1., z=0., tail=(.20, .20), L=.040, n=5, eyes={}): 
    for e in (-1, 1): d = H.dir(.28, e * .95, .10); eye(b, A(eyes[e][0]) - unit(A(eyes[e][1])) * .0007 if eyes else H(.0065, e * .0172, .0032), .0037 * H.k, eyes[e][1] if eyes else d, "dark", seed, 14)
    for e in sides: T.quills(b, B, "quill", [(-.040, e * .0375 * wide, .0590 + z), (-.052, e * .0325 * wide, .0660 + z)], [(-1, -e * .22, .04), (-1, -e * .30, -.02)], (0, e * .94, .34), n, (.074, .054), .0088, 0, .0007, .03, key_seed(seed, "q", e), .0006)
    T.quills(b, B, "tail", [(-.084, -.010, .0560), (-.084, .010, .0560)], [(-1, -tail[0], .03), (-1, tail[1], .03)], Z, 7, (L, L), .0105, 0, .0007, .02, seed, .0002)
WROOM = dict(quill=(.012, .060), tail=(.012, .045), bill=(.012, .034), leg=(.010, .060))
wroom = lambda **o: tuple((n, *v) for n, v in {**WROOM, **o}.items())
CR = Place((-.010, 0, .0360), 1.10, turn(0, 2), (-.004, 0, .0440)); CR_N = [CR(.034, 0, .0560), CR(.050, 0, .0650), (.0545, .001, .0660)]; CR_H = Head((.0610, .0025, .0690), aim(5, 12), 1.08, O0=WO)
CR_EYE = {-1: ((.0765, -.0195, .0830), (.62, -.62, .48)), 1: ((.0700, .0280, .0815), (.46, .74, .48))}
@animal("ShorebirdCrouch", .0022, extra=wroom(quill=(.013, .070)), split=True)
def shorecrouch():
    _, paint, _, o = shorebird.raw(); s, m = wader(CR, CR_H, CR_N, [.0380, .0300, .0250], .84, 1.20, eyes=CR_EYE); return s, m.paint(paint), None, dict(m=m, L=8, cells=dict(o["cells"], leg=scute((.42, .30, .20), 20)))
def crouch_bird(b, seed):
    B = shorecrouch(); T, H = CR, CR_H; B.add(b, B.mat, seed, 0.); wader_bits(b, B, T, H, seed, wide=1.17, z=-.0025, L=.036, eyes=CR_EYE); twig(b, B, "bill", [H(.0215, 0, -.0035), H(.034, 0, -.0050), H(.0475, 0, -.0085)], A((.0040, .0028, .0011)) * H.k, 8); M_ = B.o["m"]; back = lambda P, N: T.d((-1, 0, -.10)) + N * .15
    locks(b, B, B.mat, seed + 1, 1150, .0135, .0046, .20, back, M_.place(lambda Q: (Q[:, 0] > -.060) * (Q[:, 0] < .050) * (Q[:, 2] > .022) * (1 - .8 * near(Q, (-.030, 0, .072), (.05, .02, .02), .4)) * (Q[:, 2] < .080)), mid=True, sag=.05); locks(b, B, B.mat, seed + 2, 210, .0115, .0040, .34, back, lambda P: near(P, (.030, 0, .072), (.030, .036, .020), .4) * (np.linalg.norm(P - H(0, 0, 0), axis=1) > .0235), mid=True)         # raised feathers on flanks and nape
    return B
@held
def crouch_mesh(seed, stone=True):
    """Shorebird pressed flat to the ground, feathers fluffed, head between the shoulders; stone = with the boulder that keeps the wind off."""
    b = PBuf(); B = crouch_bird(b, seed)
    if not stone: return dict(buf=b, joints=B.sc.joints)
    boulder(b, seed + 3, [((.190, .075, .010), (.072, .095, .100), .045), ((.095, .150, .005), (.120, .055, .082), .045), ((.215, -.025, .0), (.046, .062, .050), .04), ((.150, .130, .070), (.060, .040, .048), .035), ((-.050, .165, -.004), (.066, .034, .036), .03), ((.200, .040, .066), (.040, .050, .046), .03)], .0062, .26, amp=1.7, soak=lambda V: .85 * sstep(.030, .0, V[:, 2] + .012 * fbm3(V * 20, 3, 2)) + .05)
    drift = lambda x, y: .0045 + .020 * np.exp(-((x - .075) / .070) ** 2 - ((y - .070) / .050) ** 2) + .010 * np.exp(-((x + .130) / .10) ** 2 - ((y - .110) / .06) ** 2) + .0012 * np.sin(y * 210 + 2 * np.sin(x * 40) + x * 50) - .0040 * near(np.stack([x, y, 0 * x], 1), (-.012, 0, 0), (.075, .046, 1), .4); floor(b, seed + 4, .300, .235, lambda x, y: drift(x, y), wet=lambda x, y: .10 + .18 * sstep(.05, .25, x + .3 * y)); g = np.random.default_rng(seed)
    for i in range(15): a = g.uniform(0, 6.28); r = g.uniform(.12, .22); x, y = r * math.cos(a) - .01, r * .8 * math.sin(a); sz = g.uniform(.003, .0085); blob(b, (x, y, float(drift(A([x]), A([y]))[0]) + sz * .25), (sz * 1.3, sz, sz * .7), ROCK, key_seed(seed, "p", i), 3)
    for x, y, a in ((-.150, -.075, .4), (-.170, .030, 2.4), (-.090, -.140, 1.1)): d = A([math.cos(a), math.sin(a), 0]); z = float(drift(A([x]), A([y]))[0]); tube(b, path(1, [A([x, y, z + .001]) - d * .030, A([x, y, z + .003]), A([x, y, z + .001]) + d * .026], .05, 7), np.linspace(.0014, .0007, 7), "M_BM_WillowBark" if "M_BM_WillowBark" in core.TILE_M else BARK_OAK, 5, seed, grime=.4)
    return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.120, .105, -.056, .056, 0, .098), box_hull(.125, .260, -.080, .165, 0, .110), box_hull(-.105, .150, .110, .200, 0, .085)])

PB = Place((-.022, 0, .1360), 1.02, turn(0, -20), (0, 0, .048)); PB_N = [PB(.040, 0, .060), (.040, 0, .1420), (.071, 0, .1370), (.0905, 0, .1170)]; PB_H = Head((.0985, 0, .1030), aim(62), .98, O0=WO); PB_HIP = {1: (PB(-.008, .013, .024), (-.024, .0145, .0820)), -1: (PB(.004, -.013, .024), (.002, -.0145, .0800))}
@animal("ShorebirdProbe", .0021, extra=wroom(bill=(.010, .070), leg=(.012, .090)), split=True)
def shoreprobe():
    _, paint, _, o = shorebird.raw(); s, m = wader(PB, PB_H, PB_N, [.0340, .0225, .0180, .0168], .96, .96, hips=PB_HIP, muz=1.12)
    def extra(P, N, Q, c, h, r, st, cl):
        n1 = fbm3(P * 70, 5, 3); n2 = fbm3(P * A([260, 260, 120]), 8, 2); body = (Q[:, 2] < .072) | (Q[:, 0] < .044); collar = near(Q, (.050, 0, .068), (.034, .046, .026), .3); g = c.mean(1)[:, None]; c = lerp(c, g * A([1.16, .99, .80]), .55 + 0 * n1); c = repaint(P * A([1, 0, 1]) + A([0, 1, 0]) * np.abs(P[:, 1:2]), c, st, (.037, .032, .1150), (.022, .018, .017), (.56, .46, .36), lambda c: sstep(.42, .30, c.max(1))); c = lerp(c, shades(.5 + .5 * n1, (.40, .33, .255), (.52, .435, .34), (.62, .53, .425)), collar * .9)      # warmer than the small species, no half collar
        fr = sstep(-.15, .45, N[:, 0]) * sstep(.026, .046, Q[:, 2]); return over(c, (.215, .165, .125), sstep(.10, .32, n2) * np.clip(np.maximum(collar, fr * body), 0, 1) * .75), h, r
    return s, m.paint(paint, extra), None, dict(m=m, L=8, cells=dict(o["cells"], bill=lambda u, v: (over(shades(.5 + .2 * np.sin(u * 6.28), (.40, .235, .15), (.54, .33, .21), (.62, .41, .27)), (.085, .075, .068), sstep(.40, .66, v)), 0 * u, .30 + 0 * u), leg=scute((.33, .355, .275), 34)))
@held
def probe_mesh(seed, ground=True):
    """Long-billed shorebird leaning far forward with the tip of its bill in wet sand."""
    B = shoreprobe(); b = PBuf(); T, H = PB, PB_H; B.add(b, B.mat, seed, 0.); wader_bits(b, B, T, H, seed, L=.042, tail=(.16, .16), n=6); tip = A([.1395, 0, -.0060]); q0 = H(.0225, 0, -.0036); twig(b, B, "bill", path(1, [q0, q0 * .62 + tip * .38 + A([.0042, 0, .0022]), q0 * .28 + tip * .72 + A([.0032, 0, .0017]), tip], 0, 12), (.0037, .0030, .0024, .0019, .0013), 9)
    for e, an, f in ((1, (-.050, .0165, .0440), (-.030, .0170, .0052)), (-1, (-.020, -.0165, .0420), (.018, -.0170, .0052))): h = A(PB_HIP[e][1]) + Z * .0065; an, f = A(an, float), A(f, float); shank(b, B, h, an, f, (.0030, .0021, .0032, .0020, .0023)); foot(b, B, f, e * .12, .0250, .0016, .30, 38, z=.0004)
    if ground: hole = lambda x, y, X0, Y0, r: np.exp(-((x - X0) ** 2 + (y - Y0) ** 2) / r ** 2); lvl = lambda x, y: .0010 * np.sin(x * 120 + 2.4 * np.sin(y * 24)) * sstep(.14, .02, np.abs(x - .02) * .5) - .0052 * hole(x, y, .1385, 0, .0052) + .0022 * hole(x, y, .1385, 0, .0125) - .0040 * hole(x, y, .104, -.030, .0040) + .0018 * hole(x, y, .104, -.030, .0100) - .0040 * hole(x, y, .118, .037, .0038) + .0018 * hole(x, y, .118, .037, .0095) - .0040 * hole(x, y, -.105, .012, .0040) + .0018 * hole(x, y, -.105, .012, .0100) - .0016 * near(np.stack([x, y, 0 * x], 1), (.02, .0, 0), (.120, .085, 1), .4) - .0044 * near(np.stack([x, y, 0 * x], 1), (.128, -.004, 0), (.042, .046, 1), .45) - .0036 * near(np.stack([x, y, 0 * x], 1), (-.110, -.050, 0), (.042, .030, 1), .5) + .0056; floor(b, seed + 4, .270, .165, lvl, wet=lambda x, y: .72 + .28 * sstep(.0050, .0036, lvl(x, y)), nr=60, na=130, dive=.006, grime=.05); film(b, seed + 5, (.128, -.004), .062, .068, .0026); film(b, seed + 6, (-.110, -.050), .058, .042, .0026)
    return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.150, .055, -.050, .050, .082, .185), box_hull(.040, .125, -.024, .024, .070, .165), box_hull(-.062, .044, -.036, .036, 0, .085)])

ST = Place((-.004, .002, .1390), 1.06, turn(9, 6), (0, 0, .048)); ST_N = [ST(.042, 0, .060), (.055, -.004, .1810), (.068, -.004, .1990)]; ST_H = Head((.0760, -.0030, .2090), aim(6, -14, -6), 1.05, O0=WO); ST_HIP = {1: (ST(.000, .012, .024), (.004, .0130, .0830)), -1: (ST(-.012, -.013, .028), (-.046, -.0215, .0980))}
ST_W = A([ST(.044, -.034, .066), (.004, -.064, .1690), (-.034, -.080, .1660), (-.060, -.088, .1540)])
@animal("ShorebirdStretch", .0021, extra=wroom(quill=(.014, .085), tail=(.013, .056), leg=(.012, .080), cov=(.012, .045)), split=True)
def shorestretch():
    _, paint, _, o = shorebird.raw(); s, m = wader(ST, ST_H, ST_N, [.0360, .0270, .0215], hips=ST_HIP, wings=(1,)); s.chain(ST_W, [.0130, .0088, .0064, .0040], .010, .62, (-.05, -.60, .80), n=9); m.chain(ST_W[:3], [(.045, -.036, .062), (-.012, -.045, .058), (-.060, -.042, .058)], [.0130, .0088, .0060], [.020, .015, .010], ref=(-.05, -.60, .80), gain=1.25)
    def extra(P, N, Q, c, h, r, st, cl): bare = near(P, ST(-.020, -.040, .048), (.064, .018, .030), .30) * (N[:, 1] < .2) * sstep(.60, .30, N[:, 2]) * (np.min([np.linalg.norm(P - ST_W[0] - (ST_W[1] - ST_W[0]) * t, axis=1) for t in np.linspace(0, 1, 7)], 0) > .014); n1 = fbm3(P * 60, 5, 3); return over(c, (.74, .71, .64), bare * (.85 + .3 * n1)), h, r           # the flank that the folded wing hides otherwise
    return s, m.paint(paint, extra), None, dict(m=m, L=8, cells=dict(o["cells"], leg=scute((.46, .31, .17), 36), cov=quillroom((.360, .310, .255), (.72, .67, .585))))
@held
def stretch_mesh(seed):
    """Shorebird on its left leg, the right wing and the right leg stretched back together."""
    B = shorestretch(); b = PBuf(); T, H = ST, ST_H; B.add(b, B.mat, seed, 0.); wader_bits(b, B, T, H, seed, sides=(1,), tail=(.62, .12), L=.046, n=6); twig(b, B, "bill", [H(.0215, 0, -.0035), H(.034, 0, -.0050), H(.0475, 0, -.0085)], A((.0040, .0028, .0011)) * H.k, 8)
    S_, E_, Wr, Ti = ST_W; up = unit(A([-.18, -.78, .60])); quills(b, B, "quill", [Ti + A([.004, .002, 0]), Wr + A([.004, .004, 0])], [(-.90, -.18, -.38), (-.80, .02, -.60)], up, 10, (.100, .084), .0125, 0, .0007, .07, seed + 11, .00065); quills(b, B, "quill", [Wr + A([.006, .006, .0004]), E_ + A([.004, .010, .0004])], [(-.79, .02, -.61), (-.80, .10, -.59)], up, 10, (.078, .062), .0125, 0, .0007, .07, seed + 12, .00055)       # hand feathers, arm feathers
    quills(b, B, "cov", [Ti + A([.006, .002, .0036]), Wr + A([.006, .003, .0042])], [(-.90, -.16, -.40), (-.80, .02, -.60)], up, 9, (.042, .040), .0098, 0, .0007, .05, seed + 13, .0004); quills(b, B, "cov", [Wr + A([.008, .004, .0044]), S_ * .35 + E_ * .65 + A([-.004, .006, .0060])], [(-.79, .02, -.61), (-.82, .10, -.56)], up, 12, (.042, .036), .0104, 0, .0007, .05, seed + 14, .0004)
    AX = np.vstack([S_ + (E_ - S_) * np.linspace(.15, 1, 7)[:, None], E_ + (Wr - E_) * np.linspace(.1, 1, 6)[:, None]]); arm = lambda P: (lambda K: near(K, 0 * Z, (.014, .014, .014), .25) * (K @ up > .0015))(P - AX[np.argmin(np.linalg.norm(P[:, None] - AX[None], axis=2), 1)]); locks(b, B, B.mat, seed + 1, 300, .0110, .0050, .06, lambda P, N: A([-.80, .02, -.58]) + 0 * P, arm, mid=True, sag=.03)
    h = A(ST_HIP[1][1]) + Z * .006; an = A([-.012, .0135, .0480]); f = A([.002, .0060, .0050]); shank(b, B, h, an, f, (.0031, .0023, .0034, .0022, .0025)); foot(b, B, f, .05, .0245, .0017, .35, 36, z=.0006)
    h = A(ST_HIP[-1][1]) + A([.004, .002, .002]); an = A([-.082, -.0300, .0860]); f = A([-.1300, -.0385, .0760]); shank(b, B, h, an, f, (.0031, .0023, .0033, .0021, .0023))
    for i, (dy, l) in enumerate(((-.0055, .021), (0, .025), (.0055, .021), (.002, .008))): d = unit(A([-1, dy / .021 - .16, -.42 if i < 3 else .3])); twig(b, B, "leg", path(1, [f, f + d * l * .5 + Z * .0008, f + d * l - Z * .0030], 0, 8), (.0021, .0016, .0013, .0005), 7)          # toes laid together
    return dict(buf=b, joints=dict(B.sc.joints, elbow_r=tuple(np.round(E_, 4)), wrist_r=tuple(np.round(Wr, 4))), hulls=[box_hull(-.110, .100, -.048, .048, .080, .190), box_hull(.040, .130, -.030, .026, .180, .232), box_hull(-.014, .030, -.010, .024, 0, .085), box_hull(-.150, -.015, -.150, -.030, .115, .180), box_hull(-.160, -.040, -.060, .005, .045, .105)])

# =====================================================================================
# MARSH BIRD   1922 hunched   2422 lunging at a fish   2922 preening
# =====================================================================================
MROOM = dict(quill=(.036, .17), tail=(.036, .11), bill=(.032, .13), leg=(.024, .42), plume=(.012, .12), toe=(.014, .080))
mroom = lambda **o: tuple((n, *v) for n, v in {**MROOM, **o}.items()); HEAD_DOWN = lambda P, N: A([-.10, 0, -1.]) + 0 * P
def marsh_bits(b, B, T, H, seed, L=(.165, .120), W=.026, crest=.05, drop=-.42, bend=.05, sides=(-1, 1)):
    for e in (-1, 1): eye(b, H(.0140, e * .0178, .0048), .0062 * H.k, H.dir(.38, e * .90, .06), "pale", seed, 16)
    for e in sides: T.quills(b, B, "quill", [(-.105, e * .066, .520), (-.130, e * .054, .552)], [(-1, -e * .20, drop), (-1, -e * .28, drop - .08)], (0, e * .90, .42), 7, L, W, 0, .0013, bend, key_seed(seed, "q", e), .0013)
    T.quills(b, B, "tail", [(-.140, -.020, .512), (-.140, .020, .512)], [(-1, -.16, -.42), (-1, .16, -.42)], (-.35, 0, .94), 7, (.095, .095), .026, 0, .0013, .03, seed, .0005); twig(b, B, "bill", [H(.034, 0, -.0040), H(.085, 0, -.0100), H(.155, 0, -.0230)], A((.0108, .0072, .0014)) * H.k, 10); [quills(b, B, "plume", [H(-.022, e * .004, .0165)] * 2, [H.dir(-1, e * .10, crest)] * 2, H.dir(0, 0, 1), 1, (.125, .125), .0085, 0, .0009, .22, seed) for e in (-1, 1)]
def marsh_leg(b, B, hip, an, f, k=1., cell="leg"): shank(b, B, hip, an, f, A((.0098, .0068, .0092, .0062, .0070)) * k, cell, 9)
HU = Place((-.030, 0, .4950), 1.0, turn(0, 27), (-.03, 0, .550)); HU_H = Head((.0880, .0050, .7120), aim(24, 9), 1.0, O0=MB_O); HU_N = [HU(.088, 0, .592), (.1080, 0, .5960), (.1180, .002, .6420), (.0800, .005, .6680), (.0480, .006, .6900), (.0720, .005, .7100)]; HU_HIP = {e: ((-.012, e * .036, .4620), (.018, e * .040, .3600)) for e in (-1, 1)}
@animal("MarshBirdHunched", .0062, px=2048, extra=mroom(), split=True)
def marshhunch():
    _, paint, flow, o = marshbird.raw(); s, m = mb_body(HU, HU_H, HU_N, [.058, .052, .043, .038, .034, .0245], HU_HIP, 1.12); return s, m.paint(paint), m.flow(flow), dict(m=m, L=12, cells=dict(o["cells"], toe=scute((.355, .345, .235), 14)))
@held
def hunch_mesh(seed):
    """Marsh bird waiting out the wind: neck folded away between the shoulders, feathers fluffed, bill resting on the breast."""
    B = marshhunch(); b = PBuf(); T, H = HU, HU_H; B.add(b, B.mat, seed, 0.); marsh_bits(b, B, T, H, seed, crest=-.10); M_ = B.o["m"]
    for e, dx in ((1, 0.), (-1, .030)): f = A([.006 + dx, e * .042, .0200]); marsh_leg(b, B, (.018, e * .040, .374), (-.016 + dx * .6, e * .043, .2120), f); foot(b, B, (f[0], f[1], .014), e * .07, .068, .0046, cell="toe")
    locks(b, B, B.mat, seed + 1, 170, .074, .0100, .12, HEAD_DOWN, lambda P: near(P, (.118, 0, .605), (.040, .036, .050), .4), mid=True, sag=.05, nw=.5); locks(b, B, B.mat, seed + 2, 1300, .034, .0115, .12, lambda P, N: T.d((-1, 0, -.20)) + 0 * P, M_.place(lambda Q: (Q[:, 0] < .10) * (Q[:, 2] < .63) * (Q[:, 2] > .47)), mid=True, sag=.05); locks(b, B, B.mat, seed + 3, 360, .040, .0070, .16, lambda P, N: A([-.75, 0, -.60]) + 0 * P, lambda P: near(P, (.045, 0, .700), (.040, .040, .050), .4) * (np.linalg.norm(P - H(0, 0, 0), axis=1) > .036), mid=True, sag=.05)
    return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.260, .150, -.105, .105, .375, .700), box_hull(-.240, -.090, -.080, .080, .290, .400), box_hull(.030, .260, -.032, .044, .610, .745), box_hull(-.035, .115, -.075, .075, 0, .380)])

LU = Place((-.080, 0, .3060), 1.0, turn(0, -7), (-.03, 0, .550)); LU_H = Head((.3320, .0060, .1880), aim(52, 3), 1.0, O0=MB_O); LU_N = [LU(.092, 0, .590), (.104, 0, .3800), (.170, .002, .3820), (.232, .004, .3400), (.279, .005, .2790), (.3160, .006, .2140)]; LU_HIP = {1: ((-.060, .038, .268), (-.012, .050, .2010)), -1: ((-.065, -.038, .268), (-.052, -.052, .1980))}
def wetroom(fn, v0): 
    """Room of a leg that is dark and glossy with water beyond v0."""
    def go(u, v): c, h, r = fn(u, v); k = sstep(v0 - .02, v0 + .02, v); return c * (1 - .52 * k)[..., None], h, r - .30 * k
    return go
@animal("MarshBirdLunge", .0062, px=2048, extra=mroom(), split=True)
def marshlunge():
    _, paint, flow, o = marshbird.raw(); s, m = mb_body(LU, LU_H, LU_N, [.057, .039, .0295, .0250, .0230, .0212], LU_HIP); return s, m.paint(paint), m.flow(flow), dict(m=m, L=12, cells=dict(o["cells"], leg=wetroom(o["cells"]["leg"], .74), toe=wetroom(scute((.355, .345, .235), 14), -1.)))
@held
def lunge_mesh(seed):
    """Marsh bird striking at a fish: deep crouch, neck shot forward and down, the tip of the bill in the water."""
    B = marshlunge(); b = PBuf(); T, H = LU, LU_H; B.add(b, B.mat, seed, 0.); marsh_bits(b, B, T, H, seed, crest=.22, L=(.170, .125))
    for e, an, f in ((1, (-.140, .060, .1700), (.016, .056, .0200)), (-1, (-.196, -.062, .1420), (-.070, -.058, .0200))): marsh_leg(b, B, A(LU_HIP[e][1]) + A([.004, 0, .012]), an, f); foot(b, B, (f[0], f[1], .014), e * .10, .070, .0046, cell="toe")
    locks(b, B, B.mat, seed + 1, 230, .070, .0068, .20, HEAD_DOWN, lambda P: near(P, (.080, 0, .345), (.050, .046, .040), .4), mid=True, sag=.05, nw=.5); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.330, .080, -.095, .095, .195, .405), box_hull(.080, .265, -.036, .044, .260, .420), box_hull(.225, .430, -.030, .042, .050, .290), box_hull(-.225, .095, -.095, .095, 0, .200)])

PR = Place((-.020, 0, .5650), 1.0, turn(-4, 6), (-.03, 0, .550)); PR_H = Head((.0120, -.0980, .7180), aim(47, 173, 8), 1.0, O0=MB_O); PR_N = [PR(.094, 0, .590), (.166, -.006, .6640), (.168, -.026, .7300), (.122, -.062, .7680), (.070, -.086, .7620), (.0290, -.0965, .7300)]; PR_HIP = {1: ((.004, .036, .532), (.022, .040, .4230)), -1: ((.004, -.036, .528), (.030, -.040, .4200))}
@animal("MarshBirdPreen", .0062, px=2048, extra=mroom(), split=True)
def marshpreen():
    _, paint, flow, o = marshbird.raw(); s, m = mb_body(PR, PR_H, PR_N, [.056, .038, .0285, .0245, .0225, .0210], PR_HIP); return s, m.paint(paint, lambda P, N, Q, c, h, r, st, cl: (repaint(P, c, st, (.005, -.064, .649), (.036, .030, .022), (.215, .245, .275), lambda c: sstep(.24, .32, c.min(1))), h, r)), m.flow(flow), dict(m=m, L=12, cells=dict(o["cells"], toe=scute((.355, .345, .235), 14)))
@held
def preen_mesh(seed):
    """Marsh bird preening: the neck bent back over the right shoulder, the bill combing the wing feathers."""
    B = marshpreen(); b = PBuf(); T, H = PR, PR_H; B.add(b, B.mat, seed, 0.); marsh_bits(b, B, T, H, seed, crest=.02)
    for e, dx in ((1, 0.), (-1, .034)): f = A([.004 + dx, e * .042, .0200]); marsh_leg(b, B, A(PR_HIP[e][1]) + Z * .014, (-.010 + dx * .7, e * .043, .2520), f); foot(b, B, (f[0], f[1], .014), e * .07, .068, .0046, cell="toe")
    tip = H(.150, 0, -.022); q = lambda i: tip + A([.030 - .016 * i, .002 - .0015 * i, .026 - .010 * i]); [quills(b, B, "quill", [q(i) + A([0, .010, 0])] * 2, [unit(A([-.80, -.36 - .10 * (i % 2), -.30 - .06 * i]))] * 2, (-.30, -.86, .40), 1, (.082, .082), .024, 0, .0013, .10, seed + 20 + i) for i in range(5)]           # feathers that the bill lifts out of the wing
    locks(b, B, B.mat, seed + 1, 230, .066, .0066, .22, HEAD_DOWN, lambda P: near(P, (.140, 0, .610), (.050, .046, .044), .4), mid=True, sag=.05, nw=.5); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.260, .165, -.090, .090, .440, .680), box_hull(-.110, .200, -.140, .010, .640, .800), box_hull(-.030, .105, -.070, .070, 0, .445)])

# =====================================================================================
# RIVER DUCK   1923 asleep in a ball   2423 dabbling   2923 scratching its cheek
# =====================================================================================
DN = [(.112, 0, .130), (.121, 0, .165), (.130, 0, .200)]; DNR = [.051, .043, .036]; DO = (.146, 0, .230); DBAR = lambda u, v: (over(shades(v, (.56, .30, .14), (.70, .40, .20)), (.42, .22, .11), sstep(.30, .10, np.abs((u * 4) % 1 - .5) * 2) * .5), .1 * np.sin(v * 40), .48 + 0 * u)
droom = lambda **o: tuple((n, *v) for n, v in {**dict(quill=(.032, .115), tail=(.030, .085), leg=(.022, .110), web=(.060, .060)), **o}.items())
def unblot(spot, col, lo):
    """Takes a stray piece of the white neck ring away: spot(P) = where, col = what grows there, lo = everything paler than this is replaced."""
    return lambda P, c, st: lerp(c, A(col) * (.80 + .4 * st + .25 * fbm3(P * 60, 5, 3))[:, None], np.clip(spot(P), 0, 1) * sstep(lo, lo + .05, c.min(1)))
def fowl(T, H, NK, nr, balls, tail, hips={}, wings=(-1, 1), shut=False, wing=1.):
    """Body of the river duck: balls = [(centre, radii, blend)], tail = (from, to, radii), all in the frame T; hips = {side: (hip, end of the feathered thigh)}."""
    s = Sculpt(); m = Repose(); [T.ball(s, c, r, k) for c, r, k in balls]; T.bone(s, tail[0], tail[1], *tail[2], .04, 1.2); s.chain(NK, nr, .035, .95, n=10); B_ = lambda p, r, kk, **q: s.ball(H(*p), A(r) * H.k, kk * H.k, R=H.M, **q); B_((0, 0, 0), (.0450, .0345, .0370), .02); s.bone(H(.030, 0, -.006), H(.075, 0, -.0165), .0165 * H.k, .0095 * H.k, .014 * H.k, 1.45, H.M[:, 1]); B_((.079, 0, -.0175), (.0230, .0165, .0066), .010)
    for e in (-1, 1): B_((.0120, e * .0285, .0080), (.0075, .0062, .0066), .005) if shut else B_((.0120, e * .0315, .0080), (.0070,) * 3, .005, neg=True); B_((.056, e * .0075, -.0045), (.0036, .0018, .0014), .0015, neg=True)
    for e in wings: T.ball(s, (-.032, e * .0720 * wing, .1010), (.142, .0250, .0510), .010, pitch(.10))
    for e, (a, c) in hips.items(): s.bone(a, c, .036 * T.k, .0095 * T.k, .02); m.chain([a, c], [(.02, e * .040, .050), (.02, e * .044, .020)], [.036, .0095], [.036, .012], gain=.8)
    m.head(H, (-.005, 0, 0), (.080, 0, -.016), .030, 1.45); T.map(m, (-.150, 0, .100), (.090, 0, .092), .080); m.chain(NK, *along(DN, DNR, NK, nr), ref=T.d(Y), gain=1.1); s.joint(body=T(-.02, 0, .09), chest=T(.09, 0, .10), neck=NK[len(NK) // 2], head=H(-.01, 0, 0), bill=H(.036, 0, -.008), tail=T(-.17, 0, .115), wing_l=T(.09, .075, .115), **{f"hip_{'l' if e > 0 else 'r'}": h[0] for e, h in hips.items()}); return s, m
def fowl_bits(b, B, T, H, seed, sides=(-1, 1), open_=True, fan=.34, rise=.26, L=(.108, .080), wing=1.):
    for e in (-1, 1): eye(b, H(.0120, e * .0305, .0083), .0070 * H.k, H.dir(.30, e * .94, .10), "brown", seed, 16) if open_ else None
    for e in sides: T.quills(b, B, "quill", [(-.095, e * .077 * wing, .108), (-.120, e * .063 * wing, .128)], [(-1, -e * .30, .16), (-1, -e * .42, .10)], (0, e * .90, .44), 6, L, .0200, 0, .0013, .02, key_seed(seed, "q", e), .0012)
    T.quills(b, B, "tail", [(-.172, -.030, .117), (-.172, .030, .117)], [(-1, -fan, rise), (-1, fan, rise)], (.25, 0, 1), 9, (.070, .070), .0215, 0, .0013, -.06, seed, .0004)
SL = Place((-.004, 0, .0830), 1.0, turn(0, 3), (0, 0, .085)); SL_H = Head((.0480, .0130, .1830), aim(21, 164, 0), 1.0, O0=DO); SL_N = [SL(.104, 0, .126), (.1230, .002, .1660), (.1040, .009, .1960), (.0720, .012, .1920)]
@animal("DuckAsleep", .0050, px=2048, extra=droom(), split=True)
def ducksleep():
    _, paint, flow, o = riverduck.raw(); s, m = fowl(SL, SL_H, SL_N, [.060, .050, .043, .038], [((-.012, 0, .0820), (.142, .1010, .0830), .03), ((.074, 0, .0920), (.084, .0880, .0820), .03)], ((-.105, 0, .094), (-.176, 0, .116), (.064, .017)), shut=True, wing=1.09); lid = lidded(SL_H, (.0120, .0325, .0080), .0090, (.200, .262, .228), (.050, .058, .054))
    fix = unblot(lambda P: sstep(.186, .194, P[:, 2]), (.135, .195, .175), .14); return s, m.paint(paint, lambda P, N, Q, c, h, r, st, cl: (lid(P, fix(P, c, st)), h, r)), m.flow(flow), dict(m=m, L=10, cells=dict(o["cells"], leg=scute((.62, .33, .15), 16), web=DBAR))
@held
def sleep_mesh(seed):
    """Drake asleep: body drawn into a ball, head turned round, the bill under the shoulder feathers, eyes shut."""
    B = ducksleep(); b = PBuf(); T, H = SL, SL_H; B.add(b, B.mat, seed, 0.); fowl_bits(b, B, T, H, seed, open_=False, L=(.100, .074), wing=1.08); up = lambda P, N: T.d((-1, 0, .02)) + N * .1; at = H(.066, 0, -.014)
    for e in (-1, 1): T.quills(b, B, "quill", [(.022, .012 + e * .052, .1500), (-.022, .014 + e * .014, .1730)], [(-1, -e * .24, .10), (-1, -e * .08, -.04)], (.05, e * .46, .88), 8, (.070, .084), .030, 0, .0013, .10, key_seed(seed, "s", e), .0011)                  # shoulder feathers, laid over the bill from both sides
    locks(b, B, B.mat, seed + 1, 620, .024, .0085, .07, up, lambda P: (P[:, 2] > .110) * (P[:, 0] < .060) * (P[:, 0] > -.120) * (np.linalg.norm(P - H(.010, 0, 0), axis=1) > .066) * (1 - near(P, at, (.05, .03, .03), .3) * .5), mid=True, sag=.05); locks(b, B, B.mat, seed + 2, 380, .020, .0078, .08, lambda P, N: A([-.8, 0, -.5]) + 0 * P, lambda P: (P[:, 2] < .110) * (P[:, 2] > .02), mid=True, sag=.05); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.175, .190, -.108, .108, 0, .165), box_hull(-.250, -.170, -.070, .070, .080, .200), box_hull(-.030, .145, -.044, .062, .160, .232)])

DA = Place((.010, 0, .0420), 1.0, turn(0, -68), (0, 0, .090)); DA_H = Head((.0930, 0, -.2130), aim(98), 1.0, O0=DO); DA_N = [DA(.108, 0, .124), (.1160, 0, -.0920), (.1060, 0, -.1400), (.0940, 0, -.1860)]; DA_HIP = {e: (DA(-.055, e * .046, .046), DA(-.070, e * .066, .020)) for e in (-1, 1)}
@animal("DuckDabbling", .0050, px=2048, extra=droom(), split=True)
def duckdabble():
    _, paint, flow, o = riverduck.raw(); s, m = fowl(DA, DA_H, DA_N, [.054, .043, .039, .036], [((-.010, 0, .0800), (.156, .0900, .0780), .03), ((.088, 0, .0880), (.080, .0780, .0730), .03)], ((-.105, 0, .092), (-.196, 0, .116), (.062, .017)), hips=DA_HIP)
    fix = unblot(lambda P: near(P, (.135, 0, -.025), (.050, .070, .040), .2), (.275, .235, .200), .22)
    def extra(P, N, Q, c, h, r, st, cl): c = fix(P, c, st); w = sstep(.012, -.004, P[:, 2] + .006 * fbm3(P * 30, 5, 2)); return c * (1 - .30 * w)[:, None], h * (1 - .5 * w), r * (1 - .25 * w)                  # soaked under the water line
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=10, cells=dict(o["cells"], leg=wetroom(scute((.62, .33, .15), 16), -1.), web=wetroom(DBAR, -1.)))
@held
def dabble_mesh(seed):
    """Drake dabbling: tail up, head and breast under water, the feet paddle to hold the body down. The water line is z = 0."""
    B = duckdabble(); b = PBuf(); T, H = DA, DA_H; B.add(b, B.mat, seed, 0.); fowl_bits(b, B, T, H, seed, fan=.46, rise=.22)
    dn, bk = T.d((0, 0, -1)), T.d((-1, 0, 0))
    for e, ta, to, sp in ((1, (.80, .10, .45), (.62, -.70, .30), 32), (-1, (.70, .62, .30), (.42, .88, .16), 13)):          # one foot pushes with the web spread, the other swings back half shut; directions = (away from the belly, towards the tail, outwards)
        dr = lambda q: unit(dn * q[0] + bk * q[1] + Y * e * q[2]); h = A(DA_HIP[e][1]); an = h + dr((.55, -.60, .35)) * .024; f = an + dr(ta) * .046; shank(b, B, h - dn * .010, an, f, (.0088, .0074, .0090, .0064, .0070), k=9); X_ = dr(to); Y_ = unit(np.cross(np.cross(X_, Y), X_)); Z_ = np.cross(X_, Y_); R = np.stack([X_, Y_, Z_], 1); footing(b, B, f, R if Z_ @ dr(ta) < 0 else R @ np.diag([1., -1., -1.]), .0085, .060, .0044, back=.30, spread=sp, web="web")
    return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.110, .125, -.099, .099, -.060, .215), box_hull(-.150, .030, -.070, .070, .215, .285), box_hull(-.190, -.085, -.120, .150, .030, .160), box_hull(.010, .170, -.085, .085, -.130, -.060), box_hull(.040, .150, -.040, .040, -.330, -.130)])

SC = Place((-.006, .004, .1680), 1.02, turn(13, 7), (0, 0, .085)); SC_H = Head((.1660, -.0400, .2850), aim(24, -28, -22), 1.0, O0=DO); SC_N = [SC(.108, 0, .128), (.1360, -.0120, .2360), (.1500, -.0260, .2650)]; SC_HIP = {1: (SC(.006, .034, .040), (.004, .0260, .0720)), -1: (SC(.040, -.050, .052), (.0700, -.0900, .1230))}
@animal("DuckScratching", .0052, px=2048, extra=droom(), split=True)
def duckscratch():
    _, paint, flow, o = riverduck.raw(); s, m = fowl(SC, SC_H, SC_N, [.054, .044, .039], [((-.010, 0, .0800), (.156, .0880, .0770), .03), ((.088, 0, .0900), (.080, .0770, .0740), .03)], ((-.105, 0, .092), (-.196, 0, .118), (.063, .017)), hips=SC_HIP); return s, m.paint(paint), m.flow(flow), dict(m=m, L=10, cells=dict(o["cells"], leg=scute((.62, .33, .15), 16), web=DBAR))
@held
def scratch_mesh(seed):
    """Drake on its left leg, leaning over it and scratching its cheek with the right foot."""
    B = duckscratch(); b = PBuf(); T, H = SC, SC_H; B.add(b, B.mat, seed, 0.); fowl_bits(b, B, T, H, seed, fan=.40)
    h = A(SC_HIP[1][1]) + Z * .012; f = A([.0060, .0080, .0115]); shank(b, B, h, (-.008, .0200, .0560), f, (.0088, .0078, .0098, .0064, .0070), k=9); foot(b, B, (f[0], f[1], .0085), .05, .062, .0044, .30, 30, web="web")
    cheek = H(-.004, -.0350, -.0100); h = A(SC_HIP[-1][1]) - A([.008, -.006, .004]); an = A([.1120, -.1220, .1560]); f = cheek + A([.004, -.0330, -.0350]); shank(b, B, h, an, f, (.0088, .0076, .0096, .0062, .0070), k=9); X_ = unit(cheek - f); Y_ = unit(np.cross(A([.55, -.80, .20]), X_)); R = np.stack([X_, Y_, np.cross(X_, Y_)], 1); footing(b, B, f, R, .0085, .050, .0042, back=.30, spread=20, web="web")
    locks(b, B, B.mat, seed + 1, 46, .0095, .0040, .30, lambda P, N: A([-.6, -.3, .3]) + 0 * P, lambda P: near(P, cheek + A([-.012, 0, -.004]), (.016, .016, .014), .3), nw=.6); return dict(buf=b, joints=dict(B.sc.joints, ankle_r=tuple(np.round(an, 4))), hulls=[box_hull(-.230, .150, -.090, .095, .085, .270), box_hull(.090, .260, -.100, .020, .230, .335), box_hull(-.030, .075, -.030, .050, 0, .090), box_hull(.060, .190, -.145, -.070, .110, .250)])

# =====================================================================================
# SONGBIRD   1924 fluffed beside a stub   2424 stream bird on a wet stone   2924 sorting a drooped wing
# =====================================================================================
sroom = lambda **o: tuple((n, *v) for n, v in {**dict(quill=(.0088, .044), tail=(.0088, .055), bill=(.008, .012), leg=(.005, .030)), **o}.items())
def song_bits(b, B, T, H, seed, sides=(-1, 1), wide=1., tail=(.07, .07), n=6, L=.052, bill=1.):
    for e in (-1, 1): d = H.dir(.34, e * .93, .08); eye(b, seated(B, H(.0062, e * .0136, .0023), d, .0028 * H.k), .0028 * H.k, d, "dark", seed, 14)
    for e in sides: T.quills(b, B, "quill", [(-.0205, e * .0195 * wide, .0285), (-.0265, e * .0145 * wide, .0300)], [(-.70, -e * .16, -.72), (-.74, -e * .22, -.66)], (-.45, e * .80, .42), 6, (.036, .024), .0062, 0, .0005, .02, key_seed(seed, "q", e), .0004)
    T.quills(b, B, "tail", [(-.0315, -.0045, .0165), (-.0315, .0045, .0165)], [(-.68, -tail[0], -.73), (-.68, tail[1], -.73)], (-.73, 0, .68), n, (L, L), .0075, 0, .0005, .0, seed, .0002); twig(b, B, "bill", [H(.0165, 0, -.0020), H(.0165 + .0060 * bill, 0, -.0030), H(.0165 + .0125 * bill, 0, -.0050)], A((.0036, .0025, .0006)) * H.k, 8)
FF = Place((-.0060, 0, .0395), 1.0, turn(0, -13), (-.0010, 0, .0425)); FF_H = Head((.0205, -.0015, .0600), aim(12, -14), 1.03, O0=SG_O)
@animal("SongbirdFluffed", .00165, extra=sroom(), split=True)
def songfluff():
    _, paint, flow, o = songbird.raw(); s, m = songbody(FF, FF_H, 1.27); return s, m.paint(paint), m.flow(flow), dict(m=m, L=7, cells=dict(o["cells"]))
@held
def fluff_mesh(seed, stub=True):
    """Songbird on a branch, feathers fluffed until it is round, pressed against an upright stub; stub = with the wood."""
    B = songfluff(); b = PBuf(); T, H = FF, FF_H; B.add(b, B.mat, seed, 0.); song_bits(b, B, T, H, seed, wide=1.24); r = .0062; perch_feet(b, B, r, 1.); M_ = B.o["m"]; fl = M_.flow(lambda P, N: A([-.72, 0, -.70]) + 0 * P)
    locks(b, B, B.mat, seed + 1, 2300, .0074, .0019, .30, fl, lambda P: (np.linalg.norm(P - H(.004, 0, -.002), axis=1) > .0205) * (P[:, 2] > .012) * 1., mid=True, sag=.05); locks(b, B, B.mat, seed + 2, 500, .0052, .0013, .30, fl, lambda P: (np.linalg.norm((P - H(-.004, 0, 0)), axis=1) < .0185) * ((P - H(0, 0, 0)) @ H.M[:, 0] < -.003), mid=True)
    if stub:
        g = np.random.default_rng(seed); P = path(seed, [(-.012, -.150, -.034), (-.004, -.080, -.012), (0, -.020, -r - .0004), (0, .022, -r - .001), (.004, .052, -r - .006)], .0, 34); limb(b, P, np.interp(np.linspace(0, 1, 34), [0, .55, .8, 1], [.0088, r, r, .0105]), BARK_OAK, seed, rough=.10, moss=.15, seg=16, base_cap=True)
        Q = path(seed + 1, [(.012, .058, -.120), (.007, .0555, -.060), (.002, .0530, -.008), (-.003, .0505, .046), (-.006, .0485, .100)], .0, 40); rq = np.interp(np.linspace(0, 1, 40), [0, .45, .55, .9, 1], [.0195, .0180, .0190, .0150, .0142]); limb(b, Q, rq, BARK_OAK, seed + 2, rough=.16, moss=.30, seg=22, base_cap=True)
        for i in range(11): a = 2 * math.pi * i / 11 + g.uniform(-.2, .2); k = g.uniform(.35, .95); c = Q[-1] + A([math.cos(a), math.sin(a), 0]) * .0142 * k; h_ = g.uniform(.006, .024); rod(b, c - Z * .012, c + Z * h_ + A([math.cos(a), math.sin(a), 0]) * .002, .0032 * (1.2 - .5 * k), "M_BM_PineRaw" if "M_BM_PineRaw" in core.TILE_M else BARK_OAK, key_seed(seed, "sp", i), 5)                 # splinters where it broke
        for i, t in enumerate(([(-.004, .040, .050), (-.030, .030, .066), (-.054, .026, .094)], [(.010, .060, -.060), (.034, .072, -.046), (.056, .074, -.020)])): limb(b, path(seed + 5 + i, t, 0, 12), np.linspace(.0040, .0013, 12), BARK_OAK, seed + 5 + i, rough=.1, seg=9)
        L = A([(-.054, .026, .094, -.5, -.1, .9), (-.046, .028, .082, -.4, .8, .3), (.056, .074, -.020, .6, .1, .8), (.047, .073, -.030, .5, .7, .2)]); leaves(b, L[:, :3], L[:, 3:], Z, A([.034, .030, .035, .030]), A([.016, .014, .016, .014]), CELL["orchard"], LEAF8, .15)
    return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.060, .050, -.030, .030, -.012, .082)] + ([box_hull(-.022, .028, .032, .078, -.130, .115), box_hull(-.022, .010, -.155, .035, -.045, -.004)] if stub else []))

DI = Place((-.004, 0, .0440), 1.12, turn(0, -22), (-.0010, 0, .0425)); DI_H = Head((.0420, .0020, .0700), aim(-6, 9), 1.10, O0=SG_O)
@animal("Streambird", .0018, extra=sroom(tail=(.0088, .034), leg=(.006, .040), quill=(.0088, .036)), split=True)
def streambird():
    _, paint, flow, o = songbird.raw(); T, H = DI, DI_H; s = Sculpt(); m = Repose(); M = pitch(.70); T.ball(s, (-.002, 0, .0425), A((.0350, .0250, .0250)), .01, M); T.ball(s, (.0085, 0, .0480), A((.0250, .0240, .0230)), .01, M); s.bone(T(-.016, 0, .031), (-.0430, 0, .0560), .0165, .0062, .012, 1.25); n0 = T(.013, 0, .058); s.bone(n0, H(-.002, 0, -.001), .0225, .0170, .011); B_ = lambda p, r, kk, **q: s.ball(H(*p), A(r) * H.k, kk * H.k, R=H.M, **q); B_((0, 0, 0), (.0178, .0158, .0156), .008); s.bone(H(.010, 0, -.001), H(.0190, 0, -.0022), .0072 * H.k, .0036 * H.k, .006)
    for e in (-1, 1): T.ball(s, (-.0085, e * .0196, .0410), (.0290, .0068, .0140), .004, pitch(.80)); B_((.0062, e * .0142, .0022), (.0026,) * 3, .002, neg=True); a, c = T(.002, e * .0095, .026), A([.0010, e * .0125, .0190]); s.bone(a, c, .0098, .0032, .007); m.chain([a, c], [(.004, e * .0085, .026), (.0050, e * .0095, .0135)], [.0098, .0032], [.0072, .0026], gain=.9)
    m.head(H, (-.003, 0, 0), (.015, 0, -.002), .0150, 1.4); T.map(m, (-.026, 0, .022), (.0095, 0, .050), .0215); m.chain([n0, H(-.004, 0, -.002)], [(.013, 0, .060), (.0175, 0, .0745)], [.0225, .0170], [.0185, .0155]); s.joint(body=T(-.002, 0, .042), chest=T(.008, 0, .05), neck=T(.016, 0, .064), head=H(-.004, 0, 0), tail=(-.0400, 0, .0530), wing_l=T(.010, .020, .058), hip_l=T(.002, .0095, .026))
    def extra(P, N, Q, c, h, r, st, cl):
        n1 = fbm3(P * 95, 5, 3); n2 = fbm3(P * 330, 6, 2); g = c.mean(1)[:, None]; k = np.clip(g / .28, .4, 1.12); dark = shades(.5 + .5 * n1 + .4 * (st - .5), (.110, .088, .072), (.170, .135, .108), (.235, .190, .152)) * (.45 + .55 * k); K = H.back(P); c = dark
        red = near(P, T(.010, 0, .0230), (.032, .034, .0130), .5); c = lerp(c, shades(.5 + .5 * n1, (.250, .130, .080), (.330, .180, .110)), red * .8)
        bib = sstep(.10, .34, (N @ unit(A([.72, 0, -.42])))) * near(P, T(.0225, 0, .0520), (.020, .024, .021), .22); chin = near(K, (.006, 0, -.0125), (.015, .0135, .0075), .22); c = lerp(c, np.outer(1 - .10 * (cl - .5) + .10 * n1, (.80, .775, .715)), np.clip(np.maximum(bib, chin), 0, 1)); return rimpaint(c, K, (.0062, .0146, .0022), .0022, rim=(.05, .044, .04)), h, r - .16
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=7, cells=dict(o["cells"], quill=quillroom((.120, .098, .080), (.21, .172, .140)), tail=quillroom((.125, .102, .084), (.20, .165, .135)), bill=billroom((.115, .105, .098), (.055, .05, .048)), leg=scute((.330, .300, .265), 18)))
@held
def stream_mesh(seed, stone=True):
    """Stout stream bird with a white bib and a short cocked tail; stone = on a wet boulder. The origin lies between its feet, on top of the stone."""
    B = streambird(); b = PBuf(); T, H = DI, DI_H; B.add(b, B.mat, seed, 0.)
    for e in (-1, 1): eye(b, H(.0062, e * .0136, .0023), .0028 * H.k, H.dir(.34, e * .93, .08), "dark", seed, 14); T.quills(b, B, "quill", [(-.0205, e * .0215, .0300), (-.0265, e * .0165, .0320)], [(-.80, -e * .20, -.52), (-.84, -e * .28, -.42)], (-.40, e * .84, .36), 6, (.026, .019), .0068, 0, .0005, .02, key_seed(seed, "q", e), .0004)
    quills(b, B, "tail", [(-.0385, -.0055, .0530), (-.0385, .0055, .0530)], [(-.66, -.20, .72), (-.66, .20, .72)], (.72, 0, .66), 8, (.034, .034), .0088, 0, .0005, -.05, seed, .0002); twig(b, B, "bill", [H(.0165, 0, -.0020), H(.0228, 0, -.0026), H(.0300, 0, -.0040)], A((.0034, .0023, .0006)) * H.k, 8)
    for e, an, f in ((1, (-.0075, .0130, .0125), (.0010, .0135, .0016)), (-1, (-.0035, -.0130, .0125), (.0065, -.0135, .0016))): shank(b, B, (.0010, e * .0122, .0215), an, f, (.0021, .0017, .0021, .0015, .0017), k=8); foot(b, B, f, e * .15, .0170, .00125, .60, 32, z=.0003)
    if not stone: return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.048, .040, -.030, .030, .016, .072), box_hull(.018, .078, -.020, .024, .050, .092), box_hull(-.018, .026, -.018, .018, 0, .018)])
    q = PBuf(); boulder(q, seed + 3, [((.004, .004, .010), (.088, .064, .066), .03), ((-.052, .018, -.004), (.066, .056, .050), .05), ((.066, -.014, -.008), (.066, .052, .042), .05), ((.030, .034, -.014), (.074, .046, .038), .05)], .0046, .0, amp=2.0); V = np.vstack(q.V); tp = V[np.hypot(V[:, 0] - .004, V[:, 1]) < .022][:, 2]; z0 = float(np.median(tp)); q.V = [np.where((np.hypot(v[:, 0] - .004, v[:, 1]) < .046)[:, None], np.stack([v[:, 0], v[:, 1], z0 + (v[:, 2] - z0) * sstep(.020, .046, np.hypot(v[:, 0] - .004, v[:, 1]))], 1), v) for v in q.V]; q.xform(t=(0, 0, -z0)); lo = V[:, 2].min() - z0
    soaked(q, 0, lambda v: .55 + .45 * sstep(-.018, -.034, v[:, 2] + .008 * fbm3(v * 30, 4, 2))); b.merge(q); g = np.random.default_rng(seed)
    b.paint(lambda V, C: C); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.110, .118, -.066, .080, lo, -.012), box_hull(-.050, .050, -.040, .040, -.014, 0), box_hull(-.048, .040, -.030, .030, .016, .072), box_hull(.018, .078, -.020, .024, .050, .092), box_hull(-.018, .026, -.018, .018, 0, .018)])

SO = Place((-.0010, 0, .0415), 1.03, turn(-9, -4), (-.0010, 0, .0425)); SO_H = Head((.0050, -.0140, .0775), aim(44, -122, 0), 1.02, O0=SG_O); SO_W = [SO(.007, -.0200, .0520), SO(-.005, -.0275, .0390), SO(-.021, -.0300, .0200)]
ORANGE = (.56, .40, .255); dull = lambda c: sstep(.42, .30, c[:, 0])
@animal("SongbirdPreen", .00165, extra=sroom(quill=(.0092, .048)), split=True)
def songpreen():
    _, paint, flow, o = songbird.raw(); s, m = songbody(SO, SO_H, 1.05); s.chain(SO_W, [.0100, .0085, .0045], .006, .55, (.10, -.93, .20), n=8); m.chain(SO_W, [(.010, -.019, .056), (-.0085, -.0225, .040), (-.027, -.0205, .022)], [.0100, .0085, .0045], [.0120, .0110, .0060], ref=(.1, -.93, .2), ref0=(0, -1., 0), gain=1.15)
    fix = unblot(lambda P: (P[:, 1] < -.002) * (P[:, 2] > .030) * (P[:, 2] < .066) * (np.linalg.norm(P - H_(0, 0, 0), axis=1) > .0205), (.225, .238, .195), .30); H_ = SO_H; return s, m.paint(paint, lambda P, N, Q, c, h, r, st, cl: (repaint(P, repaint(P, fix(P, c, st), st, (.0125, -.0265, .0545), (.0150, .0090, .0058), ORANGE, dull), st, (-.0105, -.0140, .0652), (.0055, .0085, .0040), ORANGE, dull), h, r)), m.flow(flow), dict(m=m, L=7, cells=dict(o["cells"]))          # no wing bars where the bent neck would pull them out of shape
@held
def songpreen_mesh(seed, perch=True):
    """Songbird with its head turned right back, drawing the feathers of a drooped wing through its bill."""
    B = songpreen(); b = PBuf(); T, H = SO, SO_H; B.add(b, B.mat, seed, 0.); r = .0056; perch_feet(b, B, r, 1.); song_bits(b, B, T, H, seed, sides=(1,), tail=(.34, .10)); W0, W1, W2 = [A(q) for q in SO_W]; up = (-.30, -.88, .36)
    quills(b, B, "quill", [W2 + A([.001, .001, 0]), W1 * .55 + W2 * .45 + A([-.002, .001, 0])], [(-.55, -.10, -.83), (-.80, -.05, -.60)], up, 8, (.045, .038), .0080, 0, .0005, .03, seed + 11, .00045); quills(b, B, "quill", [W2 * .6 + W1 * .4 + A([0, -.0028, 0]), W1 * .9 + W0 * .1 + A([-.003, -.0028, .001])], [(-.60, -.12, -.79), (-.84, -.05, -.54)], up, 9, (.022, .021), .0066, 0, .0005, .03, seed + 12, .00035)
    tip = H(.0290, 0, -.0050); [quills(b, B, "quill", [tip + A([.004 - .005 * i, .0065, .003 - .004 * i])] * 2, [(-.62 - .1 * i, -.42 + .12 * i, -.62)] * 2, (-.30, -.88, .36), 1, (.021, .021), .0066, 0, .0005, .08, seed + 30 + i) for i in range(3)]          # feathers in the bill
    if perch: bough(b, seed, [(-.010, -.118, -.022), (-.002, -.055, -.010), (0, 0, -r), (.003, .060, -r + .001), (.016, .122, -.014)], (.0068, .0048), [([(.006, .080, -r), (.026, .098, .016), (.036, .122, .044)], (.0032, .0012)), ([(-.004, -.076, -.013), (-.028, -.090, -.002), (-.050, -.092, .018)], (.0031, .0011))], [(.036, .122, .044, .4, .5, .8), (.030, .106, .026, .9, .1, .3), (.034, .114, .036, -.4, .8, .3), (-.050, -.092, .018, -.6, 0, .8), (-.040, -.092, .008, -.3, -.8, .3), (.016, .122, -.014, .3, 1, .1), (.012, .104, -.010, .8, .3, .2)], .034)
    return dict(buf=b, joints=dict(B.sc.joints, wing_r=tuple(np.round(W0, 4)), wrist_r=tuple(np.round(W2, 4))), hulls=[box_hull(-.075, .032, -.046, .026, -.030, .094)] + ([box_hull(-.020, .040, -.120, .125, -.030, -.002)] if perch else []))

ROWS = [(1921, "Shorebird_BehindStone", crouch_mesh, dict(zm=.06, lens=80, up=.14, az=-58, fill=.98, close=dict(at=(.02, 0, .06), dist=.34, pitch=16, az=-62), notes="Small shorebird pressed flat on gravelly sand behind a water-worn stone, feathers fluffed, head drawn in between the shoulders. Whole piece 61 x 47 cm, stone 12 cm high, the bird 25 cm long and 10 cm high. The edge of the ground dives under z = 0."), {}),
        (1921, "Shorebird_Crouched_Alone", crouch_mesh, dict(zm=.05, lens=80, up=.12, az=-58, fill=.98, close=dict(at=(.02, 0, .05), dist=.32, pitch=14, az=-62), notes="The same crouched shorebird without stone and ground: 25 cm long, 10 cm high."), dict(role="companion", kw=dict(stone=False))),
        (2421, "Shorebird_LongBillProbing", probe_mesh, dict(zm=.09, lens=80, up=.10, az=-66, fill=.98, close=dict(at=(.07, 0, .08), dist=.34, pitch=12, az=-62), notes="Long-billed shorebird of the mud flats, larger than ORRA-0421 and without its dark breast band: it leans far forward, the tip of the 9 cm bill in wet sand. Bird 28 cm long, 19 cm high. The patch of wet sand, 55 x 33 cm, has old bill holes and two shallow puddles (slot M_BM_WaterFilm)."), {}),
        (2421, "Shorebird_Probing_Alone", probe_mesh, dict(zm=.09, lens=80, up=.10, az=-66, fill=.98, close=dict(at=(.07, 0, .10), dist=.34, pitch=12, az=-62), notes="The same probing shorebird without the sand: the bill reaches 7 mm below z = 0."), dict(role="companion", kw=dict(ground=False))),
        (2921, "Shorebird_WingLegStretch", stretch_mesh, dict(zm=.11, lens=80, up=.10, az=-70, fill=.98, close=dict(at=(-.03, -.05, .15), dist=.36, pitch=22, az=-100), notes="Shorebird stretching the wing and the leg of its right side backwards while it stands on the left leg. 28 cm long, 23 cm high; left and right side are different."), {}),
        (1922, "MarshBird_Hunched", hunch_mesh, dict(zm=.40, lens=60, up=.20, az=-58, fill=.96, close=dict(at=(.06, 0, .62), dist=.80, pitch=10, az=-52), notes="Marsh bird in bad weather: neck folded into the shoulders, feathers fluffed, both feet down. 75 cm high; ORRA-0422 stands 87 cm high."), {}),
        (2422, "MarshBird_FishingLunge", lunge_mesh, dict(zm=.22, lens=60, up=.24, az=-70, fill=.98, close=dict(at=(.26, 0, .28), dist=.85, pitch=16, az=-58), notes="Marsh bird in the moment of fishing: deep crouch, neck shot forward and down, the bill tip at the water line z = 0. Legs dark and wet at the bottom. 73 cm long, 43 cm high."), {}),
        (2922, "MarshBird_Preening", preen_mesh, dict(zm=.42, lens=60, up=.20, az=-72, fill=.96, close=dict(at=(0, -.05, .68), dist=.80, pitch=16, az=-84), notes="Marsh bird preening: neck bent back over the right shoulder, the bill lifts single feathers out of the wing. 82 cm high."), {}),
        (1923, "RiverDuck_AsleepInABall", sleep_mesh, dict(zm=.11, lens=70, up=.16, az=-58, fill=.98, close=dict(at=(.03, 0, .16), dist=.48, pitch=22, az=-70), notes="Drake asleep on the ground, body drawn into a ball, bill under raised shoulder feathers, eyes shut, feet hidden. 43 cm long, 25 cm high."), {}),
        (2423, "RiverDuck_Dabbling", dabble_mesh, dict(zm=-.04, lens=70, up=.12, az=-64, fill=.98, ground=False, close=dict(at=(.02, 0, .08), dist=.55, pitch=14, az=-64), pivot="on the water line, under the middle of the body; the mesh reaches below z = 0", notes="Drake dabbling: tail up, head and breast under water, one webbed foot pushes. z = 0 is the water line: 28 cm stand above it, 31 cm hang below it. No water mesh; everything under the line is painted darker."), {}),
        (2923, "RiverDuck_ScratchingCheek", scratch_mesh, dict(zm=.17, lens=70, up=.10, az=-48, fill=.98, close=dict(at=(.13, -.06, .24), dist=.46, pitch=12, az=-42), notes="Drake on its left leg, leaning over it, scratching its cheek with the right foot. 50 cm long, 32 cm high; left and right side are different."), {}),
        (1924, "Songbird_FluffedByStub", fluff_mesh, dict(zm=.03, lens=80, up=.05, az=-38, fill=.98, ground=False, close=dict(at=(.008, 0, .042), dist=.17, pitch=8, az=-42), pivot="the point on the branch between its feet; the wood reaches below z = 0", notes="Songbird fluffed into a ball, pressed against the lee side of an upright broken stub on its branch. Bird 13 cm long with its tail, wood 25 cm high and 25 cm wide."), {}),
        (1924, "Songbird_Fluffed_Alone", fluff_mesh, dict(zm=.03, lens=80, up=.05, az=-38, fill=.98, ground=False, close=dict(at=(.008, 0, .038), dist=.17, pitch=8, az=-42), pivot="between its feet, on whatever it sits on", notes="The same fluffed songbird without wood, 13 cm long, 9 cm high; its toes are closed round a twig 12 mm thick."), dict(role="companion", kw=dict(stub=False))),
        (2424, "Streambird_WetStone", stream_mesh, dict(zm=.0, lens=80, up=.06, az=-46, fill=.98, ground=False, close=dict(at=(.015, 0, .050), dist=.20, pitch=8, az=-46), pivot="between the feet, on the top of the stone; the stone reaches below z = 0", notes="Stout stream bird with a white bib and a short cocked tail on a rounded stone, wet below. Bird 14 cm long and 9 cm high, stone 25 x 16 cm."), {}),
        (2424, "Streambird_Alone", stream_mesh, dict(zm=.04, lens=80, up=.05, az=-46, fill=.98, close=dict(at=(.010, 0, .050), dist=.20, pitch=8, az=-46), notes="The same stream bird without the stone, for stones of your own: 14 cm long, 9 cm high, feet flat on z = 0."), dict(role="companion", kw=dict(stone=False))),
        (2924, "Songbird_SortingWing", songpreen_mesh, dict(zm=.03, lens=80, up=.05, az=-108, fill=.98, ground=False, close=dict(at=(-.010, -.010, .045), dist=.18, pitch=10, az=-108), pivot="the point on the branch between its feet; the wood reaches below z = 0", notes="Songbird with its head turned right back, drawing the feathers of the drooped right wing through its bill, on a twig with leaves. Bird 11 cm long, twig 28 cm."), {}),
        (2924, "Songbird_Sorting_Alone", songpreen_mesh, dict(zm=.03, lens=80, up=.05, az=-108, fill=.98, ground=False, close=dict(at=(-.010, -.010, .045), dist=.18, pitch=10, az=-108), pivot="between its feet, on whatever it sits on", notes="The same preening songbird without the twig; its toes are closed round a twig 11 mm thick."), dict(role="companion", kw=dict(perch=False)))]
