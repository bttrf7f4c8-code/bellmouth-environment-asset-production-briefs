# Unreal 5.9 import guide (all Orra batches)

Status: **written from documented Unreal behaviour, not tested in Unreal.** There is no Unreal Editor in the build
environment. Do the 1 m cube check first.

## 1. Scale and axis check (do this before anything else)
Import `meshes/ORRA_REF_Cube1m.fbx` into a sandbox project with default settings. It must measure **100 x 100 x 100 units**
and sit on the floor (pivot at its base centre). If it does not, stop and fix the import settings, not the assets.

The FBX files store centimetres, Y-up, unit scale 1.0, and have no node transforms. Expected result: Unreal X = Blender X,
Unreal Y = -Blender Y, Unreal Z = Z. Positions in `manifest.json` are Blender metres: multiply by 100 and negate Y.
A rotation of +a degrees around Z in the manifest or README is -a degrees of yaw in Unreal.

## 2. Static mesh import
| Setting | Value |
|---|---|
| Import Uniform Scale / Rotation | 1.0 / 0 |
| Combine Meshes | off (the UCX hulls must stay separate) |
| Generate Missing Collision | off, `UCX_*` hulls are in the file |
| Import Materials / Textures | off, assign by slot name (slot name = material name) |
| Normal Import Method | Import Normals; tangents: MikkTSpace |
| Vertex Color Import Option | **Replace** (the masks below depend on it) |
| Nanite | on, unless the manifest `lod` field says otherwise. Use explicit tangents off, fallback relative error about 1 |
| Generate Lightmap UVs | off for Lumen; on only if you bake |

If the importer renames hulls because of the hyphen in `ORRA-0101`, check that collision appears in the Static Mesh Editor.
Characters should walk on simple collision. Use complex collision only for foot-placement traces.

## 3. Textures
| Suffix | Content | sRGB | Compression |
|---|---|---|---|
| `_BC` | base colour, no baked light | on | Default (BC7 if you see blocking) |
| `_N` | normal, **DirectX** green | off | Normalmap |
| `_ORM` | R = occlusion, G = roughness, B = metallic | off | Masks |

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
Metallic  = ORM.b * (1 - Moss)      AmbientOcclusion = ORM.r      Normal = N (flatten slightly where wet)
```
Expose tint, GrimeAmount, MossAmount and Wetness on the instance: dry, mossy and rain-soaked versions need no new mesh.
Keep it opaque so Nanite, Lumen and Virtual Shadow Maps all work.

## 5. Budget notes for RTX 5070 at 3440 x 1440
These are assumptions to profile, not measurements. Triangle counts are Nanite source counts. Prefer instances (ISM/HISM/PCG)
of these modules over merged actors. Shared 1K-2K textures keep the material pool small: check `stat streaming` and Nanite overdraw
where many stone tiles overlap terrain.
