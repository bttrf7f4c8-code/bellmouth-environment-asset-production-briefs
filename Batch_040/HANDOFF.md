# Handoff: Orra / Bellmouth, Batch_040 (wildlife, young and full-grown)

**What this is.** 40 original environment assets, catalog rows ORRA-0921 to 0940 (young animals and small specimens) and ORRA-1421 to 1440 (full-grown animals and large specimens), with companion pieces. They extend the wildlife set of Batch_017.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Put each young animal beside its relative from Batch_017. Report coats that do not look like one family.
2. Check the wing material of `0927` and `1427`: transparent, two-sided, no sorting errors against the reed.
3. Put the saddle `ORRA-1436_PackAnimal_Large_Saddle` on `ORRA-1436_PackAnimal_Large` with the same transform. Report places where the coat comes through the blanket.
4. Move the schools `0930` and `1430` in the material with UV2 and report whether the swing looks natural.
5. Place `1440` on a slope and on flat ground. Report whether its lower edge shows.
6. Report frame cost for ten goats and for the nest `0939` with and without Nanite.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`.

**Not checked.** Anything in Unreal: Nanite, collision, the look of fur cards and wings. No LODs were made by hand, no animal is rigged.

**Known weak points** are at the end of `README.md`.
