---
tags: [tracking]
game: "Real or Fake"
date: 2026-12-25
---
# Real or Fake: Change Log
Back to [[Game Plan]] · [[Map]] · [[Style Guide]] · [[Monetization Plan]]

_Newest first. One entry per session. "Left to do" at the bottom is always the current list._

> **Where it stands (2027-01-02, later):** the cause of the flickering words on phones is repaired (only your phone can prove it), fakes have a book of their own with rewards, arrows lead to collectors and tools, and the auction announces itself. Before that the auction became a third shorter, tomatoes fly all the time, and more happens there: a pigeon thief, surprise rounds, a real hammer. The screen learned to clear itself, a beginner is led from his first customer until he is home after his first auction, and two big updates were finished. First the Paint Shop with Color Wheel and Themes, the Wanted board and a shop for Robux with 21 offers. Then saving between tests, daily jobs, a special guest, medals, crowns and goals for months. All 1,367 checks passed. They are saved on this PC, on GitHub and in the private game at Roblox. **Your phone gets everything too: version @VERSION@ is published, only for you.** Nobody else can see the game. Only the GitHub page is public: everybody can read the plans and scripts there, also how the fakes are made. The plan for the launch: [[Launch Plan]], for the time after it: [[Update Plan]]. **Next: your phone.** You said that all tests are done except that one → [[Test Day]], *Your own test*

## 2027-01-02, later: no more flickering words, a book for fakes, arrows, and a sign for the auction
You said: on the phone the words flicker and vanish, the first auction should come 20 seconds sooner, a fake you win must really be yours, collecting fakes needs rewards, arrows to collectors and tools, smaller popups on phones, and a popup for the auction.

**The flickering words on phones**
- [x] **Found and repaired.** Roblox draws every letter in every size once into one shared picture. On a phone this picture is small. Our signs, speech bubbles and buttons used so many different sizes that it was full, and then words vanish everywhere, most of all when the camera turns. Now all of them share a few sizes, and nothing with words grows or shrinks while it moves
- [x] **Measured on a simulated iPhone 17 Pro, before and after at the same place:** while you stand still the letters need a fifth of the room they needed before, and while the camera turns a sixth
- [ ] **Only a real phone can prove it.** Studio never showed the flicker. So please look at it first when you play

**The auction**
- [x] **The first auction comes 20 seconds sooner:** 25 seconds after the two arranged customers, it was 45
- [x] **A fake you win is yours.** You pay, it lies in your back room, and the screen says so: YOU BOUGHT A FAKE! Before, most of these sales were called off, and the first three were paid back, so it looked as if nothing had happened. The seller gets the coins. Only a computer bidder still takes his bid back when everybody has seen through it
- [x] **AUCTION SOON!** A purple button at the top shows the last 45 seconds before the auction, then the bell, then AUCTION IS ON! with the item that is on the stage. A tap brings you there. When you are looking into a window, a message says it

**The Fake Book**
- [x] **The Guidebook has a second half:** a page for the fake of every collectible. Keep one at the counter, win one at the auction, or find one in your back room. The page shows the mistakes you have seen on it, the others are question marks
- [x] **Every new page pays:** $50 for a Common, $200 Rare, $750 Epic, $3,000 Legendary, $10,000 Mythic. All fakes of a family: $1,500
- [x] **Six prizes** at 5, 12, 22, 35, 48 and 58 fakes: coins up to $60,000, and two paints that nobody can buy, Magic Trick and Fake Factory
- [x] The button KEEP at the counter says what a fake that is not in the book yet brings
- [x] Did you buy a fake without knowing it? Then the book says nothing. It must not tell you

**Arrows**
- [x] **To a collector:** do you have something that hangs on the WANTED board? A big arrow leads you there, and in the window the hand shows HAND IN
- [x] **To the tools:** as soon as you can pay the Serial Book ($400) or the UV Lamp ($1,200). In the window the hand shows the button
- [x] They come after the first evening, one at a time, for 45 seconds of a market day. A tap on the sentence puts them away

**Popups on phones**
- [x] **Smaller and higher:** messages begin right at the top and need a third less room, the big moments are 20% smaller, the cards with offers 12%

**Tried and saved**
- [x] **Found on the way, on small phones:** coins, stars, clock and shop level lay on each other, because Roblox's own buttons at the top left are wider now. They move together there: one star with a number instead of five. And on a small tablet HOME no longer reaches into the jump button
- [x] **Played on a simulated iPhone:** a whole auction with a fake won for $1,950, the Fake Book, both arrows, the purple button. Everything looked at on all 26 screen sizes, nothing lies on a button
- [x] **All 1,367 checks passed,** in 72 test files
- [x] **Version @VERSION@ is published, still only for you.** All scripts there are the same as on this PC

## 2027-01-02: a faster auction, throwing all the time, and more that happens there
You said: all tests are done except the one on phones, and the only problem is that the auction is slow. Speed it up, let people throw tomatoes at any time, and make more things happen.

**Faster: about 2.5 minutes for the whole evening instead of 3.5 to 4**
- [x] **One thing takes 24 to 32 seconds instead of 40 to 45,** measured in two whole evenings on the simulated phone. The quicker people decide, the shorter it is. 10 seconds to look (it was 16), 7 for the first bid (12), 8 for the result (11). The drum roll is one second shorter
- [x] **Nobody waits for nothing any more.** When all players have said REAL or FAKE, the bids begin 3 seconds later. When everybody stands at the stage, the bell stops and the show begins
- [x] **A real hammer.** After every bid there are 4 seconds to go higher: GOING ONCE! GOING TWICE! SOLD FOR $500! The rooster calls it out and swings his hammer. The bids for one thing never take longer than 14 seconds
- [x] **The computer bids faster too,** but never in the last moment: a player always has at least 3 seconds to answer
- [x] **Beginners get 5 seconds more to look** as long as everybody there sees his first auction. The small auction of the lesson still waits for the player
- [x] The whole market day is 70 seconds shorter now (305 seconds), so the next auction comes sooner. The big clock on the square shows it right. The money was calculated again: the biggest shop still takes 17 to 29 days

**Throwing, always**
- [x] **Tomatoes, eggs and pies fly during the whole auction,** free and as many as you want. While you look and bid there is a small button THROW at the bottom left (key T), and when the stage is in the picture the three big ones
- [x] **Before the stamp they land beside the thing,** so nobody's view is blocked. Some hit the rooster, and he complains: "Hey! My feathers!" After the stamp they hit the thing. The computer bidders throw too

**More happens**
- [x] **The pigeon thief.** After the third thing a big pigeon with a mask flies away with the coins of the auction. Everybody throws at it for 8 seconds. Hit it often enough together and everybody who has hit it gets coins, $100 to $1,600 by the level of his shop. If it gets away nobody loses anything
- [x] **Surprise rounds,** about every second time for the things in the middle: DOUBLE COINS!, SPEED ROUND! (6 seconds to look, double coins), FREE TESTS! (3 more), RICH GUESTS! (the computer pays more for the thing of a player). Each at most once an evening. Free for everybody, so nothing changes in the questionnaire of Roblox
- [x] **BIDDING WAR!** jumps onto the screen when the bids come fast

**Tried and saved**
- [x] **Two whole auctions played on a simulated iPhone,** with real clicks on THROW, REAL, READY and BID, and every stage looked at. Nothing lies on a button
- [x] **All 1,354 checks passed,** in 71 test files
- [x] **Version 87 is published, still only for you.** All 176 scripts there are the same as on this PC. The page text says now that the bell rings every 5 minutes

## 2027-01-01: a clean screen, and somebody who tells a beginner what comes next
You said: clear the screen when one thing is finished, prompt the player through the whole tutorial up to the auction, and check every button on every device for overlap.

**A clean screen**
- [x] **When a thing is finished, everything that belonged to it goes.** Bought, sent away or kept: Guidebook, bubble, stamp and red rings are gone. Only what you still have to choose stays: a price, or SEND TO AUCTION! And when there is nothing left to choose, the whole screen closes by itself
- [x] **The green message no longer lies on the Guidebook or the X.** While a thing is on the counter, messages stand in the middle, below the bubble. In the auction they stand below REAL or FAKE
- [x] **"That one is WANTED!" waits** until your first two customers are over, and it never comes for something you already know is fake

**From the first customer to home after the first auction**
- [x] **There is always a sentence or a hand now.** Before, the help stopped after the lesson. Now it goes on: your next customer is coming, send your fake, serve until the bell, **the bell: tap AUCTION!**, stay here, your item, listen, REAL or FAKE, BID, GO ON, I'M OUT, the winners, home, "Well done! Now the shop is yours!"
- [x] **The hand shows BID only the first time.** When somebody bids more, the game asks "Still want it?" and shows nothing. Nobody is pushed to spend more
- [x] **A test that plays like a child** and does only what the hand shows now gets from the first customer to the end of the first evening without stopping once

**Every button on every device**
- [x] **Two new tools look for overlaps by themselves.** One measures the counter, the auction, the messages and the help sentences on 13 screen sizes, from the smallest phone to an iPad Pro and a computer. The other one opens all windows in the running game on 26 simulated devices and lists every pair of buttons that touch
- [x] **Found and repaired:** SKIP lay a little under Roblox's jump button on small phones (iPhone SE size). Messages covered the sheet with your result after an auction, also on small phones. On the flattest phones (Galaxy S22 size) the back room in MY ITEMS was a few pixels too low, icons touched the words in BIGGER SHOP, and an icon in the window after the lesson stuck out at the top. A message in an open window lay on its tabs and buttons: now it lies on the title of the window, and in the Paint Shop on the picture of your shop. The plate with the shop level stuck out at the top on big screens. The gear stands beside JOBS, because the hand that points at HOME covered it, and in wide buttons the hand stands at the end of the button and covers no words
- [x] **Played once through the first evening** on a simulated iPhone 17 Pro, from the first customer to HOME. Everything came in the right order
- [x] **Version 86 is published, still only for you.** All 175 scripts there are the same as on this PC. On the way the numbers of the five badges had fallen out of the copy at Roblox: found by the comparison and put back before publishing

## 2026-12-31: two thumbnails changed
You said: take Stanley Rex out and move the $40,000 up, and put the Bugatti Chiron where the Kaijuro was.

- [x] **"Everybody wants it" has no name any more,** also not on the plate under the skull. The $40,000 stands at the top, a little bigger
- [x] **"Stamp it" shows the Bugnotti Charon,** our version of the Bugatti Chiron, on a display plate. The price stays $12,000, because the car is a Legendary too
- [x] **The name in the picture is the one from the game.** The real brand name on a public page could get the picture or the game taken down
- [x] **Both are on the page,** approved by Roblox. The two old ones are deleted there. "Caught" is still the main picture
- [x] **New tool:** items that were drawn in Studio can go to Blender now (`ItemToBlend.luau`), so the older ones can be in a picture too. Tested with the Charon

## 2026-12-30, night: thumbnails like the big games, with the bacon
You sent a screenshot of Roblox Home: "so many good thumbnails use bacons, style it like these".

- [x] **The player in all pictures is the bacon,** with Roblox's original hair, black jacket and blue shirt. I had left it out in the evening, that was too careful: a Roblox character on a Roblox page is normal. Dibs is gone again
- [x] **Icon and six pictures are new,** in the style of your screenshot: white line around the heroes, strong colors, one huge word or price, arrows → [[Roblox Page]]
- [x] **One new idea: "Real or fake".** The same golden mask twice, green and red, $40,000 or $2,000, and the bacon screams. It is the name of the game as a picture. "Here it comes" went out for it, the icon shows the same thing
- [x] **Every price is true.** $40,000 is what a Mythic is worth in the game, a fake is worth 5% of it
- [x] **They are on the page.** Roblox has checked and approved the icon and all six within minutes. **"Caught" is the main picture,** your choice
- [x] **A sheet for your own test** → [[Test Day]], *Your own test*

## 2026-12-30, evening: the page at Roblox, badges, and a face for the pictures
You said: put the bacon hair character into the thumbnails, upload the 21 pictures, make the badges, and do the Creator Hub, the templates and the questionnaire.

**A character of our own: Dibs**
- [x] **The bacon hair is not in the pictures.** That hair, the jacket and the shirt are designs of Roblox, not ours, and Roblox looks at every picture of a page. So the game has its own figure now: **Dibs**, with a purple wave of hair, a yellow hoodie with a magnifying glass and a pencil behind the ear
- [x] **Icon and all six pictures are new,** with Dibs instead of the man. Same scenes, same collectibles → [[Roblox Page]]

**Done at Roblox**
- [x] **The name is decided: Real or Fake? Auction Night.** Name, text and genre (Simulation, Tycoon) are on the page. The genre is locked until 2027-01-29
- [x] **The 21 pictures** of the Robux shop are uploaded, every offer has its own
- [x] **The five badges exist and are in the game.** Roblox knows all five numbers, and the running game reads them without a mistake. No badge has been earned yet
- [x] **Devices:** computer, phone, tablet. VR was still on, now it is off like console
- [x] **Security:** looked at every switch. All off, only the one for your saved tests is on
- [x] **Who meets whom:** *Occupancy* 6, *Friends* 20, so the first few players land in one market
- [x] **Quick Words:** our five are in a group of their own, *Market*. Roblox is checking them
- [x] **The five templates** that delete a player's data when they ask for it. The names are the same as in the code
- [x] **Version 79 is published,** still only for you. 52 checks passed (badges, settings, offers)
- [x] **The questionnaire is sent, and the ratings are there.** Your answer to the gambling question: **No**. Roblox gives the game **Minimal**, its lowest level. America: Everyone. Europe and most of the world: 3+. Higher: Germany 12+, Indonesia 13+, Brazil 14 or 18. No country is closed → [[Roblox Page]]
- [x] **One old answer was wrong, found while filling it in.** "Random things for Robux" is **Yes**: Roblox also counts purchases that raise the *chance* of rare things. Builder Coins pay for shop levels, and a bigger shop brings rarer things
- [x] **GitHub stays public.** Your decision

## 2026-12-30: saving between tests, reasons to come back, months of goals
You said: progress is not saved between tests, nobody should leave the first auction, and people should come back every day for a long time.

**Repaired**
- [x] **Saving between your tests.** In Studio the game kept everything only in memory, on purpose, and forgot it when you pressed Stop. Now a test saves like the real game, in its own place (*Test_*), so it never touches real saves. **It needed one switch,** on since the same evening: Studio, File, Experience Settings, Security, *Enable Studio Access to API Services*. When it is off, the game says so on the screen: "This test is not saved!"
- [x] **NEW GAME** in the settings, only in Studio: you begin again from the start. Tap twice
- [x] **Nobody can leave the first real auction any more.** The exit and HOME are gone until it is over. Before, a beginner could walk away in the middle and never see the best part. The small practice auction had no exit before either

**New: a reason for every day**
- [x] **Three JOBS a day and a big one for the week.** A button JOBS on the right, or key J. Paid at once, nothing to collect. They begin after the first real auction, so the first minutes stay calm
- [x] **Job days** only grow. Prizes at 3, 7, 14, 30 ... 365 of them. A missed day costs nothing
- [x] **A special guest** once a day with something better than usual, every seventh one brings a Legendary

**New: goals for months**
- [x] **Medals:** three for each of the 61 collectibles: found it, saw through a fake of it, sold enough of it. That makes 183. The Guidebook shows them on every card, and what the next prize is
- [x] **Golden families:** all medals of a family, and it sells for 10% more
- [x] **From shop level 6 on you need medals too,** not only coins. Who plays has them long before the coins
- [x] **Grand Reopening:** after the biggest shop you start again with the Stall and get a crown on your sign. You keep everything else. Five crowns. They cost coins you have earned, nobody can buy one with Robux
- [x] **Five more Eye Ranks,** up to Golden Eye, and **nine shop paints that nobody can buy,** only earn
- [x] **How long it lasts,** calculated for a whole year with 20 minutes a day: biggest shop after 18 to 30 days, all crowns after 4 to 6 months, the last rank after a year

**Research and plan**
- [x] Pages of Roblox and data firms, 17 games that people play for months, 20 videos (what is written about them, I can't watch videos). What we learned, our goals, and an update for every Saturday after the launch: [[Update Plan]]
- [x] The game now counts jobs, medals and crowns, so we will see what really brings people back → [[Numbers to Watch]]
- [x] **A second pair of eyes** read all the new code. No coins or items can get lost, but it found seven smaller mistakes, all repaired. Two examples: a daily job could ask for something that was not possible any more that day, and the special guest stood at the end of the line where nobody knew who it was. Now this guest comes next and has a sign over the head
- [x] **1,320 checks passed,** in 69 test files

## 2026-12-29, night: Paint Shop, themes, Wanted board, and the shop for Robux
The first update from the plan, moved forward because you wanted it now.

**New in the market.** Both signs SOON! are gone.
- [x] **The Paint Shop is open.** 12 finished paints for coins ($0 to $10,000). The first one, Fresh Mint, is a gift. You see every paint on your own shop at once, before you pay, and so does everybody else
- [x] **Color Wheel:** walls, roof, details, letters and floor, each in one of 305 colors. You pick, nothing spins
- [x] **Two themes:** Candy (lollipops, icing, candy canes) and Space (rocket, planet, a small ufo). They fit all four sizes of building, and something always moves softly
- [x] **Wanted board at the gate:** four things that collectors look for, the same for the whole world. Three new ones every day (1.5 to 1.75 times the price), one MOST WANTED for a week (twice the price). It only pays for real ones. A fake comes back and costs reputation

**The shop for Robux.**
- [x] **A button SHOP on the left** and a small + beside the coins. Four pages: DEALS, COINS, LOOKS, SHOW
- [x] **Three packs that are worth it:** Starter Pack 99 (would be 198 one by one), Shop Boss Pack 349 (497), Collector Bundle 599 (974). A pack disappears when the parts you don't have yet cost less
- [x] **YOU NEED $400 MORE!** comes when a tool, a bigger shop or a paint is too dear. Two ways, both the same size: first a free one, for example "Put it on your shelf!", then the smallest pack that is enough. Afterwards you are back where you were
- [x] **Cards for offers,** for example the Starter Pack after your first real auction. One per visit at most, each only once, and only after an auction that went well. OFFERS in the settings switches them off
- [x] **What I left out on purpose:** countdowns, "only 2 left", sales that never end, and coins for Robux when you want to bid. The last one would be paying for luck. Why and where it comes from: [[Monetization Plan]], section 4
- [x] **Read once more by somebody else:** an agent that had not written it went through all of the new code. No way to lose coins or things, but eight mistakes, all repaired. The worst one: whoever had taken off his first theme and then bought the second one would have lost it again at once
- [x] **Played, on a small phone and on a computer.** I tried a theme and colors on, bought with made-up offers in a trial copy, handed a duck in at the Wanted board and won an auction. Repaired on the way: on a small phone SHOP and the gear reached into the thumb buttons, a message covered IT IS REAL!, and after a purchase only the shop window said how many Builder Coins are left (now the tools and the shop levels say it too)
- [x] **All 1,267 checks passed,** in 64 test files

![[39 The candy shop.jpg]]
![[40 You need more coins.jpg]]

## 2026-12-29, evening: published again, only for you
- [x] **Version 67 is published:** 94 collectibles, softer fakes for the weekly drops, new effects. Before, your phone still got version 60 from 2026-12-28. Afterwards I asked Roblox: the game is still private, and a server holds 8 people. Nobody was invited
- [x] **"Left to do" is up to date again**

## 2026-12-29, afternoon: new effects, new pictures for the Roblox page
From the two videos you sent, and from what we found about both topics.

**Effects.** Every effect of the game is rebuilt: stamp, real, fake, coins, sales, tomatoes, eggs, pies, stars, thunder, fireworks, a new shop, a new level, the stamps on the daily card. New is a quiet light around Legendary things and Mythics at the auction.
- [x] **Many layers, one job each,** up to twelve: a dark splash behind (so you see it in daylight), flash, jagged star, ring, wave on the ground, sparks, little stud bricks, dust, late smoke. Before it was one or two pictures at a time
- [x] **Nothing ends at the same time:** first the flash, then sparks, then the bricks fall, the smoke goes last
- [x] **Everything has a weight.** The stamp is iron: a hard hit, cracks in the ground, a short shake. A tomato is wet, an egg cracks and the yolk follows slowly, a pie is soft
- [x] **Better on red things:** FAKE lies on a piece of cream paper now, before it was red on a red shoe
- [x] **Kind to eyes and phones:** never more than two flashes in one second and never over the whole screen. A phone gets about half of the bits. With everything at once this PC still shows 60 pictures a second
- [x] **Watched, not only tested:** at the counter, at the auction and on the simulated phone. The rules stand in the [[Style Guide]], *Effects*

![[38 The stamp comes down.jpg]]

**Six new pictures and an icon for the Roblox page,** modeled and rendered in Blender with our real collectibles. The old ones were collages with words on them. Now each picture acts out what you do: stamp, catch, trick, look, sell. No text on top, one big thing, clear faces, simple background.
- [x] **Looked at by somebody who did not know the game,** as small as on a phone. After that I changed what they found, for example: a sneaker that looked like a famous brand is gone, round coin signs that looked like casino chips are square now, and the hand on the stamp is easy to see
- [x] **What they are for and how to test them** → [[Roblox Page]]. Which one brings the most clicks, only real players can tell. Nothing is uploaded

![[2 Caught.jpg]]

## 2026-12-29: 94 collectibles, ten new families
- [x] **Twice as many collectibles: 94 instead of 47.** For each new one I looked up the real thing first (year, sizes, how you spot a copy), measured photos of it and then modeled it in Blender. It gets the same studs, colors and light as the old ones, so nobody sees which ones are new. All of them, with their mistakes: [[Item List]]
- [x] **Seven new families from the first day:** Phones, Figures, Music, Treasures, Consoles, Space, Fossils. Three more wait as weekly drops: Instruments, Coins, Trains. Seven old families got one more thing each, for example the Swarduckski, a duck of cut crystal
- [x] **Launch: 61 things in 13 families.** The other 33 come as seven weekly drops
- [x] **Every bigger shop brings something new.** A beginner meets the six old families first. Phones and Figures come to your counter with shop level 2, Music and Treasures with level 3, Consoles and Space with 4, Fossils with 5. The window BIGGER SHOP says it: "NEW: customers bring Phones and Figures!" Stalls, auction and Fake of the Day have everything from the start
- [x] **Six Mythics at the launch:** Stanley Rex (the skull of a dinosaur) and King Toot's Mask are new. They stand in the show windows at the auction
- [x] **Every new thing can do everything:** four mistakes to see, a wrong weight, a wrong mark under the lamp, a wrong serial number, a small movement, a page in the Guidebook. One of my tests looks at every clue on all 94: does the ring in the game really lie on it, and can you see it?
- [x] **Softer wrong colors for the weekly drops** too (cameras, watches, crowns, teddies). Their fakes hide as well as the others now
- [x] **The Market Party is brighter:** more light in the fireworks
- [x] **Customers are on time on slow devices.** On a phone that draws only a few pictures a second they walked too slowly and came late to the counter. A test found it
- [x] **New pictures in all notes and a new film for the page:** 26 seconds with today's prices, without sound
- [x] **1,298 new shapes uploaded** to your Roblox account, private. The map is built again with the new things on shelves and stalls: the same in the file on this PC and in the private Roblox game. Good to know: the list of shapes is nearly full (197,759 of 200,000 letters). For even more collectibles it needs a second page first
- [x] **All 1,190 checks of the game passed,** in 59 test files. On the first run three failed, and none was a mistake in the game: one test counted old sparks as coins (repaired), another needed more time than it got

![[Items Fossils.jpg]]

## 2026-12-28, night: ready for your phone
- [x] **Published, but only for you** (version 60). Afterwards I asked Roblox: the game is still private. Nobody was invited
- [x] **Servers for 8 people** instead of 60, because there are 8 shops. For this you gave my tools the permission to edit the place information
- [x] **Roblox's new chat is on.** Tried in a short game: it starts folded up, and when it is open it ends above our big buttons and covers nothing. No errors. Only looked at on the computer, not on a phone
- [x] **Avatars were already on R15 only,** nothing to change
- [x] **The auction is allowed:** Roblox told you so. The notes no longer call it the biggest risk

## 2026-12-28, evening: coin packs in one row, new things for Robux, the first tool
- [x] **The four packs of Builder Coins stand side by side** in one row, on computer, tablet and phone. Everything else keeps its own line below
- [x] **Roses and confetti are gone,** in the game, on the map and in the Robux shop. At a stamped fake everybody still throws for free: **tomatoes, eggs and pies**
- [x] **Three new things for Robux instead:** *Speed Shoes* (149, always 35% faster, not on top of ice cream), *Rainbow Trail* (79, a rainbow behind you) and *Market Party* (49, 40 seconds of balloons and fireworks for everybody, with your name). They say SOON! until they exist at Roblox. The Kit has no throws any more, the Starter Pack has $8,000 instead of $6,000 and throws, and a full stamp card brings $1,000
- [x] **At the end of the tutorial comes YOUR FIRST TOOL!:** the Scale for $150, with BUY, ALL TOOLS and NOT NOW. Only when you have no tool and can pay it. It takes coins of the game, no Robux
- [x] **The stand THROW STUFF! is called SHOW TIME! now,** with a big microphone on its roof, balloons and rockets
- [x] **Pictures for the three new offers,** and new ones for Kit and Starter Pack: `Art/Roblox Page/Offers`

## 2026-12-28, afternoon: more money, Builder Coins, better snacks
- [x] **Everything is worth twice as much:** $200, $800, $3,000, $12,000 and $40,000. You start with $600. Tools, snacks and the first shop levels cost the same as before, the late levels cost more. Calculated for somebody who looks closely: the first bigger shop on day 1 or 2, the biggest building on day 5, the last level on day 24 (it was day 48)
- [x] **Calling a fake pays half of what a real one is worth,** at the counter, at a stall and at the auction. At the auction everybody who was right shares it (at most $6,000 for one fake), or friends could send in fakes only to call them. So that nobody taps blindly, a false accusation costs 15% now instead of 10%
- [x] **Coins for Robux: Builder Coins.** Four packs, a Starter Pack, 2x Coins and a Big Back Room, on a new page COINS. They pay for shop levels and tools, never for bids: that would be too close to gambling for Roblox → [[Monetization Plan]]. They say SOON! until they exist at Roblox
- [x] **BIGGER SHOP shows in percent what the customers bring,** because Roblox asks for that
- [x] **Snacks are worth it now.** They last two market days. Lemonade: one more heart, and false accusations cost half. Popcorn: one more test, and 20% more for what you sell at the auction. Ice Cream: you run faster, and your shelves sell 50% faster
- [x] **Nothing lies under the shop level any more.** At the counter and at the auction the speech bubble ends beside it, and the cross stands below it. A test looks at that in every window size
- [x] **The icon and five pictures for the Roblox page are ready:** folder `Art/Roblox Page`. The town shows as many people as a full server has (8 players and 8 visitors), and the two things that looked most like famous brands are out of it. Nothing is uploaded → [[Roblox Page]]

## 2026-12-28: false accusations cost something, fakes hide better, ten shop levels
- [x] **A false accusation is punished.** Whoever points at something that is fine pays the seller an apology (10% of the normal price: $10, $40, $150, $600, never more than they have) and loses 2 reputation, on top of the lost heart and the higher price. Calling a real item FAKE at the auction costs 5 Eye Points and 2 reputation, but never a rank and no coins. The lesson, the two arranged customers and the Fake of the Day stay free
- [x] **Fakes are harder to see.** Most fakes have only one small mistake now. Lazy ones (3 or 4 mistakes) are 12 of 100 Common fakes and none from Epic on, and they get rarer with every Eye Rank. On 22 of the 30 collectibles of the launch the wrong color is only a shade away: a red-orange beak instead of a red one, a dark gray border instead of a white one. New shapes for all of them are on Roblox
- [x] **Throw as much as you want at a fake.** As soon as an item at the auction is stamped FAKE, tomatoes and everything else are free and without end for everybody. At real items it stays as it was
- [x] **Ten shop levels instead of four,** and the first ones come sooner. The four buildings stay, the levels between bring more shelves, show stands, back room and, from the Boutique on, more buyers. Calculated for somebody who looks closely: level 2 on day 3, the biggest building on day 13 instead of 22, the last level on day 48 → [[Game Plan]], section 8
- [x] **Your shop level stands always in the top right corner,** with a bar to the next one. A tap opens the window with the next shop. Only on a phone it hides while an item or the auction is open: there is no room
- [x] **Old saves move over by themselves:** the old levels 2, 3 and 4 become 3, 5 and 7, so nobody loses a shelf
- [x] **The second stamp at the auction** flies up and makes room while the first one falls
- [x] **The code that never runs in Studio is read again** (real saving, Roblox's text filter, badges, passes, real devices): no mistake found. Only a test with the real store can prove it → [[Test Day]], step 3

## 2026-12-26, day: ready for its page at Roblox
Played, searched and written while you were away. Nothing big was added to the game, that waits for the two tests with people.
- [x] **The sellers' sentences follow Roblox's rules now.** Roblox allows at most 12 ready-made sentences in a whole game that players show each other, without . ! ? at the end, and each one has to go through its text filter. We had 28, ten of them for Robux. Now there are 12 new ones, every seller has all of them for free, and the filter reads each one first. *Seller Lines* is gone, so the Robux shop has 8 offers: 4 passes and 4 products
- [x] **A call in the last second counts.** Whoever pressed REAL or FAKE in the half second after the bids began got "NO CALL", or even a bid by accident, because BID lies where the call button was. Now the call counts, with a key and with a finger. I tried both on the simulated phone
- [x] **You never bid more than you have seen.** When somebody else is faster while your finger comes down, the price on the button has already changed. Now the game says "Somebody was faster! Bid again." instead of taking the higher price
- [x] **Five smaller tap mistakes in the auction are gone,** for example: a finger that slides over a button while you turn the item no longer presses it
- [x] **The crowd is sad with you when you have paid too much,** also when the item is real
- [x] **A plan for the launch:** [[Launch Plan]]. From the two tests to the first 100 real players, with days, buttons, and marks when to go on and when to stop. 210 facts looked up at Roblox and other developers, each one checked a second time
- [x] **Ten short videos "Which one is fake?"** for TikTok and YouTube, with a table for every day: when, what to write below, and when to stop → [[Short Videos]]. Nobody has posted them
- [x] **The film for the Roblox page:** 22 seconds of the real game, `Art/Roblox Page/Page video.mp4`. Roblox takes it only when the game is public → [[Roblox Page]]
- [x] **All notes compared with the finished game:** 35 mistakes corrected. The launch notes of the frog game had old numbers too

### Several players on one server
Until now I had only played alone, against computer bidders. Studio can start a real server with two devices on this PC. So I steered two friends, and later a third one, through five market days.
- [x] **It holds.** Two friends arrive in the same second, sell to each other, bid in the same moment, want the same thing at once, stand in each other's shops, and leave in the worst second. No error, every coin was right, and the server still counted 60 steps a second
- [x] **Eight helpers read the code with one question:** what goes wrong when real friends play? Six searched, two tried to prove them wrong. 33 of the 34 reports were true, most of them small. Then six fresh ones read my repairs and found ten more small things. All of them are repaired too. What changed:
	- **BID was dead for half a second** after somebody had gone higher. Now it listens at once
	- **"You are the highest bidder!"** stayed there although it was no longer true
	- **Two equally good players:** only one of them won the evening. Now both win, and the window says how many share it
	- **Whoever lost the connection** found their fake in the back room again, without a word. Now a message says: send it again
	- **A friend at my counter** stood in the picture, and their name could lie on top of the item. Both are hidden while an item is open
	- **Friends who begin together** got one of the same four fakes for their first auction. After the first stamp everybody knew the answer. Now there are eight, and they take turns
	- **Popcorn before the first auction** was lost money. Now it can be bought from the second one on
	- A double tap on the cross left the auction without asking first. And a call right after the bids began could miss its button
	- **REAL or FAKE lights up at once** when you tap it, also with a slow connection
- [x] **[[Test Day]] is written anew.** The old plan had a mistake that would have spoiled Test 2: when everybody sends a fake, everybody knows the answer. Now a coin decides in secret. The game also writes down a better number: how many of the *fakes* somebody caught. Whoever buys everything without looking is right 65 times out of 100, so "right" alone says nothing
- [x] **The robot of the first lesson** has a round third eye now. And the words on the left screen of the stage no longer hide behind the rooster

![[37 Several players on one server.jpg]]
_Two friends at the toy stall (one was faster), a friend at my counter, the winners, the Fake of the Day._

## 2026-12-26, night: the first visit, reasons to come back, sound
You said: continue with the next phase, and what comes after it. That was tutorial, player retention, sound.

### The first visit is new
The old lesson had five parts and took more than five minutes. An average visit to a big Roblox game lasts about seven to ten. So everything was cut down to what a new player really needs, and the rest is explained at the moment they need it.
- [x] **Three short lessons** (about 3 minutes): catch a robot with three eyes, buy and sell a real card, then a small auction only for you. One short tip and one hand at a time, never more than 8 words. Only the card before the small auction shows three short sentences at once
- [x] **A window at the end:** WELL DONE!, $100 as a present, and what comes now, soon and always
- [x] **Two arranged customers afterwards:** a scratched shoe that gets cheaper, and a good fake you catch, keep and send to the auction with one tap
- [x] **The market clock waits while only beginners are on the server:** during the lesson, and up to 2 and a half minutes more for the first two customers. When a beginner who is alone is done, the bell comes within 45 seconds
- [x] **Your first own fake in a real auction meets easy bots,** one single time, when it is Common or Rare and no other real player takes part. After the stamp the game says so
- [x] **Seven small tips** in the right moment, each one only until you know it
- [x] **You can stop at any second.** Whoever comes back goes on where they were, and nothing pays twice

![[35 The first visit on a phone.jpg]]
_The first visit, from left to right: the robot, the card, the small auction, the present, the two arranged customers._

### Reasons to come back
Only things that wait for the player. Nothing runs out, and staying away never costs anything.
- [x] **WELCOME BACK:** a window shows what your shelf sold while you were away, coin by coin
- [x] **Stamp card:** every guess of the Fake of the Day is a stamp. Seven stamps bring a golden eye on your shop sign and 3 free throws
- [x] **Honest numbers:** the sign now counts the real guesses of all servers. Before, it began with an invented number
- [x] **The winners' window** says what to do before you go: "2 of 4 are empty: FILL MY SHELF", and how far the next Eye Rank is
- [x] **Settings** for voices and shaking, and TIPS AGAIN
- [x] **Five badges for the Roblox profile** are built in and have their pictures: My Own Shop, Sharp Eyes, Fooled You!, Golden Eye, The Gallery. They sleep until you have made them in the Creator Hub and given me their five numbers → [[Roblox Page]]

![[36 The first evening on a phone.jpg]]
_The first real auction, the winners, the Fake of the Day with a full stamp card, the next day._

### Sound
- [x] **All 80 sounds were measured,** without playing one. Each has its place: a tap is quiet, the big stamp is the loudest thing in the game
- [x] **The figures have voices,** short and different for bear, cat, pig and the others
- [x] **One rhythm for the big moment:** drums, silence, stamp, then the crowd
- [x] **Never a happy sound when you lost coins,** not even from the crowd, and no casino sounds
- [x] **Everything together is louder now.** The whole game was about 7 dB quieter than other games on a phone, now 3 dB of that are made up. One number changes it, `Config.LOUD`
- [ ] **Not heard yet.** I can measure loudness, but not taste. That needs your ears for 15 minutes

### Lighter for phones
- [x] **New copies for far away.** Every collectible has a simple version that you see from a distance. The 105 on the map now need 113,000 triangles together instead of 266,000, and you don't see the change
- [x] Collectibles in far shops that would only be a dot are not drawn any more. On a phone that begins at about 130 studs, on a computer at about 340
- [x] **The view over the whole map** needs 448,000 triangles now, before it was 589,000. In the worst case (all eight shops at the biggest size, 160 things in them) it is 568,000 instead of 766,000. This PC shows a steady 60 pictures a second in all these places. The normal market was measured by day and at night, the worst case only by day
- [x] **On a simulated weak phone** (little memory, low graphics) the view over the whole normal market needs only 233,000 triangles, because such a phone leaves a lot out. The worst case was not measured there, and a real phone still has to prove it

### Mistakes I found by playing it myself, on a simulated phone
- [x] **In the first small shop a tap on the book showed only a brown beam.** On a wide phone screen the camera went so far back that a roof beam stood in the way. Every new player would have seen that in the first minute. Now it stays in front of the beam, and a test measures the room in all shops
- [x] **On phones the camera didn't turn to the customer,** because Roblox's own phone camera turned it back at once
- [x] **The first item of every auction was black for two seconds,** because the sky changed to night at that moment. Now the lights go out while the last two seconds count down, like in a theater
- [x] **Two numbers instead of one:** you paid $25 and got $10 for the right call, but the paper only said -$15
- [x] **The two big screens at the stage read backwards:** "FAKE! IT IS" and "FAKE? REAL OR", because the small line hangs below the big word. Now it says "FAKE! STAMPED!" and "$75 SOLD!"
- [x] **The words on the buttons at the edge were tiny on a phone.** AUCTION, MY SHOP and EXTRAS had only 11 px, now the buttons are wider and all words have the same size
- [x] **On a computer Roblox's own windows lay on our buttons.** The chat hangs in the upper left corner, the list of players in the upper right one, and that list grows: with three players it lies on AUCTION, with five on MY SHOP too. My pictures never show Roblox's own windows, and alone you don't notice it. Now the big buttons stand in the lower corners on a computer, on phones they stay where they were. While a window or an item is open, chat and list fold away on every device
- [x] **In the first person view no window could be clicked,** because Roblox holds the mouse in the middle there. Now every window sets it free. And whoever writes in the chat can't press a game button with a letter
- [x] **The first picture waits until your own shop can be seen,** at most 8 seconds longer. On the very first start a phone has to fetch every shape, and nobody should watch how the shop comes together
- [x] **The big market clock jumped back 15 seconds every morning,** and birds sang while it was still dark. Both are gone
- [x] **Roblox would have translated the names on the items.** It translates every game for players from other countries by itself. But on a fake the name can be the clue: BOLTB0T instead of BOLTBOT. Now the letters on an item stay as they are, on the item, in the Guidebook and in every list of mistakes. All other words may be translated, and the longer ones shrink until they fit
- [x] **Players who can't read small letters** can choose bigger ones in Roblox's settings. The words would have grown out of our boxes then. Now they stay inside, in all windows
- [x] **Players who don't like shaking and spinning** can switch on *Reduce Motion* in Roblox's settings. Our game listens to it now, from the first picture on: no camera shake, no turning pictures, no windows that jump

Then five fresh pairs of eyes looked for mistakes in everything new, and two others checked what they had found:
- [x] **The lesson could get stuck.** Whoever waited more than 20 seconds before choosing a price for the first card saw a page without a way out, because the server had sold the card already. Now the page closes and the lesson goes on
- [x] **An evening counts only for whoever stays until the end.** Before, somebody who left after the first item got the reward for the first auction too
- [x] **Once you have your place at the auction, no window opens by itself any more** before the first item. That item tore it away before you could read it
- [x] **Signs that say SOON!** While only beginners are here the market clock waits for them. Every sign showed a time that stood still and then jumped. Now they say SOON! until the clock runs again
- [x] **A very weak phone could lose your shop.** Phones with little memory forget what is far away. At the stage MY SHOP was missing then, and in the lesson nothing showed the way home. Both work now, also when the shop is not loaded
- [x] **Your own fake shows two numbers** after the auction: what it was sold for, and what the trick itself earned. When a bot has bought it, the window also says that it comes back to you as a trophy
- [x] **The scratched shoe of the first customer** said "nobody knows yet" in its window, although the game had just told you that it is real
- [x] **Bots were called people.** Now it says "fooled 3 bidders!", in the winners' window, over the show stands and in the newspaper
- [x] **A quick double tap on SKIP** threw you out of the lesson. Now the second tap has to be on purpose
- [x] **Two leaks are closed.** Every thing that had ever been in a shop stayed in the phone's memory. After an hour that would have made the game slower
- [x] **With a controller** the window TONIGHT'S AUCTION had no button to start on when you had nothing to send
- [x] **The Fake of the Day lost guesses.** When you were alone, guessed and went home, your guess was not counted for the world. Now a closing server writes the last ones down first
- [x] **Messages that overtake each other.** A button asks the server, and the answer could arrive before the news that belongs to it. Roblox says so in its own documentation. Then a window would show the old state for a moment, or play the wrong sound. Now everything travels one behind the other, and a lost answer can't block a window any more

Then I played the whole first visit two more times, on a phone and on a computer screen. Three more fresh readers looked at every repair, and a fourth one checked them:
- [x] **Nobody said why it was a fake.** The stamp came down, FAKE!, and you never learned what you had missed. Now up to two small red plates under the word show it, for example "There are 3 buttons"
- [x] **READY became I'M OUT.** Both buttons lie in the same place. Whoever tapped READY half a second late was out of the bidding. Now I'M OUT waits a little longer before it listens
- [x] **A camera that stayed behind.** "Reset Character" at the counter or on the stage left the camera in the empty shop for ever
- [x] **The golden eye stood in the middle of the big letters on the roof.** Now it has its place right beside the shop name, and it gets smaller with the distance like everything else
- [x] **The chat folded away in the middle of a word** when a window opened by itself. The rest of the sentence would have pressed buttons: R means REAL, E means BID. Now it stays open as long as you write
- [x] **Chat and list blinked for a second** between the last item and TONIGHT'S WINNERS
- [x] **A tablet that loses its keyboard:** the chat lay on ITEMS
- [x] **Another language in the middle of the game:** the words that were there already didn't shrink

### Help for the launch
- [x] **[[2026-12-26 First Visit and Coming Back Research]]:** what the big games do in the first minutes, what really brings people back, and which rules count for children. Nearly every number has its source beside it
- [x] **[[Test Day]]:** how you let 5 people in without going public, and what they do. The game counts right calls and sold fakes by itself and writes them into its log, so you can watch their faces instead
- [x] **[[Numbers to Watch]]:** at which step new players stop, where you see that, and when you should act
- [x] **[[Roblox Page]]:** the answers for Roblox's content questionnaire, checked against the code. Only the one about gambling is still open: it waits for an answer from Roblox
- [x] **Pictures for all Robux offers,** drawn with our own icons: folder `Art/Roblox Page/Offers`. Nothing is uploaded, and nothing is on sale
- [x] **The notes compared with the code, sentence by sentence, three times:** 30 corrections, then 13, then about 35 small ones. The most important one is in [[Test Day]]: which button in the Publish window would open the game for everybody

### Scratches and dirt
- [x] **They now lie flat on every item.** I measured the places on all 47 items again, so no scratch hovers in the air or hides inside

### Tests
- [x] **1,126 checks in 57 test files.** None failed. After the last small repairs I ran the files again that belong to them
- [x] **Another language, bigger letters and Reduce Motion:** 34 of these files ran once more on copies of the game in which one of the three is always switched on. Nothing breaks and nothing is cut off
- [x] **A test child** plays the whole first visit: it reads as slowly as a 9 year old and does only what the hand shows. A second one presses wildly around. Neither gets stuck
- [x] **A beginner and an old player on one server** are tested together
- [x] **I played the whole first visit** on a simulated phone and on a computer screen, up to the second day: the lesson, both customers, the bell, the big auction as seller and as buyer, the Fake of the Day with a full stamp card, WELCOME BACK and all four shop sizes. No error in the log
- [x] **Tablet, weak phone and a bad mobile connection,** all simulated. On the tablet nothing covers anything. The weak phone finds the way home even when it has forgotten the shop. With 0.4 seconds of delay the whole lesson and the small auction run through, and three hasty taps on BID are still one bid

## 2026-12-25, day and evening: the whole game runs, one stud look for everything
You asked for safe testing, the missing pieces, the same studs everywhere, smaller windows when you inspect something, and everything that was left on the list.

### Play it
- [x] **The game code is in the place and a whole day was played:** first customer, haggling, shelf, stalls, tools, Fake of the Day, bell, auction, results, bigger shop. On the computer, and the main windows at phone size too
- [x] **All windows are there:** counter, look, my items, one item, tonight, auction, bigger shop, Guidebook, tools, Fake of the Day, travel map, results, settings, Robux shop
- [x] **Eight players over several days** are played by a test: nobody loses or doubles an item or a coin

### The same studs everywhere
- [x] **Map:** walls, floors, signs, price tags and trims have studs that fit. Before, 6,981 of 11,234 parts had none. Now it is 319 of 11,193, and those are letters, faces and glass
- [x] **All 47 collectibles** have the same studs as the houses, on every face. Smooth on purpose: glass, lenses, clock faces, screens, eyes and printed words, so you can read them. All 1,749 new shapes are uploaded
- [x] **Every window** shows them too
- [x] The places where the Guidebook points ("look here") were measured again for all 47

### Inspecting
- [x] **Smaller windows, bigger middle.** The item is always as big as the free space allows, on every screen. It never hides behind a window again

### Bigger shops
- [x] **Level 3, the Boutique** (15,000 coins): a fashion house with balconies and a steep roof. 12 shelf places, 3 show stands
- [x] **Level 4, the Gallery** (60,000 coins): a little museum with marble columns and a dome. 16 shelf places, 4 show stands
- [x] **Precious things wait longer** for a buyer in a bigger shop. Who does not want to wait goes to the auction. Without this a big shop earned too much

### Robux shop (built, nothing is on sale)
- [x] **All nine offers work:** throws, Grand Opening Kit, Seller Lines, three stamp effects, host a show, Gold Card. Never coins, never answers → [[Monetization Plan]]
- [x] They say SOON! until the passes and products exist at Roblox

### Weekly drops and the Roblox page
- [x] **Four drops are ready:** teddies, cameras, watches, crowns (17 items). You write a date into one line, the rest happens by itself on every server
- [x] **Name, text and picture plan** for the page → [[Roblox Page]]

### Plan and game compared
Fresh readers put every promise of the plan beside the finished game. What was missing is in now:
- [x] **Every new Eye Rank** gives the frame of your stamp a new color, for free
- [x] **The Guidebook** also counts real things you win or sell at the auction, and tells you when a new one gets in. Last goal in the game: find all collectibles
- [x] **A fake on your show stand** tells everybody how many people it fooled
- [x] **The board at the stage** shows all five things of the evening. The paint shop and the Wanted board say SOON!
- [x] **A small check on players who are never wrong.** It only sends you a number
- [x] **The plans say what the game really does,** also the text for Roblox about the auction. Please read that one again before you send it

### Mistakes found and fixed
- [x] **Two memory eaters.** One test ran in an endless loop until Studio had 13.7 GB. That is very likely what crashed the PC in the night. In the evening Studio's own script checker never finished one of our files and took up to 34 GB. Both are cured, and there is a tool that finds such files
- [x] **A review of the whole game** by fresh readers found about 40 real mistakes. The worst ones: buying a thing nobody had seen by tapping twice, coming too late to an own auction, paying for a bigger shop that was not built yet. All are fixed and most have a test

### Tests
- [x] **All 42 tests pass** (818 checks), one after the other in the finished place
- [x] **The whole map is checked:** no way out, no spot where you get stuck, nothing in the way, nothing flickers
- [x] **Played by hand** on the computer, and the main windows at the size of an iPhone 16. No errors
- [x] **Speed:** the heaviest view needs 433,000 of our limit of 500,000 triangles, and this PC shows a steady 60 pictures a second
- [ ] **Not good enough yet:** when all eight players own the biggest shop and it is full of goods, it is 600,000. Fine on this PC, not tested on a weak phone → [[Map]], section 5

| Where | What is in it |
|---|---|
| **This PC** and `Studio/Real or Fake.rbxl` | Everything |
| **GitHub** | Everything in this folder, except the item photos and [[Item Sources]] (on purpose) |
| **Roblox** (private) | The finished game. Compared piece by piece with the file: all the same (version 40). **Not published,** so nobody can see it, your phone neither |
| **GitHub, second private repo** `roblox-notes` | All other notes of the vault |

## 2026-12-25, morning: everything saved after a crash, new plan
The PC crashed at about 2:34 AM while the game code was being tested. It is the same crash code (0xD1) as on 2026-12-16, when the old storage driver was the reason. Studio was using more and more memory right before it, which means a lot of work for the drive. So that is probably what started it, but it is not proven.
- [x] **Nothing in the files is broken.** The 16 files that were not on GitHub yet are there now
- [x] **The Roblox version is complete:** map and all items are there, saved again as version 32. Its scripts were compared with this folder: all the same, except three small changes and two new files that belong to the game code
- [x] **"Left to do" is rewritten.** The game code is much further than the old list said

| Where | What is in it |
|---|---|
| **This PC** | Everything |
| **GitHub** | Everything in this folder, except the item photos and [[Item Sources]] (on purpose) |
| **Roblox** (private) and `Studio/Real or Fake.rbxl` | Map and items. **Not the game code yet,** because it has never run as a whole |

## 2026-12-24: 47 real collectibles, built from photos
You sent two pictures (a two-blue hypercar and a watch with a wave dial) and asked for real photos, studded but half realistic models, and small movements.

![[All items in motion.mp4]]

All of them in one picture: ![[All Items.jpg]]

### The shapes are on Roblox
The curved parts of the models (a car body, a duck, a crown) are drawn by code, and only Roblox can store them. After your OK for the screen **all of them are uploaded: 2,353 drawings.** It cost nothing.
- [x] **Every single one checked:** loaded back from Roblox and compared with its drawing, 2,353 of 2,353 are the same
- [x] **Both copies are built with them,** your private Roblox version and the place file. The models now stay when you press Play and when you close and open the place
- [x] **The running game is tested with the real shapes:** every item with every mix of mistakes, speed by day and by night (numbers below)

### Mistakes found in the running game, all fixed
- [x] **The game's own code could not build a single item.** Only my test tool could, because it is allowed more. Now the test is written like real game code, and everything works
- [x] **Items came too late.** Small copies for shelves took up to 1.4 seconds each, big ones up to half a second. Now all 47 small copies together take 0.07 seconds, and a big item about 0.005
- [x] **Fakes on a shelf looked real.** Now you can see a wrong color there too
- [x] **Some fakes on a shelf showed the wrong mistake.** My short mark for a mistake was its first two letters, and "**co**unt" and "**co**lor" got the same one. So a fake with a wrong *number* of parts had a wrong *color* on the shelf, and some with a wrong color looked real. 188 of 705 mixtures were wrong. Now every mistake has its own mark, and a new check builds every mixture of every item and compares them
- [x] **The fake Floaty '92 could not appear,** and later its studs were wrong. It has its own shapes now
- [x] **Studs were cut off at the edges** of many big models. Now every big model has studs in exactly its size
- [x] **Words hovered a little** in front of their plates. Now all 165 sit on them
- [x] **Tiny cracks and spots** on six cars and one watch are closed. A new tool looks for such places by itself
- [x] **The glass stand of the Nine Dragon Crown** hid the flaps behind it. Now you see them
- [x] **Some moving pieces dipped into others** at the end of their way: name tags into a head, watch hands into the magnifier, lace ends into their metal rings, the teeth of Grimjaw into each other, the tail of the Bugnotti Noir into the car. All 397 moving pieces are measured at both ends now, and 13 items got a new way. A second new tool does this by itself
- [x] **Flaws you only see from close up.** Five fresh viewers marked 217 places on all 47 items, I looked at every one. Most are fine from near by, about 20 were real and are fixed. For example: two fins hid the exhaust pipes you have to count on the Bugnotti Noir, the words beside the keys of the Game & Clock were half covered, the day numbers on the Patrick Grandmaster ran into each other, the seat belts of the Manxter ended in the air
- [x] **The Build-It Bear** got sewn pads on its paws, like the ones on its feet

### The models
- [x] **All 47 items are built, each one from photos of the real thing.** 2 to 7 photos per item, measured first, then built
- [x] **The two from your pictures are new in the list:** Bugnotti Charon (Cars, Legendary) and Grand Sekai (Watches, Epic)
- [x] **Studs on most of the surface,** smooth glass, dials, lamps and edges, so you know at once which real thing it is
- [x] **Every item moves a little:** watch hands glide, wheels steer, teddies nod, wings flap, lamps glow. 397 moving pieces in all, the list is in the [[Item List]], section 3
- [x] **Every item has a fake** with four mistakes you can see: count, color, name, print or seams. Three more (weight, UV, serial) come with the game code → [[Item List]]
- [x] **Checked by fresh eyes:** somebody who had not built the model put it beside the photo and wrote down every difference. 512 points, nearly all are fixed. About 40 were solved in another way or stay on purpose, for example screws bigger than on the photo, so that you can count them
- [x] **No real logos, brand names or characters.** Signs, prints and creatures are our own

| Pictures | |
|---|---|
| ![[Items Robots.jpg\|400]] | ![[Items Cards.jpg\|400]] |
| ![[Items Sneakers.jpg\|400]] | ![[Items Ducks.jpg\|400]] |
| ![[Items Teddies.jpg\|400]] | ![[Items Cameras.jpg\|400]] |
| ![[Items Handheld games.jpg\|400]] | ![[Items Watches.jpg\|400]] |
| ![[Items Crowns.jpg\|400]] | |

**New: every item beside its fake** with all four mistakes. All ten pictures are in the [[Item List]], section 2:

![[Real or fake Cards.jpg|400]] ![[Real or fake Handheld games.jpg|400]]

### In the market
- [x] **Shops, stalls and roofs show the real items** instead of simple stand-ins. Every shop has the family of its theme, and a car or a watch on the stand. Every one of the 47 stands somewhere in the market
- [x] **Four stalls show a real one beside its fake:** Boltbot, Sky Hoopster 1, Theodore 1902 and Bleepo. See if you find the mistakes
- [x] **Six show windows beside the stage** hold the six Mythics

![[30 Show windows with the Mythics.jpg|400]] ![[32 All eight shops inside.jpg|400]]
- [x] **The fountain statue** is now a Golden Boltbot, still only painted
- [x] **Fake of the Day** is Captain Duckworth, with two mistakes
- [x] **Light for phones:** from far away every item turns into one simple piece. You don't see the change, but the device has less than half the work
- [x] `ServerStorage.Collectibles` holds one finished copy of every item, to look at or to drag into the map

### Tests
| Check | Result |
|---|---|
| Items on the map that move, in the running game | 106 of 106 |
| Moving pieces of the 47 big models, each one watched | 397 of 397 |
| Items that turn into the simple copy from far away | 105 of 105 |
| Ways out of the map, places to get stuck, things in the way, flickering faces | 0, 0, 0 and 0 |
| Items built in the running game by real game code | all 47 with every mix of mistakes, big and small: 1,551 built and compared, 0 wrong. Every mistake shows where it should and nowhere else |
| Speed on this PC, with the real shapes | a steady 60 pictures a second in the running game, in eight places, day and night |
| Load | at most 405 draw calls and 425,000 triangles. Our limits are 500 and 500,000 |
| Moving pieces that sink into something you can see, all 47 items and their fakes | 0 |
| The 188 mistakes you can see, compared with the [[Item List]] by five fresh viewers | all as written. One line of the list was wrong and is corrected (Aibark) |
| Error messages in play tests | none |
| Both copies compared | all 26,077 things are the same |
| Real phone, several real players | **not tested** |

### Good to know
- Your Roblox account now holds 2,503 small shapes named "RoF ...". **Please do not delete them,** the items would lose their form. (173 of them are older versions that nothing uses any more)
- When a model is changed later, only its new shapes have to be uploaded. That takes seconds
- On a shelf you can only see a wrong color. All other mistakes show on the big model on the inspection table. Only the pairs at the stalls show them in small
- The photos belong to other people, so they stay on this PC only: `References/Item Photos`. Which real thing an item comes from is in `Item Sources.md`, also only here
- The new names are **not checked by a lawyer.** The closest to a real brand are Tamagotcha, Mustank, Timberlog, Rolls-Choice Zero, Hasselblast, Rolliflip, Nite Mag and Rollo Submarino

## 2026-12-23, late evening: rare items in the plan
You asked if there will be rarer items, and who picks the items for the auction.
- [x] **Rare items** were missing in the plan. Now there are four levels: Common, Rare, Epic, Legendary, with prices, chances and how good their fakes are → [[Game Plan]], section 3
- [x] **One special place at the market stalls** holds a rarer item each day. First come, first served
- [x] **Auction rule fixed:** players put up their own items, nothing is random. Four items run, whoever waited longest goes first. That closes one of the five holes in the rules
- [x] **Numbers checked** with a small calculation: earnings stay the way they were planned
- [x] Colors for the tags → [[Style Guide]], section 3
- [x] **Your idea: a special item from the game** closes every auction. Always Rare or better, and it can be fake. The day stays 6 minutes: auction 2:55, shop time 2:35 → [[Game Plan]], section 6
- [x] **Your idea: Mythic items,** a fifth level that only the special item can bring (15% chance). Three of them at launch, one per family
- [x] **List of all 15 items** with price, look and how each fake gives itself away → [[Item List]]
- [x] **30 more items, now 45 in 10 families.** New: cars (Epic to Mythic), ducks, teddies, cameras, handheld games, watches, crowns. 21 are for launch, 24 for weekly drops
- [x] **All items now based on real collectibles,** with names that wink at the original (your wish). No real logos, brand names or exact copies

Only the plan changed. Map and scripts are the same: the board, clock and stage screen still count 4 items until step 3.

## 2026-12-23, evening: more space everywhere
Your wish: "right now the map feels cramped, expand the space between stores, the streets and all the space." Saved in three places: Roblox (version 10, still private), the place file and GitHub. The two maps were compared at the end: all 19,351 things are the same.

### Wider
- [x] **Between two shops:** 26 studs of free space, was 8
- [x] **Streets:** 26 wide, were 14
- [x] **Whole market:** 224 x 290, was 164 x 214. That is 85% more ground
- [x] **Square, terrace and auction yard** are wider too, the stalls stand further apart
- [x] **Nothing in the way:** no ropes across streets, no benches or tubs before the shop doors
- [x] **Players walk faster** (24, was 20), so the longer ways don't feel slow
- [x] **The camera starts further back** (16 studs, was 12.5), so you see more of the street

### New in the extra space
- [x] **Six gardens** between the shops, each with a small joke: a statue with only two boots, "real" grass on a roll, a stone cake. You can sit on the benches
- [x] **Stand "THROW STUFF!"** (roses, confetti, tomatoes, host the next auction) and the board **"NEXT 4 ITEMS"**. Not for sale yet, but game code can use them now
- [x] **Market map** ("you are here") and a **newspaper** beside the gate
- [x] **Pictures on the ground** fill the wide places: paint splashes, hopscotch, two chalk robots ("FIND 3 MISTAKES")
- [x] Signs on the town houses, more lamps, flags and string lights
- [x] **Bigger signs at the spawn.** On a phone their words are about twice as high as before. The first one now asks the question of the game: "REAL OR FAKE?" with BUY, CHECK, TRICK

### Checked by four fresh eyes
Four reviewers who had not built the map looked at it: one for the space, one as a new player, one for the art, one for the code. They wrote down 39 points, nearly all are fixed. The biggest ones:
- [x] Flags and lights across the streets hung in the camera. Now they mark the garden gates
- [x] The auction yard was packed. One row of 6 benches instead of 12, and only four visitors come to watch
- [x] Names now say what you do there: **Paint shop** (was Style shop), **THROW STUFF!**, **NEXT 4 ITEMS**, and OPENING SOON instead of FOR RENT
- [x] Bare corners got trees and a bench
- [x] Studs on round floors looked pressed in. Now they stick out like all others

### Tests
| Check | Result |
|---|---|
| Ways out of the map, places to get stuck | 0, with small and with big shops |
| Things in the way of walkers, flickering faces | 0 and 0 |
| Shop to the farthest bid stand | 9.3 seconds. The bell rings 15 seconds before |
| Longest walk, corner to corner | 11.5 seconds (was 9.5) |
| Camera from 27,560 positions | 2.4% of the views are covered by something |
| Speed on this PC | a steady 60 pictures a second, day and night |
| Load | at most 293 draw calls and 299,000 triangles. Our limits are 500 and 500,000 |
| Light on weak devices | right at graphics levels 1, 4, 10 and 21 |
| Phone (simulated iPhone 17 Pro) | every sign near you is readable |
| Error messages in play tests | none |
| Real phone, several real players | **not tested** |

## 2026-12-23: idea, plans, style and the whole map
Roblox version 7. The game is private: only you can open it.

### Plans
- [x] **Market research:** 926 games compared, trend video and both websites checked → [[2026-12-23 Market Research - New Game]]
- [x] **Game Plan:** rules, auction, economy, 15 building steps, two tests with real players → [[Game Plan]]
- [x] **Monetization Plan:** 6 launch offers from 29 to 299 Robux. Coins, answers and luck are never sold → [[Monetization Plan]]
- [x] **Both plans now agree.** The auction got new rules: two tool tests, a busted fake goes back to its owner, two limits on bids
- [x] **Five holes in the auction rules** found and written down with ideas (Game Plan, section 6)

### Look
- [x] **Studied the best studded maps:** six games in detail, 24 reference pictures, sizes measured → [[2026-12-23 Studded Maps Research]]
- [x] **Style Guide** for map, models and UI: ten rules, colors, letters, buttons
- [x] **Our own art:** 9 stud textures (16 materials in Studio), a day and a night sky, a floor arrow
- [x] Nothing taken from Yoink or from other games. Yoink was not touched

### The map
- [x] **8 player shops:** own color, giant item and prop, 4 roof shapes. Each one exists as a small level 1 stall and a level 2 shop, and it builds itself brick by brick
- [x] **Market square:** 6 stalls to pick stock from, a fake golden robot as fountain, a giant magnifier
- [x] **Auction:** stage with show table, two screens, REAL and FAKE stamps, 8 bid stands, benches, bell tower with a clock that works
- [x] **Arrival terrace:** first view over everything, how-to-play board, signpost, 4 leaderboards, a gate with 5 hidden mistakes. At the foot of the stairs: a giant Guidebook and a Wanted board
- [x] **More places:** style shop, Fake of the Day tent, weekly drop truck, photo spot, "NOT A" Fake Factory, waterfall, a cave for later events
- [x] **Around it:** town houses, cliffs and hills, so you never see an edge
- [x] **22 kinds of goods,** all invented, on shelves and stalls

### Life
- [x] **Three looks:** sunny day, golden light at the bell, night with lamps for the auction
- [x] **8 shopkeepers** that look at you, wave and talk. **8 visitors** that stroll around and run to the auction. 6 cardboard guests as a fake audience
- [x] **Bell:** the rooster crows and arrows on the floor lead to the stage
- [x] **Night:** a cheap fake moon comes down on ropes, price tag $5
- [x] Balloons, pigeons, a cat, a waterfall, robots on a belt, light bulbs around the sign

### For later building
- [x] **The whole map is made by 26 scripts.** One piece can be changed and rebuilt in seconds
- [x] **241 invisible markers** show the game code where things belong: shelves, bid stands, counters, cameras
- [x] **Automatic checks** for gaps, traps, flicker, blocked ways, camera views and walking times

### Tests
| Check | Result |
|---|---|
| Ways out of the map, places to get stuck | 0, with small and with big shops |
| Flickering faces | 285 found and repaired, 0 left |
| Longest walk | 9.5 seconds (goal: under 10) |
| Speed on this PC | 60 pictures a second, day and night |
| Load | about half of our own limit for draw calls, 63% for triangles |
| Light on weak devices | right at graphics levels 1, 4, 8, 10 and 21 |
| Phone (simulated iPhone 17 Pro) | every sign readable |
| Error messages in play tests | none |
| Four critics who looked for mistakes | 7.5 to 8 out of 10. Their confirmed points are fixed since then |
| Real phone, several real players | **not tested** |

### Mistakes found on the way and fixed
- You could climb on the shop roofs, fall behind the shops and be locked in there. Now closed.
- Pigeons, balloons and robots stood still, because their parts arrive late on the player's device.
- The clock did not explain itself. Now: red hand on gold = bell, purple = auction.
- Shelves and signs stood in the camera in some places. Moved, and the camera comes closer inside shops.
- White parts on the stage burned out on weak devices. The lamps are softer now and only lamps glow.
- When a player hosts the auction, the rooster was gone but still in the way. Now his spot is really free.
- Several parts of the game were in no building step: a shop for every player, buying and selling, computer bidders, two tools, the leaderboards, the Roblox page. They are in the list below now.

### Saved
| Where | What |
|---|---|
| **GitHub** (public since you changed it in the evening) | This whole folder: plans, scripts, art, pictures, the place file → the repo `rof` |
| **Roblox** (private game "Real or Fake") | The map |
| **This PC** | `Real or Fake/Studio/Real or Fake.rbxl`, the same map |

- Compared at the end: all 34 scripts and all 10,826 parts are identical in the file and in the Roblox version.
- "Data Sharing" (Roblox may train AI with your place) was on by default. It is **off** now. You can switch it on again in the Creator Hub.

---

# Left to do
Rewritten 2026-12-26, up to date since 2026-12-29. "Step" is the number in the [[Game Plan]], section 12.

## Only you can do these
**For the first test, in this order.** Every step with its buttons: [[Test Day]]
- [x] **Is the auction allowed?** Yes, Roblox told you so (2026-12-28). Save the answer in this folder, and look what it says about the *gambling* question of the questionnaire → [[Roblox Page]]
- [x] **Tests in Studio are saved.** The switch *Enable Studio Access to API Services* is on since 2026-12-30, you allowed it. Tried with Roblox's real store: play, stop, play again, and coins, shop level and lesson were still there. NEW GAME in the settings begins from the start. **Always open the game from Roblox** (Studio, File, Open from Roblox): the file on this PC never saves
- [x] **Ask 7 people aged 16+ if they want to test,** so that 5 come. Done: on 2027-01-02 you said that all tests are finished except the one on phones. This is the most important step of all. At least 4 of them should be online at the same time for Test 2. They need the Roblox app and a finished age check
- [x] **Three settings:** server size 8, avatars on R15 only, the new chat. Done 2026-12-28
- [ ] **Look at the game on your phone again,** version @VERSION@ of 2027-01-02 is published, with the repaired words, only for you. Look at the words first: do they still flicker when you turn the camera? To play: open the link of the game on the phone, signed in with your own account. What to look for: [[Test Day]], *Your own test*
- [ ] **Listen to the game for 15 minutes,** with and without headphones. I can measure loudness, but only you can hear if it sounds good
- [x] **Let the testers in** and do both tests. Done, and the result was: the auction is too slow. Repaired on 2027-01-02

**Before the launch.** The whole list, with days and buttons: [[Launch Plan]]
- [x] **The name: Real or Fake? Auction Night.** Your decision of 2026-12-30, it is on the page
- [x] **The icon and the six pictures** are on the page. Done 2026-12-30
- [ ] **Upload the film,** on the launch day: Roblox takes it only once the game is public → [[Roblox Page]]
- [x] **The GitHub page stays public.** Your decision of 2026-12-30. Everybody can read the plans and scripts there, also how the fakes are made
- [x] **The 11 passes and 10 products** of the Robux shop exist at Roblox. Done 2026-12-30, after you had allowed it in Studio
- [x] **Both updates are in the private Roblox version.** Done 2026-12-30
- [x] **Published, still only for you.** Done 2026-12-30, version 79
- [x] **Their 21 pictures** are at Roblox. Done 2026-12-30
- [x] **The five badges** exist and are in the game. Done 2026-12-30
- [ ] **Two switches in the Creator Hub,** on the launch day. *Analytics:* press Activate Analytics ([[Numbers to Watch]]). It needs a confirmed email and 2-step login. *Leaderboard:* create one with the store `Eyes_v1`. Then Roblox's own list of players shows everybody who of their friends has the best eyes, and we don't have to build anything
- [ ] **Dates for the first weekly drops,** when you know the launch day

## What the game can do
| Part | Step | State |
|---|---|---|
| Items and fakes, haggling, customers, shelves, stalls | 1, 4, 4b | works, tested, played |
| Saving, coins, no lost or copied items | 11 | works, tested. Since 2026-12-30 also tried with Roblox's real store, in Studio. On a phone: [[Test Day]], step 3 |
| Auction with computer bidders and players | 3 | works, tested. Played alone against computer bidders, and on one server with three players that I steered. With real people in Test 2 |
| Eye Rank, Fake of the Day, leaderboards | 10 | works, tested, played |
| First visit: lesson, two arranged customers, seven tips | 9 | new since 2026-12-26: works, tested, played |
| Reasons to come back: welcome window, stamp card, real numbers | 10 | new since 2026-12-26: works, tested, played |
| Fake Book with rewards, arrows to collectors and tools, auction sign | 10 | new since 2027-01-02: works, tested, played on a simulated phone |
| Jobs of the day and the week, special guest | 10 | new since 2026-12-30: works, tested, played |
| Goals for months: 183 medals, golden families, Grand Reopening with five crowns, ten Eye Ranks | 10 | new since 2026-12-30: works, tested, played. How long it lasts is calculated, not measured with people |
| Ten shop levels in four buildings per player | 4b, 10 | works, tested, played |
| All windows | 8 | work, tested, played |
| Robux shop with 21 offers: Builder Coins, 2x Coins, packs, themes, looks | 14 | works, tested. All 11 passes and 10 products exist at Roblox since 2026-12-30. No real purchase was tried yet |
| Weekly drops | 12, 15 | ready, no date yet |
| Sounds | 13 | all measured and mixed, but no human has heard them yet |

## The plan, in this order
**Half done:**
- [x] **New pictures for these notes** and a new film for the page. Done 2026-12-29

**Next: is it fun?** Tutorial, reasons to come back and sound are built. Nothing big is added before both tests with real people → [[Test Day]].
- [ ] 🚦 **Test 1: spotting fakes.** 5 people. First they play the first visit: watch and say nothing. Where do they stop and look around? Do they catch the robot within 60 seconds? Then customers, stalls and the auction until 20 minutes are over. Goal: all together catch clearly more fakes in the last half than in the first, and 4 of 5 want more. If not, change items and tools once and test again. Still not fun? Then stop
- [ ] 🚦 **Test 2: fooling people.** 4 or more people. Goal: they laugh, argue or accuse each other, and most want another round. If not, don't build the plain shop version
- [ ] Prices and fake rates, with the numbers from the tests (step 5)
- [x] Softer wrong colors for the families of the weekly drops. Done 2026-12-29
- [ ] Look and speed on a real, weak phone (step 7). The heaviest part is eight big shops full of goods. Since 2026-12-26 goods far away have less than half the triangles, and goods too small to see are not drawn at all

**Launch to 16+**
- [ ] The 7 points in the [[Monetization Plan]], section 9 (step 14)
- [x] **Item names and shapes stay as they are.** Your decision of 2026-12-28. If a brand ever complains, reserve names are ready
- [x] **Icon and six new pictures** for the page → [[Roblox Page]]. New with the bacon since 2026-12-30. Uploaded and approved, "Caught" is the main picture
- [x] **All switches, the five templates, genre and name.** Done 2026-12-30 → [[Launch Plan]], part 1
- [x] **Roblox's content questionnaire.** Sent 2026-12-30, rating *Minimal* → [[Roblox Page]]
- [ ] **You:** the final yes to go public

## After launch
- [ ] **Look at the numbers** after the first week → [[Numbers to Watch]]. The game counts them already
- [ ] **Before May 2027:** from then on Roblox allows ready-made sentences of players only as its own *Quick Words*. If our 12 count, the host says one instead (ten minutes of work) → [[Monetization Plan]], section 6
- [ ] **Auction evening every Saturday,** then the short videos, one a day → [[Launch Plan]], [[Short Videos]]
- [ ] **Open the game for players under 16.** That is the bigger launch. It needs 100 very active players from 16 on within 60 days, 1,000 Robux once and a check by Roblox → [[Launch Plan]], part 7
- [ ] **You: other languages.** Roblox translates all words for free. Creator Hub → your game → Audience → Localization → Settings: look if "Capture text from experience UI while users play" and "Use Translated Content" are on. Then look in the tab *Languages* if the languages are on. In Yoink all of that was on already. The names on the items stay as they are, because they are clues
- [x] **First update:** Color Wheel, Shop Themes, Collector Bundle, Wanted board. Done 2026-12-29
- [ ] **An update every Saturday,** 16 weeks are planned → [[Update Plan]]. Which one comes first depends on the numbers
- [ ] **Play with friends:** a small button SHOW A FRIEND in the winners' window. Roblox says visits with friends last almost twice as long
- [ ] **One kind of notification,** only for players who say yes: "Your fake fooled somebody!" Roblox allows it from 100 visits on
- [ ] **Month 2:** gifts, private markets
- [ ] **Weekly drops:** 33 items in seven drops are built and waiting → [[Item List]]
- [ ] **Even more collectibles** need a second page for the list of shapes first. The first one is nearly full (197,759 of 200,000 letters)
- [x] **Book of Fakes.** Built on 2027-01-02 as the *Fake Book*
- [ ] **Later:** a museum, restoring items, seasons. They stand in the [[Update Plan]], and all of them wait for the two tests

## The map, later
- [ ] Try SLIM: weak phones then see far buildings in a simple version
- [ ] What is behind the boards in the cave (first event)
- [ ] A Christmas version, if you want one
- [ ] A sound for the waterfall. It is still silent
- [x] The gold and purple parts of the big market clock are right again. Done 2027-01-02, with the new length of the day
