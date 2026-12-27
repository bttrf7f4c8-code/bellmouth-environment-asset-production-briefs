"""ORRA-0531 to 0534 and 1031 to 1034: trusses, roof lanterns, chimneys and vents, narrow and wide."""
from nw_base import *

# ---------------------------------------------------------------- 0533 slim brick chimney for the steep roof
def brick_course(b, X, Y, z, seed, odd, h=.066, proud=0., d=.102, mat=BRICKFACE, moss=0., grime=.5):
    """One bonded course round a rectangular stack, half sizes X, Y."""
    X, Y = X + proud, Y + proud; r = np.random.default_rng(seed)
    for f, H_, own in ((frame((0, -Y, 0), (0, -1, 0)), X, odd), (frame((X, 0, 0), (1, 0, 0)), Y, not odd), (frame((0, Y, 0), (0, 1, 0)), X, odd), (frame((-X, 0, 0), (-1, 0, 0)), Y, not odd)):
        e = H_ if own else H_ - d; n = max(1, int(round(2 * e / .225))); w = 2 * e / n
        for k in range(n): bx(b, f, -e + w * k + .005, -e + w * (k + 1) - .005, z + .004, z + h, -d + .002, r.uniform(-.002, .003), mat, key_seed(seed, k, H_, float(f[1][0, 2])), r=.005, jit=.0012, moss=moss, grime=grime * r.uniform(.6, 1.4))
def flash52(b, X, Y, seed, T_, n):
    """Stepped lead on both slopes of a ridge, apron above and below."""
    zs = lambda y: -abs(y) * T_ + .060; e = np.linspace(-Y - .02, Y + .02, n + 1)
    for sx in (-1, 1):
        f = frame((sx * (X + .004), 0, 0), (sx, 0, 0))
        for k in range(n): ya, yb = e[k], e[k + 1] + .010; lo, hi = min(zs(ya), zs(yb)) - .07, max(zs(ya), zs(yb)) + .075; u = sorted((ya * sx, yb * sx)); drape(b, f, u[0], u[1], lo, hi, .008 + .004 * (k % 2), LEAD, key_seed(seed, "fl", sx, k), nu=3, nv=4, amp=.004)
        for sy in (-1, 1): c_ = 1 / math.hypot(1, T_); s = np.array([0, -sy * c_, T_ * c_]); u = np.array([1., 0, 0]) * (1 if sy < 0 else -1); g = (np.array([0, 0, .070]), np.stack([u, s, np.cross(u, s)], 1)); g = g if g[1][2, 2] > 0 else (g[0], np.stack([-u, s, np.cross(-u, s)], 1)); a, c = sorted((g[1][0, 0] * sx * X, g[1][0, 0] * sx * (X + .11))); drape(b, g, a, c, -(Y + .03) / c_, .0, .006, LEAD, key_seed(seed, "sd", sx, sy), nu=3, nv=6, amp=.005)
    for sy in (-1, 1): f = frame((0, sy * (Y + .004), 0), (0, sy, 0)); drape(b, f, -X - .02, X + .02, zs(Y) - .06, zs(Y) + .12, .009, LEAD, key_seed(seed, "fa", sy), nu=7, nv=4, amp=.005); a = math.atan(T_); g = (np.array([0, sy * Y, zs(Y) + .012]), f[1] @ rot("x", -(math.pi / 2 - a))); drape(b, g, -X - .11, X + .11, -.22, .02, .007, LEAD, key_seed(seed, "ap", sy), nu=9, nv=4, amp=.007)

