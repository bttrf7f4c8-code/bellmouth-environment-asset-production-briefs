"""Garden house of the garden picture: block-laid stone house, a row of four dark green louvred shutters, a lean-to porch with braced posts under clay tiles and a wash line with five cloths."""
import copy
from building_generator import build, as_result, door_points
from town_parts import heavy
from gd_loggia import *
from orra_core import blob
CAT = "Modular town architecture"
W_ = lambda side, u, f=0, w=1.05, h=1.5, sill=.90, **k: dict(type="window", side=side, u=u, floor=f, w=w, h=h, sill=sill, shutters=k.pop("sh", "louver"), hood=False, **k)
D_ = lambda side, u, f=0, w=1.15, h=2.35, **k: dict(type="door", side=side, u=u, floor=f, w=w, h=h, **k)
HOUSE = dict(name="garden_house", title="Garden house by the loggia", seed=8801, ground=dict(front=-.18, back=-.18),
    wings=[dict(name="main", x=0, y=0, w=12.4, d=7.8, floors=2, storey=3.25, walls=["blocks"], front="SE", roof=dict(style="hip", pitch_deg=25, cover="clay", eave=.45))],
    openings=[W_("S", 1.9, sh="none", h=1.35), W_("S", 5.2, sh="none", h=1.35), D_("S", 8.1, arch=.0, leaf="teal"), D_("S", 10.6, arch=.16, leaf="teal"), W_("E", 1.6, 1), W_("E", 5.1, 1), W_("E", 5.0, 0), W_("N", 2.0, 1), W_("N", 6.0, 1), W_("N", 9.6, 1), D_("N", 5.4, 0, leaf="teal"), W_("N", 2.2, 0), W_("W", 1.8, 1), W_("W", 5.0, 1), W_("W", 3.4, 0)],
    features=[dict(type="chimney", x=11.2, y=2.7, w=.62, d=.56, pots=1, over=1.15), dict(type="chimney", x=11.2, y=3.7, w=.62, d=.56, pots=1, over=.95), dict(type="chimney", x=9.0, y=5.3, w=.56, d=.50, pots=1, over=.35)])
def house(seed):
    ctx, info = build(dict(copy.deepcopy(HOUSE), old=True, enterable=False, paint="teal"))
    return heavy(as_result(ctx, info, connections=door_points(info, False) + [("shutter row", (.95, 0, 3.62), (0, -1, 0)), ("porch", (.35, 0, -.18), (0, -1, 0))], view=dict(az=-52, ground_z=-.18), notes="Closed shell, NOT enterable. Garden house, 12.4 x 7.8 m, eaves 6.5 m above its floor: walls laid block by block on the garden side (S) and the side towards the loggia (E), the other two carry the same stone as a texture; hipped clay roof, three chimneys. The upper garden side has no windows: ORRA-0038_ShutterRow_FourLouvred covers it at (0.95, 0, 3.62). ORRA-0239_LeanToPorch_ClayBraced stands at (0.35, 0, -0.18)."))
Kg = dict(step=(.45, .08, .08), r=.004, amp=.0008, chips=.001, grime=.45)
def slatted(b, x0, x1, z0, z1, y, seed, n=None):
    """Leaning slats between two stiles."""
    n = n or int(round((z1 - z0) / .062)); p = (z1 - z0) / n
    R = np.stack([X, A([0, math.cos(.62), -math.sin(.62)]), A([0, math.sin(.62), math.cos(.62)])], 1)
    for i in range(n): lobox(b, (x1 - x0, .010, .070), ((x0 + x1) / 2, y, z0 + (i + .5) * p), R, P_GREEN, key_seed(seed, i), .0004, .55)
def shutter_row(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, n = 9.60, 2.40, 4; w = W / n; g = lambda p0, p1, a, c, sd, up=Z: beam(b, p0, p1, a, c, P_GREEN, s(sd), up=up, **Kg)
    lobox(b, (W, .020, H), (W / 2, -.012, H / 2), np.eye(3), P_GREEN, s("back"), .0, .8); g((-.05, -.060, -.035), (W + .05, -.060, -.035), .12, .075, "sill"); g((-.05, -.055, H + .035), (W + .05, -.055, H + .035), .11, .075, "head"); lobox(b, (W + .16, .17, .012), (W / 2, -.080, H + .079), np.eye(3), LEAD, s("lead"), .0004, .5)
    for i in range(n + 1): x = float(np.clip(i * w, .045, W - .045)); g((x, -.068, 0), (x, -.068, H), .090, .095, f"m{i}", Y)
    for i in range(n):
        a, c = i * w + (.092 if i == 0 else .050), (i + 1) * w - (.092 if i == n - 1 else .050); m = (a + c) / 2; y = -.078; k = random_open[i]
        for j, x in enumerate((a + .040, m, c - .040)): g((x, y, .010), (x, y, H - .010), .078, .042, f"s{i}{j}", Y)
        for j, (z, h) in enumerate(((.055, .09), (H * .52, .075), (H - .050, .08))): [g((p, y, z), (q, y, z), .042, h, f"r{i}{j}{p}") for p, q in ((a + .079, m - .039), (m + .039, c - .079))]
        for j, (p, q) in enumerate(((a + .076, m - .036), (m + .036, c - .076))): slatted(b, p, q, .10, H * .52 - .038, y, s("l", i, j)); slatted(b, p, q, H * .52 + .038, H - .09, y, s("u", i, j))
        for x, e in ((a + .006, 1), (c - .006, -1)): [(beam(b, (x + e * .0, y - .024, z), (x + e * .26, y - .024, z), .032, .006, IRON, s("h", i, x, z), up=Z, step=.1, r=.0015, amp=.0002, grime=.6), rod(b, (x - e * .004, y - .028, z - .035), (x - e * .004, y - .028, z + .035), .009, IRON, s("hp", i, x, z), 9)) for z in (.30, 1.25, H - .28)]
        rod(b, (m - .05, y - .030, 1.10), (m + .05, y - .030, 1.10), .007, IRON, s("bolt", i), 8); lobox(b, (.030, .010, .05), (m, y - .025, 1.10), np.eye(3), IRON, s("bl", i), .0002, .6)
    for x in np.linspace(.35, W - .35, 5): beam(b, (x, -.004, -.30), (x, -.115, -.085), .045, .045, P_GREEN, s("br", x), up=X, **Kg)
    return res(b, [box_hull(0, W, -.12, 0, 0, H)], pivot="lower left corner of the row on the wall face (y = 0); the row hangs in front of it, garden side to -Y (Unreal: +Y)", connections=[("wall", (W / 2, 0, H / 2), (0, 1, 0))], view=dict(az=-60, fill=.95, eye=1.6), close=dict(at=(2.4, -.1, 1.3), dist=1.6, az=-60, pitch=4), notes="Four wide pairs of dark green louvred shutters in one frame, closed: 9.60 x 2.40 m, 0.17 m deep, lead on the head, five small brackets below. It covers a blank wall or a gallery opening of 9.4 x 2.2 m.")
random_open = (0, 0, 0, 0)
PW, PD, PZ0, PZ1 = 8.40, 2.60, 2.62, 3.50                                                      # porch: length, depth, height of the eave beam and of the wall plate
def porch(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = []; ph = math.atan2(PZ1 - PZ0, PD - .10); g = np.random.default_rng(seed); Kt = dict(step=(.30, .07, .07), r=.010, amp=.003, chips=.006, grime=.6)
    for i, x in enumerate(np.linspace(.18, PW - .18, 4)):
        block(b, (.34, .34, .26), (x, -PD + .16, .0), mat=LIME, seed=s("pad", i), r=.030, step=(.07, .07, .07), amp=.006, chips=.02, moss=.25, grime=.6); beam(b, (x, -PD + .16, .12), (x + g.uniform(-.01, .01), -PD + .16, PZ0 - .085), .155, .155, TIMBER, s("post", i), up=X, **Kt); H += [box_hull(x - .08, x + .08, -PD + .08, -PD + .24, 0, PZ0)]
        for e in (-1, 1):
            if 0 < x + e * .72 < PW: q = np.linspace(0, 1, 9); P = np.stack([x + e * (.075 + .66 * q), 0 * q - PD + .16, PZ0 - .85 + .72 * np.sin(q * math.pi / 2) ** 1.0], 1); brace_(b, P, .075, .105, s("br", i, e))
        q = np.linspace(0, 1, 7); P = np.stack([0 * q + x, -PD + .24 + .56 * q, PZ0 - .80 + (.80 + .56 * math.tan(ph) - .10) * np.sin(q * math.pi / 2)], 1); brace_(b, P, .070, .095, s("bi", i))
    beam(b, (0, -PD + .16, PZ0), (PW, -PD + .16, PZ0), .15, .17, TIMBER, s("eave"), up=Z, **Kt); beam(b, (0, -.055, PZ1 - .02), (PW, -.055, PZ1 - .02), .10, .15, TIMBER, s("plate"), up=Z, **Kt); R = np.stack([X, A([0, math.cos(ph), math.sin(ph)]), A([0, -math.sin(ph), math.cos(ph)])], 1); zl = lambda y: PZ0 + .10 + (y + PD - .16) * math.tan(ph)
    for x in np.linspace(.09, PW - .09, 15): beam(b, (x, -PD - .22, zl(-PD - .22) + .035), (x, -.012, zl(-.012) + .035), .075, .095, TIMBER, s("raf", x), up=Z, **{**Kt, "r": .007})
    O = A([-.12, -PD - .30, zl(-PD - .30) + .088]); Ls = (PD + .30 - .012) / math.cos(ph); n = int(Ls / .19); w = Ls / n; ws = PW + .24
    for i in range(n): p = O + R[:, 1] * (i + .5) * w; beam(b, p + X * .006, p + X * (ws - .006), w - .006, .022, TIMBER, s("bd", i), up=R[:, 2], **{**Kt, "r": .003, "chips": .002})
    roofing(b, (O + R[:, 2] * .012, R), [(-.0, -.05), (ws, -.05), (ws, Ls), (0, Ls)], "clay", s("tl"), .30, .05); q = A([[(x, y, zl(y) + .088 + .012 + d) for y, d in ((-.34, .062), (-.17, .062), (-.02, .075), (-.004, .20))] for x in np.linspace(-.10, PW + .10, 9)]); slab_grid(b, q, .004, LEAD, s("fl"), grime=.5)
    for x in (-.105, PW + .105): beam(b, O + X * (x + .12) + R[:, 2] * -.02, O + X * (x + .12) + R[:, 1] * Ls + R[:, 2] * -.02, .026, .15, TIMBER, s("barge", x), up=R[:, 2], **Kt)
    H.append([(x, y, z) for x in (-.12, PW + .12) for y, z in ((-PD - .30, zl(-PD - .30)), (-PD - .30, zl(-PD - .30) + .22), (0, PZ1 - .05), (0, zl(0) + .22))])
    return res(b, H, pivot="on the wall face (y = 0) at the left end, z = 0 = ground; the porch stands towards -Y (Unreal: +Y)", connections=[("wall", (PW / 2, 0, PZ1), (0, 1, 0))], view=dict(az=-60, eye=1.65, fill=.95), close=dict(at=(2.9, -PD + .1, 2.4), dist=2.2, az=-64, pitch=-10), notes="Lean-to porch on the garden side of the house: 8.4 m long, 2.6 m deep, four posts on stone pads with curved braces, open rafters, clay tiles. Clear height 2.5 m under the front beam. No floor of its own.")
def brace_(b, P, w, h, seed):
    """Curved timber brace along the line P, sawn from a bent stem."""
    P = A(P, float); T = nrm_rows(np.gradient(P, axis=0)); s_ = unit(np.cross(P[-1] - P[0], Z)); return sweep(b, P, s_, np.cross(s_, T), w, h, TIMBER, seed, 8, 7., .6)
def wash_line(seed):
    """Rope between two hooks with five drying cloths."""
    from mp_cloth import cloth
    from sl_paint import WLIN
    b = PBuf(); g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); L_ = 5.60; zl = lambda x: -.17 * np.sin(math.pi * np.asarray(x, float) / L_) - .06 * np.sin(math.pi * np.asarray(x, float) / L_) ** 3; x = np.linspace(0, L_, 60); tube(b, np.stack([x, 0 * x, zl(x)], 1), .0045, ROPE, 6, s("r"))
    for e in (0, L_): tube(b, [(e, .0, .10), (e, .0, .03), (e + .012, 0, .005), (e + .022, 0, .015), (e + .020, 0, .032)], .0045, IRON, 7, s("hk", e)); tube(b, np.stack([e + (.016 * np.cos(np.linspace(0, 12.5, 40))), .016 * np.sin(np.linspace(0, 12.5, 40)), np.linspace(-.012, .012, 40)], 1), .0042, ROPE, 6, s("kn", e))
    xs = .35
    for k, (w, h, back) in enumerate(((.62, .98, .55), (.95, 1.35, .30), (1.10, 1.22, .18), (.58, .80, .40), (.90, 1.42, .24))):
        nx = max(10, int(w / .045)); u = np.linspace(0, 1, nx + 1); ph = g.uniform(0, 6.28, 3); v = np.r_[-np.linspace(back, .05, 7), -.012, 0, .012, np.linspace(.05, h, 15)]; f = g.uniform(3.2, 4.6); G = np.zeros((nx + 1, len(v), 3)); wind = g.uniform(.05, .14)
        for j, q in enumerate(v):
            d = abs(q); a = .012 + .045 * (d / h) ** .7; wv = a * (np.sin(2 * math.pi * u * f + ph[0]) + .45 * np.sin(2 * math.pi * u * f * 1.9 + ph[1] + d * 1.5)); X_ = xs + w * (.5 + (u - .5) * (1 - .05 * d / h)) + .02 * np.sin(3 * d + ph[2]); side = -1 if q > 0 else 1
            G[:, j] = np.stack([X_, side * (.0065 + .004 * (d > .03)) + np.where(d > .02, wv * (1 if q > 0 else .7) + (-.5 * wind * (d / h) ** 1.5 if q > 0 else -.02 * d), 0) + (.0 if q <= 0 else -.02 * d) + (.024 * (d > .03) * side), zl(X_) + (.0065 if d < .005 else 0) - d - .010 * (d > .02) * np.abs(np.sin(2 * math.pi * u * f + ph[0]))], 1)
        c = np.cross(G[1, -1] - G[0, -1], G[0, -1] - G[0, -2]); slab_grid(b, G if c[1] < 0 else G[:, ::-1], .0022, WLIN, s("c", k), grime=.10)
        for e in (.05, .95) if w < .7 else (.04, .5, .96):                                             # split pegs
            px = xs + w * e; [beam(b, (px, d, zl(px) - .060), (px, d * .55, zl(px) + .042), .012, .007, BLEACH, s("p", k, e, d), up=X, step=.05, r=.002, amp=.0002, grime=.4) for d in (-.0135, .0135)]
        xs += w + g.uniform(.06, .16)
    return res(b, [], pivot="left hook at the height of the line (hang it 2.2 to 2.4 m above the ground)", view=dict(az=-68, ground_z=-2.25, fill=.95, eye=0.), close=dict(at=(1.6, 0, -.3), dist=1.5, az=-66, pitch=4), notes="Wash line of 5.6 m with five undyed cloths, the biggest hangs 1.6 m down. No collision. Hang it under the porch or between two walls.")
ROWS = [(8, "GardenHouse_StoneClayHip", house), (38, "ShutterRow_FourLouvred", shutter_row), (239, "LeanToPorch_ClayBraced", porch), (277, "PorchWashLine_FiveCloths", wash_line)]
