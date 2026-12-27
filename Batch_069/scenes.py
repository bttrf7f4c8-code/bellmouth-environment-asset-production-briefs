#!/usr/bin/env python3
"""Assembly test and pictures of Batch_069.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts the new pieces together with the finished pieces they belong to (Batch_001, 004, 011, 021), always connection point on connection point, and checks the joints.
Works only inside the repository: it uses tools/placement and the neighbouring batches. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and
previews/_assembly_<name>_<camera>.png. Water, ground and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
from orra_ground import inside, to_edge
MEAN, BED = -1.6, -4.0
def chain(L, first, names, group):
    """Every piece with its `start` on the `end` of the last one."""
    a = first; R = [first]
    for n in names: a = L.join(n, "start", a, "end", group); R.append(a)
    return R
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]

def quay(P):
    """Quay with a pier: all corners, the short length, both free ends, joint pier, railing corners, cross float and iron bollards."""
    L = O.Layout(P, "quay"); W = "0082_QuayWall"; J = "0082_QuayWall_"
    w0 = L.put(W, (0, 0, 0), group="wall"); L.join(J + "RunOutLeft", "end", w0, "start", "wall")
    R = chain(L, w0, [W, J + "InnerCorner90", W, W, J + "OuterCornerRound", W, J + "OuterCorner90", W, W, J + "InnerCorner90", W, J + "InnerCorner45", J + "Length2m", J + "OuterCorner45", W, J + "RunOutRight"], "wall")
    pier = L.put(J + "JointPier", w0.link("end")[0], group="wall"); L.allow(pier, *R)
    r = L.put("0097_PierRailing", (13.5, -12, 0), group="rail"); post = L.put("0097_PierRailing_EndPost", (13.65, -11.85, 0), 180, group="rail"); L.allow(post, r, *R)
    K = chain(L, r, ["0097_PierRailing", "0097_PierRailing_OuterCorner90", "0097_PierRailing", "0097_PierRailing", "0097_PierRailing_EndPost"], "rail"); L.allow(*K, *R)
    r = L.put("0097_PierRailing", (18, -4.5, 0), 90, group="rail"); K = chain(L, r, ["0097_PierRailing", "0097_PierRailing_InnerCorner90", "0097_PierRailing", "0097_PierRailing", "0097_PierRailing_EndPost"], "rail"); L.allow(*K, *R)
    for x, y, a, n in ((2., .47, 0, "IronMushroom"), (6., .47, 0, "IronMushroom"), (10.47, -5., 90, "IronMushroom"), (10.47, -8.6, 90, "IronMushroom"), (22., 1.4, 0, "IronPair"), (34.3, -3.77, 0, "IronMushroom")): L.allow(L.put("0085_TimberBollard_" + n, (x, y, 0), a, group="bollard"), *R)
    c = L.put("0088_FloatingPontoon_CrossFloat", (6.4, -8.0, MEAN), group="float"); F = [c]
    for link, d in (("x-", 180), ("y-", -90), ("y+", 90)): F.append(L.join("0088_FloatingPontoon", "x-", c, link, "float", gap=.06))
    for (dx, dy), a in (((-1.53, 0), 0), ((0, -1.53), 90), ((0, 1.53), 90)): p = L.put("0088_FloatingPontoon_LinkPlate", (6.4 + dx, -8 + dy, MEAN + .40), a, group="float"); L.allow(p, *F)
    g = L.gaps(); N = {p.id: p.piece.name for p in L.items}; w = [q for q in g if "Pontoon" not in N[q["a"]]]; f = [q for q in g if "Pontoon" in N[q["a"]]]
    L.check("every wall and rail meets the next one", all(q["gap_mm"] < 1 and q["facing"] for q in w), "%d joints, widest gap %.2f mm" % (len(w), max(q["gap_mm"] for q in w))); L.check("the floats lie 60 mm apart under their plates", all(abs(q["gap_mm"] - 60) < 1 and q["facing"] for q in f), "%d joints" % len(f))
    land = [(-6, 0)]                                         # outline of the paved land = the line of the walls with their corners
    for q in R[:-1]:
        (p, d), (e, f) = q.link("start"), q.link("end"); land.append((p[0], p[1])); k = d[0] * f[1] - d[1] * f[0]
        if abs(k) > .1: t = ((e[0] - p[0]) * f[1] - (e[1] - p[1]) * f[0]) / k; land.append((p[0] + d[0] * t, p[1] + d[1] * t))
        land.append((e[0], e[1]))
    xe, ye = land[-1]; land += [(xe + 6, ye), (xe + 6, 30), (-6, 30)]
    def height(x, y):
        """Paved land behind the walls; beside the free ends the shore falls 0.8 m per metre and rises again inland."""
        ends = [(-x, y)] if x < 0 else [(x - xe, y - ye)] if x > xe else []
        if ends: a, d = ends[0]; return max(-4.2, min(-.04, max(-.8 * a - .10 + 1.1 * min(d - .6, 0), -4.2 + .75 * d - .3 * math.sin(x * .7) * min(a / 6, 1))))
        return -.04 if inside((x, y), land) and to_edge((x, y), land) > .55 else -4.2
    x0, y0, st, nx, ny = -44., -16., .5, 260, 92; ground = dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "grass"], z=[[round(height(x0 + i * st, y0 + j * st), 3) for i in range(nx)] for j in range(ny)]); ground["kind"] = [[int(q > -.6) for q in r] for r in ground["z"]]
    pave = [[0, .93], [10.93, .93], [10.93, -11.07], [17.07, -11.07], [17.07, .93], [23.6, .93], [28.6, -3.31], [36.2, -3.31], [36.2, 16], [0, 16]]
    view = dict(water=MEAN, bed=BED, ground_data=ground, ground=[dict(points=pave, z=-.012, kind="paving")],
                cameras=[dict(name="overview", eye=[-6, -31, 15], look=[15.5, -4, -2.2], lens=30), dict(name="pier_head", eye=[25.5, -21.5, 1.6], look=[15.0, -9.0, -1.2], lens=26), dict(name="floats", eye=[-2.2, -15.5, 2.0], look=[7.4, -6.2, -1.2], lens=27, figure=[6.4, -7.1, MEAN + .43]), dict(name="on_the_quay", eye=[12.2, 5.6, 1.7], look=[18.6, -4.5, .3], lens=26, figure=[16.2, -5.4, 0]), dict(name="bend", eye=[21.0, -11.5, 1.2], look=[30.5, -1.5, -1.6], lens=27)])
    return L, view
def mole(P):
    """Both breakwaters with their heads; the beacon tower stands on the platform."""
    L = O.Layout(P, "mole"); m = L.put("1098_BreakwaterSegment_Mole8m", (0, 0, 0), group="mole"); q = [m]
    for _ in range(1): m = L.join("1098_BreakwaterSegment_Mole8m", "start", m, "end", "mole"); q.append(m)
    h = L.join("1098_BreakwaterSegment_MoleHead", "start", m, "end", "mole"); t = L.join("1096_NavigationMarker_BeaconTower", next(iter(P.find("1096_NavigationMarker_BeaconTower").links)), h, "tower", "mole") if "foot" in P.find("1096_NavigationMarker_BeaconTower").links else L.put("1096_NavigationMarker_BeaconTower", h.link("tower")[0], 90, "mole"); L.allow(*q, h, t)
    s = L.put("0098_BreakwaterSegment", (32, 26, 0), 180, group="rock"); k = [s]
    for _ in range(3): s = L.join("0098_BreakwaterSegment", "start", s, "end", "rock"); k.append(s)
    k.append(L.join("0098_BreakwaterSegment_RoundHead", "start", s, "end", "rock")); L.allow(*k)
    L.check("every segment meets the next one", all(g["gap_mm"] < 1 and g["facing"] for g in L.gaps()), "widest gap %.2f mm" % max(g["gap_mm"] for g in L.gaps()))
    view = dict(water=MEAN, bed=BED, ground=[], cameras=[dict(name="head", eye=[33.5, -17, 3.4], look=[19, -.5, 1.0], lens=27, figure=[20.0, 2.0, 0]), dict(name="berth", eye=[7.0, 15.5, 2.2], look=[19.5, .5, 1.6], lens=27, figure=[15.0, 1.6, 0]), dict(name="platform", eye=[9.5, 1.4, 1.7], look=[21.5, -.6, 1.2], lens=24), dict(name="round_head", eye=[4.5, 13.5, 2.4], look=[17.5, 26, -.8], lens=30)])
    return L, view
def street(P):
    """Quay street with all four bends, and the flag path ring of eight wedges."""
    L = O.Layout(P, "street"); A, B_, G_ = ("1602_QuayStreet_1m_A", "1602_QuayStreet_1m_B", "1602_QuayStreet_Grate1m"); N = "1602_QuayStreet_"
    s = L.put(A, (0, 0, 0), group="street"); L.allow(*chain(L, s, [B_, A, G_, N + "BendRight90", A, B_, N + "BendLeft90", A, B_, N + "BendLeft45", A, G_, B_, N + "BendRight45", A, B_, A], "street"))
    c = (3.6, -12.4); a = L.put("0102_FlagPath_Wedge45", (c[0], c[1], 0), group="path"); k = [a]
    for _ in range(7): a = L.join("0102_FlagPath_Wedge45", "start", a, "end", "path"); k.append(a)
    L.allow(*k); gap = math.dist(k[-1].link("end")[0], k[0].link("start")[0]) * 1000; L.check("eight wedges close to a ring", gap < 1, "%.2f mm" % gap)
    t = L.put("0102_FlagPath_A", (-3.2, -6.5, 0), -90, group="path"); w = L.join("0102_FlagPath_Wedge45", "start", t, "x+", "path"); u = L.join("0102_FlagPath_B", "x-", w, "end", "path"); L.join("0102_FlagPath_A", "x-", u, "x+", "path")
    L.check("every piece meets the next one", all(g["gap_mm"] < 1 and g["facing"] for g in L.gaps()), "widest gap %.2f mm" % max(g["gap_mm"] for g in L.gaps()))
    view = dict(ground=[dict(points=rect(-60, -60, 80, 60), z=-.045, kind="earth")], cameras=[dict(name="overview", eye=[3.0, -23.5, 10.5], look=[8.8, -4.6, 0], lens=28), dict(name="walk", eye=[1.0, -.9, 1.7], look=[8.4, -4.8, 0], lens=24, figure=[6.4, -4.4, 0]), dict(name="ring", eye=[-2.4, -16.4, 2.6], look=[3.6, -11.2, 0], lens=26)])
    return L, view
SCENES = dict(quay=quay, mole=mole, street=street)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); bad = 0
    for n in a.names.split(",") if a.names else SCENES:
        L, view = SCENES[n](P); o = L.overlaps(); f = os.path.join(HERE, "validation", "scenes", n); L.check("no other pieces run into each other (bounding boxes)", not o, "%d pairs %s" % (len(o), [(x.piece.name, y.piece.name) for x, y in o][:6] if o else "")); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view)); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(HERE, "previews", "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
