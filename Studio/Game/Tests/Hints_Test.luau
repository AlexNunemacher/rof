-- Help after the lesson: the two arranged guests from the beginning to the end, the whole first evening, and the seven hints. When each one comes and what it shows, how long and how often, when the server hears that he knows it, and never two things at once
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
local Client = game:GetService("StarterPlayer").StarterPlayerScripts.Game
local Device, Walls, Plate = require(script.Parent.Device), require(script.Parent.Walls), require(script.Parent.Plate)

return function(t)
	local Config, Lines, Net = require(Game.Config), require(Game.Lines), require(Game.Net)
	local COACH, SAY, TELL = Config.COACH, Lines.hints, Lines.lesson
	COACH.act, COACH.think, COACH.word, COACH.stuck, COACH.life, COACH.seen, COACH.rest, COACH.calm = 0.1, 0.2, 0.02, 0.7, 2.4, 0.9, 1.5, 4 -- nobody reads here
	local me = { hints = {}, first = { guests = 2 }, stats = { days = 1 }, extra = { nights = 1 }, tools = {}, coins = 300 } -- what the server knows
	Net.handle("hint", { id = "word?" }, function(player, q)
		if q.id then me.hints[q.id] = true else table.clear(me.hints) end
		Net.send(player, "me", { hints = me.hints })
		return true
	end)
	Net.handle("stand", {}, function() return true end)
	local d = Device.new(t, { screens = { "Counter", "Auction", "Settings", "Tonight", "Results", "Open", "Tools", "Wanted" }, start = { require(Server.Stock) } })
	local Ui, State, Screens, soon = d.Ui, d.State, d.Screens, d.soon
	local walls = Walls.new(d)
	function Ui.show(x, is) x.Visible = is end
	function Ui.pop() end
	require(Client.Inspector).ready = function() return true end
	local Coach, Hud, Hints, Line = require(Client.Coach), require(Client.Hud), require(Client.Hints), require(Client.Line)
	local Counter, Auction = Screens.get("Counter"), Screens.get("Auction")
	Counter.drawer, Auction.drawer = d.drawer, d.drawer
	local at = Vector3.new(0, 500, 0) -- where he stands
	local somebody = nil -- a customer stands at his counter
	require(Client.Folk).waiting = function() return somebody end
	function Hud.where() return at end
	Hud.start(); d.Toasts.start(); Counter.start(); Auction.start(); Coach.start()
	local plate = Plate.new(d, walls)
	local bad = {} -- everything that was measured on the way

	---------------------------------------------------------------- the server, by hand
	local n = 0
	local deal, lot, mine
	local function thing(key) local m = Instance.new("Model"); m.Name = key; m.Parent = d.drawer end
	local function know(more) -- news about him
		for k, x in more do me[k] = x end
		Net.send(d.me, "me", more)
	end
	local function talk(more)
		if not deal or deal.over then
			n += 1
			deal = { kind = "counter", id = "winklo", key = "talk" .. n, ask = 80, hearts = 3, most = 3, found = {}, tried = {}, tests = {}, reward = 10, cheap = 5, say = "Hi!", mood = "normal" }
			thing(deal.key)
		end
		deal = table.clone(deal)
		for k, x in more or {} do deal[k] = x end
		State.set("deal", deal)
		soon(function() return Screens.now == "Counter" and Counter.bench.look ~= nil end, "the talk is open", 6)
	end
	local function auction(more, my) -- the big one
		if not lot or more and more.n and more.n ~= lot.n then
			local i = more and more.n or 1
			lot = { run = "big", n = i, of = 5, stage = "inspect", ends = State.now() + 60, id = "bleepo", level = "Common", calls = 0, callers = 4, small = 25, big = 50, people = {}, fooled = 1, worth = 100 }
			mine = { run = "big", n = i, tests = {}, left = 2, purse = 150, row = 0, next = 10 }
			if not d.drawer:FindFirstChild("Lot") then thing("Lot") end
		end
		lot, mine = table.clone(lot), table.clone(mine)
		for k, x in more or {} do lot[k] = x end
		for k, x in my or {} do mine[k] = x end
		State.set("lotMe", mine); State.set("lot", lot)
		soon(function() return Screens.now == "Auction" end, "the auction is open", 6)
	end
	local function street() State.set("deal", false); State.set("lot", nil); State.set("lotMe", nil); if Screens.now then Screens.close() end end
	local function item(q) State.items.x = q and { uid = "x", id = "winklo", at = "back", state = "fake", from = "customer", worth = 50 }; for k, v in q or {} do State.items.x[k] = v end; State.set("items", State.items) end
	local function reads(text, note, seconds) soon(function() return plate.text() == text end, (note or "he reads") .. ": " .. text .. ", there is: " .. plate.text(), seconds or 5) end
	local function quiet(note, seconds) soon(function() return plate.text() == "" and plate.hand == nil and plate.place == nil end, (note or "nothing is there") .. ", there is: " .. plate.text(), seconds or 4) end
	local function points(gui, side, note) soon(function() return plate.hand == gui end, note or "the hand points at " .. gui.Name, 4); t.equal(plate.side, side) end
	local function never(seconds, note) -- nothing at all for so long
		local from = os.clock()
		repeat t.no(plate.text() ~= "" or plate.hand, note .. ": " .. plate.text()); task.wait() until os.clock() - from > seconds
	end
	local function tap(bench, what) bench.guide.o.look(what) end
	local day = 0
	local function test(name, fn) -- a new day, everything is open again, and he has been here for some time
		t.test(name, function()
			street(); deal, lot, mine, at, somebody = nil, nil, nil, Vector3.new(0, 500, 0), nil
			day += 1
			State.set("day", day); State.set("phase", "Shop"); item(nil)
			know({ hints = {}, first = { guests = 2 }, stats = { days = 1 }, extra = { nights = 1 }, tools = {}, coins = 300, send = false })
			quiet(); d.quiet(); walls.screen(Walls.PHONE); Line.hold(0)
			fn()
		end)
	end

	t.test("right after the start he has time to look around. Only the bell cannot wait", function()
		State.set("day", 0); item({}); know(me); know({ extra = { nights = 0 }, stats = { days = 9 } }); State.set("phase", "Bell")
		Hints.start()
		local from = os.clock()
		points(Hud.parts.auction.gui, "left"); t.ok(os.clock() - from < 2, "at once"); State.set("phase", "Shop"); quiet()
		never(from + COACH.calm - 0.3 - os.clock(), "too early"); reads(SAY.send)
	end)

	test("somebody comes back while the bell rings: WELCOME BACK first, then the hand", function()
		State.due = true; know({ extra = { nights = 0 } }); State.set("phase", "Bell")
		never(1, "the window is about to open"); State.due = nil; points(Hud.parts.auction.gui, "left")
	end)

	---------------------------------------------------------------- the two guests
	local NO = { over = { how = "refused", price = 0, truth = "real" } }
	local HIDE = { { "offer", "tools", "fake", "hearts" }, { "offer", "tools", "hearts", "buy", "no", "send" } }
	test("the first guest: turn it, find the scratches, buy it for less", function()
		talk({ id = "skyhoopster1", tip = "worn", hide = HIDE[1] })
		local p, bench = Counter.parts, Counter.bench
		t.no(Ui.seen(p.buy.gui), "first he looks at it"); reads(SAY.worn); t.equal(Coach.parts.tab.Text.Text, "TIP")
		soon(function() return plate.side == "over" and plate.hand ~= nil end, "the hand slides over it"); plate.check("guest 1, turn", bad)
		bench.look.moved = os.clock(); soon(function() return plate.side ~= "over" end); t.equal(plate.hand, nil, "now he looks for himself"); points(p.guide.rows.worn.button.gui, "right"); t.equal(plate.text(), SAY.worn); plate.check("guest 1, scratches", bad)
		talk({ found = { worn = "scratched" }, ask = 65 }); reads("Real, but old! Now only $65. Buy it!"); t.ok(Ui.seen(p.buy.gui)); points(p.buy.gui, "left"); plate.check("guest 1, cheaper", bad)
		talk({ over = { how = "bought", price = 65, coins = -65, uid = "x1", slot = 1 } }); reads(TELL.price); points(p.normal.gui, "left"); plate.check("guest 1, price", bad)
	end)
	test("a tap on LIKE NEW? turns it too. And who has no coins left sees NO THANKS", function()
		talk({ id = "skyhoopster1", tip = "worn", hide = HIDE[1] }); reads(SAY.worn); tap(Counter.bench, "worn"); points(Counter.parts.guide.rows.worn.button.gui, "right")
		know({ coins = 20 }); talk({ found = { worn = "scratched" }, ask = 65 }); points(Counter.parts.no.gui, "left"); t.equal(plate.text(), SAY.full)
	end)
	test("BUY is never there for a moment and gone again, and after ten seconds he may buy it as it is", function()
		local seen, from = 0, os.clock()
		task.delay(0.02, talk, { id = "skyhoopster1", tip = "worn", hide = HIDE[1] })
		while os.clock() - from < 9 do if Screens.now == "Counter" and Ui.seen(Counter.parts.buy.gui) then seen += 1 end; task.wait() end
		t.equal(seen, 0); soon(function() return Ui.seen(Counter.parts.buy.gui) end, "now", 4)
		t.near(os.clock() - from, 10.3, 1)
		-- the next customer is a normal one
		talk(NO); talk(); t.ok(Ui.seen(Counter.parts.buy.gui)); quiet("it is a normal customer")
	end)
	test("the thing never comes: in the end the hand shows the line instead of an empty table, and he may buy it unseen", function()
		local Inspector = require(Client.Inspector)
		local ready, from = Inspector.ready, os.clock()
		Inspector.ready = function() return false end
		n += 1; deal = { kind = "counter", id = "skyhoopster1", key = "talk" .. n, ask = 80, hearts = 3, most = 3, found = {}, tried = {}, tests = {}, reward = 10, cheap = 5, say = "Hi!", mood = "normal", tip = "worn", hide = HIDE[1] }
		State.set("deal", deal)
		soon(function() return Screens.now == "Counter" end); reads(SAY.worn); t.no(Ui.seen(Counter.parts.buy.gui))
		soon(function() return plate.hand == Counter.parts.guide.rows.worn.button.gui end, "WRONG! of the line", 19); t.near(os.clock() - from, 16.5, 1.5); t.equal(plate.text(), SAY.worn)
		soon(function() return Ui.seen(Counter.parts.buy.gui) end, "BUY", 12); t.near(os.clock() - from, 20.3, 1.5)
		Inspector.ready = ready
	end)
	test("the second guest: the lines one after the other, the stamp, KEEP, and to the auction", function()
		item({ at = 1, state = nil }) -- something is on his shelf
		talk({ tip = "fake", hide = HIDE[2] })
		local p, bench = Counter.parts, Counter.bench
		local function row(what) return p.guide.rows[what] end
		reads(SAY.fake); t.equal(plate.hand, nil, "he shall find it himself"); plate.check("guest 2, look", bad)
		Line.hold(6); for _ = 1, 25 do t.equal(plate.text(), SAY.fake, "the plate does not blink when he presses something"); task.wait() end; Line.hold(0)
		points(row("count").gui.Tap, "above", "nothing for some seconds: the first line"); plate.check("guest 2, count", bad); t.equal(plate.text(), SAY.fake)
		tap(bench, "count"); soon(function() return plate.hand == nil end, "he looks at it"); points(row("count").button.gui, "right", "and does nothing: WRONG! of this line"); plate.check("guest 2, wrong", bad)
		tap(bench, "color"); soon(function() return plate.hand == nil end); tap(bench, "color"); points(row("color").button.gui, "right", "twice: he means it")
		t.ok(bench:idle() < COACH.stuck); talk({ tried = { color = true } }); soon(function() return plate.hand == nil end, "nothing is wrong there")
		points(row("label").gui.Tap, "above", "the next line that he has not looked at")
		for _, what in { "label", "seams", "worn" } do tap(bench, what) end; talk({ tried = { color = true, worn = true } })
		points(row("count").button.gui, "right", "he has looked at all of them: the first one that he has not tried")
		talk({ found = { count = "3 eyes" } }); points(p.fake.gui, "left"); t.equal(plate.text(), TELL.stamp); plate.check("guest 2, stamp", bad)
		talk({ stamped = true }); reads(SAY.keep); points(p.cheap.gui, "left"); plate.check("guest 2, keep", bad)
		State.items.k = { uid = "k", id = "winklo", at = "back", state = "fake", from = "customer", worth = 50 }
		talk({ over = { how = "cheap", price = 5, coins = -5, truth = "fake", uid = "k" } }); soon(function() return Ui.seen(p.tonight.gui) end); points(p.tonight.gui, "left"); t.equal(plate.text(), SAY.send); plate.check("guest 2, receipt", bad)
		know({ send = "k" }); soon(function() return plate.hand == nil end, "it is sent"); State.items.k = nil
	end)
	test("he cannot keep the fake: the hand shows SEND AWAY", function()
		talk({ tip = "fake", hide = { "offer", "tools", "hearts", "buy", "no", "cheap" }, found = { count = "3 eyes" }, stamped = true }); points(Counter.parts.send.gui, "left"); t.equal(plate.text(), "Send it away. You get $10!")
	end)
	test("he taps the plate: it goes away, and the next sentence comes as always", function()
		talk({ tip = "fake", hide = HIDE[2] }); reads(SAY.fake)
		Coach.tap(); quiet(); never(0.6, "he does not want it"); talk({ found = { count = "3 eyes" } }); points(Counter.parts.fake.gui, "left"); talk({ stamped = true }); reads(SAY.keep)
	end)
	test("during the lesson nothing of all this", function()
		d.me:SetAttribute("Learning", true)
		talk({ tip = "fake", hide = HIDE[2] }); never(1.5, "the lesson speaks"); d.me:SetAttribute("Learning", nil); reads(SAY.fake)
	end)

	---------------------------------------------------------------- the first evening
	local function begins(more) local q = { extra = { nights = 0 }, first = { guests = 0, open = true }, plot = 3, coins = 300 }; for k, x in more or {} do q[k] = x end; at = workspace.Map.Shops["Shop 3"]:FindFirstChild("OwnerSpot", true).Position; know(q) end
	local spot = workspace.Map.Shops["Shop 3"]:FindFirstChild("InspectSpot", true)
	local function ends() know({ plot = false }) end
	test("first evening: the window of his shop, then his customers one after the other", function()
		begins({ first = { guests = 0, open = false } }); never(0.6, "the window comes in a moment")
		d.open("Open", {}); points(Screens.get("Open").parts.main.gui, nil); t.equal(plate.text(), ""); Screens.close()
		know({ first = { guests = 0, open = true } }); reads(TELL.soon); t.equal(plate.place, nil); plate.check("he comes", bad)
		somebody = {}; reads(TELL.serve); soon(function() return plate.place == spot end, "the big arrow"); plate.check("serve", bad)
		talk({ tip = "fake", hide = HIDE[2] }); reads(SAY.fake); t.equal(plate.place, nil)
		somebody = nil; talk(NO); street(); know({ first = { guests = 1, open = true } }); reads(TELL.soon); ends()
	end)
	test("first evening: he sends his fake, and then he waits for the bell", function()
		begins({ first = { guests = 2, open = true } }); State.items.x = { uid = "x", id = "winklo", at = "back", state = "fake", from = "customer", worth = 50 }; State.set("items", State.items)
		reads(SAY.send); points(Hud.parts.auction.gui, "left"); plate.check("first evening, send", bad)
		d.press(Hud.parts.auction); soon(function() return Screens.now == "Tonight" end); local pile = Screens.get("Tonight").pile
		soon(function() return pile.cards.x ~= nil and plate.hand == pile.cards.x.gui end, "his fake"); t.equal(plate.text(), "")
		State.items.x.at = "auction"; State.set("items", State.items); know({ send = "x" }); soon(function() return plate.hand ~= nil and plate.hand == Screens.cross() end, "the way out")
		Screens.close(); reads(SAY.wait); t.equal({ plate.hand, plate.place }, {}); plate.check("first evening, wait", bad)
		somebody = {}; soon(function() return plate.place == spot end, "a customer"); t.equal(plate.text(), SAY.wait); know({ send = false }); item(nil); ends()
	end)
	test("first evening: every step of the auction", function()
		begins({ first = { guests = 2, open = true } }); State.set("phase", "Auction")
		auction(nil, { mine = true, lines = { "It came here on a pirate ship", "I polished it with my best sock", "This is as real as it gets" } }); local p = Auction.parts
		reads(SAY.mine); points(p.line1.gui, "left"); plate.check("first evening, my item", bad); auction({ line = "A" }); reads(SAY.shh); t.equal(plate.hand, nil); plate.check("first evening, shh", bad)
		auction({ n = 2 }, { left = 0 }); reads(SAY.call); t.equal(plate.hand, nil); reads(TELL.line); points(Auction.bench.guide.rows.count.gui.Tap, "above"); tap(Auction.bench, "count"); reads(SAY.call)
		auction(nil, { call = "real" }); reads(TELL.ready); points(p.skip.gui, "left"); plate.check("first evening, ready", bad)
		auction({ stage = "bid" }); reads(SAY.bid); points(p.bid.gui, "left"); plate.check("first evening, bid", bad)
		auction({ top = 25, topId = 1, topName = "Ann", small = 30 }, { lead = true }); reads(TELL.lead); points(p.skip.gui, "left"); plate.check("first evening, lead", bad)
		auction({ top = 30, topId = "bot1", topName = "Penny Pockets", small = 35 }, { lead = false }); reads(SAY.more); t.equal(plate.hand, nil, "nobody tells him to spend more"); plate.check("first evening, more", bad)
		auction({ small = 900 }); reads(SAY.dear); points(p.skip.gui, "left")
		know({ extra = { nights = 0, trades = false } }); reads(SAY.watch); points(p.skip.gui, "left"); plate.check("first evening, watch", bad); know({ extra = { nights = 0 } })
		auction({ n = 3, stage = "bid" }); reads(TELL.silent); auction(nil, { call = "fake" }); reads(TELL.out); points(p.skip.gui, "left"); plate.check("first evening, out", bad)
		auction({ stage = "reveal" }); quiet("the stamp"); auction({ truth = "real", said = {}, price = 30, winnerId = "bot1" }, { right = false }); points(p.next.gui, "left", "the paper has come"); t.equal(plate.text(), "")
		ends()
	end)
	test("first evening: the winners, and home", function()
		begins({ first = { guests = 2, open = true } }); State.set("phase", "Auction"); auction({ n = 5 }); reads(SAY.call)
		know({ extra = { nights = 1 } }); State.set("phase", "Results"); street(); quiet("the winners come in a moment"); never(0.5, "and still nothing")
		at += Vector3.new(0, 0, 300); d.open("Results"); points(Screens.get("Results").parts.done.gui, nil); t.equal(plate.text(), ""); Screens.close()
		reads(SAY.home); points(Hud.parts.shop.gui, "left"); plate.check("first evening, home", bad); at -= Vector3.new(0, 0, 300); reads(SAY.over); plate.check("first evening, over", bad); quiet("that was all"); ends()
	end)
	test("first evening: not for somebody who has played for days without it", function()
		begins({ first = { guests = 2, open = true }, stats = { days = 4 } }); never(1.5, "he knows his way"); ends()
	end)

	---------------------------------------------------------------- the big arrow: to a tool and to a collector
	local TOOL, WANTS = Lines.fill(SAY.buytool, { name = "Serial Book" }), Lines.fill(SAY.collector, { name = "Winklo" })
	local function leads(text, x, y, z) -- the sentence stands there, and the arrow is about here
		reads(text, nil, 8); soon(function() return plate.place ~= nil end, "the arrow"); local p = plate.place.Position
		t.ok((Vector3.new(p.X, 0, p.Z) - Vector3.new(x, 0, z)).Magnitude < y, "the arrow is at " .. tostring(p)); t.equal(plate.hand, nil)
	end
	local L = require(game:GetService("ReplicatedStorage").MarketLayout)
	local stall; for _, s in L.STALLS do if s.id == "Tools" then stall = s.cf.Position end end
	test("the arrow to the tools: when he can pay the Serial Book or the UV Lamp, and the hand on its button", function()
		know({ coins = 399 }); never(4, "he cannot pay it yet"); know({ build = 1 }); leads(TOOL, stall.X, 12, stall.Z); plate.check("the way to the tools", bad)
		t.ok(Config.TOOLS[2].price == 400 and Config.TOOLS[3].price == 1200)
		d.open("Tools", "tools"); points(Screens.get("Tools").parts.book.gui, "left"); t.equal(plate.text(), "", "in a window there is only the hand")
		know({ tools = { book = true } }); quiet("he has it"); Screens.close(); never(3.5, "nothing else to buy"); know({ coins = 1300 }); leads(Lines.fill(SAY.buytool, { name = "UV Lamp" }), stall.X, 12, stall.Z)
		know({ tools = { book = true, lamp = true } }); quiet("he has both"); know({ build = 0 })
	end)
	test("he taps it away: not again on this market day. And everything else goes first", function()
		know({ coins = 500 }); reads(TOOL, nil, 8); Coach.tap(); quiet(); never(4, "he does not want to"); day += 1; State.set("day", day); reads(TOOL, nil, 8)
		State.set("phase", "Bell"); soon(function() return plate.text() ~= TOOL end, "the bell"); State.set("phase", "Shop"); reads(TOOL, nil, 8); talk(); soon(function() return plate.text() ~= TOOL end, "a customer"); talk({ over = { how = "refused", price = 0, truth = "real" } }); street()
		know({ tools = { book = true } }); quiet()
	end)
	test("the arrow to the WANTED board: when he has what a collector looks for", function()
		local function wanted(...) State.set("wanted", { day = 20000, list = { { id = "boltbot", pays = 900 }, { id = "winklo", pays = 700, done = (...) } } }) end
		wanted(); item({ state = "new" }); leads(WANTS, L.WANTED.Position.X, 12, L.WANTED.Position.Z); plate.check("the way to the board", bad)
		item({ state = "fake", ran = true }); quiet("he knows that it is a fake"); item({ state = "new", sticker = "FAKE" }); never(3.5, "he thinks that it is one"); item({ state = "real" }); reads(WANTS, nil, 8)
		d.open("Wanted"); points(Screens.get("Wanted").parts.give2.gui, "left"); Screens.close(); reads(WANTS, nil, 8)
		wanted(true); quiet("he has brought it"); wanted(); begins({ first = { guests = 2, open = true } }); soon(function() return plate.text() ~= WANTS end, "not on his first evening"); ends(); State.set("wanted", nil)
	end)

	---------------------------------------------------------------- the seven: when, and what
	local function done(id) soon(function() return #d.wishes("hint") == 1 end, "the server hears it: " .. id); t.equal(d.wishes("hint"), { { id = id } }) end
	test("bell: on AUCTION in the street and on the purple button in a talk. Never again after his first auction", function()
		know({ extra = { nights = 0 }, hints = { call = true } }); State.set("phase", "Bell")
		points(Hud.parts.auction.gui, "left"); t.equal(plate.text(), SAY.bell); plate.check("the bell in the street", bad)
		d.open("Settings"); soon(function() return plate.hand == nil end, "he looks into a window"); Screens.close(); points(Hud.parts.auction.gui, "left")
		talk(); soon(function() return Ui.seen(Counter.parts.auction.gui) end); points(Counter.parts.auction.gui, "left"); t.equal(plate.text(), SAY.bell); plate.check("the bell at the counter", bad)
		street(); auction(); done("bell"); reads(SAY.call)
		street(); know({ hints = {}, extra = { nights = 1 } }); quiet(); never(1.5, "he knows the way")
	end)
	test("bell: a no when he is too late, and in the last thing of the evening", function()
		know({ extra = { nights = 0 } }); State.set("phase", "Results"); reads(SAY.wait); t.equal(plate.hand, nil, "it is over")
		State.set("lot", { run = "big", n = 5, of = 5, stage = "inspect", ends = 0, people = {} }); State.set("phase", "Auction"); task.wait(0.8); t.equal({ plate.text(), plate.hand }, { SAY.wait }, "nobody can come in any more")
	end)
	test("bell: the window at the end of the lesson goes first, it has a button for the auction", function()
		know({ first = { guests = 0, open = false }, extra = { nights = 0 } }); State.set("phase", "Bell"); never(1, "the window comes in a moment")
		know({ first = { guests = 0, open = true } }); points(Hud.parts.auction.gui, "left")
	end)
	test("bell: whoever has got his place there waits, nobody sends him again. Who has only walked there has none", function()
		know({ plot = 3, extra = { nights = 0 } }); at = workspace.Map.Yard["Auction yard"]["Bid stand 3"].BidSpot_3.Position + Vector3.new(0, 3, 0)
		State.set("phase", "Bell"); points(Hud.parts.auction.gui, "left"); task.wait(0.7); t.equal(plate.hand, Hud.parts.auction.gui, "the server does not know that he wants to take part")
		d.press(Hud.parts.auction); soon(function() return plate.hand == nil end, "he has got it"); reads(SAY.stay); plate.check("he waits at the stage", bad); t.equal(#d.wishes("stand"), 1)
		know({ plot = false })
	end)
	test("call: at the real auction, not for his own thing, and not when he has called", function()
		auction(nil, { mine = true, lines = { "A", "B", "C" } }); never(1, "his own thing"); d.quiet() -- the server has heard that he has found the way
		lot, mine = nil, nil; auction({ n = 2 }); reads(SAY.call); t.equal(plate.hand, nil); plate.check("call", bad); t.no(Ui.seen(Auction.parts.low.gui))
		auction(nil, { call = "fake" }); quiet(); done("call"); t.ok(Ui.seen(Auction.parts.low.gui))
	end)
	test("bid: he said REAL and can press it", function()
		auction({ stage = "bid", top = 25, topId = "bot1", topName = "Penny Pockets", small = 30 }, { call = "fake" }); never(1, "he said FAKE"); d.quiet()
		auction({ n = 2, stage = "bid", top = 25, topId = "bot1", topName = "Penny Pockets", small = 300 }, { call = "real" }); never(1, "he cannot pay that")
		know({ extra = { nights = 1, trades = false } }); auction({ small = 30 }); never(1, "Roblox does not let him buy things"); know({ extra = { nights = 1 } })
		reads(SAY.bid); points(Auction.parts.bid.gui, "left"); plate.check("bid", bad); d.quiet()
		auction({ top = 30 }, { lead = true }); quiet(); done("bid")
	end)
	test("send: a fake lies in the back room", function()
		item({}); reads(SAY.send); points(Hud.parts.auction.gui, "left"); plate.check("send", bad)
		know({ send = "x" }); quiet(); done("send")
	end)
	test("send: not a trophy, not something that may be real, not in a talk, not later than the second auction, not when he may not trade", function()
		item({ trophy = true }); never(2, "a trophy"); item({ state = "open" }); never(0.8, "it may be real"); item({ at = Config.STAND + 1 }); never(0.8, "on a show stand")
		item({}); know({ extra = { nights = 3 } }); never(0.8, "he has seen it three times"); know({ extra = { nights = 1, trades = false } }); never(0.8, "he may not"); know({ extra = { nights = 2 } }); reads(SAY.send)
		talk(); quiet("he talks now")
	end)
	test("offer: from his second day on, with a frame round the whole row", function()
		talk(); never(2, "on the first day this is too much"); know({ stats = { days = 2 } })
		reads(SAY.offer); points(Counter.parts.offer.gui, "left"); t.equal(plate.ring, Counter.parts.offers.gui); plate.check("offer", bad)
		talk({ tried = { color = true }, hearts = 2 }); task.wait(0.4); t.equal(d.wishes("hint"), {}, "a heart is gone, but that was no offer")
		talk({ hearts = 1, ask = 75 }); done("offer"); quiet()
	end)
	test("offer: a yes counts too, and with a fixed price or a mistake that he has found it does not come", function()
		know({ stats = { days = 5 } }); talk({ fixed = true }); never(2, "nothing to talk about"); talk({ fixed = false, found = { count = "3 eyes" } }); never(0.8, "he stamps it in a moment")
		talk({ found = {} }); reads(SAY.offer); talk({ over = { how = "bought", price = 70, coins = -70, uid = "x1" } }); done("offer")
	end)
	test("stall: near something that he can pay. The arrow stays over the same thing", function()
		local live = game:GetService("ReplicatedStorage"):FindFirstChild("Live")
		t.equal(live, nil, "nobody else has one here")
		live = Instance.new("Folder"); live.Name = "Live"
		local ok, err = pcall(function()
			Instance.new("Folder", live).Name = "Shops" -- as in the real one
			local stalls = Instance.new("Folder", live); stalls.Name = "Stalls"
			local toys = Instance.new("Folder", stalls); toys.Name = "Toys"
			for i, price in { 900, 60, 50 } do local q = Instance.new("Folder", toys); q.Name = tostring(i); q:SetAttribute("Id", "winklo"); q:SetAttribute("Price", price) end
			live.Parent = game:GetService("ReplicatedStorage")
			local function spot(i) return workspace.Map.Stalls["Stall Toys"]:FindFirstChild("PickSlot_" .. i) end
			at = spot(1).Position + Vector3.new(0, 0, 0.1); never(2, "on the first day he has enough to do"); know({ stats = { days = 2 } })
			at += Vector3.new(0, 20, 0); never(0.8, "too far away"); at -= Vector3.new(0, 20, 0)
			reads(SAY.stall); t.equal(plate.place, spot(2), "the first one costs too much"); t.equal(plate.up, 3.6); t.equal(plate.hand, nil); plate.check("stall", bad)
			at = spot(3).Position; task.wait(0.5); t.equal(plate.place, spot(2), "the arrow does not jump about")
			toys["2"]:SetAttribute("Sold", true); soon(function() return plate.place == spot(3) end, "somebody has bought it")
			talk({ kind = "stall", fixed = true }); done("stall"); quiet()
		end)
		live:Destroy()
		if not ok then error(err, 0) end
	end)
	test("tool: he owns one and has not used it on this thing", function()
		talk(); never(2, "he has no tool"); know({ tools = { lamp = true, scale = true } })
		reads("You have a Scale! Tap it!"); points(Counter.parts.tools.scale.gui, "below"); plate.check("tool", bad)
		talk({ tests = { weight = { is = "120 g" } } }); quiet(); done("tool")
	end)
	test("tool: the longest name", function() know({ tools = { book = true } }); talk(); reads("You have a Serial Book! Tap it!"); points(Counter.parts.tools.book.gui, "below"); plate.check("the longest tool", bad) end)

	---------------------------------------------------------------- how long and how often
	local function there() return plate.text() ~= "" or plate.hand ~= nil end
	local function gone() soon(function() return not there() end, "it goes by itself", COACH.life + 2) end
	test("a hint goes by itself, and comes only once for the same talk", function()
		know({ stats = { days = 2 } }); talk(); reads(SAY.offer)
		local from = os.clock(); gone(); t.near(os.clock() - from, COACH.life, 0.5); never(COACH.rest + 1.5, "once is enough")
		talk(NO); talk(); reads(SAY.offer, "somebody else is here")
	end)
	test("a pause between two of them, and only three in a market day", function()
		know({ stats = { days = 2 } })
		for i = 1, 3 do
			local from = os.clock()
			talk(); reads(SAY.offer, "number " .. i)
			if i > 1 then t.ok(os.clock() - from > COACH.rest - 0.3, "a pause") end
			gone(); talk(NO)
			if i == 2 then know({ hints = {} }) end -- he has asked for all of them again: only the number of the day can stop them now
		end
		talk(); never(COACH.rest + 2, "that was enough for today")
		day += 1; State.set("day", day); reads(SAY.offer, "a new day")
	end)
	test("he has only had a glimpse of it: that does not count. Three times on the screen, and the server hears it, once", function()
		know({ stats = { days = 2 } })
		for i = 1, 3 do
			talk(); reads(SAY.offer); task.wait(COACH.seen * 0.4); talk(NO); quiet()
			if i == 2 then day += 1; State.set("day", day) end
		end
		t.equal(d.wishes("hint"), {}, "he could not read it")
		for i = 1, 3 do
			day += 1; State.set("day", day); talk(); reads(SAY.offer); t.equal(d.wishes("hint"), {}); gone(); talk(NO)
		end
		done("offer"); day += 1; State.set("day", day); talk(); never(COACH.rest + 1.5, "he knows it now"); t.equal(#d.wishes("hint"), 1)
	end)
	test("TIPS AGAIN: all of them are open again. What he did before that does not count", function()
		item({}); know({ stats = { days = 2 }, hints = { offer = true, send = true, tool = true }, send = "x" }); talk(); never(2, "he knows all of it"); State.set("deal", false); Screens.close(); deal = nil
		know({ hints = {} }); task.wait(0.5); t.equal(d.wishes("hint"), {}); know({ send = false }); reads(SAY.send); know({ send = "x" }); done("send")
	end)
	test("never two: the bell throws another hint away, and messages wait until a hint has gone", function()
		item({}); know({ extra = { nights = 0 } }); reads(SAY.send)
		Net.send(d.me, "toast", { text = "News for you!", kind = "info" }); task.wait(0.5); t.equal(Ui.home:FindFirstChild("Toast", true), nil, "the message waits")
		State.set("phase", "Bell"); soon(function() return plate.text() == SAY.bell and plate.hand == Hud.parts.auction.gui end, "now or never"); t.equal(Ui.home:FindFirstChild("Toast", true), nil)
		soon(function() return Ui.home:FindFirstChild("Toast", true) ~= nil end, "and after some time the message may come too", 8); t.equal(plate.text(), SAY.bell)
	end)
	test("a message stands there: the hint waits. In the stamp nothing comes at all", function()
		d.Toasts.show({ text = "Something else", kind = "info" }); item({}); never(1.5, "one after the other"); reads(SAY.send, nil, 5)
		State.set("deal", false); street(); Line.hold(9); soon(function() return not there() end, "the stamp"); Line.hold(0)
	end)
	test("he taps a hint away: not again for the same talk", function()
		know({ stats = { days = 2 } }); talk(); reads(SAY.offer); Coach.tap(); quiet(); never(COACH.rest + 1.5, "he has read it")
	end)
	t.test("on the small phone no sentence covered a button or the thing, and every word could be read", function() t.equal(bad, {}) end)
end
