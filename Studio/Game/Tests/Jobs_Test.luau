-- The jobs: which ones come on which day, what counts, that everything is paid once and at once, and that a missed day costs nothing
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net, Fake = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net), require(script.Parent.Fake)
	local Bus, Store, Forge, Profiles, Stock, Models = require(Server.Bus), require(Server.Store), require(Server.Forge), require(Server.Profiles), require(Server.Stock), require(Server.Models)
	local Progress, Jobs = require(Server.Progress), require(Server.Jobs)
	local J, DAY = Config.JOBS, 20818 -- a Thursday
	Store.memory(); Models.off = true
	local time0 = DAY * 86400 + 60
	Profiles.time = function() return time0 end
	local barred, news = {}, {}
	function Progress.trades(p) return not barred[p.Name] end
	Bus.on("job", function(p, id, big) table.insert(news, { p.Name, id, big }) end)
	local alls = {}
	Bus.on("jobs", function(p, days) table.insert(alls, days) end)
	local earned = 0 -- only what the jobs pay. A new Eye Rank brings coins too
	Bus.on("coins", function(_, by, why) if why == "job" then earned += by end end)
	Stock.start(); Progress.start(); Jobs.start(); Profiles.start()
	local rng = Random.new(5)
	local common, rare
	for _, id in Catalog.launch do if Catalog.items[id].level == "Common" then common = common or id elseif Catalog.items[id].level == "Rare" then rare = rare or id end end
	local function new(name) local p = Fake.player(name); Profiles.enter(p); Profiles.get(p).extra.nights = 1; return p end
	local function make(id, fake) return Forge.make(rng, { id = id, fake = fake or false, wear = false, tier = fake and "Good" or nil }) end
	local real, wrong = make(common), make(common, true)
	local DO = { -- does each job once
		caught = function(p) Bus.fire("caught", p, wrong, "customer") end,
		sold = function(p) Bus.fire("sold", p, real, 10, "shopper") end,
		bought = function(p) Bus.fire("bought", p, real, 10, "customer") end,
		pointed = function(p) Bus.fire("pointed", p, "count") end,
		night = function(p) Bus.fire("night", p, 2) end,
		calls = function(p) Bus.fire("called", p, true, real, "lot") end,
		send = function(p) Bus.fire("stage", p, real, true) end,
		daily = function(p) Bus.fire("called", p, false, real, "daily") end,
		stall = function(p) Bus.fire("bought", p, real, 10, "stall") end,
		snack = function(p) Bus.fire("coins", p, 30, "snack") end,
		wanted = function(p) Bus.fire("wanted", p, real, "real", false) end,
	}
	local function mine(p) return Bus.helloFor(p).me.jobs end
	local function finish(p) for _, q in mine(p).list do while not q.done do DO[q.id](p) end end end

	t.test("three small ones every day, one of each group, and never one of yesterday", function()
		for level = 1, #Config.SHOP do
			local before = {}
			for d = DAY, DAY + 60 do
				local list, big = Jobs.of(d, level); t.equal(#list, #J.groups)
				local now = {}
				for i, q in list do
					t.no(now[q.id], "twice on one day"); t.no(before[q.id], q.id .. " two days in a row"); now[q.id] = true
					local c; for _, x in J.groups[i] do if x.id == q.id then c = x end end
					t.ok(c and q.need >= c.n[1] and q.need <= c.n[2], q.id); t.ok(DO[q.id], "nobody can test " .. q.id)
				end
				before = now; t.ok(DO[big.id]); t.ok(big.need >= 2)
			end
			t.breathe()
		end
		t.equal(#J.pay, #Config.SHOP)
		for i = 2, #J.pay do t.ok(J.pay[i] > J.pay[i - 1]) end
	end)
	t.test("everybody gets the same kinds on one day, a small shop has less to do", function()
		for d = DAY, DAY + 12 do
			local a, x = Jobs.of(d, 1); local b, y = Jobs.of(d, 10)
			for i in a do t.equal(a[i].id, b[i].id); t.ok(a[i].need <= b[i].need) end
			t.equal(x.id, y.id); t.ok(x.need < y.need)
		end
	end)
	t.test("the big one stays from Monday to Sunday", function()
		local MONDAY = DAY + 4
		for d = MONDAY, MONDAY + 6 do t.equal(select(2, Jobs.of(d, 3)), select(2, Jobs.of(MONDAY, 3))) end
		t.no(select(2, Jobs.of(MONDAY + 7, 3)).id == select(2, Jobs.of(MONDAY, 3)).id); t.no(select(2, Jobs.of(MONDAY - 1, 3)).id == select(2, Jobs.of(MONDAY, 3)).id)
	end)
	t.test("who may not trade never gets a job that needs it", function()
		for d = DAY, DAY + 30 do for _, q in Jobs.of(d, 5, false) do t.no(q.id == "send") end end
		barred.Cem = true; local cem = new("Cem")
		for _ = 1, 4 do for _, q in mine(cem).list do t.no(q.id == "send") end; time0 += 86400; Jobs.step() end
		time0 = DAY * 86400 + 60; Jobs.step(); Profiles.leave(cem)
		-- Roblox says it only after he has his list
		local dia, seen = new("Dia"), 0; local trades = Progress.trades; function Progress.trades() return nil end
		for d = 0, 5 do
			time0 = (DAY + d) * 86400 + 60; Jobs.step(); local before = table.clone(mine(dia).list)
			barred.Dia = true; Bus.fire("barred", dia); local after = mine(dia).list; t.equal(#after, 3)
			for i, q in after do t.no(q.id == "send"); t.ok(q.need > 0 and q.n == 0); if before[i].id == "send" then seen += 1 else t.equal(q.id, before[i].id) end end
		end
		t.equal(seen, 2); Progress.trades = trades; barred.Dia = nil; time0 = DAY * 86400 + 60; Jobs.step(); Profiles.leave(dia)
	end)
	t.test("who has guessed the Fake of the Day before he gets his first jobs does not get that one", function()
		for d = 0, 7 do
			time0 = (DAY + d) * 86400 + 60; Jobs.step(); local p = Fake.player("New" .. d); Profiles.enter(p); local data = Profiles.get(p)
			data.daily = { day = DAY + d, fake = true, right = true }; data.extra.nights = 1; for _, q in mine(p).list do t.no(q.id == "daily") end; Profiles.leave(p)
		end
		time0 = DAY * 86400 + 60; Jobs.step()
	end)

	local ann = new("Ann")
	t.test("he is paid in the moment it is done, and only once", function()
		local own = mine(ann); t.equal({ own.day, own.days, own.pay }, { DAY, 0, J.pay[1] })
		local q, coins, eye = own.list[1], Stock.coins(ann), Profiles.get(ann).eye
		for i = 1, q.need do t.equal(Stock.coins(ann), coins, "too early"); t.equal(mine(ann).list[1].n, i - 1); DO[q.id](ann) end
		t.equal({ Stock.coins(ann) - coins, Profiles.get(ann).eye - eye }, { J.pay[1], J.eye }); t.ok(mine(ann).list[1].done); t.equal(news[1], { "Ann", q.id, false })
		DO[q.id](ann); t.equal(Stock.coins(ann) - coins, J.pay[1], "paid twice"); t.equal(mine(ann).list[1].n, q.need)
	end)
	t.test("all three: more coins and a job day", function()
		local open = 0; earned = 0
		for _, q in mine(ann).list do if not q.done then open += 1 end end
		finish(ann); t.equal(earned, J.pay[1] * (open + J.all)); t.equal({ mine(ann).days, alls }, { 1, { 1 } })
		t.equal(#Fake.sent(Net, ann, "alljobs"), 1); t.equal(Fake.sent(Net, ann, "alljobs")[1], { coins = J.pay[1] * J.all, days = 1 })
		finish(ann); for _, q in mine(ann).list do DO[q.id](ann) end; t.equal(mine(ann).days, 1, "one day counts once")
	end)
	t.test("new ones at midnight while he plays, and a day away costs nothing", function()
		time0 += 86400; Jobs.step(); local own = mine(ann); t.equal({ own.day, own.days }, { DAY + 1, 1 })
		for _, q in own.list do t.equal({ q.n, q.done }, { 0, nil }) end
		time0 += 9 * 86400; Jobs.step(); t.equal(mine(ann).days, 1); finish(ann); t.equal(mine(ann).days, 2)
	end)
	t.test("the prizes for job days: coins, or a paint that nobody can buy", function()
		local paint, coins; for _, q in J.prizes do if q.paint then paint = paint or q else coins = coins or q end end
		while mine(ann).days < paint.at do time0 += 86400; Jobs.step(); finish(ann) end
		t.equal(mine(ann).prize, table.find(J.prizes, paint)); t.ok(Profiles.get(ann).style.paints[paint.paint])
		local sent = Fake.sent(Net, ann, "prize"); t.equal(#sent, table.find(J.prizes, paint)); t.equal(sent[1].coins, coins.coins); t.equal(sent[#sent].paint, paint.paint)
		for i = 2, #J.prizes do t.ok(J.prizes[i].at > J.prizes[i - 1].at) end
	end)
	t.test("the big job of the week", function()
		time0 = (DAY + 4 + 7 * 60) * 86400 + 60; Jobs.step(); local own = mine(ann); local pay = own.big.pay; t.equal(pay, J.pay[1] * J.week); table.clear(news)
		for _ = 1, 100 do if mine(ann).big.done then break end DO[own.big.id](ann) end
		t.ok(mine(ann).big.done); local n = 0; for _, q in news do if q[3] then n += 1 end end; t.equal(n, 1)
	end)
	t.test("what does not count: the lesson, a fake that comes back, a wrong call", function()
		local bob = new("Bob"); local function sum() local own, n = mine(bob), 0; for _, q in own.list do n += q.n end return n + own.big.n end
		for i = 0, 11 do
			time0 += 86400; Jobs.step(); local before = sum()
			bob:SetAttribute("Learning", true); for _, fn in DO do fn(bob) end; t.equal(sum(), before, "in the lesson"); bob:SetAttribute("Learning", nil)
			Bus.fire("sold", bob, wrong, 10, "shopper"); Bus.fire("called", bob, false, real, "lot"); Bus.fire("wanted", bob, wrong, "fake", false); t.equal(sum(), before)
			Bus.fire("sold", bob, real, 10, "auction"); Bus.fire("bought", bob, real, 10, "auction"); Bus.fire("coins", bob, 5, "upgrade"); t.equal(sum(), before)
		end
		Profiles.leave(bob)
	end)
	t.test("the amounts stay as they were in the morning when he builds a bigger shop", function()
		local cid = new("Cid"); local need = {}; for i, q in mine(cid).list do need[i] = q.need end
		Profiles.get(cid).shop = 9; Bus.fire("level", cid, 9); for i, q in mine(cid).list do t.equal(q.need, need[i]) end; t.equal(mine(cid).pay, J.pay[1])
		time0 += 86400; Jobs.step(); t.equal(mine(cid).pay, J.pay[9])
	end)
	t.test("it is in the saved game", function()
		local dan = new("Dan"); DO[mine(dan).list[1].id](dan); local n = mine(dan).list[1].n; Profiles.leave(dan)
		local again = Fake.player("Dan", dan.UserId); Profiles.enter(again); t.equal(mine(again).list[1].n, n); t.ok(n > 0)
		t.equal(Fake.secret(mine(again)), nil); t.equal(Bus.errors, 0)
	end)
	t.test("they begin after his first real auction, or on his third market day", function()
		local eve = Fake.player("Eve"); Profiles.enter(eve); t.equal(mine(eve), nil); for _, fn in DO do fn(eve) end; t.equal(Profiles.get(eve).jobs.day, nil); t.equal(Fake.sent(Net, eve, "alljobs"), {})
		Profiles.get(eve).extra.nights = 1; Bus.fire("night", eve, 1); t.ok(mine(eve)); local told = false; for _, q in Fake.sent(Net, eve, "toast") do told = told or string.find(q.text, "NEW: three JOBS") ~= nil end; t.ok(told); Profiles.leave(eve)
		local fay = Fake.player("Fay"); Profiles.enter(fay); Profiles.get(fay).stats.days = J.from; t.ok(mine(fay)); Profiles.leave(fay)
	end)
	t.test("every job has words a child can read", function()
		for _, group in { J.groups[1], J.groups[2], J.groups[3], J.big } do for _, q in group do
			t.ok(#q.one <= 42 and #q.many <= 44, q.id); t.ok(string.find(q.many, "%%d") and not string.find(q.one, "%%d")); t.ok(q.icon)
		end end
	end)
end
