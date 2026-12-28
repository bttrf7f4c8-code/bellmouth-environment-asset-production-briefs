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
