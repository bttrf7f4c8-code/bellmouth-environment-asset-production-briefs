# Batch_003 - Water, shore and wet ground

Catalog rows **ORRA-0141 to ORRA-0160** (variant V1, `P1_Map_Core`). {{NP}} of 20 primary assets passed the file checks. With companions and one alternate there
are {{NA}} FBX files ({{NV}} passed, {{TRI}} triangles in total). Companions and alternates carry the same ID and are **not** extra rows.

Staging only. Nothing here touches the live Orra project, and nothing has been opened in Unreal.

## How the kit works

* **Solid and water are separate FBX files.** Nanite does not support translucent or Single Layer Water materials. Beds and structures are meant for
  Nanite; `_WaterSurface` files are ordinary meshes. Place both at the same transform. Leave the water file out for a dry version.
* **z = 0 is bank or ground grade.** Channels are cut below it, so the landscape needs a hole or a lowered strip under them.
* Flow runs along +X, except the weir and the spring, which flow towards -Y.
* **Stream family:** 0141 (straight), 0142 (45 degree bend, 6 m centre-line radius), 0154 (ford) and the top of the 0158 cliff share one 3 m wide end
  section and one water level (-0.18 m). Chain them at the `connections` in the manifest. Exit of the bend: (4.2426, 1.7574), heading 45 degrees.
* 0148 is laid out on 0149: use the same transform for both.
* Do not scale the stream, canal, ditch or millrace pieces on one axis; the masonry and the joints would no longer match.

## Assets

Sizes in metres, x / y / z. "Water" is the water level in local z.

| Name | Role | Size | Snap module | Water | Triangles | Nanite | Hulls | File check | Pivot |
|---|---|---|---|---|---|---|---|---|---|
{{ROWS}}

{{NOTES}}

## Materials

Tile size in metres. BC is sRGB; N is DirectX (sRGB off, Normalmap); ORM is AO / Roughness / Metallic (sRGB off, Masks); `_M` files are linear masks.

| Slot | Kind | Tile | Textures |
|---|---|---|---|
{{MATS}}

**Solid meshes, vertex colour `Col`:** R = wetness, G = moss, B = grime, A = random value per stone. Wetness should darken the base colour and lower
roughness. `M_BM_ReedBlade` must be two-sided. Use Two Sided Foliage shading, and put wind only on that slot.

**Water sheets, vertex colour `Col`:** R = depth (0 at the shoreline, 1 = deep), G = foam or edge mask, B = flow speed, A = unused.
UV0 is in metres with U along the current, so panning along U follows the bends.

## Unreal water recipe (not tested in the engine)

One master material with static switches, or two. Suggested split for an RTX 5070:

| Use | Shading model | Why |
|---|---|---|
| Stream, bend, ford, canal, weir pools, millrace, marsh, harbour | **Single Layer Water** | Real depth absorption, writes depth, one layer of cost. Good default for anything deeper than about 5 cm. |
| Waterfall and weir faces (`M_BM_WaterfallSheet`) | Translucent, Surface TranslucencyVolume; or Masked with dithering | Several sheets overlap. Masked is cheaper if the fall fills the screen. |
| Puddle (`M_BM_PuddleFilm`), foam card (`M_BM_FoamEdge`) | Translucent, or a Deferred Decal | Millimetre-thin film. For many puddles, a wetness mask in the ground material is cheaper than meshes. |

1. **Normals:** `T_BM_WaterRipple_N` twice: UV0 and UV0 x 0.43, panned along U at `Speed x VertexColor.B` and 0.6 of that. Blend with BlendAngleCorrectedNormals.
   Start at 0.6 strength for streams and 0.2 for still water.
2. **Colour (Single Layer Water):** start with Absorption around (0.35, 0.10, 0.08) per metre and a little Scattering for the stream; raise absorption in
   blue and green for the brown marsh and flooded path. Units and feel need tuning in the engine.
3. **Foam:** `T_BM_WaterFoam_M` (sample at UV0 x 0.5, 2 m tile) is a foam *height* with a flat histogram, and vertex G is the *coverage*:
   `Foam = smoothstep(1 - G, 1 - G + 0.22, M)`. Low G gives torn strands, high G gives closed foam. Lerp base colour to 0.7, roughness to 0.6 and opacity
   to 0.92 with it. Pan with the current. Falls: `T_BM_WaterfallStreaks_M` at UV0, softer edge (0.6), times 0.7, plus `0.18 x G` as a thin film; pan along
   +U at 3-6 m/s.
4. **Roughness** 0.03 to 0.08, **Specular** 0.255 (IOR 1.33).
5. Turn off shadow casting on water sheets. Use Lumen reflections; reserve ray-traced translucency for screenshots.
6. **Puddle:** G is an edge mask, not foam. Opacity = 1 - G.
7. **Harbour:** `T_BM_HarborEdgeMask_M` with UV0 / 8. If a UE Water body is used for the harbour, use only this mask and skip the mesh.

Splash, mist and spray are not included. Add them with Niagara at `pool_level` (0158) and at the weir toe.

## Checks

**Tool M** re-imported every FBX and compared it with the manifest. Remaining warnings:

| Check | Result | Files | Which | First message |
|---|---|---|---|---|
{{WARN}}

The `pivot` warnings are expected: water sheets share the origin of their bed, which lies at bank grade above the water (0160: the origin is on the crest line).

Tool M skips the three water materials. They have no base colour or ORM map, so their maps are listed as `shader_maps` in the manifest and Tool L reports
those four files as unlisted. `HarborWaterOpen` is flagged as a repeated mesh: same waves on purpose, different vertex masks.

`validation/check_ford_and_hulls.py`: the ford passes (largest gap and height step are in `validation/ford_and_hulls.json`), and no collision hull fills a channel at the 17
points tested.

**Seams between different stream pieces** (`validation/check_stream_family.py`, measured on the exported FBX files):

| Outlet | Inlet | Worst gap (mm) | Worst mask difference | Result |
|---|---|---|---|---|
{{SEAM}}

**Looked at:** every primary was rendered beside the 1.75 m figure and 1 m cube and inspected. The Blender water shader is a stand-in, not the Unreal look.

## Known weak points

* 0156: large cobbles are cut open on the tile border. A lone tile shows hollow stones at its edge; it needs neighbours or a bank.
* 0157 and 0160: water sheets and beds end at the module edge. Close the open ends with other pieces.
* 0158: the cliff is only 5.2 m wide with open sides and back. Bury the sides in cliff modules. The fall is a frozen shape; motion must come from the material. Its side ledges still look blocky, and the
  water mesh has 13,000 triangles, above the 10,000 guide.
* 0157: the sloping grey planes in the preview are preview ground, not part of the asset.
* 0146: the wave shape is baked into the mesh. If the material adds its own waves, flatten it or use a plane.
* 0155: about 900 separate blades are real geometry. Fine for a few tiles; a long shoreline should use instanced foliage instead.
* 0143, 0150 and 0152 have no matching end section with other pieces, only with copies of themselves.

## Not verified

Unreal import, Nanite build, collision behaviour, water shading, frame cost, walkability of the ford with the real character, and how the pieces sit in the
actual Bellmouth landscape.

## Rebuild

    python generator.py --previews            # bpy 5.2 module
    python validation/check_stream_family.py  # cross-module seams
    python <tools>/M_fbx_validator/orra_validate.py .
    python validation/finalize_status.py      # marks passing files as validated
    python validation/make_readme.py

`generator.py` needs `orra_core.py` beside it (shared core 1.0.3, unmodified).
