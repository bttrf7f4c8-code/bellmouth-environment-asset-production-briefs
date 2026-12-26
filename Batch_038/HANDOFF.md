# Handoff: Orra / Bellmouth, Batch_038 (markets and food, household and communal)

**What this is.** 40 original environment assets, catalog rows ORRA-0861 to 0880 (household) and ORRA-1361 to 1380 (communal), and seven companion pieces with their own pivot. They extend the set of Batch_013.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the notes in `README.md`.
1. Put the seven moving parts on their fixed parts with the points under `snap.connections`: beam on `0863`, star on `0872`, bell on `0875`, lid on `0876`, arm on `1363`, three jars on `1369`, drawer in `1376`. Tip one jar by 75 degrees and pull the
   drawer out by 0.30 m. Report whether anything cuts or turns the wrong way (Blender +Y is Unreal -Y).
2. Put the hood `0880` on the hand truck `ORRA-0901` and the canopy `1380` on the long dray `ORRA-1401`. Report whether the clamps sit on the rails.
3. Walk a 1.80 m character in front of `0878`, `1377`, `1378` and `1380`. Report whether the head touches cloth or lamps.
4. Hang `1370` under a ceiling of 3.35 m or more and `0870` and `0871` at a house wall.
5. Set up the seven tinted materials from the table in `README.md`. Report whether the peas, lentils, the smoked fish and the folded cloths look right.
6. Report frame cost for `1361`, `1378`, `1372` and `1364` with and without Nanite.

**Checked.** Every FBX was re-imported into an empty Blender scene; the result per piece is in `validation/`. The movements, the seat on the two carts and the clear heights were measured with the finished files (`validation/fit_report.json`).

**Not checked.** Anything in Unreal: Nanite, collision, walking, light, the look of cloth, glass and leaves. No LODs were made by hand.

**Questions for the project owner** and known weak points are at the end of `README.md`.
