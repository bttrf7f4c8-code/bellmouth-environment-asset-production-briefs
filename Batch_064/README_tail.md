## Where they go
| Place | Surfaces |
|---|---|
| Harbour | `LimestoneRainWet`, `PlanksRainSoaked`, `ShingleTideWet`, `LimestoneHoneycomb`, `CopperSeaCrust`, `IronPittedBulkhead`, `RopeFrayedGrey`, `CopperRivetedPatches`, `RopeServedSpliced`, `DecalLimewashOverDamp` |
| Streets and yards | `PlasterRainSoaked`, `CobblesRainPooled`, `DecalWetMudPrints`, `PlasterMineralBloom`, `CobblesWornLoaves`, `DecalThresholdWear`, `PlasterPatchedFields`, `CobblesRelaidPatch`, `DecalCrackPointed` |
| Pump hall, fish market, baths | `CopperRainStreaked`, `IronPanelRainWet`, `GlazedTileRainBeads`, `GlazedTileCrazedOld`, `IronPanelRepainted`, `GlazedTileReplaced` |
| Roofs | `ClayRoofMossWet`, `ClayRoofLichened`, `DecalMossDryRings`, `ClayRoofRepaired` |
| Farm, garden and paths | `SoilRainPuddled`, `StonePathDamp`, `SoilBeatenFloor`, `StonePathWornHollow`, `SoilPatchedStraw`, `StonePathReset`, `ShingleRakedWalk` |
| River and cliffs | `SiltWaterFilm`, `CliffSeepage`, `DecalCrackWeeping`, `MudCrackedSalted`, `ShingleBeachrock`, `CliffMineralVeins`, `SiltRakedLanding`, `CliffStabilised`, `DecalMossScraped` |

## Surfaces with a direction
Up stays up on both masonry walls with run-off (`LimestoneRainWet`, `PlasterRainSoaked`), on all roof tiles, on `CopperRainStreaked`, `IronPanelRainWet`, `CliffSeepage`, `CliffMineralVeins`, `CliffStabilised` and on the decals marked above. Boards of `PlanksRainSoaked`, `PlanksWornTrack`, `PlanksReplacedBoards` run left to right, those of `PaintedBoardsWet`, `PaintGhostSilverWood`, `PaintRepaintedBoards` up and down. `StonePathWornHollow` is a path of its own width: it repeats along, not across. The wheel lines of `CobblesWornLoaves` run up and down.

## Pictures
`previews/<name>.png` shows the sample panel, `<name>_detail.png` a close view. The white figure and the cube are for scale only and stand only next to the larger panels. The narrow edges of the lying boards only stretch the outermost strip of the map; that is the board, not the texture.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. Missing texture sets are drawn first; all of them together take about three quarters of an hour on one processor core.

## Tests
* **Re-import:** all 60 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Seams:** the opposite edges of every tiling map were compared pixel by pixel. Two normal maps (`RopeSoakedSlime`, `RopeServedSpliced`) show a step there; it was looked at and lies exactly in the groove between two ropes. The decals `LimeCurtain`, `LimewashOverDamp`, `RainStreaks` and `ThresholdWear` run out at an edge on purpose and are not meant to tile.
* **Brightness:** mean linear colour of the base maps. The darkest are `IronPanelRainWet` .016, `IronPanelRepainted` .022, `DecalMossWetCushions` .024, `IronPittedBulkhead` .027, `DecalWetMudPrints` and `SoilRainPuddled` .028, `RopeSoakedSlime` .029; all others are at .031 or above. Wet and dark painted surfaces really are that dark, but if one drowns in shadow in the engine, lift its base colour first.

## Known weak points
* Nothing here has been seen in Unreal: scale, displacement, decals and materials are untested there.
* **Large areas show the repeat,** and more so than with plain surfaces, because every map has a few things the eye finds again: the plug in `CliffStabilised`, the red patch in `IronPanelRepainted`, the new boards in `PlanksReplacedBoards`, the four fields in `PlasterPatchedFields`. Use them on single walls and short stretches, next to the plain surfaces of Batch_016.
* **Puddles are part of the picture.** They do not move, reflect only what roughness and the engine's reflections give them, and lie wrong on a slope. Use `SoilRainPuddled` and `CobblesRainPooled` on level ground only.
* The sample panels repeat, on purpose. They are test boards, not modelled objects. The manifest marks them `material_sample`, the decal cards `decal_card`.
* Relief of more than about 5 cm looks wrong at grazing angles without displacement: the three cliffs and `LimestoneHoneycomb`. The outline of a wall stays straight. Near the player use modelled pieces.
* The rope maps are flat pictures of parallel ropes. Put them on a tube.
