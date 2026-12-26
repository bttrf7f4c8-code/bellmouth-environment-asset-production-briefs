# Importing Batch_034 into Unreal (not tested in the engine)

Work in a sandbox project. Import into a staging folder, for example `/Game/_Staging/Batch_034/`, never over existing content.

## 1. Meshes
FBX import: **Combine Meshes on**, **Auto Generate Collision off** (the `UCX_` hulls are in the file), import scale 1.0, *Vertex Color Import Option: Replace*, normals *Import Normals and Tangents*.
* **Nanite on** for walls, floors, roofs, stairs, gates. **Nanite off** with two or three automatic LODs for the meshes with panes: `IronWindowWall_Glass`, `IronWindowWall_Sash`, `AngledCorner_BayGlass`, `RoofPanel_Skylight_4m`,
  `RidgeJoint_Lantern_4m`.
* Snap to 100 cm in plan and 150 cm in height, rotation 90 degrees.
* Connection points of `manifest.json` (`snap.connections`) are in metres: Unreal X = X, Unreal Y = -Y, Unreal Z = Z, times 100. A turn of +90 degrees in Blender is -90 degrees of yaw in Unreal.
* Mirrored pieces: scale X = -1.

## 2. Textures
`_BC` sRGB on. `_N` Normalmap, sRGB off, DirectX green, no flip. `_ORM` Masks, sRGB off: R occlusion, G roughness, B metal. The texture names are those of the other batches: if a texture of the same name is already in your
project from Batch_018, keep one copy.

## 3. Materials
One master material with BC, N, ORM and the vertex colours (R wetness, G moss, B grime, A random per part) serves all slots except glass. The painted timber colours are tints of one texture; the tint values are in
`manifest.json` under `materials`. Glass: `M_BM_WindowGlass` (thin translucent, or opaque and dark for a shut shop).

## 4. Moving parts
Put the companion mesh on the connection point named in the README table and turn or slide it there. Hinges run upwards; a negative angle in the table is a positive yaw in Unreal.

## 5. First check
A 100 cm cube fits exactly into one `DoorwayWall_1m` bay in width. `StairModule_Wide_2m` must end at 150 cm, `StairModule_Steep_1m` at 300 cm.
