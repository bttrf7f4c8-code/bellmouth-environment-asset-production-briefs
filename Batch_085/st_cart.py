"""Dark melon cart of the street picture: heavy plank box with corner posts, oak-dark spoked wheels and a bent push hoop, burlap thrown over the end."""
from orra_vehicle import *
from orra_vehicle import spoked_wheel
from orra_cargo import JUTE
from orra_core import noise3, key_seed, box_hull, tube, sstep
from orra_fittings import res
from orra_props import rod, bolt, nails
from ak_shop import skin
import orra_core as core
from kit_tint import tint_instance
from np_deckgear import TM
from orra_fittings import IK
CAT = "Vehicles and travel"
OLDK = tint_instance("M_BM_TimberWeathered", "OldDark", (.40, .315, .265)); core.TILE_M.setdefault(OLDK, core.TILE_M["M_BM_TimberWeathered"])
R, HX, ZF, ZR, YA, WY = .45, .80, .575, .945, .560, .418                                    # wheel radius, half length, floor and rim height, wheel and side planes
def cart(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); K = TM
    for e in (-1, 1):                                                                        # bearers run out as the arms of the push hoop
        P = path(s("sh", e), [(-.84, e * .350, .520), (0, e * .350, .520), (.78, e * .350, .522), (1.06, e * .350, .575), (1.20, e * .350, .700), (1.235, e * .350, .860), (1.215, e * .335, .985)], 0, 34); sweep(b, P, np.repeat(Y[None], 34, 0), nrm_rows(np.cross(np.gradient(P, axis=0), Y)), .056 - .012 * np.linspace(0, 1, 34), .066 - .024 * np.linspace(0, 1, 34), OLDK, s("shaft", e), 10, 5., .55)
    h = path(s("ho"), [(1.215, -.335, .955), (1.205, -.325, 1.005), (1.19, -.27, 1.035), (1.185, 0, 1.040), (1.19, .27, 1.035), (1.205, .325, 1.005), (1.215, .335, .955)], 0, 40); tube(b, h, .0185, IRON, 12, s("hoop"), grime=.55); tube(b, [(1.187, -.17, 1.0385), (1.185, 0, 1.040), (1.187, .17, 1.0385)], .0250, OLDK, 14, s("grip"), grime=.7)
    for x in (-.72, .10, .72): beam(b, (x, -.41, .497), (x, .41, .497), .055, .040, OLDK, s("x", x), **K)
    beam(b, (0, -.42, .462), (0, .42, .462), .088, .068, OLDK, s("ax"), **K); rod(b, (0, -YA - .12, R), (0, YA + .12, R), .017, IRON, seed, 14, grime=.8); [spoked_wheel(b, (0, e * YA, R), R, s("w", e), 10, .054, OLDK, .070, .080, .20, Y * e, .018, .032) for e in (-1, 1)]; [rod(b, (0, e * (YA + .110), R - .030), (0, e * (YA + .110), R + .034), .0045, IRON, seed, 8) for e in (-1, 1)]
    slats(b, (-HX, -.395, ZF - .012), (HX, -.395, ZF - .012), Y, 6, .1275, .024, s("fl"), OLDK, .0050)
    H = [(ZF + .002, .117), (ZF + .124, .121), (ZF + .250, .120)]                             # three planks a side, gaps open, one split
    for e in (-1, 1):
        for k, (z0, hh) in enumerate(H): dz = g.uniform(-.003, .003); beam(b, (-HX - g.uniform(.0, .012), e * WY, z0 + hh / 2 + dz), (HX + g.uniform(.0, .012), e * WY, z0 + hh / 2 + dz + g.uniform(-.004, .004)), .025, hh - g.uniform(.002, .008), OLDK, s("sb", e, k), **{**K, "chips": .012, "amp": .003})
        for x in (-.765, -.26, .26, .765): beam(b, (x, e * (WY - .034), ZF - .06), (x, e * (WY - .034), ZR + (.040 if abs(x) > .7 else -.004)), .046, .052, OLDK, s("st", e, x), up=X, **K); [bolt(b, (x, e * (WY + .0125), z), Y * e, .0085, s("bo", x, z)) for z in (ZF + .06, ZF + .185, ZF + .31)]
        for x in (-.765, .765): f = e * (WY + .0145); block(b, (.052, .004, .345), (x, f, ZF + .185), mat=IRON, seed=s("ir", e, x), r=.001, step=.06, amp=.0008)                     # corner irons
    for e in (-1, 1):
        x = e * (HX - .016); [beam(b, (x, -WY + .016, z0 + hh / 2), (x, WY - .016, z0 + hh / 2), .024, hh - .004, OLDK, s("eb", e, k), **K) for k, (z0, hh) in enumerate(H[:3 if e < 0 else 2])]; [beam(b, (x - e * .0225, y, ZF), (x - e * .0225, y, ZF + (.355 if e < 0 else .235)), .020, .058, OLDK, s("ec", e, y), up=Y, **K) for y in (-.22, .22)]
    for e in (-1, 1): beam(b, (.62, e * .30, .50), (.665, e * .30, .012), .044, .050, OLDK, s("leg", e), up=X, **K); beam(b, (.633, e * .30, .012), (.700, e * .30, .012), .054, .022, IRON, s("sh", e), **IK)
    beam(b, (.650, -.29, .20), (.650, .29, .20), .030, .038, OLDK, s("lb"), **K); beam(b, (.10, 0, .478), (.645, 0, .218), .036, .028, OLDK, s("br"), **K)
    # burlap over the lowered end board: lies on the goods, bends over the edge, hangs in folds
    nu, nv = 40, 46; W_, zt = .56, ZF + .262; S_ = np.linspace(0, .74, nv); G = np.zeros((nu, nv, 3)); ph = g.uniform(0, 6.28, 5); edge = .23
    for i, u in enumerate(np.linspace(-.5, .5, nu)):
        for j, q in enumerate(S_):
            fo = .5 + .5 * math.sin(u * 19 + ph[0] + 1.5 * math.sin(u * 7 + ph[1])); L_ = 1 + .10 * math.sin(u * 5 + ph[2])
            if q < edge: t = q / edge; x, z = HX - .16 + (.170) * t, zt + .030 + .060 * (1 - t) ** 1.3 + .016 * fo * (1 - t * .6)
            else: d = (q - edge) * L_; a = min(d / .05, 1) * math.pi / 2; x = HX + .010 + .026 * math.sin(a) + (.030 * fo + .012) * sstep(.03, .28, np.array(d)) + .010 * math.sin(d * 13 + u * 6 + ph[3]); z = zt + .030 - .026 * (1 - math.cos(a)) - max(0, d - .05) * .985
            y = -.075 + u * W_ * (1 - .16 * sstep(.0, .5, np.array(q - edge))) + .018 * math.sin(q * 9 + ph[4]) + .02 * u * math.sin(q * 14); G[i, j] = (x, y, z)
    nn = np.cross(G[1, 5] - G[0, 5], G[0, 6] - G[0, 5]); skin(b, G if nn[2] > 0 else G[::-1], JUTE, s("bu") % 999, .0042, .5, shade=.6, swap=True)
    b.paint(lambda Q, C: np.stack([C[:, 0], np.clip(C[:, 1] + .12 * sstep(.25, 0, Q[:, 2]) * sstep(0, .4, noise3(Q * 9, 5)), 0, 1), np.clip(C[:, 2] + .35 * sstep(.45, .0, Q[:, 2]) + .2 * sstep(0, .5, noise3(Q * 5, 4)), 0, 1), C[:, 3]], 1))
    return res(b, [box_hull(-HX - .02, HX + .02, -.44, .44, .47, ZF), box_hull(-HX - .02, HX + .02, -.44, -.36, ZF, ZR), box_hull(-HX - .02, HX + .02, .36, .44, ZF, ZR), box_hull(-HX - .01, -HX + .04, -.40, .40, ZF, ZR), box_hull(HX - .04, HX + .08, -.40, .40, ZF, ZF + .25), box_hull(1.15, 1.26, -.38, .38, .66, 1.06), box_hull(.80, 1.24, -.39, .39, .48, .72), box_hull(.60, .71, -.33, .33, 0, .5)] + [[(R * math.cos(t), e * y, R + R * math.sin(t)) for t in np.arange(10) * np.pi / 5 for y in (YA - .035, YA + .055)] for e in (-1, 1)], pivot="on the ground under the axle; the push hoop points to +X", connections=[("load", (0, 0, 0), (0, 0, 1)), ("push hoop", (1.19, 0, 1.04), (1, 0, 0))], view=dict(ground_z=0., eye=1.6, az=-52, fill=.86), close=dict(at=(.55, -.35, .80), dist=1.5, pitch=14, az=-48), notes="Heavy old market cart of dark planks with bolted posts and corner irons, ten-spoked wheels, two standing legs and a bent iron push hoop with a wooden grip. Burlap lies over the lowered end board. The melons of ORRA-0401_HandcartLoad_Melons (Batch_074) fit in it: same place, same yaw.")
ROWS = ((401, "MelonCart_DarkPlanks", cart),)
