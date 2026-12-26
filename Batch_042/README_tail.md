## Where they go
| Place | Surfaces |
|---|---|
| Harbour | `LimestoneRockFaced`, `WharfDeckHeavy`, `IronHullPlates`, `HawserCableLaid`, `RopePlaited`, `SailclothPatched`, `StormBeachCobbles` |
| Streets and yards | `CobbleArcsWet`, `PebblePavingWet`, `PlasterLostFields`, `ClayBarrelRoof`, `DecalDampRising`, `DecalCrackStepped` |
| Pump hall and baths | `CopperStandingSeam`, `CeramicReliefTile`, `CeramicScales`, `CopperHammered`, `IronFlaked` |
| Rooms | `PlasterLimewash`, `OakPlankWorn`, `PaintCrackled`, `DecalScuffsFine`, `DecalCrazingFine` |
| Farm and paths | `FarmLaneRuts`, `SoilTilth`, `FlagstonePathLarge`, `PitchedStonePath`, `PeaGravelShells`, `DecalFootTrack` |
| River and cliffs | `MudflatRills`, `SiltWormCasts`, `CliffThickBeds`, `CliffLaminae`, `DecalMossBlanket` |

## Surfaces with a direction
Up stays up on `ClayPlainTiles`, `ClayBarrelRoof`, `WeatherboardPaint`, `CopperStandingSeam`, `CopperHammered`, `CliffThickBeds`, `CliffLaminae`, `IronHullPlates` and on the four decals marked above. `FarmLaneRuts` and `WharfDeckHeavy` run left to right, `SoilTilth` runs up and down.

## Pictures
`previews/<name>.png` shows the sample panel, `<name>_detail.png` a close view. The white figure and the cube are for scale only and stand only next to the larger panels.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. Missing texture sets are drawn first; all of them together take about half an hour on four processor cores.

## Tests
* **Re-import:** all 40 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Seams:** every map was compared at its left and right and at its top and bottom edge. All 32 surfaces join without a step. Of the 8 decals, three do not join from top to bottom (`DecalDampRising`, `DecalDripsSalt`, `DecalMossBlanket`): they run out towards one side on purpose and must not be stacked vertically.

## Known weak points
* Nothing here has been seen in Unreal: scale, displacement, decals and materials are untested there.
* **Large areas show the repeat.** Marks such as the wet corners in `CobbleArcsWet`, the patches in `PlasterLostFields` and the driftwood in `StormBeachCobbles` are found again after two tiles. Break them up with vertex colour, decals or a second scale.
* **The sample panels repeat, on purpose.** Fine panels of the same size are the same board with another material. They are test boards, not modelled objects. The manifest marks them `material_sample`, the decal cards `decal_card`.
* **Relief of more than about 5 cm looks wrong at grazing angles without displacement:** `LimestoneRockFaced`, `ClayBarrelRoof`, `CliffThickBeds`, `StormBeachCobbles`. The outline of a wall stays straight. Near the player use modelled pieces.
* The rope maps are flat pictures of parallel turns, not a rope. Put them on a tube.
* The foot prints in `DecalFootTrack` are the same in every tile.
