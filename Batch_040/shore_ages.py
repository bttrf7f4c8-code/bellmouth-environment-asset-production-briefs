"""Crab, fish, shells, anemones, nests and burrows of Batch_040: small or young specimens (ORRA-0928 to 0931, 0937 to 0940) and large ones (ORRA-1428 to 1431, 1437 to 1440)."""
from small_ages import *
from small_ages import STONE

# =====================================================================================
# 0928 YOUNG CRAB   1428 LARGE CRAB, claws up
# =====================================================================================
C_LEG = ((.026, .100, 1.), (.004, .112, 1.05), (-.020, .106, 1.), (-.040, .086, .85))
def crab_leg0(k, e): ax_, ay, r1 = C_LEG[k]; o = A([.018 - .0135 * k, e * .040, .031]); t = A([ax_ * 1.35, e * ay, .0010]); return [o, o * .45 + t * .55 + A([0, 0, .040 * r1]), o * .20 + t * .80 + A([0, 0, .0225 * r1]), t], A([.0066, .0058, .0042, .0014]) * r1
def crab_claw0(e): return A([.030, e * .036, .031]), A([.058, e * .062, .036]), A([.082, e * .050, .030]), unit(A([.80, -e * .60, -.05])), unit(A([.60, e * .80, 0]))
def crab_form(K, C, legs, claws, plump=1., tilt=0.):
    """K = size, C = lift of the shell, legs[(k, e)] = (end of the first joint, second joint, foot), claws[e] = (elbow, wrist, direction, side, size, opening), all in units of the neutral crab."""
    s = Sculpt(); m = Repose(); Rt = pitch(tilt); T = Place_(C, K, Rt); BB = lambda c, r, k, neg=False: s.ball(T(c), A(r) * K, k * K, R=Rt, neg=neg)
    BB((0, 0, .0375), (.0440, .0560 * plump ** .3, .0195 * plump), .01); BB((.0130, 0, .0400), (.0340, .0470, .0170 * plump), .012); BB((-.004, 0, .0290), (.0360, .0440, .0140), .01); [BB((.0390 - .0035 * abs(k), k * .0092, .0385), (.0060, .0044, .0036), .004) for k in (-2, -1, 0, 1, 2)]; [BB((.024 - .0092 * k, e * (.0495 + .0035 * math.sin(k * .8)), .0400), (.0050, .0052, .0030), .003) for k in range(4) for e in (-1, 1)]
    s.both(lambda e: BB((-.012, e * .016, .0520), (.018, .0135, .0050 * plump), .010)); s.both(lambda e: BB((.016, e * .021, .0520), (.013, .0125, .0045 * plump), .008)); s.both(lambda e: BB((.0405, e * .0150, .0420), (.0048, .0042, .0042), .002, True)); m.q.append(("head", Head(T((0, 0, .037)), Rt, K, O0=(0, 0, .037)), A((-.004, -.014, 0)), A((.004, .014, 0)), .040, 1.35)); s.joint(body=T((0, 0, .036)))
    for (k, e), P in legs.items():
        old, r = crab_leg0(k, e); new = [T(old[0])] + [A(p) * K for p in P]; r1 = C_LEG[k][2]; s.bone(new[0], new[1], .0068 * r1 * K, .0062 * r1 * K, .006 * K, .72, X); s.bone(new[1], new[2], .0055 * r1 * K, .0044 * r1 * K, .003 * K, .75, X); s.bone(new[2], new[3], .0040 * r1 * K, .0011 * K, .003 * K, .75, X); m.chain(new, old, r * K, r, ref=X, ref0=X)
        if e > 0: s.joint(**{f"leg{k + 1}_root_l": new[0], f"leg{k + 1}_knee_l": new[1], f"leg{k + 1}_foot_l": new[2]})
    for e, (m1, w, d, n_, big, op) in claws.items():
        o0, m0, w0, d0, n0 = crab_claw0(e); b0 = 1.12 if e > 0 else .92; o, m1, w = T(o0), A(m1) * K, A(w) * K; d = unit(A(d, float)); n_ = unit(A(n_, float) - d * (d @ A(n_, float))); s.bone(o, m1, .0085 * K, .0090 * K, .006 * K); s.bone(m1, w, .0085 * K, .0078 * K, .004 * K); B_ = big * K; up_ = w + d * .030 * B_; z_ = np.cross(d, n_); s.bone(w + d * .004 * K, w + d * .026 * B_, .0088 * B_, .0135 * B_, .004 * K, .72, z_)
        s.chain([up_ + n_ * .0068 * B_, up_ + d * .016 * B_ + n_ * (.0092 + op * .5) * B_, up_ + d * .031 * B_ + n_ * (.0018 + op) * B_], A([.0072, .0056, .0014]) * B_, .005 * K, .8, z_, n=6); s.chain([up_ - n_ * .0066 * B_, up_ + d * .015 * B_ - n_ * .0068 * B_, up_ + d * .028 * B_ - n_ * .0010 * B_], A([.0064, .0048, .0014]) * B_, .005 * K, .8, z_, n=6)
        m.chain([o, m1, w], [o0, m0, w0], A([.0085, .009, .008]) * K, [.0085, .009, .008]); M0 = np.stack([d0, n0, np.cross(d0, n0)], 1); M1 = np.stack([d, n_, z_], 1); m.q.append(("head", Head(w, M1, B_ / b0, O0=w0, M0=M0), A((.010, 0, 0)), A((.058, 0, 0)), .012, 1.2))
        if e > 0: s.joint(claw_root_l=o, claw_elbow_l=m1, claw_wrist_l=w, claw_thumb_l=up_ + n_ * .0068 * B_)
    return s, m, T
class Place_:
    def __init__(s, C, k, M): s.C, s.k, s.M = A(C, float), k, M
    def __call__(s, p): return s.C + s.k * (A(p, float) - (0, 0, .037)) @ s.M.T + A([0, 0, .037 * s.k])
def crabeyes(b, T, seed, up=1.): [(eye(b, T((.0452, e * .0182, .0412 + .0160 * up)), .0034 * T.k, T.M @ A([.60, e * .45, .66]), "dark", seed, 16, .95), lathe(b, [(0, 0), (.0034 * T.k, 0), (.0025 * T.k, .0050 * T.k), (.0026 * T.k, .0120 * T.k * up), (.0034 * T.k, .0150 * T.k * up), (.0033 * T.k, .0165 * T.k * up), (0, .0168 * T.k * up)], T((.0385, e * .0150, .0420)), T.M @ A([.38, e * .18, .90]), 14, HORN, seed, closed=False)) for e in (-1, 1)]
YK = .34; YL = {}
for _k, (_x, _y, _r) in enumerate(((.034, .066, 1.), (.010, .078, 1.), (-.018, .074, 1.), (-.042, .058, .9))):
    for _e in (-1, 1): _o = A([.018 - .0135 * _k, _e * .040, .025]); _t = A([_x, _e * _y, .0010]); YL[_k, _e] = (_o * .30 + _t * .70 + A([-.004, _e * .012, .026 * _r]), _o * .02 + _t * .98 + A([0, _e * .010, .016 * _r]), _t)
YC = {e: ((.050, e * .066, .026), (.074, e * .062, .018), (.90, -e * .40, -.04), (.36, e * .92, .10), 1.05 if e > 0 else .92, .012 if e > 0 else .007) for e in (-1, 1)}
@animal("CrabYoung", .00088, extra=())
def crab_young():
    s, m, _ = crab_form(YK, (0, 0, -.0022), YL, YC, 1.10); _, paint, _, _ = crab.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 140, 5, 3); n2 = fbm3(Q * 60, 6, 2); up = sstep(-.45, .35, N[:, 2]); c0 = shades(np.clip(up + .25 * n2, 0, 1), (.60, .54, .42), (.46, .41, .30), (.37, .335, .235)); c = lerp(c, c0, .86 + 0 * h); c = over(c, (.70, .66, .54), sstep(.10, .34, n1) * up * .65); return over(c, (.150, .150, .115), sstep(.08, .34, -n1 + .3 * n2) * up * .60), h * .5, .42 + .12 * n2
    return s, m.paint(paint, extra), None, dict(m=m, L=2, disp=lambda P: .00012 * np.maximum(fbm3(P / YK * 230, 7, 2), 0) * (P[:, 2] > .036 * YK - .002))
def crab_young_mesh(seed):
    """Young crab pressed to the ground: legs drawn in, claws folded before the mouth, pale mottled shell."""
    B = crab_young(); b = PBuf(); B.add(b, B.mat, seed, .05); crabeyes(b, Place_((0, 0, -.0022), YK, np.eye(3)), seed, .72); return dict(buf=b, joints=B.sc.joints)
OK_ = 1.72; OTILT = .26; OLG = {}
for _k, (_x, _y, _r) in enumerate(((.060, .108, 1.), (.018, .132, 1.05), (-.030, .128, 1.), (-.066, .100, .9))):
    for _e in (-1, 1): _s = 1. if _e > 0 else (.92, 1.04, .96, 1.08)[_k]; _o = A([.018 - .0135 * _k, _e * .040, .042]); _t = A([_x * _s, _e * _y * _s, .0010]); OLG[_k, _e] = (_o * .46 + _t * .54 + A([0, 0, .046 * _r]), _o * .20 + _t * .80 + A([0, 0, .0245 * _r]), _t)
OCL = {1: ((.056, .076, .068), (.082, .092, .092), (.52, -.34, .78), (.10, .92, .30), 1.42, .016), -1: ((.060, -.070, .064), (.090, -.076, .078), (.74, .30, .60), (.0, -.90, .40), 1.14, .011)}
@animal("CrabOld", .0044, px=2048, split=True)
def crab_old():
    s, m, _ = crab_form(OK_, (0, 0, .018), OLG, OCL, 1.0, OTILT); _, paint, _, _ = crab.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 16, 5, 3); n2 = fbm3(P * 70, 6, 2); top = sstep(.1, .5, N[:, 2]) * near(Q, (0, 0, .037), (.050, .062, .026), .15); c = c * A([1.04, .90, .84]); c = over(c, (.185, .215, .130), sstep(.02, .22, n1 + .35 * n2) * top * .75); return over(c, (.56, .52, .44), sstep(.30, .50, n2 - .2 * n1) * top * .5), h, r + .12 * top
    return s, m.paint(paint, extra), None, dict(m=m, L=2, disp=lambda P: .0008 * np.maximum(fbm3(P / OK_ * 230, 7, 2), 0) * (P[:, 2] > .075))
def barnacle(b, c, n, r, seed):
    """Small ribbed cone with an open top."""
    q = PBuf(); lathe(q, [(0, 0), (r, 0), (r * .86, r * .34), (r * .58, r * .74), (r * .42, r * .82), (r * .34, r * .70), (r * .26, r * .30), (0, r * .24)], (0, 0, 0), n=18, mat=STONE, seed=seed, closed=False, rfn=lambda th, x: x * (1 + .10 * np.cos(6 * th + seed))); M = frame3(n, X); b.merge(q.xform(np.stack([M[:, 1], M[:, 2], M[:, 0]], 1), A(c) - A(n) * r * .10))
def crab_old_mesh(seed):
    """Large old crab that stands up and lifts its claws; weed and barnacles on the shell."""
    B = crab_old(); b = PBuf(); B.add(b, B.mat, seed, .15); T = Place_((0, 0, .018), OK_, pitch(OTILT)); crabeyes(b, T, seed); g = np.random.default_rng(seed); V, N = B.V, B.N; top = np.where((N[:, 2] > .75) & (V[:, 2] > .085) & (V[:, 0] < .035) & (np.abs(V[:, 1]) < .085) & (V[:, 0] > -.075))[0]; done = []
    for i in g.permutation(top):
        if len(done) >= 9: break
        r = g.uniform(.0035, .0078)
        if all(np.linalg.norm(V[i] - p) > r + q + .002 for p, q in done): barnacle(b, V[i], N[i], r, key_seed(seed, i)); done.append((V[i], r))
    return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0929 YOUNG RIVER FISH   1429 LARGE OLD FISH   0930, 1430 SCHOOLS
# =====================================================================================
def swim(b, x0, L, amp, ph=0.):
    """Bends a straight fish along a swimming wave; the head stays nearly still."""
    def fn(V): V = V.copy(); k = np.clip((x0 - V[:, 0]) / L, 0, 1.15); V[:, 1] += amp * k ** 1.5 * np.sin(2.6 * k * 1.25 + ph) if ph is not None else 0; return V
    return b.deform(fn)
def fishform(P, r, sq, snout, k, ke=1., jaw=0.):
    s = Sculpt(); s.chain(P, r, .02 * k, sq, n=15); s.bone(*snout[0], .02 * k, .62); s.bone(*snout[1], .010 * k, .75); s.ball(snout[2], A((.012, .012, .0016)) * k, .003 * k, neg=True); return s
@animal("RiverFishYoung", .00160, extra=(("tail", .022, .022), ("fin", .026, .018)))
def fish_young():
    k = .36; s = Sculpt(); s.chain(A([(.128, 0, .000), (.075, 0, .002), (.010, 0, .001), (-.055, 0, .001), (-.110, 0, .002), (-.150, 0, .003)]) * k, A([.0250, .0350, .0360, .0285, .0170, .0125]) * k, .02 * k, .56, n=15); s.bone(A([.120, 0, -.001]) * k, A([.150, 0, -.0025]) * k, .0245 * k, .0110 * k, .02 * k, .66); s.bone(A([.120, 0, -.011]) * k, A([.147, 0, -.0110]) * k, .0125 * k, .0062 * k, .01 * k, .78); s.ball(A([.160, 0, -.0072]) * k, A([.012, .012, .0016]) * k, .003 * k, neg=True); s.both(lambda e: s.ball(A([.1280, e * .0170, .0065]) * k, A([.0095, .0070, .0095]) * k, .004 * k, neg=True)); s.joint(head=A([.115, 0, 0]) * k, spine_1=A([.05, 0, .002]) * k, spine_2=A([-.02, 0, .001]) * k, spine_3=A([-.09, 0, .002]) * k, tail=A([-.150, 0, .003]) * k); _, paint, _, o = riverfish.raw()
    def pt(P, N, st, cl):
        Q = P / k; c, h, r = paint(Q * A([1, 1, 1.18]), N, st, cl); x, z = Q[:, 0], Q[:, 2]; n1 = fbm3(Q * 40, 5, 2); c = lerp(c, A([.72, .70, .60]) + 0 * c, .30 * sstep(.3, -.6, z / .035)); i = np.clip(np.round((.082 - x) / .0245), 0, 8); d = np.hypot((x - (.082 - i * .0245)) / .0072, (z - .002) / .0165); c = over(c, (.185, .215, .195), sstep(1.15, .75, d + .25 * n1) * .72); c = over(c, (.62, .36, .22), sstep(.0040, .0018, np.hypot(x - (.0695 - np.clip(np.round((.0695 - x) / .0245), 0, 7) * .0245), z - .0015)) * .75); return c, h * .45, r
    return s, pt, None, dict(L=3, cells=dict(tail=finroom((.50, .47, .36), (.36, .34, .26), 15), fin=finroom((.56, .47, .33), (.46, .34, .23), 10)))
def fish_young_mesh(seed):
    """Young river fish: slender, large eye, dark thumb marks along the side, tail beating."""
    B = fish_young(); b = PBuf(); k = .36; B.add(b, B.mat, seed, 0.); [eye(b, A([.1280, e * .0150, .0065]) * k, .0088 * k, (.18, e * .97, .10), "pale", seed, 18, .7) for e in (-1, 1)]; F = lambda cell, r, t, up, th, sd, **q: fin(b, B, cell, A(r) * k, A(t) * k, up, th, sd, **q)
    F("tail", [(-.147, 0, .0135), (-.153, 0, .003), (-.147, 0, -.0075)], [(-.206, 0, .044), (-.186, 0, .020), (-.176, 0, .003), (-.186, 0, -.014), (-.206, 0, -.038)], Y, .0009, seed, m=17, cup=.002); F("fin", [(.030, 0, .0358), (.004, 0, .0360), (-.020, 0, .0335)], [(.012, 0, .066), (-.016, 0, .062), (-.038, 0, .048)], Y, .0008, seed + 1, m=11, cup=.001); F("fin", [(-.066, 0, -.0255), (-.082, 0, -.0215), (-.100, 0, -.0150)], [(-.086, 0, -.050), (-.102, 0, -.042), (-.114, 0, -.029)], Y, .0007, seed + 2, cup=.001); F("fin", [(-.092, 0, .0215), (-.100, 0, .0200)], [(-.106, 0, .0350), (-.116, 0, .0290)], Y, .0009, seed + 3, n=5, m=5)
    for e in (-1, 1): F("fin", [(.0860, e * .0185, -.0105), (.0840, e * .0180, -.0165), (.0820, e * .0165, -.0210)], [(.0480, e * .0500, -.0100), (.0440, e * .0480, -.0200), (.0520, e * .0410, -.0290)], (0, e, .4), .0007, seed + 4, cup=.002); F("fin", [(.0080, e * .0100, -.0330), (-.0030, e * .0095, -.0335)], [(-.0140, e * .0230, -.0560), (-.0260, e * .0190, -.0470)], (0, e, 0), .0007, seed + 5, m=7, cup=.001)
    swim(b, .070 * k, .270 * k, .040 * k); return dict(buf=b, joints=B.sc.joints)
@animal("RiverFishOld", .0068, px=2048, extra=(("tail", .110, .100), ("fin", .130, .085)))
def fish_old():
    k = 1.70; q = lambda *p: A(p) * k; s = Sculpt(); s.chain(A([(.124, 0, .001), (.072, 0, .007), (.006, 0, .006), (-.058, 0, .003), (-.112, 0, .003), (-.142, 0, .004)]) * k, A([.0275, .0440, .0480, .0375, .0215, .0165]) * k, .02 * k, .56, n=15); s.ball(q(.055, 0, .028), A([.052, .0150, .020]) * k, .02 * k); s.bone(q(.118, 0, .000), q(.166, 0, -.0010), .0275 * k, .0105 * k, .02 * k, .62); s.bone(q(.116, 0, -.016), q(.160, 0, -.0200), .0140 * k, .0070 * k, .01 * k, .75); s.bone(q(.158, 0, -.0195), q(.1665, 0, -.0125), .0066 * k, .0040 * k, .006 * k, .9); s.ball(q(.166, 0, -.0098), A([.020, .014, .0026]) * k, .003 * k, R=pitch(-.14), neg=True)
    s.both(lambda e: socket(s, q(.1325, e * .0160, .0080), .0062 * k, (.18, e * .97, .10), rd=1.)); s.both(lambda e: s.ball(q(.094, e * .0270, -.002), A([.0085, .0045, .031]) * k, .004 * k, pitch(.12))); s.joint(head=q(.112, 0, 0), spine_1=q(.05, 0, .002), spine_2=q(-.02, 0, .002), spine_3=q(-.09, 0, .003), tail=q(-.142, 0, .004), pectoral_l=q(.084, .025, -.020)); _, paint, _, o = riverfish.raw()
    def pt(P, N, st, cl): Q = P / k; c, h, r = paint(Q * A([1, 1, .88]), N, st, cl); n1 = fbm3(Q * 17, 5, 3); n2 = fbm3(Q * 60, 6, 2); side_ = sstep(.036, .010, np.abs(Q[:, 2] + .004)) * sstep(.088, .070, Q[:, 0]); c = c * .82; c = lerp(c, c * A([1.45, .92, .70]), side_ * .8); c = over(c, (.42, .21, .13), sstep(.18, .38, n1 + .3 * n2) * side_ * .55); c = over(c, (.62, .60, .53), sstep(.0010, .0004, np.abs(Q[:, 2] - .016 - .22 * (Q[:, 0] + .02))) * (np.abs(Q[:, 0] + .02) < .016) * (Q[:, 1] > 0) * .8); return c, h * 1.5, r + .04
    return s, pt, None, dict(L=3, cells=dict(tail=finroom((.33, .27, .19), (.17, .14, .11), 19), fin=finroom((.42, .27, .17), (.24, .14, .10), 14, (.18, .14, .11))))
def fish_old_mesh(seed):
    """Large old river fish turning in the current: deep body, hooked jaw, torn fins."""
    B = fish_old(); b = PBuf(); k = 1.70; B.add(b, B.mat, seed, 0.); eyes(b, B, "pale", seed); g = np.random.default_rng(seed)
    def F(cell, r, t, up, th, sd, torn=.12, **q): t = A(t, float); t = A(r[0] if len(r) == len(t) else r[1], float) * 0 + t; m_ = q.pop("m", 13); K = np.linspace(0, len(t) - 1, m_); T_ = np.stack([catmull(t[:, i], K) for i in range(3)], 1); R_ = A(r, float); K = np.linspace(0, len(R_) - 1, m_); R2 = np.stack([catmull(R_[:, i], K) for i in range(3)], 1); T_ = R2 + (T_ - R2) * (1 - torn * g.random(m_) ** 2)[:, None]; fin(b, B, cell, R2 * k, T_ * k, up, th, sd, m=m_, **q)
    F("tail", [(-.139, 0, .0180), (-.146, 0, .004), (-.139, 0, -.0100)], [(-.226, 0, .066), (-.216, 0, .034), (-.203, 0, .004), (-.216, 0, -.026), (-.226, 0, -.058)], Y, .0036, seed, .13, m=25, cup=.008); F("fin", [(.050, 0, .0500), (.012, 0, .0515), (-.026, 0, .0450)], [(.022, 0, .095), (-.016, 0, .089), (-.054, 0, .067)], Y, .0032, seed + 1, .20, m=19, cup=.006); F("fin", [(-.058, 0, -.0325), (-.078, 0, -.027), (-.099, 0, -.019)], [(-.082, 0, -.068), (-.104, 0, -.055), (-.118, 0, -.038)], Y, .0028, seed + 2, .16, m=13, cup=.004); F("fin", [(-.086, 0, .0290), (-.096, 0, .0265)], [(-.104, 0, .0500), (-.116, 0, .0430)], Y, .0036, seed + 3, .05, n=5, m=5)
    for e in (-1, 1): F("fin", [(.0860, e * .0250, -.0160), (.0840, e * .0245, -.0230), (.0810, e * .0225, -.0290)], [(.0440, e * .0700, -.0220), (.0360, e * .0670, -.0340), (.0430, e * .0560, -.0470)], (0, e, .4), .0026, seed + 4, .14, m=13, cup=.010); F("fin", [(.0120, e * .0130, -.0410), (-.0020, e * .0120, -.0410)], [(-.0120, e * .0360, -.0730), (-.0290, e * .0300, -.0600)], (0, e, 0), .0026, seed + 5, .10, m=9, cup=.004)
    swim(b, .100 * k, .300 * k, -.075 * k, .35); return dict(buf=b, joints=B.sc.joints)
@animal("Fry", .00125, px=512, extra=(("tail", .008, .008), ("fin", .008, .006)))
def fry():
    s = Sculpt(); s.chain([(.0118, 0, .0002), (.0060, 0, .0000), (-.0020, 0, .0001), (-.0100, 0, .0004), (-.0150, 0, .0005)], [.0030, .0036, .0027, .0015, .0011], .002, .62, n=9); s.bone((.0110, 0, .0002), (.0146, 0, -.0001), .0029, .0016, .0015, .8)
    def paint(P, N, st, cl): x, y, z = P.T; up = z / .0032; n1 = fbm3(P * 900, 4, 2); c = shades(sstep(-.9, 1., up), (.735, .720, .640), (.620, .600, .490), (.430, .430, .335)); c = over(c, (.115, .120, .100), sstep(.18, .36, n1) * sstep(-.2, .5, up) * .7); c = over(c, (.13, .14, .13), sstep(.0005, .0002, np.abs(z - .0003)) * sstep(.008, .006, x) * .6); c = over(c, (.60, .42, .26), near(P, (.0066, 0, -.0014), (.0040, .0030, .0020), .4) * .55); e = near(P, (.0112, .0017, .0006), (.0016, .003, .0016), .12) + near(P, (.0112, -.0017, .0006), (.0016, .003, .0016), .12); c = over(c, (.70, .69, .58), np.clip(e, 0, 1)); q = near(P, (.0112, .0017, .0006), (.0011, .003, .0011), .15) + near(P, (.0112, -.0017, .0006), (.0011, .003, .0011), .15); return over(c, (.025, .025, .025), np.clip(q, 0, 1)), 0 * x, .24 + 0 * x
    return s, paint, None, dict(L=2, cells=dict(tail=finroom((.58, .56, .46), (.48, .46, .38), 7), fin=finroom((.60, .58, .48), (.52, .50, .42), 5)))
@animal("ShoalFish", .0060, px=1024, extra=(("tail", .040, .040), ("fin", .040, .030)))
def shoalfish():
    k = 2.05; s = Sculpt(); s.chain(A([(.026, 0, .0002), (.013, 0, .0008), (-.005, 0, .0004), (-.022, 0, .0004), (-.031, 0, .0005)]) * k, A([.0060, .0112, .0108, .0052, .0032]) * k, .004 * k, .42, n=9); s.bone(A([.024, 0, 0]) * k, A([.0325, 0, .0002]) * k, .0056 * k, .0025 * k, .003 * k, .7)
    def paint(P, N, st, cl): Q = P / k; x, y, z = Q.T; h, edge, rnd, sh = scallops(.04 - x, z + .5 * np.abs(y), .0019, .0022, 3); up = z / .0100; n1 = fbm3(Q * 210, 5, 2); c = shades(sstep(-.9, 1., up), (.700, .690, .635), (.605, .610, .560), (.315, .365, .330), (.150, .190, .185)); i = np.round((.014 - x) / .0062); c = over(c, (.110, .135, .130), sstep(.0021, .0010, np.abs(x - (.014 - i * .0062) + .15 * z)) * sstep(-.1, .5, up) * (i >= 0) * .55); c = over(c, (.60, .43, .22), near(Q, (-.030, 0, 0), (.007, .01, .006), .4) * .6); c = c * (1 - .20 * edge * (x < .017) + .10 * (rnd - .5))[:, None]; e = near(Q, (.0245, .0034, .0014), (.0023, .006, .0023), .12) + near(Q, (.0245, -.0034, .0014), (.0023, .006, .0023), .12); c = over(c, (.70, .60, .38), np.clip(e, 0, 1)); q = near(Q, (.0245, .0034, .0014), (.0013, .006, .0013), .15) + near(Q, (.0245, -.0034, .0014), (.0013, .006, .0013), .15); return over(c, (.03, .03, .03), np.clip(q, 0, 1)), h * .14, .26 + 0 * x
    return s, paint, None, dict(L=2, cells=dict(tail=finroom((.47, .42, .29), (.27, .26, .22), 13), fin=finroom((.50, .44, .31), (.33, .30, .24), 9)))
def one(kind, seed, bend=0., sz=1.):
    """One fish of a school, bent like in a swimming stroke. UV2: x = how much this point swings (tail 1), y = its phase."""
    if kind == "fry": B, k, xt = fry(), .47, .012; S_ = dict(tail=([(-.0145, 0, .0013), (-.0153, 0, .0005), (-.0145, 0, -.0004)], [(-.0205, 0, .0036), (-.0190, 0, .0005), (-.0205, 0, -.0028)]), dors=([(.0005, 0, .0027), (-.0040, 0, .0022)], [(-.0020, 0, .0056), (-.0062, 0, .0040)]), anal=([(-.0050, 0, -.0016), (-.0080, 0, -.0010)], [(-.0072, 0, -.0040), (-.0096, 0, -.0026)])); t = .0003
    else: B, k, xt = shoalfish(), 2.05, .040; S_ = dict(tail=([(-.0615, 0, .0068), (-.0650, 0, .0010), (-.0615, 0, -.0046)], [(-.0980, 0, .0235), (-.0850, 0, .0010), (-.0980, 0, -.0215)]), dors=([(.008, 0, .0225), (-.006, 0, .0215), (-.020, 0, .0175)], [(-.004, 0, .0410), (-.018, 0, .0340), (-.030, 0, .0240)]), anal=([(-.016, 0, -.0170), (-.036, 0, -.0110)], [(-.028, 0, -.0310), (-.046, 0, -.0190)])); t = .0015
    b = PBuf(); B.add(b, B.mat, seed, 0.); fin(b, B, "tail", *S_["tail"], Y, t, seed, n=4, m=9 if kind != "fry" else 5); fin(b, B, "fin", *S_["dors"], Y, t * .8, seed, n=4 if kind != "fry" else 3, m=7 if kind != "fry" else 4); fin(b, B, "fin", *S_["anal"], Y, t * .8, seed, n=3, m=5 if kind != "fry" else 3)
    if kind != "fry": [fin(b, B, "fin", [(.030, e * .0085, -.006), (.028, e * .0080, -.011)], [(.010, e * .0200, -.010), (.012, e * .0160, -.019)], (0, e, 0), t * .8, seed, n=4, m=5) for e in (-1, 1)]
    L = .066 * k
    def curve(V): V = V.copy(); q = np.clip((xt - V[:, 0]) / L, 0, 1.25); V[:, 1] += bend * .19 * L * q ** 1.6; return V * sz
    b.deform(curve); ph = (seed % 97) / 97; b.W = [np.stack([np.clip((xt * sz - v[:, 0]) / (L * 1.08 * sz), 0, 1) ** 1.5, np.full(len(v), ph)], 1) for v in b.V]; b.paint(lambda V, C: np.c_[C[:, :3], np.full(len(C), .25 + .5 * ph)]); return b
def fry_school(seed, n=64):
    """Tight cloud of fry, all turned to the current."""
    g = np.random.default_rng(seed); P = []; b = PBuf()
    while len(P) < n:
        p = g.normal(0, .42, 3)
        if np.linalg.norm(p) > 1: continue
        p = p * A([.27, .17, .10])
        if all(np.linalg.norm((p - q) * A([.8, 1.4, 1.7])) > .0285 for q in P): P.append(p)
    for i, p in enumerate(P): b.merge(one("fry", key_seed(seed, i), g.uniform(-1, 1), g.uniform(.80, 1.20)).xform(rot("z", g.normal(.10, .20)) @ pitch(g.normal(.05, .14)), p))
    return dict(buf=b)
def shoal(seed, n=46):
    """Shoal of large fish that swings round in a bow: the leaders already swim along +X, the last ones still come from the side."""
    g = np.random.default_rng(seed); P = []; b = PBuf(); R = 1.45; k = 0
    while len(P) < n:
        k += 1; a = -1.55 * g.beta(1.5, 1.7); u, v = g.normal(0, .5, 2)
        if u * u + v * v > 1: continue
        w = .42 * math.sin(math.pi * np.clip(.12 - a / 1.75, 0, 1)) + .10; r = R + u * w; p = A([r * math.sin(a) + .62, R - r * math.cos(a) - .28, v * w * .62 + .06 * math.sin(a * 5)])
        if all(np.linalg.norm((p - q[0]) * A([1.05, 1.05, 1.6])) > .185 for q in P): P.append((p, a))
        if k > 40000: break
    for i, (p, a) in enumerate(P): b.merge(one("shoal", key_seed(seed, i), .55 + g.uniform(-.9, .9), g.uniform(.80, 1.16)).xform(rot("z", a + g.normal(0, .09)) @ pitch(g.normal(0, .08)), p))
    return dict(buf=b)

# =====================================================================================
# 0931, 1431 SNAIL SHELLS   0938, 1438 CLAMS   0937, 1437 ANEMONES
# =====================================================================================
def lay_snail(b, x, y, R, yaw, tilt, roll, hi, seed, z=0., turns=4.1, k=14, per=26):
    M = rot("z", math.radians(yaw)) @ rot("x", math.radians(tilt)) @ rot("z", math.radians(roll)); q = PBuf(); snail(q, (0, 0, 0), R, M, seed, turns, per, high=hi, k=k); lo = np.concatenate(q.V)[:, 2].min(); b.merge(q.xform(t=(x, y, z - lo - R * .05)))
def snails_small_mesh(seed):
    """Seventeen shells the size of a lentil or a pea, washed together against a flat pebble."""
    b = PBuf(); g = np.random.default_rng(seed); q = PBuf(); blob(q, (-.012, .004, .0052), (.024, .017, .0078), STONE, seed, 5, amp=.10, flat_bottom=-.0060, spin=False); b.merge(domeuv(q)); P = [(-.012, .004, .024)]; i = 0
    while i < 17:
        R = g.uniform(.0021, .0050) * (1. if i else 1.25); a = g.uniform(-1.9, 1.5); r = .0235 + abs(g.normal(0, .0125)); x, y = -.010 + r * math.cos(a) * 1.05, .003 + r * math.sin(a) * .95
        if any(math.hypot(x - p[0], y - p[1]) < (R * 1.75 + (p[2] * 1.75 if j else .0185)) * .92 for j, p in enumerate(P)): continue
        P.append((x, y, R)); lay_snail(b, x, y, R, g.uniform(0, 360), g.choice([8, 68, 74, 80, 88]), g.uniform(-60, 60), g.uniform(.45, 1.15), key_seed(seed, i), turns=3.4 + 1.2 * g.random(), k=11, per=20); i += 1
    for j, (x, y, z, yaw) in enumerate(((-.016, .006, .0122, 40), (-.006, -.001, .0126, 200))): lay_snail(b, x, y, (.0030, .0022)[j], yaw, 14, 0, (.6, .9)[j], key_seed(seed, "t", j), z=z, k=11, per=20)
    return dict(buf=b)
def snails_large_mesh(seed):
    """Three old shells as large as a fist: a tall spire, a flat coil and one on its back with the mouth up, barnacles on them, two small ones between."""
    b = PBuf(); T = [(0, 0, .0390, 28, 76, 12, 1.42, 6.2), (.112, .046, .0450, 205, 24, 40, .34, 4.6), (.070, -.074, .0400, 118, 152, -30, .72, 4.2), (-.058, -.050, .0115, 80, 74, 20, 1.2, 5.0), (.030, .072, .0090, 300, 70, 0, .5, 4.0)]
    for i, (x, y, R, yaw, tilt, roll, hi, tn) in enumerate(T): lay_snail(b, x, y, R, yaw, tilt, roll, hi, key_seed(seed, i), turns=tn, k=20 if R > .02 else 13, per=36 if R > .02 else 22)
    V, F, U, C, M = b.arrays(); q = V[np.where(F < 0, F[:, :1], F)]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); a = np.linalg.norm(n, axis=1); n = n / np.maximum(a, 1e-12)[:, None]; c = q.mean(1); g = np.random.default_rng(seed); ok = np.where((n[:, 2] > .35) & (c[:, 2] > .030) & (a > 2e-6))[0]; done = []
    for i in g.permutation(ok):
        if len(done) >= 13: break
        r = g.uniform(.0022, .0048)
        if all(np.linalg.norm(c[i] - p) > r + s_ + .001 for p, s_ in done): barnacle(b, c[i], n[i], r, key_seed(seed, "b", i)); done.append((c[i], r))
    return dict(buf=b)
def clam_pair(b, W, o, yaw, gape, seed, ribs=19, lean=0.):
    """Clam that still hangs together. gape = angle between the halves in degrees."""
    q = PBuf(); valve(q, rot("x", math.pi), (0, 0, 0), W, seed, ribs); valve(q, rot("y", math.radians(-gape)), (-.0015 * W / .05, 0, .0012 * W / .05), W, seed + 1, ribs); lathe(q, [(0, -.26 * W), (.032 * W, -.24 * W), (.042 * W, 0), (.032 * W, .24 * W), (0, .26 * W)], (-.012 * W, 0, .010 * W), Y, 10, HORN, seed, closed=False); q.xform(rot("z", math.radians(yaw)) @ rot("x", math.radians(lean)) @ rot("y", math.radians(8))); lo = min(v[:, 2].min() for v in q.V); b.merge(q.xform(t=(o[0], o[1], -lo - .02 * W)))
def clams_small_mesh(seed):
    """Seven small clams between 2 and 4 cm: some shut, some gaping, two loose halves."""
    b = PBuf()
    for i, (x, y, W, yaw, gape, lean, ribs) in enumerate(((0, 0, .0200, 20, 4, 14, 21), (.036, .016, .0165, 130, 22, -10, 23), (-.030, .022, .0185, 250, 3, 22, 21), (.014, -.034, .0140, 75, 58, 0, 25), (-.036, -.018, .0125, 330, 5, -18, 23))): clam_pair(b, W, (x, y), yaw, gape, key_seed(seed, i), ribs, lean)
    for i, (x, y, W, yaw, up) in enumerate(((.046, -.020, .0150, 200, 1), (.004, .040, .0135, 300, 0))): q = PBuf(); valve(q, rot("z", math.radians(yaw)) @ (np.eye(3) if up else rot("x", math.pi)), (0, 0, 0), W, key_seed(seed, "h", i), 21); lo = min(v[:, 2].min() for v in q.V); b.merge(q.xform(t=(x, y, -lo - .0003)))
    return dict(buf=b)
def heavy_valve(b, M, o, W, seed, ribs=7, thick=.085):
    """Half of a large old clam: thick, with broad ribs, a waved rim and growth steps. Local frame as in valve()."""
    n, m = 21, 85; ph = np.linspace(-1.42, 1.42, m); q = np.linspace(0, 1, n) ** .85; rib = np.cos(ph * ribs * 1.1 + .4); R = W * .86 * (1 - .10 * (np.abs(ph) / 1.42) ** 2 + .05 * np.sin(ph + .4) + .040 * rib) * (1 - .28 * sstep(1.05, 1.42, np.abs(ph))); V, UV = [[], []], [[], []]; g = np.random.default_rng(seed); chip = .05 * sstep(.35, .75, np.sin(ph * 9 + g.uniform(0, 6))) * sstep(.2, .8, np.sin(ph * 3.1 + 1))
    for i, r in enumerate(q):
        grow_ = 1 + .010 * np.sin(r * 46) * r; h = W * .60 * r ** .55 * (1 - r ** 2.3) ** .62 * (1 - .20 * np.abs(ph / 1.42) ** 2); rb = W * .055 * r ** .9 * rib
        for sd in (0, 1): t = W * thick * (.5 + .5 * (1 - r)) * (-1 if sd else 1) * .5 * (1 if i < n - 1 else .45); k = (1. if sd == 0 else .975) * (1 - chip * (r > .93)); V[sd].append(np.stack([np.cos(ph) * R * r * grow_ * k, np.sin(ph) * R * 1.15 * r * grow_ * k, h * k + rb * (1 if sd == 0 else .7) * (r > .06) + t], 1)); UV[sd].append(np.stack([((ph / 1.42 * .48 + .5) * .96 + .02) * .5 + .5 * sd, np.full(m, .02 + .96 * r)], 1))
    N0 = n * m; P = np.vstack([np.vstack(V[0]), np.vstack(V[1])]); T = np.vstack([np.vstack(UV[0]), np.vstack(UV[1])]); i = np.arange(N0).reshape(n, m); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); rim = np.r_[i[:, 0], i[-1, 1:], i[-2::-1, -1]]; a, c = rim[:-1], rim[1:]; F = np.vstack([f, f[:, ::-1] + N0, np.stack([c, a, a + N0, c + N0], 1)]); uv = T[F]; uv[len(f) * 2:, 2:] = uv[len(f) * 2:, 1::-1]; C = np.zeros((len(P), 4)); C[:, 3] = .5; C[:, 2] = .25; b.add(A(o, float) + P @ np.asarray(M, float).T, F, uv, C, CLAM); return A(o, float) + np.vstack(V[0]) @ np.asarray(M, float).T
def clam_large_mesh(seed, pair=True):
    """Large old clam, 24 cm wide, with seven broad ribs: one half lies on its back, the other leans on it. Barnacles on the outside."""
    b = PBuf(); W = .118; g = np.random.default_rng(seed)
    if pair: heavy_valve(b, rot("z", .15) @ rot("x", math.pi), (-.050, 0, .070), W, seed); S_ = heavy_valve(b, rot("z", 2.35) @ rot("y", math.radians(-52)), (.092, -.020, .010), W * .99, seed + 1)
    else: S_ = heavy_valve(b, rot("y", math.radians(6)), (-.050, 0, .006), W, seed)
    lo = min(v[:, 2].min() for v in b.V); G = S_.reshape(21, 85, 3); nn = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); nn = nn / np.maximum(np.linalg.norm(nn, axis=2), 1e-9)[..., None]; done = []
    for _ in range(60):
        i, j = g.integers(7, 17), g.integers(12, 73); r = g.uniform(.0026, .0062); p = G[i, j]
        if len(done) < 11 and p[2] > lo + .02 and all(np.linalg.norm(p - q) > r + s_ + .001 for q, s_ in done): barnacle(b, p, nn[i, j], r, key_seed(seed, i, j)); done.append((p, r))
    return dict(buf=b.xform(t=(0, 0, -lo - .002)))
def anemone(b, c, r, h, seed, open_=1, M=None, rings_=((16, .92, 1.15, .30), (14, .74, 1.05, .75), (10, .56, .85, 1.12)), seg=32, fat=1., tw=7):
    """One anemone on the foot point c, standing along the third column of M. rings_ = rows of feelers: number, place on the disc, length, rise."""
    q = PBuf(); g = np.random.default_rng(seed); R = Rooms(ANEM, col=(0, 0, .5, 1), feel=(.5, 0, .25, 1), disc=(.75, 0, .25, 1)); ph = g.uniform(0, 6)
    def turn(prof, room, wob=.04):
        P = A(prof, float); n = len(P); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L = L / L[-1]; a = np.arange(seg + 1) * 2 * np.pi / seg; f = 1 + wob * np.sin(3 * a + ph) + .035 * np.sin(12 * a) * (room == "col"); V = np.vstack([np.stack([r_ * f * np.cos(a), r_ * f * np.sin(a), np.full(seg + 1, z)], 1) for r_, z in P]); i = np.arange(n * (seg + 1)).reshape(n, seg + 1); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); U = np.vstack([R.cell(room, np.clip(a / (2 * np.pi), .01, .99), np.full(seg + 1, .01 + .98 * l)) for l in L]); C = np.zeros((len(V), 4)); C[:, 3] = g.uniform(.3, .7); C[:, 0] = .25; q.add(V, F, U[F], C, ANEM)
    if not open_: turn([(r * 1.25, -.10 * h), (r * 1.18, .06 * h), (r * 1.08, h * .25), (r * 1.12, h * .55), (r * .90, h * .88), (r * .45, h * 1.05), (r * .20, h * 1.0), (.0002, h * .92)], "col"); [twig(q, R, "feel", path(1, [(r * .12 * math.cos(a), r * .12 * math.sin(a), h * .86), (r * .30 * math.cos(a), r * .30 * math.sin(a), h * 1.10 + r * .15)], 0, 5), (r * .07, r * .05, r * .02), 5) for a in np.arange(9) * 2 * math.pi / 9]
    else:
        turn([(r * 1.24, -.10 * h), (r * 1.18, .02 * h), (r * .98, h * .12), (r * .86, h * .35), (r * .88, h * .65), (r * 1.02, h * .88), (r * 1.06, h * .97), (r * 1.00, h)], "col"); turn([(r * 1.00, h), (r * .75, h * 1.03), (r * .45, h * .99), (r * .22, h * 1.05), (r * .10, h * 1.02), (.0002, h * .90)], "disc")
        for ring, (n, rr, L, el) in enumerate(rings_):
            for k in range(n): a = (k + .5 * (ring % 2)) * 2 * math.pi / n + g.normal(0, .05); d = A([math.cos(a), math.sin(a), 0]); o = A([0, 0, h * .985 - .06 * r]) + d * r * rr; l = r * L * g.uniform(.82, 1.18); e = el + g.normal(0, .10); q1 = o + (d * math.cos(e) + Z * math.sin(e)) * l * .55; t = q1 + (d * math.cos(e - .75) + Z * math.sin(e - .75)) * l * .50 + np.cross(Z, d) * g.normal(0, .20) * l; twig(q, R, "feel", path(key_seed(seed, ring, k), [o - Z * .05 * r, q1, t], 0, 9 if tw > 5 else 6), A((r * .098, r * .088, r * .066, r * .036)) * fat, tw)
    b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))
def domeuv(q):
    """One unbroken picture over a small stone, spread from its top: the box projection of the kit shows its borders on stones of this size."""
    for V, F, U in zip(q.V, q.F, q.U):
        lo, hi = V.min(0), V.max(0); d = V - (lo + hi) / 2; d[:, 2] = V[:, 2] - lo[2]; r = np.linalg.norm(d, axis=1); h = np.hypot(d[:, 0], d[:, 1]); t = np.arctan2(h, d[:, 2]); uv = d[:, :2] / np.maximum(h, 1e-9)[:, None] * (t * r.mean())[:, None] / core.TILE_M[STONE] + .37; U[:] = uv[np.where(F < 0, F[:, :1], F)]
    return q
def rock_with(b, pos, radii, seed, n_sub=5, amp=.16):
    """Rock and a function that finds its surface above (x, y): point and normal."""
    q = PBuf(); blob(q, pos, radii, STONE, seed, n_sub, amp=amp, flat_bottom=-radii[2] * .55, spin=False, moss=.35, wet=.35); q.xform(t=(0, 0, -max(float(A(q.arrays()[0])[:, 2].min()), 0.))); domeuv(q); V, F, _, _, _ = q.arrays(); T = V[F[:, :3]]; b.merge(q); nm = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    def top(x, y):
        a, u, v = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; d = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]; d = np.where(np.abs(d) < 1e-14, 1e-14, d); w = A([x, y]) - a[:, :2]; s = (w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0]) / d; t = (u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0]) / d; k = np.where((s >= 0) & (t >= 0) & (s + t <= 1))[0]
        if not len(k): return None
        z = a[k, 2] + s[k] * u[k, 2] + t[k] * v[k, 2]; j = k[np.argmax(z)]; return A([x, y, z.max()]), nrm(nm[j][None])[0] * (1 if nm[j][2] > 0 else -1)
    return top
def standing(n): n = unit(n * .55 + Z * .45); x = unit(np.cross(Y, n)); return np.stack([x, np.cross(n, x), n], 1)
def anemones_small_mesh(seed):
    """Young anemones, 6 to 15 mm wide, thirteen of them settled on a tide stone; some are shut."""
    b = PBuf(); top = rock_with(b, (0, 0, .018), (.060, .046, .030), seed); g = np.random.default_rng(seed); P = []; i = 0; k = 0
    while i < 13 and k < 4000:
        k += 1; r = g.uniform(.0030, .0074); a, q = g.uniform(0, 2 * math.pi), math.sqrt(g.random()); h = top(.050 * q * math.cos(a), .036 * q * math.sin(a))
        if h is None or h[1][2] < .45 or any(np.linalg.norm(h[0] - p) < (r + s_) * 1.75 for p, s_ in P): continue
        P.append((h[0], r)); op = g.random() > .28; anemone(b, h[0] - h[1] * r * .10, r, r * g.uniform(1.2, 1.7) * (1 if op else .8), key_seed(seed, i), op, standing(h[1]), ((12, .90, 1.25, .35), (9, .66, 1.0, .95)), 18, 1.25, 5); i += 1
    return dict(buf=b)
def anemone_large_mesh(seed):
    """One old anemone, 22 cm across, with four rows of thick feelers on a boulder; a shut one and two small ones at its foot."""
    b = PBuf(); top = rock_with(b, (0, 0, .040), (.150, .120, .062), seed, 5, .14); p, n = top(.010, .004); anemone(b, p - n * .006, .056, .082, seed, 1, standing(n), ((26, .95, 1.10, .10), (24, .82, 1.15, .48), (20, .66, 1.05, .86), (14, .50, .85, 1.18)), 44, .92, 8)
    for i, (x, y, r, h, op) in enumerate(((-.098, -.036, .026, .032, 0), (.100, -.052, .017, .026, 1), (-.052, .080, .013, .019, 1), (.112, .040, .011, .014, 0))):
        q = top(x, y)
        if q is not None: anemone(b, q[0] - q[1] * r * .12, r, h, key_seed(seed, i), op, standing(q[1]), seg=24, tw=6)
    return dict(buf=b)
