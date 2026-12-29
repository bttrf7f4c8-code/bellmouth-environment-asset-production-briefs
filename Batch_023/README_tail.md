## Materials to set up by hand
* `M_BM_HallGlass` (pump hall), `M_BM_WindowGlass` (meter dials, solar box, small windows), `M_BM_HarborGlass` (lamps): no textures, need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
  In the concept picture the hall glass has streaks of condensation; a vertical normal map in that material gives the look.
* `M_BM_LampGlow` is emissive and has no texture. Drive it with a parameter so that lamps can be switched. The `light` connection in the manifest says where the light belongs.
* `M_BM_FallingWater` (weirs of the pump hall): opaque streaks. Pan the texture along V, or hide the section and use a water effect.
* `M_BM_WaterFilm` (water in troughs, basins and wells) is a flat stand-in; swap it for the project's water.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; plain walls, paving, water in the basins, ground and lamp light are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Walking:** the well house 1243, the stair and dome of the cistern 1245, the platform of the sluice 1259 and two bays of the pump hall 1260 were checked with the walk checker of Tool Q against the finished
  files, once on the collision hulls and once on the visible mesh: 5 of 5 pass. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** a ray test finds every piece facing outward (`validation/orientation_report.json`).
* **Files:** every FBX was imported again into an empty Blender scene. Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **All moving things are static.** Rotors, sails, wheels and the pump lever are separate meshes with usable pivots, but there is no animation. Hand wheels on valves and weirs are part of their mesh.
* **Triangle counts:** the pump-hall parts are heavy for what they are (end wall 65,000, gable 54,000, bay 44,000) because every glazing bar and rivet is a mesh. They count on Nanite, and they carry glass, so they need the
  split described above. A far proxy should be a plain arch with a masked texture.
* **Thin bars** (glazing, scrollwork, grating) may shimmer in the distance.
* **Pump hall platforms** are 0.77 m clear beside a pump and closed where a `MainInlet` stands.
* **Loads and flow are rules of thumb.** Proportions were checked for plausibility, nothing was calculated.
* The symbols on switch house and bins are simple drawings of our own (zigzag, leaf, jar, bricks). Change them if the project has its own signs.
* Ladders on `0746` and `1246` need a ladder volume or climbing logic.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0743_YardWell_CurbAndLid`, `1243_WellHouse_Octagon`, `0750_RainKeg_WallBracket`, `1250_RainVats_TwinTrough`, `0751_CatchTrough_ForkedPosts`: pails, kegs and vats are made of staves, and one could look through the joints between them; on the small pails the inside wall also came out through the outside near the bottom. The joints are now grooves that close at the inside, and the inside follows the taper of the outside. Size, place and names are the same.
* `1260_PumpHall_MainInlet`: round the foot of the pipe one could see into the back of its flange through a ring-shaped gap. A collar closes it.
* `1260_PumpHall_WeirBay`: the gate post with screw and hand wheel at the start of the bay was cut in half and had no other half in the bay before; the railing had a gap of 10 cm at every joint. Each bay now carries whole posts and the railing runs through. `1260_PumpHall_WalkBay`: the railing posts at both ends are whole. The gate posts end in the coping and no longer show through the wall below it. At the open ends of both bays the cut faces no longer cover each other in one plane, and all cut parts are closed. `1242_FlywheelPump_CastHouse`: gap behind the ring closed. Origin, size, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1257_SwitchKiosk_RoundIron`: the grain of the two small arrows on the badge runs along them. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: the thin pipes of `0748_HousePipe_Elbow90` and `0749_HousePipe_StopcockBox` lie in their clips, the scrolls of `0752_CupRotor_WallBracket` meet the wall plate and each other, the copper cap of `0755_GardenLamp_TimberPost` sits on the post, the shaft flange of `1242_FlywheelPump_CastHouse` on the housing, the bucket of `1243_WellHouse_Octagon` hangs from the windlass, the lifting eye of `1247_MainPipe_BlankCover` and the gauges of `1249_MainPipe_SluiceValve` and `1260_PumpHall_MainInlet` (52 mm) sit on their pipe, the spreaders of `1251_Flume_TrestleBay3m` on the side boards, the scrolls of `1255_LampStandard_TwinArm` on the stay (31 mm), the dome of `1257_SwitchKiosk_RoundIron` on the wall, pipes and irons of `1260_PumpHall_ArchedBay` and `1260_PumpHall_PumpSet` on their supports, the bulbs of `0756_CageLamp_Bulkhead` and `1260_PumpHall_PendantLamp` in a brass socket, the scrolls of `1256_HoodedLantern_ScrollArm` on arm and wall bar (37 mm), the weed of `1248_MainPipe_Outfall` on its rim and the weed on `1259_SluiceOutfall_TwoGates` on the gate (13 to 61 mm in front of it). The posts and braces of `1258_SortingStation_ThreeBins` carry the roof now (they ended 5 cm below it). The strap of the pipe saddles ends on its feet, and the vent cap of the lanterns `1255` and `1256_HoodedLantern_ScrollArm` sits on their roof. The cage of the pendant lamp reaches its shade. In `1248_MainPipe_Outfall` an open ring of 3 cm between the straight barrel and the bend let one look into the pipe; there and in `1248_MainPipe_Elbow90` the barrel reaches into the bend now and a weld bead covers the joint. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `1260_PumpHall_PumpSet` 13 mm shorter, `1247_MainPipe_BlankCover` 15 mm shorter.
