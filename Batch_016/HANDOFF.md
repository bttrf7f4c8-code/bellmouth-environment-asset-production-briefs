# Handoff: Orra / Bellmouth, Batch_016 (surfaces, decals, wayfinding)

**What this is.** 40 original asset families, catalog rows ORRA-0461 to 0500: 16 tileable materials, 4 decals and 20 signs, with companion meshes (signs without words, ten number tiles,
map sheet, pole and flag apart, a "closed" version of the clinic sign).

**What you are asked to do.** Work in a sandbox project, not the live Orra project.
1. Import the texture sets of 0461, 0470 and 0472 and set them up as described in `README.md`. Lay each on a plane of 10 x 10 m and look at the repeat from eye height.
2. Try one ground material with Nanite displacement and one without, and write down the frame time on the RTX 5070. That number is missing here.
3. Project the four decals on a wall and on the ground.
4. Place 0481, 0487 and 0493. Read the words from 10 m in the low sun of the map. If they are too dark, brighten `M_BM_BrassAged` on the signs before you change the letters.
5. Put your own word on one `_Blank` sign with `make_word.py`.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured, the direction of all surfaces was tested, and rays from player eye height were used to look for surfaces
seen from behind. Every surface was looked at as a 2 x 2 repeat. See `validation/`.

**Not checked.** Anything in Unreal. Weak points are listed at the end of `README.md`.
