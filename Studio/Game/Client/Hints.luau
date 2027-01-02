--[[
	REAL OR FAKE - help in the moment, after the lesson: one short sentence, or only the hand. Coach shows it, all words stand in Shared/Lines.

	THE TWO GUESTS   the arranged customers after the lesson. Their talk says what it is there for (view.tip), and the help goes along with it from the beginning to the end, every time.
	THE FIRST EVENING      from the window YOUR SHOP IS OPEN to the end of his first real auction somebody always says what comes next: serve, send the fake, wait for the bell, go there, every step of the auction,
	                 and home again. As long as it lasts the bell, the call, the bid and SEND of the seven belong to it. Whoever has not been at an auction after some market days hears only the seven.
	THE SEVEN        Config.HINTS, the first one goes first. Each one comes when he needs it for the first time, and the server remembers that he knows it (State.me.hints, wish "hint"):
	                 he has done it himself, or it was on the screen three times (Config.COACH).
	                 bell, call and bid are now or never: they come at once and throw another hint away. All others are rare: a pause between them, only a few in a market day, none right at the start.
	                 Each comes once for its occasion: this day, this talk, this thing at the auction.
	THE WAY THERE    after his first evening, in the shop time: the big arrow leads him to the WANTED board when a collector looks for something that he has, and to the tools when he can pay the Serial Book or
	                 the UV Lamp. In that window the hand shows the button. It is there until he has done it, he taps the sentence away, or it has led him for WAY seconds of this market day. Everything else goes first.

	SETTINGS has a button TIPS AGAIN: then State.me.hints is empty, and everything begins anew.

	Hints.start()
]]
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Game = ReplicatedStorage:WaitForChild("Game")
local Config, Rules, Lines = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules")), require(Game:WaitForChild("Lines"))
local Folder = script.Parent
local Ui, State, Screens, Line, Coach, Hud = require(Folder.Ui), require(Folder.State), require(Folder.Screens), require(Folder.Line), require(Folder.Coach), require(Folder.Hud)
local Counter, Auction, Folk, Wanted = require(Folder.CounterScreen), require(Folder.AuctionScreen), require(Folder.Folk), require(Folder.WantedScreen)
local Catalog, Layout = require(Game:WaitForChild("Catalog")), require(ReplicatedStorage:WaitForChild("MarketLayout"))
local Hints = {}
local COACH, SAY, TELL = Config.COACH, Lines.hints, Lines.lesson
local EVERY = 0.2 -- seconds between two looks
local BLIND = 10 -- seconds: so long BUY waits until he has found the scratches of the first guest. Then he may buy it as it is
local NIGHTS, DAYS = 2, 2 -- up to so many auctions we help him to send something. From this market day on he may hear about offers and stalls
local NEAR, OVER = 14, 3.6 -- studs: so near he is at a stall, and so high over a thing stands the arrow
local GUESTS, FEW = 2, 3 -- so many customers are arranged for him, and so many market days his first evening may last
local ROWS = { "count", "color", "label", "seams", "worn" } -- the lines of the Guidebook from top to bottom

local shut -- the key of the hint that he has tapped away. Nothing until something else has to be said
local function o(key, text, ui, side, more) -- one thing for Coach
	local q = more or {}
	q.key, q.text, q.ui, q.side = key, text, ui, side
	return q
end

---------------------------------------------------------------- the two guests
local talk = {} -- what we remember of this talk: { key, born = when it began, since = when the thing was there, asked = so often he had tapped each line, last = the last one }
local function follow(v, bench) -- which line has he tapped last?
	if talk.key ~= v.key then talk = { key = v.key, asked = {}, born = os.clock() } end
	if not talk.since and (bench.look or os.clock() - talk.born > BLIND) then talk.since = os.clock() end -- whatever keeps the thing away, he must not wait for BUY for ever
	for what, n in bench.asked do
		if n ~= talk.asked[what] then talk.last = what end
	end
	talk.asked = table.clone(bench.asked)
end
local function mistake(v) for what in v.found do if what ~= "worn" then return true end end return false end
local function worn(v, p, bench) -- a real shoe with scratches: find them, and it gets cheaper
	if v.over then return Ui.seen(p.normal.gui) and o("price", TELL.price, p.normal.gui, "left") or nil end
	if not v.found.worn then
		if (bench.look or not talk.since) and not bench:turned() and not bench.asked.worn then return o("turn", SAY.worn, nil, "over") end -- a tap on that line turns it once around too. When there is nothing to turn he presses the line
		return o("scratches", SAY.worn, bench.guide.rows.worn.button.gui, "right", { think = true })
	elseif p.buy.on then return o("cheaper", Lines.fill(SAY.cheaper, { price = Rules.money(v.ask) }), p.buy.gui, "left") end
	return o("poor", SAY.full, p.no.gui, "left") -- he has spent his coins, or his back room is full
end
local function fake(v, p, bench) -- a fake with one mistake: find it, keep it, send it to the auction
	if v.over then return p.tonight and Ui.seen(p.tonight.gui) and o("tonight", SAY.send, p.tonight.gui, "left") or nil end
	if v.stamped then
		local may = (State.me.extra or {}).trades ~= false and v.cheap and v.cheap <= (State.me.coins or 0) and not v.full and not (v.hide and table.find(v.hide, "cheap")) -- not "can he see the button": the stamp falls first, and for that second he read the wrong sentence
		if may then return o("keep", SAY.keep, p.cheap.gui, "left") end
		return o("send", Lines.fill(TELL.send, { price = Rules.money(v.reward) }), p.send.gui, "left")
	elseif mistake(v) then return o("stamp", TELL.stamp, p.fake.gui, "left") end
	-- this device does not know which line is wrong. The hand goes from one to the next, and to WRONG! only where he has looked himself
	local rows, last, stuck = bench.guide.rows, talk.last, bench:idle() > COACH.stuck
	local function wrong(what) return o("wrong " .. what, SAY.fake, rows[what].button.gui, "right") end
	if last and not v.tried[last] and (bench.asked[last] > 1 or stuck) then return wrong(last) end
	if stuck then
		for _, what in ROWS do if not bench.asked[what] then return o("line " .. what, SAY.fake, rows[what].gui.Tap, "above") end end
		for _, what in ROWS do if not v.tried[what] then return wrong(what) end end
	end
	return o("fake", SAY.fake)
end
local function guest() -- -> what to show in this talk, nil = nothing
	local v, p, bench = State.deal, Counter.parts, Counter.bench
	local mine = v and v.tip and Screens.now == "Counter" and p.next and bench.key == v.key -- p.next: the screen is built
	if mine then follow(v, bench) end
	local late = v and talk.key == v.key and talk.since and os.clock() - talk.since > BLIND
	Counter.wait(v and v.tip == "worn" and not v.over and not v.found.worn and not late and { "buy" } or nil) -- first the scratches, then the price. Also before the screen opens, or BUY would be there for a moment
	return mine and (v.tip == "worn" and worn or fake)(v, p, bench) or nil
end

---------------------------------------------------------------- the seven
local function extra() return State.me.extra or {} end
local function nights() return extra().nights or 0 end
local function days() return State.me.stats and State.me.stats.days or 0 end
local function trades() return extra().trades ~= false end
local function big() -- the thing of the big auction and my part of it
	local lot, mine = State.lot, State.lotMe
	if lot and mine and mine.run ~= "practice" and mine.run == lot.run and mine.n == lot.n then return lot, mine end
	return nil
end
local function show() -- the same, but not my own thing
	local lot, mine = big()
	if lot and not mine.mine then return lot, mine end
	return nil
end
local function counter() -- a normal talk at my counter, and nobody is caught
	local v = State.deal
	if v and v.kind == "counter" and Screens.now == "Counter" and Counter.bench.key == v.key and Counter.bench.look and not (v.tip or v.only or v.stamped or v.over or mistake(v)) then return v end
	return nil
end
local aim -- { the thing on the stall, its marker }
local function goods() -- the nearest thing on a stall that he can pay. The same one as long as he is near it, or the arrow would jump about
	local at, live, map = Hud.where(), ReplicatedStorage:FindFirstChild("Live"), workspace:FindFirstChild("Map")
	if not (at and live and map) then return nil end
	local function far(q, spot)
		local fine = q.Parent and q:GetAttribute("Id") and not q:GetAttribute("Sold") and (q:GetAttribute("Price") or 0) <= (State.me.coins or 0)
		return fine and (spot.Position - at).Magnitude or math.huge
	end
	if aim and far(aim[1], aim[2]) < NEAR then return aim[2] end
	aim = nil
	local best = NEAR
	for _, s in live.Stalls:GetChildren() do
		local stall = map.Stalls:FindFirstChild("Stall " .. s.Name)
		for _, q in s:GetChildren() do
			local spot = stall and stall:FindFirstChild("PickSlot_" .. q.Name)
			local d = spot and far(q, spot) or best
			if d < best then best, aim = d, { q, spot } end
		end
	end
	return aim and aim[2]
end
local offered = false -- he has made an offer
local function tool() -- the first one that he owns
	for _, q in Config.TOOLS do if State.me.tools and State.me.tools[q.id] then return q end end
	return nil
end
local SEVEN = { -- now = now or never.  is() -> what to show and for which occasion, nil = not now.  done() -> bool: he does it
	bell = { now = true, is = function()
		local first = State.me.first
		if State.lotMe or State.due or Hud.waits() or nights() > 0 or not State.stage() or first and first.open == false then return nil end -- first.open: the window at the end of the lesson goes first, it has a button for the auction. due: WELCOME BACK goes first too, and it could not open as long as this hint stands there
		if not Screens.now then return o("bell", SAY.bell, Hud.parts.auction.gui, "left"), "street" .. State.day end
		local b = Counter.parts.auction
		if Screens.now == "Counter" and b and b.gui.Visible then return o("bell at the counter", SAY.bell, b.gui, "left"), "talk" .. State.day end
		return nil
	end, done = function() return State.lotMe ~= nil and State.lotMe.run ~= "practice" end },
	call = { now = true, is = function()
		local lot, mine = show()
		if lot and lot.stage == "inspect" and not mine.call and Screens.now == "Auction" then return o("call", SAY.call), State.day .. "/" .. lot.n end
		return nil
	end, done = function() local lot, mine = show(); return lot ~= nil and mine.call ~= nil end },
	bid = { now = true, is = function()
		local lot, mine = show()
		local b = Auction.parts.bid
		if lot and lot.stage == "bid" and mine.call == "real" and trades() and Screens.now == "Auction" and b.on then return o("bid", SAY.bid, b.gui, "left"), State.day .. "/" .. lot.n end
		return nil
	end, done = function() local lot, mine = show(); return lot ~= nil and mine.lead == true end },
	send = { is = function()
		if Screens.now or State.phase ~= "Shop" or State.me.send or nights() > NIGHTS or not trades() or not Ui.seen(Hud.parts.auction.gui) then return nil end
		for _, item in State.items do if item.state == "fake" and Rules.sendable(item) then return o("send", SAY.send, Hud.parts.auction.gui, "left"), State.day end end
		return nil
	end, done = function() return State.me.send ~= nil end },
	offer = { is = function()
		local v, p = days() >= DAYS and counter(), Counter.parts
		if v and not v.fixed and Ui.seen(p.offers.gui) and p.offer.on then return o("offer", SAY.offer, p.offer.gui, "left", { ring = p.offers.gui }), v.key end
		return nil
	end, done = function() return offered end },
	stall = { is = function()
		local place = not Screens.now and days() >= DAYS and goods()
		if place then return o("stall", SAY.stall, nil, nil, { world = place, up = OVER }), State.day end
		return nil
	end, done = function() return State.deal and State.deal.kind == "stall" or false end },
	tool = { is = function()
		local v, q = counter(), tool()
		local b = v and q and not next(v.tests) and Counter.parts.tools[q.id]
		if b and Ui.seen(b.gui) then return o("tool", Lines.fill(SAY.tool, { name = q.name }), b.gui, "below"), v.key end
		return nil
	end, done = function() return State.deal and next(State.deal.tests) ~= nil or false end },
}

---------------------------------------------------------------- the first evening
local FIRST = { bell = true, call = true, bid = true, send = true } -- these of the seven belong to it
local path -- nil = he has not been at the stage yet. "show" = he is there. "won" = he has seen the winners. A number = since then he only has to go home
local led = {} -- [number of the thing] = he was the highest bidder
local told, since = nil, 0 -- the key of it that stood there at the last look, and since when
local function early() return path ~= nil or State.me.first ~= nil and State.me.extra ~= nil and nights() == 0 and days() <= FEW end
local function stage(lot, mine) -- every step of his first real auction
	local p, bench, n = Auction.parts, Auction.bench, lot.n
	if Screens.now ~= "Auction" or not p.skip or lot.stage == "thief" then return nil end -- the pigeon: the big words say it all
	local function hand(key, text, ui, more) return o(key .. n, text, ui, ui and "left", more) end
	if lot.stage == "reveal" then return Ui.seen(p.next.gui) and not mine.skip and hand("sheet", nil, p.next.gui, { wait = Coach.reads(p.next.gui.Parent) }) or nil end
	if mine.mine then return lot.stage == "inspect" and not lot.line and Ui.seen(p.line1.gui) and hand("own", SAY.mine, p.line1.gui) or hand("shh", SAY.shh) end
	led[n] = led[n] or mine.lead or nil
	if mine.skip then return not Auction.alone() and hand("others", SAY.others) or nil end -- he has decided
	if lot.stage == "bid" then
		if mine.lead then return hand("lead", TELL.lead, p.skip.gui) end
		if mine.call ~= "real" then return hand("out", mine.call and TELL.out or TELL.silent, p.skip.gui) end
		if not trades() then return hand("watch", SAY.watch, p.skip.gui) end
		if not lot.small or lot.small > (mine.purse or 0) then return hand("dear", SAY.dear, p.skip.gui) end
		if led[n] then return hand("more", SAY.more) end -- nobody shows him a second time where he can spend more
		return hand("bid", SAY.bid, p.bid.gui)
	end
	if mine.call then return hand("ready", TELL.ready, p.skip.gui) end
	if bench:idle() > COACH.stuck and not next(bench.asked) then return o("line" .. n, TELL.line, bench.guide.rows[ROWS[1]].gui.Tap, "above") end
	return hand("call", SAY.call)
end
local function back() -- the last thing has had its stamp: the winners, and home
	local now = Screens.now
	if now == "Results" then
		path = "won"
		return o("winners", nil, Screens.get("Results").parts.done.gui, nil, { wait = Coach.time(SAY.over) }), "here"
	elseif path == "show" and State.phase ~= "Shop" or now then return nil end
	if type(path) ~= "number" then path = os.clock() end
	local home, since = Hud.parts.shop.gui, os.clock() - path
	if Hud.far() and since < COACH.life * 2 then return o("home", SAY.home, home, "left"), "hint" end
	if path and since > COACH.life * 2 + Coach.time(SAY.over) then path = nil return nil end
	if not Hud.far() and since < COACH.life * 2 then path = os.clock() - COACH.life * 2 end -- he is home: the last sentence
	return o("over", SAY.over), "hint"
end
local function evening() -- -> what to show, and its place in the line. Without one it holds nobody up. "here": in the window that is open now, there nobody has to wait
	if not early() then return nil end
	local now, lot, mine = Screens.now, big()
	if lot and lot.stage ~= "over" then
		if nights() == 0 then path = "show" end
		if path == "show" then return stage(lot, mine), "now" end
	end
	if path then return back() end
	if State.me.first.open == false then
		local main = now == "Open" and Screens.get("Open").parts.main
		return main and Ui.seen(main.gui) and o("open", nil, main.gui, nil, { wait = COACH.think }) or nil, "here"
	end
	if State.due or State.lotMe then return nil end
	if Hud.waits() then return not now and o("stay", SAY.stay) or nil end
	if State.stage() then
		local text, purple = State.phase == "Bell" and SAY.bell or SAY.on, Counter.parts.auction
		if not now then return o("bell", text, Hud.parts.auction.gui, "left"), "now" end
		if now == "Counter" and purple and Ui.seen(purple.gui) then return o("bell at the counter", text, purple.gui, "left"), "now" end
		if now == "Tonight" then return o("stage", nil, Screens.get("Tonight").parts.stage.gui), "here" end
		return nil
	end
	if State.deal and not State.deal.over then return nil end
	local guest = Folk.waiting(State.me.plot)
	if (State.me.first.guests or GUESTS) < GUESTS then
		if now then return nil end
		return o(guest and "serve" or "comes", guest and TELL.serve or TELL.soon, nil, nil, { world = (guest or Hud.far()) and Coach.counter() or nil, up = 5 }), "hint"
	end
	local fake -- the one that he could send tonight
	for _, item in State.items do if item.state == "fake" and Rules.sendable(item) then fake = item end end
	if State.phase == "Shop" and fake and trades() and not State.me.send then
		if not now then return o("send", SAY.send, Hud.parts.auction.gui, "left"), "hint" end
		local card = now == "Tonight" and Screens.get("Tonight").pile.cards[fake.uid]
		return card and o("card", nil, card.gui) or nil, "here"
	elseif now == "Tonight" then return State.me.send and o("sent", nil, Screens.cross(), "left") or nil, "here" end
	return not now and o("wait", SAY.wait, nil, nil, { world = guest and Coach.counter() or nil, up = 5 }) or nil
end

---------------------------------------------------------------- the way to a collector, and to a tool
local WAY, CALM = 45, 3 -- seconds: so long the arrow leads him there on one market day, and so long nothing else has to be there before it comes
local PAYS = { "book", "lamp" } -- the tools that are worth a walk: everybody gets to know the first one at the end of his lesson
local spent = {} -- [where to] = { day, seconds } : math.huge = he has tapped it away
local free = 0 -- since when nothing else was there
local function board(...) -- a marker of the market, or its place in the plan: a weak phone has not loaded what is far away
	local x = workspace:FindFirstChild("Map")
	for _, name in { ... } do x = x and x:FindFirstChild(name) end
	return x
end
local function plan(cf) return { CFrame = cf, Position = cf.Position } end
local function toTools()
	local x = board("Stalls", "Stall Tools")
	x = x and x:FindFirstChild("VendorSpot", true)
	if x then return x end
	for _, s in Layout.STALLS do if s.id == "Tools" then return plan(s.cf * CFrame.new(2, 0.3, 0)) end end
	return nil
end
local function toBoard() return board("Boards", "Wanted board", "WantedSpot") or Layout.WANTED and plan(Layout.WANTED * CFrame.new(0, 0.2, 6.5) * CFrame.Angles(0, math.pi, 0)) or nil end
local function way() -- -> what to show, and where it leads to
	if not (State.phase == "Shop" or State.phase == "Results") or early() or State.due or State.lotMe or Hud.waits() or State.deal and not State.deal.over then return nil end
	local now = Screens.now
	local function may(key) local q = spent[key]; return not q or q.day ~= State.day or q.seconds < WAY end
	local purse = (State.me.coins or 0) + (State.me.build or 0) -- Builder Coins pay for tools too
	for _, id in PAYS do
		local key = "tool " .. id
		for _, q in Config.TOOLS do
			if q.id ~= id or not State.me.tools or State.me.tools[id] or purse < q.price or not may(key) then continue end
			if not now then return o(key, Lines.fill(SAY.buytool, { name = q.name }), nil, nil, { world = toTools(), up = 7 }), key end
			local b = now == "Tools" and Screens.get("Tools").parts[id]
			if b and b.on and Ui.seen(b.gui) then return o(key .. " buy", nil, b.gui, "left"), key end
		end
	end
	for i, q in State.wanted and State.wanted.list or {} do
		local item, key = not q.done and Wanted.mine(q.id)[1], "wanted " .. q.id
		if not item or item.sticker == "FAKE" or not may(key) then continue end -- he thinks himself that it is one
		if not now then return o(key, Lines.fill(SAY.collector, { name = Catalog.items[q.id].name }), nil, nil, { world = toBoard(), up = 7 }), key end
		local b = now == "Wanted" and Wanted.parts["give" .. i]
		if b and b.on and Ui.seen(b.gui) then return o(key .. " give", nil, b.gui, "left"), key end
	end
	return nil
end
local function leads(dt) -- the same with its clock
	local what, key = way()
	if not what then return nil end
	if Screens.now and Line.quiet() or not Screens.now and (os.clock() - free < CALM or not Line.stays("hint")) then return nil end
	local q = spent[key]
	if not q or q.day ~= State.day then q = { day = State.day, seconds = 0 }; spent[key] = q end
	if what.world then q.seconds += dt end
	what.off = function() q.seconds = math.huge end
	return what
end

---------------------------------------------------------------- which one, and how long
local stands -- the one that is on the screen: { id, at = its occasion, since, seen = seconds that he could really see it }
local tries, used, known, was = {}, {}, {}, {} -- so often he has seen it, its last occasion, he knows it, did he do it at the last look?
local born, last = nil, 0 -- since when he plays, when the last one went away
local today, count = nil, 0 -- the market day, and so many of the rare ones he had today

local function know(id)
	if known[id] then return end
	known[id] = true
	State.tell("hint", { id = id })
end
local function anew() tries, used, known, was, stands, shut, path = {}, {}, {}, {}, nil, nil, nil; table.clear(led); table.clear(spent) end
local function away() -- the hint goes
	if not stands then return end
	local q = stands
	stands, last = nil, os.clock()
	Line.took(SEVEN[q.id].now and "now" or "hint", 0)
	if q.seen >= COACH.seen then used[q.id] = q.at end
	if (tries[q.id] or 0) >= COACH.tries then know(q.id) end
end
local function pick(now) -- the first one that is true now. now: only the three that cannot wait
	for _, id in Config.HINTS do
		local q = SEVEN[id]
		if FIRST[id] and early() then continue end
		if State.me.hints[id] or known[id] or now and not q.now then continue end
		local what, at = q.is()
		if what and used[id] ~= at then return id, what, at end
	end
	return nil
end
local function seven(busy) -- -> what to show. busy: something else has the word, he only listens if somebody does it by himself
	if today ~= State.day then today, count = State.day, 0 end
	for id, q in SEVEN do
		local does = q.done() and true or false
		if does and was[id] == false and not State.me.hints[id] then know(id) end -- he has just done it. What he did before he asked for all hints again does not count
		was[id] = does
	end
	if busy then away() return nil end
	-- the one that stands there: is it still true?
	local what, at
	if stands then
		local id = stands.id
		if not known[id] and not State.me.hints[id] and os.clock() - stands.since < COACH.life and Line.stays(SEVEN[id].now and "now" or "hint") then what, at = SEVEN[id].is() end
		if not what or at ~= stands.at then what = nil; away() end
	end
	-- a new one. One of the three that cannot wait takes the place of another one
	if not (stands and SEVEN[stands.id].now) and Line.free("now") then
		local id, new, when = pick(true)
		if id then away(); what, stands = new, { id = id, at = when, since = os.clock(), seen = 0 } end
	end
	if not stands and count < COACH.most and os.clock() - born > COACH.calm and os.clock() - last > COACH.rest and Line.free("hint") then
		local id, new, when = pick()
		if id then count += 1; what, stands = new, { id = id, at = when, since = os.clock(), seen = 0 } end
	end
	return what
end
local function look(dt)
	if State.learning() or not State.ready then
		if stands or talk.key then away(); talk = {}; Counter.wait(nil); Coach.clear("hint") end
		return
	end
	born = born or os.clock()
	local tip = guest()
	local what, kind = evening()
	if what and kind ~= "here" and not (told and Line.stays(kind or "hint") or Line.free(kind or "hint")) then what = nil end -- something more important is there. Once it stands there it only goes for that
	if told ~= (what and what.key) then told, since = what and what.key, os.clock() end
	local long = told and os.clock() - since > COACH.life -- he knows this sentence by now. It may stay, but nobody waits for it any more
	local own = State.me.hints and seven(what ~= nil) or nil
	if not what then what, kind = own or tip, stands and SEVEN[stands.id].now and "now" or "hint" end
	if what then free = os.clock() else what, kind = leads(dt), "here" end -- nothing else to say: the way to a collector or to a tool. It holds nobody up
	if not what or shut and shut ~= what.key then shut = nil end
	if not what or shut then Coach.clear("hint") return end
	what.tab = "TIP"
	function what.tap() -- he has read it
		shut = what.key
		if stands then used[stands.id] = stands.at; away() end
		if what.off then what.off() end
		Coach.clear("hint")
	end
	if kind and kind ~= "here" and not long then Line.took(kind, EVERY * 2.5) end
	if Coach.say("hint", what) and stands then
		local before = stands.seen
		stands.seen += dt
		if before < COACH.seen and stands.seen >= COACH.seen then tries[stands.id] = (tries[stands.id] or 0) + 1 end
	end
end

function Hints.start()
	local view -- the last thing we know about this talk
	State.on("deal", function(v)
		local old, taps = view, 0
		view = v or nil
		if v and old and old.key == v.key then
			for what in v.tried do if not old.tried[what] then taps += 1 end end
			if v.hearts < old.hearts and taps == 0 or v.over and v.over.how == "bought" and v.over.price < old.ask then offered = true end -- a no costs a heart. A yes is cheaper than BUY
		end
		look(0) -- at once, BUY may have to wait
	end)
	State.on("hints", function(known) if next(known) == nil then offered = false; anew() end end)
	local before = os.clock()
	RunService.Heartbeat:Connect(function()
		local now = os.clock()
		if now - before < EVERY then return end
		look(now - before)
		before = now
	end)
end

return Hints
