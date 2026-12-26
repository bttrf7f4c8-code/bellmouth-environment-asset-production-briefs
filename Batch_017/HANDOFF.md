# Handoff: Orra / Bellmouth, Batch_017 (wildlife and lore ruins)

**What this is.** 40 original asset families, catalog rows ORRA-0421 to 0460, with companion meshes (saddle, single fish, closed butterfly, empty nest, plaque without sign, plinth of the
statue, four pieces for the rubble kit and others).

**What you are asked to do.** Import into a sandbox project, not the live Orra project.
1. Place 0436 with its saddle at the same point. The saddle must sit on the back without a gap.
2. Walk into 0444, 0445 and 0453, through 0447, and up the stair of 0454 into the lever room. Write down every place where the capsule sticks.
3. Set 0450 into a slope and check that its raw back is covered.
4. Compare the frame time in front of 0454 with Nanite on and off. That number is missing here.
5. Tell us which animals should move. They need a rig, and the joint positions in `rig_joints.json` are only a start.

**Please decide.** Whether the abstract sign on 0441 may stand for the Brotherhood. The brief asks for a sign but does not describe one. `ORRA-0441_ReliefPlaque_Blank` is there if you want another.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height were used to look for surfaces
seen from behind. A capsule was walked through the ruins that can be entered. See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
