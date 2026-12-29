"""Parts that hung in the air: piece -> [(middle of the part, what to do)]; see orra_dock.py."""
PARTS = {
    "SeamMetalRoof_BracketCanopy": [   # ORRA-0522
        ((1.000, -0.004, 0.710), "to"),   # 201 cm LeadSheet, 21 mm
    ],
    "TimberGallery_NarrowBay2m5": [   # ORRA-0537
        ((1.250, -0.006, 3.114), "to"),   # 250 cm LeadSheet, 11 mm
    ],
    "TimberGallery_NarrowEnd": [   # ORRA-0537
        ((-0.130, -0.006, 3.114), "to"),   # 30 cm LeadSheet, 11 mm
    ],
    "TimberGallery_WideBay5m": [   # ORRA-1037
        ((2.500, -0.006, 3.994), "to"),   # 500 cm LeadSheet, 24 mm
    ],
    "TimberGallery_WideEnd": [   # ORRA-1037
        ((-0.310, -0.006, 3.994), "to"),   # 65 cm LeadSheet, 23 mm
    ],
    "GalleryScreen_FoldingOuterLeaf": [   # ORRA-0538
        ((0.515, -0.034, 1.000), "to"),   # 9 cm CastIron, 13 mm
    ],
    "TimberTruss_RodTied12m": [   # ORRA-1031
        ((0.113, 6.000, 2.326), "to"),   # 79 cm CastIron, 12 mm
        ((-0.113, 5.779, 2.279), "to"),   # 7 cm CastIron, 12 mm
        ((-0.113, 6.219, 2.279), "to"),   # 7 cm CastIron, 12 mm
        ((-0.113, 5.909, 2.342), "to"),   # 7 cm CastIron, 12 mm
        ((-0.113, 6.089, 2.342), "to"),   # 7 cm CastIron, 12 mm
    ],
}
