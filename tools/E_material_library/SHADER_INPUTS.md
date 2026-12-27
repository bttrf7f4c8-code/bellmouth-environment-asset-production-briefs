# Shared shader inputs

Written by `surface_state.py`; the same values for scripts are in `shader_inputs.json`. How they work together: `UNREAL_RECIPE.md`. Not tested in Unreal.

## Vertex colours (already in all meshes)

| Channel | Holds | Scale |
|---|---|---|
| R | wetness | 0 dry to 1 always wet: splash zone, below a spout, ground line at the water |
| G | moss and other growth | 0 none to 1 thick |
| B | grime and hollows | 0 open face to 1 deep joint; also means: hands and sun do not get there |
| A | random number per stone, board or piece | 0 to 1, brightness x 0.78 to 1.20 |

## Inputs

`Wetness` to `MossAmount` and the texture parameters `BC`, `N`, `ORM`, `H` exist already. The rest is new. All new amounts are 0 by default, so old instances keep their look.

| Name | Where | Default | Range | Unit | Meaning |
|---|---|---|---|---|---|
| `Wetness` | collection `MPC_BM_Weather` | 1 | 0 to 1 |  | strength of the painted wetness (vertex colour R) |
| `RainWetness` | collection `MPC_BM_Weather` | 0 | 0 to 1 |  | rain now: 0 dry, 0.5 damp, 1 soaked with a film of water |
| `TideLevelZ` | collection `MPC_BM_Weather` | 0 | -100000 to 100000 | cm | world height of the water when it last stood high |
| `SunDirection` | collection `MPC_BM_Weather` | 0.667 / 0.592 / 0.452 | -1 to 1 |  | unit vector TO the sun of the level. The default is the sun of the preview pictures; set it from the level |
| `Tint` | instance, vector | 1 / 1 / 1 | 0 to 4 | linear | colour of tinted slots (shared/MATERIAL_TINTS.csv) |
| `TintOnlyPaint` | instance | 0 | 0 to 1 |  | 1: tint only where ORM.b (paint mask) is 1 |
| `MetallicFromORM` | instance | 1 | 0 to 1 |  | 0 for painted timber, whose ORM.b is the paint mask |
| `TileSize` | instance | 100 | 1 to 3200 | cm | for world-aligned use only; the meshes already carry the scale in their UVs |
| `GrimeAmount` | instance | 0.55 | 0 to 1 |  | darkening of the hollows (vertex colour B) |
| `MossAmount` | instance | 1 | 0 to 1 |  | strength of the growth (vertex colour G) |
| `Porosity` | instance | 1 | 0 to 1 |  | how much the material darkens when it soaks: 1 stone, earth, cloth; 0.1 metal and glaze |
| `FilmStart` | instance | 0 | 0 to 0.9 |  | wetness at which the surface starts to shine. Porous materials first darken, then shine |
| `RainExposure` | instance | 1 | 0 to 1 |  | 0 indoors and under a deep roof |
| `TideExposed` | instance | 0 | 0 to 1 |  | 1 for quay walls, piles, steps and rocks that the tide reaches |
| `TideBand` | instance | 120 | 1 to 1000 | cm | height above TideLevelZ over which the wet fades out |
| `UseAmount` | instance | 0 | 0 to 1 |  | polish by hands or feet |
| `UseByFeet` | instance | 0 | 0 to 1 |  | 0: hands on upright faces, 1: feet on upward faces |
| `UseHeight` | instance | 105 | 0 to 300 | cm | hands: height above the pivot where people touch |
| `UseRange` | instance | 35 | 5 to 300 | cm | hands: half height of the band; feet: half width of the path, which runs through the pivot towards the front (local Y) |
| `EdgeWear` | instance | 0 | 0 to 1 |  | knocked and rubbed edges |
| `EdgeSize` | instance | 1.2 | 0.1 to 10 | cm | bevel radius that counts as an edge |
| `SunBleach` | instance | 0 | 0 to 1 |  | fading of faces that look to the sun |
| `DripAmount` | instance | 0 | 0 to 1 |  | dark lines where rain runs off below a ledge |
| `DripTop` | instance | 100 | 0 to 5000 | cm | height above the pivot of the ledge the water runs from |
| `DripLength` | instance | 60 | 5 to 1000 | cm | how far the lines reach down |
| `WornColor` | instance, vector | 0.36 / 0.33 / 0.27 | 0 to 1 | linear | what comes to light at a worn edge: wood under paint, metal, fresh stone |
| `WornRoughness` | instance | 0.8 | 0 to 1 |  | roughness of that layer |
| `WornMetallic` | instance | 0 | 0 to 1 |  | 1 only where bare metal comes to light |

## Values per material class

The class of every material is in `library/materials.csv`. Painted timber and painted iron, bare timber and bare metal differ, so wood and metal have two rows; glazed tiles have their own.

| Class | `Porosity` | `FilmStart` | `WornColor` | `WornRoughness` | `WornMetallic` |
|---|---|---|---|---|---|
| stone | 0.9 | 0.35 | 0.44 / 0.4 / 0.325 | 0.72 | 0 |
| plaster | 1 | 0.45 | 0.5 / 0.46 / 0.38 | 0.92 | 0 |
| brick | 1 | 0.4 | 0.36 / 0.165 / 0.095 | 0.88 | 0 |
| tile | 0.7 | 0.3 | 0.42 / 0.2 / 0.115 | 0.85 | 0 |
| tile, glazed | 0.1 | 0 | 0.46 / 0.34 / 0.24 | 0.8 | 0 |
| wood, bare | 0.9 | 0.4 | 0.3 / 0.215 / 0.13 | 0.62 | 0 |
| wood, painted | 0.35 | 0.15 | 0.245 / 0.185 / 0.12 | 0.78 | 0 |
| metal, painted | 0.1 | 0 | 0.3 / 0.29 / 0.275 | 0.38 | 1 |
| metal, bare | 0.1 | 0 | 0.74 / 0.4 / 0.25 | 0.26 | 1 |
| cloth | 1 | 0.6 | 0.4 / 0.36 / 0.28 | 0.95 | 0 |
| soil | 1 | 0.45 | 0.36 / 0.33 / 0.27 | 0.8 | 0 |
| wet ground | 0.8 | 0.2 | 0.36 / 0.33 / 0.27 | 0.8 | 0 |
| plant | 0.4 | 0.2 | 0.36 / 0.33 / 0.27 | 0.8 | 0 |
