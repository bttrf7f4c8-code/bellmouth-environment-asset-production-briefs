# Handoff: Orra / Bellmouth, Batch_027 (roads, stairs and bridges, narrow and wide)

**What this is.** 37 original environment assets with companion pieces, 49 meshes: catalog rows ORRA-0601 to 0620 (footpath) and ORRA-1102 to 1120 (service route). Three rows of these ranges
(0602, 0610, 1101) are in Batch_011.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Build the pipe bridge from its seven pieces with the X positions in `README.md`. Report steps in the cables, the main and the handrail, and whether the view matches the concept picture.
2. Build the stone bridge over water at z = -5.0 and send a boat under it (`ORRA-0901` or the workboat of the harbour set).
3. Walk every path piece and all stairs once in each direction, also along the edges.
4. Push a wide capsule (0.75 m radius) through `1106`, `1109`, `1118` and `1119`: these are meant for carts.
5. Put `1103` between two `StreetTrack_InSetts` pieces of Batch_024 and report a step or a gap at the rails.
6. Measure the cost of the stone bridge with Nanite on and off.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, wind, light, the look of the materials. No LODs were made by hand.

Known weak points are at the end of `README.md`.
