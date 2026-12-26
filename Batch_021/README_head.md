# Batch_021 - Harbour: small craft and cargo

Catalog rows **ORRA-0581 to ORRA-0600** (variant V2, compact, for shallow water and small craft) and **ORRA-1081 to ORRA-1100** (variant V3, expanded, cargo scale): 40 assets and
8 companion pieces. They are the small and the large sister of the harbour set `ORRA-0081` to `0100` (Batch_004).

Every one has its own structure and way of working, none is a scaled copy. From row 0593 on, the set also follows the project owner's concept pictures: dark green riveted iron, iron-and-glass halls,
lattice jib crane on a stone pedestal, ball-joint pipe railing, mushroom bollards, brass taps on copper pipe.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Harbour datum (same as Batch_004)
* z = 0 is the quay and wharf walking surface. High water -0.9, mean water **-1.6**, low water -2.4, sea bed reference -4.0; the deep quay and the cargo bents reach -7.
* The raft and the cargo float have z = 0 at the waterline: place them at z = -1.6.
* Weed, barnacles and wet bands are placed for these levels. Move tidal pieces sideways, not up or down.

## How the pieces fit
* Straight runs start at x = 0 and go along +X. Water is on -Y, land on +Y (Unreal: water on +Y). Ramps, gangways and slipways fall along +X.
* **Deep quay** `1082` repeats every 6 m. Its face leans 1 in 14 and the foot stands 0.47 m in front of the coping; do not run it straight into the vertical quay `0082`.
* **Cargo wharf** `1081` hangs on the quay face (y = 0) and repeats every 6 m; one `CargoBent` at `bent 1` and `bent 2` of each deck.
* **Cargo bridge and float:** hinge of `1086` on the quay edge, turned by -90 degrees (Unreal +90). The wheels then stand on the deck of `1088` at mean water when the float centre is 15.72 m out from the quay
  edge and turned the same way. For other water levels see the note of `1086`.
* **Boarding plank and raft:** `0586` turned the same way; the raft `0588` with its centre 4.25 m out.
* **Finger jetty** `0581`: turn by -90 degrees with x = 0 on the quay edge, 3 m per piece, one `PoleBent` each.
* **Quay crane** `1093`: pedestal and jib share one pivot. Keep the axis at least 2.4 m from the edge. Turn only the jib. The small davit `0593` works the same way.
* **Transit shed** `1094`: 5 m bays along +X, `TransitEnd` at the first bay and once more turned by 180 degrees at (length, 9, 0). Doors slide on the rail at y = -0.02. There is no floor: the paving runs through.
* **Slip railway** `1089`: next piece at (6, 0, -0.6); change to the tidal piece from z = -1.2 down. The carriage `1090` stands on the rail heads, 78 mm above the ramp, pitched by 5.71 degrees.
* **Hand launch** `0589`: next piece at (3, 0, -0.5); tidal piece from z = -1.0 down.
* **Pipe railing** `1097`: 3 m, repeats exactly; `CargoGate` takes the place of one piece.
* **Mole** `1098`: 8 m per piece, open sea on -Y. The beacon `1096` can stand on the walkway or on a head of its own.

## Sizes
| Row | Small craft (V2) | Cargo (V3) |
|---|---|---|
| 81 Wharf deck | finger jetty 1.4 m wide on raking poles | 6 x 6 m, diagonal planks, cart track, raking piles against the push of ships |
| 82 Quay wall | plank-held low landing, ledge 0.55 m down | 7 m high, leaning face, ladder recess, two fenders |
| 83 Mooring post | slender stake with sliding ring | cluster of seven piles |
| 84 Mooring ring | ring on a tide rod | ring on a chain in a stone pocket |
| 85 Bollard | belaying bar on two knees | twin iron-capped bitts |
| 86 Gangway | boarding plank with roller, 4.1 m | truss bridge 12 m, 2.5 m clear, on wheels |
| 87 Service stair | ladder stair on hooks | broad landing, 14 steps, 4.76 m clear |
| 88 Pontoon | raft on two logs | box float 9 x 4.5 m with hold |
| 89 Slipway | setts and greased half logs, 1.9 m | slip railway, 5.8 m |
| 90 Boat cradle | two-wheel trolley | rail carriage for 11 m boats |
| 91 Net rack | two posts, one net | drying hall 9 m, three nets |
| 92 Winch | log windlass with handspikes | quay capstan for eight |
| 93 Crane | davit, 2.45 m reach | lattice jib crane, 8.4 m reach, 13 m high |
| 94 Storage | tackle store 2.2 x 1.8 m on mushroom stones | arched iron transit shed, 5 x 9 m bays |
| 95 Ferry shelter | wind hood for three | iron-and-glass waiting hall 9 x 4.2 m |
| 96 Sea mark | perch with woven basket | beacon tower, 8.5 m |
| 97 Railing | rope on turned stanchions | iron pipe with ball joints on a stone kerb, gate |
| 98 Breakwater | timber groyne, 4 m | mole with armour stones and crown wall, 8 m |
| 99 Lookout | lashed pole platform | round stone drum with outside stair |
| 100 Fish cleaning | folding board for one | covered row for eight |
