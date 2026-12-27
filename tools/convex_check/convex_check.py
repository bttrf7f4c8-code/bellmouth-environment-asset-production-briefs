#!/usr/bin/env python3
"""Finds polygons with an inward corner that were given to orra_core.prism in a batch whose prism() can only draw convex ones.

    python tools/convex_check/convex_check.py Batch_034 [--depth 0.003] [--only name,name]

prism() draws a polygon as a fan from its first corner. With an inward corner some triangles of the fan reach outside the
outline: a dark wedge that sticks out of the piece. The tool builds every piece of the batch in memory (nothing is written)
and lists the calls in which a triangle reaches more than --depth metres outside. Newer copies of orra_core.py cut such outlines
into proper triangles (cap_tris); for those the tool checks that the triangles fill exactly the outline. Exit code 1 if one is found, else 0.
"""
import argparse, collections, inspect, os, sys
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("batch"); ap.add_argument("--depth", type=float, default=.003); ap.add_argument("--only", default="", help="names or parts of names, separated by commas"); a = ap.parse_args(); want = [q for q in a.only.split(",") if q]
d = os.path.abspath(a.batch); sys.path.insert(0, d); sys.argv = [os.path.join(d, "generator.py")]
import orra_core as core
real = core.prism; bad = collections.defaultdict(list); now = [""]; seen = [0]
def cross2(u, v): return u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]
def reach(p):
    """How far, in metres, a turned-over triangle of the fan is wide: 0 = the polygon is drawn correctly."""
    p = p if cross2(p, np.roll(p, -1, 0)).sum() > 0 else p[::-1]; u, v = p[1:-1] - p[0], p[2:] - p[0]; k = cross2(u, v); L = np.maximum(np.maximum(np.linalg.norm(u, axis=1), np.linalg.norm(v, axis=1)), np.linalg.norm(v - u, axis=1))
    return float(np.max(np.where(k < 0, -k / np.maximum(L, 1e-9), 0), initial=0.))
def area(p): return cross2(p, np.roll(p, -1, 0)).sum() / 2
def filled(p):
    """True when the triangles of cap_tris() cover the outline once and nothing else."""
    s = 1 if area(p) > 0 else -1; T = [s * area(p[list(q)]) for q in core.cap_tris(p)]; return min(T) > -1e-9 and abs(sum(T) - abs(area(p))) < 1e-7
def prism(b, poly, *r, **k):
    p = np.asarray(poly, float); seen[0] += 1
    if len(p) > 3:
        w = 0. if hasattr(core, "cap_tris") and filled(p) else reach(p)
        if w > a.depth: f = next(x for x in inspect.stack()[1:] if x.function != "prism"); bad[now[0]].append((round(w * 1000), f"{os.path.basename(f.filename)}:{f.lineno}"))
    return real(b, poly, *r, **k)
core.prism = prism
import generator as G
def run(*_, **__):
    L = getattr(G.B, "items", None) or getattr(G.B, "assets", None) or G.B.defs; fail = 0
    for it in L:
        num, desc, fn = (it.get("num"), it.get("desc"), it.get("fn")) if isinstance(it, dict) else (it[0], it[1], next(x for x in it if callable(x))); now[0] = f"ORRA-{int(num):04d}_{desc}"
        if want and not any(q in now[0] for q in want): continue
        try: fn(1, **(it.get("kw") or {} if isinstance(it, dict) else {}))
        except Exception as e: fail += 1; print("not built:", now[0], type(e).__name__, str(e)[:120])
    print(f"{a.batch}: {len(L)} pieces, {seen[0]} polygons looked at, {sum(map(len, bad.values()))} with an inward corner in {len(bad)} pieces, {fail} pieces not built")
    for n, v in sorted(bad.items()):
        for where in sorted({x[1] for x in v}): w = [x[0] for x in v if x[1] == where]; print(f"  {n}: {len(w)} x, up to {max(w)} mm outside, {where}")
G.B.run = run
(G.main if hasattr(G, "main") else run)()
sys.exit(1 if bad else 0)
