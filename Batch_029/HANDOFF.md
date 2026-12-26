# Handoff: Orra / Bellmouth, Batch_029 (shop fronts and shop fittings, lane and market versions)

**What this is.** 40 original asset families: catalog rows ORRA-0561 to ORRA-0580 (V2, lane fronts 3.00 m wide and small fittings) and ORRA-1061 to ORRA-1080 (V3, market fronts 7.00 m wide and large
fittings). Glass, doors, flaps, awnings and goods are separate meshes; moving ones have the pivot on the hinge or slide line. The V1 pieces of the same subjects are ORRA-0061 to ORRA-0080 in Batch_018.

**What you are asked to do.** Import into a sandbox project, not the live Orra project. Follow `UNREAL_IMPORT.md` and the tables in `README.md`.
1. Set `ORRA-0562_PantryLane_Front`, a front of Batch_018 and `ORRA-1062_MarketStore_Front` side by side at x = 0, 3.00 and 7.00 m. Put `ORRA-0576_RoundPilaster_Mid` on the joints. Floor, base, wall face and
   wall head must run through without a step.
2. Hang the doors of these fronts on their `hinge` points and open them by the angles in `README.md`. They must swing to the street, not into the shop.
3. Put an own floor at z = 0 behind the fronts and walk in from a street at z = -0.15 m: `1065_Drapery_Front` (0.98 m beside the glass case), `1066_FishHall_Front` (open passage), `0565_TailorLane_Front`.
4. Place `ORRA-1063_BakeryFront_Front` with its glass, awning, bread, door, night boards and oven wall. Put a warm point light on `fire_light` of the oven wall.
5. Build `ORRA-1073_ShaftAwning_Rail` with front bar, cloth and eight arms in both states, open and closed. This is the piece with the most separate angles.
6. Set `ORRA-1069_RepairPavilion_Body` with four flaps, eight stays and the door on the street at z = -0.15 m and walk around and into it.
7. Set up see-through glass (Nanite off) for one front and dark opaque glass for another and compare the cost.
8. Give `M_BM_LampGlow` an emissive material and test `0580` and `1080`: turn the shade, open the flaps one by one.
9. Compare with `previews/_assembly_*.png`: lanes, markets, bakery, family (one trade in three widths), square, fittings, awnings, hall.

**Checked.** Every FBX was re-imported into an empty Blender scene and measured. Surfaces face outwards. Every moving part was moved through its range against the fixed parts of its set. Pilasters were set on the
ends of every front. A body of 0.68 x 1.92 m was led from the street through the open doors to a floor behind the front, once against the collision hulls and once against the visible faces. See `validation/` and the
end of `README.md`.

**Not checked.** Anything in Unreal: Nanite, collision, moving parts, glass, light and frame cost.
