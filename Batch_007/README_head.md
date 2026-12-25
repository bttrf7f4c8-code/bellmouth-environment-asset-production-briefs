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
