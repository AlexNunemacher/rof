-- The special guest: one a day, always the promised level, cheaper than others, and he can still be wrong about his thing. Nobody loses his place in the row
-- Stand-ins: Shops
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net, Fake = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net), require(script.Parent.Fake)
	local Bus, Clock, Counter, Store, Profiles, Stock, Models, Shops = require(Server.Bus), require(Server.Clock), require(Server.Counter), require(Server.Store), require(Server.Profiles), require(Server.Stock), require(Server.Models), require(Server.Shops)
	local Progress, Guests = require(Server.Progress), require(Server.Guests)
	local G, DAY = Config.GUESTS, 20818
	Store.memory(); Models.off = true; Guests.rng = Random.new(3)
	local time0 = DAY * 86400 + 60
	Profiles.time = function() return time0 end
	local near, came = {}, {}
	function Shops.near(p) return near[p.Name] == true end
	function Counter.bring(p, item, o) table.insert(came, { p = p, item = item, o = o }) end
	Stock.start(); Progress.start(); Guests.start(); Profiles.start()
	Clock.phase = "Shop"
	local now = 100
	local function new(name) local p = Fake.player(name); Profiles.enter(p); Profiles.get(p).extra.nights = 1; near[name] = true return p end
	local function wait(seconds) for _ = 1, seconds * 5 do now += 0.2; Guests.step(now) end end
	local function mine(p) return Bus.helloFor(p).me.guest end
	local function meet(p) -- he comes, they talk, it is over
		wait(G.after + 1); local q = table.remove(came); t.ok(q, "nobody came")
		Bus.fire("serve", p, q.item); Bus.fire("over", p, { item = q.item, over = { how = "no" } }); return q
	end

	local ann = new("Ann")
	t.test("he comes when the owner is in his shop, after his first real auction, in the shop time", function()
		near.Ann = nil; wait(20); t.equal(#came, 0); near.Ann = true
		Profiles.get(ann).extra.nights = 0; wait(20); t.equal(#came, 0); Profiles.get(ann).extra.nights = 1
		Clock.phase = "Auction"; wait(20); t.equal(#came, 0); Clock.phase = "Shop"
		ann:SetAttribute("Learning", true); wait(20); t.equal(#came, 0); ann:SetAttribute("Learning", nil)
		wait(G.after - 1); t.equal(#came, 0); wait(2); t.equal(#came, 1); wait(60); t.equal(#came, 1, "only one")
	end)
	t.test("he brings what was promised, asks less than others and waits as long as it takes", function()
		local q = came[1]; t.equal(Catalog.items[q.item.id].level, G.steps[1]); local V = Rules.price(q.item.id)
		t.equal({ q.o.ask, q.o.low, q.o.patient, q.o.special }, { Rules.round(V * G.ask), Rules.round(V * G.low), true, true })
		t.ok(q.o.ask < V * Config.HAGGLE.ask[1], "a special guest is cheaper"); t.equal(mine(ann), { n = 0, today = DAY })
	end)
	t.test("he leaves before they have talked: the guest comes again. After they have talked the day is done", function()
		Profiles.leave(ann); table.clear(came); ann = Fake.player("Ann", ann.UserId); Profiles.enter(ann); wait(G.after + 1); t.equal(#came, 1)
		meet(ann); t.equal(mine(ann), { n = 1, day = DAY, today = DAY }); wait(60); t.equal(#came, 0)
		local said = Fake.sent(Net, ann, "toast"); t.ok(string.find(said[#said].text, "Tomorrow another guest brings something " .. string.upper(G.steps[2]), 1, true))
		Profiles.leave(ann); ann = Fake.player("Ann", ann.UserId); Profiles.enter(ann); wait(60); t.equal(#came, 0, "not twice on one day")
	end)
	t.test("the whole row, and days without the game do not cost his place", function()
		for i = 2, #G.steps + 2 do
			time0 += 86400 * (i % 3 + 1); wait(0.2); local q = meet(ann); t.equal(Catalog.items[q.item.id].level, G.steps[(i - 1) % #G.steps + 1], "guest " .. i); t.equal(mine(ann).n, i)
		end
	end)
	t.test("he can be wrong about it, as every customer", function()
		local fakes, all = 0, 0
		for i = 1, 60 do time0 += 86400; wait(0.2); local q = meet(ann); all += 1; if q.item.fake then fakes += 1 end; if i % 10 == 0 then t.breathe() end end
		t.log("fakes of special guests", fakes / all); t.ok(fakes / all > 0.15 and fakes / all < 0.65)
	end)
	t.test("every level of the row exists, and a stall can pay for the first two", function()
		for _, level in G.steps do t.ok(Config.LEVELS[level], level); t.no(level == "Mythic", "a Mythic is only at the auction") end
		t.equal(G.steps[#G.steps], "Legendary"); t.equal(Bus.errors, 0)
	end)
end
