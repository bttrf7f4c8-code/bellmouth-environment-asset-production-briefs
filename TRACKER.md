# Production tracker

Updated 2026-12-29 06:37 UTC. Written by `tools/deliver_batch.py tracker` from the files and the verified uploads.

| | Catalog rows |
|---|---:|
| Completed (files exist) | 3000 |
| Validated (file checks passed) | 3000 |
| Uploaded (content verified on GitHub) | 3000 |
| Remaining (not started) | 0 |
| Total | 3000 |

Tested in Unreal so far: scale, and two walking tests on the road pieces (Batch_001, Batch_006). Everything else is untested there. Row by row: `tracker/tracker.csv`.

## Uploads

`git push` rows: meshes, textures, previews, reports and checksums are in this repository. Their editable .blend files and ZIPs are sent to the owner directly, because the production session may not create GitHub Releases.

| Batch | Rows | Where | Size | Date |
|---|---|---|---:|---|
| Batch_001 | ORRA-0101 to ORRA-0120 (20) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_001) | 162 MB | 2026-12-27 03:50 |
| Batch_002 | ORRA-0121 to ORRA-0140 (20) | [commit 3fe5a31](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/3fe5a31cc3f65fba948fd8a1838ae3b21ca065c1/Batch_002) | 224 MB | 2026-12-25 22:10 |
| Batch_003 | ORRA-0141 to ORRA-0160 (20) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_003) | 174 MB | 2026-12-27 03:50 |
| Batch_004 | ORRA-0081 to ORRA-0100 (20) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_004) | 125 MB | 2026-12-27 03:50 |
| Batch_005 | ORRA-0001 to ORRA-0020 (20) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_005) | 174 MB | 2026-12-27 03:50 |
| Batch_006 | ORRA-1607 to ORRA-2115 (8) | [commit 1346594](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/13465949cd23f07ea05d2d0bd5a63ac385f50aeb/Batch_006) | 103 MB | 2026-12-25 21:25 |
| Batch_007 | ORRA-0161 to ORRA-0200 (40) | [commit 37a51ff](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/37a51ffbf9a8a65899e7de8204887297069a7843/Batch_007) | 169 MB | 2026-12-25 21:48 |
| Batch_008 | ORRA-0021 to ORRA-0060 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_008) | 245 MB | 2026-12-27 03:50 |
| Batch_009 | ORRA-0201 to ORRA-0280 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_009) | 142 MB | 2026-12-27 03:50 |
| Batch_010 | ORRA-0241 to ORRA-0300 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_010) | 145 MB | 2026-12-27 03:50 |
| Batch_011 | ORRA-0602 to ORRA-2111 (8) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_011) | 103 MB | 2026-12-27 03:50 |
| Batch_012 | ORRA-0301 to ORRA-0340 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_012) | 191 MB | 2026-12-27 03:50 |
| Batch_013 | ORRA-0341 to ORRA-0380 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_013) | 201 MB | 2026-12-27 03:50 |
| Batch_014 | ORRA-0381 to ORRA-0400 (20) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_014) | 119 MB | 2026-12-27 03:50 |
| Batch_015 | ORRA-0401 to ORRA-0420 (20) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_015) | 200 MB | 2026-12-27 03:50 |
| Batch_016 | ORRA-0461 to ORRA-0500 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_016) | 370 MB | 2026-12-27 03:50 |
| Batch_017 | ORRA-0421 to ORRA-0460 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_017) | 397 MB | 2026-12-27 03:50 |
| Batch_018 | ORRA-0061 to ORRA-0240 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_018) | 287 MB | 2026-12-27 03:50 |
| Batch_019 | ORRA-0501 to ORRA-1020 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_019) | 311 MB | 2026-12-27 03:50 |
| Batch_020 | ORRA-0521 to ORRA-1040 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_020) | 200 MB | 2026-12-27 03:50 |
| Batch_021 | ORRA-0581 to ORRA-1100 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_021) | 203 MB | 2026-12-27 03:50 |
| Batch_022 | ORRA-0541 to ORRA-1060 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_022) | 206 MB | 2026-12-27 03:50 |
| Batch_023 | ORRA-0741 to ORRA-1260 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_023) | 199 MB | 2026-12-27 03:50 |
| Batch_024 | ORRA-0901 to ORRA-1420 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_024) | 307 MB | 2026-12-27 03:50 |
| Batch_025 | ORRA-0701 to ORRA-1220 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_025) | 283 MB | 2026-12-27 03:50 |
| Batch_026 | ORRA-0761 to ORRA-1280 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_026) | 181 MB | 2026-12-27 03:50 |
| Batch_027 | ORRA-0601 to ORRA-1120 (37) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_027) | 268 MB | 2026-12-27 03:50 |
| Batch_028 | ORRA-0781 to ORRA-1300 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_028) | 228 MB | 2026-12-27 03:50 |
| Batch_029 | ORRA-0561 to ORRA-1080 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_029) | 227 MB | 2026-12-27 03:50 |
| Batch_030 | ORRA-0661 to ORRA-1180 (40) | [commit 815ab10](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/815ab1060a61def340a6265a39bd27dd8f9e87ef/Batch_030) | 280 MB | 2026-12-26 10:41 |
| Batch_031 | ORRA-0681 to ORRA-1200 (40) | [commit c4d3710](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/c4d37109c743c2654bb81a423a1fd8e60e41e7fc/Batch_031) | 149 MB | 2026-12-26 11:07 |
| Batch_032 | ORRA-0621 to ORRA-1140 (40) | [commit 1fc4c69](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1fc4c692bc992a091aae26bdfc24e0e9c7f1f045/Batch_032) | 274 MB | 2026-12-26 12:46 |
| Batch_033 | ORRA-0641 to ORRA-1160 (40) | [commit ab9e7cb](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/ab9e7cb49d5b410e07c4c15bb68431f771cffb7f/Batch_033) | 309 MB | 2026-12-26 15:01 |
| Batch_034 | ORRA-0721 to ORRA-1240 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_034) | 140 MB | 2026-12-27 03:50 |
| Batch_035 | ORRA-0801 to ORRA-1320 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_035) | 179 MB | 2026-12-27 03:50 |
| Batch_036 | ORRA-0821 to ORRA-1340 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_036) | 188 MB | 2026-12-27 03:50 |
| Batch_037 | ORRA-0841 to ORRA-1360 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_037) | 149 MB | 2026-12-27 03:50 |
| Batch_038 | ORRA-0861 to ORRA-1380 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_038) | 206 MB | 2026-12-27 03:50 |
| Batch_039 | ORRA-0881 to ORRA-1400 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_039) | 168 MB | 2026-12-27 03:50 |
| Batch_040 | ORRA-0921 to ORRA-1440 (40) | [commit e2671f8](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e2671f814955b051e1d0cf724a1b5564b182c0c4/Batch_040) | 212 MB | 2026-12-26 22:22 |
| Batch_041 | ORRA-0941 to ORRA-1460 (40) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_041) | 437 MB | 2026-12-27 03:50 |
| Batch_042 | ORRA-0961 to ORRA-1480 (40) | [commit 5c9cfbd](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/5c9cfbd9749021ff10a5b9faed9b3f8c1c1c86f3/Batch_042) | 302 MB | 2026-12-26 18:09 |
| Batch_043 | ORRA-0981 to ORRA-1500 (40) | [commit 2788c75](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/2788c75e95af179ab5ad367517c497c627ddbeae/Batch_043) | 187 MB | 2026-12-27 00:11 |
| Batch_044 | ORRA-1501 to ORRA-2520 (60) | [commit 39d6fcf](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/39d6fcfd262f2865ddfa125aad186edcb4955198/Batch_044) | 360 MB | 2026-12-26 22:15 |
| Batch_045 | ORRA-1521 to ORRA-2540 (60) | [commit ee9d399](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/ee9d399c1e39644a7af85851692a739b54edaf39/Batch_045) | 189 MB | 2026-12-27 04:06 |
| Batch_046 | ORRA-1581 to ORRA-2600 (60) | [commit 051edc6](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/051edc62bbd80cd54269e91d2628268bd9870ae4/Batch_046) | 226 MB | 2026-12-27 02:21 |
| Batch_047 | ORRA-1541 to ORRA-2560 (60) | [commit e3ca75f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e3ca75f68c8644901ded497b0748a9efde21124a/Batch_047) | 162 MB | 2026-12-27 03:50 |
| Batch_048 | ORRA-1601 to ORRA-2620 (47) | [commit 188f2bb](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/188f2bbf0d6b53440ebd2b754c5345533124e807/Batch_048) | 260 MB | 2026-12-27 06:09 |
| Batch_049 | ORRA-1561 to ORRA-2580 (60) | [commit 8720da7](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/8720da7af320c2c2361cb01d1cdff5506be483e4/Batch_049) | 250 MB | 2026-12-27 03:26 |
| Batch_050 | ORRA-1621 to ORRA-2640 (60) | [commit 9b3ad09](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/9b3ad0948593d598d4d2e8740b2da063ba9b6915/Batch_050) | 612 MB | 2026-12-27 02:02 |
| Batch_051 | ORRA-1641 to ORRA-2660 (60) | [commit cc2c8f8](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/cc2c8f834fd666acdcbd6f04aa637b730ed82564/Batch_051) | 481 MB | 2026-12-27 06:19 |
| Batch_052 | ORRA-1661 to ORRA-2680 (60) | [commit e4b3f0e](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/e4b3f0eddbdbd7872d8e3baae6ab68a72296c778/Batch_052) | 341 MB | 2026-12-27 08:34 |
| Batch_053 | ORRA-1681 to ORRA-2700 (60) | [commit dce3fe8](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/dce3fe84953c3aff63525ab951330f64495e008e/Batch_053) | 123 MB | 2026-12-27 07:09 |
| Batch_054 | ORRA-1741 to ORRA-2760 (60) | [commit 1999556](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/19995569863069977ce32cf556ea65d94a4b307f/Batch_054) | 200 MB | 2026-12-27 05:04 |
| Batch_055 | ORRA-1721 to ORRA-2740 (60) | [commit c503473](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/c50347304480124c17bf7b1e0a3220d8c7353add/Batch_055) | 182 MB | 2026-12-27 06:40 |
| Batch_056 | ORRA-1761 to ORRA-2780 (60) | [commit a3a6e54](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/a3a6e54289cc07135b5b02e2b4a64fc242941075/Batch_056) | 193 MB | 2026-12-27 05:54 |
| Batch_057 | ORRA-1781 to ORRA-2800 (60) | [commit 1a9ce10](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1a9ce1084188af51731a0af4af14386f8a995091/Batch_057) | 212 MB | 2026-12-27 07:05 |
| Batch_058 | ORRA-1801 to ORRA-2820 (60) | [commit 55ccf50](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/55ccf50929ce6eb87c7e4138a39aab8d5a4c3aed/Batch_058) | 292 MB | 2026-12-27 07:48 |
| Batch_059 | ORRA-1821 to ORRA-2840 (60) | [commit ade2e77](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/ade2e7763c7be71394abceb22b4bee4b8c46d103/Batch_059) | 260 MB | 2026-12-27 08:51 |
| Batch_060 | ORRA-1701 to ORRA-2720 (60) | [commit bfd202d](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/bfd202d7e29f01c91e904d2587c1dee2d50f353c/Batch_060) | 277 MB | 2026-12-27 10:02 |
| Batch_061 | ORRA-1841 to ORRA-2860 (60) | [commit 0632238](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0632238d86f1d915b451227e124ac3590d74fbad/Batch_061) | 236 MB | 2026-12-27 10:09 |
| Batch_062 | ORRA-1861 to ORRA-2880 (60) | [commit fca1255](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/fca125583361560dfbf87500fe1a83852d524af5/Batch_062) | 303 MB | 2026-12-27 10:28 |
| Batch_063 | ORRA-1881 to ORRA-2900 (60) | [commit f26a207](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/f26a207ffb6b32bbf9c1a37dc9eea32896eb9220/Batch_063) | 247 MB | 2026-12-27 11:05 |
| Batch_064 | ORRA-1961 to ORRA-2980 (60) | [commit 7505453](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/750545311098c46b5472d7e3cc9e23afdb7a1219/Batch_064) | 579 MB | 2026-12-27 11:21 |
| Batch_065 | ORRA-1901 to ORRA-2920 (60) | [commit 5e4d4ac](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/5e4d4ace8327e8964baeda9633ded5b284f11b4c/Batch_065) | 317 MB | 2026-12-27 14:18 |
| Batch_066 | ORRA-1981 to ORRA-3000 (60) | [commit 7ab96bc](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/7ab96bca6e1e14fdfde282723e5c1adb8c211c73/Batch_066) | 233 MB | 2026-12-27 11:47 |
| Batch_067 | ORRA-1941 to ORRA-2960 (60) | [commit ae37635](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/ae37635abd09a530bf13c758ab0689a7804dd579/Batch_067) | 636 MB | 2026-12-27 13:23 |
| Batch_068 | ORRA-1921 to ORRA-2940 (60) | [commit 656044f](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/656044f421a4c687dd11484b4231e235533dc004/Batch_068) | 354 MB | 2026-12-27 14:41 |
| Batch_069 | companion pieces, no catalog rows of their own | [commit cb60ab8](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/cb60ab8351332820c96422ebfbbd1b80ef9dd550/Batch_069) | 109 MB | 2026-12-27 19:03 |
| Batch_070 | companion pieces, no catalog rows of their own | [commit 3a46f65](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/3a46f65d939c6abedbd24d1097a611353f834d8c/Batch_070) | 133 MB | 2026-12-27 20:36 |
| Batch_071 | companion pieces, no catalog rows of their own | [commit f5351fd](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/f5351fd3b6ebbebfc2329641b4dac5b9f3fdd4b5/Batch_071) | 116 MB | 2026-12-27 20:40 |
| Batch_072 | companion pieces, no catalog rows of their own | [commit fcd123d](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/fcd123da4341c9ddc1db7ba629fbe6dbf654057d/Batch_072) | 141 MB | 2026-12-27 21:49 |
| Batch_073 | companion pieces, no catalog rows of their own | [commit a25cdeb](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/a25cdeb1d1d8dd329fb7d2551136cc898d5d277b/Batch_073) | 108 MB | 2026-12-27 22:01 |
| Batch_074 | companion pieces, no catalog rows of their own | [commit 0340eab](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/0340eab7e8f70f819427faf7c8f1641b5cf2b47b/Batch_074) | 222 MB | 2026-12-27 23:48 |
| Batch_075 | companion pieces, no catalog rows of their own | [commit 49d6432](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/49d6432d6bf6b2f5b565384d4b5a4d39eae13de6/Batch_075) | 57 MB | 2026-12-28 00:44 |
| Batch_076 | companion pieces, no catalog rows of their own | [commit 6a8041e](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/6a8041e942b100f381bc90652069feb4481125a5/Batch_076) | 37 MB | 2026-12-28 02:42 |
| Batch_077 | companion pieces, no catalog rows of their own | [commit 8338904](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/8338904e5494fc3e4973a70004328581be304909/Batch_077) | 205 MB | 2026-12-28 03:12 |
| Batch_078 | companion pieces, no catalog rows of their own | [commit 698c88c](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/698c88c33e0c850bf0bcd7fe6f3e7a5ee9c9a1b1/Batch_078) | 286 MB | 2026-12-28 03:39 |
| Batch_079 | companion pieces, no catalog rows of their own | [commit 1b02987](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/1b029879b2bd460697a37fb01ed1502a7dcad66b/Batch_079) | 292 MB | 2026-12-28 06:57 |
| Batch_080 | companion pieces, no catalog rows of their own | [commit 2fe452a](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/2fe452a79ad633e2141dea4390a9e99bef42af87/Batch_080) | 207 MB | 2026-12-28 07:58 |
| Batch_081 | companion pieces, no catalog rows of their own | [commit 59cf706](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/59cf706c32fb512e70b465682aa22286315055b5/Batch_081) | 205 MB | 2026-12-28 14:19 |
| Batch_082 | companion pieces, no catalog rows of their own | [commit 2be0484](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/2be0484a7b04b5f3a89d1400473deb8bc5a40821/Batch_082) | 260 MB | 2026-12-28 14:17 |
| Batch_083 | companion pieces, no catalog rows of their own | [commit 847cf8d](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/847cf8d6ee1f67f878d63c60f53df1713d13c97c/Batch_083) | 287 MB | 2026-12-28 20:53 |
| Batch_084 | companion pieces, no catalog rows of their own | [commit f557a89](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/f557a8944b8389baa127a8cc146dbc225765527e/Batch_084) | 258 MB | 2026-12-28 17:34 |
| Batch_085 | companion pieces, no catalog rows of their own | [commit 090e6b9](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/090e6b9b0ca53a7a3886ad7da52501bea8525018/Batch_085) | 224 MB | 2026-12-28 22:24 |
| Batch_086 | companion pieces, no catalog rows of their own | [commit 11d56bb](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/11d56bbb0aced990659bd093cd739be29d589874/Batch_086) | 218 MB | 2026-12-28 23:35 |
| Batch_087 | companion pieces, no catalog rows of their own | [commit a76ffe6](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/a76ffe60583f25b39efe2014a9da95a5f686badc/Batch_087) | 187 MB | 2026-12-29 00:47 |
| Batch_088 | companion pieces, no catalog rows of their own | [commit 135d01d](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/135d01dfb2c9edd9efab49f08ef71e8de326bacf/Batch_088) | 244 MB | 2026-12-29 02:36 |
| Batch_089 | companion pieces, no catalog rows of their own | [commit 8304c2e](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/8304c2edc37d50e8841b6858146464b239cf236f/Batch_089) | 307 MB | 2026-12-29 04:30 |
| Batch_090 | companion pieces, no catalog rows of their own | [commit f1dc019](https://github.com/bttrf7f4c8-code/bellmouth-environment-asset-production-briefs/tree/f1dc019c99f350a877520b0d094364fa1e9d1935/Batch_090) | 187 MB | 2026-12-29 06:36 |

## By category

| Category | Rows | Completed | Validated | Uploaded | Remaining |
|---|---:|---:|---:|---:|---:|
| Modular town architecture | 120 | 120 | 120 | 120 | 0 |
| Roofs, galleries and structure | 120 | 120 | 120 | 120 | 0 |
| Doors, windows and glazing | 120 | 120 | 120 | 120 | 0 |
| Commerce and facade detail | 120 | 120 | 120 | 120 | 0 |
| Harbor and coastal structures | 120 | 120 | 120 | 120 | 0 |
| Roads, pathways and circulation | 120 | 120 | 120 | 120 | 0 |
| Terrain and geological formations | 120 | 120 | 120 | 120 | 0 |
| Water, shore and wet ground | 120 | 120 | 120 | 120 | 0 |
| Trees and woody vegetation | 120 | 120 | 120 | 120 | 0 |
| Understory and ground cover | 120 | 120 | 120 | 120 | 0 |
| Farms, orchards and gardens | 120 | 120 | 120 | 120 | 0 |
| Player settlement construction kit | 120 | 120 | 120 | 120 | 0 |
| Water, energy and town utilities | 120 | 120 | 120 | 120 | 0 |
| Lighting and street furniture | 120 | 120 | 120 | 120 | 0 |
| Kitchen, bakery and dining | 120 | 120 | 120 | 120 | 0 |
| Homes, textiles and interiors | 120 | 120 | 120 | 120 | 0 |
| Workshop and trades | 120 | 120 | 120 | 120 | 0 |
| Education, medicine and community | 120 | 120 | 120 | 120 | 0 |
| Markets and food supplies | 120 | 120 | 120 | 120 | 0 |
| Containers, resources and inventory props | 120 | 120 | 120 | 120 | 0 |
| Vehicles and travel scenery | 120 | 120 | 120 | 120 | 0 |
| Local wildlife and environmental life | 120 | 120 | 120 | 120 | 0 |
| Lore, ruins and old infrastructure | 120 | 120 | 120 | 120 | 0 |
| Tileable visual surfaces and decals | 120 | 120 | 120 | 120 | 0 |
| Wayfinding and civic identity | 120 | 120 | 120 | 120 | 0 |

## Checkpoint

* Unreal feedback 1 of 2026-12-25: cube is 100 x 100 x 100 cm, first walking test passed.
* Unreal feedback 2 of 2026-12-25 (map Reach123): 36 of 36 targets walked over 171.88 m of Batch_006 pieces, static rigid pieces. Families: reuse Bellmouth's own 0103, 0104, 0113; adapt 0101, 0102, 0106, 0107, 0110, 0111, 0114, 0120; missing in Bellmouth 0108, 0109, 0112, 0116, 0118; uncertain 0105, 0115, 0117, 0119.
* Measured: uphill street road span 4.166 m, gutter 0.152 m, kerb face at 2.235 m, kerb 0.206 m, total 4.882 m, kerb top 0.065 m above the crown; pitch down to -19.7151 degrees, break of 5.2101 degrees at the foot; quay roadbed 4.00 m including drainage, module 6 m. Batch_011 answers this.
* State on 2026-12-27: all 3,000 catalog rows are made, pass the file checks and are uploaded (Batch_001 to Batch_068; Batch_011 is the extra street fit set). Corrections of 58 meshes in 18 batches are published as Corrections_008-062. Textures corrected on 2026-12-27: RopeFibre in 54 batches; ClamShell, Anemone and DragonflyWing in Batches 017, 040 and 068 (Corrections_Textures_001-068).
* Tools of the second brief: A to Q and the design papers R, S, T are all in the repository (J, the construction kit assembler, does not know the pieces of Batch_075 yet).
* Companion batches after the concept pictures, no new catalog rows, uploaded: Batch_069 (harbour joints), 070 (horned clock tower, iron arch bridge, shipyard hall, airfield), 071 (cargo steamer, hull on the stocks, aeroplane), 072 (tram overhead line, bicycles, salt works, conservatory), 073 (pump hall sea base, long pipe bridge, spring platform), 074 (kitchen window, fish market, laundry steps), 075 (construction kit completions).
* In work on 2026-12-28: Batch_076 (the town in the distance: far houses, harbour, landmarks, hills, smoke; ready to upload), Batch_078 (the gorge: crag walls, white water, main pipe along the hillside, cliff path) and Batch_077 (near pieces: trawler, French doors, stove, copper wall pipes, cypress, wisteria, creels, punt).
* Correction round on 2026-12-28: stones, kerbs and rock pieces that were cut at the end of a module had no closing face there (found with tools/hollow_check/end_rays.py and open_ends.py). cut_caps.py in the batch folders closes them. Done: Batches 001, 002, 003, 006, 018, 027, 032, 033, 048, 049, 050, 051, 069. Still open: joints 1101 and 0602 in Batch_011, tile ends of 2016 and 1239 (hidden once the next piece is joined).
* To resume: read this file, tracker/tracker.csv and tools/placement. New pieces: copy shared/orra_core.py into a new batch, write its generator.py, validate (tools/orient_check.py, tools/M_fbx_validator, tools/L_manifest_checker, tools/view_check.py, tools/A_building_generator/facecheck.py, tools/hollow_check), look at every preview, finalize, then deliver_batch.py check, pack, push, record.
* Open: apart from scale and the road pieces nothing has been tried in Unreal: spline deformation, bridge swap, Nanite, materials, collision in play and frame cost. GitHub Releases cannot be created by the production session (HTTP 403).
