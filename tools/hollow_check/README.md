# Hollow check: can one look into a mesh from outside?

`python tools/hollow_check/hollow_check.py Batch_0NN [name part ...] [--limit .3] [--view out.jpg]`

Reads the finished FBX files and looks at each piece from 48 directions above the horizon. If a view ray meets the back of a face first, there is a hole, an open end or a face that is turned round. Unreal does not draw such faces, so the player looks through the surface. Read only; about 5 to 15 seconds per piece.

`orient_check.py` compares whole parts and can miss a narrow turned band, for example the rim of a broken pot. This check finds those. It does not decide what is a fault. A hit is correct for:

* flat pieces that are seen from one side only: decals, mosaics, water sheets, soil and terrain surfaces, cliff backs;
* pieces that stand against a wall or continue in the next module: chimney flues, wall stairs, pipe ends, the back of a wall panel;
* single leaves, reeds and grass blades.

Look at the picture of `--view` (back faces in red) before changing anything. Under 0.1 % is rounding at edges.

## Spots where one sees the back of a face

`python tools/hollow_check/back_spots.py Batch_0NN [name part ...] [--least 20] [--csv out.csv]`

The share of all views hides a small fault on a large piece: the joints of the pails on a well house were 0.17 %. This check starts from the faces instead and adds up, per 25 cm cell and material, how many cm2 a player could see from behind. `--view out.png --at x y z --from distance azimuth elevation` draws one spot with the back faces in red. It is a list of places to look at, not of faults: it found the pails and the cracks of `0135_CrackedClayTile`, but most entries are harmless. Slits a few millimetres wide between two pieces of one mesh, and two walls that lie exactly in each other, show up as well.

## Open ends

`python tools/hollow_check/open_ends.py Batch_0NN [name part ...] [--area 30]`

Finds cut ends without a closing face at the outer edge of a piece, for example a stone that runs to the module line and is open there. `hollow_check.py` misses these when they are small compared with the piece. Between two joined pieces they are hidden, at the free end of a row one looks into the stone. Pipes are listed too, because their ends are open on purpose; the same goes for pieces that continue into the ground or a wall. Look before changing anything. It takes well under a second for most pieces.
