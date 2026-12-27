"""ORRA-0521 to 0523 and 1021 to 1023: clay gable, standing seam and hipped roofs, narrow and wide."""
from nw_base import *

# ---------------------------------------------------------------- 0521 steep gable roof for the 3 m plot
NL, ND, NT, NF, NZ = 2.375, 3.0, tand(52), .24, .13       # bay along x, span, slope, foot of the slope inside the wall face, height of the foot
nz = lambda y: NZ + (y - NF) * NT                          # underside of the boarding

# ---------------------------------------------------------------- 0522 curved sheet-metal canopy on iron brackets
CL, CRUN, CZB = 2.0, 1.30, .62                             # bay, depth from the wall face to the eave, height of the wall line above the eave

# ---------------------------------------------------------------- 1022 low sheet-metal roof on a trussed beam
ML, MRUN, MT, ME_ = 6.0, 5.0, tand(8), .40                 # bay, depth, slope, overhang

# ---------------------------------------------------------------- 0523 square pavilion roof
PV, PO, PT = 4.0, .55, tand(24)                            # plan, overhang, slope

