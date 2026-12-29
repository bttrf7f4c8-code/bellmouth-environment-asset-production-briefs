# Batch_007 - Trees, woody vegetation and ground cover

Forty plants for a moist, temperate coast in permanent low light. All are opaque geometry: real leaves, needles and blades instead of transparent cards,
because Nanite handles that better.

## Rules for this set

* **+X is the sun side.** The sun never moves in Bellmouth, so trees lean, leaf out and flower towards it, and moss sits on the dark side.
  Turn local +X towards the sun (for `ORRA-0161_WindShapedOak`: +X is downwind). Small random turns of up to 25 degrees look natural, a full random turn does not.
* Pivot = stem centre at ground level. Stems and roots go a little below ground, so gentle slopes need no correction.
* Every plant was grown on its own. There are no recoloured or rescaled copies among them. Use scale 0.9 to 1.1 for variety.
* All leaves share one 2K atlas (`M_BM_FoliageAtlas`), trunks use three 1K barks. The whole batch needs four new texture sets.
* Trunks have collision hulls. Leaves, shrubs and ground cover have none, except the hedge and the thorn bush, which block the player.
* Wind data is in the second UV set. The material recipe is in `UNREAL_IMPORT.md`, section 4b.
* Names describe a shape, not a real species.

## Where they belong

| Place | Plants |
|---|---|
| First row behind the shore | 0161, 0164, 0181, 0187 |
| Streets, yards, terraces | 0163, 0166, 0167, 0175, 0180, 0188, 0196, 0197 |
| Meadows and field edges | 0162, 0168, 0174, 0191, 0192, 0193, 0195, 0200 |
| Streams, ponds, marsh | 0170, 0171, 0182, 0186, 0200 |
| Dark sides and forest | 0165, 0173, 0179, 0184, 0185, 0189 |
| Rocky slopes | 0172, 0183, 0190, 0194 |
| Dead wood and ground detail | 0169, 0176, 0177, 0178, 0198, 0199 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0161_WindShapedOak | primary | 6.28 x 4.6 x 4.39 | one-off | 80,320 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0162_MatureBroadOak | primary | 12.56 x 12.12 x 11.5 | one-off | 174,722 | 7 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0163_OakSapling | primary | 1.32 x 1.25 x 2.75 | one-off | 18,935 | 0 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0164_TwistedSaltPine | primary | 5.29 x 4.59 x 6.24 | one-off | 65,811 | 6 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0165_TallNarrowSpruce | primary | 3.22 x 3.28 x 12.07 | one-off | 132,733 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0166_OrchardTree | primary | 4.04 x 4.13 x 4.38 | one-off | 60,145 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0167_PollardStreetTree | primary | 4.1 x 4.29 x 5.5 | one-off | 34,180 | 2 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0168_LowSpreadingTree | primary | 9.33 x 8.35 x 4.77 | one-off | 109,269 | 3 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0169_StandingSnag | primary | 3.52 x 3.78 x 7.4 | one-off | 11,140 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0170_LeaningWillow | primary | 6.38 x 6.05 x 7.1 | one-off | 74,298 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0171_WetlandShrub | primary | 2.14 x 2.37 x 2.23 | one-off | 18,776 | 0 | centre of the root stool at ground level |
| ORRA-0172_DwarfConifer | primary | 1.94 x 1.79 x 1.39 | one-off | 28,827 | 0 | centre of the root stool at ground level |
| ORRA-0173_PaleShadeTree | primary | 4.36 x 4.25 x 8.51 | one-off | 63,029 | 7 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0174_SunwardTree | primary | 6.31 x 5.61 x 7.48 | one-off | 97,167 | 5 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0175_FruitBranch | primary | 1.53 x 0.77 x 0.43 | one-off | 9,215 | 0 | cut end of the branch, +X = growing direction |
| ORRA-0176_FallenLog | primary | 5.97 x 1.02 x 1.09 | one-off | 12,160 | 4 | middle of the log at ground level, log lies along X |
| ORRA-0177_RootNetwork | primary | 4.42 x 4.5 x 0.59 | one-off | 14,411 | 20 | centre of the root crown at ground level |
| ORRA-0178_StumpFungi | primary | 1.73 x 1.86 x 0.89 | one-off | 9,370 | 1 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0179_ThinBirch | primary | 3 x 2.99 x 8.59 | one-off | 29,737 | 4 | centre of the trunk at ground level (z = 0); the stem goes about 0.3 m below ground |
| ORRA-0180_WindbreakHedge_2m | primary | 2.25 x 1.23 x 2.05 | 2 x 0 x 0 | 49,746 | 1 | centre line of the hedge at ground level, start of the 2 m module |
| ORRA-0181_CoastalGrass | primary | 0.76 x 0.68 x 0.39 | one-off | 1,050 | 0 | centre of the clump at ground level |
| ORRA-0182_RiverGrass | primary | 1.68 x 1.69 x 1.66 | one-off | 2,496 | 0 | centre of the clump at ground level |
| ORRA-0183_DryGrassTuft | primary | 0.86 x 0.89 x 0.68 | one-off | 1,254 | 0 | centre of the clump at ground level |
| ORRA-0184_BroadleafShade | primary | 0.77 x 0.8 x 0.35 | one-off | 700 | 0 | centre of the clump at ground level |
| ORRA-0185_WoodlandFern | primary | 1.26 x 1.34 x 0.62 | one-off | 9,945 | 0 | centre of the clump at ground level |
| ORRA-0186_ReedCluster | primary | 1.28 x 1.34 x 2.59 | one-off | 4,354 | 0 | centre of the clump at the waterline; stems go 0.25 m below it |
| ORRA-0187_SaltSucculent | primary | 0.38 x 0.42 x 0.07 | one-off | 11,762 | 0 | centre of the clump at ground level |
| ORRA-0188_FloweringCreeper | primary | 0.95 x 0.91 x 0.07 | one-off | 6,143 | 0 | centre of the clump at ground level |
| ORRA-0189_MossCushions | primary | 0.76 x 0.69 x 0.15 | one-off | 8,015 | 0 | centre of the clump at ground level |
| ORRA-0190_LichenOverlay | primary | 1.34 x 0.89 x 0.25 | one-off | 3,330 | 0 | centre of the patch, z = 0 = surface of the rock it lies on |
| ORRA-0191_DockPlant | primary | 0.71 x 0.83 x 0.88 | one-off | 3,891 | 0 | centre of the clump at ground level |
| ORRA-0192_RedWildflowers | primary | 0.45 x 0.47 x 0.41 | one-off | 1,895 | 0 | centre of the clump at ground level |
| ORRA-0193_CreamMeadowTuft | primary | 0.64 x 0.6 x 0.63 | one-off | 4,397 | 0 | centre of the clump at ground level |
| ORRA-0194_PurpleHillFlowers | primary | 0.37 x 0.43 x 0.45 | one-off | 4,072 | 0 | centre of the clump at ground level |
| ORRA-0195_SpinyShrub | primary | 1.34 x 1.34 x 1.24 | one-off | 5,923 | 1 | centre of the clump at ground level |
| ORRA-0196_WallIvyStrand | primary | 1.01 x 0.2 x 2.08 | one-off | 7,835 | 0 | top edge of the wall: wall face is y = 0 facing -Y, z = 0 = wall top |
| ORRA-0197_RailingVine_2m | primary | 2.05 x 0.21 x 0.63 | 2 x 0 x 0 | 7,302 | 0 | start of the rail at ground level; rail axis is y = 0, z = 0.95 |
| ORRA-0198_LeafLitterPatch | primary | 1.32 x 1.27 x 0.06 | one-off | 4,042 | 0 | centre of the patch at ground level |
| ORRA-0199_TwigScatter | primary | 1.58 x 1.18 x 0.06 | one-off | 3,450 | 0 | centre of the patch at ground level |
| ORRA-0199_TwigScatter_Stick70 | companion | 0.71 x 0.26 x 0.05 | one-off | 369 | 0 | middle of the stick at ground level, along X |
| ORRA-0199_TwigScatter_Stick40 | companion | 0.4 x 0.16 x 0.04 | one-off | 197 | 0 | middle of the stick at ground level, along X |
| ORRA-0200_WetMeadowPatch | primary | 2.11 x 2.05 x 0.92 | one-off | 9,410 | 0 | centre of the patch at ground level |

### Notes per asset

* **ORRA-0161_WindShapedOak**: Sheared by the sea wind: it blows along +X, so turn the low side (-X) to the water. Crown 5.5 m long, starts 1.3 m above ground.
* **ORRA-0162_MatureBroadOak**: Landmark tree: crown about 12 m wide, 11 m high, first limbs at 2.6 m. Give it a square or a crossroads of its own.
* **ORRA-0163_OakSapling**: 2.5 m high, leaves have real lobed outlines. No collision: too thin to stop a player.
* **ORRA-0164_TwistedSaltPine**: Twisted trunk, needles in flat pads at 4 to 5.5 m. Stands salt spray: first row behind the shore.
* **ORRA-0165_TallNarrowSpruce**: Slim, 11.8 m high, crown 3.2 m wide with branches down to 0.6 m. 3199 needle twigs.
* **ORRA-0166_OrchardTree**: Open vase form of a pruned orchard tree, 4 m high, picking height from 1.3 m, 92 fruits. Plant on a 4.5 m grid.
* **ORRA-0167_PollardStreetTree**: Street tree cut back to six knuckles every few years. Clear stem 2.6 m: carts and people pass under it. Crown 4.2 m wide, 5.2 m high, trunk needs a 0.8 m tree pit.
* **ORRA-0168_LowSpreadingTree**: Wide flat crown, 9 m across and only 4.4 m high, long near-horizontal limbs from 1.3 m. Good over a bench or a low wall.
* **ORRA-0169_StandingSnag**: Dead for many years: silver wood, last bark on the lower half, 7 m high with a broken top, three shelf fungi. No leaves, no wind needed.
* **ORRA-0170_LeaningWillow**: Leans 1.8 m towards +X: put the trunk on the bank and let +X hang over the water. Curtain ends 0.5 to 1.3 m above ground level.
* **ORRA-0171_WetlandShrub**: Eleven stems from one mossy stool, 2.1 m high. Sits at the waterline: sink it up to 0.1 m. No collision, players push through.
* **ORRA-0172_DwarfConifer**: Creeping hillside form, 1.25 m high and 1.9 m wide, blue-green. Works on slopes up to 30 degrees: the first 0.1 m of stem is below ground.
* **ORRA-0173_PaleShadeTree**: Shade tree of the dark side of hills: leaves lie flat in six layers with clear air between them. Pale bark reads well in cool shadow. 8.2 m high.
* **ORRA-0174_SunwardTree**: Turn local +X to the fixed sun. The crown grew only on that side; the dark side keeps three dead mossy stubs. 7 m high, reaches 5 m sunward.
* **ORRA-0175_FruitBranch**: 1.5 m branch with 21 fruits: push the cut end into a trunk, hang it over a wall or lay it on a market table. Not a whole tree.
* **ORRA-0176_FallenLog**: 6 m long, hollow at the -X end, moss on top, nine shelf fungi on the -Y side. 0.65 m high: the player can climb or jump it.
* **ORRA-0177_RootNetwork**: For banks and worn paths where soil has washed away, 4.5 m across. Stand a tree with a trunk radius of 0.25 to 0.40 m on the crown (its flat dark top is meant to be covered). Outer ends dive 0.1 m under ground.
* **ORRA-0178_StumpFungi**: Sawn stump 0.57 m high with 17 shelf fungi, moss at the foot. Seat height, flat top.
* **ORRA-0179_ThinBirch**: Thin, open crown that lets the low sun through; plant in groups of three to seven. 8.3 m high, trunk 0.19 m.
* **ORRA-0180_WindbreakHedge_2m**: Clipped windbreak, 2 m module along X, 1.9 m high, 1.2 m deep with leaves. Leaves reach up to 0.15 m past both ends on purpose, so neighbours grow into each other. A dark core blocks the view through it. Blocks the player.
* **ORRA-0181_CoastalGrass**: Default grass of the coast, 0.38 m high. Lean it with the wind in the material, not by tilting the mesh.
* **ORRA-0182_RiverGrass**: Bank grass 1.3 to 1.6 m high with nine open seed heads. Hides feet and knees.
* **ORRA-0183_DryGrassTuft**: Straw-coloured tuft for sunny, stony slopes, 0.65 m high. Mix 1 to 4 with the coastal grass, do not cover whole fields with it.
* **ORRA-0184_BroadleafShade**: Ribbed leaves up to 0.26 m long, for damp shade under trees and north walls. 0.32 m high, 0.8 m wide.
* **ORRA-0185_WoodlandFern**: Twelve arching fronds and three young rolled ones, 0.6 m high, 1.3 m wide. For moist shade.
* **ORRA-0186_ReedCluster**: Reed bed clump up to 2.3 m, brown seed heads, 0.6 m wide at the foot. The plain blades in ORRA-0155 are lower and have no heads.
* **ORRA-0187_SaltSucculent**: Fleshy finger leaves with red edges on creeping red stems, 7 cm high, 0.4 m wide. For quay cracks and rock ledges inside the spray zone.
* **ORRA-0188_FloweringCreeper**: Flat mat, 0.95 m wide, up to 8 cm high, 26 small cream flowers. Fills gaps between paving and along wall feet.
* **ORRA-0189_MossCushions**: Nine cushions up to 9 cm high with fine red-brown spore stalks. Flat underneath: sink 1 to 2 cm into rock, wall foot or stump.
* **ORRA-0190_LichenOverlay**: Shallow stone cap (1.2 x 0.9 m, 8 cm high) with 30 raised lichen rosettes in grey-green and ochre. Press it onto boulders, wall tops or the kit's rocks; the rim dives 0.1 m under the surface. Keep it within 25 degrees of level.
* **ORRA-0191_DockPlant**: Wayside plant with red veins and three rust-brown seed stalks, 0.88 m high. Edges of fields, docks and yards.
* **ORRA-0192_RedWildflowers**: Ten muted red flowers and three buds on thin stalks, faces turned to the fixed sun (+X), 0.4 m high. Use in small drifts.
* **ORRA-0193_CreamMeadowTuft**: Meadow grass with eight flat cream flower heads, 0.6 m high.
* **ORRA-0194_PurpleHillFlowers**: Low hillside plant with 16 dull purple flower spikes, 0.45 m high. Plant in patches of 10 to 40 on slopes.
* **ORRA-0195_SpinyShrub**: Tangled thorn bush, 1.1 m high, 1.3 m wide, few leaves: reads as an outline against the low sun. Blocks the player; use it instead of an invisible wall.
* **ORRA-0196_WallIvyStrand**: Seven strands hang up to 2 m down a wall that faces -Y (Unreal: +Y). Stems root 0.1 m behind the wall face. Not a climber: hang it from wall tops, balconies and window boxes.
* **ORRA-0197_RailingVine_2m**: Three stems wind round a rail of up to 6 cm thickness at 0.95 m height, seven shoots hang down. The rail itself is not included. Stems meet at both ends of the 2 m module; for other rail heights move it up or down.
* **ORRA-0198_LeafLitterPatch**: 250 curled leaves of two shapes in a loose 1.3 m patch, thinning out to the edge, plus a few twigs. Overlap patches at random angles; no ground plane included.
* **ORRA-0199_TwigScatter**: 21 broken twigs in a loose 1.4 m patch. Companions: two single sticks for hand placement.
* **ORRA-0199_TwigScatter_Stick70**: Companion of ORRA-0199, light enough for a physics prop (add a capsule).
* **ORRA-0199_TwigScatter_Stick40**: Companion of ORRA-0199, light enough for a physics prop (add a capsule).
* **ORRA-0200_WetMeadowPatch**: Round mixed patch, 2 m wide: 17 grass tufts, four docks, 20 small flowers, rush stems, low leaves. Overlap by a third and turn at random. No ground included; the plants of ORRA-0181 to 0194 can be mixed in.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale | 1.0 | 1024 px |  |
| M_BM_BarkPlated | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 32 passed clean, 10 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0163_OakSapling: normals: 0 zero-length/non-finite, 2.43% of corners oppose their face
* ORRA-0166_OrchardTree: uv_area: 368 of 60145 triangles (0.61%) have no UV area
* ORRA-0171_WetlandShrub: normals: 0 zero-length/non-finite, 2.24% of corners oppose their face
* ORRA-0173_PaleShadeTree: normals: 0 zero-length/non-finite, 1.10% of corners oppose their face
* ORRA-0174_SunwardTree: normals: 0 zero-length/non-finite, 1.52% of corners oppose their face
* ORRA-0175_FruitBranch: uv_area: 315 of 9215 triangles (3.42%) have no UV area
* ORRA-0183_DryGrassTuft: normals: 0 zero-length/non-finite, 2.15% of corners oppose their face
* ORRA-0188_FloweringCreeper: uv_area: 52 of 6143 triangles (0.85%) have no UV area
* ORRA-0192_RedWildflowers: uv_area: 26 of 1895 triangles (1.37%) have no UV area
* ORRA-0197_RailingVine_2m: pivot: origin is 0.397 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* No plant has been seen in Unreal. Nanite with thousands of loose leaves is the largest cost risk of the whole kit so far: test one oak, then a group of twenty.
* Ground cover pieces have 0.3k to 12k triangles. That is fine under Nanite, but too heavy without it. If Nanite foliage is off, build two extra LODs in Unreal.
* `ORRA-0162_MatureBroadOak` is the heaviest mesh. Place it as a landmark, not as a forest.
* Leaves are slightly larger than in nature, so fewer are needed. Close to the lowest branches this shows.
* The three barks have no height map. Close-ups rely on the normal map.
* No autumn, bare or snow versions. Those are later catalog variants.
* Wind values in the material recipe are a starting point from theory.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0176_FallenLog`: the hollow and broken ends are closed between bark and wood; before, one could look behind the bark. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the loose twigs of `0163_OakSapling`, `0195_SpinyShrub` and `0199_TwigScatter` start on a branch or lie on the ground (9 to 32 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0163_OakSapling` 6 mm less deep and 10 mm lower.
