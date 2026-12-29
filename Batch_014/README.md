# Batch_014 - Containers, resources and inventory props

Twenty families, rows 0381 to 0400: crates, barrels, jars, bags and cases that make a harbor town look used.

## Rules for this set

* Pivot = centre of the underside, so everything stands on z = 0. The front faces -Y (Unreal: +Y).
* **The mark on crates, barrels and seals is a ring over two waves.** It was made for this set. It is not an emblem of the story and it stands for no group in it.
* **There is no writing.** Tags and labels are blank; "this side up" and "keep dry" are pictures.
* **Two containers are really hollow:** the open crate 0383 and the open barrel 0387. Their collision is a shell of several pieces, so small physics objects can be dropped in.
* **One atlas for all minerals** (`M_BM_MineralAtlas`, 16 kinds). Do not tile or tint it as a whole.
* **Stacking steps:** 0381 stacks at 36 cm, 0396 at 31 cm. The jars of 0388 are one mesh; they do not come apart.
* Lids, latches and doors are fixed. A chest that opens for the player needs its own version with a separate lid; tell me if you want one.

## What goes together

| Use | Pieces |
|---|---|
| Quay and warehouse | 0381, 0382, 0383, 0385, 0386, 0387, with the pallet ORRA-0411 of Batch_015 |
| Wreck, flood line, backyard | 0384, 0400 |
| Pantry and shop | 0385, 0388, 0389, 0390, with the food of Batch_013 |
| Travellers and trail | 0391, 0393, 0395, 0396, 0399 |
| Post and counter | 0392, 0395 |
| Study and collection | 0396, 0397, 0398 |
| Workshop | 0394, 0400 |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0381_SmallCrate | primary | 0.61 x 0.37 x 0.36 | one-off | 6,582 | 1 | centre of the underside |
| ORRA-0382_ShippingCrate | primary | 1.62 x 1.08 x 1.13 | one-off | 26,736 | 1 | centre of the underside |
| ORRA-0383_OpenCrate | primary | 0.82 x 0.52 x 0.47 | one-off | 7,828 | 5 | centre of the underside |
| ORRA-0384_CrateDebris | primary | 1.56 x 1.16 x 0.47 | one-off | 15,538 | 2 | centre of the scatter at ground level |
| ORRA-0385_LyingCask | primary | 0.99 x 0.67 x 0.76 | one-off | 7,444 | 2 | centre of the cradle at floor level; the tap points to -X |
| ORRA-0386_BandedBarrel | primary | 0.61 x 0.57 x 0.88 | one-off | 9,658 | 1 | centre of the underside |
| ORRA-0387_OpenBarrel | primary | 0.82 x 0.91 x 0.74 | one-off | 6,632 | 12 | centre of the barrel's underside |
| ORRA-0388_StackingJars | primary | 0.65 x 0.83 x 0.79 | one-off | 32,956 | 4 | centre of the group at floor level |
| ORRA-0389_ClayAmphora | primary | 0.46 x 0.46 x 1.02 | one-off | 10,902 | 2 | centre of the stand at floor level |
| ORRA-0390_WickerHamper | primary | 0.73 x 0.48 x 0.43 | one-off | 40,338 | 1 | centre of the underside |
| ORRA-0391_DrawstringSack | primary | 0.47 x 0.39 x 0.78 | one-off | 7,244 | 1 | centre of the underside |
| ORRA-0392_SealedParcel | primary | 0.44 x 0.32 x 0.1 | one-off | 7,692 | 1 | centre of the underside |
| ORRA-0393_BlanketBundle | primary | 0.92 x 0.43 x 0.41 | one-off | 17,806 | 2 | centre of the frame at ground level |
| ORRA-0394_ToolCaddy | primary | 0.58 x 0.27 x 0.32 | one-off | 7,092 | 2 | centre of the underside |
| ORRA-0395_LeatherSatchel | primary | 0.37 x 0.17 x 0.43 | one-off | 12,900 | 1 | centre of the underside |
| ORRA-0396_EquipmentCase | primary | 0.81 x 0.45 x 0.31 | one-off | 13,308 | 1 | centre of the underside |
| ORRA-0397_SpecimenJar | primary | 0.14 x 0.13 x 0.29 | one-off | 3,674 | 1 | centre of the underside |
| ORRA-0398_MineralTray | primary | 0.6 x 0.51 x 0.09 | one-off | 7,046 | 1 | centre of the underside |
| ORRA-0399_SupplyRoll | primary | 0.97 x 0.27 x 0.3 | one-off | 9,234 | 1 | centre underneath, the roll lies along X |
| ORRA-0400_SalvageBin | primary | 0.95 x 0.58 x 0.56 | one-off | 14,528 | 2 | centre of the underside |

### Notes per asset

* **ORRA-0381_SmallCrate**: Nailed pine crate with closed lid and rope handles, 0.56 x 0.36 m, 0.36 m high, stackable. The branded mark, a ring over two waves, is our own.
* **ORRA-0382_ShippingCrate**: Freight crate with braced frame, three skids for a lifting bar, iron corner plates and two iron straps, 1.62 x 1.08 m, 1.13 m high. Branded marks on the two ends: ring over waves on -X, this side up and keep dry on +X. No writing.
* **ORRA-0383_OpenCrate**: Slatted crate without a lid, 0.78 x 0.52 m, 0.47 m high, empty apart from packing straw; the top board of one end is snapped. The collision is hollow, so small physics objects stay inside.
* **ORRA-0384_CrateDebris**: Remains of one pine crate on 1.5 x 1.2 m: a corner that still stands, eight broken boards with torn ends, splinters, bent nails and straw. Only the standing corner has collision; boards on the ground are walked over.
* **ORRA-0385_LyingCask**: Oak cask of about 230 litres lying in a cradle, 1.0 x 0.68 m, 0.76 m high, with a bung on top and a brass tap. The standing rain barrel is ORRA-0250, the flour tub ORRA-0373.
* **ORRA-0386_BandedBarrel**: Straight painted supply barrel with seven iron bands, a lid held by three toggle clamps and two drop handles, 0.57 m wide, 0.87 m high. For goods that must stay dry.
* **ORRA-0387_OpenBarrel**: Open tub with real inside walls, two long staves as handles, a copper dipper inside and the lid leaning in front, 0.63 m wide, 0.74 m high. The collision is a ring of ten pieces, so things can be dropped in.
* **ORRA-0388_StackingJars**: Nine storage jars. The ring on each lid holds the foot of the next jar, so they stack: three stacks up to 0.78 m high and a small open one with its lid. 0.62 x 0.80 m in plan. The water jar ORRA-0244 is larger and single.
* **ORRA-0389_ClayAmphora**: Two-handled clay amphora with a pointed foot in an iron stand, 1.02 m high, 0.5 m wide at the feet. Cork, tied cloth cover and a slip line of waves, which is our own ornament.
* **ORRA-0390_WickerHamper**: Travelling hamper with a hinged wicker lid, two leather straps and two side handles, 0.70 x 0.47 m, 0.43 m high. All rods are modelled. The laundry basket ORRA-0320 is round and open.
* **ORRA-0391_DrawstringSack**: Standing sea bag of sailcloth, tied with a cord, 0.78 m high, with a leather carrying strap and a sewn patch of waxed canvas. The lying jute sacks of ORRA-0368 are a different shape.
* **ORRA-0392_SealedParcel**: Flat parcel in brown paper with folded ends, cord with a bow, a wax seal with our ring over waves and a blank label, 43 x 30 cm, 8 cm thick.
* **ORRA-0393_BlanketBundle**: Three rolled blankets strapped on a carrying frame, 0.92 x 0.42 m, 0.4 m high, with a leather carrying handle. Real spirals at both ends. The single reed mat is ORRA-0303.
* **ORRA-0394_ToolCaddy**: Open wooden tool carrier, 0.56 x 0.27 m, 0.32 m high, with hammer, mallet, pliers, chisel, file, twine, nails and nuts. The tools belong to the same family of shapes as the workshop batch.
* **ORRA-0395_LeatherSatchel**: Leather shoulder bag with a flap, two buckled straps and a carrying strap that stands up behind it, 0.37 x 0.13 m, 0.25 m high (0.43 m with the strap). The flap is sewn to the back; below it a flat pocket holds three sheets of paper. Stitches are modelled. It stands upright by itself.
* **ORRA-0396_EquipmentCase**: Case covered in waxed canvas with wooden battens, brass corners, two lever latches, a leather gasket and a blank label under two brass strips, 0.76 x 0.44 m, 0.31 m high. Closed; the lid does not open.
* **ORRA-0397_SpecimenJar**: Collector's jar with turned lid, cord and blank tag, 13 cm wide, 29 cm high, with a spiral shell and three dry sprigs on a wooden disc. The glass is a separate slot (M_BM_LampGlass, translucent): use the fallback mesh for that part, not Nanite.
* **ORRA-0398_MineralTray**: Tray with 24 fields and 39 rock and ore samples of 16 kinds from one atlas (M_BM_MineralAtlas), blank labels, brass handles, a magnifier in front. 0.60 x 0.40 m. The names of the kinds in the code are plain geology and carry no story.
* **ORRA-0399_SupplyRoll**: Supply roll wrapped in waxed canvas, three double cord ties with knots, folded ends, leather handle and a blank tag. 0.95 m long, 0.26 m thick. The open sailcloth roll ORRA-0331 is unwrapped.
* **ORRA-0400_SalvageBin**: Iron-strapped bin with sorted salvage: three gears, a copper pipe with a flange, a hand wheel, a spring, a dead gauge, bars and bolts, with blank tags. 0.95 x 0.57 m, 0.57 m high. The parts are fixed. For the electrical goods of the town see Batch_010.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_MineralAtlas | 0.48 | 1024 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_WrapPaper | 0.5 | 512 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 7 passed clean, 13 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0381_SmallCrate: texel_density: M_BM_RopeFibre: 2.62x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies
* ORRA-0383_OpenCrate: texel_density: M_BM_RopeFibre: 2.54x the density its 0.125 m tile implies
* ORRA-0386_BandedBarrel: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-0388_StackingJars: texel_density: M_BM_RopeFibre: 4.75x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.179x the density its 0.6 m tile implies
* ORRA-0389_ClayAmphora: texel_density: M_BM_RopeFibre: 4.96x the density its 0.125 m tile implies
* ORRA-0390_WickerHamper: texel_density: M_BM_RopeFibre: 4.82x the density its 0.125 m tile implies
* ORRA-0391_DrawstringSack: texel_density: M_BM_RopeFibre: 3.3x the density its 0.125 m tile implies
* ORRA-0392_SealedParcel: texel_density: M_BM_RopeFibre: 5.26x the density its 0.125 m tile implies
* ORRA-0393_BlanketBundle: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies
* ORRA-0394_ToolCaddy: uv_area: 52 of 7092 triangles (0.73%) have no UV area
* ORRA-0394_ToolCaddy: texel_density: M_BM_RopeFibre: 4.53x the density its 0.125 m tile implies
* ORRA-0397_SpecimenJar: texel_density: M_BM_RopeFibre: 5.49x the density its 0.125 m tile implies
* ORRA-0399_SupplyRoll: texel_density: M_BM_RopeFibre: 3.42x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.179x the density its 0.6 m tile implies
* ORRA-0400_SalvageBin: uv_area: 124 of 14528 triangles (0.85%) have no UV area
* ORRA-0400_SalvageBin: texel_density: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision and materials are untested there.
* `ORRA-0390` has 40,300 triangles because the wicker is woven rods, not a picture, and `ORRA-0388` has 33,000. Fine with Nanite, heavy without it.
* The glass of the jar 0397 is translucent (`M_BM_LampGlass`). Nanite does not draw translucent parts; use the fallback mesh for that slot.
* The spiral shell in 0397 and the stones in 0398 are simple shapes. They hold up at arm's length, not in a full-screen inspection view.
* The debris 0384 has collision only on the corner that still stands. Boards on the ground are walked over.
* Thin cords use a finer rope scale than the rest of the kit (the validator notes this as texel density). That is intended: a 5 mm cord has thinner strands than a mooring line.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0395_LeatherSatchel`: the flap is now sewn to the back, goes over the top and hangs down in front with a stitched edge; before, it lay on the bag as a loose sheet with the papers standing through it. The papers now stand in a flat pocket on the back. Origin, size, connection points, collision and material names are unchanged.
* `0387_OpenBarrel`: on the two staves with a handle hole, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the label of `0381_SmallCrate` (16 mm) and the scrap in `0400_SalvageBin`, which comes to rest on what lies below it (9 to 20 mm). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0381_SmallCrate` 9 mm shorter, `0400_SalvageBin` 14 mm lower.
