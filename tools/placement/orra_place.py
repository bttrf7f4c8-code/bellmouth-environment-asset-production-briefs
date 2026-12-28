"""Shared part of the placement tools (D settlement, F scatter, H harbour, I interiors): finished pieces, where they stand and how they join.

Plain Python 3, nothing to install. Reads the manifests of the batches; writes CSV, JSON and an SVG plan. Never opens an Unreal project.

Axes as in the manifests: metres, Z up, fronts face -Y, vehicles face +X, yaw counter-clockwise seen from above.
pitch > 0 lifts the +X end, roll turns about +X. The columns ue_* are the same place in Unreal: centimetres, Y and yaw with the opposite sign."""
import csv, glob, html, json, math, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HEAD = ["id", "group", "batch", "asset", "ue_x_cm", "ue_y_cm", "ue_z_cm", "ue_pitch_deg", "ue_yaw_deg", "ue_roll_deg", "scale", "x_m", "y_m", "z_m", "pitch_deg", "yaw_deg", "roll_deg", "triangles", "note"]
wrap = lambda a: (a + 180.) % 360. - 180.
zero = lambda v, n: round(v, n) + 0.


def matrix(yaw=0., pitch=0., roll=0.):
    """Rz(yaw) Ry(-pitch) Rx(roll) as three rows."""
    a, b, c = (math.radians(v) for v in (yaw, -pitch, roll)); ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return ((ca * cb, ca * sb * sc - sa * cc, ca * sb * cc + sa * sc), (sa * cb, sa * sb * sc + ca * cc, sa * sb * cc - ca * sc), (-sb, cb * sc, cb * cc))


def turn(R, v): return tuple(sum(R[i][k] * v[k] for k in range(3)) for i in range(3))


def everything_allowed(pieces, pairs):
    """True when a layout of more than 40 pairs allows (nearly) all of them to stand in each other: an overlap test of it says nothing."""
    n = pieces * (pieces - 1) // 2; return n > 40 and pairs >= .995 * n


class Piece:
    def __init__(s, batch, a):
        s.batch, s.name, s.short = batch, a["name"], a["name"].split("_", 1)[1]; s.number = int(a["name"][5:9]) if a["name"][5:9].isdigit() else 0; s.lo, s.hi = tuple(a["bounds_min_m"]), tuple(a["bounds_max_m"]); s.triangles = a["triangles"]; s.category = a["category"]
        s.role, s.notes, s.pivot, s.hulls = a["role"], a.get("notes", ""), a.get("pivot", ""), a.get("collision", {}).get("hulls", 0) or 0; s.module = a["snap"].get("module_m"); s.links = {}
        for c in a["snap"].get("connections") or []:
            if isinstance(c, dict) and "pos_m" in c: s.links[c["name"]] = (tuple(float(v) for v in c["pos_m"]), tuple(float(v) for v in c.get("dir") or (0, 0, 0)))
        s.size = tuple(h - l for l, h in zip(s.lo, s.hi)); s.fbx = os.path.join(batch, a["files"]["fbx"])


class Pieces(dict):
    """All finished meshes by full name; also found by 'number' or 'number_ShortName' when that is unambiguous."""
    def __init__(s, root=ROOT, batches=None):
        super().__init__(); s.root = root
        for f in sorted(glob.glob(os.path.join(root, "Batch_*", "manifest.json"))):
            b = os.path.basename(os.path.dirname(f))
            if batches and b not in batches: continue
            with open(f, encoding="utf-8") as h: m = json.load(h)
            for a in m["assets"]: s[a["name"]] = Piece(b, a)
    def find(s, key):
        key = str(key); k = key if key.startswith("ORRA-") else "ORRA-" + key
        if k in s: return s[k]
        m = [n for n in s if n.startswith(k + "_")]; p = [n for n in m if s[n].role == "primary"]; m = p if len(p) == 1 else m
        if len(m) != 1: raise KeyError("%s: %s" % (key, "no such piece" if not m else "more than one: " + ", ".join(m[:6])))
        return s[m[0]]


class Placed:
    def __init__(s, id, piece, pos, yaw, pitch, roll, scale, group, note):
        s.id, s.piece, s.pos, s.yaw, s.pitch, s.roll, s.scale, s.group, s.note = id, piece, tuple(float(v) for v in pos), wrap(yaw), pitch, roll, scale, group, note; s.R = matrix(yaw, pitch, roll); s.joined = {}
    def at(s, p): q = turn(s.R, [v * s.scale for v in p]); return tuple(a + b for a, b in zip(s.pos, q))
    def link(s, name): p, d = s.piece.links[name]; return s.at(p), turn(s.R, d)
    def corners(s): return [s.at((x, y, z)) for x in (s.piece.lo[0], s.piece.hi[0]) for y in (s.piece.lo[1], s.piece.hi[1]) for z in (s.piece.lo[2], s.piece.hi[2])]
    def foot(s):
        """The four ground corners, in order."""
        l, h = s.piece.lo, s.piece.hi; return [s.at((x, y, l[2]))[:2] for x, y in ((l[0], l[1]), (h[0], l[1]), (h[0], h[1]), (l[0], h[1]))]
    def row(s):
        x, y, z = s.pos; return dict(id=s.id, group=s.group, batch=s.piece.batch, asset=s.piece.name, ue_x_cm=zero(x * 100, 2), ue_y_cm=zero(-y * 100, 2), ue_z_cm=zero(z * 100, 2), ue_pitch_deg=zero(s.pitch, 4), ue_yaw_deg=zero(wrap(-s.yaw), 4), ue_roll_deg=zero(s.roll, 4), scale=s.scale, x_m=zero(x, 4), y_m=zero(y, 4), z_m=zero(z, 4), pitch_deg=zero(s.pitch, 4), yaw_deg=zero(s.yaw, 4), roll_deg=zero(s.roll, 4), triangles=s.piece.triangles, note=s.note)


def ground_file(folder, view):
    """Uneven ground of a layout ("view": {"ground_file": ...}): corners, squares, kind of surface of every square."""
    if not view.get("ground_file"): return [], [], []
    with open(os.path.join(folder, view["ground_file"]), encoding="utf-8") as f: g = json.load(f)
    n, V = g["nx"], [(g["x0"] + i * g["step"], g["y0"] + j * g["step"], g["z"][j][i]) for j in range(g["ny"]) for i in range(g["nx"])]; F, K = [], []
    for j in range(g["ny"] - 1):
        for i in range(n - 1): a = j * n + i; F.append((a, a + 1, a + n + 1, a + n)); K.append(g["kinds"][g["kind"][j][i]])
    return V, F, K


def apart(P, Q, tol):
    """True if two convex outlines keep apart (or overlap by less than tol)."""
    for A, B in ((P, Q), (Q, P)):
        for i in range(len(A)):
            (x0, y0), (x1, y1) = A[i], A[(i + 1) % len(A)]; nx, ny = y1 - y0, x0 - x1; l = math.hypot(nx, ny)
            if l < 1e-9: continue
            a = [(x * nx + y * ny) / l for x, y in A]; b = [(x * nx + y * ny) / l for x, y in B]
            if max(a) - min(b) <= tol or max(b) - min(a) <= tol: return True
    return False


class Layout:
    def __init__(s, pieces, name="layout", seed=0): s.pieces, s.name, s.seed, s.items, s.free, s.lines, s.checks = pieces, name, seed, [], set(), [], []
    def put(s, key, pos, yaw=0., group="", note="", pitch=0., roll=0., scale=1.):
        p = Placed(len(s.items) + 1, key if isinstance(key, Piece) else s.pieces.find(key), pos, yaw, pitch, roll, scale, group, note); s.items.append(p); return p
    def join(s, key, link, to, to_link, group="", note="", gap=0., yaw=None):
        """Place a piece so that its connection `link` meets `to_link` of a placed piece, facing it. For upright connections (up/down) give the yaw."""
        p = key if isinstance(key, Piece) else s.pieces.find(key); (c, d), (C, D) = p.links[link], to.link(to_link)
        if yaw is None: yaw = to.yaw if math.hypot(d[0], d[1]) < .5 or math.hypot(D[0], D[1]) < .5 else math.degrees(math.atan2(-D[1], -D[0]) - math.atan2(d[1], d[0]))
        q = turn(matrix(yaw), c); it = s.put(p, [C[i] + D[i] * gap - q[i] for i in range(3)], yaw, group or to.group, note); it.joined[link] = (to, to_link); to.joined[to_link] = (it, link); s.allow(it, to); return it
    def allow(s, *items):
        """These pieces may touch or stand in each other (a post in its deck, goods on a table)."""
        for a in items:
            for b in items:
                if a is not b: s.free.add((min(a.id, b.id), max(a.id, b.id)))
    def allow_named(s, rules):
        """The honest way to allow overlaps: rules = [(pattern, pattern, reason)], patterns are searched in the piece names without "ORRA-". Allows the joined pairs and the pairs of a rule, nothing else."""
        N = [p.piece.name.replace("ORRA-", "") for p in s.items]; R = [(re.compile(a), re.compile(b)) for a, b, _ in rules]; s.free = {(min(p.id, o.id), max(p.id, o.id)) for p in s.items for o, _ in p.joined.values()}
        for i, p in enumerate(s.items):
            for j in range(i):
                if any(a.search(N[i]) and b.search(N[j]) or a.search(N[j]) and b.search(N[i]) for a, b in R): s.free.add((min(p.id, s.items[j].id), max(p.id, s.items[j].id)))
    def bounds(s): c = [q for p in s.items for q in p.corners()]; return [min(q[i] for q in c) for i in range(3)], [max(q[i] for q in c) for i in range(3)]

    # ---- tests ----
    def gaps(s):
        """Distance and angle error of every joint."""
        out = []
        for a in s.items:
            for l, (b, m) in a.joined.items():
                if a.id > b.id: continue
                (P, D), (Q, E) = a.link(l), b.link(m); d = math.dist(P, Q); f = sum(x * y for x, y in zip(D, E)); n = math.sqrt(sum(x * x for x in D) * sum(x * x for x in E)); out.append(dict(a=a.id, b=b.id, a_link=l, b_link=m, gap_mm=round(d * 1000, 2), facing=n < 1e-6 or f / n < -.985 or abs(D[2]) > .5 or abs(E[2]) > .5))
        return out
    def overlaps(s, tol=.05, skip=lambda a, b: False):
        """Pairs whose bounding boxes stand in each other by more than tol. Rough: a crane may reach over a cart. layout_check.py tests the collision hulls themselves."""
        F = [(p, p.foot(), min(c[2] for c in p.corners()), max(c[2] for c in p.corners())) for p in s.items]; out = []
        for i, (a, A, a0, a1) in enumerate(F):
            for b, B, b0, b1 in F[i + 1:]:
                if (a.id, b.id) in s.free or a1 - b0 <= tol or b1 - a0 <= tol or skip(a, b): continue
                if not apart(A, B, tol): out.append((a, b))
        return out
    def check(s, name, ok, text=""): s.checks.append(dict(check=name, ok=bool(ok), text=text)); return ok

    # ---- output ----
    def write(s, folder, colours=None, extra=None):
        os.makedirs(folder, exist_ok=True); R = [p.row() for p in s.items]; g = s.gaps()
        with open(os.path.join(folder, "placements.csv"), "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, HEAD); w.writeheader(); w.writerows(R)
        lo, hi = s.bounds(); D = dict(schema="orra-layout/1", name=s.name, seed=s.seed, units="metres, Z up; ue_* in Unreal centimetres", placed=len(R), different_pieces=len({r["asset"] for r in R}), batches=sorted({r["batch"] for r in R}), triangles=sum(r["triangles"] for r in R), bounds_min_m=[round(v, 3) for v in lo], bounds_max_m=[round(v, 3) for v in hi],
            joints=len(g), widest_joint_mm=max([x["gap_mm"] for x in g] or [0]), joints_not_facing=[x for x in g if not x["facing"]], checks=s.checks, passed=all(c["ok"] for c in s.checks), not_tested="Nothing here has been placed in Unreal.", may_touch=sorted(s.free), **(extra or {}))
        with open(os.path.join(folder, "layout.json"), "w", encoding="utf-8") as f: json.dump(dict(D, placements=R), f, indent=1)
        with open(os.path.join(folder, "plan.svg"), "w", encoding="utf-8") as f: f.write(s.svg(colours or {}))
        return D
    def svg(s, colours, px=14.):
        lo, hi = s.bounds(); x0, y0, x1, y1 = lo[0] - 3, lo[1] - 5, hi[0] + 3, hi[1] + 3; px = min(px, 1600 / max(x1 - x0, 1)); X = lambda x: (x - x0) * px; Y = lambda y: (y1 - y) * px; W, H = X(x1), Y(y0); G = []; [G.append(p.group) for p in s.items if p.group not in G]; pal = ["#9c8f7a", "#5f7f8c", "#7d9a72", "#b98a5a", "#8a6f8f", "#a65f4c", "#c9b36a", "#5c6b57", "#79a7b0", "#6d6d74"]; col = {g: colours.get(g, pal[i % len(pal)]) for i, g in enumerate(G)}
        o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %.0f" font-family="sans-serif" font-size="11">' % (W, H + 22 + 16 * (len(G) // 4 + 1)), '<rect width="100%" height="100%" fill="#f6f3ec"/>']
        for l in s.lines: o.append('<polyline points="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-dasharray="%s"/>' % (" ".join("%.1f,%.1f" % (X(p[0]), Y(p[1])) for p in l["points"]), l.get("fill", "none"), l.get("colour", "#4a4a4a"), l.get("width", 1.5), l.get("dash", "")))
        for p in sorted(s.items, key=lambda p: (p.group not in ("land", "sea"), p.pos[2] + p.piece.hi[2])): o.append('<polygon points="%s" fill="%s" fill-opacity=".55" stroke="#3a352c" stroke-width=".7"><title>%s</title></polygon>' % (" ".join("%.1f,%.1f" % (X(x), Y(y)) for x, y in p.foot()), col[p.group], html.escape("%d  %s  %s" % (p.id, p.piece.name, p.note))))
        for l in s.lines:
            if l.get("text"): q = l["points"][len(l["points"]) // 2]; o.append('<text x="%.1f" y="%.1f" text-anchor="middle" fill="#222">%s</text>' % (X(q[0]), Y(q[1]) - 4, html.escape(l["text"])))
        m = 10 if x1 - x0 > 25 else 5; o.append('<path d="M%.1f %.1f h%.1f" stroke="#222" stroke-width="3"/><text x="%.1f" y="%.1f">%d m</text>' % (12, H - 8, m * px, 12, H - 14, m))
        for i, g in enumerate(G): o.append('<rect x="%d" y="%.0f" width="11" height="11" fill="%s" stroke="#3a352c"/><text x="%d" y="%.0f">%s</text>' % (12 + 200 * (i % 4), H + 8 + 16 * (i // 4), col[g], 28 + 200 * (i % 4), H + 17 + 16 * (i // 4), html.escape(g or "pieces")))
        return "\n".join(o + ["</svg>"]) + "\n"
