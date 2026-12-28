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
