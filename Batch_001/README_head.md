# Batch_001 - Roads, pathways and circulation

Catalog rows **ORRA-0101 to ORRA-0120** (variant V1, `P1_Map_Core`): 20 primary assets, plus alternates and companion parts that
carry the same ID and are **not** counted as extra rows.

Staging only. Nothing here touches the live Orra project.

## How the kit fits together
* Grid 0.5 m. Road tiles 4 x 4 m, pavement tiles 2 x 2 m, linear pieces 2 m or 4 m along +X.
* z = 0 is road level. Pavement tiles sit at **z = +0.12**, the curb height.
* **Curb rule:** a curb stands on the outer 0.16 m of the road tile (or on the ledge of the drainage channel). Its back edge is on
  the grid line, so pavement tiles stay on grid.
* Linear pieces start at x = 0 and run along +X. Curb: road on -Y, pavement on +Y. Turn 180 degrees for the other side.
* Cobble, flagstone and wall stones cross the module border and are cut exactly on it, so copies and A/B layouts interlock.
  Keep neighbouring tiles at the same rotation.
* `ORRA-0106_MossySteps` rises 0.80 m, the same as `ORRA-0113_LowRetainingWall`, so a flight fits into a gap in that wall.

## Texture update

The limestone base colour (`T_BM_LimestoneWeathered_BC.png`) was made greyer and darker after the first hand-off, because it read as
beige sand in low amber light. Only that one image changed: meshes, normal and ORM maps are the same. The single-asset previews still show
the old colour; the two `_assembly_street` pictures show the new one.
