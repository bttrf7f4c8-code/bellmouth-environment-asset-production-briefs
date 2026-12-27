# Tool F: foliage library and scatter tool

The library is the plants of the catalog (rows 161 to 200 in all six versions, batches 007, 030, 031, 052, 053). `species.json` says for 157 of them where they want to grow. The scatter tool reads a site and plants it.

    python tools/F_foliage_scatter/foliage_scatter.py tools/F_foliage_scatter/specs/wet_woodland.json --out my_wood
    python tools/placement/layout_view.py my_wood             # pictures (needs bpy)
    python tools/F_foliage_scatter/test_foliage_scatter.py
    python tools/F_foliage_scatter/make_species.py            # writes species.json again after a change of the rules

`examples/` holds two planted sites, `wet_woodland` and `windy_headland`, with all files and pictures.

Plain Python 3, a few seconds for 60 x 60 m. The same spec and seed always give the same plants. It writes files only and never opens an Unreal project.

## What it writes

| File | Content |
|---|---|
| `placements.csv` | one line per plant in Unreal units and axes, with turn, tilt and scale (columns: `tools/placement/README.md`) |
| `foliage_types.csv` | one line per mesh: instances, scale range, how it turns, align to ground, distances at which it thins out and disappears, its rules. These are the values for a Static Mesh Foliage type |
| `instances.csv` | per plant: density rank (0 to 1), end distance, light and moisture of its place |
| `ground.json` | heights and surface kinds on a 0.5 m grid (paving, earth, grass, mud, forest) |
| `layout.json`, `plan.svg` | everything in one file with the checks; a plan with shade, moisture and plants |

## The spec

`boundary`, `seed`, `ground` (all forms of `tools/placement/orra_ground.py`: slope, profile, height grid, file, hills, noise, stream beds), `biomes` (list of `coast`, `hillside`, `woodland`, `meadow`, `river` with an optional polygon, first match wins), `water` (polygon, or line and width, with level `z`), `roads` (line, width), `exclusions` (polygons), `buildings` (polygon, height), `pieces` (single meshes of the catalog), `around` (the `layout.json` of another tool, for example a settlement of tool D: everything in it is kept clear and throws shade), `wind_deg` (direction the wind blows to), `density` per layer, `moisture`, `cameras`.

## How it decides

* **Light.** The sun of Bellmouth stands still, so shade is permanent. For every place the tool looks along the sunbeam: land, buildings and crowns in the way take light. Ferns and broad leaves go into the shade, meadow flowers into the light.
* **Moisture** comes from the biome, the nearness and height above water, hollows and slopes. Above 1 it is standing water: 1.3 means 0.3 m deep.
* **Drifts.** Every species has its own patches, so one kind gives way to the next instead of an even mix.
* **Turning.** Some meshes carry a direction: flowers and light seekers turn to the sun, wind-shaped forms point downwind, the leaning willow to the water. All others turn freely.
* **Order.** Trees, fallen wood, shrubs, ground plants, litter. Each keeps its distance from those before it, from roads and from buildings; a tree also counts its crown.

## Near and far

Small plants thin out from half their end distance on, in the order of their density rank, so nothing pops up in a line. The headland example shows the same view twice: all plants, and what is drawn from that spot (`density_examples` in `layout.json` has the numbers). Trees are never removed.

The meshes have no hand-made LODs. They are solid leaves without transparent cards, made for Nanite with *Preserve Area*; some trees use an atlas with cut-out leaves. If Nanite foliage is off, let Unreal build two reduced LODs and keep the end distances.

## What is checked

Nothing on roads, buildings or excluded land; slope, light and moisture within the rules of each species; water plants in water; distance between trees; neighbours of one mesh differ in turn or size; and **repetition**: the tool looks for a mesh that keeps appearing at the same offset from itself, which is what the eye reads as a pattern.

## Limits

* Not tested in Unreal. The rules are my reading of the plant notes, not botany and not canon.
* 83 meshes are left out on purpose: wall ivy, rail vines, hedges, bank-edge trees, roots and branches need a wall, rail, edge or trunk and are placed by hand or by other tools.
* Crowns and leaves may touch. Only trunks and clump centres keep their distance.
* Moisture and shade are estimates on simple rules. Terrain outside the spec (a cliff to the west, for example) throws no shade unless you include it.
