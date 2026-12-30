-- The JOBS window against the real server: what it says, that it moves on while it is open, where a tap leads, and everything can be read on every screen.
-- Also the two big messages (all jobs, a prize), the number on the button of the HUD and the Grand Reopening on all screens
local Server = game:GetService("ServerScriptService").Game
local Game = game:GetService("ReplicatedStorage").Game
local Device, Walls = require(script.Parent.Device), require(script.Parent.Walls)
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules = require(Game.Config), require(Game.Catalog), require(Game.Rules)
	local Live, Bus, Stock, Progress, Shops = require(Server.Live), require(Server.Bus), require(Server.Stock), require(Server.Progress), require(Server.Shops)
	local Medals, Crowns, Jobs, Guests = require(Server.Medals), require(Server.Crowns), require(Server.Jobs), require(Server.Guests)
	local Forge, Profiles = require(Server.Forge), require(Server.Profiles)
	require(Server.Store).memory(); require(Server.Models).off = true
	local day = 20818
	function Profiles.time() return day * 86400 + 3600 end
	local d = Device.new(t, { screens = { "Stock", "Item", "Look", "Upgrade", "Jobs", "Tonight", "Wanted" }, start = { Live, Stock, Progress, Medals, Shops, Crowns, Jobs, Guests } })
	local me, Ui, State, Screens, open, press, soon, quiet = d.me, d.Ui, d.State, d.Screens, d.open, d.press, d.soon, d.quiet
	local W = Screens.get("Jobs")
	local parts, walls = W.parts, Walls.new(d)
	function State.now() return Profiles.time() end
	local function reads(text) return d.reads("Jobs", text) end
	local real, wrong = Forge.make(Random.new(1), { id = "boltbot", fake = false }), Forge.make(Random.new(1), { id = "boltbot", fake = true })
	local DO = {
		caught = function() Bus.fire("caught", me, wrong, "customer") end, sold = function() Bus.fire("sold", me, real, 10, "shopper") end, bought = function() Bus.fire("bought", me, real, 10, "customer") end,
		pointed = function() Bus.fire("pointed", me, "count") end, night = function() Bus.fire("night", me, 1) end, calls = function() Bus.fire("called", me, true, real, "lot") end, send = function() Bus.fire("stage", me, real, true) end,
		daily = function() Bus.fire("called", me, true, real, "daily") end, stall = function() Bus.fire("bought", me, real, 10, "stall") end, snack = function() Bus.fire("coins", me, 5, "snack") end, wanted = function() Bus.fire("wanted", me, real, "real", false) end,
	}
	Profiles.get(me).extra.nights = 1; Profiles.tell(me, { jobs = Bus.helloFor(me).me.jobs })
	local function mine() return Profiles.get(me).jobs end
	local function to(newday) day = newday; Jobs.step() end

	t.test("three jobs with a number each, the big one, the next prize and the guest", function()
		open("Jobs")
		for i, q in mine().list do t.ok(reads(W.words(q)), W.words(q)); t.ok(reads("0 OF " .. q.need)); t.ok(Ui.seen(parts["job" .. i].gui)) end
		t.ok(reads(W.words(mine().big))); t.ok(reads("BIG JOB OF THE WEEK")); t.ok(reads("JOB DAYS: 0")); t.ok(reads("Day " .. Config.JOBS.prizes[1].at .. ": " .. Rules.money(Config.JOBS.prizes[1].coins)))
		t.ok(reads("ALL THREE: +" .. Rules.money(Config.JOBS.pay[1] * Config.JOBS.all))); t.ok(reads("Today: something RARE")); t.ok(reads("New jobs in 23 hours. New big job in 3 days."))
		Screens.close()
	end)
	t.test("it moves on while the window is open, and all three done says so", function()
		open("Jobs"); t.equal(W.done(), 0)
		for i, q in mine().list do while not mine().list[i].done do DO[q.id]() end; soon(function() return W.done() == i end) end
		soon(function() return reads("ALL DONE! See you tomorrow!") end); t.ok(reads("JOB DAYS: 1")); t.ok(reads("DONE!")); Screens.close()
	end)
	t.test("the next day everything is new, and a paint as a prize shows its name", function()
		to(day + 1); open("Jobs"); t.equal(W.done(), 0); t.ok(reads("JOB DAYS: 1")); mine().prize = 1; mine().days = 5; Profiles.tell(me, { jobs = mine() }); soon(function() return reads("Day 7: Cherry Pop") end); Screens.close()
	end)
	t.test("the guest: today, then tomorrow", function()
		open("Jobs"); Profiles.tell(me, { guest = { n = 0, today = day } }); soon(function() return reads("Today: something RARE, and cheap!") end)
		Profiles.tell(me, { guest = { n = 2, day = day, today = day } }); soon(function() return reads("Tomorrow: something EPIC!") end)
		Profiles.tell(me, { guest = { n = 7, day = day, today = day } }); soon(function() return reads("Tomorrow: something RARE!") end); Screens.close()
	end)
	t.test("a tap on a job leads to its place, and not in the moment the window opens", function()
		local went = {}; local ask = State.ask; function State.ask(name, v) table.insert(went, { name, v and v.to }) return true end
		for i = 0, 11 do
			to(day + 1)
			for k = 1, 3 do
				table.clear(went); Screens.open("Jobs"); press(parts["job" .. k]); t.equal(Screens.now, "Jobs"); task.wait(0.32); press(parts["job" .. k]); t.ok(Screens.now ~= "Jobs", "the way is free")
				t.ok(#went == 1 or Screens.now == "Tonight" or Screens.now == "Wanted", mine().list[k].id .. " leads nowhere"); if went[1] then t.ok(table.find({ "go", "stand" }, went[1][1])) end; Screens.close()
			end
		end
		State.ask = ask
	end)
	t.test("the big messages: all jobs done, and a prize", function()
		require(game:GetService("StarterPlayer").StarterPlayerScripts.Game.Toasts).start(); quiet(); table.clear(d.big); State.set("alljobs", { coins = 180, days = 4 }); soon(function() return #d.big == 1 end); t.equal(d.big[1].title, "ALL JOBS DONE!"); t.ok(string.find(d.big[1].text, "job day 4", 1, true))
		State.set("prize", { title = "50 MEDALS!", icon = "trophy", paint = "bronze" }); soon(function() return #d.big == 2 end, "one after the other", 9); t.ok(string.find(d.big[2].text, "Bronze Medal", 1, true))
		State.set("prize", { title = "ALL ROBOTS!", icon = "guide", coins = 1000 }); soon(function() return #d.big == 3 end, "and the third", 9); t.ok(string.find(d.big[3].text, "$1,000", 1, true))
	end)
	quiet()
	for name, size in Walls.sizes do
		t.test("everything can be read and pressed on " .. name, function()
			local bad = {}; walls.screen(size)
			for i = 0, 11 do -- every job once, with the longest words and numbers
				to(day + 1); Profiles.get(me).shop = i % 2 == 0 and 10 or 1; mine().day = nil; mine().week = nil; to(day + 1)
				open("Jobs"); walls.tidy("Jobs", "jobs " .. i, bad)
				if i == 5 then for k, q in mine().list do q.done = true; q.n = q.need end; mine().big.done = true; mine().days, mine().prize = 210, #Config.JOBS.prizes; Profiles.tell(me, { jobs = mine() }); walls.tidy("Jobs", "all done", bad); mine().days, mine().prize = 0, 0 end
				if i == 6 then mine().days, mine().prize = 20, 3; Profiles.tell(me, { jobs = mine(), guest = { n = 6, day = day, today = day } }); walls.tidy("Jobs", "a paint", bad) end
				Screens.close()
			end
			local data = Profiles.get(me); data.shop = 10
			for crowns = 0, #Config.CROWNS.price do
				data.crowns = crowns; Profiles.tell(me, { shop = 10, crowns = crowns, coins = crowns % 2 == 0 and 5e6 or 1234, build = crowns >= 3 and 123456 or 0 }); open("Upgrade"); walls.tidy("Upgrade", "crown " .. crowns, bad); Screens.close()
			end
			data.crowns = 0
			for level = 5, 9 do for _, n in { {}, false } do
				local found = {}; if n == false then for _, id in Catalog.launch do found[id] = true end end
				Profiles.tell(me, { shop = level, crowns = 0, build = 0, coins = 5e6, found = found }); open("Upgrade"); walls.tidy("Upgrade", "medals " .. level, bad); Screens.close()
			end end
			t.equal(bad, {})
		end)
	end
	t.equal(Bus.errors, 0)
end
