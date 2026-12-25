# Handoff: Orra / Bellmouth, Batch_002 (terrain and rock)

**What this is.** 20 original environment assets, catalog rows ORRA-0121 to ORRA-0140, plus 5 loose companion stones: 25 meshes.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Test the 1 m cube first
(`meshes/ORRA_REF_Cube1m.fbx` must measure 100 x 100 x 100 units). Follow `UNREAL_IMPORT.md`. Report scale, orientation, collision,
walkability of the cave, Nanite behaviour and frame cost. Say which pieces Bellmouth already has.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured: 23 pass, 2 pass with a warning, 0 fail. All nine joints
between repeating modules line up. The cave corridor is clear at 1.8 m wide and 2.2 m high.

**Not checked.** Anything in Unreal.

**Known weak points**
* Open ends of 0121, 0126, 0128, 0130, 0137, 0138 and 0139 show a slit of about 3.5 cm, worst on the riverbank (0126). Cover the last module of a run.
* The overhanging ledge (0127) reads as a pedestal rock. The small rock cluster (0124) is plain.
* The talus slope (0125) needs a cliff behind it. The damp hollow (0136) must be sunk into the ground.
* The rock shelter (0129) drops to 0.33 m headroom at its lowest point.
* The far ridge (0140) is for distance only. Long runs of one cliff module look repeated.
* 0131 has 3 duplicate triangles. 0133 has a 1.9 mm step at its closed ends.
