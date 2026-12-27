"""The rules of the construction kit ORRA-0221 to 0240 and its versions: grid, kinds of joints, what may join what, and the joints of every piece. Plain Python 3.

Axes as in the manifests: metres, Z up, fronts face -Y, yaw counter-clockwise from above. A joint is a line (or a point) on the grid with a direction that points out of the piece.
Two joints meet when their lines lie on each other, their directions are opposite and their kinds are in JOINS."""
import re

CELL, HALF_CELL, STEP = 2., 1., .5              # plan grid; half cell for 1 m pieces; finest step in plan (yard pieces, stairs)
STOREY, HALF_STOREY, SITE_STEP = 3., 1.5, .5    # heights
WALL = dict(timber=.16, stone=.30, iron=.18)    # wall thickness behind the grid line
FLOOR_THICK, SLOPE = .19, (.8, .6)              # floor body; roof direction: 4 along, 3 up
YAW_STEP = 90
GAP_MM = 2.                                     # widest open slit that is allowed at a tight joint
PLANE_CM2 = 20.                                 # faces of two pieces in one plane that can be seen: from this area on the pair is refused, smaller patches are only written down

KINDS = {
    "wall_side": "upright end of a wall panel", "post_side": "side of a corner post or pier: takes a wall from each of the four sides", "wall_foot": "underside of a wall, gable or post line", "wall_head": "top of a wall",
    "wall_face": "outer face of a wall, at floor level and at storey height: something hangs or leans here", "post_foot": "underside of a post", "post_head": "top of a post",
    "floor_edge": "edge of a floor, seen from the side", "floor_seat": "edge of a floor, seen from above: a wall stands here", "floor_bear": "edge of a floor, seen from below: it lies on the wall head", "floor_foot": "corner of a floor that needs a footing", "footing_top": "top of a footing",
    "gable_ridge": "upright side of a gable half", "gable_mid": "joint between two 1 m gable pieces", "gable_heel": "thin end of a gable at the eave (free end)",
    "roof_side": "side of a roof panel, along the slope", "roof_low": "lower edge of a roof panel", "roof_high": "upper edge of a roof panel", "roof_bear": "lower edge of a roof panel, seen from below: it lies on the wall head",
    "eave_top": "upper edge of an eave piece", "eave_side": "side of an eave piece", "verge_side": "inner side of a verge (roof end)", "verge_eave_side": "inner side of a verge at the eave", "verge_low": "lower end of a verge", "verge_high": "upper end of a verge",
    "ridge_side": "flank of a ridge piece, on the upper edge of a roof panel", "ridge_end": "end of a ridge piece",
    "stair_foot": "first step", "stair_base": "top of the stone block under the upper flight", "stair_top": "last step", "stair_side": "side of a flight", "rail_side": "stair rail, side towards the flight", "rail_end": "end of a stair rail",
    "ramp_top": "upper end of a ramp", "ramp_foot": "lower end of a ramp",
    "hang": "back of a balcony, bridge or store: goes against a wall face", "balcony_side": "open side of a balcony", "balcony_end": "end rail of a balcony", "store_side": "open side of a store", "store_end": "side wall of a store",
    "bridge_end": "outer end of a footbridge", "bridge_seat": "seat of a footbridge on the bank",
    "fence_end": "end of a fence section", "yard_end": "end of a yard wall section", "gate_side": "side of a gate", "bay_side": "side of a work bay", "deck_access": "open side of a lookout deck"}

# kind, kind, tight (measured: no slit wider than GAP_MM), what the joint looks like
JOINS = [
    ("wall_side", "wall_side", True, "upright joint in the wall"), ("wall_side", "post_side", True, "corner, T joint or free end: the post covers the wall ends"), ("wall_side", "gable_ridge", True, "half wall under the inner gable half"),
    ("wall_foot", "floor_seat", True, "wall stands on the floor"), ("wall_foot", "wall_head", True, "wall or gable stands on the wall below"), ("floor_bear", "wall_head", True, "floor lies on the wall plate"),
    ("post_foot", "floor_seat", False, "post stands on the floor"), ("post_foot", "post_head", False, "post stands on the post below"), ("post_foot", "wall_head", False, "post stands on the wall below"), ("floor_foot", "footing_top", False, "floor corner on a footing"),
    ("floor_edge", "floor_edge", True, "floor joint"), ("floor_edge", "ramp_top", False, "ramp meets the floor"), ("floor_edge", "stair_top", False, "stair arrives at the floor"), ("floor_edge", "stair_foot", False, "stair leaves the floor"),
    ("gable_ridge", "gable_ridge", True, "the two gable halves meet"), ("gable_mid", "gable_mid", True, "gable joint"),
    ("roof_side", "roof_side", True, "roof joint, shingles run over it"), ("roof_low", "roof_high", True, "second roof panel up the slope"), ("roof_low", "eave_top", True, "eave under the roof"), ("roof_bear", "wall_head", False, "roof lies on the wall plate"),
    ("eave_side", "eave_side", True, "eave joint"), ("roof_side", "verge_side", True, "roof end"), ("eave_side", "verge_eave_side", True, "eave end"), ("verge_low", "verge_high", False, "verge runs on"),
    ("roof_high", "ridge_side", False, "ridge covers the upper edge"), ("ridge_end", "ridge_end", True, "ridge joint"),
    ("stair_foot", "stair_top", False, "flight on flight"), ("stair_foot", "stair_base", False, "flight on its stone base"), ("stair_side", "rail_side", False, "rail beside the flight"), ("rail_end", "rail_end", False, "rail joint"), ("stair_top", "balcony_side", False, "stair arrives at the balcony"), ("stair_top", "deck_access", False, "stair arrives at the deck"),
    ("hang", "wall_face", False, "hung or leant against the wall"), ("balcony_side", "balcony_side", False, "balcony joint"), ("balcony_side", "balcony_end", False, "end of the balcony"), ("store_side", "store_side", False, "stores side by side"), ("store_side", "store_end", False, "end of the store"),
    ("bridge_end", "bridge_seat", False, "bridge on the bank"), ("bridge_end", "hang", False, "second bridge piece"),
    ("fence_end", "fence_end", False, "fence joint"), ("fence_end", "gate_side", False, "fence at the gate"), ("yard_end", "yard_end", True, "yard wall joint"), ("yard_end", "gate_side", True, "yard wall at the gate"), ("fence_end", "yard_end", False, "fence at the yard wall"),
    ("bay_side", "bay_side", False, "work bays side by side"), ("deck_access", "deck_access", False, "decks side by side")]
JOIN = {}
for _a, _b, _t, _w in JOINS: JOIN[(_a, _b)] = JOIN[(_b, _a)] = (_t, _w)

# a kind that must not stay without a partner in a finished building, and what closes it
MUST_CLOSE = {"wall_side": "a wall, or a corner post / pier", "gable_ridge": "the other gable half", "gable_mid": "the other 1 m gable piece", "roof_side": "a roof panel or a verge", "roof_low": "an eave piece", "roof_high": "a ridge piece or a panel above it", "eave_side": "an eave piece or a verge eave",
    "ridge_end": "a ridge piece or RidgeJoint_End", "ridge_side": "a roof panel", "verge_side": "a roof panel", "eave_top": "a roof panel", "verge_eave_side": "an eave piece", "stair_top": "a floor, landing, balcony or next flight", "hang": "a wall", "balcony_side": "a balcony, an end rail or a stair", "store_side": "a store or a side wall",
    "bridge_end": "the seat on the bank", "bridge_seat": "a bridge", "fence_end": "a fence, an end post or a gate", "yard_end": "a yard wall, an end pier or a gate", "ramp_top": "a floor", "rail_side": "a stair", "balcony_end": "a balcony", "store_end": "a store", "stair_base": "a flight", "footing_top": "a floor"}

# two wall panels side by side whose slit is wider than GAP_MM get a cover on the joint (new_pieces/); stone beside stone gets mortar, everything else a lath on the inside
def cover(look_a, look_b, height): return "KIT_Joint%s_%s" % ("Mortar" if look_a == look_b == "stone" else "Lath", "1m5" if height < 2 else "3m")
COVER_HALF, COVER_DEPTH = .045, dict(Lath=(.150, .196), Mortar=(.062, .238))
GATE_COVER, GATE_REACH = "KIT_JointMortar_Gate", (.080, .055)          # mortar between the pier of the hoop gate and a yard wall: how far it goes into the pier and into the wall
# joints a person walks over; the others that are not "tight" only touch, hang or stand beside each other
WALKED = ("floor_edge", "ramp_top", "stair_top", "stair_foot", "balcony_side", "deck_access", "bridge_end", "bridge_seat")
# where the 2 mm rule does not hold and why: the joint looks like the joints inside the piece itself. Limits in mm for a slit that stays open over more than 60 mm.
NAMED = {"single gap": (GAP_MM, "wider than 2 mm only where one board or bed joint runs out at the edge, nowhere over more than 60 mm"), "board joint": (9., "one more joint between two floor boards"), "stone joint": (30., "one more joint between two hewn stones"), "sill joint": (6., "sill of a gable on the wall plate: straight joint, up to 6 mm"), "gate joint": (30., "a yard wall ends at the pier or post of a gate: straight joint between two separate structures, no wider than a stone joint"), "step joint": (30., "gap in the walking surface where a ramp, stair, deck or bridge begins; no wider than a stone joint"), "spaced boards": (60., "SpacedDeck is an open deck: its boards lie 20 mm apart")}

FAMILY = {221: "floor", 222: "foundation", 223: "ramp", 224: "half wall", 225: "wall", 226: "stone wall", 227: "window wall", 228: "door wall", 229: "gable", 230: "cut corner", 231: "roof", 232: "ridge", 233: "stair", 234: "balcony", 235: "fence", 236: "yard wall", 237: "gate", 238: "work bay", 239: "store", 240: "lookout"}
def family(number): return (number - 1) % 500 + 1
def in_kit(number): return 0 < number <= 3000 and family(number) in FAMILY

X, Y, Z = (1., 0., 0.), (0., 1., 0.), (0., 0., 1.); neg = lambda v: tuple(-c + 0. for c in v); UP, DOWN = Z, neg(Z); SL, SH = (0., -.8, -.6), (0., .8, .6)

# loose parts and where they sit on their piece: part, position, yaw when shut, yaw (or shift along X) when open, mirrored; "roll" turns about X
SEATS = {
    "WindowWall_2m": [("WindowWall_SlideShutter", (.742, -.044, .858), dict(slide=-.48)), ("WindowWall_SlideShutter", (1.258, -.044, .858), dict(slide=.48))],
    "DoorwayWall_2m": [("DoorwayWall_LowerLeaf", (.4, -.0465, .02), dict(yaw=-105)), ("DoorwayWall_UpperLeaf", (.4, -.0465, 1.13), dict(yaw=-105))],
    "FloorPanel_Hatch_1m": [("FloorPanel_HatchLid", (.5, 1.316, 0), dict(roll=-95))], "FloorPanel_StairWell_4m": [("FloorPanel_StairWellGuard", (0, 0, 0), {})],
    "SlitWindowWall_1m": [("SlitWindowWall_Leaf", (.268, -.024, .902), dict(yaw=-100))], "DoorwayWall_1m": [("DoorwayWall_Leaf_1m", (.098, -.004, .012), dict(yaw=-100))],
    "IronWindowWall_4m": [("IronWindowWall_Glass", (0, 0, 0), {}), ("IronWindowWall_Sash", (1.084, .08, .936), dict(yaw=-40)), ("IronWindowWall_Sash", (2.084, .08, .936), dict(yaw=-40))],
    "DoorwayWall_Sliding_4m": [("DoorwayWall_SlidingLeaf", (.85, -.064, 2.567), dict(slide=-.95)), ("DoorwayWall_SlidingLeaf", (3.15, -.064, 2.567), dict(slide=.95, mirror=True))],
    "GablePanel_Loft_4m": [("GablePanel_LoftDoor", (1.604, -.01, .052), dict(yaw=-60))], "FenceSection_GardenGate_1m": [("FenceSection_GardenGateLeaf", (.088, -.03, .312), dict(yaw=-70))],
    "ToolCloset_1m": [("ToolCloset_Leaf", (.074, -.812, .16), dict(yaw=-110)), ("ToolCloset_Leaf", (.926, -.812, .16), dict(yaw=110, mirror=True))], "FoundationTile_Cellar_8m": [("FoundationTile_CellarDoor", (2.461, .1, -.96), dict(yaw=-80))],
    "AngledCorner_BayWindow": [("AngledCorner_BayGlass", (0, 0, 0), {})], "DoorwayWall_HillSteps_2m": [("DoorwayWall_HillLeaf", (.452, .062, .006), dict(yaw=95))],
    "LeanToStore_TwoTier_2m": [("LeanToStore_TierLeaf", (.152, -1.36, .02), dict(yaw=-110)), ("LeanToStore_TierLeaf", (1.848, -1.36, .02), dict(yaw=110, mirror=True))], "FoundationRamp_BoatSkids_2m": [("FoundationRamp_SkidRoller", (1, -1., -.25), {})],
    "WindowWall_StormShutter_2m": [("WindowWall_StormFlap", (1, -.052, 2.262), dict(roll=-80))], "DoorwayWall_FloodBoard_2m": [("DoorwayWall_FloodBoards", (1, 0, 0), dict(leave_out=True))], "DoorwayWall_ClosedCartDoor_2m": [("DoorwayWall_PatchedLeaf", (.452, .062, .006), dict(yaw=-95))],
    "WorkspaceBay_Hall_8m": [("WorkspaceBay_CraneTrolley", (3.1, 2., 3.55), {})], "FloorPanel_PoleFoot_2m": [("FloorPanel_PoleStone", (1, 1, -1.5), {})], "BalconyModule_Gallery_4m": [("BalconyModule_GalleryPost", (4., -1.84, -3.), {})]}
PARTS = {p for v in SEATS.values() for p, _, _ in v} | {"LeanToStore_Firewood", "FloorPanel_PoleExtension", "WorkspaceBay_HallVerge", "LookoutDeck_Ladder", "LookoutDeck_StairTrestle"}

# openings a person or a cart has to get through: x from, x to, clear height (nominal). Measured again on the hulls.
OPENINGS = {"DoorwayWall_2m": (.44, 1.56, 2.24), "DoorwayWall_1m": (.10, .90, 2.10), "DoorwayWall_Sliding_4m": (.88, 3.12, 2.42), "DoorwayWall_HillSteps_2m": (.44, 1.56, 2.24), "DoorwayWall_FloodBoard_2m": (.44, 1.56, 2.24), "DoorwayWall_ClosedCartDoor_2m": (.44, 1.56, 2.24),
    "SettlementGate_4m": (.55, 3.45, 2.6), "SettlementGate_Lych_2m": (.3, 1.7, 2.2), "SettlementGate_Truss_8m": (.95, 7.05, 3.6), "SettlementGate_HoopOnSteps_4m": (1.0, 3.0, 2.2), "SettlementGate_ShipRibs_4m": (.7, 3.3, 2.4), "SettlementGate_StonePier_4m": (.55, 3.35, 2.6), "FenceSection_GardenGate_1m": (.10, .90, 2.0)}

OPENING_FLOOR = {"SettlementGate_HoopOnSteps_4m": .5}          # the way through lies on the third step


def hoop(j):
    """The hoop gate stands on three steps: the path and two walls come from below, the path goes on above."""
    j("lower_path", "stair_foot", (1, -.5, 0), (3, -.5, 0), neg(Y), "lower_path"); j("upper_path", "stair_top", (1, .5, .5), (3, .5, .5), Y, "upper_path"); j("front_left", "gate_side", (.5, -.5, 0), (.5, -.5, 0), neg(Y)); j("front_right", "gate_side", (3.5, -.5, 0), (3.5, -.5, 0), neg(Y))


def rows(short, number, w=None, links=()):
    """Joints of one piece: [(name, kind, from, to, direction, name of the connection in the manifest or None, facts)]. w = length along X."""
    f, J = family(number), []; two = lambda a, b, **k: (tuple(map(float, a)), tuple(map(float, b)))
    def j(name, kind, a, b, d, src=None, **k): J.append((name, kind, tuple(map(float, a)), tuple(map(float, b)), tuple(map(float, d)), src, k))
    def floor(w, d, z=0., sides="x0 x1 y0 y1", feet=False, bear=True):
        E = dict(x0=((0, 0, z), (0, d, z), neg(X)), x1=((w, 0, z), (w, d, z), X), y0=((0, 0, z), (w, 0, z), neg(Y)), y1=((0, d, z), (w, d, z), Y))
        for s in sides.split():
            a, b, n = E[s]; j("edge_" + s, "floor_edge", a, b, n, "edge_" + s if "edge_" + s in links else None); j("seat_" + s, "floor_seat", a, b, UP)
            if bear: j("bear_" + s, "floor_bear", a, b, DOWN)
        if feet: [j("foot_%d%d" % (x > 0, y > 0), "floor_foot", (x, y, z), (x, y, z), DOWN, "footing" if x + y == 0 and "footing" in links else None) for x in (0, w) for y in (0, d)]
    def wall(w, h):
        j("side_start", "wall_side", (0, 0, 0), (0, 0, h), neg(X), "side_start", body=Y); j("side_end", "wall_side", (w, 0, 0), (w, 0, h), X, "side_end", body=Y); j("foot", "wall_foot", (0, 0, 0), (w, 0, 0), DOWN, "foot"); j("head", "wall_head", (0, 0, h), (w, 0, h), UP, "head")
        j("face_foot", "wall_face", (0, 0, 0), (w, 0, 0), neg(Y)); j("face_head", "wall_face", (0, 0, h), (w, 0, h), neg(Y))
    def post(h):
        j("foot", "post_foot", (0, 0, 0), (0, 0, 0), DOWN, "foot"); j("head", "post_head", (0, 0, h), (0, 0, h), UP, "head"); [j("side_" + n, "post_side", (0, 0, 0), (0, 0, h), d, None, body=(1., 1., 0.)) for n, d in (("x", X), ("y", Y), ("back_x", neg(X)), ("back_y", neg(Y)))]
    def slope(name, kind, x, d, src): j(name, kind, (x, 0, 0), (x, 2, 1.5), d, src)
    if short in PARTS and short not in ("LeanToStore_Firewood",): return J
    if f == 221:
        if short == "FloorPanel_Footing": j("floor", "footing_top", (0, 0, 0), (0, 0, 0), UP, "floor")
        else: floor(w, 4. if w == 4 else 2., feet=short in ("FloorPanel_2m", "FloorPanel_SpacedDeck_2m", "FloorPanel_Patched_2m", "FloorPanel_Hatch_1m", "FloorPanel_StairWell_4m"))
        if short == "FloorPanel_StairWell_4m": j("stair_well", "floor_edge", (2, 3, 0), (3, 3, 0), neg(Y), "stair_top", inner=True)
    elif f == 222: floor(w, 2. if w == 2 else 4., bear=False)
    elif f == 223:
        run = 4. if w == 4 or "4m" in short else 2.; drop = {"FoundationRamp_Trestle_4m": 1.}.get(short, .5); w = 2. if "Trestle" in short else w; j("floor", "ramp_top", (0, 0, 0), (w, 0, 0), Y, "floor"); j("ground", "ramp_foot", (0, -run, -drop), (w, -run, -drop), neg(Y), "ground")
    elif short.startswith(("CornerPost", "StoneWall_CornerPier", "StoneWall_BatteredPier", "StoneWall_SeaCobblePier")) or short in ("FullWall_CornerPost",): post(1.5 if "1m5" in short else 3.)
    elif 224 <= f <= 228: wall(w, 1.5 if f == 224 else 3.)
    elif f == 229:
        k = {"GableTip_1m": (0., .75), "GableUpper_1m": (.75, 1.5), "GablePanel_RaisedHeel_2m": (1.5, 3.)}.get(short, (0., 1.5)); j("foot", "wall_foot", (0, 0, 0), (w, 0, 0), DOWN, "foot")
        if short == "GablePanel_Loft_4m": j("eave_left", "gable_heel", (0, 0, 0), (0, 0, 0), neg(X), "eave_left"); j("eave_right", "gable_heel", (4, 0, 0), (4, 0, 0), X, "eave_right")
        else:
            if short == "GableTip_1m": j("eave", "gable_heel", (0, 0, 0), (0, 0, 0), neg(X), "eave"); j("upper", "gable_mid", (1, 0, 0), (1, 0, .75), X, "upper", free_end=True)
            elif short == "GableUpper_1m": j("tip", "gable_mid", (0, 0, 0), (0, 0, .75), neg(X), "tip", free_end=True); j("ridge", "gable_ridge", (1, 0, 0), (1, 0, 1.5), X, "ridge")
            else:
                if k[0]: j("side_start", "gable_ridge", (0, 0, 0), (0, 0, 1.5), neg(X), "side_start")
                else: j("eave", "gable_heel", (0, 0, 0), (0, 0, 0), neg(X), "eave")
                j("ridge", "gable_ridge", (w, 0, 0), (w, 0, k[1]), X, "ridge")
    elif f == 230:
        s = {"AngledCorner_Small": 1., "AngledCorner_SmallFloor": 1., "AngledCorner_BayWindow": 4., "AngledCorner_BayFloor": 4.}.get(short, 2.)
        if short.endswith("Floor"): floor(s, s, sides="x1 y1"); j("seat_cut", "floor_seat", (0, s, 0), (s, 0, 0), UP)
        else: j("side_x", "wall_side", (s, 0, 0), (s, 0, 3), X, "side_x", body=Y); j("side_y", "wall_side", (0, s, 0), (0, s, 3), Y, "side_y", body=X); j("foot", "wall_foot", (0, s, 0), (s, 0, 0), DOWN, "foot"); j("head", "wall_head", (0, s, 3), (s, 0, 3), UP, "head")
    elif f == 231:
        if short.startswith("RoofPanel") and "Cheek" not in short: slope("side_start", "roof_side", 0, neg(X), "side_start"); slope("side_end", "roof_side", w, X, "side_end"); j("low", "roof_low", (0, 0, 0), (w, 0, 0), SL, "eave"); j("high", "roof_high", (0, 2, 1.5), (w, 2, 1.5), SH, "ridge"); j("bear", "roof_bear", (0, 0, 0), (w, 0, 0), DOWN)
        elif "Cheek" in short: slope("upper_roof", "verge_side", 0, neg(X), "upper_roof"); j("lower_roof", "roof_side", (0, 0, -.5), (0, 2, 1.), X, "lower_roof")
        elif short.startswith("EaveExtension"): j("top", "eave_top", (0, 0, 0), (w, 0, 0), SH, "roof"); j("side_start", "eave_side", (0, 0, 0), (0, -.5, -.375), neg(X), "side_start", free_end=True); j("side_end", "eave_side", (w, 0, 0), (w, -.5, -.375), X, "side_end", free_end=True)
        elif short.endswith("Eave"): j("side", "verge_eave_side", (0, 0, 0), (0, -.5, -.375), X if "Left" in short else neg(X), "side", free_end=True); j("top", "verge_high", (0, 0, 0), (0, 0, 0), SH, "verge")
        else: slope("side", "verge_side", 0, X if "Left" in short else neg(X), "side"); j("low", "verge_low", (0, 0, 0), (0, 0, 0), SL); j("high", "verge_high", (0, 2, 1.5), (0, 2, 1.5), SH, "ridge")
    elif f == 232:
        if short == "RidgeJoint_End": j("ridge", "ridge_end", (0, 0, 0), (0, 0, 0), X, "ridge")
        else:
            step = "StepEnd" in short; j("start", "ridge_end", (0, 0, 0), (0, 0, 0), neg(X), "start"); j("end", "ridge_end", (w, 0, -.5 if step else 0), (w, 0, -.5 if step else 0), X, "lower_ridge" if step else "end")
            j("roof_front", "ridge_side", (0, 0, 0), (w, 0, 0), SL, "roof_front"); j("roof_back", "ridge_side", (0, 0, 0), (w, 0, 0), (0, .8, -.6), "roof_back")
    elif f == 233:
        if short == "StairModule_Rail": j("stair", "rail_side", (0, 0, 0), (0, 2, 1.5), X); j("start", "rail_end", (0, 0, 0), (0, 0, 0), neg(Y), "start"); j("end", "rail_end", (0, 2, 1.5), (0, 2, 1.5), Y, "end")
        elif short == "StairModule_Landing": floor(2., 1., bear=False)
        elif short == "StairModule_WideBase": j("flight", "stair_base", (0, 0, 1.5), (2, 0, 1.5), Y, "flight")
        else:
            b, h = (2. if "Wide" in short or "Terrace" in short else 1.), (.5 if "Terrace" in short else 3. if "Steep" in short else 1.5); j("foot", "stair_foot", (0, 0, 0), (b, 0, 0), neg(Y), "foot"); j("top", "stair_top", (0, 2, h), (b, 2, h), Y, "top")
            if short in ("StairModule_2m", "StairModule_NewNosings"): j("left", "stair_side", (0, 0, 0), (0, 2, h), neg(X), "rail_left"); j("right", "stair_side", (b, 0, 0), (b, 2, h), X, "rail_right")
            if short == "StairModule_RopeRail": j("right", "stair_side", (b, 0, 0), (b, 2, h), X, "rail_right")
    elif f == 234:
        if short == "BalconyModule_EndRail": j("side", "balcony_end", (0, -1.5, 0), (0, 0, 0), X, "wall")
        elif short == "BalconyModule_GalleryEnd": j("side", "balcony_end", (0, -2, 0), (0, 0, 0), X)
        elif short == "BalconyModule_HillAbutment": j("bridge", "bridge_seat", (0, 0, 0), (2, 0, 0), Y, "bridge")
        else:
            j("wall", "hang", (0, 0, 0), (w, 0, 0), Y, "wall")
            if "HillBridge" in short: j("outer_end", "bridge_end", (0, -2, 0), (w, -2, 0), neg(Y), "outer_end")
            elif "Iron_1m" not in short: d = 2. if "Gallery" in short else 1.5; j("side_start", "balcony_side", (0, -d, 0), (0, 0, 0), neg(X), "side_start"); j("side_end", "balcony_side", (w, -d, 0), (w, 0, 0), X, "side_end")
    elif f in (235, 236):
        k = "fence_end" if f == 235 else "yard_end"; drop = -.5 if short in ("FenceSection_RakedRails_2m", "PerimeterWall_Stepped_2m") else 0.
        if short == "FenceSection_RakedEndPost": j("fence", k, (0, 0, 0), (0, 0, 0), neg(X), "fence")
        elif "EndPost" in short or "EndPier" in short:      # takes a section from each of the four sides, so it is also the corner piece
            src = ("fence", neg(X)) if f == 235 else ("wall", X); [j("side_" + n, k, (0, 0, 0), (0, 0, 0), d, src[0] if d == src[1] else None, one_of_four=True) for n, d in (("x", X), ("y", Y), ("back_x", neg(X)), ("back_y", neg(Y)))]
        else: j("start", k, (0, 0, 0), (0, 0, 0), neg(X), "start"); j("end", k, (w, 0, drop), (w, 0, drop), X, "end")
    elif f == 237: j("side_start", "gate_side", (0, 0, 0), (0, 0, 0), neg(X), "side_start"); j("side_end", "gate_side", (w, 0, 0), (w, 0, 0), X, "side_end"); hoop(j) if short == "SettlementGate_HoopOnSteps_4m" else None
    elif f == 238: d = {8.: 4., 2.: 2.}.get(w, 3.); j("start", "bay_side", (0, 0, 0), (0, d, 0), neg(X), "start"); j("end", "bay_side", (w, 0, 0), (w, d, 0), X, "end")
    elif f == 239:
        if short == "LeanToStore_Side": j("side", "store_end", (0, -1.5, 0), (0, 0, 0), X, "side")
        elif short != "LeanToStore_Firewood":
            j("wall", "hang", (0, 0, 0), (w, 0, 0), Y, "wall")
            if short not in ("ToolCloset_1m", "LeanToStore_HalfBoat_2m", "CartShed_4m", "LeanToStore_TwoTier_2m"): j("side_start", "store_side", (0, -1.5, 0), (0, 0, 0), neg(X), "side_start"); j("side_end", "store_side", (w, -1.5, 0), (w, 0, 0), X, "side_end")
    elif f == 240:
        if short == "LookoutDeck_HillCantilever": j("access", "deck_access", (0, 3, 0), (2, 3, 0), Y, "access")
        else:
            w = {"LookoutDeck_Mast_1m": 1., "LookoutDeck_Roofed_4m": 4.}.get(short, 2.); j("access", "deck_access", (0, 0, 3), (w, 0, 3), neg(Y), "access")
            if short in ("LookoutDeck_2m", "LookoutDeck_SplicedLegs"): j("floor_x1", "deck_access", (2, 0, 3), (2, 2, 3), X, "floor_x1"); j("floor_y1", "deck_access", (0, 2, 3), (2, 2, 3), Y, "floor_y1")
    return J


def footprint(short, number, w):
    """What a piece occupies in plan: kind and rectangle in metres (x0, y0, x1, y1) in the axes of the piece."""
    f = family(number); w = w or 0.
    if short in PARTS: return "loose", None
    if short in ("FloorPanel_Footing",) or f in (225, 226) and ("Post" in short or "Pier" in short): return "node", (0, 0, 0, 0)
    if f in (221,): return "area", (0, 0, w, 4. if w == 4 else 2.)
    if f == 222: return "area", (0, 0, w, 2. if w == 2 else 4.)
    if f == 223: run = 4. if w == 4 or "4m" in short else 2.; return "area", (0, -run, 2. if "Trestle" in short else w, 0)
    if 224 <= f <= 229: return "edge", (0, 0, w, 0)
    if f == 230: s = 1. if "Small" in short else 4. if "Bay" in short else 2.; return "area", (0, 0, s, s)
    if f == 231: return ("area", (0, 0, w, 2)) if short.startswith("RoofPanel") and "Cheek" not in short else ("area", (0, -.5, w, 0)) if short.startswith("Eave") else ("edge", (0, -.5, 0, 0) if short.endswith("Eave") else (0, 0, 0, 2))
    if f == 232: return ("node", (0, 0, 0, 0)) if short.endswith("_End") else ("edge", (0, 0, w, 0))
    if f == 233: return ("edge", (0, 0, 0, 2)) if short.endswith("Rail") and "Rope" not in short else ("area", (0, 0, 2., 1.) if "Landing" in short else (0, 0, 2. if "Wide" in short or "Terrace" in short else 1., 2.))
    if f == 234: return ("edge", (0, -1.5, 0, 0)) if short == "BalconyModule_EndRail" else ("edge", (0, -2, 0, 0)) if short == "BalconyModule_GalleryEnd" else ("area", (0, -.5, 2, 0)) if "Abutment" in short else ("area", (0, -1. if "Iron_1m" in short else -2. if "Gallery" in short or "Bridge" in short else -1.5, w, 0))
    if f in (235, 236, 237): return ("node", (0, 0, 0, 0)) if "EndPost" in short or "EndPier" in short else ("edge", (0, 0, w, 0))
    if f == 238: return "area", (0, 0, w, {8.: 4., 2.: 2.}.get(w, 3.))
    if f == 239: return ("edge", (0, -1.5, 0, 0)) if short == "LeanToStore_Side" else ("loose", None) if short == "LeanToStore_Firewood" else ("area", (0, -1. if "Closet" in short or "HalfBoat" in short else -3. if "CartShed" in short else -1.5, w, 0))
    return "area", (0, 0, 1, 1) if "Mast_1m" in short else (0, 0, 4, 4) if "Roofed" in short else (0, 0, 2, 3) if "Hill" in short else (0, 0, 2, 2)


def width(short, links, module):
    """Length of a piece along X, from its connection points; else from its name."""
    for a, b in (("side_start", "side_end"), ("start", "end"), ("edge_x0", "edge_x1")):
        if a in links and b in links: return round(links[b][0][0] - links[a][0][0], 3)
    if short.startswith("CornerPost") or "Pier" in short and "StonePier" not in short or short.endswith("EndPost"): return 0.
    m = re.search(r"_(\d)m\b", short); return float(m.group(1)) if m else float(module[0]) if module else 0.


def may_join(a, b): return JOIN.get((a, b))
def on_grid(p, step=STEP): return all(abs(v / step - round(v / step)) < 1e-6 for v in p)
