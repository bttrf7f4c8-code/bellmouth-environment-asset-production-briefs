# T. From a map to a shared world: architecture and milestone plan

**Design only.** No server code, no service, no purchase, no change to the project. The story prototype stays as it is. Nothing here starts before the map passes gate 0.

Statements are marked: **[fact]** = known engine or project fact, **[opinion]** = my judgement, **[unknown]** = has to be measured or decided. I have not seen the project's code and have not run any of this.

## The short answer

A shared world with saved inventories and player settlements is a different kind of project from a map. **[opinion]** The map is a problem of art and performance: it can be finished piece by piece, and a mistake costs a day. The shared world is a problem of correctness under bad conditions: two players take the same crate while one of them loses the connection, and the result must still be right next year. Expect it to be larger than everything done so far, and expect it to need at least one person who has run an online game before.

So: prove the smallest honest version first, with four people, one contract and one small settlement. If that is not fun or not reliable, a bigger version will not fix it.

## Why this is major engineering work

| Part | What makes it hard |
|---|---|
| Authority | The server must decide everything of value. Each feature written for one player has to be written again as "client asks, server checks, all others see it" **[fact]** |
| Saving | Items must never double or vanish, including after a crash between two writes. That needs transactions, a history and a way to repair accounts |
| World state | Trees cut, benches built, doors open: who saves it, how much, for how long, and what does a new arrival see first |
| Building by players | Free placement is the hardest load for networking, saving, navigation and abuse at the same time |
| Movement and lag | Prediction and correction on slopes, stairs, boats and trains. A moving ferry with players on it is a known hard case **[fact]** |
| Operation | Servers cost money each hour, need updates without losing saves, alarms, backups and somebody awake |
| People | Reports, blocking, moderation, privacy law, children. This does not end at release |
| Testing | Bugs that need four players and a bad connection cannot be found by one person at a desk |

## Unreal building blocks to start from

* Server-authoritative replication and the character movement component with prediction are part of the engine **[fact]**. Start with a listen server for the prototype; plan for dedicated servers.
* World Partition streams the map. How it behaves on a dedicated server with players far apart must be measured with this map **[unknown]**.
* Dedicated server builds need the engine from source **[fact]**; check early that the team can make one.
* Iris (newer replication system) and Mover (newer movement system): check their status in 5.9 before deciding. **[unknown]** The prototype should not depend on anything marked experimental.
* Saves of the shared world do not belong into the local save game file. They belong behind one small interface ("give", "take", "move", "read history"), so that the storage can change later.

## Gates

A gate is passed when its test was run and written down, not when the feature exists. If a gate fails twice, stop and decide again whether the scope is right.

### Gate 0. The map stands

* Walk from the harbour through every district without falling through or getting stuck.
* Frame time at 3440 x 1440 on the reference card measured on the matched cameras of tool P, in the densest street and the thickest wood, and within the budget the team has set. **[unknown: the budget]**
* The map loads and unloads regions without visible holes at running speed.
* A dated checkpoint and a backup that was restored once as a test.

### Gate 1. Four people in one lane (prototype A, throwaway code)

One street and one yard, 2 to 4 players, listen server, nothing saved. Doors, one crate, one cart to push together.

* Play it over a simulated connection of 150 ms and 3 % loss: no rubber-banding on stairs, no player falling out of the cart.
* One player leaves in the middle of each action: nothing hangs.
* Two players press "take" on the same crate a hundred times: exactly one gets it each time.
* **Question to answer:** is it more fun together than alone? Ask five people who do not work on it.

### Gate 2. Things that stay (prototype B)

Dedicated server, items owned by the server, saved in a small database on a development machine.

* Every change to an inventory is one transaction with a unique number; sending it twice changes nothing.
* Kill the server at random moments 200 times while bots trade and pick up: sum of all items before and after is the same.
* Restore yesterday's backup in under an hour, by someone who did not write the code.
* The client sends wishes only ("I want to take this"), never results ("I now have ten").

### Gate 3. One contract, alone and together

One contract from the drafts in part S, playable alone and with four. Join in the middle, leave in the middle, come back.

* Rewards arrive exactly once, also after a crash at the moment of payout.
* The slowest player gets the same reward as the fastest; helping costs nobody anything.
* Contract data comes from files that a designer can change without a programmer.

### Gate 4. One small settlement

Six plots on land set aside by tool D (`player_land`), a dozen pieces of the construction kit of tool J, snap points only, no free placement.

* 200 placed pieces: loading time, server frame time and network load written down.
* Nobody can wall in a public path, a spring, a door or another player. The server checks this, not the client.
* Permissions: owner, friend, visitor. Undo of the last hour for the whole plot, as an answer to vandalism.
* No decay while the owner is away.

### Gate 5. Vertical slice

20 to 30 invited players for two weeks on one server: harbour, terrace quarter, one wood, three contracts, one settlement.

* Crash-free sessions, lost items (target: none), server cost for each player hour, reports for each hundred hours: all measured.
* At least half of the group comes back in the second week without being reminded. **[opinion: a fair minimum]**
* Then decide with numbers: continue, shrink to small private co-op worlds, or stay a single-player game with a very good map. All three are respectable results.

### Later, and only if gate 5 was passed: separate PvPvE extraction

* Its own map, its own queue, entered by choice. Bellmouth itself stays free of fights between players.
* Risk only what was carried in. Settlement, standing, blueprints and story never leave the safe side.
* Loss must sting without ruining an evening: a basic kit that is always free, and rewards for getting out poor.
* It needs things the shared world does not: hit checks with rewound time, defence against cheating programs, matchmaking, much faster servers. **[opinion]** Treat it as a second game that shares art and accounts.
* Economy: what comes out of extraction must not make the peaceful contracts worthless. Test with a table and bots before any player sees it. No sale of advantages for money.

## Decisions to take before gate 2, because they are expensive to change

| Question | Options | My recommendation |
|---|---|---|
| Size of a shared world | 4 to 8 (private co-op), 20 to 60 (one server), one world for all | Start with 4 to 8. It gives most of the fun for a small part of the work and still works if the player number is small |
| Who runs servers | players host, team hosts, both | players host first; hosted servers when gate 5 has shown the cost |
| What belongs to the account and what to the world | items on the person, or bound to a world | bound to a world in the prototype: cheating in one world then hurts nobody else |
| Reset of the world | never, by season, by region | never for settlements; resources grow back by region |
| Trade between players | none, gifts, market | gifts inside one world first; a market only with an economy plan |

## Privacy and protection against abuse

* Save as little as possible: an account number, a chosen name, the game state. No contacts, no exact place, no recordings of voice.
* Every player can see, export and delete their data. The history of items uses the account number only, so that deletion works without breaking the books.
* Voice and text chat off for strangers by default; block works everywhere at once, also for building permissions and party invitations; a report carries the last minutes of text, and the player is told so.
* Limits on the server for each action (placing, dropping, sending, trading), so that a tampered client cannot flood others.
* Logs with personal data get an end date. Access to them is written down.
* If children may play, or if players come from the EU: get legal advice **before** gate 5. This plan is not legal advice.

## Small economy, small promises

Part S has no prices on purpose. Before prices exist, write a table of sources (what enters the world each hour) and sinks (what leaves it) and let bots run it for a simulated month. If anything grows without end, change the table, not the prices.

## Order and rough size

| Step | People who should be free for it | Size **[opinion, no estimate in weeks: I do not know the team]** |
|---|---|---|
| Gate 0 | artists, one person for performance | under way |
| Gate 1 | one programmer, one tester | small; throw the code away |
| Gate 2 | one programmer with database experience | medium; the most important gate |
| Gate 3 | plus one designer | medium |
| Gate 4 | plus one programmer for tools | large |
| Gate 5 | everybody, plus someone for players and reports | large, and it repeats |
| Extraction | a team of its own | as large as all of the above together |

## Signs that it is time to stop or shrink

* The same gate fails twice for the same reason.
* Work on servers starts to delay the map or the story, which already work.
* Running costs for each player are higher than anything the game could fairly earn.
* The game is fun with friends only, not with strangers: then build private co-op and be glad to know it early.

## What I need from the team to make this concrete

Number of programmers and their experience with networking; whether the engine is built from source; frame time budget; whether story and shared world run in the same map or in separate ones; the largest number of players that would still count as success.
