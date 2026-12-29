"""Stone houses of the river front: the row of old houses that stands behind the bridge in the farm picture. Outside only; walls carry the town stone as a texture, so they stay light enough for a whole row."""
import copy
from building_generator import build, as_result, door_points
from town_parts import heavy
from np_base import *
from civ_iron import awning
from orra_textiles import CANVAS
CAT = "Town architecture"
W_ = lambda side, u, f=0, w=1.0, h=1.45, sill=.88, **k: dict(type="window", side=side, u=u, floor=f, w=w, h=h, sill=sill, shutters=k.pop("sh", "louver"), hood=False, **k)
D_ = lambda side, u, f=0, w=1.12, h=2.30, **k: dict(type="door", side=side, u=u, floor=f, w=w, h=h, leaf="teal", **k)
C_ = lambda x, y, w=.80, d=.62, over=.9, pots=2, **k: dict(type="chimney", x=x, y=y, w=w, d=d, over=over, pots=pots, **k)
def house(sp, notes, shades=(), view=None):
    """shades: canvas awnings on the front: (x0, x1, height at the wall, reach, drop)."""
    def f(seed):
        ctx, info = build(dict(copy.deepcopy(sp), old=True, enterable=False, paint="teal")); g = info["spec"]["ground"]; r = as_result(ctx, info, connections=door_points(info, False), notes="Closed shell, NOT enterable. " + notes, view=dict(dict(az=-60, ground_z=min(g["front"], g["back"])), **(view or {})))
        for i, (x0, x1, z, rc, dr) in enumerate(shades): awning(r["buf"], x0, x1, -.03, z, -rc, z - dr, CANVAS, key_seed(seed, "aw", i), sag=.07, drop=.20)
        for i, (x0, x1, z, rc, dr) in enumerate(shades): beam(r["buf"], (x0 - .05, -.021, z + .004), (x1 + .05, -.021, z + .004), .075, .046, "M_BM_TimberWeathered", key_seed(seed, "ab", i), up=Y, grime=.6)      # batten the canvas is nailed to
        return heavy(r)
    return f
G = dict(front=-.18, back=-.18)
LOFT = dict(name="river_house_loft", title="River house with a shuttered loft", seed=8601, ground=G, wings=[
    dict(name="main", x=0, y=0, w=8.2, d=8.4, floors=3, storey=2.95, walls=["blocks", "blocks", "boards"], front="", roof=dict(style="gable", axis="x", pitch_deg=30, cover="slate", eave=.42, verge=.28)),
    dict(name="low", x=8.2, y=1.2, w=3.4, d=6.0, floors=2, storey=2.75, walls=["blocks"], front="", attach=["W"], roof=dict(style="shed", pitch_deg=17, cover="slate", eave=.30))],
    openings=[W_("S", .75 + 1.42 * i, 2, w=.95, h=1.30, sill=.80, wing="main") for i in range(5)] + [D_("S", 1.0, wing="main"), W_("S", 3.3, 0, w=1.5, h=1.7, sill=.6, sh="none", wing="main"), W_("S", 6.0, 0, wing="main", sh="none"), W_("S", 1.2, 1, wing="main"), W_("S", 5.9, 1, w=1.15, h=2.1, sill=.1, wing="main"), W_("S", 3.5, 1, w=1.15, h=2.1, sill=.1, wing="main"), W_("W", 2.2, 1, wing="main"), W_("W", 5.4, 1, wing="main", sh="none"), W_("W", 3.8, 0, wing="main", sh="none"), W_("N", 2., 1, wing="main"), W_("N", 5., 1, wing="main"), W_("S", 1.2, 1, wing="low"), D_("S", 1.1, 0, wing="low"), W_("E", 2.4, 1, wing="low"), W_("E", 2.4, 0, wing="low", sh="none")],
    features=[dict(type="balcony", side="S", floor=1, u0=3.0, u1=7.4, dep=1.10, wing="main"), C_(7.3, 2.6, 1.15, .75, 1.35, wing="main"), C_(4.0, 4.7, .75, .60, .60, 1, wing="main"), C_(1.0, 5.6, .80, .62, .80, wing="main")])
GABLE = dict(name="river_house_gable", title="River house with a clay gable to the street", seed=8602, ground=G, wings=[
    dict(name="main", x=0, y=0, w=6.8, d=9.4, floors=2, storey=2.95, walls=["blocks"], front="", roof=dict(style="gable", axis="y", pitch_deg=26, cover="clay", eave=.40, verge=.30)),
    dict(name="side", x=6.8, y=1.8, w=4.2, d=6.4, floors=2, storey=2.70, walls=["blocks"], front="", attach=["W"], roof=dict(style="gable", axis="x", pitch_deg=25, cover="clay", eave=.34, verge=.22))],
    openings=[W_("S", 1.0, 1, wing="main"), W_("S", 4.6, 1, wing="main"), W_("S", 2.8, 1, w=.9, wing="main", sh="none"), D_("S", 1.1, 0, h=2.42, arch=.18, wing="main"), W_("S", 3.6, 0, w=1.5, h=1.6, sill=.7, sh="none", wing="main"), W_("W", 1.8, 1, wing="main"), W_("W", 5.6, 1, wing="main"), W_("W", 4.0, 0, wing="main", sh="none"), W_("N", 2.8, 1, wing="main"), W_("S", 1.0, 1, wing="side"), W_("S", 2.7, 1, wing="side"), D_("S", 2.6, 0, wing="side"), W_("S", .8, 0, wing="side", sh="none"), W_("E", 2.6, 1, wing="side"), W_("E", 3.2, 0, wing="side", sh="none")],
    features=[C_(1.1, 6.6, .85, .66, 1.05, wing="main"), C_(5.6, 3.4, .70, .56, .75, 1, wing="main"), C_(10.0, 5.6, .85, .66, 1.05, wing="side")])
TALL = dict(name="river_house_pale", title="Pale tall river house", seed=8603, ground=G, wings=[dict(name="main", x=0, y=0, w=6.4, d=7.6, floors=3, storey=2.80, walls=["blocks", "plaster"], front="", roof=dict(style="gable", axis="x", pitch_deg=24, cover="clay", eave=.42, verge=.26))],
    openings=[W_("S", .8, 2, h=1.25), W_("S", 4.5, 2, h=1.25), W_("S", .8, 1), W_("S", 4.5, 1), W_("S", 2.7, 1, sh="none", w=.8), D_("S", .8, 0), W_("S", 2.8, 0, w=2.2, h=1.7, sill=.55, sh="none"), W_("E", 1.5, 2, h=1.2), W_("E", 4.6, 2, h=1.2, sh="none"), W_("E", 3.2, 1), W_("W", 2.0, 2, h=1.2), W_("W", 4.8, 1), W_("N", 1.6, 2, h=1.2), W_("N", 4.0, 1)], features=[C_(1.2, 5.2, .80, .62, 1.0), C_(5.3, 2.6, .85, .66, 1.15)])
LOW = dict(name="river_house_low", title="Low river house with a lean-to shop", seed=8604, ground=G, wings=[
    dict(name="main", x=0, y=2.4, w=8.6, d=6.2, floors=2, storey=2.70, walls=["blocks"], front="", roof=dict(style="hip", pitch_deg=27, cover="slate", eave=.38)), dict(name="shop", x=1.2, y=0, w=6.2, d=2.4, floors=1, storey=2.75, walls=["blocks"], front="", attach=["N"], roof=dict(style="shed", pitch_deg=19, cover="clay", eave=.34))],
    openings=[W_("S", .9, 1, wing="main"), W_("S", 3.7, 1, wing="main"), W_("S", 6.6, 1, wing="main"), W_("W", 2.2, 0, wing="main", sh="none"), W_("W", 2.4, 1, wing="main"), W_("E", 2.4, 1, wing="main"), D_("E", 2.6, 0, wing="main"), W_("N", 1.6, 1, wing="main"), W_("N", 5.6, 1, wing="main"), dict(type="shopfront", side="S", u=.7, floor=0, h=1.85, sill=.55, wing="shop"), D_("S", 4.1, 0, h=2.15, wing="shop")], features=[C_(1.2, 6.9, .90, .66, 1.15, wing="main"), C_(7.3, 5.2, .75, .60, .85, 1, wing="main")])
LONG = dict(name="river_house_long", title="Long river house of two roofs", seed=8605, ground=G, wings=[
    dict(name="main", x=0, y=0, w=7.4, d=8.0, floors=2, storey=2.90, walls=["blocks"], front="", roof=dict(style="gable", axis="x", pitch_deg=25, cover="clay", eave=.42, verge=.26)), dict(name="tower", x=7.4, y=.6, w=4.4, d=7.0, floors=3, storey=2.70, walls=["blocks"], front="", roof=dict(style="gable", axis="y", pitch_deg=26, cover="slate", eave=.36, verge=.26))],
    # the taller part keeps its own west wall: it stands above the clay roof
    openings=[W_("S", .9, 1, wing="main"), W_("S", 3.1, 1, wing="main"), W_("S", 5.3, 1, wing="main"), D_("S", 3.0, 0, h=2.42, arch=.18, wing="main"), W_("S", .9, 0, wing="main"), W_("S", 5.3, 0, wing="main", sh="none"), W_("W", 1.6, 1, wing="main"), W_("W", 5.0, 1, wing="main", sh="none"), W_("N", 1.5, 1, wing="main"), W_("N", 4.8, 1, wing="main"), W_("S", 1.6, 2, h=1.25, wing="tower"), W_("S", 1.6, 1, wing="tower"), D_("S", 1.6, 0, wing="tower"), W_("E", 1.4, 2, h=1.25, wing="tower"), W_("E", 4.4, 2, h=1.25, wing="tower"), W_("E", 2.8, 1, wing="tower"), W_("E", 4.6, 0, wing="tower", sh="none"), W_("N", 1.6, 2, h=1.25, wing="tower")], features=[C_(.9, 5.4, .95, .70, 1.2, wing="main"), C_(6.3, 2.8, .75, .60, .8, 1, wing="main"), C_(10.7, 5.4, .80, .62, .95, wing="tower")])
N_ = " Walls carry the town stone of Batch_085 as a texture (its houses near the player are laid block by block). Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower."
ROWS = [(1009, "RiverHouse_ShutteredLoft", house(LOFT, "Three storeys, slate gable, boarded loft with a row of teal shutters, balcony under a canvas awning, broad chimney; lower part on the right." + N_, ((2.9, 7.5, 5.62, 1.7, .55),))),
        (1007, "RiverHouse_ClayGable", house(GABLE, "Low clay gable towards the street, lower part on the right with its own roof, three chimneys." + N_)),
        (1009, "RiverHouse_PaleTall", house(TALL, "Narrow three-storey house, stone below, pale plaster above, clay roof, awning over the shop window." + N_, ((2.4, 5.6, 2.62, 1.25, .60),))),
        (1007, "RiverHouse_LeanToShop", house(LOW, "Low house with a hipped slate roof and a shop under a clay lean-to." + N_)),
        (1008, "RiverHouse_TwoRoofs", house(LONG, "Two houses grown together: clay roof along the street, a taller slate-roofed part on the right." + N_))]
