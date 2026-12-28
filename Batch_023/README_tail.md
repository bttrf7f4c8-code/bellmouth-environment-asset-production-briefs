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
