---
tags: [marketing, launch]
game: "Real or Fake"
date: 2026-12-25
status: draft, nothing uploaded
---
# Real or Fake: Roblox Page
Back to [[Game Plan]] · [[Monetization Plan]] · The days around the launch: [[Launch Plan]] · Rules for pictures → [[Marketing - Thumbnail and Icon]]

_Everything a visitor sees before pressing Play. Ready to paste on the day the game goes public._

## Name
**Real or Fake? Auction Night**

The second half is needed now. Two public games already use the first half (looked up on 2026-12-26):
- *[💎] Real or Fake?*, since 2026-11-10: a pawn shop where you inspect things and call them real or fake. 23,000 visits, nobody playing any more
- *Real Or Fake?*, since 2026-12-24: also ducks and fakes, 8 players per server, 150 visits

Whoever types only the first half finds them too. Roblox also recommends a game less when name, pictures and files look like those of an older one ([its page](https://create.roblox.com/docs/en-us/discovery)). Ours are all our own, so a name of our own is enough. **You decide.** Another second half is fine too, as long as it is easy to say and to type.

## Genre
**Simulation**, subgenre **Tycoon** (a game about running a business). Creator Hub, **Publish Settings**, **Game Details**. Choose both in the same save: after that they are locked for 30 days.

## Text for the page
```text
Can you spot the fake?

🔍 A customer puts a collectible on your counter. Look closely, check the Guidebook and use your tools. Real? Buy it. Fake? Stamp it!
🏪 Run your own shop in a studded market town. Buy low, sell high, build it bigger.
🤖 Find 61 collectibles: robots, cards, sneakers, cars, phones, consoles, fossils, treasures and more. Can you find all six Mythics?
🔨 Every 6 minutes the bell rings. Everybody meets at the stage, calls REAL or FAKE in secret and bids. Then the big stamp comes down!
🤫 Got a good fake? Send it in and try to fool the whole market.
📅 New every day: three jobs, a special guest and the Fake of the Day. Miss a day? You lose nothing!
👑 Earn 183 medals, reopen your shop and collect crowns for your sign.

Good eyes win here. The coins you bid with are earned, never sold. Robux never tell you what is real.

For parents: this is a guessing game about looking closely. Everybody knows that some things are fake, and nobody can lose anything real.
```
About 980 characters. If the page says it is too long, take out the line about the crowns first.

## Pictures
New since 2026-12-29, all modeled and rendered in Blender with the real collectibles of the game. They lie in `Art/Roblox Page`, 1920 x 1080, ready to upload. The first ones, with words on them, are in the folder `First pictures`.

| | What it shows | What it says without words |
|---|---|---|
| **Icon** | the player grins and holds the big FAKE stamp towards you | stamp fakes |
| **1. Stamp it** | through your own eyes: King Toot's Mask has just got the stamp | you decide |
| **2. Caught** | the vase is a fake, the seller sweats, the player grins | catch the one who tricks you |
| **3. Here it comes** | the big stamp comes at you | the same as the icon, but wide |
| **4. Trick them** | auction at night, from behind: only we see the FAKE sticker, the whole crowd bids | trick others yourself |
| **5. Spot it** | two ducks, the magnifier shows a crooked eye | look closely |
| **6. Everybody wants it** | your hand holds up Stanley Rex for $40K, two customers can't wait | get rich |

![[1 Stamp it.jpg|400]] ![[2 Caught.jpg|400]]
![[3 Here it comes.jpg|400]] ![[4 Trick them.jpg|400]]
![[5 Spot it.jpg|400]] ![[6 Everybody wants it.jpg|400]]

**Rules behind them.** From the video you sent, the best games of this kind and Roblox's own pages:
1. **One picture = the verb of the game.** In one second everybody must know what you *do*: stamp, catch, trick, look, sell
2. **No text on top.** Nobody reads it. The only word is on the stamp, because it belongs there
3. **One big thing, at most three figures,** and nothing else to look at. The background is simple and blurred
4. **A clear feeling:** grin, shock, greed. Big eyes, readable as small as a stamp
5. **Bright, but not garish.** Overdone colors look like cheap AI pictures
6. **Only what the game has:** real collectibles, real prices, animals as sellers, square bid signs. No coins that look like casino chips, no red splashes that look like blood, nothing that looks like a famous brand. That is why no sneaker is in them
7. **Nothing important at the bottom,** the player count covers it

**How to test them.** No picture can promise clicks, only real players can tell:
- Start with **1, 2, 4, 5 and 6**: five different ideas. Number 3 comes later, against the winner
- Look after **7 days** at *qualified play-through rate* (Creator Hub, **Thumbnails**, the numbers below each picture). With fewer than about 1,000 visitors a day the differences are mostly luck, so don't change anything too early
- Then keep the best one and make two new pictures **of the same idea**. Different ideas first, small changes later
- New ones in 15 minutes: `bash Studio/Tools/thumbs.sh caught draft` for a quick look, `final` for the real size. All scenes are in `Studio/Tools/thumb_scenes.py`, a different collectible is one word: `item="Lucky Kitty"`
- Since October 2026 Roblox no longer recommends games on Home that have no pictures of their own

**How they get onto the page** (Creator Hub, looked up on [Roblox's page](https://create.roblox.com/docs/production/publishing/thumbnails) on 2026-12-26). In the left menu of the game: **Configurations**, **Places**, then the place itself.
1. **Icon** → **Change** → choose the icon → **Save Changes**
2. **Thumbnails**, tab **Home Page** → **Edit active thumbnails** → upload all six, leave five of them on **Active** (all but number 3) → **Save changes** → **Start**. Roblox then tries them out and shows everybody the one that works best for them. In Roblox's own test games won 8.5% on average with it. Leave several switched on, also later
3. Tab **Experience Detail Page** → the same six, in the order of the table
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
- **Only you can make them** (5 minutes, 5 a day are free): Creator Hub, hover over the game, **⋯**, **Create Badge**. Then **Copy Asset ID** of each one and tell Claude the five numbers. They belong into `Config.BADGES`. Until then nothing happens
- Whoever has earned one before it existed gets it on the next visit
- Roblox shows how many players have each badge. So you also see where people stop playing

## Questionnaire: what I would answer
_Creator Hub, the game, **Publish settings**, **Content ratings**. Checked against the code and [Roblox's page](https://create.roblox.com/docs/production/promotion/content-ratings) on 2026-12-26. Read it once yourself: a wrong answer can cost you the game._

**On launch day it is one question.** Is there age-restricted content? **No.** Then everybody from 16 on can play.

**Later, for players from 9 on, the whole form.** One of Roblox's pages says that its own reviewers fill it in and you only check it, another one still asks you. So here are the answers for both cases:

| It asks about | Answer | Because |
|---|---|---|
| Kind of app | Game | |
| Violence, blood, scary things, love, bad language, alcohol, crude humor | No | tomatoes only fly at a fake item, never at a person |
| Gambling themes | 🛑 **Take the words of Roblox's answer** | The auction is allowed, Roblox told the owner so (2026-12-28). Whether it counts as a gambling *theme* is a question of its own: [[Monetization Plan]], section 6. A yes makes the game 13+ |
| Things for Robux | Yes, as soon as something is on sale | 11 passes, 10 products |
| Random things for Robux | No | every offer says exactly what you get |
| Can players talk to each other? | Yes | Roblox's own chat |
| Block, report, moderated chat | Yes, all three | Roblox has them built in |
| Only with invited friends? | No | private servers are switched off |
| Real crimes or tricks for them | No | our fakes are toys with silly mistakes |
| Real place of a player, forbidden symbols, terror | No | |
| Hangout, hot topics in the news | No | |
| Can players draw or write something others see? | No | the signs are ready-made, and a seller only chooses one of 12 sentences ([rules of Roblox](https://create.roblox.com/docs/chat/preset-system-guidelines)) |
| AI to talk to, clips from other games, sharing pictures, endless feeds | No | the game has none |

- New features can change an answer. Then fill it in again
- What else younger players need (100 good plays, the fee) stands in [[Release Checklist]]

## Before the page goes live
- [x] Six pictures and the icon: `Art/Roblox Page`, in the order of their numbers. New since 2026-12-29
- [ ] **You:** choose the second half of the name, and say yes or no to the pictures
- [ ] **You:** make the five badges (see *Badges*), then give Claude their numbers
- [x] The auction is allowed: Roblox told the owner so (2026-12-28)
- [ ] **You:** content questionnaire (answers above). Server size 8, R15 and the new chat are done
- [ ] **You:** all other switches, day by day → [[Launch Plan]]
