#!/usr/bin/env python3
"""Draws connection_diagram.svg from a batch manifest: footprints, module sizes, levels and connection points in real metres.
Usage: python connection_diagram.py ../../Batch_005/manifest.json connection_diagram.svg"""
import json, sys
M = json.load(open(sys.argv[1], encoding="utf-8")); OUT = sys.argv[2] if len(sys.argv) > 2 else "connection_diagram.svg"
A = {int(a["asset_id"][-4:]): a for a in M["assets"]}; S = 46.; E = []; INK, SOFT, STONE, WALL, RED, BLUE = "#22303a", "#6d7b84", "#d9d4c8", "#a89f8e", "#b03a26", "#1f6f8b"
def T(x, y, t, size=12, col=INK, anchor="start", bold=False, rot=0): E.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{anchor}"{" font-weight=\'600\'" if bold else ""}{f" transform=\'rotate({rot} {x:.1f} {y:.1f})\'" if rot else ""}>{str(t).replace("&", "&amp;").replace("<", "&lt;")}</text>')
def line(x0, y0, x1, y1, col=INK, w=1., dash=""): E.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{w}"{f" stroke-dasharray=\'{dash}\'" if dash else ""}/>')
def poly(P, fill, col=INK, w=1.2): E.append(f'<path d="M' + " L".join(f"{x:.1f},{y:.1f}" for x, y in P) + f' Z" fill="{fill}" stroke="{col}" stroke-width="{w}"/>')
def dim(x0, y0, x1, y1, t):
    line(x0, y0, x1, y1, SOFT); v = abs(x1 - x0) < 1
    for x, y in ((x0, y0), (x1, y1)): line(x - 4, y + 4, x + 4, y - 4, SOFT, 1.4)
    T((x0 + x1) / 2 - (6 if v else 0), (y0 + y1) / 2 - (0 if v else 5), t, 11, SOFT, "middle", rot=-90 if v else 0)
class Plan:
    """Plan view: x to the right, +y (into the building) up, as in Blender. An asset can be placed with an offset and a 90 degree turn."""
    def __init__(s, X, Y): s.X, s.Y = X, Y
    def p(s, x, y): return s.X + x * S, s.Y - y * S
    def grid(s, w, d, y0=0):
        for i in range(int(w / .5) + 1): line(*s.p(i * .5, y0), *s.p(i * .5, d), "#e6e8e9", 1 if i % 2 else 1.6)
        for j in range(int(y0 / .5), int(d / .5) + 1): line(*s.p(0, j * .5), *s.p(w, j * .5), "#e6e8e9", 1 if j % 2 else 1.6)
    def asset(s, n, at=(0, 0), turn=0, shapes=(), label=None, lab_at=None):
        a = A[n]; r = lambda x, y: (at[0] - y, at[1] + x) if turn == 90 else (at[0] + x, at[1] + y)
        for f, P in shapes: poly([s.p(*r(*q)) for q in P], f)
        for c in a["snap"]["connections"]:
            if abs(c["dir"][2]) > .5: continue
            x, y = s.p(*r(*c["pos_m"][:2])); dx, dy = r(*c["dir"][:2]); dx, dy = dx - at[0], dy - at[1]; door = "floor" in c["name"] or "door" in c["name"]; col = BLUE if door else RED; E.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{col}"/>'); line(x, y, x + dx * 17, y - dy * 17, col, 2)
        if label: x, y = s.p(*lab_at); T(x, y, label, 12, INK, "middle", True)
def rc(x0, x1, y0, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def arc(r, a0, a1, c, n=14):
    import math; return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def mod(n): return A[n]["snap"]["module_m"]
def tt(n): return f"{A[n]['bounds_max_m'][1]:.2f}"

W, H = 1500, 1470; T(40, 46, "Batch_005 connection diagram", 24, INK, bold=True); T(40, 70, "Metres, Blender axes: x right, y into the building, z up. In Unreal multiply by 100 and negate y. Grid lines every 0.5 m. Drawn from manifest.json.", 13, SOFT)
E.append(f'<circle cx="46" cy="90" r="4" fill="{RED}"/>'); T(58, 94, "module connection point and its direction", 12); E.append(f'<circle cx="330" cy="90" r="4" fill="{BLUE}"/>'); T(342, 94, "door or passage centre at the threshold", 12)
# --- plan 1: wall run with round corner
p = Plan(60, 420); T(60, 132, "Plan: wall panels and round corner", 15, bold=True); p.grid(12.5, 6, -.5); L = mod(1)[0]
p.asset(1, (0, 0), shapes=[(STONE, rc(0, L, 0, .3))], label="0001", lab_at=(2, .5)); p.asset(3, (4, 0), shapes=[("#cdb38f", rc(0, L, 0, .2))], label="0003", lab_at=(6, .5)); R = mod(5)[0]
p.asset(5, (8, 0), shapes=[(STONE, arc(R, -90, 0, (0, R)) + arc(R - .3, 0, -90, (0, R)))], label="0005", lab_at=(8.55, .95)); p.asset(2, (8 + R, R), 90, [("#eeeae0", rc(0, L, 0, .3))], label="0002, turned 90°", lab_at=(8.55, 4.2)); dim(*p.p(0, -.75), *p.p(4, -.75), "4.00"); dim(*p.p(4, -.75), *p.p(8, -.75), "4.00"); dim(*p.p(8, -.75), *p.p(10, -.75), "2.00"); dim(*p.p(10.7, 0), *p.p(10.7, 2), "2.00"); dim(*p.p(10.7, 2), *p.p(10.7, 6), "4.00"); T(*p.p(0, -1.15), "Wall thickness: stone and plaster 0.30, timber frame 0.20. Outer faces are flush at y = 0.", 12, SOFT)
# --- plan 2: chamfered corner
p = Plan(820, 420); T(820, 132, "Plan: street corner 0006", 15, bold=True); p.grid(6, 6, -.5); m = mod(6)[0]; k = next(c["pos_m"] for c in A[6]["snap"]["connections"] if c["name"] == "wall_out")
c0, c1 = 2.5, 1.5; t = .3; q = t * .4142; p.asset(6, (0, 0), shapes=[("#e2bfae", [(0, 0), (c0, 0), (m, c1), (m, m), (m - t, m), (m - t, c1 + q), (c0 - q, t), (0, t)])], label="0006", lab_at=(1.6, 1.6)); dim(*p.p(0, -.75), *p.p(m, -.75), f"{m:.2f}"); dim(*p.p(m + .8, 0), *p.p(m + .8, m), f"{m:.2f}"); T(*p.p(0, -1.15), "Open at the back. Joins 0001-0003 at both ends.", 12, SOFT)
# --- plan 3: street row
p = Plan(60, 940); T(60, 512, "Plan: a street row", 15, bold=True); p.grid(29, 8.5, -.5); x = 0.
for n in (7, 7): d = 8.; p.asset(n, (x, 0), shapes=[("#eeeae0", rc(0, 4, 0, d)), ("#fff", rc(.15, 3.85, .3, d - .3))], label="0007", lab_at=(x + 2, 4)); x += mod(n)[0]
D = mod(18)[1]; p.asset(18, (x, 0), shapes=[(STONE, rc(0, .8, 0, D)), (STONE, rc(3.2, 4, 0, D))], label="0018", lab_at=(x + 2, 1.3)); x += mod(18)[0]
for _ in range(2): p.asset(17, (x, 0), shapes=[(STONE, rc(0, .4, 0, .55)), (STONE, rc(3.6, 4, 0, .55)), ("#eeeae0", rc(0, 4, 2.7, 3.))], label="0017", lab_at=(x + 2, 1.6)); x += mod(17)[0]
poly([p.p(*q) for q in rc(x, x + 4, 0, 8)], "#f3f4f4", SOFT); T(*p.p(x + 2, 4), "building", 12, SOFT, "middle"); x += 4
p.asset(19, (x, 0), shapes=[(STONE, rc(0, 3.5, 0, 3.5)), ("#fff", rc(.3, 3.2, .3, 3.2))], label="0019", lab_at=(x + 1.75, 1.7))
for i in range(6): dim(*p.p(i * 4, -.8), *p.p(i * 4 + 4, -.8), "4.00")
dim(*p.p(24, -.8), *p.p(27.5, -.8), "3.50"); dim(*p.p(29.2, 0), *p.p(29.2, 8), "8.00")
# --- levels
X0, Y0 = 60, 1230; T(60, 1022, "Levels (front view)", 15, bold=True); z = lambda v: Y0 - v * 24
def lev(x, w, z0, z1, fill, name): poly([(x, z(z0)), (x + w, z(z0)), (x + w, z(z1)), (x, z(z1))], fill); T(x + w / 2, z((z0 + z1) / 2) + 4, name, 12, INK, "middle", True)
for a_, n in ((0, "0001-0003, 0005"), (3, "same, next storey")): lev(X0, 170, a_, a_ + 3, STONE if a_ == 0 else "#eeeae0", n)
lev(X0, 170, A[4]["bounds_min_m"][2], 0, "#a5614c", "0004"); lev(X0 + 200, 110, 0, 6, "#e2bfae", "0006"); lev(X0 + 340, 110, 0, 3, "#eeeae0", "0007"); lev(X0 + 340, 110, 3, 6, "#f6f4ee", "0007 or roof"); lev(X0 + 480, 110, 0, 4, STONE, "0017"); lev(X0 + 620, 110, 0, 4.5, STONE, "0018"); lev(X0 + 760, 90, 0, 9, STONE, "0019"); line(X0 - 20, z(-.15), X0 + 880, z(-.15), RED, 1.6, "7 4")
for v in (-1, 0, 3, 4, 6, 9): T(X0 + 895, z(v) + 4, f"z = {v:+.2f}" if v else "z = 0 floor", 11, SOFT); line(X0 + 860, z(v), X0 + 890, z(v), SOFT, 1, "2 3")
T(X0 + 990, z(-.15) + 9, "street grade z = -0.15 (shells, 0006, 0017, 0019)", 11, RED); T(X0 + 990, z(3) + 4, "doors of 0019 to the building beside it: z = 3.00 and 6.00", 11, BLUE)
T(60, 1318, "Free-standing shells: overall size and street or yard doors (centre of the threshold; more points are in manifest.json)", 15, INK, bold=True)
for k, n in enumerate(n for n in (8, 9, 10, 11, 12, 13, 14, 15, 16, 20) if n in A):
    a = A[n]; d = a["dimensions_m"]; pts = [c for c in a["snap"]["connections"] if "floor0" in c["name"] or "side" in c["name"] or "arcade" in c["name"]][:3]; T(60 + 720 * (k // 5), 1344 + 22 * (k % 5), f"{n:04d}  {a['asset_name'].split(' shell')[0]}", 12, INK, bold=True); T(340 + 720 * (k // 5), 1344 + 22 * (k % 5), f"{d[0]:.1f} x {d[1]:.1f} x {d[2]:.1f}   " + "  ".join(f"({c['pos_m'][0]:g}, {c['pos_m'][1]:g}, {c['pos_m'][2]:g})" for c in pts), 12, SOFT)
open(OUT, "w", encoding="utf-8").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Segoe UI, Helvetica, Arial, sans-serif"><rect width="{W}" height="{H}" fill="#fff"/>{"".join(E)}</svg>'); print("written", OUT)
