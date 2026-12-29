# CLAUDE.md

Guidance for Claude when working on **Steal a Feline Friend!**, a Roblox simulator game. In-game text always says **Steal a Feline Friend!** (owner decision 2026-12-27; before that it was "Capture Feline Friends", so older notes, file and folder names still say that).

## Project at a glance

- Full design: [gameplan.md](gameplan.md). Read the sections that fit before building a feature, and update it when the owner adds or changes a detail.
- **[CLAUDE_HISTORY.md](CLAUDE_HISTORY.md)**: what was built when, with versions, backups (`ServerStorage.Before…`), asset ids, source files and test calls. **Before changing an existing system, `Grep` it for that system's name** (`Ferry`, `BoxShow`, `ToonCats`…); never load it whole. This file wins where they differ.
- The game lives in **Roblox Studio**, not in this folder: no Rojo, no file sync. This folder holds docs and the sources of models, pictures and videos (`Exports`).
- Studio place: **[🎁] Steal a Feline Friend!**, placeId `99642723369200`, universeId `10789410711`.
- Work through the Roblox Studio MCP tools; get the `studio_id` from `list_roblox_studios` each session.

## Before writing Roblox code

1. Call `list_roblox_skills` and load every skill that fits the task with `get_roblox_skill`.
2. Call `get_best_practices` for the APIs involved and use what it recommends over older APIs from memory.
3. For anything no skill covers, read the docs page with `http_get` instead of guessing.

## Never do this

- **Never run these old builders; they undo the current game:** `HubKit` (`Build`, `Railing`), `CliffKit.Build`, `IslandKit`, `CastleWallKit`, `BoatKit`, `FishKit`, `CatKit.BuildAll`, `MotherCatKit.BuildAll`.
- **Never create Robux passes, products or badges again:** they exist (ids in `Config.Robux`, `Shared.ConfigLimited`, `Shared.ConfigPacks` and `Config.Badges`); new ones only when the owner asks.
- Never remove the odds from the Hatch Now window or its `HatchNowOk` check (Roblox requires both for paid random items).
- Never write a save copy over the owner's save while its `Lock` is set (see Playtests).
- The owner built the map: edit or remove map parts only when asked. If the map goes missing, tell the owner before rebuilding.
- Invisible parts (old docks, shop pads, bed parts, wheel `Platform`/`Step`/`Floor`, zone `Ground`) are colliders or used by scripts: keep them.

## Owner decisions

**Not in the game; don't add back or suggest:** zone gates (the ferry's `IslandLock` is wanted), pillows/DisplaySlots, UpgradePad, LockBarrier, mother cat nests or sleeping in nests, talking to Mother Cats, a sell action in the inventory, a "next goal" display, daily tasks, box refills during the day (rare boxes excepted), separation between bed cats, anything floating above a cat wheel, an hourly catch limit.

**Text**
- Say just **speed** ("+1 Speed!"); never show WalkSpeed or say "speed points"/"pts".
- Currency is **Bells**. Rarities, exactly: Common, Uncommon, Rare, Epic, Legendary, Mythic, Cosmic, Secret, Eternal, Divine.
- Zone ids differ from shown names: `Jungle` Tangled Jungle, `Cavern` Glowshroom Cavern, `Volcanic` Ember Volcano, `Sky` Cloud Kingdom, `Galaxy` Stardust Galaxy, `Tokyo` Neon Nekyo.

**Balance**
- Balance with cat incomes only, never with prices or speeds; shop prices are the owner's. From Crystal Garden on, each zone is much harder; quadrillions, the last wheels and the last collars stay very hard to reach. A rarity always earns more in a farther zone. Check with `Exports/MapWork/income_time.py`. Never change `Config.Income.Before`. Offline pay never uses more than the cats earn now.
- The first fishing island takes about 20 minutes until Toucan Tropics can be bought; Tropics' six rods about 40 minutes. Check with `fishing_time.py`.
- The Sleepy Box (one per player, at the third cat) wakes 16 hours later on the real clock; nothing speeds it up and it takes no hatching place: count boxes with `Util.CountHatching` (`Config.SleepyBox`). It always holds the exclusive Sleepyhead Kitten, with random weight and hatch mutations like every cat; Beach and Toucan only from fish (owner decisions 2026-12-29).
- Boxes reset once each morning on random spots. Secret, Eternal and Divine boxes appear at random moments instead (`Config.Boxes.Rare`: on average 30 min, 3 h, 24 h over all zones). Divine comes only from the zones Cavern to Galaxy.
- A cat's weight is rolled once at hatch. Island mutations stack with each other and with one of Gold, Diamond or Rainbow (these only come at hatch, never two of them); their numbers add up (Gold x1.5 + Beach x1.5 = x3, owner decision), and a Mother Cat's own add to the best cat's (`Util.MutationMult`). `cat.Mutation` is the look it shows, `cat.Mutations` all it has: read them with `Util.GetMutations`. Cat size doesn't depend on rarity; 2x is the limit. A cat may eat an island's mutation fish any number of times until it has that mutation, then only other islands' (owner decision 2026-12-24).
- Roblox messages (`Config.BoxMessages`): for every box that gets ready while its owner is offline, asked once the Sleepy Box lands (owner request 2026-12-29); never offer them while they can't be sent, never put the key in a script.
- The first box of a new player hatches in 10 seconds; tutorials are pictures with few words (owner decisions 2026-12-27). Every tutorial step gives the player something to do, never only waiting; its paw prints lie on top of the path (owner request 2026-12-28).
- Only one Mother Cat equipped at a time; Mother Cat rewards are claimed in zone order.

**Mother cats and hits**
- She wanders in her zone, chases a thief all the way to the StartArea, then walks home, always visibly and never teleporting. Several thieves: in pick-up order. She sprints only right after a box is picked up (far from her, or outside her zone) until she is close once; after that always normal speed, however far the thief gets (owner decision 2026-12-24). A box dropped outside her zone stays where the thief was hit. She sleeps at night. Until a player has brought three boxes home, the Cat Meadow mother chases them slower and never sprints at them from the front, and while anyone like that is in the server she wanders only in the meadow's deep end (`Config.MotherCat.Gentle`, owner decision 2026-12-29).
- Bat: no hits in the start area, on islands or at night.
- At night, players already in the StartArea stay put. Anybody in the zones is sent back at any moment of the night (owner decision 2026-12-27). Except players who never had a cat: they may steal in Cat Meadow all night while the mother cat sleeps (`Config.DayNight.OpenZone`, owner decision 2026-12-29).
- Shop and Home buttons (`GoService`): never from the zones; on touch at the top right edge under the Settings row, overlapping nothing (owner request 2026-12-27): keep that place free. A new thing that moves or holds a player must be refused or ended there.

**Shows (hatching, catching):** no words during the animation, not even the rarity's name; only the card at the end has text. Turning water must look like real water (`Controllers.WaterFx`). The ferry's wave rises out of the flat sea ahead of the boat and the boat jumps over it, big and fun (owner decision 2026-12-24); never a solid, standing wave. The cat in the back stays seated on the boat during the jump.

**Fishing:** on touch a round button beside the jump button casts and catches; the rod slot at the bottom middle only takes the rod out or puts it away (owner decision 2026-12-24). The bite sign and timing bar look the same for every rarity; don't reveal it before the fish is hooked. The rod's end stays in front of the body, and a won fish can't be lost by putting the rod away.

**Look**
- Box style: Common to Rare the same cardboard box with other details, Epic/Legendary wrapped gifts, Secret and up dramatic.
- Crystals only in Crystal Garden; no trees on the ground in the Sky; burnt leafless trees in the volcano; no cat bones; no streams with bridges in the new zones; a jungle roof that nearly hides the sky; no wall or gateway between castle and jungle; few lions; zones must not all follow one recipe. Plants in Cat Castle stand in pots.
- Neon Nekyo: no fish in the air, no real brand signs; the Divine Raiju stays its own design. Cloud Mama has no halo. The Aurora Cat has no neon aurora.
- Decorations are simple and chunky like the rest of the game, never finely detailed. Coral Lagoon's centre piece stays the clam fountain; the trident cat stands in the ruins; no golden head on the wreck. No trees inside the ski lift, no ice on tree tips.
- Toucan Tropics: no decorations on the paths (run `TropicsDress.ClearPaths(isl)` after adding any).
- Keep the old cat models (`ServerStorage.CatModelsOld`). The cats' sit comes from `sit.py`, not from `rest.py`.

**Previews and videos:** the game's logo and name at beginning and end, no other text; all rarities opening quickly near the start, one clean shot each that ends while the box is still seen; a mix of the whole game with ferry and fishing early, box openings and the new zones; no line-up of cats; never show the cat inside a box; real gameplay only (no Blender renders, prices, Robux panels or advertising text). TikTok videos: 9:16, content with a cat from the very first picture, no intro; logo and name for a couple of seconds near the beginning over the picture (owner request 2026-12-28) and again at the end; no tutorial arrow in any video (owner decision 2026-12-25). In videos nothing floats, cats never stand in each other, and eating uses the game's real recorded sound, not the old made-up ones in `Exports/MapWork/out` (owner corrections 2026-12-28).

**Opening film (gameplan §19):** about 9 s that show one round of the game with the player's own avatar (box, giant cat, home, kitten, Bells), so the goal is clear without reading (owner request 2026-12-28); one move without cuts; no words, voice, title or logo; the game's own music. No window may open before the tutorial's first step: the welcome gift comes right before the first purchase. First-time players only, Skip at the top right all the time; the tutorial follows whether it was watched or skipped. Pop-ups that open by themselves wait while the player attribute `Intro` is set.

**Play Gifts:** twelve a day, one every 5 minutes of play for an hour (`Config.PlayGift`, owner request 2026-12-28); they scale with the player, the last is the best, none may let a player skip the game. They stay in the gift window beside the 7 Day Gift, with the clock on the gift button and one short notice when ready; the window never opens by itself for them (owner request 2026-12-28).

**Bundles** of Bells, Gold and speed (`Config.Packs`): the amounts grow with the player, gently, and the next wheels must always cost less Robux directly than through Bell bundles (owner decisions 2026-12-28; `PackService.BellsFor` sees to it). Whatever costs Bells or Gold calls `PackController.Offer(kind, cost)` before asking the server, and its button stays pressable when grey: it offers the smallest bundle that is enough. Except wheels: with too few Bells the button opens the Robux purchase of that wheel, never a bundle (owner request 2026-12-28). Speed bundles are only in the shop. Gold buys rod luck, so Gold bundles need `HatchNowOk` and the fish chances next to them (Roblox requires both).

**Admin panel** (`Config.Admin`, `AdminService`, `AdminController`; gameplan §21): only for AEK543 and heavxnlylexi, checked by user id on the server for every action. Its messages stay one-way, filtered and at most one a minute per admin (Roblox's rule for text outside the chat; breaking it can take the game down). Boosts multiply through `Util.EventBoost(kind)`: whatever earns Bells or wheel speed, hatches or rolls fish must use it.

**Group reward:** no Roblox API can check a like; never claim it is checked. The crate is from the player's farthest zone: 80% Epic and 20% Legendary, or 80% Legendary and 20% Mythic where a zone has no Epics; the reel shows all its cats.

**Limited tab:** the Santa Crate's cats (Legendary to Divine) earn a base of 100K (Legendary) to 60B Bells/s (Divine), times weight and mutations like every cat (`Income` in `Config.Limited`), and can be sold in the Sell tab, where "Select all" leaves them out (owner decisions 2026-12-28); they never count as the best ordinary cat; never show their income there, and nowhere a percentage of the best cat, only the value (owner decision 2026-12-27); keep the odds on the tab and its `HatchNowOk` check. Late receipts still give their cats.

## Map

Reference: gameplan.md §1 (its plot, path, hub and shop coordinates may be outdated: read the live parts).

- `Workspace.Map.Zones/<Zone>`: StartArea, CatMeadow, SunnyDesert, SnowyPeaks, CoralLagoon, CrystalGarden, CatCastle, Jungle, Cavern, Volcanic, Sky, Galaxy, Tokyo, along +Z. Read `StartZ`/`EndZ`/`ZoneIndex`; never hard-code zone Z values. Side walls at x ±90 in the zones.
- The spawn island is one ellipse: its numbers are in `ServerStorage.ValleyKit` and `Exports/MapWork/ground.py`, change both. Keep the space behind the plots free of trees (larger houses are planned there, owner decision 2026-12-25).
- `PlayerPlots/Plot1–6` (`PlotId`, `OwnerUserId`): `Cushion.Radius` changes as the bed grows; plots are turned, so read `CatWheel`'s `Yaw`.
- `Barriers` (invisible walls), `MotherCatSpots` (starting points), `StartArea.PetStore`, `StartArea.FishingDock`, `StartArea.NightBarrier`. `CatSpawns` is unused.
- Houses (gameplan §17): bought in the shop's Cat Bed tab, a fenced yard replaces the bed (its parts wait in `ServerStorage.BedOf<Plot>`), the rooms hang 180 to 260 studs under the plot. Numbers in `Config.House`; house 250M Bells, furniture tiers 2M, 50M, 2B and 100B times the kind's weight (owner decision 2026-12-25). The mailbox's Homes tab switches between owned houses and the cat bed (owner request 2026-12-28): `data.House` is where they live now (nil: the bed), `data.Houses` what they own. Every house keeps all its own settings while it is not in use (owner request 2026-12-29): save a new house setting in `data.Houses[house]`, never beside it; only bought furniture that isn't placed is shared. The Cats window only assigns rooms; play starts at the cat, a bath at the tub; cats run there, never teleport, and are smaller inside the house; the pet roams there too; at most five cats per room, never mentioned before a player tries a sixth (owner decision 2026-12-25). In the house a thing or cat shows one small push button that opens its options in a circle around it (`HouseUseController`; what a piece can do: `Config.House.Things`), never big prompts or many buttons at once; player and camera are locked during shows like petting, bathing and cooking (`HouseLock`); no petting while lying in bed (owner decisions 2026-12-26). Cat needs only inside the house, hearts only (no Bells, no punishment); bowls are always full; snacks give no boosts, are eaten only on a tap or click, three bites each (owner decisions 2026-12-25). Call `HouseDecorService.StandUp` before moving a player.
- Islands: `FishingIsland`, `RainforestIsland`, listed in `Config.Fishing.Places`. **Islands stay at negative Z**: zone scripts recognise zones by Z. A new island needs its own bat.
- Rebuild a zone's decorations with `require(ServerStorage.ZoneDress:Clone()).Build("<Zone>")` (SunnyDesert to CatCastle) or `ZoneDressNew` (Jungle on); hand edits there are lost. Landmarks: `ZoneWonders`. Place library models (`MapModels`) with `ValleyKit`. Style: `Exports/MapWork/STYLE.md`.
- Scenery boxes must not land on needs a `BoxKeepOut` plate (`ValleyKit.keepOut`). Tag new invisible walls `PetWall`, or pets walk through them.
- Players and mother cats walk through zone decorations (over 1.2 studs tall: CanCollide off). Boxes are walk-through too.
- Build decorations as small Models so `DecorLodController` hides them whole (`LodKeep` = never hide).
- Parts can't be longer than 2048 studs.
- **Streaming resends far scenery in its server state:** reapply local changes to map parts when they arrive (see `IslandGateController`). `StreamingTargetRadius` is 768 (owner decision 2026-12-27).

## Code conventions

- Luau with `--!strict` where practical. Typed config tables. `task.*`, never `wait`/`spawn`/`delay`.
- Layout (gameplan §14): `ReplicatedStorage.Shared`, `.Remotes`, `.Assets`; `ServerScriptService.Main` + `Services/*`; `StarterPlayerScripts.ClientMain` + `Controllers/*`.
- **All tunable numbers go in `ReplicatedStorage.Shared.Config`.** No magic numbers in services. `Config.House` is in `Shared.ConfigHouse` (a script holds at most 200,000 characters).
- **Server is the authority** for Bells, cats, slots, box rolls and timers. Clients send requests; the server validates (distance, Day phase, ownership, cost, already carrying) and replies.
- Data: `DataStoreService`, key `"User_" .. player.UserId`, `UpdateAsync` in `pcall`, autosave + save on leave + `BindToClose`. Bells and cats are in the value's `Data` field, next to `Lock`.
- Day/night runs on a shared UTC clock. Read the time from `DayNightService`/`DayNightController`, never from `Lighting.ClockTime`. Only `DayNightController` writes to `Lighting` (looks in `Config.Lighting`; the darkness of shows is the attribute `ShowDark`).
- `Config.FirstSteps`: append steps, never renumber; never put `data.FirstSteps` in `template()`.
- `LeaderboardService` packs values above 1e17 as a logarithm. Test the boards with `LeaderboardController`'s `Fake`, never by writing to the store.

**UI:** cute, cat-themed, pastel, bouncy tweens. Windows and zone cards are detailed and animated through `Controllers.UIFx`, each with its own look, never a copy of another game (owner decision 2026-12-27); notices stay small: build them with `NotifyController.Card`/`Place`, one column at the top, right under Bells and speed (on phones too), which stand at the screen's very top; the game is sideways only on phones (`StarterGui.ScreenOrientation` LandscapeSensor, owner decision 2026-12-24); rare box alerts only after the loading screen and the welcome card. Small gold words on cream use `C.GoldText`, never `GoldDark`. Tabs with `UIKit.PaintTab`, grey buttons with `UIKit.SetEnabled`. Call `UIKit.CloseOthers` before opening a big window. On phones nothing stands under Roblox's menu and chat buttons at the top left (owner request 2026-12-25). Build windows with `UIKit.Window`/`Button`/`CloseButton`; bars and full-screen flashes with `UIKit.Bar`/`BarSize`/`Cover` (phone notches). Things at the left or right edge go in `UIKit.Edge(gui)`, so phones held sideways show them at the real edge; things halfway up the screen stay clear of the camera on its side (`UIKit.Edge(gui, true)`, owner decision 2026-12-24); on touch the day timer stands top left with the feed button and its list to the right of it when held sideways (clear of the camera, owner decision 2026-12-24); Inventory, Index and the hatching boxes stay clear of the jump button: put things on that side in `InventoryGui`'s `Side` frame (owner decision 2026-12-24); the hatching boxes stay behind one button above Inventory that slides them out to its left, gone when nothing hatches, with a red (hatching) and a green (ready) number in its corner and no timer on it (owner decision 2026-12-25). New screens are made of `Controllers.UICute` pieces, ears must look joined on (`UIKit.Ears`), the Index keeps its zone pictures, and nothing may overlap on any device: a small button under a window hides with `UIKit.Covered`, a window's attribute `Above` says how far tabs or a peeking cat stick out (owner request 2026-12-28). Write emoji in texts; `UIKit` swaps them for painted icons (add new ones to its `EMOJI`). Guis with `UIKit.AutoScale`: divide screen pixels by the UIScale. Things at the bottom middle stand on `UIKit.TutorialTop()`. Auto-sized text stops at 100 pixels.

**Languages:** scripts write English; `UIKit.Iconify` translates every label (`Controllers.Lang`), chat lines need `Lang.T`. Give important new texts an entry in `LocalizationService.GameText` in all 18 languages, with `{n}` for numbers; never a pattern so short that it catches other texts. All other new texts and names go into Roblox's cloud table (how: history, "Other languages"), where Roblox translates them by itself; check short words, it often takes the wrong meaning. Changing an English text breaks its translation: change the entry too. The game's name stays English. Leave room for words twice as long.

**Controllers:** every new pop-up must work with one (`Controllers.PadMenu`): build it with `UIKit.Window` or call `UIKit.Track(frame, back)`, connect its X with `UIKit.OnClose`, write keys in hints through `UIKit.Keys(text)`/`UIKit.SetKey`, and give new keys a gamepad binding in `ReplicatedStorage.Inputs`.

**Sound:** `SoundController.Play(name)`, settings in `Config.Sounds.Effects` (Audio API, no `Sound` objects). Repeated effects play at a random pitch of 0.92 to 1.08; house sounds must sound real (owner decisions 2026-12-27). Gentle (owner decision): effects peak around 0.08–0.15 on an `AudioAnalyzer`, music below them; give each a `Cooldown`; no sound on anything that fires every second. New audio needs permission for this experience (uploads to the group have it). Hover, open and close must be fun and soft, never shrill or boring (owner request 2026-12-28; voices: `Exports/MapWork/ui_sounds.py`). Buttons and windows: `SoundController.Cue(name)` with `Config.Sounds.Cues`, one at a time; `Controllers.UISound` gives every button, `UIKit.Track`ed window and success/error notice its sound by itself, so never add clicks by hand (attribute `Silent` = none). Reward sounds only after the server confirmed, with a `Result` rank (owner request 2026-12-28).

**Motion and effects**
- Bobs and wags use accumulated phases (`phase += dt * speed`), never `sin(os.clock() * speed)` with a changing speed.
- Clients draw each mother cat as a copy in `Workspace.MotherCatShows`: animate the copy, not the server model.
- Avatars use AnimationConstraint joints: bend an arm through the joint's `Transform` in PreSimulation, not `Attachment0`.
- Moving previews go through `Shared.PreviewClock`. In a WorldModel move only a rigged cat's Root part, never `PivotTo` every frame.
- Honour `Glass.Calm` (reduced motion); never flash more than twice a second.
- Things that move every frame ask `Controllers.Pace` how often (phones and slow devices less); compare lag numbers only by switching one thing on and off in the same moment.
- `PointLight`s: cats about 0.1–0.15, boxes at most 0.5 (Divine 0.18), or white fur burns out.

## Cats and models

- Data: `Config.Cats` (gameplan §7). Cats from no box (`Config.ExclusiveCats`, `Mother_<Zone>`) are only in `Config.CatById`. Income: `Config.Income`, `Util.GetCatIncome`; call `Util.RefreshMothers` after changing a player's cats.
- Current cats are made in `Exports/ToonCats` (specs also in `FelineWork/cats.py`), imported with `CatImportKit.ImportFeline` and moved by `Shared.CatMotion`. Read the ToonCats entries in the history before rebuilding one; run `legs.py` and `tears.py` afterwards.
- `Shared.CatSkin.Apply(model, catType, mutation)` runs on every shown copy of a cat. A new cat that hatches needs Beach, Toucan, Gold, Diamond and Rainbow coats.
- A controller that shows other players' cats needs `SetOthersHidden`.
- New uploads go to the **group** (`creator.groupId` 708986528, owner decision); uploads to AEK543 get a 403. Create new SurfaceAppearances one by one, about 5 s apart.
- Never use a stretched `Ball` part: use a Block with a `SpecialMesh` (Sphere). Avoid coplanar faces and overlapping see-through parts. Faces must wind outward (Roblox draws only the front).
- Markings lie flush on the body; ear accessories stand upright on the outer edge of the ear; the only pink on a paw is the print on the sole. Check models in close-up screenshots, not by numbers alone.

## Playtests

- **They save to the owner's real save.** Before testing, note an older version id from `ListVersionsAsync` (store `PlayerData_v1`) with the same data; write it back afterwards while `Lock` is nil. Roblox keeps only about one version per hour, so the newest can be replaced by the playtest itself.
- A fresh `Lock` (under two minutes) means the owner is playing live: the playtest runs on a temporary save. A stale one from an earlier playtest does the same (0 Bells, no cats): stop, clear `Lock` with `UpdateAsync` only when `Data` is intact, restart.
- As a new player: set `Config.Data.StoreName` to a `TEMP_…` name, then set it back to `PlayerData_v1` and remove the test key.
- Server: `ServerStorage.StudioDebug:Invoke("<Service>", "<fn>", ...)`. `GetData` returns a copy; change a save with `("SetData", key, p, value)`. Client: `LocalPlayer.ClientDebug:Invoke("<Controller>", "<fn>", ...)`. MCP mouse clicks don't reach the game view.
- `execute_luau` has its own `require` cache on the client (changing Config there does nothing) and resets a Scriptable camera after each call: set the camera and take the screenshot in separate steps.
- `screen_capture` doesn't draw `AlwaysOnTop` BillboardGuis, and fails when another window covers Studio. `video_capture` stops after 30 s.
- A second person may edit in Team Create: check `Players` and what changed before overwriting models.

## Working style

- Build in the order in gameplan §15. Finish and playtest one step before the next.
- After a change: start a playtest, check `get_console_output` for errors, and `screen_capture` to verify visuals. Stop the playtest when done.
- Don't call `save_place` after every edit (each save makes a version). Save at the end of a finished step or when asked.
- When a design detail is unclear, check gameplan §13 (open questions) and ask the owner instead of inventing a rule. Record their answer in gameplan.md.
- **Keep this file short:** only rules and owner decisions that still apply. Versions, backups, asset ids and how something was built go in CLAUDE_HISTORY.md.
