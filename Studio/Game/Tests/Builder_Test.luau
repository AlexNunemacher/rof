-- Builder Coins: they come from Robux and pay for shop levels, tools and paint, for nothing else. Also what the other two passes do, who may not buy them, the reward for a fake at the auction, and what the snacks bring
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	local Config, Net, Rules, Fake = require(Game.Config), require(Game.Net), require(Game.Rules), require(script.Parent.Fake)
	local list = {}
	for i, q in Config.OFFERS do q.asset = 900 + i; list[q.id] = q end
	local Bus, Clock, Forge, Profiles, Stock = require(Server.Bus), require(Server.Clock), require(Server.Forge), require(Server.Profiles), require(Server.Stock)
	require(Server.Store).memory()
	require(Server.Models).off = true
	local Shops, Extras, Offers, Desk, Deal, AuctionRun = require(Server.Shops), require(Server.Extras), require(Server.Offers), require(Server.Desk), require(Server.Deal), require(Server.AuctionRun)
	local owns, barred, people = {}, {}, {}
	function Offers.owns(p, id) return owns[p.Name] == id end
	function Offers.paid() return true end
	function Offers.policy(p) return { ArePaidRandomItemsRestricted = barred[p.Name] } end
	function Offers.find(id) for _, p in people do if p.UserId == id then return p end end return nil end
	Offers.wait = function() task.wait() end
	Clock.day, Clock.phase = 1, "Shop"
	require(Server.Live).start(); Stock.start(); Shops.start(); Extras.start(); Offers.start(1000); Desk.start(1000); Profiles.start()
	local function new(name, coins) local p = Fake.player(name); table.insert(people, p); Profiles.enter(p); for _ = 1, 12 do task.wait() end; Profiles.get(p).coins = coins or 0 return p end
	local function me(p) return Bus.helloFor(p).me end
	local bills = 0
	local function pay(p, id) bills += 1 return Offers.receipt({ PlayerId = p.UserId, ProductId = list[id].asset, PurchaseId = "b" .. bills }) end
	local function thing(o) o.id, o.wear = "boltbot", false return Forge.make(Random.new(4), o) end

	t.test("a pack brings Builder Coins, once, and no coins", function()
		local ann = new("Ann", 50)
		t.ok(pay(ann, "coins1")); t.equal({ Stock.coins(ann), Stock.builder(ann), me(ann).build }, { 50, list.coins1.build, list.coins1.build })
		bills -= 1; t.ok(pay(ann, "coins1"), "the same receipt again"); t.equal(Stock.builder(ann), list.coins1.build)
		t.ok(pay(ann, "starter")); t.ok(me(ann).extra.owns.kit, "the kit is in it"); t.equal({ Stock.builder(ann), me(ann).extra.hosts, me(ann).extra.owns.starter }, { list.coins1.build + list.starter.build, 0, true })
		t.equal({ Net.call("offer", ann, { act = "buy", id = "starter" }) }, { false, "You have it already!" })
		local was = Stock.builder(ann); Profiles.leave(ann); Profiles.enter(ann); t.equal(Stock.builder(ann), was, "saved"); Profiles.leave(ann)
	end)
	t.test("they pay for a shop level and a tool, before the other coins do. For nothing else", function()
		local ben = new("Ben", 100); Stock.build(ben, 1300, "pack")
		t.equal(Stock.budget(ben), 1400); t.no(Stock.pay(ben, 101, "customer")); t.no(Stock.hold(ben, "auction", 101)); t.no(Stock.spend(ben, 1401, "tool")); t.equal(Stock.fine(ben, 500, "accused"), 100); Stock.earn(ben, 100, "gift")
		t.ok((Net.call("upgrade", ben, {}))); t.equal({ Profiles.get(ben).shop, Stock.builder(ben), Stock.coins(ben) }, { 2, 100, 100 })
		t.ok((Net.call("tool", ben, { id = "scale" }))); t.equal({ Stock.builder(ben), Stock.coins(ben) }, { 0, 50 }, "both together")
		Stock.build(ben, 1000, "pack"); t.equal({ Net.call("snack", ben, { id = "popcorn" }) }, { false, "Not enough coins!" }); t.equal(Stock.builder(ben), 1000)
		Profiles.leave(ben)
	end)
	t.test("2x Coins: shelves and caught fakes, but not what other players pay, no gifts, and no fake that comes back", function()
		owns.Cat = list.double.asset; local cat = new("Cat"); t.ok(Offers.has(cat, "double"))
		Stock.earn(cat, 70, "shopper"); Stock.earn(cat, 30, "bounty"); t.equal({ Stock.coins(cat), Stock.builder(cat) }, { 100, 100 })
		for _, why in { "auction", "gift", "row", "daily", "rank" } do Stock.earn(cat, 10, why) end; Stock.earn(cat, 10, "shopper", true); t.equal(Stock.builder(cat), 100)
		local dan = new("Dan"); Stock.earn(dan, 70, "shopper"); t.equal(Stock.builder(dan), 0); Profiles.leave(cat); Profiles.leave(dan)
	end)
	t.test("the Shop Boss Pack: three passes that work at once", function()
		local joe = new("Joe"); t.ok(pay(joe, "boss")); Stock.earn(joe, 70, "shopper"); t.equal({ Stock.coins(joe), Stock.builder(joe), Stock.free(joe) }, { 70, 70, Config.SHOP[1].back + 20 }); t.ok(Offers.has(joe, "shoes")); Profiles.leave(joe)
	end)
	t.test("SHOW.packs = false: nobody sees or buys anything that brings Builder Coins", function()
		Config.SHOW.packs = false; local lil = new("Lil"); Bus.fire("night", lil, 1)
		for _, q in Config.OFFERS do t.equal(table.find(me(lil).extra.show, q.id) ~= nil, not q.guard and q.after ~= "sale", q.id) end
		t.equal({ Net.call("offer", lil, { act = "buy", id = "coins1" }) }, { false, "unknown" }); Config.SHOW.packs = true; Profiles.leave(lil)
	end)
	t.test("the Big Back Room has 20 more places", function()
		local eva = new("Eva"); t.equal(Stock.free(eva), Config.SHOP[1].back); Profiles.leave(eva)
		owns.Fay = list.bigback.asset; local fay = new("Fay"); t.equal(Stock.free(fay), Config.SHOP[1].back + 20); Profiles.leave(fay)
	end)
	t.test("whom Roblox does not allow paid random items: no Builder Coins on his screen, and none to buy", function()
		barred.Gus = true; local gus = new("Gus"); t.equal(me(gus).extra.show, { "bigback", "shoes", "wheel", "candy", "space", "kit", "trail" })
		for _, id in { "coins1", "coins4", "double", "starter", "boss" } do t.equal({ Net.call("offer", gus, { act = "buy", id = id }) }, { false, "unknown" }, id) end
		local hal = new("Hal"); t.equal(#me(hal).extra.show, 13); t.ok((Net.call("offer", hal, { act = "buy", id = "coins1" }))); Profiles.leave(gus); Profiles.leave(hal)
	end)
	t.test("the odds of every shop level make 100%", function()
		for level = 1, #Config.SHOP do for _, rep in { 0, 40, 100 } do
			local sum = 0; for _, q in Rules.brings(level, rep) do sum += q.part end
			t.near(sum, 1, 1e-9)
		end end
		t.near(Rules.brings(1, 37.5)[1].part, 0.8, 1e-9)
	end)

	t.test("FAKE! called at a fake: half of what a real one is worth, shared by the players who were right", function()
		local V = Rules.price("boltbot")
		local function run(item, calls, id) -- -> what everybody gets for this one, without his row
			local who, got, r = {}, {}, nil
			for i = 1, 4 do who[i] = { id = i, name = "P" .. i, spot = i, purse = 0, tests = 2 } end
			table.insert(who, { id = "bot1", name = "B", bot = true, purse = 0, tests = 0 })
			local x = AuctionRun.new({ id = "big", of = 1, people = who, rng = Random.new(2), now = 0, finish = function() end, next = function(n) return n == 1 and { item = item, seller = id } or nil end, on = function(what, data) if what == "stamp" then r = data end end })
			x:step(0.1); for i, call in calls do assert(x:call(i, call == "fake")) end
			x:call("bot1", true)
			for now = 1, 60 do if not r then x:step(now) end end
			for i = 1, 4 do got[i] = (r.coins[i] or 0) - (r.right[i] and Config.AUCTION.row[1] or 0); t.equal(x:mine(i).catch, got[i] > 0 and got[i] or nil) end
			return got
		end
		t.equal(run(thing({ fake = true, tier = "Decent" }), { "fake", "real" }), { V / 2, 0, 0, 0 }, "computer bidders take nothing of it")
		t.equal(run(thing({ fake = true, tier = "Decent" }), { "fake", "fake", "real", "fake" }), { Rules.round(V / 6), Rules.round(V / 6), 0, Rules.round(V / 6) })
		t.equal(run(thing({ fake = false }), { "fake", "real" }), { 0, 0, 0, 0 }, "a real one brings only the row")
	end)
	t.test("snacks: today and tomorrow. Lemonade makes a false accusation half as expensive", function()
		local ida = new("Ida", 1000); local function wrong()
			local was = Stock.coins(ida)
			assert(Desk.open(ida, Deal.new({ kind = "counter", item = thing({ fake = false }), tools = {}, now = 1000, rng = Random.new(1), ask = 150, low = 120 })))
			assert(Net.call("deal", ida, { act = "wrong", what = "count" })); Desk.close(ida)
			return was - Stock.coins(ida)
		end
		local full = wrong(); t.equal(full, Rules.round(Rules.price("boltbot") * Config.HAGGLE.fine))
		t.ok((Net.call("snack", ida, { id = "cup" }))); t.equal(wrong(), math.ceil(full / 2))
		Clock.day = 2; Bus.fire("phase", "Shop", 0, 2); t.ok(Extras.has(ida, "cup"), "tomorrow too"); t.ok((Net.call("snack", ida, { id = "popcorn" })))
		Clock.day = 3; Bus.fire("phase", "Shop", 0, 3); t.equal({ Extras.has(ida, "cup"), Extras.has(ida, "popcorn"), Extras.has(ida, "job") }, { false, true, false })
	end)
	t.test("no trouble", function() t.equal(Bus.errors, 0) end)
end
