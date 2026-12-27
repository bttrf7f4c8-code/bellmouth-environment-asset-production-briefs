# Unreal 5.9 import guide (all Orra batches)

Status: **written from documented Unreal behaviour.** There is no Unreal Editor in the build environment.
Confirmed in Unreal by the project team: the 1 m cube measures 100 x 100 x 100 cm, and a first walking test on the roads passed. The rest is untested.

## 1. Scale and axis check (do this before anything else)
Import `meshes/ORRA_REF_Cube1m.fbx` into a sandbox project with default settings. It must measure **100 x 100 x 100 units**
and sit on the floor (pivot at its base centre). If it does not, stop and fix the import settings, not the assets.

The FBX files store centimetres, Y-up, unit scale 1.0, and have no node transforms. Expected result: Unreal X = Blender X,
Unreal Y = -Blender Y, Unreal Z = Z. Positions in `manifest.json` are Blender metres: multiply by 100 and negate Y.
A rotation of +a degrees around Z in the manifest or README is -a degrees of yaw in Unreal.
A slope that rises by a degrees along +X is +a degrees of pitch in Unreal.

## 2. Static mesh import
| Setting | Value |
|---|---|
| Import Uniform Scale / Rotation | 1.0 / 0 |
| Combine Meshes | off (the UCX hulls must stay separate) |
| Generate Missing Collision | off, `UCX_*` hulls are in the file |
| Import Materials / Textures | off, assign by slot name (slot name = material name) |
| Normal Import Method | Import Normals; tangents: MikkTSpace |
| Vertex Color Import Option | **Replace** (the masks below depend on it) |
| Nanite | on, unless the manifest `lod` field says otherwise (glass: see 4c). Use explicit tangents off, fallback relative error about 1 |
| Generate Lightmap UVs | off for Lumen; on only if you bake |

If the importer renames hulls because of the hyphen in `ORRA-0101`, check that collision appears in the Static Mesh Editor.
Characters should walk on simple collision. Use complex collision only for foot-placement traces.

## 3. Textures
| Suffix | Content | sRGB | Compression |
|---|---|---|---|
| `_BC` | base colour, no baked light | on | Default (BC7 if you see blocking) |
| `_N` | normal, **DirectX** green | off | Normalmap |
| `_ORM` | R = occlusion, G = roughness, B = metallic. **Exception `T_BM_PaintedTimber_ORM`: B = paint mask, metallic is 0** (4d) | off | Masks |

Texel density is about 1024 px/m for props and masonry (2K = 2 m, 1K = 1 m). All maps tile. Same-named textures in
different batches are byte-identical: import them once.

## 4. Master material `M_BM_Master` (one instance per manifest material)
Vertex colour **R = wetness, G = moss, B = grime/cavity, A = random per stone or plank**.

```
VC    = VertexColor
Tint  = VC.A * 0.42 + 0.78                              // per-piece variation, hides tiling
C0    = BC.rgb * Tint
C1    = lerp(C0, C0 * (0.42, 0.36, 0.29), saturate(VC.B * GrimeAmount))      GrimeAmount 0.55
Lum   = luminance(MossBC.rgb)                            // moss sampled with world-space or UV0 * 2
Moss  = saturate((VC.G + Lum * 1.6 - 0.42) * 3.2) * step(0.02, VC.G) * MossAmount
C2    = lerp(C1, MossBC.rgb, Moss)
C3    = lerp(C2, C2 * (0.36, 0.36, 0.38), saturate(VC.R * 0.62) * Wetness)   Wetness: 0..1, weather MPC
BaseColor = C3      Roughness = lerp(lerp(ORM.g, 0.93, Moss), 0.12, saturate(VC.R * 0.75) * Wetness)
Metallic  = ORM.b * (1 - Moss)   // painted timber: 0, see 4d      AmbientOcclusion = ORM.r      Normal = N (flatten slightly where wet)
```
Expose tint, GrimeAmount, MossAmount and Wetness on the instance: dry, mossy and rain-soaked versions need no new mesh.
Keep it opaque so Nanite, Lumen and Virtual Shadow Maps all work.

## 4b. Foliage material `M_BM_Foliage_Master` (every manifest material with `kind: foliage`)
Used by the plants (Batch_007). One 2K atlas, opaque geometry, no alpha cards. This section is untested in Unreal.

| Setting | Value |
|---|---|
| Blend mode / shading model | Opaque / Two Sided Foliage, **Two Sided on** |
| Subsurface colour | `BC.rgb * (1.0, 0.95, 0.45)`, strength about 0.35 |
| Normal | from the mesh. The normals lean outwards on purpose, so a crown shades as one volume. Do not recompute them |
| Back faces | front side = shading side for every leaf. Unreal turns the normal round on the back of two-sided surfaces. That is acceptable. For softer crowns cancel it: `Normal = (0, 0, 1) * TwoSidedSign` |
| Nanite | on, **Preserve Area** on. Bark slots and foliage slot stay in one mesh |
| Texture `T_BM_FoliageAtlas_*` | Clamp is not needed. Mip bias 0. Do not tile it: UVs point into cells |

Wind data is in the **second UV set `Wind`**: U = how far the point may move (0 trunk, 1 leaf tip), V = phase, the same within one branch or sprig.
```
Sway   = UV1.x ^ 1.5
Phase  = UV1.y * 6.283 + ObjectPosition.x * 0.13
Offset = WindDir * Sway * (sin(Time * 0.9 + Phase) * 0.6 + 0.4) * WindStrength        // 4 to 12 cm for trees, 2 to 5 cm for plants
       + Up * Sway * sin(Time * 5.3 + Phase * 3) * Flutter                            // 0.3 to 1 cm
```
World position offset on Nanite costs performance: switch it off beyond about 40 m (`World Position Offset Disable Distance`).
Vertex colour keeps its meaning (B = shade inside the crown, A = random per leaf). R and G are 0 on leaves.

## 4c. Slots without textures: glass, water film, lamp glow (`kind: glass`, `water`, `emissive`)
**Nanite and see-through materials do not mix.** Nanite draws opaque and masked materials only. If one slot of a Nanite mesh is translucent, Unreal draws the whole
mesh from its coarse fallback, and it looks low-poly. This matches user reports for UE 5.7 and 5.8; check the release notes of 5.9. So decide per mesh:

| Slot | Recommended material | Nanite on that mesh |
|---|---|---|
| `M_BM_WindowGlass`, `M_BM_PaneGlass` (closed buildings, sheds, solar frame) | **opaque**: base colour (0.02, 0.025, 0.025), roughness 0.06 to 0.15 with a faint noise, specular 0.5. For a lit room add emissive (1.0, 0.62, 0.30) x 0.5 to 2 | on |
| the same glass where you must see through it (greenhouse, shop window with goods) | translucent, Surface TranslucencyVolume, opacity 0.12 to 0.25, roughness 0.1, two-sided | **off**, 2 automatic LODs |
| `M_BM_LampGlass`, `M_BM_HarborGlass` | translucent as above, opacity 0.15, tint (0.86, 0.88, 0.80) | **off**, 2 automatic LODs. Lamps have 1k to 15k triangles |
| `M_BM_WaterFilm` inside a trough, well, barrel or basin | **opaque**: base colour (0.015, 0.025, 0.025), roughness 0.05, ripple normal at low strength | on |
| `M_BM_WaterFilm` as its own mesh, water surfaces of Batch_003 | translucent or Single Layer Water (Batch_003, `README.md`) | off |
| `M_BM_LampGlow` | opaque, unlit, emissive (1.0, 0.55, 0.22) x 8 to 20; multiply by a parameter so lamps can be switched off | on |

The glowing slot lights the scene only weakly through Lumen. Add a point light on the `light` point of the manifest: attenuation radius 6 to 9 m for street lamps, 3 to 4 m for table
and wall lamps, source radius 0.03 m, about 2200 K, no shadow beyond 12 m. The strengths are starting values and were not tested in Unreal.

## 4d. Tinted slots and painted timber
Many slots share the textures of another material and differ only in colour: `M_BM_PaintedTimber_DeepGreen`, `M_BM_CopperPatina_Downpipe`, `M_BM_RoofSlate_Replaced` and about 100 more.
**`shared/MATERIAL_TINTS.csv` lists the exact values for all batches.** Without them these parts come in with the colour of the base material. The batches up to 064 were first published without this table.

```
Mask  = only_painted_area == yes ? ORM.b : 1
BC    = BC.rgb * lerp((1, 1, 1), Tint.rgb, Mask)        // linear RGB, values above 1 are intended; use this BC in the formulas of section 4
```
* The factors apply to **linear** colour. In Unreal use a vector parameter without sRGB conversion: type the numbers, do not pick them with the sRGB colour picker.
* **`M_BM_PaintedTimber` and all its tints: Metallic = 0.** The blue channel of `T_BM_PaintedTimber_ORM` is the paint mask (1 = paint, 0 = bare wood). Connected to Metallic, the paint would look like metal.
  All other sets were measured (313 texture sets): their blue channel is really metallic.
* `M_BM_PaintedTimber_DeepGreen` has two values. Batches 044 and 045 were rendered slightly darker than the other batches. Use the first value everywhere if you want one paint.

## 5. Budget notes for RTX 5070 at 3440 x 1440
These are assumptions to profile, not measurements. Triangle counts are Nanite source counts. Prefer instances (ISM/HISM/PCG)
of these modules over merged actors. Shared 1K-2K textures keep the material pool small: check `stat streaming` and Nanite overdraw
where many stone tiles overlap terrain.
