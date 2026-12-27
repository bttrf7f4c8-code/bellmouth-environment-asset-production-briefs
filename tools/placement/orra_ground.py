"""Ground of a site: heights, slope, normal and the shade of the fixed sun. Plain Python 3. Used by the tools that place things on uneven land.

A spec may combine: "z": 0, "slope": [per metre in x, in y], "profile": [[y, z], ...], "heights": {"x0", "y0", "step", "rows"}, "file": "ground.json" (written by tools B and D),
"hills": [{"at": [x, y], "r": 30, "h": 4}], "noise": [{"amp": 0.5, "size": 14, "seed": 1}], "carve": [{"line": [[x, y], ...], "width": 5, "bank": 6, "z": -0.8}] (stream beds)."""
import json, math, os

SUN = (.62, -.55, .42); _h = math.hypot(SUN[0], SUN[1]); TO_SUN = (SUN[0] / _h, SUN[1] / _h); RISE = SUN[2] / _h; SUN_YAW = math.degrees(math.atan2(SUN[1], SUN[0]))          # towards the sun; metres up per metre of ground


def inside(p, P):
    c = False
    for i in range(len(P)):
        (x0, y0), (x1, y1) = P[i], P[i - 1]
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0: c = not c
    return c
def seg(p, a, b): u, v = b[0] - a[0], b[1] - a[1]; l = u * u + v * v; t = max(0., min(1., ((p[0] - a[0]) * u + (p[1] - a[1]) * v) / l)) if l else 0.; return math.hypot(p[0] - a[0] - t * u, p[1] - a[1] - t * v)
def to_line(p, L): return min(seg(p, a, b) for a, b in zip(L, L[1:])) if len(L) > 1 else math.dist(p, L[0])
def to_edge(p, P): return min(seg(p, P[i - 1], P[i]) for i in range(len(P)))
def box(P): return min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P)
def area(P): return abs(sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P)))) / 2
def smooth(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def rnd(i, j, seed): n = (i * 374761393 + j * 668265263 + seed * 1442695041) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; n = ((n ^ (n >> 16)) * 2246822519) & 0xffffffff; return ((n ^ (n >> 13)) & 0xffffff) / 0xffffff
def noise(x, y, seed=0):
    """Smooth value noise, -1 to 1, one bump per unit."""
    i, j = math.floor(x), math.floor(y); u, v = smooth(x - i), smooth(y - j); a = rnd(i, j, seed) * (1 - u) + rnd(i + 1, j, seed) * u; b = rnd(i, j + 1, seed) * (1 - u) + rnd(i + 1, j + 1, seed) * u; return 2 * (a * (1 - v) + b * v) - 1


class Ground:
    def __init__(s, spec=None, folder="."):
        g = spec or {}; s.z0, s.sl, s.profile, s.hills, s.noises, s.carve = float(g.get("z", 0)), g.get("slope", (0, 0)), g.get("profile"), g.get("hills", []), g.get("noise", []), g.get("carve", []); s.grid = g.get("heights")
        if g.get("file"):
            with open(os.path.join(folder, g["file"]), encoding="utf-8") as f: d = json.load(f)
            s.grid = dict(x0=d["x0"], y0=d["y0"], step=d["step"], rows=d["z"])
    def z(s, x, y):
        z = s.z0 + s.sl[0] * x + s.sl[1] * y
        if s.grid:
            g = s.grid; R = g["rows"]; u, v = (x - g["x0"]) / g["step"], (y - g["y0"]) / g["step"]; i, j = min(max(int(u), 0), len(R[0]) - 2), min(max(int(v), 0), len(R) - 2); u, v = min(max(u - i, 0), 1), min(max(v - j, 0), 1); z += (R[j][i] * (1 - u) + R[j][i + 1] * u) * (1 - v) + (R[j + 1][i] * (1 - u) + R[j + 1][i + 1] * u) * v
        if s.profile:
            Q = s.profile; t = min(max(y, Q[0][0]), Q[-1][0])
            for (y0, z0), (y1, z1) in zip(Q, Q[1:]):
                if y0 <= t <= y1: z += z0 + (z1 - z0) * (t - y0) / (y1 - y0); break
        for h in s.hills: z += h["h"] * smooth(1 - math.dist((x, y), h["at"]) / h["r"])
        for n in s.noises: z += n["amp"] * noise(x / n["size"], y / n["size"], n.get("seed", 1))
        for c in s.carve: d = to_line((x, y), c["line"]) - c["width"] / 2; z = c["z"] + (z - c["z"]) * smooth(d / c["bank"]) if d < c["bank"] else z
        return z
    def normal(s, x, y, d=.4): a, b = (s.z(x + d, y) - s.z(x - d, y)) / (2 * d), (s.z(x, y + d) - s.z(x, y - d)) / (2 * d); l = math.sqrt(a * a + b * b + 1); return -a / l, -b / l, 1 / l
    def slope(s, x, y, d=.6): return math.degrees(math.acos(min(1., s.normal(x, y, d)[2])))
    def hollow(s, x, y, r=7.): return sum(s.z(x + r * math.cos(k * math.pi / 3), y + r * math.sin(k * math.pi / 3)) for k in range(6)) / 6 - s.z(x, y)          # above 0: water collects here
    def sunny(s, x, y, h=.5, reach=90., top=None):
        """Does the fixed sun reach a point h above the ground, as far as the land itself is concerned?"""
        z = s.z(x, y) + h; d = 1.5
        while d < reach:
            if s.z(x + TO_SUN[0] * d, y + TO_SUN[1] * d) > z + RISE * d: return False
            d *= 1.22
        return True


def lie(n, yaw):
    """Pitch and roll that lay a piece with this yaw on ground with the normal n."""
    c, q = math.cos(math.radians(-yaw)), math.sin(math.radians(-yaw)); x, y = n[0] * c - n[1] * q, n[0] * q + n[1] * c; return -math.degrees(math.atan2(x, n[2])), -math.degrees(math.asin(max(-1., min(1., y))))
