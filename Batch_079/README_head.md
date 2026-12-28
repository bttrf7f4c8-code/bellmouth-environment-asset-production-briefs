# Batch_079 - The twelve concept pictures as layouts, and the pieces that were still missing

Two things are in this folder:

1. **30 meshes** that the concept pictures show and the library did not have yet: the overhanging spring rock with its moss curtains, torrent and pool, louvred screens, mooring lines, green turf and flower verges, the walled field channel with its sluice, rows of full-grown chard, a bough with pears, boxes heaped with fish, the bell headland, shore rocks, and a dome with a twilight sky.
2. **Twelve layouts**, one for each concept picture, made of pieces from the whole library. Each has a `placements.csv` with every piece in Unreal values, and a rendered picture from about the place of the painter.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. The spring grotto
Five pieces share **one origin and one yaw**: x along the rock face, the rock towards +Y, the pool towards -Y, z = 0 at the floor of the gallery.

| Piece | What it is |
|---|---|
| `1127_SpringGrotto_Overhang` | the broken limestone with the cave mouth and a niche for the front; the links `moss_1`, `moss_2` ... mark the lip |
| `1158_SpringGrotto_TorrentBed` + `_TorrentWater` | the white water from the cave down to the pool |
| `1145_SpringGrotto_PoolBasin` + `_PoolWater` | the pool with sunken boulders, water at z = -0.60 |

`1127_SpringGrotto_MossCurtain_2m` and `_1m` hang from the lip. Pivot = middle of the edge they hang from, front towards -Y; the upper 0.10 to 0.15 m go into the rock. Hang them at some of the `moss_...` links, not at all of them: a dense group at one side and single ones along the lip look natural, a full row looks like a fringe. Turn each a few degrees and mix both widths. They also suit other wet ledges.

`1153_SpringGrotto_ThreeArchFront` has its own origin; put it at **(1.90, 0, 0)** of the common frame. The platform bays of Batch_073 go on from its gallery. The outlet of the pool is the ordinary rill section of Batch_033: next piece at (0, -12.00, -0.46), Blender yaw -90 (Unreal +90).

## 2. The walled field channel (`1211`)
Flow is +X, z = 0 is the field. Clear width 1.0 m. The next piece goes to **(4, 0, 0)** after a straight length and to **(4, 0, -0.42)** after `FieldChannel_SluiceDrop`. A `...Water` piece has the origin of its channel piece. The water stands 0.48 m below the field.

## 3. Turf, meadow and verges
| Piece | Spacing |
|---|---|
| `1181_GreenTurf_Plain`, `_Daisies` | patches 3 m across, 1.9 to 2.3 m apart, turned at random |
| `1200_GreenMeadow_WhiteUmbels`, `_VioletSpikes` | overlap by a third |
| `1194_FlowerVerge_2m` | 1.7 to 2.0 m along paths, walls and channels, every second one turned by 180 degrees |

They bring no ground. Put a grass material under them.

`1207_ChardRow_FullGrown2m` is a row of six plants on its own earth ridge: next piece at **(2, 0, 0)**, rows 0.75 m apart for a closed bed, 1.1 m if soil should show between them, as in the layout. Turn every other piece by 180 degrees (its origin is then at the far end).

`0175_PearBough_FromTheStem` is a single bough, 2.7 m long, with leaves and seven pears, for the foreground of a view. Pivot at the thick end, which is a cut face: let it start in a stem or outside the picture.

## 4. House, bridge and boat
* `1038_LouvredScreen_FourPanels` and `_TwoPanels`: rows of green louvred leaves in one frame. Pivot = middle of the sill, wall face at y = 0. They cover an opening or hang on a closed wall.
* `1116_StoneBridge_ClampedPipe_LeftHand`: the counterpart of the pipe of Batch_074. Pivot of `StoneBridge_RiverPier`; use it where the flood arch follows the pier.
* `0085_MooringLine_Taut` (3.6 m) and `_Slack6m`: the eye lies round a bollard, link `bollard`; the other end is the link `boat`. The ends are fixed: scale along X by a few per cent if your boat lies elsewhere.
* `0362_FishBox_Mackerel` and `0362_FishBoxes_StackOfTwo`: nailed boxes, 0.66 x 0.42 x 0.23 m, heaped with mackerel and splinters of ice. Fish skin, fish and ice are those of the fish market in Batch_074.

## 5. Headland and shore
* `1096_HeadlandBell_RockyPoint` carries `1096_HeadlandBell_Drum` at its origin; the sea is at z = -7.
* `1124_ShoreRocks_Group` and `1137_ShoreRocks_Skerry` stand with z = 0 at the water line and go 1 m below it.

## 6. The sky
`1140_FarSky_TwilightDome` is a dome of 600 m radius that carries `T_BM_SkyTwilight_BC` (4096 x 2048, original, made by `make_sky.py`). The sun of the picture stands 7 degrees above the horizon, in direction +X of the dome; **turn the dome so that it matches your directional light**. `T_BM_SkyTwilight_HDR.hdr` is the same sky in linear values for a Sky Light with a specified cubemap. Scale the dome up if your map is larger. If your level already has a sky, you do not need any of this.

## 7. The layouts
Each folder `validation/scenes/<name>/` holds `placements.csv` (Unreal values), `layout.json` and the overlap check. Import the batches in the list first. The grey ground in the pictures is a stand-in (`ground.json`), not a mesh for the game. Triangles are the sum of all placed pieces in millions, without levels of detail.

| Layout | Pieces | Different meshes | Million triangles | From batches | What still differs from the concept picture |
|---|---|---|---|---|---|
| `harbour` | 95 | 54 | 2.8 | 004 005 010 014 019 029 044 056 063 069 070 076 077 079 | the hull of the trawler catches the low sun and looks olive instead of dark green; the sea is calmer and browner; the ship hall is closed at its sides; no gulls |
| `garden` | 255 | 65 | 7.9 | 001 002 005 007 008 012 018 019 025 026 029 030 031 033 034 060 072 074 076 077 079 | the roofs are of shingles, not clay tile; the lavender is past its bloom; the path is straight; the gate shows its plain front, not the braces; the louvres catch the sun and look pale; no laundry under the veranda |
| `kitchen` | 229 | 54 | 11.3 | 002 005 007 012 018 019 026 028 030 031 034 044 050 058 072 074 075 077 079 | the sea is paler; the bell on its headland is smaller; the roofs outside are dark slate; a knitted jacket hangs on the chair in place of the coat; no bowl of fruit, no red cushion |
| `street` | 146 | 53 | 3.0 | 005 008 009 015 018 019 023 024 026 029 044 072 074 076 077 | the upper floor of the bakery is boarded, not brick; the pillar of the first arch hides the trough, and no water runs; no stairs beside the shop; the street climbs to a crane, the glass hall is hidden |
| `river` | 653 | 32 | 39.3 | 002 003 007 024 027 030 031 052 053 074 076 079 | you see the bridge from the front, not from under its arch, and the sun lights its face; its stone is paler and cleaner; the round pier ends in a ledge below the cone; the water is greyer; the load of the punt hardly shows |
| `spring` | 269 | 29 | 15.0 | 002 003 007 030 031 052 073 077 079 | the rock is paler and rounder in its forms, the picture has sharper breaks and deeper orange; the water of the pool has the right colour but is not clear, so its sunken boulders do not show; the torrent is brighter and has no spray; you stand farther away; no purple flowers in front; the three-arched front has a plain boss where the picture has a ring of hollows |
| `pumphall` | 48 | 13 | 0.9 | 023 076 | the glass is milky, so sky, coast and sea do not show through it; the basins are narrower and their water is flat, without foam or glints; the big elbows stand farther back; the lamps are white and bare, not green and caged; cloth and bucket are missing |
| `market` | 118 | 28 | 5.4 | 002 007 009 013 014 017 030 056 072 074 076 | you stand farther back from the stall, and its boxes lie in the shade; the low sun turns the yellow stripes orange; the bicycles on the pier are too far away to see; the glasshouses on the hill stand behind trees; shore birds take the place of the gulls |
| `engine` | 107 | 40 | 4.5 | 004 014 015 019 021 023 024 044 069 073 074 076 077 079 | the foreground is darker and the green hull looks almost black; the hall glows paler; the water from the outfall pipe hardly shows; the town stands denser and hides more of the hill; no nets and awnings on the houses at the left |
| `farm` | 387 | 47 | 17.8 | 002 007 009 013 015 025 026 027 030 031 060 072 074 076 077 079 | the whole foreground is darker; the water in the channel hardly shows from this height; the town stands on its hill behind the bridges and hides the sea; the two bridges are closer; the tree at the left is an older orchard tree with oranges and apples, the pears are only on the bough |
| `airfield` | 373 | 38 | 8.6 | 002 007 009 025 030 070 071 076 077 | the concrete of the runway looks brown in the low sun; the meadow is almost bare; the town is one dense block and hides the sea |
| `gorge` | 1038 | 63 | 69.4 | 007 023 030 031 033 052 073 076 078 | the bridge crosses the gorge at a right angle, in the picture it runs almost along it; the woods are thinner and more bare ground shows; the river is almost hidden; the tower at the near end is outside this view |

People and animals of the pictures are missing in all of them: characters are not part of this library.
