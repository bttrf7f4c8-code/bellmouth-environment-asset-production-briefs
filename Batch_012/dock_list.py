"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "DoorHanging": [   # ORRA-0315
        ((0.131, -0.037, 0.266), "to"),   # 12 cm SailCanvas, 11 mm
        ((0.096, -0.035, 0.265), "to"),   # 12 cm SailCanvas, 12 mm
        ((0.036, -0.040, 0.266), "to"),   # 12 cm SailCanvas, 9 mm
        ((0.399, -0.039, 0.268), "to"),   # 12 cm SailCanvas, 10 mm
    ],
    "PottersWheel": [   # ORRA-0328
        ((0.387, 0.268, 0.791), "down"),   # 23 cm WetClay, 14 mm
        ((0.461, 0.160, 0.785), "down"),   # 14 cm WetClay, 16 mm
    ],
    "SailCuttingTable": [   # ORRA-0330
        ((-1.098, 0.000, 0.910), "to"),   # 113 cm SailCanvas, 18 mm
    ],
    "FloorLoom": [   # ORRA-0334
        ((0.655, -0.400, 0.450), "to"),   # 25 cm KitchenTimber, 27 mm
        ((0.655, 0.400, 0.450), "to"),   # 25 cm KitchenTimber, 27 mm
    ],
}
