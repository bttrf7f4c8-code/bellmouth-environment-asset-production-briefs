#!/usr/bin/env python3
"""The farm of the concept picture, laid out anew with the pieces of this batch.     python scenes.py [--no-pictures] [--size 1280x720] [--samples 24] [--out folder]

The eye stands at the origin, 2.87 m above the floor of the glasshouse, and looks along +Y. The land falls from there to the river; distances and heights were measured in the picture from the size of the people in it.
Works only inside the repository. Writes validation/scenes/farm/ and previews/_assembly_farm_<camera>.png."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); sm, SKY, HAZE, rocks, lawn = M.sm, M.SKY, M.HAZE, M.rocks, M.lawn
class At(M.Place):
    """Pieces in the axes of a group: origin, yaw; put(name, x, y, z, yaw, group, scale); at() gives a point of the group in the scene."""
    def put(s, k, x, y, z=0., yaw=0., g="farm", scale=1.): q = super().put(k, x, y, z, yaw, g); q.scale = scale; return q
    def at(s, p): return s.o[0] + s.c * p[0] - s.s * p[1], s.o[1] + s.s * p[0] + s.c * p[1], s.o[2] + p[2]
EYE, W, C, G_, B_, T_ = 2.87, -6.4, "1211_BoulderChannel_", "1216_LongGlasshouse_", "1116_StoneBridge_", "1115_TrestleWalk_"
rad, cos, sin = math.radians, lambda a: math.cos(math.radians(a)), lambda a: math.sin(math.radians(a)); TH = math.degrees(4 / 6.); RM = 6.85
def ip(x, X, Y):
    if x <= X[0]: return Y[0]
    for a, c, p, q in zip(X[:-1], X[1:], Y[:-1], Y[1:]):
        if x <= c: return p + (q - p) * (x - a) / (c - a)
    return Y[-1]
def seg(x, y, P):
    """Distance from a line of points, and the way along it."""
    best = (1e9, 0.); s = 0.
    for (a, c), (p, q) in zip(P[:-1], P[1:]):
        n = math.hypot(p - a, q - c); t = min(1, max(0, ((x - a) * (p - a) + (y - c) * (q - c)) / n ** 2)); d = math.hypot(x - a - t * (p - a), y - c - t * (q - c)); best = min(best, (d, s + t * n)); s += n
    return best
def channel(L, gate, h, up, down):
    """Channel through the gate at (x, y), water flows along h (degrees). up and down: s = straight 4 m, l / r = bend to the left / right, seen with the water. Returns the pieces and the centre line."""
    q, line = [], [gate]; put = lambda k, x, y, yaw, z=0.: q.append(L.put(C + k, (round(x, 4), round(y, 4), z), round(yaw, 3), group="channel"))
    fw = lambda p, a, f, l: (p[0] + cos(a) * f - sin(a) * l, p[1] + sin(a) * f + cos(a) * l)
    def leg(p, a, k, zw):
        """Places one length that begins at p and runs along a; returns its end."""
        if k == "s": e, b = fw(p, a, 4., 0), a; put("Bank4m", *fw(p, a, 0, .85), a); put("Bank4m", *fw(e, a, 0, -.85), a + 180); put("Bed4m", *p, a); put("Water4m", *p, a, zw)
        elif k == "l": b = a + TH; e = fw(p, a, RM * sin(TH), RM * (1 - cos(TH))); put("BendInnerBank", *fw(p, a, 0, .85), a); put("BendOuterBank", *fw(e, b, 0, -.85), b + 180); put("BendBed", *p, a); put("BendWater", *p, a, zw)
        else: b = a - TH; e = fw(p, a, RM * sin(TH), -RM * (1 - cos(TH))); put("BendOuterBank", *fw(p, a, 0, .85), a); put("BendInnerBank", *fw(e, b, 0, -.85), b + 180); put("BendBed", *e, b + 180); put("BendWater", *e, b + 180, zw)
        return e, b
    p, a = gate, h
    for k in down: p, a = leg(p, a, k, -.23); line.append(p)
    p, a = gate, h
    for k in up[::-1]:                                                              # against the water: find the place where the length has to begin
        b = a + (TH if k == "r" else -TH if k == "l" else 0); f, l = (4., 0.) if k == "s" else (RM * sin(TH), (1 if k == "l" else -1) * RM * (1 - cos(TH))); o = fw((0, 0), b, f, l); p = (p[0] - o[0], p[1] - o[1]); a = b; leg(p, a, k, .27); line.insert(0, p)
    q += [L.put(C + "SluiceGate", (*gate, 0.), h, group="channel"), L.put(C + "SluiceWater", (*gate, 0.), h, group="channel")]; return q, line
def apart_town(L, height, g, tol=.45, rounds=400):
    """Moves the river houses until their outlines overlap by no more than tol (the eaves of old houses that lean on each other). Heights are taken anew from the ground."""
    T_ = [q for q in L.items if "_RiverHouse_" in q.piece.name]; up = {q.id: round(q.pos[2] - height(q.pos[0], q.pos[1], q.yaw, 0.), 2) for q in T_}
    for _ in range(rounds):
        moved = 0.
        for i, a in enumerate(T_):
            for b in T_[i + 1:]:
                A, B = a.foot(), b.foot(); best = None
                for P_ in (A, B):
                    for k in range(4):
                        (x0, y0), (x1, y1) = P_[k], P_[(k + 1) % 4]; l = math.hypot(x1 - x0, y1 - y0); n = ((y1 - y0) / l, (x0 - x1) / l); u, v = [x * n[0] + y * n[1] for x, y in A], [x * n[0] + y * n[1] for x, y in B]; d = max(u) - min(v)
                        if best is None or d < best[0]: best = (d, n)
                if best[0] <= tol + .01: continue
                d, n = best; s = (d - tol) / 2 * .6; moved = max(moved, s); a.pos = (a.pos[0] - n[0] * s, a.pos[1] - n[1] * s, a.pos[2]); b.pos = (b.pos[0] + n[0] * s, b.pos[1] + n[1] * s, b.pos[2])
        if moved < .002: break
    for q in T_: q.pos = (round(q.pos[0], 3), round(q.pos[1], 3), height(q.pos[0], q.pos[1], q.yaw, up[q.id]))
    return moved
MEANT = [                                                                     # (piece, piece, why they stand in each other): everything else that overlaps is a fault
    ("_RiverHouse_", "_RiverHouse_", "eaves of old houses that lean on each other, kept to 0.45 m by apart_town()"), ("^1211_BoulderChannel", "^1211_BoulderChannel", "sluice posts stand behind the banks, bank stones toothed into each other"),
    ("^1211_BoulderChannel_Bank", "^1216_LongGlasshouse", "bank stones lie against the foot wall"), ("^1216_LongGlasshouse", "^1216_LongGlasshouse", "bays share a post, the down pipe is clipped to it"), ("^1208_BeanRow", "^1216_LongGlasshouse", "soil strip and leaves reach the gable and the potting bench"),
    ("^1209_CaneRow", "^1209_CaneRow", "climbers of one row grow into each other"), ("^1116_StoneBridge", "^1116_StoneBridge", "stones of pier and arch toothed into each other"), ("^0197_Wisteria", "^0197_Wisteria", "one plant in two lengths"),
    ("^1378_MarketTent", "^0361_ProduceCrate", "crates under the counters: only the coarse collision bodies touch, the visible meshes are apart (pair_meshes.py)"), ("^0401_Handcart", "^1361_FieldCrate", "crates on the cart: the collision body of the cart is a closed box")]
def farm(P):
    L = O.Layout(P, "farm"); q = []; add = lambda k, x, y, z=0., w=0., g="farm", **o: q.append(L.put(k, (round(x, 3), round(y, 3), round(z, 3)), w, group=g, **o)) or q[-1]
    ch, line = channel(L, (-3.10, 7.10), -62., "ssr", "lss"); q += ch; HW = -79.; h0 = At(L, (3.4, 15.6, 0), HW); wx = lambda y: 3.4 + (15.6 - y) * cos(HW) / -sin(HW); h1 = At(L, (4.5, 29.4, -4.0), HW)          # foot of the glasshouse wall
    PATH = [(-30, 41), (-19, 28), (-10.7, 19.2), (-6.4, 15.6), (-3.8, 13.3), (-1.2, 12.2), (2.3, 12.9)]; DOOR = [(2.3, 14.5), (2.9, 11.6), (3.95, 6.2), (5.0, 1.0)]
    yb = lambda x: ip(x, [-60, -40, -26, -10, 5, 14, 30], [58, 55, 50, 46, 38, 37, 40]); xs = lambda y: ip(y, [58, 72, 110, 200, 330, 420, 700], [4, -18, -30, -60, -110, -160, -330]); ARM = [(9, 40), (10, 64), (28, 71), (75, 74)]
    def off(h, l, x, y):
        """Distance from the floor of a glasshouse of length l."""
        a, c = x - h.o[0], y - h.o[1]; u, v = h.c * a + h.s * c, -h.s * a + h.c * c; return math.hypot(max(-u, 0, u - l), max(-v, 0, v - 6.2))
    def g(x, y):
        """Height of the land."""
        n = .10 * math.sin(x * .31 + 1) * math.sin(y * .23) + .05 * math.sin(x * .9) * math.sin(y * .7 + 2); t = y + .10 * max(0, -x - 4); f = ip(t, [0, 7.5, 12, 16, 20, 30, 47, 60], [0, 0, -.85, -2.0, -2.9, -4.3, -5.0, -5.4])
        dw = wx(min(y, 24)) - x; f = f * sm(.6, 5.5, off(h0, 15, x, y)); d1 = off(h1, 6, x, y); f = f + (-4.0 - f) * sm(3.6, .5, d1); d, _ = seg(x, y, line); f = f + (0 - f) * sm(5.5, 2.3, d); k = 1.6 * math.sin(x * .13 + 1) + .7 * math.sin(x * .41)
        near = f + n * sm(9, 16, y) - 5.5 * sm(-3.5, 5.5, y + k - yb(x)) - 8 * sm(-33, -45, x + .12 * (y - 45))
        if y > 26: near = min(near, f + n) if x < 20 else near
        i = min((x - xs(y)) * .85, y - 57.5 + k * .6); far = -10.5 + 6.0 * sm(-3, 3.5, i) + .095 * max(0, i - 24) + .10 * max(0, x - 26) + n if y > 40 else -20; right = -4.6 + .26 * max(0, x - 21) + n - 6 * sm(2, -3, x - 19) if y > 30 else -20
        z = max(near, far, right); a, _ = seg(x, y, ARM); z = min(z, -8.2 + 5.2 * sm(6.0, 10.5, a) + 40 * sm(10.4, 11.5, a)) if y > 44 else z
        for bx, by, r, h in ((-12, 52, 4.6, .50), (-7, 55.5, 3.2, .38), (-2.5, 57, 4.2, .55), (6, 45.5, 3.4, .40)): z = max(z, W + h - 1.9 * (math.hypot((x - bx) * .62, y - by) / r) ** 2)
        for bx, by in ((-.9, 62.2), (21.6, 61.6)): z = max(z, -2.62 - .35 * max(0, math.hypot(x - bx, y - by) - 2.6) - 1.5 * max(0, (x - 1.2 if bx < 0 else 19.6 - x))) if math.hypot(x - bx, y - by) < 9 else z          # ramps to the bridge
        return round(min(z, -1.45) if d < 1.22 else z, 3)
    # glasshouse: level, its far gable where the picture has it
    row = {0: "VentBay3m", 1: "Bay3m", 2: "DoorBay3m", 3: "VentBay3m", 4: "Bay3m"}; b = {i: h0.put(G_ + row[i], 3 * i, 0, 0, 0, "glass") for i in range(5)}; h0.put(G_ + "Gable", 0, 0, 0, 0, "glass"); a = b[2].link("door leaf open")[0]; L.put(G_ + "DoorLeaf", tuple(a), b[2].yaw, group="glass")
    [h0.put("1208_BeanRow_GlasshouseDense3m", 3 * i, y, 0, 0, "glass") for i in range(5) for y in (2.1, 4.1) if not (i == 2 and y < 3)]; h0.put(G_ + "PottingBench", 7.9, 1.9, 0, 0, "glass"); h0.put("1361_FieldCrate_YoungGreens", 6.55, -.62, 0, 4, "glass"); h0.put("1361_FieldCrate_YoungGreens", 2.0, -.52, 0, 5, "glass"); h0.put("1361_FieldCrate_YoungGreensOnTop", 2.92, -.55, 0, -2, "glass"); h0.put("0774_ClayPot_DoorShrub", .3, -.8, 0, 40, "glass")
    h0.put(G_ + "DownPipe", 9.0, -.02, 2.32, 0, "glass"); q += h0.q; [h1.put(G_ + "Bay3m", 3 * i, 0, 0, 0, "glass") for i in range(2)]; h1.put(G_ + "Gable", 0, 0, 0, 0, "glass"); q += h1.q          # a second house on the lower terrace
    # chard in rows beside the channel, falling with the land
    A = -30.; at = lambda u, v: (cos(A) * u - sin(A) * v, sin(A) * u + cos(A) * v); clear = lambda x, y, m=2.15: seg(x, y, line)[0] > m; pth = lambda x, y, m=1.5: seg(x, y, PATH)[0] > m; r = random.Random(86)
    def rows(k, v0, dv, n, u0, u1, length, ok, w=A, at=at, lift=0., fill=(), sc=1.):
        """Rows of 4 m pieces along w on every line v0 + dv * i, as many as fit between the borders; what is left over at both ends gets single plants."""
        for i in range(n):
            v = v0 + dv * i; U = [u0 + .2 * j for j in range(int((u1 - u0) / .2) + 1)]; runs, cur = [], None
            for u in U + [None]:
                if u is not None and ok(*at(u, v)): cur = [cur[0] if cur else u, u]
                elif cur: runs.append(cur); cur = None
            for a_, c_ in runs:
                m = int((c_ - a_ + .1) // length); u = a_ + (c_ - a_ - m * length) * r.uniform(.25, .75); ends = [a_ + .25, u - .25], [u + m * length + .25, c_ - .1]
                for j in range(m): a, c = at(u, v), at(u + length, v); add(k[i % len(k)], a[0], a[1], (g(*a) + g(*c)) / 2 - (g(*c) - g(*a)) / 2 + lift, w, "crops", pitch=round(math.degrees(math.atan2(g(*c) - g(*a), length)), 2), scale=sc); u += length
                for p0, p1 in ends if fill else ():
                    t = p0
                    while t < p1 + .15: x, y = at(t + r.uniform(-.06, .06), v + r.uniform(-.07, .07)); add(r.choice(fill), x, y, g(x, y) - .01, r.uniform(0, 360), "crops", scale=round(r.uniform(.78, 1.1), 2)); t += r.uniform(.46, .58)
    CP = tuple("1207_ChardPlant_" + q_ for q_ in ("RedRibs", "BroadGreen", "BroadGreen")); rows(("1207_ChardRow_RuffledMix4m",), 5.95, .93, 9, -11.5, 6.5, 4., lambda x, y: clear(x, y, 2.05) and x < wx(y) - 1.55 and pth(x, y, 1.35) and y > 1.6, lift=-.01, fill=CP)
    [add("1210_FieldStake_SplitChestnut", x, y, g(x, y), w, "crops") for x, y, w in ((.27, 5.75, 10), (.95, 13.6, 70), (1.75, 11.9, 130), (-1.0, 13.3, 200), (2.0, 10.2, 250))]
    # vines and beans in long rows down the slope behind the path
    A2 = 132.; at2 = lambda u, v: (.6 + cos(A2) * u + sin(A2) * v, 16.0 + sin(A2) * u - cos(A2) * v); rows(("1209_CaneRow_SplitStakesDense4m", "1207_BushBeanRow_InFlower4m", "1209_CaneRow_SplitStakesDense4m"), 0., 1.40, 14, -6, 40, 4. * .76, lambda x, y: pth(x, y, 1.6) and y < min(yb(x) - 5.5, 36) and x < wx(min(y, 22)) - (2.2 if y < 31 else -4) and x > -33 and g(x, y) > W + 1., A2, at2, sc=.76)
    hx, hy = -6.35, 15.55; add("0401_Handcart", hx, hy, g(hx, hy) - .02, 12, "path"); [add("1361_FieldCrate_YoungGreens", hx + .25 + d, hy + e, g(hx, hy) + .636, 12, "path") for d, e in ((-.35, -.02), (.40, .0))]
    # pear tree, flowers and grass at the near left edge
    add("0166_PearTree_LongLimb", -3.95, 5.0, g(-3.95, 5.0) - .04, 8, "trees")
    for k, x, y, w in (("1193_PurpleSpikes_BankClump", -4.05, 5.75, 0), ("1193_PurpleSpikes_BankClump", -4.75, 5.6, 110), ("1193_PurpleSpikes_BankClump", -4.9, 6.5, 220), ("1200_GreenMeadow_WhiteUmbels", -3.05, 4.05, 20), ("1200_GreenMeadow_WhiteUmbels", -4.4, 4.6, 140), ("1200_GreenMeadow_WhiteUmbels", -5.6, 6.6, 250), ("1200_FullMeadow_3m", -6.5, 5.2, 70), ("1200_FullMeadow_3m", -7.2, 7.6, 170), ("1200_GreenMeadow_WhiteUmbels", -8.4, 9.2, 30)): add(k, x, y, g(x, y) - .03, w, "plants")
    # market on the near bank, walk over the river, market on the far bank
    TENT = ("1378_MarketTent_PitchedCream", "1378_MarketTent_LeanToCream")
    for x, y, w, k in ((-30.4, 46.2, 14, 0), (-26.9, 45.6, 6, 1), (-33.95, 47.7, 24, 1), (-27.9, 41.9, 98, 0), (-20.2, 75.4, 8, 0), (-16.0, 75.7, -4, 0), (-12.6, 74.6, -8, 1), (-9.0, 75.2, 0, 0)): add(TENT[k], x, y, g(x, y), w, "market")
    [add(k, x, y, g(x, y) + z, w, "market") for k, x, y, z, w in (("0361_PearCrate_Heaped", -26.6, 44.88, .80, 6), ("0361_PearCrate_Heaped", -30.2, 45.2, .82, 14), ("0361_ProduceCrate", -24.8, 44.45, 0, 20), ("0361_ProduceCrate", -28.7, 44.1, 0, -10), ("0361_ProduceCrate", -14.45, 72.75, 0, 0), ("0361_ProduceCrate", -10.9, 73.0, 0, 10))]
    s_, d_ = (-25.6, 50.4), 69.; n = 5; zd = -4.15
    for i in range(n): x, y = s_[0] + 5 * i * cos(d_), s_[1] + 5 * i * sin(d_); add(T_ + "Span5m", x, y, zd, d_, "walk"); i and add(T_ + ("BentBraced" if i % 2 else "Bent"), x, y, zd, d_, "walk")
    # stone bridge over the side arm
    b = add(B_ + "RiverSpan9m", .6, 62.4, -2.55, -2, "bridge"); i_ = L.join(B_ + "RiverPier", "start", b, "end", "bridge"); q.append(i_); q.append(L.join(B_ + "RiverSpan9m", "start", i_, "end", "bridge"))
    # stone houses along the bank, then the row that follows the shore into the distance
    H = lambda k, x, y, w=0., dz=0.: add({"L": "1009_RiverHouse_ShutteredLoft", "G": "1007_RiverHouse_ClayGable", "P": "1009_RiverHouse_PaleTall", "S": "1007_RiverHouse_LeanToShop", "T": "1008_RiverHouse_TwoRoofs"}[k], x, y, round(max(g(x, y), g(x + 5 * cos(w), y + 5 * sin(w)), W + 1.5) + .18 + dz, 2), w, "town")
    [H(*p) for p in (("L", 3.4, 80.5, 2), ("T", 15.8, 81.5, -4), ("S", 28.6, 83.0, -8), ("P", -4.2, 84.5, -8), ("G", -14.6, 90.0, -24), ("G", 7.0, 97.0, 4, 1.4), ("P", 19.4, 97.0, -4, 1.6), ("L", 27.4, 98.0, -10, 1.4), ("T", -6.0, 101.0, -12, 1.0), ("L", 14.0, 112.0, 0, 2.2), ("G", 27.5, 113.0, -6, 2.4))]
    y = 101.
    for i, k in enumerate("LPSTGPLSTPGLPT"): x = xs(y) + 5.5; w = -58 - 4 * (i % 3); H(k, x, y, w); H("PGTLS"[i % 5], x + 15, y + 6, w, 1.8); y += 11.8
    apart_town(L, lambda x, y, w, dz: round(max(g(x, y), g(x + 5 * cos(w), y + 5 * sin(w)), W + 1.5) + .18 + dz, 2), g)
    [add("1009_FarTown_QuayRow72m", xs(y) + 6 + 13 * j, y, W + 2.8 + 2.4 * j, -62, "town") for y in (285., 355.) for j in (0, 1)]; add("1094_FarHarbour_ShipHall", -134, 352, W + 1.2, -20, "harbour"); add("1093_FarHarbour_Crane_JibUp", -158, 345, W + 1.4, 200, "harbour"); add("1093_FarHarbour_Crane_JibOut", -148, 330, W + 1.4, 150, "harbour"); add("1098_FarHarbour_Mole72m", -214, 372, W, 6, "harbour")
    [add("0197_Wisteria_" + k, x, y, z, w, "plants", scale=s) for k, x, y, z, w, s in (("Run2m", 16.2, 81.40, .2, -4, 1.4), ("Run2m", 18.9, 81.20, .2, -4, 1.4), ("HangingFlowers", 17.2, 81.2, -.2, -4, 2.), ("HangingFlowers", 19.8, 81.0, -.1, -4, 2.))]
    # hills
    [add(k, x, y, z, w, "hills", scale=s) for k, x, y, z, w, s in (("1140_FarHill_RockyRidge380m", 214, 150, -3, -24, .92), ("1140_FarHill_WoodedRidge420m", 105, 570, -5, 186, 1.0), ("1140_FarHill_RockyScrub260m", 118, 210, -4, -10, .78), ("1140_FarHill_WoodedTrees300m", -120, 760, -8, 14, 1.3), ("1140_FarHill_Fields280m", -420, 1250, -12, 10, 2.2))]
    [add("1162_FarTrees_LeafySlope60m", x, y, g(x, y) - 1.0, w, "trees") for x, y, w in ((62, 118, -12), (34, 140, 8), (92, 104, -30))]
    clr = lambda x, y, m: all(abs(x - p.pos[0] - 4) > m or abs(y - p.pos[1] - 3) > m for p in L.items if p.group in ("town", "bridge", "market"))
    q += rocks(L, g, 34, 44, (22, 40, 88, 112), lambda x, y, h: h > W + 1.2 and clr(x, y, 7), ("0662_SlimYoungOak", "0162_MatureBroadOak", "0171_WetlandShrub", "1161_LyingCoastOak"), (.85, 1.2), .1, "trees", 6.)
    q += rocks(L, g, 26, 45, (-22, 30, 21, 62), lambda x, y, h: W + .5 < h < W + 2.6 and clr(x, y, 4) and x < 20, ("0171_WetlandShrub", "0171_WetlandShrub", "1200_FullMeadow_3m", "0186_ReedCluster"), (.8, 1.35), .1, "trees", 2.2) + rocks(L, g, 30, 46, (-24, 40, 12, 60), lambda x, y, h: W - .3 < h < W + .6, ("0183_DryGrassTuft", "1156_RiverStones_WaterWornGroup", "0186_ReedCluster", "0123_LimestoneBoulder"), (.8, 1.5), .06, "rocks", 1.5)
    [add(k, x, y, g(x, y) - .1, w, "trees", scale=s) for k, x, y, w, s in (("0171_WetlandShrub", -3.6, 57.0, 30, 1.9), ("0171_WetlandShrub", -1.6, 56.4, 130, 1.6), ("0171_WetlandShrub", -5.8, 57.6, 230, 1.6), ("0171_WetlandShrub", 3.3, 18.6, 70, 1.0), ("0171_WetlandShrub", 4.7, 19.4, 190, 1.1), ("0171_WetlandShrub", 2.4, 20.6, 300, .9), ("0662_SlimYoungOak", -1.5, 73.5, 0, .8), ("0171_WetlandShrub", -3.4, 66.5, 60, 1.7), ("0171_WetlandShrub", -.6, 67.6, 160, 1.9), ("0171_WetlandShrub", -6.2, 68.4, 260, 1.5), ("0171_WetlandShrub", -37.0, 52.5, 20, 1.6), ("0171_WetlandShrub", -34.5, 54.0, 120, 1.8), ("0662_SlimYoungOak", 24.6, 78.0, 90, .75))]
    # the bank that carries the near end of the stone bridge: grown over down to the water
    e_ = random.Random(8655)
    for k in range(34):
        a, r = math.radians(-168 + 156 * (k % 17 + e_.uniform(.1, .9)) / 17), (5.2 if k < 17 else 8.0) + e_.uniform(-.7, .7); x, y = -.9 + r * math.cos(a), 62.2 + r * math.sin(a)
        if g(x, y) < W + .12: continue
        n_, sc_, dz = (("0171_WetlandShrub", 1.1 + .7 * e_.random(), .12) if k % 3 == 0 else ("1200_FullMeadow_3m", 1.0 + .3 * e_.random(), .22) if k % 3 == 1 else ("0186_ReedCluster", 1.2 + .4 * e_.random(), .10)); add(n_, x, y, g(x, y) - dz, float(e_.uniform(0, 360)), "trees", scale=sc_)
    free = lambda x, y: clear(x, y, 2.0) and pth(x, y, 1.25) and seg(x, y, DOOR)[0] > .9 and x < wx(min(y, 24)) - .5 and not (y < 13.5 and clear(x, y, 2.4) and (lambda v: 6.0 < v < 14.6)(-sin(A) * x + cos(A) * y) and pth(x, y, 1.45) and x > -4.6 and x < wx(y) - 1.4)
    q += lawn(L, g, (-13, 1.5, 5, 19), free, 41, 1.75, M.GREEN[1:]) + lawn(L, g, (-32, 17, 4, 40), lambda x, y: free(x, y) and g(x, y) > W + 1.4 and (int(x * 3 + y * 5) % 3 == 0 or not pth(x, y, 3.2)), 43, 2.7, M.GREEN[1:]); L.allow(*q)
    x0, y0, st, nx, ny = -78., -10., .75, 236, 200; near_soil = lambda x, y: -4.9 < x < wx(y) - .2 and 5.3 < -sin(A) * x + cos(A) * y and y < 14.5 and clear(x, y, 1.9)
    z = [[g(x0 + i * st, y0 + j * st) for i in range(nx)] for j in range(ny)]; kind = [[0 if z[j][i] < W + .35 or not pth(x0 + i * st, y0 + j * st, 1.2) or seg(x0 + i * st, y0 + j * st, DOOR)[0] < 1.05 or near_soil(x0 + i * st, y0 + j * st) or (abs(x0 + i * st + 29) < 7 and abs(y0 + j * st - 45) < 4) else 1 for i in range(nx)] for j in range(ny)]
    land = dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "grass"], z=z, kind=kind); smoke = [(8, 84, 10, 5), (-8, 104, 9, -8), (22, 100, 11, 3)]; p = M.Place(L, (0, 0, 0), 0); [p.smoke(x, y, z_, w, .22) for x, y, z_, w in smoke]; L.allow_named(MEANT)
    return L, dict(sky=dict(SKY(214, 15, .62, 10.), fill=2.6), haze=HAZE(6000, 120, (.27, .23, .30)), swell=.22, water=W, water_colour=[.030, .085, .125], bed=W - 8, ground=[], ground_data=land, cameras=[dict(name="fields_and_river", eye=[0, 0, EYE], look=[0, 10, EYE - 1.62], lens=24, exposure=.6), dict(name="sluice", eye=[-.6, 3.6, 1.75], look=[-3.6, 8.2, -.25], lens=30, exposure=.6)])
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--out", default=""); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); os.chdir(HERE)
    L, view = farm(P); M.amber(view); f = os.path.join(HERE, "validation", "scenes", "farm"); os.makedirs(f, exist_ok=True); json.dump(view.pop("ground_data"), open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"; view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/")
    D = L.write(f, {}, dict(view=view)); print("farm:", D["placed"], "pieces,", D["triangles"], "triangles, passed", D["passed"])
    if not a.no_pictures:
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_farm_%s.png" % os.path.basename(q)[5:-4]))
    sys.exit(not D["passed"])
