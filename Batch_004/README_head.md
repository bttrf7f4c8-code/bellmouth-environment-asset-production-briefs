# Batch_004 - Harbor and coastal structures

Catalog rows **ORRA-0081 to ORRA-0100** (variant V1, `P1_Map_Core`): 20 primary assets. Three more meshes carry a primary's ID and are
**not** counted as extra rows: the pile bent of the wharf deck, the tidal slipway module and the lamp glass of the navigation marker.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbor datum
* z = 0 is the quay and wharf walking surface. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0.
* The pontoon floats: its own z = 0 is the waterline, so place it at z = -1.6.
* Weed, wet dark bands and barnacles are painted and placed for these levels. Keep the pieces at their height, or the tide marks will be wrong.

## How the kit fits together
* Straight runs start at x = 0 and go along +X. Water is on -Y, land on +Y. Ramps and slipways fall along +X.
* `ORRA-0082_QuayWall` repeats every 4 m. The wharf deck `ORRA-0081` hangs on its water face and repeats every 4 m in both directions.
* The gangway `ORRA-0086` is 12 m long, falls 1.2 m (1:10) and lands on the pontoon `ORRA-0088` at mean water.
* The staircase `ORRA-0087` stands against the quay face. Its landing is at z = -1.4.
* The slipway `ORRA-0089` falls 1:8. Move each module by (4, 0, -0.5). Use the tidal module from the third one down.
* `ORRA-0097_PierRailing` is 2 m long and snaps to the `rail` points of the deck.
* `ORRA-0083_MooringPost` fits the guide collars of the pontoon. Keep its z = 0 at quay level, not at the waterline.
* The previews `_assembly_harbor`, `_assembly_harbor_eye` and `_assembly_shore` were placed from the connection points in the manifest.

## Pile length
The wharf piles are a separate mesh, `ORRA-0081_TimberWharfDeck_PileBent`, with the origin at **deck level**. Put one at `bent 1` and one at
`bent 2` of every deck and leave z alone. The feet reach 6 m below the quay; let them run into the sea bed. For deeper water add a second
copy 3.5 m lower on the same axis. Do not scale Z, because that moves the weed out of the tide range. The mooring post also reaches -6 m.

## Two-sided material
`M_BM_HarborWeed` must be set to **Two Sided** in Unreal: the weed is single ribbons. It is listed under `two_sided` in the manifest.
All other surfaces face outward and work one-sided. `M_BM_HarborGlass` has no textures and needs a translucent material.
