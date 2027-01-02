-- The Fake Book: a page for the fake of every thing, filled only when he knows that it is one. Coins, families, prizes, and the saved game
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net, Fake = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net), require(script.Parent.Fake)
	local Bus, Store, Forge, Profiles, Stock, Models = require(Server.Bus), require(Server.Store), require(Server.Forge), require(Server.Profiles), require(Server.Stock), require(Server.Models)
	local Fakes = require(Server.Fakes)
	local F = Config.FAKES
	Store.memory(); Models.off = true
	Stock.start(); Fakes.start(); Profiles.start()
	local rng = Random.new(5)
	local function new(name) local p = Fake.player(name); Profiles.enter(p); return p end
	local function make(id, fake) return Forge.make(rng, { id = id, fake = fake ~= false, wear = false, tier = fake ~= false and "Good" or nil }) end
	local function give(p, item, state) item.state = state; item.from = "customer"; return Stock.add(p, item) end
	local function pages(p) local n = 0; for _ in Profiles.get(p).fakes.got do n += 1 end return n end
	local function says(p, name) local out = {}; for _, q in Fake.sent(Net, p, name) do table.insert(out, q.text or q.title) end return out end
	local id, id2 = Catalog.families.Robots[1], Catalog.families.Robots[2]
	local name, pays = Catalog.items[id].name, F.coins[Catalog.items[id].level]

	t.test("a fake among his things: only when he knows it, and then once", function()
		local ann = new("Ann"); local coins = Stock.coins(ann)
		local item = give(ann, make(id)); t.equal({ pages(ann), says(ann, "toast"), Stock.coins(ann) - coins }, { 0, {}, 0 }, "nobody tells him that he has bought a fake")
		item.state = "fake"; Stock.touch(ann, item)
		t.equal({ pages(ann), says(ann, "toast"), Stock.coins(ann) - coins }, { 1, { "New in your Fake Book: " .. name .. "! +" .. Rules.money(pays) }, pays })
		Stock.touch(ann, item); Stock.move(ann, item.uid, "back"); give(ann, make(id), "fake"); t.equal({ pages(ann), Stock.coins(ann) - coins }, { 1, pays }, "a second one brings nothing")
		give(ann, make(id2, false), "real"); t.equal(pages(ann), 1, "a real one has no place in it")
		Profiles.leave(ann)
	end)
	t.test("its page says which mistakes he has seen, and a second fake can bring new ones", function()
		local bob = new("Bob")
		local one, two = make(id), make(id); one.fake = { tier = "Lazy", count = true }; two.fake = { tier = "Good", count = true, weight = true }
		give(bob, one, "fake"); t.equal(Profiles.get(bob).fakes.got[id], { is = true, count = true })
		give(bob, two, "fake"); t.equal(Profiles.get(bob).fakes.got[id], { is = true, count = true, weight = true }); t.equal(#says(bob, "toast"), 1)
		local all = { tier = "Lazy" }; for _, list in { Config.SEEN, Config.HIDDEN } do for _, what in list do all[what] = true end end
		one = make(id2); one.fake = all; give(bob, one, "fake"); local n = 0; for _ in Profiles.get(bob).fakes.got[id2] do n += 1 end; t.equal(n, 8, "seven mistakes and the page itself"); Profiles.leave(bob)
	end)
	t.test("not in his lesson: it comes with his next customer, and several at once are one sentence", function()
		local cat = new("Cat"); cat:SetAttribute("Learning", true); local coins = Stock.coins(cat)
		give(cat, make(id), "fake"); give(cat, make(id2), "fake"); t.equal({ pages(cat), says(cat, "toast") }, { 0, {} })
		Bus.fire("serve", cat); t.equal(pages(cat), 0, "still in his lesson"); cat:SetAttribute("Learning", nil); Bus.fire("serve", cat)
		local both = pays + F.coins[Catalog.items[id2].level]
		t.equal({ pages(cat), says(cat, "toast"), Stock.coins(cat) - coins }, { 2, { "2 new fakes in your Fake Book! +" .. Rules.money(both) }, both })
		Bus.fire("serve", cat); t.equal(#says(cat, "toast"), 1); Profiles.leave(cat)
	end)
	t.test("all fakes of a family, and the prizes on the way, each once", function()
		local dan, prizes, send = new("Dan"), {}, Net.send
		function Net.send(p, what, q) if p == dan and what == "prize" then table.insert(prizes, q) end return send(p, what, q) end
		local _, all = Rules.fakeCount(Profiles.get(dan)); t.equal(all, #Catalog.launch)
		for i, q in F.prizes do t.ok(q.at <= all and (i == 1 or q.at > F.prizes[i - 1].at), "everybody can reach it") end
		for n, x in Catalog.launch do local item = give(dan, make(x), "fake"); Stock.remove(dan, item.uid); if n % 20 == 0 then t.breathe() end end
		local data = Profiles.get(dan); t.equal({ (Rules.fakeCount(data)), data.fakes.prize }, { all, #F.prizes })
		local families, steps = 0, 0
		for _, q in prizes do if string.find(q.title, "^ALL FAKE ") then families += 1; t.equal(q.coins, F.family) else steps += 1; t.ok(string.find(q.title, " FAKES!$"), q.title) end end
		local want = 0 -- the families that are in the game now
		for _, ids in Catalog.families do for _, x in ids do if Catalog.items[x].launch and Catalog.items[x].level ~= "Mythic" then want += 1 break end end end
		t.equal({ families, steps }, { want, #F.prizes }); t.ok(want > 5)
		for _, q in F.prizes do if q.paint then t.ok(data.style.paints[q.paint], q.paint) end end
		Net.send = send; Profiles.leave(dan)
	end)
	t.test("it is in the saved game, also for somebody who played before there was a Fake Book", function()
		local eve = new("Eve"); local item = give(eve, make(id), "fake"); Profiles.leave(eve); local again = Fake.player("Eve", eve.UserId); Profiles.enter(again); t.equal(pages(again), 1)
		t.equal(Fake.secret({ Profiles.get(again).fakes }), nil, "nothing in it that his device may not know")
		Profiles.get(again).fakes = nil; Profiles.leave(again); again = Fake.player("Eve", eve.UserId); Profiles.enter(again); t.equal(pages(again), 0)
		t.ok(Stock.get(again, item.uid)); Bus.fire("serve", again); t.equal(pages(again), 1, "his trophies come into it with the next customer"); t.equal(Bus.errors, 0)
	end)
	t.test("what it brings: more than keeping it costs, less than it would bring to send him away", function()
		for level, n in F.coins do local V = ({ Common = 200, Rare = 800, Epic = 3000, Legendary = 12000, Mythic = 40000 })[level]; t.ok(n > V * Config.HAGGLE.cheap and n < V * 0.5, level) end
	end)
end
