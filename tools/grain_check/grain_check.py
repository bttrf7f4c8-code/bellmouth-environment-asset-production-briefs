#!/usr/bin/env python3
"""Finds wooden boards whose grain runs across the board instead of along it.

    python tools/grain_check/grain_check.py Batch_034 [--angle 25] [--aspect 1.8]

Builds every piece of the batch in memory (nothing is written), watches each flat board that is cut from a polygon
(orra_core.prism, home_base.slab) and compares its long side with the direction of the grain in the texture (U).
Beams, planks and lathed parts lay their grain along their own length and are not checked here.
Exit code 1 if a board is found, else 0.
"""
import argparse, collections, inspect, math, os, sys
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("batch"); ap.add_argument("--angle", type=float, default=25.); ap.add_argument("--aspect", type=float, default=1.8); ap.add_argument("--area", type=float, default=.0015); ap.add_argument("--upright", action="store_true", help="also list nearly square upright panels with level grain (a matter of taste)"); a = ap.parse_args()
d = os.path.abspath(a.batch); sys.path.insert(0, d); sys.argv = [os.path.join(d, "generator.py")]
import orra_core as core
WOOD = ("Timber", "Plank", "Wood", "Oak", "Board", "Paint", "Oiled", "Pine", "Willow"); real = core.prism; bad = collections.defaultdict(list); now = [""]; seen = [0]
def rect_axis(p):
    """Long side of the smallest rectangle round a polygon: direction and aspect."""
    best = None
    for q in np.roll(p, -1, 0) - p:
        l = np.linalg.norm(q)
        if l < 1e-6: continue
        e = q / l; n = np.array([-e[1], e[0]]); w, h = np.ptp(p @ e), np.ptp(p @ n)
        if best is None or w * h < best[0]: best = (w * h, e if w >= h else n, max(w, h) / max(min(w, h), 1e-9))
    return best
def prism(b, poly, fr, depth, mat, seed=0, uvang=0., *r, **k):
    if any(w in str(mat) for w in WOOD) and not any(w in str(mat) for w in ("End", "Iron", "Paper")):
        p = np.asarray(poly, float); q = rect_axis(p)
        if q and q[2] >= a.aspect and q[0] > a.area and depth < .5 * math.sqrt(q[0] / q[2]) * 2:
            seen[0] += 1; g = np.array([math.cos(uvang), -math.sin(uvang)]); w = math.degrees(math.acos(min(1., abs(float(g @ q[1])))))
            if w > a.angle: f = next((x for x in inspect.stack()[1:] if x.function not in ("prism",)), None); bad[now[0]].append((round(w), round(q[2], 1), str(mat), f"{os.path.basename(f.filename)}:{f.lineno}"))
    return real(b, poly, fr, depth, mat, seed, uvang, *r, **k)
core.prism = prism
try:                                                        # batches from 035 on cut many boards with slab() in home_base.py
    import home_base; _slab = home_base.slab
    def slab(b, poly, fr, t, mat, seed, r=.006, uvang=0., *q, **k):
        if any(w in str(mat) for w in WOOD) and not any(w in str(mat) for w in ("End", "Iron", "Paper")):
            p = np.asarray(poly, float); x = rect_axis(p); R = np.asarray(fr[1], float); g = np.array([math.cos(uvang), -math.sin(uvang)]); f = next((x for x in inspect.stack()[1:] if x.function != "slab"), None); at = f"{os.path.basename(f.filename)}:{f.lineno}"
            if x and x[0] > a.area:
                seen[0] += 1; w = math.degrees(math.acos(min(1., abs(float(g @ x[1]))))); flat = abs(float((R[:, :2] @ g)[2]))
                if x[2] >= a.aspect and w > a.angle: bad[now[0]].append((round(w), round(x[2], 1), str(mat), at))
                elif a.upright and abs(float(R[2, 2])) < .3 and np.ptp(p @ R[2, :2]) > .30 and flat < .3 and x[2] < a.aspect: bad[now[0]].append(("level grain in an upright panel", round(x[2], 1), str(mat), at))
        return _slab(b, poly, fr, t, mat, seed, r, uvang, *q, **k)
    home_base.slab = slab
except ImportError: pass
import generator as G
def run(*_, **__):
    L = getattr(G.B, "items", None) or getattr(G.B, "assets", None) or G.B.defs; fail = 0
    for it in L:
        num, desc, fn = (it.get("num"), it.get("desc"), it.get("fn")) if isinstance(it, dict) else (it[0], it[1], next(x for x in it if callable(x))); now[0] = f"ORRA-{int(num):04d}_{desc}"
        try: fn(1, **(it.get("kw") or {} if isinstance(it, dict) else {}))
        except Exception as e: fail += 1; print("not built:", now[0], type(e).__name__, str(e)[:120])
    print(f"{a.batch}: {len(L)} pieces, {seen[0]} long boards looked at, {sum(map(len, bad.values()))} with the grain across in {len(bad)} pieces, {fail} pieces not built")
    for n, v in sorted(bad.items()):
        for (w, m, where), c in collections.Counter((x[0], x[2], x[3]) for x in v).items(): print(f"  {n}: {c} x {w}{' degrees off' if isinstance(w, int) else ''}, {m}, {where}")
G.B.run = run
(G.main if hasattr(G, "main") else run)()
sys.exit(1 if bad else 0)
