#!/usr/bin/env python3
"""The airfield of the concept picture, laid out anew with the pieces of this batch.     python scenes.py [--no-pictures] [--size 1280x720] [--samples 24] [--only camera] [--out folder]

The runway lies on the line y = 0 and runs along +X, its threshold starts at x = 44; the first camera is the pilot's eye at (0, 0, 15), shortly before landing. The town and the sea lie at +X, the river and the ridge at +Y, the hangar at -Y.
Places and sizes were measured in the picture. Works only inside the repository. Writes validation/scenes/airfield/ and previews/_assembly_airfield_<camera>.png. Open ground, sea and haze are stand-ins for the picture."""
import argparse, glob, importlib.util, json, math, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T = os.path.join(ROOT, "tools", "placement"); sys.path.insert(0, T); sys.dont_write_bytecode = True
import orra_place as O
s_ = importlib.util.spec_from_file_location("scenes_079", os.path.join(ROOT, "Batch_079", "scenes.py")); M = importlib.util.module_from_spec(s_); s_.loader.exec_module(M); sm, SKY, HAZE, rocks, Place = M.sm, M.SKY, M.HAZE, M.rocks, M.Place
SEA = -26.0; X0, X1 = 44., 44. + 10 + 8 * 20                                    # runway: threshold, eight strips
RIV = (-4., 1., 27.)                                                            # river: upper end, direction in degrees
def turn(x, y, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return x * c - y * s, x * s + y * c
def level(x):
    """Height of the field along the runway: level at the threshold, falling gently towards the town and the sea."""
    return -3.0 * sm(70, 235, x) - 20.0 * sm(222, 590, x)
def river(x, y):
    """Way along the river piece and distance from its line."""
    u, v = turn(x - RIV[0], y - RIV[1], -RIV[2]); m = 30. * math.sin(u / 250. * 2 * math.pi * 1.12) * sm(0, 30, u); return u, abs(v - m)
def g(x, y):
    n = .35 * math.sin(x * .071 + 1.1 * math.sin(y * .053)) + .25 * math.sin(y * .093 - x * .04); flat = 1 - max(sm(16, 9, abs(y)) * sm(X0 - 12, X0 - 4, x), sm(0, 1, 1 - math.hypot((x - 63) / 24, (y + 32) / 20) ** 4)); z = level(x) + n * flat
    z += 9 * sm(95, 200, y) * sm(330, 120, x); u, d = river(x, y); w = sm(19, 11, d) * sm(-14, 4, u) * sm(268, 246, u); z = z * (1 - w) + (RZ(u) - 3.2) * w
    z -= .9 * sm(226, 240, x) * (y < 170); shore = sm(596, 612, x + 6 * math.sin(y * .05)) * (y < 190); return round(z * (1 - shore) + (SEA - 5) * shore, 3)
def RZ(u):
    """Level of the river banks along the reach."""
    return -.7 - .016 * u
FIELD = (50., 78., 21., 41.)                                                     # vegetable field: x from, to, y from, to
def clear(x, y, d=0.):
    """True on open grass: away from runway, yard, hangar, field, river."""
    if abs(y) < 9.0 + d and x > X0 - 8 - d: return False
    if abs(x - 55.5) < 2.6 + d and -20 < y < -7: return False
    if math.hypot((x - 54) / (15.5 + d), (y + 26) / (12.5 + d)) < 1 or (56 - d < x < 82 + d and -54 - d < y < -26 + d): return False
    if FIELD[0] - 1 - d < x < FIELD[1] + 1 + d and FIELD[2] - 1 - d < y < FIELD[3] + 1 + d: return False
    u, w = river(x, y); return not (-5 < u < 255 and w < 20 + d) and x < 222 and not (math.hypot(x - 36, y - 20) < 5 + d or math.hypot(x - 40, y - 15.6) < 1. + d)
VIEW = lambda x, y: x < 205 and y > .33 * (x + 14)                                    # open view from the seat over the field to the river
MEANT = [("^1412_OldHangar", "^1412_OldHangar", "bays, front, leaves and back of one hangar"), ("^1412_MailPlane", "^1412_MailPlane", "aeroplane in three parts"), ("^1412_Windsock", "^1412_Windsock", "sock on its pole"), ("^1213_|^0123_|^0124_", "^1213_|^0123_|^0124_|^0171_|^0166_|^1195_", "field walls and boulders share their stones"),
    ("^1101_Runway15", "^1101_Runway15", "runway pieces end to end"), ("^1207_|^1209_|^1361_", "^1207_|^1209_|^1361_", "rows of the field"), ("^1093_|^1094_|^1098_|^1010_|^1140_|^1141_|^1116_Far|^1260_|^1280_Far|^1405_|^1406_", "^1093_|^1094_|^1098_|^1010_|^1140_|^1141_|^1116_Far|^1260_|^1280_Far|^1405_|^1406_|^0171_|^0162_|^0173_|^1195_|^1163_|^0662_|^0165_", "background pieces run into each other"),
    ("^0171_|^0162_|^0173_|^1195_|^1163_|^0662_|^0165_", "^0171_|^0162_|^0173_|^1195_|^1163_|^0662_|^0165_|^0123_|^0124_", "trees and scrub"), ("^0382_|^1382_|^0402_", "^1412_OldHangar", "freight against the hangar wall")]
TREES = ("0162_MatureBroadOak_LOD1", "1163_OpenGrownOak_LowFork_LOD1", "1163_OpenGrownOak_LowFork_LOD1", "0662_SlimYoungOak_LOD1")
def airfield(P):
    """Picture 'landing beside the town'."""
    L = O.Layout(P, "airfield"); r = random.Random(9001); add = lambda k, x, y, z=None, yaw=0., grp="field", s=1., **o: L.put(k, (x, y, g(x, y) if z is None else z), yaw, group=grp, scale=s, **o); SN = lambda k, x0, x1, y: -math.degrees(math.atan2(g(x1, y) - g(x0, y), x1 - x0))
    # runway: every piece takes the slope of the ground from joint to joint
    slope = lambda a, c: math.degrees(math.asin((level(c) - level(a)) / (c - a))); R = [("1101_Runway15_BrokenEnd", X0, X0 + 10, 0), ("1101_Runway15_Threshold10m", X0, X0 + 10, 0)] + [("1101_Runway15_Strip20m" + ("Patched" if i in (1, 4, 6) else ""), X0 + 10 + 20 * i, X0 + 30 + 20 * i, 0) for i in range(8)]
    for k, a, c, w in R: L.put(k, (a, 0, level(a) + .03), 0, group="runway", pitch=slope(a, c) * PITCH)
    L.put("1101_Runway15_BrokenEnd", (X1, 0, level(X1) + .03), 180, group="runway", pitch=-slope(X1 - 20, X1) * PITCH)
    # hangar with four bays, doors pushed aside
    H = Place(L, (60.5, -33.5, .02), -112.); f = H.put("1412_OldHangar_Front", 0, 0, 0, 0, "hangar"); e = f
    for i in range(4): e = L.join("1412_OldHangar_BayRoofGlass4m" if i in (1, 2) else "1412_OldHangar_Bay4m", "front", e, "bay" if e is f else "back", "hangar")
    L.join("1412_OldHangar_Back", "bay", e, "back", "hangar"); [L.join("1412_OldHangar_DoorLeaf", "rail", f, f"door leaf {i}", "hangar") for i in (1, 2, 3, 4)]
    H.put("1382_AirFreight_CrateStackAtWall", 6.35, 5.2, .06, -90, "freight"); H.put("1382_AirFreight_CratesSetDown", 3.4, 2.6, .06, 25, "freight"); H.put("1382_AirFreight_CrateStackAtWall", -6.35, 7.0, .06, 90, "freight"); H.put("1382_AirFreight_CrateStackAtWall", 1.0, 14.6, .06, 0, "freight"); H.put("1246_Hangar_CopperTank", 9.6, 2.6, 0, 0, "hangar")
    H.put("0402_AirFreight_TrolleyTenCrates", 1.6, -5.2, .05, 165, "freight"); H.put("1382_AirFreight_CratesSetDown", 5.4, -2.6, .05, -160, "freight")
    add("1105_GravelYard_24x18m", 53.5, -26., .02, -24, "yard"); add("1105_GravelTrack_12m", 55.5, -19.6, .012, 88, "yard")          # way from the yard to the runway
    # aeroplane
    a = L.put("1412_MailPlane_Body", (54.0, -20.0, .05), 122, group="plane"); L.join("1412_MailPlane_Wing", "body", a, "wing", "plane"); L.join("1412_MailPlane_Propeller", "shaft", a, "propeller", "plane")
    p = add("1412_Windsock_TimberPole", 40.0, 15.6, None, 0, "windsock"); L.join("1412_Windsock_SteadyWind", "pole", p, "sock", "windsock", yaw=-82)
    # vegetable field in its boulder walls
    x0, x1, y0, y1 = FIELD
    for i in range(7): add("1213_FieldWall_MossBoulders4m", x0 + 4 * i, y0, None, 0, "farm"); add("1213_FieldWall_MossBoulders4m", x0 + 4 * i, y1, None, 0, "farm")
    for i in range(5): add("1213_FieldWall_MossBoulders4m", x1, y0 + 4 * i, None, 90, "farm"); add("1213_FieldWall_MossBoulders4m", x0, y0 + 4 * i, None, 90, "farm") if i else None
    for j in range(11):
        y = y0 + 2.2 + 1.55 * j; k = ("1207_ChardRow_RuffledMix4m", "1207_BushBeanRow_InFlower4m", "1207_ChardRow_RuffledMix4m", "1209_CaneRow_SplitStakesDense4m")[j % 4 if j != 7 else 0]
        for i in range(6): add(k, x0 + 2.2 + 4.05 * i, y, None, 0, "farm")
    [add("1361_FieldCrate_YoungGreensOnTop", x, y, None, w, "farm") for x, y, w in ((58.4, 24.0, 20), (69.2, 30.2, 80))]
    # near ground: grass, flowers, boulders, scrub
    FG = "0200_FieldGrass_"; n = 0
    for i in range(44):
        for j in range(-21, 22):
            x, y = 10.2 + i * 4.9 + r.uniform(-.7, .7), j * 4.9 + r.uniform(-.7, .7); far = x > 130 or abs(y) > 62
            if not clear(x, y, 1.9) or (far and r.random() < .30): continue
            q = r.random(); lup = math.hypot(x - 33, y - 12) < 7 or math.hypot(x - 47, y + 22) < 6 or math.hypot(x - 70, y + 13.5) < 3; wh = math.sin(x * .19 + 1.3) + math.sin(y * .23 + .4) > .95
            k = "Lupins6m6" if lup and q < .9 else "WhiteUmbels6m6" if wh and q < .8 else "DaisiesButtercups6m6" if q < .16 else "Seeding6m6" if q < .55 else "Turf6m6"; add(FG + k, x, y, None, r.randrange(0, 360, 15), "grass", round(r.uniform(.92, 1.12), 2)); n += 1
    # second pass: small patches close the gaps along runway, yard, field and river
    C = [q.pos[:2] for q in L.items if FG in q.piece.name]; r2 = random.Random(9002)
    for i in range(90):
        for j in range(-36, 37):
            x, y = 9. + i * 2.3 + r2.uniform(-.5, .5), j * 2.3 + r2.uniform(-.5, .5); s_ = r2.uniform(.50, .68)
            if x > 150 or abs(y) > 64 or not clear(x, y, .75) or min(math.hypot(x - a_, y - b_) for a_, b_ in C if abs(a_ - x) < 9) < 2.75: continue
            C.append((x, y)); add(FG + ("Seeding6m6" if r2.random() < .22 else "DaisiesButtercups6m6" if r2.random() < .22 else "Turf6m6"), x, y, None, r2.randrange(0, 360, 15), "grass", round(s_, 2))
    [add(k, x, y, g(x, y) - d, w, "rocks", s) for k, x, y, d, w, s in (("0124_AngularRockCluster", 35.6, 20.2, .5, 200, 2.6), ("0123_LimestoneBoulder", 37.6, 18.6, .45, 200, 1.5), ("0124_AngularRockCluster", 34.4, 23.4, .4, 80, 2.0), ("0123_LimestoneBoulder", 33.2, 16.6, .3, 140, 1.1))]
    rocks(L, g, 26, 90, (34, 24, 49, 44), lambda x, y, z: clear(x, y, .4) and y > .62 * x, ("0171_WetlandShrub_LOD1", "1195_ThornThicket_2m6_LOD1"), (.7, 1.15), .12, "scrub", 2.3)
    # trees: a group behind the windsock, along the river, cypresses at the hangar, loose ones in the fields
    [add(k, x, y, g(x, y) - .1, w, "trees", s) for k, x, y, w, s in ((TREES[0], 92, 27, 20, .92), (TREES[1], 99, 33, 130, 1.1), (TREES[0], 106, 24, 200, .85), (TREES[2], 88.5, 34, 60, 1.3), (TREES[3], 94, 19.5, 310, 1.), (TREES[1], 113, 31, 40, 1.), (TREES[0], 112, 41, 250, .95))]
    [add("0165_Cypress_SlimColumn_LOD1", x, y, g(x, y) - .1, w, "trees", s) for x, y, w, s in ((104, -45, 0, 1.0), (108, -48.5, 90, 1.15), (101, -41, 200, .85), (124, -32, 30, 1.1), (127, -53, 70, 1.0), (131, -29, 300, .9))] if CYPRESS else None
    rocks(L, g, 44, 91, (84, 17, 215, 110), lambda x, y, z: clear(x, y, 1.) and not VIEW(x, y), TREES, (.7, 1.05), .1, "trees", 7.5); rocks(L, g, 60, 92, (84, 14, 215, 110), lambda x, y, z: clear(x, y, 0.) and not VIEW(x, y), ("0171_WetlandShrub_LOD2", "1195_ThornThicket_2m6_LOD2"), (.8, 1.5), .15, "scrub", 3.5)
    rocks(L, g, 20, 93, (120, -110, 215, -20), lambda x, y, z: clear(x, y, 1.), TREES, (.6, .9), .1, "trees", 8.); rocks(L, g, 26, 94, (112, -110, 215, -14), lambda x, y, z: clear(x, y, 0.), ("0171_WetlandShrub_LOD2", "1195_ThornThicket_2m6_LOD2"), (.8, 1.5), .15, "scrub", 4.)
    # background
    for k, x, y, w in (("240m", 226, -34, -90), ("120m", 214, -196, -84), ("240m", 338, -52, -87), ("120m", 336, -226, -92), ("240m", 452, -66, -94), ("120m", 452, 106, -88), ("120m", 350, 122, -96)): L.put("1010_FarTown_LowSeaside" + k, (x, y, level(x) - .1), w, group="town", roll=round(math.degrees(math.atan((9. if k == "240m" else 6.) / DP[k] - (level(x) - level(x + DP[k])) / DP[k])), 2))          # the pieces fall 9 m and 6 m, the ground here much less: lean them up; from here nobody sees that the walls lean 3 degrees
    t = Place(L, (226, -34, level(226)), -90); [t.smoke(x, y, z, w, s) for x, y, z, w, s in ((-62, 28, 6, 20, .42), (22, 52, 5, 8, .46))]
    [L.put(k, (x, y, z), w, group="harbour") for k, x, y, z, w in (("1094_FarHarbour_ShipHall", 604, -96, SEA + 1.6, 12), ("1093_FarHarbour_Crane_JibUp", 598, -46, SEA + 1.6, 20), ("1093_FarHarbour_Crane_JibOut", 600, -142, SEA + 1.6, -30), ("1093_FarHarbour_Crane_JibUp", 606, -176, SEA + 1.6, 140), ("1098_FarHarbour_Mole72m", 616, 10, SEA + 1.6, -14))]
    L.put("1141_FarRiver_WindingReach250m", (RIV[0], RIV[1], RZ(0)), RIV[2], group="river"); u = 214.; m = 30. * math.sin(u / 250. * 2 * math.pi * 1.12); bx, by = turn(u, m, RIV[2]); L.put("1116_FarBridge_StoneFiveArches", (RIV[0] + bx, RIV[1] + by, RZ(u) + 2.6), RIV[2] + 100, group="river")
    L.put("1140_FarRidge_LimestoneHeadland460m", (500, 196, -13), -33.3, group="hills", scale=.86); L.put("1140_FarHill_ScrubFoothill220m", (262, 226, 1), -20, group="hills")
    L.put("1412_PilotView_BronzeBoard", (EYE[0], EYE[1], EYE[2]), 0, group="cockpit", pitch=-math.degrees(math.atan(TILT))) if COCKPIT else None
    L.allow_named(MEANT); c = lambda nm, e, look, **o: dict(name=nm, eye=list(e), look=look, **o)
    return L, dict(sky=dict(SKY(76, 13, .62, 15.), fill=2.6), haze=HAZE(42000, 60, (.40, .33, .46)), tint=[dict(asset="FarTown_LowSeaside", material="M_BM_LampGlow", light=.10)], lamps=[dict(at=[EYE[0] - .45, .25, EYE[2] + .20], watt=18., colour=[1., .80, .58], size=.25)], swell=.5, water=SEA, water_colour=[.030, .085, .200], water_gloss=.30, far=16000., bed=SEA - 8, ground=[], ground_data=dict(M.grid(-20, -330, 4.2, 152, 152, g, lambda z: 1), kinds=["turf", "turf"]),
        cameras=[c("from_the_seat", EYE, [EYE[0] + 10, EYE[1], EYE[2] - 10 * TILT], lens=24, exposure=.35), c("hangar_and_plane", (37.5, -11.5, 1.75), [60, -30, 2.4], lens=28, exposure=.35), c("windsock_and_field", (26, 4.5, 2.0), [60, 25, 4.6], lens=28, exposure=.35), c("runway", (33, -2.2, 2.6), [90, 0, 1.0], lens=26, exposure=.3)])
DP = {"240m": 118., "120m": 84.}; EYE = (-14., 0., 20.); TILT = .250; PITCH = 1.; CYPRESS = True; COCKPIT = True
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--no-pictures", action="store_true"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=24); p.add_argument("--out", default=""); p.add_argument("--only", default=""); a = p.parse_args(); P = O.Pieces(); os.chdir(HERE)
    L, view = airfield(P); f = os.path.join(HERE, "validation", "scenes", "airfield"); os.makedirs(f, exist_ok=True); json.dump(view.pop("ground_data"), open(os.path.join(f, "ground.json"), "w")); view["ground_file"] = "ground.json"; view["sky"]["image"] = view["sky"]["image"].replace("../../../textures/", "../../../../Batch_079/textures/")
    D = L.write(f, {}, dict(view=view)); print("airfield:", D["placed"], "pieces,", D["triangles"], "triangles, passed", D["passed"])
    if not a.no_pictures:
        subprocess.run([sys.executable, os.path.join(T, "layout_view.py"), f, "--size", a.size, "--samples", str(a.samples)] + (["--only", a.only] if a.only else []), check=True); o = a.out or os.path.join(HERE, "previews"); os.makedirs(o, exist_ok=True)
        for q in glob.glob(os.path.join(f, "view_*.png")): shutil.move(q, os.path.join(o, "_assembly_airfield_%s.png" % os.path.basename(q)[5:-4]))
    sys.exit(not D["passed"])
