#!/usr/bin/env python3
"""Assembly test and pictures of Batch_072.     python scenes.py [name,name] [--no-pictures] [--size 1280x720] [--samples 24]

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

def street(P):
    """Double track between houses: one bracket mast, one span wire from house to house, the tram under the wire, bicycles, cargo tricycle, clock."""
    L = O.Layout(P, "street"); A = "1413_Overhead_"; q = []
    for i in range(10): q.append(L.put("1413_StreetTrack_Double", (-10 + 4 * i, 0, 0), group="track"))
    a = L.put("0009_MerchantHouse", (6, 7.01, 0), group="houses"); c = L.put("2509_MerchantHouseRepaired", (14, -4.41, 0), 180, group="houses"); q += [a, c, L.put("0008_FishermansHouse", (-6.6, 7.2, 0), group="houses"), L.put("2508_FishermansHouseRepaired", (26.0, -4.6, 0), 180, group="houses")]
    s = L.put(A + "SpanWire11m", (10, 1.3, 0), group="wire"); q += [s] + [L.join(A + "WallRosette", "span wire eye", s, e, "wire") for e in ("eye a", "eye b")]; W = {}
    for k in ("1", "2"): W[k] = [L.join(A + "ContactWire20m", "start", s, "contact wire " + k, "wire", yaw=0), None]; b = L.put(A + "ContactWire20m", (-10, 0 if k == "1" else 2.6, 0), group="wire"); W[k][1] = b; q += W[k]
    m = [L.put(A + "MastTwoTracks", (x, 5.2, 0), group="wire") for x in (-10, 30)]; q += m + [L.put(A + "SwitchPillar", (28.6, 5.35, 0), group="wire"), L.put("1418_StreetTram_GreenCream", (19.0, 2.6, -.28), group="tram")]
    d = L.put("1401_Bicycle_Stand5", (13.6, 6.2, 0), group="street"); q.append(d); q += [L.put("1404_CargoTricycle_BoxFront", (4.5, -2.7, 0), 176, group="street"), L.put("1401_Bicycle_TwoCrates", (17.2, -3.55, 0), 4, group="street"), L.put("1280_BracketClock_TwoHorns", (5.8, -4.42, 4.5), 180, group="street")]
    p, _ = d.link("place 2"); q.append(L.put("1401_Bicycle_StepThrough", (p[0], p[1], 0), -90, group="street")); L.allow(*q); joints(L); w = [x.link(e)[0] for k in W for x, e in ((W[k][1], "end"), (W[k][0], "end"))]; t = [s.link("contact wire 1")[0], m[1].link("contact wire 2")[0], s.link("contact wire 2")[0], m[1].link("contact wire 1")[0]]
    L.check("the wires end in the clips of span wire and mast", all(math.dist(u, v) < .002 for u, v in zip(w, t)), "%.1f mm" % (1000 * max(math.dist(u, v) for u, v in zip(w, t))))
    return L, dict(ground=[dict(points=rect(-60, -60, 80, 70), z=-.012, kind="paving")], cameras=[dict(name="down_the_street", eye=[-9.0, -2.2, 1.7], look=[14, 1.9, 3.1], lens=26, figure=[1.2, 4.6, 0]), dict(name="clock", eye=[.6, .2, 1.8], look=[6.6, -4.2, 3.3], lens=30), dict(name="bicycles", eye=[11.2, 2.6, 1.6], look=[13.9, 6.2, .8], lens=32), dict(name="overhead", eye=[4.6, -1.6, 4.2], look=[11.5, 2.6, 5.4], lens=30)])
def line_end(P):
    """Single track through a curve to the end of the line: bracket masts, strong masts at the pull, end piece."""
    L = O.Layout(P, "line_end"); A = "1413_Overhead_"; q = [L.put("0913_StreetTrack_InSetts", (-24 + 4 * i, 0, 0), group="track") for i in range(6)]; k = L.join("0914_StreetTrack_Curve12m", "start", q[-1], "end", "track"); q.append(k); a = k
    for _ in range(5): a = L.join("0913_StreetTrack_InSetts", "start", a, "end", "track"); q.append(a)
    c = L.put("1414_Overhead_ContactWire_Curve", (0, 0, 0), group="wire"); w = L.join(A + "ContactWire20m", "end", c, "start", "wire"); w2 = L.join(A + "ContactWire20m", "start", c, "end", "wire"); m = [L.put(A + "MastOneTrack", (x, 2.6, 0), group="wire") for x in (-20, 0)] + [L.join(A + "MastOneTrack", "contact wire", w2, "end", "wire", yaw=k.yaw + 22.5)]; e = L.join(A + "EndTension4m", "contact wire", w2, "end", "wire"); q += [c, w, w2, e, L.join(A + "MastPull", "span wire eye", c, "pull-off eye", "wire"), L.join(A + "MastPull", "span wire eye", e, "eye", "wire")] + m; L.allow(*q); joints(L)
    d = max(math.dist(m[0].link("contact wire")[0], w.link("start")[0]), math.dist(m[1].link("contact wire")[0], c.link("start")[0])); L.check("the bracket masts hold the ends of the wire", d < .002, "%.1f mm" % (1000 * d))
    return L, dict(ground=[dict(points=rect(-60, -40, 60, 40), z=-.012, kind="paving")], cameras=[dict(name="line", eye=[-13.5, -6.5, 1.7], look=[1.5, 1.2, 3.0], lens=26, figure=[-4.5, -2.2, 0]), dict(name="end", eye=[13.5, 1.2, 1.7], look=[24.5, 9.4, 3.6], lens=26)])
def salt(P):
    """Six pans on a feed channel, the open salt shed behind them, the horned bell on its headland."""
    L = O.Layout(P, "salt"); q = []; row = lambda y, s: [L.put("1150_SaltPan_" + ("Raked" if (i + s) % 2 else "Brine"), (8 * i, y, 0), group="pans") for i in range(3)]; q += row(-6, 0) + row(1, 1); a = L.put("1152_SaltPan_Channel4m", (0, 0, 0), group="pans"); q.append(a)
    for i in range(1, 6): a = L.join("1152_SaltPan_" + ("ChannelGate" if i % 2 else "Channel4m"), "start", a, "end", "pans"); q.append(a)
    b = L.put("1239_SaltShed_Bay4m", (6, 9.2, 0), group="shed"); S = [L.join("1239_SaltShed_End", "shed", b, "bay start, back corner", "shed"), b]; q0 = [b]
    for _ in range(2): b = L.join("1239_SaltShed_Bay4m", "bay start", b, "bay end", "shed"); q0.append(b)
    S += q0[1:]; S.append(L.join("1239_SaltShed_End", "shed", b, "bay end", "shed")); S += [L.put("1239_SaltShed_Heap", x.link("salt heap")[0], y, group="shed") for x, y in zip(q0[:2], (0, 170))]; S.append(L.put("1239_SaltShed_ToolRack", (16.0, 14.05, 0), group="shed")); L.allow(*q, *S); H = (42., 47., 7.0); d = L.put("1096_HeadlandBell_Drum", H, 20, group="bell"); h = L.join("1096_HeadlandBell_Horns", "drum", d, "horns", "bell", yaw=-35); L.allow(d, h, L.join("1096_HeadlandBell_Bell", "axle", h, "bell axle", "bell")); joints(L)
    def g(x, y): r = math.hypot((x - 44) / 1.35, y - 52); z = -.02 - 1.9 * sm(24.5, 31, x) * (1 - sm(20, 30, y)) - 1.9 * sm(16, 26, -y); z = max(z, -1.9 + 8.9 * (1 - sm(9, 30, r + 1.6 * math.sin(x * .3) * math.sin(y * .33)))) if y > 17 else z; return 7.0 if math.hypot(x - H[0], y - H[1]) < 5.5 else z + .12 * math.sin(x * .5) * math.sin(y * .6) * sm(17, 20, y)
    return L, dict(ground_data=grid(-40, -40, 1.0, 150, 150, g, lambda z: z > -.8), ground=[], water=-1.2, bed=-3., cameras=[dict(name="pans", eye=[-4.5, -5.8, 2.6], look=[17, 14, 2.6], lens=28, figure=[8.0, -.0, .16]), dict(name="shed", eye=[4.5, 1.9, 1.75], look=[12.8, 12.4, 1.6], lens=26), dict(name="channel", eye=[9.4, -2.6, 1.6], look=[13.2, 1.2, .1], lens=30)])
def headland(P):
    """The bell on its drum from the path below and from close by."""
    L = O.Layout(P, "headland"); d = L.put("1096_HeadlandBell_Drum", (0, 0, 0), group="bell"); h = L.join("1096_HeadlandBell_Horns", "drum", d, "horns", "bell"); b = L.join("1096_HeadlandBell_Bell", "axle", h, "bell axle", "bell"); L.allow(d, h, b); joints(L)
    def g(x, y): r = math.hypot(x / 1.3, y); return -.0 - 9.5 * sm(6.5, 30, r + 1.4 * math.sin(x * .4) * math.sin(y * .37)) + .10 * math.sin(x * .7) * math.sin(y * .6) * sm(4.6, 7, r)
    return L, dict(ground_data=grid(-60, -60, 1.0, 121, 121, g, lambda z: z > -7.5), ground=[], water=-8.2, bed=-10., cameras=[dict(name="path", eye=[-9.5, -17, -1.2], look=[.3, 0, 5.6], lens=26, figure=[-3.2, -5.2, .0]), dict(name="bell", eye=[-3.4, -7.8, 5.2], look=[0, 0, 7.0], lens=32)])
def garden(P):
    """Three bays of the conservatory against a house wall, with steps, doors and chairs."""
    L = O.Layout(P, "garden"); A = "1216_Conservatory_"; a = L.put(A + "Bay4m", (0, 0, 0), group="glass"); d = L.join(A + "DoorBay4m", "bay start", a, "bay end", "glass"); c = L.join(A + "Bay4m", "bay start", d, "bay end", "glass"); q = [a, d, c, L.join(A + "EndWall", "bay on the right", a, "bay start", "glass"), L.join(A + "EndWall", "bay on the left", c, "bay end", "glass"), L.join(A + "Steps", "terrace", d, "steps", "glass")]
    u, v = d.link("hinge left")[0], d.link("hinge right")[0]; q += [L.put(A + "DoorLeaf", u, 100, group="glass"), L.put(A + "DoorLeaf", v, 180, group="glass")] + [L.put(A + "GardenChair", (x, y, 0), w, group="glass") for x, y, w in ((8.9, -3.45, -14), (10.4, -3.5, 12), (2.6, -1.2, 60))]; q += [L.put("0774_ClayPot_DoorShrub", (x, y, z), w, group="plants") for x, y, z, w in ((.75, -3.3, 0, 0), (10.9, -.9, 0, 80), (4.35, -5.6, -.6, 40))]; q += [L.put("0001_RoughLimestoneWall", (-2 + 4 * i, .035, -.6 + 3 * j), group="house") for i in range(4) for j in range(3)]; L.allow(*q); joints(L)
    return L, dict(ground=[dict(points=rect(-60, -60, 70, 30), z=-.605, kind="grass")], cameras=[dict(name="garden", eye=[-2.6, -11.5, 1.1], look=[6.3, -3.0, 1.9], lens=26, figure=[4.6, -7.0, -.6]), dict(name="terrace", eye=[.75, -3.65, 1.6], look=[11, -3.55, 1.5], lens=24), dict(name="room", eye=[11.2, -1.7, 1.6], look=[3.0, -2.2, 1.9], lens=22)])
def footbridge(P):
    """Fifty metres of footbridge between two landings at mean water, with a lookout bay in the middle."""
    L = O.Layout(P, "footbridge"); A = "1115_TrestleWalk_"; a = L.put(A + "Landing", (0, 0, 0), group="bridge"); q = [a]; n = 10; link = "first span"
    for i in range(n):
        if i == 5: a = L.join(A + "LookoutBay5m", "start", a, link, "bridge")
        elif i % 2: a = L.join(A + "Span5m", "end", a, link, "bridge"); link = "start"; q.append(a); continue
        else: a = L.join(A + "Span5m", "start", a, link, "bridge")
        link = "end"; q.append(a)
    q.append(L.join(A + "Landing", "first span", a, link, "bridge")); q += [L.put(A + ("BentBraced" if i in (3, 5, 6, 8) else "Bent"), (5 * i, 0, 0), group="bridge") for i in range(1, n)]; q += [L.put("1401_Bicycle_TwoCrates", (15.8, -.6, 0), 6, group="bridge")]; L.allow(*q); joints(L)
    def g(x, y): d = min(x + 2.2 + 1.2 * math.sin(y * .21), 52.2 - x + 1.2 * math.sin(y * .17)); z = -4.1 + 4.1 * (1 - sm(-3, 8, d)); return min(z, -.06) if abs(y) < 2.6 else z + (.25 * math.sin(x * .4) * math.sin(y * .3) if d < 0 else 0)
    return L, dict(water=-1.6, bed=-4.0, ground_data=grid(-50, -60, 1.0, 151, 121, g, lambda z: z > -.9), ground=[], cameras=[dict(name="from_the_shore", eye=[-2.5, -9.5, 1.5], look=[22, 0, -.6], lens=26), dict(name="on_the_deck", eye=[2.0, -.5, 1.7], look=[25, .7, .9], lens=26, figure=[12.2, .6, 0]), dict(name="under", eye=[8.2, -6.0, -.9], look=[16.5, 0, -1.3], lens=26), dict(name="lookout", eye=[21.2, -1.0, 1.75], look=[28.0, 3.0, .3], lens=26)])
# Routes for tools/placement/layout_check.py: a body of the player's size walks from "start" to every "reach"
def way(name, x, y, z): return dict(name=name, at=[x, y, z])
WALK = dict(street=dict(start=[[0, 1.3, 0]], cell=.25, reach=[way("pavement behind the mast", -8, 6.2, 0), way("other end of the street", 28, -2.5, 0), way("bicycle stand", 12.0, 5.2, 0)]),
            line_end=dict(start=[[-22, 0, 0]], cell=.25, reach=[way("end of the track", 20.5, 8.6, 0)]),
            salt=dict(start=[[8, -1.5, .16]], cell=.25, reach=[way("walkway between the far pans", 16, 4, .16), way("in front of the shed", 12, 8.4, 0), way("inside the shed", 14, 12.4, 0)]),
            garden=dict(start=[[6, -8, -.6]], cell=.2, reach=[way("terrace, right end", 11.4, -3.6, 0), way("terrace, left end", .6, -3.9, 0), way("room", 6, -1.4, 0), way("room, far corner", 11, -1.9, 0)]),
            footbridge=dict(start=[[-2, 0, 0]], cell=.25, reach=[way("far landing", 52, 0, 0), way("lookout platform", 27.5, 2.3, 0)]))
SCENES = dict(street=street, line_end=line_end, salt=salt, headland=headland, garden=garden, footbridge=footbridge)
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
