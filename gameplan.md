# Steal a Feline Friend!: Game Plan

(The game is called **Steal a Feline Friend!** everywhere players can see it: owner decision 2026-12-27. Before: Capture Feline Friends.)

A Roblox simulator. Players run from their cat-bed pen down a path through themed zones, hold **E** to steal a cardboard box while the zone's mother cat wanders nearby, escape her zone before she catches them, and put the box on their bed to hatch a cat. Cats earn **Bells** (the currency) every second.

Every number in this file is a starting value. All of them live in `ReplicatedStorage.Shared.Config` so they can be tuned without touching logic.

---

## 1. The map

> The whole map was redesigned on 2026-12-22: see section 13, "map redesign". Where this section differs, section 13 is right (zone lengths and names did not change).

The original map was deleted on 2026-12-17. Claude rebuilt it the same day from the owner's reference screenshot, with all owner decisions applied (no gates, no pillows, no UpgradePad/LockBarrier, treadmills outside the beds). Saved as place version 17.

**Layout:** one long island in the sea, a corridor 180 studs wide (X −90 to 90) between cliff walls, running along +Z. Ground top is Y = 0. Players start at the front (Z ≈ 0) and run toward the castle at the far end.

| Zone | Z range | Theme | Mother cat first appears at (no nest) |
|---|---|---|---|
| StartArea | −10 to 240 | Lawn, 6 cat beds with stepping stones to their entrances, a straight path, Kitty Pet Store front (cat statue on its roof) with the SHOP pad and two leaderboards, lanterns | – |
| CatMeadow | 240 to 400 | Flowers, ponds, cherry trees, mushrooms | (0, 0, 320) straw basket |
| SunnyDesert | 400 to 672 | Dunes, cacti, palms, oasis, cat-ear pyramids | (0, 0, ≈536) terracotta |
| SnowyPeaks | 672 to 976 | Pines, snow cats, ice crystals, igloo, falling snow | (0, 0, ≈824) fluffy white |
| CoralLagoon | 976 to 1328 | Lagoon pools, coral, starfish, shells, bubbles | (0, 0, ≈1152) giant clam with pearl |
| CrystalGarden | 1328 to 1712 | Glowing crystals, glowing mushrooms, floating orbs, sparkles | (0, 0, ≈1520) crystal ring |
| CatCastle | 1712 to 2240 | Flat castle fronts on both side walls; white-and-lavender marble checker floor over the whole zone (384 `Ground` tiles, `DecoKit.CheckerGround`); red carpet to a gold cat throne; gold lamps with marble urns and rose bushes along the carpet; two tiered marble fountains with gold cat statues; marble balustrades with gold finials; a royal garden of hedge-cat topiaries and rose clusters at the sides (redesigned 2026-12-18, old pieces in `DecorationsBackup.CatCastle_2026-12-18` / `CatCastleGround_2026-12-18`); the far end wall is left free for future zones | (0, 0, ≈1976) royal gold-and-red |

**Zone lengths (owner request 2026-12-18):** each zone is longer the farther out it is, in step with its mother cat's speed (length ≈ 160 × her speed ÷ 20, rounded to 16), so every zone takes about as long to cross. The zones were stretched in place: ground tiles rebuilt, decorations spread out with the same gaps at both ends, wide parts (snowfall, sparkles, carpet, hedges, floor tiles) stretched. `Config.MotherCat.ZoneLimits.CatCastle.MaxZ` = 2185.

**Where things are (`Workspace.Map`):**
| Path | What it is |
|---|---|
| `Zones/<Zone>` | Striped ground parts + an invisible `ZoneBounds` part (CanQuery, for "which zone is the player in"). Folder attributes `ZoneIndex`, `StartZ`, `EndZ`. |
| `PlayerPlots/Plot1–6` | Plots 1–3 on the left (X = −76, Z = 35/110/185), 4–6 on the right (X = 76). Moved 15 studs toward the front on 2026-12-18 for more open lawn before Cat Meadow, then 20 studs further out when the spawn area was widened (same day); stepping stones lead from the path (the middle row from the round plaza) to each bed. Attributes `PlotId`, `OwnerUserId` (0 = free). |
| Each plot | `BedBase`, `Cushion` (attribute `Radius` = 16, the area for boxes and wandering cats; the whole bed grows 3% per slot upgrade while owned, `PlotService.SizeBed`, built size kept in the parts' `BedBaseCFrame`/`BedBaseSize` and the cushion's `BaseRadius` attributes), `PawPad`/`PawToe`, `FluffyRim` (entrance gap facing the path), `BedEar`/`BedEarInner`, `OwnerSpawn` (invisible, in front of the entrance), `OwnerSign` model (`Board.SignGui` with `OwnerName` and `Income` labels; the two `SignPost`s stand behind the board), `CatWheel` model (replaced the treadmill on 2026-12-17; see §12). |
| `StartArea` | `PetStore` (see below; its `RoofCatStatue`, the old giant cat statue at 80% size with its golden bell, sits on the roof between the store's ears facing down the path since 2026-12-18), `Path` (`Path`, `PathEdge`, `SpawnPlaza`, `SteppingStone`s; the round statue plaza was removed on 2026-12-18 and kept in `ServerStorage.RetiredMap.StatuePlaza`), `Decor` (trees, bushes, flowers; lantern pairs on the path edge at x ±13.5, z 40 / 72.5 / 147.5 / 222, between the bed rows so they hide no bed sign). The white `FrontFence` and the PETS/SHOP stalls are gone. |
| `StartArea.PetStore` | (Fixes 2026-12-18, owner request: the awnings were rebuilt as model `PetStore.Awnings`, slabs sloping down from the wall with a valance, scallops tucked into it, side cheeks and brackets, so nothing floats; the round logo window's square ears were replaced by pointed two-tone cat ears, `SecondFloor.LogoEars`; `StartArea.Path.Path`/`PathEdge` now run from z −7.6 right up to the shop door.) The whole front wall (z ≈ −9, 180 wide, collides) as a pastel "Kitty Pet Store": cream storefront with cat ears, the `SignBoard`, glass doors, awnings, four display windows. Second floor (2026-12-18, decoration only, model `PetStore.SecondFloor`): lighter blue upper wings to y 43 with arched windows (curtains, flower boxes, a cat peeking out of the middle ones), paw prints and a second scallop row; the storefront goes up to y 48 with a round cat-ear window (paw and whiskers) between two arched windows; the store's ears and the roof cat statue moved up 17.6 studs. `TopBellsBoard` (x 42) and `TopDonatorsBoard` (x −42), each a `Board.BoardGui` SurfaceGui with `Header.Title`, `List.Row1..10` (`Rank`/`Name`/`Value`) and a `ComingSoon` label. `ShopPad` at (0, 0.4, 5): pink round `Pad`; the "🛍️ SHOP" `ShopLabel` billboard (6.5 × 2.5 studs) hangs on the invisible `SignAnchor` part 6 studs above the pad centre (the Pad is a rotated cylinder, so the label is not parented to it). |
| `Barriers` | (2026-12-18) Invisible walls 400 tall: `LeftWall`/`RightWall` (x ±92, z 240 to 2258), `SpawnLeftWall`/`SpawnRightWall` (x ±132, z −18 to 242), `SpawnLeftCorner`/`SpawnRightCorner` (across the step at z 242), `BackWall` (z 2242), `FrontWall` (z −14, 268 wide). A part can't be longer than 2048 studs, so long walls are split. |
| `CatSpawns/<Zone>/BoxSpawn` ×10 | Old invisible box spawn points. Unused since 2026-12-17: boxes now get random scattered spots every morning (§5). |
| `MotherCatSpots/<Zone>` | Holds only the invisible `MotherCatSpot` part, where the mother cat first appears. The nests were removed on 2026-12-17 (owner decision). |
| `Decorations/<Zone>` | Zone decor and the zone name sign. **Detailed decorations (owner request 2026-12-18):** the plain ball-shaped trees, bushes, flowers, mushrooms, palms, pines, cacti, corals and tumbleweeds were rebuilt in place by the edit-time `ServerStorage.DecoKit` (`require(game.ServerStorage.DecoKit:Clone()).Redecorate(zoneName)`, run on a fresh copy of the zone from `ServerStorage.DecorationsBackup`, the pre-2026-12-18 originals): trees with flared roots, curved tapering trunks, knots, branches and layered leaf clusters (blossoms or fruit, fallen petals, grass), bushes with leaves and berries, daisies and tulips with leaves, mushroom clusters with gills and flush spots (glowing in Crystal Garden), ringed palms with drooping fronds and coconuts, tiered snowy pines, ribbed cacti with spines and flowers, branch/brain/fan/tube corals, tumbleweeds. Every zone also has a **centrepiece** in its middle (model `Centerpiece`, where the nests were) and extra themed pieces: Cat Meadow a flower bed round a blossom tree with a ring bench, a picnic, a scratching post, yarn balls, butterflies; Sunny Desert sandstone pillars round a sphinx cat, urns, fish bones; Snowy Peaks a decorated winter pine with presents, snow cats with scarves, a sled; Coral Lagoon a cat-eared sandcastle, beach umbrella, towels, beach ball, swim ring; Crystal Garden a glass cat statue in a fairy ring of glowing mushrooms; Cat Castle crowned golden cat statues, lamp posts and rose urns along the carpet. New pieces carry the attribute `DecoKit`; all are CanCollide off but queryable, so boxes never spawn inside them. Lamp, star and glowing-mushroom lights are `PointLight`s named `NightLight`. Since 2026-12-18 everything taller than 1.2 studs is `CanCollide = false` so players and mother cats walk straight through (folder attribute `WalkThrough`). The sign posts stand behind their boards. `Decorations/CatCastle/CastleWalls` holds the castle fronts (rebuild: `require(game.ServerStorage.CastleWallKit:Clone()).Build()`); the old 3D castle and one pair of banners are kept in `ServerStorage.RetiredMap`. |
| `Cliffs` | (rebuilt 2026-12-18 by `ServerStorage.CliffKit`: `require(game.ServerStorage.CliffKit:Clone()).Build()`) One model per zone and side (`<Zone>Left`/`Right`) plus `BackWall` at the far end. Walls are 44 tall (was 26), in each zone's colors, with rock layers, a rounded cap with frosting drips of mixed lengths over the inner edge, and themed things on top: grass, flowers and bushes (StartArea, Cat Meadow), cacti and sand (desert), snowy pines, drifts and icicles (snow), coral, shells and starfish (lagoon), crystals and glowing mushrooms (garden), battlements (castle), and now and then a cat-eared rock. Lengths follow the zones' `StartZ`/`EndZ`. |
| `Environment` | The island's dirt base: `IslandDirt`/`IslandDirtBand` (212 wide, z 240 to 2242) and the wider `IslandDirtStart`/`IslandDirtBandStart` under the spawn area (290 wide, z −12 to 240). |
| Wider spawn area (owner request 2026-12-18) | The StartArea is 260 wide (inner cliff faces at x ±130, ground 268 wide) while the zones stay 180. The pet store keeps its size: the same cliff wall as the sides fills the gap on each side of it (`Cliffs/SpawnFrontLeft`/`Right`, facing down the path at z −9), and a cliff wall closes the step where the spawn area meets Cat Meadow (`Cliffs/CatMeadowStepLeft`/`Right`, z 240). Decor beyond the path edge was spread out to match. `Path.CirclePlaza`: a round plaza in the middle of the path at z 110 (rim in the path-edge color, a pink ring with dots and a big pink paw print), level with the middle row of beds. |
| Spawn hub (owner request 2026-12-19, built by `ServerStorage.HubKit.Build`) | The StartArea was stretched 70 studs toward the front (`StartZ` −80; `CliffKit.ShopFace` −79; `Barriers/FrontWall` at z −84) and the `PetStore` and front decor moved back by 70 (StartArea attribute `HubShift`), so the beds have room. `StartArea.Hub` holds the plaza (pink fountain, benches, lamps, flower beds), a lantern boardwalk to the dock gate, the "⛵ Fishing Dock" sign, a topiary garden with stepping stones on the right, and corner trees. **`StartArea.FishingDock`**: a gap in the left cliff (`CliffKit.Gaps`, z −45, so the left wall is split into `StartAreaLeftFront`/`StartAreaLeft`, and `SpawnLeftWallFront` beside it) with gate pillars and a "⛵ Purrfect Cove Ferry ⛵" arch with cat ears. A railed pier with lanterns, crates, barrels and a buoy stand ramps down to a landing at the water. The moored `Ferry` sailboat (BoatKit) carries the E prompt "Sail to Purrfect Cove" (`PromptAnchor` → ProximityPrompt `SailPrompt`, attribute `To` = Island). `Arrival` is where players step off when they sail home, and the invisible `DockWalls` keep players from leaving the dock into the ocean. The old `FishingPad` is gone. |
| Lanterns | Models with attribute `NightLight` = true and a `PointLight` named `NightLight`, for the day/night system. |

Also: terrain water ocean all around, `Lighting` has a sky, atmosphere, bloom, color correction and sun rays. `ServerStorage.MapKit` is an edit-time ModuleScript of building helpers (not used by the game). `Workspace.EggMap` is an empty leftover folder.

Scripts: see §15 for what each finished step added.

---

## 2. Core loop

1. Player joins → assigned a free plot → spawns at that plot's `OwnerSpawn`.
2. During **Day** (5 min), player runs down the path into a zone. The whole path is open from the start: no gates or unlocks. Players can try any zone, but farther mother cats are too fast until the player has trained enough speed.
3. Player holds **E** on a box while the zone's mother cat wanders around → box is lifted above their head (held in front of them once they are back in the StartArea).
4. Mother cat spots the thief and chases, all the way back to the StartArea. Faster in farther zones. A heavier box is bigger and slows the thief more.
5. Player reaches the StartArea → chase ends and she walks home. The player can also drop the box (G or the Drop button) anywhere except the StartArea.
6. Player places the box anywhere on their cat bed (up to 3 boxes hatch at a time; boxes don't use cat slots) → hatch timer starts. If 3 are already hatching, the box goes into their inventory instead and waits there until they hatch it from the inventory (owner decision 2026-12-18).
7. Timer ends → the box waits, "Ready!" → the player opens it (inventory Open button or the prompt on the box) → the box pops. While the bed has room the new cat goes straight into the bed; once the bed is full it goes to the inventory and the player chooses who to equip (owner request 2026-12-22).
8. Cats in the pen earn Bells per second, also while offline (25% of the rate, up to 8 h) → spend Bells on more slots and cat wheel upgrades.
9. Player runs in the cat wheel outside their bed to earn speed points for faster zones (AFK allowed).
10. **Night** (60 s): everyone out in the zones is teleported home (players already in the StartArea keep their spot), no stealing, boxes hatch 10× faster. Then Day returns.

---

## 3. Rarities

Owner's rarity chart (2026-12-19): **Mythic** and **Cosmic** are back and **Royal** was removed. Secret, Eternal and Divine are no longer separate timed events: they are rare rolls in their zones' normal box tables (§4). Divine is kept for later zones.

| # | Rarity | Weight (kg) | Hatch time (day) | Color | Where |
|---|---|---|---|---|---|
| 1 | Common (kittens) | 0.3–1.5 | 15 s | Grey-white | Meadow, Desert |
| 2 | Uncommon | 2–5 | 30 s | Green | Meadow – Snowy |
| 3 | Rare | 4–7 | 1 min | Blue | Meadow – Crystal |
| 4 | Epic | 6–10 | 2 min | Purple | all zones |
| 5 | Legendary | 9–14 | 4 min | Gold | all zones |
| 6 | Mythic | 13–18 | 7 min | Coral red, gold crown box | Snowy – Castle |
| 7 | Cosmic | 17–24 | 12 min | Deep indigo, starry box | Coral – Castle |
| 8 | Secret | 20–30 | 1 h | Black + white glow | Coral, Crystal, Castle (alert) |
| 9 | Eternal | 30–45 | 3 h | Teal, shimmering | Crystal, Castle (alert) |
| 10 | Divine | 45–70 | 8 h | White-gold, halo | later zones (none yet) |

Hatch times were raised on 2026-12-24 (owner request: longer, and much longer for Secret, Eternal and Divine). Hatch Now costs 1 Robux per minute left up to an hour, then 60 Robux per hour left, rounded up (owner decision 2026-12-24).

At night every hatch timer runs 10× faster (owner request 2026-12-22, was 20×; `Config.DayNight.NightHatchMultiplier`). The countdown keeps showing the real hatch time; it just ticks 10× faster, about 10 seconds per second (owner decision 2026-12-19). It used to show the time divided by 20.

**Sleepy Box (owner go-ahead 2026-12-29, `Config.SleepyBox`):** when a player's third cat hatches they get one free box in a nightcap that snores on their bed and wakes 16 hours later on the real clock. Nothing makes it faster (night, 2x pass, boosts, Hatch Now), it takes no hatching place and it waits if they come late. The box is its own design (owner request 2026-12-29): a sleeping cat face in night blue and cream, tucked in under a starry blanket, with a nightcap between its ears; never a copy of another box. Inside is always the **Sleepyhead Kitten**, an exclusive Epic that comes from nowhere else: 25K Bells/s for the lightest one, between an Epic and a Legendary of Snowy Peaks, about where a new player is a day after the third cat. It rolls a random weight and Gold, Diamond or Rainbow at the usual odds like every cat; Beach and Toucan only come from fish (owner decisions 2026-12-29). It isn't in the Index and gives no Index reward. Once per player; who already had three cats before it existed doesn't get one. **Box messages (owner request 2026-12-29, `Config.BoxMessages`):** when the Sleepy Box lands, a small card asks whether the player wants a message when their boxes are ready; a bell above the box asks again later, and every player has a "Box messages" switch in the settings menu (owner go-ahead 2026-12-29), which also turns them off. Only a Yes opens Roblox's own question. It covers every box that gets ready while the player is offline, not only the Sleepy Box. Boxes within 10 minutes share a message, a later one counts all waiting boxes, nothing arrives between 21:00 and 9:00 of the player's clock, and coming back cancels what wasn't sent. Roblox delivers at most one a day per player and only to 13+.

**Weight and income (owner decision):**
- When a box hatches, the cat gets a random weight inside its rarity's range (rounded to 0.01 kg). It is saved with the cat and never rerolled (equip, unequip, move, load).
- **Bells/s = Floor[zone] × Step[zone] ^ (rarity steps above Common) × (weight ÷ the rarity's lowest weight)** (`Config.Income`, rescaled 2026-12-20 at the owner's request; before that it was weight × rarity multiplier × zone rate). Income is fractional; the server carries the leftover so Bells stay whole.
  - The lightest Cat Meadow Common earns exactly 1/s; Cat Meadow's rarest cat (Monarch Cat, Legendary) about 1.8K/s at average weight.
  - Floor / Step per zone: Cat Meadow 1 / 6.126, Sunny Desert 8 / 6.5, Snowy Peaks 40 / 7, Coral Lagoon 150 / 7.5, Crystal Garden 400 / 8, Cat Castle 1,000 / 8.5. Each farther zone starts higher and spreads its rarities further apart, so the gaps grow zone by zone, and a rarity always earns more in a farther zone. New zones should keep raising both.
  - Average-weight examples: Meadow Common 3, Legendary 1.8K; Desert Legendary 18K; Snowy Mythic 800K; Coral Cosmic 32M, Secret 250M; Crystal Eternal 8.4B; Castle Cosmic 455M, Secret 4B, Eternal 34B.
  - Checked against the shop (prices unchanged): a typical bed buys the next wheel within minutes of reaching a zone. A Cat Castle bed of Legendaries and Mythics (about 0.1–1B/s) needs hours of grinding for the Royal Diamond Wheel (30T), which is meant for the coming zones.
  - Existing cats keep their weight; their income follows the new formula automatically. Sell prices follow income.
- **Index rewards** (owner request 2026-12-20, `Config.Index`): the first time a player hatches a kind of cat they get 100 × that cat's Bells/s, plus speed: SpeedFloor[zone] × 1.5 ^ (rarity steps above Common). SpeedFloor: Meadow 15, Desert 100, Snowy 350, Coral 900, Crystal 2,500, Castle 6,000. Completing a zone gives about 390 (Meadow, of the 900 Sunny Desert needs), 2.9K, 11.7K, 43K, 190K and 740K speed. The reveal card shows the reward and the Index side panel lists it (`HatchService`, `Util.IndexSpeedReward`).
- **Size multiplier = weight ÷ 2.5** (shown in the UI). The drawn size does **not** depend on rarity (owner request 2026-12-19: "even higher rarity cats can be normally sized; some smaller, some bigger"): an adult's model scale runs from 0.25 (lightest weight for its rarity) to 0.34 (heaviest), times its breed's size factor (`Config.Cats` `Size`, or a fixed per-breed value within ±10%) (`Config.CatSize`, `Util.GetCatScale`). Since 2026-12-23 Secret, Eternal and Divine cats stand 12/16/20% taller (`RarityScale`), and 12% of boxes are bigger than normal, up to 2x the base size (§13). Kittens keep their own smaller scale (0.17–0.22 by weight). Weight and income are never touched by this.
- Event weights (owner decision): Secret 20–30, Eternal 30–45, Divine 45–70 kg.

---

## 4. Zones

All zones are open from the start. Nothing is unlocked with Bells. Mother cat speed is the only gate.

Speed system since 2026-12-18, made faster and Steal-an-Egg-like the same day (owner: "the game feels slow"; see §12 for the equation). `Config.Zones[i].RequiredPoints` is the only number to tune; the WalkSpeed and the mother cat speed are worked out from it. Each zone needs 10× the speed of the one before.

| Zone | Speed needed (sets her speed) | Sign shows | WalkSpeed at "needed" | Mother cat speed | Box rarities |
|---|---|---|---|---|---|
| CatMeadow | 0 | 0 | 20 | 20 | Common – Legendary |
| SunnyDesert | 500 | 500 | 33.5 | 33.5 | Common – Legendary |
| SnowyPeaks | 5K | 5K | 38.5 | 38.5 | Uncommon – Mythic |
| CoralLagoon | 50K | **100K** | 43.5 | 43.5 | Rare – Secret |
| CrystalGarden | 500K | **1.5M** | 48.5 | 48.5 | Rare – Eternal |
| CatCastle | 5M | **25M** | 53.5 | 53.5 | Epic – Eternal |

New zones since 2026-12-23 (owner's PDF, sign numbers exact):

| Zone | Sets her speed | Sign shows | Mother cat speed | Box rarities |
|---|---|---|---|---|
| Jungle | 490K | **2.5M** | 48.5 | Epic – Eternal |
| Cavern | 5.2M | **18M** | 53.6 | Legendary – Divine |
| Volcanic | 40M | **150M** | 58.0 | Legendary – Divine |
| Sky | 180M | **700M** | 61.3 | Legendary – Divine |
| Galaxy | 600M | **2.5B** | 63.9 | Legendary – Divine |
| Tokyo ("Neon Nekyo") | 1.7B | **7B** | 66.2 | Legendary – Divine |

There are no zone income multipliers any more: a cat's weight alone sets its income.

Each mother cat runs at exactly her zone's needed WalkSpeed (`Config.MotherCat.MotherShare` = 1, owner decision 2026-12-18; it was 85% earlier that day; a zone can still set its own `MotherShare`; at least `MinChaseSpeed` 12). So a player with exactly the needed speed only keeps their head start while carrying a box (every box slows a little), and needs more speed than the sign says to escape safely: every ×10 speed adds +5 WalkSpeed. Cat Meadow is the one exception: until a player has brought three boxes home, she chases them at 80% of her speed (24 instead of 30) and sprints only from behind, never from between them and home; from the fourth box on she is normal (`Config.MotherCat.Gentle`, owner decision 2026-12-29, replaces "no gentler share for new players" of 2026-12-18). A box lost on the way does not count. She is one cat for the whole server, so while anyone in it has fewer than three boxes home she wanders only in the deep end of the meadow (from z 340 on), out of the way home; after that she roams all of it again (owner decision 2026-12-29). After a chase she walks home at 150% of her chase speed (`ReturnShare` = 1.5, owner decision 2026-12-18; at least `ReturnSpeed`), up to about 80 in Cat Castle. Her legs take longer strides past speed 24 (`Config.MotherCat.Gait`) so fast chases look like a gallop.

**Speed signs (removed 2026-12-23; a card with the zone's name and recommended speed pops up instead):** each zone had a `SpeedSign` (`Workspace.Map.Decorations/<Zone>/SpeedSign`, attribute `RequiredPoints`) at the zone entry, on the right of the path (x ≈ +36, mirroring the zone name sign). It shows "🐾 Speed Needed" and the zone's `SignPoints` (or `RequiredPoints` if none): 0, 900, 10K, 40K, 170K, 700K since 2026-12-19 (owner request). For the last three zones the sign is the speed that escapes her with an average box, and her own speed (`RequiredPoints` 24K, 60K, 160K) is set lower to match, because the chase runs all the way to the StartArea; the client adds "Your speed: 950" in red ("Train in your cat wheel!") or green ("Fast enough!").

### Normal spawn weights (out of 100)

Owner decision (2026-12-19): "rarer = rarer". Inside a zone each rarer tier is less likely (`Config.Zones[i].Weights`). Sunny Desert is a little luckier than Cat Meadow so it stays a step up.

| Zone | Com | Unc | Rare | Epic | Leg | Myth | Cos | Sec | Eter |
|---|---|---|---|---|---|---|---|---|---|
| CatMeadow | 55 | 25 | 12 | 6 | 2 | – | – | – | – |
| SunnyDesert | 45 | 28 | 15 | 9 | 3 | – | – | – | – |
| SnowyPeaks | – | 55 | 25 | 12 | 6 | 2 | – | – | – |
| CoralLagoon | – | – | 50 | 25 | 13 | 8 | 3.5 | 0.5 | – |
| CrystalGarden | – | – | 30 | 28 | 22 | 12 | 6 | 1.5 | 0.5 |
| CatCastle | – | – | – | 38 | 30 | 17 | 11 | 3 | 1 |

| Zone (2026-12-23) | Epic | Leg | Myth | Cos | Sec | Eter | Div |
|---|---|---|---|---|---|---|---|
| Jungle | 34 | 30 | 19 | 13 | 1.8 | 0.6 | – |
| Cavern | – | 45 | 31 | 20 | 1.6 | 0.6 | 0.1 |
| Volcanic | – | 43 | 32 | 21 | 1.8 | 0.65 | 0.12 |
| Sky | – | 41 | 33 | 22 | 1.9 | 0.7 | 0.15 |
| Galaxy | – | 39 | 34 | 23 | 2 | 0.8 | 0.2 |
| Tokyo | – | 37 | 35 | 24 | 2.1 | 0.9 | 0.25 |

### Secret and Eternal alerts (2026-12-19)

- Secret and Eternal boxes only come from their zones' normal tables above. There are no separate timed rolls any more (`RollInterval` and `EventLuck` are gone).
- When the morning reset (`BoxService.ResetDay`) puts one down, the **server-wide alert** still plays (`EventService.Announce`, banner + sound): "✨ A SECRET box appeared in Crystal Garden!". Rarities with `Alert = true` do this.
- **Chat message (owner request 2026-12-19):** every alert is also posted in the chat as a system message in the rarity's color (`Config.Events.ChatColors`), e.g. "💠 An ETERNAL box appeared in Cat Castle! Go steal it! 🐾" (`EventController.toChat`, TextChatService `RBXSystem`).
- **Alert list (owner request 2026-12-19):** alerts no longer queue one at a time. All alerts that arrive together show at once as a stacked list under a "🐾 RARE BOX ALERT 🐾" header (`EventController`, top centre): one pastel card per box with cat ears, a shimmering title, a light sheen sweep and a slow, smooth breathing pulse (accumulated phases on one Heartbeat), ordered Divine, Eternal, Secret and popping in one after another. One chime plays per batch, and the list stays `Config.Events.AlertTime` s plus a little per extra card.
- **On joining:** a player who joins while a Secret/Eternal/Divine box is still out (including the boxes placed when the server starts) gets the same banner, sound and chat message for each one, `Config.Events.JoinAlertDelay` (3) s after their client is ready (`EventAlert:FireServer("Ready")`, once per player).
- These boxes behave like any other box (they stay until stolen or the next morning). Players keep every cat they already own, including the old Shadow/Spirit/Angel event cats. Those are now `Retired`: they no longer drop and are left out of the Cat Index.

---

## 5. Zone layout and box spawning

- Each zone has one big **mother cat** who wanders freely around her zone (no nest).
- **Daily reset (owner decision, 2026-12-17):** every morning each zone is cleared and gets 10 new boxes, each rolled from that zone's table. They sit on fresh random spots **scattered over the whole zone** (open ground only: not in ponds, trees, rocks or buildings, at least 18 studs apart, away from the cliff walls and zone edges).
- No refills during the day: a box that's taken onto a bed is gone until the next morning. A box dropped by death, leaving or night goes back to its own spot. A box the player drops on purpose, or loses to a catch outside its zone, stays where it fell (attribute `Loose`) until someone grabs it or the morning reset (2026-12-18).
- Each box rolls its cat (`CatType`, `Weight`) when it spawns, so the box already knows what is inside. Its size follows the weight (`BoxScale`, 0.85–1.35 via `Util.BoxScale`), and carrying it slows the player by up to 25% (`Util.CarrySlow`: 0% for the lightest cat the zone can give, 25% for the heaviest; `Config.Steal.MaxCarrySlow`).
- The old `Workspace.Map.CatSpawns/<Zone>/BoxSpawn` points are no longer used. Tunables in `Config.Boxes` (`PerZone`, margins, `MinSpacing`, `Clearance`).
- Each box rarity has its own look: plain cardboard for Common, then colored tape, stickers, paw prints, bows, sparkles, glow and particles as rarity rises. Since 2026-12-18 the Epic+ bows are two oval loops, two ribbon tails and a knot (no more loose spheres), the side tape stops above the paw print, the Royal box wears its crown instead of a bow, and every non-`Body` part is unanchored, massless and non-colliding (the anchored crown used to pin Royal-box carriers into the ground).
- Boxes in the zones have **no label** above them (owner request 2026-12-18, it cluttered the zones); the box's own look and color show its rarity.

---

## 6. Stealing and the chase

**Stealing**
- `ProximityPrompt` on each box: action "Steal", hold for 1.5 s (longer for rarer boxes, up to 4 s for Divine).
- A player can carry **one** box at a time.
- On success the box is welded above the player's head and the mother cat wakes. Once the player is back in the StartArea the box slides down and they hold it in front of them with both arms (owner request 2026-12-18; player attribute `CarryFront`, `Config.Steal.FrontCarry`, `Config.CarryPose.Front`); it goes back overhead if they walk out again.

**Chase (server-controlled)**
- Before anything is stolen she wanders around her zone (walk to a random spot, sit and look around for 2–6 s, repeat). Since 2026-12-18 she walks straight through decorations (everyone does) and is kept inside the island (x ±79).
- When a box from her zone is stolen she stops, a "!" pops over her head and she frowns (0.6 s head start), then she runs straight at the thief at the zone's speed.
- **She chases all the way to the StartArea** (owner decision 2026-12-18): the chase only ends once the thief is back at z < `Config.MotherCat.SafeZ` (236). Then she sits, and walks back into her own zone (state `Return`).
- If she **catches** the thief (touches them): the player **ragdolls** (flung away from her, limp for about 1.8 s, then gets back up) and **loses the box**. Since 2026-12-19 (owner request) the hit is stronger, and stronger mother cats hit farther: `KnockbackSpeed` 48 × `Config.MotherCat.KnockbackByZone` (1, 1.2, 1.45, 1.7, 2, 2.35), about 17 studs in Cat Meadow. The screen stays steady: there is no camera shake, and the camera follows a smoothed point (`CaughtCameraFollow`) instead of the tumbling body (`MotherCatController.steadyCamera`). Caught **inside her zone**: the box tumbles to the ground; she walks over and **swipes it home with her paw** (it flies back to its spawn point in an arc). Nobody can steal it on the way home. Caught **outside her zone**: the box stays on the ground where the thief was hit and anyone can pick it up. The player stays where they land.
- **Dropping:** a player can drop their box with **G** or by clicking or tapping the **Drop** pill (`Remotes.DropBox`). It lands in front of them and stays there. Boxes can't be dropped in the StartArea (owner request 2026-12-18): there the Drop pill hides and G shows "You can't drop boxes here! Take it to your cat bed. 🐾".
- **Carrying UI** (owner request 2026-12-18): while carrying, the only UI is one pink pill at the bottom middle of the screen that says **Drop** with the key (G) in a small keycap; on touch it shows just "Drop", on a controller its B button (owner request 2026-12-24). It replaced the "Carrying a … box!" chip under the Bells counter (`HudController.bindCarry`, `HUD.DropPill`).
- **Several thieves (owner request 2026-12-18):** she chases the player who picked up a box first, until they reach the StartArea or she catches them; then she goes after the next one in pick-up order ("The mother cat saw you! RUN!").
- **Picking a dropped box back up (owner request 2026-12-18):** if someone picks up a loose box (dropped, or left after a catch outside her zone) she sprints after them. Since 2026-12-19 (owner request: no teleporting) the sprint is a visible run:
  - Speed: the gap ÷ `RushCatchUpTime` (4 s), kept between `RushMinShare` (3) and `RushMaxShare` (6) × her chase speed.
  - Within `RushEase` (40) studs of `RushNear` (30) she slows smoothly; from `RushNear` on she chases at her normal speed, so the thief has a real chance.
  - She builds up to the sprint at `RushAccel` (70 studs/s²) instead of jumping to it.
  - Tested in Cat Meadow: she sped up over about a second to ~60 studs/s, slowed down, and reached her normal 20 at 30 studs.
  - **What players see** (fix 2026-12-19, owner report "still teleports a bit"): her server position reaches clients unevenly, so at a sprint she stuttered forward (0.35–1.6 studs a frame). Each client now hides the server's model and draws a local copy (`Workspace.MotherCatShows/<Zone>MotherShow`, made by `MotherCatController`) that follows it smoothly (`Config.MotherCat.Smooth`). Frame-to-frame unevenness dropped to about 7%. Animations, eyes, brows and the "!" use the copy.
  - Her body follows through a rigid AlignPosition. It only jumps if it falls `SnapDistance` (60) studs behind (a server hitch); this was 8 studs, and the snaps looked like teleports on her run home.
  - A catch needs her body within `CatchRadius` + `CatchBodySlack` (8) of the thief.
- If the thief dies or leaves, the box returns to the zone.

**Delivering**
- In the StartArea, stepping onto your own bed while carrying a box shows a "Place Box" prompt. The box is set down right where you stand (anywhere on the bed's `Cushion`), as long as fewer than 3 boxes are on the bed (`Config.Hatch.MaxBoxes` = 3, owner decision 2026-12-18).
- If 3 boxes are already on the bed, the prompt says "Store Box": the box goes into the inventory as a **waiting box** (`data.StoredBoxes`, at most `Config.Hatch.MaxStoredBoxes` = 60) with the toast "3 boxes are already hatching, so your X box went into your inventory! 📦". The inventory's "📦 Waiting boxes" row shows each one with a **Hatch 🥚** button that puts it on the bed with a fresh timer (`PenService.PlaceStored`, inventory action `PlaceBox`) once fewer than 3 are hatching; otherwise the button says "Bed full". Boxes that are hatching can't be taken back off the bed (owner decision).
- You cannot place boxes on another player's bed, and **you can never steal from other players**.

---

## 7. Pen (cat bed), slots and cats

- **Starting slots: 5.** Buy more with Bells (Store). Suggested max: 15.
- A slot holds one equipped cat. Slots aren't places on the bed, just a count ("4/5"). **Boxes don't use slots** (owner decision 2026-12-18): up to 3 boxes (hatching or ready) can sit on the bed at once (5 until 2026-12-18), on top of the cats (`Config.Hatch.MaxBoxes`). An opened box pops with sparkles and its cat goes to the inventory unequipped; the owner chooses whether to equip it.
- **No pillows.** Boxes sit wherever the player put them on the bed. Equipped cats **wander freely** inside the bed area (random walk inside the `Cushion` bounds, idle, sit, sleep, groom).
- Equipped cats **only ever live inside the bed**. They never follow the player.

**Owned cats vs. cats in the pen**
- Players can own more cats than they have slots. Extra cats wait in the inventory.
- Only cats **in the pen** (equipped) earn Bells.
- **Equip Best** button fills every slot with the highest-earning owned cats.
- Players can unequip and equip cats from the inventory (§11); selling is only in the shop (2026-12-22).
- **Ready boxes (2026-12-18):** a box whose timer ends does not open by itself. It bounces in the bed under a "🎁 Ready!" bubble (box attribute `Ready`), the owner gets a toast, and its tile in the hatching panel (§11) turns green and says **Open!**. It opens by tapping that tile (from anywhere) or the owner-only "Open" prompt on the box (`HatchService.Open`).
- **Owner greeting (2026-12-18):** when a bed's owner steps onto the cushion, every awake cat there turns to face them and gets excited for about `Config.PenCats.ExcitedTime` (2.2) s, each for a slightly different time. Made more subtle the same day (owner request): only some cats hop (`ExcitedHopChance` 0.6, smaller hops), small head bobs, a gentler wag, a heart 70% of the time. Afterwards each cat picks its own next thing from `Config.PenCats.AfterExcited` (walk, look around, sit, lick a paw, stretch, pounce) instead of all sitting down.
- **Night (2026-12-18):** at night every bed cat lies down asleep; in the morning they wake one by one (spread over `WakeSpread` s) with a **stretch** (front legs out, eyes shut, `WakeStretchTime`) and then a **yawn** (sit, head tipped back, mouth wide open with its tongue, eyes shut, a little head shake; `WakeYawnTime`) (owner request 2026-12-18).
- **Cat effects (owner request 2026-12-18):** the special cats' plain sparkles were replaced by subtle effects that suit each cat, from the edit-time `ServerStorage.CatFxKit` (`CatFxKit.Cats[catId]` = style + colour; `CatKit.Build` applies it, `CatFxKit.ApplyAll()` re-applies): soft glints, floating motes, snowflakes, bubbles, feathers, petals and tiny stars, all at low rates (0.6–1.8 per second).
- **Selling:** a cat sells for half of what it earns in 10 minutes (`Bells/s × 300`). A confirm popup appears for Legendary and above.

**Cat database and models (owner's cat chart, 2026-12-17)**
- `Config.Cats` is the database: one entry per cat, `{ Id, Name, Zone, Rarity, Kitten?, Retired?, Appearance }`.
  - **Relabeled 2026-12-19** to the owner's per-zone counts (the relabeled cats kept their models):
    - Cat Meadow and Sunny Desert: 3 Common, 2 Uncommon, 2 Rare, 2 Epic, 1 Legendary.
    - Snowy Peaks: 3 Uncommon, 2 Rare, 2 Epic, 2 Legendary, 1 Mythic.
    - Coral Lagoon: 3 Rare, 2 Epic, 2 Legendary, 2 Mythic, 1 Cosmic, 1 Secret.
    - Crystal Garden: 1 Rare, 2 Epic, 3 Legendary, 2 Mythic, 2 Cosmic, 1 Secret, 1 Eternal.
    - Cat Castle: 3 Epic, 3 Legendary, 2 Mythic, 2 Cosmic, 2 Secret, 1 Eternal.
  - Six **new models** fill the Secret and Eternal spots:
    - Lantern Leviathan (Coral, Secret): deep-sea cat with a glowing angler lantern.
    - Void Geode Cat (Crystal, Secret): dark cat with a purple crystal crest and orbiting shards.
    - Everprism Cat (Crystal, Eternal): pale glassy prism cat.
    - Midnight King (Castle, Secret): starry night cat.
    - Shadow Knight (Castle, Secret): dark armoured cat with a shield.
    - Timeless Empress (Castle, Eternal).
  - The 18 old Shadow/Spirit/Angel event cats are `Retired`; players keep the ones they own.
  - Saved cats take their type's new chart rarity on load (`DataService.MigrateCats`); their weight doesn't change.
  - Box templates: `Assets.Boxes.Mythic` (coral red with a gold crown) and `Cosmic` (indigo with star dots). The Royal box was removed.
  - Lookups: `Config.CatById`, `Config.CatsFor[zone][rarity]`.
- A box hatches into a cat of its zone and rarity, picked by `Util.PickCatType`. The saved cat is `{ Id, Type = <cat Id>, Weight, Rarity, Zone, Equipped, Offset, HatchedAt }`. Old saves are migrated on load (`DataService.MigrateCats`: a cat type and weight are rolled once, Mythic/Cosmic map to the nearest rarity the zone has).
- Every cat has its own model, built from parts by the edit-time `ServerStorage.CatKit` into `ReplicatedStorage.Assets.Cats/<Zone>/<CatId>` at scale 1 (`require(game.ServerStorage.CatKit:Clone()).BuildAll()`). All share the same clean base style; each look (`CatKit.Looks[catId]`) sets body shape (Normal, Round, Slim, Fluffy, Large), ears (Normal, Big, Small, Tufted, Lynx, crystal tips), tail (Normal, Long, Plume, Curl, Short + tip: puff, tuft, stinger, crystal, leaf, fin), eye color/glow, flush CSG markings (stripes, layers, spots, speckles, waves, stars, flowers, clovers, snowflakes, ferns, coral, cactus, diamonds, roses) and accessories (ear flowers/bows/leaves/coral/shells, collars, scarf, pearls, usekh collar, pharaoh headdress, crowns, tiara, floral crown, capes, armour + shield, wings (bee, butterfly, crystal, feather), fins, kelp, mane, back crystals, forehead gems, tentacles, orbiting ornaments) and effects (sparkles, lights, particles).
- Higher rarities are more elaborate: Legendary cats glow, sparkle or carry gems; Mythic and up get crowns, capes, auras and lights.
- **Kittens** (cats with `Kitten = true`, the original Commons): smaller bodies, big heads and eyes, short legs and tails, and their own smaller scale.
- Intentional floating pieces (Celestite's crystals, Celestial Sovereign's golden ornaments) carry the attribute `Floating`; `FloatAudit` skips them.
- Neck accessories (collar, scarf, pearls, usekh) of hatchable cats wrap all the way round the neck the same way as the mother cats' (owner request 2026-12-18): `CatKit.collarPath` (a port of `MotherCatKit.collarPath`) traces the seam between head and chest/ruff and `neckBand` lays flat blocks along it; bells, gems, icicles, the scarf knot and the pearl pendant hang at the front (index 1). Rebuild with `CatKit.BuildAll()`. The mother cats' collars (Sunny Desert, Cat Castle), scarf (Snowy Peaks) and pearls (Coral Lagoon) sit just underneath the head and wrap all the way round (owner request 2026-12-18, "make it look clean"): `MotherCatKit.collarPath` traces the seam where the head meets the chest and back (tilted: low under the chin, high at the back of the neck), keeps the band clear of the head, respaces and smooths it, and `neckBand` lays a flat band of 128 short blocks on the fur along it. The bell and gem hang just below the front; the scarf has a knot and a loose end down the chest.
- Every paw has a pink paw print on its sole: a main pad and three toe beans (`PawPad`, `ToeBean`; 2026-12-18). **The paw print is the only pink on a paw** (owner decision 2026-12-18): the old pink `Bean` tip on the front of each paw was removed from hatchable and mother cats, and the print pieces are thin ovals laid along the curved underside (kept near the middle of the sole), so they show from below and not at the tip. Same in `MotherCatKit` (ear-inner colour).
- Cat models stream to clients atomically (`ModelStreamingMode.Atomic`) so the hatch pop-in never scales a half-arrived model.
- Bed cats have **no name tags** (owner request 2026-12-18, less clutter). A cat's name, Bells/s and weight show on the reveal card when its box opens and on its inventory card.
- **Opening cutscene (owner request 2026-12-18, `Controllers.RevealController`):** when your box starts opening, the screen UI steps aside, the camera glides in an arc to a close-up of the box (it picks the angle nearest the current view with a clear line of sight, since beds can be full of big cats) while the box's shake builds up and it swells; then it pops with sparkles in its rarity color and a card shows the cat (3D preview in a `WorldModel`, playing its idle animations from `CatPenController.AddPreview`: sitting, licking a paw, looking around, stretching, owner request 2026-12-18), its rarity, name, weight and Bells/s and "Sent to your inventory". The card stays until the player closes it with its "Yay! 🐾" button (or Enter / gamepad A); the camera drifts slowly round the spot meanwhile, then glides back (owner request: no auto-close). The first time a player hatches a cat type, a "✨ NEW CAT FOUND! ✨" ribbon bounces in over the card, centred and wobbling evenly to both sides, (saved per player in `Discovered`, a set of cat ids, seeded from owned cats; the server marks the box `CatNew`). Each rarity step adds drama (owner request 2026-12-18): longer build-up (1.8 s Common up to 5.6 s Divine), closer shot, harder shake, a bigger sparkle burst; Uncommon+ flash and confetti; Rare+ the box glows brighter as it builds up, cinema bars, a shockwave ring and an FOV punch at the pop; Epic+ sparkles rise round the box, the world dims around it, light rays and twinkling stars round the card; Legendary+ a pillar of light shoots up, the rarity's name slams onto the screen ("LEGENDARY!") with the event chime, and a band of light runs round the card border. All tuned per rarity in `Config.Hatch.Reveal` (the server waits each rarity's `OpenTime` before the pop). Opened from far away (inventory Open button), only the pop effects on screen and the card show. Other players see just the shake and a small sparkle pop.
- To add a cat: add a `Config.Cats` entry and a look in `CatKit.Looks`, then rebuild.
- In the bed, cats wander and do idle animations (client-side only): sit, lick a paw (with tongue), sleep curled up, look around, stretch, and pounce. They also blink, wings flap and Spirit cats float. Weights in `Config.PenCats.Idles`.

---

## 8. Bells (currency)

- Logo: a cute golden bell with a ribbon (custom image asset to make and upload).
- Bells tick up every second from equipped cats. Shown top-center with the bell icon and a "+X/s".
- Stored on the server, saved with player data. Also shown in `leaderstats`.

**Offline earnings**
- On leave, save `LastOnline = os.time()` and the current income per second.
- On join: `offlineBells = incomePerSecond × 0.25 × min(now − LastOnline, 8 h)` (`Config.Economy.OfflineRate`, `OfflineCapSeconds`; owner decision 2026-12-18, was 100% for 48 h). Boxes still keep hatching offline for up to 48 h (`Config.Hatch.OfflineCap`).
- Shown in a cute "Welcome back! Your cats earned 🔔 12,345 while you were away" popup with a Collect button.
- Income is taken from the equipped cats at the moment the player left. Boxes left hatching keep their timers running while offline (normal day speed).

---

## 9. Owner sign

- Each plot's `OwnerSign` gets a `SurfaceGui`:
  - Line 1: player's display name (or "Empty Bed" when unclaimed)
  - Line 2: 🔔 bell icon + "123/s"
- Updates whenever the player's income changes.

---

## 10. Day / night cycle

| Phase | Length | Lighting | Rules |
|---|---|---|---|
| Day | 5 min | `Lighting.ClockTime` moves 7 → 18 | Stealing allowed, fresh boxes appear at the start of each day (no refills), events can roll |
| Night | 60 s | Dark blue, stars, moon, lanterns glow | Players out in the zones teleported home (not those already in the StartArea, owner request 2026-12-18, nor those running in their cat wheel); carried boxes return to their zone; no stealing; prompts disabled; hatch speed ×10 |

- A timer card in the **bottom-right corner** (owner request) shows a sun or moon badge, "Daytime"/"Night" and the countdown ("4:32"). On touch devices it stands top left under Roblox's buttons, with the feed button to the right of it when the phone is held sideways, so its list is clear of the camera, and under it when upright (owner request 2026-12-24). On phones held sideways the Inventory and Index buttons rise above the jump button, with the hatching boxes' button over them (owner request 2026-12-24).
- **Night barrier** (owner request): at night a cute lavender force-field wall with cloud puffs and stars blocks the whole path where it enters Cat Meadow (z = 240). A cat-eared navy sign on it says "🌙 It's night time!" and "The path opens in 0:07". It fades away at morning. Model: `Workspace.Map.StartArea.NightBarrier` (only `Wall` collides; each part's night look is in its `NightTransparency` attribute).
- **First night (owner decision 2026-12-29):** a player who never had a cat may go into Cat Meadow at night and steal past the sleeping mother cat, who does not wake. Only for them the night wall is gone, the tutorial goes on with the box, and the opening film shows the box, not the wheel. Further zones stay shut for them too. With their first cat the normal night rules begin.
- 10 s before night: warning banner "Night is coming! Get home!"
- During the 60 s night the sky spins round from sunset to sunrise (18 → 20 sunset, 20 → 5 dark, 5 → 7 sunrise), so it looks like a quick time-lapse. Lanterns glow from 17:30 to 6:30.
- At night, boxes the mother cats were swiping home are sent straight home, and every box stays locked until morning.
- At night the cats in every bed sleep (client-side, from the `Phase` attribute).
- **Mother cats sleep at night too (owner request 2026-12-18):** when night starts each mother cat lies down where she is (`MotherCatService.SetNight`; her body sinks by `Config.MotherCat.SleepDrop`), folds her legs, curls her tail, shuts her eyes (`EyeClosed` lids from `MotherCatKit`) and floats a "z z z" bubble. In the morning each wakes after up to 3 s with a stretch and a yawn (`MotherCat.WakeTime`), then wanders again. The night steal message is "It's night! Let the mother cats sleep. Come back in the morning. 🌙".
- Night music is a gentle music-box lullaby without singing (owner request 2026-12-23, `Config.Sounds.Music.Night`).

---

## 11. UI (cute cat theme)

Style: soft pastel colors, rounded corners, thick outlines, paw-print and cat-ear accents, bouncy tween animations, a round friendly font (e.g. Fredoka One / Gotham Black).

**Makeover (owner request 2026-12-28):** every screen has its own look and a cat of its own: cats peek over windows, tabs like folders, kitten faces on notices and switches, zone pictures behind the Index, cards that pop in one after another. Pieces: `Controllers.UICute`.

**HUD (always on screen)**
- Bells counter with bell logo and income per second
- Day/Night timer (bottom right)
- "🐾 Speed 1,234" chip right of the Bells counter (under it on narrow screens)
- "Carrying: Epic Box (-12% speed)" chip while holding a box, with a **Drop** button (G on keyboard)
- **Inventory paw button** on the right edge (pink circle, pointed cat ears tucked behind it, white paw logo, labelled "Inventory")
- **Hatching panel** (owner request 2026-12-19) right above the paw button, its own UI separate from the inventory. It shows "🥚 2/3" and one tile per box on the bed: the box, then its countdown (⏳ by day, 🌙 at night) or a green bouncing **Open!** tile once it's ready (tap to open). It's hidden when nothing is hatching. Countdowns read the box's live timer (`HatchEnd`, `Speed` attributes on `PenItems/Hatching_<Id>`).
- **Spawn camera** (`Controllers.CameraController`, 2026-12-19): on every spawn the camera looks at the player from the path side, a little toward the zones (`Config.Camera.SpawnOffset`), so the bed and wheel are in view. Before, it started inside the cat wheel behind the spawn.
- Event alert banner (slides in from the top)

**Cat Index ("📖 Cat Index", `Controllers.IndexController`, owner request 2026-12-18)**
- A round teal book button with cat ears, labelled "Index", under the Inventory paw button.
- One tab per zone; each shows that zone's cats from `Config.Cats` in rarity order (Common first) with "Zone: found / total cats found".
- Cats the player has hatched (`data.Discovered`, sent in the inventory snapshot as `Discovered`) show their real 3D model, name and rarity with a green tick; cats not found yet are dark silhouettes named "???" (their rarity still shows).
- Opening it closes the inventory, help and shop windows (and the inventory closes it).
- **🐟 Fish tab** (owner request 2026-12-19): the last tab lists all 28 fish (`Config.Fish`, rarity order) with "Purrfect Cove: caught / 28 fish caught". Caught fish (`data.FishDiscovered`, snapshot `FishDiscovered`) show their model from `Assets.Fish`; the rest are "???" silhouettes, on an ocean-and-sand backdrop. `IndexController.ShowTab(name)` opens a tab (also used by Studio tests).

**Inventory panel ("🐾 Inventory", `Controllers.InventoryController`, 2026-12-18)**
- Slides in from the right next to the paw button.
- "📦 Waiting boxes" on top (see §6; the boxes hatching on the bed are in the hatching panel, not here, since 2026-12-19). Then "🛏️ In your bed 4/5" with **⭐ Equip Best** and the equipped cats.
- "🐱 Your other cats" below: unequipped cats, including every cat from an opened box.
- Each cat card: 3D preview (ViewportFrame with a WorldModel, showing the cat's face) where the cat does some of the bed idles on the spot: sit and look around, lick its paw, look around standing, stretch, nap (`Config.PenCats.PreviewIdles`, `PreviewIdleTime`; only cards on screen while the panel is open are animated; 2026-12-18), name in its rarity color, Bells/s and weight, **Equip/Unequip** and **Sell** (Legendary and up ask "Sell for 🔔N?" first; tap again within 3 s).
- Data comes from `Remotes.Inventory` (`Get`, `Equip`, `Unequip`, `EquipBest`, `ClaimIndex`, `Open`) and live snapshots on `Remotes.InventoryChanged`.

**Shop window ("🛍️ Kitty Shop", `Controllers.ShopController`, 2026-12-18)**
- Opens when the player steps onto the round SHOP pad outside the pet store door, closes when they step off or press X.
- Tabs: **🛏️ Cat Bed** (+1 slot, a row of paws for owned/used slots), **🎡 Cat Wheel** (next wheel, speed per second now → next, all six wheels with ✔ for owned), **⭐ Gamepasses** (three locked "Coming soon!" spots).
- Buys through `Remotes.Shop` (`BuySlot`, `BuyWheel`); the server checks and charges.
- Robux items later, when the owner asks. Must follow the paid-random-items rules (see §14).
- Only one of shop / inventory is open at a time.

**Tutorial (`Controllers.TutorialController` + `Services.TutorialService`, owner request 2026-12-19)**
- New players get a pink card at the bottom of the screen (cat ears, step icon, "(n/7)", **Skip**) that walks them through the game. Each step finishes by itself when the player does it:
  1. Follow the arrow into Cat Meadow.
  2. Walk up to a box and hold E (touch: the Steal button). The arrow picks the nearest Cat Meadow box.
  3. Run back to your cat bed. If the box is lost, the card says "Oh no, you lost the box!" and goes back to step 2.
  4. Wait for the box to hatch and open it.
  5. The new cat is already in the bed (changed 2026-12-22; choosing cats is taught by the "BedFull" guide, the first time the bed is full).
  6. Run in your cat wheel for 3 s.
  7. Visit the shop.
- Then a "You're all set!" card shows for 6 s.
- **Arrows:**
  - A big bouncing neon-pink 3D arrow (`TutorialArrow3D`, white outline seen through walls) floats over world targets, grows with distance and has a small name tag.
  - When the target is off screen, a pink arrow at the screen edge points toward it.
  - For UI steps, an arrow points at the button.
  - The screen arrows are drawn from frames, because the game fonts have no arrow glyphs. The card moves up above the wheel's "Hop off" button while running.
- **Every step has something to do (owner request 2026-12-28, v387):** no step only waits. While the first box hatches the player runs in the wheel; with too few Bells they grab another box; at night they run in the wheel until morning. Paw prints lie on top of the path and lead straight to the goal, across the grass too; they bend only around something solid, with as few corners as possible, and keep to the same box (owner request 2026-12-28).
- **First purchase at step 4 (owner request 2026-12-28):** right after bringing the first box home, while it hatches, the player buys the better wheel with the 10,000 Bells gift and then runs in it. Whoever can't pay yet is asked after the first cat instead.
- **Shown once:** the server keeps `data.TutorialDone` (player attribute `TutorialDone`; `Remotes.Tutorial` "Done" / "Restart"). Players who already had cats or speed before 2026-12-19 count as done. "🐾 Replay tutorial" in the "?" How to Play window plays it again.

**Changed 2026-12-23 (owner request):** no boards on the shop wall any more. The Top Donators board is gone; Top Bells and the group reward board (§13) stand side by side right of the shop, so nothing is in the way of the path to the ferry. What follows is the older state.

**Leaderboards (`Services.LeaderboardService`, 2026-12-18):** the two boards on the pet store wall. Top Bells shows the 10 highest `TotalBellsEarned` (OrderedDataStore `TopBells_v1`), refreshed every 60 s, scores written on join, every 2 min and on leave. Top Donators (`TopDonators_v1`, `RobuxDonated`) shows "Coming soon! 💖" until donation products exist. Settings in `Config.Leaderboards`.

**Mobile (2026-12-18):** every ScreenGui gets a `UIScale` named `AutoScale` (`UIKit.AutoScale`, design size 1280×720, scale 0.5–1), so the UI shrinks on phones and keeps its corners. Touch players see touch labels (`UIKit.IsTouch`, from `UserInputService.PreferredInput`), and the timer card sits above the jump button.

---

## 12. Upgrades: slots and cat wheel

### Cat slots
| Upgrade | Effect | Cost |
|---|---|---|
| Cat Slot | +1 slot (7 → 15) | 1M, 75M, 500M, 1B, 50B, 500B, 1T, 50T (`Config.Slots.Costs`) |

Owner request 2026-12-19: beds start with **7** slots (older saves with fewer are raised to 7; bigger beds keep what they bought). The owner gave the first five prices and "etc"; the last three continue the same steps (×1, ×50, ×500 of each thousandfold). The last slots are meant for the zones still to come.

### Cat wheel (the only source of speed)
Replaced the treadmills on 2026-12-17 (owner request, with a photo of a wooden cat exercise wheel).
- Each plot has a big upright cat wheel (`PlotN/CatWheel`) between the bed and the path: a 15-stud wooden ring with a grey carpet tread, pink paw prints on the rims, sitting on four rollers on a wooden base, with steps up into it on the path side.
- **Walk in to run.** Walking into your own wheel (`RunZone`) snaps your character to the tread, facing forward, and plays the run animation on its own. You keep running while AFK until you **jump** or press the **Hop off 🐾** button, which puts you on the steps. Walking in again works after a 1.5 s cooldown once you have stepped out. You can't start while carrying a box.
- **Speed (2026-12-18):** every second in the wheel adds the tier's speed per second to **SpeedPoints** (kept forever): `Util.PointsPerSecond(tier)` = `Config.Speed.PointsPerSecond` × the tier's `Multiplier`. Owner request 2026-12-19: the first wheel gives 2, each next one ×2.5 rounded down to a whole number: 2, 5, 12, 30, 75, 187, 467, 1,167, 2,917, 7,292 (it was 1, 3, 10, … 30K).
- **WalkSpeed = 30 + 7.5 × log10(1 + speed)**, capped at 135, since 2026-12-23 (1.5 times the older 20 + 5 × log10(1 + speed), capped at 90; the examples below are the old ones) (`Util.WalkSpeedFor`; `Config.Speed` `Start`, `PerDecade`, `Max`; `Util.PointsFor` is the inverse). Replaced the slower `16 + 0.84 × points^0.4` the same day. 0 speed = WalkSpeed 20; every ×10 speed adds +5: 500 → 33.5, 5K → 38.5, 50K → 43.5, 500K → 48.5, 5M → 53.5. Carrying a box multiplies it by (1 − carry slow). Existing players kept their speed number (so they got faster right away).
- Old saves: the trained `Speed` is turned into the points that give the same WalkSpeed (`DataService` migration). Saves from the 6-tier wheel list are moved to the tier with the same look (`Config.WheelTierFromOld` 1, 2, 3, 5, 7, 9; marked with `WheelTierVersion = 2`).
- The ring spins faster as you get faster (capped at speed 45). Other players see you running: each client plays the run animation on other runners from the wheel's `Running` + `RunnerUserId` attributes.
- Speed is shown on the "🐾 Speed 1,234" HUD chip (players never see WalkSpeed). **Nothing floats above the wheels** (owner decision, 2026-12-17). Instead, every second you run a cute pop-up ("🐾 +4 Speed!") appears at a random spot on screen: a pastel pill (pink, lavender, mint or gold) with cat ears and a sparkle, slightly tilted, that bounces in, floats up and fades (`Config.Wheel.Popup`).
- Pacing (economy rework 2026-12-19, owner: each zone a bit slower than the last, more zones coming, prices reasonable but challenging at the end). A simulation of a player who spends about half the day stealing and the rest on the wheel, buying the cheapest upgrade they can afford:
  - Zones reached: Sunny Desert 8 min, Snowy Peaks 23 min, Coral Lagoon 40 min, Crystal Garden 1 h 05, Cat Castle 1 h 40. Each zone takes longer than the one before; real players take longer.
  - Bed slots: the 8th at about 30 min, the 9th–11th during Crystal Garden, the 12th at about 2 h 30, 13th about 5 h, 14th about 8.5 h. The 15th (50T) is for later zones.
  - Wheels: about one per zone; the Golden Bell Wheel after about 11 h and the Royal Diamond Wheel after about 39 h on Cat Castle alone (meant for later zones).
  - Collars (owner's prices): the Golden Collar (×7) after about 6 h, the Rainbow Collar after about 20 h; the last three are for later zones.
  - A full Cat Castle bed earns about 500M Bells/s.
- Only the owner can run in their wheel; the server checks it is their own wheel, they are within 12 studs of it, and they are not carrying a box. Players running in their wheel are not teleported at night (they are already home).
- Upgraded with Bells in the shop (Cat Wheel tab). Buying repaints your wheel right away (`WheelKit.ApplyTier`, called by `WheelService.SetTier`; a free plot's wheel goes back to Wooden when its owner leaves):

| Tier | Name / look | Speed per second | Cost |
|---|---|---|---|
| 1 | Wooden Wheel | 2 | Free |
| 2 | Paw Print Wheel: pastel lavender with paw prints | 5 | 2K |
| 3 | Chrome Kitty Wheel: shiny chrome | 12 | 40K |
| 4 | Bubblegum Wheel: pink with a sky-blue tread and sparkles | 30 | 1.2M |
| 5 | Rainbow Wheel: a different hue on every segment | 75 | 30M |
| 6 | Seashell Wheel: aqua and coral, sandy tread, sea glow | 187 | 600M |
| 7 | Galaxy Wheel: dark galaxy colors, stars and a glow | 467 | 10B |
| 8 | Crystal Wheel: lavender glass with mint neon paws | 1,167 | 150B |
| 9 | Golden Bell Wheel: gold with a warm glow | 2,917 | 2T |
| 10 | Royal Diamond Wheel: icy glass, gold rims, royal purple tread, stars | 7,292 | 30T |

The shop's Cat Wheel tab lists the 10 wheels in a scrolling grid (3 per row) that opens on the row with your next wheel.

Wheel and slot prices were lowered on 2026-12-17 to fit the weight-based income, then raised in the balancing pass on 2026-12-18, and replaced on 2026-12-19 by the new economy above (owner request).

- Speed needed per zone (owner request 2026-12-19): 0, 900, 10K, 40K, 170K, 700K, shown on each zone's speed sign (the client fills the number in from `Config.Zones`, so it always matches).

### Pets and collars (2026-12-18)
- **Pet:** the 🐾 Pet button on a cat card in the Inventory makes that cat your pet (🏠 Home sends it back). It trots beside you at 0.3 scale, wearing its collar (`Config.Pet`). It keeps earning Bells; if it was in the bed it leaves the bed while out and goes back when sent home. Selling it ends the pet. One pet at a time. Saved as `data.Pet` (the cat's Id).
- **Collars:** shop tab **🎀 Collars**. Buy any collar you can afford (no order needed); bought collars are kept forever (`data.Collars`) and the newest is put on right away. Tap **Wear** on an owned collar to switch, or tap the one it's wearing to take it off (`data.Collar`).
- **Boost:** while your pet is out and wearing a collar, every second in the cat wheel gives the wheel's speed × the collar's multiplier (`PetService.GetMultiplier`; the "+Speed!" pop-up shows the boosted number). No pet = no boost.
- **At the wheel (2026-12-19, owner request):** while its owner runs in their wheel (player attribute `OnWheel`), the pet trots to a spot beside the wheel on the path side (`Config.Pet.WheelSide`, 10 studs from its centre), faces the wheel and sits (body tilted up, back legs tucked: `SitPitch`, `SitDrop`). It also sits down after standing still for `SitAfter` (4) s.

| # | Collar | Multiplier | Price (Bells) |
|---|---|---|---|
| 1 | 🎀 Ribbon Collar (pink bow) | ×1.5 | 100 |
| 2 | 🔔 Bell Collar (red, gold bell) | ×2 | 5K |
| 3 | 🌼 Daisy Collar (mint, daisy) | ×2.5 | 75K |
| 4 | 💜 Velvet Collar (purple, heart) | ×3 | 1.5M |
| 5 | 🦪 Pearl Collar (pearl beads) | ×3.5 | 30M |
| 6 | ⭐ Starry Collar (navy, glowing star) | ×4 | 750M |
| 7 | 💎 Crystal Collar (ice blue, gem, glow) | ×5 | 20B |
| 8 | 🏅 Golden Collar (gold, gold bell) | ×7 | 500B |
| 9 | 🌈 Rainbow Collar (rainbow band, heart) | ×10 | 12.5T |
| 10 | 🌌 Galaxy Collar (dark violet, star, glow) | ×14 | 300T |
| 11 | 💍 Diamond Collar (white metal, gem, glow) | ×20 | 5Qa |
| 12 | 👑 Royal Crown Collar (red, gold crown) | ×35 | 30Qa |

These are the owner's prices and stay exactly as set (owner decision 2026-12-19: shop prices are never rescaled; only player and mother cat speeds and the Bells cats earn are tuned to fit the shop). The rework briefly rescaled them, which was undone.

Code: `Config.Pet`, `Config.Collars`; server `PetService` (sets player attributes `PetCatId`, `PetType`, `PetZone`, `PetCollar`, `SpeedMultiplier`, `CollarsOwned`); remotes `Inventory:InvokeServer("SetPet", catId|nil)`, `Shop:InvokeServer("BuyCollar", id)` / `("WearCollar", id|nil)`; client `PetController` draws every player's pet; `Shared.CollarKit.Apply(model, id)` builds a collar fitted to the cat's neck. Since 2026-12-19 it fits the band from the parts' own shapes (ellipsoids and boxes), checked over the band's whole height, so it wraps visibly round the front, sides and back of the neck. With raycasts it sank inside the fur on a freshly spawned pet and only the charm showed.

**Wheel model** (built by the edit-time `ServerStorage.WheelKit`; `require(game.ServerStorage.WheelKit:Clone()).BuildAll()` rebuilds all six in place): `CatWheel` (attributes `Tier`, `Running`, `RunnerSpeed`, `Center`, `Radius`, `BasePos`; streaming Atomic) with `Spinner` (the ring, spun by clients around `Center`), `Base` (platform, rollers, `Step`s), invisible `Floor` (collider, `RunPoint` attachment = where the runner stands and which way they face), and invisible `RunZone`.

---

## 13. Owner decisions and open questions

### Decided (2026-12-17)
| Topic | Decision |
|---|---|
| Zone gates | Whole path open from the start. Remove all gates. Players may try farther zones, but those mother cats are too fast until they train. |
| Getting caught | Knockback + lose the box. Step 5 update: the player ragdolls for a moment, and the mother cat swipes the dropped box home with her paw. |
| Hatched cats | Match their zone; each rarity is a different kind of cat; all 60 zone/rarity cats are different. Idle animations in the bed (sitting, licking paws, etc.). Replaced by the cat chart row below. |
| Pillows | Removed. No pillows. Boxes go anywhere on the bed, cats roam freely. |
| Equipped cats | Only live inside the bed, never follow the player. Changed 2026-12-18: one chosen cat can follow the player as a pet (§12 Pets and collars). |
| Selling cats | Allowed, for half of what they earn. |
| Stealing from players | Never. |
| Robux / paid items | Not now. Owner will ask later. |
| Offline earnings | Yes. Changed 2026-12-18 (balancing pass): 25% of the normal rate for up to 8 hours away (was 100% for 48 hours, which paid more than every upgrade together in one night). |
| Plot pads | Remove `UpgradePad` and `LockBarrier`. |
| Treadmill | Outside the bed, facing it. It is the source of player speed and is upgraded with Bells into cooler-looking treadmills that give more speed. (Now a cat wheel, see the 2026-12-17 row below.) |

| Sell price | Half of what the cat earns in 10 minutes: `Bells/s × 600 × 0.5`. |
| Treadmill speed | Run to train: stand on your treadmill and run to slowly gain speed you keep forever. Better treadmills train faster. (Replaced by the auto-running cat wheel.) |
| CollectPad | None. Bells go straight into the balance; offline Bells come through the "Welcome back!" popup. |
| Night length (2026-12-17) | Night lasts 30 s and hatching runs ×20 at night (was 10 s and ×30). Changed again 2026-12-22: 60 s and ×10. |
| Box labels (2026-12-17) | Boxes show only their rarity name, not Bells/s. Replaced 2026-12-18: no labels above zone boxes or bed cats at all. |
| Opening cutscene (2026-12-18) | Opening a box zooms in slowly on it, it pops, and a card shows the cat's name, weight and Bells/s. Rarer boxes get a more dramatic show (glow, confetti, rings, light pillar, rarity banner, see §7). The player closes the card themselves; a first-time cat type says "New cat found!". |
| Carrying (2026-12-17) | The player's arms hold the box above their head. |
| Models (2026-12-17) | No floating pieces: every part of the cats, mother cats and decorations must touch the rest of its model. Follow-up: the owner still saw gaps in tails and paws. Cause: stretched Ball parts render as small spheres. All cats, mother cats and 2,169 map parts now use true ovals (Sphere meshes), and tails have round joints at each bend. Second follow-up: markings (the Meadow mother's tabby stripes, Calico patches) lie flush on the fur instead of sticking out; head accessories (flower, shell, starfish) stand upright on the outer edge of an ear, facing forward, instead of lying flat inside it. |
| Cat wheel (2026-12-17) | The treadmills become big cat exercise wheels (like a real cat wheel) that a player fits inside. Walk into your wheel and you run on your own (AFK allowed) until you hop off; you gain speed every second you run. Keep the 6 upgrade tiers as wheels. Getting fast enough for Cat Castle should take about 1 hour counting upgrades. Show speed on the HUD (later: nothing above the wheels; a "+Speed" pop-up at a random screen spot every second instead). Each zone has a sign with its recommended speed. |
| Box spawning (2026-12-17) | Boxes reset once a day: every morning each zone gets a fresh set of 10 boxes on random spots scattered over the whole zone. They stay until taken; no refills until the next morning. |
| Cat chart (2026-12-17) | The owner's chart sets 60 named cats with their zone, rarity and look, each with its own model (body, fur, ears, tail, eyes, markings, accessories, effects), more elaborate at higher rarities, in the current model style. Royal is a new rarity in Cat Castle only; Mythic and Cosmic are gone. Event boxes stay (one Shadow/Spirit/Angel cat per zone). Each cat gets a permanent random weight in its rarity's range: Bells/s = weight × 5, size = weight ÷ 2.5 with visual limits; Commons are smaller kittens. Boxes roll 70% lower / 30% higher rarity per zone; Crystal Garden is all Legendary (fancier gem cats 30%). Event weights 20–30 / 30–45 / 45–70 kg. Wheel and slot prices lowered. See §3, §4, §7. |
| Mother cats (2026-12-17, step 4) | No nests. Each mother cat wanders freely around her own zone and never leaves it, including during a chase. Stealing one of her boxes makes her chase the thief while the thief is inside her zone; leaving her zone ends the chase (she sulks at the edge). Coming back into her zone with her box starts the chase again. |

### Decided (2026-12-18, owner's fix list)
| Topic | Decision |
|---|---|
| Speed points | New custom speed system. Players earn **speed points** in their cat wheel: the starter wheel gives 1 point/s and each upgrade **doubles** it (1, 2, 4, 8, 16, 32 points/s). **Changed the same day** (owner: "the game feels slow", like Steal an Egg): 10 wheel tiers at about ×3 each (1 to 30K speed/s), zone needs ×10 each (0 to 5M), WalkSpeed = 20 + 5 × log10(1 + speed) (§4, §12). 0 points = the base WalkSpeed; an equation turns points into WalkSpeed (§12). Zone signs show the points needed. Mother cats are much faster, getting significantly faster zone by zone. This also covers "fix speed scaling". |
| Chase | Mother cats chase the thief all the way until the thief gets back to the StartArea (no longer stopping at their zone edge), then walk home. If she catches the thief **inside** her zone she swipes the box home as before; if she catches them **outside** her zone the box stays where the thief was hit. |
| Dropping boxes | Players can drop the box they carry. A dropped box (by choice, or left outside the zone after a catch) stays where it fell until someone picks it up or the next morning reset. Any player can grab it, and its mother chases them as usual. |
| Box size | Each box's cat weight is rolled when the box spawns. Heavier cats make bigger boxes, and carrying one slows the player: the heaviest possible box in a zone slows by 25%, the lightest barely at all. |
| Ready boxes | When a hatch timer ends the box waits in the bed marked "Ready!". The player opens it with an **Open** button in the inventory (from anywhere) or at the box itself. |
| Inventory | Right side of the screen, cute paw button. Equipped cats on top with **Equip Best**, hatching/ready boxes in their own row above them (2026-12-18), the rest of the owned cats below. |
| Boxes and slots (2026-12-18) | Boxes don't take a cat slot. Up to 5 boxes can hatch at a time (changed to 3 the same day, see below). An opened box's cat goes to the inventory, and the player chooses whether to put it in the bed. |
| Shop | The white fence wall at the front of the StartArea becomes one long cute pet-store front (like Petco) with a door and a round "SHOP" pad just outside it; stepping on the pad opens the shop UI. Tabs: cat bed (slots), cat wheel upgrades, and a "coming soon" gamepass section. A top-donators board and a top-Bells board stand on each side of the store. The donators board is a placeholder ("Coming soon") until donation products are added. |
| Zone walk-through | Players and mother cats walk through zone decorations (trees, rocks, crystals...). Invisible walls stop players and mother cats leaving the island at the side walls. |
| Castle | Cat Castle's side walls look like castle walls (2D versions of the castle), leaving the far end wall free for future zones. |
| Cat bed | Cats get excited (hop, look at the owner) when the owner steps into the bed, and sleep at night. Cats get paw-print pads on the bottom of their feet. |
| Speed wording (2026-12-18) | Players only ever see **speed**: the speed-points number *is* their speed. Never show Roblox's WalkSpeed or the words "speed points"/"pts" in the game. Examples: HUD "🐾 Speed 1,234", wheel pop-up "+1 Speed!", signs "🐾 Speed Needed 1,000+" / "Your speed: 950", shop "+2 speed/s". (In code and docs the stat is still `SpeedPoints`.) |

| Game length (2026-12-18) | About 5 hours for an efficient player to buy every slot and wheel (balancing pass, §15 step 10). Replaced 2026-12-19 by the new economy (§12). |
| New economy (2026-12-19) | Wheels give 2 speed/s, then ×2.5 per tier rounded down. Zones need 0 / 900 / 10K / 40K / 170K / 700K speed. Beds start with 7 slots; upgrades to 15 cost 1M, 75M, 500M, 1B, 50B, then 500B, 1T, 50T (the last three continued by Claude from the owner's "etc"). Cat income = weight × rarity multiplier × zone rate, so it grows with rarity and each zone. Wheel and collar prices rescaled so each zone takes a bit longer than the last and the last slots, wheels and collars stay goals for the zones to come (§3, §12). |
| Night (2026-12-18) | Players already in the StartArea when night starts keep their spot; only players out in the zones are sent to their bed. |
| Front carry, no drop (2026-12-18) | Boxes can't be dropped in the StartArea, and there the player holds the box in front of them instead of over their head. |
| Chase order (2026-12-18) | With several thieves from one zone, the mother cat chases the first to pick up a box until they reach the StartArea or are caught, then the next, and so on. |
| Rush back (2026-12-18) | Picking a dropped box back up after she walked home makes her race back at 200× her speed until she is close, then chase normally. Changed 2026-12-19: no teleporting; she sprints visibly and slows to her normal speed when close (§6). |
| Zone lengths (2026-12-18) | Each zone is longer the farther it is, scaled to its mother cat's speed (§1). |
| Wider spawn (2026-12-18) | The spawn area is wider for more room. The shop is not widened: cliff walls fill the space beside it. A round plaza sits in the middle of the path. |
| Walls and shop (2026-12-18) | Side walls are taller (44) with detailed themed tops instead of a row of balls; the pet store has a decorative second floor with windows to match. |
| Help (2026-12-18) | A round "?" button next to the music and sound toggles opens "How to Play": six steps and a card per box color (rarity) with the zones it's found in. |
| Far-zone signs (2026-12-18) | The chase runs to the StartArea at 100%, so the far zones need more speed than `RequiredPoints` to escape with an average box. Owner chose to **change the signs** (not slow the mother cats): Coral Lagoon 100K, Crystal Garden 1.5M, Cat Castle 25M (`Config.Zones[i].SignPoints`). Mother cat speeds are unchanged. |

| Box limit and waiting boxes (2026-12-18) | Up to **3** boxes hatch at a time. A box brought home while 3 are hatching goes into the inventory when it's placed at the bed, and the player hatches it from there later. Boxes that are hatching can't be taken off the bed. |
| Polish pass (2026-12-18) | Detailed themed decorations in every zone plus a centrepiece where the nests were (§1); shop awnings rebuilt so nothing floats (`PetStore.Awnings`), the shop path runs right up to the door, the logo's square ears replaced by pointed cat ears (`SecondFloor.LogoEars`); a Cat Index (§11); bed cats stretch and yawn when they wake, greet more subtly and don't all sit down afterwards; mother cats sleep at night; subtle per-cat effects instead of sparkles; a lullaby at night instead of crickets. |
| Polish pass 2 (2026-12-18) | Shop doormat raised 0.08 above the path (z-fighting). StartArea trees, bushes and flowers rebuilt with DecoKit (originals in `DecorationsBackup.StartAreaDecor`). Centrepieces upgraded: Coral Lagoon sandcastle has a moat, plank bridge, steps, an arched doorway you can see into, towers with windows and pointed roofs, wall crenels and a cat-faced keep; Sunny Desert has a lying sphinx (stretched forelegs, striped headdress, beaded collar) on a stepped plinth with a carved paw print and two obelisks; Crystal Garden's statue faces the path (-Z), stands opaque on a dais (see-through overlapping glass flickered) under a glowing crystal arch with stepping stones. `DecoKit.pedestal` trim now sits 0.05 above its column (it z-fought). Paws: the pink paw print on the sole is the only pink (see §7). Rebuild a centrepiece alone: destroy `Decorations/<Zone>/Centerpiece`, then `K.Centre[zone](K.model(folder, "Centerpiece"), centre)` and tag it `DecoKit`. |
| Polish pass 3 (2026-12-18) | Statue ears: every statue ear (crystal statue, sphinx, snow cats, sandcastle keep, castle cats) is a flat upright cat ear (`DecoKit.catEar`: a triangle with an inner ear, angled the same way on both sides) instead of a rotated pyramid. Cat Castle redesigned (§1 table): checker floor over the whole zone, old hedges, floor tiles, guardian cats, topiaries and fountains removed; the carpet was lifted above its trim (z-fighting). Bed paths: each plot gets a winding branch path from the main path that ends under the edge of its bed (`Path.BedPaths/<PlotN>`), replacing the stepping stones (backup `DecorationsBackup.StartAreaPath_2026-12-18`). Plaza paw: clean flat oval pad and toes; the darker rim was lowered under the path so the circle reads as part of the path. |
| Pets and collars (2026-12-18) | A player picks one cat to follow them as a pet; it **keeps earning** while out (its bed model is hidden). Collars are a new shop section: **any collar can be bought** if you have the Bells, you keep them all and **pick which one the pet wears**. The collar's multiplier applies to wheel speed **only while the pet is out** wearing it. 12 collars, see §12. |

### Decided (2026-12-19)
| Topic | Decision |
|---|---|
| Rarities | Mythic and Cosmic come back, **Royal is removed**. Order: Common, Uncommon, Rare, Epic, Legendary, Mythic, Cosmic, Secret, Eternal, Divine (§3). |
| Cats per zone | The owner's counts per zone (§7). Existing models are relabeled, not rebuilt; new models only for the new Secret and Eternal cats. Divine cats will come with later zones. |
| Box odds | "Rarer = rarer": each rarer tier in a zone is less likely (§4 table). |
| Secret / Eternal | They only come from their zones' normal boxes. When one spawns at the morning reset, the event alert still plays. Players keep every cat they already own (the old event cats are retired). |
| Getting caught | Steady screen (no shake, smooth camera) and a farther knockback; stronger mother cats hit farther (§6). |
| Pet at the wheel | While the player runs in the wheel, their pet sits beside it, out of the way (§12). |
| Tutorial | A first-time tutorial with arrows and UI teaches the game (§11). |
| Hatching panel | One button above the inventory button, only there while a box is hatching; pressing it slides the boxes out to its left. In its corner a red alert counts the boxes still hatching and a green one those ready to open; times stand only in the row (owner request 2026-12-25; §11). |
| Night countdown | Night speeds hatching up ×20 by running the same countdown 20× faster, not by dividing the shown time by 20 (§3). |
| Mother cat catch-up | No teleporting to a thief who picks up a loose box outside her zone: she sprints to catch up, then slows to her normal speed when close; no jumps on her way home either (§6). Each player sees a smoothed copy of her so she never stutters forward (2026-12-19). |
| Pet tail | The pet's tail no longer whips back and forth after running (the wag now uses an accumulated phase). |
| Spawn camera | On joining, the camera no longer starts inside the cat wheel (§11). |
| Shop prices | Everything in the shop stays exactly at the owner's prices. Only player and mother cat speeds and the Bells cats earn are scaled to fit them. Collars restored to the owner's prices; the new wheel prices (2K … 30T) were kept by the owner's choice (§12). |
| Rare box chat alerts | Secret, Eternal and Divine boxes are also announced in the chat, and players joining later (or when the server starts) get the alert for every such box still out (§4). |
| Snowmen | Every snowman in Snowy Peaks now looks like the cat snowman next to the Christmas tree (scarf, cat ears, stick arms). The old ones are in `ServerStorage.RetiredMap` (`SnowCat_Old`). |
| Rare box beams | The sky beam of Secret, Eternal and Divine boxes stands still where the box spawned; it no longer moves with the carried box. |
| Walking through boxes | Players, mother cats and pets walk through boxes lying in the zones. |
| Pets | A pet is the same size as the cat in the bed (kittens stay small), sits flush on the ground, and wears its collar properly fitted. |
| Shared clock | Day/night runs on one UTC clock, so every server is in the same phase at the same time. Secret, Eternal and Divine boxes are rolled from a seed of the day and zone (`Config.Boxes.DaySeedStride`), so every server gets the same ones. |
| Glowing cats | Much softer glow, still glowy. |
| Box opening | While your box opens, your other bed cats step out of sight; the new cat appears where the box was and flies into the inventory button. |
| Inventory paw | A cat paw swats the inventory open and drags it closed. |
| Index backgrounds | Each Index page has a backdrop that fits its zone. |
| Spawn hub and ferry dock (2026-12-19) | The StartArea is a bigger hub: the store moved back 70, with a plaza, fountain, benches and a garden. A cute ferry dock goes out through the left cliff wall; players press E on the boat to sail to the fishing island, and on the island's boat to sail home. No fishing pads (§1, §16). |
| Fishing island rebuild (2026-12-19) | A terraced island after the owner's reference, with the Cove Shop on stilts (rods and fish sold there), a railed dock, fences, trees in the middle, and a buoy ring nobody can swim past (§16). Any rod can be bought in any order. |
| Cat sizes (2026-12-19) | Size doesn't depend on rarity: all adults share one range, set by weight within the rarity and a per-breed factor (§7). |
| Bed growth (2026-12-19) | The cat bed gets 3% bigger with each slot upgrade (up to 1.24× at 15 slots), growing backwards so its front stays by the wheel (`Config.Slots.BedGrowth`, `PlotService.SizeBed`). |
| Inventory paw (2026-12-19) | The paw that swats the inventory in and out is a fluffy ginger tabby arm with a white sock, toe bumps, pink toe beans and a squish on the hit. |
| Fish in the Index (2026-12-19) | The Cat Index has a 🐟 Fish tab (§11). |
| Selling cats | The shop has a Sell tab: pick cats (multi-select or Select all), see the total, and confirm on an "Are you sure?" screen. |
| Tutorial | A step about collars was added; the last step uses the Oxford comma; the arrows are real arrow shapes. |
| Chase music | When a mother cat chases you, upbeat chase music plays (Flight of the Bumblebee, rbxassetid://1839900537, volume 0.25). The "!" above her head is smaller and has no circle. |
| More wheels | Wheel tiers 11–15 (Cotton Candy, Cherry Blossom, Snowflake, Aurora, Moonlight), ×15 price and ×2.5 speed per tier like the others; Moonlight costs 22.5 quintillion. |
| Fishing | A fishing island reached by sailboat (§16). |
| Game icon | `GameIcon.png` in the project folder (1024×1024): the Cat Meadow mother cat, roaring with a paw raised, chasing a scared bacon-hair player holding a cat box over their head. Made in a Studio playtest (the scene was not saved); the scared face, open mouth, sweat drops and dust puffs were added for the shot. |
| Hatch lock (2026-12-19, second fix list; since 2026-12-23 the show plays wherever you are, with a Skip button) | While your box opens the player is held in place (the root is anchored) until the reveal card is closed. The new cat pops out of the box the moment it opens; the card follows `Config.Hatch.CardDelay` (0.7 s) later. |
| Cat sell price (2026-12-19) | A cat sells for **5 minutes of its income** (`Config.Economy.SellSeconds` 600 × `SellFraction` 0.5). 2 minutes was tried and the owner chose to keep 5. |
| Fish Index (2026-12-19) | The Fish Index is its own book: two tabs on top of the Index window, "📖 Cat Index" and "🐟 Fish Index", instead of a Fish tab among the zones (§11). |
| Wheel shop (2026-12-19) | The Wheel page shows only your wheel and the next one with its buy button (no list of all 15). |
| Inventory paw (2026-12-19, again) | Cleaner and cuter: a smooth ginger arm with soft faint tabby marks, a white sock palm and pink toe beans; no toe bumps or tufts. |
| Spawn hub fixes (2026-12-19) | The fishing dock entrance is carved out of the left cliff: rock fills the wall above the opening and the gate fits inside it (no z-fighting). Its sign faces the hub. The empty dock sign and the dock's flower bed were removed; the dock railing now goes all the way round where the walkway meets the boat landing. Fountain benches face the fountain and every bench can be sat on. The fountain's cat statue faces the other way. |
| Bed step (2026-12-19) | When the cat bed has grown past its base size, a soft step (`BedStep`) in front of it lets players walk in (`PlotService.SizeBed`). |
| Running cats (2026-12-19) | Mother cats and pets gallop when they run fast (`Shared.Gait`): a trot when slow, blending into a gallop with a body rock and lift. |
| Frozen bed cats (2026-12-19) | Fixed cats stuck in their base pose: the client now waits for the bed to stream in before animating a cat, and follows the bed as it grows. |
| Fishing limits (2026-12-19) | 5 catches per hour (removed again on 2026-12-20). On the island walking speed is capped at 60M speed (`IslandSpeedCap`); nothing in the game mentions it (§16). |
| Island fixes (2026-12-19) | No picket fences or stepping stones. The welcome sign ("🐠 Purrfect Cove") is readable and placed by the dock path. The Cove Shop counters were rebuilt: no z-fighting, attached awnings with scallops, the rods in a bucket beside the Rods booth, no gold circle, smaller pads with paws pointing at the booths, fixed gable fish tail and upright cat ears. The pad labels bob smoothly. The sailboat's paw logo was redrawn. |
| Fishing pose (2026-12-19) | The rod is held low with its tip angled up; the left hand joins on the rod while waiting and cranks the reel while reeling; the cast twists and leans the body (`Config.Fishing.Pose`). |
| Third fix list (2026-12-19) | Orbiting accessories circle the cat's **head**. Accessories have more detail (flower leaves and petals, bow tails, earring studs and gems, collar buckles and bell clappers, crown rims, velvet and jewels, gem settings). A welcome message in pink appears in the chat when you join (`Config.Events.WelcomeChat`). Spawn dock: no z-fighting at the gate floor, the lanterns are posts in the railings, railings meet at a single post, and the gate has its arch and cat ears on the sea side too (pink insides facing out on both sides). The island pier's railings and pilings follow its slope. The sailboat's boom and sail sit higher, so the rider's head clears them. The grown bed's step is a round ledge tucked into the bed's base (`Config.Slots.BedStepReach`). On the island a one-slot rod hotbar (bottom middle; key 1, gamepad Y or tap) takes the rod out and puts it away. Mother cats bob and sway in a trot and rock and float in a gallop, galloping from a lower speed (`Config.MotherCat.Gait`). |
| Thumbnails | Six thumbnail screenshots of cute cat scenes are in the project's `Thumbnails` folder; the scenes themselves are kept in `ServerStorage.ThumbnailScenes` for retakes. Redone the same day at the owner's request with lively action poses (leaping, running, begging, waving, rolling over, pouncing), confetti, and 3D hearts, notes and sparkles; the first, calmer set is in `Thumbnails/Calm (first version)`. |

### Decided (2026-12-20)
| Topic | Decision |
|---|---|
| Fish boosts | While a cat has a fish boost running it can't eat another fish (owner: the system will change soon). |
| Robux items | Claude creates the 2x wheel speed Developer Product and the 450 Robux auto-wheel Game Pass through Open Cloud; their IDs live in Config. |
| 2x wheel speed | Permanent and saved; each purchase doubles wheel speed again and the next price doubles (4, 8, 16, … Robux). |
| Robux items made (2026-12-20) | Game Pass **Auto Wheel** (199 Robux since 2026-12-24, before 450, id 2129547356) and 12 Developer Products **2x Wheel Speed (Level 1–12)** at 4, 8, 16 … 8,192 Robux (ids in `Config.Robux.WheelBoostProducts`). They can't be deleted: never create them again; add levels only if ever needed. After level 12 the button says "Maxed!". `MonetizationService` grants them (`ProcessReceipt`, once per purchase id, saved as `data.WheelBoosts`/`data.Receipts`). |
| 2x Wheel Speed UI | While running in the wheel a "⚡ 2x Speed!" panel on the left shows the current multiplier and the next price (`WheelController`). The shop's ⭐ Passes tab also sells it. |
| Auto Wheel | With the pass, pressing **E** at their own cat wheel (a ProximityPrompt on the wheel's outer step, only for pass owners, hidden while they run in it) opens a "Wheel Cat" window listing the player's cats; tapping one puts it in their wheel (owner request 2026-12-20: it used to be in the shop's Passes tab, which now only says to press E at the wheel) (tap again to take it out; `data.AutoWheelCat`). While the player is in the game and not running the wheel themselves, the cat gallops in it (`AutoWheelController`) and earns 1/10 of what the player would earn there, wheel tier, collar and 2x levels included (`Config.Robux.AutoWheelShare`). |
| Income rescale | See §3: the lightest Meadow Common earns 1/s, Meadow's rarest about 1.8K/s, steeper gaps in farther zones. The Royal Diamond Wheel stays out of reach without heavy grinding. Shop prices unchanged. |
| Index rewards | 100 × the cat's Bells/s plus a speed award that grows a lot zone by zone (§3). |
| Leaderboard | The player list shows **Speed** next to Bells (`leaderstats`). |
| Rare boxes | Secret, Eternal and Divine box weights ×0.7. Boxes take a fifth less time to pick up. |
| Box opening | Only a player at their bed (in the cutscene) is held still; someone in the air first falls to the ground. The light beam of a rare box starts at the ground. The far Crystal Garden boxes hop again. A box that reached the spawn zone is safe at nightfall. Secret/Eternal/Divine banners wait until "Good morning!" has gone. |
| Mother cats (2026-12-20) | Each leg has a knee: upper leg on the hip, lower leg on a `Knee` motor with a round `KneeCap`, so the paw tucks up as it swings forward, more in a gallop (`MotherCatKit`, `Gait.Legs` Fold values, `Config.MotherCat.Gait.FoldTrot`/`FoldGallop`). The trot bob is smoother (sin² instead of a bounce). Re-pickup sprints are capped at `RushMaxSpeed` (130 studs/s) and the client copy only snaps when it is more than 0.8 s of running behind (`Smooth.SnapTime`), which removes the teleporting. |
| Cats (2026-12-20) | More varied looks: the Secrets are no longer all black (teal, amethyst, navy; Shadow Knight stays dark with glowing scars), near-white cats got colors, and more cats have markings. The inventory paw has bolder tapered tabby stripes and a fluffy cuff. Grown beds get a much bigger step. |
| Pets (2026-12-20) | Pets can be named (✏️ on the pet card; filtered by TextService, one rename a minute, `PetService.Rename`). A pet sits beside the bench when its owner sits. |
| Index panel | Clicking a found cat or fish slides out a side panel with a big animated model and its numbers (cats: income, weight range, zone, Index reward; fish: sell price, feed boost). |
| Map (2026-12-20) | The empty ground behind the pet store is filled with rock (`CliffKit`). The fishing dock gate's ears are straight and its frame stands out from the cliff (`HubKit.FrameOut`). Pyramid doorways are shorter. The sailboat's cat face is mirrored from the good side, the ship's wheel moved off the door, no z-fighting on the cabin, and the life ring sits higher (`BoatKit`). |
| Loading screen | A cute loading screen (`ReplicatedFirst.LoadingScreen`): pastel sky, drifting paws, a bouncing blinking cat face, the game's name (read from the place, without tags like [ALPHA]), a loading bar with a walking cat and rotating tips. A Skip button appears after 3 seconds (owner request 2026-12-24); it still waits for the save, the game's buttons and the character. |
| Game name | **Steal a Feline Friend!** everywhere in the game (owner decision 2026-12-27, before: Capture Feline Friends): the welcome chat message (`Config.WelcomeChat`), the Welcome! badge and the loading screen, which reads it from the place's name on Roblox. |
| UI fixes (2026-12-20, fifth list) | The hatching panel's icon is a box 📦, not an egg (cats hatch from boxes), also on the Hatch buttons. The 2x Speed panel beside the wheel has its proper size again. The feed panel steps aside while the inventory, Index, shop, help or wheel cat window is open. The Index detail panel no longer shows the cat's appearance text, and its outline isn't cut off at the top. |
| Cat redesign (in progress) | Owner's reference sheet: chibi cats with a big round head wider than the body, a short loaf body, thick stubby legs with toe creases, an upright smooth tail, big glossy eyes with two catchlights, an "ω" mouth and thin whiskers. Every cat keeps its colours, markings and accessories; eye, nose and whisker colours may change for liveliness; more variety between cats (breeds and wild cats). Built by `ServerStorage.CatKitV2` (CatKit and the old models are kept). The owner approves one prototype (Clover Kitten) before all cats are rebuilt. Since 2026-12-20 the cats are modelled in Blender (`Exports\CatModels.blend`, uploaded with Open Cloud) with a skeleton; `ServerStorage.CatImportKit.Prepare` fixes an imported cat up (templates in `ServerStorage.CatModelsV3`). They move with `Shared.CatMotion` (client, `Bone.Transform`; tunables `Config.CatMotion`): real gait order (walk lateral sequence, trot diagonal pairs, rotary gallop with spine bend), smooth blending between Idle/Move/Sit/Loaf/Sleep, a level head, a delayed tail wave, ear flicks, and ground contacts so a sitting or lying cat rests on the floor. Secret/Eternal/Divine cats get a fiercer, more powerful look (owner, 2026-12-20: blend the chibi reference with the winged Egyptian cat: sleeker, taller, gold jewellery, glowing paws). The body is a "posable toy" (separate solid pieces each weighted only to its own bones), so walking, sitting and head turns don't warp it (owner feedback 2026-12-20). The rigged Clover Kitten is live in `Assets.Cats.CatMeadow` (the part-built original is kept in `ServerStorage.CatModelsOld`); bed cats, the pet, the Auto Wheel cat, inventory cards, the Index preview and the reveal all use CatMotion for rigged cats and keep their old code for the others. `CatImportKit.AddAnchors` adds the invisible `Head` part and the `NeckAnchor` (the collar ring, measured on the fur into the attribute `CollarRadii`), both kept on their bones by CatMotion. Mother cats are not Blender cats yet; they get the fierce look too, a little cuter, at exactly their current size (owner, 2026-12-20; templates in `Assets.MotherCats` are about 9.3 x 16.2 x 24.8 studs, RootHeight 6.2). The fierce prototype is the Midnight King (Secret, Cat Castle: jet black, glowing violet eyes, silver spiked crown, starry midnight cape). |
| Midnight King v2 (2026-12-21) | The first cat in the owner's newer realistic-but-cute style (3D reference sheet): slim body on long legs, bright royal blue fur, lavender bib and tail tip, big yellow slit eyes with thick eyeliner (they must not look creepy), silver crown with pink gems, star cape with pearls, silver harness and anklets. Still Secret. **Anatomy tiers** (owner: cats between kittens and the rarest get a middle ground of features): Kitten = Common; Young = Uncommon/Rare; Adult = Epic/Legendary; Majestic = Mythic/Cosmic; Apex = Secret/Eternal/Divine, all on the same 29 bones; the tier-by-rarity split is Claude's proposal, not yet confirmed. Model asset 132318234234902 belongs to the account heavxnlylexi (owner's choice); the old cats' assets belong to AEK543. Built by `Exports/MidnightKingV2_Work/king.py`; the old model is `ServerStorage.CatModelsV3_Old.MidnightKing_V1`. Import notes: export without vertex colours (Roblox multiplies them into the texture), no neon on eyes or gems. Long-legged cats carry the attribute `Build = "Long"` (own Sit/Lie poses in `Config.CatMotion.Long`) and their own `Contacts`; pass `CollarAt` (0.55 for him) to `CatImportKit.Prepare`, and measure `CollarRadii` on the real mesh with `collar.py`, because Roblox's collision shape is too loose. |
| Real cat movement and blinking (2026-12-21) | Rigged cats run like real cats: `CatMotion._move` plans where each paw lands (`LANDS`, walk = lateral sequence, trot = diagonal pairs, gallop = rotary with a stretched and a gathered flight), keeps planted paws on the ground, and bends each leg to reach its paw. Faster cats take longer strides (`Config.CatMotion.Stride`), the back rounds and stretches, the head stays low and level, the tail streams behind. Wheel cats gallop at `AutoWheelCatPace` body lengths per second. Every cat blinks through `Shared.CatEyes` (`Config.CatEyes`): bed, pets, Auto Wheel, inventory, Index, reveal and mother cats, with the odd double blink and slow blink. Part-built cats keep their old legs (`Shared.Gait`) but blink too. |
| One movement system for every cat (2026-12-21) | All 82 part-built cats got a skeleton from `ServerStorage.CatRigKit` (`Apply(model)`: bones in Root, legs split into segments, a `Torso` that carries the body accessories, a `Rump` that swings with the hips; looks, names, weights and `RootHeight` unchanged). They now use `CatMotion` like the Blender cats, with their own numbers in `Config.CatMotion.Block`. Originals: `ServerStorage.CatModelsBlock_Old`. `CatKit.BuildAll` applies the skeleton itself, but it also replaces the Blender cats, so put those back afterwards. Pets are steered (`PetController.steer`, `Config.Pet`): they only move where they face, match their owner's pace, turn in curves, step aside when walked at, and rest near a standing owner; they teleport only beyond `TeleportDistance`. Far or out-of-view bed cats and pets are animated less often (`LodFar`). Collars find the neck by its bone. Checked: 95 cats on screen at 60 fps (2.8 ms), 0% sideways sliding, hatching keeps the weight. |
| Complete cat design overhaul (2026-12-21) | Owner's brief: every cat and all six Mother Cats get a stylised-realistic Blender model with real feline anatomy (species vary in legs, head, ears, fur, tail and build; Common = kittens, middle rarities in between, Secret and up = apex beasts). Names, rarities, weights, Bells and mechanics unchanged. Inventory and designs: `CatRedesign.md`. The owner's "Crystal Lion" is the look of **Void Geode Cat**, "Desert Mirage" of **Mirage Cat**. Built by `Exports/FelineWork` (`run.sh` → `pose.py` → `tag.py`, then upload; asset ids in `assets.txt`), imported with `CatImportKit.ImportFeline`. Eyes are wrapped round the face at their true shape (`Dresser.eyeframe`), never projected from the front: the owner rejected eyes that stretch over the cheek or onto the muzzle. Check them with `eyeview.py`. The part-built models are in `ServerStorage.BeforeFelineRedesign`. |
| Wheel start fix | Fast players were refused ("far") when stepping into their wheel because the server hadn't seen them arrive yet; the distance check allows WalkSpeed × 0.5 extra for the first 1.5 s (`Config.Wheel.StartLag`/`StartGrace`). |

### Decided (2026-12-22, animation overhaul)

The new realistic-cute cats stay; their animation was rebuilt around them (owner request).

- **Resting poses:** each cat carries its own solved poses in the model attribute `Rest` (from `ServerStorage.FelineRest`, imported by heavxnlylexi). `CatMotion.readRest` rewrites flipped angles (`untwist`) so limbs never twirl between poses. `Exports/ToonCats/rest.py` is a solver for the same format, for new or changed cats (`blender -b -P rest.py -- --sheet <Id>`).
- **Walking and running:** planted paws stay put, legs ease into full stretch (`SoftReach`), very slow cats take shorter steps. Checked on all 90 cats at three speeds.
- **Held poses** (`Stretch`, `Crouch`, new `Arch` hiss) tip the body until all four paws touch the ground (`MaxTip`).
- **Grooming:** every cat works out its own paw-to-mouth and over-the-ear pose (`CatMotion._groom`, `Config.CatMotion.Groom`).
- **Signs of life:** ears turn before the head, breathing through the chest, weight shifting from hip to hip, tail-tip flicks, blinking.
- **Angry Mother Cats:** `input.Rage` (head low, ears flat, lashing tail, growl tremble), an arched hiss when she notices a thief, angry lids and a snarl for the whole chase (`Config.MotherCat.AngryFace`), an eased paw swipe (`SwipeDown`).
- **Bed cats walk through each other** (owner request, same day): keeping them apart made them bump and look glitchy, so there is no separation. At night a walking cat lies down where it is.
- **Glow lights** on the cat models are at 18% of their old strength: the old values burned out the new fur.

### Decided (2026-12-22, owner's fix list)

- **Crystals and claws stay on:** the leg crystals of Onyx Shadow, Everprism, Icicle Spirit, Void Geode, Thorn Shadow and Celestite move with the fur they grow from.
- **Sitting:** cats lower their hind legs in small steps with the front paws planted, instead of folding all at once.
- **The sitting pose follows the owner's photo of a real cat** (2026-12-22, second request): rounded back sloping about 55°, front legs straight down under the shoulders, haunches folded at the sides with the hind feet flat just behind the front paws, tail lying on the ground, head level. Solved for all 84 cats and the six Mother Cats by `Exports/FelineWork/sit.py` (writes only the `Sit=` part of `Rest`; `rest.py` solves the other poses). The earlier poses are in `ServerStorage.FelineRestBeforePhotoSit`.
- **Mother Cats and pets stand up fully before they move**, so nobody slides while sitting.
- **Hidden cats come back at once** after a feeding or a box opening. The pet is hidden while its owner sails, and the boat's own cat is fixed to the boat.
- **Index and inventory:** cats load in the background after joining and are only shown once their fur is loaded (no gray cats). The Index keeps its pages; the big cat in it stands a while, then sits a while.
- **Less lag:** small decorations are hidden when far away and small pieces cast no shadow (`Config.DecorLod`). Triangles drawn: meadow 6.8M to 1.9M, bed 4.8M to 1.1M, hub 3.4M to 1.7M.

### Decided (2026-12-22, map redesign)

The whole map is being restyled after the owner's pictures: painted, chunky, toy-like models made in Blender, valley walls with depth, more detail and more life. **Purely cosmetic: no mechanic changes.** Zone sizes, Mother Cats, boxes, wheels and prices stay the same.

- **Order (owner decision):** spawn and Cat Meadow came first; the owner approved the look and the other five zones and the fishing island followed. **Still in the old look:** the docks' railings and pink lanterns, the ferries, and the small cat toys and corals on the island.
- **Owner choices:** Crystal Garden and Coral Lagoon keep an open sky with a strong mood; the cat statue sits on the fountain; models are uploaded to AEK543. UI comes later, with its own references.
- **Spawn:** a round bowl (ellipse around (0, 29.5), 240 x 227.5; made bigger on 2026-12-25 at the owner's request, before 172 x 190) instead of a long lawn. All paths meet in a round plaza at (0, 55). The Kitty Pet Store stands free, its doors stay closed. Plots: 1 (-90, -37), 2 (-130, 55), 3 (-90, 147), 4 (90, -37), 5 (130, 55), 6 (90, 147), each turned to the plaza, with 83 to 121 studs from the bed's middle to the wall behind it: room for larger houses, kept free of trees. Shop at z -140, fountain at z -100, dock gate at (-194, -107). This replaces the plot positions, path, plaza, shop wall and hub described in section 1.
- **Walls:** `Cliffs.SpawnRing`, `MeadowWalls` and `FarHills` are stepped cliffs with trees and waterfalls. `Barriers.SpawnRing` holds the players in.
- **Ambience:** `AmbienceController` (`Config.Ambience`) moves leaves, grass, flowers and the windmill, bends plants near the player, runs waterfalls, butterflies, birds and fireflies, and plays quiet fountain, waterfall and bird sounds. The effects button mutes them.
- **Decorations that loaded in pieces (benches by the shop):** the parts of one decoration were hidden separately. `DecorLodController` now hides and shows each decoration as a whole.
- **Measured in Studio, old map against new:** 53,567 against 32,777 objects in the map; triangles valley 1.51M / 1.48M, shop 0.86M / 0.74M, meadow 1.71M / 1.31M; draw calls 401 / 598, 309 / 340, 330 / 487. Same frame rate on the test computer (at the 60 fps cap). Draw calls went up: keep an eye on them in the next zones, and test on a phone.
- **Owner fixes after the first look:** cat houses are closed at the back; the meadow fences start 18 studs further in, away from the border; the store is much deeper (50 studs) with side windows and roof skylights; the night barrier is a painted sign with sleeping clouds, rope lights and a countdown, hidden by day.
- **Zones:** Sunny Desert (sandstone, ruins, pyramid), Snowy Peaks (pines, igloos, frozen arch), Coral Lagoon and Crystal Garden (open sky, strong colours), Cat Castle (checker floor, red carpet, fountain, throne, castle walls with towers; the end wall is plain modules with a far castle behind it, so later zones can still be added). Every zone sign and speed sign has the same painted frame.
- **Purrfect Cove:** painted ground over the terrain, new Cove Shop with one counter per side, palms, grove, lighthouse and boats. The ferry gate at the spawn is new too.
- **Tested in Studio (2026-12-22):** boxes land on open ground in all six zones, chase and catch in Cat Castle, walls, store, ferry both ways, casting a rod, the rod shop, the night barrier. About 60 fps everywhere on the test computer; heaviest views: Cat Castle from its far end 883 draw calls / 1.55M triangles, Cat Meadow 726 / 1.19M. Not tested on a phone.
- **Going back:** the old parts are in `ServerStorage.MapBefore_2026_12_22`; the second half's old parts are in its `SecondHalf` folder; the last version before the redesign is place version 247, and 253 has only spawn and Cat Meadow.

### Still open
Nothing right now.

---

### Decided (2026-12-22, gear, interface and sky)

Owner request: cat boxes, boat, signs, fishing rods, interface and loading screen in the style of the new map, a more dramatic light and a starry, colorful night, without lag. The two reference pictures were inspiration only. Looks only: no rule, price or number of the game changed.

- **Boxes, boats, rods, bed signs, docks, toys**: remodeled in Blender. Every box has the same build (corner posts, lid with cat ears, paw medal) and gets richer with its rarity: ribbon, bow, crown, halo, wings.
- **Interface**: pet-store look. Windows have a striped awning, painted cat ears and a faint paw pattern; buttons are puffy with a lip below. 64 painted 3D icons replace the emoji everywhere. On phones the day timer now sits at the top left, under the sound buttons. The feed panel is on the left (see the next section).
- **Loading screen**: the valley at night, twinkling stars, the mascot in its box, a cat walking along the bar.
- **Light**: a golden morning and evening, softer noon, and a night with a painted sky (nebula, constellations, paw-print moon), warm street lamps and shooting stars. All values in `Config.Lighting`.
- Checked in playtests: stealing, chase, carrying, placing, hatching, opening, ferry, casting and catching, day and night changes, phone size. 60 frames per second at the bed at night and on the island.

### Decided (2026-12-22, second look at gear, docks and wheels)

Owner request. Looks only: no rule, price or number of the game changed.

- **Boxes**: Common, Uncommon and Rare are the same cardboard box with different tape, stickers and details. Epic and Legendary are wrapped gifts. Mythic and Cosmic stay as they were. Secret (dark vault with a glowing cat eye), Eternal (rings and crystals) and Divine (wings, halo, cloud) are the dramatic ones.
- **Ferry**: the dock gate's posts reach its roof; the cat head on the bow has no pole through it. Cat bed decorations have no tail.
- **Crystal Garden**: floating crystals have no rock underneath and glow.
- **Cat Castle**: the towers on the side walls stand out from the wall.
- **Fish feeding panel**: opens on the left side of the screen (on phones held sideways right of the day timer, above the thumbstick; upright under the timer), never over Inventory or Index.
- **Docks, Cove Shop pads and rods, welcome sign, buoys, towel, reef and all 15 cat wheels**: remodeled in Blender.
- Checked in playtests: running and Auto Wheel, a tier change, ferry to the island, both shop pads, stealing and carrying, hatching and opening, phone size. 60 frames per second on the island and in Crystal Garden.

### Decided (2026-12-22, loading bar, leaderboards, fish and catches)

Looks only: odds, prices, bite times and catches are unchanged. Old parts and scripts: `ServerStorage.BeforeFish_2026_12_22d`.
- **Loading bar** shows real progress and never goes back: 40% the map arriving, 40% the spawn's models and pictures downloading (counted one by one), 10% the interface, 10% the player's save. The text says what it is doing, with the percent.
- **Leaderboards** list up to 100 players (`Config.Leaderboards.MaxRows`), with faces, medals for the first three, a scroll bar (mouse wheel, dragging the paw, or a finger) and your own place pinned at the bottom. New Blender frames: pink for Top Bells, purple for Top Donators (still "Coming soon!").
- **Pad signs** (Shop, Rods, Sell Fish) are cat-eared 3D signs that bob smoothly and turn to face you, instead of floating words.
- **Ferry**: new cat head with a proper smiling mouth. **Island ground**: crisp modelled sand, grass and flagstone path instead of a blurry texture.
- **Fish**: all 28 were remodelled in a low-poly, faceted style (owner's reference picture), each keeping its own design. The same models swim round the island.
- **Catch shows**: every rarity has its own (Common/Uncommon a quick hop, Rare a spinning leap, Epic slow motion, Legendary golden light and a loop over your head, Mythic a whirlpool, Cosmic a cat constellation and a comet, Secret darkness, eyes and a silhouette before the reveal, Eternal light rings and a slow rise). The "!" over the bobber has the rarity's color. From Epic up there is a Skip button (or E).

### Decided (2026-12-22, cartoon cats)
- **Style (owner approved the prototypes):** all 84 cats and the six Mother Cats become simple cartoon cats: big head, big readable ears and eyes, flat clean colours, fur told by shape and a few big tufts, no hair strands. The "Midnight King" picture is the style target, not its colours.
- **Rarity:** only Secret, Eternal, Divine and the Mother Cats have the fierce design (slanted slit eyes, fangs, longer body). Everything else looks friendly.
- **Kittens** are their own build: larger head, eyes and ears, short sturdy legs, small paws, round body. They also play differently: they pounce more often and hop sideways with an arched back (`Config.PenCats.KittenIdles`, `SideHop*`). Every cat stays low for a moment after a leap (`PounceLand`).
- **Hair lengths and breeds must stay varied (owner):** 1 hairless, 41 short, 26 medium (bib, elbows, trousers) and 22 long coats (ruff, belly fringe, brush tail).
- **In the game since 2026-12-22**, measured with all 84 cats on screen: drawn triangles 1.78M to 0.42M (-76%), draw calls 209 to 168 (-20%), objects per cat 225 to 60, visible parts per cat 5.4 to 3.2, fur textures 1024 to 512. On the test PC the frame time is the same for old and new (it is limited by animating 84 cats at once, not by drawing); a full bed of 15 runs at 60 fps. Not yet measured on a real phone.
- Pipeline: `Exports/ToonCats`. The old designs stay in `Exports/FelineWork`, the old models in `ServerStorage.BeforeToonCats_2026_12_22`.
- Also fixed: fishing rods and cat boxes had holes on their undersides (old meshes in `ServerStorage.BeforeRodFix_2026_12_22e` and `BeforeBoxFix_2026_12_22f`).

### Decided (2026-12-22, fins, fangs, collars, box openings and night)
- **Night (owner):** 60 s long, hatching ×10 (the same total per night as 30 s at ×20). At nightfall three messages show for 6 s: night time, "Boxes hatch 10× faster until morning!" and "2× fishing luck at the fishing island!" (on the island the fishing message comes from `FishingService`, so it shows only once).
- **Fins:** the Coral Lagoon cats that have fins (Starfish, Angelfish, Ocean Opal, Abyss, Abyss Shadow, Lantern Leviathan, Mermaid Angel) got real webbed fins with rays, on the back and the tail. **Fangs** are round teeth that start at the lip line, only on fierce cats and in the Mother Cats' snarl.
- **Collars:** 12 new Blender models in the game's painted style. Prices and multipliers unchanged.
- **Box openings:** every rarity has its own show, longer and more dramatic the rarer it is. Common: hops, paw prints. Uncommon: rocking, leaves. Rare: somersault, stars. Epic: ribbons, hearts. Legendary: heartbeat, gold beams, bells. Mythic: magic circles, whirlwind. Cosmic: planets, supernova, cat constellation. Secret: darkness, watching eyes, claw swipes, a silhouette first. Eternal: a clock, crystals, time stops. Divine: beam, halos, wings, feathers. From Epic up the world goes dark for the player who opens the box, also by day; from Legendary up a tap (or E / A) after the pop skips the rest.
- **Inventory and Index:** moving cats take turns (30 times a second at most, less on slow devices), cards are made a few at a time, and the bed's cats move less while a window covers them. Measured in Studio: the Index's longest frame went from about 100 ms to 24 ms. Not yet measured on a real phone.

### Decided (2026-12-22, island, harbour, ferry ride, Index rewards, pictures and video)

- **Fishing island.** Players and cats stand exactly on the ground (invisible `IslandFloor` wedges replaced the old terrain). No toys, plants or lanterns stand on the path, the path and docks no longer run into each other, the rock through the shop dock is gone, and the swimming fish keep away from the docks. Mouse toys and shells are closed at the back. The butterflies are the animated ones from the spawn.
- **Harbour.** The way to the ferry has full cliffs on both sides, so the plain backs of the zone walls can't be seen.
- **Ferry ride.** About 9 seconds: a big wave, a leap with fish jumping along, a splash, a stone cat arch, then arrival at Purrfect Cove. It works the same in both directions.
- **Night barrier.** Reaches from cliff to cliff with no gaps.
- **Selling.** Cats can no longer be sold from the inventory. The shop's Sell page stays.
- **Index rewards are claimed.** Finding a new cat puts its reward in the Index, where the player presses Claim! on the cat or Claim All. Rewards of cats found before this change were already paid.
- **Icon, thumbnails and video.** `GameIcon.png` and `Thumbnails/1` to `6` are new Blender scenes with the current models; the old ones are in `Thumbnails/Old (before 2026-12-22)`. `Previews/Preview_CaptureFelineFriends.mp4` (46 s, with and without music) is all real in-game footage, as Roblox requires for videos.

### Decided (2026-12-22, casting, touch controls and pictures)

- **Cat paws:** 41 cats and Mother Cats had fur stretched between their front paws when the legs parted. Their left and right legs are now separate.
- **Casting** (owner request: more realistic): wind up over the shoulder, the rod loads, a fast forward whip, the line released in an arc, then a follow-through. The whole body takes part, the rod really bends (also with a fish on the line) and the line hangs in a curve. A cast takes 1.4 s instead of 0.9 s (`Config.Fishing.CastAnimTime`, `CastAnim`).
- **Fishing on touch** (owner request, changed 2026-12-24): a round button beside the jump button casts and catches; the rod slot at the bottom middle takes the rod out or puts it away. Keyboard and gamepad are unchanged.
- **Ferry:** the cat on the bow is a figurehead bust (chest, collar, bell) on a round cap, so nothing goes through its head.
- **Thumbnails:** all six were rendered again with the newest models. Ferry: the kid stands on deck and the cat sits on the stern cushion. Castle: Midnight King sits on the throne's seat (the Timeless Empress's wings and tail don't fit in it).

### Decided (2026-12-22, ferry cove, ground blending, pets, kittens and sounds)
Saved as versions 298 to 300; replaced parts, models and scripts are in `ServerStorage.BeforeFixes_2026_12_22k`.
- **Ferry dock at the spawn:** the wall behind the dock is a planted cove (`CoveNorth`/`CoveSouth`/`CoveBank` in `Map.Cliffs.HarborWalls`). A green rock step (`CoveCorner`) joins it to the shop's cliff, whose end used to float there with a pine stuck in it (owner request). The ground around the dock is grass down to the water (`HarborWalls.CoveGrass`), and the dock is one width from the gate to the ferry, with railings up to the gate posts; the wide platform is gone (owner request).
- **Pet cats respect walls and water** (owner request): they walk round the walls that stop players instead of through them, follow their owner's footsteps when the way is blocked, hop off docks after a swimming owner, swim (state "Swim") and climb out again. If one is ever cut off, it reappears beside its owner.
- **Ground:** the painted ground of the spawn and all six zones blends across every seam; the white doorstep between the spawn and Cat Meadow is gone.
- **Day and night sounds** never overlap: the old song fades out, the jingle plays alone, the new song fades in.
- **Secret, Eternal and Divine alerts** have their own long magical chimes, and the music dips while they ring. When several are out, the rarest one's sound plays. The game has permission to use the three recordings; a Creator Store chime stands in if one ever fails to load.
- **Boxes** never land inside a decoration that would hide them.
- **Naming a pet:** own window with a preview, a letter counter, a color wheel, a brightness bar and eight picks. The tag above the cat is a cat-eared pill in the chosen color, without paw emojis.
- **Kittens** rest with soft, nearly straight hind legs beside the tummy (not folded in a Z like grown cats), and have no fur tufts behind their hind legs, which hung down like an extra foot.

### Decided (2026-12-22, full beds, mother cat rewards, Gold, feeding and the timing bar)
Saved as version 301; the scripts from before are in `ServerStorage.BeforeGold_2026_12_22l`. Details of the fishing changes are in §16.
- **Fishing island:** the beach slopes down to the sea floor all round (`FishingIsland.SandSlope`), so its cut-off edge can't be seen any more.
- **New cats equip themselves** while the bed has room. The first time it is full, a short guide shows the Inventory, Equip Best and Equip/Unequip (`data.BedFullDone`).
- **Reward for a finished zone in the Index:** that zone's mother cat, small enough for the bed but a bit bigger than other cats (`Config.MotherRewards`, `MotherRewardScale`). She earns 110% of the player's best other cat in Cat Meadow, then 120%, 130%, 140%, 150% and 160% in the later zones. Claimed on the zone's Index page; she can't be sold.
- **Fishing:** 5M Bells to unlock, first rod free, Gold, new hunger rules, the Beach mutation, a new feeding show, and the timing bar (after the owner's picture, but horizontal at the bottom).
- **Beach coats:** all 90 cats have a painted one (group-owned Models 99337089623541 and 85776395059627, texture ids in `Config.Mutations.Beach.Coats`). Since the game belongs to the group, new uploads go to the group, not to AEK543 (owner decision 2026-12-22).

### Decided (2026-12-23, seven-day gift and friend bonus)

- **Seven-day gift** behind a small gift button beside the "?" and the gear: day 1 Bells (10 minutes of what the bed earns, at least 1,000), day 2 a Rare box, day 3 speed (3 minutes in the player's own wheel; days 2 and 3 changed places 2026-12-28, owner request, for a better reason to come back), day 4 five free Hatch Now minutes, day 5 Bells (20 minutes, at least 5,000), day 6 an Epic box, day 7 the exclusive cat **Merry-Go-Meow**. Boxes come from the farthest zone the player has a cat of.
- Missing one day is forgiven, missing two in a row starts over. After day 7 a new week begins; the cat is given once, later seventh days give a Legendary box.
- **Merry-Go-Meow** (Cosmic) earns 75% of the player's best other cat, takes an ordinary bed place, can't be sold and isn't in the Index. White carousel cat with a turning carousel and seven lights on its back.
- **Friends:** +10% income per friend in the same server (not on offline pay). A small heart pill in the top right corner shows it and opens a card with an invite button.
- Not wanted by the owner: an always-visible next goal, daily tasks.

### Decided (2026-12-23, measuring the first minutes)
Owner said yes to the first idea of `Research_YouTube_2026-12-23.md`. Players notice nothing. Only players whose very first visit comes after this is published are measured (`FirstStepsService`, `Config.FirstSteps`).
- **Onboarding funnel** (Creator Hub, Analytics, Funnels): Joined, Reached Cat Meadow, Stole First Box, Brought Box Home, Opened First Cat, Ran in Cat Wheel, First Shop Purchase, Stole in Later Zone. A step counts once all steps before it are done.
- **`FirstStepMinutes`** (Custom events): minutes of play until each step, in whatever order it happens.
- **`FirstVisitEnd`** (Custom events): minutes played when the first visit ended, with the furthest step, whether the tutorial was finished or skipped, and how often a Mother Cat had caught the player.
- (2026-12-29) Roblox lost nearly all of these two custom events, so both are also sent as funnels with one step under the same names, with the minutes in groups (`Config.FirstSteps.MinuteGroups`), and the numbers stay in the save (`data.FirstSteps.At` and `.End`).

### Decided (2026-12-23, shows in their own worlds)
Saved as version 329. Owner request: box openings and fish catches much more dramatic, inspired by the top simulators, Divine the biggest; no other animation changed. Research behind it, and ideas for the rest of the game: `Research_YouTube_2026-12-23.md` (nothing else from it is built; those are owner decisions).
- **From Legendary on** the show leaves the map halfway: the old build-up, a cut to black (no words anywhere in the shows: owner decision 2026-12-23), the rarity's own world, white, the cat or fish as a giant, then home for the old ending and the card.
- **Worlds:** Legendary a hall of gold with bells and coins; Mythic a giant lotus between magic circles; Cosmic deep space and a supernova; Secret chains, two giant eyes and a shape you can't make out; Eternal a clock that strikes, breaks and runs backwards; Divine a night sky that shatters, with heaven, a gate, wings and rainbow behind it.
- **Common to Epic** stay at home and only got stronger bursts.
- **Fish** also got bigger struggles and leaps in the water: light, whirlpools, waterspouts, rune rings and a sun behind the Divine leap.
- The Skip button works at any moment of a box opening, and during a catch after 2.5 seconds. Players with "reduced motion" get no shaking and softer flashes. Skipping is calm: the camera reaches the box in a quarter of a second, then the box pops without shaking the screen (owner request 2026-12-24).

### Decided (2026-12-23, settings, zone popup, bats, rarer boxes)
Saved as version 327.
- **Speed:** everyone runs 1.5 times as fast for the same speed number, Mother Cats as well, so walking to later zones takes less time. Recommended speeds stay.
- **Rare boxes:** over all zones together a Secret box comes about every 30 minutes, an Eternal about every 3 hours, a Divine about every 24 hours. These are averages; the gaps are random (owner decision).
- **Leaderboard:** a new list that counts Bells after the income change; it fills again as players join.
- **Settings:** a gear beside the "?" opens Hide others' cats, Mute music and Mute sound effects.
- **Zone popup:** the zone and speed signs are gone. Entering a zone shows its name and recommended speed for 3 seconds.
- **Bat:** every player has one. A hit out in the zones knocks another player down (not as far as a Mother Cat does) and their box drops beside them; whoever picks it up first gets it (owner decision). Safe: start area, islands, ferries, night. After a hit a player can't be hit for 3.5 seconds.
- **Bat looks:** the Beach Bat for a complete Fish Index of Purrfect Cove, the Toucan Bat for Toucan Tropics; equipped and unequipped in the Index.
- **Fishing:** Purrfect Cove has a Divine fish, the Divine Pearlfin (as rare as the Tropics' one). The line stays on the rod's tip and the rod is stiffer.
- **Smaller changes:** income in the Sell tab, a "Feed your cats" button that drops the fish list down, black bars to the screen's edge on phones, Mother Cats keep their speed along walls, a dropped box lands on the ground, and the dock and the wall beside it can't be walked through.

### Decided (2026-12-23, slower progression)
Replaces the incomes in §3 and in "five new zones". Only cat incomes changed; prices, speeds and box odds are the same.
- Floor / Step: Coral Lagoon 150 / 7.5, Crystal Garden 400 / 6.5, Cat Castle 1K / 6.2, Jungle 1.4K / 6.4, Cavern 2.1K / 6.6, Volcanic 3.4K / 6.8, Sky 7K / 7.1, Galaxy 18K / 7.4, Nekyo 60K / 7.8. Every rarity above Cosmic is worth twice the one below it (`TopStep` 2; before it was the full step, so one Eternal beat a whole bed).
- Modelled for a very strong player (`income_time.py`): first quadrillion after about 14 h (was 2 h), wheel 11 at 14 h, 12 at 25 h, 13 at 53 h, 14 at 240 h, 15 at about 2,100 h (was 3.4 h); the Royal Crown Collar at 33 h (was 2.4 h).

- Saved Bells are lowered once, on the next join, by the same share the player's best cats lost (owner decision); players with only early-zone cats lose nothing. Wheels, collars and slots already bought stay.

### Decided (2026-12-23, one Mother Cat, new player gift)
- Only one Mother Cat can be equipped at a time; equipping another one swaps them.
- Players who join for the first time get 10,000 Bells to start with. It was to end on December 31, 2026; the owner extended it (2026-12-28) and it has no end date now.

### Decided (2026-12-23, two-handed cast, hatching purchases, richer first zones)
- Casting holds the rod with both hands the whole time, like a surf caster: right hand at the reel, left at the butt; the body turns back, the rod loads, the right hand pushes while the left pulls, then a long follow-through.
- Badges (2026-12-25): Welcome! (join), First Friend (first cat hatched), Gone Fishing (first fish), Mama's Favorite (first Mother Cat), Legendary Luck (a Legendary cat or rarer). Since 2026-12-28 also Box Burglar (50 boxes stolen), Master Angler (100 fish caught), Cat Collector (50 different cats), Home Sweet Home (a house) and Top Secret (a Secret cat or rarer).
- Passes asked for on 2026-12-25: +1 Hatching Slot (49 Robux) and another +1 (99 Robux), so 3, 4 or 5 boxes hatch at a time; 2x Bells (499) and 2x Gold (299; both prices picked by Claude, confirmed by the owner). The Passes tab has the sections Currency, Hatching and Speed.
- 2x Hatching Speed is a game pass (399 Robux, price picked by Claude, the owner can change it).
- Hatch Now: any hatching box can be opened at once for 1 Robux per started minute left (15 s = 1, 1:15 = 2); above an hour, 60 Robux per started hour (8 h = 480). The odds are shown before buying.
- The first five zones each got their own landmarks (Cat Castle only a carriage and knights): meadow village fair, desert sphinx and bazaar, ice palace and ski lift, wreck and sunken temple, greenhouse and wizard's tower.
- The tutorial window has a tab about the fishing islands: how to start, how to progress, and the mutations.

### Decided (2026-12-23, Toucan Tropics rod prices)

- The six rods of Toucan Tropics are much cheaper (owner request), so progress is as smooth as on the first island: about 23 minutes of steady fishing for all six, a new rod about every 4 minutes. It was 47 minutes for the first and about 18 hours for all. What fish are worth did not change.

### Decided (2026-12-23, Toucan Tropics in 40 minutes, flowing waterfall)

- Finishing Toucan Tropics (all six rods) takes about 40 minutes of steady fishing (owner request; the 23 minutes above were too easy): 1M, 4M, 13M, 45M, 140M, 400M Gold. What fish are worth did not change.
- The cat's-head waterfall and the small falls on the islets really flow: streaks running down, splashes at the foot, rings on the pool. The pool lies above the grass now, which covered part of it.

### Decided (2026-12-23, plush cat beds)

- The six cat beds are redesigned in the game's style (owner request): a fat padded rim with cream piping and buttons, two cat ears, two big front paws at the entrance and a round cushion with a paw print, in pink, lilac, mint, peach, sky and butter. Size, growth, slots and the cats' area did not change. The step in front of a grown bed is a little paw mat.
- The feeding camera rises over the rim and the paws, so the cat is always visible.

### Decided (2026-12-23, Neon Nekyo, 20-minute first island, second preview cut)

- **No fish in the air** in the last zone: the swimming koi and the fish streamers on poles are gone (the koi pond stays). The zone is called **Neon Nekyo** (neko + Tokyo) and its Mother Cat **Nekyo Mama**; the ids stay `Tokyo`.
- **The first fishing island takes about 20 minutes** of steady fishing before the player can afford Toucan Tropics. Only the prices changed (rods 2 to 7 and the unlock, §16), not what fish are worth.
- **Preview video:** a mix of the whole game instead of mostly the newest zones, the ferry and fishing early on, and a box opening never shows the cat inside.

### Decided (2026-12-23, Toucan Tropics shop and paths)

- No decorations on the paths of Toucan Tropics: lamps, the totem, trees and plants stand beside them on the grass. The entrance arch still spans the path.
- The shop's three signs sit on its painted boards (they floated in front of it), the rods and fish lie on the counters, and the thatched roof and leaf awnings were repaired.

### Decided (2026-12-23, preview video and leaderboard)

- The Top Bells board moved from the left of the shop to the right, next to the group reward board: it stood in the way of the path to the ferry.
- New preview video without the cats lined up. It shows the new zones, with the most time for box openings and fishing, and also stealing, the cat bed, the wheel, the group crate, the ferry and feeding. Everything in it is filmed in the game at 60 frames a second.

### Decided (2026-12-24, second fix list)

- **Mother cats** speed up when a thief is far ahead and slow down again close behind, so a box near a zone's border is no easy escape.
- **Group crate:** always from the farthest zone a player took a box from. Epic crate: 80% Epic, 20% Legendary. In zones without Epics a Legendary crate: 80% Legendary, 20% Mythic. The reel shows every cat of the zone, but only stops on those rarities. The 7 Day Gift window mentions this reward, and its button shows a "!" when a gift can be claimed.
- **Auto Wheel** costs 199 Robux (was 450).
- **Ferry:** a wave rises ahead of the boat and the boat leaps over it (changed again 2026-12-24, see "The ride").
- **Nekyo Mama** wears gold bracelets, no sleeves. The fountain cats in the castle look at the carpet. Icicles hang from the cliffs of Snowy Peaks.

### Decided (2026-12-23, Neon Tokyo, Toucan Tropics, group crate, giant cats, livelier early zones)
Saved as version 313; everything replaced is in `ServerStorage.BeforeTokyo_2026_12_23t`.
- **Neon Nekyo** (called Neon Tokyo until later that day; `Zones.Tokyo`, z 4640 to 5120, through the Galaxy's portal): always dark, neon houses as walls, lanterns on strings and floating free, a giant lucky cat, food stalls, a shrine, a pagoda, a koi pond, a night train. Sign 7B. All signs are invented cat words, no real brands.
- **15 cats:** Lucky Fortune, Matcha Latte (Legendary); Squishy Mochi, Midnight Ramen, Paper Lantern, Koi Fish (Mythic); Neon City, Anime Star, Festival Oni, River Kappa (Cosmic); Ghostfire Nekomata, Storm Dragon (Secret); Eternal Kitsune, Eternal Sakura Dragon (Eternal); Divine Thunder Raiju (Divine: a golden thunder beast of our own, not a copy of Pikachu). **Nekyo Mama** wears a kimono with an obi.
- **Older zones** each got their own light (`Config.Lighting.Zones`), things in the air (`Config.ZoneAir`), sounds, wildlife (`Config.Flyers`) and sky show (`Config.SkyShows`: northern lights over the snow, a rainbow behind the crystals, fireworks over the castle).
- **Group reward:** the board right of the shop asks players to join Claws Out Studios and like the game; "Claim reward" gives one Epic Group Crate, then the board says "Claimed". The server checks the group. **No Roblox game can check a like**, so that part is only asked for. The reel shows every Cat Meadow and Sunny Desert cat; only these can come out: Meadow Epic 70%, Meadow Legendary 10%, Desert Epic 18%, Desert Legendary 2% (`Config.GroupReward`).
- **Opening boxes:** the show plays wherever the player is, and every show has a Skip button.
- **Sizes:** Secret/Eternal/Divine cats are 12/16/20% taller. 12% of boxes are bigger than normal, the bigger the rarer, never more than 2x the base size. A giant cat weighs up to 1.75x its rarity's maximum and earns that much more (`Config.CatSize.Big*`, `MaxTimes`).
- **39 cats** (mostly Legendary and up) got more details.
- **Fixes:** cavern webs and spider threads reach the ceiling, the drill is complete from behind, Cat Castle's plants stand in pots, the jungle roof no longer vanishes when the camera looks up, night music without singing.
- **Toucan Tropics,** the second fishing island: see §16. **Mutations stack (owner request 2026-12-24):** a cat can have both island mutations, and also be Gold, Diamond or Rainbow (only one of those three, only at hatch). Their numbers **add up** (owner decision 2026-12-24): Gold x1.5 + Beach x1.5 = x3, at most x6.5 (Rainbow, Beach and Toucan). A Mother Cat's own mutations add to those of the best cat she copies. With two or more, the ✨ button on its inventory card lets the owner choose which one it shows.

### Decided (2026-12-23, gold, diamond and rainbow cats)
- Any hatching cat can be special, the same chance for every rarity: **Gold 2% (x1.5 Bells), Diamond 1% (x2), Rainbow 0.5% (x3)**. Income = base x size x colour.
- Only the fur changes: gold and diamond look like polished cut gems, rainbow fur slowly fades through all colours. Eyes, nose, ears and accessories keep their colours.
- A gold, diamond or rainbow cat can also get the island mutations (they stack since 2026-12-24, see Toucan Tropics above).
- The opening card, the inventory and "How to Play" (with the odds) show them. The Index reward stays that of the normal cat.
- **Mother Cats are unlocked in the order of the zones:** the next one can be claimed only after the one before. Mother Cats already claimed stay.

### Decided (2026-12-23, richer Mother Cats)
- **Jungle Mama** is a jaguar queen: rosettes, a leaf garland with flowers and a jade pendant, a gold crown with flowers and parrot feathers, a flowering vine on her back, gold anklets, a feathered tail.
- **Volcano Mama** has plates of cooled lava over glowing cracks on her back and shoulders, obsidian horns with glowing rings, a basalt collar, a burning tail.
- **Cloud Mama** has no halo any more. Rainbow in the Everprism Cat's pastel colours: wings, tail, paws, a small rainbow between two clouds on her brow, a cloud collar with rainbow drops.
- **The cats in the flying saucers** are real cats now (the Little Martian Cat), in an open cockpit with seat and dashboard; the landed saucer's pilot waves.
- **Box fix:** a box lost near a zone's side walls stayed on the ground, because her zone ended 11 studs before the walls. Caught anywhere in her zone, she now swipes the box back to its spot; right on the border it counts as her zone too. She also reaches thieves right beside the walls.

### Decided (2026-12-23, every new zone its own world)
Saved as version 308; everything replaced is in `ServerStorage.BeforeDiversity_2026_12_23q`. Where it differs from the notes below, this counts.

- **Jungle:** rainforest giants on big buttress stumps, a leaf roof that nearly closes the sky (it opens for the camera when that is above it), light shafts, and little red, blue and green parrots flying about. Ponds instead of the stream.
- **Cavern:** no crystals (those belong to Crystal Garden). An old mine: rails, gold-ore carts, lift, drill, timber frames, tunnels; rock roof with dripstones and columns, cave mushrooms, fossils, bats, spiders and webs, snails. Cavern Mama is a bat-like cat, not a crystal one.
- **Volcano:** burnt, bare trees with glowing cracks, no leaves at all; stumps, logs, basalt, lava pools, spouts, far volcanoes.
- **Cloud Kingdom:** no trees on the ground, only on the floating islands. Clouds with shapes instead: cats, swirls, towers, fish, hearts, rain, storms; sky whales and kites.
- **Galaxy:** grey moon ground, not violet crystals: craters, alien plants, a moon base, flying and landed UFOs, comets, a black hole, spiral galaxies.
- **No cat bone decoration** any more. No bridges and no streams in the new zones.
- **Borders:** things of one zone grow into the next (plants into the castle and the cave, rock into the clouds, clouds over the volcano), and the first and last cliffs belong to the neighbour.
- **28 cats and Cavern Mama redesigned**; ids, rarities and numbers unchanged. Cavern: Cave Salamander, Miner, Burrow Mole, Snailshell, Cave Bear, Moonmoth, Cave Axolotl, Midnight Weaver, Hollow Golem, Eternal Motherlode, Eternal Mycelium King, First Painted Cat. Galaxy: Little Martian, Astronaut, Ringed Planet, Moon Rover, Black Hole, Star Kraken, The Visitor. Jungle: Rainbow Macaw, Poison Dart, Chameleon, Primal Creator Jaguar. Volcano: Hot Spring, Magma Tortoise, Worldbreaker Dragon. Sky: Rainbow Cloud, Thunder Monarch. Obsidian Lynx is now called Soot Lynx.
- **Tested in Studio:** 60 fps in the cavern and the jungle on this computer, boxes never inside decorations, sitting and lying cats, Beach coats. Not tested on a real phone.

### Decided (2026-12-23, more variety in the new zones)

- **Castle to jungle:** no wall and no gateway between them. Instead there are more rows of castle walls, towers and keeps behind the castle's side walls.
- **No talking to Mother Cats** (removed, with their aura and their own shows). The new ones behave exactly like the first six.
- **Zone names:** Tangled Jungle, Glowshroom Cavern (was Glimmer Cavern until 2026-12-24), Ember Volcano, Cloud Kingdom, Stardust Galaxy (ids stay Jungle, Cavern, Volcanic, Sky, Galaxy). **Mother names:** Jungle, Cavern, Volcano, Cloud and Galaxy Mama. These replace the names in the notes below.
- **Not everything is a lion:** lions are fine, but only a few and where they make sense (one per zone: Vinemane, Crystal Mane, Solar Inferno, Solar Eclipse, Spiral Galaxy). 26 other cats got another breed, and 7 of them a new name: Eternal Worldtree Margay, Abyssal Nebula Rex, Cinder Shorthair, Volcanic Bobcat, Eternal Phoenix Cat, Stormcloud Manul, Comet Cheetah. The Mother Cats are a jaguar, a lynx, a tiger, a winged Persian and an Oriental shorthair.
- **Zones must differ from each other:** not a stream with a bridge everywhere. Only the jungle has a stream and the volcano a lava river. Own set pieces: treehouses and totems; mine lift, rails and cart; stone tiki cats and hot springs; windmills and cat balloons; rocket and observatories. The caves are real hollows now.

### Decided (2026-12-23, five new zones)
From the owner's PDF "Advanced Zone Expansion". Saved as version 306; changed parts and scripts are in `ServerStorage.BeforeNewZones_2026_12_22o`.
- **Zones** after Cat Castle, each 480 long: Jungle 2240–2720, Cavern 2720–3200, Volcanic 3200–3680, Sky 3680–4160, Galaxy 4160–4640. Same painted toy style, each with its own light, air and sound. Speed signs show 2.5M, 18M, 150M, 700M and 2.5B.
- **73 cats**, counts exactly as in the PDF: Jungle 14 (2 Epic, 3 Legendary, 3 Mythic, 2 Cosmic, 2 Secret, 2 Eternal), Cavern 14 (4 Legendary, 3 Mythic, 3 Cosmic, 1 Secret, 2 Eternal, 1 Divine), Volcanic 15 (3, 4, 3, 2, 2, 1), Sky 15 and Galaxy 15 (2, 4, 4, 2, 2, 1). These are the first Divine cats. Every new cat has a Beach coat.
- **Income** Floor / Step (`Config.Income.Zones`): Jungle 14K / 8.7, Cavern 190K / 8.9, Volcanic 2.5M / 9.1, Sky 35M / 9.3, Galaxy 480M / 9.5. Index speed floors: 35K, 240K, 1M, 3.4M, 10M. Shop prices unchanged. These numbers and the box odds were chosen by Claude (the PDF gives only the speeds).
- **Mother cats** Gaia, Crystalia, Ignis, Celestia, Universa: each has an aura, a favourite landmark, her own show now and then, and "E" to talk (`Config.MotherTalk`: three lines the first time, shorter ones after). They still chase thieves all the way home. As Index rewards they earn 170% (Gaia) up to 210% (Universa) of the best other cat.
- **Rare box alerts** of the same rarity share one card ("3 ETERNAL BOXES!").
- **Tested in Studio:** 10 boxes with the right cats in every zone, 20,000 rolls matching the odds, all 73 cats sitting and walking, a Divine box opening, pet, cat wheel, Index, Beach coats (a third of them), talking with E, a chase from the Galaxy to the start (about 65 s), phone layout. Galaxy: 60 fps on this computer. Not tested on a real phone.

### Decided (2026-12-24, third fix list)
- **Rare box alerts** come only after the loading screen has gone and the "Welcome back!" card is closed.
- **Pop-ups are subtle and clean:** small white cards with a thin coloured line and a soft fade, in one column under the Bells, so they never cover each other. No header, glow or shimmer. This replaces the alert list look in §4.
- **Menus:** a plain coloured header with small cat ears instead of the striped awning; the open tab in full colour, the others pale; green buttons can be bought, grey ones can't. The Index has its zones in a list on the left. Bells and Speed are a matching pair at the top.
- **Decorations match the game's style:** simple and chunky, not finely detailed.
- **Coral Lagoon's centre piece stays the clam fountain with the cat.** The cat with the trident stands in the ruins on the left. No golden cat head on the wreck.
- **Snowy Peaks:** no trees inside the ski lift, no ice crystals on tree tips.

### Decided (2026-12-24, rod, top bar, lily pads)
- **The rod's end never goes into the body**, whether holding, casting or winding.
- **Bells and speed stand at the very top of the screen**, level with Roblox's own buttons; notices follow right under them.
- **A won fish stays won:** after the timing bar is won, the rod can't be put away until the catch is over.
- **Toucan Tropics' lily pads** float above the waves; no water shows inside them.

### Decided (2026-12-24, cavern Secret, chase, phones)

- **Glowworm Grotto Cat**: a second Secret cat in the Glowshroom Cavern (15 cats there now), violet with dripstone horns, glowing glowworm threads and a ridge of little stalagmites. It shares the Secret boxes there half and half with the Hollow Golem Cat.
- **Mother cats sprint only when a box is picked up**: if the thief is more than 50 studs away at that moment, or picks up a loose box outside her zone. Once she has been close she stays at her normal speed, however far the thief gets.
- **Phones**: the game is sideways only; notices stand right under Bells and speed.

### Decided (2026-12-24, cat wheels for Robux)
- **Passes tab: buy the next cat wheel with Robux.** Owner's pattern: a wheel worth 120M Bells costs 89 Robux, one worth 3B costs 149. From that: 15, 25, 39, 69, 119, 179, 279, 419, 649, 999, 1549, 2399, 3699 and 5699 Robux for wheels 2 to 15.

### Decided (2026-12-28, bundles of Bells, Gold and speed)
- Six bundles each (Handful, Pouch, Basket, Chest, Cart, Mountain) in the Passes tab: Bells 39 to 1,499 Robux, Gold 29 to 699, speed 49 to 1,499 (prices picked by Claude after Steal an Egg and similar games). They grow with the player, but gently (owner decision, after trying a stronger growth and fixed amounts). Bells: 2, 5, 15, 35, 60 and 240 minutes of what the cats earn; buying the next wheels directly always costs less Robux than Bells for them. Gold: 0.3 to 15 times the next rod or island. Speed: 10 minutes to 12 hours in the own wheel. Each has a minimum for new players.
- Whoever tries to buy something with too few Bells or too little Gold is offered the smallest bundle that is enough; for a wheel, that wheel itself for Robux (owner request 2026-12-28). Speed is only sold in the shop.

### Decided (2026-12-27, owner's big list)

- House: sounds must sound real; the bath fills before and drains after; nobody can move at all during a show; player bath and shower; a "Lights off" choice, and Night is really dim; more TV channels; the fountain gives milk; furniture can be coloured; counters are separate pieces that join.
- Snacks: held in the hand, eaten only on a tap or click, three bites until it is gone. Tapping a thing shows its button, also between two others. Holding a cat never changes the buttons of things that have nothing to do with cats.
- New players: the first box hatches in 10 seconds. Tutorials are pictures with few words and lead to the wheel, the pet and the collar.
- Players run through each other. At night anybody in the zones is sent back at any moment, but not somebody who stands at the night wall.
- Cats show zzz at night. Big shows can be skipped with one press.
- The 7 day gift opens by itself on joining when it can be claimed, after every other joining pop-up (also when those are skipped).
- **Play Gifts (owner request 2026-12-28, v388):** twelve gifts a day for playing, one every 5 minutes for an hour (owner request 2026-12-28, first it was six in 70 minutes): Bells, speed, a box, 2 Hatch Now minutes, Bells, speed, a rarer box, Bells, speed, 3 Hatch Now minutes, Bells, the rarest box. Each kind grows with the wait and they fit the player's own progress, so none skips the game (`Config.PlayGift`). The time counts on after leaving and coming back the same day. They share the gift window with the 7 Day Gift; the gift button shows the time left, then a green "Claim!", and a short notice says when one is ready.
- Hits, steps, pick-ups and such play at a random pitch from 0.92 to 1.08.
- Passes: categories in a menu on the left, large cute cards on the right. The Santa Crate's cats show no income on the tab; cats that earn a share of the best cat show the value, never the percentage.
- Interface: detailed, animated, different from zone to zone, still in the game's style, and never a copy of another game's.
- Shop and Home buttons (just these words) take the player to the shop's pad or in front of their base; not in the mother cats' zones.
- The plaza reaches the shop; benches and planters stand on the paving.
- Open: the owner has not checked the prices of the new furniture.

## 14. Technical design

**Folder layout**
```
ReplicatedStorage
  Shared/
    Config          (ModuleScript: rarities, zones, timings, prices, cat database Config.Cats)
    Types           (ModuleScript)
  Remotes/          (RemoteEvents / RemoteFunctions)
  Assets/
    Boxes/          (one box model per rarity)
    Cats/           (one model per cat: Cats/<Zone>/<CatId>, built by ServerStorage.CatKit)
    MotherCats/
ServerScriptService
  Main              (Script: starts all services)
  Services/
    DataService     (load/save player data)
    PlotService     (assign plots, signs, pen cats)
    BoxService      (spawn boxes, steal, carry, place)
    StealService    (steal prompts, carrying, carry slow, dropping, placing)
    PenService      (boxes and cats in the bed, slots)
    MotherCatService(wander, chase to the StartArea, catch, return)
    HatchService    (timers, night speed-up, ready boxes, Open)
    EconomyService  (Bells/s tick, offline earnings, purchases, selling)
    WheelService    (cat wheel runs, speed points, SpeedPoints/Speed attributes, WalkSpeed, wheel tier looks)
    DayNightService (cycle, teleport, lighting)
    InventoryService(Remotes.Inventory: snapshot, equip, equip best, claim index, open)
    ShopService     (Remotes.Shop: buy slot, buy wheel)
    LeaderboardService (Top Bells / Top Donators boards)
    EventService    (Secret/Eternal/Divine alerts)
    PetService      (the pet that follows its owner, collars)
    FishingService  (island travel, rods, casting, fish, selling, feeding; §16)
StarterPlayer/StarterPlayerScripts
  ClientMain        (LocalScript)
  Controllers/      (HUD, Notify, WelcomeBack, Box, Carry, MotherCat, Hatch, CatPen, DayNight, CarryPose, Wheel, Shop, Inventory, UIKit)
StarterGui
  MainGui           (ScreenGui built from code or in Studio)
```

**Rules**
- Server owns all game state: Bells, cats, slots, speed, box rolls, hatch timers. The client only asks ("steal this box", "place box here", "buy slot") and shows results.
- Validate every remote: distance to box, is it Day, does the player already carry a box, can they afford it, is the position inside their own bed, do they have a free slot.
- Hatch timers stored as an end timestamp (`os.time()`), so they continue across rejoin. Night speed-up handled by tracking progress, not just end time.
- Player data saved with `DataStoreService`, key `"User_" .. player.UserId`, using `UpdateAsync`, autosave every 2 min and on leave / `BindToClose`.
- Start rounds and timers after players have actually loaded (Player presence API), not on `PlayerAdded`.
- Show button prompts with `UserInputService.PreferredInput` so mobile and gamepad players see the right hint for "hold E".
- Controllers (owner request 2026-12-24): D-pad right selects the Inventory button, the stick or D-pad moves on from there, A presses, B goes back or drops the box, the right stick scrolls. Hints show the controller's own buttons (Xbox or PlayStation).
- New audio uses the Audio API (`AudioPlayer` + `Wire` + `AudioEmitter`/`AudioDeviceOutput`).
- If any Robux purchase ever gives a random box, check `PolicyService:GetPolicyInfoForPlayerAsync` (`ArePaidRandomItemsRestricted`) and show odds first.

**Player data shape**
```lua
{
  Bells = 0,
  Slots = 5,
  SpeedPoints = 0,       -- earned in the cat wheel; WalkSpeed = Util.WalkSpeedFor(SpeedPoints) (old saves' Speed is converted on load)
  WheelTier = 1,         -- cat wheel tier (old saves' TreadmillTier is moved here on load)
  TotalBellsEarned = 0,  -- for the Top Bells board
  RobuxDonated = 0,      -- for the Top Donators board (unused until donations exist)
  LastOnline = 0,        -- os.time() at last leave
  IncomeAtLeave = 0,     -- Bells/s when they left (for offline earnings)
  Cats = {   -- every owned cat
    { Id = "guid", Type = "SapphireCat", Weight = 7.84, Rarity = "Epic", Zone = "SnowyPeaks", Equipped = true, Offset = {x, z}, HatchedAt = 0 },
  },
  Hatching = {  -- boxes on the bed, position relative to the bed's Cushion
    { Id = "guid", Rarity = "Rare", Zone = "CatMeadow", Type = "TopazCat", Weight = 4.25, Offset = {x, z}, Progress = 12.5, Duration = 40 },  -- Type/Weight come from the stolen box
  },
  Stats = { BoxesStolen = 0, TimesCaught = 0 },
}
```

---

## 15. Build order

0. ~~**Map:** rebuild with no gates, no pillows, no UpgradePad/LockBarrier, treadmills outside the beds.~~ Done 2026-12-17.
1. ~~**Foundation:** Config module, remotes, DataService (incl. offline earnings), plot assignment, owner signs, Bells HUD.~~ Done 2026-12-17. Scripts: `ReplicatedStorage.Shared.{Config,Util}`, `ReplicatedStorage.Remotes.{WelcomeBack,CollectOffline,Notify}`, `ServerScriptService.Main` + `Services.{DataService,PlotService,EconomyService}`, `StarterPlayerScripts.ClientMain` + `Controllers.{UIKit,HudController,WelcomeBackController}`. Player attributes the client reads: `Bells`, `Income`, `PlotId`, `DataLoaded`. Server Max Players should be 6 (one per bed).
2. ~~**Boxes:** box models per rarity, spawning in zones, rarity billboard.~~ Done 2026-12-17. Box templates in `ReplicatedStorage.Assets.Boxes/<Rarity>` (cat-ear boxes; `Body` is the anchored root, everything else welded; event rarities have a `SkyBeam` and `Highlight`). `Services.BoxService` fills all 10 points per zone, refills 8–15 s after a box leaves, tags boxes `StealBox` with attributes `Id`/`Rarity`/`Zone`, and has `SpawnInZone(zone, rarity)` for events, `ReleasePoint(box)` for stealing and `SetSpawning(bool)` for night. `Controllers.BoxController` makes boxes hop on the client (stops when a box has the `Carried` attribute). `Config.Boxes` holds the timings.
3. ~~**Stealing:** hold-E prompt, carrying, placing anywhere on your bed.~~ Done 2026-12-17. `Services.StealService` adds a hold-E `StealPrompt` to every box (hold time = rarity `HoldTime`), welds the stolen box above the player's head, sets the player attribute `Carrying`, and handles `Remotes.PlaceBox` (server checks: carrying, standing on own bed, free slot). A dropped box (death, leave; step 4 adds "caught", step 6 "night") goes back to its own spawn point via `BoxService.Return`; a placed one is removed with `BoxService.Consume` and that point refills. Hooks for later steps: `StealService.OnStolen(cb)`, `OnDropped(cb)`, `Drop(player, reason)`, `CanStealCheck`. `Services.PenService` stores placed boxes in `data.Hatching` (`Id, Rarity, Zone, Offset {x,z} in bed space, Progress, Duration`), rebuilds them in `Plot.PenItems` on join, counts slots (hatching + equipped cats) and publishes `Slots`/`SlotsUsed` attributes. Client: `CarryController` (Place Box prompt on your bed, hides steal prompts while carrying), `NotifyController` (pop-up messages from `Remotes.Notify`), and a "Carrying a … box!" chip in the HUD. Tunables in `Config.Steal`.
4. ~~**Mother cats:** model, sleep animation, wake + chase + catch, return home.~~ Done 2026-12-17, changed by the owner: no nests, the mother cats wander freely inside their own zone (see §6 and §13). Models in `ReplicatedStorage.Assets.MotherCats/<Zone>` (built by the edit-time `ServerStorage.MotherCatKit`; one look per zone: ginger tabby with a flower, Siamese with a gold earring, white cat with a red scarf, blue-grey cat with pearls, lavender cat with a glowing crystal, black cat with a crown and a bell collar). `Services.MotherCatService` spawns them into `Workspace.MotherCats` (tag `MotherCat`), moves them on the server with AlignPosition/AlignOrientation, and sets the model attribute `State` (Idle, Walk, Alert, Chase, Fetch, Swipe, Sit). Catch = `StealService.Drop(player, "caught")`, `Stats.TimesCaught`, and `Remotes.Caught` to the thief. `MotherCatService.CalmAll()` is ready for night (step 6). `Controllers.MotherCatController` animates legs, head and tail, shows the angry brows and the "!", and plays the catch (a ragdoll since step 5). All numbers in `Config.MotherCat`. The nest models were deleted; each `MotherCatSpots/<Zone>` now holds only the invisible `MotherCatSpot` where she first appears. Box spawn points are unchanged (rings around the zone center).
5. ~~**Hatching and cats:** timers, open animation, cat models, wandering in the bed, income tick.~~ Done 2026-12-17. `Services.HatchService` advances every hatching box once a second (`Config.Hatch`), keeps offline progress (capped at 48 h), has `SetSpeed(mult)` for night, and publishes box attributes `HatchEnd`/`Duration`/`Speed`. A finished box shakes (`Opening`) for 1.6 s, then `PenService.HatchToCat` turns it into an equipped cat in `data.Cats`, income is recalculated and the owner gets a toast. `PenService` builds cats as `Plot.PenItems.Cat_<id>` (tag `PenCat`, billboard with name and Bells/s). `ReplicatedStorage.Shared.BedFrame` gives the bed's frame to server and client. Client: `HatchController` (countdown bubble with progress bar, hops, opening shake) and `CatPenController` (pop-in with confetti for new cats, wandering, idles). Added to step 4: ragdoll on catch (`MotherCatController`, works with AnimationConstraint and Motor6D rigs) and the paw swipe (`BoxService.DropAt`/`SendHome`, mother cat states `Fetch` and `Swipe`).
6. ~~**Day/night:** lighting cycle, timer UI, night teleport, 30× hatch speed.~~ Done 2026-12-17. `Services.DayNightService` owns the loop and sets the ReplicatedStorage attributes `Phase` ("Day"/"Night"), `PhaseStart`, `PhaseEnd` (server time). At night it drops carried boxes (`StealService.Drop(p, "night")`), stops spawning, calls `MotherCatService.CalmAll()`, disables every `StealPrompt`, sets `HatchService.SetSpeed(30)` and teleports everyone to their `OwnerSpawn`; `CanStealCheck` refuses steals at night. Day undoes it. `DayNightService.Skip(seconds)` jumps the timer for testing. Client `Controllers.DayNightController` draws the sky clock, blends in the night colors (ambient, color correction, atmosphere), switches the `NightLight` lanterns, and shows the ☀️/🌙 timer card (bottom right), the warning banner, morning/night toasts and the countdown on the night barrier's sign. The server raises and lowers the `NightBarrier`. Lighting is only changed on the client. Tunables in `Config.DayNight`.
   - Update 2026-12-17 (owner requests): night is 30 s with ×20 hatching; box labels show only the rarity; carried boxes are held up by both arms (`Controllers.CarryPoseController` poses the shoulder/elbow/wrist joints on every client, `Config.CarryPose`); no floating pieces in cats, mother cats, stalls, the statue or decorations (checked with the edit-time `ServerStorage.FloatAudit`); treadmills replaced by cat wheels with auto-running speed training (`Services.WheelService`, `Controllers.WheelController`, `Remotes.Wheel`, HUD speed chip, `Config.Speed`/`Config.Wheel`/`Config.Wheels`); new mother cat speeds and a recommended-speed sign in every zone. Saved as version 38.
   - Update 2026-12-18 (owner's fix list, §13): speed points (§12) with points-needed signs and much faster mother cats; mother cats chase to the StartArea and walk through decorations, inside invisible side barriers; dropping boxes (`Remotes.DropBox`, `BoxService.DropLoose`, `StealService.GroundBelow`); bigger, slower boxes for heavier cats; ready boxes wait to be opened (`Remotes.OpenBox`, `HatchService.Open`); new box bows and tape; Royal-box stuck fix; pet store front with SHOP pad and leaderboards (`Services.ShopService`, `InventoryService`, `LeaderboardService`; `Controllers.ShopController`, `InventoryController`; `Remotes.Shop`, `Inventory`, `InventoryChanged`); mobile UI scaling; plots moved forward; z-fighting fixed across the map (path, plaza, cliff stripes and caps, castle banners, lantern caps, wheel steps); sign posts moved behind their boards; cat collars redone and paw prints added; excited greeting and night sleep in the bed; castle fronts on the Cat Castle side walls; the snowy mother cat's stray pom-pom removed; the statue's ears turned to face forward. The test account was put back to its data from before the playtests.
7. ~~**Events:** Secret / Eternal / Divine rolls, glow FX, server alert.~~ Done 2026-12-18. `Services.EventService` counts Day time only and every `Config.Events.RollInterval` (60 s) rolls once per zone, highest rarity first, with chances × the zone's `EventLuck` (1.0 / 1.4 / 1.8 / 2.2 / 2.6 / 3.0). A hit calls `BoxService.SpawnEvent`, which puts the box on a brand-new open spot away from the zone's other boxes (no normal box is pushed out; it falls back to `SpawnInZone` if the zone has no room) and marks it with the attribute `Event`. `Remotes.EventAlert` (rarity, zone display name) makes every client show `Controllers.EventController`'s banner ("✨ A DIVINE box appeared in Crystal Garden!", in the rarity's colors with cat ears, gentle pulse, queued if several arrive; DisplayOrder 11, above the Welcome back! popup) and play a sparkle chime through the Audio API (`Config.Events.AlertSound`). The glow, sky beam, sparkles and highlight come from the box templates (step 2). One second after nightfall `BoxService.ClearEventBoxes` removes the leftover event boxes ("stay until stolen or the Day ends"). Studio test: `StudioDebug:Invoke("EventService", "Trigger", zone, rarity)`.
8. ~~**Cat wheel upgrades:** the tier 2–6 wheel looks and the upgrade flow.~~ Done 2026-12-18 (shop Cat Wheel tab, `WheelKit.ApplyTier`).
9. ~~**UI:** Cats window (equip best, equip/unequip, sell), Store window (slots, cat wheel), welcome-back popup.~~ Done 2026-12-18 (inventory panel, Kitty Shop window).
10. ~~**Polish:** sounds, particles, tweens, bell logo asset, balancing pass.~~ Done 2026-12-18.
   - Sounds (owner: "make sure the sounds aren't too overwhelming"): `Controllers.SoundController` plays 2D sounds through the Audio API (one `AudioPlayer` per sound → `Wire` → `AudioDeviceOutput`, in `SoundService.GameSounds`). Each sound restarts instead of stacking and has a `Cooldown`, so bursts never get loud. Sounds: soft click on every `UIKit.Button` (`UIKit.OnClick`), pop when you pick up a box, cardboard thud when a box is set down in your bed, soft hiss when a mother cat catches you, bubbly pops when a box opens, a meow when a cat appears in your bed, a coin sound for shop buys and selling, short music stings at morning and night, the event chime (moved here from `EventController`), and quiet background music (see the next point). Bed sounds are silent for the first 6 s after joining (the bed is rebuilt). Two small round toggles at the top left turn music (🎵) and effects (🔊) off for the session. All assets and volumes are in `Config.Sounds`; the volumes were evened out by measuring each asset with an `AudioAnalyzer`: every effect peaks about 0.08–0.15, the event chime about 0.2, and the music stays under all of them (about 0.06). No sound for the wheel's +Speed pop-ups (too frequent). Since 2026-12-28 (owner request) hovering, pressing, opening, closing, success and failure each have their own soft sound, one at a time, and rewards ring only once the server has confirmed them (`Config.Sounds.Cues`).
   - Background music (owner request 2026-12-18: the first track, "House Of Dreams", sounded scary): by day the music rotates through four free licensed recordings from the Creator Store (APM library) in order, starting at a random one: Mozart's Turkish March (Rondo alla Turca), Vivaldi's Spring (La Primavera), Grieg's Morning Mood (Peer Gynt) and Classic Easter, with 2 s between songs. At night the song fades out (and carries on from the same spot in the morning) and a soft night lullaby fades in ("Sleepy Owl's Bedtime Lullaby", rbxassetid://134581268910751 at volume 0.7, average loudness about 0.014; it replaced the night crickets on 2026-12-18, owner request). Each song's volume was set from AudioAnalyzer measurements so they all sit at the same quiet level (average loudness about 0.015, peaks under about 0.09), below the sound effects. Tracks and volumes: `Config.Sounds.Music` (`Day` list, `Night`, `FadeTime`, `Gap`).
   - Particles: `Controllers.EffectsController` adds a soft dust puff when a box is set down in any bed or dropped loose, and two waves of sparkles on your cat wheel when you buy a wheel upgrade. Already there before: new cats pop in with confetti, windows and buttons bounce, the Bells counter bounces on big gains, event boxes glow.
   - Bell logo: the Bells icon stays the UI-drawn bell with a red bow (`UIKit.BellIcon`), used everywhere Bells show. A separate image asset was not made (it needs artwork); the owner can supply one later.
   - Balancing pass done 2026-12-18. A Luau model of an efficient solo player (steals the best box they can escape with, swaps weaker cats, buys the cheaper upgrade, wheels the rest of the time) showed everything bought in under 2 h, with all 15 slots by about 18 min. Owner target: **about 5 hours** to buy everything. Wheels now cost ×3 and slots 400 × 2.2^n; modelled times: Sunny Desert 5 min, Snowy Peaks 17 min, Coral Lagoon 31 min, all slots 56 min, Crystal Garden 66 min, Cat Castle 151 min, Royal Diamond Wheel 287 min. Income tops out at about 1,000–1,200 Bells/s (15 Legendary/Royal cats). Also found: because the chase runs to the StartArea, the far zones need more speed than their signs to escape with an average box (Coral Lagoon about 83K, Crystal Garden about 1.4M, Cat Castle about 22M instead of 5M); the owner chose to raise those signs to 100K / 1.5M / 25M (`SignPoints`). Fixed on the way: `Util.FormatNumber` trimmed zeros from whole numbers (100K showed as "1K", 500K as "5K").
11. **Playtest** each step in Studio before moving on.

---

## 16. Fishing (2026-12-19)

**The ride** (changed again 2026-12-24, owner request: the wave forms and the boat still jumps over it like the original, only bigger and more fun): a wave rises out of the flat sea ahead, the boat runs up its back and leaps off the crest in slow motion, with a rainbow ribbon behind it, fish all round and one giant fish; you and your cat lift off the deck. It lands in a great splash, skips once and sails through the cat arch. About 9 s (`Config.Fishing.RideTime`, `Config.Fishing.Ride`, `Controllers.BoatRide`).

**Getting there** (changed 2026-12-19, owner request). The spawn hub's **Purrfect Cove Ferry** dock goes out through the left cliff wall (`StartArea.FishingDock`, §1 Spawn hub). Walk up to the moored sailboat (`FishingDock.Ferry`) and **press E** ("Sail to Purrfect Cove", a ProximityPrompt; the server checks you're within `Config.Fishing.BoatReach` of the boat) to start a 5 s ride. The player stands at the helm waving, their pet (or best cat) sits in the back, the camera swings round the boat, and it glides up to the dock of **Purrfect Cove**, far out at sea (`Workspace.Map.FishingIsland`, centre 6000, 0, -2500). The ocean is open water to the horizon, so the main map can't be seen. To go home, **press E at the island's sailboat** (`FishingIsland.Ferry`, "Sail Home"); you step off on the hub dock (`FishingDock.Arrival`). There are no Fishing or Sail Home pads any more. Night does not send players home from the island. While you stand by a boat, E boards it instead of casting.

**The island** (rebuilt 2026-12-19 after the owner's reference, a terraced island with a shop on stilts; `ServerStorage.IslandKit.BuildAll`, the old version kept as `IslandKit_Old_2026_12_19`):
- A sandy beach round a raised grassy terrace, with blossom and fruit trees clustered in the middle, palms, bushes and flowers (no fences or stepping stones since 2026-12-19), and a "🐠 Purrfect Cove" welcome sign by the dock path (`IslandKit.WelcomeSign`).
- A striped beach umbrella with towels and a beach ball, plus shells, starfish and rocks.
- A railed boardwalk dock with lanterns runs out to a landing where the Ferry is moored (`Dock`, `BoatDock`, `Arrival`).
- The **Cove Shop** (`CoveShop`) stands on stilts over the water, reached by a railed boardwalk. It is cream and blue, with a pink scalloped gable roof, cat ears, a round fish window and a "🐟 Cove Shop 🎣" sign. Its porch has two striped-awning counters, **🎣 Rods** (blue, `RodPad`) and **🐟 Sell Fish** (pink, `MarketPad`), like the spawn pet store.
- A small fishing pier with a lantern sits on the west side.
- A ring of pink-and-white buoys with invisible walls (`BuoyRing`, `SwimWall`; `Config.Fishing.SwimRingOffset`/`SwimRingRadius`) stops anyone swimming out to sea.
- You can't cast while swimming, in mid-air, sailing or standing at a boat.

**Rods.** The Cove Shop's Rods counter (RodPad) sells 7 rods for **Gold** (2026-12-22; before that for Bells): Twig free, Bamboo 100, Paw Print 300, Coral 1K, Crystal 3.5K, Golden Bell 12K, Starlight 40K (owner request 2026-12-23: the first island should take about 20 minutes; before that 2.5K to 12M). That is about 10 to 15 fish per rod. **Any rod can be bought, in any order** (owner request 2026-12-19). Owned rods are kept (`data.RodsOwned`), and tapping an owned rod equips it (`data.RodTier` is the one in hand). Better rods have more luck (rarer fish), faster bites and higher fish value (×1 to ×64). The rod is held only on the island.

The rod model (2026-12-19) has a cork grip with a butt cap and colored windings, a metal reel seat with a spinning reel, a three-section tapering blank with line guides, a glowing tip, and a charm that matches the rod. The cast eases the arm back and whips it forward with a soft overshoot while the bobber sails out on a smooth arc. The floating bobber is a damped spring on a gentle swell with little nibbles, and the bite tug is smoothed so it never jitters.

**Casting.** Facing water near the shore, press **E** (gamepad X, or the round button beside the jump button on touch; Input Action System `ReplicatedStorage.Inputs.FishingContext/Cast`). The arm swings, the line flies, the bobber nibbles, then "❗ Press E now!": press within the reel window to hook it, then win the **timing bar** (2026-12-22): a fish races back and forth over a bar at the bottom of the screen, press while it is in the green. Two tries; the bar is equally hard for every rarity, and the bite sign is one red "!" for every fish (owner decisions 2026-12-22; `Config.Fishing.Bar`: `Width` 0.29, `Period` 1.85). The catch animation grows with rarity: splashes and a leap with flips for all; a shockwave from Rare; from Epic the camera swings out over the water and looks back at the player with the fish leaping overhead, with letterbox bars; from Legendary a light pillar, flash, "LEGENDARY CATCH!" banner and rays; confetti from Mythic; the screen dims for Secret and Eternal. A card shows the fish, its weight and value ("🎉 New fish!" the first time, "🏆 Whopper!" for a big one), then it flies into the inventory.

**No catch limit** (removed 2026-12-20 at the owner's request; it was 5 fish per hour). **Night fishing:** at night every rod has 2× luck (`Config.Fishing.NightLuck`).

**Island tutorial** (2026-12-20). On a player's first trip to the island a short tutorial runs (`TutorialController` "Island" track, saved as `data.IslandTutorialDone`): the free first rod, hold it, cast and catch, sell at the market for Gold, better rods, and a tip about night luck and sailing home.

Since 2026-12-28 (v387) its words follow what the player does: go to the water, turn to it, cast, wait, catch, stop in the green, pick the fish, sell. The Furniture Shop has a search field over all its tabs.

**Access and Gold** (owner request 2026-12-22). A barrier with a golden cat padlock (`FishingDock.IslandLock`, `IslandGateController`) closes the dock's gate until the player unlocks the island once for 5M Bells (`Config.Fishing.UnlockCost`, `data.IslandUnlocked`); the first rod is then free. On the island the money pill shows **Gold** (`data.Gold`): fish sell for it and rods cost it. Anyone who has been to the island before passes for free (owner decision 2026-12-22): a rod, a fish or its finished tutorial counts as proof, checked on every load in `DataService`; their fish were repriced once in Gold (`data.GoldVersion`).

**Toucan Tropics** (owner request 2026-12-23), the second island (`Workspace.Map.RainforestIsland`, centre 6000, 0, -6500; `Config.Fishing.Places`):
- Pressing E at any ferry opens a menu with all destinations (`Controllers.FerryController`, little scenes in `Assets.FerryPlaces`). Toucan Tropics is unlocked there once for **400K Gold** (`data.TropicsUnlocked`; 15M until 2026-12-23). From the first cast to this unlock takes about 20 minutes and 75 fish (`Exports/MapWork/fishing_time.py`).
- 29 new fish that bite only there and sell for 3x as much Gold; the Index's Fish tab has a page per island.
- Six more rods, sold only there: Vine 1M, Orchid 4M, Poison Frog 13M, Toucan 45M, Jaguar 140M, Rainforest Spirit 400M (about 40 minutes for all six, owner request 2026-12-23).
- Same feeding rules, but Secret, Eternal and Divine fish give the **Toucan mutation**: permanent x2 Bells and a toucan-coloured coat. A cat can try as often as you like until it has the mutation; mutations stack and their numbers add up.

**Feeding cats** (rules of 2026-12-22, `Config.Fishing.Feed`), at your own bed:
- Common fills ⅕ of the hunger bar, Uncommon ⅖, Rare ⅗, Epic ⅘, Legendary and up all of it. A full bar gives ×2 Bells for 10 minutes; filled by a Mythic ×3, by a Cosmic ×4.
- Each cat can be filled once a day, and only 5 cats a day (UTC days; `data.FullFed`, `cat.Hunger`).
- **Secret, Eternal and Divine fish** don't fill the bar: they give a 10%, 25% or 50% chance of the island's **mutation**. Any number of cats a day and any number of tries per cat (owner request 2026-12-24). Once a cat has an island's mutation it no longer eats that island's Secret, Eternal and Divine fish, but still those of other islands.
- **Beach mutation** (`Config.Mutations.Beach`, `cat.Mutation`): permanent ×1.5 Bells and a sand-to-sea coat; accessories keep their colors. Later islands get their own mutation.
- The show (`Controllers.FeedShow`): the fish leaps in, the cat jumps for it and takes three big bites while the bar fills; then a golden beam and a rain of bells, or the mutation's whirl.
- `FeedController` is the panel on the left with the player's fish; the Index's fish panel shows price and effect.

**Ocean scenery** (2026-12-20). Coral, kelp, rocks and a sandy sea floor round the island (`IslandKit` Ocean), schools of fish swimming under the surface (`OceanController`, `Config.Fishing.Ocean`), and a decorated middle with cat toys (yarn balls, mice, scratching posts; `IslandKit` Garden). The beach set was rebuilt: loungers lie flat, a real beach ball, no z-fighting on the umbrella (`IslandKit.RebuildDecor`). Every dock post reaches its deck. Fish models have fin rays and more detail (`FishKit`).

**Island walking speed.** While on the island the WalkSpeed is capped at what 60M speed gives (`Config.Fishing.IslandSpeedCap`, `WheelService`), so fast players can walk around comfortably. Not shown in game.

**Holding the rod** (2026-12-19). `FishingController` bends the arms and waist on top of the tool animation through each joint's `Transform`, written every frame after the Animator (PreSimulation); moving the joint attachments did nothing on these avatars. The rod sits low in the right hand, angled up (`FishingService` tool grip, -65°); the left hand holds the rod while waiting and cranks the reel while reeling or fighting a fish; the cast winds up with a waist twist and lean. Numbers in `Config.Fishing.Pose`; `FishingController.SetPose(key, value)` tunes them live in Studio.

**Fish.** 28 fish with their own models (`ServerStorage.FishKit` → `ReplicatedStorage.Assets.Fish`), same rarities as cats but much stricter odds:
- Common: Minnow, Sardine, Pond Perch, Bluegill, Mudfish
- Uncommon: Clownfish, Rainbow Trout, Pufferfish, Koi, Yellow Tang
- Rare: Salmon, Angelfish, Lionfish, Swordfish, Catfish
- Epic: Golden Koi, Moonfish, Anglerfish, Sakura Betta
- Legendary: Sunfish, Unicorn Fish, Sea Dragon
- Mythic: Phoenix Fish, Crystal Carp
- Cosmic: Galaxy Guppy, Nebula Shark
- Secret: Void Koi
- Eternal: Eternal Purrfish

Each fish gets a random weight (skewed light, so heavy ones are rare). Value = rarity base × weight^1.3 (scaled) × the rod's value multiplier. All numbers in `Config.Fishing` and `Config.Fish`.

**Inventory and selling.** The inventory has a "🎣 Fishing" tab (rod and up to 300 fish). The Cove Shop's Sell Fish counter (MarketPad) sells fish: select some or all, see the total, and confirm.

**Feeding** isn't possible on the island, and not for the pet. It counts in `cat.FishEaten`.

**Code.** `Services.FishingService` (`Remotes.Fishing` actions Travel (only next to the boat), BuyRod(tier), Cast, Hook, Reel, Cancel, SellFish, Feed, Unlock; `Remotes.FishFed`; player attributes `OnIsland` and `Sailing`, plus the local `AtBoat`); `Controllers.FishingController` (the Rods and Sell Fish pads, boat prompts, ride, windows, and the cast, catch and feed shows; `FishingController.Sail(where)` for tests). `ServerStorage.BoatKit` builds `Assets.Sailboat` and both moored Ferries: a pastel sailboat with a planked hull in blue, white and pink bands, a cabin with portholes and a cat-ear roof, a ship's wheel, a billowing mainsail with paw prints, a jib, rigging, a lantern and a cat face on the bow. Fish models come from `ServerStorage.FishKit`; each marking layer sits at its own height, so overlapping stripes and bellies never z-fight. Data: `RodTier`, `RodsOwned`, `Fish`, `FishDiscovered`, `Stats.FishCaught/FishSold/FishFed`. The island is built by `ServerStorage.IslandKit` (`BuildAll`). Studio test: `StudioDebug:Invoke("FishingService", "ForceNext", player, fishId)` makes the next catch that fish.

## 17. Houses (owner idea 2026-12-24; in the real game since v367, 2026-12-25)

Moved from the test game "CFF House Test" on the owner's word. Bigger houses (part 5) are skipped for now. Prices stay as they are: house 250M, furniture tiers 2M, 50M, 2B, 100B (owner decision 2026-12-25).

- The player starts with the cat bed and buys a house for Bells in the shop's Cat Bed tab. The bed becomes a fenced front yard with the house behind it; the cat wheel stays outside the fence, next to a mailbox. Equipped cats roam the yard; slot upgrades still apply.
- Going in teleports to rooms built elsewhere: living room, kitchen, bathroom, bedroom, with basic furniture. The cats run in and out with the player in a short scene. Other players still see the cats in the yard; cats inside earn the same.
- Build order: 1. yard, tiny house, door, rooms, cats running in (built 2026-12-24). 2. Mailbox: door open to everyone, friends or locked; allow or block single players (built 2026-12-24). Blocking covers the house, not the yard. 3. Furniture, wallpaper and floor shop, build mode with an optional grid; nobody may get out into the void; "Decorate" permission per player at the mailbox (built 2026-12-24). A helper uses Build with the owner's things but cannot buy for the owner. At most 120 pieces per house, small things too, for phones. 4. Each equipped cat gets a room, the whole house or the front yard; bathing in the tub and playing with a yarn ball, for everybody inside, without a Bells reward (built 2026-12-24). 5. (Skipped for now, owner decision 2026-12-24.) Bigger houses; every house keeps its decorations and can be chosen again at the mailbox. 6. Switching homes at the mailbox, for now between the Tiny House and the cat bed; every house keeps all its own settings while it is not in use: furniture, colors, light, lamps, door and visitor rules, cats' rooms (owner request 2026-12-29); a mailbox stands beside the bed of whoever owns a house (owner request 2026-12-28, built).
- Look (owner request 2026-12-24): house, yard, rooms and furniture in the style of the pet store, tinted in the plot's colour; many different pieces, some themed (sea, clouds, mushrooms, Nekyo). Small decorations stand on the floor or on tables, counters, beds, sofas and shelves, and go along when that piece is moved or put away.
- Owner requests 2026-12-24 (built): windows are furniture that hangs on the walls; furniture stands against the wall panels, never in them; no padlock on the door; one House button opens a list with Cats, Shop, Build and Lock door; the mailbox also sets the colors of house walls, roof and trim, fence, gate and mailbox (free, 15 colors or the first one). The House button stands above Inventory, or on top of the hatching boxes' button when that one shows (owner request 2026-12-25).
- Owner requests 2026-12-25 (built, v368): the Cats window only gives cats rooms; playing starts at the cat, bathing at the bathtub by choosing a cat. Cats run to the player, they never teleport. Players can sit on sofas, chairs and stools. Build mode after Bloxburg and Adopt Me: size 60 to 160% (rugs up to 200%, things on walls up to 130%), free turning beside the 15 and 90 degree steps, copy, undo and redo, nudging, turning and zooming the view. A tutorial of eight steps after buying the first house.
- The player's pet becomes one of the roaming cats while its owner is in a house, small like the others (owner request 2026-12-25, built, v370).
- At most five cats have the same room; the game says so only to a player who tries a sixth. "Whole house" and the front yard have no limit (owner request 2026-12-25, built, v370).
- Players don't see themselves in build mode (owner request 2026-12-25, built, v370).
- Cats are smaller inside the house, so they don't crowd the rooms: own size when running in, small inside and up to the front door, own size again once they run out into the yard (owner request 2026-12-25, built, v369).
- Living house (owner request and answers 2026-12-25, built v375): cats use chairs, sofas, beds, cat trees, scratching posts, toys, and eat and drink at the bowls, by themselves and when asked. Small cute round buttons instead of the big prompts; at a seat two of them, one for the player and one for a cat, also at the toilet. The player really washes the cat in the tub. The player can pick up and carry a cat inside the house; the cat fits itself to what the player does (lap when sitting, beside them in bed). Furniture models get more real and working while keeping the style.
  - Extras the owner chose: things that switch on and off (seen by all in the house), sleeping in beds, food and drinks in the hand (no boosts), music and games, petting, tucking cats in, cat tricks, light moods for the house, cats playing together, calling and following, a photo pose. Not chosen: filling the bowls (they are always full).
  - Cat needs: a small bubble now and then on one or two cats; helping gives hearts and a sparkle, never Bells, and ignoring it has no effect. Needs only appear inside the house (cats in the yard never have one; owner decision 2026-12-25).
- House polish (owner's fix list 2026-12-26, built v379; wins over the button rules above): one small push button per thing or cat opens the options in a circle, like Adopt Me. The player picks tricks, photo poses, and snacks from fridge or oven out of lists; snacks go into a small bar and each can be thrown away with an X. Cooking, petting and bathing are real shows with the player and camera locked until they end. Sinks fill up. Both sides of a sofa and a bed can be used; no petting while lying in bed. Cats move like real cats (crouch before a jump, circle before lying down, paws on the scratching post). Sounds are cute, not realistic, and different for cats and people.
- Prices of the house, furniture, wallpapers and floors are final as built (owner decision 2026-12-25). The tiny house has its own design: the owner's video could not be opened.

## 18. Limited tab and Santa Crate (owner request 2026-12-25, built v371, products made v374)

- A Limited tab right before Passes, with a red "!" until the player looks, and a small sign over the shop's pad. The offer runs one week (to 1 January 2027, 11:59 PM New York), with a countdown.
- Santa Crate, 99 Robux for 1, 249 for 3, 799 for 10, 3499 for 50, each its own button. Six Christmas cats that come from nowhere else: Gingerbread Cat (Legendary, 39%), Peppermint Twist Cat (Mythic, 24%), Christmas Tree Cat (Cosmic, 18%), Midnight Reindeer Cat (Secret, 12%), Eternal Santa Claws (Eternal, 6.5%), Divine North Star (Divine, 0.5%).
- Income (owner request 2026-12-28; before that a share of the best ordinary cat): a base for each cat: Gingerbread 100K, Peppermint 1.5M, Christmas Tree 20M, Midnight Reindeer 300M, Eternal Santa Claws 4B, Divine North Star 60B Bells/s for the lightest one, times its weight and mutations like every cat. They never count as the "best ordinary cat" of Mother Cats and the Merry-Go-Meow. They can be sold in the shop's Sell tab for 5 minutes of their income (owner request 2026-12-28); "Select all" there leaves them out, a tap picks them.

## 19. Opening film for new players (owner request 2026-12-25; since 2026-12-28 it shows one round of the game)

Owner request 2026-12-28 (the 10-second test): the goal must be clear without reading anything.

- About 9 seconds, live from the real map; only for first-time players, once (saved with their data), for each player alone.
- One move without cuts, played by the player's own avatar: it lifts a box in Cat Meadow, the giant cat sees it ("!") and chases it to the gate, it runs home, the box pops on its own bed, a kitten hops out and Bells fly up. Then the camera swings round behind the player, who looks toward Cat Meadow as far as wheel and sign allow.
- No words, no voice, no title or logo. The game's own music plays on.
- At night the first view is on the player's own wheel, the first thing to do then; in the morning the finger points at "Hop off". The 2x Speed offer in the wheel stays hidden until the player's first cat (owner request 2026-12-28).
- Skip at the top right the whole time (mouse, touch, B on a controller). Watched or skipped, the tutorial comes at once and points at a box.
- The welcome gift comes right before the tutorial's first purchase (step 4), or at once when the tutorial is skipped: no window as the first thing.
- The zoom through every zone that came before is kept in `ServerStorage.BeforeTenSeconds_2026_12_28`.

## 20. Languages (owner request 2026-12-28)

- The game shows itself in the player's own Roblox language: Arabic, Chinese (both scripts), Dutch, French, German, Hindi, Indonesian, Italian, Japanese, Korean, Polish, Portuguese, Russian, Spanish, Thai, Turkish and Vietnamese. Anything without a translation stays English.
- The tutorial, buttons, notices, gifts, main shop texts, rarities and zones are translated in the place itself. Everything else, with the names of cats, wheels, rods, fish, collars and furniture, is translated by Roblox (owner decision 2026-12-28); wrong ones are corrected by hand.
- Bells are cat bells in every language (Glöckchen, cascabeles, grelots, ベル); the game's name is never translated.

## 21. Admin panel (owner request 2026-12-28)

- Only for AEK543 and heavxnlylexi: a crown button in the row at the top right.
- **Boxes:** Epic to Divine boxes in one zone or every zone, 1, 3 or 5 per zone, in this server or all of them, with the usual alert. Only by day, and only rarities the zone has cats of.
- **Boosts** for all players in all servers: Bells, wheel speed, hatching or fishing luck times 2, 3 or 5 for 5 to 60 minutes. Players see small pills with the time left under Bells and speed. Servers that start later have the boost too.
- **Message** to all players in all servers: a card at the top of the screen with the admin's name. Roblox's rules make it one-way, filtered, and one a minute per admin.
- **Players** of this server, one or all: give Bells, Gold, speed, Hatch Now minutes or a box; go to them, bring them, kick them. Bells given this way don't count for the Top Bells board.
- **Bans** by username for 1 day, 7 days or ever, in every server and for the person's other accounts; unban. Admins can't be kicked or banned.
- **Log:** what both admins did last.
