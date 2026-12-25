# Batch_009 - Farms and gardens, lighting and street furniture

Forty families in two groups that Bellmouth uses side by side: rows 0201 to 0220 for fields, orchards and kitchen gardens, rows 0261 to 0280 for lamps,
benches and everything else that stands in a street or a yard. Five small companion meshes come with them.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). Pivot = centre at ground level, wall lamps = wall plane, hanging lamps = the hook.
* **Rows and beds run along X** in 2 m modules (vegetables, grain, vines, berries). Put rows end to end; the plants are spaced so the joint does not show.
* **Plants lean to +X**, because the sun of Bellmouth never moves. Turn +X of a row, trellis or greenhouse towards the sun.
* **Every lamp has a `light` point** in the manifest and a separate glowing material (`M_BM_LampGlow`). The mesh contains no light source: place a point light there.
* Moving parts are separate meshes: the gate leaf of 0215 and the bell of 0280. Their hinge points are in the manifest under `connections`.
* No sign in this batch carries readable text. The noticeboard, signpost and plaques use strokes and simple shapes, so nothing has to be translated or matches invented lore.

## What goes together

| Use | Pieces |
|---|---|
| Field and orchard | 0203, 0204, 0205, 0206, 0211 (water separate), 0213, 0214, 0215 with FieldGateLeaf, 0220 |
| Kitchen garden behind a house | 0201, 0202, 0207, 0208, 0209, 0210, 0212, 0216, 0217, 0218, 0219 |
| Main street and square | 0261, 0264, 0266, 0267, 0270, 0272, 0273, 0275, 0276 |
| Yards and courtyards | 0262, 0263, 0265, 0268, 0271, 0274, 0277, 0278, 0279 |
| Harbor and work gates | 0269, 0280 with ShiftBell |
