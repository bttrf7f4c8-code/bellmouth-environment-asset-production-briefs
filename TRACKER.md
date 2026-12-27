# Production tracker

Updated 2026-12-27 03:26 UTC. Written by `tools/deliver_batch.py tracker` from the files and the verified uploads.

| | Catalog rows |
|---|---:|
| Completed (files exist) | 2040 |
| Validated (file checks passed) | 1810 |
| Uploaded (content verified on GitHub) | 1813 |
| Remaining (not started) | 960 |
| Total | 3000 |

Tested in Unreal so far: scale, and two walking tests on the road pieces (Batch_001, Batch_006). Everything else is untested there. Row by row: `tracker/tracker.csv`.

## Uploads

`git push` rows: meshes, textures, previews, reports and checksums are in this repository. Their editable .blend files and ZIPs are sent to the owner directly, because the production session may not create GitHub Releases.

| Batch | Rows | Where | Size | Date |
|---|---|---|---:|---|
| Batch_001 | ORRA-0101 to ORRA-0120 (20) | [commit 0e16e12](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0e16e124765a28fabbc63837afcf1835580ff6c7/Batch_001) | 162 MB | 2026-12-25 21:24 |
| Batch_002 | ORRA-0121 to ORRA-0140 (20) | [commit 3fe5a31](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/3fe5a31cc3f65fba948fd8a1838ae3b21ca065c1/Batch_002) | 224 MB | 2026-12-25 22:10 |
| Batch_003 | ORRA-0141 to ORRA-0160 (20) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_003) | 174 MB | 2026-12-26 20:32 |
| Batch_004 | ORRA-0081 to ORRA-0100 (20) | [commit 0e16e12](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0e16e124765a28fabbc63837afcf1835580ff6c7/Batch_004) | 130 MB | 2026-12-25 21:24 |
| Batch_005 | ORRA-0001 to ORRA-0020 (20) | [commit 11d19e7](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/11d19e7d57f63126384a7305d018be5b8bff1e17/Batch_005) | 174 MB | 2026-12-25 23:26 |
| Batch_006 | ORRA-1607 to ORRA-2115 (8) | [commit 1346594](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/13465949cd23f07ea05d2d0bd5a63ac385f50aeb/Batch_006) | 103 MB | 2026-12-25 21:25 |
| Batch_007 | ORRA-0161 to ORRA-0200 (40) | [commit 37a51ff](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/37a51ffbf9a8a65899e7de8204887297069a7843/Batch_007) | 169 MB | 2026-12-25 21:48 |
| Batch_008 | ORRA-0021 to ORRA-0060 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_008) | 245 MB | 2026-12-26 20:32 |
| Batch_009 | ORRA-0201 to ORRA-0280 (40) | [commit be4dba3](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/be4dba3899734f320b76d0a4c2dd8a86e5bc4b87/Batch_009) | 147 MB | 2026-12-25 22:37 |
| Batch_010 | ORRA-0241 to ORRA-0300 (40) | [commit c3b5f91](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/c3b5f910699333543f9bb28bf2630ed9f302d488/Batch_010) | 145 MB | 2026-12-26 01:15 |
| Batch_011 | ORRA-0602 to ORRA-2111 (8) | [commit c32bc1d](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/c32bc1df8abe960e01ffa9f05d4371f53e53265a/Batch_011) | 103 MB | 2026-12-25 23:17 |
| Batch_012 | ORRA-0301 to ORRA-0340 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_012) | 191 MB | 2026-12-26 20:32 |
| Batch_013 | ORRA-0341 to ORRA-0380 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_013) | 201 MB | 2026-12-26 20:32 |
| Batch_014 | ORRA-0381 to ORRA-0400 (20) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_014) | 119 MB | 2026-12-26 20:32 |
| Batch_015 | ORRA-0401 to ORRA-0420 (20) | [commit 0854a9c](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0854a9c751d3a8735ab09946b4d8df3bf6c01321/Batch_015) | 201 MB | 2026-12-26 01:07 |
| Batch_016 | ORRA-0461 to ORRA-0500 (40) | [commit 77de24d](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/77de24d50eecb2053af2bf390663ceb84ecd33d9/Batch_016) | 370 MB | 2026-12-26 02:43 |
| Batch_017 | ORRA-0421 to ORRA-0460 (40) | [commit b9927c9](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/b9927c9fa44fe03846ed4a5b8aed924512af5667/Batch_017) | 397 MB | 2026-12-26 04:12 |
| Batch_018 | ORRA-0061 to ORRA-0240 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_018) | 287 MB | 2026-12-26 20:32 |
| Batch_019 | ORRA-0501 to ORRA-1020 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_019) | 311 MB | 2026-12-26 20:32 |
| Batch_020 | ORRA-0521 to ORRA-1040 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_020) | 200 MB | 2026-12-26 20:32 |
| Batch_021 | ORRA-0581 to ORRA-1100 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_021) | 203 MB | 2026-12-26 20:32 |
| Batch_022 | ORRA-0541 to ORRA-1060 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_022) | 206 MB | 2026-12-26 20:32 |
| Batch_023 | ORRA-0741 to ORRA-1260 (40) | [commit 5f459c2](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/5f459c2ecb331b9994e940d69c16663ef401c862/Batch_023) | 199 MB | 2026-12-26 06:51 |
| Batch_024 | ORRA-0901 to ORRA-1420 (40) | [commit 0caf8d3](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0caf8d3a30518901c48103ebda503a4f6d75f703/Batch_024) | 308 MB | 2026-12-26 07:42 |
| Batch_025 | ORRA-0701 to ORRA-1220 (40) | [commit ad241c9](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/ad241c90275daee9986435717946a94cbedc7d12/Batch_025) | 284 MB | 2026-12-26 07:59 |
| Batch_026 | ORRA-0761 to ORRA-1280 (40) | [commit 6e67237](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/6e672370d7185743d79914697f1f6b1a472ef620/Batch_026) | 182 MB | 2026-12-26 08:24 |
| Batch_027 | ORRA-0601 to ORRA-1120 (37) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_027) | 268 MB | 2026-12-26 20:32 |
| Batch_028 | ORRA-0781 to ORRA-1300 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_028) | 228 MB | 2026-12-26 20:32 |
| Batch_029 | ORRA-0561 to ORRA-1080 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_029) | 227 MB | 2026-12-26 20:32 |
| Batch_030 | ORRA-0661 to ORRA-1180 (40) | [commit 815ab10](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/815ab1060a61def340a6265a39bd27dd8f9e87ef/Batch_030) | 280 MB | 2026-12-26 10:41 |
| Batch_031 | ORRA-0681 to ORRA-1200 (40) | [commit c4d3710](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/c4d37109c743c2654bb81a423a1fd8e60e41e7fc/Batch_031) | 149 MB | 2026-12-26 11:07 |
| Batch_032 | ORRA-0621 to ORRA-1140 (40) | [commit 1fc4c69](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1fc4c692bc992a091aae26bdfc24e0e9c7f1f045/Batch_032) | 274 MB | 2026-12-26 12:46 |
| Batch_033 | ORRA-0641 to ORRA-1160 (40) | [commit ab9e7cb](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/ab9e7cb49d5b410e07c4c15bb68431f771cffb7f/Batch_033) | 309 MB | 2026-12-26 15:01 |
| Batch_034 | ORRA-0721 to ORRA-1240 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_034) | 140 MB | 2026-12-26 20:32 |
| Batch_035 | ORRA-0801 to ORRA-1320 (40) | [commit 0f52160](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0f52160723d102eeb341ec97e70cd98a6c8bf3db/Batch_035) | 179 MB | 2026-12-26 16:49 |
| Batch_036 | ORRA-0821 to ORRA-1340 (40) | [commit 79e2258](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/79e22584baf0f32460fdf79dc1cbf3fe9949b783/Batch_036) | 188 MB | 2026-12-26 16:27 |
| Batch_037 | ORRA-0841 to ORRA-1360 (40) | [commit 3600ee8](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/3600ee8a2ccba45bfa486f8aeb3bb4a41baf84b6/Batch_037) | 149 MB | 2026-12-26 19:51 |
| Batch_038 | ORRA-0861 to ORRA-1380 (40) | [commit 1203968](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1203968238bbe2050117f037461f1408a33e2546/Batch_038) | 206 MB | 2026-12-26 20:32 |
| Batch_039 | ORRA-0881 to ORRA-1400 (40) | [commit dda69f5](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/dda69f5327b1003a7bd625368466d3931b551d2c/Batch_039) | 168 MB | 2026-12-26 21:23 |
| Batch_040 | ORRA-0921 to ORRA-1440 (40) | [commit e2671f8](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e2671f814955b051e1d0cf724a1b5564b182c0c4/Batch_040) | 212 MB | 2026-12-26 22:22 |
| Batch_041 | ORRA-0941 to ORRA-1460 (40) | [commit 76f2d58](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/76f2d58c8c3f52a608629d0ceb04688604b6de5c/Batch_041) | 437 MB | 2026-12-26 17:56 |
| Batch_042 | ORRA-0961 to ORRA-1480 (40) | [commit 5c9cfbd](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/5c9cfbd9749021ff10a5b9faed9b3f8c1c1c86f3/Batch_042) | 302 MB | 2026-12-26 18:09 |
| Batch_043 | ORRA-0981 to ORRA-1500 (40) | [commit 2788c75](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/2788c75e95af179ab5ad367517c497c627ddbeae/Batch_043) | 187 MB | 2026-12-27 00:11 |
| Batch_044 | ORRA-1501 to ORRA-2520 (60) | [commit 39d6fcf](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/39d6fcfd262f2865ddfa125aad186edcb4955198/Batch_044) | 360 MB | 2026-12-26 22:15 |
| Batch_046 | ORRA-1581 to ORRA-2600 (60) | [commit 051edc6](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/051edc62bbd80cd54269e91d2628268bd9870ae4/Batch_046) | 226 MB | 2026-12-27 02:21 |
| Batch_047 | ORRA-1541 to ORRA-2560 (60) | [commit 2585614](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/2585614e11468351923d6c02515bb07e77fcbb81/Batch_047) | 162 MB | 2026-12-26 22:20 |
| Batch_049 | ORRA-1561 to ORRA-2580 (60) | [commit 8720da7](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/8720da7af320c2c2361cb01d1cdff5506be483e4/Batch_049) | 250 MB | 2026-12-27 03:26 |
| Batch_050 | ORRA-1621 to ORRA-2640 (60) | [commit 9b3ad09](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/9b3ad0948593d598d4d2e8740b2da063ba9b6915/Batch_050) | 612 MB | 2026-12-27 02:02 |

## By category

| Category | Rows | Completed | Validated | Uploaded | Remaining |
|---|---:|---:|---:|---:|---:|
| Modular town architecture | 120 | 120 | 120 | 120 | 0 |
| Roofs, galleries and structure | 120 | 120 | 60 | 60 | 0 |
| Doors, windows and glazing | 120 | 120 | 120 | 120 | 0 |
| Commerce and facade detail | 120 | 120 | 120 | 120 | 0 |
| Harbor and coastal structures | 120 | 120 | 120 | 120 | 0 |
| Roads, pathways and circulation | 120 | 120 | 73 | 73 | 0 |
| Terrain and geological formations | 120 | 120 | 120 | 120 | 0 |
| Water, shore and wet ground | 120 | 120 | 60 | 60 | 0 |
| Trees and woody vegetation | 120 | 60 | 60 | 60 | 60 |
| Understory and ground cover | 120 | 60 | 60 | 60 | 60 |
| Farms, orchards and gardens | 120 | 60 | 60 | 60 | 60 |
| Player settlement construction kit | 120 | 60 | 60 | 60 | 60 |
| Water, energy and town utilities | 120 | 120 | 60 | 60 | 0 |
| Lighting and street furniture | 120 | 60 | 60 | 60 | 60 |
| Kitchen, bakery and dining | 120 | 60 | 57 | 60 | 60 |
| Homes, textiles and interiors | 120 | 60 | 60 | 60 | 60 |
| Workshop and trades | 120 | 60 | 60 | 60 | 60 |
| Education, medicine and community | 120 | 60 | 60 | 60 | 60 |
| Markets and food supplies | 120 | 60 | 60 | 60 | 60 |
| Containers, resources and inventory props | 120 | 60 | 60 | 60 | 60 |
| Vehicles and travel scenery | 120 | 60 | 60 | 60 | 60 |
| Local wildlife and environmental life | 120 | 60 | 60 | 60 | 60 |
| Lore, ruins and old infrastructure | 120 | 60 | 60 | 60 | 60 |
| Tileable visual surfaces and decals | 120 | 60 | 60 | 60 | 60 |
| Wayfinding and civic identity | 120 | 60 | 60 | 60 | 60 |

## Checkpoint

* Unreal feedback 1 of 2026-12-25: cube is 100 x 100 x 100 cm, first walking test passed.
* Unreal feedback 2 of 2026-12-25 (map Reach123): 36 of 36 targets walked over 171.88 m of Batch_006 pieces, static rigid pieces. Families: reuse Bellmouth's own 0103, 0104, 0113; adapt 0101, 0102, 0106, 0107, 0110, 0111, 0114, 0120; missing in Bellmouth 0108, 0109, 0112, 0116, 0118; uncertain 0105, 0115, 0117, 0119.
* Measured: uphill street road span 4.166 m, gutter 0.152 m, kerb face at 2.235 m, kerb 0.206 m, total 4.882 m, kerb top 0.065 m above the crown; pitch down to -19.7151 degrees, break of 5.2101 degrees at the foot; quay roadbed 4.00 m including drainage, module 6 m. Batch_011 answers this.
* In production on 2026-12-26: Batch_018 shopfronts and construction kit (0061 to 0080, 0221 to 0240), Batch_022 doors and windows narrow and wide (0541 to 0560, 1041 to 1060), Batch_023 water and utilities small and large (0741 to 0760, 1241 to 1260), Batch_024 vehicles small and large (0901 to 0920, 1401 to 1420, with a street tram, its track and stops).
* Next in order, by the concept pictures of 2026-12-26 (green riveted iron, pipes, tram, greenhouses, bridges): farms and lighting V2 and V3, roads and bridges V2 and V3, then the other categories V2 and V3, then V4 to V6 (up to 3000).
* To resume: read this file and tracker/tracker.csv, copy shared/orra_core.py into the new batch, write its generator.py, validate (tools/orient_check.py, tools/M_fbx_validator, tools/L_manifest_checker, tools/view_check.py, tools/A_building_generator/facecheck.py), look at every preview, finalize, then deliver_batch.py check, pack, push, record.
* Open: spline deformation, bridge swap, Nanite, materials and frame cost are untested in Unreal. GitHub Releases cannot be created by the production session (HTTP 403).
