"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "HandTruck_ToePlate": [   # ORRA-0901
        ((0.059, 0.000, 0.846), "to"),   # 28 cm RopeFibre, 23 mm
    ],
    "Dory_FlatBottom": [   # ORRA-0906
        ((0.074, 0.000, 0.219), "both"),   # 111 cm KitchenTimber, 26 mm
    ],
    "CanopyPunt_CrateLoad": [   # ORRA-0907
        ((-2.020, -0.000, 0.300), "both"),   # 109 cm KitchenTimber, 18 mm
        ((-2.461, 0.000, 0.300), "both"),   # 98 cm KitchenTimber, 17 mm
        ((-2.687, 0.000, 0.300), "both"),   # 92 cm KitchenTimber, 14 mm
    ],
    "YokeRudder_LiftOut": [   # ORRA-0910
        ((0.038, 0.000, 0.308), "down"),   # 84 cm TimberVarnished, 10 mm
    ],
    "TramStopPole": [   # ORRA-0917
        ((0.000, -0.158, 2.773), "to"),   # 21 cm IronPaintGreen, 22 mm
    ],
    "SteamFerry_TwoDecks": [   # ORRA-1405
        ((3.817, 0.002, 5.492), "down"),   # 330 cm PaintBoneWhite, 25 mm
        ((4.220, -0.000, 3.655), "down"),   # 107 cm TimberVarnished, 20 mm
        ((4.047, 0.000, 4.100), "to"),   # 123 cm TimberVarnished, 32 mm
        ((-5.400, -2.294, 3.670), "to"),   # 98 cm RopeFibre, 12 mm
        ((1.000, -2.443, 3.670), "to"),   # 98 cm RopeFibre, 12 mm
        ((-6.463, -0.090, 1.870), "to"),   # 10 cm BrassAged, 24 mm
        ((-6.463, 0.090, 1.870), "to"),   # 10 cm BrassAged, 24 mm
        ((4.463, -0.090, 1.870), "to"),   # 10 cm BrassAged, 24 mm
        ((4.463, 0.090, 1.870), "to"),   # 10 cm BrassAged, 24 mm
    ],
    "Workboat_LoadingBoom": [   # ORRA-1406
        ((-2.440, 0.000, 2.982), "down"),   # 316 cm WaxedCanvas, 23 mm
        ((4.302, 0.793, 0.957), "to"),   # 90 cm KitchenTimber, 25 mm
        ((4.301, -0.792, 0.956), "to"),   # 90 cm KitchenTimber, 25 mm
        ((2.050, 1.020, 0.777), "down"),   # 78 cm PineRaw, 20 mm
        ((2.050, 1.020, 0.967), "down"),   # 81 cm KitchenTimber, 20 mm
        ((2.100, -0.980, 0.777), "down"),   # 78 cm KitchenTimber, 20 mm
        ((-0.851, 1.836, 0.540), "to"),   # 77 cm RopeFibre, 10 mm
        ((1.717, 1.719, 0.673), "to"),   # 77 cm RopeFibre, 11 mm
        ((1.717, -1.719, 0.673), "to"),   # 77 cm RopeFibre, 10 mm
        ((3.363, 1.124, 0.861), "down"),   # 69 cm KitchenTimber, 25 mm
        ((3.363, -1.124, 0.861), "down"),   # 69 cm KitchenTimber, 25 mm
        ((2.468, 1.348, 0.787), "down"),   # 54 cm KitchenTimber, 25 mm
        ((2.468, -1.348, 0.787), "down"),   # 54 cm KitchenTimber, 25 mm
        ((-4.585, 1.284, 0.748), "down"),   # 47 cm KitchenTimber, 24 mm
        ((-4.586, -1.285, 0.748), "down"),   # 47 cm KitchenTimber, 25 mm
        ((1.593, -1.492, 0.732), "down"),   # 43 cm KitchenTimber, 25 mm
        ((1.593, 1.493, 0.732), "down"),   # 43 cm KitchenTimber, 25 mm
        ((-3.676, 1.401, 0.715), "down"),   # 40 cm KitchenTimber, 24 mm
        ((-3.676, -1.401, 0.716), "down"),   # 40 cm KitchenTimber, 24 mm
        ((0.717, 1.574, 0.695), "down"),   # 36 cm KitchenTimber, 24 mm
        ((0.717, -1.575, 0.696), "down"),   # 36 cm KitchenTimber, 25 mm
        ((-2.793, 1.495, 0.693), "down"),   # 35 cm KitchenTimber, 24 mm
        ((-2.793, -1.495, 0.692), "down"),   # 35 cm KitchenTimber, 24 mm
        ((-1.915, -1.562, 0.678), "down"),   # 32 cm KitchenTimber, 25 mm
        ((-1.915, 1.561, 0.678), "down"),   # 32 cm KitchenTimber, 25 mm
        ((-0.159, 1.605, 0.676), "down"),   # 32 cm KitchenTimber, 25 mm
        ((-0.160, -1.605, 0.676), "down"),   # 32 cm KitchenTimber, 25 mm
        ((-1.037, 1.599, 0.672), "down"),   # 31 cm KitchenTimber, 25 mm
        ((-1.037, -1.599, 0.672), "down"),   # 31 cm KitchenTimber, 25 mm
        ((-4.354, -0.145, 0.651), "to"),   # 19 cm Terracotta, 18 mm
        ((-4.121, -0.138, 0.632), "to"),   # 19 cm Terracotta, 33 mm
        ((-3.833, 0.335, 0.686), "to"),   # 19 cm Terracotta, 30 mm
        ((-3.398, 0.220, 1.520), "to"),   # 8 cm BrassAged, 12 mm
    ],
    "CargoBarge_HoopedCover": [   # ORRA-1407
        ((-0.275, 0.001, 1.955), "up"),   # 645 cm KitchenTimber, 20 mm
        ((-0.275, 0.987, 1.590), "to"),   # 645 cm KitchenTimber, 39 mm
        ((-0.275, -0.985, 1.591), "to"),   # 645 cm KitchenTimber, 39 mm
        ((5.275, 1.497, 0.622), "to"),   # 76 cm RopeFibre, 36 mm
        ((5.275, -1.497, 0.622), "to"),   # 76 cm RopeFibre, 38 mm
        ((1.848, 1.855, 0.502), "to"),   # 76 cm RopeFibre, 42 mm
        ((1.848, -1.855, 0.502), "to"),   # 76 cm RopeFibre, 44 mm
        ((-5.245, -1.712, 0.531), "to"),   # 76 cm RopeFibre, 42 mm
        ((-5.245, 1.712, 0.531), "to"),   # 76 cm RopeFibre, 40 mm
        ((-1.540, -1.906, 0.470), "to"),   # 76 cm RopeFibre, 46 mm
        ((-1.540, 1.906, 0.470), "to"),   # 76 cm RopeFibre, 44 mm
    ],
    "PullingGig_SixOars": [   # ORRA-1408
        ((-3.280, 0.000, 0.293), "both"),   # 117 cm KitchenTimber, 36 mm
        ((2.586, 0.000, 0.248), "both"),   # 101 cm KitchenTimber, 18 mm
        ((-3.620, -0.000, 0.500), "both"),   # 69 cm TimberVarnished, 19 mm
    ],
    "SweepTrestle_TenOars": [   # ORRA-1409
        ((-1.339, 0.000, 1.360), "to"),   # 6 cm CastIron, 52 mm
        ((1.339, 0.000, 1.360), "to"),   # 6 cm CastIron, 52 mm
    ],
    "StationCanopy_Butterfly": [   # ORRA-1416
        ((0.000, -0.519, 3.039), "to"),   # 38 cm IronPaintGreen, 27 mm
        ((-4.000, -0.519, 3.039), "to"),   # 38 cm IronPaintGreen, 27 mm
        ((4.000, -0.519, 3.039), "to"),   # 38 cm IronPaintGreen, 27 mm
        ((0.000, 0.519, 3.039), "to"),   # 37 cm IronPaintGreen, 27 mm
        ((-4.000, 0.519, 3.039), "to"),   # 37 cm IronPaintGreen, 27 mm
        ((4.000, 0.519, 3.039), "to"),   # 37 cm IronPaintGreen, 27 mm
    ],
    "TrailHut_Veranda": [   # ORRA-1420
        ((0.000, 0.399, 3.869), "to"),   # 591 cm TimberWeathered, 13 mm
        ((2.131, -1.082, 1.390), "to"),   # 105 cm PaintHullGreen, 23 mm
        ((0.793, -1.014, 1.390), "to"),   # 104 cm PaintHullGreen, 10 mm
        ((-0.793, -1.014, 1.390), "to"),   # 104 cm PaintHullGreen, 22 mm
        ((-2.194, -1.329, 0.444), "to"),   # 45 cm TimberWeathered, 9 mm
        ((-1.181, -1.324, 0.222), "to"),   # 39 cm TimberWeathered, 9 mm
    ],
    "StreetTram_GreenCream": [   # ORRA-1418
        ((-0.760, -0.4025, 0.6085), "to"),   # brake block, 17 mm from the wheel
        ((-0.760, 0.4025, 0.6085), "to"),   # brake block, 17 mm from the wheel
        ((0.760, -0.4025, 0.6085), "to"),   # brake block, 17 mm from the wheel
        ((0.760, 0.4025, 0.6085), "to"),   # brake block, 17 mm from the wheel
    ],
}
