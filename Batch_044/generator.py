"""Orra Batch_044 - Modular town architecture: quayside (V4), hillside (V5) and repaired (V6) versions of ORRA-0001 to 0020. Original procedural work; run with the bpy module (pip install bpy).
python generator.py [--out DIR] [--only 1501,2007] [--skip-textures] [--previews] [--closeups] [--samples N] [--threads N]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wall_sites as Q, wall_hill as H, wall_repair as R
from town_parts import *
import orra_core as core
from orra_settle import settle

CAT = "Modular town architecture"
def shell(seed, spec="", notes="", view=None, module=None, pivot=None, connections=(), flat=None):
    ctx, info = build(os.path.join(HERE, "specs", spec + ".json")); g = info["spec"]["ground"]; d = as_result(ctx, info, module=module, connections=list(connections) + door_points(info, info["enterable"]) + [(n, p, v) for n, p, v in info.get("conn", ())], notes=("Enterable. " if info["enterable"] else "Closed shell, NOT enterable. ") + notes, view=dict(dict(az=-60, ground_z=min(g["front"], g["back"])), **(view or {})))
    if pivot: d["pivot"] = pivot
    if flat: close_ends(d["buf"], [((0, 0, 3.), np.array([0, 0, 1.]))], .02, lambda c: c[0] < .02 or c[0] > flat - .02)
    return heavy(d)

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_044", CAT + ", quayside, hillside and repaired", __file__)
SETTLED = ("ApartmentsHill_Lower", "ApartmentsHill_Middle", "ApartmentsHill_Upper", "StairTowerHill", "StairTowerRepaired")          # stones and beams that ended in one plane stand 2 mm apart
def close_view(fn, name=""):
    """Close-up picture at eye level: beside the first street door of a building, or on the face of a wall module."""
    def f(seed, **kw):
        extra = {k: kw.pop(k) for k in ("slope", "cross", "exposure") if k in kw}; d = fn(seed, **kw); d["buf"] = settle(d["buf"], step=.002, rounds=8) if name in SETTLED else d["buf"]; d["view"] = {**(d.get("view") or {}), **extra}; V = d["buf"].arrays()[0]; lo, hi = V.min(0), V.max(0); s = hi - lo; P = [p for k, p, n in d.get("connections", ()) if n[1] == -1 and "floor" in k and abs(p[2]) < 1.6] if s.max() > 4 else []
        d.setdefault("close", dict(at=(P[0][0] + .5, P[0][1], P[0][2] + 1.45), az=-62, pitch=5, dist=5.2) if P else dict(at=(lo[0] + s[0] * .5, lo[1] + .2 * (s[1] < 1.2), min(1.35, hi[2] * .55)), az=-60, pitch=9, dist=min(4.8, 1.3 + .55 * s[0]))); return d
    return f
def add(n, name, desc, fn, **kw): B.add(n, name, desc, CAT, close_view(fn, name), priority="P2_Map_Variation", **kw)
party = lambda w: dict(module=(w, 0., 3.), connections=[("party_left", (0, 0, 0), (-1, 0, 0)), ("party_right", (w, 0, 0), (1, 0, 0)), ("storey_above", (0, 0, 3), (0, 0, 1))], flat=w)
TOWER = "front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level"
N1, N2, N3, N4, N5, N6 = "Rough limestone wall panel", "Whitewashed lime-plaster wall panel", "Weathered timber-frame wall panel", "Dark fired-brick foundation wall", "Curved corner masonry module", "Chamfered street corner facade"
N7, N8, N9, N10 = "Ground-floor narrow rowhouse shell", "Two-storey fisherman's house shell", "Three-storey merchant house shell", "Terraced hillside cottage shell"
N11, N12, N13, N14, N15 = "Small stone chapel exterior", "Council hall exterior module", "Harbor warehouse shell", "Sloped-roof granary shell", "Raised pier dwelling shell"
N16, N17, N18, N19, N20 = "Courtyard apartment wing", "Covered passage arcade bay", "Masonry archway module", "Exterior stair tower module", "Public market hall shell"
SUN = "The half-sun emblem is an original motif and stands for no real faith."
# ---------------------------------------------------------------- V4: quayside, raised damp-resistant plinth and sheltered entry
add(1501, "LimestoneWallQuay", N1, Q.limestone_quay)
add(1502, "PlasterWallQuay", N2, Q.plaster_quay)
add(1503, "TimberFrameQuay", N3, Q.frame_quay)
add(1504, "BrickFoundationQuay", N4, Q.foundation_quay)
add(1505, "CurvedCornerQuay", N5, Q.corner_quay)
add(1506, "ChamferedCornerQuay", N6, Q.chamfer_quay)
add(1507, "RowhouseQuay", N7, shell, spec="rowhouse_quay", notes="Ground floor only: one storey of a terrace, 4.5 x 8 m, floor 0.90 m above the quay on a dressed base with a slate damp course. Steps and a boarded porch at the street door, iron channels and flood boards beside it. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 4.5 m. Do not stack a second copy. No roof of its own.", **party(4.5))
add(1508, "FishermansHouseQuay", N8, shell, spec="fishermans_quay", notes="Raised 1.05 m above the quay with a stone dock along the front, a gallery upstairs that shelters the entry and a net store with its own double doors in the lean-to. Attic closed.")
add(1509, "MerchantHouseQuay", N9, shell, spec="merchant_quay", notes="Floor 1.20 m above the quay; gabled porch in front of the double doors, loading dock and hoist on the east side, lookout turret on the hip roof (not reachable). Stair through all three levels, attic closed.")
add(1510, "HillsideCottageQuay", N10, shell, spec="cottage_quay", notes="Low cottage on a footing that steps out at its foot, floor 1.25 m above the shore path. Boarded porch, scullery in a lean-to. Attic closed.")
add(1511, "ChapelQuay", N11, shell, spec="chapel_quay", notes="Nave with open trusses behind a porch entered from the side, so spray never meets the inner doors; the floor lies 1.05 m above the quay. No furniture. " + SUN)
add(1512, "CouncilHallQuay", N12, shell, spec="council_quay", notes="14 m front on a dock 1.35 m high with stairs and rails. Only the arcade can be walked through. Windows have dark backing right behind the glass.")
add(1513, "WarehouseQuay", N13, shell, spec="warehouse_quay", notes="Loading dock 1.10 m high along the whole front under a long canopy, so goods move level from door to cart; timber fenders and mooring rings below. Two halls doors in front, one at the back, tally office in the lean-to. Hoist is fixed.")
add(1514, "GranaryQuay", N14, shell, spec="granary_quay", notes="One room on staddle stones, floor 1.35 m above the quay, boarded porch with a timber stair. Hipped shingle roof.")
add(1515, "PierDwellingQuay", N15, shell, spec="pier_quay", notes="Stands with its front on piles in the water and its back at a quay wall: ground z = -3.0 in front, -0.75 behind. Entered from the quay through a sheltered porch, deck on the water side. Water line painted at the usual harbour height.")
add(1516, "ApartmentsQuay", N16, shell, spec="apartments_quay", notes="13 m front, three floors, two boarded porches 0.95 m above the quay, galleries on the yard side (+Y). Attic closed.", view=dict(az=-58))
add(1517, "ArcadeBayQuay", N17, Q.arcade_quay)
add(1518, "WaterGateQuay", N18, Q.gateway_quay)
add(1519, "StairTowerQuay", N19, shell, spec="stair_tower_quay", module=(3.7, 3.7, 3.), pivot=TOWER, notes="Entrance floor 0.90 m above the quay behind a boarded porch. Winding stair through three levels; the west side has openings at z = 3.0 and z = 6.0 that need matching openings in the building beside it.")
add(1520, "MarketHallQuay", N20, Q.market_quay)
# ---------------------------------------------------------------- V5: hillside, stepped base and retaining connection
add(2001, "LimestoneWallHill", N1, H.limestone_hill, slope=[[-1., -.12], [.4, -.12]], cross=[0, 4., -1.38])
add(2002, "PlasterWallHill", N2, H.plaster_hill)
add(2003, "TimberFrameHill", N3, H.frame_hill, slope=[[-1., -.15], [.4, -.15]], cross=[1.4, 4., 1.10])
add(2004, "BrickFoundationHill", N4, H.foundation_hill, slope=[[-1., -.50], [.4, -.50]], cross=[.1, 3.1, -1.72])
add(2005, "CurvedCornerHill", N5, H.corner_hill)
add(2006, "ChamferedCornerHill", N6, H.chamfer_hill)
hill = lambda s, az=-60, **k: dict(az=az, slope=s, **k)
add(2007, "RowhouseHill", N7, shell, spec="rowhouse_hill", notes="Ground floor only: 4 x 8 m on a rising plot, street 1.05 m below the floor, yard level with it. Steps with a stepped base in front; the garden wall behind the yard holds the hill and has a connection point. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 4 m. Do not stack a second copy. No roof of its own.", view=hill([[0, -1.05], [8, -.15], [9.6, -.15], [9.7, 1.95]]), **party(4.))
add(2008, "FishermansHouseHill", N8, shell, spec="fishermans_hill", notes="Built against the slope: the boat and net store opens to the lower street, the living floor opens at the back to the upper ground at z = 2.75. Retaining walls on both sides hold the bank; their ends are connection points. Hoist and gallery in front. Attic closed.", view=hill([[4.7, -.15], [4.9, 2.75]]))
add(2009, "MerchantHouseHill", N9, shell, spec="merchant_hill", notes="Shop at the lower street, warehouse doors on the first floor at the back at z = 2.95. A street stair climbs along the east side between retaining walls; their ends are connection points. Stair inside through all three levels, attic closed.", view=hill([[5.7, -.15], [5.9, 2.95]]))
add(2010, "HillsideCottageCross", N10, shell, spec="cottage_hill", notes="Stands across the slope: the ground falls by 1.35 m along the 11.4 m front. The room at the low end has a lower ceiling line and a base of stepped footing courses; the terrace wall in front has a connection point. Attic closed.", view=hill([[-2., -1.45], [-1.8, -.45], [5, -.35]], cross=[0, 11.4, -1.35]))
add(2011, "ChapelHill", N11, shell, spec="chapel_hill", notes="Nave with open trusses and a side aisle; the ground rises from z = -1.95 at the front to 0.15 at the back. A terrace with a long flight leads to the doors. No furniture. " + SUN, view=hill([[0, -1.95], [8.6, .15]]))
add(2012, "CouncilHallHill", N12, shell, spec="council_hill", notes="13 m front with a stair wing. Lower street at z = -0.15, upper square behind at z = 3.55 with its own doors on the first floor (closed). Only the arcade can be walked through. Windows have dark backing right behind the glass. Two retaining walls with connection points.", view=hill([[7.1, -.15], [7.3, 3.55]]))
add(2013, "WarehouseHill", N13, shell, spec="warehouse_hill", notes="Two arched cart doors at the lower street, a loading door on the first floor at the back, level with the upper lane at z = 3.45. Iron columns, inner stair, buttresses and two retaining walls with connection points. Hoists are fixed.", view=hill([[8.5, -.15], [8.7, 3.45]]))
add(2014, "GranaryHill", N14, shell, spec="granary_hill", notes="One room on staddle stones of different heights: ground z = -2.35 in front, -0.55 at the back, where a short gangway on a stone abutment leads to the door. Hoist in the front gable.", view=hill([[0, -2.35], [7.2, -.55]]))
add(2015, "PierDwellingHill", N15, shell, spec="pier_hill", notes="Front half on piles above a steep shore, back half on a stone base: ground z = -3.3 in front, -0.45 behind. Entered from the side through a boarded porch; deck on the water side. One retaining wall with a connection point.", view=hill([[0, -3.3], [5.6, -.45]]))
STEP = "All three pieces stand side by side on a street that rises 0.95 m per house: place the middle piece at x + 5.4 m, z + 0.95 m and the upper piece at x + 10.8 m, z + 1.90 m from the lower one; middle pieces can be repeated. Shared side walls are blind party walls. Attic closed."
sl = dict(slope=[[0, -1.15], [6.4, -1.]], cross=[0, 5.4, .95])
def terrace(k): return dict(module=(5.4, 0., .95), connections=[c for c, on in ((("terrace_down", (0, 0, 0), (-1, 0, 0)), k != "a"), (("terrace_up", (5.4, 0, .95), (1, 0, 0)), k != "c")) if on])
add(2016, "ApartmentsHill_Lower", N16, shell, spec="apartments_hill_a", notes="Lower end piece of a stepped apartment wing, three floors and a gable to the low side. " + STEP, view=dict(az=-60, **sl), **terrace("a"))
add(2016, "ApartmentsHill_Middle", N16, shell, role="companion", spec="apartments_hill_b", notes="Middle piece of the stepped apartment wing, three floors, party walls on both sides. " + STEP, view=dict(az=-60, **sl), **terrace("b"))
add(2016, "ApartmentsHill_Upper", N16, shell, role="companion", spec="apartments_hill_c", notes="Upper end piece of the stepped apartment wing, two floors. " + STEP, view=dict(az=-60, **sl), **terrace("c"))
add(2017, "ArcadeBayHill", N17, H.arcade_hill, slope=[[-1., -.15], [2.9, -.15]], cross=[.2, 4., .64])
add(2018, "StairArchHill", N18, H.archway_hill, slope=[[.40, 0.], [.62, .94]])
add(2019, "StairTowerHill", N19, shell, spec="stair_tower_hill", module=(3.6, 3.6, 3.1), pivot=TOWER, notes="Links two street levels: entrance arch at the lower street, second doorway at z = 3.875 to the upper ground (z = 3.72) at the back, winding stair that climbs clockwise through three levels. The west side has openings at z = 3.1 and z = 6.2 that need matching openings in the building beside it. Retaining wall with a connection point.", view=hill([[3.1, -.15], [3.3, 3.72]]))
add(2020, "MarketHallHill", N20, H.market_hill, slope=[[0, -1.6], [14., -.15]])
# ---------------------------------------------------------------- V6: repaired legacy, visible patches, changed timber and stonework
add(2501, "LimestoneWallRepaired", N1, R.limestone_repaired)
add(2502, "PlasterWallRepaired", N2, R.plaster_repaired)
add(2503, "TimberFrameRepaired", N3, R.frame_repaired)
add(2504, "BrickFoundationRepaired", N4, R.foundation_repaired)
add(2505, "CurvedCornerRepaired", N5, R.corner_repaired)
add(2506, "ChamferedCornerRepaired", N6, R.chamfer_repaired)
add(2507, "RowhouseRepaired", N7, shell, spec="rowhouse_repaired", notes="Ground floor only: 4 x 8 m. The old shop front was closed and turned into a window under the old beam; brick shows where plaster fell. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 4 m. Do not stack a second copy. No roof of its own.", **party(4.))
add(2508, "FishermansHouseRepaired", N8, shell, spec="fishermans_repaired", notes="Fresh boards among the old ones, copper sheets over broken slates, a brick wash-house added at the side, raking shores against the west gable. Attic closed.")
add(2509, "MerchantHouseRepaired", N9, shell, spec="merchant_repaired", notes="Several windows and a cart arch are walled up, one shop window is left; tie plates, fallen plaster and a shore on the side street. Stair through all three levels, attic closed.", view=dict(az=-50))
add(2510, "HillsideCottageRepaired", N10, shell, spec="cottage_repaired", notes="Old stone half with clay tiles and a rebuilt brick half with slates, tied together by toothed stones; buttresses at the old corner. Ground z = -0.95 in front, 0.35 behind. Attic closed.", view=hill([[0, -.95], [5, .35]]))
add(2511, "ChapelRepaired", N11, shell, spec="chapel_repaired", notes="Gable patched in brick, shores along the west wall, tie plates and copper sheets on the roof. Open trusses, no furniture. " + SUN, view=dict(az=-120))
add(2512, "CouncilHallRepaired", N12, shell, spec="council_repaired", notes="12 m front. Two arcade bays are walled up with small barred lights, one upper window is closed, cracks are stapled, the east wall is shored. The three open bays of the arcade can be walked through. Windows have dark backing right behind the glass.")
add(2513, "WarehouseRepaired", N13, shell, spec="warehouse_repaired", notes="Brick hall with new jamb stones, walled-up openings, a rebuilt strip of brick, many tie plates and two buttresses. Double doors in front and behind, stair, columns. Hoist is fixed.")
add(2514, "GranaryRepaired", N14, shell, spec="granary_repaired", notes="Two broken staddle stones are replaced by brick piers, new boards on three sides, iron straps, one shore. Floor 0.95 m above ground. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.")
add(2515, "PierDwellingRepaired", N15, shell, spec="pier_repaired", notes="Three new piles among the old ones, patched boards, a store added at the side. Floor 2.7 m above the sea bed, deck and timber flight in front.")
add(2516, "ApartmentsRepaired", N16, shell, spec="apartments_repaired", notes="12.4 m front, three floors after many repairs: bare brick and fresh lime, windows walled up or boarded, new tiles in two areas, a shore on the east side. Galleries and doors on the yard side (+Y). Attic closed.", view=dict(az=-50))
add(2517, "ArcadeBayRepaired", N17, R.arcade_repaired)
add(2518, "ArchwayRepaired", N18, R.archway_repaired)
add(2519, "StairTowerRepaired", N19, shell, spec="stair_tower_repaired", module=(3.5, 3.5, 3.), pivot=TOWER, notes="The top storey was rebuilt in brick under a new slate roof; cracks, new stones and iron bands below. Winding stair through three levels; the west side has openings at z = 3.0 and z = 6.0 that need matching openings in the building beside it.")
add(2520, "MarketHallRepaired", N20, R.market_repaired)

SPECIAL = {1505: -160, 1517: 40, 2005: -160, 2505: -160, 2517: 140, 1504: None, 2004: 150, 1501: 150, 2001: 150, 1502: None, 1503: None, 2002: None, 2003: None, 2501: None, 2502: None, 2503: None, 2504: None, 2018: 120, 2511: 50, 2520: 35, 2516: 130}
REAR = {it["num"]: SPECIAL.get(it["num"], 130) for it in B.items if SPECIAL.get(it["num"], 130)}
def assembly(parts, path, **view):
    """Places copies by their connection points and renders them, to show that the ends meet."""
    objs, me = [], {}
    for n, pos, turn in parts:
        if n not in me: it = next(i for i in B.items if i["num"] == n or isinstance(n, str) and i["desc"].endswith(n)); d = it["fn"](key_seed(f"ORRA-{it['num']:04d}", it["desc"]), **it["kw"]); me[n] = to_mesh(f"AS_{n}", d["buf"], HERE + "/textures", d.get("clips", ()), d.get("sharp", 52.))
        o = bpy.data.objects.new(f"AS_{n}", me[n]); o.location = pos; o.rotation_euler = (0, 0, math.radians(turn)); bpy.context.scene.collection.objects.link(o); objs.append(o)
    core.frame_preview(objs, path, **view); [bpy.data.objects.remove(o) for o in objs]
QUAY_ROW = [(1503, (0, 0, 0), 0), (1501, (4, 0, 0), 0), (1505, (8, 0, 0), 0), (1502, (10, 2, 0), 90)]
HILL_ROW = [(2016, (0, 0, 0), 0), ("_Middle", (5.4, 0, .95), 0), ("_Upper", (10.8, 0, 1.9), 0)]
OLD_ROW = [(2504, (0, 0, 0), 0), (2503, (0, 0, 0), 0), (2504, (4, 0, 0), 0), (2501, (4, 0, 0), 0), (2505, (8, 0, 0), 0), (2502, (10, 2, 0), 90), (2503, (0, 0, 3), 0), (2502, (4, 0, 3), 0)]

def main(): return B.run()
if __name__ == "__main__":
    core.setup_render.__defaults__ = (960, 600, 40, 2); views = {}; fp = core.frame_preview
    def keep(objs, path, **k): views[objs[0].name] = k; fp(objs, path, **k)
    core.frame_preview = keep; objs = main()
    if B.a.previews:
        for it in B.items:
            if it["num"] in REAR and it.get("name") in objs: fp([objs[it["name"]]], f"{B.out}/previews/{it['name']}_rear.png", **{**views[it["name"]], "az": REAR[it["num"]], "exposure": .75})
        if not B.a.only: assembly(QUAY_ROW, f"{B.out}/previews/_assembly_quay.png", az=-48, ground_z=-.9); assembly(HILL_ROW, f"{B.out}/previews/_assembly_hill.png", az=-62, ground_z=-1.15, slope=[[0, -1.15], [6.4, -1.]], cross=[0, 16.2, 2.85]); assembly(OLD_ROW, f"{B.out}/previews/_assembly_repaired.png", az=-48, ground_z=-.95)
