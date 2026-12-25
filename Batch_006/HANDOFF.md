# Handoff: Orra / Bellmouth, Batch_006 (road integration set)

**What this is.** Parts that answer your first Unreal test: 1 m road and pavement sections that can be pitched, crossing adapters,
kerbs with a built-in drain and grate, calmer cobbles, boardwalk decks with separate long piles, and light versions of the heavy bridges and stairs.
Eight new catalog rows: ORRA-1607, 1609, 1610, 1611, 2101, 2102, 2103, 2115. The calm cobbles and light versions belong to rows already counted.

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Lay the test street from `README.md` ("Laying a sloped street") and walk it, up and down, along the kerb and over the crossing.
2. Compare the calm cobbles (`ORRA-0101_CobbleRoad_Calm_A/B`) with the first edition under Bellmouth's own light.
3. Swap one bridge for its `_Light` version and compare frame cost.
4. Try one road section as a spline mesh.

**Please import again from Batch_001 and Batch_003:** `ORRA-0111_DrainGrate`, `ORRA-0114_TerracedWall`, `ORRA-0153_SpringSurround`.
Parts of them were turned inside out. That was our mistake, and it is invisible in our previews because Blender draws both sides of a surface.

**Two questions back**
* Which families are in the groups keep (3), adapt (8), add (5) and investigate (4)?
* Which road widths does Bellmouth use? This set covers 4 m and 2 m.

**Checked.** Re-import of every FBX, surface direction, a 14 m test street with slopes up to 7 degrees without holes, and first-hit comparison of the light versions.
Results are in `validation/`.

**Not checked.** Anything in Unreal for this set. Weak points are listed at the end of `README.md`.
