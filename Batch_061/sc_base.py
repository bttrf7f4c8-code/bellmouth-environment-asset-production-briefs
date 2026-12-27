"""Shared parts for schools, clinics and halls in use, well kept and repaired (ORRA-1841 to 2860): lesson boards, printed charts, slates, papers, chairs, enamelled iron, tiles.

Rooms: z = 0 is the floor, y = 0 the wall face, the room side looks to -Y (Unreal: +Y)."""
from ws_base import *
from orra_market import _lathe_uv
CAT = "Education, medicine and community"
SV = dict(az=-118, eye=1.45, fill=.80)
VW = dict(step=(.20, .06, .06), r=.004, amp=.0003, chips=.0006, grime=.24)                       # varnished, cared for
ENAM = tint_instance(CREAM, "White", (1.22, 1.26, 1.32), False)                                  # white enamelled iron and ware
BUFF, SAGEP, ROSEP = tint_instance(PAPER, "Buff", (1.16, .98, .70), False), tint_instance(PAPER, "Sage", (.80, .98, .82), False), tint_instance(PAPER, "Rose", (1.18, .82, .72), False)

# ------------------------------------------------------------------ two new pictures
def _pen(h, k=1.):
    y, x = np.mgrid[0:h, 0:h].astype(np.float32) / h; ink = np.zeros((h, h), np.float32)
    def put_(d, w): np.maximum(ink, sstep(w, w * .45, d), out=ink)
    def seg(a, b, w=.004): t = np.clip(((x - a[0]) * (b[0] - a[0]) + (y - a[1]) * (b[1] - a[1])) / max(1e-9, (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2), 0, 1); put_(np.hypot(x - a[0] - (b[0] - a[0]) * t, y - a[1] - (b[1] - a[1]) * t), w * k)
    def poly(P, w=.004, close=False): P = list(P); [seg(a, b, w) for a, b in zip(P[:-1], P[1:])]; seg(P[-1], P[0], w) if close else None
    def ring(c, r, w=.004, a0=0., a1=0.): m = np.abs(np.hypot(x - c[0], y - c[1]) - r); a = np.mod(np.arctan2(y - c[1], x - c[0]) - a0, 2 * np.pi); put_(np.where((a1 == a0) | (a < a1 - a0), m, 9.), w * k)
    def scrawl(x0, x1, yy, sd, amp=.006, w=.0022): xs = np.linspace(x0, x1, int((x1 - x0) * 90) + 2); g = np.random.default_rng(sd); q = [(u, yy + amp * (math.sin(u * 210 + sd) * .6 + math.sin(u * 337 + 2 * sd) * .5)) for u in xs]; gate = [math.sin(u * 60 + sd) > -.80 for u in xs]; [seg(a, b_, w) for a, b_, o in zip(q[:-1], q[1:], gate) if o]
    return x, y, ink, seg, poly, ring, scrawl
def tex_lessons(out, n=2048):
    """Four chalk lessons, one per quadrant of 0.9 m: a leaf and its veins; low sun, planet and twilight line; numbers as dots and shapes; pulley and lever. No letters."""
    h = n // 2; ck = np.zeros((n, n), np.float32); C = lambda t, r, c, s=1.: [(c[0] + r * math.cos(a) * s, c[1] + r * math.sin(a)) for a in t]
    x, y, q, seg, poly, ring, scr = _pen(h); L = [(.50 + .19 * math.sin(math.pi * t) ** .8 * (1 - .25 * t) * k, .82 - .62 * t) for k, T in ((1, np.linspace(0, 1, 26)), (-1, np.linspace(1, 0, 26))) for t in T]; poly(L, .0045); seg((.50, .95), (.50, .21), .005)
    for i in range(7): t = .10 + .115 * i; w = .185 * math.sin(math.pi * (t + .10)) ** .8 * (1 - .25 * t) * .9; [seg((.50, .82 - .62 * t), (.50 + k * w, .82 - .62 * (t + .11)), .0032) for k in (-1, 1)]
    [(seg((.72, yy), (.84, yy - .02), .003), scr(.85, .96, yy - .02, i + 3)) for i, yy in enumerate((.30, .50, .72))]; [(seg((.28, yy), (.16, yy - .02), .003), scr(.04, .15, yy - .02, i + 9)) for i, yy in enumerate((.40, .64))]; scr(.30, .70, .09, 5, .010, .0036); ck[:h, :h] = q
    x, y, q, seg, poly, ring, scr = _pen(h); ring((.17, .52), .075, .005); [seg((.17 + .095 * math.cos(a), .52 + .095 * math.sin(a)), (.17 + .135 * math.cos(a), .52 + .135 * math.sin(a)), .004) for a in np.arange(12) * math.pi / 6]; ring((.68, .52), .20, .005); poly([(.68, .32), (.655, .38), (.645, .52), (.655, .66), (.68, .72)], .006); [seg((.70 + .012 * (i % 2), .36 + .032 * i), (.68 + math.sqrt(max(0, .19 ** 2 - (.36 + .032 * i - .52) ** 2)), .36 + .032 * i), .0026) for i in range(11)]
    [(seg((.33, yy), (.44, yy), .0034), poly([(.42, yy - .013), (.44, yy), (.42, yy + .013)], .0034)) for yy in (.42, .52, .62)]; ring((.655, .47), .011, .006); seg((.655, .47), (.55, .22), .003); scr(.42, .66, .19, 21); scr(.08, .27, .74, 22); scr(.25, .75, .09, 23, .010, .0036); scr(.50, .86, .82, 24); ck[:h, h:] = q
    x, y, q, seg, poly, ring, scr = _pen(h)
    for i, m in enumerate((1, 2, 3, 4)): [ring((.10 + .20 * i + .036 * (c_ - r_ / 2), .34 - .034 * (m - 1 - r_)), .004, .014) for r_ in range(m) for c_ in range(r_ + 1)]; [seg((.07 + .20 * i + .018 * j, .41), (.07 + .20 * i + .018 * j, .46), .0036) for j in range(m)]
    poly([(.08, .60), (.26, .60), (.26, .78), (.08, .78)], .0045, True); poly([(.36, .78), (.56, .78), (.46, .60)], .0045, True); ring((.74, .69), .09, .0045); seg((.74, .69), (.83, .69), .003); seg((.08, .60), (.26, .78), .003); scr(.10, .24, .85, 31); scr(.38, .54, .85, 32); scr(.66, .82, .85, 33); seg((.04, .52), (.93, .515), .0034); scr(.06, .60, .12, 34, .010, .0036); ck[h:, :h] = q
    x, y, q, seg, poly, ring, scr = _pen(h); seg((.10, .14), (.52, .14), .006); [seg((.12 + .05 * i, .14), (.15 + .05 * i, .10), .003) for i in range(8)]; ring((.31, .28), .075, .005); ring((.31, .28), .012, .005); seg((.31, .14), (.31, .28), .004); seg((.235, .28), (.235, .62), .004); poly([(.17, .62), (.30, .62), (.30, .76), (.17, .76)], .005, True); seg((.385, .28), (.46, .60), .004); poly([(.445, .575), (.46, .60), (.473, .572)], .0036)
    seg((.56, .70), (.95, .62), .006); poly([(.72, .67), (.68, .76), (.76, .76)], .0045, True); poly([(.56, .60), (.64, .585), (.65, .675), (.57, .69)], .0045, True); seg((.93, .44), (.93, .60), .004); poly([(.915, .575), (.93, .60), (.945, .575)], .0036); scr(.60, .88, .84, 41); scr(.56, .90, .24, 42); scr(.56, .80, .31, 43); ck[h:, h:] = q
    lo, mid, fine = fbm(n, 3, 3, 5, 6101), fbm(n, 12, 12, 5, 6102), fbm(n, 300, 300, 2, 6103); wipe = sstep(-.05, .45, fbm(n, 3, 14, 4, 6104) + .3 * lo); grain = np.clip(.74 + .9 * fbm(n, 380, 380, 2, 6105), 0, 1); one = np.ones((n, n, 3)); rgb = ramp(np.clip(.4 + .3 * lo + .2 * mid + .08 * fine, 0, 1), [(0, (.046, .060, .056)), (.6, (.080, .100, .094)), (1, (.125, .150, .142))]); rgb = mix(rgb, col(.33, .35, .33) * one, wipe * .20); rgb = mix(rgb, col(.78, .76, .70) * one, np.clip(ck * grain, 0, 1) * .92)
    finish(out, "SlateLessons", 1.8, rgb, ck * grain * .25 + mid * .12, .62 + .25 * np.clip(ck + wipe * .4, 0, 1), ao_px=(2, 4))
def tex_charts(out, n=2048):
    """Four printed charts, one per quadrant of 0.6 m: fish, a bay with soundings, knots, open rings for testing the eyes. No letters."""
    h = n // 2; lo, mid, fine = fbm(h, 3, 3, 5, 6111), fbm(h, 20, 20, 4, 6112), fbm(h, 220, 220, 2, 6113); base = ramp(np.clip(.55 + .22 * lo + .10 * mid + .05 * fine, 0, 1), [(0, (.52, .43, .29)), (.5, (.70, .62, .46)), (1, (.79, .72, .57))]).astype(np.float32); R_ = np.zeros((n, n, 3), np.float32); one = np.ones((h, h, 3), np.float32); INK = col(.10, .085, .07)
    def close_(q, rgb, seg, poly): poly([(.035, .035), (.965, .035), (.965, .965), (.035, .965)], .0030, True); poly([(.048, .048), (.952, .048), (.952, .952), (.048, .952)], .0016, True); return mix(rgb, INK * one, q * .86)
    x, y, q, seg, poly, ring, scr = _pen(h); rgb = base.copy()
    for i, (cx, cy, L, H, c_) in enumerate(((.33, .22, .20, .072, (.30, .40, .42)), (.64, .41, .19, .055, (.50, .30, .19)), (.34, .61, .21, .090, (.42, .43, .31)), (.63, .81, .20, .058, (.34, .34, .40)))):
        u = (x - cx) / L; v = (y - cy) / H; body = (np.abs(v) < np.sqrt(np.clip(1 - np.abs(u + .1) ** 2.2, 0, 1)) * (1 - .25 * u)) & (np.abs(u + .1) < 1); tail = (u > .80) & (u < 1.22) & (np.abs(v) < (u - .74) * 1.9); fin = (np.abs(u + .02) < .42) & (v < 0) & (v > -1.42 + .55 * np.abs(u + .30)) & (v < -.80); m = body | tail | fin; rgb = np.where(m[..., None], rgb * .25 + col(*c_) * (.85 + .35 * np.clip(v, -1, 1))[..., None] * .9, rgb); P = [(cx + L * (t - .1), cy - H * math.sqrt(max(0, 1 - abs(t) ** 2.2)) * (1 - .25 * (t - .1))) for t in np.linspace(-1, .93, 24)]; Q = [(a, 2 * cy - b_) for a, b_ in P]; poly(P, .0028); poly(Q, .0028); poly([P[-1], (cx + L * 1.22, cy - H * .9), (cx + L * 1.08, cy), (cx + L * 1.22, cy + H * .9), Q[-1]], .0028); ring((cx - L * .80, cy - H * .12), .007, .004); ring((cx - L * .95, cy), L * .42, .0026, -.55, .55); poly([(cx + L * t_, cy + H * (-1.42 + .55 * abs(t_ + .30))) for t_ in np.linspace(-.44, .40, 9)], .0026); [seg((cx + L * t_, cy - H * .92), (cx + L * (t_ + .03), cy + H * (-1.38 + .55 * abs(t_ + .30))), .0018) for t_ in np.linspace(-.38, .32, 7)]; scr(cx - .10, cx + .12, cy + H + .035, 50 + i)
    R_[:h, :h] = close_(q, rgb, seg, poly)
    x, y, q, seg, poly, ring, scr = _pen(h); d = y - (.30 + .16 * np.sin(x * 5.2 + .6) + .05 * np.sin(x * 17)) + .10 * fbm(h, 6, 6, 4, 6114); land = d < 0; rgb = np.where(land[..., None], base * col(.86, .84, .62), mix(base, col(.40, .52, .52) * one, np.clip(d * 1.6, 0, .72) * .75)); np.maximum(q, sstep(.0050, .0020, np.abs(d)), out=q); [np.maximum(q, .6 * sstep(.0030, .0012, np.abs(d - k)) * (np.sin((x + y) * 190) > -.2), out=q) for k in (.10, .22, .36)]; g = np.random.default_rng(6115)
    for i in range(46): a, b_ = g.uniform(.08, .92), g.uniform(.10, .90); [ring((a + .008 * j, b_), .0025, .0028) for j in range(1 + i % 3)] if d[int(b_ * h), int(a * h)] > .05 and math.hypot(a - .22, b_ - .78) > .15 else None
    c = (.22, .78); ring(c, .092, .0022); ring(c, .060, .0016); [poly([(c[0] + r0 * math.cos(a), c[1] + r0 * math.sin(a)), (c[0] + .018 * math.cos(a + .785), c[1] + .018 * math.sin(a + .785)), (c[0] + .018 * math.cos(a - .785), c[1] + .018 * math.sin(a - .785))], .0026, True) for a, r0 in [(i * math.pi / 2, .105) for i in range(4)]]; P = [(.30, .30 + .16 * math.sin(.3 * 5.2 + .6) + .05), (.44, .66), (.66, .74), (.93, .60)]; red = np.zeros((h, h), np.float32)
    for a, b_ in zip(P[:-1], P[1:]): t = np.clip(((x - a[0]) * (b_[0] - a[0]) + (y - a[1]) * (b_[1] - a[1])) / ((b_[0] - a[0]) ** 2 + (b_[1] - a[1]) ** 2), 0, 1); red = np.maximum(red, sstep(.0040, .0018, np.hypot(x - a[0] - (b_[0] - a[0]) * t, y - a[1] - (b_[1] - a[1]) * t)) * (np.sin(t * 70) > -.3))
    rgb = mix(rgb, col(.45, .12, .07) * one, red * .9); R_[:h, h:] = close_(q, rgb, seg, poly)
    x, y, q, seg, poly, ring, scr = _pen(h); rgb = base.copy()                                                                                                    # knots as thick ropes, later turns drawn over earlier ones
    K = [lambda t: (.26 + .13 * math.sin(t), .27 + .075 * math.sin(2 * t)), lambda t: (.72 + .055 * (math.sin(t) + 2 * math.sin(2 * t)), .28 + .055 * (math.cos(t) - 2 * math.cos(2 * t))), lambda t: (.27 + .11 * math.cos(3 * t) * (.55 + .45 * math.cos(2 * t)), .72 + .13 * math.sin(2 * t)), lambda t: (.71 + .15 * math.cos(t) * (1 - .45 * math.cos(4 * t)) * .8, .72 + .12 * math.sin(3 * t) * .9)]
    for f, c_ in zip(K, ((.62, .47, .27), (.55, .25, .16), (.36, .45, .42), (.62, .47, .27))):
        T = np.linspace(0, 2 * np.pi, 121); S_ = 0.
        for i in range(120): a, b_ = f(T[i]), f(T[i + 1]); x0, x1, y0, y1 = [int(np.clip(v, 0, h)) for v in ((min(a[0], b_[0]) - .03) * h, (max(a[0], b_[0]) + .03) * h, (min(a[1], b_[1]) - .03) * h, (max(a[1], b_[1]) + .03) * h)]; X_, Y_ = x[y0:y1, x0:x1], y[y0:y1, x0:x1]; L2 = max(1e-9, (b_[0] - a[0]) ** 2 + (b_[1] - a[1]) ** 2); t = ((X_ - a[0]) * (b_[0] - a[0]) + (Y_ - a[1]) * (b_[1] - a[1])) / L2; dd = ((X_ - a[0]) * (b_[1] - a[1]) - (Y_ - a[1]) * (b_[0] - a[0])) / math.sqrt(L2); o = math.hypot(b_[0] - a[0], b_[1] - a[1]); S_ += o; m = (np.abs(dd) < .0165) & (t > -.35) & (t < 1.35); sh = np.where(np.abs(dd) < .0140, 1.08 - .40 * (dd / .0140) ** 2 - .42 * (np.abs(((S_ + (t - 1) * o + dd * .9) / .017) % 1 - .5) < .10), .16); rgb[y0:y1, x0:x1] = np.where(m[..., None], col(*c_) * sh[..., None], rgb[y0:y1, x0:x1])
    [scr(a, a + .22, b_, 60 + i) for i, (a, b_) in enumerate(((.15, .43), (.61, .47), (.16, .90), (.60, .90)))]; R_[h:, :h] = close_(q, rgb, seg, poly)
    x, y, q, seg, poly, ring, scr = _pen(h); rgb = base * col(1.10, 1.12, 1.16); g = np.random.default_rng(6116); yy = .155
    for i, r in enumerate((.075, .052, .037, .026, .018, .0125, .009)):
        k = 1 + i
        for j in range(k): a = g.integers(0, 4) * math.pi / 2 + .32; ring((.5 + (j - (k - 1) / 2) * r * 3.1, yy), r, r * .28, a, a + 2 * math.pi - .64)
        yy += r * 1.40 + .052
    seg((.10, yy + .03), (.90, yy + .03), .0024); scr(.30, .70, yy + .075, 77); R_[h:, h:] = close_(q, rgb, seg, poly); finish(out, "PrintedCharts", 1.2, np.clip(R_, .01, .92), np.tile(fine * .05, (2, 2)), .74 + .05 * np.tile(mid, (2, 2)), ao_px=(2, 4))
LESSON = register_material("M_BM_SlateLessons", 1.8, tex_lessons); CHART = register_material("M_BM_PrintedCharts", 1.2, tex_charts)
QUAD = lambda k, m=.02: ((k % 2) * .5 + m, (k // 2) * .5 + m, (k % 2) * .5 + .5 - m, (k // 2) * .5 + .5 - m)                            # crop of one quadrant, from the top left

# ------------------------------------------------------------------ boards and papers
def slate_panel(b, O, w, h, seed, crop, t=.010, along=X, up=Z, mat=LESSON):
    """Slate panel with a picture on its front: O = lower left corner, crop = (x0, y0, x1, y1) from the top left."""
    O, e, u = A(O, float), A(along, float), A(up, float); n = np.cross(e, u); x0, y0, x1, y1 = crop; V = A([O, O + e * w, O + e * w + u * h, O + u * h]); V = np.vstack([V, V - n * t]); F = A([(0, 1, 2, 3), (5, 4, 7, 6), (4, 5, 1, 0), (1, 5, 6, 2), (2, 6, 7, 3), (4, 0, 3, 7)]); f = [(x0, 1 - y1), (x1, 1 - y1), (x1, 1 - y0), (x0, 1 - y0)]; b_ = [(.008, .008), (.03, .008), (.03, .03), (.008, .03)]; return b.add(V, F, A([f] + [b_] * 5, float), vcol(V, seed, .3), mat)
def framed_slate(b, p, R, w, h, seed, crop, mat=LESSON, fw=.024, ft=.013, wood=OILED, corner=None):
    """Hand slate in a wooden frame. Local x = right, y = up, z = out of the writing face; origin = lower left corner on the back."""
    q = PBuf(); slate_panel(q, (fw * .7, fw * .7, ft * .62), w - fw * 1.4, h - fw * 1.4, seed, crop, ft * .40, X, Y, mat); K = {**IK, "r": .002}; [beam(q, (0, y, ft / 2), (w, y, ft / 2), fw, ft, wood, seed + i, **K) for i, y in enumerate((fw / 2, h - fw / 2))]; [beam(q, (x, fw, ft / 2), (x, h - fw, ft / 2), fw, ft * .94, wood, seed + 3 + i, up=Z, **K) for i, x in enumerate((fw / 2, w - fw / 2))]
    for x, y in ((0, 0), (w, 0), (0, h), (w, h)):
        if corner: sx, sy = (1 if x == 0 else -1), (1 if y == 0 else -1); block(q, (.034, .034, ft + .003), (x + sx * .015, y + sy * .015, ft / 2), mat=corner, seed=seed + 9, r=.002, step=.02, amp=0.)
    return b.merge(q.xform(R, A(p, float)))
def hang_sheet(b, O, w, h, quad, seed, mat=CHART, curl=.010, tilt=0., pin=True, yaw=0., bow_=0.):
    """Sheet on a wall that faces -Y: O = middle of its top edge."""
    q = PBuf(); u, v = np.linspace(-.5, .5, 7), np.linspace(0, 1, 9); G = A([[(x * w, -.0016 - curl * k ** 3 * (.6 + .8 * abs(x)) - bow_ * math.sin(math.pi * k), -k * h) for k in v[::-1]] for x in u]); sheet(q, G, mat, seed, .0007); x0, y0, x1, y1 = QUAD(quad, .012); _lathe_uv(q, lambda Q: np.stack([x0 + (x1 - x0) * (Q[..., 0] / w + .5), 1 - (y0 + (y1 - y0) * np.clip(-Q[..., 2] / h, 0, 1)) + Q[..., 1] * .05], -1)); q.xform(rot("y", tilt)).xform(rot("z", yaw), A(O, float)); b.merge(q)
    if pin: rnd(b, [(0, 0), (.0035, 0), (.0062, .003), (.004, .0065), (0, .0075)], A(O, float) + rot("z", yaw) @ rot("y", tilt) @ A([0, -.0015, -.012]), BRASS, seed, 10, axis=rot("z", yaw) @ -Y)
    return b
def flat_sheet(b, c, w, h, yaw, quad, seed, mat=PAPER, curl=.004):
    """Sheet lying on a table, top edge towards +Y before the turn; c = middle on the table."""
    q = PBuf(); u, v = np.linspace(-.5, .5, 9), np.linspace(-.5, .5, 9); g = seed % 7; G = A([[(x * w, y * h, .0008 + curl * (max(0, abs(x) * 2 - .5) ** 2 * (1 + math.sin(g + 3 * y)) + .6 * max(0, y * 2 - .6) ** 2)) for y in v] for x in u]); sheet(q, G, mat, seed, .0007); x0, y0, x1, y1 = QUAD(quad, .012); _lathe_uv(q, lambda Q: np.stack([x0 + (x1 - x0) * (Q[..., 0] / w + .5), 1 - (y0 + (y1 - y0) * (.5 - Q[..., 1] / h))], -1)); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def paper_stack(b, c, w, h, n, seed, mat=PAPER, quad=0, step=.004):
    g = np.random.default_rng(seed); c = A(c, float); [block(b, (w, h, step * .94), c + A([g.uniform(-.004, .004), g.uniform(-.004, .004), step * (i + .5)]), rot("z", g.uniform(-.06, .06)), (mat, BUFF)[(i * 5 + seed) % 7 == 0], key_seed(seed, i), r=.0008, step=.2, amp=0., grime=.2) for i in range(n)]; return flat_sheet(b, c + Z * (step * n), w, h, g.uniform(-.05, .05), quad, seed, mat, .002)
def lying_book(b, c, yaw, h, d, t, dye, seed):
    """Book lying flat; c = middle of its underside, h along X and d along Y before the turn."""
    q = PBuf(); book(q, (0, 0, t / 2), np.stack([Z, Y, -X], 1), h, d, t, dye, seed); P = np.concatenate(q.V); m = (P.min(0) + P.max(0)) / 2; return b.merge(q.xform(t=A([-m[0], -m[1], -P[:, 2].min()])).xform(rot("z", yaw), A(c, float)))
def book_pile(b, c, seed, n=4, yaw=0., S=(.215, .150)):
    g = np.random.default_rng(seed); z = 0.
    for i in range(n): t = g.uniform(.018, .034); lying_book(b, A(c, float) + Z * z, yaw + g.uniform(-.16, .16), S[0] * g.uniform(.88, 1.04), S[1] * g.uniform(.92, 1.04), t, int(g.integers(0, 7)), key_seed(seed, i)); z += t + .0004
    return z
def grid(nu, nv): i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing="ij"); a = (i * nv + j).ravel(); return np.stack([a, a + nv, a + nv + 1, a + 1], 1)
def open_book(b, c, R, w, h, seed, mat=PAPER, k_=0):
    """Open book on its back: c = middle of the spine underneath, local X = across the pages, Y = up the page. w = width of one page."""
    q = PBuf(); lobox(q, [(w * 2 + .012, h + .010, .0035)], [(0, 0, .00175)], np.eye(3), LEATHER, seed, 0., .3)
    for s in (-1, 1): u = np.linspace(0, 1, 12); z = .005 + .020 * np.sin(np.clip(u * 1.25, 0, 1) * np.pi) ** .8 * (1 - .35 * u) + .006 * (1 - u); G = A([[(s * (.002 + w * k), y, zz) for y in (-h / 2, 0, h / 2)] for k, zz in zip(u, z)]); G = G if s > 0 else G[::-1]; B0 = G.copy(); B0[..., 2] = .0036; nu, nv = 12, 3; V = np.vstack([G.reshape(-1, 3), B0.reshape(-1, 3)]); F = grid(nu, nv); m = nu * nv; F2 = F[:, ::-1] + m; e = []; idx = np.arange(m).reshape(nu, nv); ring = np.r_[idx[:-1, 0], idx[-1, :-1], idx[:0:-1, -1], idx[0, :0:-1]]; e = [(ring[i], ring[i] + m, ring[(i + 1) % len(ring)] + m, ring[(i + 1) % len(ring)]) for i in range(len(ring))]; F = np.vstack([F, F2, A(e)]); x0, y0, x1, y1 = QUAD((k_ + (s > 0)) % 4, .03); uv = np.stack([x0 + (x1 - x0) * ((V[:, 0] - (0 if s > 0 else -w)) / w), 1 - (y0 + (y1 - y0) * (.5 - V[:, 1] / h)) + V[:, 2] * .2], 1); q.add(V, F, uv[F], vcol(V, seed, .12), mat)
    return b.merge(q.xform(R, A(c, float)))
def pencil(b, p, yaw, seed, L=.17, mat=OCHRE, r=.0036): d = A([math.cos(yaw), math.sin(yaw), 0]); p = A(p, float) + Z * r; rod(b, p, p + d * L * .90, r, mat, seed, 6); return lathe(b, [(0, 0), (r * .98, 0), (r * .30, L * .085), (0, L * .10)], p + d * L * .90, d, 8, PINE, seed, closed=False)
def chalks(b, x0, x1, y, z, n, seed, mats=(ENAM, ENAM, OCHRE, SAGEL)):
    g = np.random.default_rng(seed); [rod(b, (x, y + g.uniform(-.004, .004), z + .0050), (x + g.uniform(.024, .062), y + g.uniform(-.006, .006), z + .0050), .0048, mats[i % len(mats)], key_seed(seed, i), 10) for i, x in enumerate(np.linspace(x0, x1, n))]; return b
def duster(b, c, yaw, seed): R = rot("z", yaw); c = A(c, float); block(b, (.125, .050, .022), c + Z * .011, R, KSLATE, seed, r=.006, step=.02, amp=.0012); return block(b, (.118, .040, .016), c + Z * .030, R, OILED, seed + 1, r=.004, step=.03, amp=.0002)
def quill(b, p, d, seed, L=.24): return feather(b, p, d, L, .030, seed)
def inkwell(b, c, seed, r=.024, H=.030, mat=GLAZE, full=True): vessel(b, c, r, H, .0035, mat, seed, prof=None, n=26); return rnd(b, [(0, 0), (r * .80, 0), (0, .0004)], A(c, float) + Z * H * .72, BLACKP, seed, 20) if full else b

# ------------------------------------------------------------------ furniture parts
def tile_field(b, O, e, u, L, H, seed, size=.105, mats=(ENAM, CREAMW, CREAMW, ENAM), line=None, t=.010, joint=.003, moss=0.):
    """Glazed wall tiles on a mortar bed: O = lower left, e = along, u = up; line = {row: material}."""
    O, e, u = A(O, float), unit(e), unit(u); n = np.cross(e, u); nx, ny = max(1, round(L / size)), max(1, round(H / size)); sx, sy = L / nx, H / ny; g = np.random.default_rng(seed); prism(b, [(0, 0), (L, 0), (L, H), (0, H)], (O + n * (t * .55), np.stack([e, u, n], 1)), t * .55, GRIT, seed); S_, P_ = [], []
    for j in range(ny):
        for i in range(nx): m = (line or {}).get(j) or mats[int(g.integers(0, len(mats)))]; lobox(b, [(sx - joint, sy - joint, t * .8)], [(0, 0, 0)], np.stack([e, u, n], 1), m, key_seed(seed, i, j), .0008, .12); b.V[-1] = b.V[-1] + O + e * (sx * (i + .5)) + u * (sy * (j + .5)) + n * (t * .62)
    return b
def class_chair(b, p, yaw, seed, h=.40, w=.36, d=.36, H=.74, mat=OILED, seat=None, K=UW, back=2, splay=.03):
    """Plain wooden chair, seat h high, front towards -Y before the turn."""
    q = PBuf(); s = lambda *k: key_seed(seed, *k); a, c = w / 2 - .022, d / 2 - .022
    for k in (-1, 1): beam(q, (k * (a + splay * .4), -c - splay * .4, 0), (k * a, -c, h - .016), .032, .032, mat, s("f", k), up=Y, **K); beam(q, (k * (a + splay * .3), c + splay, 0), (k * a, c, h), .032, .034, mat, s("r", k), up=Y, **K); beam(q, (k * a, c, h - .004), (k * a * .96, c + .070, H), .030, .032, mat, s("b", k), up=Y, **K); [beam(q, (k * (a + .008), -c - .004, z), (k * (a + .006), c + .016 * (1 - z / h), z), .018, .026, mat, s("s", k, z), **K) for z in (h * .36, h * .58)]
    [beam(q, (-a, y, h - .040), (a, y, h - .040), .020, .048, mat, s("ap", y), **K) for y in (-c, c)]; [beam(q, (k * a, -c, h - .040), (k * a, c, h - .040), .020, .048, mat, s("aq", k), **K) for k in (-1, 1)]; beam(q, (-a, .0, h * .36), (a, .0, h * .36), .018, .024, mat, s("cr"), **K)
    if seat != 0: slab(q, [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2 - .012, d / 2), (-w / 2 + .012, d / 2)], (A([0, 0, h + .018]), np.eye(3)), .020, seat or mat, s("se"), .006)
    for i in range(back): z = H - .055 - i * .125; y = c + .070 * (z - h) / (H - h); sweep(q, A([(x, y + .012 + .016 * (1 - (x / a) ** 2), z) for x in np.linspace(-a, a, 9)]), Z, -Y, .072 - .018 * i, .013, mat, s("bk", i))
    return b.merge(q.xform(rot("z", yaw), A(p, float)))
def satchel(b, p, yaw, seed, W=.30, H=.23, D=.085, mat=LEATHER, strap_=None, R=None):
    """School bag; p = middle of its bottom, flap towards -Y before the turn; strap_ = list of points of a loose strap (in the bag's own frame)."""
    q = PBuf(); s = lambda *k: key_seed(seed, *k); block(q, (W, D, H), (0, 0, H / 2), mat=mat, seed=s("b"), r=.018, step=.035, amp=.003, grime=.4); sheet(q, A([[(x, y - .003, z) for y, z in ((D / 2 - .012, H + .004), (0, H + .010), (-D / 2 + .004, H + .004), (-D / 2 - .003, H - .020), (-D / 2 - .005, H * .60), (-D / 2 - .004, H * (.40 + .06 * (2 * x / W) ** 2)))] for x in np.linspace(W / 2 - .004, -W / 2 + .004, 9)]), mat, s("f"), .004)
    for x in (-W * .27, W * .27): block(q, (.022, .004, H * .52), (x, -D / 2 - .010, H * .50), mat=BROWNL, seed=s("s", x), r=.001, step=.03, amp=0.); buckle(q, (x, -D / 2 - .012, H * .30), X, -Y, .030, s("k", x))
    sweep(q, A([(x, 0, H + .008 + .030 * math.sin(math.pi * (x / .12 + .5))) for x in np.linspace(-.06, .06, 9)]), Y, Z, .020, .005, BROWNL, s("h"))
    if strap_: tube(q, path(s("st"), strap_, 0, 24), .0055, BROWNL, 8, s("st"))
    return b.merge(q.xform(rot("z", yaw) if R is None else R, A(p, float)))
def etube(b, P, r, seed, mat=ENAM, n=None, seg=12): return tube(b, path(seed, P, 0, n or 14 * (len(P) - 1)), r, mat, seg, seed)
def reading_lamp(b, c, yaw, H, seed, mat=GREENGLZ, reach=.16, base=BRASS):
    """Table lamp: turned foot, bowed brass arm, shade that looks down; returns the point of the bulb."""
    q = PBuf(); rnd(q, [(0, 0), (.072, 0), (.076, .006), (.070, .014), (.030, .022), (.014, .040), (.010, .060), (0, .060)], (0, 0, 0), base, seed, 32); P = [(0, 0, .05), (0, 0, H * .62), (reach * .10, 0, H * .90), (reach * .55, 0, H), (reach, 0, H * .97), (reach * 1.02, 0, H * .90)]; tube(q, path(seed, P, 0, 34), .0062, base, 10, seed); shade(q, (reach * 1.02, 0, H * .90), (0, 0, -1), .085, .075, seed, mat); b.merge(q.xform(rot("z", yaw), A(c, float))); return A(c, float) + rot("z", yaw) @ A([reach * 1.02, 0, H * .90 - .07])
def ball_foot(b, p, seed, r=.020, mat=BRASS): return blob(b, A(p, float) + Z * r, (r, r, r), mat, seed, 2, 0.)
def bandage(b, c, r, w, seed, axis=Z, mat=GREYL):
    """Rolled bandage: a tight roll with a visible winding at both ends."""
    lathe(b, [(0, 0), (r * .30, .0010), (r * .55, .0002), (r * .80, .0010), (r * .97, 0), (r, .002), (r, w - .002), (r * .97, w), (r * .80, w - .0010), (r * .55, w - .0002), (r * .30, w - .0010), (0, w)], A(c, float), axis, 28, mat, seed, closed=False); return b
def globe_ball(b, c, R, seed, nu=48, nv=24, M=None, mat=GLOBE):
    """Study globe with its picture; the pole is local Z."""
    q = PBuf(); u, v = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1); V = A([(R * math.cos((k - .5) * np.pi) * math.cos((i - .5) * 2 * np.pi), R * math.cos((k - .5) * np.pi) * math.sin((i - .5) * 2 * np.pi), R * math.sin((k - .5) * np.pi)) for i in u for k in v]).reshape(nu + 1, nv + 1, 3); I = np.arange((nu + 1) * (nv + 1)).reshape(nu + 1, nv + 1); id_ = I.copy(); id_[-1] = id_[0]; id_[:, 0] = I[0, 0]; id_[:, -1] = I[0, -1]; F, U = [], []
    for i in range(nu):
        for k in range(nv):
            a = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]; t = [(u[p], v[r]) for p, r in a]
            if k == 0: a = [(i, 0), (i + 1, 1), (i, 1)]; t = [(u[i] + .5 / nu, 0), (u[i + 1], v[1]), (u[i], v[1])]
            elif k == nv - 1: a = a[:2] + [(i, k + 1)]; t = [(u[i], v[k]), (u[i + 1], v[k]), (u[i] + .5 / nu, 1)]
            f = [id_[p, r] for p, r in a]; F.append(f + [-1] * (4 - len(f))); U.append(t + [t[0]] * (4 - len(t)))
    F = A(F); used, inv = np.unique(F[F >= 0], return_inverse=True); G = np.full(F.shape, -1); G[F >= 0] = inv; P = V.reshape(-1, 3)[used]; q.add(P, G, A(U, float), vcol(P, seed, .08), mat); return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))

ROPETAR = tint_instance(ROPE, "Tarred", (.26, .24, .23))
# ------------------------------------------------------------------ repairs
def key_inlay(b, x, y, z, a, L, w, seed, mat=TNEW):
    """Double dovetail key let into a board, a hair proud of it; z = surface."""
    P = [(-L / 2, -w / 2), (-.10 * L, -w * .20), (.10 * L, -w * .20), (L / 2, -w / 2), (L / 2, w / 2), (.10 * L, w * .20), (-.10 * L, w * .20), (-L / 2, w / 2)]; return prism(b, P, (A([x, y, z + .0014]), rot("z", a)), .012, mat, seed, 0., grime=.2)
def inlay(b, x, y, z, a, L, w, seed, mat=TNEW, t=.012): return prism(b, [(-L / 2, -w / 2), (L / 2 - .4 * w, -w / 2), (L / 2, w * .1), (L / 2 - .3 * w, w / 2), (-L / 2, w / 2)], (A([x, y, z + .0012]), rot("z", a)), t, mat, seed, 0., grime=.2)
def crack_line(b, P, n, seed, w=.003, mat=CHAR):
    """Dark crack on a flat surface with normal n; P = points on it."""
    P = A(P, float); n = unit(n); q = path(seed, [tuple(p) for p in P], .0, 30); T_ = np.gradient(q, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; return sweep(b, q + n * .0005, np.cross(n, T_), np.tile(n, (30, 1)), w * (1 - .8 * np.abs(np.linspace(-1, 1, 30)) ** 3), .0010, mat, seed, 4, 2., 1.)
def foot_splice(b, x, y, z, w, z1, seed): return scarf(b, x, y, z, w, w, 0, z1, seed, L=w * 2.4)
def ink_spots(b, x, y, z, seed, n=5, R=.05):
    g = np.random.default_rng(seed); [stain(b, (x + g.uniform(-R, R), y + g.uniform(-R, R), z), g.uniform(.005, .016), g.uniform(.004, .013), key_seed(seed, i), BLACKP, .0004, 12) for i in range(n)]; return b
def marks(b, O, e, u, seed, n=6, s=.022):
    """Scratched-in pupils' marks: strokes, triangles and zigzags, no letters. O, e, u span the surface."""
    g = np.random.default_rng(seed); O, e, u = A(O, float), unit(e), unit(u); w = np.cross(e, u); f = lambda p: O + e * p[0] + u * p[1] + w * .0004; x = 0.
    for i in range(n):
        k = int(g.integers(0, 3)); h = s * g.uniform(.7, 1.3); P = ([(0, 0), (h * .5, h), (h, 0), (0, 0)], [(0, 0), (h * .3, h), (h * .6, 0), (h * .9, h)], [(0, h * .5), (h * .5, h), (h, h * .5), (h * .5, 0), (0, h * .5)])[k]; y = g.uniform(-s, s); [beam(b, f((x + p[0], y + p[1])), f((x + q[0], y + q[1])), .0014, .0009, CHAR, key_seed(seed, i, j), up=w, r=.0002, step=.05, amp=0.) for j, (p, q) in enumerate(zip(P[:-1], P[1:]))]; x += s * g.uniform(1.8, 3.2)
    return b
