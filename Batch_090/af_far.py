"""Background of the airfield: low town of two-storey houses that falls towards the sea, limestone ridge that runs out into the sea, scrubby foothill, winding river."""
import sp_cards as K, ft_base as ft, cb_land as cb
from cb_land import *
from sp_town import village, WALLS, ROOFS
from ft_base import Quads, house
CAT = "Terrain and rocks"; TOWN = "Town architecture"; WATER = "Water and shore"
TOWNTREES = (("oak", .30, (6., 9.)), ("young", .22, (5.5, 8.5)), ("spread", .20, (4.6, 6.6)), ("cypress", .14, (8., 12.)), ("shrub", .14, (2., 3.4)))
def low_town(seed, W, D, fall, rows, nx, gap=(3., 11.)):
    """Houses in loose rows: long sides mostly along X, some turned; every row stands lower than the one before it, so that the roofs lie behind each other when seen from the field."""
    b, q, g = PBuf(), Quads(), np.random.default_rng(seed); sd = seed % 89; xf = lambda y: W / 2 * (.985 - .10 * np.abs(noise(0 * np.asarray(y, float), y, .05, sd)))
    def hf(X, Y): X, Y = np.asarray(X, float), np.asarray(Y, float); e = sstep(1., .90, np.abs(X) / (W / 2)) * sstep(0, 7, Y) * sstep(D, D - 8, Y); return (-fall * np.clip(Y / D, 0, 1) ** 1.2 + 1.5 * noise(X, Y, .018, sd + 1)) * 1. + .7 * e - .7 - 1.6 * (1 - e)
    X, Y = np.meshgrid(np.linspace(-W / 2, W / 2, nx), np.linspace(0, D, max(10, int(D / 5))), indexing="ij"); ft.ground(b, X, Y, hf(X, Y), moss=.7, tint=.52); H_, n = [], 0
    for m in range(rows):
        y0 = 8 + (D - 22) * m / max(rows - 1, 1); x = -float(xf(y0)) + g.uniform(1, 9); last = None
        while x < float(xf(y0)) - 9:
            for i in range(int(g.choice([1, 1, 1, 2, 2, 3]))):
                nb = int(g.integers(3, 6)); w = 3. * nb; dep = g.uniform(6.6, 8.6); fl = int(g.choice([1, 2, 2, 2, 2, 3], p=[.14, .22, .22, .22, .12, .08])); yaw = float(g.normal(0, 5)) if g.random() < .72 else 90. + float(g.normal(0, 6)); s = abs(math.sin(math.radians(yaw))) > .7; wx = dep if s else w
                if x + wx > float(xf(y0)) + 2: x += wx; break
                while True:
                    c = (("cream", "lime", "lime", "cream", "grey", "lime")[int(g.integers(6))], ("clay", "clay", "slate", "clay", "clay")[int(g.integers(5))])
                    if c != last or g.random() < .2: break
                last = c; y = y0 + float(1.8 * noise(x, 7. * m, .06, sd + 3)); xc = x + wx / 2; z = float(hf(xc, y + 4)) + .1; p = (xc, y, z) if not s else (xc + dep / 2 * (1 if math.sin(math.radians(yaw)) > 0 else -1), y + w / 2, z); house(q, p, yaw, nb, dep, fl, *c, key_seed(seed, m, i, int(x * 10)), drop=2.4, pitch=.36 + .16 * g.random(), hip=nb > 3 and g.random() < .35, chim=1 + int(g.random() < .45), lit=.12, side=(int(g.random() < .7), int(g.random() < .7)), bal=.12, shop=m == 0 and g.random() < .2, awn=.08, dorm=0)
                H_.append((xc, y + (w if s else dep) / 2, wx / 2 + .8, (w if s else dep) / 2 + 1.)); n += 1; x += wx + (.05 if not s and abs(yaw) < 3 else 2.2)
            x += g.uniform(*gap)
    # stone walls of the gardens along the front, then trees between the houses
    q.at((0, 0, 0)); u = 0.; Xw = np.arange(-W / 2 + 6, W / 2 - 6, 6.)
    for a, c in zip(Xw[:-1], Xw[1:]):
        if g.random() < .22: continue
        ya, yc = (3.2 + 1.6 * float(noise(v, 3., .045, sd + 5)) for v in (a, c)); za, zc = float(hf(a, ya)), float(hf(c, yc)); t = .38 + .2 * g.random()
        q.quad([(a, ya, za - .5), (c, yc, zc - .5), (c, yc, zc + 1.0), (a, ya, za + 1.0)], "p_lime", u, u + 6, 0, 1, t, .5); q.quad([(c, yc + .45, zc - .5), (a, ya + .45, za - .5), (a, ya + .45, za + 1.0), (c, yc + .45, zc + 1.0)], "p_lime", u, u + 6, 0, 1, t, .5); q.quad([(a, ya, za + 1.0), (c, yc, zc + 1.0), (c, yc + .45, zc + 1.0), (a, ya + .45, za + 1.0)], "p_lime", u + 9, u + 15, 0, 1, t + .15, .4); u += 6
    q.out(b); B = A(H_); ins = lambda x, y: np.all((np.abs(x[:, None] - B[None, :, 0]) > B[None, :, 2] + .9) | (np.abs(y[:, None] - B[None, :, 1]) > B[None, :, 3] + .9), 1) & (np.abs(x) < xf(y) - 1) & (y > 5.5) & (y < D - 4); P = scatter(g, ins, (-W / 2, W / 2, 0, D), 4.2, 8.); k, H = pick(g, len(P), TOWNTREES); cards(b, np.c_[P, hf(P[:, 0], P[:, 1]) - .2], k, H, g.uniform(0, 6.28, len(P)), .30 + .42 * g.random(len(P))); return b, n, len(P)
TEXT = "Backdrop only, not enterable: keep it at least 80 m from the player."
def town240(seed):
    b, n, t = low_town(seed, 240., 118., 9., 7, 60); return res(b, (), pivot="middle of the front edge at ground level (z = 0); the town falls 9 m towards +Y, where the sea lies", view=dict(az=-95, pitch=9, fill=.98, refs=False), close=dict(at=(10, 20, 4), dist=70, az=-94, pitch=8), notes=f"Low town of mostly two-storey houses, 240 x 118 m: {n} houses in seven loose rows, {t} trees made of crossed cards, garden walls along the front. The ground falls away from the front, so that roofs, trees and the sea show behind each other. For the end of the airfield and other views over the coast. " + TEXT)
def town120(seed):
    b, n, t = low_town(seed, 120., 84., 6., 5, 32, (4., 14.)); return res(b, (), pivot="middle of the front edge at ground level (z = 0); the town falls 6 m towards +Y", view=dict(az=-95, pitch=9, fill=.98, refs=False), close=dict(at=(6, 16, 4), dist=56, az=-94, pitch=8), notes=f"Smaller and looser part of the low town, 120 x 84 m: {n} houses in five rows, {t} trees. Put it beside FarTown_LowSeaside240m or use it alone as a village. " + TEXT)
def headland(seed):
    """Limestone ridge: high at the left, three tops, falling to the right into the sea."""
    b, g = PBuf(), np.random.default_rng(seed); W, D = 460., 210.
    def hf(X, Y):
        X, Y = np.asarray(X, float), np.asarray(Y, float); t = np.clip((X + W / 2) / W, 0, 1); e = sstep(0, .06, t) * sstep(1., .93, t); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** 1.15; top = np.interp(t, [0, .10, .24, .36, .50, .62, .76, .90, 1], [70, 104, 96, 74, 80, 58, 40, 18, 2]); z = (top + 15 * noise(X, 0 * Y, .016, 201) + 9 * np.abs(noise(X, Y * .4, .022, 202)) - 4) * e * r; m = sstep(.34, .60, z / 112 + .75 * noise(X, Y, .014, 203)); return steps(z, 9., 8. * noise(X, Y, .026, 204), m) + 3. * noise(X, Y, .045, 205) * r * e - 4. * (1 - e * r)
    q = crag_hill(b, g, W, D, hf, 168, 80, 1.02); n = scrub(b, g, W, D, hf, .40, (4.0, 7.2), 206, steep=.95, mix=(("shrub", .46, (2.4, 4.6)), ("oak", .20, (6.5, 10.)), ("young", .12, (6., 9.5)), ("rockpine", .22, (6., 11.)))); m = stones(b, g, W, D, hf, 90, 207, (2.2, 7.5))
    return res(b, (), pivot="foot of the ridge, middle of the front edge at ground level; it rises towards +Y and runs out into the sea at +X", view=dict(az=-95, eye=40., fill=.98, refs=False), close=dict(at=(-60, 60, 60), dist=150, az=-95, pitch=4), notes=f"Limestone ridge, 460 x 210 m, up to about 110 m high at its -X end, falling in three steps to the sea at the +X end. {q * 100:.0f} % of the ground faces are pale rock, {m} outcrops, {n} low trees and bushes. For 200 m and more: behind the airfield and the river.")
def foothill(seed):
    b, g = PBuf(), np.random.default_rng(seed); W, D = 220., 110.
    def hf(X, Y): X, Y = np.asarray(X, float), np.asarray(Y, float); e = sstep(1., .50, np.abs(X) / (W / 2)); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** 1.2; z = (21 + 9 * noise(X, 0 * Y, .018, 211) + 6 * np.exp(-((X - 30) / 30) ** 2)) * e * r; m = sstep(.55, .80, z / 32 + .7 * noise(X, Y, .03, 212)); return steps(z, 4.5, 4. * noise(X, Y, .05, 213), m) + 1.6 * noise(X, Y, .06, 214) * r * e - 2.5 * (1 - e * r)
    q = crag_hill(b, g, W, D, hf, 88, 46, 1.02); n = scrub(b, g, W, D, hf, .72, (3.4, 6.0), 215, steep=1.0, mix=(("oak", .30, (6.5, 9.5)), ("shrub", .34, (2.4, 4.6)), ("young", .16, (6., 9.)), ("spread", .20, (5., 7.)))); m = stones(b, g, W, D, hf, 30, 216, (1.2, 3.6))
    return res(b, (), pivot="foot of the hill, middle of the front edge at ground level; it rises towards +Y", view=dict(az=-95, eye=18., fill=.98, refs=False), close=dict(at=(20, 24, 12), dist=64, az=-95, pitch=5), notes=f"Low foothill with loose woods, 220 x 110 m, about 28 m high: {n} trees and bushes, {m} pale outcrops. Stands before the limestone ridge and closes the step between it and the fields. For 100 m and more.")
# ---------------------------------------------------------------- river
def tex_river(out, n=1024):
    """River seen from far, 32 m, current along U: slate blue-green with long smooth streaks and white riffles."""
    lo, s1, s2 = fbm(n, 3, 5, 4, 9101), fbm(n, 5, 34, 4, 9102), fbm(n, 16, 110, 3, 9103); mid = fbm(n, 12, 22, 4, 9104); w = sstep(.16, .52, .62 * fbm(n, 4, 9, 4, 9105) + .55 * s1 + .35 * s2 + .2 * mid); g = ramp(np.clip(.5 + .30 * lo + .30 * s1 + .14 * s2, 0, 1), [(0, (.045, .080, .085)), (.5, (.085, .135, .140)), (1, (.165, .225, .225))]); g = mix(g, col(.70, .74, .74), w * .88)
    finish(out, "FarRiver", 32., g, 60 * s1 + 40 * s2 + 60 * w * (.6 + .4 * mid), np.clip(.10 + .55 * w + .04 * s2, 0, 1), 0., ao_px=(3, 9), ao_k=.2)
RIV = register_material("M_BM_FarRiver", 32., tex_river)
def river(seed):
    """Winding reach with stony banks. The line starts at the origin and flows to +X."""
    b, g = PBuf(), np.random.default_rng(seed); L_, m = 250., 84; X = np.linspace(0, L_, m); mid = lambda x: 30. * np.sin(np.asarray(x, float) / L_ * 2 * math.pi * 1.12) * sstep(0, 30, x) * 1.; hw = lambda x: 7.6 + 2.4 * np.sin(np.asarray(x, float) * .045 + 1.) + 1.4 * noise(x, 0 * np.asarray(x, float), .05, 221); fall = lambda x: -.016 * np.asarray(x, float); C = np.c_[X, mid(X)]; T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; WL = -1.9
    v = np.linspace(-1, 1, 7); P = np.stack([np.stack([C[:, 0] + N[:, 0] * a * (hw(X) + 1.6), C[:, 1] + N[:, 1] * a * (hw(X) + 1.6), WL + fall(X)], 1) for a in v], 1); I = np.arange(m * 7).reshape(m, 7); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); U = np.stack([np.repeat(s[:, None], 7, 1), v[None] * (hw(X) + 1.6)[:, None]], -1).reshape(-1, 2) / 32.; b.add(P.reshape(-1, 3), F, U[F], (0, 0, .1, .5), RIV)
    for sg in (-1, 1):                                                                       # banks: stony foot, steep edge, meadow rim that dips below the field
        off = A([-.6, .8, 2.0, 3.8, 7.5, 12.5]); hz = A([-2.9, -1.7, -.75, .15, .35, -.45]); J = np.stack([np.stack([C[:, 0] + N[:, 0] * sg * (hw(X) + o + (.9 * noise(X, 0 * X + 5 * o + 3 * sg, .16, 222) if 0 < i < 5 else 0)), C[:, 1] + N[:, 1] * sg * (hw(X) + o + (.9 * noise(X, 0 * X + 5 * o + 3 * sg, .16, 222) if 0 < i < 5 else 0)), z + fall(X) + (.35 * noise(X, 0 * X + 4 * o + 7 * sg, .13, 223) if 0 < i < 5 else 0)], 1) for i, (o, z) in enumerate(zip(off, hz))], 1); J = J if sg > 0 else J[:, ::-1]; ft.ground(b, J[..., 0], J[..., 1], J[..., 2], moss=.65, tint=.5)
    at = lambda x, o: (np.interp(x, X, C[:, 0]) + np.interp(x, X, N[:, 0]) * o, np.interp(x, X, C[:, 1]) + np.interp(x, X, N[:, 1]) * o); R = []; S_ = []
    for _ in range(230):
        x = g.uniform(2, L_ - 2); w = float(hw(x)); r = g.random(); o = g.choice([-1, 1]) * (w + g.normal(.4, 1.1)) if r < .74 else g.normal(0, w * .55); o = float(np.clip(o, -w - 3.0, w + 3.0)); px, py = at(x, o); sz = g.uniform(.5, 1.5) * (1.35 if r < .74 else 1.); R.append((px, py, WL + float(fall(x)) - sz * .25 + max(0, abs(o) - w) * .55)); S_.append(sz)
    outcrops(b, g, A(R), A(S_), 1.); T_ = []
    for _ in range(420): x = g.uniform(0, L_); o = g.choice([-1, 1]) * (float(hw(x)) + g.uniform(3.6, 11.5)); T_.append((*at(x, o), float(fall(x)) + (.0 if abs(o) - hw(x) < 9 else -.3), float(o < 0 and x < 210)))
    T_ = A(T_); keep = [];
    for i, p in enumerate(T_):
        if all(math.hypot(*(p[:2] - T_[j][:2])) > (6. if p[3] else 3.2) for j in keep) and noise(p[0], p[1], .035, 224) > (.10 if p[3] else -.02): keep.append(i)
    low, T_ = T_[keep][:, 3] > .5, T_[keep][:, :3]; k, H = pick(g, len(T_), (("shrub", .44, (2., 4.2)), ("oak", .32, (6.5, 9.5)), ("young", .24, (6., 9.)))); k = np.where(low, "shrub", k); H = np.where(low, 1.2 + 1.0 * g.random(len(T_)), H); cards(b, T_ - [0, 0, .25], k, H, g.uniform(0, 6.28, len(T_)), .30 + .42 * g.random(len(T_)))
    return res(b, (), pivot="upper end of the reach on the line of the river, field level (z = 0); the water lies 1.9 m lower and flows towards +X", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", (L_, float(mid(L_)), float(fall(L_))), (1, 0, 0))], view=dict(az=-150, pitch=24, fill=.98, refs=False, ground_z=-7., bounds=((78, -26, -6), (182, 26, 6))), close=dict(at=(120, 0, -1), dist=52, az=-150, pitch=14), notes=f"Winding river seen from far, 250 m long, water 15 to 22 m wide, falling 4 m on the way: white riffles, {len(R)} rocks at the edges and in the stream, {len(T_)} trees and bushes: groups on the left bank, only low bushes on the right one down to 210 m, so that the water shows from there. The ground of the level must leave a trough under it; the rim of the banks dips 0.45 m below the field. For 60 m and more; the near river is ORRA-1141 and ORRA-1142.")
ROWS = [(1010, "FarTown_LowSeaside240m", town240), (1010, "FarTown_LowSeaside120m", town120), (1140, "FarRidge_LimestoneHeadland460m", headland), (1140, "FarHill_ScrubFoothill220m", foothill), (1141, "FarRiver_WindingReach250m", river)]
