"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "SmallCrate": [   # ORRA-0381
        ((0.303, -0.075, 0.182), "to"),   # 13 cm NoticePaper, 16 mm
    ],
    "SalvageBin": [   # ORRA-0400, everything comes to rest on the scrap below it, the lowest first
        ((0.229, 0.054, 0.266), "down"),   # 6 cm CastIron, 9 mm
        ((0.174, 0.065, 0.266), "down"),   # 6 cm CastIron, 9 mm
        ((0.155, -0.179, 0.333), "down"),   # 18 cm BrassAged, 10 mm
        ((0.189, -0.061, 0.414), "down"),   # 57 cm CopperBrowned, 13 mm
        ((0.120, 0.169, 0.328), "down"),   # 52 cm CastIron, 20 mm
        ((0.255, 0.095, 0.395), "down"),   # 30 cm CastIron, 16 mm
    ],
}
