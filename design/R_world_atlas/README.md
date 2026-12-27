# R. World atlas: a proposal for 10 square miles

Status: **proposal for discussion.** Not canon, not surveyed, not a promise of built area. No terrain has been made for it and none will be until the main team asks.

![scheme](atlas.svg)

`atlas.json` holds everything as data (districts, places, routes, density). `python design/R_world_atlas/make_atlas.py` tests it, draws `atlas.svg` and writes the tables below.

## What is known, and what I assumed

| | |
|---|---|
| Given in the brief | present build about 2 sq mi with water, about 1.43 sq mi of it connected walkable land; long-term proposal about 10 sq mi; moist, windy, temperate coast; fixed low sun; work shifts instead of days |
| **Assumed: shape and place of the present map** | I have never seen its outline. It is drawn as a block of 2.00 sq mi in the south with four connection points. The real outline has to replace it first |
| **Assumed: directions** | sea in the south, river from the north, sun from the south-east. If the coast faces another way, mirror or turn the scheme; the neighbour relations stay the same |
| **Assumed: names** | all names are plain working names |
| **Assumed: speeds** | walking 1.4 m/s, running 4 m/s; the character speeds of the project are not known to me |
| **Assumed: way length** | straight distance between two places times 1.1 to 1.5, depending on the ground |
| Estimated | numbers of buildings, from one measured example of tool D |
| Left out on purpose | who rules what, history of the ruins, anything about the Brotherhood, the Nine, the Tenth or Tala. The old works need an answer from the lore owner before anything is written on their walls |

## The idea in five sentences

1. The present town stays the centre; everything new is reached from its edges on foot, by rail or by boat.
2. The river is the spine: harbour, meadows, Weir Town, gorge, spring. Whoever follows the water never gets lost.
3. Three rings: people (0 to 1.5 km from the harbour), worked land (1.5 to 3 km), wild land (beyond).
4. Light tells the direction: slopes facing the sun carry orchards, laundry, salt pans and drying racks; lee slopes carry moss, ferns, ice-cold springs and wood.
5. Less than a twentieth of the new land has buildings. Emptiness is planned, not left over.

## Spatial order

* **Meant to be seen from far away:** harbour light, shift bell stair, upper halt with its water tower, survey pillar. Each marks one direction from the harbour.
* **Meant to be seen inside a district:** mill and weir, salt house, wind pump, press house, spring house, old works.
* **Found only on foot:** caves under Light Head, brook ford, sawyers' clearing, way huts.
* From each landmark at least one other should be visible. The check measures distance only; sight lines need the real terrain.
* Loops, not dead ends: every place has at least two ways in, so nobody has to walk back the same way.

## Density plan

| Ground | Buildings | Placed things | Something worth stopping for | Plants |
|---|---|---|---|---|
| Town quarter | 20 to 25 per ha, as in the tool D example | about 300 pieces per ha | every 25 to 40 m of street | beds, climbers, street trees |
| Farm and hamlet | groups of 5 to 12, then nothing for 300 m or more | 20 to 60 per ha, close to tracks and yards | every 100 to 150 m | crops in rows of finished pieces, hedges |
| River and marsh | single houses | 15 to 40 per ha, along the water | every 80 to 120 m | reeds, willows, wet meadow |
| Wood | none, one clearing | 5 to 10 per ha plus fallen wood | every 150 to 250 m | trees 5 to 7 m apart, open clearings |
| Upland | way huts, pillar | 1 to 5 per ha | every 250 to 400 m | turf, low shrubs, bare rock |
| Sea | none | marks, moored boats | along the ferry line | - |

These are starting values from the test layouts of tools B, D and F. They have not been played.

## Order of work

| Step | Area | Why first | Gate before the next step |
|---|---|---|---|
| 0 | real outline, coastline, connection points of the present map | everything hangs on it | the main team confirms the changed `atlas.json` |
| 1 | river meadows and Weir Town (north road) | joins the present map at one road; tests river, farm edge and small town together | walk from harbour to weir without a seam; frame time measured in the engine |
| 2 | terrace quarter and yards (east road) | most buildings, heaviest scene | frame time in the densest street at 3440 x 1440 |
| 3 | hedge farms, upper farms, orchards | large areas made with few different pieces | farms do not look like a grid from the terrace |
| 4 | wood, gorge, old works | needs foliage budget; ruins need lore answers | lore owner approves the old works |
| 5 | marsh, moors, headland, open water | edges of the world, few pieces | the edge of the map is never visible as an edge |

Terrain comes first in every step: rough height, water, main routes and their slopes, walking test, then buildings, then plants, then small things. Tool B makes the test ground, D, G and H the settled parts, F the plants.

## Art requirements

* Use the finished rows of the catalogue; the tables name them for each district. One district uses at most two roof materials and one wall colour family, so that places are told apart by material, not by signs.
* Wear follows its cause: salt and rust near the sea, moss and damp in lasting shade, dust and polish on steps and handles.
* Every quarter shows the shift rhythm: closed and open shutters side by side, lamps lit in shaded lanes at all times, bells and boards instead of clocks with a noon.
* Pieces still missing for this plan: a horned bell tower, a shipyard hall with glass roof, an outer corner for the quay, a mole head. They are in the concept art or were missed by the harbour tool, and have no catalogue row.

## Tables

<!-- tables: made by make_atlas.py -->
| District | Kind | sq mi | Building quarters | Buildings (estimate) | What brings you there |
|---|---|---|---|---|---|
| **Bellmouth today (unchanged)** | existing | 2.00 | - | - | unchanged |
| **West Water** | sea | 0.69 | - | - | shallow sea off the salt pans: skiffs, sand bars, shorebirds |
| **Salt marsh and pans** | wet | 0.57 | 1.5 ha | 10 | salt pans, reed beds, boardwalks that flood at high water |
| **Low farms** | farm | 0.54 | 3 ha | 40 | fields behind the sea bank, hedges against the salt wind |
| **East Water** | sea | 0.41 | - | - | approach to the harbour: marks, moorings, the ferry line |
| **Light Head** | upland | 0.20 | 0.4 ha | 0 | cliff path, caves, the harbour light, the widest view over the sea |
| **Boatyards and trade quarter** | town | 0.26 | 9 ha | 190 | shipyard hall, cargo quay, rope and sail lofts, goods station |
| **Terrace quarter** | home | 0.27 | 14 ha | 290 | stairs, gardens, wash yards, school and clinic above the harbour |
| **Sunward orchards** | farm | 0.26 | 1.5 ha | 10 | fruit terraces on the slope that faces the fixed sun |
| **Weir Town** | town | 0.14 | 7 ha | 150 | second small town: mill, weir, bridge, weekly market |
| **Upper farms** | farm | 0.30 | 3 ha | 40 | mixed farms, pasture, narrow-gauge halt |
| **River meadows** | river | 0.26 | 0.5 ha | 0 | river path, fords, reeds, willows, water works |
| **Spring gorge** | river | 0.27 | 0.3 ha | 0 | falls, spring house, pipe bridge, cool air in lasting shade |
| **Hedge farms** | farm | 0.36 | 3 ha | 40 | hedged fields, two hamlets, the shortest way into the wood |
| **Wet wood** | wood | 0.85 | 0.6 ha | 0 | tall wet forest, brook, clearings, charcoal and timber work |
| **Old works** | ruin | 0.18 | - | - | walled remains, old rail, a sealed door; many small finds, no answers given here |
| **West moor** | upland | 0.93 | 0.4 ha | 0 | open ridge, long views, shepherd huts, far trail |
| **Lee wood** | wood | 0.89 | 0.4 ha | 0 | dry wood in the lee of the ridge, berry slopes, hunters' paths |
| **High edge** | upland | 0.61 | 0.3 ha | 0 | cliffs above the wood, survey pillar, hard climbs |

About 790 new buildings in all, at the density measured in the example of tool D (23 buildings on 1.10 ha).

| District | A normal shift there | Catalogue families to use (row 1 to 500; add 500, 1000 … for the other versions) |
|---|---|---|
| West Water | nets are lifted twice a shift; boats wait for the tide, not for a time of day | 0096, 0098, 0137, 0146, 0147, 0149, 0406, 0408, 0421, 0428, 0437, 0438 |
| Salt marsh and pans | raking and carting salt; children count the birds for the school | 0115, 0133, 0134, 0135, 0149, 0155, 0171, 0181, 0186, 0187, 0403, 0421, 0422, 0440 |
| Low farms | two work shifts meet at the troughs; grain is dried on the sunward side of the barns | 0180, 0203, 0204, 0205, 0206, 0207, 0211, 0212, 0213, 0214, 0215, 0218, 0220, 0403, 0014, 0485 |
| East Water | the pilot boat waits at the outer mark; ferries keep to the shift bell | 0096, 0098, 0146, 0405, 0406, 0407, 0121, 0137 |
| Light Head | one keeper and one apprentice; walkers come at the change of shift | 0099, 0121, 0122, 0127, 0128, 0129, 0140, 0164, 0181, 0187, 0190, 0240, 0420, 0421 |
| Boatyards and trade quarter | hulls are planked in three shifts; the canteen never shuts | 0013, 0024, 0045, 0082, 0088, 0089, 0090, 0092, 0093, 0094, 0100, 0321, 0325, 0330, 0332, 0402, 0411, 0412, 0418, 0482 |
| Terrace quarter | shutters mark who sleeps and who works; children walk to school by the shift bell | 0007, 0010, 0016, 0017, 0035, 0039, 0040, 0054, 0055, 0080, 0106, 0114, 0243, 0277, 0280, 0341, 0351, 0487, 0491, 0492 |
| Sunward orchards | picking goes round the hill from tree to tree, not with a season's dawn | 0113, 0130, 0139, 0166, 0175, 0195, 0201, 0209, 0210, 0212, 0213, 0217, 0219, 0361, 0364 |
| Weir Town | the miller opens the sluice at the first bell; market stalls stand where the cart road crosses | 0020, 0061, 0062, 0063, 0071, 0116, 0118, 0157, 0159, 0160, 0361, 0373, 0484, 0014, 0018, 0328 |
| Upper farms | milk and flour go down by the first train, empties come back | 0203, 0205, 0207, 0208, 0213, 0215, 0216, 0218, 0220, 0252, 0402, 0413, 0416, 0435, 0436, 0485 |
| River meadows | eel traps and laundry steps; the water keeper walks the banks every shift | 0126, 0134, 0142, 0154, 0156, 0170, 0182, 0186, 0200, 0245, 0260, 0422, 0423, 0427, 0429, 0484 |
| Spring gorge | two people keep the spring house; the rest is quiet | 0117, 0119, 0127, 0138, 0152, 0153, 0158, 0184, 0185, 0189, 0247, 0249, 0424 |
| Hedge farms | neighbours share one oven and one threshing floor | 0010, 0180, 0203, 0204, 0205, 0212, 0214, 0217, 0220, 0243, 0282, 0403, 0435, 0485, 0162 |
| Wet wood | foresters work in pairs; logs leave by the brook road | 0161, 0162, 0165, 0173, 0176, 0177, 0178, 0184, 0185, 0189, 0198, 0199, 0324, 0326, 0424, 0434 |
| Old works | surveyors measure and leave; nobody lives here | 0443, 0445, 0446, 0447, 0448, 0450, 0451, 0452, 0454, 0455, 0459, 0460, 0196, 0198, 0499 |
| West moor | goats and wind pumps; weather is read from the colour of the haze | 0119, 0123, 0131, 0136, 0172, 0181, 0183, 0188, 0194, 0195, 0252, 0420, 0433, 0435, 0486 |
| Lee wood | gatherers sell at the halt; hives stand along the edge | 0161, 0163, 0168, 0174, 0179, 0185, 0193, 0197, 0209, 0425, 0426, 0433, 0439, 0440 |
| High edge | a survey party sleeps in the way hut; otherwise wind | 0121, 0122, 0125, 0132, 0138, 0140, 0172, 0190, 0240, 0420, 0436, 0442, 0444, 0486 |

| Place | Way from harbour | Walking (1.4 m/s) | Running (4.0 m/s) |
|---|---|---|---|
| east road | 1.3 km | 16 min | 6 min |
| goods station | 1.8 km | 22 min | 8 min |
| west road | 2.0 km | 24 min | 8 min |
| shipyard hall (landmark) | 2.1 km | 25 min | 9 min |
| north road | 2.2 km | 26 min | 9 min |
| shift bell stair (landmark) | 2.4 km | 29 min | 10 min |
| mill and weir (landmark) | 2.9 km | 35 min | 12 min |
| salt house (landmark) | 3.1 km | 37 min | 13 min |
| harbour light (landmark) | 3.2 km | 38 min | 13 min |
| cart market | 3.3 km | 39 min | 14 min |
| upper halt (landmark) | 3.4 km | 41 min | 14 min |
| hedge hamlet (landmark) | 3.5 km | 41 min | 14 min |
| press house (landmark) | 3.5 km | 41 min | 14 min |
| sea bank wind pump (landmark) | 3.6 km | 43 min | 15 min |
| water works | 3.7 km | 44 min | 15 min |
| hive edge | 4.3 km | 52 min | 18 min |
| brook ford | 4.4 km | 52 min | 18 min |
| pipe bridge | 4.6 km | 54 min | 19 min |
| sawyers' clearing (landmark) | 4.7 km | 56 min | 20 min |
| spring house (landmark) | 5.3 km | 63 min | 22 min |
| old works (landmark) | 5.5 km | 66 min | 23 min |
| survey pillar (landmark) | 5.7 km | 68 min | 24 min |
| west way hut (landmark) | 6.3 km | 75 min | 26 min |

| Check of the scheme | Result |
|---|---|
| areas add up to the whole | ok: 25.90 km2 = 10.00 sq mi |
| districts neither overlap nor leave gaps | ok: 19 districts, 45 borders |
| the present map stays as it is | ok: 2.00 sq mi, one block, no new buildings |
| every place lies in its district | ok: 24 places |
| every place can be reached by land | ok: farthest: west way hut, 6.3 km |
| few dead ends | ok: none |
| the next landmark is never far | ok: greatest distance 1.30 km between neighbours in the new area |
| buildings stay a small part of the new land | ok: 45 ha of building quarters = 2.2 % of the 20.7 km2 of new area |
| every new district has a reason to go there | ok |
| rows of the catalogue are named for every new district | ok |
<!-- end of tables -->

## Questions only the main team can answer

1. Outline and height data of the present map, and where roads may leave it.
2. Which way the coast faces and where the sun stands in the level.
3. Is there already a canon name or place for any of these districts?
4. Running speed, vehicles, boats and trains: can players ride them, or are they scenery?
5. Memory and frame budget for one loaded region.
