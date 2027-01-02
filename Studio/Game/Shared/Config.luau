--[[
	REAL OR FAKE - all numbers of the game in one place. Change them here, nowhere else.
	They come from Game Plan.md and were tuned with the simulation Tests/World_Test.luau.
	Times are seconds, chances 0 to 1, weights any numbers (only their relation counts). V = normal price of an item in the Guidebook.
]]
local Config = {}

Config.VERSION = 2 -- of the saved data. A new version needs a step in Profiles.steps
Config.PLOTS = 8 -- shops on the map
Config.SAVE = {
	every = 30, -- everybody is saved this often
	lock = 90, -- a lock that is older belongs to a dead server. Must be at least 3 x every
	boards = 120, daily = 60, -- how often the boards and the number of the day ask the store
	studio = true, -- playing in Studio saves too, in stores of its own ("Test_" in front of every name). It needs the switch "Enable Studio Access to API Services" (File, Experience Settings, Security). Without it everything is gone after Stop, and the game says so
}

---------------------------------------------------------------- the market day
Config.DAY = { SHOP = 150, BELL = 15, RESULTS = 15, LENGTH = 305, WAIT = 30, SOON = 25, WARN = 30, GUESTS = 150, EARLY = 3 } -- WARN: so many seconds before the bell everybody sees AUCTION SOON (Client/Hud). the auction lies between BELL and RESULTS, it takes as long as its lots take. WAIT = so long the stage waits for the first player
-- as long as everybody here is a beginner the shop time stands still, also for his two arranged guests, but for them at most GUESTS seconds. Then at most SOON seconds of it are left: his first auction is near
-- EARLY: everybody who may come stands at the stage already. Then nobody waits for the end of the bell, the show begins in so many seconds
Config.LOT = {
	COUNT = 5, -- four from players, the last one is the special item of the game
	-- one thing takes about 25 seconds, the whole show about two minutes. In the tests with people on 2027-01-01 it had 40 to 45 seconds for each, and that was too slow
	INSPECT = 10, BID = 7, REVEAL = 8, -- the paper with the result comes 4 seconds after the start of the reveal: the rest is time to read it. NEXT ends it
	SLOW = 5, -- as long as everybody here sees his first auction they have so much longer to look
	CALLED = 3, -- all players have called: so many seconds later the bids begin, nobody waits for the end of the looking time. They may still change their mind, and the tools work during the bids too
	HAMMER = 4, -- after every bid everybody has so long to go higher: GOING ONCE! GOING TWICE! SOLD!
	BID_MOST = 14, -- ... but the bids for one thing never take longer than this
	ONCE = 2.6, TWICE = 1.3, -- so many seconds before the end the host says it
	PRACTICE = 60, -- so long every stage of the small auction in the lesson waits for him. He ends it himself: READY, his first bid, I'M OUT, NEXT
	QUIET = 3.2, -- ... only his own fake sells by itself: it is over so long after the last bid of the computers
	STAMP = 2, -- so long after the start of the reveal the stamp comes down. Only then the truth leaves the server
	FALL = 0.55, -- so long the big stamp on the stage needs to come down. Nobody writes or lights up the truth before that
	CROWD = 0.22, TELL = 0.75, -- when it has hit: so much later the people cheer or laugh, and so much later comes the sound that says how it went for me. All at once would only be noise
	REST = 2.4, -- and so long no message and no new rank comes: the stamp has the stage for itself
	LATE = 3, -- a computer bids only when everybody has at least so long to answer
}
Config.ROUND = { -- surprises: now and then a thing at the auction has a round of its own. The server draws it, everybody sees it from the start. Free for everybody, and nothing in it says if the thing is real
	chance = 0.5, -- of the second, third and fourth thing. Never the same one twice in an evening, and none as long as everybody here sees his first auction
	kinds = { "double", "speed", "tests", "rich" },
	pays = 2, -- double and speed: a right call brings so many times the coins
	quick = 6, -- speed: so many seconds to look
	tests = 3, -- tests: so many more tests with the tools
	rich = 1.35, -- rich: the computer bidders who believe in it pay so many times more. Only for the thing of a player, he shall have something from it
}
Config.THIEF = { -- once in an evening a pigeon steals the coins of the auction. Everybody throws at it
	after = 3, -- it comes after the third thing
	time = 8, rest = 2.2, -- seconds to hit it, and seconds to see how it ended
	hits = 12, more = 9, -- so many hits it needs with one player, and for every further one
	pay = { 100, 150, 200, 300, 450, 600, 800, 1000, 1300, 1600 }, -- coins for everybody who has hit it, by the level of his shop. When it gets away nobody loses anything
}

---------------------------------------------------------------- items
-- fakes = how many are fake.  tiers = how good the fakes are.  bring = how often a customer brings one [shop level 1 to 10]
-- Lazy fakes are for the first days: most fakes have only one small mistake, the best ones none that you can see
Config.LEVELS = {
	Common = { n = 1, price = 200, fakes = 0.35, tiers = { Lazy = 12, Decent = 40, Good = 48 }, bring = { 80, 68, 60, 51, 45, 38, 32, 28, 24, 20 } },
	Rare = { n = 2, price = 800, fakes = 0.35, tiers = { Lazy = 4, Decent = 28, Good = 58, Perfect = 10 }, bring = { 18, 25, 30, 34, 36, 37, 37, 36, 35, 34 } },
	Epic = { n = 3, price = 3000, fakes = 0.40, tiers = { Decent = 10, Good = 65, Perfect = 25 }, bring = { 2, 6, 9, 13, 16, 20, 24, 27, 30, 32 } },
	Legendary = { n = 4, price = 12000, fakes = 0.50, tiers = { Good = 42, Perfect = 58 }, bring = { 0, 1, 1, 2, 3, 5, 7, 9, 11, 14 } },
	Mythic = { n = 5, price = 40000, fakes = 0.50, tiers = { Good = 40, Perfect = 60 }, bring = { 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 } }, -- only at the auction
}
Config.LEVEL_ORDER = { "Common", "Rare", "Epic", "Legendary", "Mythic" }
-- what can be wrong. The first four can be seen, the others need a tool
Config.SEEN = { "count", "color", "label", "seams" }
Config.HIDDEN = { "weight", "uv", "serial" }
Config.TOOL_OF = { weight = "scale", uv = "lamp", serial = "book" }
Config.FINDS = { scale = "weight", lamp = "uv", book = "serial" }
Config.TIERS = { -- seen = how many visible mistakes, hidden = chance that weight, UV mark or serial are wrong too (each)
	-- small on purpose: with 0.9 and 0.7 one tap on the lamp found 87% of all fakes, and nobody had to look at the things any more
	Lazy = { seen = { 3, 4 }, hidden = 0.2 },
	Decent = { seen = { 2, 2 }, hidden = 0.3 },
	Good = { seen = { 1, 1 }, hidden = 0.2 }, -- Common and Rare: the UV mark is always wrong, or it would look like a Factory Error (Forge, the fair rule)
	Perfect = { seen = { 0, 0 }, hidden = 0.34 }, -- at least one hidden mistake, always one that the player's own tools find
}
Config.HARDER = { 0, 0.4, 0.7, 0.85, 1, 1, 1, 1, 1, 1 } -- by Eye Rank: this part of the Lazy fakes a customer would bring comes as Good ones
Config.FAKE_WORTH = 0.05 -- a fake is worth 5% of V
Config.WEAR = { -- worn is not fake, only cheaper. k = what is left of the price
	chance = 0.2,
	kinds = { scratched = { 0.72, 0.86 }, dirty = { 0.78, 0.9 } },
}
Config.ODD = { -- Factory Error: a real one with one visible mistake. Only Common and Rare, only for owners of the UV lamp
	chance = 0.012, times = 20, -- worth 20 x V
	fee = 0.1, -- so much of V the expert takes when you say "Factory Error!" and it is none. Otherwise everybody would ask about every thing
}

---------------------------------------------------------------- customers and haggling
Config.CUSTOMERS = {
	first = 3, -- the first one comes 3 seconds after the shop has opened
	every = { 13, 19 }, -- then one every ... seconds, while the line has room
	line = 3, -- one at the counter, two waiting
	away = 1, -- while the owner is not in his shop only one waits, and that one never loses patience
	near = 42, -- so close to the counter the owner counts as being in the shop (studs)
	night = 0.2, -- during the auction they come five times slower. With more it would pay to stay away from the auction
	wait = 45, -- this long somebody stands at the counter without being served
	talk = 90, -- this long a talk may last
	walk = 3, -- seconds from the street to a place, or one place further in the line
}
Config.HAGGLE = {
	hearts = 3,
	ask = { 0.68, 0.82 }, -- first price, part of V
	low = { 0.50, 0.62 }, -- secret lowest price
	step = { 0.3, 0.5 }, -- after a refused offer the price comes this far towards the lowest price
	miss = 1.15, -- you point at something that is fine: price and lowest price go up by this. So tapping blindly costs more than it finds
	rude = 0.6, -- an offer below 60% of the lowest price: the price does not move at all
	fine = 0.15, -- WRONG! on something that is fine is a false accusation: so much of V he pays the insulted seller, never more than he has.
	fineLeast = 20,
	flaw = 0.55, -- a proven mistake: price and lowest price fall to this part
	cheap = 0.05, -- for this part of V a caught seller gives the fake away
	bounty = 0.5, -- reward of the market for a fake that was sent away: half of V, the normal price of a real one ...
	bountyLeast = 20, -- ... but at least this
}
Config.STALL = { -- the goods on the four stalls with collectibles
	price = { 0.58, 0.74 }, -- part of V, no haggling
	special = { Rare = 65, Epic = 28, Legendary = 7 }, -- one place on all stalls holds a better item every day
	hearts = 2, -- so often you may point at something that is fine before the keeper is angry until tomorrow
	bounty = 0.5,
	families = { -- what lies where. Families that are not in the game yet simply do not come
		Toys = { "Robots", "Ducks", "Teddies", "Handheld games", "Figures", "Trains" }, Lost = { "Sneakers", "Ducks", "Cards", "Phones", "Music" }, Gadgets = { "Handheld games", "Sneakers", "Robots", "Phones", "Consoles", "Music", "Space" },
		Antiques = { "Cards", "Robots", "Cars", "Cameras", "Watches", "Crowns", "Treasures", "Fossils", "Music", "Instruments", "Coins" }, -- at least 3 Common things each, or the 6 places cannot be filled
	},
}

Config.ROOM = { -- how much room an item has: width, height, depth in studs. Neighbours never touch
	shelf = { { 2.5, 3.2, 2.8 }, { 2.9, 3.2, 2.9 }, { 2.9, 3.2, 2.9 }, { 2.9, 3.2, 2.9 } }, -- [building]
	stand = { 4.4, 3.6, 3.6 }, mat = { 4.6, 3.4, 2.7 }, stall = { 2.5, 2.2, 2.1 }, daily = { 4.6, 6.3, 4.6 }, stage = { 7, 3.9, 6 },
	look = { 4.6, 4.6, 4.6 }, -- the one in the drawer, that somebody inspects
}

---------------------------------------------------------------- the player's shop
Config.SHOP = {
	-- house = which of the four buildings. Two or more levels share one: the first opens some of its shelves, the next one the others. back = places in the back room, buyers = so much faster they come
	-- news = families that customers bring only to a shop of this level and bigger ones: a beginner learns a few things first, and every new shop brings something new. Stalls, auction and Fake of the Day have everything from the start
	[1] = { name = "Stall", house = 1, slots = 4, stands = 0, back = 8, buyers = 1, price = 0 },
	[2] = { name = "Corner Shop", house = 2, slots = 6, stands = 1, back = 12, buyers = 1, price = 1200, news = { "Phones", "Figures" } },
	[3] = { name = "Big Corner Shop", house = 2, slots = 8, stands = 2, back = 16, buyers = 1, price = 2500, news = { "Music", "Treasures" } },
	[4] = { name = "Boutique", house = 3, slots = 10, stands = 2, back = 20, buyers = 1.05, price = 6000, news = { "Consoles", "Space" } },
	[5] = { name = "Grand Boutique", house = 3, slots = 12, stands = 3, back = 24, buyers = 1.1, price = 10000, news = { "Fossils" } },
	-- medals = coins alone are not enough from here on: so many medals he needs too (Config.MEDALS). Who plays has them long before he has the coins, so they only stop somebody who buys his way up without looking at anything
	[6] = { name = "Gallery", house = 4, slots = 14, stands = 3, back = 28, buyers = 1.15, price = 22000, medals = 30 },
	[7] = { name = "Grand Gallery", house = 4, slots = 16, stands = 4, back = 32, buyers = 1.2, price = 40000, medals = 45 },
	[8] = { name = "Star Gallery", house = 4, slots = 16, stands = 4, back = 40, buyers = 1.4, price = 75000, medals = 55 },
	[9] = { name = "Royal Gallery", house = 4, slots = 16, stands = 4, back = 48, buyers = 1.6, price = 125000, medals = 65 },
	[10] = { name = "Legend Gallery", house = 4, slots = 16, stands = 4, back = 60, buyers = 1.8, price = 200000, medals = 75 },
}
Config.STAND = 100 -- the show stands are the slots 101, 102 ... up to 104 in the biggest shop. What stands there is never for sale
Config.SHOPPERS = { -- people who buy from the shelves
	every = { 30, 44 }, -- seconds, while one thing is for sale
	more = 0.3, -- every further thing for sale brings them 30% faster: a full shop is worth it
	wanted = { Common = 1, Rare = 0.3, Epic = 0.12, Legendary = 0.05, Mythic = 0.03 }, -- not everybody can pay for precious things. They stand longer, so the shelves of a big shop fill up. Who does not want to wait goes to the auction
	patient = 2, -- ... from this shop level on. In the small stall everything goes fast
	walk = 3, look = 2.5,
	-- how likely one buys: { price as part of what the item looks worth, chance }, in between it is drawn as a line
	chance = { { 0.5, 0.98 }, { 0.8, 0.92 }, { 0.9, 0.87 }, { 1, 0.62 }, { 1.1, 0.42 }, { 1.25, 0.22 }, { 1.5, 0.07 }, { 1.7, 0 } },
	notice = { Lazy = 0.5, Decent = 0.3, Good = 0.12, Perfect = 0.03 }, -- he sees at once that it is a fake and only laughs
	back = { 14, 24 }, -- otherwise he comes back angry after ... seconds: refund, and the item returns as a proven fake
	tired = 3, -- after so many people in a row who found the same thing too expensive the owner hears about it
	away = 600, awayMost = 30, -- while the player is offline one shopper every ... seconds looks at the shelves, together at most so many
}
Config.PRICE = { least = 0.5, most = 1.4, choices = { 0.9, 1, 1.25 } } -- shelf price as part of what the item looks worth. choices = FAST, NORMAL, SLOW

---------------------------------------------------------------- the auction
Config.AUCTION = {
	tests = 2, -- tool tests per lot, any tool
	start = 0.25, -- first bid, part of V
	step = 0.1, -- the next bid is at least 10% higher
	jump = 0.3, -- the big bid button
	most = 2, -- a bid stops at 2 x V
	half = 0.5, -- all bids of one auction together: half the coins you have when the show begins (or when you join later)
	bonus = 1, -- the game doubles the price for the seller of a real one ...
	bonusMost = 1.3, -- ... up to 1.3 x V. Once per item, and only for things he bought from a customer or at a stall
	row = { 20, 40, 80, 150, 300 }, -- coins from the game for the 1st, 2nd ... right call in a row in one auction
	catch = 0.5, catchMost = 6000, -- FAKE! called at a fake: the players who were right share half of V, but nobody gets more than this for one call. Shared, or friends could send in fakes only to call them
	refunds = 0, -- so many of the first bad buys are paid back by the game. None any more (2027-01-02): who buys a fake has really bought it, and it goes into his Fake Book
	refundMost = 600, -- ... up to this
	bidders = 5, -- computer bidders fill up to this many people ...
	botsLeast = 2, -- ... but so many are always there, or five friends could agree to let one of them have everything cheap
	house = { Common = 55, Rare = 45 }, -- what the game puts in when players send in too few items
	special = { Rare = 30, Epic = 40, Legendary = 15, Mythic = 15 },
	again = 3, -- so many days the same special thing does not come again
}
Config.BOTS = { -- computer bidders: how often they are right, and what they pay (part of V)
	right = { real = 0.72, Lazy = 0.92, Decent = 0.80, Good = 0.62, Perfect = 0.48 },
	believes = { 0.5, 0.95 }, doubts = { 0.05, 0.3 },
	think = { 1.5, 7 }, -- seconds: so long they look at a thing before they call
	every = { 1.2, 2.4 }, -- seconds between two bids of the computer. After each one there are LOT.HAMMER seconds to answer, so a child has time to tap. They take the big step while it is below their limit
	quick = { 1.2, 2 }, -- the same for his own fake in the lesson: there he can only watch
}

---------------------------------------------------------------- tools, snacks, progress
Config.TOOLS = {
	{ id = "scale", name = "Scale", finds = "weight", price = 150, text = "Some fakes have the wrong weight." },
	{ id = "book", name = "Serial Book", finds = "serial", price = 400, text = "Knows every number that was ever made." },
	{ id = "lamp", name = "UV Lamp", finds = "uv", price = 1200, text = "Shows the hidden mark. The only way to spot a Factory Error." },
}
Config.SNACKS = { -- they last until the end of the next market day (SNACK.days)
	{ id = "cup", name = "Lemonade", price = 40, text = "One more heart with every customer, and false accusations cost only half." },
	{ id = "popcorn", name = "Popcorn", price = 60, text = "One more test for every auction item, and 20% more for the real things you sell there." },
	{ id = "icecream", name = "Ice Cream", price = 25, text = "You run faster, and people buy from your shelves 50% faster." },
}
Config.RUN = 1.35 -- how much faster with ice cream
Config.SNACK = { days = 2, fine = 0.5, sale = 0.2, buyers = 1.5 } -- days = today and tomorrow.  fine = Lemonade, sale = Popcorn (once per thing, like the bonus of the auction), buyers = Ice Cream
Config.REP = { -- reputation 0..100, shown as five stars
	start = 40, most = 100,
	sent = 2, deal = 0, gone = -1, wrong = -3, sold = 1, angry = -6, laugh = -1, accuse = -2, -- accuse = every WRONG! on something that is fine, and FAKE at the auction for a real one.    gone = a customer lost all hearts, wrong = a real one stamped FAKE. deal = 0: who buys everything blindly gets no stars
	pull = { 0.8, 1.25 }, -- customers and shoppers come this much faster at 0 and at 100
	rich = { 0.7, 1.5 }, -- and so much more often they bring something Rare or better
}
Config.EYE = { Lazy = 2, Decent = 3, Good = 5, Perfect = 8, odd = 25, call = 5, special = 10, daily = 15, accuse = 5 } -- Eye Points for being right. accuse = so many are lost when somebody calls a real one FAKE at the auction. No coins: nobody shall be able to bet on a call. A rank is never lost
Config.RANKS = { -- gift = coins on reaching it. stamp = the frame of his stamp gets this color, for free. Every rank but the first has one
	{ name = "Rookie", at = 0, gift = 0 }, { name = "Spotter", at = 25, gift = 200, stamp = "teal" }, { name = "Appraiser", at = 250, gift = 800, stamp = "blue" },
	{ name = "Expert", at = 800, gift = 3000, stamp = "purple" }, { name = "Master", at = 2000, gift = 10000, stamp = "pink" },
	{ name = "Detective", at = 5000, gift = 15000, stamp = "orange" }, { name = "Professor", at = 10000, gift = 25000, stamp = "red" }, -- from here on it is about months
	{ name = "Mastermind", at = 20000, gift = 40000, stamp = "green" }, { name = "Grand Master", at = 40000, gift = 60000, stamp = "royal" }, { name = "Golden Eye", at = 75000, gift = 100000, stamp = "gold" },
}
Config.NEVER_WRONG = { calls = 40, wrong = 1 } -- who has called REAL or FAKE so often on one visit and was wrong at most once: the owner hears of it once (Stats), there may be cheats. Nobody is punished
Config.FAMILY_BONUS = 0.05 -- a complete family (a Mythic is extra): shoppers find 5% more fair for it
Config.DAILY = { -- Fake of the Day
	right = 300, wrong = 80,
	days = 7, coins = 1000, -- every guess is a stamp on his card, right or wrong. So many make it full: a golden eye for the sign of his shop, and so many coins. A day without a guess costs nothing
	few = 20, -- fewer guesses than this today: the sign says "3 OF 5" and not a percent
}

---------------------------------------------------------------- what costs Robux: looks, show, and Builder Coins (Monetization Plan.md). Never answers or luck
-- BUILDER COINS pay for shop levels, tools and the paints of the Paint Shop, for nothing else. So nothing that was bought can go into a bid or into a thing that may be a fake: that would be gambling, or a paid random item, and Roblox forbids the one and has strict rules for the other
Config.OFFERS = {
	-- asset = its number at Roblox. 0 = not for sale yet: it is shown, but nobody can buy it.   robux = the planned price. What people see is the live price of Roblox
	-- kind: a pass is his for ever, Roblox itself knows who has it. A product can be bought again and again, what it gives lies in the saved game (once = only one time)
	-- Sentences for sellers cannot be sold: Roblox allows only 12 ready-made ones in the whole game (Shared/Lines)
	-- after = when he sees it first: "auction" = he was at one auction, "sale" = he has sold something there. Nothing = from the first day on
	-- wear = what he can put on: his stamp, the effect when his item is revealed (fx), the trail behind him, or the theme of his shop      again = so many shows to host when he buys a "once" a second time (our window does not sell it twice, the shop of Roblox may)
	-- row = offers with the same word stand side by side in one row, as cards: the same thing, only more of it.   run = so much faster he walks.   party = so many parties for the whole market
	-- build = so many Builder Coins.  guard = only for players whom Roblox allows paid random items: a bigger shop brings rarer things (the odds stand in the window BIGGER SHOP)
	-- gives = a bundle: these offers become his for ever, his saved game remembers it. Nobody sees a bundle when the parts he does not have yet cost less.   place = its button leads into the Paint Shop, where he can try it on his own shop for free
	{ id = "starter", kind = "product", asset = 3755946418, robux = 99, page = "deals", icon = "gift", guard = true, once = true, build = 8000, gives = { "kit" }, again = 1, name = "Starter Pack", text = "$8,000 Builder Coins and the Grand Opening Kit! Only once." },
	{ id = "collector", kind = "product", asset = 3755946438, robux = 599, page = "deals", icon = "chest", after = "auction", once = true, gives = { "wheel", "candy", "space", "stars", "thunder", "fireworks" }, again = 4, name = "Collector Bundle", text = "The Color Wheel, both shop themes and all three show effects!" },
	{ id = "boss", kind = "product", asset = 3755946453, robux = 349, page = "deals", icon = "case", after = "auction", guard = true, once = true, gives = { "double", "bigback", "shoes" }, again = 3, name = "Shop Boss Pack", text = "2x Coins, the Big Back Room and the Speed Shoes together!" },
	{ id = "coins1", kind = "product", asset = 3755946471, robux = 49, page = "coins", row = "coins", icon = "coin", guard = true, build = 2000, name = "$2,000", text = "Builder Coins for shop levels, tools and paint." },
	{ id = "coins2", kind = "product", asset = 3755946488, robux = 149, page = "coins", row = "coins", icon = "bag", guard = true, build = 8000, name = "$8,000", text = "Builder Coins for shop levels, tools and paint." },
	{ id = "coins3", kind = "product", asset = 3755946520, robux = 399, page = "coins", row = "coins", icon = "trophy", guard = true, build = 30000, name = "$30,000", text = "Builder Coins for shop levels, tools and paint." },
	{ id = "coins4", kind = "product", asset = 3755946538, robux = 999, page = "coins", row = "coins", icon = "crown", guard = true, build = 100000, name = "$100,000", text = "Builder Coins for shop levels, tools and paint." },
	{ id = "double", kind = "pass", asset = 2135015724, robux = 249, page = "coins", icon = "up", guard = true, name = "2x Coins", text = "Your shelves and caught fakes also bring the same in Builder Coins!" },
	{ id = "bigback", kind = "pass", asset = 2135562490, robux = 99, page = "coins", icon = "box", places = 20, name = "Big Back Room", text = "20 more places in your back room!" },
	{ id = "shoes", kind = "pass", asset = 2135364666, robux = 149, page = "coins", icon = "shoe", run = 1.35, name = "Speed Shoes", text = "You always run as fast as with ice cream!" },
	{ id = "wheel", kind = "pass", asset = 2134880201, robux = 149, page = "looks", icon = "wheel", place = "wheel", name = "Color Wheel", text = "Paint every part of your shop, with 305 colors to pick from!" },
	{ id = "candy", kind = "pass", asset = 2135181018, robux = 249, page = "looks", icon = "candy", place = "themes", wear = "theme", name = "Candy Theme", text = "Your shop turns into a candy store with giant lollipops!" },
	{ id = "space", kind = "pass", asset = 2135258867, robux = 349, page = "looks", icon = "rocket", place = "themes", wear = "theme", name = "Space Theme", text = "Your shop flies to the stars, with a rocket on the roof!" },
	{ id = "kit", kind = "product", asset = 3755946553, robux = 49, page = "looks", icon = "shop", once = true, again = 1, wear = "stamp", name = "Grand Opening Kit", text = "A glowing OPEN sign for your shop, and a star stamp!" },
	{ id = "trail", kind = "pass", asset = 2135526421, robux = 79, page = "looks", icon = "rainbow", wear = "trail", name = "Rainbow Trail", text = "A rainbow flies behind you wherever you run!" },
	{ id = "party", kind = "product", asset = 3755946241, robux = 49, page = "show", icon = "balloon", after = "auction", party = 1, name = "Market Party", text = "Balloons and fireworks over the market. Everybody sees your name!" },
	{ id = "host", kind = "product", asset = 3755946568, robux = 59, page = "show", icon = "mic", after = "auction", name = "Host a Show", text = "Your name over the stage! You pick the music and the lights." },
	{ id = "stars", kind = "pass", asset = 2135354702, robux = 49, page = "looks", icon = "star", after = "sale", wear = "fx", name = "Star Shower", text = "Stars rain down when your item is revealed!" },
	{ id = "thunder", kind = "pass", asset = 2135099262, robux = 79, page = "looks", icon = "bolt", after = "sale", wear = "fx", name = "Thunder Slam", text = "Lightning strikes when your item is revealed!" },
	{ id = "fireworks", kind = "pass", asset = 2135326870, robux = 99, page = "looks", icon = "spark", after = "sale", wear = "fx", name = "Fireworks", text = "Rockets fly when your item is revealed!" },
	{ id = "gold", kind = "pass", asset = 2134936202, robux = 299, page = "looks", icon = "goldcard", after = "auction", wear = "stamp", name = "Gold Card", text = "Gold sign, gold stamp, gold bids, and one free show to host every week!" },
}
Config.JOBS = { -- small jobs for today and a big one for the week (Server/Jobs). One of every group comes each day. The groups are 4, 3 and 4 long, so the same three come together only every 12 days
	pay = { 60, 100, 150, 200, 300, 450, 600, 800, 1000, 1300 }, -- coins for one job, by the level of his shop in the morning
	all = 3, week = 12, -- all three done: so many times that on top. The big job of the week: so many times
	from = 3, -- they begin after his first real auction, or on his third market day. The first minutes are full enough
	eye = 5, -- Eye Points for a job, three times as many for the big one
	-- n = so many of it with a stall, and with the biggest shop. one, many = the words. trade = only for players whom Roblox lets trade with others
	groups = {
		{ -- in his shop
			{ id = "caught", n = { 2, 5 }, icon = "stamp", one = "Catch a fake!", many = "Catch %d fakes!" },
			{ id = "sold", n = { 4, 10 }, icon = "tag", one = "Sell a thing in your shop!", many = "Sell %d things in your shop!" },
			{ id = "bought", n = { 4, 8 }, icon = "hand", one = "Buy from a customer!", many = "Buy %d things from customers!" },
			{ id = "pointed", n = { 4, 10 }, icon = "glass", one = "Find a mistake!", many = "Find %d mistakes!" },
		},
		{ -- at the auction
			{ id = "night", n = { 1, 1 }, icon = "hammer", one = "Stay at an auction until the end!", many = "Stay at %d auctions until the end!" },
			{ id = "calls", n = { 3, 6 }, icon = "eye", one = "Be right at the auction!", many = "Be right %d times at the auction!" },
			{ id = "send", n = { 1, 1 }, icon = "up", trade = true, one = "Send something to the auction!", many = "Send %d things to the auction!" },
		},
		{ -- in the market
			{ id = "daily", n = { 1, 1 }, icon = "question", one = "Guess the Fake of the Day!", many = "Guess %d times!" },
			{ id = "stall", n = { 1, 3 }, icon = "cart", one = "Buy something at a stall!", many = "Buy %d things at the stalls!" },
			{ id = "caught", n = { 3, 6 }, icon = "stamp", one = "Catch a fake!", many = "Catch %d fakes!" }, -- two places after the one in his shop, so it never comes two days in a row
			{ id = "snack", n = { 1, 1 }, icon = "icecream", one = "Eat a snack!", many = "Eat %d snacks!" },
		},
	},
	big = { -- for a whole week: about four days of normal play
		{ id = "caught", n = { 15, 40 }, icon = "stamp", one = "Catch a fake!", many = "Catch %d fakes!" },
		{ id = "calls", n = { 15, 30 }, icon = "eye", one = "Be right at the auction!", many = "Be right %d times at the auction!" },
		{ id = "sold", n = { 25, 60 }, icon = "tag", one = "Sell a thing in your shop!", many = "Sell %d things in your shop!" },
		{ id = "night", n = { 5, 8 }, icon = "hammer", one = "Stay at an auction until the end!", many = "Stay at %d auctions until the end!" },
		{ id = "wanted", n = { 2, 4 }, icon = "wanted", one = "Bring something to the WANTED board!", many = "Bring %d things to the WANTED board!" },
	},
	prizes = { { at = 3, coins = 500 }, { at = 7, paint = "cherry" }, { at = 14, coins = 5000 }, { at = 30, paint = "steel" }, { at = 50, coins = 40000 }, { at = 75, coins = 75000 }, { at = 100, paint = "aurora" }, { at = 150, coins = 150000 }, { at = 200, coins = 250000 }, { at = 365, coins = 500000 } }, -- at = so many job days: days on which all three were done. They never go back
}
Config.GUESTS = { -- once a day a special guest comes with a better thing than all others (Server/Guests)
	steps = { "Rare", "Rare", "Epic", "Rare", "Epic", "Epic", "Legendary" }, -- one guest after the other, then from the start. Who misses a day misses nothing
	ask = 0.5, low = 0.4, -- parts of V: less than others ask (HAGGLE.ask, low), so also a small shop can pay for it
	after = 6, -- seconds in his shop before the guest comes
}
Config.MEDALS = { -- three for every collectible: found, seen through a fake of it, sold so many real ones (Server/Medals)
	sell = { Common = 20, Rare = 15, Epic = 8, Legendary = 4, Mythic = 1 }, -- this is what takes months
	family = 0.1, -- all medals of a family: people pay so much more for it, instead of FAMILY_BONUS
	found = 1000, -- coins for a family that is complete for the first time
	prizes = { { at = 10, coins = 500 }, { at = 25, coins = 2000 }, { at = 50, paint = "bronze" }, { at = 80, coins = 15000 }, { at = 110, paint = "silver" }, { at = 140, coins = 50000 }, { at = 170, paint = "golden" }, { at = 200, coins = 100000 }, { at = 240, coins = 200000 }, { at = 280, coins = 300000 } }, -- 61 collectibles are open: 183 medals. The last three prizes come into reach with the weekly drops (all 94: 282)
}
Config.FAKES = { -- the Fake Book: a page for the fake of every collectible (Server/Fakes). It pays for the fakes that he keeps, buys by mistake or wins at the auction
	coins = { Common = 50, Rare = 200, Epic = 750, Legendary = 3000, Mythic = 10000 }, -- for a new page: a quarter of what a real one is worth
	family = 1500, -- coins for all fakes of a family. A Mythic is extra
	prizes = { { at = 5, coins = 500 }, { at = 12, coins = 2000 }, { at = 22, paint = "trick" }, { at = 35, coins = 15000 }, { at = 48, paint = "villain" }, { at = 58, coins = 60000 } },
}
Config.CROWNS = { -- the Grand Reopening: from the biggest shop back to the stall, and a crown for it (Server/Crowns)
	price = { 250000, 350000, 500000, 700000, 1000000 },
	sells = 0.05, -- everything on his shelves brings so much more, for each crown
	lift = 2, -- his customers bring things as if his shop were so many levels bigger, for each crown
	paints = { [1] = "ruby", [3] = "emerald", [5] = "diamond" },
}
Config.BADGES = { -- the badges of Roblox stand on his profile. asset = its number at Roblox, 0 = not made yet, then nothing happens. goal = so much of it (Server/Badges counts it out of his saved game). A new one needs a line there
	{ id = "open", asset = 71348960084874, goal = 1, icon = "shop", name = "My Own Shop", text = "Open your own shop." },
	{ id = "caught", asset = 1345841475452712, goal = 10, icon = "stamp", name = "Sharp Eyes", text = "Catch 10 fakes." },
	{ id = "fooled", asset = 2137974756924762, goal = 1, icon = "happy", name = "Fooled You!", text = "Somebody at the auction believes your fake." },
	{ id = "card", asset = 348817006330266, goal = 1, icon = "eye", name = "Golden Eye", text = "Fill a stamp card at the Fake of the Day." },
	{ id = "shop", asset = 3958035966059739, goal = 6, icon = "crown", name = "The Gallery", text = "Own a Gallery (shop level 6)." },
}
Config.VFX = { -- the effects (Client/Vfx, VfxList)
	most = 420, phone = 170, -- so many particles at once. Above that every new effect gets fewer of them
	weak = 0.55, low = 3, -- a phone, or a graphics level of 3 and less: so much of everything
	far = 130, -- studs: from further away nobody sees an effect, if VfxList does not say something else
	calms = 1.35, -- so fast the shaking of the camera stops, per second. 1 = the giant stamp
}
Config.SHOW = { -- the fun around the auction
	throws = { "tomato", "egg", "pie" }, -- during the whole auction, at the stage and never at a player. For everybody, for free, as many as he wants. It changes nothing and says nothing about the thing, only the pigeon (Config.THIEF) feels it
	bots = 0.7, -- so many of the computer bidders throw something at a fake too
	free = 0.12, -- seconds between two throws
	party = 40, -- seconds: so long a Market Party goes on
	least = 4, -- so many players have to be here before somebody can buy a show to host
	hold = 120, -- seconds: so long his turn is kept for him while he pays
	music = { { id = "sneaky", name = "Sneaky" }, { id = "swing", name = "Swing" }, { id = "happy", name = "Happy" }, { id = "jazz", name = "Jazz" } }, -- SoundList: music_sneaky ...
	lights = { -- the beams and the bulbs of the stage. The light on the item always stays white, or people could not see its colors
		{ id = "gold", name = "Gold", colors = { { 255, 206, 84 }, { 255, 150, 40 } } }, { id = "pink", name = "Pink", colors = { { 255, 120, 196 }, { 190, 90, 255 } } },
		{ id = "blue", name = "Blue", colors = { { 80, 170, 255 }, { 80, 240, 230 } } }, { id = "green", name = "Green", colors = { { 110, 235, 110 }, { 230, 255, 90 } } },
		{ id = "party", name = "Party", colors = { { 255, 80, 90 }, { 255, 206, 84 }, { 90, 225, 110 }, { 80, 170, 255 }, { 190, 90, 255 } } },
	},
	visit = 3600, -- seconds: who comes back sooner is still on the same visit
	cards = { starter = 1, wheel = 2, double = 3, candy = 4, collector = 5, boss = 6, gold = 7, kit = 8, space = 9 }, -- from which visit on the card of this offer is shown: once, after an auction that went well for him, and never two cards on one visit
	needs = 2, -- so often on one visit the window YOU NEED MORE COINS shows a pack of coins. When he has said KEEP PLAYING so many times, only the small message comes
	packs = true, -- false: nobody sees anything that brings Builder Coins any more, for example when a new law wants that
}
Config.PAINT = { -- the Paint Shop: what can be painted, one after the other
	{ id = "walls", name = "WALLS" }, { id = "roof", name = "ROOF" }, { id = "trim", name = "DETAILS" }, { id = "letters", name = "LETTERS" }, { id = "floor", name = "FLOOR" },
}
Config.PAINTS = { -- finished paints for coins: walls, roof, details, letters, floor. The first one is a gift, so everybody tries it once. The shop's own colors are always free
	{ id = "mint", name = "Fresh Mint", price = 0, colors = { { 170, 238, 210 }, { 44, 194, 158 }, { 34, 156, 136 }, { 255, 252, 246 }, { 232, 250, 240 } } },
	{ id = "peach", name = "Sweet Peach", price = 500, colors = { { 255, 212, 184 }, { 255, 138, 108 }, { 238, 106, 94 }, { 255, 252, 246 }, { 255, 238, 220 } } },
	{ id = "ocean", name = "Big Ocean", price = 500, colors = { { 146, 212, 255 }, { 36, 118, 230 }, { 24, 84, 176 }, { 255, 252, 246 }, { 224, 240, 252 } } },
	{ id = "lemon", name = "Lemon Pop", price = 1000, colors = { { 255, 238, 146 }, { 255, 202, 48 }, { 116, 198, 88 }, { 255, 252, 246 }, { 255, 250, 226 } } },
	{ id = "berry", name = "Wild Berry", price = 1000, colors = { { 236, 118, 160 }, { 176, 44, 96 }, { 136, 40, 112 }, { 255, 226, 238 }, { 250, 226, 236 } } },
	{ id = "forest", name = "Deep Forest", price = 2000, colors = { { 112, 172, 98 }, { 42, 108, 64 }, { 124, 84, 52 }, { 255, 240, 200 }, { 206, 160, 110 } } },
	{ id = "choco", name = "Hot Chocolate", price = 2000, colors = { { 150, 98, 66 }, { 92, 56, 40 }, { 238, 188, 138 }, { 255, 236, 210 }, { 222, 180, 136 } } },
	{ id = "sunset", name = "Beach Sunset", price = 3500, colors = { { 255, 150, 92 }, { 248, 82, 110 }, { 140, 70, 170 }, { 255, 232, 150 }, { 255, 214, 180 } } },
	{ id = "royal", name = "Royal Purple", price = 3500, colors = { { 140, 96, 220 }, { 84, 50, 170 }, { 244, 180, 60 }, { 255, 226, 130 }, { 226, 214, 250 } } },
	{ id = "arcade", name = "Night Arcade", price = 5000, colors = { { 56, 46, 108 }, { 255, 72, 170 }, { 40, 216, 236 }, { 130, 255, 240 }, { 76, 66, 128 } } },
	{ id = "snow", name = "Snow Palace", price = 7500, colors = { { 246, 250, 255 }, { 186, 220, 250 }, { 136, 188, 236 }, { 88, 158, 230 }, { 232, 242, 252 } } },
	{ id = "midnight", name = "Black and Gold", price = 10000, colors = { { 46, 44, 62 }, { 246, 184, 50 }, { 210, 146, 36 }, { 255, 214, 90 }, { 74, 70, 92 } } },
	-- prize = nobody can buy it, neither for coins nor for Robux: this is how he gets it (JOBS.prizes, MEDALS.prizes, FAKES.prizes, CROWNS.paints)
	{ id = "cherry", name = "Cherry Pop", prize = "7 job days", colors = { { 255, 176, 190 }, { 226, 40, 66 }, { 120, 28, 52 }, { 255, 252, 246 }, { 255, 230, 232 } } },
	{ id = "steel", name = "Robot Steel", prize = "30 job days", colors = { { 176, 190, 208 }, { 72, 88, 116 }, { 255, 138, 44 }, { 186, 246, 255 }, { 206, 214, 226 } } },
	{ id = "aurora", name = "Northern Lights", prize = "100 job days", colors = { { 40, 52, 112 }, { 60, 226, 170 }, { 146, 90, 242 }, { 190, 255, 226 }, { 66, 84, 150 } } },
	{ id = "bronze", name = "Bronze Medal", prize = "50 medals", colors = { { 232, 178, 134 }, { 176, 104, 56 }, { 122, 70, 42 }, { 255, 232, 204 }, { 244, 214, 184 } } },
	{ id = "silver", name = "Silver Medal", prize = "110 medals", colors = { { 220, 228, 238 }, { 150, 166, 188 }, { 98, 114, 142 }, { 255, 255, 255 }, { 236, 240, 246 } } },
	{ id = "golden", name = "Golden Medal", prize = "170 medals", colors = { { 255, 222, 120 }, { 236, 164, 30 }, { 186, 112, 20 }, { 255, 250, 214 }, { 255, 238, 180 } } },
	{ id = "trick", name = "Magic Trick", prize = "22 fakes", colors = { { 120, 70, 190 }, { 60, 200, 110 }, { 250, 196, 66 }, { 222, 255, 200 }, { 206, 186, 240 } } },
	{ id = "villain", name = "Fake Factory", prize = "48 fakes", colors = { { 66, 60, 78 }, { 232, 48, 62 }, { 156, 24, 44 }, { 255, 226, 226 }, { 120, 112, 134 } } },
	{ id = "ruby", name = "Royal Ruby", prize = "crown 1", colors = { { 176, 30, 58 }, { 104, 14, 40 }, { 250, 196, 66 }, { 255, 226, 130 }, { 226, 150, 150 } } },
	{ id = "emerald", name = "Emerald City", prize = "crown 3", colors = { { 24, 146, 104 }, { 8, 88, 72 }, { 250, 196, 66 }, { 206, 255, 226 }, { 150, 220, 190 } } },
	{ id = "diamond", name = "Pure Diamond", prize = "crown 5", colors = { { 206, 244, 255 }, { 92, 206, 246 }, { 255, 255, 255 }, { 46, 128, 220 }, { 226, 248, 255 } } },
}
Config.THEMES = { -- the colors a theme brings along, in the same order. Its things are built by MapBuilder.ShopThemes. id = the offer
	candy = { { 255, 194, 222 }, { 255, 92, 160 }, { 108, 220, 194 }, { 255, 250, 244 }, { 255, 232, 240 } },
	space = { { 62, 54, 126 }, { 108, 76, 220 }, { 70, 196, 238 }, { 255, 226, 110 }, { 82, 76, 146 } },
}
Config.WANTED = { -- the Wanted board: what collectors look for today, the same for everybody. pays = so much of V, more than any shopper. chance = when a customer brings something of this level, it is so often exactly this one
	-- shop = only families that customers bring to a shop of this level already. week = it hangs there for a whole week
	{ level = "Common", pays = 1.5, chance = 0.1, shop = 1 },
	{ level = "Rare", pays = 1.6, chance = 0.25, shop = 1 },
	{ level = "Epic", pays = 1.75, chance = 0.5, shop = 3 },
	{ level = "Legendary", pays = 2, chance = 0.25, week = true },
	eye = 10, rep = 2, wrong = -3, -- Eye Points and reputation for the right thing. wrong = he has handed in a fake
}

---------------------------------------------------------------- beginning and safety net
Config.START = { coins = 600, gift = 200 } -- gift = from the market when the lesson is over, once
Config.SETTINGS = { most = 10, music = 5, sound = 8, voice = 8, buzz = true, offers = true } -- loudness: 0 to 10, and what a new player has. buzz = phones shake. offers = the cards of offers may come
Config.LOUD = 1.4 -- everything together. 1 = as mixed, that is about 7 dB quieter than other games on a phone. 1.4 = 3 dB louder. A limiter keeps the hardest stamp from cracking, but not above 1.8
Config.LEARNED = 99 -- data.tut of somebody who has finished or skipped the lesson. Less: so many steps are done
Config.COACH = { -- the lesson and the hints
	act = 1.2, -- seconds until the hand comes when he only has to do something ...
	think = 2, word = 0.7, -- ... and when he shall find it himself: so long, and so much more for every word. A slow reader of 9 needs 0.7 seconds for a word
	stuck = 8, -- so long he does nothing at all: more help
	life = 12, seen = 3, tries = 3, -- a hint stays so long. Shorter than "seen" on the screen and it does not count. After so many times he does not get it any more
	rest = 10, calm = 30, most = 3, -- seconds between two hints, seconds without any at the start of a visit, and how many at most in one market day
}
Config.HINTS = { "bell", "call", "bid", "send", "offer", "stall", "tool" } -- help that comes when he needs it for the first time (Client/Hints). Who comes first is more important
Config.AWAY = { hours = 3, show = 9 } -- WELCOME BACK: also when nothing was sold after so many hours. So many things it shows, the rest is "+3 more"
Config.RESCUE = {
	below = 170, gift = 200, wait = 5, -- less coins than this and nothing that could be sold: a gift after 5 seconds, once per market day
	back = 3, backMost = 600, -- the first 3 fakes that angry buyers bring back are paid by the market, up to this much each
}
Config.DROPS = { -- the weekly drops: a new family comes at midnight UTC of its date ("2027-01-15"), also while the servers run. false = not planned yet
	-- the dates have to go up from line to line, or the Fake of the Day is not the same on every server
	{ family = "Teddies", date = false },
	{ family = "Cameras", date = false },
	{ family = "Watches", date = false },
	{ family = "Crowns", date = false },
	{ family = "Instruments", date = false },
	{ family = "Coins", date = false },
	{ family = "Trains", date = false },
}

return Config
