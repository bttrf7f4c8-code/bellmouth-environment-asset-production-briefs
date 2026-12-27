"""Goats and pack animals of Batch_068: in shelter (ORRA-1935, 1936), by the water (ORRA-2435, 2436), other rest poses (ORRA-2935, 2936)."""
from beasts_herd import *
from beasts_herd import _gM, _pM
from rest_beasts import patch, soaked, C_
import rest_ground as rg

FOLD_F = np.stack([-Z, Y, X], 1).astype(float)                    # foot folded back under the foreleg: sole to the back
FLAT_H = np.stack([Z, Y, -X], 1).astype(float)                    # foot lying on the ground, sole to the front
def foot(M, a=0.): return rot("y", a) @ M
_hd = lambda Q: (Q - A(G0["O"])) @ _gM
def horns(b, H, seed, size=1., broken=0):
    """Two ringed horns; broken = side (+1 left, -1 right) on which only a stump is left."""
    for e in (-1, 1):
        P = [H(-.033, e * .024, .038), H(-.060, e * .035, .108), H(-.112, e * .060, .166), H(-.176, e * .092, .182), H(-.232, e * .128, .162)]
        if e == broken: Q = A(path(1, P, 0, 24)); Q = Q[:9]; horn(b, [Q[0], Q[3], Q[6], Q[8] + H.dir(.002, 0, .004)], (.0200 * size, .0150 * size), seed + e, 14, .0010, 9); tip = Q[8] + H.dir(.002, 0, .004); d = unit(Q[8] - Q[6]); [rod(b, tip - d * .008 + H.dir(*o) * size, tip + d * l + H.dir(*o) * size * .8, .0042 * size, HORN, seed + i, 5, grime=.6) for i, (o, l) in enumerate([((.005, .004, 0), .007), ((-.006, .003, 0), .003), ((0, -.007, 0), .010), ((.002, 0, 0), .005)])]
        else: horn(b, P, (.0200 * size, .0036 * size), seed + e, 14, .0011, 27)
def goatfur(b, B, seed, H, kind="amber", skirt=5600, L=.040, beard=1., wet=False):
    m = B.o["m"]; k = H.k; eyes(b, B, kind, seed); w = .010
    locks(b, B, B.mat, seed + 1, skirt, m.place(lambda Q: L * (.85 + 1.05 * sstep(.62, .50, Q[:, 2]))), w, .15, B.flow, m.place(lambda Q: ((Q[:, 2] > .40) & (Q[:, 0] < .52)) * (.35 + sstep(.66, .52, Q[:, 2]))), mid=True, sag=.22)
    locks(b, B, B.mat, seed + 2, 440, .058, .010, .38, m.flow(lambda P, N: BACK * .8 + A([0, 0, .5]) + 0 * P), m.place(lambda Q: near(Q, (.08, 0, .78), (.45, .035, .06), .3) + 1.5 * near(Q, (.42, 0, .64), (.16, .030, .10), .3)), mid=True, sag=.10, nw=.6)
    locks(b, B, B.mat, seed + 3, 280, .085 * beard, .0062, .10, lambda P, N: DOWN - H.dir(.30, 0, 0) * A([1, 1, 0]) + 0 * P, m.place(lambda Q: near(_hd(Q), (.070, 0, -.058), (.038, .020, .014), .3)), mid=True, sag=.05, nw=.2, free=1.); locks(b, B, B.mat, seed + 4, 170, .050, .009, .25, m.flow(lambda P, N: BACK * .5 + DOWN + 0 * P), m.place(lambda Q: near(Q, (-.49, 0, .675), (.05, .04, .05), .2)), mid=True, sag=.1, nw=.4)

LIE_H = Head((.462, .026, .592), aim(30, 16), 1., O0=G0["O"], M0=_gM)
LIEG = dict(k=1., trunk=[(-.310, 0, .152), (-.110, 0, .172), (.105, 0, .180), (.265, 0, .188)], tr=[.120, .134, .140, .118], balls=[((-.030, 0, .122), (.255, .156, .115), None), ((.250, 0, .150), (.104, .098, .124), None), ((-.312, 0, .156), (.122, .130, .124), None), ((.215, 0, .296), (.100, .040, .040), None), ((-.345, 0, .252), (.070, .045, .030), None)], neck=[(.290, 0, .222), (.372, .008, .340), (.420, .016, .450), (.440, .022, .536)], nr=[.104, .083, .066, .057],
            fore=[(.230, .080, .150), (.140, .104, .078), (.340, .092, .044), (.205, .072, .034), (.150, .068, .030)], fr=[.072, .042, .0185, .0162, .0200], hoofM={("fore", 1): FOLD_F, ("fore", -1): FOLD_F, ("hind", 1): foot(FLAT_H, .10), ("hind", -1): foot(FLAT_H, .10)},
            hind=[(-.330, .082, .160), (-.175, .150, .122), (-.385, .150, .044), (-.232, .166, .032), (-.166, .168, .026)], hind_r=[(-.330, .082, .160), (-.160, .148, .118), (-.360, .144, .044), (-.210, .150, .032), (-.144, .150, .026)], hr=[.106, .064, .0195, .0162, .0200], hoof=(.0205, .052), tail=[(-.428, 0, .205), (-.462, .004, .186), (-.482, .010, .140)], tlr=[.021, .022, .010])
def lids(s, op): [E.update(op=op) for E in s.eyes]
def repaint(paint, seed=0, dark=0., spots=0., warm=(1, 1, 1)):
    """Small differences between animals of one herd: darker saddle, patches, tone; the rest of the coat stays that of the species."""
    def extra(P, N, Q, c, h, r, st, cl):
        n1 = fbm3(P * 5, 60 + seed, 3); hd = sstep(1.12, .78, np.linalg.norm(_hd(Q) / A([.26, .16, .14]), axis=1)); c = c * lerp(A([1., 1, 1]) + 0 * c, A(warm, float) + 0 * c, 1 - hd); c = over(c, (.165, .145, .135), dark * sstep(.50, .66, Q[:, 2] + .08 * n1) * (1 - hd)); return over(c, (.70, .665, .60), spots * sstep(.10, .22, n1) * (1 - hd) * (Q[:, 2] > .36)), h, r
    return extra
@animal("GoatLying", .0105, px=2048, split=True)
def goat_lying(): s, m = goat_body(LIEG, LIE_H); lids(s, .55); _, paint, flow, _ = goat.raw(); return s, m.paint(paint, repaint(paint, 1, .55)), m.flow(flow), dict(m=m, L=16)
def goat_lying_mesh(seed):
    """Goat lying down with folded legs, head up, eyes half shut, chewing."""
    B = goat_lying(); b = PBuf(); B.add(b, B.mat, seed); horns(b, LIE_H, seed); goatfur(b, B, seed, LIE_H); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.44, .40, -.19, .19, 0, .33), box_hull(.30, .64, -.10, .16, .20, .80)])

Rup = rot("y", math.radians(-28)); UP_H = Head((.462, -.006, 1.284), aim(14, -24), 1., O0=G0["O"], M0=_gM); CL, CR = .300, .372          # heights of the two ledges
CLIMB = dict(k=1., trunk=[(-.300, 0, .592), (-.112, 0, .688), (.082, 0, .802), (.226, 0, .888)], tr=[.118, .130, .138, .118], balls=[((-.030, 0, .678), (.245, .118, .125), Rup), ((.222, 0, .806), (.102, .092, .125), Rup), ((-.305, 0, .588), (.115, .108, .125), None), ((.160, 0, .984), (.100, .040, .040), Rup), ((-.350, 0, .690), (.070, .045, .032), None)], neck=[(.246, 0, .908), (.332, 0, 1.020), (.398, -.002, 1.130), (.436, -.004, 1.222)], nr=[.105, .083, .065, .057],
             fore=[(.220, .078, .800), (.198, .086, .652), (.262, .080, CL + .200), (.262, .078, CL + .078), (.278, .078, CL)], fore_r=[(.220, .078, .800), (.250, .086, .668), (.352, .080, CR + .196), (.372, .078, CR + .078), (.388, .078, CR)], fr=[.070, .040, .0180, .0160, .0200],
             hind=[(-.318, .072, .548), (-.236, .092, .408), (-.392, .084, .285), (-.412, .082, .078), (-.398, .082, 0)], hind_r=[(-.318, .072, .548), (-.256, .092, .404), (-.440, .084, .290), (-.486, .082, .080), (-.472, .082, 0)], hr=[.105, .060, .0190, .0160, .0200], hoof=(.0205, .052), tail=[(-.402, 0, .668), (-.444, 0, .690), (-.478, 0, .668)], tlr=[.020, .022, .010])
@animal("GoatClimb", .0105, px=2048, split=True)
def goat_climb(): s, m = goat_body(CLIMB, UP_H); _, paint, flow, _ = goat.raw(); return s, m.paint(paint, repaint(paint, 2, 0., .8, (1.03, .97, .90))), m.flow(flow), dict(m=m, L=16)
def goat_climb_mesh(seed, rock_=True):
    """Goat with its forefeet on a tide-worn ledge, looking out to one side."""
    B = goat_climb(); b = PBuf(); B.add(b, B.mat, seed); horns(b, UP_H, seed, 1.05); goatfur(b, B, seed, UP_H); hu = [box_hull(-.50, .10, -.15, .15, 0, .85), box_hull(.05, .40, -.14, .14, .30, 1.05), box_hull(.33, .64, -.16, .10, 1.0, 1.50)]
    if rock_:
        c = rg.crag(seed, [((.300, .085, .090), (.225, .260, .214), .03), ((.450, -.120, .130), (.250, .275, .246), .03), ((.640, .160, .060), (.180, .200, .150), .04)], [((.262, .080, CL + .005), .16, .012), ((.392, -.078, CR + .005), .17, .012)], .020, moss=.35, wet=.15); b.merge(c); V = c.arrays()[0]; hu += [[tuple(p) for p in V[::37] if p[1] > -.02 and p[0] < .60], [tuple(p) for p in V[::37] if p[1] <= .02 and p[0] < .75]]
    return dict(buf=b, joints=B.sc.joints, hulls=hu)

KNEEL_H = Head((.502, -.012, .148), aim(52, -10), 1., O0=G0["O"], M0=_gM); Rk = rot("y", math.radians(24))
KNEEL = dict(k=1., trunk=[(-.330, 0, .628), (-.122, 0, .558), (.085, 0, .456), (.232, 0, .386)], tr=[.118, .130, .138, .118], balls=[((-.030, 0, .468), (.245, .118, .122), Rk), ((.216, 0, .318), (.100, .092, .118), Rk), ((-.330, 0, .612), (.115, .108, .125), None), ((.228, 0, .492), (.100, .040, .040), Rk), ((-.362, 0, .714), (.070, .045, .030), None)], neck=[(.256, 0, .382), (.350, -.002, .318), (.430, -.006, .242), (.478, -.010, .182)], nr=[.103, .082, .064, .056],
             fore=[(.212, .078, .322), (.158, .090, .200), (.280, .082, .034), (.158, .076, .030), (.104, .074, .032)], fore_r=[(.212, .078, .322), (.180, .090, .196), (.318, .080, .034), (.196, .074, .030), (.142, .072, .032)], fr=[.070, .040, .0190, .0162, .0200], hoofM={("fore", 1): FOLD_F, ("fore", -1): FOLD_F},
             hind=[(-.350, .072, .580), (-.280, .092, .424), (-.408, .082, .285), (-.396, .080, .075), (-.382, .080, 0)], hind_r=[(-.350, .072, .580), (-.262, .092, .430), (-.366, .082, .280), (-.322, .080, .075), (-.308, .080, 0)], hr=[.105, .060, .0190, .0160, .0200], hoof=(.0205, .052), tail=[(-.440, 0, .678), (-.482, .004, .676), (-.514, .014, .640)], tlr=[.020, .022, .010])
@animal("GoatKneel", .0105, px=2048, split=True)
def goat_kneel(): s, m = goat_body(KNEEL, KNEEL_H); _, paint, flow, _ = goat.raw(); return s, m.paint(paint, repaint(paint, 3, .25, 0., (.90, .86, .82))), m.flow(flow), dict(m=m, L=16)
def goat_kneel_mesh(seed):
    """Goat grazing on its knees, one horn broken off."""
    B = goat_kneel(); b = PBuf(); B.add(b, B.mat, seed); horns(b, KNEEL_H, seed, 1.08, broken=-1); goatfur(b, B, seed, KNEEL_H, beard=.8); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.50, -.05, -.15, .15, 0, .76), box_hull(-.05, .34, -.15, .15, 0, .60), box_hull(.34, .66, -.13, .11, 0, .36)])

# =====================================================================================
# PACK ANIMAL
# =====================================================================================
_ph = lambda Q: (Q - A(P0["O"])) @ _pM
def packfur(b, B, seed, H, L=.062, wind=None, body=4600, sag=.25, size=1., wetz=None):
    """Long coat, mane, forelock, feathered feet, tail tuft and beard. wind = direction in which the loose hair is blown."""
    m = B.o["m"]; k = size; eyes(b, B, "brown", seed); dn = lambda q: m.flow(lambda P, N: BACK * q + DOWN + 0 * P); fl = B.flow; W = None if wind is None else A(wind, float); bl = (lambda f, a: f) if W is None else (lambda f, a: lambda P, N: nrm(f(P, N)) * (1 - a) + W * a)
    for e in (-1, 1): horn(b, [H(-.045, e * .052, .095), H(-.054, e * .112, .142), H(-.028, e * .180, .156), H(.030, e * .212, .126)], (.0275 * k, .0072 * k), seed + e, nr=13, rib=.0016)
    locks(b, B, B.mat, seed + 1, body, m.place(lambda Q: L * (1 + .92 * sstep(.95, .78, Q[:, 2]))), .0172, .15 if W is None else .24, bl(fl, .62), m.place(lambda Q: ((Q[:, 2] > .62) & (Q[:, 0] < .80)) * (.4 + sstep(1.02, .80, Q[:, 2]))), mid=True, sag=sag)
    locks(b, B, B.mat, seed + 2, 920, .138, .0165, .55, bl(m.flow(lambda P, N: BACK * .55 + N * A([0, 1.6, 0]) + A([0, .9, 0]) * np.sign(P[:, 1:2]) + DOWN * .3), .55), m.place(lambda Q: near(Q, (.62, 0, 1.36), (.34, .055, .22), .3) * (Q[:, 2] > 1.2) * (Q[:, 0] < .92)), mid=True, sag=.14, nw=.6); locks(b, B, B.mat, seed + 3, 200, .115, .016, .40, bl(lambda P, N: H.dir(1., 0, .1) + 0 * P, .3), m.place(lambda Q: near(_ph(Q), (-.055, 0, .115), (.050, .055, .035), .3)), mid=True, sag=.12, nw=.6)
    locks(b, B, B.mat, seed + 4, 560, .085, .013, .20, bl(dn(.1), .4), m.place(lambda Q: ((Q[:, 2] > .125) & (Q[:, 2] < .27) & (Q[:, 0] < .6)) * 1.), mid=True, sag=.1); locks(b, B, B.mat, seed + 5, 270, .17, .018, .10, bl(dn(.12), .35), m.place(lambda Q: (arclen(Q, P0["tail"])[0] > .20) * (Q[:, 0] < -.80) * 1.), mid=True, sag=.05); locks(b, B, B.mat, seed + 6, 200, .115, .015, .08, bl(lambda P, N: DOWN + 0 * P, .35), m.place(lambda Q: near(_ph(Q), (.06, 0, -.105), (.10, .035, .025), .3)), mid=True, sag=.05, nw=.2, free=1.)

WIND_H = Head((.905, .010, .806), aim(66, 5), 1., O0=P0["O"], M0=_pM)
WINDP = dict(k=1., trunk=[(-.535, 0, .962), (-.190, 0, 1.012), (.150, 0, 1.012), (.420, 0, .972)], tr=[.222, .245, .260, .225], balls=[((-.030, 0, .890), (.415, .222, .225), None), ((.325, 0, 1.200), (.180, .080, .085), None), ((.405, 0, .850), (.165, .160, .195), None), ((-.550, 0, .950), (.190, .195, .215), None)], neck=[(.440, 0, .984), (.640, .003, .962), (.826, .008, .880)], nr=[.205, .165, .135],
             fore=[(.395, .130, .850), (.352, .146, .636), (.398, .118, .385), (.378, .102, .120), (.400, .102, 0)], fore_r=[(.395, .130, .850), (.340, .146, .636), (.366, .118, .385), (.330, .104, .120), (.352, .104, 0)], fr=[.128, .084, .0500, .0430, .056], hind=[(-.545, .122, .900), (-.430, .150, .680), (-.600, .120, .462), (-.545, .106, .120), (-.520, .106, 0)], hind_r=[(-.545, .122, .900), (-.420, .150, .684), (-.572, .120, .462), (-.496, .108, .120), (-.471, .108, 0)], hr=[.180, .110, .0530, .0440, .056], hoof=(.058, .100), tail=[(-.735, 0, 1.050), (-.790, 0, .940), (-.764, .006, .760), (-.700, .012, .560)], tlr=[.040, .030, .024, .030])
@animal("PackWind", .0170, px=2048, split=True)
def pack_wind(): s, m = pack_body(WINDP, WIND_H); lids(s, .55); _, paint, flow, _ = packbeast.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m, L=14)
def pack_wind_mesh(seed):
    """Pack animal standing with its tail to the wind: head low, feet close together, the long hair blown forward."""
    B = pack_wind(); b = PBuf(); B.add(b, B.mat, seed); packfur(b, B, seed, WIND_H, .070, (1., .10, -.12), 5400, .16); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.78, .52, -.28, .28, .62, 1.30), box_hull(-.68, -.38, -.19, .19, 0, .70), box_hull(.26, .50, -.19, .19, 0, .70), box_hull(.48, 1.10, -.17, .19, .48, 1.16)])

DEEP = .30                                                             # the feet stand this far under the water line
WADE_H = Head((.790, -.012, .596), aim(55, -8), 1., O0=P0["O"], M0=_pM)
WADE = dict(k=1., trunk=[(-.560, 0, 1.000), (-.200, 0, 1.002), (.150, 0, .990), (.440, 0, .962)], tr=[.222, .245, .260, .225], balls=[((-.030, 0, .885), (.420, .222, .225), None), ((.350, 0, 1.188), (.190, .080, .085), rot("y", .12)), ((.420, 0, .845), (.168, .164, .198), None), ((-.580, 0, .990), (.190, .195, .215), None)], neck=[(.458, 0, .955), (.612, -.004, .820), (.728, -.008, .672)], nr=[.200, .160, .132],
            fore=[(.415, .134, .840), (.400, .156, .620), (.490, .158, .380), (.520, .160, .120), (.543, .160, 0)], fore_r=[(.415, .134, .840), (.372, .156, .620), (.412, .152, .385), (.402, .150, .120), (.425, .150, 0)], fr=[.128, .084, .0500, .0430, .056], hind=[(-.570, .125, .920), (-.470, .155, .690), (-.660, .142, .465), (-.622, .138, .120), (-.596, .138, 0)], hind_r=[(-.570, .125, .920), (-.500, .155, .685), (-.720, .144, .470), (-.724, .140, .122), (-.698, .140, 0)], hr=[.180, .110, .0530, .0440, .056], hoof=(.058, .100), tail=[(-.760, 0, 1.080), (-.836, .010, .985), (-.862, .030, .800), (-.850, .050, .590)], tlr=[.040, .030, .024, .030])
@animal("PackWade", .0170, px=2048, split=True)
def pack_wade():
    s, m = pack_body(WADE, WADE_H); _, paint, flow, _ = packbeast.raw()
    def extra(P, N, Q, c, h, r, st, cl): w = sstep(DEEP + .16, DEEP + .06, P[:, 2] + .05 * fbm3(P * 9, 33, 2)) * (P[:, 0] < .66); c = c * (1 - .50 * w)[:, None]; K = _ph(Q); g = near(K, (.30, 0, -.03), (.07, .08, .07), .4); return c * (1 - .30 * g)[:, None], h * (1 - .5 * w), r * (1 - .5 * w) - .20 * g
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=14)
def pack_wade_mesh(seed):
    """Pack animal wading in to drink: the water reaches over its knees, the mouth is at the water line."""
    B = pack_wade(); b = PBuf(); B.add(b, B.mat, seed); packfur(b, B, seed, WADE_H); return dict(buf=b.xform(t=(0, 0, -DEEP)), joints={k: (p[0], p[1], round(p[2] - DEEP, 4)) for k, p in B.sc.joints.items()}, hulls=[box_hull(-.80, .56, -.28, .28, .32, 1.00), box_hull(-.76, -.52, -.21, .21, -DEEP, .40), box_hull(.34, .62, -.22, .22, -DEEP, .40), box_hull(.54, 1.06, -.18, .16, 0, .72)])

BACK_H = Head((.560, .372, .420), aim(16, 168, -6), 1., O0=P0["O"], M0=_pM)
LIEP = dict(k=1., trunk=[(-.545, -.030, .236), (-.195, -.012, .262), (.150, 0, .276), (.435, 0, .296)], tr=[.226, .250, .264, .228], balls=[((-.040, -.010, .196), (.440, .290, .196), None), ((.335, 0, .492), (.185, .080, .080), None), ((.410, 0, .236), (.172, .176, .206), None), ((-.560, -.030, .236), (.196, .220, .216), None)], neck=[(.470, .020, .345), (.655, .130, .440), (.640, .300, .446)], nr=[.202, .160, .132],
            fore=[(.400, .150, .250), (.262, .196, .130), (.575, .190, .080), (.340, .140, .062), (.250, .134, .058)], fore_r=[(.400, .150, .250), (.392, .190, .120), (.700, .178, .072), (.948, .168, .056), (1.040, .166, .052)], fr=[.130, .086, .0505, .0432, .056], hoofM={("fore", 1): FOLD_F, ("fore", -1): foot(FLAT_H, .06), ("hind", 1): foot(FLAT_H, .06), ("hind", -1): foot(FLAT_H, .06)},
            hind=[(-.555, .130, .250), (-.300, .262, .196), (-.625, .270, .078), (-.352, .306, .058), (-.250, .308, .052)], hind_r=[(-.555, .150, .220), (-.330, .220, .120), (-.600, .180, .070), (-.330, .150, .058), (-.230, .140, .052)], hr=[.182, .112, .0535, .0442, .056], hoof=(.058, .100), tail=[(-.742, -.030, .312), (-.842, -.060, .200), (-.912, -.140, .062), (-.930, -.330, .046)], tlr=[.040, .030, .024, .030])
@animal("PackLying", .0170, px=2048, split=True)
def pack_lying(): s, m = pack_body(LIEP, BACK_H); lids(s, .10); _, paint, flow, _ = packbeast.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m, L=14)
def pack_lying_mesh(seed):
    """Pack animal asleep on the ground: head laid back along the left flank, one foreleg stretched out in front."""
    B = pack_lying(); b = PBuf(); B.add(b, B.mat, seed); packfur(b, B, seed, BACK_H, .058, sag=.12); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.80, .66, -.30, .30, 0, .56), box_hull(.20, .80, .20, .52, .20, .62), box_hull(.60, 1.08, -.24, -.09, 0, .16)])

ROWS = [(1935, "Goat_LyingDown", goat_lying_mesh, dict(zm=.38, lens=62, up=.24, az=-48, fill=1.0, close=dict(at=(.42, .02, .56), dist=.92, pitch=6, az=-34), pivot="under the middle of the body at ground level, looking along +X", notes="Goat lying down with folded legs, head up, eyes half shut."), {}),
        (2435, "Goat_ForefeetOnLedge", goat_climb_mesh, dict(zm=.72, lens=58, up=.20, az=-58, fill=.98, close=dict(at=(.42, -.01, 1.20), dist=1.05, pitch=2, az=-50), pivot="under the body at the height of the hind feet, looking along +X", notes="Goat with its forefeet on a tide-worn ledge, 0.30 and 0.37 m up, looking out to one side."), {}),
        (2435, "Goat_ForefeetUp_Alone", goat_climb_mesh, dict(zm=.72, lens=58, up=.20, az=-58, fill=.98, close=dict(at=(.20, 0, .75), dist=1.35, pitch=4, az=-62), pivot="under the body at the height of the hind feet, looking along +X", notes="The same goat without the ledge: put the forefeet on something 0.30 m (left) and 0.37 m (right) high, 0.28 and 0.39 m in front of the pivot."), dict(C_, kw=dict(rock_=False))),
        (2935, "Goat_GrazingOnKnees", goat_kneel_mesh, dict(zm=.32, lens=60, up=.24, az=-56, fill=1.0, close=dict(at=(.46, -.01, .18), dist=.95, pitch=10, az=-66), notes="Goat grazing on its knees, the right horn broken off."), {}),
        (1936, "PackAnimal_TailToTheWind", pack_wind_mesh, dict(zm=.66, fill=1.0, up=.40, az=-60, close=dict(at=(.82, 0, .84), dist=1.45, pitch=4, az=-62), notes="Pack animal standing with its tail to the wind: head low, feet close together, long hair blown forward."), {}),
        (2436, "PackAnimal_WadingToDrink", pack_wade_mesh, dict(zm=.36, fill=1.0, up=.42, az=-60, ground=False, close=dict(at=(.80, -.01, .28), dist=1.35, pitch=8, az=-58), pivot="under the body at the WATER LINE; the feet stand 0.30 m deeper", notes="Pack animal drinking; mouth at the water line z = 0, the feet 0.30 m below it, legs wet."), {}),
        (2936, "PackAnimal_AsleepHeadBack", pack_lying_mesh, dict(zm=.24, fill=1.0, up=.55, az=52, close=dict(at=(.42, .40, .40), dist=1.35, pitch=16, az=70), pivot="under the middle of the body at ground level, looking along +X", notes="Pack animal asleep on the ground: head laid back along the left flank, right foreleg stretched out."), {})]
