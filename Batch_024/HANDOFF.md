# Handoff: Orra / Bellmouth, Batch_024 (vehicles and travel, compact and larger)

**What this is.** 40 original environment assets, catalog rows ORRA-0901 to 0920 (compact) and ORRA-1401 to 1420 (larger), and two companion pieces. They extend the vehicle set of Batch_015.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the material notes in `README.md`.
1. Lay three straight pieces, a curve and a point of the street track into a test street. Report gaps at the joints and any step a character can feel.
2. Put the tram `1418` on the track 0.28 m lower than its pivot suggests, the island `0912` with its two ramps beside it. Walk up the ramp and past the rail.
3. Set up the glass (Nanite off for those sections) and look at the tram and the canopy `1416` against the low sun. Report shimmer.
4. Put the launch `0905`, the workboat `1406` and the steam ferry `1405` on the water. Report where water shows inside a hull.
5. Walk the cart ramp of `1412`, and into the hut `1420`. Report where the character sticks.
6. Compare the tram with the street picture and tell us what differs from what the project owner wants.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. The walking test results are in `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of the materials. No LODs were made by hand.

**Questions for the project owner** and known weak points are at the end of `README.md`.
