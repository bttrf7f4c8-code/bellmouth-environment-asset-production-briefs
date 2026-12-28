# Batch_077 - Near pieces of the concept pictures

38 meshes for things that stand close to the camera in the concept pictures and were still missing: a walkable **fishing trawler**, a wide **balcony door**, a **boiler range** with copper tank, thin **copper wall pipes** with a hand wheel, a round **ship's lamp**, two **cypresses**, a **plane-tree bough**, **wisteria** for walls and pergolas, **baskets, fenders** and a **searchlight** for the quay.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to (trawler 1406, wall pipes 0247 to 0249, wisteria 0197 and so on).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture. The round emblem of the pictures is on none of the pieces.

Yaw is given for Blender; **in Unreal it has the opposite sign**. Whoever uses a piece stands at -Y (Unreal: +Y). The bow of the trawler points to +X, z = 0 is the water line.

## 1. Trawler
`Trawler14m_GreenHull` is 15 m long over all, 4.8 m wide and reaches 1.6 m below the water. Main deck at 0.62 m, foredeck at 1.30 m with one step between them. The floor of the wheelhouse is the deck; its door is 0.90 m wide with a low sill. Under the hatch there is a hold 1 m deep, for the eye only.

| Loose part | Goes on the point | Turn |
|---|---|---|
| `Trawler14m_WheelhouseDoor` | `wheelhouse door` | slides: 0 shut, 0.92 m towards -X open |
| `Trawler14m_HatchCover` | `hatch cover` | none |
| `Trawler14m_GateBoards` | `gate starboard` or `gate port`, only at sea | 180 or 0 |
| `Trawler14m_TrawlBoard` (use it twice) | `trawl board starboard`, `trawl board port` | -16, 196 |
| `TrawlNet_HeapWithFloats` | `net on deck` | 90 |
| `Searchlight_Swivel`, then `Searchlight_Head` on its point `lamp axis` | `searchlight` | free; the head tilts about its own axis |
| `BoatFender_CorkInNet` or `BoatFender_ServedRope` | `fender starboard 1` to `4`, `fender port 1` to `4` | 0 at starboard, 180 at port |

**At a quay** (`QuayWall` 0082, edge at y = 0, water at -Y): with the water 0.90 m below the quay (high water) put the boat 2.77 m in front of the edge; then a cork fender touches the wall. `Riverboat_BoardingPlank` (1907, Batch_065) goes through the gate, foot on the deck 2.18 m in front of the edge, tilted by 7.4 degrees, rollers on the quay. The gate in the bulwark is 0.90 m wide, its middle lies 0.60 m behind the origin. At mean water the deck lies 0.98 m below the quay: too steep for this plank; I have not tried a longer one.

## 2. Kitchen and balcony door
1. `DoorwayWall_WideOpening_4m` takes the place of two walls of the construction kit (Batch_018, 0.16 m thick). On its point `opening` goes `BalconyDoor_Frame2m`. The frame also fits every finished opening of 2.00 x 2.50 m.
2. `BalconyDoor_LeafLeft` on `leaf left`, `BalconyDoor_LeafRight` on `leaf right`. They open **into the room**: left 0 to +150 degrees, right 0 to -150 degrees in a wall of 0.16 m; in a thicker wall about 90.
3. `BoilerRange_CopperTank` stands against a wall at least 2.65 m high. `BoilerRange_FireDoor` on `fire door` (0 to -120 degrees), `BoilerRange_OvenDoor` on `oven door` (0 to +110 degrees).
4. The embers have a slot of their own, `M_BM_EmberGlow`. Put a weak orange light (about 1900 K) 0.10 m above them.

## 3. Copper wall pipes and lamp
All pipes are 54 mm thick; their axis runs 75 mm in front of the wall. The origin lies **on the wall**, the points `start`, `end` and `branch` lie on the axis of the pipe.

| Piece | Length along the run |
|---|---|
| `WallPipe_Straight1m`, `WallPipe_Straight25cm` | 1.00 m, 0.25 m |
| `WallPipe_Elbow90` | goes 0.125 m along and 0.165 m up |
| `WallPipe_Tee` | 0.26 m, branch 0.13 m |
| `WallPipe_ValveHandWheel` | 0.30 m |
| `WallPipe_IntoWall` | 0.095 m; begins or ends every run |
| `WallPipe_Clip` | about one per metre |

For an upright run turn the pieces by 90 degrees about Y. `validation/scenes/kitchen/placements.csv` has a finished run with all seven pieces. The house pipes of 0747 to 0749 and the mains of 0247 to 0249 have other sizes and do not join these.

`BulkheadLamp_RoundCage`: light on the point `light`, 2700 K, small radius.

## 4. Trees and wisteria
* `Cypress_SlimColumn` and `Cypress_OldTwinTop` are for the near view, `PlaneBough_TopEdge` hangs into the picture from above: cut end on a stem, in a wall or outside the frame.
* Wisteria on a wall: `Wisteria_TrunkFoot` on the ground; `Wisteria_Run2m` 2.40 m above it, repeated every 2 m; `Wisteria_OuterCorner` round the corner, the next run turned by +90 degrees. `Wisteria_HangingFlowers` fills gaps and hangs from beams.
* Wisteria on a pergola: `Wisteria_PergolaTop_2m` lies on the rafters and repeats every 2 m; made for `FlatParapetRoof_TerracePergola` (1025, Batch_020): 2.87 m above the terrace.

## 5. Quay
`FishCreel_LiddedHip`, `EelBasket_TwoThroats`, `CrabPot_WickerDome`, `QuayFender_RopeRoll2m` (origin on the coping edge) and `PuntPole_ForkedShoe`, 4.3 m, a loose pole for `CanopyPunt_CrateLoad` (0907, Batch_024).

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1406_Trawler14m_GreenHull | companion | 15.02 x 4.8 x 10.38 | one-off | 180,446 | 59 | on the waterline amidships; the bow points to +X |
| ORRA-1406_Trawler14m_WheelhouseDoor | companion | 0.96 x 0.1 x 1.98 | one-off | 4,540 | 1 | lower front corner of the closed leaf (its aft edge at x = 0), on the sill, middle of the leaf thickness |
| ORRA-1406_Trawler14m_HatchCover | companion | 1 x 1.19 x 0.17 | one-off | 9,112 | 1 | middle of the hatch, on top of the coaming |
| ORRA-1406_Trawler14m_GateBoards | companion | 0.71 x 0.12 x 0.57 | one-off | 3,280 | 1 | middle of the gate in the bulwark, on the deck |
| ORRA-1406_Trawler14m_TrawlBoard | companion | 1.49 x 0.42 x 1.77 | one-off | 13,848 | 1 | hook from which it hangs (z = 0); the board is 0.95 to 1.77 m below it |
| ORRA-0091_TrawlNet_HeapWithFloats | companion | 2.22 x 1.89 x 0.5 | one-off | 93,298 | 1 | middle of the heap on the ground or deck |
| ORRA-1406_Searchlight_Swivel | companion | 0.16 x 0.37 x 0.35 | one-off | 1,548 | 2 | middle of the foot on the roof or rail; the lamp turns about this axis |
| ORRA-1406_Searchlight_Head | companion | 0.33 x 0.43 x 0.38 | one-off | 3,756 | 1 | tilting axis of the lamp; the light shines towards +X |
| ORRA-0862_FishCreel_LiddedHip | companion | 0.59 x 0.41 x 0.33 | one-off | 50,044 | 1 | middle of the bottom on the ground |
| ORRA-0862_EelBasket_TwoThroats | companion | 1.52 x 0.65 x 0.41 | one-off | 48,620 | 2 | on the ground below the middle of the mouth; the basket lies along +X |
| ORRA-0862_CrabPot_WickerDome | companion | 0.71 x 0.83 x 0.36 | one-off | 35,984 | 1 | middle of the bottom on the ground |
| ORRA-0909_BoatFender_CorkInNet | companion | 0.33 x 0.33 x 1.16 | one-off | 14,062 | 1 | eye of the rope from which it hangs (z = 0) |
| ORRA-0909_BoatFender_ServedRope | companion | 0.2 x 0.2 x 1.42 | one-off | 20,664 | 1 | eye of the rope from which it hangs (z = 0) |
| ORRA-0585_QuayFender_RopeRoll2m | companion | 2.12 x 0.43 x 1.03 | one-off | 50,196 | 1 | on the face of the quay (y = 0) at the height of the coping, middle of the fender |
| ORRA-0909_PuntPole_ForkedShoe | companion | 0.08 x 0.07 x 4.3 | one-off | 4,058 | 1 | tip of the iron shoe; the pole stands along +Z |
| ORRA-0281_BoilerRange_CopperTank | companion | 1.58 x 0.83 x 2.64 | one-off | 65,478 | 4 | wall face (y = 0), middle of the range, floor |
| ORRA-0281_BoilerRange_FireDoor | companion | 0.39 x 0.07 x 0.28 | one-off | 3,868 | 1 | hinge line on the left, lower edge; closed the door runs along +X |
| ORRA-0281_BoilerRange_OvenDoor | companion | 0.55 x 0.08 x 0.49 | one-off | 7,864 | 1 | hinge line on the right, lower edge; closed the door runs along -X |
| ORRA-0543_BalconyDoor_Frame2m | companion | 2 x 0.21 x 2.56 | one-off | 10,156 | 4 | middle of the opening on the outer wall face, floor level |
| ORRA-0543_BalconyDoor_LeafLeft | companion | 0.97 x 0.17 x 2.04 | one-off | 8,840 | 1 | hinge axis at floor level, on the room side; modelled closed |
| ORRA-0543_BalconyDoor_LeafRight | companion | 0.94 x 0.08 x 2.04 | one-off | 8,388 | 1 | hinge axis at floor level, on the room side; modelled closed |
| ORRA-0228_DoorwayWall_WideOpening_4m | companion | 4 x 0.19 x 3 | one-off | 21,508 | 3 | outer wall face on the grid line, left end, floor level |
| ORRA-0247_WallPipe_Straight1m | companion | 1 x 0.07 x 0.07 | one-off | 1,696 | 1 | start of the run on the wall face (y = 0), on the axis of the pipe |
| ORRA-0247_WallPipe_Straight25cm | companion | 0.25 x 0.07 x 0.07 | one-off | 844 | 1 | start of the run on the wall face (y = 0), on the axis of the pipe |
| ORRA-0248_WallPipe_Elbow90 | companion | 0.16 x 0.07 x 0.2 | one-off | 1,372 | 2 | start on the wall face, on the axis of the pipe; comes along +X and leaves upwards |
| ORRA-0248_WallPipe_Tee | companion | 0.26 x 0.07 x 0.17 | one-off | 1,704 | 2 | start of the run on the wall face, on the axis of the pipe |
| ORRA-0248_WallPipe_IntoWall | companion | 0.16 x 0.11 x 0.12 | one-off | 1,264 | 1 | start on the wall face, on the axis of the pipe |
| ORRA-0249_WallPipe_ValveHandWheel | companion | 0.3 x 0.22 x 0.17 | one-off | 3,750 | 3 | start of the run on the wall face, on the axis of the pipe |
| ORRA-0247_WallPipe_Clip | companion | 0.04 x 0.11 x 0.15 | one-off | 836 | 1 | on the wall face, on the axis of the pipe that it holds |
| ORRA-0756_BulkheadLamp_RoundCage | companion | 0.28 x 0.17 x 0.55 | one-off | 5,312 | 1 | centre of the lamp on the wall face (y = 0) |
| ORRA-0165_Cypress_SlimColumn | companion | 1.95 x 1.91 x 10.17 | one-off | 189,321 | 3 | centre of the stem at ground level (z = 0); the stem goes 0.3 m below ground |
| ORRA-0165_Cypress_OldTwinTop | companion | 2.22 x 2.05 x 7.51 | one-off | 177,532 | 5 | centre of the stem at ground level (z = 0); the stem goes 0.3 m below ground |
| ORRA-0175_PlaneBough_TopEdge | companion | 4.13 x 2.02 x 1.24 | one-off | 23,391 | 3 | cut end of the bough, 10 cm inside the stem or wall it grows from; it reaches 3.7 m towards +X |
| ORRA-0197_Wisteria_TrunkFoot | companion | 1.15 x 0.87 x 2.79 | one-off | 16,928 | 1 | wall face (y = 0) at ground level, middle of the stem |
| ORRA-0197_Wisteria_Run2m | companion | 2.45 x 0.49 x 1.15 | 2 x 0 x 0 | 72,528 | 1 | start of the run on the wall face (y = 0), on the axis of the stems |
| ORRA-0197_Wisteria_OuterCorner | companion | 1.41 x 1.32 x 0.97 | one-off | 56,467 | 2 | start of the run on the wall face (y = 0), on the axis of the stems; the corner of the wall stands at x = 0.60 |
| ORRA-0197_Wisteria_HangingFlowers | companion | 0.99 x 0.61 x 0.89 | one-off | 48,717 | 0 | underside of the beam or rail from which it hangs; the twig lies on top |
| ORRA-0197_Wisteria_PergolaTop_2m | companion | 2.24 x 3.11 x 0.9 | 2 x 0 x 0 | 121,710 | 0 | top of the rafters or slats, middle of the depth, start of the run along +X |

### Notes per asset

* **ORRA-1406_Trawler14m_GreenHull**: Fishing trawler after the harbour pictures: 14 x 4.6 m, double-ended carvel hull, dark green with a cream stripe over a red bottom, varnished walk-in wheelhouse, pole mast with a furled tanned sail, trawl winch with two drums, riveted gallows at both quarters, fish hold with a real opening, davit and capstan on the raised foredeck. 8.7 m high above the water, draught 1.6 m with the keel. The deck lies 0.62 m above the water and is walkable from the gate in the bulwark (0.90 m wide, both sides) to the stern, round the wheelhouse on both sides, into the wheelhouse (sliding door, 0.90 m wide, sill 9 cm) and over one step to the foredeck. Loose parts at connection points: sliding door, hatch cover, gate boards, trawl boards, searchlight, fenders, net. The hold is closed for bodies at the level of the coaming.
* **ORRA-1406_Trawler14m_WheelhouseDoor**: Loose part of ORRA-1406_Trawler14m_GreenHull; sliding door of the wheelhouse, 0.96 x 1.98 m, varnished, one light, brass rollers and handles. Place it at 'wheelhouse door' to shut; move it by -0.92 m along the boat (local X) to open.
* **ORRA-1406_Trawler14m_HatchCover**: Loose part of ORRA-1406_Trawler14m_GreenHull; cover of the fish hold, 1.00 x 1.18 m, six boards with iron straps and two lifting rings. Lies on 'hatch cover'; without it one looks into the boarded hold.
* **ORRA-1406_Trawler14m_GateBoards**: Loose part of ORRA-1406_Trawler14m_GreenHull; boards that shut the gate in the bulwark at sea: three planks on two iron straps, two rope handles, 0.71 m wide. Place at 'gate port' or 'gate starboard' (turn it by 180 degrees there).
* **ORRA-1406_Trawler14m_TrawlBoard**: Loose part of ORRA-1406_Trawler14m_GreenHull; trawl board (otter board) that spreads the mouth of the net, 1.45 x 0.78 m, oiled planks bound with iron, worn steel shoe, two brackets with towing eyes, hangs on two chains. One at each 'trawl board' point of the gallows, brackets outboard; turned by about 16 degrees it lies along the hull (Blender: yaw -16 at starboard, 196 at port; Unreal: +16 and 164).
* **ORRA-0091_TrawlNet_HeapWithFloats**: Trawl net thrown down in a heap, about 2.1 x 1.5 m and 0.4 m high: four layers of real netting with 10 cm meshes, head line with ten cork floats, two netted buoys, a coil of rope. For the deck of the trawler ('net on deck'), a quay or a yard. The net does not move.
* **ORRA-1406_Searchlight_Swivel**: Swivel foot of the boat searchlight: brass flange with four screws, clamp, fork 0.36 m wide. Turns about Z; the lamp ORRA-1406_Searchlight_Head hangs on 'lamp axis'. Fits the roof of the trawler (point 'searchlight') or any flat surface of 16 cm.
* **ORRA-1406_Searchlight_Head**: Lamp of the boat searchlight, 33 cm across, brass housing with a hollow reflector, domed glass, bulb in the glow slot. Put it on 'lamp axis' of ORRA-1406_Searchlight_Swivel; tilt it about local Y, turn it together with the fork.
* **ORRA-0862_FishCreel_LiddedHip**: Angler's creel carried on the hip: flat back, woven belly, hinged wicker lid with a slot for the fish, leather strap with brass buckle, canvas shoulder band lying in front. 0.42 x 0.26 m, 0.33 m high. Single piece; the stacked market creels are ORRA-0862_Creels_Stacked.
* **ORRA-0862_EelBasket_TwoThroats**: Eel basket: long wicker trap of 1.4 m with a wide mouth, two real throats inside whose free rods point to the tail, wooden plug on a cord to empty it, rope handle. Lies on the ground; for a quay, a punt or a weir.
* **ORRA-0862_CrabPot_WickerDome**: Wicker crab pot in the shape of an inkwell: 0.58 m wide, 0.35 m high, flat lattice bottom with three stones, open ribs, neck turned inwards, two rope ears, line with a cork float. After the pot on the balcony of the concept pictures.
* **ORRA-0909_BoatFender_CorkInNet**: Fender for the side of a boat or a quay: cork body of 32 x 60 cm in a net of knotted rope, on a rope of 42 cm that leads 10 cm outwards (-Y), as it does over a rubbing strake. Fits the points 'fender ...' on the rail of ORRA-1406_Trawler14m_GreenHull: turn 0 at starboard, 180 degrees at port.
* **ORRA-0909_BoatFender_ServedRope**: Slim fender of served rope, 1.05 m long and 18 cm thick, on a laid rope of 30 cm. For small boats, the punts and quay stairs, where the cork fender is too thick.
* **ORRA-0585_QuayFender_RopeRoll2m**: Fender for a quay wall: roll of six laid ropes, 2.1 m long and 0.40 m thick, bound five times, on two iron chains from wall plates. Hangs with its middle 0.86 m below the coping. For the quay walls ORRA-0082 and for wharf faces.
* **ORRA-0909_PuntPole_ForkedShoe**: Pole for a punt, 4.3 m: peeled ash with worn knots, forked iron shoe, grip of cord 1.2 m above the shoe. Stands along +Z; lay it down or put it in a hand by turning it about its pivot. For ORRA-0907_CanopyPunt_CrateLoad and other flat boats.
* **ORRA-0281_BoilerRange_CopperTank**: Cast-iron cooking range with a boiler: 1.56 m wide, 0.66 m deep, hob at 0.865 m with five ring plates, brick-lined firebox with a bed of embers (own emissive slot M_BM_EmberGlow), hollow oven with shelf, brass rail. Two copper pipes lead to a riveted copper hot-water tank on iron wall brackets (up to 2.45 m); valve with a red hand wheel, gauge, two taps, cold feed and flue go into the wall. Stands against a wall at y = 0 of at least 2.65 m; the two doors are separate leaves. After the copper pipework of the concept pictures; the small room stove of the same picture is ORRA-0781_CornerStove_ArchedDoor.
* **ORRA-0281_BoilerRange_FireDoor**: Door of the firebox of ORRA-0281_BoilerRange_CopperTank: cast iron with eight lights of glass, through which the embers show, coil handle. Put it on 'fire door'; it opens by up to 120 degrees towards the room (Blender: yaw 0 to -120 degrees, Unreal: 0 to +120).
* **ORRA-0281_BoilerRange_OvenDoor**: Oven door of ORRA-0281_BoilerRange_CopperTank with a cast rosette and a steel bar handle, 0.53 x 0.49 m. Put it on 'oven door'; it opens by up to 110 degrees towards the room (Blender: yaw 0 to +110 degrees, Unreal: 0 to -110).
* **ORRA-0543_BalconyDoor_Frame2m**: Frame of a wide balcony door for the standard opening of 2.00 x 2.50 m (the opening of ORRA-0042, 0045, 0046, 2542 and of 'double_door' in the facades of Batch_005): dark green, transom with six lights, oak sill, brass threshold. The frame is 0.135 m deep and stands 18 mm behind the outer face, so it goes into timber walls of 0.16 m as well as into stone walls. Clear way 1.86 x 2.07 m. ORRA-0036_BalconyRailing_Iron2m closes the same opening in front.
* **ORRA-0543_BalconyDoor_LeafLeft**: Left leaf of ORRA-0543_BalconyDoor_Frame2m seen from the street, 0.93 x 2.04 m: solid panel below, eight panes above, lever handle and cover strip; opens first. Place it on 'leaf left'. Opens towards the room by up to 90 degrees in thick walls and 165 degrees in walls of 0.16 m (Blender: yaw 0 to +165, Unreal: 0 to -165).
* **ORRA-0543_BalconyDoor_LeafRight**: Right leaf of ORRA-0543_BalconyDoor_Frame2m seen from the street, with two rod bolts on the room side; opens second. Place it on 'leaf right'. Opens towards the room by up to 90 degrees in thick walls and 165 degrees in walls of 0.16 m (Blender: yaw 0 to -165, Unreal: 0 to +165).
* **ORRA-0228_DoorwayWall_WideOpening_4m**: Wall of the construction kit over two grid lengths (4.00 x 3.00 m, 0.16 m thick) with the wide standard opening of 2.00 x 2.50 m in the middle: timber frame with braces, plastered on both sides. Takes ORRA-0543_BalconyDoor_Frame2m, the double doors ORRA-0042 and 2542, ORRA-0045 and 0046 on the point 'opening', and the iron balcony railing ORRA-0036. Put a CornerPost on corners, T joints and free ends, like the walls of Batch_018. The point 'opening' lies on the outer wall face.
* **ORRA-0247_WallPipe_Straight1m**: One copper pipe of 54 mm, its axis 75 mm in front of the wall. Straight piece of 1 m with a soldered sleeve in the middle. Every open end carries half a coupling: put the next piece with its 'start' on this 'end' (or 'branch'). For walls, ceilings and boat houses; the pivot lies on the wall, so pieces may be turned about Y in steps of 90 degrees. Needs one WallClip per metre.
* **ORRA-0247_WallPipe_Straight25cm**: One copper pipe of 54 mm, its axis 75 mm in front of the wall. Straight piece of 25 cm to fill up a run. Every open end carries half a coupling: put the next piece with its 'start' on this 'end' (or 'branch'). For walls, ceilings and boat houses; the pivot lies on the wall, so pieces may be turned about Y in steps of 90 degrees.
* **ORRA-0248_WallPipe_Elbow90**: One copper pipe of 54 mm, its axis 75 mm in front of the wall. Bend of 90 degrees in the plane of the wall; the end lies 0.125 m further and 0.165 m higher. Every open end carries half a coupling: put the next piece with its 'start' on this 'end' (or 'branch'). For walls, ceilings and boat houses; the pivot lies on the wall, so pieces may be turned about Y in steps of 90 degrees.
* **ORRA-0248_WallPipe_Tee**: One copper pipe of 54 mm, its axis 75 mm in front of the wall. Tee in the plane of the wall, 0.26 m long, branch upwards 0.13 m above the axis; turned by 180 degrees about Y the branch points down. Every open end carries half a coupling: put the next piece with its 'start' on this 'end' (or 'branch'). For walls, ceilings and boat houses; the pivot lies on the wall, so pieces may be turned about Y in steps of 90 degrees.
* **ORRA-0248_WallPipe_IntoWall**: One copper pipe of 54 mm, its axis 75 mm in front of the wall. Bend that takes the pipe into the wall, with a brass rosette: beginning or end of every run. Every open end carries half a coupling: put the next piece with its 'start' on this 'end' (or 'branch'). For walls, ceilings and boat houses; the pivot lies on the wall, so pieces may be turned about Y in steps of 90 degrees.
* **ORRA-0249_WallPipe_ValveHandWheel**: One copper pipe of 54 mm, its axis 75 mm in front of the wall. Valve with a brass body and a red hand wheel of 17 cm, 0.30 m of the run; the wheel stands 0.24 m off the wall and is part of the mesh (its axis is the point 'wheel'). Every open end carries half a coupling: put the next piece with its 'start' on this 'end' (or 'branch'). For walls, ceilings and boat houses; the pivot lies on the wall, so pieces may be turned about Y in steps of 90 degrees.
* **ORRA-0247_WallPipe_Clip**: Wall clip for the copper pipes WallPipe_...: brass plate with two screws, stud, two-part ring for a pipe of 54 mm along X; for upright pipes turn it by 90 degrees about Y. About one per metre, next to bends and valves on both sides; anywhere on a run, also on a sleeve-free part of the straight pieces.
* **ORRA-0756_BulkheadLamp_RoundCage**: Round ship's lamp for walls and bulkheads: brass housing of 28 cm, domed glass behind a cage of four bars, white reflector, bulb in the glow slot, thin copper feed that turns into the wall 0.39 m above the middle. Stands only 14 cm off the wall. Put a small warm light at 'light'. The hanging cage lamp on a swan neck is ORRA-0756_CageLamp_Bulkhead.
* **ORRA-0165_Cypress_SlimColumn**: Tall narrow cypress, 9.9 m high; the dense column is 1.4 m wide, 1.9 m with the outermost sprays; foliage from 0.4 m above the ground, small round cones, steep boughs and a fluted stem at the foot. For avenues, garden walls and slopes seen from near; the far trees stand on the terrain boards of Batch_076. Plant two or three with different turns and 0.9 to 1.1 of the size; the second shape is ORRA-0165_Cypress_OldTwinTop.
* **ORRA-0165_Cypress_OldTwinTop**: Old cypress with two tops, 7.2 and 5.4 m high: bare leaning stem that forks at 1.4 m, two loose ragged crowns with gaps, one low side bough, dead twigs, a sawn-off limb. Head room under the crowns 1.9 m. For wall ends, gates and old gardens. The slim whole tree is ORRA-0165_Cypress_SlimColumn.
* **ORRA-0175_PlaneBough_TopEdge**: Plane-tree bough for the top edge of a view: 3.9 m long, 2.2 m wide, falling towards its end, smooth grey bark, about 260 large five-lobed leaves for close view and seed balls on threads. Set the cut end 3.0 to 4.0 m above the ground on a trunk, behind a wall or just outside the picture. Fig bough: ORRA-0175_FigBough_OverTheGate.
* **ORRA-0197_Wisteria_TrunkFoot**: Foot of an old wisteria on a wall, pier or post: two stems grown round each other, up to 15 cm thick, tied to three nails, with a few leafy shoots and flowers above 1 m. Ends at the point 'run' 2.40 m above the ground; there begin or end ORRA-0197_Wisteria_Run2m (its 'start' or 'end') or, on a pergola, the hanging end of ORRA-0197_Wisteria_PergolaTop_2m.
* **ORRA-0197_Wisteria_Run2m**: Wisteria run along a wall, 2.00 m of three wound stems on wall hooks, feathered leaves, young shoots upwards and 19 hanging flower clusters of 0.3 to 0.6 m. Runs meet with the same stems at both ends; at the ends of a row the foliage thins out by itself. Set the pivot 2.40 m above the ground to join ORRA-0197_Wisteria_TrunkFoot. The railing version is ORRA-1197_Wisteria_Railing_2m.
* **ORRA-0197_Wisteria_OuterCorner**: Wisteria round an outer corner of a wall, 0.60 m on each side, same stems at both ends as ORRA-0197_Wisteria_Run2m. The next run starts at the point 'end', turned by +90 degrees (Blender; Unreal -90).
* **ORRA-0197_Wisteria_HangingFlowers**: Eleven hanging wisteria flower clusters, 0.4 to 0.75 m long, on a twig of 0.85 m with leaves: for beams of pergolas, balconies, awning frames and as a filling between two runs. No collision: people walk through it.
* **ORRA-0197_Wisteria_PergolaTop_2m**: Wisteria roof for a pergola, 2.00 m of the run and 2.3 m deep (3.3 m with the outer leaves): three old stems, a loose roof of leaves up to 0.4 m high, 34 flower clusters that hang 0.3 to 0.6 m through the rafters. Lies on top of the rafters; repeats along +X (the stems meet). Made for the terrace pergola ORRA-1025 (the tops of its laths lie 2.87 m above the terrace; the longest flowers leave 2.3 m of head room) and for other beams of that height or more. No collision: people walk under it.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BarkPale_Cork | 1.0 | 1024 px | 0.86 x 0.62 x 0.42, everywhere |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_EmberGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoliageAtlas_WisteriaLilac | 1.0 | 2048 px | 1.62 x 1.52 x 2.05, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_BarkFig | 0.8 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 22 passed clean, 16 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1406_Trawler14m_GateBoards: texel_density: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies
* ORRA-0091_TrawlNet_HeapWithFloats: texel_density: M_BM_RopeFibre: 3.3x the density its 0.125 m tile implies
* ORRA-0862_EelBasket_TwoThroats: texel_density: M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies
* ORRA-0862_CrabPot_WickerDome: texel_density: M_BM_RopeFibre: 2.81x the density its 0.125 m tile implies
* ORRA-0909_BoatFender_CorkInNet: texel_density: M_BM_RopeFibre: 2.81x the density its 0.125 m tile implies
* ORRA-0909_BoatFender_ServedRope: texel_density: M_BM_RopeFibre: 2.14x the density its 0.125 m tile implies
* ORRA-0585_QuayFender_RopeRoll2m: pivot: origin is 0.050 m outside the bounds
* ORRA-0585_QuayFender_RopeRoll2m: texel_density: M_BM_RopeFibre: 0.491x the density its 0.125 m tile implies
* ORRA-0909_PuntPole_ForkedShoe: texel_density: M_BM_RopeFibre: 3.49x the density its 0.125 m tile implies
* ORRA-0281_BoilerRange_CopperTank: duplicate_faces: 1 triangles duplicate another one in the same place
* ORRA-0247_WallPipe_Straight1m: pivot: origin is 0.039 m outside the bounds
* ORRA-0247_WallPipe_Straight25cm: pivot: origin is 0.040 m outside the bounds
* ORRA-0248_WallPipe_Elbow90: pivot: origin is 0.039 m outside the bounds
* ORRA-0248_WallPipe_Tee: pivot: origin is 0.039 m outside the bounds
* ORRA-0249_WallPipe_ValveHandWheel: pivot: origin is 0.031 m outside the bounds
* ORRA-0175_PlaneBough_TopEdge: degenerate_triangles: 5 of 23391 triangles have (near) zero area
* ORRA-0175_PlaneBough_TopEdge: normals: 0 zero-length/non-finite, 5.33% of corners oppose their face
* ORRA-0197_Wisteria_TrunkFoot: texel_density: M_BM_RopeFibre: 3.89x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Moving parts

Angles are Blender angles (Unreal: opposite sign). Each part was turned or pushed in small steps and compared with the fixed mesh; only hinges, rollers and closing edges touch.

| Part | Movement | Free range |
|---|---|---|
| `BalconyDoor_LeafLeft`, `BalconyDoor_LeafRight` | about Z, into the room | 0 to +150, 0 to -150 degrees |
| `BoilerRange_FireDoor` | about Z | 0 to -120 degrees |
| `BoilerRange_OvenDoor` | about Z | 0 to +110 degrees |
| `Trawler14m_WheelhouseDoor` | along the boat | 0 to -0.92 m |
| `Searchlight_Head` | tilt about Y on `lamp axis`; `Searchlight_Swivel` turns freely about Z | 60 degrees down to 75 degrees up |

Winch, capstan, steering wheel, hand wheels, sail and rigging do not move; they are part of their meshes.

## Materials to set up by hand

* **Embers:** `M_BM_EmberGlow` (new, no textures): emissive, orange (linear 1.0, 0.16, 0.02), a slow flicker of 10 to 20 % if you like. `M_BM_LampGlow` (bulbs) as in the earlier batches.
* **Glass:** `M_BM_PaneGlass` (balcony door, wheelhouse, fire door) and `M_BM_LampGlass` (lamps): translucent, Nanite off for these slots.
* **Tinted instances** use the textures of another material, multiplied by a colour (table "Materials"). New here: `M_BM_FoliageAtlas_WisteriaLilac` (petals; values above 1 make them lighter, two-sided like the leaf atlas).
* `M_BM_FoliageAtlas` is **two-sided**. Leaves and petals are modelled, no opacity mask is needed. The second UV set holds the wind data as in the earlier plant batches: U = how far a point may sway, V = phase.
* **Water inside the hull:** the deck lies above the water line and is closed, the hold goes down to 0.42 m below the water. Mask the water surface inside the hold if somebody can look into it.

## Pictures

`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of earlier batches. Water, ground, sky and the figure are stand-ins and not part of the delivery.

## Rebuild

`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests

* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches 8 places on the trawler (all round the main deck, foredeck, wheelhouse), first against the collision bodies, then against the visible mesh. In the scenes it reaches 5 of 5 places at the quay (from the quay over the plank onto the deck, to the stern, to the other side, into the wheelhouse and onto the foredeck), 4 of 4 in the kitchen and on the balcony, 3 of 3 in the garden and 2 of 2 under the pergola. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Overlaps:** in the four scenes every pair of collision bodies was compared. No two pieces stand in each other by accident; 17 pairs overlap on purpose: bollards and paving, plank on quay and deck, hatch cover, trawl boards on the gallows, searchlight, walls that meet in a corner, door sill in the floor, gallery ends, range doors, trunk and run of the wisteria.
* **Joints:** 10 joints of the copper pipes, 3 of the wisteria on the wall and 1 on the pergola meet within 0.01 mm.
* **Moving parts:** see the table above. The hull of a balcony door leaf touches the wall at 170 degrees, the fire door touches the range from 130 degrees.
* **Direction of the faces:** 38 of 38 pieces face outward.
* **Faces in the same plane:** 17 cm² on the trawler (brass corners of the trunk in the foredeck, 8 places) 3 cm² on the wall with the wide opening and 3 cm² on the underside of the net heap, which lies on the ground. Nothing between neighbouring pieces.
* **Files:** every FBX was imported again into an empty Blender scene: 38 files, no failure. 16 files carry a notice: rope texture finer or coarser than the usual value on thin or thick ropes (9), origin on the wall or quay edge and therefore 3 to 5 cm outside the body (6, on purpose), one doubled triangle below 1 mm at a rivet of the range (1), five triangles without area and leaf normals bent towards the crown on the plane bough (1; one file has two notices).

## Known weak points

* Nothing here has been seen in Unreal.
* **The boat is one static piece.** Winch, wheel, sail and rigging do not move, the boat does not float by itself. Lines from the winch to the trawl boards are not included.
* **The hold is only for the eye.** With the hatch cover off you can look into it, but there is no ladder and no collision floor to stand on.
* **The gangway fits high water only.** With the water lower than about 0.9 m below the quay the plank of Batch_065 gets too steep.
* **Heavy pieces:** see the triangle column. Trawler, net heap, wisteria and cypresses are meant for Nanite; without it use the reduced levels from tool O.
* **Thin parts** (rigging, net, wicker, wisteria stalks, cypress sprays) may shimmer in the distance. Check them with temporal anti-aliasing. There is no light far version of the two cypresses yet (about 180,000 triangles each): make reduced levels before a whole row of them stands in the distance.
* **Open cut ends, on purpose:** the stems of the wisteria pieces and the plane bough are open where the next piece or a wall follows. A single run in the open shows a hollow stem of 2 to 4 cm at its ends. The boughs of the plane end in a wall, a stem or outside the picture.
* **Petals are single flat faces with six corners.** Good from about 1 m on; nearer you see the shapes.
* **The embers have no texture.** The coals are black lumps with glowing faces in the gaps between them; flames are not included.
* **My reading of the pictures:** back sides, undersides, the inside of the wheelhouse, the hold and everything outside the frame of the pictures are my own additions.
