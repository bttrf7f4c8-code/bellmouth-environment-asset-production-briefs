# Batch_071 - Ship, shipyard and aeroplane of the concept pictures

16 meshes: a **cargo steamer** with a loose lifeboat, a **timber ship on the stocks** with keel blocks, shores, steam box and scaffolding, and a **high-wing aeroplane** with wings that fold back, plus a **cockpit front** for the view from the pilot's seat.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row that lies closest to it: `1405` (ferry), `1090` (boat cradle), `1412` (platform module, with the airfield of Batch_070).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture. Ship and aeroplane are my own designs, not copies of real types.

Axes: +X is the bow or the nose, +Y the left (port) side. Yaw is given for Blender; **in Unreal it has the opposite sign**.

## 1. Steamer (`1405`)
* `CargoSteamer`: 47.5 m over all, 8 m wide, 18.4 m to the masthead. **Origin on the waterline amidships.** Put it at the height of the water: -0.9 at high, -1.6 at mean water of the harbour datum.
* **She draws 2.5 m.** At low water (-2.4) she needs a bed of -5.0 or deeper. The harbour datum of the earlier batches has -4.0: dredge a berth, or let her lie at high and mean water only.
* A gate in the bulwark on each side (`gate port`, `gate starboard`), deck 2.18 m above the water. At high water the finished boarding plank `0586` reaches from the gate to the quay.
* `funnel mouth`: start of a smoke effect. No smoke is included.
* Cabins are closed; doors and hatches do not open. The decks can be walked.
* `CargoSteamer_Lifeboat`: open boat with oars, 5.4 m, for the quay or the water. The two boats on the ship are covered and part of the ship.

## 2. Timber ship on the stocks (`1090`)
* `Stocks_TimberHull`: 21 x 5.8 m, planked to two thirds, frames above, one plank being bent on at the starboard bow. Origin on the ground; the keel lies at 1.00 m.
* Under it: `Stocks_KeelBlocks` on the points `keel block 1` to `11`, `Stocks_BilgeShore` on `shore starboard 1` to `5` (yaw of the hull) and `shore port 1` to `5` (yaw + 180).
* `Stocks_SteamBox`: 6.3 m box in which planks are steamed, with boiler and fire box. No steam or fire is included.
* **Scaffolding**, two floors at 2.10 and 4.20 m, 1.5 m wide. The ship lies on its +Y side, that side has no rail. A run is `Scaffold_StairBay` first, then any number of `Scaffold_Bay3m`, then `Scaffold_End`. The stair piece has two flights side by side (1.10 and 0.94 m wide) with a landing at each turn; it stands 1.1 m further out than the bays and needs 1.5 m of free ground in front. The stairs climb at 42 degrees; Unreal's default limit is about 45.
* Distance to the ship: put the inner edge of the scaffold 3.3 m from the middle of the keel. Its frames must miss the shores; the test layout `shipyard` shows a spacing that works.
* It all fits into the hall `1094_YardHall` of Batch_070 with four bays.

## 3. Aeroplane (`1412`)
| Piece | Goes on | Remark |
|---|---|---|
| `Plane_Body` | ground | origin between the main wheels, she stands level |
| `Plane_WingLeft`, `Plane_WingRight` | `left wing`, `right wing` | origin on the hinge at the rear spar |
| `Plane_Propeller` | `propeller` | turns about X |
| `Plane_WheelChocks` | `chocks left`, `chocks right` | |
| `Plane_BoardingSteps` | `steps, left door` (yaw + 180) | stand in front of the wheel, a landing reaches back to the door; for the left door only |

* 13.1 m span, 9.0 m long with propeller. **To fold the wings** turn the left one by +90 and the right one by -90 degrees in Blender (Unreal: -90 and +90). Hinge and strut foot lie on one vertical line, so the struts swing along. Folded she passes the 8.7 m doorway of the hangar; with spread wings she does not.
* Doors, rudders and ailerons are modelled in their rest position and do not move by themselves. Two seats, a simple panel and three crates are inside.
* `Plane_CockpitFront` is a separate piece for the view of the concept picture. **Its origin is the pilot's eye: put it at the camera.** It has no back sides, no glass and no floor and is not meant to be seen from outside. Its engine cowl is flatter than the one on `Plane_Body`, so that the runway stays in view. The hands of the dials are fixed.
* No letters, figures or signs are on ship, aeroplane or dials.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1405_CargoSteamer | companion | 47.49 x 8.12 x 20.86 | one-off | 288,970 | 59 | on the waterline amidships; the bow points to +X |
| ORRA-1405_CargoSteamer_Lifeboat | companion | 5.71 x 1.79 x 1.13 | one-off | 16,908 | 12 | under the keel amidships; the bow points to +X |
| ORRA-1090_Stocks_TimberHull | companion | 22.22 x 6.41 x 4.99 | one-off | 57,940 | 22 | on the ground under the middle of the keel; the bow points to +X; the underside of the keel lies 1.00 m above the pivot |
| ORRA-1090_Stocks_KeelBlocks | companion | 0.41 x 1.47 x 1.01 | one-off | 6,556 | 3 | on the ground under the keel; the baulks lie along Y |
| ORRA-1090_Stocks_BilgeShore | companion | 0.34 x 2.09 x 2.68 | one-off | 3,224 | 2 | on the ground straight below the point where the head touches the hull; the foot stands out to -Y |
| ORRA-1090_Stocks_SteamBox | companion | 8.78 x 1 x 2.9 | one-off | 46,500 | 8 | on the ground near the middle of the box, which lies along X with its door at +X |
| ORRA-1090_Scaffold_Bay3m | companion | 3.27 x 1.8 x 5.45 | one-off | 21,224 | 6 | on the ground at the inner corner of the bay's first frame; the bay runs along +X, the ship lies on the +Y side |
| ORRA-1090_Scaffold_End | companion | 0.34 x 1.8 x 5.45 | one-off | 3,488 | 4 | on the ground at the inner corner of the frame; the run comes from -X |
| ORRA-1090_Scaffold_StairBay | companion | 4.44 x 2.86 x 5.45 | one-off | 60,356 | 21 | on the ground at the inner corner of the first standard bay grid; the lower flight starts at x = -0.10 and rises to +X |
| ORRA-1412_Plane_Body | companion | 8.82 x 3.84 x 2.84 | one-off | 90,442 | 13 | on the ground on the centre line, midway between the main wheels; the nose points to +X |
| ORRA-1412_Plane_WingLeft | companion | 2.06 x 5.88 x 1.78 | one-off | 3,988 | 5 | on the hinge line at the root of the left wing, 2.32 m above the ground; the leading edge looks to +X |
| ORRA-1412_Plane_WingRight | companion | 1.75 x 5.88 x 1.78 | one-off | 3,892 | 5 | on the hinge line at the root of the right wing, 2.32 m above the ground; the leading edge looks to +X |
| ORRA-1412_Plane_Propeller | companion | 0.16 x 0.21 x 2.2 | one-off | 2,452 | 2 | on the shaft where the propeller meets the engine; turns about X |
| ORRA-1412_Plane_CockpitFront | companion | 2.47 x 1.53 x 1.22 | one-off | 57,628 | 2 | the pilot's eye: put the piece at the camera; the view goes along +X |
| ORRA-1412_Plane_WheelChocks | companion | 0.79 x 0.47 x 0.14 | one-off | 1,960 | 2 | on the ground under the axle of the wheel; the wheel runs along X |
| ORRA-1412_Plane_BoardingSteps | companion | 0.94 x 1.08 x 1.64 | one-off | 8,686 | 3 | on the ground at the edge that stands against the aeroplane; the steps climb towards +Y, the landing reaches to +X |

### Notes per asset

* **ORRA-1405_CargoSteamer**: Cargo steamer after the harbour picture: 46 x 8 m, 18.4 m to the masthead, black riveted hull with a red bottom, white houses, buff funnel with a black top, two derricks on the foremast and one aft. Floats 2.3 m deep: at the harbour datum it needs a sea bed at -5 m or lower. Decks, ladders, hatches and houses carry collision; doors are closed and there are no rooms. Gates in the bulwark lie 2.1 m above the water. Ropes, derricks, davits and propeller are fixed. No smoke and no lights: add them at the point 'funnel mouth' and in the lamps.
* **ORRA-1405_CargoSteamer_Lifeboat**: Open lifeboat of the cargo steamer with oars, water cask and grab lines, 5.4 x 1.7 m. The boats on the steamer's deck are covered and part of its mesh; this one is for the quay, the davits of other ships or the water (waterline 0.34 m above the pivot).
* **ORRA-1090_Stocks_TimberHull**: Timber hull of a coasting vessel in building, 21 x 5.8 m, sheer 4.6 m above the ground amidships and 5.6 m at the bow. Planked to two thirds; one plank is being bent on at the starboard bow. Stands on Stocks_KeelBlocks (11 points along the keel) and Stocks_BilgeShore (5 points on each side, heads at 2.60 m).
* **ORRA-1090_Stocks_KeelBlocks**: Top at 1.00 m. One under each keel point of Stocks_TimberHull (every 1.84 m).
* **ORRA-1090_Stocks_BilgeShore**: Fits the shore points of Stocks_TimberHull. Turn it by 180 degrees for the port side.
* **ORRA-1090_Stocks_SteamBox**: 6.3 m long box on trestles; planks up to 5.5 m long go in at the +X end. No steam and no fire are modelled: use a particle effect at the door.
* **ORRA-1090_Scaffold_Bay3m**: Carries its first frame only; the next bay or Scaffold_End brings the other one. The side towards the ship has no rail.
* **ORRA-1090_Scaffold_End**: Closes a run at +X. For the other end turn a bay or use Scaffold_StairBay.
* **ORRA-1090_Scaffold_StairBay**: First piece of a run. Walk up the inner flight (1.10 m wide) to the landing at 2.10 m; from there on to the first floor of the next bay, or turn and walk back up the outer flight (0.94 m) to 4.20 m. The stairs stand 1.1 m further out than the other bays and 1.2 m in front of them: leave 1.5 m free ground at the -X end. Needs a Scaffold_Bay3m at its +X end.
* **ORRA-1412_Plane_Body**: Cabin aeroplane for freight and two people, standing level on three wheels, 9.0 m long, 2.9 m high. Put Plane_WingLeft, Plane_WingRight and Plane_Propeller on their connection points.
* **ORRA-1412_Plane_WingLeft**: The left wing with its V strut and aileron, 5.85 m long, 1.75 m deep. To fold it back turn it by 90 degrees round Z (+90 in Blender, -90 yaw in Unreal): hinge and strut foot share one vertical line.
* **ORRA-1412_Plane_WingRight**: The right wing with its V strut and aileron, 5.85 m long, 1.75 m deep. To fold it back turn it by 90 degrees round Z (-90 in Blender, +90 yaw in Unreal): hinge and strut foot share one vertical line.
* **ORRA-1412_Plane_Propeller**: 2.20 m across. For a running engine turn it about X or hide it behind a disc effect.
* **ORRA-1412_Plane_CockpitFront**: For the view from the seat only: no glass, no back sides, no floor. The strokes on the dials carry no figures. The hands are fixed; the horizon does not move.
* **ORRA-1412_Plane_WheelChocks**: Sized for the main wheels of Plane_Body (radius 0.325 m).
* **ORRA-1412_Plane_BoardingSteps**: For the left cabin door only: the steps stand in front of the main wheel, the landing reaches 0.41 m back over the wheel leg to the door. Landing 0.765 m, cabin floor of Plane_Body 0.92 m.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_DopedLinen | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullBlack | 1.0 | 1024 px |  |
| M_BM_PaintOchre | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TyreRubber | 0.5 | 512 px |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 9 passed clean, 7 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1090_Stocks_TimberHull: pivot: origin is 0.999 m outside the bounds
* ORRA-1090_Stocks_BilgeShore: texel_density: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies
* ORRA-1090_Scaffold_Bay3m: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-1090_Scaffold_End: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-1090_Scaffold_StairBay: texel_density: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies
* ORRA-1412_Plane_Body: texel_density: M_BM_RopeFibre: 2.95x the density its 0.125 m tile implies
* ORRA-1412_Plane_WheelChocks: texel_density: M_BM_RopeFibre: 2.37x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* Glass: `M_BM_LampGlass`, `M_BM_PaneGlass` are **translucent**, listed under `materials` in the manifest.
* New here: `M_BM_DopedLinen` (skin of the aeroplane) and `M_BM_TyreRubber`. All others are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with the finished ones of Batch_004, 012, 021, 024, 069 and 070. Water, grass and ground are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** the four test places were put together on their connection points; the widest gap is 0.00 mm.
* **Overlaps:** every pair of collision bodies was compared, without exceptions. Those that overlap are meant to: scaffold bays share their ledgers (0.07 to 0.11 m), wheel chocks lie against the wheels (0.10 m), bollards of Batch_069 are rooted 0.30 m deep in the quay, yard hall and hangar of Batch_070 reach into their fronts (0.40 and 0.12 m). Nothing else touches.
* **Joints seen close:** no faces of two neighbouring pieces lie in the same plane.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) gets from the quay over the boarding plank onto the ship, up the scaffold to both floors, and up the steps to the left door of the aeroplane. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 16 of 16 pieces face outward. A second test looks from outside for places where one sees into a hollow mesh: nothing found (limit 0.3 % of the surface).
* **Files:** every FBX was imported again into an empty Blender scene: 16 files, no failure; 7 files carry a notice (rope with a finer texture than its nominal tile on six pieces, origin outside the body on purpose at the timber hull). Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** the head block of the shore was inside out; one pane of the aeroplane faced inward; painted planking, doors and rudder of the steamer had the grain across; a raked shore of the hull ran through the scaffold stairs in the test layout; the boarding steps stood in the wheel; small triangles without area in the plating.
* **Left as it is:** `Stocks_SteamBox` has 115 cm² of mortar behind the bricks and `CargoSteamer` 93 cm² of varnished sill on the deck where two faces of the same material lie in one plane.

## Known weak points
* Nothing here has been seen in Unreal.
* **The steamer has 288,970 triangles.** She counts on Nanite. Without Nanite she needs LODs, above all for the far view across the harbour.
* **Thin parts** (stays, railings, scaffold ropes, wires of the aeroplane) may shimmer in the distance. Check them with temporal anti-aliasing.
* **She needs deep water.** With 2.5 m of draught she would touch the bed of the harbour datum (-4.0) at low water; dredge the berth to -5.0 or keep the tide up.
* **Everything is static.** Ship and lifeboat do not float by themselves, the propeller, rudders, hatches and doors do not move, no smoke or steam is included.
* **The cockpit front is a separate piece.** Its engine cowl is flatter than on `Plane_Body`; do not show both at once.
* **Sizes are rules of thumb.** Frames, shores, spars and wing were chosen for plausible proportions, not calculated. She is no aeroplane that would have to fly.
* **My reading of the pictures:** they show ship, hull and aeroplane from one side or from inside only. Sterns, decks, undersides and the outside of the aeroplane are my own additions.
* **Open question:** steamer, steam box and aeroplane burn something. Whether Orra has fuel of this kind is not known to me.

## Further corrections

The piece named here was built again; import it again if you already have it.

* `1412_Plane_CockpitFront`: a small brass bar on the leather in front of the pilot stuck half into it and looked like a splinter. It is now a small plate with two screws that lies on the leather. Origin, size, collision and material names are unchanged.
