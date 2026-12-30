-- The Grand Reopening: only from the biggest shop, what goes back and what stays, and what a crown brings
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net, Fake = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net), require(script.Parent.Fake)
	local Bus, Live, Store, Forge, Profiles, Stock, Models, Shops = require(Server.Bus), require(Server.Live), require(Server.Store), require(Server.Forge), require(Server.Profiles), require(Server.Stock), require(Server.Models), require(Server.Shops)
	local Progress, Medals, Crowns = require(Server.Progress), require(Server.Medals), require(Server.Crowns)
	local C, TOP = Config.CROWNS, #Config.SHOP
	Store.memory(); Models.off = true
	local plots, news = {}, {}
	function Shops.plot(p) return plots[p.Name] end
	Bus.on("crown", function(p, n) table.insert(news, { p.Name, n }) end)
	Live.start(); Stock.start(); Progress.start(); Medals.start(); Crowns.start(); Profiles.start()
	local rng = Random.new(5)
	local function new(name, plot) local p = Fake.player(name); plots[name] = plot; Profiles.enter(p); return p end
	local function reopen(p) return Net.call("reopen", p, {}) end
	local ann = new("Ann", 1)
	local data = Profiles.get(ann)

	t.test("not before the biggest shop, and not without the coins", function()
		t.equal({ reopen(ann) }, { false, "Build the biggest shop first!" }); data.shop = TOP - 1; t.equal((reopen(ann)), false)
		data.shop = TOP; local ok, why = reopen(ann); t.equal({ ok, why }, { false, "Not enough coins!" }); t.equal({ data.shop, data.crowns }, { TOP, 0 })
		Stock.build(ann, C.price[1] * 2, "test"); t.equal((reopen(ann)), false, "nobody can buy a crown"); t.equal({ data.shop, data.crowns, Stock.builder(ann) }, { TOP, 0, C.price[1] * 2 }); t.equal(Progress.goal(ann).go ~= "upgrade" or Progress.goal(ann).have < C.price[1], true)
	end)
	t.test("back to the stall, and nothing else is lost", function()
		Stock.earn(ann, C.price[1] + 777, "test"); local coins, uids = Stock.coins(ann), {}
		data.tools.lamp, data.eye, data.rep, data.style.paints.neon = true, 900, 80, true
		for i = 1, 60 do local item = Forge.make(rng, { id = Catalog.launch[i], fake = false, wear = false }); item.at = "back"; Stock.add(ann, item); table.insert(uids, item.uid) end
		for i = 1, 16 do t.ok(Stock.move(ann, uids[i], i)); end
		for i = 61, 70 do local item = Forge.make(rng, { id = Catalog.launch[i], fake = false, wear = false }); item.at = "back"; Stock.add(ann, item); table.insert(uids, item.uid) end
		local ok, why = reopen(ann); t.ok(ok, why)
		t.equal({ data.shop, data.crowns, coins - Stock.coins(ann) }, { 1, 1, C.price[1] }); t.equal(news, { { "Ann", 1 } })
		for _, uid in uids do t.equal(Stock.get(ann, uid) and Stock.get(ann, uid).at, "back", uid) end
		t.equal({ data.tools.lamp, data.eye, data.rep, data.style.paints.neon }, { true, 900, 80, true }); t.ok(data.style.paints[C.paints[1]], "the paint of the first crown")
		t.equal(Live.shop(1):GetAttribute("Crowns"), 1); t.equal(#Fake.sent(Net, ann, "prize"), 1); t.equal(Fake.sent(Net, ann, "prize")[1].title, "CROWN 1!")
	end)
	t.test("the back room stays as big as before", function()
		local free = Stock.free(ann); local n = 0; for _ in Stock.items(ann) do n += 1 end; t.equal(free, math.max(Config.SHOP[TOP].back - n, 0))
		local bob = new("Bob", 2); t.equal(Stock.free(bob), Config.SHOP[1].back); Profiles.leave(bob); t.equal(Live.shop(2):GetAttribute("Crowns"), 0)
	end)
	t.test("again only from the biggest shop", function() t.equal({ reopen(ann) }, { false, "Build the biggest shop first!" }) end)
	t.test("each crown: everything sells for more, better customers, and an end", function()
		for n = 2, #C.price do data.shop = TOP; Stock.earn(ann, C.price[n], "test"); t.ok((reopen(ann))); t.equal(data.crowns, n); t.ok(C.price[n] > C.price[n - 1]); local q = Fake.sent(Net, ann, "prize"); t.equal({ #q, q[#q].title }, { n, "CROWN " .. n .. "!" }); t.ok(q[#q].paint or string.find(q[#q].text, 5 * n .. "%% more")) end
		data.shop = TOP; Stock.earn(ann, 5e6, "test"); t.equal({ reopen(ann) }, { false, "You have all the crowns there are!" }); t.equal(data.shop, TOP)
		for _, paint in C.paints do t.ok(data.style.paints[paint]) end
		t.equal(Rules.crownPrice(1000, 0), 1000); t.equal(Rules.crownPrice(1000, nil), 1000)
		for n = 1, #C.price do t.equal(Rules.crownPrice(1000, n), 1000 + Rules.round(1000 * C.sells * n)); t.equal(Rules.fame(1, n), math.min(1 + C.lift * n, TOP)) end
		t.equal(Rules.fame(TOP, 5), TOP)
	end)
	t.test("the saved game keeps it, and the sign shows it when he comes back", function()
		Profiles.leave(ann); t.equal(Live.shop(1):GetAttribute("Crowns"), 0); local again = Fake.player("Ann", ann.UserId); Profiles.enter(again)
		t.equal({ Profiles.get(again).crowns, Live.shop(1):GetAttribute("Crowns"), Bus.helloFor(again).me.crowns }, { #C.price, #C.price, #C.price }); t.equal(Bus.errors, 0)
	end)
	t.test("the goal on his screen", function()
		local joe = new("Joe", 3); local d = Profiles.get(joe); d.first.open, d.first.guests = true, 9; d.extra.nights = 3; d.daily = { day = Profiles.time() // 86400 }
		for _, q in Config.TOOLS do d.tools[q.id] = true end
		d.shop = 5; Stock.earn(joe, Config.SHOP[6].price, "test"); local g = Progress.goal(joe); t.equal({ g.text, g.need, g.go }, { "Get " .. Config.SHOP[6].medals .. " medals!", Config.SHOP[6].medals, "book" })
		d.shop = TOP; g = Progress.goal(joe); t.equal({ g.need, g.go }, { C.price[1], "upgrade" }); d.crowns = #C.price; d.eye = Config.RANKS[#Config.RANKS].at; g = Progress.goal(joe); t.equal(g.go, "book")
		for _, id in Catalog.launch do d.found[id] = true end; g = Progress.goal(joe); t.equal({ g.text, g.have }, { "Get all the medals!", #Catalog.launch })
	end)
end
