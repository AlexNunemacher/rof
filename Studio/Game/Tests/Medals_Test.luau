-- The medals: three for every thing, each counted once, the prizes, and what a golden family is worth. The bigger shops need them
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net, Fake = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net), require(script.Parent.Fake)
	local Bus, Store, Forge, Profiles, Stock, Models = require(Server.Bus), require(Server.Store), require(Server.Forge), require(Server.Profiles), require(Server.Stock), require(Server.Models)
	local Progress, Medals = require(Server.Progress), require(Server.Medals)
	local M = Config.MEDALS
	Store.memory(); Models.off = true
	local news = {}
	Bus.on("medal", function(_, id, n) table.insert(news, { id, n }) end)
	Stock.start(); Progress.start(); Medals.start(); Profiles.start()
	local rng = Random.new(5)
	local function new(name) local p = Fake.player(name); Profiles.enter(p); return p end
	local function make(id, fake) return Forge.make(rng, { id = id, fake = fake or false, wear = false, tier = fake and "Good" or nil }) end
	local function sell(p, id, by) Bus.fire("sold", p, make(id), 10, by or "shopper") end
	local function catch(p, id) Bus.fire("caught", p, make(id, true), "customer") end
	local function has(p, id) return (Rules.medals(Profiles.get(p), id)) end
	local ann = new("Ann")
	local id = Catalog.families.Robots[1]

	t.test("found, caught, sold: three medals, each only once", function()
		local need = M.sell[Catalog.items[id].level]
		t.equal(has(ann, id), 0); sell(ann, id); t.equal(has(ann, id), 1, "sold a real one: found")
		catch(ann, id); t.equal(has(ann, id), 2); catch(ann, id); t.equal(has(ann, id), 2)
		for i = 2, need do t.equal(has(ann, id), 2); sell(ann, id) end; t.equal(has(ann, id), 3)
		t.equal(news, { { id, 2 }, { id, 3 } }); sell(ann, id); t.equal(Profiles.get(ann).medals.sold[id], need, "it stops counting"); t.equal((Rules.medalCount(Profiles.get(ann))), 3)
	end)
	t.test("a fake that he has sold is no medal, and a real one that he has insulted neither", function()
		local bob, x = new("Bob"), Catalog.families.Robots[2]
		Bus.fire("sold", bob, make(x, true), 10, "shopper"); t.equal(has(bob, x), 0)
		Bus.fire("caught", bob, make(x), "customer"); Bus.fire("called", bob, true, make(x), "lot"); Bus.fire("called", bob, false, make(x, true), "lot"); t.equal(has(bob, x), 0)
		Bus.fire("called", bob, true, make(x, true), "lot"); t.equal(has(bob, x), 1, "seen through at the auction")
		local y = Catalog.families.Robots[3]; Bus.fire("called", bob, true, make(y, true), "daily"); t.equal(has(bob, y), 1, "and at the Fake of the Day"); Profiles.leave(bob)
	end)
	t.test("a complete family brings coins once, a golden one sells better", function()
		local cid = new("Cid"); local coins = Stock.coins(cid); local all = {}
		for _, x in Catalog.families.Robots do if Catalog.items[x].launch and Catalog.items[x].level ~= "Mythic" then table.insert(all, x) end end
		for _, x in all do t.near(Progress.fair(cid, x), 1, 1e-6); sell(cid, x) end
		t.near(Progress.fair(cid, all[1]), 1 + Config.FAMILY_BONUS, 1e-6)
		local got = 0; for _, q in Fake.sent(Net, cid, "prize") do if q.title == "ALL ROBOTS!" then got += 1; t.equal(q.coins, M.found) end end; t.equal(got, 1); t.ok(Stock.coins(cid) - coins >= M.found)
		sell(cid, all[1]); t.equal(got, 1)
		for _, x in all do catch(cid, x); for _ = 1, 20 do sell(cid, x) end end
		t.ok(Rules.familyGold(Profiles.get(cid), "Robots")); t.near(Progress.fair(cid, all[1]), 1 + M.family, 1e-6)
		local gold = 0; for _, q in Fake.sent(Net, cid, "toast") do if string.find(q.text, "GOLD") then gold += 1 end end; t.equal(gold, 1); Profiles.leave(cid)
	end)
	t.test("the prizes on the way, and the last one for nearly everything", function()
		local dan = new("Dan"); local _, all = Rules.medalCount(Profiles.get(dan)); t.equal(all, #Catalog.launch * 3); t.ok(M.prizes[#M.prizes].at <= #Catalog.order * 3, "one day everybody can reach it")
		local n, send = 0, Net.send; function Net.send(p, name, q) if p == dan and name == "prize" and string.find(q.title, "MEDALS!") then n += 1 end return send(p, name, q) end -- the log of Net only keeps the last 500
		local last = 0; for i, q in M.prizes do if q.at <= all then last = i end; if q.paint then t.ok(q.at <= all, "a paint that nobody can get now") end end
		for i = 2, #M.prizes do t.ok(M.prizes[i].at > M.prizes[i - 1].at) end
		for n, x in Catalog.launch do catch(dan, x); for _ = 1, M.sell[Catalog.items[x].level] do sell(dan, x) end; if n % 20 == 0 then t.breathe() end end
		local data = Profiles.get(dan); t.equal((Rules.medalCount(data)), all); t.equal(data.medals.prize, last)
		for _, q in M.prizes do if q.paint then t.ok(data.style.paints[q.paint], q.paint) end end
		Net.send = send; t.equal(n, last, "each prize once"); Profiles.leave(dan)
	end)
	t.test("a family that his shop completed while he was away: the coins come with his first customer", function()
		local cy = new("Cy"); local data = Profiles.get(cy); local all = Catalog.families.Ducks
		for i, x in all do if i > 1 then data.found[x] = true end end
		data.left = 1; sell(cy, all[1]); data.left = nil; local coins = data.coins; t.equal(data.medals.families.Ducks, nil)
		Bus.fire("serve", cy, make(all[1])); t.equal(data.medals.families.Ducks, true); t.ok(data.coins >= coins + M.found)
		coins = data.coins; Bus.fire("serve", cy, make(all[1])); t.equal(data.coins, coins, "only once"); Profiles.leave(cy)
	end)
	t.test("it is in the saved game, also for somebody who played before there were medals", function()
		local n = has(ann, id); Profiles.leave(ann); local again = Fake.player("Ann", ann.UserId); Profiles.enter(again); t.equal(has(again, id), n)
		local data = Profiles.get(again); t.equal(Fake.secret({ data.medals }), nil); t.equal(Bus.errors, 0)
		data.medals = nil; t.equal((Rules.medalCount(data)), 1, "without the table only what he has found counts")
	end)
	t.test("how many a level needs grows, and there are enough", function()
		local before = 0
		for level, shop in Config.SHOP do if shop.medals then t.ok(shop.medals > before, level); before = shop.medals end end
		t.ok(before <= #Catalog.launch * 3 / 2, "the biggest shop must not need nearly everything")
	end)
end
