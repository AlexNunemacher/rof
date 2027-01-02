---
tags: [design, plan]
game: "Real or Fake"
date: 2026-12-25
status: map, items and game code are built. Both tests with real people are still open
---
# Real or Fake: Game Plan
Back to [[Inbox]] · Why this game → [[2026-12-23 Market Research - New Game]] · **The built map → [[Map]]** · Look → [[Style Guide]] · Money → [[Monetization Plan]] · **Done and left → [[Change Log - Real or Fake]]**

> **Everything is new.** No models, UI, icons, sounds or scripts from Yoink. New place, new art style. Only the lessons carry over (section 9).

## 1. The game in one minute
**Pitch:** Run a collectibles shop. Inspect every item, catch the fakes, haggle, sell. Got fooled? **Sell the fake to another player at the auction.**

- **Players:** 8 per server, each with a shop around one market square.
- **First audience:** 16+, because Roblox opens every new game to 16+ first. Keep it Minimal or Mild so younger players can join later.
- **Session:** a market "day" lasts about 5 minutes (since 2027-01-02, before that a bit more than 6). Two or three days is a good session.

### Why the auction is in the plan
About ten Roblox pawn-shop games already do "inspect, spot fakes, haggle". Nearly all have 0-100 players (Own a Pawn Shop 77, Pawn Shop Empire 105, six others at 0). The shop alone is not enough.

| Bigger games have | Failed pawn shops | Our answer |
|---|---|---|
| Players go and **pick** their stock (Flip for Profit, Storage Hunters) | Wait at a counter | Market stalls **and** walk-in customers |
| Players **affect each other** (Thrift Off! ratings) | Mostly solo | The auction |
| Something to **keep** (closets, albums) | Stock turns into cash | Collection, famous fakes, later Fake Files |
| Skill stays valuable | Some sell an X-ray pass | We never sell answers |

I found no Roblox auction with hidden fakes. Storage Hunters has "Replica" items, but they come from luck, not from spotting them.

---

## 2. One market day (about 6:15)
```mermaid
flowchart LR
A[Shop time 2:30] --> B[Bell 0:15] --> C[Auction about 3:15] --> D[Results 0:15] --> A
```
1. **Shop time (2:30).** Serve customers, or walk to the market stalls and choose items yourself. One place there holds a rarer item each day. Put good items on your shelves.
2. **Bell (0:15).** Last chance to send one of your own items to the auction (it works the whole shop time too). Then go to the stage.
3. **Auction (about 3:15).** 5 lots, 39 seconds each: 4 from players, then the special item from the game. Late bids make it a little longer. It is shorter when everybody at the stage wants to go on, and when nobody comes it is over after 30 seconds. Skipping it is fine, your shop stays open, but customers come five times slower.
4. **Results (0:15).** Best Eyes, Best Bluff, Best Bargain.

---

## 3. Inspecting (the heart of the game)
**Controls:** the item floats in front of you, the Guidebook lies beside it. Drag to turn it, or tap a line of the Guidebook and it turns to that place. Two fingers or the mouse wheel bring it closer. Tap a tool to use it. Not like in the book? Press **WRONG!** on that line, then stamp it **FAKE!** Nothing wrong? Buy it. (At the auction and in the Fake of the Day you call **REAL** or **FAKE**.) Aim for 10-20 seconds per item.

### What can be wrong
| # | Check | Tool | Example of a fake |
|---|---|---|---|
| 1 | Shape or count | eyes | 5 rivets instead of 6 |
| 2 | Color | eyes | wrong eye color |
| 3 | Logo or spelling | eyes, close up | one letter wrong |
| 4 | Stitching or print | eyes, close up | crooked seam, blurry dots |
| 5 | Weight | scale | 80 g instead of 120 g |
| 6 | Hidden mark | UV lamp | no glowing star |
| 7 | Serial number | serial book | number was never made |

The **Guidebook** shows what a real one looks like and its **normal price** (the bid limit uses that number). You start with the Guidebook and your eyes, and buy the three tools at the TOOLS stall:

| Tool | Price | What it finds |
|---|---|---|
| Scale | $150 | a wrong weight |
| Serial book | $400 | numbers that were never made |
| UV lamp | $1,200 | the hidden mark. The only way to spot a Factory Error |

**A false accusation is punished.** Pointing at something that is fine costs a heart, 2 reputation and an apology of 15% of the normal price ($30, $120, $450, $1,800), and the item gets 15% more expensive. Nobody pays more than they have. At a market stall the price is fixed, the rest is the same. Calling a real item FAKE at the auction costs 5 Eye Points and 2 reputation, but no coins (that would be a bet) and never a rank. The lesson, the two arranged customers and the Fake of the Day stay free. A keeper has two of them for you every day.

### Four kinds of fake
- **Lazy:** 3-4 mistakes, easy to see
- **Decent:** 2 mistakes
- **Good:** 1 mistake
- **Perfect:** only a tool can find it

**Fakes are hard to see since 2026-12-28.** Most have one small mistake: one letter of the name is wrong, or a color is only a shade away (red-orange instead of orange). Lazy fakes are rare now, they are for the first days.

**Hidden mistakes are rare on purpose.** Weight, mark and number are each wrong in only 20 to 34% of the fakes (only the UV mark is wrong more often, because of the fair rule below). In the first version it was much more, and one tap on the lamp found 87% of all fakes. Then nobody has to look at the items any more.

### Rare items
Every item has one of five levels. **The tag shows what the item claims to be, not if it is real.** A fake golden robot says Legendary too. That is the bait.

| Level | Tag | Normal price | Fakes | How good the fakes are | Level 1 | Level 3 | Level 5 | Level 7 | Level 10 |
|---|---|---|---|---|---|---|---|---|---|
| Common | gray | 200 | 35% | mostly Good and Decent | 80% | 60% | 45% | 32% | 20% |
| Rare | blue | 800 | 35% | mostly Good | 18% | 30% | 36% | 37% | 34% |
| Epic | purple | 3,000 | 40% | mostly Good, 1 of 4 Perfect | 2% | 9% | 16% | 24% | 32% |
| Legendary | gold | 12,000 | 50% | Good and Perfect | never | 1% | 3% | 7% | 14% |
| **Mythic** | pink | 40,000 | 50% | Good and Perfect | never | never | never | never | never |

The last columns show how often a customer brings one to a shop of that level.

- **Where they come from:** customers (a better shop gets rarer items), and **one special place at the market stalls each day**, in another place every day. First come, first served: do you check it slowly or grab it fast?
- **What you do with one:** sell it for a lot, send it to the auction, or keep it on a show stand, where everybody sees it (from the Corner Shop on).
- **Mythic items come only from the special item at the auction** (section 6). No customer and no stall ever has one. After that, the only way to get one is from the player who owns it.
- **94 items in 20 families** are built as models, 12 of them Mythic → [[Item List]]. **61 are switched on for launch, in 13 families:** robots, cards, sneakers, cars, ducks, handheld games, phones, figures, music, treasures, consoles, space and fossils, with 6 Mythics. The other 33 come as seven weekly drops, one date per family (`Config.DROPS`): teddies, cameras, watches, crowns, instruments, coins, trains.
- **New families reach your counter with your shop level,** so nobody has to learn 61 things at once: Corner Shop phones and figures, Big Corner Shop music and treasures, Boutique consoles and space, Grand Boutique fossils (`news` in `Config.SHOP`). The window BIGGER SHOP says it before you build. Stalls, auction and Fake of the Day have everything from the start. The golden Boltbot from the fountain is the Legendary robot.
- **Factory Errors happen only on Common and Rare items.** At 20x, a Common one is worth more than an Epic, and a Rare one more than a Legendary. So cheap items stay exciting. About 1 in 80 customers brings one, but only when you own the UV lamp. Saying "Factory Error!" about something else costs 10% of its price, or everybody would ask about every item.
- **No green level.** Green means REAL in this game.
- **Never for Robux:** no luck, no better customers ([[Monetization Plan]], section 3).
- Prices and chances were tuned with a simulation (section 8). All numbers of the game are in one file: `Studio/Game/Shared/Config.luau`.

### Two rules that make it deep
- **Worn is not fake.** Dirt and scratches only lower the price. They say nothing about real or fake: a fake can be worn too.
- **Factory Errors.** Looks wrong, but the hidden mark is right? It is a real misprint worth **20x** (only on Common and Rare items). So never call a fake too early.

**Fair rule:** every fake a customer brings can be caught with tools you already own. And a Common or Rare fake with only one visible mistake always has a wrong UV mark. So one mistake and the right mark means: Factory Error. One exception: a fake that a customer brought before you had the UV lamp can have the right mark, also when it comes to the auction later.

### Example item: Boltbot (wind-up robot)
All 94 items with their mistakes → [[Item List]]
| | Real | Possible fakes |
|---|---|---|
| Rivets | 6 | 5 |
| Left eye | red | orange |
| Label | BOLTBOT | BOLTB0T |
| Weight | 120 g | 80 g |
| UV mark | star on left foot | none, or right foot |
| Serial | starts with B | starts with 8 |

Mixing these parts makes many different fakes from one model. This is how we avoid the "same every day" complaint players have about Probably Stolen.

---

## 4. Haggling (what you find is your weapon)
1. The seller names a price. They have **3 patience hearts** and a secret lowest price.
2. You make an offer, or **point at a flaw** you found.
   - Real flaw: the price drops.
   - Nothing there: a false accusation. They lose a heart, the price goes up 15%, and you pay an apology and lose reputation.
3. Prove it is fake and the seller panics. Send them away for reputation and a reward (half of the normal price of a real one), or buy the fake for almost nothing.
4. No hearts left: they walk out.
5. You said no? Then you learn if it was real. You bought it? Nobody tells you. A stall keeper never tells you, because the item is still for sale.

**Why buy a fake on purpose?** For the auction, or for a show stand in your shop.

## 5. Selling
- **Shelves:** three prices to tap: FAST (90%), NORMAL and SLOW (125%), or your own price with - and +. Too high and it sits there. The more you have for sale, the more shoppers come.
- **Wanted board** at the gate (since 2026-12-29): collectors look for four things, the same ones for everybody in the world. Three are new every day and bring 1.5 to 1.75 times the normal price, the MOST WANTED one hangs there from Monday to Sunday and brings twice as much. Your customers bring wanted things a little more often. **It only pays for real ones:** hand in a fake, and you get it back and lose reputation. So here you call REAL with your own money, too.
- **Sold a fake by mistake?** The buyer comes back angry: refund, and you lose reputation.

---

## 6. The auction (what makes us different)
**Who picks the items? The players.** From the morning until the bell stops ringing everybody may send in one of their own items, real or fake. Four player items run per auction. An item only comes up when its owner is at the stage. If more are sent in, whoever was left out most often goes first, then chance decides, and the others get their item back. If fewer are sent in, the game fills the empty places with its own items (Common or Rare, real or fake). The board NEXT 5 ITEMS beside the stage shows who has sent something in, but never what it is.

**The special item (always last).** The game puts up a fifth item itself, and it is always Rare or better:

| Level | Chance |
|---|---|
| Rare | 30% |
| Epic | 40% |
| Legendary | 15% |
| **Mythic** (only here) | 15% |

A server sees a Mythic about every 40 minutes, and half of them are fake. All Mythics have the same chance.

- **It can be fake,** as often as other items of its level (section 3). If it were always real, there would be nothing to call.
- Its level is on the board beside the stage from the start of the day, so you can save coins for it. The limit of half your coins counts for all five lots together.
- The winner pays the game, so those coins leave the game. That helps against rising prices.
- Fooled? You own the fake and can pass it on, on your next visit. Busted? It is gone, because it has no owner.
- Never a Factory Error. Robux can never change what comes up.
- The chances stand in `Config.AUCTION.special`. The same item does not come again for three days.

Each lot, 39 seconds:
1. **Inspect (16s).** Everyone sees the item in plain white light. Each player gets **two tool tests** (three with popcorn, 60 coins at the SNACKS stall), with any tool, even one they do not own yet. Only they see the result. In the small auction of the lesson and in your first real one the tools are not there yet, so there is less to learn at once.
2. The seller picks a ready-made sentence, for example "It came here on a pirate ship", "A wizard used to own this one" or "Check every line in your book". Three are there at once, the button OTHERS shows more. No typing, so it works for players without chat. There are exactly 12, because [Roblox allows no more](https://create.roblox.com/docs/chat/preset-system-guidelines).
3. Everyone secretly calls **REAL** or **FAKE**. Right calls earn Eye Points, even if you don't bid. Right calls in a row also bring coins: 10, 20, 40, 80, 150.
4. **Bid (12s).** Who bids says REAL. A bid in the last 3 seconds adds 3 seconds, at most 6 for one item.
5. **Reveal (11s).** Drum roll, after 3 seconds the stamp, crowd reaction, then a paper that says what it means for you. The rest is time to read it.

| Result | What happens |
|---|---|
| Real | Buyer keeps it, seller is paid |
| Fake, most people caught it | **Busted!** Did a player bid for it? Then he has bought it anyway: he pays, the seller gets the coins, and the fake goes into his back room and his Fake Book (since 2027-01-02). A computer bidder takes his bid back: no sale, and the fake goes back to its owner as a trophy that can never be auctioned or sold again |
| Fake, the buyer fell for it | Seller is paid. The buyer owns the fake and can try to pass it on, on the next visit: on this server everybody has seen it |

**Whose calls count?** For the item of a player only the calls of real players. The computer bidders decide when it is a tie. Still a tie? Then it has fooled them. For an item of the game all calls count.

**Famous fakes:** every fake remembers how many it fooled, players and computer bidders together. On a show stand in your shop a sign over it tells everybody, for example FOOLED 12 BIDDERS!

**Keeping it friendly:**
- **A bid stops at twice the normal price** in the Guidebook. Factory Errors have the same limit, because a higher one would give the answer away.
- In one auction you can spend at most **half the coins you have when the show begins** (or when you join later).
- **What you win is yours,** also a fake. No coins back any more (until 2027-01-02 the first 3 bad buys were refunded, and nobody understood why nothing happened). A new fake pays a bit in the Fake Book instead.
- Items on your show stands are never for sale.
- Computer bidders fill up to 5 people, and at least 2 are always there. So quiet servers still work, and friends cannot agree on a cheap price.

**Why these rules:** they keep the auction a game of skill and make cheating harder → [[Monetization Plan]], section 6.

### The holes, and how they are closed (2026-12-25)
| Hole | Answer |
|---|---|
| **Real items were not worth sending.** Buyers bid less when a lot may be fake, so every lot would be a fake | The game doubles the winning bid for a real one, up to 1.3 times its worth. Once per item, and only for items from a customer or a stall |
| **Your own lot broke your row of right calls** | It counts as a right call, so sending something in never costs you |
| **Ties.** Two people bid the limit | The first one wins |
| **Everybody sees the stamp** | The same item does not run again on the server where it ran last. The game says: "Everybody here has seen it. Try it on your next visit!" |
| **Somebody leaves in the middle** | When the seller or the highest bidder leaves the server, the lot ends and nobody pays. The seller gets the item back, and nobody gets it for a smaller bid |

---

## 7. Growing and coming back
| Goal | What it is |
|---|---|
| **Eye Rank** | Rookie → Spotter → Appraiser → Expert → Master → Detective → Professor → Mastermind → Grand Master → Golden Eye. Comes nearly only from being right: fakes you catch, right calls, Factory Errors. Every new rank brings coins (200, 800, 3,000, 10,000, later up to 100,000) and a free color for the frame of your stamp (teal, blue, purple, pink) |
| **Shop level** | 10 levels in four buildings: Stall → Corner Shop (1,200 coins) → Boutique (5,000) → Gallery (17,000) → Legend Gallery (90,000), all of them in the table of section 8. 4 to 16 places on the shelves, 0 to 4 show stands, a bigger back room, more buyers, rarer items. **Precious things stand longer** on the shelf (from the Corner Shop on): not everybody can pay for them, and the auction is the fast way. So a big shop fills up |
| **Collection** | A family is complete when you have found a real one of every item in it: sold (in your shop or at the auction) or won at the auction. Mythics are extra. Bonus: shoppers accept 5% higher prices for this family |
| **Fake Files** (later) | A second book, one page for every kind of fake you have caught |
| **Fake of the Day** | One item, the same for every player in the world, one guess. 150 coins when you are right, 40 when you are wrong. The sign shows real numbers of all servers together: "62% of 240 players were fooled". As long as only a few have guessed it says "3 of 5" |
| **Stamp card** | Every guess of the Fake of the Day, right or wrong, is one stamp. A card has 7 places. When it is full you get a golden eye on your shop sign, and $1,000. **A missed day costs nothing,** the card simply waits |
| **Weekly drop** | A new family of items on its date |
| **Jobs** (since 2026-12-30) | Three small ones every day and a big one every week. All three done is one *job day*. Job days only grow, and bring coins and three paints that nobody can buy |
| **Special guest** (since 2026-12-30) | Once a day somebody brings something better than usual at a fair price |
| **Medals** (since 2026-12-30) | Three for every collectible: found, seen through a fake, sold often enough. From shop level 6 on every bigger shop needs some. A family with all medals sells for 10% more |
| **Fake Book** (since 2027-01-02) | The other half of the Guidebook: a page for the fake of every collectible. Keep one at the counter, win one at the auction or find one in your back room, and its page fills up with the mistakes you have seen. Every new page pays $50 (Common) to $10,000 (Mythic), a whole family $1,500. Prizes at 5, 12, 22, 35, 48 and 58 fakes, two of them are paints nobody can buy: Magic Trick and Fake Factory |
| **Grand Reopening** (since 2026-12-30) | After the biggest shop: start again with the Stall and get a crown on your sign. Your things, tools, medals, rank and paints stay. Five crowns |

When you have all tools and the biggest shop, the next goals on the screen are: the crowns, the next Eye Rank, find all collectibles, all medals. A weekly drop brings the last two back. How long all that takes, and what comes next: [[Update Plan]].

**Small rules that came while building:**
- **Snacks** last two market days, this one and the next. Lemonade (40 coins): every customer has one more heart, and a false accusation costs only half. Popcorn (60): one more test for every auction item, and 20% more for the real things you sell there. Ice Cream (25): you run faster, and people buy from your shelves 50% faster.
- **Reputation** (the five stars): with more stars customers and shoppers come faster, and customers bring rare items more often.
- **A higher Eye Rank** also brings better fakes to your counter, so it stays a challenge.
- **While you are offline** one shopper every 10 minutes looks at your shelves, at most 30. When you come back, a window shows what was sold and how much it brought. Nobody gets angry while you are away, so staying away never costs you a star.
- **Out of coins?** With less than 170 coins and nothing to sell you get 200 from the market, once per market day.
- **The first 3 fakes** that angry buyers bring back are paid by the market, up to 600 coins each.
- **Nobody bids:** the item goes back to its owner. A fake becomes a trophy, because everybody has seen the stamp.
- **A computer bidder buys your fake:** you get the coins and keep the fake as a trophy.

## 8. Money
**Full plan** (prices, rules, income, the question for Roblox) → [[Monetization Plan]]

- **One currency: coins.** Earned only, **never sold**. Used for buying items and bidding. Since 2026-12-28 Robux also buy **Builder Coins**: they pay for shop levels, tools and paint, for nothing else.
- **Why:** a stranger's fake would cost a player real money, and bought coins would win auctions. Every mystery item would also become a [paid random item](https://create.roblox.com/docs/production/monetization/paid-random-items), with odds rules and limits by country.
- **Cost of this choice:** at least 13 of the 14 games I checked sell their in-game money. My guess is that skipping it halves what the shop could earn. Plan on about 0.3 Robux per visit, roughly $1,140 per million visits.

| For sale at launch | Robux |
|---|---|
| Builder Coins (4 packs), Starter Pack | 49 to 999, 99 |
| Shop Boss Pack, Collector Bundle | 349, 599 |
| Color Wheel, Candy Theme, Space Theme | 149, 249, 349 |
| 2x Coins, Big Back Room, Speed Shoes | 249, 99, 149 |
| Rainbow Trail | 79 |
| Market Party (balloons and fireworks for everybody) | 49 |
| Grand Opening Kit | 49 |
| Host a Show | 59 |
| Reveal Effects (3) | 49, 79, 99 |
| Gold Card (VIP) | 299 |

**For coins:** 12 finished paints for your shop in the Paint Shop, $0 to $10,000. The first one is a gift.

**Never sold:** jobs, medals, crowns, a better guest, coins, 2x coins, answers, X-ray, luck, faster customers, stall restocks, extra shelves, a shop helper.

**The auction is allowed:** Roblox told the owner so (2026-12-28) → [[Monetization Plan]], section 6.

### Numbers on paper (V = what a real item is worth)
- 35% of customer items are fake on average (by level: section 3, Rare items). A fake is worth 5% of V.
- Sellers ask about 75% of V. Good haggling gets about 60%.

| Player | Average profit per customer |
|---|---|
| Buys everything, no haggling | loses 8% of V |
| Buys everything, haggles | gains 7% of V |
| Spots every fake, haggles | gains **26% of V** |

So on paper a sharp player earns about 4 times more per customer than a guesser. The real numbers are in `Config.luau`. They were tuned with a simulation of whole days on a full server (`Studio/Game/Tests/World_Test.luau`). After six market days there (a bit less than 40 minutes of play, measured on 2026-12-25) a guesser owned coins and goods for about 1,300, players who look closely for about 2,100.

**How fast the bigger shops come,** for somebody who plays 20 minutes a day. Here a day is a real day (calculated 2026-12-28 with the penalties and the 10 levels, `Studio/Game/Tests/Economy_Test.luau`):

| Level | Shop | Costs | Looks closely | Is careless |
|---|---|---|---|---|
| 2 | Corner Shop | 1,200 | day 1 | day 1 |
| 3 | Big Corner Shop | 2,500 | day 2 | day 2 |
| 4 | Boutique | 6,000 | day 2 | day 4 |
| 5 | Grand Boutique | 10,000 | day 3 | day 5 |
| 6 | Gallery | 22,000 and 30 medals | day 5 | day 8 |
| 7 | Grand Gallery | 40,000 and 45 medals | day 7 | day 12 |
| 8 | Star Gallery | 75,000 and 55 medals | day 12 | day 19 |
| 9 | Royal Gallery | 125,000 and 65 medals | day 17 | day 28 |
| 10 | Legend Gallery | 200,000 and 75 medals | day 24 | day 40 |

Before, there were three steps: day 4, 9 and 22. Now the biggest building stands on day 5, there is something new to build every few days, and after it four more levels wait for the best players. All prices are in `Config.SHOP`, one line per level.

**Since 2026-12-30** jobs, prizes and the special guest bring more coins, so the biggest shop stands earlier: about day 18 for somebody who looks closely, day 30 for a careless player. After it come the crowns, the first one a week later. The medals never stop somebody who plays, they are there long before the coins. They only stop somebody who buys the way up with Robux. The whole year: [[Update Plan]], part 2.

---

## 9. Lessons from Yoink
- The first win must be **guaranteed**. The first Koi could be lost.
- Hints must match the real control ("HOLD" was shown for a tap).
- Nothing should repeat a long scene. Every reveal can be skipped. At the auction it takes 11 seconds, because a slow reader needs time for the result. It ends sooner when everybody at the stage presses NEXT.
- No Robux popup in the first session.
- Always leave the player something to do right after the tutorial.
- Send only what changed to the player, never the whole save.
- The server decides everything. Never trust the player's position or timing.

## 10. How it works inside Roblox
- **The server makes each item** and keeps the answer. The player's device gets only what is visible. Weight, UV and serial results are sent only when that tool is used.
- **Cheaters** can still compare the visible parts with the Guidebook. The bid limit keeps the damage small. A small check looks for players who are never wrong (40 calls on one visit, at most one of them wrong). It only sends a number to the statistics (Creator Hub, event `NeverWrong`) and punishes nobody.
- **Every item has its own ID.** It remembers where it came from, what you paid, what you tested and how many people it fooled. Earlier owners are not kept.
- **Auction safety:** an item that is sent in is locked, and it stays in the seller's save until it is paid. If the server crashes, it is in the back room again on the next visit (or the coins are there, if the sale was already written down). No copies, no losses.
- **Roblox systems in use:** Input Action System for keys and controller, PreferredInput for button hints, the new Audio API, player IDs in save keys, PolicyService (who may trade), AnalyticsService (the first visit step by step, coins, calls, offers).
- **Not in use yet:** ConfigService, which changes numbers live. For now a number is changed in `Config.luau` and the game is published again.
- **Avatars:** set to **R15 only**. Roblox pays the higher rate for US players aged 18+ only then.
- Read the current Roblox guides before building each step. They change often.

## 11. Look and sound (all new)
**Changed 2026-12-23:** everything is made of **studded blocks**: map, models and UI. Rules → [[Style Guide]].
- **Setting:** a sunny studded market town. The light turns golden at the bell, and the auction happens at night.
- **Items:** half-realistic models with real curves, covered with the same clean studs as the market. Each one is built from photos of a real collectible, and something on it always moves a little. Slightly oversized, so small mistakes can be seen on a phone.
- **UI:** chunky studded buttons and panels, plus price tags, ink stamps and receipts.
- **Signature moment:** the big **REAL / FAKE** stamp slam.
- **Brands:** every item is based on a real collectible. You recognize the shape, but name, signs and details are our own. No real brand names, logos or characters ([[Item List]], section 4). **Before the game goes public:** have the names checked, and the shapes of the cars, shoes and watches, because some makers also protect the shape.

---

## 12. Order of design
**Riskiest first** was the plan. The map came early, because you asked for it (2026-12-23, [[Map]]). By 2026-12-25 the game code of all steps up to 14 is built too. **Still open: both tests with real people (🚦).** They decide if the game is fun.

| # | Design this | Size | Done when |
|---|---|---|---|
| 1 | **Item rules:** 3 test items (robot, card, sneaker) with every real and fake part written down | S | You can play it on paper |
| 2 | **Inspection prototype:** one table, gray models, scale, stamps | M | Works on phone and PC |
| 🚦 | **TEST 1: is spotting fun?** 5 people aged 16+, 20 minutes each. How it goes: [[Test Day]] | | All together catch clearly more fakes in their last ten minutes than in the first ones, and 4 of 5 want more |
| 3 | **Auction:** calls, bids, reveal, 5 items per evening. The holes in section 6 are closed. | M | 4 people can play 10 lots |
| 🚦 | **TEST 2: is fooling people fun?** 4 or more real people. How it goes: [[Test Day]] | | People laugh, argue or accuse each other, and most want another round. When everybody looks well, only 1 or 2 of 10 fakes get sold |
| 4 | **Haggling:** hearts, offers, pointing at flaws | M | Finding a flaw clearly beats guessing |
| 4b | **Your shop:** every player gets a shop when joining, with the name on the sign. Pick stock at the market stalls, put it on your shelves, customers buy it | M | One full round works: buy, check, shelve, sell |
| 5 | **Economy:** prices, fake rates, shop costs, run through a simulation | S | Guessers stay poor, sharp players grow, nobody gets stuck |
| 6 | ✅ **Day clock and map:** square, 8 shops, stalls, auction stage → [[Map]] | M | Everybody reaches the auction before it starts: the bell rings 15 seconds before, the longest walk on the whole map takes 11.5. The first goal (any walk under 10 seconds) was dropped for more space |
| 7 | **Art test:** one finished item, one finished shop corner | M | You like the look on a phone |
| 8 | **UI:** inspect, haggle, auction, Guidebook, shop, collection | L | Every screen works at phone size |
| 9 | **First 3 minutes,** with **computer bidders** for the practice auction and for empty servers | M | A new player catches a fake within 60 seconds, unaided |
| 10 | **Progress:** Eye Rank, shop levels, collection, Fake of the Day, real names on the 4 leaderboards (Fake Files later) | M | There is always a next goal on screen |
| 11 | **Saving and safety:** item IDs, auction transfers, cheat checks | L | Leaving or crashing mid-auction never copies or loses an item |
| 12 | **Items for launch:** 61 items in 13 families, 6 Mythics among them → [[Item List]]. 33 more are ready as seven weekly drops. ✅ **The models of all 94 are finished** (47 on 2026-12-24, 47 modeled in Blender on 2026-12-29), each with a real and a fake version. Price, texts and serial numbers are in the game too, and so are the UV lamp and the serial book | L | Every item has at least 5 kinds of fake |
| 13 | **Sound and effects:** stamp, drum roll, crowd | S | The reveal feels great with your eyes closed |
| 14 | **Robux shop** | S | Nothing sold gives answers or luck, and the list in the [[Monetization Plan]], section 9, is ticked off |
| 15 | **Playtest, then launch to 16+.** Day by day: [[Launch Plan]]. Also icon, pictures and text for the page at Roblox ([[Roblox Page]]) and [[Short Videos]]. The game already counts what we need for the [[Monetization Plan]], section 8 | M | No blocker bugs, first weekly drop is ready |

**If Test 1 fails:** change the items and tools once, test again, then stop.
**If Test 2 fails:** don't build the plain shop version. That is the one that keeps failing.

### The first visit (step 9, rebuilt 2026-12-26)
The first version had five lessons and took more than five minutes. An average visit to a big Roblox game lasts about 7 to 10 minutes. So now there are three, and everything else is explained at the moment you need it. Where these numbers come from: [[2026-12-26 First Visit and Coming Back Research]].

**The lesson, about 3 minutes.** One sentence, one hand that points, never two things at once. Every sentence has at most 8 words.
1. **A robot with three eyes.** The book says two. Press WRONG!, stamp it FAKE!, send him away. Guaranteed win in the first minute.
2. **A real card.** Buy it, pick a price, the camera turns to your shelf, and somebody buys it at once: "You paid $70 and got $100!"
3. **A small auction, only for you,** against three bots. It waits for you. First a real Bleepo, an old handheld game, that all three bots call FAKE: look closely, trust your eyes, buy it cheap. Then your own fake duck: pick a sentence and watch your fake fool all three.
4. **WELL DONE!** $200 as a present, and what happens now, soon and always. Your shop also sells while you are away. Then **YOUR FIRST TOOL!**: the Scale for $150, or NOT NOW (since 2026-12-28).

**Then the real game, with a safety net:**
- **Two arranged customers.** One brings a scratched shoe: find the scratches and the price falls. The other one brings a good fake. Catch it, keep it, and send it to the auction with one tap.
- **The market clock waits while only beginners are here:** during the whole lesson, and after it at most 2:30 for these two customers. When you are alone, the bell then comes within 25 seconds. If somebody who knows the game is here too, nothing waits for you, and nothing is taken from you either.
- **Your first own fake in a real auction** gets an easy audience of bots, one single time, when it is a Common or Rare item and no other real player takes part. The game says so honestly.
- **The whole first evening is guided** (since 2027-01-01). After the lesson somebody always says what comes next: the next customer, the fake for the auction, the bell, the way to the stage, every step of the first real auction, the winners, the way home. The last sentence is: "Well done! Now the shop is yours!" Where he can spend coins again and again, no hand pushes him: the hand shows BID only the first time.
- **Seven small tips** come at the moment you need them (your first bell, your first call, your first offer ...), one at a time, and never again once you know it. TIPS AGAIN in the settings brings them back.

Who knows the game already can press SKIP, from step 2 on. Who leaves in the middle goes on where they were. The times are measured with a test that reads as slowly as a 9 year old, not with real players yet.

![[35 The first visit on a phone.jpg]]

## 13. Smallest version worth launching
- 1 square, 8 shops, stalls and the auction
- 61 items in 13 families and 5 levels, Common to Mythic ([[Item List]]). 3 tools, all 7 checks
- Haggling, shelves, 10 shop levels in 4 buildings, Eye Rank, Collection
- Fake of the Day
- Paint Shop with 12 paints, the Wanted board
- Launch shop: Builder Coins, 3 packs, Color Wheel, 2 themes, 2x Coins, Big Back Room, Speed Shoes, Rainbow Trail, Market Party, Grand Opening Kit, Host a Show, 3 Reveal Effects, Gold Card

**Later:** Fake Files, restoring items, seasons, private markets.

## 14. Risks
| Risk | Plan |
|---|---|
| A brand complains about a name that is too close | Reserve names are ready ([[Item Sources]]). Names and labels stay easy to swap |
| Spotting gets boring | Fakes built from parts, Factory Errors, weekly drops |
| Players hate being fooled | Bid limit, every new fake pays in the Fake Book, fakes become trophies |
| Empty servers at launch | Computer bidders |
| Too small to see on a phone | Big items, two fingers bring them closer. The test on a real phone is still open |
| Someone copies it | Launch small and update weekly |
| Pawn Shop Empire takes off first | On 2026-12-23 it was 19 days old and had got most of its players in one day. Check it weekly |
| Roblox says no to the auction | Roblox told the owner it is allowed (2026-12-28). Should that change: a softer version is described in the [[Monetization Plan]], section 6. It is not built yet |
| Rating questions | Bidding uses earned coins only. A 16+ launch asks only one question. The gambling question comes with the full form, before younger players may join |

## 15. Open questions for you
- [x] Is the auction in? **Yes, it stays** (decided 2026-12-23).
- [x] Name: **Real or Fake** stays (decided 2026-12-23). Good to know: a game called "[💎] Real or Fake?" is already on Roblox, with 0 players.
- [ ] Who can be the 5 testers aged 16+?

## Sources
- Probably Stolen: [TheGamer](https://www.thegamer.com/probably-stolen-beginner-tips-tricks-guide/) · [KeenGamer](https://www.keengamer.com/articles/guides/probably-stolen-complete-walkthrough-beginner-tips/) · [Steam: "Everything feels the same"](https://steamcommunity.com/app/4348910/discussions/0/573807265645110588/)
- [Flip for Profit inspecting](https://flipforprofitwiki.space/inspect) · [Storage Hunters guide](https://www.storagehunterswiki.wiki/guides/beginners-guide/) · [Thrift Off! guide](https://thriftoff.wiki/beginner-guide/)
- [Who can play a new game](https://create.roblox.com/docs/production/publishing/kids-and-select) · [Input Action System](https://create.roblox.com/docs/input/input-action-system)
- Player counts: Roblox's public data, 2026-12-23
