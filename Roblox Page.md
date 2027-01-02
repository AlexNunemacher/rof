---
tags: [marketing, launch]
game: "Real or Fake"
date: 2026-12-25
status: name, text, genre, badges, shop pictures, icon and six thumbnails are at Roblox. Since 2027-01-02 five of them (all but "Everybody wants it") take turns in Roblox's own test. The film comes when the game is public
---
# Real or Fake: Roblox Page
Back to [[Game Plan]] · [[Monetization Plan]] · The days around the launch: [[Launch Plan]] · Rules for pictures → [[Marketing - Thumbnail and Icon]]

_Everything a visitor sees before pressing Play. Name, text and genre are on the page since 2026-12-30. The game is still private._

## Name
**Real or Fake? Auction Night**

Decided by you, on the page since 2026-12-30. The second half was needed: Two public games already use the first half (looked up on 2026-12-26):
- *[💎] Real or Fake?*, since 2026-11-10: a pawn shop where you inspect things and call them real or fake. 23,000 visits, nobody playing any more
- *Real Or Fake?*, since 2026-12-24: also ducks and fakes, 8 players per server, 150 visits

Whoever types only the first half finds them too. Roblox also recommends a game less when name, pictures and files look like those of an older one ([its page](https://create.roblox.com/docs/en-us/discovery)). Ours are all our own, so a name of our own is enough.

## Genre
**Simulation**, subgenre **Tycoon** (a game about running a business). Creator Hub, **Publish Settings**, **Game Details**. Done 2026-12-30, now locked until 2027-01-29.

## Text for the page
```text
Can you spot the fake?

🔍 A customer puts a collectible on your counter. Look closely, check the Guidebook and use your tools. Real? Buy it. Fake? Stamp it!
🏪 Run your own shop in a studded market town. Buy low, sell high, build it bigger.
🤖 Find 61 collectibles: robots, cards, sneakers, cars, phones, consoles, fossils, treasures and more. Can you find all six Mythics?
🔨 Every 5 minutes the bell rings. Everybody meets at the stage, calls REAL or FAKE in secret and bids. Then the big stamp comes down!
🤫 Got a good fake? Send it in and try to fool the whole market.
📅 New every day: three jobs, a special guest and the Fake of the Day. Miss a day? You lose nothing!
👑 Earn 183 medals, reopen your shop and collect crowns for your sign.

Good eyes win here. The coins you bid with are earned, never sold. Robux never tell you what is real.

For parents: this is a guessing game about looking closely. Everybody knows that some things are fake, and nobody can lose anything real.
```
988 of 1,000 characters, as Roblox counts them. If the page says it is too long, take out the line about the crowns first.

## Pictures
New since 2026-12-30, in the style of the big games on Roblox Home (your screenshot): **the bacon as the player**, a white line around the heroes, strong colors, one big word or price, an arrow. All modeled and rendered in Blender with the real collectibles of the game. They lie in `Art/Roblox Page`, 1920 x 1080. **All of them are at Roblox since 2026-12-30 (1 and 6 in their new version since 2026-12-31), checked and approved.** Order on the page: **Caught** (the main picture, your choice), Real or fake, Trick them, Spot it, Everybody wants it, Stamp it. The older ones are in the folder `First pictures` and in the history on GitHub.

| | What it shows | What it says in one second |
|---|---|---|
| **Icon** | the bacon grins and holds the big FAKE stamp towards you | stamp fakes |
| **1. Stamp it** | through your own eyes: magnifying glass left, stamp right, the car Bugnotti Charon (our version of the Bugatti Chiron) for $12,000 in front of you. Your choice of 2026-12-31, before it was the monster Kaijuro | you decide |
| **2. Caught** | CAUGHT! The vase is a fake (its sign says MING DARGON), the seller sweats | catch the one who tricks you |
| **3. Real or fake** | green and red, the same mask twice: $40,000 or $2,000. The bacon screams | the name of the game as a picture |
| **4. Trick them** | auction at night, from behind: only we see the FAKE sticker, the whole crowd bids | trick others yourself |
| **5. Spot it** | the bacon with a huge eye in the magnifying glass, two ducks: which one is the fake? | look closely |
| **6. Everybody wants it** | a small bacon carries a giant dinosaur skull, $40,000. No name on it since 2026-12-31, only the price | get rich |

![[1 Stamp it.jpg|400]] ![[2 Caught.jpg|400]]
![[3 Real or fake.jpg|400]] ![[4 Trick them.jpg|400]]
![[5 Spot it.jpg|400]] ![[6 Everybody wants it.jpg|400]]

**Rules behind them.** From your screenshot, the video you sent, the best games of this kind and Roblox's own pages:
1. **One picture = the verb of the game.** In one second everybody must know what you *do*: stamp, catch, trick, look, get rich
2. **At most one or two words, or one price,** huge, with a thick black edge. Until 2026-12-30 the rule was "no text". The games on your Home page show that it works when it is this big
3. **One big thing, at most three figures in front.** The background is simple and a little blurred
4. **A clear feeling:** grin, shock, greed. Big eyes, readable as small as a stamp
5. **Strong colors, but real ones:** everything comes from the game's own models, nothing looks painted by an AI
6. **Only what the game has.** Every price is the real one of the Guidebook: $40,000 is a Mythic, $12,000 a Legendary, a fake is worth 5% of the real one. No "1 in 849 million", because our game has no such number. No coins that look like casino chips, no red splashes that look like blood
7. **The bacon is allowed here:** hair, jacket and shirt are Roblox's own free things, and a Roblox character on a Roblox page is normal. Outside of Roblox (TikTok, YouTube) better film the game itself. The files of the hair stay out of the public GitHub page
8. **Nothing important at the bottom,** the player count covers it

**How to test them.** No picture can promise clicks, only real players can tell:
- **"Caught" is the main picture** your choice of 2026-12-30. Since 2027-01-02 Roblox tries five on Home and picks the best one for every visitor (*Personalize your thumbnails*): all but *Everybody wants it*, as you wanted. Roblox needs visitors for that, best more than 1,000 a day, and about a week for each test. So the numbers stay empty until the game is public
- Look after **7 days** at *qualified play-through rate* (Creator Hub, **Thumbnails**, the numbers below each picture). With fewer than about 1,000 visitors a day the differences are mostly luck, so don't change anything too early
- Then keep the best one and make two new pictures **of the same idea**. Different ideas first, small changes later
- New ones in 15 minutes: `bash Studio/Tools/thumbs.sh caught draft` for a quick look, `final` for the real size, `words` when only the words change. The scenes are in `Studio/Tools/thumb_scenes.py`, the words in `thumb_text.ps1`. A different collectible is one word: `item="Lucky Kitty"`. It needs a file in `Art/Blender Models`. The first 47 items were drawn in Studio, only the Charon has such a file. For another one: `Studio/Tools/ItemToBlend.luau`, then `item_to_blend.py`, about 2 minutes
- Since October 2026 Roblox no longer recommends games on Home that have no pictures of their own

**How they got onto the page,** for the next time (Creator Hub, looked up on [Roblox's page](https://create.roblox.com/docs/production/publishing/thumbnails) on 2026-12-26). In the left menu of the game: **Configurations**, **Places**, then the place itself.
1. **Icon** → **Change** → choose the icon → **Save Changes**
2. **Thumbnails**, tab **Experience Detail Page** → **Upload thumbnail**, one after the other. A new one lands on top. Pull them into order with the two lines on the right → **Save Changes**. The first one is also the picture on Home
3. Only if you want Roblox to try several on Home: tab **Home Page** → **Upload thumbnails** → choose them → **Start**. In Roblox's own test games won 8.5% on average with it
- Roblox looks at every picture first. That can take a while, so do it before the launch day
- **On the launch day: the film.** It is ready: `Art/Roblox Page/Page video.mp4`, 26 seconds of the real game (stamp, market, a dog figure without its button, your shop, the auction, tomatoes). It has no sound, because I can't record the sound of the game. Same place as the thumbnails, but **Videos** in the left menu. Roblox shows it before all pictures and also on its front page. Two known games in Roblox's own test got 30% and 41% more plays there with one
- Roblox takes it only **once the game is public**, and every try counts as one of the 3 free uploads a month. It keeps all the rules I found: 1920 x 1080 (your first game had a smaller copy refused), only the real game, no voices, no advertising words

## Badges
A badge stands on the player's own Roblox profile, where friends can see it. It costs nothing and gives nothing in the game. These five are a road through the first weeks:

| Badge | Text | When, about |
|---|---|---|
| **My Own Shop** | Open your own shop. | minute 5 |
| **Sharp Eyes** | Catch 10 fakes. | first day |
| **Fooled You!** | Somebody at the auction believes your fake. | first or second day |
| **Golden Eye** | Fill a stamp card at the Fake of the Day. | after a week |
| **The Gallery** | Own a Gallery (shop level 6). | after about two weeks |

- The pictures are ready: `Art/Roblox Page/Badges`
- **All five exist since 2026-12-30,** and their numbers are in `Config.BADGES`. Five a day are free, each further one costs 100 Robux
- Whoever has earned one before it existed gets it on the next visit
- Roblox shows how many players have each badge. So you also see where people stop playing

## Questionnaire: sent on 2026-12-30
_Creator Hub, the game, **Publish settings**, **Content ratings**. Checked against the code and [Roblox's page](https://create.roblox.com/docs/production/promotion/content-ratings) on 2026-12-26. Read it once yourself: a wrong answer can cost you the game._

**On launch day it is one question.** Is there age-restricted content? **No.** Then everybody from 16 on can play.

**The result:** Roblox rates the game **Minimal**, its lowest level. The countries' own ratings are assigned too. They show up step by step from early 2027, Australia first (January 27):

| Where | Age |
|---|---|
| America | Everyone |
| Europe, Russia, Korea, Taiwan, Saudi Arabia, Australia, rest of the world | 3+ or for all |
| Germany | 12+ ("Increased Incentives to Buy") |
| Indonesia | 13+ |
| Brazil | 14, or 18 where random things for Robux are on |

No country is closed. To change an answer: Creator Hub, **Content rating**, **Edit**, then send it again. If the higher ages ever hurt: Builder Coins only for tools and paint, then *Random things for Robux* becomes a No.

**For players from 9 on, the whole form.** One of Roblox's pages says that its own reviewers fill it in and you only check it, another one still asks you. So here are the answers for both cases:

| It asks about | Answer | Because |
|---|---|---|
| Kind of app | Game | |
| Violence, blood, scary things, love, bad language, alcohol, crude humor | No | tomatoes only fly at a fake item, never at a person |
| Gambling, simulated gambling or gambling themes | **No** (your answer, 2026-12-30) | Roblox calls it gambling to trade money, Robux or valuable things of the game *for a game of chance*. A theme is a casino, chips, slot machines, also as decoration. We have none of that, bids are earned coins, and everybody can test an item first. **So it must stay like this:** no chips, wheels or slot machines, not even for an event, and never bought coins for bids. If Roblox's message of 2026-12-28 says something else, change the answer |
| Things for Robux | Yes, as soon as something is on sale | 11 passes, 10 products |
| Random things for Robux, *or something that raises their chance* | **Yes** (until 2026-12-30 this table said No) | every offer says exactly what you get. But Builder Coins pay for shop levels, and a bigger shop brings rarer things. The game already hides them from players whom Roblox does not allow paid random items. Some countries may give the game a higher age for a yes. If you don't want that: Builder Coins only for tools and paint, then it is No |
| Trading for bought coins (auction house) | No | bids take only earned coins, bought ones never |
| Can players talk to each other? | Yes | Roblox's own chat |
| Block, report, moderated chat | Yes, all three | Roblox has them built in |
| Can chat be limited to friends? | Yes | Roblox's own help says so: it has the switch itself |
| Real crimes or tricks for them | No | our fakes are toys with silly mistakes |
| Real place of a player, forbidden symbols, terror | No | |
| Hangout, hot topics in the news | No | |
| Can players draw or write something others see? | No | the signs are ready-made, and a seller only chooses one of 12 sentences ([rules of Roblox](https://create.roblox.com/docs/chat/preset-system-guidelines)) |
| AI to talk to, clips from other games, sharing pictures, endless feeds | No | the game has none |

- New features can change an answer. Then fill it in again
- What else younger players need (100 good plays, the fee) stands in [[Release Checklist]]

## Before the page goes live
- [x] Six pictures and the icon: `Art/Roblox Page`, in the order of their numbers. New with the bacon since 2026-12-30
- [x] The icon and all six pictures are uploaded and approved. Done 2026-12-30
- [x] Name, text and genre are on the page. The five badges exist
- [x] The auction is allowed: Roblox told the owner so (2026-12-28)
- [x] The content questionnaire is sent, the rating is *Minimal*
- [x] Server size 8, R15, the new chat and all other switches of the week before → [[Launch Plan]]
