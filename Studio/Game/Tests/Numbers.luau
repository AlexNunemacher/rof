--[[
	REAL OR FAKE - round numbers for tests that count coins by hand: a Common thing is worth 100, a Rare one 400. No test, a helper.
	The real numbers of Config may change whenever the game feels too slow or too fast. The rules do not, and these tests are about the rules.

	require(script.Parent.Numbers)(Config)      as the first thing, before any module of the game is loaded
]]
local PRICES = { Common = 100, Rare = 400, Epic = 1500, Legendary = 6000, Mythic = 20000 }
return function(Config)
	for level, price in PRICES do Config.LEVELS[level].price = price end
	Config.HAGGLE.fine, Config.HAGGLE.fineLeast, Config.HAGGLE.bounty, Config.HAGGLE.bountyLeast = 0.1, 10, 0.1, 10
	Config.STALL.bounty = 0.08
	local A = Config.AUCTION
	A.catch, A.refunds, A.refundMost = 0, 3, 300
	for i, n in { 10, 20, 40, 80, 150 } do A.row[i] = n end
	Config.RESCUE.below, Config.RESCUE.gift, Config.RESCUE.backMost = 85, 100, 300
	Config.START.coins, Config.START.gift = 300, 100
	Config.DAILY.right, Config.DAILY.wrong = 150, 40
	for i, gift in { 0, 100, 400, 1500, 5000 } do Config.RANKS[i].gift = gift end
	Config.SNACK.sale = 0
end
