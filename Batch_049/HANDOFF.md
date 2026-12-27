# Handoff: Orra / Bellmouth, Batch_049 (shop fronts under the arcade, on the quay, repaired)

**What this is.** 60 original asset families: catalog rows ORRA-1561 to 1580 (V4, deep arcade), ORRA-2061 to 2080 (V5, harbour-facing) and ORRA-2561 to 2580 (V6, repaired older shops): fronts, arcade slices, serving
windows, kiosks, counters, booths, awnings, signs, piers, tile bands, numbers, show cases and night-shift signals. Doors, sashes, flaps, shutters, cloths, glass and goods are separate meshes.
V1 of the same subjects is in Batch_018, V2 and V3 in Batch_029.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the tables in `README.md`.
1. Put `ORRA-1561_SailArcade_Front` and `ORRA-1561_ArcadeStone_4m` at the same point, hang the door leaf on its connection and put `ORRA-1576_ArcadePier_Respond` at x = 0 and 4.00 m. Check scale and that fronts face -Y in
   Blender, +Y in Unreal.
2. Walk from the street (z = -0.15 m) up into the arcade and through the open door of 1561 and 1565.
3. Put two quay fronts in a row with `ORRA-2076_QuayPier_Battered` between them: 5.50 m from front to front.
4. Turn the parts of 2062 (flaps), 2063 (two linked leaves), 2070 (four gate leaves) and 1570 (panels) through the ranges in the README.
5. Compare the draw cost of an arcade row of four bays with and without the goods meshes.
6. Set up the clear glass with Nanite off, among it the four moving parts that carry their own glass (see "Glass and light").
7. Try the three signals 1580, 2080 and 2580 in both states with a light of about 1800 K.
8. Compare with `previews/_assembly_*.png`: arcade_walk, arcade_street, arcade_corner, quay_a, quay_b, quay_c, mended_a, mended_b, landing, awnings, fittings, hall.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. Surfaces face outwards. Every moving part was turned or slid through its range against its front. Joints with piers and pilasters were cut-tested.
See `validation/` and the end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, moving parts, glass, light and frame cost.
