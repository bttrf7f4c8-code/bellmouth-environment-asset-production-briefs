"""Old stone houses of the street picture: corner house with balcony, narrow slate-roofed house with a brick chimney, tall gable house behind."""
import copy
from building_generator import build, as_result, door_points
from town_parts import heavy
from np_base import *
CAT = "Town architecture"
W_ = lambda side, u, f=0, w=1.05, h=1.55, sill=.85, **k: dict(type="window", side=side, u=u, floor=f, w=w, h=h, sill=sill, shutters=k.pop("sh", "louver"), hood=False, **k)
D_ = lambda side, u, f=0, w=1.12, h=2.40, **k: dict(type="door", side=side, u=u, floor=f, w=w, h=h, **k)
def house(sp, notes, view=None, close=None):
    def f(seed):
        ctx, info = build(dict(copy.deepcopy(sp), old=True, enterable=False, paint="teal")); g = info["spec"]["ground"]
        return heavy(as_result(ctx, info, connections=door_points(info, False), notes="Closed shell, NOT enterable. " + notes, view=dict(dict(az=-52, ground_z=min(g["front"], g["back"])), **(view or {})), **({"close": close} if close else {})))
    return f
CORNER = dict(name="old_corner_house", title="Old corner house with a balcony", seed=8501, ground=dict(front=-.18, back=-.18),
    wings=[dict(name="main", x=0, y=0, w=8.4, d=7.6, floors=2, storey=3.15, walls=["blocks"], front="SE", roof=dict(style="hip", pitch_deg=25, cover="clay", eave=.46), bricks=[dict(side="S", u=4.5, v=.95, w=.9, h=.75), dict(side="E", u=5.6, v=4.1, w=.7, h=.55)])],
    openings=[D_("S", 1.0, arch=.16, leaf="teal"), W_("S", 3.1, h=1.45, sh="none"), W_("S", 5.9, h=1.45), W_("S", 1.2, 1), W_("S", 5.4, 1, w=1.25, h=1.65, sill=.75),
              W_("E", 1.35, 1, w=1.15, h=2.22, sill=.08), W_("E", 4.6, 1), W_("E", 4.7, 0, h=1.40, sh="none"), D_("E", 1.45, 0, arch=.18, leaf="teal"), W_("N", 2.0, 1), W_("N", 5.4, 1), W_("W", 3.2, 1)],
    features=[dict(type="balcony", side="E", floor=1, u0=.62, u1=3.24, dep=.95), dict(type="chimney", x=1.9, y=5.6, w=.66, d=.52, pots=2, over=.55), dict(type="chimney", x=7.2, y=6.3, w=.55, d=.50, pots=1, over=.35, mat="brick")])
NARROW = dict(name="old_narrow_house", title="Narrow old house with a slate roof", seed=8502, ground=dict(front=-.18, back=-.18),
    wings=[dict(name="main", x=0, y=0, w=5.0, d=8.6, floors=2, storey=3.05, walls=["blocks"], front="SE", roof=dict(style="hip", pitch_deg=30, cover="slate", eave=.34), bricks=[dict(side="S", u=.35, v=3.4, w=.75, h=1.0), dict(side="E", u=3.4, v=1.0, w=.6, h=.8)])],
    openings=[W_("S", 1.95, 1, w=1.0, h=1.60), W_("S", 2.9, 0, w=1.0, h=1.45, sh="none"), D_("S", 1.0, arch=.15, leaf="teal"), W_("E", 1.0, 1, w=.95), W_("E", 3.75, 1, w=1.14, h=2.22, sill=.08), W_("E", 6.7, 1, w=.95), D_("E", 1.9, 0, arch=.16, leaf="teal"), W_("E", 5.2, 0, w=1.5, h=1.6, sill=.7, sh="none"), W_("W", 3.0, 1), W_("N", 1.9, 1)],
    features=[dict(type="balcony", side="E", floor=1, u0=3.05, u1=5.55, dep=.90), dict(type="chimney", x=2.9, y=5.2, w=1.05, d=.60, pots=2, over=.95, mat="brick"), dict(type="chimney", x=1.0, y=7.6, w=.50, d=.46, pots=1, over=.30)])
GABLE = dict(name="old_gable_house", title="Tall old house with a low gable", seed=8503, ground=dict(front=-.18, back=-.18),
    wings=[dict(name="main", x=0, y=0, w=7.2, d=9.0, floors=3, storey=2.95, walls=["blocks"], front="SE", roof=dict(style="gable", axis="y", pitch_deg=23, cover="clay", eave=.40, verge=.26), bricks=[dict(side="E", u=5.8, v=3.4, w=.8, h=.7)])],
    openings=[W_("S", 1.3, 2, w=.95, h=1.25, sill=.9, sh="none"), W_("S", 4.9, 2, w=.95, h=1.25, sill=.9), W_("S", 1.3, 1), W_("S", 4.8, 1), D_("S", 3.0, leaf="teal", arch=.16), W_("S", 5.2, 0, sh="none"), W_("E", 1.4, 2, w=.95, h=1.25, sill=.9), W_("E", 4.3, 2, w=.95, h=1.25, sill=.9, sh="none"), W_("E", 6.9, 2, w=.95, h=1.25, sill=.9), W_("E", 1.4, 1), W_("E", 4.3, 1), W_("E", 7.0, 0), W_("E", 3.2, 0, sh="none"), W_("W", 2.4, 2, w=.95, h=1.25), W_("W", 5.9, 1), W_("N", 3.2, 1)],
    features=[dict(type="chimney", x=1.5, y=2.0, w=.60, d=.48, pots=2, over=.25), dict(type="chimney", x=5.6, y=5.0, w=.60, d=.48, pots=1, over=.35), dict(type="chimney", x=2.2, y=8.1, w=.66, d=.50, pots=2, over=.40, mat="brick")])
BAKERY = dict(name="bakery_house", title="Bakery house of stone and brick", seed=8504, ground=dict(front=-.18, back=-.18),
    wings=[dict(name="main", x=0, y=0, w=7.1, d=8.2, floors=2, storey=3.45, walls=["blocks"], front="SEW", ground_floor_slab=False, roof=dict(style="hip", pitch_deg=26, cover="clay", eave=.44), bricks=[dict(side="S", u=1.0, v=3.66, w=5.4, h=2.75), dict(side="W", u=3.6, v=3.9, w=1.5, h=1.1), dict(side="E", u=1.1, v=4.2, w=1.0, h=.9)])],
    openings=[dict(type="opening", side="S", u=.95, floor=0, w=5.60, h=3.25), W_("S", 1.55, 1, w=1.45, h=1.75, sill=.80), W_("S", 4.50, 1, w=1.45, h=1.75, sill=.80), W_("E", 2.2, 1), W_("E", 5.4, 1), D_("E", 5.6, 0, arch=.16, leaf="teal"), W_("W", 1.6, 1), W_("W", 5.6, 1), W_("N", 2.6, 1), D_("N", 1.2, 0, leaf="teal")],
    features=[dict(type="chimney", x=3.55, y=4.9, w=.95, d=.62, pots=2, over=.85, mat="brick"), dict(type="chimney", x=1.1, y=7.0, w=.52, d=.48, pots=1, over=.30)])
ROWS = (
    (1063, "BakeryHouse_StoneBrick", house(BAKERY, "Bakery house: stone below, the upper street side mended in brick between the old stones, teal louvred shutters, hipped clay roof, wide brick chimney of the oven. The shop opening (5.60 x 3.25 m, its left end at x = 0.95) is open: put ORRA-1063_BakeryFront_TealOven at (0.95, 0, 0) into it, that mesh brings the room and the oven.", dict(az=-60))),
    (1008, "OldCornerHouse_BalconyClayHip", house(CORNER, "Old corner house: walls laid block by block on the two street sides (S and E) with corner stones that turn the corner, the other sides carry the same stone as a texture; stone balcony with an iron rail on scrolled brackets; teal louvred shutters; hipped clay roof. Flower pots and climbers are separate meshes.", dict(az=-38))),
    (1007, "OldNarrowHouse_SlateHip", house(NARROW, "Narrow old house: block-laid street sides (S and E), hipped slate roof, broad brick chimney, balcony on the lane side.", dict(az=-38))),
    (1009, "OldGableHouse_ThreeStorey", house(GABLE, "Tall old house for the second row: block-laid gable side S and long side E, the other sides textured; low clay gable, three chimneys.", dict(az=-38))),
)
