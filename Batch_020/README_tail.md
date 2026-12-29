## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The white figure is 1.75 m tall, the cube 1 m. Fixed parts are shown with their
moving parts in place. The `_assembly_*.png` pictures join the finished meshes by their connection points; plain walls in them are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews` rebuilds everything in this folder, `python scenes.py` the assembly pictures (needs Batch_008 and Batch_019 with their .blend files).

## Tests
* **Walking:** the four stairs (0539, 0540, 1039, 1040) were checked with the walk checker of Tool Q against the finished files, once on the collision hulls and once on the visible mesh: 4 of 4 connect the street at
  -0.15 m with the floor at 3.0 m. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds 67 of 67 pieces facing outward. Seven had single parts turned inside out and were corrected before delivery.
* **Files:** every FBX was imported again into an empty Blender scene. Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **Stairs and cantilevers are designed by eye and rule of thumb.** Riser, going and headroom were checked, strength was not calculated.
* **0539:** the winding stair is tight. The treads are 0.98 m wide, but only 0.12 m deep next to the post. In the grid test the body passes; the real character may still brush the post.
* **0525:** the hood covers the stair of ORRA-0507 only in the place where that house has it.
* **1037:** the roof meets the wall at 3.94 m. Under a house with a 3.0 m storey it covers the sills of the next floor.
* **Lead** looks brownish in the low amber sun and can be taken for stone from a distance, most of all on the pipes 0530.
* **0541 onwards** (doors and windows, narrow and wide) are not made yet; the openings here take the windows of Batch_008.
* Long rows of the same roof bay repeat the same tiles. Break them up with chimneys, vents and lanterns.
* The leaves have simple box collision. A leaf that moves in the game needs its own movable actor.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0536_StoneCorbelBalcony_BowFront`: open undersides and ends closed. `0523_ShallowHipRoof_Pavilion4x4` and `1023_ShallowHipRoof_GabletEnd10m`: the feet of the metal hip rolls are closed. The wall plates of `0523` came through the slates beside the hips and now lie below them. On `1023` the ridge roll is closed at the small gable, and the soffit boards at the eave corners no longer lie in one plane. `0521_ClayGableRoof_SteepBay`: a tile bent at the joint of two bays lies flat again. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0535_TimberBalcony_NarrowBoarded`, `0537_TimberGallery_NarrowBay2m5`, `0537_TimberGallery_NarrowEnd`, `1025_FlatParapetRoof_TerracePergola`, `1035_TimberBalcony_Wide5m` and `1038_GalleryScreen_SlidingLeaf`: on brackets, arch boards, pergola beams and slats, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
* `1040_StoneStair_BroadLanding`: the open slit of 2.5 cm under the landing is closed, and mortar inside the steps keeps light from coming through the joints. The side towards the house is still open, as it stands against a wall. `1035_TimberBalcony_Wide5m`: the bosses on the crossed braces are closed at the back. Origin, size, connection points, collision and material names are unchanged.
* `0524_SawtoothRoof_NarrowBay2m5`: a batten lies under the lead of the ridge and the ends of the lead are closed; before, one saw between the tiles and the lead. The piece is 4 mm higher; origin, connection points, collision and material names are unchanged.
* `0539_TimberStair_Winding` and `1039_TimberStair_DoubleFlight`: the pointed caps of the newel posts now have four sides like the posts; before, they had five. Origin, size, connection points, collision and material names are unchanged.
* `1035_TimberBalcony_Wide5m` is 17 mm narrower and 5 mm less deep because its square caps now have four corners; origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the lead strips of `0522_SeamMetalRoof_BracketCanopy`, `0537_TimberGallery_NarrowBay2m5`, `0537_TimberGallery_NarrowEnd`, `1037_TimberGallery_WideBay5m` and `1037_TimberGallery_WideEnd` (11 to 24 mm), the latch of `0538_GalleryScreen_FoldingOuterLeaf` and plate and bolts of `1031_TimberTruss_RodTied12m` (12 mm). The outer posts of `0539_TimberStair_Winding` have a wider cap that sits on the post. The iron balls of `0522` sit on the bracket bar and its scroll lies on that bar and reaches the top bar (the balls hung up to 50 mm and the scrolls 126 mm away from it). In both `0537` parts the ties reach the wall (81 mm short before) and an upper plate carries the rafters (about 8 cm above the beam before). The arms of the two brackets of `0522_SeamMetalRoof_BracketCanopy` reach the front edge of the roof (they ended 16 cm behind it). Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0538_GalleryScreen_FoldingOuterLeaf` 5 mm less deep, `1037_TimberGallery_WideEnd` 4 mm higher.
