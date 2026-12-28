## Shared materials
Only shared materials, no new one and no new tint: `M_BM_TimberWeathered`, `M_BM_TimberEndGrain`, `M_BM_JointGrit`, `M_BM_CastIron`, `M_BM_LimePlaster`, `M_BM_LeadSheet`, `M_BM_IronPaintGreen` and the sage green tint of `M_BM_PaintedTimber` that the kit doors already have. Import each texture name once into one shared folder. All materials are opaque and one-sided. `T_BM_Moss` lies in `textures/` without a slot of its own: the master material blends it in where the green vertex colour asks for moss, here at the roofs. The manifest checker therefore names these three files as unlisted.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of Batch_018 and Batch_034. Ground, sky and figure are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the houses and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** hips, valleys, corners and eaves of the three houses were put together on their connection points: 9, 16 and 23 joints, widest gap 0.00 mm between the points. Inside the pieces boards end 0.8 mm before the joint line, as everywhere in the kit; the lead of the valley laps over it.
* **Overlaps:** every pair of collision bodies in the three houses was compared (149, 127 and 64 pieces). None stand in each other; those that overlap are meant to, such as posts in wall ends and roof slabs on gables.
* **Joints seen close:** no new piece has a visible face in one plane with a neighbour. The test lists some pairs in the two larger houses; they belong to finished pieces of Batch_018 (undersides of stone walls, mortar behind stones, and 31 cm2 where the gable `0229` stands on the wall `0225`).
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches every target: 5 of 5 in the L-shaped house, 6 of 6 in the hipped house, 2 of 2 in the house with cut corners. In the hipped house the balcony door is shut, so the upper floor is reached over the inner stair and through the stair well. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 21 of 21 pieces face outward. No piece has open ends or a place where one sees into a body, except the hidden backs of the panels inside the door leaf and the shafts of pegs and nails.
* **Files:** every FBX was imported again into an empty Blender scene: 21 files, no failure. Notices concern the origin, which lies outside the body on purpose: at roof pieces it is the corner of the walls at the height of the wall head. Results per piece are in `validation/`.
* **What the checks and pictures found and what was corrected before delivery:** boards cut at a slant through their sawn end stayed open, lids then stood 1 mm beside their boards; the row of shakes near the top of the 4 m corner was missing; the lead of the valley met the lead of the eave in a straight joint instead of lapping over it; the sawn ends of the hip log and cap boards showed long grain; the two eave boards of the inner corner left a slit; light came through beside the end rails; an open inner door blocked the front door of the hipped house.

## Known weak points
* Nothing here has been seen in Unreal.
* **Only this roof pitch, only right angles.** There is no hip or valley for other pitches, no valley into a lower roof and no dormer.
* **Hip and valley rows carry the plain shake roof only.** The other coverings of the kit (skylight 1231, step cheek 1731, stone weights 2231, spliced tails 2731) meet them only over an ordinary panel in between.
* **No roof over the corners 1230 with a gable**, and none for a 4 m cut corner on a house less than 8 m deep.
* **The hulls of the roof pieces are simple slabs.** They keep a character on the roof surface but do not follow caps, struts or gutter.
* **Inner walls stand on the grid line.** A stair or a door right behind the wall can be blocked by its thickness; the walk test found one such place in the first layout of the hipped house.
* **The bay window corner `ORRA-1230_AngledCorner_BayWindow` (Batch_034) had an open slit of 4 cm on both sides of the bay**, seen from inside. The fault lay in that piece and is repaired there; use the current Batch_034.
* **Two equal panels side by side show the same boards**, as everywhere in the kit.
* **Two roofs over cut corners directly side by side do not work** when both are `RoofCorner_Cut2m` or `Cut4m`: each brings the same hip caps, so up to 3,090 cm2 lie in one plane and would flicker. Keep a roof panel between them. `RoofCorner_Cut1m` may stand beside any of them.
* **`FloorPanel_StairWell_Long`** has its edge boards in one plane with the wall heads of 0730, 1224, 1227 and 2724 (up to 155 cm2) on the side x0. On all other walls it fits.
* Since 2026-12-28 the assembler of `tools/J_construction_kit` knows these pieces and refuses such pairs; three of its examples use them (`hipped_house`, `l_house`, `corner_house`).
* **Sizes are rules of thumb.** Rafters, beams and struts were chosen for plausible proportions, nothing was calculated.
