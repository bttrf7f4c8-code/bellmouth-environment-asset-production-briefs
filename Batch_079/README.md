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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1127_SpringGrotto_Overhang | companion | 18.88 x 9.2 x 9.49 | one-off | 291,483 | 8 | common frame of the spring grotto: x along the rock face, rock towards +Y, z = 0 at the floor of the gallery; the cave opens at x = -6 to 0, the niche for the arcade is centred at x = 4.4 |
| ORRA-1153_SpringGrotto_ThreeArchFront | companion | 4.43 x 2.61 x 5.58 | one-off | 90,340 | 13 | left end of the spring house front: origin on the front of the arcade at floor level, x along the front, the pool lies towards -Y; the middle arch stands at x = 2.5 |
| ORRA-1158_SpringGrotto_TorrentBed | companion | 7.51 x 7.75 x 3.81 | one-off | 73,148 | 30 | common frame of the spring grotto: x along the rock face, rock towards +Y, z = 0 at the floor of the gallery |
| ORRA-1158_SpringGrotto_TorrentWater | companion | 6.23 x 6.95 x 4.16 | one-off | 19,040 | 0 | same origin as ORRA-1158_SpringGrotto_TorrentBed |
| ORRA-1145_SpringGrotto_PoolBasin | companion | 18.24 x 12.8 x 3.53 | one-off | 131,558 | 63 | common frame of the spring grotto: x along the rock face, rock towards +Y, z = 0 at the floor of the gallery; the outlet leaves at (0, -12), 0.46 m lower |
| ORRA-1145_SpringGrotto_PoolWater | companion | 14.33 x 12.5 x 0.08 | one-off | 39,348 | 0 | same origin as ORRA-1145_SpringGrotto_PoolBasin |
| ORRA-1116_StoneBridge_ClampedPipe_LeftHand | companion | 4.58 x 0.62 x 3.94 | one-off | 10,844 | 4 | start of the river pier on the centre line of the bridge, z = 0 at the road; the pipe hangs on the -Y face |
| ORRA-1038_LouvredScreen_FourPanels | companion | 6.28 x 0.71 x 2.19 | one-off | 68,624 | 6 | middle of the sill, wall face at y = 0, top of the sill at z = 0 |
| ORRA-1038_LouvredScreen_TwoPanels | companion | 3.28 x 1.45 x 2.19 | one-off | 35,296 | 4 | middle of the sill, wall face at y = 0, top of the sill at z = 0 |
| ORRA-0085_MooringLine_Taut | companion | 4 x 0.32 x 0.59 | one-off | 23,948 | 0 | axis of the bollard at the quay surface, line towards +X |
| ORRA-0085_MooringLine_Slack6m | companion | 6.4 x 0.32 x 0.99 | one-off | 33,884 | 0 | axis of the bollard at the quay surface, line towards +X |
| ORRA-1181_GreenTurf_Plain | companion | 3.09 x 3.1 x 0.14 | one-off | 52,620 | 0 | centre of the patch at ground level |
| ORRA-1181_GreenTurf_Daisies | companion | 3.06 x 3.04 x 0.18 | one-off | 55,864 | 0 | centre of the patch at ground level |
| ORRA-1200_GreenMeadow_WhiteUmbels | companion | 3.42 x 3.47 x 1.03 | one-off | 87,662 | 0 | centre of the patch at ground level |
| ORRA-1200_GreenMeadow_VioletSpikes | companion | 3.37 x 3.37 x 0.6 | one-off | 66,733 | 0 | centre of the patch at ground level |
| ORRA-1194_FlowerVerge_2m | companion | 2.71 x 1.39 x 1.06 | 2 x 0 x 0 | 52,309 | 0 | middle of the strip at ground level, long side along X |
| ORRA-1211_FieldChannel_DryStone4m | companion | 4 x 2.95 x 1.22 | 4 x 0 x 0 | 97,372 | 8 | upstream end on the channel centre line, z = 0 at field level; flow is +X |
| ORRA-1211_FieldChannel_DryStone4mWater | companion | 4 x 1.12 x 0.01 | 4 x 0 x 0 | 3,840 | 0 | same origin as ORRA-1211_FieldChannel_DryStone4m |
| ORRA-1211_FieldChannel_SluiceDrop | companion | 4.01 x 2.93 x 2.73 | one-off | 120,938 | 13 | upstream end on the channel centre line, z = 0 at field level; flow is +X |
| ORRA-1211_FieldChannel_SluiceDropWater | companion | 4 x 1.12 x 0.44 | one-off | 5,072 | 0 | same origin as ORRA-1211_FieldChannel_SluiceDrop |
| ORRA-1096_HeadlandBell_RockyPoint | companion | 31.29 x 25.46 x 10.15 | one-off | 257,503 | 15 | middle of the level place for the bell drum, z = 0 on the rock; the land side is +Y, the sea lies at z = -7.0 |
| ORRA-1124_ShoreRocks_Group | companion | 8.02 x 4.71 x 3.26 | one-off | 35,808 | 4 | middle of the group, z = 0 at the water line |
| ORRA-1137_ShoreRocks_Skerry | companion | 12.16 x 4.04 x 2.62 | one-off | 39,790 | 5 | middle of the group, z = 0 at the water line |
| ORRA-0362_FishBox_Mackerel | companion | 0.66 x 0.51 x 0.28 | one-off | 52,040 | 1 | middle of the underside, long side along X |
| ORRA-0362_FishBoxes_StackOfTwo | companion | 0.8 x 0.52 x 0.47 | one-off | 84,440 | 2 | middle of the underside of the lower box, long side along X |
| ORRA-1207_ChardRow_FullGrown2m | companion | 2.37 x 0.93 x 0.66 | one-off | 20,634 | 0 | start of the row at ground level, row along +X; the next row piece follows at x = 2.0 |
| ORRA-1140_FarSky_TwilightDome | companion | 1200 x 1200 x 724.75 | one-off | 13,952 | 0 | centre of the dome at sea level |
| ORRA-0175_PearBough_FromTheStem | companion | 3.01 x 0.93 x 0.88 | one-off | 26,960 | 1 | cut end of the bough, 10 cm inside the stem it grows from; it reaches 2.6 m towards +X |
| ORRA-1127_SpringGrotto_MossCurtain_2m | companion | 2.22 x 0.62 x 1.74 | one-off | 58,171 | 0 | middle of the lip it hangs from, front towards -Y; the upper 0.10 to 0.15 m belong inside the rock |
| ORRA-1127_SpringGrotto_MossCurtain_1m | companion | 1.12 x 0.65 x 1.11 | one-off | 24,565 | 0 | middle of the lip it hangs from, front towards -Y; the upper 0.10 to 0.15 m belong inside the rock |

### Notes per asset

* **ORRA-1127_SpringGrotto_Overhang**: Overhanging spring limestone with iron-stained patches, 18 m wide, 9 m deep and 8.8 m high (6.4 m above the gallery floor): a nose of broken blocks with open joints and ledges hangs over a cave mouth 6 m wide; ferns and grass grow on the ledges. The points moss_1, moss_2 ... mark the lip: hang ORRA-1127_SpringGrotto_MossCurtain_2m and _1m there. On the right a niche takes the three-arched front. Back and underside are plain and closed; the back goes into a slope.
* **ORRA-1153_SpringGrotto_ThreeArchFront**: The three-arched front of the spring house as a piece of its own, 3.8 m wide and 3.4 m high, with its small back room, a gallery of planks on green iron, a green pipe rail and the stub of the main with a valve wheel. Set it into a rock face or against a wall; the platform bays of Batch_073 go on at x = 4.98. The posts of the gallery reach 2.15 m down into the water. The boss in the gable is left plain.
* **ORRA-1158_SpringGrotto_TorrentBed**: Bed of the torrent that breaks out of the cave: ledges falling 1.6 m over 5 m between mossy boulders. Its lower end dips under the pool. The water is a piece of its own with the same origin.
* **ORRA-1158_SpringGrotto_TorrentWater**: White water of the torrent, foam in the vertex colour (G), and threads of drip water off the lip of the overhang. Its lower edge dips under the water of the pool. Add spray with Niagara at the foot.
* **ORRA-1145_SpringGrotto_PoolBasin**: Basin of the spring, 15 x 11 m and up to 2.3 m deep, with sunken boulders that show through clear water, rocks along the shore, ferns and grass. The outlet is the ordinary rill section (next piece at (0, -12, -0.46), yaw -90 degrees).
* **ORRA-1145_SpringGrotto_PoolWater**: Water of the spring pool with rings of ripples and foam running out from the foot of the torrent. Depth in the vertex colour (R, 1 = 2.2 m). For the clear blue-green of the concept picture set the deep colour of this instance to about (0.02, 0.20, 0.17) linear.
* **ORRA-1116_StoneBridge_ClampedPipe_LeftHand**: Counterpart of ORRA-1116_StoneBridge_ClampedPipe: the pipe leaves the parapet of the flood arch, slants down to the left and drops on to the cone of the river pier, as in the concept picture. Place it on the pivot of ORRA-1116_StoneBridge_RiverPier when the flood arch follows the pier. Outer diameter 0.34 m; four clamps with wall plates.
* **ORRA-1038_LouvredScreen_FourPanels**: Screen of 4 large louvred leaves in one frame, 6.0 m wide and 2.0 m high, in the dark green of the concept picture. It hangs in front of an opening or a plain wall on the sunny side of a house (the wall is not included); leaves turn on their outer edges, one stands ajar.
* **ORRA-1038_LouvredScreen_TwoPanels**: Screen of 2 large louvred leaves in one frame, 3.0 m wide and 2.0 m high, in the dark green of the concept picture. It hangs in front of an opening or a plain wall on the sunny side of a house (the wall is not included); leaves turn on their outer edges, one stands ajar.
* **ORRA-0085_MooringLine_Taut**: Mooring line under light strain, 3.6 m from the bollard to the boat, rising 0.45 m. Rope 48 mm, three strands; the eye fits the neck of ORRA-0085_TimberBollard_IronMushroom. Turn it about its origin and stretch it along X by up to 10 % to reach the cleat. No collision.
* **ORRA-0085_MooringLine_Slack6m**: Slack mooring line, 6 m from the bollard to the boat: it lies over the edge of the quay 0.55 to 0.75 m from the bollard and hangs in a deep bow above the water. Rope 48 mm, three strands; the eye fits the neck of ORRA-0085_TimberBollard_IronMushroom. Turn it about its origin and stretch it along X by up to 10 % to reach the cleat. No collision.
* **ORRA-1181_GreenTurf_Plain**: Short grazed turf, a round patch 3.0 m across and 5 to 15 cm high: 13500 grass blades in tufts, clover. Set patches 1.9 to 2.3 m apart on a grass material, turned at random; they get lower towards the edge, so the joints do not show. No ground included, no collision.
* **ORRA-1181_GreenTurf_Daisies**: Short grazed turf, a round patch 3.0 m across and 5 to 15 cm high: 13500 grass blades in tufts, clover, 46 small white flowers. Set patches 1.9 to 2.3 m apart on a grass material, turned at random; they get lower towards the edge, so the joints do not show. No ground included, no collision.
* **ORRA-1200_GreenMeadow_WhiteUmbels**: Fresh green meadow of early summer, 3 m across and up to 0.9 m high: soft grass, white umbels with feathery leaves, some violet spikes. The brown late-summer meadow is ORRA-1200_FullMeadow_3m. Lower towards the edge, so patches overlap well by a third. No ground included, no collision.
* **ORRA-1200_GreenMeadow_VioletSpikes**: Low green meadow with many violet flower spikes, 3 m across and up to 0.65 m high. Lower towards the edge, so patches overlap well by a third. No ground included, no collision.
* **ORRA-1194_FlowerVerge_2m**: Flower verge 2.0 m long and 0.7 m wide for the edges of paths, walls and field channels: 7 white umbel plants, 13 clumps of violet spikes, grass. Set strips 1.7 to 2.0 m apart and turn every second one by 180 degrees. No ground included, no collision.
* **ORRA-1211_FieldChannel_DryStone4m**: Field channel 1.0 m wide between low dry stone walls, 4 m long, water 0.37 m deep. Ends are cut flat and carry the same section, so pieces join in a row; grass verges of 0.4 m on both sides. The dressed channel with timber sides is ORRA-1211_SluiceChannel_Straight.
* **ORRA-1211_FieldChannel_DryStone4mWater**: Water of the field channel at z = -0.48.
* **ORRA-1211_FieldChannel_SluiceDrop**: Field channel with a sluice between stone posts: timber gate, iron screw rod, brass hand wheel on a timber beam. Behind the gate the channel falls 0.42 m; the next piece stands at (4, 0, -0.42), so bring the field down with it. The gate is part of the mesh and stands 0.15 m open, so the water runs out below it over a stone sill.
* **ORRA-1211_FieldChannel_SluiceDropWater**: Water of the field channel at z = -0.48, the jet below the open gate and the white water at its foot; behind the gate the water stands at z = -0.90.
* **ORRA-1096_HeadlandBell_RockyPoint**: Rocky point of jointed granite-like limestone, 33 x 26 m and 7 m above the sea, with a level place 8.8 m across for ORRA-1096_HeadlandBell_Drum. The foot goes 2 m under water; the land side (+Y) runs into a slope. Grass on the ledges; pines and shrubs are set separately.
* **ORRA-1124_ShoreRocks_Group**: Group of joined shore rocks, 8 x 4.5 m, up to 1.9 m above the water. The dark wet band reaches 0.75 m above the water line; the rocks go on 1 m below it. The underside is closed.
* **ORRA-1137_ShoreRocks_Skerry**: Low skerry, 11 x 3.6 m, up to 0.8 m above the water: for the foot of quays, headlands and the mouth of the river. The dark wet band reaches 0.75 m above the water line; the rocks go on 1 m below it. The underside is closed.
* **ORRA-0362_FishBox_Mackerel**: Open fish box of nailed boards, 0.66 x 0.42 x 0.23 m, with hand slots at the ends, heaped with 32 mackerel in layers on crushed ice, the top ones above the rim.
* **ORRA-0362_FishBoxes_StackOfTwo**: Two open fish boxes with mackerel, the upper one set askew on the lower; 50 fish.
* **ORRA-1207_ChardRow_FullGrown2m**: Row of six full-grown chard plants on an earth ridge, 2.0 m long and about 0.45 m high: 66 blistered, frilled leaves as curved surfaces on thick pale stalks, one plant in six with red stalks. Rows stand 0.72 m apart; turn every other piece by 180 degrees so that the pattern does not repeat. Earth ridge open below, no collision.
* **ORRA-1140_FarSky_TwilightDome**: Dome of 600 m radius for the fixed twilight sky, faces inwards. Unlit material, two-sided off, base colour from textures/T_BM_SkyTwilight_BC.png (4096 x 2048, equirectangular) into Emissive; no collision, no shadows, not in Lumen or distance fields. Scale it freely; keep it centred on the camera or on the map. The low sun of the panorama stands at azimuth 0 (+X): turn the dome about Z so that it agrees with the Directional Light.
* **ORRA-0175_PearBough_FromTheStem**: Pear bough for the upper edge of a view: a crooked mossy branch 2.7 m long with leaf rosettes on short spurs and seven big ripe pears on curved stalks. Its cut end goes into the stem of an orchard tree (ORRA-0166_OrchardTree) or stays outside the picture.
* **ORRA-1127_SpringGrotto_MossCurtain_2m**: Curtain of moss, 2.1 m wide, tongues up to 1.45 m long, with five ferns. For the lip of ORRA-1127_SpringGrotto_Overhang and other wet ledges; set several side by side at different heights. The tips sway in the wind layer.
* **ORRA-1127_SpringGrotto_MossCurtain_1m**: Short curtain of moss, 1.0 m wide, 0.8 m long, with three ferns. Fills the gaps between the wide ones.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GrassSoil | 2.0 | 2048 px |  |
| M_BM_GrassSoil_Dry | 2.0 | 2048 px | 1.62 x 1.42 x 1.18, everywhere |
| M_BM_IceShards | 0.3 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen_MainPipe | 1.0 | 1024 px | 0.96 x 1.27 x 1.48, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_Golden | 2.0 | 2048 px | 0.98 x 0.8 x 0.56, everywhere |
| M_BM_LimestoneWeathered_Ochre | 2.0 | 2048 px | 1.02 x 0.66 x 0.34, everywhere |
| M_BM_LimestoneWeathered_Sun | 2.0 | 2048 px | 1.12 x 1.09 x 1.03, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_RiverPebbles | 2.0 | 2048 px |  |
| M_BM_RiverStone | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_ShoreRock | 2.0 | 2048 px |  |
| M_BM_SkinMackerel | 1.0 | 2048 px |  |
| M_BM_SkyTwilight | 2666.0 | 4096 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterSurface | 1.0 | 1024 px |  |
| M_BM_WaterfallSheet | 2.0 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 21 passed clean, 9 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1153_SpringGrotto_ThreeArchFront: pivot: origin is 0.553 m outside the bounds
* ORRA-1145_SpringGrotto_PoolWater: pivot: origin is 0.524 m outside the bounds
* ORRA-1116_StoneBridge_ClampedPipe_LeftHand: pivot: origin is 2.420 m outside the bounds
* ORRA-0085_MooringLine_Taut: pivot: origin is 0.151 m outside the bounds
* ORRA-1211_FieldChannel_DryStone4mWater: pivot: origin is 0.477 m outside the bounds
* ORRA-1211_FieldChannel_SluiceDropWater: pivot: origin is 0.477 m outside the bounds
* ORRA-0362_FishBox_Mackerel: uv_area: 768 of 52040 triangles (1.48%) have no UV area
* ORRA-0362_FishBox_Mackerel: texel_density: M_BM_SkinMackerel: 4.91x the density its 1.0 m tile implies
* ORRA-0362_FishBoxes_StackOfTwo: uv_area: 1200 of 84440 triangles (1.42%) have no UV area
* ORRA-0362_FishBoxes_StackOfTwo: texel_density: M_BM_SkinMackerel: 4.87x the density its 1.0 m tile implies
* ORRA-1207_ChardRow_FullGrown2m: texel_density: M_BM_EarthPacked: 2.98x the density its 2.0 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_WaterSurface` is a **water shader**, as in Batch_033: the vertex colour carries depth (R), foam (G) and speed (B); the manifest names the helper maps.
* `M_BM_SkyTwilight` is **unlit**: the panorama goes into Emissive. The dome faces inwards. Switch off its shadows and leave it out of the distance fields.
* `M_BM_FoliageAtlas` and the other leaf materials are **opaque and two-sided**: the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed.
* Materials with a tint in their name (`..._Ochre`, `..._DeepGreen`) use the maps of the plain material times a colour; the values are in `shared/MATERIAL_TINTS.csv`. The kitchen layout also tints the plaster of its walls (`view.tint` in its `layout.json`): use a material instance.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. A water piece is shown together with its bed. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_<layout>_<camera>.png` are the layouts. They are Blender renders with stand-in water, haze and ground; the game will look different until light, water and sky are set there.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** every FBX was imported again into an empty scene: 30 files, 21 without a remark, 9 with a notice, no failure. The notices: on six pieces the origin lies 0.15 to 2.42 m outside the body, on purpose, because they share the origin of the piece they belong to; on the fish boxes about 1.5 % of the triangles have no area in the texture, and the skin of a mackerel is about 5 times as fine as its tile size says; the earth under the chard is 3 times as fine.
* **Direction of the faces:** 30 of 30 as meant (the sky dome faces inward on purpose).
* **Faces in the same plane:** none.
* **Looking in from outside:** 19 of 30 closed. The dome is meant to be seen from inside. The pool basin (3.3 % of the view rays), the bed of the torrent (4.3 %), the channel pieces, the bell headland and the chard row are open below or at the ends, where ground, rock or the next piece covers them. The clamped pipe is open at the end that goes into the wall. The moss curtains (7 and 10 %) have an open upper edge, which goes into the rock. The bough is closed; the check looks through leaf textures, and its cut end uses one.
* **Wrong corners in flat faces:** none. **Grain across the wood:** the check found no long boards in this batch, so there was nothing to test.
* **Overlaps in the layouts (corrected after delivery):** this line used to say that no two pieces stand in each other by accident. **That was wrong.** The check had been told that every overlap was meant. Looked at again on the visible meshes, 27 pairs overlap that should not (engine 1, farm 2, garden 16, gorge 1, harbour 1, market 4, street 2), by 3 to 39 cm. Most are garden paving; the ones you would notice are two street houses, boulders in the trestle bridge, a crate in a clay pot and a shorebird on a boulder. The list is `validation/layout_overlaps.json`. The meshes are not affected. **Use the layouts of Batch_082 instead; they are corrected.**
* **Corrected after delivery:** in the `farm` layout the two copper wall pipes (`0247_WallPipe`) ran down into the ground; now they go up the wall. The farm pictures still show the old position; Batch_082 has the layout with new pictures. `1153_SpringGrotto_ThreeArchFront`: the stones under its three arches leaned against each other; now they lie along the arch. Outer size, collision, materials and connection points are unchanged; import the mesh again if you already have it.
* **Floors:** the walk check finds no floor in the pieces that a player could not reach or get out of. The layouts themselves were not walked through.

## Known weak points

* **The pictures are not the concept pictures.** The table in section 7 says where each one differs. They show that the pieces fit together and where something is still missing; Batch_080 fills a part of these gaps.
* `1127_SpringGrotto_Overhang` has 291 000 triangles, the bell headland 258 000. They are meant for Nanite.
* Turf and meadow patches have 53 000 to 88 000 triangles each and are used by the hundred. There are no light versions yet, and nobody has measured what they cost in the game.
* The ground, the water and the haze in the pictures are stand-ins. The water has no foam of its own except where a water piece brings it.
* The falls in the pump hall layout look like corrugated sheet as long as nothing moves them. They need a water material.
* The sky is one still picture. It has no moving clouds and no change of light.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python make_sky.py` paints the sky again. `python scenes.py [name ...]` places, checks and renders the layouts; it needs the whole repository, and `gorge_ground.json` holds the 899 level spots measured on the gorge pieces.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1153_SpringGrotto_ThreeArchFront`: mortar now lies behind the joints of the stones in the face of the arch; before, one saw the sky through slits up to 14 cm high at the lower edge when standing under the arch. Origin, size, connection points, collision and material names are unchanged.
