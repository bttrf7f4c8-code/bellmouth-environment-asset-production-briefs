"""Pipe on the stone bridge (counterpart), wide louvred screens, mooring lines - near pieces of the concept pictures."""
from way_base import *
from way_tint import MAIN
from cs_paint import P_GREEN
from orra_rooms import strap_hinge
YB = 2.52                                                                                    # outer face of the stone bridge of Batch_027
FE = dict(r=.002, step=.14, amp=.0004, grime=.6)
WV = dict(refs=False, ring=False)
def flange_(b, c, d, r, R, seed, t=.034, n=10, bore=.20):
    d = unit(d); c = A(c, float); lathe(b, [(r * .98, -t), (R - .006, -t), (R, -t + .006), (R, -.005), (R - .005, 0), (r * .80, 0), (r * .80, -bore), (0, -bore), (0, -bore - .01), (r * .90, -bore - .01)], c, d, 32, MAIN, seed, grime=.55); lathe(b, [(r * .99, -t - .07), (r + .022, -t - .012), (r + .032, -t + .002), (r * .99, -t + .002)], c, d, 32, MAIN, seed + 1, grime=.6)
    B_ = basis(d); [bolt(b, c + (B_[:, 0] * math.cos(q) + B_[:, 1] * math.sin(q)) * (r + R) / 2 * 1.02 - d * t, -d, .013, key_seed(seed, i)) for i, q in enumerate((np.arange(n) + .5) * 2 * math.pi / n)]
def pipe_left(seed):
    """Origin = start of the river pier. The pipe comes down over the flood arch and drops on to the cone of the pier at x = 1."""
    b = PBuf(); r, y = .17, -YB - .27; x0, xe, zu = 1.0, 5.05, .30; k = (.55, -1.25)
    q1 = bez([(x0, y, -1.62), (x0, y, -1.36), (x0 + .10, y, -1.22), (x0 + .38, y, -1.13)], 12); sl = A([(x0 + .38, y, -1.13), (4.55, y, -.50)]); q2 = bez([(4.55, y, -.50), (4.86, y, -.43), (xe, y, -.32), (xe, y, -.02)], 12); q3 = bez([(xe, y, .10), (xe, y, .30), (xe, y + .06, .40), (xe, y + .26, .42)], 10); C_ = np.vstack([[A([x0, y, -3.25 + .01])], [A([x0, y, -2.4])], q1, q2, q3, [A([xe, -YB + .10, .42])]]); tube(b, C_, r, MAIN, 28, key_seed(seed, "p"), grime=.45, caps=False)
    flange_(b, (x0, y, -3.25), -Z, r, .255, seed + 3); sd = unit(sl[1] - sl[0]); lathe(b, [(r - .004, -.02), (r + .10, -.02), (r + .10, .018), (r + .02, .034), (r - .004, .034)], (xe, -YB - .02, .42), -Y, 30, MAIN, seed + 6, grime=.6)
    for p, d in (((x0, y, -1.66), Z), ((x0 + .42, y, -1.121), sd), ((4.50, y, -.507), sd), ((xe, y, .02), Z)): lathe(b, [(r - .004, -.045), (r + .040, -.045), (r + .040, .045), (r - .004, .045)], p, d, 30, MAIN, seed + 5, grime=.6)
    for p, d in (((x0, y, -2.30), Z), ((2.35, y, -1.13 + (2.35 - x0 - .38) * sd[2] / sd[0]), sd), ((3.70, y, -1.13 + (3.70 - x0 - .38) * sd[2] / sd[0]), sd), ((xe, y, -.16), Z)):
        n_ = np.cross(d, Y); lathe(b, [(r + .001, -.030), (r + .011, -.030), (r + .011, .030), (r + .001, .030)], p, d, 30, IRON, seed + 7, grime=.7); beam(b, A(p) + n_ * (r + .09) + Y * .262, A(p) - n_ * (r + .09) + Y * .262, .085, .016, IRON, seed + 8, up=Y, **FE)
        for s in (-1, 1): beam(b, A(p) + n_ * s * (r + .020) - Y * .01, A(p) + n_ * s * (r + .020) + Y * .256, .055, .016, IRON, seed + 9 + s, up=n_, **FE); bolt(b, A(p) + n_ * s * (r + .062) + Y * .252, -Y, .014, 1)
    hull = lambda p, q: bar_hull(p, q, 2 * r + .02, 2 * r + .02)
    return res(b, hulls=[box_hull(x0 - .19, x0 + .19, y - .19, y + .19, -3.25, -1.3), hull((x0, y, -1.25), (4.7, y, -.47)), box_hull(xe - .19, xe + .19, y - .19, y + .19, -.5, .55), box_hull(xe - .27, xe + .27, -YB - .05, -YB + .10, .15, .69)], connections=[("pier", (0, 0, 0), (-1, 0, 0)), ("outlet", (x0, y, -3.25), (0, 0, -1)), ("wall", (xe, -YB, .42), (0, 1, 0))], pivot="start of the river pier on the centre line of the bridge, z = 0 at the road; the pipe hangs on the -Y face", view=dict(WV, az=-104, eye=.6, fill=.95, ground_z=-5., ground=False), close=dict(at=(1.5, y, -1.35), dist=2.2, az=-112, pitch=4), sharp=60.,
        notes="Counterpart of ORRA-1116_StoneBridge_ClampedPipe: the pipe leaves the parapet of the flood arch, slants down to the left and drops on to the cone of the river pier, as in the concept picture. Place it on the pivot of ORRA-1116_StoneBridge_RiverPier when the flood arch follows the pier. Outer diameter 0.34 m; four clamps with wall plates.")

# ------------------------------------------------------------------------------- wide louvred screens
def leaf_(b, w, h, seed, mat=P_GREEN):
    """One louvred leaf, lower left corner of its front at the origin, front towards -y."""
    st, t = .085, .046; K = lambda *k: key_seed(seed, *k); T_ = dict(r=.004, amp=.0010, step=(.16, .04, .04), grime=.55)
    for x in (st / 2, w - st / 2): beam(b, (x, t / 2, 0), (x, t / 2, h), t, st, mat, K("s", x), up=X, **T_)
    zs = (.06, h * .52, h - .055); [beam(b, (st - .004, t / 2, z), (w - st + .004, t / 2, z), t * .96, (.12, .075, .11)[i], mat, K("r", i), up=Z, **T_) for i, z in enumerate(zs)]
    for z0, z1 in ((.12, h * .52 - .038), (h * .52 + .038, h - .11)):
        n = int(round((z1 - z0) / .058)); p = (z1 - z0) / n
        for i in range(n): c = (w / 2, t / 2, z0 + p * (i + .5)); block(b, (w - 2 * st + .010, .050, .010), c, rot("x", math.radians(48)), mat, K("l", z0, i), r=.003, step=(.30, .03, .02), amp=.0008, grime=.6, skip="x-,x+")
        beam(b, (w / 2, -.004, z0 + .03), (w / 2, -.004, z1 - .03), .016, .010, mat, K("t", z0), up=Y, r=.002, step=.2, amp=.0004)
def screen(seed, n, W, open_):
    """Row of n leaves in a frame with sill, head and posts, set before a wall opening. Wall face at y = 0, building behind it."""
    b = PBuf(); H = 1.95; K = lambda *k: key_seed(seed, *k); pw = .10; cell = (W - pw * (n + 1)) / n; T_ = dict(r=.006, amp=.0016, grime=.6); hl = []
    beam(b, (-W / 2 - .10, -.075, -.045), (W / 2 + .10, -.075, -.045), .21, .09, P_GREEN, K("sill"), up=Z, **T_); beam(b, (-W / 2 - .10, -.055, H + .06), (W / 2 + .10, -.055, H + .06), .17, .12, P_GREEN, K("head"), up=Z, **T_); beam(b, (-W / 2 - .14, -.075, H + .137), (W / 2 + .14, -.075, H + .137), .24, .030, P_GREEN, K("drip"), up=Z, **T_)
    for i in range(n + 1): x = -W / 2 + pw / 2 + i * (cell + pw); beam(b, (x, -.045, 0), (x, -.045, H), pw, .085, P_GREEN, K("post", i), up=Y, **T_)
    for i in range(n):
        x0 = -W / 2 + pw + i * (cell + pw) + .006; q = PBuf(); w = cell - .012; leaf_(q, w, H - .016, K("leaf", i)); a = open_.get(i, 0.); left = i % 2 == 0
        if not left: q.xform(np.eye(3), (-w, 0, 0))
        q.xform(rot("z", -a if left else a), (x0 if left else x0 + w, -.092, .008)); b.merge(q); s = 1 if left else -1; hx = x0 if left else x0 + w; d = A([s * math.cos(a), -math.sin(a), 0]); m = A([-s * math.sin(a), -math.cos(a), 0]) if left else A([math.sin(a), -math.cos(a), 0]); m = unit(np.cross(d, Z)); m = m if m[1] < 0 or (a > 1.3 and m[0] * s < 0) else -m
        for z in (.30, H - .30): strap_hinge(b, A([hx, -.092, z]) + m * .001, d, m, .34, K("h", i, z))
        e = A([hx, -.092, 0]) + d * (w - .05) + m * .012; tube(b, [e + Z * .95, e + Z * .96 + m * .028, e + Z * 1.06 + m * .028, e + Z * 1.07], .006, IRON, 8, K("g", i), grime=.6); hl.append([tuple(A([hx, -.092, 0]) + d * u - m * v + Z * z) for u in (0, w) for v in (0, .05) for z in (0, H)])
    return res(b, hulls=[box_hull(-W / 2 - .1, W / 2 + .1, -.18, .03, -.09, 0), box_hull(-W / 2 - .14, W / 2 + .14, -.19, .04, H, H + .15)] + hl, connections=[("wall", (0, .03, 0), (0, 1, 0))], pivot="middle of the sill, wall face at y = 0, top of the sill at z = 0", view=dict(az=-112, eye=1.6, fill=.92, ground_z=-.9, ring=False), close=dict(at=(0, -.1, 1.1), dist=2.2, az=-118, pitch=6), sharp=60., notes="Screen of %d large louvred leaves in one frame, %.1f m wide and 2.0 m high, in the dark green of the concept picture. It hangs in front of an opening or a plain wall on the sunny side of a house (the wall is not included); leaves turn on their outer edges, %s." % (n, W, "one stands ajar" if open_ else "all closed"))
def screen4(seed): return screen(seed, 4, 6.0, {2: math.radians(24)})
def screen2(seed): return screen(seed, 2, 3.0, {1: math.radians(78)})

# ------------------------------------------------------------------------------- mooring lines
def laid(b, P, r, seed, mat=ROPE, strands=3, lay=7., seg=8, k=None):
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = k or max(8, int(s[-1] / (r * lay) * 13)); t = np.linspace(0, s[-1], n); Q = np.stack([np.interp(t, s, P[:, j]) for j in range(3)], 1); T = nrm_rows(np.gradient(Q, axis=0)); u = np.cross(T, Z); bad = np.linalg.norm(u, axis=1) < .2; u[bad] = np.cross(T[bad], X); u = nrm_rows(u)
    for i in range(1, n):
        if u[i] @ u[i - 1] < 0: u[i] = -u[i]
    v = np.cross(T, u)
    for j in range(strands): a = 2 * np.pi * (t / (r * lay) + j / strands); tube(b, Q + r * .50 * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v), r * .54, mat, seg, key_seed(seed, j), grime=.5)
    return b
def whip(b, c, d, L, r0, r1, seed, cord=.0042):
    """Thin cord wound tightly round a splice; radius r0 at c, r1 at c + d * L; the last turns are pulled under."""
    B_ = basis(d); d = unit(d); n = int(L / (cord * 1.75)); a = np.linspace(0, 2 * np.pi * n, n * 12 + 1); t = np.linspace(0, 1, len(a)); R_ = r0 + (r1 - r0) * t + cord * .7 + .0012 * np.sin(a * .37); R_[:3] -= A([.010, .006, .003]); R_[-3:] -= A([.003, .006, .010]); tube(b, A(c) + d * (t * L)[:, None] + B_[:, 0] * (R_ * np.cos(a))[:, None] + B_[:, 1] * (R_ * np.sin(a))[:, None], cord, ROPE, 5, seed, grime=.75)
def crom_(P, n):
    P = A(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 1 - 1e-9, n); i = t.astype(int); f = (t - i)[:, None]; a, c, d, e = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]; return .5 * (2 * c + (d - a) * f + (2 * a - 5 * c + 4 * d - e) * f ** 2 + (3 * c - a - 3 * d + e) * f ** 3)
def line(seed, run, note, hull_n):
    """Eye round the neck of the bollard, spliced, then the line along run."""
    b = PBuf(); r = .024; R = .135; a = np.linspace(.42, 2 * np.pi - .42, 26); eye = np.stack([R * np.cos(a), R * np.sin(a), .195 + .018 * np.cos(a)], 1); s0 = A([.42, 0, .20]); up = np.vstack([[s0], [(.30, .016, .203)], eye, [(.30, -.016, .203)], [s0]]); laid(b, crom_(up, 90), r, seed); P = crom_(run, 140); laid(b, P, r, seed + 1); c = s0 + (P[6] - s0) * .2
    whip(b, s0 + A([-.135, 0, 0]), X, .15, r * 1.72, r * 1.22, seed + 11)
    e = P[-1]; d = unit(P[-1] - P[-4]); side = unit(np.cross(d, Z)); B2 = np.cross(side, d); a = np.linspace(.5, 2 * np.pi - .5, 22); lp = e + d * .115 - (d * np.cos(a)[:, None] * .115 - side * np.sin(a)[:, None] * .075); laid(b, crom_(np.vstack([[e - d * .03], lp, [e - d * .03]]), 60), r * .92, seed + 3)
    whip(b, e - d * .115, d, .13, r * 1.10, r * 1.62, seed + 12)
    z0 = float(b_min(b)); return res(b, hulls=[], connections=[("bollard", (0, 0, .195), (0, 0, 1)), ("boat", tuple(np.round(e + d * .115, 3)), tuple(np.round(d, 4)))], pivot="axis of the bollard at the quay surface, line towards +X", view=dict(az=-100, eye=1.3, fill=.95, ground_z=min(z0, 0.), ring=False), close=dict(at=(.35, 0, .16), dist=1.0, az=-120, pitch=26), sharp=60., notes=note + " Rope 48 mm, three strands; the eye fits the neck of ORRA-0085_TimberBollard_IronMushroom. Turn it about its origin and stretch it along X by up to 10 % to reach the cleat. No collision.")
def b_min(b): return min(v[:, 2].min() for v in b.V)
def line_taut(seed): t = np.linspace(0, 1, 9); return line(seed, np.c_[.42 + 3.18 * t, 0 * t, .20 + .46 * t - .20 * 4 * t * (1 - t) * .5], "Mooring line under light strain, 3.6 m from the bollard to the boat, rising 0.45 m.", 3)
def line_slack(seed):
    t = np.linspace(0, 1, 12)[1:]; return line(seed, np.vstack([[(.42, 0, .20), (.56, 0, .11), (.70, 0, .036), (.83, 0, -.03)], np.c_[.90 + 5.1 * t, 0 * t, -.12 + .34 * t - 3.1 * t * (1 - t) ** 1.25]]), "Slack mooring line, 6 m from the bollard to the boat: it lies over the edge of the quay 0.55 to 0.75 m from the bollard and hangs in a deep bow above the water.", 3)
