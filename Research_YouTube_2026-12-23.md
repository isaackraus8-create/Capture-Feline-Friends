# What 120 YouTube videos say, and what it means for Capture Feline Friends

Made on 2026-12-23. Built so far: the box openings and fish catches (last section), idea 1 (measuring the first minutes), idea 3 (the seven-day gift) and idea 6 (the bonus for friends). Ideas 2 (next goal) and 4 (daily tasks) were declined by the owner. The rest is not built: prices, rewards and new systems are the owner's decision.

**How the videos were studied.** About 600 videos were found and 20 were picked per topic by views and fit. All 120 transcripts were downloaded and their key passages read (two were read in full). The videos were not watched from start to finish. The rare-pet and rare-fish cutscenes were studied from still frames, side by side. Numbers below are what the developers in the videos say, not measurements of our game.

## 1. The best GitHub tools for studying videos

| Tool | Good for | Used here |
|---|---|---|
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) (about 218K stars) | searching, view counts, small copies to look at frames | yes |
| [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) (about 8.8K stars) | the spoken text of any video, no key needed | yes |
| [mcp-server-youtube-transcript](https://github.com/kimtaeyoon83/mcp-server-youtube-transcript) | transcripts directly inside an assistant | no |
| [mcptube](https://github.com/0xchamin/mcptube) | a searchable library from transcripts and pictures | no |
| [mcp-video-analyzer](https://github.com/guimatheus92/mcp-video-analyzer) | key frames and on-screen text | no |

## 2. The ten things to do, most useful first

| # | Do this | Why | Owner decides |
|---|---|---|---|
| 1 | **Measure the first ten minutes.** Log each tutorial step, first box stolen, first cat hatched, first wheel, second zone as a funnel (`AnalyticsService:LogOnboardingFunnelStepEvent`). | Every retention video says: find the step where players leave before changing anything. We have no such events yet. | only a yes |
| 2 | **One goal always on screen** after the tutorial: "Next: Sunny Desert, 900 speed" with a bar; when it is nearly full, the next goal shows. | A far or unclear goal is among the top reasons for leaving early. | look and place |
| 3 | **A seven-day visit calendar** with day 7 visible from the start, and one missed day forgiven. | Most named reason to come back tomorrow. We have offline pay but no visit reward. | rewards |
| 4 | **Three small daily tasks** ("steal 3 boxes in Snowy Peaks", "catch 2 Rare fish", "feed your pet"). | They send players through systems they forgot, and give a session an end. | tasks, rewards |
| 5 | **Say exact times.** "A Divine box appears about once a day. Morning in 3:20" instead of "come back later". | A known time is a reason to return. Our rare boxes come at random moments, so only the morning and hatching times can be exact. | wording |
| 6 | **A small bonus for playing with friends** (about 10% per friend in the server) and an invite button. | Friends are the strongest reason to stay for weeks, and Roblox shows a game to friends of players. | size of the bonus |
| 7 | **A weekly rhythm:** one event every weekend with a countdown (double Gold, a "golden boxes" hour, a guest cat). | Games that die in a month stop giving news. A small event on a fixed day beats a big one at random. | events |
| 8 | **A starter pack** (cheap, one time, shown after the first hatch, never on joining). | The first purchase is the hardest; about 49 Robux is the common price. | price, content |
| 9 | **"Collect double" on the welcome-back window.** | Shown at the moment players see what they earned; the most repeated product in the money videos. | price |
| 10 | **Offer the missing Bells only on the third failed try.** | Players who meet a shop at every wall leave; those who tried three times want help. | price |

## 3. Topic by topic

### Game design
- A stranger must understand the game in ten seconds. Ours passes: steal a box, run from a giant cat.
- The first fun has to come before the first explanation. Our tutorial's first step is a steal: keep it that way, never add a text page before it.
- Collections, rare versions and an index carry most top simulators. We have all three (Cat Index, fish tab, Gold/Diamond/Rainbow/Beach/Toucan).
- Build for the weakest phone. New shows below switch off flashes and shaking for players who turned on "reduced motion".

### Retention
- Roblox's home page looks at 28 days: do people click, do they stay past the first minutes, how many days they come back, how long they play.
- Rough marks from developers: 20% back on day 1 is good and 30 to 40% is top; around 8% on day 7 is fine and 15% good; 10 to 15 minutes a session.
- What drives people away on day one: slow loading, a long intro, a shop in the first 30 seconds, walls of text, asking for a like on joining, a wall in progress around minute ten.
- For our game: watch how long the way from Cat Meadow to Sunny Desert takes a new player. The harder late zones are no problem for day one.

### Gameplay loops
- Three loops inside each other: 30 seconds (steal and escape), ten minutes (hatch, earn, buy a wheel), weeks (index, Mother Cats, islands). We have all three.
- Tension needs rest after it. Our night does exactly this.
- "Chains" beat plain loops: one activity gives what another one needs. Fishing feeds cats already; a chain back from cats to fishing (for example a pet that brings luck) would close the circle.
- Repeat with variation: each zone's Mother Cat could get one habit of her own later (one sleeps more lightly, one turns faster).

### UI design
- One thing per window is the biggest and first. Check: Shop (best wheel), welcome-back (the number), Hatch Now (the time saved).
- Buttons grow a little when touched, always by the same amount; numbers count up instead of jumping; every tap has a sound.
- Show information when it is needed. Our zone card that pops up on entering is the right idea.
- Never put anything under the jump button on phones, and never use color alone to tell rarities apart (we always write the name: keep it).

### Monetization
- Sell time and protection, not walls. Hatch Now, the hatching pass and wheel boosts already do this.
- Things bought again and again earn more than passes.
- Good additions to think about: gifts to friends, a server-wide boost with a countdown and the buyer's name, looks sold for a limited time (bats, rods, ferries).
- Always show the odds where Robux buy something random. We do.

### What makes a game fun
- "Juice": squash and stretch, a tiny freeze at the moment of impact, a shake, a flash, rising sounds. The openings and catches now use all of these.
- Anticipation is most of the fun: the seconds before you know. That is why the new shows hold back the cat.
- Choices with a price: which box to carry, when to run. Protect this in every later change.
- Let players skip anything they have seen. Every show has a Skip button.

## 4. Rare-pet and rare-fish cutscenes

Studied: Sol's RNG (Luminosity, Breakthrough, Equinox, Illusionary), Bubble Gum Simulator Infinity (Celestial, Void, Infinity), Pet Simulator 99 (Gargantuan), Fisch (Megalodon, Kraken, Leviathan). They share one recipe:

1. **A warning:** the screen's edges take on the rarity's color, the egg shakes.
2. **Silence:** a cut to black, one point of light.
3. **Another world:** the scene leaves the map for a place of its own (deep space, a white void, a night sky).
4. **Three steps up,** each bigger than the last, with a hard freeze picture in between.
5. **White-out.**
6. **Far too big:** the pet or fish fills the whole screen.
7. **The name slams in.**
8. **Back home** for the party: light, confetti, everybody looks.

How our shows use it is described in `gameplan.md` §13 ("shows in their own worlds").

## 5. The videos

### Roblox development and game design

- [How To Make A Popular Roblox Game](https://youtu.be/Le4QhC3dDGk) (AlvinBlox, 553,291 views)
- [Watch this before making ROBLOX Games](https://youtu.be/xnlaYLnCtFc) (waveshine, 600,670 views)
- [20 Game Dev Tips I Wish I Was Told Earlier](https://youtu.be/fqb9MfRqK9I) (Gambit, 508,498 views)
- [I Made a Successful Roblox Game to Prove It’s Not Luck](https://youtu.be/RIWPfMJyVhQ) (Zyonic, 480,731 views)
- [10 Stages of Roblox Game Development](https://youtu.be/ASr_I6inrzI) (Zilar, 426,880 views)
- [Here's Why Roblox Games Blow Up](https://youtu.be/Y93DRfB-Deo) (AlvinBlox, 311,869 views)
- [Why 99% Of Roblox Devs Fail](https://youtu.be/_-LugzuCA38) (SmartyRBX, 274,678 views)
- [The DO's and DON'Ts of Growing a Game... (Roblox)](https://youtu.be/rdWyuDEpGyk) (SmartyRBX, 274,377 views)
- [MISTAKES Beginner Roblox Developers make...](https://youtu.be/cYaLMo_I6NY) (Gamer M8, 218,954 views)
- [Avoid These 5 Roblox Dev Mistakes (They Cost Me Thousands)](https://youtu.be/f63stwpsaXw) (AlvinBlox, 191,368 views)
- [How To Make a Viral Roblox Game with NO ROBUX](https://youtu.be/_Sl0dpXjJPs) (Cencu, 157,740 views)
- [Before You Make Your Roblox Game, Study THIS First](https://youtu.be/N2FND74tgGE) (SmartyRBX, 109,664 views)
- [I Made 3 Viral Roblox Games in a Row (Here's What I Wish I Knew Sooner)](https://youtu.be/_JyiKfNNqls) (Tizzy RBLX, 105,824 views)
- [Making A Viral Roblox Game Is Easier Than You Think](https://youtu.be/kg_h09_x7no) (bubDEV, 97,560 views)
- [If I Started Roblox Dev Again, I'd Do This](https://youtu.be/FdKWeB1RYko) (AlvinBlox, 85,439 views)
- [Roblox Game Design Explained Like You're 5 Yrs Old](https://youtu.be/CRCcsYEB_6A) (Tizzy RBLX, 84,326 views)
- [My Approach To Making Roblox Games](https://youtu.be/zWeDpmrjhUM) (Yann, 63,639 views)
- [Roblox Game design DOESN'T make any sense](https://youtu.be/Nsc-36My0Do) (Aphazune, 62,387 views)
- [DON'T Make a Roblox Game Without Watching This First.](https://youtu.be/vemqKJ-5yRE) (SmartyRBX, 871,737 views)
- [Can I Make a Viral Roblox Game in 30 days?](https://youtu.be/QzqewJTNbh0) (AggeDev, 145,161 views)

### Player retention

- [How to Keep Players Engaged (Without Being Evil)](https://youtu.be/hbzGO_Qonu0) (Game Maker's Toolkit, 2,815,374 views)
- [Designing Addiction: The Twisted Psychology Of Game Design](https://youtu.be/K0M1PuQaE8s) (goukigod, 114,017 views)
- [How to Improve Your Roblox Game Stats FAST](https://youtu.be/HFcegpPPvpI) (Tizzy RBLX, 50,835 views)
- [The Design of Time: Understanding Human Attention and Economies of Engagement](https://youtu.be/gIrfxZ4KbOA) (GDC Festival of Gaming, 51,411 views)
- [What are retention metrics on Roblox?](https://youtu.be/LpAU6TheAZ4) (Roblox Creators, 38,122 views)
- [From Rational to Emotional: Designs that Increase Player Retention](https://youtu.be/_Hjm9LLSICg) (GDC Festival of Gaming, 35,602 views)
- [How to Improve EVERY Metric in Your Roblox Game](https://youtu.be/IBt7nGXE3hk) (Zyonic, 15,781 views)
- [How to ACTUALLY get Players in your ROBLOX Game](https://youtu.be/3BHo5a_OF5U) (waveshine, 258,787 views)
- [Why 90% of Roblox Games Never Get Players](https://youtu.be/xIBc5He_sy4) (MoseyTube77, 30,291 views)
- [How to ACTUALLY grow your Roblox game (No BS)](https://youtu.be/hetmWWDdQlg) (Psuedon, 21,712 views)
- [How I 5x'd My Roblox Game (And How You Can Too)](https://youtu.be/dqQJ17MD3MM) (Zwambozi, 17,768 views)
- [Why Players Leave Your Roblox Game in the First 3 Minutes.](https://youtu.be/8px0Q9J9v-4) (Nic devs, 9,787 views)
- [How to Find the EXACT Reason Your Roblox Game is Failing](https://youtu.be/e953Nvhpdjo) (RoyalDev, 8,878 views)
- [The Retention Playbook: Turning Players into Fans | RDC 2025](https://youtu.be/YgyfcMfxQcI) (Roblox, 8,356 views)
- [Onboarding Essentials](https://youtu.be/XfxbdKtSbOI) (Roblox Creators, 6,820 views)
- [How to Boost Mobile Game Retention - Mastering the FTUE Experience ( UI/UX )](https://youtu.be/5Q1PPJFkVQk) (Homa Academy, 6,555 views)
- [YOUR Roblox Game LOSES Players in 30 SECONDS (Here's Why)](https://youtu.be/wo-gtWQWPrk) (CuliRBLX, 6,026 views)
- [Retention Maxxing: Why Roblox Games Die in a Month](https://youtu.be/t5Q3XT1xYAc) (Masty, 5,772 views)
- [Returners and Retention - How to Win Back Lapsed Players](https://youtu.be/3LnrzbqX_Xc) (GDC Festival of Gaming, 10,440 views)
- [the entire roblox algorithm explained in 3 minutes](https://youtu.be/s0f09ivhir0) (rasdev, 67,608 views)

### Gameplay loops

- [How Games Use Feedback Loops](https://youtu.be/H4kbJObhcHw) (Game Maker's Toolkit, 1,187,312 views)
- [How Gameplay Loops Keep You Playing](https://youtu.be/Sk-nbAtIUko) (Adam Millard - The Architect of Games, 320,201 views)
- [Gameplay Loops Are Out, Chains Are In](https://youtu.be/6SYX17NzNqE) (Indie Game Clinic, 216,414 views)
- [Dear Game Developers, Stop Messing This Up!](https://youtu.be/yGhfUcPjXuE) (Jonas Tyroller, 985,871 views)
- [Mechanics Shaping Story - Re-examining the Core Gameplay Loop - Extra Credits](https://youtu.be/f5I6uo39ujQ) (Extra Credits, 187,721 views)
- [What are loops in game design? - Loops - Game Design Theory](https://youtu.be/PMj8Q4ViKzs) (Game Design with Michael, 110,696 views)
- [Core Game Loops](https://youtu.be/aDE69s3pp7M) (Timothy Cain, 91,976 views)
- [Core loops - Simple Game Design](https://youtu.be/B2Ut-LH8ai8) (Matthew Palaje, 79,736 views)
- [How (and Why) to Design for "Repetition With Variety"](https://youtu.be/Jqh7SVpMR1o) (Indie Game Clinic, 77,374 views)
- [How To Design a Gameplay Loop](https://youtu.be/wTbSrOexWZU) (Apox Fox, 62,636 views)
- [Getting The Game Loop Right](https://youtu.be/lW6ZtvQVzyg) (Vittorio Romeo, 52,495 views)
- [What's a core loop on Roblox?](https://youtu.be/gkFKF9A-snY) (Roblox Creators, 41,354 views)
- [Go from Ideas to Gameplay using Gameplay Loops](https://youtu.be/MIMMJ4xHYR8) (Game Design with Michael, 38,454 views)
- [Analytical Game Design: Core Loops, Compulsion Loops](https://youtu.be/9SLxpCVnrFI) (Make School, 10,768 views)
- [Defining the Core Gameplay Loop of your Game | Critical Thought](https://youtu.be/-kIwf-dNXr0) (Game Wisdom, 8,969 views)
- [What are “Game Loops”? Explained with Music!](https://youtu.be/4T2Ok650IGs) (Indie Game Clinic, 8,341 views)
- [How Cyberpunk 2077 built the PERFECT gameplay loop](https://youtu.be/un7_ljz4LJM) (WireMagician, 473,923 views)
- [The Design Principle That Separates Good Games From Great Ones](https://youtu.be/uuc6DRe4U4Q) (Game Design Library, 130,315 views)
- [Developing 'Hi-Fi RUSH' Backwards and Finding Our Positive Gameplay Loop](https://youtu.be/pG4UxqRMNX0) (GDC Festival of Gaming, 78,523 views)
- [How we designed the Gameloop of our Indie Game! ⋆ ⁺₊ || GOLEMBERT Devlog #04](https://youtu.be/irMiPwLefwg) (Studio Firlefanz, 13,576 views)

### UI design

- [world's shortest UI/UX design course](https://youtu.be/wIuVvCuiJhU) (Juxtopposed, 2,230,742 views)
- [The Power of Video Game HUDs](https://youtu.be/4Bv45aPMGyI) (Game Maker's Toolkit, 1,056,402 views)
- [So You Wanna Make Games?? | Episode 9: User Interface Design](https://youtu.be/sc3h5JXtIzw) (Riot Games, 551,037 views)
- [Essential UI Tips & Tricks | Roblox Studio](https://youtu.be/9kuWl_t1AOE) (Stewiepfing, 328,500 views)
- [4 Foundational UI Design Principles | C.R.A.P.](https://youtu.be/uwNClNmekGU) (Jesse Showalter, 317,417 views)
- [Inventory UX Design - How Zelda, Resident Evil, and Doom Make Great Game Menu UX](https://youtu.be/5_3BUU9ZmNo) (Design Doc, 313,458 views)
- [How Battlegrounds Make Their UI | Roblox Studio](https://youtu.be/oQx33UrIjEA) (Ludius, 255,076 views)
- [Make Your Roblox UI Look 10x Better](https://youtu.be/F6AtQKo3uIY) (Develuper, 210,524 views)
- [How Modern Roblox UI Actually Works](https://youtu.be/Ezk3vEOvv8o) (Leif, 196,839 views)
- [Making Good UI is EASY, People Are Just Lazy](https://youtu.be/ZTzUHfMeYKA) (ByteBlox, 181,568 views)
- [The Art of Game UI - Good VS Boring](https://youtu.be/dL152bMdK0k) (Angelikatosh, 142,145 views)
- [How To Fail At UI](https://youtu.be/ONBqAZ9KuLk) (Artindi, 112,962 views)
- [The Greatest Cartoony UI Tutorial on Roblox (w/ Figma)](https://youtu.be/z16zs2v-FNI) (Kek, 112,091 views)
- [Fortnite UX Designer Breaks Down Fortnite's UI / UX | Ars Technica](https://youtu.be/4DE_4HUX94E) (Ars Technica, 105,891 views)
- [Make Your UI Feel 10x Times Better With ANIMATIONS](https://youtu.be/8pJGBz-J75w) (Develuper, 68,983 views)
- [How To Improve Your UI In Roblox Studio](https://youtu.be/RPqIm0I_gsw) (Kingkade 3D, 54,236 views)
- [10 Cool UI/UX Mechanics in Games](https://youtu.be/d640TphrQYQ) (Game Design Library, 50,188 views)
- [Bridging the Gap Between UX Principles and Game Design](https://youtu.be/73Pqsk74Jc0) (GDC Festival of Gaming, 49,945 views)
- [Game UI Design Explained in 4 minutes](https://youtu.be/Xo5mzi3j204) (ZeDrake, 45,880 views)
- [5 Small Changes That Make Your Roblox Game Feel WAY Better](https://youtu.be/--rrTz9qObY) (Silme, 40,103 views)

### Monetization

- [My Roblox Game Makes $119,300/mo (38K CCU, here's how)](https://youtu.be/LZOohZHsJus) (Tizzy RBLX, 502,336 views)
- [Make MORE ROBUX Without More Players in Your Game](https://youtu.be/roPPOtfCnIw) (DMiner, 140,699 views)
- [4 Ways to Earn REAL Money With Roblox Development (Passive Income Methods)](https://youtu.be/59AbBgxhfTA) (SmartyRBX, 159,309 views)
- [How My 100 Player AI Roblox Game Made 2,000,000 Robux (NO BULLSH*T)](https://youtu.be/KoGT6LokHBE) (Tap, 457,313 views)
- [My Roblox game makes $28,910/mo, here's what I learned...](https://youtu.be/EZzztgpSaTU) (Tizzy RBLX, 68,408 views)
- [My Roblox Game Makes $12,535/mo (3K CCU, Here's How)](https://youtu.be/a170E9klbP4) (MoseyTube77, 58,685 views)
- [How Much Robux My Small Roblox Studio Earned in 1 Month from 3 Games!](https://youtu.be/Me71LLo6QRk) (UnLucky Studio, 50,372 views)
- [My Roblox Game Made $43,292 (Here's Exactly How to Monetize Yours)](https://youtu.be/-PoyiiGhoNo) (MoseyTube77, 47,440 views)
- [Top 5 Ways to MONETIZE Your Roblox Game!](https://youtu.be/5uXLixtTgJM) (RoBuilder, 45,915 views)
- [My Roblox Game Makes $54,162/mo, here's how](https://youtu.be/4vuXAQt0PuQ) (VuukStudios, 44,339 views)
- [Roblox Game Monetization Explained Like You're 5](https://youtu.be/zoz3PSMqets) (Tizzy RBLX, 40,996 views)
- [How to Monetize Your Roblox Game](https://youtu.be/EhshrLa__h4) (Zyonic, 39,086 views)
- [How Much Money Does a Roblox Game Actually Make?](https://youtu.be/2Q4NqQikzsY) (VuukStudios, 35,261 views)
- [How Much Your Roblox Game Will Make at 10 to 10,000 CCU](https://youtu.be/bS-DRdCfLKo) (Zyonic, 31,123 views)
- [This Roblox game earned $25,000,000 robux in a month](https://youtu.be/zgq6L4ZzCHs) (BruceDevs, 28,552 views)
- [How Much a 100 CCU Roblox Game ACTUALLY Makes](https://youtu.be/YZxuy0jx_eQ) (CuliRBLX, 27,343 views)
- [my roblox game makes me $8k a month and i don't touch it](https://youtu.be/6rNer7ybunU) (Alex Builds Games, 24,822 views)
- [How much I make from a 40,000 CCU game](https://youtu.be/rmuK_o0gxW0) (Alex Builds Games, 85,954 views)
- [How Much Money Can You Actually Make From Roblox Games?](https://youtu.be/JG37MoDpOTw) (MoseyTube77, 21,543 views)
- [I Made a FREE Troll UI System That Actually Makes You Robux!](https://youtu.be/ioCNvtt8Aw8) (D42busy, 24,356 views)

### What makes a game fun

- [Secrets of Game Feel and Juice](https://youtu.be/216_5nu4aVQ) (Game Maker's Toolkit, 1,138,818 views)
- [Juice it or lose it - a talk by Martin Jonasson & Petri Purho](https://youtu.be/Fy0aCDmgnxg) (grapefrukt, 625,968 views)
- [Progression Systems - How Good Games Avoid Skinner Boxes - Extra Credits](https://youtu.be/S5camMoNw-o) (Extra Credits, 1,320,443 views)
- [What Makes A Game Replayable?](https://youtu.be/AX_59mS8mr0) (Design Doc, 519,620 views)
- [What Makes a Good Level Up System?](https://youtu.be/Ae_zvm0-CQU) (Design Doc, 586,899 views)
- [WIRED by Design: A Game Designer Explains the Counterintuitive Secret to Fun](https://youtu.be/78rPt0RsosQ) (WIRED, 357,295 views)
- [How to make your game 2X as fun! - (In No Time.)](https://youtu.be/plj09H-aLOk) (Jonas Tyroller, 348,077 views)
- [why 22 million people are addicted to this 'boring' roblox game](https://youtu.be/5WQHP7BnQ9M) (blabverse, 570,914 views)
- [How This Roblox Game Keeps You ADDICTED](https://youtu.be/I9eyeEG6dpc) (Duckable, 188,982 views)
- [The Trick To Instantly Make Your Game FUN](https://youtu.be/U0a-IE5xawo) (Thomas Brush, 152,118 views)
- [What Makes a Good Game? | Eric Zimmerman | TED](https://youtu.be/vfbNzpd6cIw) (TED, 137,120 views)
- [What Makes a Game Cozy? ~ Design Doc](https://youtu.be/g4yT-uAUcSA) (Design Doc, 133,243 views)
- [How To Think Like A Game Designer](https://youtu.be/iIOIT3dCy5w) (Game Maker's Toolkit, 1,027,585 views)
- [5 Principles of Game Design](https://youtu.be/pF2LGYVRCwI) (Field of View: The Art of Game Design, 195,111 views)
- [So You Wanna Make Games?? | Episode 10: Game Design](https://youtu.be/yYYtBFSxoCg) (Riot Games, 252,651 views)
- [They Made This Roblox Game TOO ADDICTIVE..](https://youtu.be/QaQN6j3Es4U) (Foltyn, 1,933,735 views)
- [Why Roblox Games Became Slop (From a Roblox Dev)](https://youtu.be/w84RkabVjeg) (AwesomeDev, 1,353,650 views)
- [The Secret To Making Your Roblox Game FUN! (Game Design)](https://youtu.be/gc7K98RlOik) (SmartyRBX, 63,344 views)
- [Exploration in Games - Four Ways Players Discover Joy - Extra Credits](https://youtu.be/FE7lDFAcb4Y) (Extra Credits, 543,957 views)
- [Why Are Permanent Death Games so Addicting?](https://youtu.be/gq1CxnhvRlY) (morality, 457,441 views)
