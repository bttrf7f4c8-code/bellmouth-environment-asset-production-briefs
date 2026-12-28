#!/usr/bin/env python3
"""Assembly test and pictures of Batch_076.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts the far pieces where they belong: 100 to 400 m behind near pieces of other batches. Works only inside the repository: it uses tools/placement and neighbouring
batches. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and previews/_assembly_<name>_<camera>.png.
Water, ground, haze and the figure are stand-ins for the picture. Nobody walks on the far pieces, so there is no walking test."""
import argparse, glob, importlib.util, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def grid(x0, y0, st, nx, ny, fn, kind): z = [[round(fn(x0 + i * st, y0 + j * st), 3) for i in range(nx)] for j in range(ny)]; return dict(x0=x0, y0=y0, step=st, nx=nx, ny=ny, kinds=["earth", "grass"], z=z, kind=[[int(kind(q)) for q in r] for r in z])
def sm(a, c, x): t = min(1, max(0, (x - a) / (c - a))); return t * t * (3 - 2 * t)
HAZE = dict(start=30, depth=3000, colour=[.54, .47, .42])
SEA = -1.6          # water line; quays of the project lie at z = 0
class Place:
    """Puts pieces in a frame of its own: origin o, turned by yaw degrees."""
    def __init__(s, L, o=(0, 0, 0), yaw=0.): s.L, s.o, s.yaw, s.c, s.s, s.q = L, o, yaw, math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), []
    def put(s, k, x, y, z=0., yaw=0., g="town"): q = s.L.put(k, (s.o[0] + s.c * x - s.s * y, s.o[1] + s.s * x + s.c * y, s.o[2] + z), s.yaw + yaw, group=g); s.q.append(q); return q
    def smoke(s, x, y, z, yaw, scale): q = s.put("1260_FarSmoke_Stack30m", x, y, z, yaw); q.scale = scale; return q          # house chimneys: the same card, smaller
    def join(s, k, a, to, b, g="town", yaw=None): q = s.L.join(k, a, to, b, g, yaw=yaw); s.q.append(q); return q
def town(L, o=(0, 0, 0), yaw=0.):
    """Whole far harbour town: quay line, three rows of houses up the hill, council hall, horned clock tower, engine hall, ship hall, mole, ships."""
    p = Place(L, o, yaw); T_ = "1010_FarTown_"; r = p.put("1009_FarTown_QuayRow72m", 0, 0); p.put("1013_FarTown_Warehouses54m", 72, -12); a = p.put(T_ + "HillBlock_Dense", -24, 22, 3)
    b = p.join(T_ + "HillBlock_Square", "block start", a, "block end"); e = [p.join(T_ + "HillEdge_Left", "block", a, "block start"), p.join(T_ + "HillEdge_Right", "block", b, "block end")]; c = p.put(T_ + "HillBlock_Gardens", 4, 70, 23); e += [p.join(T_ + "HillEdge_Left", "block", c, "block start"), p.join(T_ + "HillEdge_Right", "block", c, "block end")]
    p.put("1012_FarTown_CouncilHall", 36, 132, 46); p.put("1280_FarLandmark_ClockTower", 58, -4.2, 0); h = p.put("1260_FarHarbour_EngineHall", -32, -8, 0, 0, "harbour"); p.join("1260_FarSmoke_Stack30m", "source", h, "smoke", "harbour", yaw=yaw + 12); p.put("1094_FarHarbour_ShipHall", 158, 0, 0, 0, "harbour")
    p.put("1093_FarHarbour_Crane_JibOut", 97, -7.2, 0, 24, "harbour"); p.put("1093_FarHarbour_Crane_JibUp", 118, -7.2, 0, -30, "harbour"); s = p.put("1405_FarHarbour_Steamer", 22, -34, SEA, 188, "sea"); p.join("1260_FarSmoke_Stack30m", "source", s, "smoke", "sea", yaw=yaw - 6)
    p.put("1098_FarHarbour_Mole72m", -118, -62, SEA, 12, "sea"); p.put("1406_FarHarbour_FishingFleet", 72, -58, SEA, 6, "sea"); p.put("1406_FarHarbour_BoatUnderSail", 12, -78, SEA, 160, "sea"); p.put("1096_FarLandmark_HeadlandBell", -128, -40, 5.4, 0, "sea")
    for x, y, z, w in ((-19, 26, 20.5, 5), (52, 40, 31, -4), (25, 90, 45.5, 2)): p.smoke(x, y, z, w, .3)
    p.put("1140_FarHill_Wooded300m", 40, 60, -2, 0, "hills"); p.put("1140_FarHill_Wooded300m", -230, 110, -2, 14, "hills"); p.put("1140_FarHill_Fields280m", 290, 70, -2, -12, "hills"); p.put("1165_FarTrees_NarrowRow48m", 36, 158, 47, 0, "hills"); return p
def harbour(P):
    """The far harbour town from a quay of the near harbour set, 150 m across the water."""
    L = O.Layout(P, "harbour"); p = town(L, (-20, 150, 0)); q = [L.put("0082_QuayWall", (-14 + 4 * i, 0, 0), 180, group="near") for i in range(9)] + [L.put("0085_TimberBollard_IronMushroom", (x, -.55, 0), group="near") for x in (-7, 3, 13)]; L.allow(*p.q, *q)
    return L, dict(haze=HAZE, water=SEA, bed=-9, ground=[dict(points=rect(-80, -60, 80, -.6), z=-.012, kind="paving")], cameras=[dict(name="from_the_quay", eye=[-3, -7.5, 1.7], look=[8, 60, 5.2], lens=30, figure=[2.2, -1.6, 0]), dict(name="telephoto", eye=[-6, -4, 1.9], look=[14, 150, 17], lens=62), dict(name="from_a_boat", eye=[-75, 48, .4], look=[2, 150, 16], lens=26), dict(name="from_the_air", eye=[120, -10, 78], look=[8, 178, 12], lens=30)])
def valley(P):
    """Farm country: terraces, farm, glasshouses, fields, two bridges over the inlet, trees and hills."""
    L = O.Layout(P, "valley"); p = Place(L); t = p.put("1207_FarFields_Terraces64m", -96, 118, 0, 0, "fields"); p.join("1207_FarFields_Terraces64m", "start", t, "end", "fields"); p.put("1014_FarTown_Farm", -70, 92, 0, 0, "fields"); p.put("1216_FarFields_Glasshouses", -20, 84, 0, 8, "fields"); p.put("1165_FarTrees_NarrowRow48m", 2, 100, 0, 0, "fields"); p.put("1162_FarTrees_BroadGroup", -112, 88, 0, 0, "fields")
    p.put("1116_FarBridge_StoneFiveArches", 82, 120, 8.4, 0, "bridges"); p.put("1116_FarBridge_IronArch", 142.3, 120, 8.4, 0, "bridges"); p.put("1117_FarBridge_PipeSuspension", 96, 82, 4.6, -4, "bridges"); p.put("1140_FarHill_Fields280m", -60, 165, -1, 4, "hills"); p.put("1140_FarHill_Wooded300m", 210, 215, -3, -8, "hills"); p.put("1140_FarHill_Wooded300m", 40, 290, -3, 6, "hills"); p.smoke(-74, 96, 9.8, 20, .3); p.put("1096_FarLandmark_HeadlandBell", 34, 122, 6.6, 0, "fields")
    q = [L.put(k, (x, y, z), w, group="near") for k, x, y, z, w in (("0123_LimestoneBoulder", 4.6, 4.2, -.1, 40), ("0123_LimestoneBoulder", -5.0, 6.0, -.2, 200))]; L.allow(*p.q, *q)
    def g(x, y):
        z = 0. if x < 48 else 0.; u = min(x - 58, 176 - x); n = .5 * math.sin(x * .07) * math.sin(y * .06); z = 1.6 + n - 4.5 * sm(-10, 12, u) - (3.6 * sm(14, 40, y) * (1 - sm(78, 96, y)) if x < 58 else 0) * 0 - 1.6 * sm(20, 75, y); return z if y > 12 else max(z, 0) * sm(2, 12, y)
    return L, dict(haze=HAZE, water=-1.6, bed=-9, ground_data=grid(-300, -30, 4, 151, 80, g, lambda z: z > -1.2), ground=[], cameras=[dict(name="from_the_meadow", eye=[0, -5, 2.4], look=[12, 100, 9.], lens=26, figure=[2.6, 1.8, 0]), dict(name="bridges", eye=[14, 20, 3.2], look=[104, 116, 6], lens=36), dict(name="fields", eye=[-6, 20, 4.5], look=[-52, 120, 12], lens=40), dict(name="from_the_air", eye=[60, -50, 74], look=[24, 130, 4], lens=26)])
def window(P):
    """The kitchen window of Batch_074 with the far town outside."""
    s = importlib.util.spec_from_file_location("scenes_074", os.path.join(ROOT, "Batch_074", "scenes.py")); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); L, view = m.kitchen(P); L.name = "window"; p = town(L, (-4, -165, -22), 180.); L.allow(*L.items)
    return L, dict(haze=HAZE, water=-22 + SEA, bed=-32, ground=view["ground"], cameras=[dict(name="room", eye=[3.3, 3.4, 1.62], look=[1.2, .1, 1.18], lens=24, exposure=.7), dict(name="view", eye=[1.06, 1.42, 1.64], look=[.90, -8, .35], lens=26, exposure=.45)])
SCENES = dict(harbour=harbour, valley=valley, window=window); WALK = {}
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
