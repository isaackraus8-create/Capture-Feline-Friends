# Cat redesign: inventory and designs

84 cats in the collection and 6 Mother Cats. Names, rarities, biomes, weights and Bells are unchanged. Weight and Bells per second are the game's own formulas (lightest – heaviest of the rarity).

**Look updated 2026-12-22:** the cats are now simple cartoon models built by `Exports/ToonCats` (gameplan §13 "cartoon cats"). The identities below (breed, markings, accessories, rarity) still hold; the triangle-heavy models they describe are the old ones. Fins and fangs were redone the same day (`acc.py`).

First built by `Exports/FelineWork` (Blender, headless). Every cat has its own body: the *age tier* sets how grown it is, then the species changes legs, head, ears, fur, tail and proportions.

## Cat Meadow

| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |
|---|---|---|---|---|---|---|---|
| Clover Kitten | Common | 0.3 – 1.5 | 1 – 5 | Kitten | silver-tabby domestic kitten | stripes | collar |
| Daisy Kitten | Common | 0.3 – 1.5 | 1 – 5 | Kitten | ragdoll kitten | colour points | collar, ear flower |
| Pebble Kitten | Common | 0.3 – 1.5 | 1 – 5 | Kitten | munchkin British shorthair | speckles | collar |
| Buttercup Kitten | Uncommon | 2 – 5 | 6 – 15 | Young | golden longhair kitten | stripes, mane | collar, ear flower |
| Moss Kitten | Uncommon | 2 – 5 | 6 – 15 | Young | Norwegian forest kitten | stripes, patches | ear flower, bow |
| Fern Cat | Rare | 4 – 7 | 38 – 66 | Young | jungle cat | flank pictures | collar, leafy ear tufts |
| Acorn Cat | Rare | 4 – 7 | 38 – 66 | Young | Maine coon with a squirrel's tail | stripes, mane | collar |
| Honeybee Cat | Epic | 6 – 10 | 230 – 383 | Adult | tiger-striped bumblebee | stripes, mane | collar, wings, antennae |
| Wildflower Cat | Epic | 6 – 10 | 230 – 383 | Adult | Turkish Angora | patches, flank pictures | flower wreath, ear flower, leafy tail tip |
| Monarch Cat | Legendary | 9 – 14 | 1408 – 2191 | Adult | tiger | stripes | collar, wings |
| Thorn Shadow (retired) | Secret | 20 – 30 | 324K – 486K | Apex | black panther grown over with thorns | rosettes, glowing veins | flower wreath, back crystals, leg crystals, crystal tail tip |
| Petal Spirit (retired) | Eternal | 30 – 45 | 2.0M – 3.0M | Apex | blossom longhair | flowing waves, flank pictures | wings, orbiting pieces, flower wreath |
| Garden Angel (retired) | Divine | 45 – 70 | 12.2M – 18.9M | Apex | serval | spots | wings, halo, flower wreath |

**Mother Cat:** forest wildcat queen; stripes; wears flower wreath, ear flower, leafy tail tip.

## Sunny Desert

| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |
|---|---|---|---|---|---|---|---|
| Sandstone Cat | Common | 0.3 – 1.5 | 8 – 40 | Kitten | caracal kitten | stone layers | collar |
| Dune Cat | Common | 0.3 – 1.5 | 8 – 40 | Kitten | sand cat | flowing waves | scarf |
| Cactus Cat | Common | 0.3 – 1.5 | 8 – 40 | Kitten | kodkod | flank pictures, speckles | collar, ear flower |
| Sphinx Cat | Uncommon | 2 – 5 | 52 – 130 | Young | sphynx: no fur at all | colour points, stone layers, flank pictures | collar, earring, anklets |
| Mirage Cat | Uncommon | 2 – 5 | 52 – 130 | Young | the concept's Desert Mirage: a lean desert ocelot | stripes, flowing waves | scarf, gold pendants |
| Scorpion Cat | Rare | 4 – 7 | 338 – 592 | Young | wildcat with a scorpion's tail | stripes | collar, stinger |
| Sandstorm Cat | Rare | 4 – 7 | 338 – 592 | Young | Pallas's cat | flowing waves, speckles | scarf |
| Sunstone Cat | Epic | 6 – 10 | 2197 – 3662 | Adult | puma | patches, flank pictures | collar, forehead gem |
| Pharaoh Cat | Epic | 6 – 10 | 2197 – 3662 | Adult | Egyptian Mau | spots, tear lines | anklets, royal headcloth, broad collar |
| Topaz Cat | Legendary | 9 – 14 | 14K – 22K | Adult | cheetah | spots, tear lines | collar, forehead gem, glowing tail tip |
| Sphinx Shadow (retired) | Secret | 20 – 30 | 3.9M – 5.9M | Apex | black caracal | stone layers, flank pictures | shadow wisps, royal headcloth, broad collar |
| Oasis Spirit (retired) | Eternal | 30 – 45 | 25.5M – 38.2M | Apex | serval of the oasis | spots, flowing waves | collar, orbiting pieces, flower wreath |
| Sun Angel (retired) | Divine | 45 – 70 | 165.7M – 257.7M | Apex | sun lion | flank pictures, mane | wings, halo, forehead gem |

**Mother Cat:** caracal; colour points, stone layers, tear lines; wears earring, scarf, anklets, gold pendants.

## Snowy Peaks

| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |
|---|---|---|---|---|---|---|---|
| Snowball Cat | Uncommon | 2 – 5 | 280 – 700 | Young | round white Persian cross | flank pictures | collar |
| Alpine Cat | Uncommon | 2 – 5 | 280 – 700 | Young | bobcat | spots | collar |
| Blizzard Cat | Uncommon | 2 – 5 | 280 – 700 | Young | Siberian | flowing waves, mane | scarf |
| Frost Cat | Rare | 4 – 7 | 1960 – 3430 | Young | Turkish van | patches | scarf |
| Glacier Cat | Rare | 4 – 7 | 1960 – 3430 | Young | Russian blue | gem facets, glowing veins, patches | collar, shoulder crystals |
| Icicle Cat | Epic | 6 – 10 | 14K – 23K | Adult | slender Oriental | stripes | collar, crystal tail tip, crystal ear tips, icicles |
| Arctic Lynx | Epic | 6 – 10 | 14K – 23K | Adult | lynx | spots | collar |
| Sapphire Cat | Legendary | 9 – 14 | 96K – 149K | Adult | blue panther | rosettes, flank pictures | collar, earring, anklets |
| Aurora Cat | Legendary | 9 – 14 | 96K – 149K | Adult | clouded leopard under the northern lights | rosettes, flowing waves, speckles | collar, glowing spots |
| Crystal Snow Cat | Mythic | 13 – 18 | 672K – 931K | Majestic | snow leopard | rosettes | forehead gem, back crystals, crystal tail tip, icicles |
| Blizzard Shadow (retired) | Secret | 20 – 30 | 32.9M – 49.4M | Apex | black snow leopard | rosettes, flowing waves, mane | shoulder crystals, sabre teeth, shadow wisps |
| Icicle Spirit (retired) | Eternal | 30 – 45 | 230.6M – 345.9M | Apex | ice lynx-serval | stripes, gem facets | tiara, orbiting pieces, leg crystals, crystal tail tip, icicles |
| Snow Angel (retired) | Divine | 45 – 70 | 1.6B – 2.5B | Apex | white longhair | flank pictures, mane | wings, halo, tiara |

**Mother Cat:** snow leopard; rosettes; wears scarf.

## Coral Lagoon

| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |
|---|---|---|---|---|---|---|---|
| Seafoam Cat | Rare | 4 – 7 | 8438 – 15K | Young | curly Selkirk | flowing waves | collar, shell |
| Tidepool Cat | Rare | 4 – 7 | 8438 – 15K | Young | fishing cat | spots, patches | collar, starfish |
| Kelp Cat | Rare | 4 – 7 | 8438 – 15K | Young | margay | rosettes | collar, kelp-like fronds |
| Coral Cat | Epic | 6 – 10 | 63K – 105K | Adult | coral caracal | flank pictures | collar, back crystals, coral branches |
| Starfish Cat | Epic | 6 – 10 | 63K – 105K | Adult | peach shorthair with fins | flank pictures | fins, tail fin, starfish |
| Pearl Cat | Legendary | 9 – 14 | 475K – 738K | Adult | chinchilla Persian | mane | tiara, anklets, pearls |
| Angelfish Cat | Legendary | 9 – 14 | 475K – 738K | Adult | striped serval with sail fins | stripes | collar, fins, tail fin |
| Jellyfish Cat | Mythic | 13 – 18 | 3.6M – 4.9M | Majestic | ocelot-build with a jellyfish bell coat | rosettes | forehead gem, glowing spots, tail tentacles, kelp-like fronds |
| Ocean Opal Cat | Mythic | 13 – 18 | 3.6M – 4.9M | Majestic | Turkish Angora, opal coat | stripes, glowing veins | collar, tail fin, forehead gem, gems in the coat |
| Abyss Cat | Cosmic | 17 – 24 | 26.7M – 37.7M | Majestic | deep-sea panther | rosettes | fins, sabre teeth, glowing spots, glowing tail tip |
| Lantern Leviathan | Secret | 20 – 30 | 200.2M – 300.3M | Apex | sabre-toothed sea monster | stripes, gem facets, glowing veins, mane | fins, tail fin, sabre teeth, glowing spots, anglerfish lantern |
| Abyss Shadow (retired) | Secret | 20 – 30 | 200.2M – 300.3M | Apex | lean deep-sea panther | stripes, glowing veins | fins, sabre teeth, shadow wisps, tail tentacles |
| Pearl Spirit (retired) | Eternal | 30 – 45 | 1.5B – 2.3B | Apex | Persian longhair | flowing waves | tiara, orbiting pieces, anklets, pearls |
| Mermaid Angel (retired) | Divine | 45 – 70 | 11.3B – 17.5B | Apex | maned mermaid cat | gem facets, mane | wings, halo, tail fin, pearls, shell |

**Mother Cat:** fishing cat; spots, flowing waves; wears fins, tail fin, pearls, starfish.

## Crystal Garden

| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |
|---|---|---|---|---|---|---|---|
| Citrine Cat | Rare | 4 – 7 | 26K – 45K | Young | Abyssinian | gem facets | collar, forehead gem, back crystals |
| Amethyst Cat | Epic | 6 – 10 | 205K – 341K | Adult | crystal bobcat | spots, gem facets | collar, back crystals |
| Ruby Cat | Epic | 6 – 10 | 205K – 341K | Adult | jaguarundi | gem facets | collar, back crystals, shoulder crystals, crystal tail tip, bow |
| Emerald Cat | Legendary | 9 – 14 | 1.6M – 2.5M | Adult | ocelot | rosettes | collar, earring, anklets, forehead gem |
| Opal Cat | Legendary | 9 – 14 | 1.6M – 2.5M | Adult | Turkish Angora | patches | collar, forehead gem, gems in the coat |
| Moonstone Cat | Legendary | 9 – 14 | 1.6M – 2.5M | Adult | silver Oriental | glowing veins, colour points, flank pictures | collar, earring, glowing spots, glowing tail tip |
| Diamond Cat | Mythic | 13 – 18 | 13.1M – 18.1M | Majestic | white tiger cut from diamond | stripes, gem facets | collar, forehead gem, shoulder crystals, crystal tail tip, crystal ear tips |
| Celestite Cat | Mythic | 13 – 18 | 13.1M – 18.1M | Majestic | winged Oriental longhair | flowing waves, gem facets | wings, tiara, orbiting pieces, leg crystals |
| Obsidian Cat | Cosmic | 17 – 24 | 104.9M – 148.0M | Majestic | black jaguar | rosettes, gem facets, glowing veins | forehead gem, back crystals, shoulder crystals, sabre teeth |
| Cosmic Crystal Cat | Cosmic | 17 – 24 | 104.9M – 148.0M | Majestic | clouded leopard, galaxy coat | speckles | orbiting pieces, back crystals, crystal tail tip, crystal crest |
| Void Geode Cat | Secret | 20 – 30 | 838.9M – 1.3B | Apex | the concept's Crystal Lion, in the geode's own violet | gem facets, glowing veins, mane | orbiting pieces, back crystals, shoulder crystals, leg crystals, crystal tail tip, cheek crystals, crystal crest |
| Everprism Cat | Eternal | 30 – 45 | 6.7B – 10.1B | Apex | cheetah-lion mix cut from prism crystal | gem facets, mane | wings, orbiting pieces, leg crystals, crystal tail tip, crystal crest, gems in the coat |
| Onyx Shadow (retired) | Secret | 20 – 30 | 838.9M – 1.3B | Apex | black tiger | stripes, gem facets | collar, leg crystals, crystal crest, shadow wisps |
| Prism Spirit (retired) | Eternal | 30 – 45 | 6.7B – 10.1B | Apex | serval | stripes | collar, orbiting pieces, forehead gem, crystal ear tips |
| Radiant Angel (retired) | Divine | 45 – 70 | 53.7B – 83.5B | Apex | crystal-winged lioness | gem facets, flank pictures, mane | wings, halo, forehead gem, back crystals |

**Mother Cat:** crystal lynx; spots, mane; wears forehead gem, back crystals, shoulder crystals, crystal tail tip.

## Cat Castle

| Cat | Rarity | Weight (kg) | Bells/s | Tier | Based on | Markings | Accessories |
|---|---|---|---|---|---|---|---|
| Duchess Cat | Epic | 6 – 10 | 614K – 1.0M | Adult | ragdoll | colour points, mane | cape, tiara, pearls |
| Knight Cat | Epic | 6 – 10 | 614K – 1.0M | Adult | European wildcat | stripes | armour |
| Royal Rose Cat | Epic | 6 – 10 | 614K – 1.0M | Adult | Birman | colour points, flank pictures | collar, anklets, flower wreath |
| Royal Persian | Legendary | 9 – 14 | 5.2M – 8.1M | Adult | flat-faced Persian | stripes, mane | collar, crown |
| Golden Lion Cat | Legendary | 9 – 14 | 5.2M – 8.1M | Adult | lion | mane | collar, anklets, forehead gem |
| King Whiskers | Legendary | 9 – 14 | 5.2M – 8.1M | Adult | big ginger tom | stripes | crown, cape |
| Queen Celestia | Mythic | 13 – 18 | 44.4M – 61.4M | Majestic | snow lioness | flank pictures | cape, tiara, anklets, pearls |
| Imperial Cat | Mythic | 13 – 18 | 44.4M – 61.4M | Majestic | black tiger | stripes | earring, crown, anklets, broad collar |
| Celestial Sovereign | Cosmic | 17 – 24 | 377.1M – 532.4M | Majestic | maned star leopard | flank pictures, speckles, mane | crown, cape, orbiting pieces |
| Eternal Monarch | Cosmic | 17 – 24 | 377.1M – 532.4M | Majestic | white-gold lion | flank pictures, mane | crown, cape, wings, anklets |
| Midnight King | Secret | 20 – 30 | 3.2B – 4.8B | Apex | royal maned wildcat | stripes | crown, cape, anklets |
| Shadow Knight | Secret | 20 – 30 | 3.2B – 4.8B | Apex | sabre-toothed panther | stripes, glowing veins | back crystals, armour, sabre teeth, shadow wisps |
| Timeless Empress | Eternal | 30 – 45 | 27.2B – 40.9B | Apex | winged longhair empress | flowing waves, flank pictures, mane | cape, wings, halo, tiara, anklets, broad collar |
| Phantom Shadow (retired) | Secret | 20 – 30 | 3.2B – 4.8B | Apex | longhaired panther | flowing waves | crown, cape, shadow wisps |
| Ghost Spirit (retired) | Eternal | 30 – 45 | 27.2B – 40.9B | Apex | pale longhair | flowing waves, colour points | collar, tiara, orbiting pieces, shadow wisps |
| Holy Angel (retired) | Divine | 45 – 70 | 231.6B – 360.3B | Apex | white lion | mane | wings, halo, tiara, anklets |

**Mother Cat:** royal black panther; rosettes, mane; wears crown, cape, anklets.

Retired cats no longer drop and are hidden from the Index, but players may still own them, so they are redesigned too.
