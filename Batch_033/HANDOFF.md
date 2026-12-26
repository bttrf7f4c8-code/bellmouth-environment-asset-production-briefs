# Handoff: Orra / Bellmouth, Batch_033 (water and shore, narrow and wide forms)

**What this is.** 40 original water pieces, catalog rows ORRA-0641 to 0660 and ORRA-1141 to 1160. They extend Batch_003 and use the same water materials.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. `WATER_IN_UNREAL.md` has the settings.
1. Build the water material of `WATER_IN_UNREAL.md` first; without it the water meshes are plain grey sheets.
2. Import `ORRA-1141`, `1142`, `1154` and `1160` and join them on `downstream`. Check that banks, stones and water run through without a step.
3. Do the same with the rill: `ORRA-0641`, `0642`, `0654`, `0656`, `0658`.
4. Put `ORRA-1153` against a slope and compare it with the project owner's concept picture of the spring.
5. Walk down the steps of `ORRA-0645`, `1143`, `1145` and `1157`.
6. Measure frame time with Nanite on for `ORRA-1145`, `1153` and `1159`.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured; surfaces, repeating ends and walking routes were tested there. See `validation/` and the test section of `README.md`.

**Not checked.** Anything in Unreal: the water materials, Nanite, landscape cut-outs, collision against the real player capsule. Weak points are listed at the end of `README.md`.

**Open question for the project owner.** The round field in the gable of `ORRA-1153` is plain. The concept picture has a circle sign there; if it means something in the story, say what, and it can be carved in.
