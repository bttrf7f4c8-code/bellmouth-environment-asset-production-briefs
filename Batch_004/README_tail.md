## Snap test

The FBX files were re-imported and placed by their connection points only. Rays were dropped on both sides of each joint. "Step" is the
height difference across the joint. "Open slot" counts rays that fell between two planks or stones exactly on the joint line: the
gaps there are 5 to 12 mm wide and belong to the design.

| Joint | Samples | Holes | Open slot over 5 cm deep | Median step (mm) | 95% below (mm) |
|---|---|---|---|---|---|
| quay wall to quay wall | 60 | 0 | 0 | 0.5 | 2.0 |
| quay wall to wharf deck | 60 | 1 | 45 | 1.6 | 3.7 |
| wharf deck to wharf deck | 60 | 5 | 55 | 2.5 | 6.3 |
| wharf deck to gangway | 60 | 0 | 0 | 4.3 | 4.5 |
| gangway flap to pontoon | 60 | 0 | 0 | 11.7 | 12.4 |
| slipway upper to upper | 60 | 0 | 60 | 2.7 | 11.2 |
| slipway upper to tidal | 60 | 0 | 60 | 3.5 | 5.5 |
| slipway tidal to tidal | 60 | 0 | 60 | 2.6 | 5.8 |
| quay wall to stair top step | 60 | 0 | 60 | 0.9 | 1.0 |
| shed roof to shed roof | 60 | 0 | 0 | 2.3 | 7.0 |

A miss under "Holes" is a ray that fell through a plank gap beside the joint. The gangway flap lies loosely on the pontoon deck, so
its step of about 12 mm is its own thickness. The breakwater was tested separately: no ray over the joint of two segments fell through.

## Walk test

A 0.6 m wide, 1.8 m tall body was moved through the exported collision hulls: gangway, staircase, both slipway modules, wharf deck,
pontoon, platform stair and deck, under the platform, into the shed, into the shelter, past the crane and past the fish station.
None of these 13 routes was blocked. This is a geometric test, not a character in Unreal.

The net rack is the exception: walking straight through it **is blocked**, because the hanging net has a collision hull from 1.05 m to
2.0 m height. Delete that one hull in Unreal if characters should brush through the net.

## Known weak points
* **Breakwater:** the same 61 blocks (50 large, 11 small) repeat, and it shows after three segments. Free ends show the dark core, so bury them or end against a
  wall. Pits between the crest blocks are up to about 0.9 m deep. Collision is a smooth slope, not the single blocks.
* **Timber** looks clean and even in close-up, because the harbor pieces share two timber textures.
* **Net rack:** the net is real geometry with very thin strands. It may flicker or vanish at distance and would need a card version there. The
  strands use about four times the normal rope texture density.
* **Crane:** fixed in one mesh. It does not turn, and the hook does not move. Thin bars may alias at distance.
* **Shed and shelter:** doors and hatches are part of the mesh and stay open. The shed has no loft floor.
* **Quay wall and staircase** end at -4.0. Deeper water needs another wall course, which does not exist yet.
* **Pontoon:** 73,000 triangles, above the 60,000 target, because all eight casks are modelled with staves and hoops.
* **Navigation marker:** the light itself is not included. The day-mark is an invented shape, not a real navigation code.
* **Ferry shelter:** the main preview looks at the open side, which is in shadow.

## Validator warnings that remain
* `pivot` on the pile bent and the lamp glass: intended, the origin is at deck level and at the marker's base.
* `seam_x` on the slipway: the hidden core ends 1 mm apart. The walking surface is covered by the snap test above.
* `seam_x` on the breakwater: nothing is cut at the border there, so there are no matching edges to find.
* `texel_density` on the net rack: see above.

The manifest checker also lists the three `T_BM_Moss` maps as unlisted. No mesh slot uses them; the generator blends them into the preview
materials where the green vertex colour is set, so they are kept.

## Proposed follow-up
Deep-water wall course for quay and staircase, second breakwater segment, distance card for the net, separate shed doors, broken and worn
variants of the wharf deck.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* Parts that hung free in the air now touch what carries them: the lower side rails of `0090_BoatCradle` reach both posts (22 mm short), the ridge boards of `0091_NetDryingRack` lie on the ridge (11 mm), the rung and the bolts of `0096_NavigationMarker` sit on the mast (19 to 22 mm) and the board of `0099_ObservationPlatform` on its post (14 mm). The weed ribbons and barnacles grow out of the surface now; many hung 1 to 6 cm in front of it (`0081_TimberWharfDeck_PileBent`, `0082_QuayWall`, `0083_MooringPost`, `0087_ServiceStaircase`, `0088_FloatingPontoon`, `0089_SlipwayRamp_Tidal`, `0098_BreakwaterSegment`). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0081_TimberWharfDeck_PileBent` 53 mm shorter and 36 mm less deep, `0083_MooringPost` 54 mm shorter and 39 mm less deep, `0089_SlipwayRamp_Tidal` 12 mm less deep, `0091_NetDryingRack` 15 mm lower, `0099_ObservationPlatform` 8 mm lower.
