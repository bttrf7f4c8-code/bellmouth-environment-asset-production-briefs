#!/usr/bin/env python3
"""Assembly test and pictures of Batch_071.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

Puts ship, hull and aeroplane where they belong, together with the finished pieces of Batch_004, 021, 024, 012, 069 and 070, and checks the joints. Works only inside the repository:
it uses tools/placement and neighbouring batches. Writes validation/scenes/<name>/ (placements.csv, layout.json, plan.svg) and previews/_assembly_<name>_<camera>.png.
Water, ground and the figure are stand-ins for the picture."""
import argparse, glob, json, math, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
def rect(x0, y0, x1, y1): return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
def joints(L, text="every piece meets the next one"): g = L.gaps(); L.check(text, bool(g) and all(q["gap_mm"] < 1 and q["facing"] for q in g), "%d joints, widest gap %.2f mm" % (len(g), max((q["gap_mm"] for q in g), default=9999)))
def turn(p, yaw, o=(0, 0, 0)): a = math.radians(yaw); c, s = math.cos(a), math.sin(a); return (o[0] + p[0] * c - p[1] * s, o[1] + p[0] * s + p[1] * c, o[2] + p[2])

def quay(P):
    """The steamer at high water, port side to the quay, plank out, crane over the fore hold."""
    L = O.Layout(P, "quay"); w = None; Q = []; hw = -.90
    for i in range(15): w = L.put("0082_QuayWall", (-30, 0, 0), group="quay") if w is None else L.join("0082_QuayWall", "start", w, "end", "quay"); Q.append(w)
    s = L.put("1405_CargoSteamer", (0, -4.35, hw), group="ship"); L.allow(s, *Q); g, _ = s.link("gate port"); p = L.put("0586_Gangway_BoardingPlank", (g[0], g[1], g[2] + .05), 90, group="ship"); L.allow(p, s, *Q)
    a = L.put("1093_CraneLatticeFrame_Pedestal", (8.6, 4.2, 0), group="crane"); j = L.put("1093_CraneLatticeFrame_QuayJib", (8.6, 4.2, 0), -9, group="crane"); L.allow(a, j, s, *Q)
    for x in (-26, -18, -6, 0, 14, 22, 27): L.allow(L.put("0085_TimberBollard_IronMushroom", (x, .45, 0), group="quay"), *Q)
    L.put("1419_PlatformTrolley_Long", (13.6, 4.6, 0), 25, group="goods"); L.put("0325_PlankStack", (-4.5, 5.2, 0), 4, group="goods"); L.put("1405_CargoSteamer_Lifeboat", (-13.0, 6.2, 0), 172, group="goods"); joints(L, "the walls meet"); foot = p.link("foot")[0]
    L.check("the plank reaches from the gate to the quay", abs(foot[2]) < .06 and foot[1] > 1.0, "foot at y = %.2f m, %.0f mm off the paving" % (foot[1], foot[2] * 1000))
    return L, dict(water=hw, bed=-5.2, ground=[dict(points=rect(-70, .9, 70, 60), z=-.012, kind="paving")], cameras=[dict(name="from_the_water", eye=[31, -30, 1.3], look=[2.5, -3, 4.6], lens=28), dict(name="quayside", eye=[-24.5, 7.2, 1.7], look=[2, -2.2, 4.4], lens=22, figure=[-7.5, 2.2, 0]), dict(name="gate", eye=[-2.4, 7.6, 1.7], look=[4.2, -2.6, 2.3], lens=22, figure=[5.2, 2.9, 0]), dict(name="stern", eye=[-39, -17, 2.4], look=[-9, -4, 4.6], lens=28)])
def shipyard(P):
    """Timber hull on the stocks in the open hall of Batch_070, with scaffolding on both sides and the steam box."""
    L = O.Layout(P, "shipyard"); A, S = "1094_YardHall_", "1090_"; b = L.put(A + "Bay6", (0, 0, 0), group="hall"); H = [b, L.join(A + "Portal", "bay", b, "front", "hall")]
    for _ in range(3): b = L.join(A + "Bay6", "front", b, "back", "hall"); H.append(b)
    H.append(L.join(A + "GlassGable", "bay", b, "back", "hall")); yw, o = -90, (0, 12.6, 0); h = L.put(S + "Stocks_TimberHull", o, yw, group="ship"); W = [h]
    for i in range(11): W.append(L.put(S + "Stocks_KeelBlocks", h.link("keel block %d" % (i + 1))[0], yw, group="ship"))
    for i in range(5): W += [L.put(S + "Stocks_BilgeShore", h.link("shore starboard %d" % (i + 1))[0], yw, group="ship"), L.put(S + "Stocks_BilgeShore", h.link("shore port %d" % (i + 1))[0], yw + 180, group="ship")]
    y = 3.32; c = L.put(S + "Scaffold_StairBay", turn((-9.75, -y, 0), yw, o), yw, group="scaffold"); W.append(c)
    for _ in range(5): c = L.join(S + "Scaffold_Bay3m", "bay behind", c, "next bay", "scaffold"); W.append(c)
    W.append(L.join(S + "Scaffold_End", "last bay", c, "next bay", "scaffold")); c = L.put(S + "Scaffold_Bay3m", turn((4.8, y, 0), yw, o), yw + 180, group="scaffold"); W.append(c)
    for _ in range(2): c = L.join(S + "Scaffold_Bay3m", "bay behind", c, "next bay", "scaffold"); W.append(c)
    W.append(L.join(S + "Scaffold_End", "last bay", c, "next bay", "scaffold")); L.allow(*H, *W); W.append(L.put(S + "Stocks_SteamBox", (8.3, 8.5, 0), 90, group="yard")); W.append(L.put("0325_PlankStack", (8.6, 17.2, 0), 86, group="yard")); L.allow(*H, W[-1], W[-2]); joints(L, "hall and scaffold bays meet")
    return L, dict(ground=[dict(points=rect(-70, -14, 70, 70), z=-.012, kind="paving")], water=-1.6, bed=-4., cameras=[dict(name="front", eye=[-9.5, -15.5, 1.8], look=[1.2, 8, 5.4], lens=22, figure=[-3.4, -2.2, 0]), dict(name="on_the_scaffold", eye=[-4.1, 19.9, 5.85], look=[-3.5, 5, 4.6], lens=22, figure=[-4.0, 12.2, 4.2]), dict(name="steam_box", eye=[10.6, 1.8, 1.7], look=[4.6, 12, 2.4], lens=22, figure=[6.6, 6.4, 0])])
def plane(L, at, yaw, fold=False, group="plane"):
    A = "1412_Plane_"; b = L.put(A + "Body", at, yaw, group=group); q = [b, L.join(A + "Propeller", "shaft", b, "propeller", group)]
    for n, s in (("Left", 1), ("Right", -1)): q.append(L.put(A + "Wing" + n, b.link(n.lower() + " wing")[0], yaw + 90 * s, group=group) if fold else L.join(A + "Wing" + n, "body", b, n.lower() + " wing", group))
    q += [L.put(A + "WheelChocks", b.link("chocks " + n)[0], yaw, group=group) for n in ("left", "right")]; L.allow(*q); return q
def runway(L, n, x0=0):
    A = "1412_Runway_"; R = [L.put(A + "SlabThreshold", (x0, -5 + 5 * j, 0), group="runway") for j in range(3)]
    for i in range(1, n): R += [L.put(A + "SlabEdgeLine", (x0 + 5 * i, -5, 0), group="runway"), L.put(A + ("SlabCracked" if i % 5 == 3 else "SlabPlain"), (x0 + 5 * i, 0, 0), group="runway"), L.put(A + "SlabEdgeLine", (x0 + 5 * i + 5, 5, 0), 180, group="runway")]
    return R
def hangar(L, x, y, bays=3, yaw=0):
    A = "1412_"; b = L.put(A + "Hangar_Bay5", (x, y, 0), yaw, group="hangar"); f = L.join(A + "Hangar_Front", "bay", b, "front", "hangar"); H = [b, f]
    for _ in range(bays - 1): b = L.join(A + "Hangar_Bay5", "front", b, "back", "hangar"); H.append(b)
    return H + [L.join(A + "Hangar_Back", "bay", b, "back", "hangar"), L.put("1246_Hangar_CopperTank", turn((9.1, 2.7, 0), yaw, (x, y, 0)), yaw + 180, group="hangar")]
def airfield(P):
    """The aeroplane on the apron, a second one with folded wings half way into the hangar."""
    L = O.Layout(P, "airfield"); R = runway(L, 6)
    for i in range(5):
        for j in range(4): R.append(L.put("1412_Runway_" + ("SlabCracked" if (i, j) in ((2, 1), (4, 3)) else "SlabPlain"), (12.5 + 5 * i, 10 + 5 * j, 0), group="runway"))
    H = hangar(L, 26, 26.5); q = plane(L, (18.5, 15.2, 0), 205); L.allow(*R, *H, *q); f = plane(L, (26.0, 29.4, 0), -90, True, "folded"); L.allow(*f, *R, *H); st = L.put("1412_Plane_BoardingSteps", q[0].link("steps, left door")[0], 205 + 180, group="plane"); L.allow(st, *q, *R); L.allow(L.put("1419_PlatformTrolley_Long", (13.4, 18.6, 0), 60, group="goods"), *R); m = L.put("1412_Windsock_Mast", (3., 13.5, 0), group="sock"); L.allow(m, L.put("1412_Windsock_Sock", m.link("sock")[0], 24, group="sock")); joints(L)
    half = max(abs(turn(c, i.yaw, i.pos)[0] - 26.0) for i in f for c in [(x, y, 0) for x in (i.piece.lo[0], i.piece.hi[0]) for y in (i.piece.lo[1], i.piece.hi[1])]); L.check("with folded wings she fits the hangar door (8.7 m)", 2 * half < 8.6, "%.2f m wide" % (2 * half))
    return L, dict(ground=[dict(points=rect(-80, -60, 140, 120), z=-.03, kind="grass")], cameras=[dict(name="apron", eye=[6.5, 6.2, 1.7], look=[21, 18.5, 2.0], lens=24, figure=[15.9, 12.2, 0]), dict(name="folded", eye=[20.0, 17.6, 1.75], look=[26.6, 28.5, 2.2], lens=22, figure=[23.0, 23.6, 0]), dict(name="tail", eye=[29.5, 14.0, 1.7], look=[18, 14.8, 1.9], lens=24)])
def cockpit(P):
    """The view of the concept picture: over the green cowl on to the runway, windsock left, hangar right."""
    L = O.Layout(P, "cockpit"); R = runway(L, 34); x, y, z = -36, 0, 9.5; c = L.put("1412_Plane_CockpitFront", (x, y, z), group="cockpit"); H = hangar(L, 40, -30, 3, -150); m = L.put("1412_Windsock_Mast", (12, 17, 0), group="sock"); L.allow(m, L.put("1412_Windsock_Sock", m.link("sock")[0], -20, group="sock")); L.allow(*R); L.allow(*H); joints(L, "the hangar pieces meet")
    q = plane(L, (25, -17.5, 0), 165); L.allow(*q, *R)
    def h(x, y): d = math.hypot(x - 60, y); return -.05 + 7 * max(0, (d - 150) / 160) ** 1.4 * (1 + .5 * math.sin(math.atan2(y, x - 60) * 7))
    g = dict(x0=-120, y0=-260, step=5., nx=100, ny=104, kinds=["earth", "grass"], z=[[round(h(-120 + i * 5, -260 + j * 5), 2) for i in range(100)] for j in range(104)], kind=[[1] * 100 for _ in range(104)])
    return L, dict(ground_data=g, ground=[], cameras=[dict(name="from_the_seat", eye=[x, y, z], look=[x + 10, y, z - .55], lens=22)])
# Routes for tools/placement/layout_check.py: a body of the player's size walks from "start" to every "reach"
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(quay=dict(start=[[-10, 3, 0]], reach=[way("on board at the port gate", 3.05, -1.6, 1.28), way("starboard gate", 3.05, -7.1, 1.28), way("beside the fore hatch", 9.5, -1.7, 1.45)]),
            shipyard=dict(start=[[0, -6, 0]], reach=[way("beside the hull", 5.0, 15, 0), way("scaffold, first floor", -4.07, 15.3, 2.10), way("scaffold, second floor", -4.07, 9.8, 4.20)]), airfield=dict(start=[[10, 0, 0]], cell=.12, reach=[way("at the foot of the boarding steps", 18.82, 12.92, 0), way("on the boarding steps, at the left door", 18.51, 13.83, .76), way("inside the hangar", 28.6, 38, 0)]))
SCENES = dict(quay=quay, shipyard=shipyard, airfield=airfield, cockpit=cockpit)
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
