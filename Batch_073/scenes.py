#!/usr/bin/env python3
"""Assembly test and pictures of Batch_073.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts the pieces together the way they are meant to stand, connection point on connection point, and checks the joints. Works only inside the repository:
it uses tools/placement and neighbouring batches. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and previews/_assembly_<name>_<camera>.png.
Water, ground and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def joints(L, text="every piece meets the next one"): g = L.gaps(); L.check(text, bool(g) and all(q["gap_mm"] < 1 and q["facing"] for q in g), "%d joints, widest gap %.2f mm" % (len(g), max((q["gap_mm"] for q in g), default=9999)))
def grid(x0, y0, st, nx, ny, fn, kind): z = [[round(fn(x0 + i * st, y0 + j * st), 3) for i in range(nx)] for j in range(ny)]; return dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "grass"], z=z, kind=[[int(kind(q)) for q in r] for r in z])
def sm(a, c, x): t = min(1, max(0, (x - a) / (c - a))); return t * t * (3 - 2 * t)

def hall(P):
    """Pump hall of Batch_023 on its sea base at the harbour: five bays, two of them over culverts, one open and one drowned outfall pipe, the stack behind."""
    L = O.Layout(P, "hall"); A = "1260_PumpHall_"; n = 5; b = L.put(A + "ArchedBay", (0, 0, 0), group="hall"); H = [b]; s = L.put(A + "SeaBase_Bay4m", (0, 0, 0), group="base"); B = [s]
    for i in range(1, n): b = L.join(A + "ArchedBay", "bay start", b, "bay end", "hall"); H.append(b); s = L.join(A + "SeaBase_" + ("CulvertBay4m" if i in (1, 3) else "Bay4m"), "bay start", s, "bay end", "base"); B.append(s)
    q = H + B + [L.join(A + "EntranceGable", "bay", H[0], "bay start", "hall"), L.join(A + "EndWall", "bay", H[-1], "bay end", "hall"), L.join(A + "SeaBase_End", "bay", B[-1], "bay end", "base")]
    o = L.join(A + "OutfallPipe_Open", "wall", B[2], "pipe 2", "base"); q += [o, L.join(A + "OutfallWater", "mouth", o, "mouth", "base", yaw=0), L.join(A + "OutfallPipe_Drowned", "wall", B[4], "pipe 1", "base")]
    q += [L.put("0082_QuayWall", (-4 - 4 * i, -6.85, 0), group="quay") for i in range(4)] + [L.put("0082_QuayWall", (20.84 + 4 * i, 6.60, 0), group="quay") for i in range(4)]; q += [L.put(A + "BoilerStack", (9.0, 11.2, 0), group="stack"), L.put("0085_TimberBollard_IronMushroom", (-4.0, -6.35, 0), group="quay")]; L.allow(*q); joints(L)
    return L, dict(water=-1.6, bed=-4.35, ground=[dict(points=rect(-70, -5.9, 0, 70), z=-.012, kind="paving"), dict(points=rect(0, -6.2, 20.0, 6.3), z=-.012, kind="paving"), dict(points=rect(0, 6.3, 70, 70), z=-.013, kind="paving")], cameras=[dict(name="from_the_sea", eye=[37, -33, 1.2], look=[8.5, -1, 4.6], lens=30), dict(name="outfalls", eye=[21.5, -17.5, .5], look=[13, -6.6, .2], lens=28), dict(name="from_the_quay", eye=[-9.5, -3.6, 1.7], look=[8, -7.2, 1.8], lens=24, figure=[-3.0, -5.2, 0]), dict(name="yard", eye=[24.5, 25.5, 1.8], look=[9, 7.5, 6.6], lens=22)])
def bridge(P):
    """The whole bridge: anchor, two approach bays, tower, span of 48 m, far tower, two approach bays, far anchor, on the banks of a gorge."""
    L = O.Layout(P, "bridge"); A = "1117_PipeBridge_Long_"; t = L.put(A + "Tower", (0, 0, 0), group="near"); f = L.put(A + "TowerFarBank", (48, 0, 0), 180, group="far"); q = [t, f]; d = L.put(A + "Deck8m", (0, 0, 0), group="span"); q.append(d)
    for _ in range(5): d = L.join(A + "Deck8m", "start", d, "end", "span"); q.append(d)
    q += [L.put(A + "Cables_%dof3" % (i + 1), (8 * i, 0, 0), group="span") for i in range(3)] + [L.put(A + "Cables_%dof3" % (i + 1), (48 - 8 * i, 0, 0), 180, group="span") for i in range(3)]
    for tw, far, g in ((t, "", "near"), (f, "FarBank", "far")):
        q += [L.join(A + "BackStay16m", "tower", tw, "land", g)]; p = L.join(A + "PierFoot4m", "top", tw, "pier", g, yaw=tw.yaw); q.append(p); a = tw; k = "land"
        for _ in range(2): a = L.join(A + "Approach8m", "end" if g == "near" else "start", a, k, g); k = "start" if g == "near" else "end"; q.append(a)
        q.append(L.join(A + "Anchor" + far, "bridge", a, k, g))
    L.allow(*q); joints(L); L.check("the deck of the span ends at the far tower", abs(d.link("end")[0][0] - 48) < .001, "")
    def g(x, y):
        c = 24 + 5 * math.sin(y * .035); r = abs(x - c) + 1.6 * math.sin(y * .21 + x * .13); z = -16.5 + 13.4 * sm(9.5, 25.0, r) + 3.1 * sm(31.5, 42.5, r); n_ = .35 * math.sin(x * .55) * math.sin(y * .5); z += n_ * sm(9, 14, r) * (1 - sm(36, 42, r)); e = max(-18.45 - x, x - 66.45)
        if abs(y) < 5: z = min(z, -1.55) if -17.6 < x < 65.6 else z
        return min(z, -.03) if abs(y) < 5 and e < 6 else z + 2.2 * sm(6, 30, abs(y)) * sm(26, 40, r)
    return L, dict(water=-13.2, bed=-17., ground_data=grid(-60, -70, 1.0, 170, 141, g, lambda z: z > -11.8), ground=[], cameras=[dict(name="whole", eye=[-7.0, -31, 3.2], look=[25, 2, -1.2], lens=26), dict(name="on_the_deck", eye=[-9.0, -.35, 1.7], look=[20, .35, 1.9], lens=26, figure=[3.4, -.5, 0]), dict(name="from_the_river", eye=[16, 26, -11.6], look=[27, 0, -.4], lens=24), dict(name="tower", eye=[-13.5, -8.0, 1.0], look=[-1.0, 0, 2.6], lens=28)])
def spring(P):
    """Platform at the spring: joins the gallery of the spring house, runs four bays along the pool and ends on the bank."""
    L = O.Layout(P, "spring"); A = "1153_SpringPlatform_"; h = L.put("1153_SpringHouse_ThreeArches", (0, 0, 0), group="spring"); w = L.put("1153_SpringHouse_WaterSurface", (0, 0, 0), group="spring"); a = L.join(A + "StartBay3m", "gallery", h, "gallery", "platform"); q = [h, w, a]; s = a
    for k in ("Bay3m", "StairBay3m", "Bay3m"): a = L.join(A + k, "start", a, "end", "platform"); q.append(a)
    e = L.join(A + "Landing", "start", a, "end", "platform"); m = L.join("1247_MainPipe_Straight3m", "start", e, "pipe end", "pipe"); q += [e, m, L.join("1247_MainPipe_Straight3m", "start", m, "end", "pipe")]; c = L.put(A + "SampleCase", (14.7, -1.98, 0), 194, group="things"); q.append(c)
    q += [L.put("0123_LimestoneBoulder", (x, y, z), yaw, group="bank") for x, y, z, yaw in ((-4.7, -5.7, -.35, 20), (-2.3, -6.0, -.42, 205), (2.2, -6.1, -.45, 95), (4.5, -5.5, -.36, 300), (5.75, -3.9, -.95, 150), (.9, -7.3, -1.12, 40), (3.5, -7.2, -1.05, 250))]; L.allow(*q); joints(L)
    d = math.dist(s.link("pipe small")[0], h.link("water_main")[0]); L.check("the main of the platform meets the main of the spring house", d < .002, "%.1f mm" % (1000 * d))
    def g(x, y):
        back = sm(.6, 5.5, y) * 5.2 + sm(5, 22, y) * 5; pool = -1.25 * (1 - sm(-1.0, .9, y)) * (1 - sm(-9.5, -7.0, -y - 0 * x) * 0) ; u = max(abs(x - 9.8) - 7.3, -(y + 7.4)); z = -1.25 + 1.22 * sm(-1.4, 1.4, u) if y < .9 else 0
        if x < 5.1: z = max(-.03 - 1.25 * sm(.35, 2.4, -5.4 - y), -1.28 + 1.25 * sm(-1.4, 1.4, -(y + 11.5))) if y < -5.15 else -1.3
        elif x < 7.2 and -9 < y < -2.4: z = max(z, -.05 - 1.25 * sm(.10, 1.7, math.hypot(x - 5.05, min(0, y + 5.4))))
        if abs(x) < 1.5 and y < -5.15: z = min(z, -.34 + .30 * sm(.8, 1.5, abs(x)))
        z = max(z, back - 1.25) if y > .3 else z; return z + .06 * math.sin(x * .9) * math.sin(y * .8)
    return L, dict(water=-.14, bed=-1.6, ground_data=grid(-22, -26, .5, 110, 96, g, lambda z: 1), ground=[], cameras=[dict(name="pool", eye=[11.5, -9.6, .9], look=[4.6, 0, 1.3], lens=26, figure=[13.0, -.8, 0]), dict(name="platform", eye=[17.6, -1.2, 1.7], look=[6, -.9, 1.0], lens=24), dict(name="case", eye=[14.35, -.90, .92], look=[14.70, -1.98, .20], lens=36), dict(name="steps", eye=[8.0, -4.8, .7], look=[12.8, -1.4, .2], lens=26)])
# Routes for tools/placement/layout_check.py: a body of the player's size walks from "start" to every "reach"
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(hall=dict(start=[[-8, 0, 0]], cell=.2, reach=[way("inside the hall", 10, 0, 0), way("at the stack", 9, 9.2, 0), way("edge of the quay", -5.5, -6.1, 0)]),
            bridge=dict(start=[[-20.4, 0, 0]], cell=.2, reach=[way("in the tower", -1.2, 0, 0), way("middle of the span", 24, 0, 0), way("far bank", 68, 0, 0)]),
            spring=dict(start=[[18.2, -1.7, 0]], cell=.12, reach=[way("first bay", 5.8, -1.4, 0), way("last step to the water", 12.48, -3.05, -.54)]))
SCENES = dict(hall=hall, bridge=bridge, spring=spring)
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("names", nargs="?", default=""); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); bad = 0
    for n in a.names.split(",") if a.names else SCENES:
        L, view = SCENES[n](P); o = L.overlaps(); f = os.path.join(HERE, "validation", "scenes", n); L.check("no other pieces run into each other (bounding boxes)", not o, "%d pairs %s" % (len(o), [(x.piece.name, y.piece.name) for x, y in o][:6] if o else "")); g = view.pop("ground_data", None)
        if g: os.makedirs(f, exist_ok=True); json.dump(g, open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"
        D = L.write(f, {}, dict(view=view, **({"walk": WALK[n]} if n in WALK else {}))); bad += not D["passed"]
        for c in D["checks"]: print("ok  " if c["ok"] else "FAIL", n, c["check"], c["text"])
        if a.no_pictures: continue
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(HERE, "previews", "_assembly_%s_%s.png" % (n, os.path.basename(q)[5:-4])))
    sys.exit(bad > 0)
