# Unreal recipe: one master material with wetness and wear

**Status: written from documented Unreal behaviour, not tested in Unreal.** There is no editor in the build environment. The formulas were tested in two other ways: as numbers (`test_material_library.py`) and as Blender shader nodes (`previews/wetness_1.png` and `_2`, `previews/wear_1.png` and `_2`). Names of nodes can differ in 5.9. Build it in an empty sandbox project first.

This extends `M_BM_Master` of `shared/UNREAL_IMPORT.md`, section 4. The names of the old parameters stay, so the instances of tool N fit. **Every new amount is 0 by default. Then the result is the same as before.**

`material_graph.svg` shows the graph; the letters below stand in the corners of its boxes. All inputs with range, default and values per material class: `SHADER_INPUTS.md` (for scripts: `shader_inputs.json`).

## 1. Textures: import once, into one folder

Import every texture set **once**, into one shared folder (tool N uses `Shared/Textures/`). The batches carry their own copies so that each folder works alone; the copies are byte-identical. Imported per batch, the same picture would lie in video memory many times. `library/materials.md` names the one folder to take each set from.

| File | Holds | sRGB | Compression | Sampler type in the material |
|---|---|---|---|---|
| `_BC` | base colour, no light in it; decals: opacity in alpha | on | Default (BC7 if blocks show in the greens) | Color |
| `_N` | normal, **DirectX** green: leave "Flip Green Channel" off | off | Normalmap | Normal |
| `_ORM` | R occlusion, G roughness, B metallic | off | Masks | Masks |
| `_H` | height, black = lowest; range in mm in the table | off | Grayscale | Linear Grayscale |
| `_M` | single mask of the water and foam shaders | off | Masks | Masks |

* Address mode Wrap in X and Y for all tiles; trim sheets X Wrap, Y Clamp; decals and sheets marked "one sheet" Clamp in both. The master below uses the shared wrap sampler, which ignores this setting. That does no harm to trim sheets, because every band has a border. For decals and one-sheet materials set the sampler source to "From texture asset".
* Mip maps on, texture group World (normal maps: World Normal Map), streaming on.
* The bands of a trim sheet have a border of 8 pixels on each side. That protects mip levels 0 to 3. At 1080p and a field of view of 90 degrees, level 4 begins at about 15 m (4K: 30 m). From there the outermost pixel of a band on screen mixes a little with its neighbour.

### Why the maps are packed this way
* Occlusion, roughness and metallic change slowly and need no sRGB curve, so they share one file with three equal channels: one sample instead of three.
* **Exception: `T_BM_PaintedTimber_ORM`. Its blue channel is the paint mask (1 = paint, 0 = bare wood) and metallic is 0.** Set `MetallicFromORM` to 0 and `TintOnlyPaint` to 1 on these instances. The index lists them.
* Height stays in a file of its own, because most instances do not load it. In the alpha of BC it would cost the same memory for everybody.
* The wet and worn versions need **no extra textures**. The masks come from vertex colours, position, direction and from the occlusion channel.

## 2. Weather collection
Create the material parameter collection `MPC_BM_Weather` with the scalars `Wetness` = 1, `RainWetness` = 0, `TideLevelZ` = 0 and the vector `SunDirection` = direction **to** the sun of your level (read it from the directional light: minus its forward vector). One change here makes the whole town wet.

## 3. Master material `M_BM_Master`
Opaque, Default Lit, "Used with Nanite" on, "Tangent Space Normal" on. Material attributes are not needed.

**A. Texture samples** (all with Sampler Source "Shared: Wrap", so that they do not use up the sampler slots)
1. `TextureSampleParameter2D` **BC**, **N**, **ORM**, UVs from `TextureCoordinate` 0. Defaults: the three maps of `T_BM_LimestoneWeathered`.
2. `TextureSample` **MossBC** with `T_BM_Moss_BC`, UVs from a second `TextureCoordinate` with tiling 2, 2. The same for every instance.

**B. Geometry**
1. `VertexColor`: R wetness, G moss, B hollows, A random.
2. `VertexNormalWS`. Its z is called **Up** below.
3. `AbsoluteWorldPosition` → `TransformPosition` (world to local) = **P**, in cm. For instanced meshes choose the instance space if your version offers it; otherwise all instances share one pivot.

**C. Helper values**
```
Hollow = 1 - ORM.r
Hands  = exp(-((P.z - UseHeight) / UseRange)^2) * saturate(1 - abs(Up) * 1.2)
Feet   = saturate(Up * 2 - 1) * exp(-(P.x / UseRange)^2)              // a path through the pivot, towards the front
Touch  = lerp(Hands, Feet, UseByFeet)
Curv   = (length(ddx(VertexNormalWS)) + length(ddy(VertexNormalWS))) / (length(ddx(WorldPos)) + length(ddy(WorldPos)) + 0.0001)      // 1 / bevel radius in cm
Streak = smoothstep(0.030, 0.075, luminance(MossBC sampled at ((WorldPos.x + WorldPos.y) * 0.008, WorldPos.z * 0.001)))
```
`ddx` and `ddy` are the nodes `DDX` and `DDY`. If `Curv` is noisy on Nanite meshes, leave `EdgeWear` at 0: the trim sheets have their worn edges painted in.

**D. Masks** (one comment box per line; `VC` = VertexColor)
```
D1  Use   = UseAmount * Touch * saturate(1 - Hollow * 1.5) * (1 - VC.b * 0.7)
D2  Edge  = EdgeWear * smoothstep(0.25, 1, Curv * EdgeSize) * (0.6 + 0.4 * Touch) * (1 - VC.b)
D3  Bare  = smoothstep(0.38, 0.72, Edge * 1.15 + Use * 0.30 - Hollow * 0.8)
D4  Sun   = SunBleach * saturate(dot(VertexNormalWS, SunDirection) * 1.2) * (1 - VC.b)
D5  Drip  = DripAmount * saturate(1 - abs(Up) * 1.5) * saturate(1 - (DripTop - P.z) / DripLength) * (P.z < DripTop + 0.5 ? 1 : 0) * Streak
D6  Moss  = saturate((VC.g + luminance(MossBC) * 1.6 - 0.42) * 3.2) * (VC.g > 0.02 ? 1 : 0) * MossAmount * (1 - Use) * (1 - Bare)
D7  Rain  = RainWetness * RainExposure * saturate(Up * 0.75 + 0.75) * (1 - VC.b * 0.35)
D8  Tide  = TideExposed * smoothstep(0, 1, (TideLevelZ + TideBand - WorldPos.z) / TideBand)
D9  Wet   = saturate(max(max(VC.r * Wetness, Rain), Tide))
D10 Soak  = saturate(max(VC.r * Wetness * 0.62, max(Rain, Tide) * 0.95)) * Porosity
D11 Film  = saturate((Wet - FilmStart) / (1 - FilmStart) * 0.75 + Hollow * saturate(Up) * Rain * 0.5)
```
Order of thought: people and sun reach open faces, not hollows (`VC.b`, `Hollow`). Moss does not grow where people rub. Rain wets upward faces most and leaves undersides dry. A porous stone first turns dark (`Soak`) and only then shiny (`Film`); painted iron shines at once and hardly darkens.

**E. Layers**, each one a `Lerp` of colour, roughness and metallic on top of the one before
```
E1  C = BC.rgb * lerp(1, Tint, lerp(1, ORM.b, TintOnlyPaint)) * (VC.a * 0.42 + 0.78);   R = ORM.g;   M = ORM.b * MetallicFromORM
E2  G = luminance(C);  C = lerp(C, (G + (C - G) * 0.65) * 1.25 + 0.008, Sun);           R = lerp(R, 0.85, Sun * 0.4 * (1 - M))
E3  C = lerp(C, C * lerp(0.86, 1.25, M), Use);                                          R = lerp(R, R * 0.5, Use)
E4  C = lerp(C, WornColor * lerp(0.7, 1, ORM.r), Bare);  R = lerp(R, WornRoughness, Bare);  M = lerp(M, WornMetallic, Bare)
E5  C = lerp(C, C * (0.42, 0.36, 0.29), saturate(VC.b * GrimeAmount));  C = lerp(C, C * (0.50, 0.47, 0.41), Drip * 0.8);  R = lerp(R, 0.9, Drip * 0.4)
E6  C = lerp(C, MossBC.rgb, Moss);  R = lerp(R, 0.93, Moss);  M = M * (1 - Moss)
E7  C = lerp(C, C * (0.55, 0.60, 0.42), Tide * 0.5)
E8  C = lerp(C, C * (0.36, 0.36, 0.38), Soak);  R = lerp(R, 0.12, Film)
E9  Normal = FlattenNormal(N, Flatness = Film * 0.45)
```
`luminance(x)` is `Dot(x, (0.2126, 0.7152, 0.0722))`. Colours are linear: type the numbers into vector parameters, do not pick them.

**F. Outputs:** C → Base Color, M → Metallic, R → Roughness, E9 → Normal, ORM.r → Ambient Occlusion.

**Cost.** Put the lines D1 to D5, D8 and E2 to E4, E7 behind two `StaticSwitchParameter`s, for example `UseWear` and `UseTide`, both off by default. Most instances need neither. The graph takes 5 texture samples with wear and 4 without. Measure with the shader complexity view and `stat gpu` before you use it everywhere.

## 4. Instances
1. One instance per row of `library/materials.md`, named `MI_BM_<slot>`. Tool N makes them from the manifests, with textures, `Tint`, `TintOnlyPaint`, `MetallicFromORM` and `TileSize`.
2. Add the class values of `SHADER_INPUTS.md` (`Porosity`, `FilmStart`, `WornColor`, `WornRoughness`, `WornMetallic`). They change nothing while all amounts are 0 and the piece is dry.
3. Wear belongs to the place, not to the material. Make a child instance only where the story of the place needs it:

| Place | Values to start with |
|---|---|
| door frame, shutter, column at a corner | `UseAmount` 0.6, `UseHeight` 105, `UseRange` 35, `EdgeWear` 0.5 |
| stair, threshold, landing | `UseByFeet` 1, `UseAmount` 0.8, `UseRange` 30 to 45 |
| handrail, bollard, bench | `UseAmount` 0.9, `UseHeight` = its height, `UseRange` 15 |
| sun side of a street | `SunBleach` 0.4 for paint, 0.6 for cloth and shutters |
| wall below a ledge without a gutter | `DripAmount` 0.5, `DripTop` = height of the ledge above the pivot |
| quay wall, piles, tide steps | `TideExposed` 1, `TideBand` 60 to 150 |
| indoors, under a deep roof | `RainExposure` 0 |

4. **Trim sheets:** instances `MI_BM_TrimLimestone`, `MI_BM_TrimTimber`, `MI_BM_TrimIronCopper`. `MetallicFromORM` 1 (timber has 0 in the map). Leave `EdgeWear` and `UseAmount` at 0, because edge wear and polish are painted into the bands. Rain, tide, moss and sun work as everywhere. One instance covers different classes; use `Porosity` 0.9 / 0.6 / 0.1 for the three sheets.
5. **Dark metals.** The base colour of metallic pixels is the colour of the reflection. On many copper and iron sets of the batches it is as dark as a brown oxide skin (see "metal colour" in `library/checks.md`). Under a dull sky such a piece can look almost black. If it does, set `MetallicFromORM` to 0.2 to 0.4 on that instance; the skin then shows its own brown. Do not brighten the texture.

## 5. The other masters
Plants, masked cards, glass, water and glowing parts stay as in `shared/UNREAL_IMPORT.md` 4b to 4d. Only `RainWetness` is worth adding to the masked master: use D7 and the lines E8 for decals, so that they get wet with the wall below them.

## 6. Check it in the editor
1. All amounts 0: the 1 m sample panels of Batch_016 must look the same as with the old master.
2. `RainWetness` 0 → 0.5 → 1: stone gets dark first and shiny later, painted iron shines at once, undersides stay dry. Compare with `previews/wetness_1.png`.
3. A trim piece: the rivets and mouldings must look raised when lit from above. If they look sunken, "Flip Green Channel" is wrongly on.
4. Move an instance along the quay at `TideExposed` 1: the wet line must stay at one world height.

## 7. Staging the trim sheets with tool N
`trims/manifest.json` has the layout of a batch, so the existing staging helper reads it. There is no extra script. It is a dry run by default, writes only below `/Game/_Staging/` and refuses a project whose name does not match.
```
python tools/N_unreal_staging/make_plan.py Batch_016 tools/E_material_library/trims --only ORRA-0461,TRIM-01,TRIM-02,TRIM-03 --out plan.json
```
Batch_016 is there for the 1 m reference cube. Then go on with `tools/N_unreal_staging/README.md`. **Not in the live project without the permission of the map integrator.**
