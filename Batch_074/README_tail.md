
## Materials to set up by hand
* **Translucent:** `M_BM_LampGlass` (lamp, storage jar). **Emissive** without textures: `M_BM_LampGlow` (bulb).
* `M_BM_FoliageAtlas` (tree, bough, shrubs, lavender, sprigs, pot plant) is **two-sided**. The leaves are modelled, so no opacity mask is needed.
* Painted skins: `M_BM_SkinMackerel`, `M_BM_SkinCatTabby`, `M_BM_SkinSwallow`, `M_BM_SkinSwallowAtRest` belong to these meshes only.
* New surfaces that can be reused: `M_BM_IceShards`, `M_BM_BladderWeed`, `M_BM_WashLinen`, `M_BM_Enamel`, `M_BM_ZincSheet`, `M_BM_BarkFig`, `M_BM_MelonSkins`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of earlier batches (construction kit, range, chair, wash fountain, handcart, stone bridge, punt and others). Water, ground and the figure are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Overlaps:** in five assembled places (kitchen, market, garden, washing arcade, bridge arch) every pair of collision bodies was compared. No two pieces stand in each other by accident; twelve pairs overlap on purpose: walls that meet in a corner, window sashes in their frame, the coat on its chair, the nets on their railing, the arcade on the wash trough and its neighbour, and the two parts of the bridge.
* **Faces in the same plane:** none between two neighbouring pieces. Inside a piece the check found 3 cm² under one foot of the window bench and 26 cm² at the sack on the melon cart.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches all 11 targets in kitchen, market, garden and washing arcade. The bridge arch stands in water and has no walking target. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 40 of 40 pieces face outward.
* **Files:** every FBX was imported again into an empty Blender scene: 40 files, no failure. 16 files carry a notice: finer or coarser texture detail than the usual value on small parts (13), origin outside the body on purpose because the piece hangs on another one (5), faces lying on each other where threads of the net cross (1), one hint about face directions at the crumb of the loaf (1). Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Curtain, stall cloth, sheets and birds are frozen in one pose. For movement use a wind function in the material or cloth simulation.
* **The ice is opaque and looks a little like paper scraps close up.** You cannot look into the splinters. Translucent splinters would cost a lot of drawing time with more than 600 pieces in one bin.
* **Goods are part of the mesh.** Fish, pears, melons, shelf ware and linen cannot be picked up one by one.
* **Thin parts** (cat's whiskers, net, twine, lavender stalks) may shimmer in the distance. Check them with temporal anti-aliasing.
* **Open on the hidden side, on purpose:** the swallow nests (side that sits on the wall) and the fig bough (cut end that goes into a limb of the tree). Do not hang them free in the air.
* **The swallow nests look a little woven.** The mud pellets lie in regular rows; real nests are more irregular.
* **Heavy pieces:** see the triangle column. They are meant for Nanite; without it use the reduced levels from tool O.
* **My reading of the pictures:** back sides, undersides and everything outside the frame of the picture are my own additions.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0401_HandcartLoad_Melons`: the neck of the tied sack is closed. Origin, size, connection points, collision and material names are unchanged.
