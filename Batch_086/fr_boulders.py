"""Boulder work of the fields: low field wall, bank of the water channel, bed and water, all in lengths of 4 m that join stone to stone."""
from fr_stone import *
from orra_core import box_hull, key_seed, noise3
from way_base import tufts
from water_base import WATER
CAT = "Farms, gardens and productive land"; L = 4.
VW = dict(az=-126, eye=1.35, fill=1.0, ground_z=None, refs=True)
def straight(o=(0, 0, 0), flip=False): return (lambda s, w, z: A([o[0] + L - s, o[1] + w, o[2] + z])) if flip else (lambda s, w, z: A([o[0] + s, o[1] - w, o[2] + z]))
WZ, WO = (-.16, .12, .36, .58, .80), (.10, -.12, .07, -.09)                         # rows of the field wall and how far each row reaches over the joint
def wall_end_off(o): return tuple(-q for q in o[::-1])
def field_wall(seed):
    b = PBuf(); K = dict(depth=.40, batter=.10, sub=3, core_in=.20); W = skin(b, straight((0, -.36, 0)), L, WZ, WO, key_seed(seed, "f"), **K); W += skin(b, straight((0, .36, 0), True), L, WZ, tuple(-q for q in WO), key_seed(seed, "r"), **K); g = np.random.default_rng(seed)
    x = .16                                                                          # caps lie across, some leave the hearting open for grass
    while x < L - .10: w = min(g.uniform(.32, .74), L + .16 - x); w = w if L + .16 - x - w > .26 else L + .16 - x; cobble(b, (x + w / 2, g.normal(0, .02), .80 + .02 * math.sin(x * 2)), (w * 1.07, g.uniform(.50, .66), g.uniform(.20, .28)), rot("z", g.normal(0, .12)) @ rot("y", g.normal(0, .06)), key_seed(seed, "cap", round(x * 100)), 3, keep=None, moss=.55); x += w
    top = PBuf(); field(top, 0, L, -.27, .27, .16, lambda x, y: .70 + .04 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 3, 5).reshape(x.shape) * np.sin(np.pi * x / L), SOIL, lambda x, y, z: np.stack([.2 + 0 * x, .7 + 0 * x, .7 + 0 * x, .4 + 0 * x], -1)); b.merge(top)
    s = [(g.uniform(.1, L - .1), g.uniform(-.02, .05), g.choice(WZ[1:4]) + g.normal(0, .03)) for _ in range(26)]; fr = straight((0, -.34, 0)); moss_pads(b, fr, s, key_seed(seed, "m")); fr2 = straight((0, .34, 0), True); moss_pads(b, fr2, [(g.uniform(.1, L - .1), g.uniform(-.02, .04), g.choice(WZ[1:4]) + g.normal(0, .03)) for _ in range(16)], key_seed(seed, "m2")); moss_pads(b, straight((0, 0, 0)), [(g.uniform(.1, L - .1), g.uniform(-.22, .22), .84 + g.uniform(0, .05)) for _ in range(18)], key_seed(seed, "m3"), .05, .10)
    tufts(b, [(g.uniform(.1, L - .1), g.choice([-1, 1]) * g.uniform(.44, .52), -.04) for _ in range(16)] + [(g.uniform(.1, L - .1), g.uniform(-.20, .20), .72) for _ in range(9)], key_seed(seed, "g"), H=(.14, .34))
    return res(b, [box_hull(0, L, -.42, .42, -.16, .86)], module=(L, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="start of the wall on its centre line, z = 0 at ground level", view=dict(VW, ground_z=0., eye=1.55), close=dict(at=(1.6, -.40, .45), dist=1.7, az=-105, pitch=10), notes="Low dry wall of round, mossy boulders, both sides finished, 0.85 m high and 0.8 m thick. Lengths follow each other every 4 m; their ends interlock like any two stones, so leave no gap. It reaches 0.16 m into the ground.")
BZ, BO = (-1.12, -.80, -.50, -.24, .02), (.09, -.11, .08, -.07); BATTER = .22
wetb = lambda z: float(np.clip(sstep(-.42, -.62, A(z)), 0, 1)) * .95
mosb = lambda z: .34 + .34 * float(sstep(-.10, -.55, A(z)))
def shoulder(b, fr, seed, w0=-.16, w1=-1.0, L=L):
    """Grassy strip that leads from the top of the bank to the level of the field."""
    S_, Q = np.linspace(0, L, 26), np.linspace(w0, w1, 8); P = A([[fr(s, w, 0.) for w in Q] for s in S_]); t = (w0 - Q) / (w0 - w1); q = P.reshape(-1, 3); k = np.sin(np.pi * np.repeat(S_, len(Q)) / L); q[:, 2] = np.tile(-.10 + .09 * sstep(0, .22, t) + .02 * np.sin(np.pi * t) - .015 * t, len(S_)) + .025 * noise3(q * 2.7, seed % 97) * k * np.tile(np.sin(np.pi * t), len(S_))
    I = np.arange(len(q)).reshape(P.shape[:2]); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); a = q[F]; up = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0])[:, 2].mean() > 0; F = F if up else F[:, ::-1]; uv = np.stack(np.meshgrid(S_, Q, indexing="ij"), -1).reshape(-1, 2) / TILE_M[GRASS]; b.add(q, F, uv[F], np.stack([.12 + 0 * k, .40 + 0 * k, .3 + 0 * k, .5 + 0 * k], 1), GRASS)
def backing(b, fr, L):
    """Earth behind the stones: closes the bank towards the field and at both ends, so that nobody looks into the back of the stones where the ground of the game lies lower."""
    S_ = np.linspace(0, L, int(L / .16) + 1); w0 = -BATTER * (BZ[-1] - BZ[0]) - .20; T = A([[fr(s, -1.0, -.025), fr(s, w0, BZ[0])] for s in S_]); n = len(S_); q = T.reshape(-1, 3); I = np.arange(2 * n).reshape(n, 2); F = np.stack([I[:-1, 0], I[1:, 0], I[1:, 1], I[:-1, 1]], 1); a = q[F]; m = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0])
    out = A([fr(s, -2., 0) for s in S_[:-1]]) - A([fr(s, 0., 0) for s in S_[:-1]]); F = F if (m * out).sum() > 0 else F[:, ::-1]; uv = np.stack([np.repeat(S_, 2), np.tile([0., 1.22], n)], 1) / TILE_M[SOIL]; c = A([.3, .1, .85, .4]); b.add(q, F, uv[F], c, SOIL)
    for s, e in ((0., -1), (L, 1)):
        P = A([fr(s, w0, BZ[0]), fr(s, -.213, BZ[-1] - .06), fr(s, -1.0, -.025)]); d = A(fr(s + e * .01, 0, 0)) - A(fr(s, 0, 0)); f = A([[0, 1, 2]]); f = f if np.cross(P[1] - P[0], P[2] - P[0]) @ d > 0 else f[:, ::-1]; b.add(P, f, (A([[0, 0], [.24, 1.08], [-.55, 1.1]]) / TILE_M[SOIL])[f], c, SOIL)
def bank(seed, fr=None, hulls=None, L=L, **k):
    b = PBuf(); fr = fr or straight(); g = np.random.default_rng(seed); skin(b, fr, L, BZ, BO, key_seed(seed, "b"), depth=.42, batter=BATTER, wetf=wetb, mossf=mosb, capd=.50, big=4, core_in=.20); shoulder(b, fr, seed, L=L); backing(b, fr, L)
    moss_pads(b, fr, [(g.uniform(.1, L - .1), -BATTER * -z + g.uniform(-.03, .03), z) for z in g.uniform(-.62, .0, 34)], key_seed(seed, "m"), .05, .13); moss_pads(b, fr, [(g.uniform(.1, L - .1), g.uniform(-.34, -.10), g.uniform(-.01, .06)) for _ in range(16)], key_seed(seed, "n"), .06, .13)
    tufts(b, [tuple(fr(g.uniform(.05, L - .05), -g.uniform(.40, .95), -.03)) for _ in range(38)] + [tuple(fr(g.uniform(.1, L - .1), -BATTER * -z - .06, z)) for z in g.uniform(-.45, -.05, 9)], key_seed(seed, "g"), H=(.12, .34))
    return res(b, hulls or [box_hull(0, L, -.02, .55, -1.12, .04)], **{**dict(module=(L, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="start of the length on the upper edge of the wall, z = 0 at field level; the water is at -Y, the field at +Y", view=dict(VW, az=-112, eye=1.6), close=dict(at=(1.8, -.05, -.30), dist=1.8, az=-104, pitch=12)), **k})
def bank_straight(seed): return bank(seed, notes="Bank of the water channel: mossy boulders, 1.1 m high, leaning back, with a grassy strip behind them. For the other bank turn it by 180 degrees. A channel 1.7 m wide between the upper edges fits ORRA-1211_BoulderChannel_Bed4m, the water and the sluice.")
RC, CW, TH = 6.0, .85, L / 6.0                                                      # radius of the inner bank, half width of the channel between the upper edges, angle of a bend (38.2 degrees)
def arc_(turn, R):
    """Upper edge along a bend: turn = 1 to the left (inner bank), -1 to the right (outer bank); the water stays on the right-hand side (-Y at the start)."""
    return lambda s, w, z: (lambda t, r: A([r * math.sin(t), turn * (R - r * math.cos(t)), z]))(s / R, R + turn * w)
def _bend(turn, note):
    R = RC if turn > 0 else RC + 2 * CW; n = TH * R; fr = arc_(turn, R); e = tuple(fr(n, 0., 0.)); d = (math.cos(TH), turn * math.sin(TH), 0.)
    hull = lambda a, c: A([fr(s, w, z) for s in (a, c) for w in (.02, -.55) for z in (-1.12, .04)])
    return lambda seed: bank(seed, fr, [hull(i * n / 4, (i + 1) * n / 4) for i in range(4)], L=n, module=None, connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", e, d)], pivot="start of the bend on the upper edge of the wall, z = 0 at field level; the water is at -Y, the field at +Y", notes=note)
bend_in = _bend(1, "Inner bank of a bend: 4 m along the upper edge, radius 6.0 m, turns left by 38.2 degrees. Together with ORRA-1211_BoulderChannel_BendOuterBank on the other side (from its own start, so turned by 180 degrees plus the bend) it leaves the same 1.7 m between the upper edges as the straight lengths.")
bend_out = _bend(-1, "Outer bank of a bend: 5.13 m along the upper edge, radius 7.7 m, turns right by 38.2 degrees; belongs to ORRA-1211_BoulderChannel_BendInnerBank.")
BC = [("start", (0, 0, 0), (-1, 0, 0)), ("end", ((RC + CW) * math.sin(TH), (RC + CW) * (1 - math.cos(TH)), 0.), (math.cos(TH), math.sin(TH), 0.))]
def curved(b):
    """A straight length of n = bend along the centre line, bent to the left."""
    R = RC + CW; return b.deform(lambda V: np.stack([(R - V[:, 1]) * np.sin(V[:, 0] / R), R - (R - V[:, 1]) * np.cos(V[:, 0] / R), V[:, 2]], 1))
def bed(seed, L=L, bend=False):
    b = PBuf(); g = np.random.default_rng(seed); w = CW - .12; f = lambda x, y: -.98 + .10 * (np.abs(y) / w) ** 2.5 + .028 * noise3(np.stack([np.cos(x / L * 2 * np.pi) * 1.3, np.sin(x / L * 2 * np.pi) * 1.3, y * 2.2], -1).reshape(-1, 3), 9).reshape(np.shape(x)); field(b, 0, L, -w, w, .10, f, SOIL, lambda x, y, z: np.stack([.95 + 0 * x, .1 + 0 * x, .55 + 0 * x, .4 + 0 * x], -1))
    for i in range(int(30 * L)): r = g.uniform(.02, .085) if i > 14 else g.uniform(.09, .17); x, y = g.uniform(.12, L - .12), g.uniform(-w + .06, w - .06); cobble(b, (x, y, float(f(A([x]), A([y]))[0]) + r * .12), (r * 2, r * 1.6, r * 1.1), rot("z", g.uniform(0, 6)), key_seed(seed, i), 2 if r > .05 else 1, keep=None, moss=.10, wet=.95, mat=RSTONE if i % 3 else FIELD)
    if bend: curved(b); h = lambda a, c: A([((RC + CW - y) * math.sin(t), RC + CW - (RC + CW - y) * math.cos(t), z) for t in (a, c) for y in (-w, w) for z in (-1.05, -.90)]); return res(b, [h(i * TH / 4, (i + 1) * TH / 4) for i in range(4)], connections=BC, pivot="start of the bend on the centre line of the channel, z = 0 at field level", view=dict(VW, eye=2.2), notes="Bed for a bend of the channel, radius 6.85 m in the middle, turns left by 38.2 degrees; for a bend to the right start from its other end.")
    return res(b, [box_hull(0, L, -w, w, -1.05, -.90)], module=(L, 0, 0), tiles=("x",), pivot="start of the length on the centre line of the channel, z = 0 at field level", view=dict(VW, eye=2.2), notes="Muddy bed with round stones for the channel between two boulder banks, 0.9 to 1.0 m deep.")
def ripples(x, y, a=1., L=L): k = 2 * np.pi / L; return a * (.0040 * np.sin(k * 5 * x + 3 * y) + .0030 * np.sin(k * 9 * x - 7 * y + 1) + .0022 * np.sin(k * 16 * x + 13 * y) + .0016 * np.sin(k * 27 * x - 21 * y + 2))
def water(seed): b = PBuf(); field(b, 0, L, -.76, .76, .05, lambda x, y: -.55 + ripples(x, y), WATER); return res(b, module=(L, 0, 0), tiles=("x",), pivot="same as the bed: start of the length on the centre line of the channel, z = 0 at field level", view=dict(ground_z=None, refs=False, eye=1.2, fill=1.05), notes="Water of the channel, surface at -0.55 m, small ripples along +X. Above a sluice put it at z = +0.27, below one at -0.23.")
def bend_water(seed): n = TH * (RC + CW); b = PBuf(); field(b, 0, n, -.76, .76, .05, lambda x, y: -.55 + ripples(x, y, L=n), WATER); curved(b); return res(b, connections=BC, pivot="same as the bed of the bend: start on the centre line of the channel, z = 0 at field level", view=dict(ground_z=None, refs=False, eye=1.2, fill=1.05), notes="Water for ORRA-1211_BoulderChannel_BendBed, surface at -0.55 m.")
ROWS = [(1213, "FieldWall_MossBoulders4m", field_wall), (1211, "BoulderChannel_Bank4m", bank_straight), (1211, "BoulderChannel_BendOuterBank", bend_out), (1211, "BoulderChannel_BendInnerBank", bend_in), (1211, "BoulderChannel_Bed4m", bed), (1211, "BoulderChannel_Water4m", water), (1211, "BoulderChannel_BendBed", lambda seed: bed(seed, TH * (RC + CW), True)), (1211, "BoulderChannel_BendWater", bend_water)]
