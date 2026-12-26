# Handoff: Orra / Bellmouth, Batch_023 (water and town utilities, household and communal)

**What this is.** 40 original environment assets, catalog rows ORRA-0741 to 0760 (household) and ORRA-1241 to 1260 (communal), with their companion pieces. They extend the utilities set of Batch_010.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Build the pump hall from the table in `README.md`: six bays, both gables, floor bays, four basin bays. Walk in through the door, along the grating and up to both platforms. Report where the character sticks and any gap at the joints.
2. Set up the hall glass (Nanite off for that section) and look at the hall against the low sun. Report shimmer of the glazing bars.
3. Join three straight mains, one bend and the sluice valve. Report gaps at the flanges.
4. Put head and rotor on `0753`, `1252` and `1253` at the seats in the manifest and turn them about their axes. Report wobble or parts that collide.
5. Walk the outside stair of the cistern drum `1245` and the path over the sluice wall `1259`.
6. Hang `1256` at 3.6 m on a facade and put a light at its `light` point.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. The walking test results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Known weak points** are listed at the end of `README.md`.
