---
tags: [design, items]
game: "Real or Fake"
date: 2026-12-29
status: all 94 models built, 61 in the game, 33 wait as weekly drops
---
# Real or Fake: Item List
Back to [[Game Plan]] · Look → [[Style Guide]] · Done and left → [[Change Log - Real or Fake]]

**94 items in 20 families,** each built from photos of a real collectible, with its own name and its own signs. Every model has studs, moves a little and has a fake version. 61 are for launch, the other 33 come as seven weekly drops: teddies, cameras, watches, crowns, instruments, coins, trains. Items 48 to 94 were modeled in Blender on 2026-12-29 (`Art/Blender Models`), and they get the same studs as the others.

**A beginner does not meet all of them at once.** The seven new families of the launch come to your counter with your shop level, the window BIGGER SHOP says which. Stalls, auction and Fake of the Day have everything from the start.

| Family | Common | Rare | Epic | Legendary | Mythic | Total | When |
|---|---|---|---|---|---|---|---|
| Robots | 1 | 1 | 1 | 1 | 1 | 5 | launch |
| Cards | 1 | 1 | 1 | 1 | 1 | 5 | launch |
| Sneakers | 2 | 1 | 1 | 1 | 1 | 6 | launch |
| Cars | - | - | 2 | 4 | 1 | 7 | launch |
| Ducks | 2 | 1 | 1 | 1 | - | 5 | launch |
| Handheld games | 2 | 1 | 1 | 1 | - | 5 | launch |
| Phones | 1 | 1 | 1 | 1 | - | 4 | launch, customers from shop level 2 |
| Figures | 1 | 1 | 1 | 1 | - | 4 | launch, customers from shop level 2 |
| Music | 1 | 1 | 1 | 1 | - | 4 | launch, customers from shop level 3 |
| Treasures | 1 | - | 1 | 1 | 1 | 4 | launch, customers from shop level 3 |
| Consoles | 1 | 1 | 1 | 1 | - | 4 | launch, customers from shop level 4 |
| Space | 1 | 1 | 1 | 1 | - | 4 | launch, customers from shop level 4 |
| Fossils | 1 | 1 | 1 | - | 1 | 4 | launch, customers from shop level 5 |
| Teddies | 1 | 1 | 1 | 1 | 1 | 5 | drop 1 |
| Cameras | 1 | 1 | 1 | 1 | 1 | 5 | drop 2 |
| Watches | 1 | 1 | 2 | 1 | 1 | 6 | drop 3 |
| Crowns | 1 | 1 | 1 | 1 | 1 | 5 | drop 4 |
| Instruments | 1 | 1 | 1 | - | 1 | 4 | drop 5 |
| Coins | 1 | 1 | 1 | - | 1 | 4 | drop 6 |
| Trains | 1 | 1 | 1 | 1 | - | 4 | drop 7 |
| **All** | **22** | **18** | **22** | **20** | **12** | **94** | 61 at launch |

**How a drop works (built 2026-12-25):**
1. Write its date into `Config.DROPS` in `Studio/Game/Shared/Config.luau`, for example `date = "2027-01-15"`. The dates have to go up from line to line.
2. **Publish the game some days before this date.** The date is part of the published code. A server that started earlier does not know it.
3. The rest comes by itself. At midnight UTC of that day the family comes into the game, on every server at once. Customers bring it, the stalls sell it, the Guidebook has its new pages. Everybody gets a message, and for one week the newspaper starts with NEW: TEDDIES!

## 1. All items
| # | Item | Family | Level | Normal price | Where it comes from |
|---|---|---|---|---|---|
| 1 | **Boltbot** | Robots | Common | 200 | customers, stalls |
| 2 | **Winklo** | Cards | Common | 200 | customers, stalls |
| 3 | **Sky Hoopster 1** | Sneakers | Common | 200 | customers, stalls |
| 4 | **Aibark** | Robots | Rare | 800 | customers, daily special place, auction |
| 5 | **Splashtle** | Cards | Rare | 800 | customers, daily special place, auction |
| 6 | **Yeti 350** | Sneakers | Rare | 800 | customers, daily special place, auction |
| 7 | **Grimjaw** | Robots | Epic | 3,000 | customers, daily special place, auction |
| 8 | **Blazard** | Cards | Epic | 3,000 | customers, daily special place, auction |
| 9 | **Timberlog** | Sneakers | Epic | 3,000 | customers, daily special place, auction |
| 10 | **Golden Boltbot** | Robots | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 11 | **Midnight Lotus** | Cards | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 12 | **Dasher Wings** | Sneakers | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 13 | **Machino Man** | Robots | **Mythic** | 40,000 | **only** the special item at the auction |
| 14 | **Winklo Painter** | Cards | **Mythic** | 40,000 | **only** the special item at the auction |
| 15 | **Nite Mag** | Sneakers | **Mythic** | 40,000 | **only** the special item at the auction |
| 16 | **Mustank** | Cars | Epic | 3,000 | customers, daily special place, auction |
| 17 | **Manxter** | Cars | Epic | 3,000 | customers, daily special place, auction |
| 18 | **Velocari 250** | Cars | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 19 | **Bugnotti Noir** | Cars | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 20 | **Seagull 300** | Cars | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 21 | **Rolls-Choice Zero** | Cars | **Mythic** | 40,000 | **only** the special item at the auction |
| 22 | **Ruba Duck** | Ducks | Common | 200 | customers, stalls |
| 23 | **Captain Duckworth** | Ducks | Common | 200 | customers, stalls |
| 24 | **Floaty '92** | Ducks | Rare | 800 | customers, daily special place, auction |
| 25 | **Disco Ducky** | Ducks | Epic | 3,000 | customers, daily special place, auction |
| 26 | **Theodore 1902** | Teddies | Common | 200 | customers, stalls |
| 27 | **Farnel Flyer** | Teddies | Rare | 800 | customers, daily special place, auction |
| 28 | **Build-It Bear** | Teddies | Epic | 3,000 | customers, daily special place, auction |
| 29 | **Beany Princess** | Teddies | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 30 | **Snappo** | Cameras | Common | 200 | customers, stalls |
| 31 | **Nikonaut** | Cameras | Rare | 800 | customers, daily special place, auction |
| 32 | **Rolliflip** | Cameras | Epic | 3,000 | customers, daily special place, auction |
| 33 | **Hasselblast** | Cameras | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 34 | **Bleepo** | Handheld games | Common | 200 | customers, stalls |
| 35 | **Tamagotcha** | Handheld games | Common | 200 | customers, stalls |
| 36 | **Bleepo Grape** | Handheld games | Rare | 800 | customers, daily special place, auction |
| 37 | **Game & Clock** | Handheld games | Epic | 3,000 | customers, daily special place, auction |
| 38 | **Walthum** | Watches | Rare | 800 | customers, daily special place, auction |
| 39 | **Rollo Submarino** | Watches | Epic | 3,000 | customers, daily special place, auction |
| 40 | **Royal Acorn** | Watches | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 41 | **Patrick Grandmaster** | Watches | **Mythic** | 40,000 | **only** the special item at the auction |
| 42 | **Tin Crown of Lombardo** | Crowns | Rare | 800 | customers, daily special place, auction |
| 43 | **Empress Eugenia** | Crowns | Epic | 3,000 | customers, daily special place, auction |
| 44 | **Nine Dragon Crown** | Crowns | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 45 | **Henry's Lost Crown** | Crowns | **Mythic** | 40,000 | **only** the special item at the auction |
| 46 | **Bugnotti Charon** | Cars | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 47 | **Grand Sekai** | Watches | Epic | 3,000 | customers, daily special place, auction |
| 48 | **Chuckster 70** | Sneakers | Common | 200 | customers, stalls |
| 49 | **Swarduckski** | Ducks | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 50 | **Steifton Louie** | Teddies | **Mythic** | 40,000 | **only** the special item at the auction |
| 51 | **Leikah Null** | Cameras | **Mythic** | 40,000 | **only** the special item at the auction |
| 52 | **Swytch Neon** | Handheld games | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 53 | **Cassio F-19** | Watches | Common | 200 | customers, stalls |
| 54 | **Burger Crown** | Crowns | Common | 200 | customers, stalls |
| 55 | **Nokio 3310** | Phones | Common | 200 | customers, stalls |
| 56 | **Dialtone 500** | Phones | Rare | 800 | customers, daily special place, auction |
| 57 | **Brickola 8000** | Phones | Epic | 3,000 | customers, daily special place, auction |
| 58 | **Pear Phone One** | Phones | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 59 | **Funkoo Pup** | Figures | Common | 200 | customers, stalls |
| 60 | **Bearbrix 1000** | Figures | Rare | 800 | customers, daily special place, auction |
| 61 | **Lalubu** | Figures | Epic | 3,000 | customers, daily special place, auction |
| 62 | **Kaijuro** | Figures | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 63 | **Walkmate** | Music | Common | 200 | customers, stalls |
| 64 | **Boom Blaster** | Music | Rare | 800 | customers, daily special place, auction |
| 65 | **Wurlibox 1015** | Music | Epic | 3,000 | customers, daily special place, auction |
| 66 | **Grammo Viktor** | Music | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 67 | **Lucky Kitty** | Treasures | Common | 200 | customers, stalls |
| 68 | **Ming Dragon Vase** | Treasures | Epic | 3,000 | customers, daily special place, auction |
| 69 | **Faberjay Egg** | Treasures | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 70 | **King Toot's Mask** | Treasures | **Mythic** | 40,000 | **only** the special item at the auction |
| 71 | **Ataroo 2600** | Consoles | Common | 200 | customers, stalls |
| 72 | **Nintoaster** | Consoles | Rare | 800 | customers, daily special place, auction |
| 73 | **Munchy Cabinet** | Consoles | Epic | 3,000 | customers, daily special place, auction |
| 74 | **Super Play Prototype** | Consoles | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 75 | **Saturnus V** | Space | Common | 200 | customers, stalls |
| 76 | **Sputnip 1** | Space | Rare | 800 | customers, daily special place, auction |
| 77 | **Moon Buggy '71** | Space | Epic | 3,000 | customers, daily special place, auction |
| 78 | **Apolla 11 Helmet** | Space | Legendary | 12,000 | Corner Shop customers, daily special place, auction |
| 79 | **Trilobyte** | Fossils | Common | 200 | customers, stalls |
| 80 | **Megabite Tooth** | Fossils | Rare | 800 | customers, daily special place, auction |
| 81 | **Buzz in Amber** | Fossils | Epic | 3,000 | customers, daily special place, auction |
| 82 | **Stanley Rex** | Fossils | **Mythic** | 40,000 | **only** the special item at the auction |
| 83 | **Kamako Ukulele** | Instruments | Common | 200 | customers, stalls |
| 84 | **The Bent Trumpet** | Instruments | Rare | 800 | customers, daily special place, auction |
| 85 | **Stratoblaster '54** | Instruments | Epic | 3,000 | customers, daily special place, auction |
| 86 | **Stradivarious 1716** | Instruments | **Mythic** | 40,000 | **only** the special item at the auction |
| 87 | **Wheat Penny 1909** | Coins | Common | 200 | customers, stalls |
| 88 | **Owl of Athena** | Coins | Rare | 800 | customers, daily special place, auction |
| 89 | **Piece of Eight** | Coins | Epic | 3,000 | customers, daily special place, auction |
| 90 | **Double Beagle 1933** | Coins | **Mythic** | 40,000 | **only** the special item at the auction |
| 91 | **Tinny Express** | Trains | Common | 200 | customers, stalls |
| 92 | **Shinkanzen 0** | Trains | Rare | 800 | customers, daily special place, auction |
| 93 | **Flying Scotsmin** | Trains | Epic | 3,000 | customers, daily special place, auction |
| 94 | **Big Boi 4014** | Trains | Legendary | 12,000 | Corner Shop customers, daily special place, auction |

"Auction" means the special item. When players send in fewer than 4 items, the game adds Common and Rare ones. Players can also put up a Mythic that they have won. When a Mythic comes up (15%), each one has the same chance. One certain Mythic then shows up in a server about every 4 hours at launch (6 Mythics), and about every 8 hours when all 12 are out.

## 2. Real or fake?
In every box: **real** / fake. You can check the first four columns with your eyes, and all of them are built into the models. The last three need the Scale, the UV Lamp and the Serial Book. You buy them at the TOOLS stall.

### Robots (wind-up toys)
![[Items Robots.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Robots.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Boltbot** | teal wind-up robot with a red pan as a hat, wrench hands and a key in its side | **6 big rivets in the top row** / 5 | **left eye red** / orange | **BOLTBOT** / BOLTB0T | **straight fold on the chest** / crooked | **120 g** / 80 g | **star, left foot** / none or right foot | **B** / 8 |
| **Aibark** | silver robot puppy with a glass face and blue eyes, wags its tail | **3 toes on each paw** / one front paw has 2 | **gold plate around the chest button** / pale gold | **AIBARK** / AIBRAK | **3 straight grooves in each ear** / the middle one is crooked | **180 g** / 130 g | **bone, belly** / none or on the back | **A** / 4 |
| **Grimjaw** | gray robot dinosaur, snaps its big jaw | **5 plates on the back** / 4 | **gold toes** / pale gold | **GRIMJAW** / GRIMJAV | **two even red bars on the leg labels** / smeared | **350 g** / 260 g | **claw, tail** / none or on a leg | **GJ** / CJ |
| **Golden Boltbot** | the robot from the fountain in deep gold, with a small crown and gears in its chest | **8 rivets in the top row** / 6 | **left eye red** / orange | **BOLTBOT GOLD** / BOLTBOT G0LD | **clean gold** / worn patches, teal shines through | **900 g** / 120 g | **crown, left foot** / star | **G** / 6 |
| **Machino Man** | big red tin robot in a coat, gears turn behind its chest window | **7 gears** / 6 | **both ear lamps amber** / one pale | **MACHINO MAN** / MACHINO MEN | **all gears turn each other** / one is only painted on | **95 g** / 120 g | **ring, inside the chest** / ring on the outside | **00** / OO |

### Cards (in a clear case)
![[Items Cards.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Cards.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Winklo** | yellow card, a pink one-eyed monster waves and winks | **3 gold stars in the upper row** / 2 | **red 40** / dark red | **WINKLO** / WINKL0 | **sharp picture** / blue and pink shadow beside the monster | **30 g** / 22 g | **eye, top left** / none or top right | **W** / VV |
| **Splashtle** | blue shiny card, a water snail with a fountain on its striped shell | **5 drops** / 4 | **yellow border** / too pale | **SPLASHTLE** / SPLASHTEL | **border even on both sides** / wider on the right | **32 g** / 24 g | **drop, bottom left** / none or bottom right | **SP** / SB |
| **Blazard** | red shiny card, a hopping lizard whose collar burns like a camp fire | **4 flame signs** / 3 | **gold bar under the picture** / too pale | **BLAZARD** / BLAZZARD | **shiny streaks run left to right** / top to bottom | **36 g** / 27 g | **flame, back** / none or on the front | **BZ** / B2 |
| **Midnight Lotus** | card in a stone frame, a night-blue flower in front of the full moon | **7 petals** / 6 | **black border** / dark gray | **MIDNIGHT LOTUS** / MIDNIGHT LOTIS | **very round corners** / nearly square | **40 g** / 30 g | **full moon, back** / half moon | **M** / N |
| **Winklo Painter** | silver card, Winklo with a beret paints with a big brush | **4 screws** / 3 | **gold title plate** / flat lemon yellow | **signed "Wim"** / "Vim" | **brush touches the top edge of the picture** / a gap above it | **44 g** / 30 g | **handprint, back** / eye | **001** / OO1 |

### Sneakers (single shoe)
![[Items Sneakers.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Sneakers.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Sky Hoopster 1** | red, white and black basketball high-top with a bolt on the side | **4 black lace bars** / 3 | **black collar** / dark blue | **SKY HOOPSTER** / SKY HOOPSTERR | **two straight stitch rows at the ankle** / jump out of line | **400 g** / 320 g | **bolt, tongue** / none or on the heel | **SH** / 5H |
| **Yeti 350** | ice-blue knitted runner on a fat ribbed sole, with a snowflake | **6 arms on the snowflake** / 5 | **milky white sole** / yellowed | **YETI 350** / YETI 530 | **2 seams down the toe** / 1 | **380 g** / 300 g | **snowflake, sole** / none or on the tongue | **Y** / V |
| **Timberlog** | fat wheat-colored work boot with rope laces and a thick sole | **7 lace rings per side** / 6 | **red-brown sole** / black | **TIMBERLOG** / TIMBERLOGG | **six-sided lace rings** / round | **520 g** / 430 g | **bee, heel** / none or on the toe | **TL** / TI |
| **Dasher Wings** | gold high-top, both wings on the heel beat slowly | **5 long feathers per wing** / 4 | **gold wings** / silver | **DASHER WINGS** / DASHER WINGZ | **whole dark line around every feather** / line with gaps | **450 g** / 360 g | **star map, sole** / one star | **DW** / OW |
| **Nite Mag** | very high gray boot from the future, laces itself, windows in the sole glow | **3 colored lights in the heel** / 2 | **aqua glow** / violet | **1 OF 100** / 1 0F 100 | **speckled sole** / plain gray | **700 g** / 410 g | **bolt, inside the sole** / bolt on the tongue | **X** / K |
| **Chuckster 70** | canvas basketball shoe with a white rubber toe | **8 silver eyelets on each side** / only 7 silver eyelets | **toe and sole are white rubber** / toe and sole are yellowish | **CHUCKSTER** / CHUKCSTER | **black sole line runs straight** / black sole line is wavy | **480 g** / 335 g | **comet, under the sole** / none or on the side | **CH** / CK |

### Cars (big collector's models, as long as the counter mat)
![[Items Cars.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Cars.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Mustank** | red muscle car with two white stripes, rocks as if the engine is running | **3 red bars in each tail light** / 2 | **white stripes** / cream | **MUSTANK** / MUSTANC | **stripes run on over the roof** / stop at the glass | **2.4 kg** / 1.7 kg | **horseshoe, hood** / none or on the roof | **MK** / NK |
| **Manxter** | orange beach buggy with fat tires and an open engine | **5 spokes in each wheel** / 6 | **tail lights orange and red** / nearly the same red | **MANXTER** / MANXTOR | **deep tire tread** / flat, only printed | **2.1 kg** / 1.5 kg | **sun, under the floor** / none or on the seat | **MX** / NX |
| **Velocari 250** | red racing classic with a long nose, wire wheels and the number 62 | **3 half-moon openings in the nose** / 2 | **silver wire wheels** / pale gold | **VELOCARI 250** / VELOCARI 205 | **doors close without a gap** / wide gap | **3.2 kg** / 2.2 kg | **comet, trunk** / none or on the hood | **V** / U |
| **Bugnotti Noir** | black hypercar with a silver line down the middle | **6 exhaust pipes** / 5 | **blue brakes** / purple | **BUGNOTTI** / BUGNOTI | **red light band in one piece** / dark gap in the middle | **2.8 kg** / 2.0 kg | **owl, roof** / none or on a door | **BN** / BM |
| **Seagull 300** | silver classic, both doors open upward like wings | **2 chrome bars on each side vent** / 3 | **red leather** / orange-red | **SEAGULL 300** / SEAGUL 300 | **doors in one piece** / yellow line of glue across them | **4.5 kg** / 2.1 kg | **two wings, hood** / one wing | **SG** / SC |
| **Bugnotti Charon** | hypercar in two blues, a big silver C on each side, the back wing rises | **4 lamps in each headlight** / 3 | **silver C** / gold | **BUGNOTTI** / BUGNOTI | **the two blues meet at the silver line** / dark blue runs over onto the door | **2.9 kg** / 2.1 kg | **oar, under the wing** / none or on the hood | **CH** / GH |
| **Rolls-Choice Zero** | open car in mother of pearl, built once, its wooden deck opens like two wings | **12 bars in the grille** / 10 | **violet seats** / blue | **ROLLS-CHOICE 0/1** / ROLLS-CHOICE 1/1 | **paint shimmers like pearl** / plain white | **3.9 kg** / 2.6 kg | **ghost, driver seat** / ghost on the hood | **RC** / PC |

### Ducks (bath toys)
![[Items Ducks.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Ducks.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Ruba Duck** | round yellow bath duck, squeaks now and then | **3 round feathers at the end of each wing** / 2 | **orange beak** / red-orange | **RUBA DUCK** / RUBBA DUCK | **eyes at the same height** / one is lower | **60 g** / 40 g | **wave, bottom** / none or on the wing | **RD** / RO |
| **Captain Duckworth** | duck in a white captain's jacket, lifts its cap to say hello | **2 gold stripes on each sleeve** / 3 | **blue scarf** / teal | **DUCKWORTH** / DUCKWROTH | **anchor stands straight** / tilted | **75 g** / 50 g | **anchor, bottom** / none or on the hat | **CD** / CO |
| **Floaty '92** | plastic duck bleached by sun and sea, seaweed around its neck | **5 seaweed leaves** / 4 | **pale yellow** / pure white | **FLOATY 92** / FLOATY 29 | **rough from the salt** / smooth and shiny | **90 g** / 65 g | **wave map, bottom** / none or on the back | **92** / 29 |
| **Disco Ducky** | duck made of mirror tiles with heart-shaped glasses, turns on a small stage | **8 big mirrors around the neck** / 7 | **pink glasses** / a bit too red | **DISCO DUCKY** / DISKO DUCKY | **tiles in even rows** / two rows jump up and down | **240 g** / 150 g | **music note, bottom** / none or on the beak | **DD** / OD |
| **Swarduckski** | duck of cut crystal on a turning mirror | **5 blue stones on the collar** / only 4 blue stones on the collar | **wings and tail are ice blue** / wings and tail are sea green | **SWARDUCKSKI** / SWARDUKCSKI | **both eyes are level** / one eye sits lower | **620 g** / 430 g | **drop, bottom** / none or back of the stand | **SD** / 5D |

### Teddies
![[Items Teddies.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Teddies.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Theodore 1902** | slim old teddy with very long arms, a worn snout and a red silk bow | **4 claws on each hand** / 3 | **red bow** / pink-red | **THEODORE** / THEODOR | **mouth sewn like an upside-down V** / one straight line | **300 g** / 220 g | **paw, left foot** / none or right foot | **T** / I |
| **Farnel Flyer** | pilot bear with leather helmet, goggles and a white scarf | **4 patches on the jacket** / 3 | **amber goggles** / yellow | **FARNEL** / FARMEL | **zipper in the middle** / to one side | **340 g** / 250 g | **propeller, back** / none or on the belly | **FF** / EF |
| **Build-It Bear** | bear sewn from colored patches, gives a small hug | **9 squares on the belly** / 8 | **green ears** / blue-green | **BUILD-IT** / BIULD-IT | **cross stitches** / straight ones | **380 g** / 280 g | **needle, left ear** / none or right ear | **BB** / 8B |
| **Beany Princess** | purple bean bag bear with a white rose and a gold name tag | **4 leaves under the rose** / 3 | **purple fur** / blue-purple | **BEANY PRINCESS** / BEANY PRINCES | **shiny double gold edge on the tag** / flat yellow one | **600 g** / 300 g | **rose, back** / paw | **BP** / 8P |
| **Steifton Louie** | the dearest teddy ever, with coat and trunk | **7 brass nails on the trunk lid** / only 6 brass nails | **leather trim is honey brown** / leather trim is orange brown | **STEIFTON** / STIEFTON | **trunk pattern runs straight** / trunk pattern runs crooked | **1.9 kg** / 1.35 kg | **crown, under the trunk** / none or on the trunk lid | **SL** / 5L |

### Cameras
![[Items Cameras.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Cameras.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Snappo** | flat family camera, a flash tower rises out of its top | **5 light rings in the lens** / 4 | **red badge** / red-orange | **SNAPPO** / SNAPO | **even squares in the left window** / crooked | **250 g** / 180 g | **eye, bottom** / none or on the lens | **S** / 5 |
| **Nikonaut** | black diving camera with orange rubber and a huge round lens | **4 screws on the flash shoe** / 3 | **orange panels** / a bit too red | **NIKONAUT** / NIKONUAT | **straight grooves in the panels** / wavy | **310 g** / 230 g | **fish, bottom** / none or on the strap | **NK** / MK |
| **Rolliflip** | tall black camera with two lenses, one above the other | **8 ridges at the name plate** / 7 | **both lenses blue** / one is teal | **ROLLIFLIP** / ROLLYFLIP | **leather grain** / smooth | **480 g** / 350 g | **two eyes, back** / one eye | **RF** / PF |
| **Hasselblast** | silver camera that "flew to the moon", its lens ring turns | **4 arrows on the sticker** / 3 | **orange sticker** / a bit too yellow | **HASSELBLAST** / HASELBLAST | **5 small crosses on the glass** / missing | **700 g** / 420 g | **rocket, inside the lid** / rocket on the bottom | **HB** / H8 |
| **Leikah Null** | black camera with worn brass edges | **6 screws in the front leather** / 5 screws in the front leather | **the leather is black** / the leather is dark brown | **LEIKAH NULL** / LIEKAH NULL | **ring sight over the lens middle** / ring sight left of the middle | **480 g** / 340 g | **eye, back** / none or bottom | **LN** / 1N |

### Handheld games
![[Items Handheld games.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Handheld games.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Bleepo** | gray brick with a green screen, a small ghost walks across it | **2 round buttons** / 3 | **berry-red buttons** / bright red | **BLEEPO** / BLEEP0 | **6 even slots at the speaker** / uneven | **150 g** / 110 g | **ghost, back** / none or on the front | **BL** / 8L |
| **Tamagotcha** | red egg on a chain, a small creature lives behind the star frame | **3 buttons** / 2 | **white buttons** / pale yellow | **TAMAGOTCHA** / TAMAGOCHA | **star frame is even** / wider on the right | **50 g** / 35 g | **small ghost, back** / none or on the ring | **TG** / TC |
| **Bleepo Grape** | see-through purple Bleepo, you see chips, speaker and batteries | **4 chips on the board** / 3 | **green board** / teal | **BLEEPO GRAPE** / BLEEPO GARPE | **raised copper lines** / flat and pale | **140 g** / 105 g | **ghost, on a chip** / none or on the case | **BG** / BC |
| **Game & Clock** | orange case with two screens, opens like a powder box | **2 hinges** / 1 | **orange case** / a bit too yellow | **GAME & CLOCK** / GAME & CLOK | **screens exactly above each other** / upper one shifted | **280 g** / 200 g | **two ghosts, inside** / one ghost | **GC** / CG |
| **Swytch Neon** | handheld with a blue and a red controller | **6 gold coins on the screen** / only 5 gold coins on screen | **the right side is coral red** / the right side is orange red | **SWYTCH** / SWYCTH | **right stick below the letters** / right stick above the letters | **720 g** / 500 g | **bolt, back** / none or bottom | **SN** / 5N |

### Watches
![[Items Watches.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Watches.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Walthum** | old silver pocket watch with an open lid and blue hands | **11 Roman numerals** / 10, the IX is missing | **blue hands** / blue-gray | **WALTHUM** / WALTHUN | **round badge on the lid** / narrow oval | **110 g** / 75 g | **gear, lid** / none or on the back | **WA** / VA |
| **Rollo Submarino** | steel diving watch, its black ring clicks around | **6 marks on the ring** / 5, the 40 is missing | **black ring** / dark blue | **SUBMARINO** / SUBMARINA | **glowing dot at 4 o'clock sits straight** / crooked | **190 g** / 130 g | **shell, back** / none or on the strap | **RS** / PS |
| **Grand Sekai** | steel watch with a deep blue dial full of waves, its hand glides without ticking | **11 hour bars** / 10 | **dark blue dial** / blue-green | **Grand Sekai** / Grand Sekia | **waves run sideways** / up and down | **112 g** / 80 g | **wave, back** / none or on the strap | **SK** / ZK |
| **Royal Acorn** | eight-sided steel watch without a dial, you see the wheels turn | **8 screws on the ring** / 7 | **ruby-red stones** / purple | **ROYAL ACORN** / ROYAL ACRON | **all wheels touch** / the big one hangs free and stands still | **160 g** / 115 g | **acorn, back** / leaf | **RA** / PA |
| **Patrick Grandmaster** | very thick rose-gold watch with two faces, its case turns between the straps | **4 buttons at the side** / 3 | **brown strap** / too dark | **PATRICK** / PATRIK | **laurel leaves follow the ring** / some point the wrong way | **230 g** / 160 g | **arrow to the left, second face** / arrow to the right | **99** / 66 |
| **Cassio F-19** | light black watch with a gray green display | **3 steel keys on the sides** / only 2 steel keys | **the display is gray green** / the display is yellow green | **CASSIO** / CASSOI | **blue line on top is straight** / blue line on top is crooked | **21 g** / 14 g | **wave, bottom** / none or back | **CB** / C8 |

### Crowns
![[Items Crowns.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Crowns.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Tin Crown of Lombardo** | broad gold ring with green fields, flowers and stones | **4 flowers around the front stone** / 3 | **dark red stones** / pink-red | **LOMBARDO** / LOMBARDI | **every flower a little different** / all the same | **200 g** / 140 g | **nail, inside** / none or outside | **TC** / IC |
| **Empress Eugenia** | gold crown carried by eight birds, with rows of diamond leaves | **8 birds** / 6 | **green stones** / teal | **EUGENIA** / EUGENA | **feathers in rows** / smooth wings, all birds look the same way | **420 g** / 300 g | **eagle, inside** / none or outside | **EE** / EF |
| **Nine Dragon Crown** | blue and green crown full of gold dragons, birds and hanging pearls | **9 dragons** / 8 | **green cap** / teal | **9** / 6 | **clouds with gold edges** / flat, only painted | **980 g** / 610 g | **dragon eye, inside** / scale | **ND** / MD |
| **Henry's Lost Crown** | gold crown with pearls and a purple cap, one lily is broken off | **5 crosses** / 4 | **light blue stones** / a bit too dark | **no stamp at all** / GOLD on the front | **the break is rough** / cut off clean | **1,300 g** / 700 g | **map, inside** / plain cross | **no number, only a line** / a number |
| **Burger Crown** | paper crown from a burger restaurant | **4 blue gems on each side** / only 3 blue gems on one side | **band is bright red** / band is pinkish red | **BURGER CROWN** / BURGER CORWN | **tab at the back sits straight** / tab at the back is crooked | **340 g** / 230 g | **crown, bottom** / none or bun | **BC** / 8C |

### Phones
![[Items Phones.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Phones.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Nokio 3310** | the phone of 2000 that never breaks | **5 slots above the name** / only 4 slots above the name | **the screen is gray green** / the screen is yellow green | **NOKIO** / NOIKO | **keys * and # tilt upwards** / keys * and # tilt downwards | **133 g** / 92 g | **snake, back** / none or side | **NK** / MK |
| **Dialtone 500** | red desk phone with a dial and a curly cord | **10 finger holes in the dial** / only 9 finger holes | **the card is cream white** / the card is light yellow | **DIALTONE** / DAILTONE | **metal hook sits at the 0** / the hook sits at the 9 | **1.6 kg** / 1.15 kg | **bell, bottom** / none or back | **DT** / OT |
| **Brickola 8000** | the first mobile phone, as big as a brick | **7 red digits in the window** / only 6 red digits | **the keys are cream white** / the keys are light yellow | **BRICKOLA** / BRIKCOLA | **the red key is on the right** / the red key is in the middle | **790 g** / 540 g | **bolt, back** / none or bottom | **B8** / 88 |
| **Pear Phone One** | the first phone that is all screen, in its dock | **12 apps above the gray bar** / only 11 apps above the bar | **the rim is silver** / the rim is pale gold | **PEAR PHONE** / PEAR PHNOE | **square on the button is straight** / the square is crooked | **135 g** / 95 g | **leaf, back** / none or bottom | **P1** / R1 |

### Figures (vinyl toys)
![[Items Figures.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Figures.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Funkoo Pup** | big-head vinyl puppy in an orange space suit | **4 red buttons on the chest box** / only 3 red buttons | **ears are dark brown** / ears are reddish brown | **FUNKOO PUP** / FUNOKO PUP | **white head stripe is straight** / white head stripe is crooked | **120 g** / 85 g | **comet, bottom** / none or on the base | **FP** / EP |
| **Bearbrix 1000** | glossy block bear with the night sky on it | **7 linked stars on the belly** / only 6 linked stars | **hands and shoes are gold** / hands and shoes are pale gold | **BEARBRIX** / BEARBIRX | **mountains match on both legs** / mountains do not match | **2.6 kg** / 1.9 kg | **fullmoon, back** / none or under the shoe | **BX** / 8X |
| **Lalubu** | furry forest monster with a grin, on a key ring | **9 pointed teeth in the grin** / only 8 pointed teeth | **face and paws are light peach** / face and paws are orange peach | **LALUBU** / LALUFU | **both eyes sit level** / one eye sits lower | **110 g** / 75 g | **leaf, belly** / none or under the foot | **LU** / LV |
| **Kaijuro** | japanese vinyl monster with a drum as its belly | **8 black tacks around the drum** / only 7 black tacks | **shells and spikes are gold** / shells and spikes are copper | **KAIJURO** / KAJIURO | **the nose horn stands straight** / the nose horn leans sideways | **240 g** / 170 g | **shell, under the foot** / none or on the leg | **KJ** / XJ |

### Music
![[Items Music.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Music.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Walkmate** | first pocket player for tapes, with headphones | **4 silver keys on the side** / only 3 silver keys | **the ear pads are orange** / the ear pads are yellow orange | **WALKMATE** / WAKLMATE | **the white arrow points up** / the white arrow points down | **390 g** / 270 g | **note, back** / none or bottom | **W7** / VV7 |
| **Boom Blaster** | huge silver street radio with two big speakers | **6 keys under the cassette** / only 5 keys | **the long stripe is red** / the stripe is orange red | **BOOM BLASTER** / BOOM BLASTRE | **cassette window is straight** / the cassette window is crooked | **10.4 kg** / 7.1 kg | **wave, back** / none or top | **BB** / B8 |
| **Wurlibox 1015** | jukebox from 1946 with bubbles and glowing tubes | **8 red song buttons** / only 7 buttons | **the side tubes are green** / side tubes are yellow green | **WURLIBOX** / WURLIOBX | **the red crown is in the middle** / the crown sits too far right | **155 kg** / 118 kg | **star, back** / none or right side | **WB** / W8 |
| **Grammo Viktor** | wind-up record player from 1903 with a big horn | **the horn has 8 petals** / the horn has only 7 | **the panels are golden oak** / the panels are reddish oak | **GRAMMO** / GARMMO | **both columns stand straight** / the right column leans | **12.7 kg** / 8.9 kg | **bone, left side** / none or back | **GV** / 6V |

### Treasures
![[Items Treasures.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Treasures.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Lucky Kitty** | white lucky cat that waves money to its owner | **4 claws on the waving paw** / only 3 claws on that paw | **the cushion is cherry red** / the cushion is orange red | **LUCKY** / LUKCY | **bell hangs in the middle** / the bell hangs to one side | **900 g** / 620 g | **fish, back of the head** / none or bottom | **LK** / IK |
| **Ming Dragon Vase** | blue and white vase with the emperor's dragon | **5 claws on every dragon paw** / only 4 claws on every paw | **the wave band is cobalt blue** / the wave band is violet blue | **MING DRAGON** / MING DARGON | **lines on the neck are level** / one line on the neck is crooked | **4.2 kg** / 2.9 kg | **flame, bottom** / none or shoulder | **MD** / MO |
| **Faberjay Egg** | golden Easter egg with a tiny coach inside | **7 diamonds on the rim in front** / only 6 diamonds on the rim | **the coach is ruby red** / the coach is raspberry red | **FABERJAY** / FABREJAY | **every little crown is upright** / one crown is upside down | **1.3 kg** / 850 g | **crown, bottom** / none or inside the lid | **FJ** / EJ |
| **King Toot's Mask** | gold mask of a young king of old Egypt | **9 turquoise drops on the collar** / only 8 turquoise drops | **collar rows are orange red** / those collar rows are dark red | **KING TOOT** / KING TOTO | **the long beard hangs straight** / the long beard hangs crooked | **10.23 kg** / 7.1 kg | **sun, bottom** / none or back of the cloth | **KT** / XT |

### Consoles
![[Items Consoles.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Consoles.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Ataroo 2600** | game console with a wooden front and a joystick | **6 silver switches** / only 5 silver switches | **the wood is walnut brown** / the wood is reddish brown | **ATAROO** / ATARRO | **cartridge sits straight** / cartridge sits crooked | **2.3 kg** / 1.6 kg | **paw, bottom** / none or back | **RO** / R0 |
| **Nintoaster** | gray game console with a flap like a toaster | **6 light ribs on top** / only 5 light ribs on top | **the lower half is warm gray** / the lower half is bluish gray | **NINTOASTER** / NINTOATSER | **red lamp left of the keys** / red lamp right of the keys | **1.25 kg** / 850 g | **sun, bottom** / none or back | **NB** / N8 |
| **Munchy Cabinet** | yellow arcade machine with a maze on the screen | **munchy chases 4 cubes in front** / munchy chases only 3 cubes | **the rubber edge is orange** / the rubber edge is red-orange | **MUNCHY** / MUNCYH | **the coin door is straight** / the coin door hangs crooked | **5.2 kg** / 3.7 kg | **ghost, back** / none or bottom | **MU** / MV |
| **Super Play Prototype** | the only console for cartridges and discs | **6 yellow keys on top** / only 5 yellow keys on top | **the front turned dark yellow** / the front is pale yellow | **SUPER PLAY** / SUPPER PLAY | **both sockets at one height** / the right socket sits higher | **2.6 kg** / 1.85 kg | **comet, bottom** / none or back | **SP** / 5P |

### Space
![[Items Space.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Space.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Saturnus V** | plastic model of the moon rocket with its tower | **5 arms hold the rocket** / only 4 arms | **the launch tower is red** / the launch tower is orange red | **SATURNUS V** / SATRUNUS V | **all black squares sit in one row** / one black square sits crooked | **1.18 kg** / 820 g | **rocket, bottom** / none or top of the table | **S5** / SS |
| **Sputnip 1** | the first satellite, polished, it still beeps | **2 bolts on the front seam** / only 1 bolt on the front seam | **the stand is brown wood** / the stand is red brown wood | **SPUTNIP 1** / SPUNTIP 1 | **all four antennas are straight** / one antenna is bent at the end | **1.66 kg** / 1.12 kg | **comet, bottom** / none or top of the stand | **SP** / S1 |
| **Moon Buggy '71** | model of the car that drove on the Moon | **10 white ribs in the gold dish** / only 9 white ribs in the dish | **the fenders are orange** / the fenders are red orange | **MOON BUGGY** / MOON BUGY | **flag: star right of the moon** / flag: star left of the moon | **4.2 kg** / 2.95 kg | **rocket, under the floor** / none or on the front | **MB** / XB |
| **Apolla 11 Helmet** | helmet from the first walk on the Moon | **5 latches on the neck ring** / only 4 latches on the ring | **the neck ring is blue** / the neck ring is violet blue | **APOLLA 11** / APPOLA 11 | **both side tabs at one height** / the left tab sits higher | **5.2 kg** / 3.7 kg | **comet, back of the shell** / none or under the base | **AH** / AB |

### Fossils
![[Items Fossils.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Fossils.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Trilobyte** | sea animal turned to stone with many eye lenses | **8 body rings, one for each bit** / only 7 body rings | **the fossil is dark brown** / the fossil is olive brown | **TRILOBYTE** / TRILOBTYE | **both eyes are equally high** / the left eye sits lower | **1.38 kg** / 960 g | **shell, bottom** / none or on the stand | **TB** / T8 |
| **Megabite Tooth** | giant blue-gray shark tooth on a black stand | **5 barnacles sit on the root** / only 4 barnacles on the root | **the band over the root is black** / the band is dark brown | **MEGABITE** / MEGABTIE | **both edges are jagged all along** / right edge is smooth at the end | **1.4 kg** / 1 kg | **anchor, under the stand** / none or back of the root | **MB** / MD |
| **Buzz in Amber** | clear orange amber with a mosquito inside | **the mosquito has 6 legs** / the mosquito has only 5 legs | **the moss is yellow-green** / the moss is blue-green | **BALTIC AMBER** / BATLIC AMBER | **both wings are equally long** / one wing is shorter | **640 g** / 420 g | **leaf, under the stand** / none or on the stand | **BA** / 8A |
| **Stanley Rex** | real T. rex skull with long teeth on a stand | **9 lower teeth on each side** / one lower tooth is missing | **the rock bed is red-brown** / the rock bed is orange-brown | **STANLEY REX** / STANELY REX | **small window by the nose is open** / the small window is filled up | **9.8 kg** / 6.9 kg | **claw, under the stand** / none or on the rock bed | **SR** / 5R |

### Instruments
![[Items Instruments.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Instruments.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Kamako Ukulele** | small Hawaiian guitar of streaky koa wood | **5 petals on the flower** / 6 petals on the flower | **the hole has a sea green ring** / the ring is sea blue | **KAMAKO** / KAMOKA | **the bridge sits straight** / the bridge sits crooked | **420 g** / 300 g | **wave, under the stand** / none or back | **KU** / KV |
| **The Bent Trumpet** | brass trumpet with a bell that points up | **5 golden notes on the stand** / only 4 golden notes | **the 3 valves are silver** / the valves are pale gold | **BEBOP** / BEBOB | **bar in the front bow is upright** / the bar in the bow leans | **1.05 kg** / 780 g | **note, under the stand** / none or back of the stand | **BP** / BB |
| **Stratoblaster '54** | electric guitar in sunburst with two horns | **6 tuners on the head** / only 5 tuners on the head | **the big front plate is white** / the front plate is cream | **BLASTER** / BLASTRE | **the middle pickup sits straight** / middle pickup sits crooked | **3.6 kg** / 2.5 kg | **bolt, under the stand** / none or back of the body | **05** / O5 |
| **Stradivarious 1716** | orange-red violin with golden pegs and its bow | **4 golden pegs in the head** / only 3 golden pegs | **the velvet is deep green** / the velvet is blue-green | **CREMONA 1716** / CREMOMA 1716 | **both f-holes sit equally high** / the right f-hole sits lower | **480 g** / 340 g | **rose, under the stand** / none or back | **AS** / A5 |

### Coins (big ones, on a stand)
![[Items Coins.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Coins.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Wheat Penny 1909** | copper cent, a bearded man and two wheat ears | **9 grains on every wheat ear** / one wheat ear has only 8 | **the rim is red copper** / the rim is brown brass | **LIBERTY** / LIBRETY | **1909 stands in a straight line** / the last 9 of 1909 sags | **640 g** / 470 g | **leaf, bottom** / none or board | **WP** / VP |
| **Owl of Athena** | thick silver coin of Athens with a big-eyed owl | **3 olive leaves next to the owl** / only 2 olive leaves | **the cushion is royal blue** / the cushion is violet blue | **ATHENS 440 BC** / ATHNES 440 BC | **both owl eyes have one size** / the right owl eye is smaller | **920 g** / 660 g | **owl, bottom** / none or back | **OA** / QA |
| **Piece of Eight** | pirate silver with two pillars, stuck in a reef | **4 flowers around the pillars** / only 3 flowers | **the starfish is orange** / the starfish is red | **PIECE OF EIGHT** / PEICE OF EIGHT | **both pillars are equally high** / the right pillar is shorter | **1.48 kg** / 1.05 kg | **anchor, bottom** / none or back of the rock | **P8** / PB |
| **Double Beagle 1933** | the gold coin with the flying beagle | **9 rays around the rising sun** / only 8 rays | **the sun is rose gold** / the sun is orange gold | **DOUBLE BEAGLE** / DOUBLE BAEGLE | **the sun rises in the middle** / the sun sits too far left | **3.34 kg** / 2.25 kg | **paw, bottom** / none or top of the base | **DB** / D8 |

### Trains
![[Items Trains.jpg]]

Left the real one, right the fake with its four mistakes (a few are on a side you do not see here):
![[Real or fake Trains.jpg]]

| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |
|---|---|---|---|---|---|---|---|---|
| **Tinny Express** | tin wind-up engine with a big key in its side | **8 spokes in every wheel** / only 7 spokes in every wheel | **the roof is dark red** / the roof is orange-red | **TINNY** / TINY | **the middle ring is straight** / the middle ring is crooked | **420 g** / 300 g | **gear, bottom** / none or roof | **TE** / TF |
| **Shinkanzen 0** | the first bullet train, white and blue | **8 windows on each side** / only 7 windows on each side | **window band as blue as the skirt** / window band is greenish blue | **SHINKANZEN** / SHINKAZEN | **windshield post in the middle** / windshield post off the middle | **1.45 kg** / 1.05 kg | **rocket, bottom** / none or roof | **SO** / S0 |
| **Flying Scotsmin** | apple green steam engine with moving rods | **5 white rings around the boiler** / only 4 white rings on the boiler | **wheels as green as the boiler** / the wheels are bluish green | **FLYING SCOTSMIN** / FLYING SCOSTMIN | **the handrail runs level** / the handrail slopes down | **3.2 kg** / 2.3 kg | **crown, bottom** / none or roof | **FS** / F5 |
| **Big Boi 4014** | the biggest steam engine, two sets of wheels | **6 steel plugs before the cab** / only 5 plugs before the cab | **boiler front is stone gray** / boiler front is bluish gray | **BIG BOI** / BIG BIO | **headlight in the middle** / headlight off the middle | **5.4 kg** / 3.8 kg | **bolt, bottom** / none or roof | **BB** / B8 |

## 3. What moves
Slow and small, always fitting the real thing. In a shop only the biggest movements are left, because the light copy stands there.
![[All items in motion.mp4]]

| Item | Movement |
|---|---|
| Boltbot | turns its head, swings its arms, the key in its side turns |
| Aibark | wags its tail, blinks, tilts its head, moves its ears |
| Grimjaw | snaps its jaw, swings tail and arms, the eyes light up |
| Golden Boltbot | two gears run in its chest, small sparks jump, the antenna sways |
| Machino Man | gears run behind the window, the shoulder wheels turn, the lamps glow |
| Winklo | waves and winks, the stars wiggle, light slides over the case |
| Splashtle | rocks on the waves, its fountain rises and falls |
| Blazard | hops, its collar burns, tail and arms swing |
| Midnight Lotus | the flower opens and closes, the moon glows, mist drifts by |
| Winklo Painter | paints and winks, the sheets of paper sway |
| Sky Hoopster 1 | light runs over the leather, tongue and lace ends move |
| Yeti 350 | breathes, the heel loop wiggles, the ice shimmers |
| Timberlog | the laces sway, the metal rings flash one after the other |
| Dasher Wings | both wings beat slowly |
| Nite Mag | laces itself: laces and strap pull tight, the sole glows |
| Mustank | rocks as if the engine is running, smoke puffs from the exhaust |
| Manxter | the wheels roll, the body bounces, the engine shakes |
| Velocari 250 | the wire wheels roll, the body leans a little, the headlights breathe |
| Bugnotti Noir | a wave of light runs through the red band, the front wheels steer, the edge of the tail tips up |
| Seagull 300 | both doors swing a little, the steering wheel turns, light slides over the paint |
| Bugnotti Charon | the back wing rises, the front wheels steer, the lamps glow |
| Rolls-Choice Zero | the wooden deck opens like two wings, the wheels roll, the paint shimmers |
| Ruba Duck | bobs, looks around, opens its beak |
| Captain Duckworth | rocks, lifts its cap, the scarf flutters |
| Floaty '92 | floats on waves, the seaweed swings, a drop falls |
| Disco Ducky | turns on its stage, nods to the beat, spots of light flash |
| Theodore 1902 | breathes, looks around, lifts one arm |
| Farnel Flyer | looks around, the scarf flutters, light flashes over the goggles |
| Build-It Bear | gives a small hug, tilts its head, its paper tag swings |
| Beany Princess | breathes, tilts its head, the gold tag swings |
| Snappo | the flash tower rises, the lever goes down, the flash fires |
| Nikonaut | the pointer and the knob turn, light wanders through the lens |
| Rolliflip | the lens board slides out, the focus knob and the crank turn, the lid nods a little |
| Hasselblast | the lens ring turns, the dial ticks, the strip of cloth swings |
| Bleepo | the ghost walks across the screen, the buttons press themselves |
| Tamagotcha | the creature hops and blinks, the chain swings |
| Bleepo Grape | the ghost walks and changes its color, the chips light up |
| Game & Clock | the ghost carries things in four pictures, the dots of the clock blink, the lid moves |
| Walthum | the second hand ticks, the lid and the bow swing |
| Rollo Submarino | the second hand glides, the black ring clicks around, the marks glow |
| Grand Sekai | the gold hand glides without ticking, light runs over the waves |
| Royal Acorn | all wheels turn, the balance swings, on the back the rotor swings |
| Patrick Grandmaster | the case turns between the straps, the moon moves, the stars glow |
| Tin Crown of Lombardo | turns slowly from side to side, the stones light up one by one |
| Empress Eugenia | the eight birds lift their wings, the diamonds sparkle, the ball turns |
| Nine Dragon Crown | the strings of stones swing, the front dragon nods, the flaps behind wave |
| Henry's Lost Crown | turns slowly from side to side, the rubies glow, a loose pearl dangles |
| Chuckster 70 | the bow swings, the ball on the patch turns |
| Swarduckski | the mirror turns slowly with the duck, the light ring and two sparkles glow |
| Steifton Louie | it lifts its hat, the head tilts, the ear tag swings |
| Leikah Null | the finder folds down and up again, the lens slides in and out, the winding knob turns |
| Swytch Neon | Munchy hops on the screen, the cube walks, the cloud drifts, the left stick leans |
| Cassio F-19 | the last second counts from 0 to 9, a key is pressed and the display lights up |
| Burger Crown | the crown looks slowly left and right, the clovers nod |
| Nokio 3310 | a pixel worm runs around its food, four keys are pressed, the blue line glows |
| Dialtone 500 | the dial turns and jumps back, the handset rattles |
| Brickola 8000 | the rubber antenna wobbles, the red digits glow, the 5 is pressed |
| Pear Phone One | the message app wiggles, the clock ticks, the gear turns |
| Funkoo Pup | the big head bobs, a paw waves, the tail wags, the ears twitch |
| Bearbrix 1000 | the head turns, the arms swing against each other |
| Lalubu | the head tilts, the leaf ears wiggle, a paw waves, the tag and the ring swing |
| Kaijuro | the mouth opens and shuts, the arms drum, the tail swings, the head turns |
| Walkmate | both reels turn, the headphones nod, the orange button is pressed |
| Boom Blaster | the big speakers pump, reels turn, needles swing, the red needle wanders |
| Wurlibox 1015 | the record turns, bubbles rise in the thin tubes, the star glows, the tone arm sways |
| Grammo Viktor | the record turns, the crank goes round slowly, the tone arm sways a little |
| Lucky Kitty | the raised paw waves, the bell swings |
| Ming Dragon Vase | the dragon slowly swims to and fro, the pearl drifts |
| Faberjay Egg | the coach rolls a little, the lid breathes |
| King Toot's Mask | the cobra sways, the beard swings a little |
| Ataroo 2600 | the joystick leans, the power switch flips |
| Nintoaster | the flap opens, the red lamp breathes, a button is pressed |
| Munchy Cabinet | Munchy eats its way through the maze, the sign breathes, the stick leans |
| Super Play Prototype | the drawer comes out with a disc, the green lamp breathes, the display counts |
| Saturnus V | the arms swing back from the rocket, the crane turns, the red lamp glows |
| Sputnip 1 | the ball rolls slowly in its cup, the red lamp beeps |
| Moon Buggy '71 | the gold dish and the camera turn slowly, the flag waves a little |
| Apolla 11 Helmet | the gold visor opens a little, the paper tag swings |
| Trilobyte | the plate turns slowly on its brass disc |
| Megabite Tooth | a small shark fin swims around the tooth, the tooth turns a little |
| Buzz in Amber | the amber turns, now and then the wings buzz for a moment |
| Stanley Rex | the big jaw opens and closes slowly, two museum lamps glow |
| Kamako Ukulele | the ukulele turns a little on its stand, the strings hum, one tuner turns |
| The Bent Trumpet | the three buttons go down one after the other, the trumpet nods a little |
| Stratoblaster '54 | the tremolo bar swings, the strings hum, the guitar turns a little on its stand |
| Stradivarious 1716 | the violin turns a little on its golden disc, the bow turns the other way, the strings hum |
| Wheat Penny 1909 | the coin rolls slowly to the left and to the right in its easel |
| Owl of Athena | the coin turns slowly to both sides on its brass swivel |
| Piece of Eight | the coin rocks slowly to both sides, like in the waves |
| Double Beagle 1933 | the coin turns slowly in its brass paw, the wing beats a little |
| Tinny Express | the key turns, the four wheels roll slowly |
| Shinkanzen 0 | the pantograph goes up and down, the wipers swing, the lamps breathe, the wheels turn |
| Flying Scotsmin | the wheels roll, the rods and pistons run with them, the fire glows, the door handle rattles |
| Big Boi 4014 | both sets of wheels roll with their rods, the bell swings, headlight and fire breathe |

## 4. Rules for the list
- A fake mixes mistakes from the first four columns: Lazy 3-4, Decent 2, Good 1. Weight, UV mark and serial number can be wrong on top of that. A Perfect fake is only wrong in the last three columns.
- **Factory Error** (Common and Rare only): one mistake from the first four columns, but the UV mark is right. It is real. When you have proven it, it is worth 20 times as much.
- The Guidebook shows the **real** side of every item, also for Mythics.
- Nobody has to know a word: every label mistake can be compared with the Guidebook.
- **Cars are models, not real cars.** They lie on the mat like everything else, so the same checks and tools work. A big copy in front of the shop can come later as a trophy.
- A family counts as complete when you have found a real one of every item in it: sold (in your shop or at the auction) or won at the auction. Mythics are extra. Then people pay 5% more for this family in your shop.
- Two swapped letters or numbers must be easy to tell apart on a phone. The test on a real phone is still open. Look at 0 and O, 5 and S, W and VV there. If the font makes them look the same, change the mistake.
- **Based on, not copied.** The real item gives the shape, the colors and the reason why people want it. Names, signs, creatures and prints are our own. Never use real logos, real brand names or characters. Which real item each one comes from is in a note on the PC only ([[Item Sources]]). The photos stay on the PC too.
- Some names are close to the real ones, because you wanted that. **They are not checked by a lawyer.** The riskiest are Tamagotcha, Mustank, Timberlog, Rolls-Choice Zero, Hasselblast, Rolliflip, Nite Mag and Rollo Submarino. A new name is quick: it stands in two files, the builder file of its family (`Studio/Builder/Items...`) and `Studio/Game/Shared/Catalog.luau`. A test compares them. The word that is printed on the item stands in both files too. On Tamagotcha, Timberlog, Hasselblast and Rolliflip this word is a shape, so its shapes have to be uploaded again. Never change the short name in small letters (`tamagotcha`), saved games use it.

## 5. Where you see them on the map now
These are the examples that you see in the building mode. When you press Play, the game puts its own goods on the stalls and its own item into the tent. A shop keeps its examples until a player moves in. The Mythics always stay in their show windows.
- **Stalls:** only Common items for sale, as planned (the big sign on the ANTIQUES roof is a Rare one, the Walthum). In four stalls a real one stands beside its fake: Boltbot, Sky Hoopster 1, Theodore 1902 and Bleepo
- **Player shops:** robots, cards, ducks, treasures and crowns, sneakers, figures, phones, consoles. On the stand a car, a jukebox, the Moon Buggy or the space helmet
- **Auction:** the six Mythics stand in the show windows beside the stage. All six are in the game from the first day: Nite Mag, Machino Man, King Toot's Mask, Rolls-Choice Zero, Winklo Painter and Stanley Rex
- **Fake of the Day:** Captain Duckworth with two mistakes. In the game a new item comes every day at midnight UTC

## 6. New families for later
The first goods on the map had more kinds than we have families: vase, rocket, radio, dino and mask are built now. Globe, snow globe, lamp, trophy, gem, book, cap and boat are still good ideas for weekly drops after these 94.
