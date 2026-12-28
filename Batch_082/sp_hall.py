"""Lamp for the pump hall and a striped cloth for the garden table."""
from sp_street import *
from orra_props import rod as prod
Z = V3(0, 0, 1); STRIPE = tint_instance("M_BM_SailCanvas", "StripeBlue", (.20, .33, .56)); GLOW = "M_BM_LampGlow"; P_GREEN = "M_BM_IronPaintGreen"; ENAMEL = "M_BM_GlazedCream"
def bell_lamp(seed):
    """Hangs where ORRA-1260_PumpHall_PendantLamp hangs: same pivot, same height of the light."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); O = (0, 0, 0); L = lambda prof, mat, n=36, **k: lathe(b, prof, O, (0, 0, 1), n, mat, s(prof[0][1], mat), **k)
    L([(0, 0), (.075, 0), (.075, -.012), (.050, -.030), (.022, -.044), (0, -.044)][::-1], P_GREEN); rod(b, (0, 0, -.030), (0, 0, -1.330), .0125, P_GREEN, s("rod"), 12)
    for z in (-.44, -.88): L([(0, z - .030), (.017, z - .030), (.021, z - .022), (.021, z + .022), (.017, z + .030), (0, z + .030)], BRASS, 16)
    L([(0, -1.430), (.060, -1.430), (.068, -1.420), (.068, -1.345), (.060, -1.332), (.026, -1.318), (.022, -1.290), (0, -1.290)], BRASS, 28)          # cap of the lamp, with four air slots below its rim
    out = [(.062, -1.424), (.104, -1.436), (.112, -1.446), (.112, -1.462), (.150, -1.486), (.205, -1.530), (.252, -1.590), (.286, -1.656), (.300, -1.690), (.3035, -1.6945), (.3035, -1.7015), (.299, -1.7050)]; inn = [(.2955, -1.7000), (.2815, -1.660), (.2470, -1.594), (.2000, -1.5350), (.1460, -1.4915), (.100, -1.470), (.058, -1.452)]
    L(out[::-1], P_GREEN, 48); L(inn[::-1], ENAMEL, 48); L([(.0595, -1.452), (.0595, -1.424)][::-1], P_GREEN, 24); ring(b, (0, 0, -1.7025), .2985, .0052, (0, 0, 1), BRASS, s("rim"), 48, 8)
    L([(0, -1.470), (.026, -1.470), (.028, -1.462), (.028, -1.420), (0, -1.420)], BRASS, 20); L([(0, -1.640), (.026, -1.634), (.046, -1.612), (.054, -1.580), (.046, -1.545), (.029, -1.512), (.024, -1.488), (.024, -1.462), (0, -1.462)], GLOW, 24)
    for i in range(8):                                                       # wire cage below the shade
        a = 2 * math.pi * i / 8 + .2; r = V3(math.cos(a), math.sin(a), 0); t = np.linspace(0, 1, 11); P = [r * (.292 * math.cos(x * math.pi / 2) ** .62 if x < 1 else .0) + Z * (-1.700 - .118 * math.sin(x * math.pi / 2)) for x in t]; P[-1] = r * .012 + Z * -1.818; tube(b, P, .0032, IRON, 7, s("w", i), grime=.5)
    for z, r in ((-1.742, .2705), (-1.782, .2165), (-1.810, .115)): ring(b, (0, 0, z), r, .0030, (0, 0, 1), IRON, s("c", z), 44, 6)
    L([(0, -1.829), (.018, -1.827), (.024, -1.819), (.018, -1.811), (0, -1.810)], IRON, 14)
    ctx.hulls.append([(.30 * math.cos(a), .30 * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 10, endpoint=False) for z in (-1.70, -1.55)] + [(0, 0, -1.83), (0, 0, -1.29)])
    return done(ctx, module=None, pivot="top of the rod at the ceiling", connections=[("ceiling", (0, 0, 0), (0, 0, 1)), ("light", (0, 0, -1.72), (0, 0, -1))], view=dict(az=-62, ground_z=-3.6, eye=1.9, fill=1.0, ring=False), close=dict(at=(0, 0, -1.62), dist=1.0, az=-58, pitch=-14), notes="Hall lamp with a green enamelled bell shade 0.61 m wide, cream inside, brass cap and rim, and a wire cage. Same pivot and length as ORRA-1260_PumpHall_PendantLamp, so it can take its place. Put a warm point light (about 2500 K) at the connection point `light`.")
def table_cloth(seed):
    """Linen cloth thrown over the edge of a table. Origin: on the edge of the table top, y = 0 the edge, z = 0 the top."""
    ctx = Ctx(seed); b = ctx.b; g = np.random.default_rng(seed); W, B_, D = .56, .40, .27; nu, nv = 81, 71; u = np.linspace(0, 1, nu); L = np.linspace(0, B_ + D, nv); ph = g.uniform(0, 6.28, 8); P = np.zeros((nu, nv, 3))
    for i, a in enumerate(u):
        x = (a - .5) * W; sk = .050 * math.sin(a * 2.4 + ph[0]); top = B_ - .05 + sk
        for j, l in enumerate(L):
            q = l - .010; f = .0035 + .0045 * max(0, math.sin(x * 34 + ph[1] + l * 9)) * math.sin(math.pi * min(l / .30, 1)) ** 2 + .011 * math.exp(-((x - .10 - .25 * l) / .030) ** 2) * sstep(.02, .10, l) + .008 * math.exp(-((x + .13 + .18 * l) / .024) ** 2) * sstep(.0, .12, l)          # soft ridges on the table
            if l < top: P[i, j] = (x + .012 * math.sin(l * 9 + ph[2]) - .06 * l, top - l, f)
            else:
                h = l - top; r = .012; c = min(h / r, math.pi / 2); w = max(0, h - r * math.pi / 2); fo = .016 * math.sin(x * 22 + ph[3]) + .007 * math.sin(x * 47 + ph[4]); k = 1 - math.exp(-w / .10); P[i, j] = (x - .06 * top + .012 * math.sin(top * 9 + ph[2]) + .010 * k * math.sin(x * 22 + ph[3] + 1.2), -r * math.sin(c) - .003 - k * (.012 + fo), f * (1 - c / (math.pi / 2)) - r * (1 - math.cos(c)) - w)
    cloth(b, P, CREAMC, s_ := key_seed(seed, "c"), .0024, .55, .16, up=(0, -.3, 1))
    k = (np.arange((nu - 1) * (nv - 1)) // (nv - 1)) + .5; k = k / (nu - 1); blue = np.any([(k > p) & (k < q) for p, q in ((.075, .100), (.1125, .125), (.875, .8875), (.900, .925))], axis=0)          # the stripes are woven in: same sheet, other material
    if STRIPE not in b.mats: b.mats.append(STRIPE)
    sides = [i for i, m in enumerate(b.M) if len(m) == len(blue)]; assert len(sides) == 2
    for i in sides: b.M[i] = np.where(blue, b.mats.index(STRIPE), b.M[i])
    ctx.hulls += [[(x, y, z) for x in (-.30, .27) for y in q for z in h] for q, h in (((0., B_), (.0, .02)), ((-.05, -.004), (-.26, .02)))]; return done(ctx, module=None, pivot="on the edge of a table top: y = 0 the edge, z = 0 the top; the cloth hangs down on -Y", connections=[("edge", (0, 0, 0), (0, -1, 0))], view=dict(az=-62, eye=1.2, ground_z=-.75, fill=1.05, ring=False), close=dict(at=(0, .05, -.02), dist=.9, az=-60, pitch=26), notes="Linen cloth with two pairs of blue stripes, thrown over the edge of a table; it hangs 0.25 m down in front. For ORRA-0271_GardenTable_Planks1m8 put it at y = -0.418, z = 0.748.")
