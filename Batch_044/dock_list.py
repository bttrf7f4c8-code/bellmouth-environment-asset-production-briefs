"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "FishermansHouseQuay": [   # ORRA-1508
        ((3.700, -1.570, 4.475), "up"),   # louvred screen under the balcony, 30 mm
    ],
    "MerchantHouseQuay": [   # ORRA-1509
        ((3.198, 5.802, 13.516), "to", .0008), ((5.802, 3.198, 13.516), "to", .0008), ((5.802, 5.802, 13.517), "to", .0008),   # ends of the hips, 12 mm
    ],
    "CouncilHallQuay": [   # ORRA-1512
        ((-.691, 9.691, 7.343), "to", .0008), ((14.691, -.691, 7.344), "to", .0008), ((14.691, 9.691, 7.344), "to", .0008),   # ends of the hips, 13 mm
    ],
    "WaterGateQuay": [   # ORRA-1518
        ((3.620, -.072, 1.019), "to"), ((.380, -.072, 1.019), "to"), ((.380, 1.272, 1.019), "to"), ((3.620, 1.272, 1.019), "to"),   # mooring rings, 23-26 mm
    ],
    "CouncilHallHill": [   # ORRA-2012
        ((6.500, 10.589, 7.349), "to"), ((13.589, -.589, 7.349), "to"),   # bedding under the ridge tiles, 12 mm
    ],
    "CurvedCornerRepaired": [   # ORRA-2505
        ((1.071, .929, 2.700), "to"),   # iron band, 16 mm
    ],
    "ChamferedCornerRepaired": [   # ORRA-2506
        ((2.477, .403, 3.240), "to"), ((1.000, -.067, 3.240), "to"),   # wall anchors, 13-14 mm
    ],
    "FishermansHouseRepaired": [   # ORRA-2508
        ((4.630, .927, 6.780), "to"), ((3.260, 1.786, 7.553), "to"),   # lead, 12-14 mm
    ],
    "ChapelRepaired": [   # ORRA-2511
        ((4.669, 2.750, 5.757), "to"),   # 10 mm
    ],
    "CouncilHallRepaired": [   # ORRA-2512
        ((6.000, 9.589, 7.378), "to"), ((12.589, -.589, 7.379), "to"),   # bedding under the ridge tiles, 12 mm
    ],
    "WarehouseRepaired": [   # ORRA-2513
        ((1.930, 7.850, 8.580), "to"), ((-.040, 7.699, 5.625), "to"),   # lead 13 mm, timber 10 mm
    ],
    "GranaryRepaired": [   # ORRA-2514
        ((5.039, 3.500, 1.040), "to"),   # 9 mm
    ],
    "PierDwellingRepaired": [   # ORRA-2515, boards nailed over a window stood 26 mm in front of the wall
        ((5.350, -0.040, 1.343), "along", (0, 1, 0)),
        ((5.349, -0.038, 0.994), "along", (0, 1, 0)),
        ((5.349, -0.041, 2.022), "along", (0, 1, 0)),
        ((5.350, -0.040, 1.865), "along", (0, 1, 0)),
        ((5.350, -0.041, 1.166), "along", (0, 1, 0)),
        ((5.351, -0.040, 1.522), "along", (0, 1, 0)),
        ((5.351, -0.039, 1.696), "along", (0, 1, 0)),
    ],
    "StairTowerRepaired": [   # ORRA-2519
        ((1.755, 3.539, 8.048), "to"),   # 10 mm
    ],
}
