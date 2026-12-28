"""python -m unittest tools/J_construction_kit/test_construction_kit.py

Works, Refuses and Lists need only Python 3. Meshes, OnePlane and Hulls need numpy and Blender's Python module (bpy) and load the FBX files of the 218 pieces; without bpy they are skipped. One to two minutes."""
import collections, csv, glob, json, os, re, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import kit_build as B, kit_rules as K
try: import bpy, numpy as np, kit_measure as M
except ImportError: bpy = None
KIT = B.Kit(); PIECES = KIT.data["pieces"]; NAMES = ("small_house", "slope_gateway", "workshop", "hipped_house", "l_house", "corner_house"); FILES = ("placements.csv", "layout.json", "plan.svg", "joints.csv", "ground.json")


def text(*p):
    with open(os.path.join(*p), encoding="utf-8") as f: return f.read()
def spec(n): return json.loads(text(HERE, "examples", n + ".json"))
def make(pieces, **more): return B.Building(dict(dict(name="test", pieces=pieces), **more), KIT)
def files(n, seed):
    """The files of an example, made in a new Python process: the order of sets and dicts must not matter."""
    with tempfile.TemporaryDirectory() as t: subprocess.run([sys.executable, os.path.join(HERE, "kit_build.py"), os.path.join(HERE, "examples", n + ".json"), "--out", t], env=dict(os.environ, PYTHONHASHSEED=str(seed)), check=True, stdout=subprocess.DEVNULL); return {f: text(t, f) for f in FILES if os.path.exists(os.path.join(t, f))}
def q(piece, x=0, y=0, level=0, yaw=0, **more): return dict(piece=piece, cell=[x, y], level=level, yaw=yaw, **more)
def row(names, x, y, yaw, level=0, **more): return dict(row=names, cell=[x, y], yaw=yaw, level=level, **more)


WALL, DOOR, STONE, POST, PIER, TILE, GABLE = "0225_FullWall_2m", "0228_DoorwayWall_2m", "0226_StoneWall_2m", "0225_CornerPost_3m", "0226_StoneWall_CornerPier", "0222_FoundationTile_4m", "0229_GablePanel_2m"
def box(wall=WALL, post=POST, level=0, front=None):
    """Four walls of 4 x 4 m with posts."""
    return [row(front or [wall] * 2, 0, 0, 0, level), row([wall] * 2, 2, 0, 90, level), row([wall] * 2, 2, 2, 180, level), row([wall] * 2, 0, 2, -90, level)] + [q(post, x, y, level, w) for x, y, w in ((0, 0, 0), (2, 0, 90), (2, 2, 180), (0, 2, -90))]
def roof(level=1):
    out = []
    for x, w, a, b in ((0, -90, "Left", "Right"), (2, 90, "Right", "Left")):
        out += [q(GABLE, x, 2 if w < 0 else 0, level, w), q(GABLE, x, 0 if w < 0 else 2, level, w, mirror=True), q("0232_RidgeJoint_End", x, 1, level + .5, 0 if w < 0 else 180)] + [q("0231_RoofVerge_%s%s" % (n, e), x, y, level, t) for n, y, t in ((a, 0, 0), (b, 2, 180)) for e in ("", "Eave")]
    return out + [q(n, 0, 0, level, 0, repeat=[2, 1]) for n in ("0231_RoofPanel_2m", "0231_EaveExtension_2m")] + [q(n, 2, 2, level, 180, repeat=[2, 1]) for n in ("0231_RoofPanel_2m", "0231_EaveExtension_2m")] + [row(["0232_RidgeJoint_2m"] * 2, 0, 1, 0, level + .5)]


class Lists(unittest.TestCase):
    """The machine-readable lists."""
    def test_all_pieces_of_the_kit_are_there(s):
        s.assertEqual(len(PIECES), 218); s.assertEqual({K.family(int(e["asset"][5:9])) for e in PIECES}, set(range(221, 241))); s.assertEqual({e["asset"] for e in PIECES}, {n for n, p in KIT.meshes.items() if K.in_kit(p.number)})
    def test_every_joint_lies_on_the_grid(s):
        """But for inner walls: they start behind the outer wall, so exactly its thickness beside the grid, along one axis."""
        def fine(v, j): return K.on_grid(v) or j.get("thickness") and any(K.on_grid([c - d * (i == k) for i, c in enumerate(v)]) for k in (0, 1) for d in (K.WALL["timber"], K.WALL["stone"]))
        for e in PIECES:
            for j in e["joints"]:
                with s.subTest(e["piece"] + " " + j["name"]):
                    s.assertTrue(fine(j["at"], j)); s.assertTrue(j.get("free_end") or fine(j["to"], j)); s.assertAlmostEqual(B.length(j["dir"]), 1, 3); s.assertIn(j["kind"], K.KINDS)
                    if "ridge" not in j["kind"] and B.length(B.sub(j["to"], j["at"])) > .01: s.assertAlmostEqual(B.dot(B.sub(j["to"], j["at"]), j["dir"]), 0, 3)          # the direction stands square on the joint
    def test_manifest_points_agree_with_the_joints(s):
        """The connection points of the manifests are the measured joints, but for the footing of the floors (README, "What the list corrects")."""
        s.assertEqual({(e["piece"][5:], j["name"]) for e in PIECES for j in e["joints"] if j.get("manifest_off_mm", 0) > 1}, {(n, "foot_00") for n in ("FloorPanel_2m", "FloorPanel_SpacedDeck_2m", "FloorPanel_Patched_2m")} | {("FloorPanel_Footing", "floor")}); s.assertEqual([(e["piece"], j["name"]) for e in PIECES for j in e["joints"] if "manifest_dir" in j], [])
    def test_what_may_join_is_symmetric_and_known(s):
        for a, b, tight, means in K.JOINS: s.assertIn(a, K.KINDS); s.assertIn(b, K.KINDS); s.assertTrue(means); s.assertEqual(K.may_join(a, b), K.may_join(b, a))
        used = {j["kind"] for e in PIECES for j in e["joints"]}; s.assertEqual(used, {k for p in K.JOINS for k in p[:2]} & used | {"gable_heel", "ramp_foot"}); s.assertLessEqual(set(K.MUST_CLOSE), {k for p in K.JOINS for k in p[:2]})
        for k in used - {"gable_heel", "ramp_foot"}: s.assertTrue(any(k == a for a, _ in K.JOIN), k)
    def test_allowed_joints_keep_the_limits(s):
        """No slit over 2 mm, or a named joint within its limit; no visible faces in one plane from 20 cm2 on."""
        for r in csv.DictReader(text(HERE, "kit_joins.csv").splitlines()):
            if r["result"] == "meets on the grid": s.assertLess(float(r["flicker_cm2"]), K.PLANE_CM2)          # touches, hangs or stands beside: nobody walks over it
            if not r["result"].startswith("fits"): continue
            name, lasting = r["result"].partition(": ")[2], float(r["slit_over_60mm"]); s.assertLess(float(r["flicker_cm2"]), K.PLANE_CM2); s.assertLess(float(r["cover_flicker_cm2"] or 0), K.PLANE_CM2)
            if set(r["kinds"].split(" / ")) <= set(K.WALKED): s.assertLessEqual(lasting, 30)
            if name: s.assertLessEqual(lasting, K.NAMED[name][0], r)
            elif r["result"] == "fits with a cover": s.assertLessEqual(float(r["slit_with_cover_mm"]), K.GAP_MM); s.assertIn(r["cover"], KIT.covers)
            else: s.assertLessEqual(float(r["slit_mm"]), K.GAP_MM, r)
    def test_every_tight_joint_has_a_partner(s):
        """No piece is an orphan: for every joint that has to be tight there is at least one piece that fits."""
        fit = {(r[a], r[a + "_joint"]) for r in KIT.pairs.values() if not r["result"].startswith("no") for a in "ab"}; kinds = {k for a, b, t, _ in K.JOINS if t for k in (a, b)}
        lonely = {(e["piece"], j["name"]) for e in PIECES for j in e["joints"] if j["kind"] in kinds and not j.get("inner") and (e["piece"], j["name"]) not in fit}; s.assertEqual(lonely, set())
    def test_materials_come_from_the_shared_set(s):
        names = {m["name"] for b in B.BATCHES for m in json.loads(text(B.ROOT, b, "manifest.json"))["materials"]}
        new = json.loads(text(HERE, "new_pieces", "manifest.json"))
        for a in new["assets"]:
            s.assertLessEqual(set(a["material_slots"]), names)
            for f in a["files"].values(): s.assertTrue(os.path.exists(os.path.join(HERE, "new_pieces", f)), f)
        for m in new["materials"]: [s.assertTrue(os.path.exists(os.path.join(HERE, "new_pieces", t))) for t in m["textures"].values()]
    def test_no_absolute_paths_and_small_enough(s):
        size = 0
        for d, _, F in os.walk(HERE):
            for f in F:
                p = os.path.join(d, f); size += os.path.getsize(p) if os.sep + "examples" in d else 0
                if f.endswith((".json", ".csv", ".md", ".svg", ".py")) and f != os.path.basename(__file__): s.assertIsNone(re.search(r"/(home|tmp|root)/", text(p)), p)
        s.assertLess(size, 40e6)


class Works(unittest.TestCase):
    def test_the_examples(s):
        for n in NAMES:
            with s.subTest(n):
                b = B.Building(spec(n), KIT); s.assertEqual(b.bad, []); s.assertTrue(b.joins)
                for a, c in b.joins: s.assertLess(B.dot(a["D"], c["D"]), -.999)          # directions are opposite
                for r in b.rows: s.assertTrue(r["boundary"]); s.assertFalse(r["result"].startswith(("no:", "not", "only"))); s.assertFalse(r["boundary"].startswith("same material") and r["a_look"] != r["b_look"], r)          # a change of material has a name
        s.assertTrue(any("against" in r["boundary"] for r in b.rows))
    def test_same_list_same_files_and_examples_up_to_date(s):
        for n in NAMES:
            f = files(n, 1); s.assertEqual(f, files(n, 2)); d = os.path.join(HERE, "examples", n)
            for k in f: s.assertEqual(f[k], text(d, k), "%s/%s: make the example again" % (n, k))
            c = json.loads(text(d, "layout_check.json")); s.assertTrue(c["passed"]); s.assertEqual(c["stand_in_each_other"], []); s.assertTrue(c["walk"]["reach"]); s.assertTrue(all(r["reached"] for r in c["walk"]["reach"])); s.assertTrue(glob.glob(os.path.join(d, "view_*.png")))
    def test_the_example_in_the_readme(s): s.assertEqual(B.Building(json.loads(re.search(r"```json\n(.*?)```", text(HERE, "README.md"), re.S).group(1)), KIT).bad, [])
    def test_a_whole_box(s): b = make([q(TILE)] + box() + roof()); s.assertEqual(b.bad, []); s.assertEqual(collections.Counter(c[0] for c in b.covers), {"KIT_JointLath_3m": 4})
    def test_stone_joints_get_mortar(s): b = make([q(TILE)] + box(STONE, PIER) + roof()); s.assertEqual(b.bad, []); s.assertEqual({c[0] for c in b.covers}, {"KIT_JointMortar_3m"})
    def test_doors_and_hillside_walls_on_a_stone_foundation(s):
        """Sills and plinths of these pieces once lay in one plane with the foundation; they must keep fitting on every side of it."""
        for n in ("2228_DoorwayWall_FloodBoard_2m", "2728_DoorwayWall_ClosedCartDoor_2m", "1724_HalfWall_SlopeBase_2m", "1725_FullWall_HillSide_2m", "1727_WindowWall_HighBand_2m"):
            for x, y, w in ((0, 0, 0), (2, 0, 90), (2, 2, 180), (0, 2, -90)):
                with s.subTest(n, yaw=w): s.assertEqual([t for c, t in make([q(TILE), q(n, x, y, 0, w)]).bad if c == "joints"], [])
    def test_inner_corner_takes_the_ordinary_post(s):
        """An L-shaped plan: the post stands in the corner of the two wall bodies and closes both wall ends."""
        L = [q(TILE, 0, 0), q(TILE, 2, 0), q(TILE, 2, -2), row([WALL] * 2, 0, 0, 0), row([WALL] * 2, 2, 0, -90), row([WALL] * 2, 2, -2, 0), row([WALL] * 4, 4, -2, 90), row([WALL] * 4, 4, 2, 180), row([WALL] * 2, 0, 2, -90)]; corners = [q(POST, 0, 0), q(POST, 2, -2), q(POST, 4, -2, 0, 90), q(POST, 4, 2, 0, 180), q(POST, 0, 2, 0, -90)]
        s.assertEqual(make(L + corners + [q(POST, 2, 0)]).bad, []); s.assertEqual({c for c, _ in make(L + corners).bad}, {"open ends"})
    def test_two_flights_make_a_storey(s):
        for e in PIECES:
            if e["family"] == "stair" and "climb" in e: s.assertIn(e["climb"]["rise_m"] * {"Terrace": 6, "Steep": 1}.get(e["piece"].split("_")[2], 2), (3.,), e["piece"])


class Refuses(unittest.TestCase):
    def bad(s, pieces, check, word, **more):
        t = [x for c, x in make(pieces, **more).bad if c == check]; s.assertTrue(any(word in x for x in t), (check, word, t))
    def test_off_the_grid(s): s.bad([q(WALL, .1, 0)], "grid", "off the 0.5 m grid"); s.bad([q(WALL, yaw=45)], "grid", "not a multiple of 90")
    def test_two_in_one_place(s): s.bad([q(TILE), q(TILE)], "one place", "same cells"); s.bad([q(WALL), q("0227_WindowWall_2m")], "one place", "same line"); s.bad([q(WALL), q("1225_FullWall_Frame_4m")], "one place", "same line"); s.bad([q("0235_FenceSection_2m"), q("0235_FenceSection_2m", 0, 0)], "one place", "same place")
    def test_walls_back_to_back_share_no_line(s): s.bad([q(WALL), q(WALL, 1, 0, 0, 180)], "one place", "same line")
    def test_open_corner(s): s.bad([q(TILE)] + box()[:-1] + roof(), "open ends", "corner post")
    def test_open_roof(s): R = roof(); s.bad([q(TILE)] + box() + R[1:], "open ends", "gable half"); s.bad([q(TILE)] + box() + R[:-1], "open ends", "ridge piece"); s.bad([q(TILE)] + box() + [r for r in R if r.get("piece") != "0231_EaveExtension_2m"], "open ends", "eave")
    def test_free_fence_end(s): s.bad([q("0235_FenceSection_2m")], "open ends", "end post")
    def test_nothing_below(s):
        s.bad(box(level=1), "support", "above the ground", ground=dict(z=0)); s.bad(box(level=1), "support", "stand on nothing"); s.bad([q("0221_FloorPanel_2m", level=1)], "support", "nothing holds the floor"); s.bad([q("0231_RoofPanel_2m", level=1)], "support", "neither on a wall")
        s.bad([q("0221_FloorPanel_2m", 1, 1, 1)] + box(), "support", "nothing holds the floor"); s.bad([q("0233_StairModule_2m", level=.5)], "support", "off the ground", ground=dict(z=0))
    def test_floor_span(s):
        """Eight metres between two walls are too much for a floor."""
        far = [row([STONE] * 4, 0, 0, 0), row([STONE] * 4, 4, 4, 180), q("0221_FloorPanel_2m", 0, 0, 1, repeat=[4, 4])]; s.bad(far, "support", "nothing holds the floor"); s.assertFalse(any("nothing holds" in t for _, t in make([q(TILE)] + box(STONE, PIER) + [q("0221_FloorPanel_2m", 0, 0, 1, repeat=[2, 2])]).bad))
    def test_hanging_or_buried(s): s.bad([q(TILE)], "support", "above the ground", ground=dict(z=-2)); s.bad([q(TILE)], "support", "too high", ground=dict(z=.4)); s.bad([q("0237_SettlementGate_4m")], "support", "above the ground", ground=dict(z=-1.5))
    def test_door_over_a_drop(s): s.bad([q(TILE)] + box(front=[DOOR, WALL]) + roof(), "doors", "drop", ground=dict(z=-.5)); s.assertEqual(make([q(TILE), q("0223_FoundationRamp_2m")] + box(front=[DOOR, WALL]) + roof(), ground=dict(z=-.5)).bad, [])
    def test_door_upstairs_needs_a_balcony(s): s.bad([q(TILE)] + box() + [q("0221_FloorPanel_2m", level=1, repeat=[2, 2])] + box(level=1, front=[DOOR, WALL]) + roof(2), "doors", "outside of the door there is a drop")
    def test_stone_wall_with_a_timber_post(s): s.bad([q(TILE)] + box(STONE, POST), "joints", "need a stone pier")
    def test_yard_wall_at_a_gate(s):
        """The ribs of the ship gate leave 17 cm and the lych gate is open at its side: both need an end pier. The pier of the hoop gate reaches the wall."""
        for g, w in (("2237_SettlementGate_ShipRibs_4m", 2), ("0737_SettlementGate_Lych_2m", 1)): L = [q(g), row(["0236_PerimeterWall_2m"], w, 0, 0), q("0236_PerimeterWall_EndPier", w + 1, 0)]; s.bad(L, "joints", "EndPier at the joint"); s.assertFalse([t for c, t in make(L + [q("0236_PerimeterWall_EndPier", w, 0)]).bad if c == "joints"])
        b = make([q("1737_SettlementGate_HoopOnSteps_4m"), row(["0236_PerimeterWall_2m"], 2, 0, 0)]); s.assertEqual(b.covers, []); s.assertFalse([t for c, t in b.bad if c == "joints"])
    def test_two_posts_in_one_place(s): s.bad([q("0235_FenceSection_2m"), q("0235_FenceSection_EndPost", 0, 0)], "joints", "faces in one plane")
    def test_gap_in_the_walking_surface(s):
        """The floor of a cut corner leaves 32 mm beside a landing. The mast top 2240 once stopped 70 mm before the grid line; since its repair a stair has to fit."""
        s.bad([q("0230_AngledCorner_Floor"), q("0233_StairModule_Landing", 0, 1)], "joints", "open joint"); s.assertEqual([t for c, t in make([q("2240_LookoutDeck_MastTop"), q("0233_StairModule_2m", 0, -1, .5)]).bad if c == "joints"], [])
    def test_wall_on_wall_without_a_floor(s): s.bad([q(TILE)] + box(STONE, PIER) + box(level=1), "joints", "a floor has to lie between")
    def test_joints_that_were_measured_as_bad(s): s.bad([q("0738_WorkspaceBay_Stall_2m"), q("0738_WorkspaceBay_Stall_2m", 1)], "joints", "faces in one plane")
    def test_outer_wall_as_an_inner_wall(s): s.bad([q(TILE)] + box() + [row([WALL] * 2, 1, 0, 90), q(POST, 1, 0)], "one place", "from inside")
    def without(s, example, part, check, word, change=None):
        """An example with one piece taken out, or changed: the assembler has to notice."""
        D = spec(example); i = next(i for i, p in enumerate(D["pieces"]) if part in p.get("piece", "")); p = D["pieces"].pop(i)
        if change: D["pieces"].insert(i, dict(p, **change(p)))
        t = [x for c, x in B.Building(D, KIT).bad if c == check]; s.assertTrue(any(word in x for x in t), (example, part, check, word, t))
    def test_holes_in_a_hipped_roof(s):
        for part, word in (("RoofPanel_HipLeft", "hip panel"), ("RoofPanel_HipRight", "hip panel"), ("RidgeJoint_Hip", "RidgeJoint_Hip"), ("EaveExtension_HipCorner", "eave")): s.without("hipped_house", part, "open ends", word)
        s.without("hipped_house", "RoofPanel_HipLeft", "one place", "cover the same cells", lambda p: dict(yaw=p.get("yaw", 0) + 90))
    def test_holes_in_a_valley(s):
        for part, word in (("ValleyGutter", "ValleyGutter"), ("RoofPanel_ValleyLeft", "valley panel"), ("RoofPanel_ValleyRight", "valley panel"), ("ValleyCorner", "eave piece")): s.without("l_house", part, "open ends", word)
    def test_cut_corner_without_wall_or_roof(s): s.without("corner_house", "RoofCorner_Cut2m", "open ends", "roof panel"); s.without("corner_house", "0230_AngledCorner_Wall", "support", "does not lie on walls")
    def test_inner_walls(s): s.without("hipped_house", "InnerWall_170", "open ends", "another inner wall"); s.without("hipped_house", "InnerWall_170", "open ends", "another inner wall", lambda p: dict(cell=[p["cell"][0], p["cell"][1] + .25]))
    def test_open_end_of_a_gallery(s): s.without("l_house", "GalleryEndOpen", "open ends", "balcony")
    def test_what_is_accepted_is_written_down(s):
        b = make([q("0235_FenceSection_2m", open_ends={"start": "ends at the rock", "end": "ends at the rock"})]); s.assertEqual(b.bad, []); s.assertEqual(sum("ends at the rock" in n for n in b.notes), 2)
    def test_unknown_piece(s): s.assertRaises(KeyError, make, [q("0225_NoSuchWall")]); s.assertRaises(KeyError, make, [q("0999")])


@unittest.skipIf(bpy is None, "needs bpy")
class Meshes(unittest.TestCase):
    """Everything again from the FBX files."""
    @classmethod
    def setUpClass(c): c.E, c.X, c.T = M.all_of_it(); c.of = {e["piece"]: e for e in c.E}
    def test_list_is_up_to_date(s):
        for e in s.E:
            with s.subTest(e["piece"]): s.assertEqual(json.loads(json.dumps(e)), KIT.of[e["piece"]], "run kit_measure.py again")
    def test_joints_of_the_examples(s):
        """Every joint of the examples, and every tight joint between simple pieces of Batch_018, measured again."""
        want = {frozenset([(r["a_piece"], r["a_joint"]), (r["b_piece"], r["b_joint"])]) for n in NAMES for r in B.Building(spec(n), KIT).rows}; first = lambda e: e["batch"] == "Batch_018" and int(e["asset"][5:9]) in (221, 222, 224, 225, 229, 231, 232)
        used = lambda ea, ja, eb, jb: frozenset([(ea["piece"], ja["name"]), (eb["piece"], jb["name"])]) in want
        J = M.pairs(s.E, s.X, s.T, only=lambda ea, ja, eb, jb: used(ea, ja, eb, jb) or first(ea) and first(eb)); s.assertGreater(len(J), 200); t = M.touching(s.E, s.X, s.T, used); s.assertGreater(len(t), 20)
        for r in J + t:
            old = KIT.pair(r["a"], r["a_joint"], r["b"], r["b_joint"]); s.assertEqual(old["result"], r["result"]); s.assertAlmostEqual(float(old["slit_mm"] or 0), r.get("slit_mm", 0), 1); s.assertAlmostEqual(float(old["flicker_cm2"]), r["flicker_cm2"], 1)
    def test_covers_close_the_joint(s):
        """Rays through the joint of two wall panels in many directions: some pass without the lath, none with it."""
        from mathutils import Vector as V
        for wall, cover in ((WALL, "KIT_JointLath_3m"), (STONE, "KIT_JointMortar_3m")):
            W = s.T["ORRA-" + wall]; pair = np.concatenate([W, W + np.array([2., 0, 0])]); lid = s.T[cover] + np.array([2., 0, 0]); n = []
            for P in (pair, np.concatenate([pair, lid])):
                t = M.tree(P.reshape(-1, 3), np.arange(3 * len(P)).reshape(-1, 3)); n.append(sum(t.ray_cast(V((2 + a, -.3, z)), V((b - a, .9, 0)).normalized(), 1.2)[0] is None for z in np.arange(.02, 2.96, .004) for a in np.arange(-.008, .0081, .002) for b in np.arange(-.008, .0081, .004)))
            s.assertGreater(n[0], 0, wall); s.assertEqual(n[1], 0, wall)
    def test_no_light_through_the_ridge(s): s.assertEqual(sum(r["through"] for r in M.ridges(s.E, s.T)), 0)
    def test_new_pieces_match_their_manifest(s):
        for a in json.loads(text(HERE, "new_pieces", "manifest.json"))["assets"]:
            t = s.T[a["name"]]; s.assertEqual(len(t), a["triangles"]); np.testing.assert_allclose(t.min((0, 1)), a["bounds_min_m"], atol=2e-4); np.testing.assert_allclose(t.max((0, 1)), a["bounds_max_m"], atol=2e-4); h = M.M.load(os.path.join(HERE, "new_pieces", a["files"]["fbx"])).hulls; s.assertEqual(len(h), a["collision"]["hulls"])
            V = np.vstack([P for P, _ in h]); s.assertTrue((V.min(0) >= t.min((0, 1)) - .003).all() and (V.max(0) <= t.max((0, 1)) + .003).all())


@unittest.skipUnless(bpy, "needs bpy")
class OnePlane(unittest.TestCase):
    """The measurement of faces in one plane, on boxes whose answer is known."""
    def block(s, lo, hi):
        c = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)]) * np.subtract(hi, lo) + lo; return np.array([[c[a], c[b], c[d]] for a, b, e, d in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)) for a, b, d in ((a, b, e), (a, e, d))], float)
    def test_known_areas(s):
        big = s.block((0, 0, 0), (1, 1, 1)); slab = s.block((.5, .2, .9), (1.5, .4, 1)); s.assertAlmostEqual(M.same_plane(big, slab), 1000, delta=30); s.assertAlmostEqual(M.same_plane(slab, big), 1000, delta=30)
        s.assertEqual(M.same_plane(big, slab + [0, 0, .001]), 0); s.assertEqual(M.same_plane(big, slab + [0, 0, .1]), 0)          # a millimetre higher; lying on top
        s.assertEqual(M.same_plane(big, slab, [s.block((-1, -1, 1.002), (3, 3, 1.1))]), 0)          # hidden under a third piece
        s.assertAlmostEqual(M.same_plane(big, s.block((.4, .4, .9), (.45, .45, 1))), 25, delta=3)          # small on large
    def test_long_board_a_little_out_of_true(s):
        """Four metres long, 2 mm too low at one end and 2 mm too high at the other: only the middle 0.8 m is within 0.4 mm."""
        a = s.block((0, 0, 0), (4, .1, 1)); b = s.block((0, 0, .5), (4, .1, 1)); b[..., 2] += (b[..., 0] - 2) * .001; P, N, area = M.shared(a, b); up = N[:, 2] > .9; s.assertAlmostEqual(area[up].sum() * 1e4, 800, delta=60); s.assertGreater(P[up, 0].min(), 1.55); s.assertLess(P[up, 0].max(), 2.45)
    def test_what_does_not_count(s):
        joint = dict(kind="wall_side", at=[2, 0, 0], to=[2, 0, 3], dir=[1, 0, 0]); P = np.array([[1.9, .1, 0], [1.9, .1, 3], [1.9, .1, 1.5], [1.9, 0, 1.5], [1.999, 0, 1.5]]); N = np.array([[0, 0, -1], [0, 0, 1], [0, 0, 1], [0, -1, 0], [0, -1, 0]], float); s.assertEqual(list(M.never_seen("wall_side", "post_side", joint)(P, N)), [True, True, False, False, True])
        joint = dict(kind="wall_foot", at=[0, 0, 0], to=[2, 0, 0], dir=[0, 0, -1]); P = np.array([[0, .1, .5], [2, .1, .5], [1, 0, .5], [1, 0, -.1]]); N = np.array([[-1, 0, 0], [1, 0, 0], [0, -1, 0], [0, -1, 0]], float); s.assertEqual(list(M.never_seen("wall_foot", "floor_seat", joint)(P, N)), [True, True, False, False])


class Hulls(unittest.TestCase):
    """Collision, as measured on the UCX hulls of the FBX files (kit_pieces.json; Meshes compares that list with the files)."""
    def test_hulls_match_the_manifest(s):
        for e in PIECES: s.assertGreater(e["hulls"]["count"], 0); s.assertEqual(e["hulls"]["count"], e["hulls"]["in_manifest"], e["piece"])
    def test_hulls_carry_every_walking_surface(s):
        """Within a step (0.17 m) on stairs, 60 mm on hatches and mast deck, else 20 mm. BoatSkids carries boats: its hull lies over the open skids."""
        for e in PIECES:
            if "walk" not in e or "BoatSkids" in e["piece"]: continue
            w = e["walk"]; lim = 170 if e["family"] == "stair" else 60 if e["piece"][5:] in ("FloorPanel_Hatch_1m", "LookoutDeck_Mast_1m") else 20; s.assertGreaterEqual(w["covered"], .99, e["piece"]); s.assertLessEqual(max(w["hull_above_mm"], w["hull_below_mm"]), lim, e["piece"])
    def test_doors_and_gates_are_free(s):
        for e in PIECES:
            if "opening" not in e: continue
            o = e["opening"]; x0, x1, h = o["nominal"]; s.assertGreaterEqual(o["hulls"]["width_m"], x1 - x0 - .02, e["piece"]); s.assertGreaterEqual(o["hulls"]["height_m"], h - .02, e["piece"]); s.assertLess(o["hulls"]["blocked"], .001, e["piece"]); s.assertLess(o["mesh"]["blocked"], .03, e["piece"])
        s.assertEqual({e["piece"][5:] for e in PIECES if "opening" in e}, set(K.OPENINGS))
    def test_stairs_and_ramps_end_at_the_right_height(s):
        """The joint is exact; the hull ends within 5 mm of it, the visible step within 13 mm (BoatSkids 22 mm: timber skids, not a walkway)."""
        n = 0
        for e in PIECES:
            if "climb" not in e: continue
            c = e["climb"]; n += 1; s.assertIn(c["rise_m"], (.5, 1., 1.5, 3.)); s.assertLessEqual(abs(c["hull_top_off_mm"]), 5, e["piece"]); s.assertLessEqual(abs(c["top_off_mm"]), 23 if "BoatSkids" in e["piece"] else 13, e["piece"])
        s.assertEqual(n, 13)


if __name__ == "__main__": unittest.main()
