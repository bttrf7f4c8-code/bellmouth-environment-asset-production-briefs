"""Tool E, part 4: the shared shader inputs for wetness and wear, and one reference version of the formulas.

    python tools/E_material_library/surface_state.py        writes shader_inputs.json and SHADER_INPUTS.md (names, ranges, defaults, values per class)

`shade()` is written once and runs on numpy arrays (tests) and on Blender shader nodes (pictures). UNREAL_RECIPE.md holds the same lines for the material editor.
With every new input at its default the result is exactly the one of shared/UNREAL_IMPORT.md, section 4. All masks come from height, direction, distance to an edge, the vertex colours and the relief that is already in the textures. There is no dirt noise.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))

VERTEX = [("R", "wetness", "0 dry to 1 always wet: splash zone, below a spout, ground line at the water"), ("G", "moss and other growth", "0 none to 1 thick"), ("B", "grime and hollows", "0 open face to 1 deep joint; also means: hands and sun do not get there"), ("A", "random number per stone, board or piece", "0 to 1, brightness x 0.78 to 1.20")]
# name, where it lives, default, lowest, highest, unit, meaning
INPUTS = [
    ("Wetness", "collection", 1., 0, 1, "", "strength of the painted wetness (vertex colour R)"),
    ("RainWetness", "collection", 0., 0, 1, "", "rain now: 0 dry, 0.5 damp, 1 soaked with a film of water"),
    ("TideLevelZ", "collection", 0., -100000, 100000, "cm", "world height of the water when it last stood high"),
    ("SunDirection", "collection", (.667, .592, .452), -1, 1, "", "unit vector TO the sun of the level. The default is the sun of the preview pictures; set it from the level"),
    ("Tint", "vector", (1., 1., 1.), 0, 4, "linear", "colour of tinted slots (shared/MATERIAL_TINTS.csv)"),
    ("TintOnlyPaint", "scalar", 0., 0, 1, "", "1: tint only where ORM.b (paint mask) is 1"),
    ("MetallicFromORM", "scalar", 1., 0, 1, "", "0 for painted timber, whose ORM.b is the paint mask"),
    ("TileSize", "scalar", 100., 1, 3200, "cm", "for world-aligned use only; the meshes already carry the scale in their UVs"),
    ("GrimeAmount", "scalar", .55, 0, 1, "", "darkening of the hollows (vertex colour B)"),
    ("MossAmount", "scalar", 1., 0, 1, "", "strength of the growth (vertex colour G)"),
    ("Porosity", "scalar", 1., 0, 1, "", "how much the material darkens when it soaks: 1 stone, earth, cloth; 0.1 metal and glaze"),
    ("FilmStart", "scalar", 0., 0, .9, "", "wetness at which the surface starts to shine. Porous materials first darken, then shine"),
    ("RainExposure", "scalar", 1., 0, 1, "", "0 indoors and under a deep roof"),
    ("TideExposed", "scalar", 0., 0, 1, "", "1 for quay walls, piles, steps and rocks that the tide reaches"),
    ("TideBand", "scalar", 120., 1, 1000, "cm", "height above TideLevelZ over which the wet fades out"),
    ("UseAmount", "scalar", 0., 0, 1, "", "polish by hands or feet"),
    ("UseByFeet", "scalar", 0., 0, 1, "", "0: hands on upright faces, 1: feet on upward faces"),
    ("UseHeight", "scalar", 105., 0, 300, "cm", "hands: height above the pivot where people touch"),
    ("UseRange", "scalar", 35., 5, 300, "cm", "hands: half height of the band; feet: half width of the path, which runs through the pivot towards the front (local Y)"),
    ("EdgeWear", "scalar", 0., 0, 1, "", "knocked and rubbed edges"),
    ("EdgeSize", "scalar", 1.2, .1, 10, "cm", "bevel radius that counts as an edge"),
    ("SunBleach", "scalar", 0., 0, 1, "", "fading of faces that look to the sun"),
    ("DripAmount", "scalar", 0., 0, 1, "", "dark lines where rain runs off below a ledge"),
    ("DripTop", "scalar", 100., 0, 5000, "cm", "height above the pivot of the ledge the water runs from"),
    ("DripLength", "scalar", 60., 5, 1000, "cm", "how far the lines reach down"),
    ("WornColor", "vector", (.36, .33, .27), 0, 1, "linear", "what comes to light at a worn edge: wood under paint, metal, fresh stone"),
    ("WornRoughness", "scalar", .8, 0, 1, "", "roughness of that layer"),
    ("WornMetallic", "scalar", 0., 0, 1, "", "1 only where bare metal comes to light"),
]
DEFAULTS = {i[0]: i[2] for i in INPUTS}
CLASSES = {                                                                          # values that differ from the defaults, per class of the index
    "stone": dict(Porosity=.9, FilmStart=.35, WornColor=(.44, .40, .325), WornRoughness=.72), "plaster": dict(Porosity=1., FilmStart=.45, WornColor=(.50, .46, .38), WornRoughness=.92), "brick": dict(Porosity=1., FilmStart=.40, WornColor=(.36, .165, .095), WornRoughness=.88),
    "tile": dict(Porosity=.7, FilmStart=.30, WornColor=(.42, .20, .115), WornRoughness=.85), "tile, glazed": dict(Porosity=.1, FilmStart=0., WornColor=(.46, .34, .24), WornRoughness=.8), "wood, bare": dict(Porosity=.9, FilmStart=.40, WornColor=(.30, .215, .13), WornRoughness=.62), "wood, painted": dict(Porosity=.35, FilmStart=.15, WornColor=(.245, .185, .12), WornRoughness=.78),
    "metal, painted": dict(Porosity=.1, FilmStart=0., WornColor=(.30, .29, .275), WornRoughness=.38, WornMetallic=1.), "metal, bare": dict(Porosity=.1, FilmStart=0., WornColor=(.74, .40, .25), WornRoughness=.26, WornMetallic=1.), "cloth": dict(Porosity=1., FilmStart=.60, WornColor=(.40, .36, .28), WornRoughness=.95), "soil": dict(Porosity=1., FilmStart=.45), "wet ground": dict(Porosity=.8, FilmStart=.20), "plant": dict(Porosity=.4, FilmStart=.20),
}


# ---- arithmetic that works on numbers, arrays and shader nodes ------------------------------------------------------------------------------------------------
class S:
    """One socket of a Blender node tree with Python operators."""
    T = None
    def __init__(s, sock): s.sock = sock
    @classmethod
    def op(c, name, *a, clamp=False):
        n = c.T.nodes.new("ShaderNodeMath"); n.operation = name; n.use_clamp = clamp
        for i, x in enumerate(a):
            if isinstance(x, S): c.T.links.new(x.sock, n.inputs[i])
            else: n.inputs[i].default_value = float(x)
        return S(n.outputs[0])
    def __add__(a, b): return S.op("ADD", a, b)
    def __radd__(a, b): return S.op("ADD", b, a)
    def __sub__(a, b): return S.op("SUBTRACT", a, b)
    def __rsub__(a, b): return S.op("SUBTRACT", b, a)
    def __mul__(a, b): return S.op("MULTIPLY", a, b)
    def __rmul__(a, b): return S.op("MULTIPLY", b, a)
    def __truediv__(a, b): return S.op("DIVIDE", a, b)
    def __rtruediv__(a, b): return S.op("DIVIDE", b, a)


def node(*a): return any(isinstance(x, S) for x in a)
def sat(x): return S.op("ADD", x, 0., clamp=True) if node(x) else np.clip(x, 0., 1.)
def mx(a, b): return S.op("MAXIMUM", a, b) if node(a, b) else np.maximum(a, b)
def ab(x): return S.op("ABSOLUTE", x) if node(x) else np.abs(x)
def ex(x): return S.op("EXPONENT", x) if node(x) else np.exp(x)
def step(e, x): return S.op("GREATER_THAN", x, e) if node(x) else (np.asarray(x) > e) * 1.          # like step(edge, x) for x above the edge
def lerp(a, b, t): return a + (b - a) * t
def smooth(a, b, x): t = sat((x - a) / (b - a)); return t * t * (3. - 2. * t)
def lerp3(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))
def mul3(a, b): return tuple(p * q for p, q in zip(a, b if isinstance(b, tuple) else (b,) * 3))
def lum(c): return c[0] * .2126 + c[1] * .7152 + c[2] * .0722


def masks(I, p):
    """All masks, 0 to 1. I = inputs of the pixel: N (world normal of the mesh, z up), P (cm above the pivot and across: x, y, z), Z (world height in cm), VC (four values), ORM, Curv (1 / bevel radius in cm), Streak (see the recipe)."""
    N, P, VC = I["N"], I["P"], I["VC"]; up = N[2]; hollow = 1. - I["ORM"][0]; sun = p["SunDirection"]; m = {}
    h = (P[2] - p["UseHeight"]) / p["UseRange"]; f = P[0] / p["UseRange"]; hands, feet = ex(h * h * -1.) * sat(1. - ab(up) * 1.2), sat(up * 2. - 1.) * ex(f * f * -1.); touch = lerp(hands, feet, p["UseByFeet"])
    m["Use"] = p["UseAmount"] * touch * sat(1. - hollow * 1.5) * (1. - VC[2] * .7)
    m["Edge"] = p["EdgeWear"] * smooth(.25, 1., I["Curv"] * p["EdgeSize"]) * (.6 + .4 * touch) * sat(1. - VC[2])
    m["Sun"] = p["SunBleach"] * sat((N[0] * sun[0] + N[1] * sun[1] + N[2] * sun[2]) * 1.2) * sat(1. - VC[2])
    m["Drip"] = p["DripAmount"] * sat(1. - ab(up) * 1.5) * sat(1. - (p["DripTop"] - P[2]) / p["DripLength"]) * step(-.5, p["DripTop"] - P[2]) * I["Streak"]
    m["Rain"] = p["RainWetness"] * p["RainExposure"] * sat(up * .75 + .75) * (1. - VC[2] * .35)
    m["Tide"] = p["TideExposed"] * smooth(0., 1., (p["TideLevelZ"] + p["TideBand"] - I["Z"]) / p["TideBand"])
    m["Bare"] = smooth(.38, .72, m["Edge"] * 1.15 + m["Use"] * .30 - hollow * .8)
    m["Moss"] = sat((VC[1] + lum(I["MossBC"]) * 1.6 - .42) * 3.2) * step(.02, VC[1]) * p["MossAmount"] * (1. - m["Use"]) * (1. - m["Bare"])
    m["Wet"] = sat(mx(mx(VC[0] * p["Wetness"], m["Rain"]), m["Tide"])); m["Soak"] = sat(mx(VC[0] * p["Wetness"] * .62, mx(m["Rain"], m["Tide"]) * .95)) * p["Porosity"]; m["Film"] = sat((m["Wet"] - p["FilmStart"]) / (1. - p["FilmStart"]) * .75 + hollow * sat(up) * m["Rain"] * .5); return m


def shade(I, p):
    """(base colour, roughness, metallic, share of the normal map that is left, masks). BC and MossBC are linear RGB tuples, ORM = (occlusion, roughness, metallic or paint)."""
    ORM, VC = I["ORM"], I["VC"]; m = masks(I, p); paint = lerp(1., ORM[2], p["TintOnlyPaint"]); C = mul3(I["BC"], tuple(lerp(1., t, paint) for t in p["Tint"])); C = mul3(C, VC[3] * .42 + .78); R, M = ORM[1], ORM[2] * p["MetallicFromORM"]
    g = lum(C); C = lerp3(C, tuple((g + (c - g) * .65) * 1.25 + .008 for c in C), m["Sun"]); R = lerp(R, .85, m["Sun"] * .4 * (1. - M))                        # sun: paler, less colour, duller
    C = lerp3(C, mul3(C, lerp(.86, 1.25, M)), m["Use"]); R = lerp(R, R * .5, m["Use"])                                                                       # use: smooth; stone and wood darker, metal brighter
    C = lerp3(C, mul3(p["WornColor"], lerp(.7, 1., ORM[0])), m["Bare"]); R = lerp(R, p["WornRoughness"], m["Bare"]); M = lerp(M, p["WornMetallic"], m["Bare"])  # edges: the layer below
    C = lerp3(C, mul3(C, (.42, .36, .29)), sat(VC[2] * p["GrimeAmount"])); C = lerp3(C, mul3(C, (.50, .47, .41)), m["Drip"] * .8); R = lerp(R, .9, m["Drip"] * .4)
    C = lerp3(C, I["MossBC"], m["Moss"]); R = lerp(R, .93, m["Moss"]); M = M * (1. - m["Moss"]); C = lerp3(C, mul3(C, (.55, .60, .42)), m["Tide"] * .5)
    C = lerp3(C, mul3(C, (.36, .36, .38)), m["Soak"]); R = lerp(R, .12, m["Film"]); return C, R, M, 1. - m["Film"] * .45, m


def params(cls=None, **k): p = dict(DEFAULTS); p.update(CLASSES.get(cls, {})); p.update(k); bad = set(k) - set(DEFAULTS); assert not bad, bad; return p


def inputs_json():
    return dict(schema="orra-shader-inputs/1", vertex_colour=[dict(channel=c, holds=a, scale=b) for c, a, b in VERTEX], inputs=[dict(name=n, kind=k, default=list(d) if isinstance(d, tuple) else d, min=a, max=b, unit=u, meaning=t) for n, k, d, a, b, u, t in INPUTS], class_values={c: {k: list(v) if isinstance(v, tuple) else v for k, v in d.items()} for c, d in CLASSES.items()})


def inputs_md():
    v = lambda x: " / ".join("%g" % q for q in x) if isinstance(x, tuple) else "%g" % x; where = dict(collection="collection `MPC_BM_Weather`", scalar="instance", vector="instance, vector"); keys = ("Porosity", "FilmStart", "WornColor", "WornRoughness", "WornMetallic")
    L = ["# Shared shader inputs", "", "Written by `surface_state.py`; the same values for scripts are in `shader_inputs.json`. How they work together: `UNREAL_RECIPE.md`. Not tested in Unreal.", "", "## Vertex colours (already in all meshes)", "", "| Channel | Holds | Scale |", "|---|---|---|"] + ["| %s | %s | %s |" % q for q in VERTEX]
    L += ["", "## Inputs", "", "`Wetness` to `MossAmount` and the texture parameters `BC`, `N`, `ORM`, `H` exist already. The rest is new. All new amounts are 0 by default, so old instances keep their look.", "", "| Name | Where | Default | Range | Unit | Meaning |", "|---|---|---|---|---|---|"] + ["| `%s` | %s | %s | %g to %g | %s | %s |" % (n, where[k], v(d), a, b, u, t) for n, k, d, a, b, u, t in INPUTS]
    L += ["", "## Values per material class", "", "The class of every material is in `library/materials.csv`. Painted timber and painted iron, bare timber and bare metal differ, so wood and metal have two rows; glazed tiles have their own.", "", "| Class | " + " | ".join("`%s`" % k for k in keys) + " |", "|---" * (len(keys) + 1) + "|"] + ["| %s | %s |" % (c, " | ".join(v(d.get(k, DEFAULTS[k])) for k in keys)) for c, d in CLASSES.items()]; return "\n".join(L) + "\n"


if __name__ == "__main__":
    with open(os.path.join(HERE, "shader_inputs.json"), "w", encoding="utf-8", newline="\n") as f: json.dump(inputs_json(), f, indent=1)
    with open(os.path.join(HERE, "SHADER_INPUTS.md"), "w", encoding="utf-8", newline="\n") as f: f.write(inputs_md())
    print(len(INPUTS), "inputs,", len(CLASSES), "classes")
