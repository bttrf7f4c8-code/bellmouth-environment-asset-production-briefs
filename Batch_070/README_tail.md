## Materials to set up by hand
* Glass: `M_BM_HallGlass`, `M_BM_HarborGlass` are **translucent**, listed under `materials` in the manifest. The panes of the hall and the hangar are thin closed boxes.
* `M_BM_HarborWeed`: **Two Sided** (weed is single ribbons).

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the four landmarks put together on their connection points. Water, grass, ground and banks are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Joints:** all four places were put together on their connection points. Bridge: 8 pieces, 7 joints. Tower: 7 pieces, 6 joints. Shipyard hall: 6 pieces, 5 joints. Airfield: 51 pieces, 4 joints at the hangar. Widest gap 0.00 mm.
* **Overlaps:** every pair of collision bodies was compared, without exceptions. Nine pairs overlap, all of them joined pieces that are meant to reach into each other: tower head in tower foot 0.50 m, land arch in tower foot 0.35 m, arch shoes in the springing stones 0.32 m, portal and first bay of the yard hall 0.40 m, front, back and bay of the hangar 0.12 m. Nothing else touches.
* **Joints seen close:** a separate test looks for faces of two neighbouring pieces that lie in the same plane (they would flicker). None is left in the four places.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) gets from the middle of the bridge to both ends of the land arches and on to both footways, from the quay to the back of the shipyard hall, and from the runway over the apron into the hangar. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 25 of 25 pieces face outward. A second test looks from outside for places where one sees into a hollow mesh: nothing found (limit 0.3 % of the surface).
* **Files:** every FBX was imported again into an empty Blender scene: 25 files, no failure and no notice. Results per piece are in `validation/`.
* **What the checks found and what was corrected before delivery:** slivers without thickness at both ends of `YardHall_Bay6`; tufts of grass on the runway slabs without texture coordinates; open backs on the hubs of the clock hands; mortar sheets behind the stones that met in the same plane at the corners of the towers; open gaps between the springing stones and the walls of the land arches; two door leaves of the hangar that stood 6 cm in each other; bearing plates of the arch and a string course of the land arch that lay in one plane with the stones beside them.
* **Left as it is:** `YardHall_GlassGable` has two spots of 24 cm² where two faces of the same iron lie in one plane, on the underside at the plinth.

## Known weak points
* Nothing here has been seen in Unreal.
* **Triangle counts above 100,000:** `ArchBridge_TowerFoot` 134,048, `ArchBridge_Span24` 127,034, `ArchBridge_LandArch8m` 116,604, `ArchBridge_TowerHead` 103,834. They count on Nanite. Without Nanite they need LODs.
* **The bridge lattice is thin.** Bars of 60 to 90 mm may shimmer from the far side of the harbour. Check it with temporal anti-aliasing; a far version with a painted lattice may be needed.
* **Much glass in the hall.** The vault of every bay is translucent. Several bays behind each other are drawn through each other; watch the frame time.
* **The tower is closed.** Door, shaft and clock storey have no inside. The gate in the base is a niche with a closed door.
* **The clock does not run by itself,** the bell does not swing, the windsock does not blow and the hangar doors do not slide. The parts have their pivots where the motion needs them.
* **Repeats:** three equal shafts show the same stones. Turn every second one by 90 degrees, as the test layout does.
* **Sizes are rules of thumb.** Iron sections, spans and foundations were chosen for plausible proportions, not calculated.
* **My reading of the pictures:** the pictures show the landmarks from one side only. Backs, insides and the joints to the town are my own additions. The dial has twelve strokes; whether Orra counts twelve hours is not known to me.
