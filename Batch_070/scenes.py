#!/usr/bin/env python3
"""Assembly test and pictures of Batch_070.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts the landmark pieces together the way they are meant to stand, always connection point on connection point, and checks the joints. Works only inside the repository:
it uses tools/placement and neighbouring batches. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and previews/_assembly_<name>_<camera>.png.
Water, ground and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def joints(L, text="every piece meets the next one"): g = L.gaps(); L.check(text, bool(g) and all(q["gap_mm"] < 1 and q["facing"] for q in g), "%d joints, widest gap %.2f mm" % (len(g), max((q["gap_mm"] for q in g), default=9999)))
def grid(x0, y0, st, nx, ny, fn, kind): z = [[round(fn(x0 + i * st, y0 + j * st), 3) for i in range(nx)] for j in range(ny)]; return dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "grass"], z=z, kind=[[int(kind(q)) for q in r] for r in z])
def sm(a, c, x): t = min(1, max(0, (x - a) / (c - a))); return t * t * (3 - 2 * t)

def bridge(P):
    """Both towers, the iron span and three land arches between two banks."""
    L = O.Layout(P, "bridge"); A = "1116_ArchBridge_"; s = L.put(A + "Span24", (0, 0, 0), group="bridge"); q = [s]
    for side, link in (("tower right", "bridge"), ("tower left", "bridge")):
        f = L.join(A + "TowerFoot", link, s, side, "bridge"); h = L.join(A + "TowerHead", "foot", f, "head", "bridge"); q += [f, h]; a = f
        for i in range(2 if side == "tower left" else 1): a = L.join(A + "LandArch8m", "start", a, "land" if i == 0 else "end", "bridge"); q.append(a)
    L.allow(*q); joints(L)
    def h(x, y): d = abs(x) - 14.5 - (9.5 if x < 0 else 2.5) - 1.2 * math.sin(y * .23 + x * .1); z = -12.6 + 4.2 * sm(-9, -1, d) + 8.0 * sm(0, 8 if x > 0 else 12, d) + .35 * math.sin(x * .31) * math.sin(y * .27) * sm(0, 4, d); return min(z, -.35) if abs(y) < 4.6 else z + .8 * sm(5, 16, abs(y)) * sm(4, 12, d)
    return L, dict(water=-9.6, bed=-12.0, ground_data=grid(-46, -40, .75, 124, 108, h, lambda z: z > -7.6), ground=[], cameras=[dict(name="harbour", eye=[-13, -37, -6.4], look=[1.5, 0, -2.2], lens=26), dict(name="on_the_road", eye=[-19.5, -.6, 1.7], look=[6, .3, 2.2], lens=24, figure=[-7.5, 2.4, .1]), dict(name="under_the_arch", eye=[10.2, -12.5, -8.0], look=[-6.5, 2.5, -3.4], lens=22), dict(name="footway", eye=[-9.0, -2.55, 1.75], look=[12., -2.1, 1.5], lens=26)])
def tower(P):
    """The whole clock tower with bell and hands at ten past ten, on a terrace."""
    L = O.Layout(P, "tower"); A = "1280_ClockTower_"; b = L.put(A + "Base", (0, 0, 0), group="tower"); q = [b]; a = b
    for i in range(3): a = L.join(A + "Shaft46", "bottom", a, "top", "tower", yaw=90 * (i % 2)); q.append(a)
    c = L.join(A + "ClockStorey", "bottom", a, "top", "tower", yaw=0); k = L.join(A + "HornCrown", "bottom", c, "top", "tower"); q += [c, k]; q.append(L.join(A + "Bell", "axle", k, "bell axle", "tower")); L.allow(*q); joints(L)
    return L, dict(ground=[dict(points=rect(-60, -60, 60, 60), z=-.21, kind="paving")], cameras=[dict(name="whole", eye=[-27, -36, 2.2], look=[0, 0, 16.4], lens=22, figure=[-3.6, -7.4, -.2]), dict(name="gate", eye=[-6.5, -13.5, 1.7], look=[.4, -3, 5.2], lens=24, figure=[1.9, -6.6, -.2]), dict(name="crown", eye=[-13, -17, 24], look=[0, 0, 28.6], lens=30)])
def yard(P):
    """Shipyard hall with portal, four bays and the glass gable at the edge of the quay."""
    L = O.Layout(P, "yard"); A = "1094_YardHall_"; b = L.put(A + "Bay6", (0, 0, 0), group="hall"); q = [b, L.join(A + "Portal", "bay", b, "front", "hall")]
    for _ in range(3): b = L.join(A + "Bay6", "front", b, "back", "hall"); q.append(b)
    q.append(L.join(A + "GlassGable", "bay", b, "back", "hall")); L.allow(*q); joints(L)
    return L, dict(ground=[dict(points=rect(-70, -14, 70, 70), z=-.012, kind="paving")], water=-1.6, bed=-4., cameras=[dict(name="front", eye=[-17, -27, 2.0], look=[1.0, 4, 7.4], lens=24, figure=[-4.5, -5.5, 0]), dict(name="inside", eye=[-7.5, 1.0, 1.7], look=[2.5, 18, 7.2], lens=20, figure=[-3.5, 11, 0]), dict(name="side", eye=[31, -15, 3.0], look=[5, 9, 7.0], lens=24)])
def airfield(P):
    """End of the runway, apron, hangar with half-open doors, windsock and copper tank."""
    L = O.Layout(P, "airfield"); A = "1412_"; R = []
    for j in range(3): R.append(L.put(A + "Runway_SlabThreshold", (0, -5 + 5 * j, 0), group="runway"))
    for i in range(1, 9): R += [L.put(A + "Runway_SlabEdgeLine", (5 * i, -5, 0), group="runway"), L.put(A + ("Runway_SlabCracked" if i in (3, 6) else "Runway_SlabPlain"), (5 * i, 0, 0), group="runway"), L.put(A + "Runway_SlabEdgeLine", (5 * i + 5, 5, 0), 180, group="runway")]
    for i in range(3):
        for j in range(4): R.append(L.put(A + ("Runway_SlabCracked" if (i, j) == (2, 1) else "Runway_SlabPlain"), (17.5 + 5 * i, 10 + 5 * j, 0), group="runway"))
    L.allow(*R); Y = 13.5; b = L.put(A + "Hangar_Bay5", (25, Y, 0), group="hangar"); f = L.join(A + "Hangar_Front", "bay", b, "front", "hangar"); H = [b, f]
    for _ in range(2): b = L.join(A + "Hangar_Bay5", "front", b, "back", "hangar"); H.append(b)
    H.append(L.join(A + "Hangar_Back", "bay", b, "back", "hangar"))
    for i, dx in ((1, -2.18), (2, 0), (3, 2.18), (4, 0)): p, d = f.link("door leaf %d" % i); H.append(L.put(A + "Hangar_DoorLeaf", (p[0] + (dx if i in (1, 4) else 0) + (-2.25 if i == 2 else 2.25 if i == 3 else 0), p[1], p[2]), group="hangar"))
    H.append(L.put("1246_Hangar_CopperTank", (34.1, 16.2, 0), 180, group="hangar")); L.allow(*H, *R); m = L.put(A + "Windsock_Mast", (6., 13.5, 0), group="sock"); L.allow(m, L.put(A + "Windsock_Sock", m.link("sock")[0], 24, group="sock"))
    joints(L, "every piece of the hangar meets the next one")
    def h(x, y): return -.03 - .05 * abs(math.sin(x * .13) * math.sin(y * .17)) + (.5 * sm(34, 60, math.hypot(x - 20, y - 8)) * math.sin(x * .05 + 1))
    return L, dict(ground_data=grid(-60, -50, 1.0, 180, 130, h, lambda z: 1), ground=[], cameras=[dict(name="approach", eye=[-13, -1.5, 5.2], look=[20, 4.0, .8], lens=25), dict(name="hangar", eye=[15.5, -1.5, 1.8], look=[25.5, 14.5, 3.0], lens=25, figure=[22.4, 8.6, 0]), dict(name="windsock", eye=[-2.5, 6.0, 1.7], look=[7.4, 14.5, 4.2], lens=26)])
# Routes for tools/placement/layout_check.py: a body of the player's size walks from "start" to every "reach"
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(bridge=dict(start=[[0, 0, 0]], cell=.25, reach=[way("end of the right land arch", 24.0, 0, 0), way("end of the left land arches", -32.0, 0, 0), way("footway -Y", 6, -2.5, .12), way("footway +Y", -6, 2.5, .12)]),
            yard=dict(start=[[0, -8, 0]], cell=.25, reach=[way("middle of the hall", 0, 12, 0), way("back of the hall", 0, 21, 0)]), airfield=dict(start=[[10, 0, 0]], cell=.25, reach=[way("apron", 22, 10, 0), way("inside the hangar", 25, 20, 0)]))
SCENES = dict(bridge=bridge, tower=tower, yard=yard, airfield=airfield)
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
