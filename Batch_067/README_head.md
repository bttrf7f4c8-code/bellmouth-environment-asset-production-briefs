# Batch_067 - Lore, ruins and old infrastructure: by the sea, in the wood, and looked after

Catalog rows **ORRA-1941 to 1960** (variant V4, weathered coastal ruin), **ORRA-2441 to 2460** (V5, overgrown shaded ruin) and **ORRA-2941 to 2960** (V6, repaired or protected archaeological feature):
60 assets, 63 meshes. They extend the ruins of Batch_017 (`ORRA-0441` to `0460`) and Batch_041.

**None is an older ruin with a new coat.** The three groups show the same twenty things in three different fates:
* **V4, by the sea:** salt eats stone in honeycombs, sand climbs in, shingle grinds the foot away, iron runs and copper blows off. Barnacles and weed stop at a tide line.
* **V5, in the wood:** roots lift and hold, ivy climbs from the ground, moss fills what was cut, trees grow where people lived.
* **V6, looked after:** somebody props, joins, covers and numbers. **New parts can always be told from old ones:** pale stone, fresh wood, plain filling set back a little, green iron.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## No story is told here
* The catalog asks for a Brotherhood plaque, a sky mosaic, a memorial and an inscription without fixing what they mean. **The signs are abstract drawings made for these files. They are proposals, not canon.** The characters have no sound, no meaning and no key. The figures show nobody in particular.
* `1941`, `2441` and `2941` carry the open sign of `ORRA-0441`, `1942`, `2442` and `2942` the sky picture of `ORRA-0442`. If you change those, change these too.
* Who looks after the V6 pieces is left open. No badge, no name, no date.

## Three fates at a glance
| Row | By the sea (V4) | In the wood (V5) | Looked after (V6) |
|---|---|---|---|
| 41 Plaque | cut into a beach boulder | in an ivy wall | four pieces in an iron cradle |
| 42 Mosaic | curved niche, foot washed out | floor split by a root | panels hung on a stand |
| 43 Meridian pillar | hollowed out, leaning, on a reef | clasped by a birch | set up again with iron bands |
| 44 Observation shelter | half in a dune | green dome of moss | new top courses and a lead cap |
| 45 House shell | at the edge of a cliff | with a birch inside | shored and capped |
| 46 Rubble | rolled by the tide; undercut stump | moss mound; rooted stump | sorted stacks; capped stump |
| 47 Arch | tide gate, crown fallen | whole, green gate | being closed on a centre |
| 48 Collectors | eaten by salt | under brambles | working again, with tank |
| 49 Instrument | compass housing on a pier | ferns in the tube | in a glass house |
| 50 Underground entrance | steps up from the shingle | in a mossy bank | cleared, propped and gated |
| 51 Statue | on a shingle bank | a colossal open hand | standing on an armature |
| 52 Survey marker | sea post with water scale | cairn in the moss | point under a red ball |
| 53 Dome | skeleton on a headland | oak through the ribs | half new copper, half canvas |
| 54 Signal tower | bare iron frame | ivy tower without cabin | behind scaffolding |
| 55 Sealed door | round hatch in the cliff | held by roots | new seals and a grille |
| 56 Inscription | split standing stone | moss in the letters | sloping table with a glass lid |
| 57 Relics | sherds in the weed line | jar burst by a seedling | jar put together again |
| 58 Memorial stair | ends in the shingle | heaved by roots | timber steps over the old ones |
| 59 Annex | timber hut, half gone | glasshouse wing | boarded and braced |
| 60 Foundation | cut open by the cliff | plan in the forest floor | dig under a light roof |

## Rules for these ruins
* **One stone for all:** `M_BM_OldLimestone`, with one tint for new stone (`_Renewed`). The vertex colour drives moss (G), dirt (B) and damp (R).
* **What you can enter:** the shelters `1944`, `2444` and `2944`, the houses `1945`, `2445` and `2945`, the domes `1953`, `2453` and `2953`, the tunnels `2450` and `2950`, the measuring houses `1959` and `2459`, the plan in the forest `2460`; under the arches `1947`, `2447` and `2947` and up the stairs `1958`, `2458` and `2958`. The sea entrance `1950` only crouched: the grille leaves 1.17 m.
* **What stays closed:** doors `1955`, `2455`, `2955`, house `2959`, tower base `2954`, tower `2454`.
* **Raw backs:** `1950`, `1955`, `1960`, `2450`, `2455` and `2950` belong into a bank or a cliff. `1945` needs a terrain step of 1.7 m.
* The slits of `1944`, `2444` and `2944` look along +X, the direction of the low sun in the previews. Turn them to the sun of the map.
