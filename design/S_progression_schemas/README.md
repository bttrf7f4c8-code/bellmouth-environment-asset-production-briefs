# S. Materials, crafting, settlements, standing, contracts, rewards: data drafts

**Design only.** No game code reads these files, nothing here changes the story prototype, and there is no economy, no inventory and no network in them. All names are fictional working names; none of them is canon.

    python design/S_progression_schemas/check.py            # tests the example data
    python design/S_progression_schemas/test_check.py       # tests the test

| Schema | Describes | Examples |
|---|---|---|
| `material` | what is gathered, where, with which tool, whether it grows back | 16 |
| `item` | what is made, worn, used or placed | 21 |
| `blueprint` | what is needed to make something, at which place, who teaches it | 19 |
| `settlement_upgrade` | shared steps of a player settlement | 7 |
| `standing` | how five local institutions see a player | 5 |
| `contract` | repeatable work, alone or together | 8 |
| `reward` | what a contract can give | 13 |

The schemas are JSON Schema 2020-12. `check.py` understands the part of it that these files use and tests much more than the form: references, order of steps, whether each thing can be reached by a player who starts with nothing, whether each material has a use.
That test earned its keep on the first run: the salt rake could only be earned by raking salt.

## Names

`kind.short_name`, small letters: `mat.tide_salt`, `item.plank`, `plan.rope`, `up.well`, `inst.water_keepers`, `job.salt_run`, `rew.bread_basket`, `place.salt_house`. The name never changes once a player could own the thing; the shown text may. `assets` points to rows of the 3,000-row catalogue that can show it.

## Decisions built into the form, and why

| Rule | Where | Reason |
|---|---|---|
| All work can be done alone (`players.min` is always 1) | `contract` | nobody should have to beg strangers for a basic reward; groups are faster, not required |
| `random` is always false for rewards | `reward` | players see beforehand what the work pays; no chance rewards |
| No price, no currency field | everywhere | an economy is a decision of its own, see part T; adding a field later is easy, taking one away is not |
| `upkeep` is always none | `settlement_upgrade` | nobody loses their house because of a holiday |
| Standing starts at 0 and is never taken below a step (`can_fall` false) | `standing` | choices should cost something, but not lock people out of the work |
| Institutions disagree about concrete things (dredging, water shares, salvage) | `standing` | believable interests instead of good and evil sides |
| `shared` on a material | `material` | says whether players compete for one source; default is that each finds their own |
| `lore: needs_lore_review` | `contract` | anything that touches the old works goes to the lore owner first |

These are proposals. If the team wants another direction, change the schema and the check together.

## How a player might move through it (example, untested)

Hands only: driftwood, reed, field stone, sea glass → rope, planks, salt rake → first contracts (loose boards, salt run) → survey line gives pick and pry bar → old iron becomes spade, sickle, axe → clay, oak and copper → bricks, lamps, better cloth → shared hall.

## What is not decided and not tested

* All amounts, levels, minutes and thresholds are placeholders so that the files can be read. Nobody has played them.
* No drop rates, regrowth times, carrying limits, trade between players or prices.
* Whether standing belongs to a person, a group or a settlement.
* How any of this is stored: see part T.
* The five institutions fit the signs and boards already in the catalogue (harbour cooperative, crafts cooperative, survey trail, farm markers). Whether canon already has other names for them has to be checked against the lore books, which I have not been given.
