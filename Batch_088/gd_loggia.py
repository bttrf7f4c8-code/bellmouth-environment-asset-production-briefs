"""Iron loggia of the garden picture: green cast columns every 2.4 m, a quarter vault of ribbed glass on cream ribs, a cream glazed wall behind the terrace and the garden room behind that.

Runs along +X, y = 0 is the axis of the columns, the garden lies at -Y, z = 0 is the terrace floor (0.45 m above the garden path)."""
from np_base import *
import orra_core as core
from orra_core import beam, tube, prism, box_hull, split_len, courses
from civ_iron import GIRON, KG, flags_floor, ibar
from ak_fittings import roofing, tb
from orra_props import slab_grid, coursed, lobox, ledge, disc_hull
from orra_fittings import res, PANE, GLOW
from sf_base import P_CREAM, P_GREEN, CLAYT
from way_base import WV
CAT = "Greenhouse and garden structures"
A = np.array
LB, YW, ZB, ZE, YT, ZT, GRD = 2.4, 2.60, 3.10, 3.40, 2.75, 4.80, -.45      # bay, glazed wall, underside of the beam, foot of the vault, its top against the room, garden path
RIB = register_material("M_BM_RibbedGlass", 1., kind="glass", color=(.86, .90, .86))
_gm0 = core.get_material
def _gm1(name, texdir):
    """Ribbed glass is cast glass: it scatters what is behind it."""
    import bpy
    new = name not in bpy.data.materials; m = _gm0(name, texdir)
    if new and name == RIB: p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Roughness"].default_value = .20; p.inputs["Transmission Weight"].default_value = .80
    return m
core.get_material = _gm1
Kc = dict(step=(.30, .06, .06), r=.004, amp=.0006, chips=.0, grime=.30)                     # painted joinery
def bar(b, p0, p1, w, h, seed, up=Z, mat=None, **k): return beam(b, p0, p1, w, h, mat or P_CREAM, seed, up=up, **{**Kc, **k})
def vault(t, off=0.):
    """Line of the roof, t = 0 at the gutter, pi / 2 against the room; off = outwards."""
    t = np.asarray(t, float); y, z = YT - YT * np.cos(t), ZE + (ZT - ZE) * np.sin(t); n = np.stack([-np.cos(t) / YT, np.sin(t) / (ZT - ZE)], -1); n /= np.linalg.norm(n, axis=-1)[..., None]; return y + n[..., 0] * off, z + n[..., 1] * off
TT = np.r_[0, np.arccos(np.clip(1 - np.linspace(0, 1, 25)[1:] ** 1.6, 0, 1))]
def vline(x, off=0., t=TT): y, z = vault(t, off); return np.c_[np.full(len(y), x), y, z]
def vnorm(t=TT): return nrm_rows(vline(0, 1., t) - vline(0, 0., t))
def zroof(y): T = np.linspace(0, math.pi / 2, 400); a, c = vault(T); return float(np.interp(y, a, c))
def rib(b, x, w, h, off, seed, mat=P_CREAM, t=TT): return sweep(b, vline(x, off, t), X, vnorm(t), w, h, mat, seed, 6, 6., .30)
def column(b, x, y, seed, top=ZB):
    """Cast column: square foot, eight-sided pedestal, slender shaft, ringed neck, square head from which the brackets spring."""
    lobox(b, (.30, .30, .055), (x, y, .0275), np.eye(3), GIRON, seed, .0004, .6); lathe(b, [(0, .05), (.128, .05), (.128, .085), (.104, .12), (.104, .60), (.128, .635), (.128, .675), (.098, .70), (0, .70)], (x, y, 0), Z, 8, GIRON, seed + 1, closed=False)
    lathe(b, [(0, .69), (.086, .69), (.098, .72), (.086, .75), (.062, .775), (.057, 1.00), (.054, 2.10), (.074, 2.115), (.080, 2.14), (.074, 2.165), (.056, 2.18), (.060, 2.27), (.082, 2.31), (.098, 2.35), (.098, 2.39), (0, 2.39)], (x, y, 0), Z, 20, GIRON, seed + 2, closed=False)
    lobox(b, (.125, .125, top - 2.38), (x, y, (top + 2.38) / 2), np.eye(3), GIRON, seed + 3, .0004, .5); lobox(b, (.185, .185, .045), (x, y, top - .022), np.eye(3), GIRON, seed + 4, .0004, .5)
    return [disc_hull(.13, 0, .70, 8, (x, y)), disc_hull(.075, .70, 2.35, 8, (x, y)), box_hull(x - .065, x + .065, y - .065, y + .065, 2.35, top)]
def bracket(b, p, d, seed, R=.86, H=.70):
    """Arched bracket between a column head and a beam: flanged quarter arch, two rings and a curl in the corner."""
    p, d = A(p, float), unit(d); s_ = np.cross(Z, d); q = np.linspace(0, math.pi / 2, 17); P = p + d * (R * (1 - np.cos(q)))[:, None] + Z * (H * np.sin(q) - H)[:, None]; T = nrm_rows(np.gradient(P, axis=0)); N = np.cross(s_, T); sweep(b, P, s_, N, .058, .016, GIRON, seed, 6, 6., .5); sweep(b, P + N * .018, s_, N, .013, .034, GIRON, seed + 1, 6, 6., .5)
    for c, r in (((.150, -.158), .112), ((.372, -.088), .062)): tube(b, [p + d * (c[0] + r * math.cos(a)) + Z * (c[1] + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)], .0095, GIRON, 7, seed + 2, closed=True, grime=.5)
    a = np.linspace(-.35, 4.4, 24); r = np.interp(np.linspace(0, 1, 24), [0, .14, 1], [.110, .082, .018]); tube(b, [p + d * (.150 + u * math.cos(v)) + Z * (-.158 + u * math.sin(v)) for u, v in zip(r, a)], np.linspace(.009, .007, 24), GIRON, 7, seed + 3, grime=.5)
def glazing(b, x0, x1, seed):
    """Ribbed panes between two ribs: the ribs of the glass run up the slope."""
    n = int(round((x1 - x0) / .092)) * 4; xs = np.linspace(x0, x1, n + 1); t = np.r_[0, np.arccos(np.clip(1 - np.linspace(0, 1, 15)[1:] ** 1.5, 0, 1))]; w = .0085 * np.cos(np.arange(n + 1) * math.pi / 2 + .4); y, z = vault(t, .045); nn = vnorm(t)
    G = np.stack([np.stack([np.full(len(t), x), y + nn[:, 1] * k, z + nn[:, 2] * k], -1) for x, k in zip(xs, w)], 0); c = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); return slab_grid(b, G if c @ nn[0] > 0 else G[:, ::-1], .006, RIB, seed, grime=.25)
def roof(b, seed, end=False):
    """One bay of the vault: broad cream rib at the start, thin one half way, purlins under and ribbed glass on top, half-round gutter."""
    s = lambda *k: key_seed(seed, *k); rib(b, 0, .085, .105, -.010, s("m")); rib(b, 0, .125, .020, .066, s("mc")); rib(b, LB / 2, .040, .070, .006, s("h")); rib(b, LB / 2, .060, .014, .062, s("hc"))
    for k, t in enumerate((.34, .70, 1.12)): y, z = vault(t, -.004); n = unit(A(vault(t, 1.)) - A(vault(t))); bar(b, (.043, y, z), (LB - .043, y, z), .030, .052, s("p", k), up=(0, n[0], n[1]))
    glazing(b, .012, LB / 2 - .003, s("g1")); glazing(b, LB / 2 + .003, LB - .012, s("g2")); gutter(b, 0, LB, s("gu"))
def gutter(b, x0, x1, seed):
    q = np.linspace(math.pi, 2 * math.pi, 11); G = A([[(x, -.105 + .068 * math.cos(a), ZE + .02 + .068 * math.sin(a)) for a in q] for x in np.linspace(x0, x1, 5)]); slab_grid(b, G, .006, GIRON, seed, grime=.6)
    for s_ in (-1,): beam(b, (x0, -.105 + s_ * .070, ZE + .022), (x1, -.105 + s_ * .070, ZE + .022), .014, .014, GIRON, seed + 1, **KG)
    for x in (x0 + .6, x1 - .6): beam(b, (x, -.168, ZE - .050), (x, -.030, ZE - .050), .024, .008, GIRON, seed + 2, **KG)
def beam_run(b, x0, x1, y, seed):
    ibar(b, [(x, y, (ZB + ZE - .03) / 2) for x in np.linspace(x0, x1, 5)], Y, ZE - .03 - ZB, .125, seed, .010, .014, GIRON, .15, .0075); lobox(b, (x1 - x0, .165, .034), ((x0 + x1) / 2, y, ZE - .012), np.eye(3), GIRON, seed + 1, .0003, .5)
def base(b, x0, x1, seed, y1=YW + .05):
    """Terrace floor of pale flags with a rough stone front that stands 0.45 m above the path."""
    s = lambda *k: key_seed(seed, *k); flags_floor(b, x0, x1, .06, y1, 0., .06, s("f"), 5, .42, .86); lobox(b, (x1 - x0 - .004, y1 + .20, .62), ((x0 + x1) / 2, (y1 - .20) / 2, -.37), np.eye(3), GRIT_, s("c"), .0, .9)
    x = x0
    for i, l in enumerate(split_len(x1 - x0, .55, 1.0, np.random.default_rng(s("e")))): block(b, (l - .010, .44, .115), (x + l / 2, -.165, -.0575), mat=LIME, seed=s("e", i), r=.022, step=(.10, .09, .05), amp=.006, chips=.022, moss=.16, grime=.5); x += l
    coursed(b, frame((x0, -.33, 0), (0, -1, 0)), 0, x1 - x0, [.17, .16, .20], .24, .52, s("p"), -.66, periodic=True, depth=.17, moss=.30, amp=.012, dome=.028, joint=.014); return [box_hull(x0, x1, -.38, y1, -.66, 0)]
from orra_core import GRIT as GRIT_
def head(b, seed, zt):
    """Upper part of the glazed wall: an arch from post to post, spokes, ribbed glass."""
    s = lambda *k: key_seed(seed, *k); a, c, z0, H = .050, LB - .050, 2.46, 1.05; m, R = (a + c) / 2, (c - a) / 2; q = np.linspace(0, math.pi, 33); P = np.stack([m - (R - .022) * np.cos(q), 0 * q + YW, z0 + H * np.sin(q)], 1); T = nrm_rows(np.gradient(P, axis=0)); sweep(b, P, Y, np.cross(T, Y), .060, .044, P_CREAM, s("a"), 6, 6., .3)
    k = .30; P2 = np.stack([m - R * k * np.cos(q[::2]), 0 * q[::2] + YW, z0 + H * k * np.sin(q[::2])], 1); sweep(b, P2, Y, np.cross(nrm_rows(np.gradient(P2, axis=0)), Y), .036, .026, P_CREAM, s("h"), 6, 6., .3)
    for i, u in enumerate(np.linspace(0, math.pi, 7)[1:-1]): f = lambda e: (m - (R - .022) * e * math.cos(u), YW, z0 + H * e * math.sin(u)); bar(b, f(k + .01), f(.985), .032, .026, s("r", i), up=Y)
    for i, x in enumerate((LB * .25, LB / 2, LB * .75)): zz = z0 + H * math.sqrt(max(0, 1 - ((x - m) / (R - .022)) ** 2)); bar(b, (x, YW, zz + .015), (x, YW, zt - .09), .034, .040, s("v", i), up=Y)
    n = 128; xs = np.linspace(a, c, n + 1); w = .006 * np.cos(np.arange(n + 1) * math.pi / 2 + .4); G = A([[(x, YW + k_, z) for z in (z0 + .002, zt - .085)] for x, k_ in zip(xs, w)]); slab_grid(b, G, .005, RIB, s("g"), grime=.2)
def light(b, x0, x1, seed, low=True, z1=2.36, bars=(1.55,)):
    """One tall light between two posts: boarded panel below, clear pane with a bar."""
    s = lambda *k: key_seed(seed, *k); zl = .74
    if low:
        n = max(2, int(round((x1 - x0) / .125))); w = (x1 - x0) / n; [bar(b, (x0 + (i + .5) * w, YW, .11), (x0 + (i + .5) * w, YW, zl - .05), w - .003, .026, s("b", i), up=Y) for i in range(n)]; bar(b, (x0, YW, .055), (x1, YW, .055), .075, .11, s("s")); bar(b, (x0, YW, zl - .02), (x1, YW, zl - .02), .085, .06, s("t"))
    prism(b, [(0, 0), (x1 - x0, 0), (x1 - x0, z1 - zl), (0, z1 - zl)], frame((x0, YW - .002, zl), (0, -1, 0)), .005, PANE, s("g")); m = (x0 + x1) / 2; bar(b, (m, YW, zl + .01), (m, YW, z1), .026, .032, s("m"), up=Y); [bar(b, (x0, YW, z), (x1, YW, z), .032, .024, s("h", z)) for z in bars]
def post(b, x, seed, w=.10, zt=4.72): return bar(b, (x, YW, 0), (x, YW, zt), w, .105, seed, up=Y)
def screen(b, seed, door=False):
    """Cream glazed wall behind the terrace, one bay."""
    s = lambda *k: key_seed(seed, *k); zt = zroof(YW) - .035; post(b, 0, s("p0"), zt=zt); bar(b, (.05, YW, 2.41), (LB - .05, YW, 2.41), .115, .10, s("tr")); bar(b, (.05, YW, zt - .045), (LB - .05, YW, zt - .045), .100, .09, s("tp")); head(b, s("hd"), zt); H = [box_hull(-.05, .05, YW - .06, YW + .06, 0, zt), box_hull(.05, LB - .05, YW - .06, YW + .06, 2.36, zt)]
    if door:
        for i, x in enumerate((DX0 - .035, DX1 + .035)): bar(b, (x, YW, 0), (x, YW, 2.36), .070, .095, s("dp", i), up=Y)
        for i, (p, q) in enumerate(((.05, DX0 - .07), (DX1 + .07, LB - .05))): [bar(b, ((p + q) / 2, YW, z0), ((p + q) / 2, YW, z1), q - p, .034, s("sp", i, z0), up=Y) for z0, z1 in ((.0, .70), (.78, 2.36))]; bar(b, (p, YW, .74), (q, YW, .74), .060, .08, s("sr", i)); H.append(box_hull(p, q, YW - .05, YW + .05, 0, 2.36))
        lobox(b, (DX1 - DX0, .12, .018), ((DX0 + DX1) / 2, YW, .009), np.eye(3), LIME, s("sill"), .0004, .5)
    else:
        bar(b, (LB / 2, YW, 0), (LB / 2, YW, 2.36), .080, .095, s("pm"), up=Y); light(b, .05, LB / 2 - .04, s("l", 0)); light(b, LB / 2 + .04, LB - .05, s("l", 1)); H.append(box_hull(.05, LB - .05, YW - .05, YW + .05, 0, 2.36))
    return H
DX0, DX1 = .28, 2.12                                                                            # clear door opening
def roof_hulls(x0, x1): t = np.linspace(0, math.pi / 2, 6); return [[(x, *map(float, vault(q, o))) for x in (x0, x1) for q in (u, v) for o in (-.05, .07)] for u, v in zip(t[:-1], t[1:])]
CON = lambda: [("start", (0, 0, 0), (-1, 0, 0)), ("end", (LB, 0, 0), (1, 0, 0)), ("garden room", (LB / 2, YW + .05, 0), (0, 1, 0)), ("garden", (LB / 2, -.38, GRD), (0, -1, 0))]
LV = dict(az=-58, eye=1.7, ground_z=GRD, fill=1.0)
NB = " One bay is 2.4 m; bays follow each other along X. Close the run with ORRA-0216_GardenLoggia_StartFrame and ORRA-0216_GardenLoggia_EndColumn. The room behind is ORRA-0216_GardenRoom_ClayBay4m8, one for two bays. The floor lies 0.45 m above the path."
def bay(door):
    def f(seed):
        b = PBuf(); s = lambda *k: key_seed(seed, *k); H = base(b, 0, LB, s("b")); H += column(b, 0, 0, s("c")); beam_run(b, 0, LB, 0, s("bm")); bracket(b, (.0625, 0, ZB - .002), X, s("br", 0)); bracket(b, (LB - .0625, 0, ZB - .002), -X, s("br", 1)); roof(b, s("r")); H += screen(b, s("s"), door) + roof_hulls(0, LB) + [box_hull(0, LB, -.08, .08, ZB, ZE)]
        return res(b, H, module=(LB, 0, 0), pivot="on the terrace floor at the axis of the first column; the garden lies at -Y (Unreal: +Y)", connections=CON() + ([("hinge left", (DX0 + .004, YW, .02), (0, -1, 0)), ("hinge right", (DX1 - .004, YW, .02), (0, -1, 0))] if door else []), view=LV, close=dict(at=(.5, 0, 2.7), dist=2.6, az=-52, pitch=-8), notes=("Bay with a double door, clear opening 1.84 x 2.36 m. Hang ORRA-0216_GardenLoggia_DoorLeaf on both hinges: on the left one as it is, on the right one turned by 180 degrees. " if door else "Glazed bay: boarded panel below, clear panes, an arched head with ribbed glass. ") + NB)
    return f
def leaf(seed):
    """Door leaf, both faces alike, so that one mesh serves left and right."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, t = .908, 2.325, .042
    for i, x in enumerate((.045, W - .045)): bar(b, (x, 0, 0), (x, 0, H), .09, t, s("st", i), up=Y)
    for i, (z, h) in enumerate(((.11, .22), (.80, .12), (H - .05, .10))): bar(b, (.09, 0, z), (W - .09, 0, z), t, h, s("r", i))
    n = 5; w = (W - .18) / n; [bar(b, (.09 + (i + .5) * w, 0, .22), (.09 + (i + .5) * w, 0, .74), w - .002, .020, s("p", i), up=Y) for i in range(n)]; prism(b, [(0, 0), (W - .176, 0), (W - .176, H - .955), (0, H - .955)], frame((.088, -.0025, .857), (0, -1, 0)), .005, PANE, s("g"))
    bar(b, (W / 2, 0, .86), (W / 2, 0, H - .10), .026, .030, s("m"), up=Y); [bar(b, (.09, 0, z), (W - .09, 0, z), .030, .024, s("h", z)) for z in (1.32, 1.78)]
    for e in (-1, 1): lathe(b, [(0, 0), (.022, 0), (.022, .004), (.009, .010), (.008, .030), (.022, .040), (.027, .052), (.020, .064), (0, .068)], (W - .045, e * t / 2, .98), (0, e, 0), 14, BRASS, s("k", e)); lobox(b, (.036, .003, .16), (W - .045, e * (t / 2 + .0015), .96), np.eye(3), BRASS, s("pl", e), .0002, .4)
    for z in (.28, 1.15, 2.05): rod(b, (0, 0, z - .045), (0, 0, z + .045), .010, BRASS, s("hi", z), 10)
    return res(b, [box_hull(0, W, -.025, .025, 0, H)], pivot="hinge line at the foot of the leaf; the leaf extends along +X", view=dict(az=-60, fill=.60), close=dict(at=(W - .1, 0, 1.0), dist=.9, az=-60), notes="Glazed door leaf for ORRA-0216_GardenLoggia_DoorBay, 0.91 x 2.33 m, brass knob and hinges. Both faces are alike.")
def end_wall(b, seed, s_):
    """Stone end of the terrace: s_ = +1 at the end of the run, -1 at its start."""
    f = frame((0 if s_ < 0 else .30, 0, 0), (s_, 0, 0)); u = f[1][:, 0]; y0, y1 = -.38, YW + .05; a0 = min(u[1] * y0, u[1] * y1); coursed(b, ((.30 * s_ if s_ > 0 else -.30, 0, 0) @ np.eye(3), f[1]), a0, y1 - y0, [.17, .16, .20], .24, .52, key_seed(seed, "c"), -.66, depth=.17, moss=.30, amp=.012, dome=.028, joint=.014)
    coursed(b, frame((0, -.33, 0), (0, -1, 0)), min(0, s_ * .29), .29, [.17, .16, .20], .28, .30, key_seed(seed, "f"), -.66, depth=.17, moss=.30, amp=.010, dome=.024, joint=.012); lobox(b, (.14, y1 - y0 - .08, .56), (s_ * .075, (y0 + y1) / 2 + .02, -.385), np.eye(3), GRIT_, seed, .0, .9)
    y = y0
    for i, l in enumerate(split_len(y1 - y0, .5, .9, np.random.default_rng(key_seed(seed, "k")))): block(b, (.335, l - .010, .115), (s_ * .1675, y + l / 2, -.0575), mat=LIME, seed=key_seed(seed, "k", i), r=.022, step=(.09, .10, .05), amp=.006, chips=.022, moss=.16, grime=.5); y += l
    return [box_hull(*sorted((0, s_ * .335)), y0, y1, -.66, 0)]
def end_arch(b, x, seed):
    """Glazed quarter of the vault over an open passage."""
    s = lambda *k: key_seed(seed, *k); rib(b, x, .085, .105, -.010, s("r")); rib(b, x, .125, .020, .066, s("rc")); rib(b, x, .050, .024, .049, s("rf")); ibar(b, [(x, y, (ZB + ZE - .03) / 2) for y in np.linspace(.063, YW - .052, 5)], X, ZE - .03 - ZB, .11, s("i"), .010, .014, GIRON, .15, .0075)
    n = 24; ys = np.linspace(.05, YW, n + 1); lo, up_ = ZE - .03, [zroof(y) - .05 for y in ys]; G = A([[(x + .004 * math.cos(i * math.pi / 2 + .4), y, lo + (max(u, lo + .01) - lo) * k) for k in (0, .5, 1)] for i, (y, u) in enumerate(zip(ys, up_))]); slab_grid(b, G, .005, RIB, s("g"), grime=.2)
    for i, y in enumerate((.65, 1.30, 1.95)): bar(b, (x, y, ZE - .03), (x, y, zroof(y) - .05), .032, .036, s("v", i), up=X)
    y0 = next(y for y in np.linspace(0, YW, 1201) if zroof(y) - .03 >= ZE + .57); bar(b, (x, y0, ZE + .55), (x, YW - .05, ZE + .55), .036, .032, s("h"))          # runs into the curved rib
def start_frame(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = end_wall(b, s("w"), -1); end_arch(b, -.075, s("a")); bracket(b, (-.0, .0625, ZB - .002), Y, s("b")); beam(b, (-.075, .0, ZB + .115), (-.0, .0, ZB + .115), .136, .232, GIRON, s("t"), **KG); post(b, -.055 - .02, s("p"), .04, zt=zroof(YW) - .035)
    return res(b, H + [box_hull(-.13, 0, 0, YW, ZB, ZE + .1)], pivot="origin of the first bay (axis of its first column, terrace floor); the piece lies on its -X side", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(LV, az=-150), close=dict(at=(-.1, .5, 3.1), dist=2.4, az=-150, pitch=-8), notes="Closes the start of the loggia: stone end of the terrace, glazed quarter arch over an open passage 2.4 m wide. Place it at the origin of the first bay. Put ORRA-0216_GardenLoggia_Steps in front where people go down to the path.")
def end_column(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = end_wall(b, s("w"), 1); H += column(b, 0, 0, s("c")); end_arch(b, 0, s("a")); bracket(b, (0, .0625, ZB - .002), Y, s("b")); post(b, 0, s("p"), zt=zroof(YW) - .035); beam(b, (0, 0, ZB + .10), (.0625, 0, ZB + .10), .08, .206, GIRON, s("t"), **KG); lobox(b, (.10, .165, .034), (.05, 0, ZE - .012), np.eye(3), GIRON, s("t2"), .0003, .5)
    q = [(-.105 + .068 * math.cos(a), ZE + .02 + .068 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 11)]; prism(b, ccw_([(y, z) for y, z in q]), (A([.006, 0, 0]), np.stack([Y, Z, X], 1)), .006, GIRON, s("cap")); P = [(.045, -.105, ZE - .055), (.045, -.105, 2.95), (.045, -.10, 2.85), (.045, -.10, -.36), (.075, -.42, -.44)]
    return res(b, H + [box_hull(-.06, .06, 0, YW, ZB, ZE + .1)], pivot="axis of the last column on the terrace floor (end of the last bay); the stone end lies on its +X side", connections=[("bay", (0, 0, 0), (-1, 0, 0))], view=dict(LV, az=-35), close=dict(at=(0, .5, 3.1), dist=2.4, az=-32, pitch=-8), notes="Closes the end of the loggia: last column, glazed quarter arch over an open passage, stone end of the terrace. Place it at x = 2.4 x number of bays.")
def ccw_(p): p = A(p, float); return p if poly_area(p) > 0 else p[::-1]
def steps(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, r, t = 1.90, .15, .34
    for i in range(3):
        x, y0 = -W / 2, -t * (3 - i); z = GRD + r * (i + 1)
        for j, l in enumerate(split_len(W, .55, 1.05, np.random.default_rng(s("l", i)))): block(b, (l - .008, t + (.05 if i < 2 else 0), r + (.10 if i == 0 else .0)), (x + l / 2, y0 + (t + (.05 if i < 2 else 0)) / 2, z - (r + (.10 if i == 0 else 0)) / 2), mat=LIME, seed=s("s", i, j), r=.024, step=(.10, .08, .05), amp=.005, chips=.020, moss=.2, grime=.5); x += l
        if i: lobox(b, (W - .05, t * (3 - i) - .03, r + .02), (0, -t * (3 - i) / 2 + .01, z - r - r / 2 - (.0 if i == 1 else .0)), np.eye(3), GRIT_, s("c", i), .0, .9)
    return res(b, [[(x, y, z) for x in (-W / 2, W / 2) for y, z in ((0, 0), (-3 * t, GRD), (-t, 0), (0, GRD))]], pivot="middle of the edge of the terrace, on the terrace floor; the steps go down towards -Y", connections=[("terrace", (0, 0, 0), (0, 1, 0)), ("path", (0, -3 * t, GRD), (0, -1, 0))], view=dict(az=-58, ground_z=GRD, eye=1.5, fill=.95), close=dict(at=(.5, -.6, -.2), dist=1.4, az=-62, pitch=20), notes="Three worn stone steps, 1.9 m wide, 0.45 m high (risers of 0.15 m, treads of 0.34 m), from the garden path to the loggia.")
RL, YB, PIT = 4.8, 6.10, math.radians(24)                                                    # room bay, back wall, roof slope
def room(seed):
    """Garden room behind two bays: boarded floor, cream walls with a wainscot, a window and a lamp in the back wall, clay roof above the vault."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); y0, zc = YW + .055, 4.70; bx_ = lambda x0, x1, y0_, y1_, z0, z1, mat, sd, **k: lobox(b, (x1 - x0, y1_ - y0_, z1 - z0), ((x0 + x1) / 2, (y0_ + y1_) / 2, (z0 + z1) / 2), np.eye(3), mat, s(sd), .0, k.get("g", .35))
    n = 24; w = (YB - y0) / n; [beam(b, (.002, y0 + (i + .5) * w, -.014), (RL - .002, y0 + (i + .5) * w, -.014), w - .003, .028, TIMBER, s("fl", i), **{**Kc, "grime": .5}) for i in range(n)]; bx_(0, RL, y0, YB + .30, -.66, -.03, GRIT_, "fnd", g=.8); wx0, wx1, wz0, wz1 = 1.85, 2.95, .95, 2.75
    for i, (a, c, z0, z1) in enumerate(((0, wx0, 0, zc), (wx1, RL, 0, zc), (wx0, wx1, 0, wz0), (wx0, wx1, wz1, zc))): bx_(a, c, YB, YB + .30, z0, z1, PLASTER, f"bw{i}", g=.18)
    m = 32; w = RL / m; [bar(b, ((i + .5) * w, YB - .012, .10), ((i + .5) * w, YB - .012, .90), w - .003, .020, s("wn", i), up=Y) for i in range(m) if not wx0 - .1 < (i + .5) * w < wx1 + .1]
    for a, c in ((0, wx0 - .08), (wx1 + .08, RL)): bar(b, (a, YB - .016, .055), (c, YB - .016, .055), .032, .11, s("sk", a)); bar(b, (a, YB - .022, .92), (c, YB - .022, .92), .050, .045, s("dr", a))
    for i, x in enumerate((wx0 - .04, wx1 + .04)): bar(b, (x, YB - .020, 0), (x, YB - .020, wz1 + .10), .08, .040, s("ar", i), up=Y)
    bar(b, (wx0 - .09, YB - .024, wz1 + .10), (wx1 + .09, YB - .024, wz1 + .10), .050, .09, s("ah")); bar(b, (wx0, YB + .10, wz0 + .02), (wx1, YB + .10, wz0 + .02), .24, .04, s("sl")); bx_(wx0, wx1, YB - .018, YB + .0, .0, wz0, P_CREAM, "pan"); m_ = (wx0 + wx1) / 2
    for i, x in enumerate((wx0 + .03, m_, wx1 - .03)): bar(b, (x, YB + .12, wz0 + .04), (x, YB + .12, wz1), .06, .05, s("wp", i), up=Y)
    for i, z in enumerate((wz0 + .07, 1.62, 2.18, wz1 - .03)): [bar(b, (a, YB + .12, z), (c, YB + .12, z), .045 if i in (0, 3) else .03, .06 if i in (0, 3) else .028, s("wr", i, a)) for a, c in ((wx0 + .06, m_ - .03), (m_ + .03, wx1 - .06))]
    prism(b, [(0, 0), (wx1 - wx0 - .02, 0), (wx1 - wx0 - .02, wz1 - wz0 - .05), (0, wz1 - wz0 - .05)], frame((wx0 + .01, YB + .13, wz0 + .045), (0, -1, 0)), .005, PANE, s("wg"))
    n = 28; w = (YB - y0) / n; [bar(b, (.001, y0 + (i + .5) * w, zc + .011), (RL - .001, y0 + (i + .5) * w, zc + .011), w - .003, .022, s("cl", i)) for i in range(n)]
    for x in (.60, 1.80, 3.00, 4.20): bar(b, (x, y0, zc - .06), (x, YB, zc - .06), .085, .115, s("cb", x))
    for x in (.95, 3.85): wall_lamp(b, x, YB, 1.95, s("lp", x))
    e0, ez = YT + .02, ZT + .13; top = YB + .30; zr = ez + (top - e0) * math.tan(PIT); bx_(0, RL, e0 + .03, YB + .30, zc + .024, ez - .03, PLASTER, "head", g=.4); O = A([0, e0 - .16, ez - .16 * math.tan(PIT)]); R = np.stack([X, A([0, math.cos(PIT), math.sin(PIT)]), A([0, -math.sin(PIT), math.cos(PIT)])], 1); Ls = (top + .02 - e0 + .16) / math.cos(PIT)
    prism(b, [(0, 0), (RL, 0), (RL, Ls), (0, Ls)], (O - R[:, 2] * .001, R), .035, TIMBER, s("deck")); roofing(b, (O, R), [(0, -.05), (RL, -.05), (RL, Ls), (0, Ls)], "clay", s("tiles"), .22, .03); Pw = [(e0 + .06, ez - .04), (top, ez - .04), (top, zr - .06), (e0 + .06, ez - .015)]
    for x in np.arange(.40, RL, .80): beam(b, (x, e0 - .14, ez - .155 * math.tan(PIT) - .085), (x, e0 + .5, ez + .5 * math.tan(PIT) - .085), .07, .09, TIMBER, s("rf", x), **{**Kc, "grime": .6})
    for i, x in enumerate((0, RL - .20)): prism(b, ccw_(Pw), (A([x + .20, 0, 0]), np.stack([Y, Z, X], 1)), .20, PLASTER, s("gb", i))
    bx_(0, RL, top - .20, top - .003, ez - .04, zr - .07, PLASTER, "bk", g=.4); x = 0
    for i, l in enumerate(split_len(RL, .36, .42, np.random.default_rng(s("rg")))): ridge_tile(b, x, x + l, top + .02, zr + .055, s("rg", i)); x += l
    H = [box_hull(0, RL, y0, YB + .30, -.66, 0), box_hull(0, wx0, YB, YB + .3, 0, zc), box_hull(wx1, RL, YB, YB + .3, 0, zc), box_hull(wx0, wx1, YB, YB + .3, 0, wz0), box_hull(wx0, wx1, YB, YB + .3, wz1, zc), [(x, y, z) for x in (0, RL) for y, z in ((e0 - .16, zc), (top, zc), (top, zr + .1), (e0 - .16, ez))]]
    return res(b, H, module=(RL, 0, 0), pivot="same origin as the bays: axis of the first column on the terrace floor", connections=[("start", (0, YB, 0), (-1, 0, 0)), ("end", (RL, YB, 0), (1, 0, 0)), ("loggia", (LB, y0, 0), (0, -1, 0))], view=dict(az=-55, eye=2.4, ground_z=GRD, fill=1.0), close=dict(at=(2.4, YB, 1.7), dist=3.2, az=-78, pitch=4), notes="Garden room behind two bays of the loggia, 4.8 m long and 3.4 m deep, 4.7 m high inside: board floor, cream wainscot, window and two lamps in the back wall, clay roof above the glass vault. Place it at the origin of the first of the two bays. Its ends are open; close them with ORRA-0216_GardenRoom_StartWall and ORRA-0216_GardenRoom_EndWall. The two lamps glow: put a warm point light of about 60 cm reach in each.")
def ridge_tile(b, x0, x1, y, z, seed, r=.105):
    q = np.linspace(-.15, math.pi + .15, 11); G = A([[(x, y + (r + d) * math.cos(a), z - .07 + (r + d) * math.sin(a)) for a in q] for x, d in ((x0 - .02, .012), (x0 + .05, .010), (x1, 0))]); n = np.cross(G[1, 5] - G[0, 5], G[0, 6] - G[0, 5]); slab_grid(b, G if n[2] > 0 else G[:, ::-1], .016, CLAYT, seed, moss=.2, grime=.5)
def wall_lamp(b, x, y, z, seed):
    lathe(b, [(0, 0), (.055, 0), (.055, .008), (.030, .020), (0, .022)], (x, y, z), -Y, 18, BRASS, seed); tube(b, [(x, y - .01, z), (x, y - .10, z - .03), (x, y - .15, z + .02), (x, y - .15, z + .06)], .008, BRASS, 8, seed + 1); lathe(b, [(0, 0), (.032, 0), (.040, .012), (.034, .020), (0, .020)], (x, y - .15, z + .06), Z, 16, BRASS, seed + 2); lathe(b, [(.0, .0), (.030, .004), (.052, .05), (.056, .09), (.046, .14), (.026, .165), (0, .170)], (x, y - .15, z + .078), Z, 18, GLOW, seed + 3)
def room_end(seed, e=1):
    """End wall of the garden room: plaster in, stone out; e = +1 at the end of the run, -1 at its start."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); y0, y1, t = YW + .06, YB + .30, .30; e0, ez = YT + .02, ZT + .13; zr = lambda y: ez + (y - e0) * math.tan(PIT); poly = [(y0, -.66), (y1, -.66), (y1, zr(y1) + .02), (e0 - .02, zr(e0 - .02) + .02), (y0, 4.70)]
    fr = lambda x: (A([x, 0, 0]), np.stack([Y, Z, X], 1)); prism(b, ccw_(poly), fr(t - .04 if e > 0 else -.0), t - .04, PLASTER, s("w")); L_ = y1 - y0
    f = frame((e * t, 0, 0), (e, 0, 0)); su = f[1][1, 0]; hs = [.20, .23, .18, .22, .25, .19, .21, .24, .20, .22, .18, .23, .21, .25, .19, .22, .20, .24, .21, .23, .20, .22, .19, .24, .21, .22, .20, .23, .21, .22, .20, .24]
    k = math.tan(PIT); m_ = A([-su * k, 1.]) / math.hypot(k, 1); c0 = (ez - e0 * k - .035) / math.hypot(k, 1); cl = lambda q: clip_poly(q, m_, c0)          # stones under the slope are cut along it
    coursed(b, f, min(su * y0, su * y1), L_, hs, .28, .56, s("q"), -.66, depth=.13, moss=.14, amp=.010, dome=.022, spacing=.085, joint=.013, clip=cl)
    R = np.stack([X, A([0, math.cos(PIT), math.sin(PIT)]), A([0, -math.sin(PIT), math.cos(PIT)])], 1); y = e0 - .16; Lc = (y1 + .04 - y) / math.cos(PIT); c = 0.
    for i, l in enumerate(split_len(Lc, .50, .80, np.random.default_rng(s("cp")))): block(b, (t + .10, l - .008, .075), A([e * t / 2, y, zr(y) + .045]) + R[:, 1] * (c + l / 2) + R[:, 2] * .0375, R, LIME, s("cp", i), r=.016, step=(.09, .09, .04), amp=.005, chips=.02, moss=.25, grime=.5); c += l
    return res(b, [[(x, y, z) for x in (0, e * t) for y, z in poly]], pivot="same origin as the bays: axis of the column on the terrace floor; the wall lies on the " + ("+X side (end of the run)" if e > 0 else "-X side (start of the run)"), connections=[("room", (0, 4.53, 0), (-e, 0, 0))], view=dict(az=-30 if e > 0 else -150, eye=2.2, ground_z=GRD, fill=.95), close=dict(at=(e * t, 4.0, 1.4), dist=2.0, az=-30 if e > 0 else -150, pitch=4), notes="Stone end wall of the garden room with a coped slope: plaster inside, coursed stone outside. The roof slopes one way only, so the start and the end of a run have their own walls.")
N = 216
ROWS = [(N, "GardenLoggia_GlazedBay", bay(False)), (N, "GardenLoggia_DoorBay", bay(True)), (N, "GardenLoggia_DoorLeaf", leaf), (N, "GardenLoggia_StartFrame", start_frame), (N, "GardenLoggia_EndColumn", end_column), (N, "GardenLoggia_Steps", steps), (N, "GardenRoom_ClayBay4m8", room), (N, "GardenRoom_EndWall", room_end), (N, "GardenRoom_StartWall", lambda seed: room_end(seed, -1))]
