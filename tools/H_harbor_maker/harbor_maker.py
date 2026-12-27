#!/usr/bin/env python3
"""Tool H: harbour maker. One JSON file describes a harbour; the tool places the finished pieces of the library and checks the result.

    python tools/H_harbor_maker/harbor_maker.py tools/H_harbor_maker/specs/cargo_quay.json out/cargo_quay [--check] [--pictures]

Writes placements.csv (Unreal centimetres), layout.json and plan.svg. --check also tests the collision hulls and walks a body to every place (layout_check.json), --pictures renders the cameras of the spec; both need Blender's Python module.
It makes no meshes and never opens an Unreal project. A harbour that cannot be built is refused with a sentence that says why (exit code 2). Same spec, same seed, same files.

Metres, Z up. z = 0 is the quay; high water -0.9, mean -1.6, low -2.4. A quay is a chain of runs. Along a run:  at = metres from its start,  back = metres inland from the water face (minus = over the water).
The land lies on the left when you follow the runs. "left" and "right" of a pier, gangway or pontoon are meant as you walk out from the land."""
import argparse, json, math, os, random, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); PLACE = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, PLACE)
import orra_place as O
from orra_ground import noise

HIGH, MEAN, LOW, BED = -.9, -1.6, -2.4, -4.0
SNAP, WALKWAY, KEEL, DRIVEN = .5, 1.8, .30, .50          # grid along the quay, clear way, water under the keel at low water, depth of a pile foot in the bed
REBATE, LAPPED = .070, .008                              # outer corners: each wall ends 70 mm short of the other's face, because the stones lie 40 to 60 mm behind the edge of the coping; where two copings lie over each other one is 8 mm lower

# Quay walls: length, family (only one family in a run), height of the pivot, where the stand-in ground starts, thickness
WALL = {"0082": (4, "quay", 0, .5, 1.), "1582": (4, "quay", 0, .5, 1.), "2082": (4, "quay", 0, .5, 1.), "1082": (6, "deep", 0, .5, 1.), "2582": (4, "inlet", 0, .8, 1.), "0621": (4, "rock", -3., 1.7, 2.), "0627": (4, "rock", -3., 1.7, 2.)}
PAVE = {"1602": (("1602_QuayStreet_1m_A", "1602_QuayStreet_1m_B"), 1, 4, 0), "1102": (("1102",), 4, 4, 0), "0913": (("0913",), 4, 2, 0), "0102": (("0102_FlagPath_A", "0102_FlagPath_B"), 2, 2, 1)}      # pieces, length, width, pivot in the middle of the length
DECK = {"timber": dict(deck=("0081_TimberWharfDeck",), other=("2081_WharfDeck_Patched4m",), bents=("0081_TimberWharfDeck_PileBent", "2081_WharfDeck_SplicedBent"), size=4), "cargo": dict(deck=("1081_WharfDeck_CargoTrack6m",), other=(), bents=("1081_WharfDeck_CargoBent",), size=6)}
GANG = {"0086": ("shore", "float"), "2086": ("quay", "foot"), "1086": ("quay", "wheels"), "0586": ("quay", "foot")}
FLOAT = {"0088": ("gangway", 1.60, 2.10), "1588": ("gangway", 1.60, 2.10), "2088": ("gangway", 1.75, 2.10), "1088": ("bridge wheels", 2.70, 2.98), "0588": ("x-", .95, .95)}      # where the gangway lands, clear line for a boat on the right, on the left (posts)
FITS = {"0086": ("0088", "1588", "2088"), "2086": ("0088", "1588", "2088"), "1086": ("1088",), "0586": ("0588",)}
STAIR = {"0087": (4., (3.25, -.75, -1.40)), "2087": (4., (3.25, -.75, -1.40)), "1587": (3., (2.33, -.5, -1.25)), "0587": (1., None)}      # length of quay edge, landing to be reached on foot
SLIP = {"stone": dict(upper="0089_SlipwayRamp_Upper", tidal="0089_SlipwayRamp_Tidal", long=4., fall=.5, lanes=(2.,), body=1.69), "hand": dict(upper="0589_SlipwayRamp_HandLaunch", tidal="0589_SlipwayRamp_HandLaunchTidal", long=3., fall=.5, lanes=(1.05, 2.95), body=1.12)}
FLOOR = {"1508": 1.05, "1509": 1.20, "1513": 1.10, "1514": 1.35, "0014": .95, "0514": .85, "1520": .90}      # ground floor above the paving, from the notes and pivots in the manifests; other houses 0.15
CRANE = {"1093": 2.4, "0093": 1.5}                       # distance of the axis from the quay edge
def _jib():
    """The slewing part of ORRA-1093 in boxes (x, y, z from-to), after its collision hulls: machine house, back stay and the jib in slices of a quarter metre with the ropes above it. The hoist rope is left out: the hook is hauled up before the jib turns."""
    line = ((1.1, 2.91), (3.21, 5.24), (6.19, 9.51), (8.8, 13.3)); low = lambda r: 2.91 if r < 1.1 else next(a[1] + (b[1] - a[1]) * (r - a[0]) / (b[0] - a[0]) for a, b in zip(line, line[1:]) if r <= b[0]); w = lambda r: .56 - .043 * r
    return [(-.70, .70, -1.18, 1.42, 2.61, 3.51), (-.70, .85, -.10, .80, 3.51, 4.06), (-.70, .70, .90, 1.18, 2.61, 6.22)] + [(-w(r), w(r), -r - .25, -r, low(r), 6.3 + (r + 1.25) * .734) for r in (.94 + .25 * k for k in range(32))]


JIB = _jib()
RAIL = {"0097": 2, "1097_PierRailing_PipeRail3m": 3, "1597": 2, "2097": 2, "2597": 2}
SETS = {"cargo": ("1381", "0382", "0411_CargoPallet_Sacks", "1391", "1393", "2411", "0386", "1385", "0382", "1911"), "fishing": ("0386", "0381", "0409", "0600", "0385", "2268", "0383"), "town": ("0268", "1262", "2268")}
COLOUR = {"quay wall": "#b9ab8d", "paving": "#e0d8c4", "slip": "#a8977a", "stairs": "#8f7f63", "pier": "#b98a5a", "piles": "#6d4e30", "gangway": "#d9a441", "pontoon": "#c97f3d", "crane": "#3f6b4f", "building": "#a65f4c", "breakwater": "#7d8288", "boat": "#4f7f6a", "mooring": "#3a352c", "lamp": "#e8c23a", "goods": "#8a6f8f", "yard": "#7d9a72", "rail": "#5c6b57"}
MUST = object()


class SpecError(ValueError):
    """The harbour in the spec cannot be built; the text says why."""


def no(text, *a): raise SpecError(text % a if a else text)


FORM = dict(number="a number between -1000 and 1000", whole="a whole number from 0 to 500", text="text", yes="true or false", list="a list [ ... ]", texts="a list of texts", point="a list of 2 or 3 numbers", points="a list of points [x, y]", pair="a pair of numbers", group="{ ... }", seed="a whole number")
FORMS = {}
for _f, _k in (("number", "yaw turn swing bed land_depth country off every z length lens exposure to"), ("whole", "inside outside wide patched segments count module"), ("text", "name on kind side sea heading group note ground beside pier set"), ("yes", "beacon landing dries walk stands_in rings walkway"),
               ("list", "runs shoals paving slips stairs piers jetties gangways cranes frontage breakwaters boats moorings lamps place scatter reach cameras"), ("texts", "walls strips pontoons row hide pieces"), ("point", "start eye look figure"), ("points", "points"), ("group", "walk_start"),
               ("text whole", "piece"), ("text pair", "sweep"), ("whole texts", "modules"), ("whole yes", "head"), ("number point", "at"), ("number pair", "back"), ("number group", "from"), ("seed", "seed"), ("texts list", "rails")): FORMS.update({k: _f.split() for k in _k.split()})
def fits(v, form):
    n = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and -1000 <= x <= 1000
    if form in ("texts", "point", "points", "pair", "list") and not isinstance(v, list): return False
    return dict(number=lambda: n(v), whole=lambda: n(v) and v == int(v) and 0 <= v <= 500, text=lambda: isinstance(v, str), yes=lambda: isinstance(v, bool), list=lambda: len(v) <= 500, texts=lambda: all(isinstance(x, str) for x in v) and len(v) <= 500, point=lambda: len(v) in (2, 3) and all(map(n, v)), pair=lambda: len(v) == 2 and all(map(n, v)), points=lambda: len(v) > 2 and all(fits(p, "point") for p in v), group=lambda: isinstance(v, dict), seed=lambda: isinstance(v, int) and not isinstance(v, bool))[form]()


def read(d, what, **keys):
    """The fields of one element. Unknown words, missing fields and values of the wrong kind are refused."""
    if not isinstance(d, dict): no("%s: expected { ... }, found %r", what, d)
    for k in d:
        if k not in keys and not k.startswith("_"): no("%s: unknown word \"%s\"; known are: %s", what, k, ", ".join(sorted(keys)))
    for k, v in keys.items():
        if v is MUST and k not in d: no("%s: \"%s\" is missing", what, k)
        if k in d and k in FORMS and not (d[k] is None and v is None) and not any(fits(d[k], f) for f in FORMS[k]): no("%s: \"%s\" has to be %s, found %s", what, k, " or ".join(FORM[f] for f in FORMS[k]), json.dumps(d[k])[:60])
    for k, home in (("at", "boat"), ("back", "scatter")):
        if isinstance(d.get(k), list) and not what.startswith(home): no("%s: \"%s\" has to be a number, found %s", what, k, json.dumps(d[k])[:60])
    if isinstance(d.get("from"), dict) and not what.startswith("gangway"): no("%s: \"from\" has to be a number", what)
    if "every" in d and d["every"] < SNAP: no("%s: \"every\" has to be at least %g m", what, SNAP)
    return argparse.Namespace(**{k: d.get(k, None if v is MUST else v) for k, v in keys.items()})


SLIP_KEYS, STAIR_KEYS = dict(name=None, on=MUST, at=MUST, kind="stone", inside=5, outside=1, modules=None), dict(name=None, on=MUST, at=MUST, piece="0087", landing=True)


def grid(v, what, step=SNAP):
    if not isinstance(v, (int, float)): no("%s: expected a number, found %r", what, v)
    if abs(v / step - round(v / step)) > 1e-6: no("%s = %g is not on the %g m grid; the nearest place is %g", what, v, step, round(v / step) * step)
    return round(v / step) * step


def inside(p, P):
    n, c = len(P), False
    for i in range(n):
        (x0, y0), (x1, y1) = P[i][:2], P[(i + 1) % n][:2]
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < (x1 - x0) * (p[1] - y0) / (y1 - y0) + x0: c = not c
    return c


class Run:
    """A straight piece of quay. P(at, back, z) gives the place in the world."""
    def __init__(s, name, yaw, length, origin): s.name, s.yaw, s.length = name, O.wrap(yaw), length; a = math.radians(yaw); s.u, s.n, s.o = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)), origin; s.claims, s.cells, s.notches, s.way = [], [], [], True
    def P(s, at, back=0., z=0.): return (s.o[0] + s.u[0] * at + s.n[0] * back, s.o[1] + s.u[1] * at + s.n[1] * back, z)
    def local(s, p): x, y = p[0] - s.o[0], p[1] - s.o[1]; return x * s.u[0] + y * s.u[1], x * s.n[0] + y * s.n[1]


class Harbour:
    def __init__(s, spec, pieces=None):
        s.spec = read(spec, "the harbour", name=MUST, seed=1, note="", bed=BED, shoals=[], start=[0, 0], runs=MUST, land_depth=30, country=140, ground="paving", paving=[], slips=[], stairs=[], piers=[], jetties=[], gangways=[], cranes=[], frontage=[], breakwaters=[], boats=[], rails=[], moorings=[], lamps=[], place=[], scatter=[], walk_start=None, reach=[], cameras=[])
        if s.spec.ground not in ("paving", "earth", "grass"): no("\"ground\" is paving, earth or grass, not \"%s\"", s.spec.ground)
        if s.spec.walk_start: read(s.spec.walk_start, "walk_start", on=MUST, at=MUST, back=MUST)
        s.shore = None; s.pieces = pieces or O.Pieces(); s.rng = random.Random(s.spec.seed); s.L = O.Layout(s.pieces, s.spec.name, s.spec.seed); s.boxes = {}; s.runs, s.order, s.named, s.reach, s.levels, s.boats, s.corners, s.keep, s.climb, s.left_out, s.sweeps, s.ways, s.driven, s.standing = {}, [], {}, [], [dict(name="quay", z=0., by="")], [], [], [], [], [], [], [], [], []
        s.shoals = [read(q, "shoal %d" % (i + 1), points=MUST, z=MUST) for i, q in enumerate(s.spec.shoals)]
        for step in ("quay", "paving", "slips", "stairs", "piers", "jetties", "gangways", "cranes", "frontage", "breakwaters", "boats", "rails", "place", "moorings", "lamps", "scatter"): getattr(s, "do_" + step)()
        s.do_land(); s.do_walk(); s.do_checks(); s.do_plan()

    # ---- helpers ----
    def piece(s, key, what):
        try: return s.pieces.find(key)
        except KeyError as e: no("%s: %s", what, e.args[0])
    def run(s, name, what):
        if name not in s.runs: no("%s: there is no run \"%s\"; the runs are: %s", what, name, ", ".join(s.runs))
        return s.runs[name]
    def name(s, given, kind, thing):
        n = given or "%s %d" % (kind, sum(1 for q in s.named.values() if q["kind"] == kind) + 1)
        if n in s.named or n in s.runs: no("two things are called \"%s\"", n)
        s.named[n] = dict(kind=kind, thing=thing); return n
    def claim(s, r, a, b, what):
        """Takes a stretch of the quay edge; two things cannot have the same one."""
        if a < -1e-6 or b > r.length + 1e-6: no("%s needs the quay edge from %.1f to %.1f m, but run \"%s\" is only %.1f m long", what, a, b, r.name, r.length)
        for c, d, w in r.claims:
            if a < d - 1e-6 and b > c + 1e-6: no("%s (%.1f to %.1f m) and %s (%.1f to %.1f m) need the same stretch of run \"%s\"", what, a, b, w, c, d, r.name)
        r.claims.append((a, b, what))
    def tie(s, a, la, b, lb):
        """Two connections that already lie on each other: counted and measured as a joint."""
        a.joined[la] = (b, lb); b.joined[lb] = (a, la); s.L.allow(a, b)
    def bed(s, x, y): return max([float(q.z) for q in s.shoals if inside((x, y), q.points)] or [float(s.spec.bed)])
    def settle(s, *items):
        """Feet, pads and foundations are let into the paving, decks and walls they stand on: these pairs may touch."""
        for it in items:
            if it.piece.lo[2] < -.02 or it.pos[2] < -.05: [s.L.allow(it, q) for q in s.L.items if q is not it and q.group in ("paving", "quay wall", "pier", "slip", "stairs") and not O.apart(it.foot(), q.foot(), 0.)]
    def box(s, it):
        """Outline in plan, lowest and highest point. The loose blocks at the foot of the scoured wall ORRA-1582 lie on the sea bed, below every keel."""
        if it.id not in s.boxes:
            c = [q[2] for q in it.corners()]; l, h = it.piece.lo, it.piece.hi; y = -.05 if it.piece.name[5:9] == "1582" else l[1]; s.boxes[it.id] = (it, [it.at(p)[:2] for p in ((l[0], y, l[2]), (h[0], y, l[2]), (h[0], h[1], l[2]), (l[0], h[1], l[2]))], min(c), max(c))
        q = s.boxes[it.id]; return q[1:] if q[0] is it else (s.boxes.pop(it.id), s.box(it))[1]
    def hits(s, foot, z0, z1, skip=(), tol=.02):
        out = []
        for q in s.L.items:
            if q in skip or q.group == "paving" or "QuayJib" in q.piece.name: continue            # the jib has a test of its own
            f, a, b = s.box(q)
            if min(z1, b) - max(z0, a) > tol and not O.apart(foot, f, tol): out.append(q)
        return out
    def in_the_way(s, it):
        """True if a movable thing (lamp, bollard, crate) stands in something else or on a way that has to stay clear."""
        f, z0, z1 = s.box(it); return bool([q for q in s.hits(f, max(z0, it.pos[2] + .05), z1, (it,)) if q.group not in ("quay wall", "pier")]) or any(not O.apart(f, k, 0.) for k in s.keep)
    def rect(s, r, a, b, c, d): return [r.P(a, c)[:2], r.P(b, c)[:2], r.P(b, d)[:2], r.P(a, d)[:2]]

    # ---- quay walls, corners, openings ----
    def do_quay(s):
        S = s.spec; openings = {}; E = []
        if not S.runs: no("the harbour has no quay: \"runs\" is empty")
        for i, q in enumerate(S.runs): E.append(read(q, "run %d" % (i + 1), name="run %d" % (i + 1), yaw=MUST, length=MUST, walls=None, walkway=None))
        for w, L, keys in (("slip", S.slips, SLIP_KEYS), ("stairs", S.stairs, STAIR_KEYS)):      # these cut into the walls, so they are read before the walls are placed
            for i, q in enumerate(L): read(q, "%s %d" % (w, i + 1), **keys)
        for q in S.slips:
            openings.setdefault(q["on"], []).append((q["at"], 4., "slip"))
        for q in S.stairs:
            if str(q.get("piece")) == "1087": openings.setdefault(q["on"], []).append((q["at"], 6., "stair"))
        V = [float(v) for v in S.start]; last = None
        for i, e in enumerate(E):
            if e.name in s.runs: no("two runs are called \"%s\"", e.name)
            W = [str(w) for w in e.walls] if e.walls else None
            for w in W or []:
                if w not in WALL: no("run \"%s\": %s is not a quay wall; choose from %s", e.name, w, ", ".join(WALL))
            if W and len({WALL[w][1] for w in W}) > 1: no("run \"%s\" mixes %s: these walls have different faces. Give each kind its own run", e.name, " and ".join(sorted(set(W))))
            fam = WALL[W[0]][1] if W else "quay"; step = WALL[W[0]][0] if W else 4; a = math.radians(e.yaw); u = (math.cos(a), math.sin(a)); turn = 0. if last is None else O.wrap(e.yaw - last.yaw); lapped = False
            if last is not None:
                if abs(turn) > 90.01: no("corner between \"%s\" and \"%s\" turns by %.0f degrees; there is no corner piece, and beyond 90 degrees the walls do not close", last.name, e.name, abs(turn))
                rock = "rock" in (fam, last.family); c = 0. if rock else REBATE if turn > 45 else 0.; c = -1. if last.family == "rock" and fam != "rock" and turn > 0 else c; p = last.P(last.length + c); back = c if turn >= 0 else -1.
                if rock and turn > 0: back = -1. if fam == "rock" else .3      # at an outer corner the rock always covers the bare end of the wall
                V = [p[0] + u[0] * back, p[1] + u[1] * back]; lapped = not rock and (turn > 1 or -89 < turn < -1); kind = "straight on" if abs(turn) < 1 else "outer corner" if turn > 0 else "inner corner"; s.corners.append(dict(between=[last.name, e.name], turn_deg=round(turn, 2), kind=kind, at=[round(v, 3) for v in p[:2]], how="walls butt" if abs(turn) < 1 else "rock runs into the wall" if rock else "both walls run through each other, %s, one coping %.0f mm lower" % ("%.0f mm behind the faces" % (c * 1000) if c > .001 else "the faces meet in the edge", LAPPED * 1000) if turn > 0 else "the second wall starts 1 m behind the face of the first" + (", its coping %.0f mm lower" % (LAPPED * 1000) if lapped else "")))
            r = Run(e.name, e.yaw, 0., tuple(V)); r.corner = p[:2] if last is not None else tuple(V); r.family, r.turn, r.walls, r.inset = fam, turn, [], WALL[W[0]][3] if W else .5; O_ = sorted((q for q in openings.get(e.name, [])), key=lambda q: q[0] if isinstance(q[0], (int, float)) else 0); at, k, before = 0., 0, None
            if not isinstance(e.length, (int, float)) or e.length <= 0: no("run \"%s\": length %r is not a length", e.name, e.length)
            for q in O_:
                if not isinstance(q[0], (int, float)): no("the %s on run \"%s\" needs a number for \"at\"", q[2], e.name)
                if fam != "quay": no("run \"%s\" is built of %s; a %s can only be cut into a run of 0082, 1582 or 2082", e.name, fam, q[2])
            while at < e.length - 1e-6:
                o = next((q for q in O_ if abs(q[0] - at) < 1e-6), None); n = o[1] if o else step
                if at + n > e.length + 1e-6: no("run \"%s\" is %g m long; %s pieces of %g m%s end at %g or %g m", e.name, e.length, "wall", step, " and its openings" if O_ else "", at, at + n)
                if o: r.cells.append((at, n, o[2])); before = None; k += o[2] == "stair"
                else:
                    cut = next((q for q in O_ if at < q[0] < at + n), None)
                    if cut: no("the %s on run \"%s\" starts at %g m, in the middle of a wall piece; possible are %g or %g m", cut[2], e.name, cut[0], at, at + n)
                    w = W[len(r.walls) % len(W)] if W else s.rng.choices(("0082", "1582", "2082"), (6, 2, 2))[0]; ends = [z[0] for z in O_ if z[2] == "slip"] + ([e.length] if i + 1 < len(E) and O.wrap(E[i + 1].yaw - e.yaw) > 0 else []); starts = [z[0] + z[1] for z in O_ if z[2] == "slip"] + ([0.] if turn > 0 else [])
                    if not W and (r.walls and w == r.walls[-1].piece.name[5:9] or at in starts or at + n in ends): w = "0082"      # worn walls neither side by side nor at an outer corner, where their open joints would show the core
                    p = s.piece(w, "run " + e.name); low = -LAPPED if lapped and not r.walls and at == 0 else 0.
                    if before is not None and before.pos[2] == WALL[w][2]: it = s.L.join(p, "start", before, "end", "quay wall")
                    else:
                        it = s.L.put(p, r.P(at, 0, WALL[w][2] + low), r.yaw, "quay wall")
                        if before is not None: s.tie(before, "end", it, "start")
                    before = it; r.walls.append(it); r.cells.append((at, n, "wall")); k += 1
                at += n
            for q in O_:
                if not any(abs(c[0] - q[0]) < 1e-6 and c[2] == q[2] for c in r.cells): no("the %s at %g m lies outside run \"%s\", which is %g m long", q[2], q[0], e.name, e.length)
            r.length = at; r.way = e.walkway if e.walkway is not None else fam != "rock" and at >= 16; s.runs[r.name] = r; s.order.append(r)
            if last is not None and last.walls and r.walls: [s.L.allow(x, y) for x in last.walls[-2:] for y in r.walls[:2]]
            last = r
        for r in s.order:
            if r.family == "rock": s.shoals.append(argparse.Namespace(points=[[round(v, 3) for v in p] for p in s.rect(r, 0., r.length, -9., 1.5)], z=-3.2))      # the rock pieces are 3.4 m high: the sea bed rises in front of them
        first = s.runs[S.walk_start["on"]] if isinstance(S.walk_start, dict) and S.walk_start.get("on") in s.runs else max((r for r in s.order), key=lambda r: (r.way, r.length)); s.front = first

    def do_paving(s):
        for i, q in enumerate(s.spec.paving):
            w = "paving %d" % (i + 1); q = read(q, w, on=MUST, strips=MUST, **{"from": 0, "to": None}); r = s.run(q.on, w); a0, a1 = grid(getattr(q, "from"), w + ": from", 1.), grid(q.to if q.to is not None else int(r.length), w + ": to", 1.); back = 1.; k = s.order.index(r); more = [4. * math.ceil(sum(PAVE[str(z)][2] * (1 + (str(z) == "0102")) for z in q.strips if str(z) in PAVE) / 4) + 4.] * 2      # at an inner corner the strips run on to the line that halves it
            a0 -= more[0] if "from" not in s.spec.paving[i] and k and r.turn < -1 else 0; a1 += more[1] if q.to is None and k + 1 < len(s.order) and s.order[k + 1].turn < -1 else 0
            for key in q.strips:
                key = str(key)
                if key not in PAVE: no("%s: %s is not a paving strip; choose from %s", w, key, ", ".join(PAVE))
                P, long, wide, mid = PAVE[key]; lanes = 2 if key == "0102" else 1; wide *= lanes
                for k in range(int((a1 - a0) // long)):
                    at = a0 + k * long; R = s.rect(r, at, at + long, back, back + wide)
                    if any(c[2] != "wall" and at < c[0] + c[1] + (1 if c[2] == "slip" else 0) and at + long > c[0] - (1 if c[2] == "slip" else 0) and back < (s.depth(r, c[0]) if c[2] == "slip" else 5.2) for c in r.cells): continue
                    if not s.own_side(r, R): continue
                    for l in range(lanes): s.L.put(P[(k + l) % len(P)], r.P(at + (long / 2 if mid else 0), back + wide / lanes * (l + .5)), r.yaw, "paving")
                back += wide
    def depth(s, r, at):
        q = next(q for q in s.spec.slips if q.get("on") == r.name and q.get("at") == at); return q.get("inside", 5) * SLIP.get(q.get("kind", "stone"), SLIP["stone"])["long"] + REBATE
    def own_side(s, r, R):
        """Paving stops at the line that halves a corner, so that two runs do not lie over each other."""
        i = s.order.index(r)
        for j, end in ((i - 1, 0), (i + 1, 1)):
            if j < 0 or j >= len(s.order): continue
            q = s.order[j]; V = (q if end else r).corner; m = (r.u[0] + q.u[0], r.u[1] + q.u[1]); f = 1 if end else -1
            if any(((p[0] - V[0]) * m[0] + (p[1] - V[1]) * m[1]) * f > .02 for p in R): return False
        return True

    def do_slips(s):
        for i, q in enumerate(s.spec.slips):
            w = "slip %d" % (i + 1); q = read(q, w, **SLIP_KEYS); r = s.run(q.on, w); w = s.name(q.name, "slip", q)
            if q.kind not in SLIP: no("%s: kind \"%s\" is unknown; choose from %s", w, q.kind, ", ".join(SLIP))
            K = SLIP[q.kind]; n = int(q.inside) + int(q.outside); D = q.inside * K["long"]; s.claim(r, q.at, q.at + 4., w)
            if n * K["fall"] < -LOW + .1 - 1e-6: no("%s ends at z = %.1f m, above low water (%.1f): %d pieces are needed, it has %d", w, -n * K["fall"], LOW, math.ceil((-LOW + .1) / K["fall"] - 1e-6), n)
            for k in range(int(q.inside), n):
                f = -k * K["fall"] - K["body"]; b = s.bed(*r.P(q.at + 2, D - (k + .5) * K["long"])[:2])
                if f > b + .45: no("%s: piece %d outside the quay would hang %.1f m above the sea bed (%.1f m); put more pieces inside, or give a shoal there", w, k + 1, f - b, b)
            m = math.ceil((D - 1e-6) / 4); Lw, Rw = [], []; extra = m * 4 - D
            for k in range(m): Lw.append(s.L.put("0082" if k % 2 else "1582" if k == 2 else "0082", r.P(q.at + REBATE, REBATE + 4 * k, -LAPPED if not k else 0), r.yaw + 90, "quay wall")); Rw.append(s.L.put("0082", r.P(q.at + 4 - REBATE, REBATE + 4 * (k + 1), -LAPPED if not k else 0), r.yaw - 90, "quay wall"))
            for k in range(m - 1): s.tie(Lw[k], "end", Lw[k + 1], "start"); s.tie(Rw[k], "start", Rw[k + 1], "end")
            near = [p for c, p in zip([c for c in r.cells if c[2] == "wall"], r.walls) if abs(c[0] + c[1] - q.at) < .1 or abs(c[0] - q.at - 4) < .1]; [s.L.allow(a, b) for a in near for b in (Lw[0], Rw[0], *Lw[1:2], *Rw[1:2])]
            s.corners.append(dict(between=[r.name, w], turn_deg=90, kind="outer corner", at=[round(v, 3) for v in r.P(q.at)[:2]], how="side walls of the slip run through the quay wall, %.0f mm behind the faces" % (REBATE * 1000))); lanes = []
            for off in K["lanes"]:
                last = None
                for k in range(n):
                    p = (q.modules or [])[k] if q.modules and k < len(q.modules) else K["upper"] if k * K["fall"] < .95 else K["tidal"]; p = s.piece(p, w); it = s.L.put(p, r.P(q.at + off, D), r.yaw - 90, "slip") if last is None else s.L.join(p, "upper", last, "lower", "slip"); s.L.allow(it, *Lw, *Rw, *r.walls); [s.L.allow(it, z) for z in lanes]; last = it; lanes.append(it)
            wet = next(k for k in range(n) if (k + 1) * K["fall"] >= -MEAN); s.reach.append((w + ", at the mean water line", lanes[wet].at((K["long"] * .4, 0, -K["fall"] * .4)))); s.levels.append(dict(name=w, z=round(-n * K["fall"], 2), by="ramp 1 in %g, %d pieces of ORRA-%s" % (K["long"] / K["fall"], n, K["upper"][:4]))); r.notches.append((q.at, q.at + 4., D + REBATE, "slip")); s.named[w].update(run=r, at=q.at, depth=D, items=lanes); s.keep.append(s.rect(r, q.at - .3, q.at + 4.3, D - .2, D + 4.)); q.extra = extra

    def do_stairs(s):
        for i, q in enumerate(s.spec.stairs):
            w = "stair %d" % (i + 1); q = read(q, w, **STAIR_KEYS); r = s.run(q.on, w); w = s.name(q.name, "stair", q); q.piece = str(q.piece); at = grid(q.at, w + ": at")
            if q.piece == "1087":
                s.claim(r, at, at + 6, w); it = s.L.put("1087", r.P(at), r.yaw, "stairs")
                for c, p in zip([c for c in r.cells if c[2] == "wall"], r.walls):
                    if abs(c[0] + c[1] - at) < 1e-6: s.tie(p, "end", it, "start")
                    if abs(c[0] - at - 6) < 1e-6: s.tie(it, "end", p, "start")
                r.notches.append((at + .6, at + 5.4, 4.7, "stair")); s.reach.append((w + ", lowest step", it.at((1.8, .45, -2.28)))); s.levels.append(dict(name=w, z=-2.45, by="14 steps of ORRA-1087")); s.keep.append(s.rect(r, at, at + 6, 5., 8.)); continue
            if q.piece not in STAIR: no("%s: %s is not a quay stair; choose from 1087, %s", w, q.piece, ", ".join(STAIR))
            if r.family not in ("quay",): no("%s: ORRA-%s is made for the upright quay walls 0082, 1582 and 2082, not for \"%s\"", w, q.piece, r.name)
            n, land = STAIR[q.piece]; long = n + (3 if q.piece == "1587" and q.landing else 0); s.claim(r, at, at + long, w); it = s.L.put(q.piece, r.P(at + (.5 if q.piece == "0587" else 0)), r.yaw, "stairs"); s.settle(it); s.L.allow(it, *r.walls)
            if land is None: s.climb.append(dict(name=w, piece=it.piece.name, note="for climbing only; the character needs a ladder volume")); continue
            s.reach.append((w + ", landing", it.at(land))); s.levels.append(dict(name=w, z=land[2], by="steps of ORRA-" + q.piece)); s.keep.append(s.rect(r, at - .3, at + 1.8, 0., 2.6)); s.standing.append(it)
            if q.piece == "1587" and q.landing: d = s.L.put("1581", r.P(at + 2.75), r.yaw, "pier"); s.L.allow(it, d); s.reach.append((w + ", half-tide landing", d.at((1.5, -1.2, -1.25)))); s.driven.append(d)

    # ---- piers, jetties, gangways ----
    def do_piers(s):
        for i, q in enumerate(s.spec.piers):
            w = "pier %d" % (i + 1); q = read(q, w, name=None, on=MUST, at=MUST, kind="timber", modules=MUST, wide=1, head=0, rails=[], patched=0); r = s.run(q.on, w); w = s.name(q.name, "pier", q); at = grid(q.at, w + ": at")
            if q.kind not in DECK: no("%s: kind \"%s\" is unknown; choose from %s", w, q.kind, ", ".join(DECK))
            if r.family == "inlet": no("%s: the leaning bank ORRA-2582 stands 0.9 m out at its foot; a pier needs an upright wall", w)
            K = DECK[q.kind]; n = K["size"]; s.claim(r, at, at + n * q.wide, w); cells = [(x, y) for y in range(int(q.modules)) for x in range(int(q.wide))]; y1 = int(q.modules) - 1; cells += [(x, y1) for x in list(range(-int(q.head), 0)) + list(range(int(q.wide), int(q.wide) + int(q.head)))]; D = {}
            if q.modules < 1: no("%s has no pieces", w)
            patched = set(s.rng.sample([c for c in cells if c != (0, 0)], min(int(q.patched), len(cells) - 1))) if K["other"] else set()
            for c in cells:
                p = s.piece((K["other"] if c in patched else K["deck"])[0], w); x, y = c; a = D.get((x, y - 1)); b = D.get((x - 1, y)); d = D.get((x + 1, y))
                it = s.L.join(p, "shore", a, "sea", "pier") if a else s.L.join(p, "x-", b, "x+", "pier") if b else s.L.join(p, "x+", d, "x-", "pier") if d else s.L.put(p, r.P(at, 0.), r.yaw, "pier"); D[c] = it
                for (o, l, m) in (((x - 1, y), "x-", "x+"), ((x + 1, y), "x+", "x-"), ((x, y - 1), "shore", "sea")):
                    if o in D and l not in it.joined: s.tie(it, l, D[o], m)
                if y == 0: s.L.allow(it, *r.walls)
                for l in ("bent 1", "bent 2"): b = s.L.join(K["bents"][s.rng.random() < (.5 if c in patched else .12) and len(K["bents"]) > 1], "deck", it, l, "piles"); s.driven.append(b); [s.L.allow(b, z) for z in D.values()]
            for l in q.rails:
                if l not in ("left", "right", "sea"): no("%s: rails can be \"left\", \"right\" and \"sea\", not \"%s\"", w, l)
            if q.rails and q.kind != "timber": no("%s: the rail ORRA-0097 is made for the timber deck ORRA-0081 only", w)
            s.named[w].update(run=r, at=at, cells=D, size=n, wide=n * q.wide, long=n * q.modules, rails=set(q.rails), busy=set(), q=q); end = D[(0, y1)]; s.reach.append((w + ", outer end", end.at((n / 2, -n + .9, 0)))); s.keep.append(s.rect(r, at + .3, at + n * q.wide - .3, 0., 3.))
        for w, t in s.named.items():
            if t["kind"] == "pier": s.gang_wants(w, t)
    def gang_wants(s, w, t):
        """Which deck sides must stay without a rail: a gangway starts there. Then the rails are set."""
        for g in s.spec.gangways:
            f = g.get("from") if isinstance(g, dict) else None
            if isinstance(f, dict) and f.get("pier") == w: t["busy"].add((f.get("side", "sea"), int(f.get("module", t["q"].modules)) - 1))
        ref = s.pieces.find("0081_TimberWharfDeck"); X = [c[0] for c in t["cells"]]; Y = max(c[1] for c in t["cells"])
        for (x, y), d in sorted(t["cells"].items()):
            for side, links, step in (("left", ("rail x+1", "rail x+2"), (1, 0)), ("right", ("rail x-1", "rail x-2"), (-1, 0)), ("sea", ("rail sea 1", "rail sea 2"), (0, 1))):
                if side not in t["rails"] or (x + step[0], y + step[1]) in t["cells"] or (side, y) in t["busy"]: continue
                if side == "sea" and y != Y: continue
                for l in links:
                    p, e = ref.links[l]; e = O.turn(d.R, e); a = s.L.put("0097", d.at(p), 0, "rail"); yaw = math.degrees(math.atan2(-e[1], -e[0])) - 90; s.L.items.pop(); c = O.turn(O.matrix(yaw), (1, 0, 0)); a = s.L.put("0097", [m - k for m, k in zip(d.at(p), c)], yaw, "rail"); s.L.allow(a, d)
                    if l in d.piece.links: s.tie(a, "deck edge", d, l)
        R = [a for a in s.L.items if a.group == "rail"]; [s.L.allow(a, b) for a in R for b in R if a.id < b.id and not O.apart(a.foot(), b.foot(), 0)]

    def do_jetties(s):
        for i, q in enumerate(s.spec.jetties):
            w = "jetty %d" % (i + 1); q = read(q, w, name=None, on=MUST, at=MUST, modules=MUST); r = s.run(q.on, w); w = s.name(q.name, "jetty", q); at = grid(q.at, w + ": at"); s.claim(r, at - .8, at + .8, w); last = None
            for k in range(int(q.modules)):
                it = s.L.put("0581_WharfDeck_FingerJetty", r.P(at), r.yaw - 90, "pier") if last is None else s.L.join("0581_WharfDeck_FingerJetty", "x-", last, "x+", "pier"); b = s.L.join("0581_WharfDeck_PoleBent", "deck", it, "bent", "piles", yaw=it.yaw + 180 * (k % 2)); s.driven.append(b); last = it; s.L.allow(it, *r.walls)
            s.reach.append((w + ", outer end", last.at((2.4, 0, 0)))); s.named[w].update(run=r, at=at, items=[last], long=3. * q.modules, wide=1.44, out=r.yaw - 90, origin=r.P(at)); s.keep.append(s.rect(r, at - .7, at + .7, 0., 2.5))

    def do_gangways(s):
        for i, q in enumerate(s.spec.gangways):
            w = "gangway %d" % (i + 1); q = read(q, w, name=None, on=None, at=None, piece="0086", pontoons=["0088"], **{"from": None}); w = s.name(q.name, "gangway", q); g = str(q.piece); f = getattr(q, "from")
            if g not in GANG: no("%s: %s is not a gangway to a pontoon; choose from %s", w, g, ", ".join(GANG))
            if not q.pontoons: no("%s ends in the water: \"pontoons\" is empty", w)
            for p in q.pontoons:
                if str(p) not in FITS[g]: no("%s: ORRA-%s does not reach pontoon %s; it is made for %s", w, g, p, ", ".join(FITS[g]))
            a, b = GANG[g]; p = s.piece(g, w)
            if f:
                f = read(f, w + ": from", pier=MUST, module=None, side="sea"); t = s.named.get(f.pier)
                if not t or t["kind"] != "pier": no("%s starts at \"%s\", but there is no pier of that name", w, f.pier)
                y = int(f.module or t["q"].modules) - 1; X = [c[0] for c in t["cells"] if c[1] == y]
                if not X: no("%s: pier \"%s\" has no module %s", w, f.pier, f.module)
                d = t["cells"][(max(X) if f.side == "left" else min(X) if f.side == "right" else sorted(X)[len(X) // 2], y)]; l = {"left": "x+", "right": "x-", "sea": "sea"}.get(f.side) or no("%s: side \"%s\" is unknown (left, right, sea)", w, f.side)
                if f.side == "sea" and y != max(c[1] for c in t["cells"]): no("%s: module %d of \"%s\" has no sea side", w, y + 1, f.pier)
                it = s.L.join(p, a, d, l, "gangway"); r = t["run"]; [s.L.allow(it, z) for z in s.L.items if z.group in ("piles",) and z in [m for m, _ in d.joined.values()]]
            else:
                if q.on is None or q.at is None: no("%s: say where it starts, with \"on\" and \"at\" or with \"from\"", w)
                r = s.run(q.on, w); at = grid(q.at, w + ": at"); s.claim(r, at - .9 if g != "1086" else at - 1.7, at + .9 if g != "1086" else at + 1.7, w); it = s.L.put(p, r.P(at), r.yaw - 90, "gangway"); s.L.allow(it, *[x for x in s.L.items if x.group in ("quay wall", "paving")]); s.keep.append(s.rect(r, at - 1., at + 1., 0., 3.5))
            chain, last = [], None
            for k, c in enumerate(q.pontoons):
                c = str(c); F = FLOAT[c]; n = s.L.join(c, F[0], it, b, "pontoon", yaw=it.yaw) if last is None else s.L.join(c, "x-", last, "x+", "pontoon"); s.L.allow(it, n); chain.append(n); last = n
                if abs(n.pos[2] - MEAN) > .02: no("%s: pontoon %s would float at %.2f m instead of the mean water %.1f m", w, c, n.pos[2], MEAN)
                for l in [l for l in n.piece.links if "post" in l]: P = n.link(l)[0]; h = s.L.put("0083", (P[0], P[1], 0.), n.yaw, "piles"); s.L.allow(h, n); s.driven.append(h)
                b0 = max(s.bed(*c2) for c2 in n.foot()); 
                if LOW + n.piece.lo[2] - b0 < .15: no("%s: pontoon %d would sit on the sea bed at low water (bed %.1f m)", w, k + 1, b0)
                s.reach.append(("%s, pontoon %d" % (w, k + 1), n.at((.6, 0, n.piece.links["x+"][0][2] if "x+" in n.piece.links else .27))))
            e = it.link(b)[0]; long = math.dist(e[:2], it.pos[:2]); s.levels.append(dict(name=w, z=round(chain[0].pos[2] + FLOATDECK(chain[0].piece), 2), by="gangway ORRA-%s, %.1f m, falls 1 in %.0f at mean water" % (g, long, long / -e[2]))); s.named[w].update(run=r, chain=chain, out=it.yaw, items=[it], F=FLOAT[str(q.pontoons[0])])

    # ---- cranes, buildings, breakwater ----
    def do_cranes(s):
        for i, q in enumerate(s.spec.cranes):
            w = "crane %d" % (i + 1); q = read(q, w, name=None, on=MUST, at=MUST, piece="1093", swing=0, sweep="full"); r = s.run(q.on, w); w = s.name(q.name, "crane", q); at = grid(q.at, w + ": at"); k = str(q.piece)
            if k not in CRANE: no("%s: %s is not a quay crane of this tool; choose from %s", w, k, ", ".join(CRANE))
            back = CRANE[k]; s.claim(r, at - 1.8, at + 1.8, w)
            if k == "0093": it = s.L.put("0093", r.P(at, back), r.yaw - 90, "crane"); s.settle(it); s.standing.append(it); s.named[w].update(run=r, axis=it.pos); continue
            a = s.L.put("1093_CraneLatticeFrame_Pedestal", r.P(at, back), r.yaw, "crane"); b = s.L.put("1093_CraneLatticeFrame_QuayJib", r.P(at, back), r.yaw + q.swing, "crane"); s.L.allow(a, b); s.settle(a); s.named[w].update(run=r, axis=a.pos, jib=b); sweep = [-180, 180] if q.sweep == "full" else q.sweep
            if not (isinstance(sweep, (list, tuple)) and len(sweep) == 2 and sweep[0] < sweep[1]): no("%s: \"sweep\" is \"full\" or two angles, for example [-90, 90]", w)
            if not sweep[0] - 1e-6 <= q.swing <= sweep[1] + 1e-6: no("%s: the jib stands at %g degrees, outside its sweep %s", w, q.swing, list(sweep))
            s.sweeps.append((w, a, b, r, sweep))

    def do_frontage(s):
        for i, q in enumerate(s.spec.frontage):
            w = "frontage %d" % (i + 1); q = read(q, w, on=MUST, back=MUST, row=MUST, **{"from": 0}); r = s.run(q.on, w); at = grid(getattr(q, "from"), w + ": from"); back = grid(q.back, w + ": back"); last = None
            for e in q.row:
                e = str(e).split()
                if e[0] == "gap": at += grid(float(e[1]), w + ": gap"); last = None; continue
                key, n = (e[0].split("*") + ["1"])[:2]; n = int(n)
                if key == "1094":
                    B = []
                    for k in range(n): B.append(s.L.put("1094_StorageShed_TransitBay", r.P(at + .4, back), r.yaw, "building") if not k else s.L.join("1094_StorageShed_TransitBay", "bay_start", B[-1], "bay_end", "building"))
                    x = s.L.join("1094_StorageShed_TransitEnd", "bay", B[0], "end_wall_start", "building"); y = s.L.put("1094_StorageShed_TransitEnd", B[-1].at((5, 9, 0)), r.yaw + 180, "building"); D = [s.L.put("1094_StorageShed_TransitDoor", b.at((s.rng.choice((0., 1.2, 2.5)), -.02, 0)), r.yaw, "building") for b in B]; A = B + [x, y] + D; s.L.allow(*A); s.settle(*A); at += 5 * n + .8; s.reach += [("transit shed, bay %d" % (k + 1), b.at((2.5, 3.5, 0))) for k, b in enumerate(B)]; last = None; continue
                p = s.piece(key, w); z = FLOOR.get(p.name[5:9], .15 if p.category == "Modular town architecture" else 0.)
                for k in range(n):
                    if last is not None and p.name[5:9] == "0094" == last.piece.name[5:9]: it = s.L.join(p, "left neighbour", last, "right neighbour", "building"); at = r.local(it.pos)[0] + 4
                    else:
                        x = math.ceil((at - p.lo[0]) * 4 - 1e-6) / 4
                        if last is not None and p.name[5:9] == "0094": x = at - p.lo[0]
                        it = s.L.put(p, r.P(x, back, z), r.yaw, "building"); at = x + (4 if p.name[5:9] == "0094" else p.hi[0]) + .02
                    s.settle(it); last = it
                    for l, (c, d) in p.links.items():
                        if l == "door" or "_S_floor0_" in l and "door" in l or l in ("side_S", "land door"):
                            c2 = [c[0] - d[0] * .8, c[1] - d[1] * .8, c[2]]; s.reach.append(("%s, %s" % (p.name[5:], l.replace("main_S_floor0_", "").replace("_S_floor0_", " ").replace("_", " ")), it.at(c2))); s.keep.append([it.at((c[0] + a, c[1] + e2, 0))[:2] for a, e2 in ((-.9, -3.2), (.9, -3.2), (.9, .2), (-.9, .2))])
            if at > r.length + 12: no("%s: the row is %.1f m long and runs %.1f m past the end of run \"%s\"", w, at - getattr(q, "from"), at - r.length, r.name)
            s.standing += [x for x in s.L.items if x.group == "building" and x not in s.standing]

    def do_breakwaters(s):
        for i, q in enumerate(s.spec.breakwaters):
            w = "breakwater %d" % (i + 1); q = read(q, w, name=None, on=MUST, at=MUST, segments=MUST, sea="left", beacon=False, head=True); r = s.run(q.on, w); w = s.name(q.name, "breakwater", q); at = grid(q.at, w + ": at"); n = int(q.segments); right = q.sea == "right"
            if q.sea not in ("left", "right"): no("%s: \"sea\" is \"left\" or \"right\", as you walk out", w)
            way = (-1.1, 2.78) if right else (-2.78, 1.1); s.claim(r, max(at + way[0], 0), at + way[1], w); S = []      # paved way of the mole; its armour stones lie on local -Y. The stones of the start are toothed, so it goes 0.6 m into the quay
            if n < 1: no("%s has no segments", w)
            for k in range(n):
                p = s.piece("1098", w)
                if right: it = s.L.put(p, r.P(at, .6, -LAPPED), r.yaw - 90, "breakwater") if not k else s.L.join(p, "start", S[-1], "end", "breakwater")
                else: it = s.L.put(p, r.P(at, -7.4, -LAPPED), r.yaw + 90, "breakwater") if not k else s.L.join(p, "end", S[-1], "start", "breakwater")
                S.append(it)
            s.L.allow(*S); [s.L.allow(x, *[z for z in s.L.items if z.group in ("quay wall", "paving", "slip")]) for x in S[:2]]; s.named[w].update(run=r, items=S, long=8. * n, out=r.yaw - 90); s.standing += S
            far = lambda x, y, z=0: S[-1].at((x if right else 8 - x, y, z)); H = []      # x = metres out from the start of the last segment, y towards the harbour
            if q.head:                                         # no end piece in the library: three straight quay walls close the open end and carry the light. 0.12 m broader than the mole, so its toothed stones end inside them
                m, u0, u1, v0, v1 = S[-1].yaw, 7.6, 11.6, -1.17, 2.83; put = lambda p, u, v, z, yaw: s.L.put(p, far(u, v, z), yaw, "breakwater", "mole head")
                H = [put("0082", u1 if right else u0, v1 + REBATE, LAPPED, m + 180), put("0082", u0 if right else u1, v0 - REBATE, LAPPED, m), put("0082", u1 + REBATE, v0 if right else v1, 0, r.yaw)]; s.standing += H
                H += [put("1602_QuayStreet_1m_" + "AB"[k % 2], u1 - 2.05, k - .7 if right else k + .3, -.03, r.yaw) for k in range(3)]; s.L.allow(*H, *S)
            if q.beacon: b = s.L.put("1096", far(9.67, .83) if q.head else far(5.8, .95), r.yaw, "breakwater"); s.L.allow(b, *S, *H)
            s.reach.append((w + ", outer end", far(10.5 if q.head and not q.beacon else 7. if q.head or not q.beacon else 2.6, 1.))); s.keep.append(s.rect(r, at + way[0] + .3, at + way[1] - .3, 0., 3.))

    # ---- boats ----
    def do_boats(s):
        for i, q in enumerate(s.spec.boats):
            w = "boat %d" % (i + 1); q = read(q, w, name=None, piece=MUST, beside=None, side=None, at=MUST, off=.35, heading="out", yaw=0, dries=False); p = s.piece(q.piece, w); w = s.name(q.name, "boat", q); 
            if p.lo[2] > -.05: no("%s: %s is made to stand ashore, not to float; use \"place\"", w, p.name)
            if (q.beside is None) != isinstance(q.at, list): no("%s: \"at\" is a number of metres along the thing it lies beside, or a point [x, y] without \"beside\"", w)
            if q.beside is None: x, y = q.at[:2]; it = s.L.put(p, (x, y, MEAN), q.yaw, "boat", w)
            else:
                at = grid(q.at, w + ": at")
                if q.beside in s.runs: r = s.runs[q.beside]; o, u, n, base, long = r.P(0), r.u, (-r.n[0], -r.n[1]), 0., r.length
                elif s.named.get(q.beside, {}).get("kind") in ("pier", "gangway", "jetty", "breakwater"):
                    t = s.named[q.beside]; r = t["run"]
                    if q.side not in ("left", "right"): no("%s: say on which side of \"%s\" it lies: \"left\" or \"right\", as you walk out", w, q.beside)
                    m = 1 if q.side == "left" else -1
                    if t["kind"] == "gangway": c = t["chain"]; a = math.radians(t["out"]); u = (math.cos(a), math.sin(a)); n = (-u[1] * m, u[0] * m); o = c[0].at((c[0].piece.links.get("x-", ((-2, 0, 0),))[0][0], 0, 0)); base = t["F"][2 if m > 0 else 1]; long = sum(z.piece.links["x+"][0][0] * 2 if "x+" in z.piece.links else 2.7 for z in c)
                    elif t["kind"] == "breakwater":
                        r = t["run"]; u = (-r.n[0], -r.n[1]); n = (r.u[0] * m, r.u[1] * m); o = r.P(t["thing"].at); base = 2.85; long = t["long"]
                        if q.side == t["thing"].sea: no("%s would lie on the armour stones of \"%s\"; its berths are on the other side", w, q.beside)
                    else: u = (-r.n[0], -r.n[1]); n = (r.u[0] * m, r.u[1] * m); h = t["wide"]; o = r.P(t["at"] + (h if m > 0 else 0)) if t["kind"] == "pier" else r.P(t["at"]); base = 0. if t["kind"] == "pier" else 1.15; long = t["long"]
                else: no("%s lies beside \"%s\", but there is no run, pier, gangway, jetty or breakwater of that name", w, q.beside)
                if q.heading not in ("out", "in"): no("%s: \"heading\" is \"out\" (along the run, or away from the land) or \"in\"", w)
                f = 1 if q.heading == "out" else -1; h = (u[0] * f, u[1] * f); left = h[0] * n[1] - h[1] * n[0] < 0; half = p.hi[1] if left else -p.lo[1]; d = base + q.off + half; mid = (p.lo[0] + p.hi[0]) / 2; it = s.L.put(p, (o[0] + u[0] * at + n[0] * d - h[0] * mid, o[1] + u[1] * at + n[1] * d - h[1] * mid, MEAN), math.degrees(math.atan2(h[1], h[0])), "boat", w)
                if at < 0 or at > long + 1e-6: no("%s lies at %.1f m, but \"%s\" is only %.1f m long", w, at, q.beside, long)
            bad = [z for z in s.hits(it.foot(), MEAN + p.lo[2], MEAN + p.hi[2], (it,), .05)]
            if bad: no("%s (%s) would lie in %s at (%.1f, %.1f); move it or give it more \"off\"", w, p.name, ", ".join(sorted({(z.piece.name[5:] + " " + z.note).strip() for z in bad[:3]})), *it.pos[:2])
            f = it.foot(); b = max(s.bed(*c) for c in f + [(sum(c[0] for c in f) / 4, sum(c[1] for c in f) / 4)]); water = LOW + p.lo[2] - b; dry = water < KEEL
            if b > MEAN + p.lo[2]: no("%s: the bed at %.1f m is above its keel (%.2f m) even at mean water", w, b, MEAN + p.lo[2])
            if dry and not q.dries: no("%s (%s) has only %.2f m of water under the keel at low water (at least %.2f m); berth it further out, or write \"dries\": true if it may take the ground", w, p.name, water, KEEL)
            s.boats.append(dict(name=w, piece=p.name, draught_m=round(-p.lo[2], 2), bed_m=b, under_keel_at_low_water_m=round(water, 2), falls_dry=water <= 0, takes_the_ground=dry)); s.named[w].update(item=it)

    # ---- fittings, lamps, goods ----
    def do_rails(s):
        """Railings on the quay edge, piece joined to piece; they stop where a stair, a pier, a gangway or a crane needs the edge."""
        for i, q in enumerate(s.spec.rails):
            w = "rails %d" % (i + 1); q = read(q, w, on=MUST, piece="0097", to=MUST, **{"from": MUST}); r = s.run(q.on, w); k = next((k for k in RAIL if k.startswith(str(q.piece))), None) or no("%s: %s is not a railing for the quay edge; choose from %s", w, q.piece, ", ".join(z[:4] for z in RAIL)); a, b = grid(getattr(q, "from"), w + ": from"), grid(q.to, w + ": to"); n = RAIL[k]; last = None
            if a < 0 or b > r.length: no("%s: from %g to %g m does not lie on run \"%s\" (%g m)", w, a, b, r.name, r.length)
            while a + n <= b + 1e-6:
                if any(c < a + n - 1e-6 and e > a + 1e-6 for c, e, _ in r.claims): last = None; a += SNAP; continue
                it = s.L.put(k, r.P(a), r.yaw, "rail") if last is None else s.L.join(k, "start", last, "end", "rail"); s.settle(it); s.L.allow(it, *r.walls); r.claims.append((a, a + n, w)); last = it; a += n
    def do_place(s):
        for i, q in enumerate(s.spec.place):
            w = "place %d" % (i + 1); q = read(q, w, piece=MUST, on=MUST, at=MUST, back=MUST, turn=0, z=None, group="yard", walk=False, stands_in=False); r = s.run(q.on, w); p = s.piece(q.piece, w); z = q.z if q.z is not None else FLOOR.get(p.name[5:9], .15 if p.category == "Modular town architecture" else 0.); it = s.L.put(p, r.P(q.at, q.back, z), r.yaw + q.turn, q.group); s.settle(it)
            hard = [x for x in s.hits(it.foot(), max(s.box(it)[1], z + .06), s.box(it)[2], (it,), .05) if (min(x.id, it.id), max(x.id, it.id)) not in s.L.free]
            if hard and not q.stands_in: no("%s (%s) would stand in %s; move it, or write \"stands_in\": true if that is meant", w, p.name, ", ".join(sorted({x.piece.name[5:] for x in hard[:3]})))
            if hard: s.L.allow(it, *hard);
            if q.group == "piles": s.driven.append(it)
            elif z >= -.5: s.standing.append(it)
            for l, (c, d) in p.links.items():
                if q.walk and (l in ("entrance", "front", "door", "water side", "land side", "way in") or "_S_floor0_" in l and "door" in l): s.reach.append(("%s, %s" % (p.name[5:], l), it.at([c[0] - d[0] * .8, c[1] - d[1] * .8, c[2]]))); s.keep.append([it.at((c[0] + d[0] * e + d[1] * a, c[1] + d[1] * e + d[0] * a, 0))[:2] for a, e in ((-.8, -.2), (.8, -.2), (.8, 2.2), (-.8, 2.2))])
        for r in s.order:                                      # the clear way along the quay; movable things keep off it
            if r.way: s.keep.append(s.rect(r, 0, r.length, 1.45, 1.45 + WALKWAY + .2))
    def row(s, r, a, b, every, back, piece, group, what, turn=0., half=.4):
        """Things in a row along the quay. Where something is in the way the thing is moved by up to a metre, then left out."""
        n = 0
        for k in range(int((b - a) / every) + 1):
            for d in (0, .5, -.5, 1., -1.):
                at = a + k * every + d
                if at - half < 0 or at + half > r.length or back < 4 and any(c - .1 < at + half and e + .1 > at - half for c, e, _ in r.claims): continue
                it = s.L.put(piece, r.P(at, back), r.yaw + turn, group)
                if s.in_the_way(it): s.L.items.pop(); continue
                s.settle(it); n += 1; yield it, at; break
            else: s.left_out.append("%s at %.1f m on \"%s\"" % (what, a + k * every, r.name))
    def do_moorings(s):
        for i, q in enumerate(s.spec.moorings):
            w = "moorings %d" % (i + 1); q = read(q, w, on=MUST, piece="0085", every=8, rings=False, to=None, **{"from": 4}); r = s.run(q.on, w); p = s.piece(q.piece, w); half = max(-p.lo[0], p.hi[0]); back = .95 if p.name[5:9] == "1085" else .62
            for it, at in list(s.row(r, grid(getattr(q, "from"), w), q.to or r.length, grid(q.every, w + ": every"), back, p, "mooring", p.name[5:], 0., half)):
                if q.rings and r.family == "quay": g = s.L.put("0084", r.P(at, 0, -1.3), r.yaw, "mooring"); s.L.allow(g, *r.walls)
    def do_lamps(s):
        for i, q in enumerate(s.spec.lamps): w = "lamps %d" % (i + 1); q = read(q, w, on=MUST, piece="0261", every=12, back=MUST, to=None, turn=0, **{"from": 4}); r = s.run(q.on, w); list(s.row(r, grid(getattr(q, "from"), w), q.to or r.length, grid(q.every, w + ": every"), q.back, s.piece(q.piece, w), "lamp", "lamp", q.turn, 0.))
    def do_scatter(s):
        for i, q in enumerate(s.spec.scatter):
            w = "scatter %d" % (i + 1); q = read(q, w, on=MUST, set=None, pieces=None, to=MUST, back=MUST, count=MUST, **{"from": MUST}); r = s.run(q.on, w)
            if not isinstance(q.back, list): no("%s: \"back\" is a pair of numbers, the nearest and the farthest place from the water", w)
            if not q.pieces and q.set not in SETS: no("%s: set \"%s\" is unknown; choose from %s, or list \"pieces\"", w, q.set, ", ".join(SETS))
            P = [s.piece(k, w) for k in q.pieces or SETS[q.set]]; n = 0; f = getattr(q, "from")
            for _ in range(60 * int(q.count)):
                if n == q.count: break
                p = s.rng.choice(P); it = s.L.put(p, r.P(round(s.rng.uniform(f, q.to), 2), round(s.rng.uniform(*q.back), 2)), r.yaw + s.rng.choice((0, 90, 180, 270)) + round(s.rng.gauss(0, 5), 1), "goods")
                if s.in_the_way(it): s.L.items.pop(); continue
                s.settle(it); s.standing.append(it); n += 1
            if n < q.count: s.left_out.append("%d of %d pieces of %s: no room left" % (q.count - n, q.count, w))

    # ---- stand-in ground, ways, checks ----
    def do_land(s):
        def cross(p, d, q, e):
            k = d[0] * e[1] - d[1] * e[0]; t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / k; return (p[0] + d[0] * t, p[1] + d[1] * t)
        A = [s.order[0].P(0, s.order[0].inset)[:2]]
        for i, r in enumerate(s.order):
            for a, b, d, kind in sorted(r.notches): A += [r.P(a - .5, r.inset)[:2], r.P(a - .5, d)[:2], r.P(b + .5, d)[:2], r.P(b + .5, r.inset)[:2]] if kind == "slip" else [r.P(a - .3, r.inset)[:2], r.P(a - .3, d + .2)[:2], r.P(b + .3, d + .2)[:2], r.P(b + .3, r.inset)[:2]]
            q = s.order[i + 1] if i + 1 < len(s.order) else None; A.append(r.P(r.length, r.inset)[:2] if q is None else cross(r.P(0, r.inset), r.u, q.P(0, q.inset), q.u) if abs(q.turn) > 1 else r.P(r.length, r.inset)[:2])
        f = max(s.order, key=lambda r: (r.way, r.length)); a, b, d, c = s.order[0], s.order[-1], float(s.spec.land_depth), float(s.spec.country); y = lambda p: f.local(p)[1]; top = max(y(p) for p in A) + d; e0, e1 = f.local(A[0])[0], f.local(A[-1])[0]; lo, hi = min(f.local(p)[0] for p in A), max(f.local(p)[0] for p in A)
        s.ground = [dict(points=[[round(v, 3) for v in p[:2]] for p in A + [f.P(max(e1, hi), top), f.P(min(e0, lo), top)]], z=-.03, kind=s.spec.ground)]; k0, k1 = max(y(A[0]), 0), max(y(A[-1]), 0)
        if c > 0:                                              # green country behind, half a metre lower: the walk test (step 0.45 m) then stays on the harbour. Beside the harbour a shore falls 1 in 6 below low water (height grid, 2 m); at the rocks it breaks off
            s.ground.append(dict(points=[[round(v, 3) for v in f.P(*q)[:2]] for q in ((lo - c, k0), (lo, k0), (lo, top - .5), (hi, top - .5), (hi, k1), (hi + c, k1), (hi + c, top + 6 * c), (lo - c, top + 6 * c))], z=-.5, kind="grass"))
            B = [f.P(x, k) for x in (lo - c, hi + c) for k in (min(k0, k1) - 14, max(k0, k1) + 2)]; x0, y0 = (2 * math.floor(min(p[n] for p in B) / 2) for n in (0, 1)); nx, ny = (int((max(p[n] for p in B) - o) / 2) + 2 for n, o in ((0, x0), (1, y0)))
            def shore(x, y): u, v = f.local((x, y)); k = k0 if u < lo else k1; return -60. if lo - .5 < u < hi + .5 else round(-.51 if v > k else -.51 - (k - v) / 6 + .2 * min((k - v) / 4, 1) * noise(x / 9, y / 9, 5), 2)
            Z = [[shore(x0 + 2 * i, y0 + 2 * j) for i in range(nx)] for j in range(ny)]; s.shore = dict(x0=x0, y0=y0, step=2, nx=nx, ny=ny, kinds=["grass", "earth"], z=Z, kind=[[int(Z[j][i] + Z[j + 1][i + 1] < -1.9) for i in range(nx - 1)] for j in range(ny - 1)])
        s.ground += [dict(points=q.points, z=q.z, kind="bed") for q in s.shoals]
    def do_walk(s):
        q = s.spec.walk_start; q = read(q, "walk_start", on=MUST, at=MUST, back=MUST) if q else None; r = s.run(q.on, "walk_start") if q else s.front; s.start = [round(v, 3) for v in (r.P(q.at, q.back) if q else r.P(r.length / 2, 2.2))]
        for i, e in enumerate(s.spec.reach): e = read(e, "reach %d" % (i + 1), name=MUST, on=MUST, at=MUST, back=MUST, z=0.); s.reach.append((e.name, s.run(e.on, "reach").P(e.at, e.back, e.z)))
        for r in s.order:
            if r.way: s.ways.append(s.widest(r))
    def widest(s, r, step=.25, least=.05):
        """The widest body that can follow the run from end to end, on straight cuts across the quay (boxes of the pieces, so a little too careful)."""
        T = [(it, it.foot()) for it in s.L.items if it.group not in ("paving", "quay wall", "pier", "piles", "slip") and s.box(it)[1] < 2.05 and s.box(it)[2] > .13]; limit = float(s.spec.land_depth); cuts = []; n = int(r.length / step)
        def span(F, at):
            P = [r.local(p) for p in F]; out = []
            for i in range(len(P)):
                (x0, y0), (x1, y1) = P[i], P[(i + 1) % len(P)]
                if (x0 - at) * (x1 - at) <= 0 and abs(x1 - x0) > 1e-9: out.append(y0 + (y1 - y0) * (at - x0) / (x1 - x0))
            return (min(out), max(out)) if len(out) > 1 else None
        for k in range(1, n):
            at = k * step; B = [(-9., 0., None)] + [(-9., d, None) for a, b, d, _ in r.notches if a <= at <= b] + [(*v, it) for it, F in T for v in [span(F, at)] if v and v[1] > 0]; B.sort(key=lambda b: b[:2]); free, y, w = [], 0., None
            for a, b, it in B:
                if a > y + least: free.append((y, min(a, limit), w, it))
                if b > y: y, w = b, it
                if y >= limit: break
            if y < limit: free.append((y, limit, w, None))
            cuts.append((at, free))
        best = [[(f[1] - f[0], None) for f in cuts[0][1]]]
        for (_, A), (_, B) in zip(cuts, cuts[1:]):
            row = []
            for b in B: o = [(min(best[-1][j][0], min(a[1], b[1]) - max(a[0], b[0])), j) for j, a in enumerate(A)]; row.append(max(o, key=lambda v: v[0]) if o else (0., None))
            best.append(row)
        if not best[-1]: no("the way along \"%s\" is blocked at its end", r.name)
        j = max(range(len(best[-1])), key=lambda j: best[-1][j][0]); w = best[-1][j][0]; path = []
        for k in range(len(cuts) - 1, -1, -1):
            if j is None: break
            path.append((cuts[k][0], cuts[k][1][j])); j = best[k][j][1]
        at, f = min(path, key=lambda p: p[1][1] - p[1][0]); who = [x.piece.name[5:] for x in f[2:4] if x is not None]
        if w < WALKWAY - 1e-6: no("the way along \"%s\" is only %.2f m wide near %.1f m%s; %.1f m are needed", r.name, max(w, 0), at, " (beside %s)" % " and ".join(who) if who else "", WALKWAY)
        return dict(run=r.name, clear_width_m=round(w, 2), narrowest_at_m=at, beside=who)

    def do_checks(s):
        L = s.L; g = L.gaps(); worst = max([x["gap_mm"] for x in g] or [0]); by = {x.id: x for x in L.items}; T = {}
        for x in g: k = "%s [%s] - %s [%s]" % (by[x["a"]].piece.name[5:], x["a_link"], by[x["b"]].piece.name[5:], x["b_link"]); t = T.setdefault(k, [0, 0.]); t[0] += 1; t[1] = max(t[1], x["gap_mm"])
        s.connections = [dict(joint=k, count=n, widest_mm=round(m, 2)) for k, (n, m) in sorted(T.items())]; L.check("joints", worst < 10 and all(x["facing"] for x in g), "%d joints, widest gap %.1f mm" % (len(g), worst))
        for w, a, b, r, (lo, hi) in s.sweeps:                  # the jib of a slewing crane in steps of 5 degrees
            hit = {}
            for k in range(int(math.ceil((hi - lo) / 5)) + 1):
                ang = min(lo + 5 * k, hi); R = O.matrix(r.yaw + ang)
                for x0, x1, y0, y1, z0, z1 in JIB:
                    F = [tuple(b.pos[i] + O.turn(R, (x, y, 0))[i] for i in (0, 1)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
                    for q in s.hits(F, z0, z1, (a, b), .05): hit.setdefault(q.id, (q, []))[1].append(ang)
            if hit: q, A = min(hit.values(), key=lambda v: abs(v[1][0])); no("%s cannot swing from %g to %g degrees: the jib meets %s%s at %g to %g degrees. Move it, or give a smaller \"sweep\"", w, lo, hi, q.piece.name, " (%s)" % q.note if q.note else "", min(A), max(A))
            L.check("crane swing", True, "%s swings from %g to %g degrees and meets nothing" % (w, lo, hi))
        for it in s.driven:
            b = max(s.bed(*c) for c in it.foot()); foot = it.pos[2] + it.piece.lo[2]
            if foot > b - DRIVEN + .06: no("%s at (%.1f, %.1f) ends at %.1f m: that is %s the sea bed (%.1f m); its foot must stand at least %.1f m deep", it.piece.name, *it.pos[:2], foot, "only %.1f m in" % (b - foot) if b > foot else "above", b, DRIVEN)
        for r in s.order:
            for it in r.walls:
                b = max(s.bed(*it.at((it.piece.hi[0] / 2, y, 0))[:2]) for y in (-.6, -1.5)); foot = it.pos[2] + it.piece.lo[2]
                if foot > b + .05: no("run \"%s\": the foot of %s is at %.1f m, but the sea bed in front of it at %.1f m; give a shoal there or take a deeper wall", r.name, it.piece.name, foot, b)
        L.check("piles", True, "%d piles, bents and posts stand at least %.2f m deep in the sea bed" % (len(s.driven), min([max(s.bed(*c) for c in it.foot()) - it.pos[2] - it.piece.lo[2] for it in s.driven] or [0])))
        solid = ("quay wall", "stairs", "pier", "piles", "gangway", "pontoon", "building", "breakwater", "boat", "crane", "slip", "yard"); bad = [(a, b) for a in L.items if a.group in solid for b in s.hits(*s.box(a), (), .08) if b.id > a.id and b.group in solid and (a.id, b.id) not in L.free and "QuayJib" not in a.piece.name]
        if bad: a, b = bad[0]; no("%s%s and %s%s stand in each other at (%.1f, %.1f)%s", a.piece.name, " (%s)" % a.note if a.note else "", b.piece.name, " (%s)" % b.note if b.note else "", *b.pos[:2], "; %d more" % (len(bad) - 1) if len(bad) > 1 else "")
        L.check("nothing stands in anything else (rough boxes)", True, "%d pieces" % len(L.items))
        for w in s.ways: L.check("clear way", w["clear_width_m"] >= WALKWAY, "\"%s\": %.2f m, narrowest near %.1f m%s" % (w["run"], w["clear_width_m"], w["narrowest_at_m"], " beside " + " and ".join(w["beside"]) if w["beside"] else ""))
        f = [b for b in s.boats if not b["takes_the_ground"]]; t = [b["name"] for b in s.boats if b["takes_the_ground"]]
        if s.boats: L.check("water under the keel", True, "%d of %d boats float at low water%s%s" % (len(f), len(s.boats), " with at least %.2f m" % min(b["under_keel_at_low_water_m"] for b in f) if f else "", "; these take the ground, as the spec allows: " + ", ".join(t) if t else ""))

    # ---- output ----
    def do_plan(s):
        A = s.L.lines
        for g in s.ground[2 if s.spec.country else 1:]: A.append(dict(points=[*g["points"], g["points"][0]], colour="#8fa3a8", dash="5 4", text="bed %.1f" % g["z"]))
        for r in s.order: A.append(dict(points=[r.P(0)[:2], r.P(r.length / 2)[:2], r.P(r.length)[:2]], colour="#1f4e5f", width=2.4, text="%s, %g m" % (r.name, r.length)))
        for w, a, b, r, (lo, hi) in s.sweeps: A.append(dict(points=[(a.pos[0] + 8.8 * math.sin(math.radians(r.yaw + t)), a.pos[1] - 8.8 * math.cos(math.radians(r.yaw + t))) for t in range(int(lo), int(hi) + 1, 5)], colour="#3f6b4f", dash="3 3", text=w))
    def cameras(s):
        out = []
        for i, q in enumerate(s.spec.cameras):
            q = read(q, "camera %d" % (i + 1), name=MUST, on=MUST, eye=MUST, look=MUST, lens=28, figure=None, hide=[], exposure=0); r = s.run(q.on, "camera " + q.name); c = dict(name=q.name, lens=q.lens, hide=q.hide, exposure=q.exposure)
            for k in ("eye", "look", "figure"):
                v = getattr(q, k)
                if v: c[k] = [round(x, 3) for x in r.P(*v)]
            out.append(c)
        return out
    def write(s, folder):
        view = dict(water=MEAN, bed=float(s.spec.bed), ground=s.ground, cameras=s.cameras(), **({"ground_file": "ground.json"} if s.shore else {})); D = s.L.write(folder, COLOUR, dict(note=s.spec.note, water=dict(high=HIGH, mean=MEAN, low=LOW), runs=[dict(name=r.name, yaw=r.yaw, length=r.length, start=[round(v, 4) for v in r.o], walls=r.family) for r in s.order], corners=s.corners, connections=s.connections, levels=s.levels, climbing_only=s.climb, clear_ways=s.ways, boats=s.boats, left_out=s.left_out, walk=dict(start=[s.start], reach=[dict(name=n, at=[round(v, 3) for v in p]) for n, p in s.reach]), view=view))
        if s.shore:
            with open(os.path.join(folder, "ground.json"), "w", encoding="utf-8") as f: json.dump(s.shore, f, separators=(",", ":"))
        return D


def FLOATDECK(p): return next(v[0][2] for k, v in p.links.items() if k in ("x-", "gangway"))


def make(path, folder, pieces=None):
    with open(path, encoding="utf-8") as f:
        try: spec = json.load(f)
        except json.JSONDecodeError as e: no("%s is not valid JSON: %s in line %d", os.path.basename(path), e.msg, e.lineno)
    h = Harbour(spec, pieces); return h, h.write(folder)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("spec"); p.add_argument("out"); p.add_argument("--check", action="store_true"); p.add_argument("--pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", default="16"); a = p.parse_args()
    try: h, D = make(a.spec, a.out)
    except SpecError as e: print("This harbour cannot be built: %s" % e, file=sys.stderr); return 2
    print("%s: %d pieces, %d different, %.1f million triangles" % (D["name"], D["placed"], D["different_pieces"], D["triangles"] / 1e6)); [print("  %s  %s: %s" % ("ok " if c["ok"] else "NO ", c["check"], c["text"])) for c in D["checks"]]; [print("  left out:", t) for t in h.left_out]; ok = D["passed"]
    if a.check: ok = subprocess.run([sys.executable, os.path.join(PLACE, "layout_check.py"), a.out]).returncode == 0 and ok
    if a.pictures: ok = subprocess.run([sys.executable, os.path.join(PLACE, "layout_view.py"), a.out, "--size", a.size, "--samples", a.samples]).returncode == 0 and ok
    return 0 if ok else 1


if __name__ == "__main__": sys.exit(main())
