# Handoff: Orra / Bellmouth, Batch_039 (containers, carryable and freight versions)

**What this is.** 40 original environment assets, catalog rows ORRA-0881 to 0900 (carryable) and ORRA-1381 to 1400 (freight). They extend the container set of Batch_014.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Reimport the raw pine textures of this batch over the ones of Batch_014 and the later batches that use them (list in `README.md`).
2. Put five compact pieces on a table and look at them from 0.5 m. Report textures that look soft.
3. Lift `1382`, `1386` and `1400` with a crane hook on the lugs. Report whether the hook of the crane set fits the hole.
4. Walk around `1384`. Report whether a character gets stuck between the boards; only the base, the standing corner and the leaning side have collision.
5. Check the glass of `0897` and `1397` with the translucent window material.
6. Report frame cost for `1381`, `1382` and `1390` with and without Nanite.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`.

**Not checked.** Anything in Unreal: Nanite, collision, physics, the look of cloth and glass. No LODs were made by hand.

**Questions for the project owner** and known weak points are at the end of `README.md`.
