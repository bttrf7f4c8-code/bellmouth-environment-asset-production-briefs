## Known weak points

* Nothing here has been seen in Unreal: scale, collision, materials and frame time are untested there.
* **No animal is rigged or animated.** An animal that stands perfectly still is noticed after a few seconds. Use them far off, asleep or for a moment, until there is a rig.
* The coat of the mammals is a painted surface with a few tufts of real geometry, not a hair system. Closer than about 2 m it looks smooth.
* The large ruins are heavy (up to about 430,000 triangles) because every stone is a separate body. They are meant for Nanite. Without Nanite they need LODs before they can be used.
* The broken window panes use the translucent glass of the kit: no Nanite on that part, and it costs overdraw.
* Doors, gate leaf, signal arms, levers and the wind cup do not move.
* The collision of the ruins follows walls, steps and floors. Loose stones, ivy, fallen sheets and glass have none.
* Rubble and weeds are part of the meshes. When you place the same ruin twice, turn it and cover one side.
* The figure and the cube in the previews are for scale only; they are not part of any file.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0444_ObservationShelter`, `0445_HouseShell`, both stumps of `0446_RubbleKit`, `0447_BrokenArch`, `0450_UndergroundEntrance`, `0453_ObservatoryDome`, `0454_SignalTower`, `0459_ResearchAnnex` and `0460_BuriedFoundation`: the ruin walls now have a rubble core between the two faces, so far less light comes through the joints. In `0450` the paving of the passage now runs under the side walls. Origin, size, connection points, collision and material names are unchanged.
* `0427_Dragonfly` and `0427_Dragonfly_NoReed`: the eyes are closed at the back and sit on the head; before, they were open half shells that stood off it. `0428_CoastalCrab`: the eyes now stand on stalks that grow out of the shell and sit in a cup; before, the shell had torn faces and small holes in front of them; the texture `T_BM_SkinCrab` was made again to fit. Origin, size, connection points, collision and material names are unchanged.
* `0458_MemorialStair`: the stone ball on the end of the right wall and the coping stones now rest on the wall; before, the ball hung 3 cm above it. `0454_SignalTower`: the two signal wires no longer lie in each other. Origin, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: one stone of `0442_SkyMosaic`, a floor board of `0445_HouseShell`, the lid of `0449_InstrumentCasing`, the sill plate of `0453_ObservatoryDome`, a stay of `0448_SolarCollector`, rail and root of `0450_UndergroundEntrance`, the bar of `0455_SealedArchiveDoor` and boards of `0454_SignalTower` (10 to 18 mm). The two arms of the signal tower turn on an axle in the post, and their wires end on a crank. The spokes of the graduated arc of `0449_InstrumentCasing` start at the axle, and its marks touch the arc. Origin, module size, connection points, collision and material names are unchanged. With the moved parts the outside size changes a little: `0449_InstrumentCasing` 26 mm lower, `0450_UndergroundEntrance` 12 mm less deep.
