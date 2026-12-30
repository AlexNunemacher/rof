-- The WANTED board against the real server: what he can hand in, the question before it, what the collector says, and everything can be read on a phone
local Server = game:GetService("ServerScriptService").Game
local Game = game:GetService("ReplicatedStorage").Game
local Device, Walls = require(script.Parent.Device), require(script.Parent.Walls)
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net)
	local Live, Stock, Progress, Shops, Offers, Wanted = require(Server.Live), require(Server.Stock), require(Server.Progress), require(Server.Shops), require(Server.Offers), require(Server.Wanted)
	local Forge, Profiles = require(Server.Forge), require(Server.Profiles)
	require(Server.Store).memory(); require(Server.Models).off = true
	function Offers.policy() return {} end
	local d = Device.new(t, { screens = { "Stock", "Item", "Look", "Wanted" }, start = { Live, Stock, Progress, Shops, Wanted } })
	local me, Ui, State, Screens, open, press, soon, said, quiet = d.me, d.Ui, d.State, d.Screens, d.open, d.press, d.soon, d.said, d.quiet
	local W, rng = Screens.get("Wanted"), Random.new(4)
	local parts, walls = W.parts, Walls.new(d)
	local function reads(text) return d.reads("Wanted", text) end
	local function word(name) return parts[name].label.Text end
	local function give(id, o, more) local q = table.clone(o); q.id = id; local item = Forge.make(rng, q); for k, v in more or {} do item[k] = v end; item.at = "back"; Stock.add(me, item) return item end
	local REAL, FAKE = { fake = false, wear = false }, { fake = true, tier = "Good" }
	local list = State.wanted.list

	t.test("four posters with name, price and one button each. A gray one says why", function()
		open("Wanted"); for i, q in list do t.ok(reads(Catalog.items[q.id].name), q.id); t.ok(reads(Rules.money(q.pays))); t.equal(word("give" .. i), "FIND IT!"); t.no(parts["give" .. i].on) end
		t.ok(reads("MOST WANTED")); t.ok(reads("New ones in ")); press(parts.give1); t.ok(said("You do not have this one yet!")); t.equal(d.wishes("wanted"), {}); Screens.close()
	end)
	t.test("a real one: he is asked, and the collector pays", function()
		local item, coins = give(list[1].id, REAL), Stock.coins(me); quiet()
		open("Wanted"); t.equal(word("give1"), "HAND IN"); t.ok(reads("you have 1")); press(parts.give1); t.ok(reads("ARE YOU SURE?")); t.ok(reads("You have no note on it.")); t.no(Ui.seen(parts.next.gui), "there is only one")
		press(parts.give); t.equal(d.wishes("wanted"), {}, "the press that opened the question"); task.wait(0.32); press(parts.give); soon(function() return reads("IT IS REAL!") end); t.ok(require(game:GetService("StarterPlayer").StarterPlayerScripts.Game.Line).quiet(), "no message over these words"); t.equal(d.wishes("wanted"), { { uid = item.uid } })
		t.ok(reads("+" .. Rules.money(list[1].pays))); t.equal(Stock.coins(me) - coins, list[1].pays); t.equal(d.sound, "win"); t.no(Ui.seen(parts.give.gui))
		task.wait(0.32); press(parts.done); t.equal(word("give1"), "DONE!"); press(parts.give1); t.no(reads("ARE YOU SURE?")); Screens.close()
	end)
	t.test("two of them: what he takes for real comes first, and he can go through them", function()
		local bad = give(list[2].id, FAKE, { sticker = "FAKE" }); local good = give(list[2].id, REAL, { sticker = "REAL" }); quiet()
		open("Wanted"); press(parts.give2); t.ok(reads("Your note says: REAL")); task.wait(0.32); press(parts.next); t.ok(reads("Your note says: FAKE")); press(parts.next); t.ok(reads("Your note says: REAL")); press(parts.next)
		press(parts.give); soon(function() return reads("IT IS A FAKE!") end); t.ok(reads("people") or reads("Look closely next time!")); t.equal(d.sound, "bad"); t.equal(Stock.get(me, bad.uid).state, "fake")
		task.wait(0.32); press(parts.done); t.equal(word("give2"), "HAND IN", "the poster still waits"); t.ok(reads("you have 1")); task.wait(0.32); press(parts.give2); task.wait(0.32); press(parts.give); soon(function() return reads("IT IS REAL!") end); t.equal(Stock.get(me, good.uid), nil); Screens.close()
	end)
	t.test("a Factory Error, a thing that is gone meanwhile, and no answer", function()
		give(list[3].id, { odd = Config.SEEN[1] }); open("Wanted"); press(parts.give3); task.wait(0.32); press(parts.give); soon(function() return reads("FACTORY ERROR!") end); t.ok(reads("keep it")); Screens.close()
		local item = give(list[4].id, REAL); open("Wanted"); press(parts.give4); t.ok(reads("ARE YOU SURE?")); Stock.remove(me, item.uid); soon(function() return not reads("ARE YOU SURE?") end, "back to the board"); Screens.close()
		give(list[4].id, REAL); local ask = Net.ask; open("Wanted"); press(parts.give4); task.wait(0.32); function Net.ask() return false, "offline" end; press(parts.give); Net.ask = ask; soon(function() return not reads("ARE YOU SURE?") end); t.ok(said("No answer")); t.equal(word("give4"), "HAND IN"); Screens.close()
	end)
	t.test("one press is one wish, also when the answer takes long, and BACK leads back", function()
		quiet(); open("Wanted"); press(parts.give4); task.wait(0.32); press(parts.back); t.ok(reads("MOST WANTED")); task.wait(0.32); press(parts.give4); task.wait(0.32)
		d.slow = true; press(parts.give); press(parts.give); press(parts.back); t.equal(#d.wishes("wanted"), 1); d.slow = false; soon(function() return reads("IT IS REAL!") end); Screens.close()
	end)
	t.test("midnight while the question stands there: never another thing than the one he has seen", function()
		local old = State.wanted; local a, b = give("boltbot", REAL), give("winklo", REAL)
		State.set("wanted", { day = 1, list = { { id = "boltbot", pays = 150 } } }); open("Wanted"); press(parts.give1); t.ok(reads("ARE YOU SURE?")); quiet()
		State.set("wanted", { day = 2, list = { { id = "winklo", pays = 90 } } }); t.no(reads("ARE YOU SURE?")); t.no(Ui.seen(parts.give.gui)); t.equal(d.wishes("wanted"), {}); Screens.close()
		State.set("wanted", old); Stock.remove(me, a.uid); Stock.remove(me, b.uid)
	end)
	t.test("until when: new ones at midnight, the big one on Monday", function()
		local now = State.now; local MONDAY = 20822 * 86400
		function State.now() return MONDAY - 3600 end; t.equal({ W.left(20821), W.left(20821, true) }, { 3600, 3600 })
		function State.now() return MONDAY + 60 end; t.equal({ W.left(20822), W.left(20822, true) }, { 86340, 7 * 86400 - 60 }); State.now = now
	end)
	t.test("at his counter he hears that this one is wanted, once for each customer", function()
		local free; State.set("wanted", { day = 1, list = { { id = "boltbot", pays = 150 }, { id = "winklo", pays = 90, done = true } } })
		W.start(); quiet(); State.set("deal", { key = "k1", id = "boltbot" }); State.set("deal", { key = "k1", id = "boltbot", n = 2 }); t.ok(said("A collector pays " .. Rules.money(150))); t.equal(#d.told, 1)
		quiet(); State.set("deal", { key = "k2", id = "winklo" }); State.set("deal", { key = "k3", id = "aibark" }); State.set("deal", { key = "k4", id = "boltbot", over = "no" }); t.equal(d.told, {}); State.set("deal", false); t.equal(free, nil)
	end)

	task.wait(0.4)
	function Ui.show(x, is) x.Visible = is end
	local names = {} -- the longest names of each level
	for i, q in Config.WANTED do if type(i) == "number" then for _, id in Catalog.launch do local item = Catalog.items[id]; if item.level == q.level and (not names[i] or #item.name > #Catalog.items[names[i]].name) then names[i] = id end end end end
	for name, size in Walls.sizes do
		t.test("everything can be read and pressed on " .. name, function()
			local bad = {}
			walls.screen(size)
			for _, done in { false, true } do
				local all = {}; for i, id in names do all[i] = { id = id, pays = Rules.price(id) * 2, week = i == 4, done = done } end
				State.items = { a = { uid = "a", id = names[2], at = "back", state = "open" }, b = { uid = "b", id = names[2], at = 1, state = "open", sticker = "REAL" } }
				State.set("wanted", { day = math.floor(State.now() / 86400), list = all }); Screens.open("Wanted"); task.wait(); task.wait(); walls.tidy("Wanted", "board", bad)
				if not done then task.wait(0.3); press(parts.give2); task.wait(); task.wait(); walls.tidy("Wanted", "the question", bad) end
				Screens.close()
			end
			t.equal(bad, {})
		end)
	end
	t.test("no message told him more than he may know", function() t.equal(d.secret, nil) end)
end
