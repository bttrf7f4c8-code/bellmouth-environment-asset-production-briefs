"""Orra Batch_019 - Modular town architecture, narrow (V2) and wide (V3) versions of ORRA-0001 to 0020. Original procedural work; run with the bpy module (pip install bpy).
python generator.py [--out DIR] [--only 501,1007] [--skip-textures] [--previews] [--closeups] [--samples N] [--threads N]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import wall_modules as M
from town_parts import *
import orra_core as core

CAT = "Modular town architecture"
def shell(seed, spec="", notes="", view=None, module=None, pivot=None, connections=(), flat=None):
    ctx, info = build(os.path.join(HERE, "specs", spec + ".json")); g = info["spec"]["ground"]; d = as_result(ctx, info, module=module, connections=list(connections) + door_points(info, info["enterable"]), notes=("Enterable. " if info["enterable"] else "Closed shell, NOT enterable. ") + notes, view=dict(dict(az=-60, ground_z=min(g.values())), **(view or {})))
    if pivot: d["pivot"] = pivot
    if flat: close_ends(d["buf"], [((0, 0, 3.), np.array([0, 0, 1.]))], .02, lambda c: c[0] < .02 or c[0] > flat - .02)
    return heavy(d)
def win(x0, x1, z0, z1, **k): return dict(type="window", x0=x0, x1=x1, z0=z0, z1=z1, **k)
def corner_small(seed):
    K = dict(leaves=1, shut=False, no_jambs=True); W = dict(S=([win(.24, .68, 1.05, 2.15, **K)], [win(.22, .70, 3.95, 5.25, **K)]), C=([dict(type="door", x0=.14, x1=1.274, z0=0., z1=2.55, arch=.24, no_jambs=True, ring=.15)], [win(.34, 1.074, 3.95, 5.25, shut=False, arch=.18, no_jambs=True)]), E=([], [win(.30, .78, 3.95, 5.25, **K)]))
    return chamfered_corner(seed, ((0, 0), (1., 0), (2., 1.), (2., 2.)), W, (("rubble", None), ("plaster", W_OCHRE)), None, P_BLUE, 2.86, ((.24, .125), (.16, .125)), notes="Two-storey corner on a 2 x 2 m footprint, the cut corner is 1.41 m wide. The corner door stands open (1.0 m clear).")
def corner_large(seed):
    W = dict(S=([dict(type="shopfront", x0=.55, x1=3.25, z0=.55, z1=2.36)], [win(.55, 1.55, 3.85, 5.25), win(2.35, 3.35, 3.85, 5.25)]), C=([dict(type="double_door", x0=.46, x1=2.368, z0=0., z1=2.76, arch=.46)], [dict(type="door", x0=.86, x1=1.968, z0=3.02, z1=5.35, open=False, threshold=True)]), E=([dict(type="shopfront", x0=.75, x1=3.45, z0=.55, z1=2.36)], [win(.65, 1.65, 3.85, 5.25), win(2.45, 3.45, 3.85, 5.25)]))
    return chamfered_corner(seed, ((0, 0), (4., 0), (6., 2.), (6., 6.)), W, (("rubble", None), ("frame", PLASTER)), (.10, 2.728, 3.0, 1.05), P_RED, 2.80, notes="Two-storey corner on a 6 x 6 m footprint, the cut corner is 2.83 m wide, with shop windows on both streets and a balcony over the doors. Timber-framed upper floor. The double doors stand open, the balcony door is closed.")

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = Batch("Batch_019", CAT + ", narrow and wide", __file__)
def close_view(fn):
    """Close-up picture at eye level: beside the first street door of a building, or on the face of a wall module."""
    def f(seed, **kw):
        d = fn(seed, **kw); V = d["buf"].arrays()[0]; lo, hi = V.min(0), V.max(0); s = hi - lo; P = [p for _, p, n in d.get("connections", ()) if n[1] == -1 and abs(p[2]) < 1.6] if s.max() > 4 else []
        d.setdefault("close", dict(at=(P[0][0] + .5, P[0][1], P[0][2] + 1.45), az=-62, pitch=5, dist=4.6) if P else dict(at=(lo[0] + s[0] * .5, lo[1] + .2 * (s[1] < 1.2), min(1.35, hi[2] * .55)), az=-60, pitch=9, dist=min(4.6, 1.1 + .55 * s[0]))); return d
    return f
def add(n, name, desc, fn, **kw): B.add(n, name, desc, CAT, close_view(fn), priority="P1_Map_Core" if n < 1000 else "P2_Map_Variation", **kw)
party = lambda w: dict(module=(w, 0., 3.), connections=[("party_left", (0, 0, 0), (-1, 0, 0)), ("party_right", (w, 0, 0), (1, 0, 0)), ("storey_above", (0, 0, 3), (0, 0, 1))], flat=w)
R1, R2, R3, R4, R5, R6 = "Rough limestone wall panel", "Whitewashed lime-plaster wall panel", "Weathered timber-frame wall panel", "Dark fired-brick foundation wall", "Curved corner masonry module", "Chamfered street corner facade"
add(501, "LimestoneWallSlit", R1, M.limestone_slit)
add(502, "PlasterWallNiche", R2, M.plaster_niche)
add(503, "TimberFrameClose", R3, M.frame_close)
add(504, "BrickFoundationCellar", R4, M.foundation_cellar)
add(504, "BrickFoundationCellar_Curve1m", R4, M.foundation_curve, role="companion", R0=1.)
add(504, "BrickFoundationCellar_Curve2m", R4, M.foundation_curve, role="companion", R0=2.)
add(505, "CurvedCornerCorbelled", R5, M.round_corner, R0=1., wins=(), corbel=.66, hs=(.40, .62), notes="Tight quarter-round corner, outer radius 1.0 m, blind. The top 0.66 m steps out in three courses to a square corner, so a square upper floor (0006, 0506, or two panels meeting) stands on it. Ground floor only. Joins 0501, 0001 and 1001 at both ends; the outgoing wall is turned +90 degrees (Blender) and placed at (1, 1).")
add(506, "ChamferedCornerSmall", R6, corner_small)
add(507, "Rowhouse3m", "Ground-floor narrow rowhouse shell", shell, spec="rowhouse_3m", notes="Ground floor only: one storey of a terrace, 3 x 9.5 m, front room, back room and an open stair. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 3 m. Do not stack a second copy. No roof of its own.", **party(3.))
add(508, "FishermansHouseGable", "Two-storey fisherman's house shell", shell, spec="fishermans_gable", notes="Gable to the street, 4 m wide, boarded. Steep inner stair, net loft behind with its own double doors, hoist beam in the gable. Attic closed.")
add(509, "MerchantHouseNarrow", "Three-storey merchant house shell", shell, spec="merchant_narrow", notes="5 m plot. The two timber-framed floors stand 0.45 m out over the shop front. West side is a blind party wall. Stair through all three levels, attic closed.")
add(510, "HillsideHouseSplit", "Terraced hillside cottage shell", shell, spec="hillside_split", notes="For a steep slope: ground 0.55 m below the lower floor at the front and 2.55 m above it at the back, so the lower door opens to the front and the upper door to the uphill side. Attic closed.", view=dict(slope=(0., -.55, 6., 2.55)))
add(511, "ChapelOratory", "Small stone chapel exterior", shell, spec="chapel_oratory", notes="4 m wide nave with open trusses behind a gabled porch, no furniture. The half-sun emblem is an original motif and stands for no real faith.")
add(512, "CouncilHouseNarrow", "Council hall exterior module", shell, spec="council_narrow", notes="8 m front, three storeys, bell stage on the roof. Only the arcade on the street side can be walked through (2 m deep). Windows have dark backing right behind the glass.")
add(513, "WarehouseTall", "Harbor warehouse shell", shell, spec="warehouse_tall", notes="6 m front, three floors and a hoist gable. West side is a blind party wall. Hatches and hoist are fixed.")
add(514, "GranarySmall", "Sloped-roof granary shell", shell, spec="granary_small", notes="One room on six staddle stones, 0.85 m above ground, steep shingled hip. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.")
add(515, "PierCabin", "Raised pier dwelling shell", shell, spec="pier_cabin", notes="4 m wide, gable to the water. Floor 2.7 m above the sea bed (piles go to z = -3.4; water line painted at z = -1.7). Deck in front and along the west side, timber flight down.")
add(516, "ApartmentsNarrow", "Courtyard apartment wing", shell, spec="apartments_narrow", notes="8 m front, four floors, one stair, three short galleries on the yard side (+Y). West side is a blind party wall. Attic closed.", view=dict(az=-58))
add(517, "ArcadeBayColumns", "Covered passage arcade bay", arcade_bay, L=2., pw=.30, crown=2.90, rise=.68, nk=2, bench=False, column=True, module_note="Walk-through. Repeats every 2 m along +X on round columns; each bay ends in the middle of a column; close both ends of a row with the end pier (_EndPier), a wall or a gateway. Passage 2.2 m wide and 3.2 m to the beams; arches 1.4 m wide, 2.9 m at the crown. Same depth and height as 0017, so both rhythms can be mixed.")
add(517, "ArcadeBayColumns_EndPier", "Covered passage arcade bay", end_pier, sp=2.90 - .68, role="companion", note="Closes a row of 0517 at either end. 0.60 m wide, same face, kerb, band and coping.")
add(518, "FootGateway", "Masonry archway module", archway, L=2., D=.6, xa=.45, zs=1.95, zc=2.95, guards=False, note="Walk-through for people on foot. Free-standing or between two garden walls. Clear opening 1.1 m wide, 2.5 m at the crown; four iron pintles are ready for a gate (no gate included). Finished on all four sides.")
add(519, "StairTowerStraight", "Exterior stair tower module", shell, spec="stair_tower_straight", module=(2.5, 7., 3.), pivot="front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level", notes="Stair wing 2.5 m wide with one straight flight. The west side is a party side with one opening at z = 3.0: it needs a matching opening in the building beside it.")
add(520, "MarketHallNarrow", "Public market hall shell", market_hall, W=8., D=16., na0=2.5, nb=5, pitch=42, pu=(1.02,), cover="slate", note="Open on all four sides, walk-through. 8 m front: nave 3.0 m clear between the inner posts, aisles about 1.7 m. Steep slate roof with a louvred lantern (a real opening). No stalls included.")
add(1001, "LimestoneWallWide", R1, M.limestone_wide)
add(1002, "PlasterWallBays", R2, M.plaster_wide)
add(1003, "TimberFrameBand", R3, M.frame_wide)
add(1004, "BrickFoundationArches", R4, M.foundation_arches)
add(1004, "BrickFoundationArches_Curve4m", R4, M.foundation_curve, role="companion", R0=4.)
add(1005, "CurvedCornerBow", R5, M.round_corner, R0=4., wins=((.20, 1.10), (.50, 1.10), (.80, 1.10)), guard=False, notes="Wide quarter-round corner, outer radius 4.0 m, inner radius 3.7 m, three windows under flat arches that do not open. Joins 0001 to 0003, 0501 and 1001 at both ends; the outgoing wall is turned +90 degrees (Blender) and placed at (4, 4). Stacks every 3 m.")
add(1006, "ChamferedCornerLarge", R6, corner_large)
add(1007, "RowhouseCartPassage", "Ground-floor narrow rowhouse shell", shell, spec="rowhouse_double", notes="Ground floor only: 7 x 8 m, a cart passage straight through to the yard beside two rooms, open stair. The top at z = 3.0 is a board floor. Side walls are blind party walls: rows repeat every 7 m. Do not stack a second copy. No roof of its own.", **party(7.))
add(1008, "FishermansHouseBoatshed", "Two-storey fisherman's house shell", shell, spec="fishermans_wide", notes="Two floors with a smokehouse on the left and a boat shed on the right that is open to both ends (doors 2.5 m wide). Attic closed.")
add(1009, "MerchantHouseArcade", "Three-storey merchant house shell", shell, spec="merchant_wide", notes="13 m front. Arcade 2.2 m deep along the street, two shop windows behind it, balcony over the entrance (its door is closed). Stair through all three levels, attic closed.")
add(1010, "HillsideHouseWide", "Terraced hillside cottage shell", shell, spec="hillside_wide", notes="13 m front on a gentle slope: ground 1.15 m below the floor at the front and 0.75 m above it at the back. Two rooms, a lower wing with its own door, two terraces in front. Attic closed.", view=dict(slope=(0., -1.15, 5., .75)))
add(1011, "ChapelTransept", "Small stone chapel exterior", shell, spec="chapel_transept", notes="Nave with open trusses and a side room behind an arch on both sides, 12 m wide in all, no furniture. The half-sun emblem is an original motif and stands for no real faith.")
add(1012, "CouncilHallPavilions", "Council hall exterior module", shell, spec="council_wide", notes="20 m front: hall with copper hip roof and bell stage between two lower pavilions. Only the arcade can be walked through (2.4 m deep, its ends are closed by the pavilions). Windows have dark backing right behind the glass.")
add(1013, "WarehouseTwinGable", "Harbor warehouse shell", shell, spec="warehouse_twin", notes="Two 8 m halls under two gables, joined by an arch below and an opening above. Timber posts, one stair, double doors front and back in both. Hatches and hoists are fixed.")
add(1014, "GranaryLong", "Sloped-roof granary shell", shell, spec="granary_long", notes="Two rooms on fifteen staddle stones, 0.95 m above ground, with a loading hatch and hoist in the east gable. The steps stop 0.38 m short of the wall on purpose (keeps rats out): check that the character step-over works, or close the gap with a plank.")
add(1015, "PierHouseDouble", "Raised pier dwelling shell", shell, spec="pier_double", notes="Two rooms with a door each and a lower kitchen, 11 m wide in all. Floor 2.7 m above the sea bed (piles go to z = -3.4; water line painted at z = -1.7). One deck along the front, timber flight down.")
add(1016, "ApartmentsCorner", "Courtyard apartment wing", shell, spec="apartments_wide", notes="18 m front with a lower wing that closes one side of the yard. Three floors, two rows of galleries on the yard side (+Y), partitions, inner stair. Attics closed.", view=dict(az=-58))
add(1017, "ArcadeBayWide", "Covered passage arcade bay", arcade_bay, L=6., pw=.50, crown=3.15, rise=1.05, nk=6, module_note="Walk-through. Repeats every 6 m along +X; each bay ends in the middle of a pier, so the first and last pier of a row need a wall or a gateway against them. Passage 2.2 m wide and 3.2 m to the beams; a flat arch 5.0 m wide, 3.15 m at the crown. Same depth and height as 0017 and 0517.")
add(1018, "GatehouseArch", "Masonry archway module", archway, L=6., D=2.4, xa=1.1, zs=2.1, zc=4.75, cap="roof", note="Walk-through and wide enough for a cart. A vaulted passage 2.4 m long under its own tiled roof. Clear opening 3.8 m wide, 2.1 m to the springing, 4.0 m at the crown; pintles for a gate (no gate included). Finished on all four sides.")
add(1019, "StairTowerLookout", "Exterior stair tower module", shell, spec="stair_tower_wide", module=(5., 5., 3.2), pivot="front corner on the building line: the blind west side x = 0 stands against a building, front face y = 0 faces -Y, z = 0 = entrance level", notes="Stone stair 1.6 m wide round a solid newel, two full turns, lookout room on top. The west side is a party side: two openings at z = 3.2 and z = 6.4 need matching openings in the building beside it.")
add(1020, "MarketHallWide", "Public market hall shell", market_hall, W=18., D=12., na0=6.4, nb=4, pitch=27, pu=(2.0, 4.0), note="Open on all four sides, walk-through. 18 m front: nave 5.0 m clear between the inner posts, aisles about 5.5 m. Low tiled roof with a louvred lantern (a real opening). No stalls included.")
REAR = {505: -160, 506: 130, 507: 118, 508: 140, 509: 130, 510: 140, 511: 130, 512: 130, 513: 60, 514: 130, 515: 130, 516: 60, 517: 60, 519: 150, 1005: -160, 1006: 130, 1007: 118, 1008: 130, 1009: 130, 1010: 140, 1011: 130, 1012: 130, 1013: 130, 1014: 130, 1015: 130, 1016: 125, 1017: 60, 1019: 150}
def assembly(parts, path, **view):
    """Places copies by their connection points and renders them, to show that the ends meet."""
    objs, me = [], {}
    for n, pos, turn in parts:
        if n not in me: it = next(i for i in B.items if i["num"] == n or isinstance(n, str) and i["desc"].endswith(n)); d = it["fn"](key_seed(f"ORRA-{it['num']:04d}", it["desc"]), **it["kw"]); me[n] = to_mesh(f"AS_{n}", d["buf"], HERE + "/textures", d.get("clips", ()), d.get("sharp", 52.))
        o = bpy.data.objects.new(f"AS_{n}", me[n]); o.location = pos; o.rotation_euler = (0, 0, math.radians(turn)); bpy.context.scene.collection.objects.link(o); objs.append(o)
    arch_preview(objs, path, **view); [bpy.data.objects.remove(o) for o in objs]
NARROW_ROW = [(504, (0, 0, 0), 0), (501, (0, 0, 0), 0), (504, (2, 0, 0), 0), (502, (2, 0, 0), 0), (503, (0, 0, 3), 0), (503, (2, 0, 3), 0), (505, (4, 0, 0), 0), ("Curve1m", (4, 0, 0), 0), (504, (5, 1, 0), 90), (501, (5, 1, 0), 90)]
WIDE_ROW = [(1004, (0, 0, 0), 0), (1001, (0, 0, 0), 0), (1003, (0, 0, 3), 0), (1005, (8, 0, 0), 0), ("Curve4m", (8, 0, 0), 0), (1005, (8, 0, 3), 0), (1004, (12, 4, 0), 90), (1002, (12, 4, 0), 90), (1003, (12, 4, 3), 90)]

def main(): return B.run()
if __name__ == "__main__":
    core.setup_render.__defaults__ = (960, 600, 40, 2); views = {}; fp = core.frame_preview
    def keep(objs, path, **k): views[objs[0].name] = k; fp(objs, path, **k)
    core.frame_preview = keep; objs = main()
    if B.a.previews:
        for it in B.items:
            if it["num"] in REAR and it.get("name") in objs: arch_preview([objs[it["name"]]], f"{B.out}/previews/{it['name']}_rear.png", **{**views[it["name"]], "az": REAR[it["num"]], "exposure": .75})
        if not B.a.only: assembly(NARROW_ROW, f"{B.out}/previews/_assembly_narrow.png", az=-48, ground_z=-.4); assembly(WIDE_ROW, f"{B.out}/previews/_assembly_wide.png", az=-48, ground_z=-.5)
