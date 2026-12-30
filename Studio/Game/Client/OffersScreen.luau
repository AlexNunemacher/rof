--[[
	REAL OR FAKE - the SHOP: everything that costs Robux (Config.OFFERS, Server/Offers). The prices come live from Roblox, they are not the same in every country.
	An offer that has no number at Roblox yet says SOON! and cannot be bought. Nobody needs any of it to play or to win.

	Screens.open("Offers", "deals", "coins", "looks", "show" or the id of an offer)      four pages. "host" opens the page of the host: his music, his lights, his turn
	Screens.open("Card", "kit")      one offer on a small card. It comes by itself, once (watch)
	OffersScreen.start()
	OffersScreen.watch()             waits for the right moment for the card: he has seen an auction of this visit to its end, something good has happened to him in it,
	                                 and nothing bad: he has not bought a fake, and his own fake was not caught. The winners go first, and it asks Line. When the moment has gone it waits for the next auction.
	                                 The card of the Big Back Room comes when his back room was full, once. Never more than one card on a visit, and none when he has switched them off (Settings)
	OffersScreen.price(offer) -> text or nil        waits
	OffersScreen.info(offer), OffersScreen.prompt(offer), OffersScreen.people()       ask Roblox. A test can replace them
	OffersScreen.closed(asset, bought)              the window of Roblox is closed. Bought: the button stays gray until the server says that it is his
	OffersScreen.wait(seconds)                      a test can make it shorter
	OffersScreen.parts      deals, coins, looks, show: the tabs      <id>: the button of an offer      music_<id>, lights_<id>, turn, back: the page of the host

	FOR OTHER WINDOWS THAT SELL SOMETHING (Need, Paint)
	OffersScreen.ask("Paint")        fetches the prices as long as this window is open
	OffersScreen.face(id) -> { text, small, on, owns }      what a button that buys it says now       OffersScreen.robux(offer) -> number or nil
	OffersScreen.get(id)             buys it: opens the window of Roblox        OffersScreen.sorry(id)      why its gray button does nothing
	OffersScreen.on(fn)              fn() whenever one of these could look different
]]
local MarketplaceService, Players = game:GetService("MarketplaceService"), game:GetService("Players")
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Config, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Sounds, Line = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.Sounds), require(script.Parent.Line)
local Offers = { name = "Offers", mode = false, parts = {}, wait = task.wait }
local Card = { name = "Card", mode = false, parts = {}, since = 0 }
Offers.card = Card
local parts, SHOW = Offers.parts, Config.SHOW
local ROBUX = utf8.char(0xE002) -- the sign of Robux, every font of Roblox has it
local TAB, GAP, ROW, BUY = 66, 8, 106, 206 -- the tabs, the room between things, one offer, its button
local DEAL, CHIP = 152, 46 -- a bundle, and the small pictures of what is in it
local CARD, SIDE = 224, 10 -- offers that stand side by side: how high, and the room between them
local NOTE = 30 -- the line over the offers
local EARLY = 0.3 -- the press that opened this window must not press a button in it too
local SUDDEN = 0.6 -- a card comes without a press of his. What he presses in the first moment was meant for something else
local AGAIN = 5 -- seconds: so often an open window looks again. Is there a price now, is somebody new here?
local LATE = 30 -- seconds: so long something that is paid may be on its way to us. After that he can press again
local STUCK = 20 -- seconds: Roblox has not said that its window is closed. When he opens this one again, he can press again
local FRESH = 300 -- seconds: so long a price is good
local AFTER, LIFE = 2, 60 -- seconds: the winners of the auction ask for their place before the card does. And after so long nobody remembers what was so good
local FUN = "Only looks and fun. Nothing here helps you win!"
local PAGES = {
	{ name = "deals", title = "DEALS", icon = "gift", color = "green", key = Enum.KeyCode.Q, pad = Enum.KeyCode.ButtonL1, note = "Together it costs less. You never need it to win!" },
	{ name = "coins", title = "COINS", icon = "coin", color = "gold", key = Enum.KeyCode.E, pad = Enum.KeyCode.ButtonR1 },
	{ name = "looks", title = "LOOKS", icon = "star", color = "pink", key = Enum.KeyCode.R, pad = Enum.KeyCode.ButtonX, note = FUN },
	{ name = "show", title = "SHOW", icon = "mic", color = "purple", key = Enum.KeyCode.F, pad = Enum.KeyCode.ButtonY, note = FUN },
}
local BUILD = "Builder Coins pay for shop levels, tools and paint, never for bids!"
local FULL = "Your back room is full!" -- the server or the counter says so
local gui = { lists = {}, rows = {}, side = {}, notes = {} }
local now, since, hosting = PAGES[1], 0, false -- the page, since when the window is open, the page of the host is open
local picks = { music = SHOW.music[1].id, lights = SHOW.lights[1].id } -- what I want at my show
local busy, asked -- the offer whose window of Roblox is open, or that the server thinks about, or that is paid and on its way, and when he has pressed it
local had, paid -- how much of it he had before, and when he has paid
local prices = {} -- [asset] = { text or false = not for sale, when, the number }
local others = {} -- who else shows these buttons
local render, choose

local function me() return State.me.extra or { parties = 0, hosts = 0, owns = {}, show = {}, look = {}, waits = 0 } end
local list = {}
for _, q in Config.OFFERS do list[q.id] = q end

---------------------------------------------------------------- Roblox
function Offers.info(q) return MarketplaceService:GetProductInfoAsync(q.asset, q.kind == "pass" and Enum.InfoType.GamePass or Enum.InfoType.Product) end
function Offers.prompt(q)
	if q.kind == "pass" then MarketplaceService:PromptGamePassPurchase(Players.LocalPlayer, q.asset) else MarketplaceService:PromptProductPurchase(Players.LocalPlayer, q.asset) end
end
function Offers.people() return #Players:GetPlayers() end
function Offers.price(q)
	if q.asset == 0 then return nil end
	local p = prices[q.asset]
	if not p or os.clock() - p[2] > FRESH then
		local ok, info = pcall(Offers.info, q)
		if ok and info then
			p = { info.IsForSale and info.PriceInRobux and ROBUX .. " " .. info.PriceInRobux or false, os.clock(), info.IsForSale and info.PriceInRobux or nil }
			prices[q.asset] = p
		end
	end
	return p and p[1] or nil
end
function Offers.robux(q) -- what it costs, as a number. nil: we do not know it yet. As long as it is not for sale the planned price
	local p = prices[q.asset]
	return if q.asset == 0 then q.robux else p and p[3]
end
local function needed(q) -- must we know its price? Also when it is only a part of a bundle that he sees
	local show = me().show
	if table.find(show, q.id) then return true end
	for _, x in Config.OFFERS do if x.gives and table.find(x.gives, q.id) and table.find(show, x.id) then return true end end
	return false
end
local asks = 0
local function waking() if busy and not paid and os.clock() - asked > STUCK then busy = nil end end -- Roblox has never said that its window is closed
function Offers.ask(screen) -- the prices, one after the other, and again as long as this window is open: sometimes Roblox does not answer at once
	asks += 1
	waking()
	local mark = asks
	local function open() return Screens.now == screen and asks == mark end
	while open() do
		for _, q in Config.OFFERS do
			if q.asset ~= 0 and open() and needed(q) then
				local before = prices[q.asset]
				Offers.price(q)
				if prices[q.asset] ~= before then render() end
			end
		end
		render() -- somebody may have come or gone, a show needs some players
		Offers.wait(AGAIN)
	end
end

local function tries(v, q) return v.trial ~= nil and v.trial[q.id] == true end -- a free trial: his until he leaves. The price stays, so he can keep it
local function has(q) -- another answer than before: he has got it
	local v = me()
	return q.id == "host" and v.hosts or q.build and not q.once and (State.me.build or 0) or q.party and v.parties or tostring(v.owns[q.id]) .. tostring(tries(v, q))
end
local function free() -- the buttons wake up again
	local b = hosting and parts.turn or parts[busy]
	busy, paid = nil, nil
	render()
	if Screens.now ~= "Offers" then return end
	if b and Ui.seen(b.gui) then Ui.choose(b) else choose() end -- a controller has lost its place under the window of Roblox
end
function Offers.closed(asset, bought) -- whether he has it now the server says, with the next news about me
	local q
	for _, x in Config.OFFERS do if x.asset == asset and asset ~= 0 then q = x end end
	if not q then return end
	if not bought and q.id == "host" then State.tell("offer", { act = "stop" }) end -- somebody else can have his turn
	if busy ~= q.id then return end
	if not bought or has(q) ~= had then free() return end
	local mark = os.clock() -- it is on its way. A button that is green again now would sell it to him twice
	paid = mark
	render()
	task.spawn(function()
		Offers.wait(LATE)
		if paid == mark then free() end
	end)
end
local listening = false
local function listen() -- has it arrived? Also when the window with all the offers was never open
	if listening then return end
	listening = true
	State.on("build", function() if paid and has(list[busy]) ~= had then free() else render() end end)
	State.on("extra", function() if paid and has(list[busy]) ~= had then free() else render() end end) -- here it is
	State.on("phase", function() render() end)
end
local function place(v) return v.turn or (v.waits or 0) + 1 end -- when I would host
local function buy(q)
	if busy or Screens.now == "Offers" and os.clock() - since < EARLY then return end
	listen()
	busy, had, paid, asked = q.id, has(q), nil, os.clock()
	render()
	local read = place(me())
	local ok, real = State.ask("offer", { act = "buy", id = q.id, music = picks.music, lights = picks.lights })
	if ok and q.id == "host" and real > read then -- he has to know that before he pays
		ok = false
		State.say("Somebody was faster! Look at your turn again.", "info", "mic")
	end
	if ok then ok = pcall(Offers.prompt, q) end
	if not ok then Offers.closed(q.asset, false) end
end

---------------------------------------------------------------- one offer
local function wear(q) -- on or off
	if busy then return end
	busy, asked = q.id, os.clock()
	if State.ask("offer", { act = "wear", id = q.id }) then Ui.sound("page") end
	busy = nil
	render()
end
local function press(q)
	local v = me()
	if q.id == "host" then hosting = true; render(); choose() return end
	if v.owns[q.id] and not tries(v, q) and not (q.place and not q.wear) then if q.wear then wear(q) end return end
	if q.place then Screens.open("Paint", q.id) return end -- he sees it on his own shop before he pays
	buy(q)
end
local function sorry(q, few) -- why a gray button does nothing
	local p = prices[q.asset]
	if busy and not paid and os.clock() - asked > STUCK then free() return end -- Roblox has never said that its window is closed
	if busy then State.say(paid and "It is on its way!" or "One moment, please!", "info", q.icon) return end
	State.say(few or q.asset ~= 0 and p == nil and "One moment, please!" or "This comes soon!", "info", q.icon)
end
function Offers.sorry(id) sorry(list[id]) end
function Offers.get(id) buy(list[id]) end
function Offers.on(fn) table.insert(others, fn) end
function Offers.face(id) -- what a button that buys it says now
	local q, v = list[id], me()
	local p, owns = prices[q.asset], v.owns[id] == true and not tries(v, q)
	if paid and busy == id then return { text = "COMING!", small = "", on = false, owns = owns } end
	if q.asset == 0 or p and p[1] == false then return { text = "SOON!", small = ROBUX .. " " .. q.robux, on = false, owns = owns } end
	return { text = p and p[1] or "...", small = "", on = busy == nil and p ~= nil and not owns, owns = owns }
end
local function alone(q) -- what the parts of a bundle cost one by one, without those that he has already. nil: one of the prices is not here yet
	local v, sum = me(), 0
	local list_ = {}
	for _, id in q.gives do if not v.owns[id] or tries(v, list[id]) then table.insert(list_, list[id]) end end
	for _, x in q.build and Config.OFFERS or {} do if x.build == q.build and not x.once then table.insert(list_, x) end end
	for _, x in list_ do
		local n = Offers.robux(x)
		if not n then return nil end
		sum += n
	end
	return sum
end
local function chips(parent, q, o) -- small pictures of what is in it -> fn(v): what he has already gets a check
	local row = Ui.box(parent, { name = "Chips", at = o.at, box = o.box, z = 2 })
	Ui.list(row, { side = "x", gap = 7, align = "left" })
	if q.build then
		local f = Ui.plate(row, { name = "Coins", color = "navydark", round = 10, ink = 2.5, shine = false, box = { 128, CHIP - 4 }, order = 0 })
		Ui.icon(f, "coin", { at = UDim2.new(0, 3, 0.5, 0), pin = { 0, 0.5 }, box = { 34, 34 }, z = 2 })
		Ui.text(f, { text = Rules.money(q.build), size = 23, color = "yellow", at = { 38, 0 }, box = UDim2.new(1, -44, 1, 0), fit = true, z = 2 })
	end
	local marks = {}
	for i, id in q.gives do
		local f = Ui.plate(row, { name = id, color = "navydark", round = 10, ink = 2.5, shine = false, box = { CHIP - 4, CHIP - 4 }, order = i })
		Ui.icon(f, list[id].icon, { at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 }, box = { 38, 38 }, z = 2 })
		marks[id] = Ui.icon(f, "check", { at = UDim2.new(1, 6, 1, 6), pin = { 1, 1 }, box = { 26, 26 }, z = 3, hide = true })
	end
	return function(v)
		local n = 0
		for id, x in marks do x.Visible = v.owns[id] == true and not tries(v, list[id]); if x.Visible then n += 1 end end
		return n
	end
end
local function buildCard(q, i) -- one of some that stand side by side: picture, name, how much more of it he gets for the same Robux, button
	local side = gui.side[q.row]
	if not side then
		side = { gui = Ui.box(gui.lists[q.page], { name = "Side_" .. q.row, box = UDim2.new(1, -14, 0, CARD), order = i }) }
		gui.side[q.row] = side
	end
	table.insert(side, q.id)
	local card = Ui.plate(side.gui, { name = q.id, color = "navylight", studs = 0.3 })
	Ui.icon(card, q.icon, { at = UDim2.new(0.5, 0, 0, 6), pin = { 0.5, 0 }, box = { 70, 70 }, z = 2 })
	Ui.text(card, { name = "Title", text = q.name, size = 30, color = "yellow", fit = true, at = { 6, 76 }, box = UDim2.new(1, -12, 0, 34), z = 2 })
	local more = Ui.text(card, { name = "More", text = "", size = 22, color = "cream", fit = true, at = { 6, 110 }, box = UDim2.new(1, -12, 0, 26), z = 2 })
	parts[q.id] = Ui.button(card, { name = "Buy", icon = "check", isize = 40, at = UDim2.new(0, 10, 1, -9), pin = { 0, 1 }, box = UDim2.new(1, -20, 0, 74), size = 32, color = "green", click = function() press(q) end,
		refused = function() sorry(q) end, z = 2 })
	gui.rows[q.id] = { gui = card, more = more, first = list[side[1]] }
end
local function sides() -- as many as he may see share the whole width
	for _, side in gui.side do
		local n, all = 0, 0
		for _, id in ipairs(side) do if gui.rows[id].gui.Visible then all += 1 end end
		side.gui.Visible = all > 0
		for _, id in ipairs(side) do
			local card = gui.rows[id].gui
			if card.Visible then
				card.Position, card.Size = UDim2.new(n / all, n * SIDE / all, 0, 0), UDim2.new(1 / all, -SIDE * (all - 1) / all, 1, 0)
				n += 1
			end
		end
	end
end
local function buildRow(q, i)
	if q.row then buildCard(q, i) return end
	local deal = q.gives ~= nil
	local pic = deal and 118 or 80
	local row = Ui.plate(gui.lists[q.page], { name = q.id, color = "navylight", studs = 0.3, box = UDim2.new(1, -14, 0, deal and DEAL or ROW), order = i })
	Ui.icon(row, q.icon, { at = UDim2.new(0, 10, 0.5, 0), pin = { 0, 0.5 }, box = { pic, pic }, z = 2 })
	local words = Ui.box(row, { name = "Words", at = UDim2.new(0, pic + 22, 0.5, 0), pin = { 0, 0.5 }, box = UDim2.new(1, -pic - 22 - BUY - 22, 0, deal and 136 or 84), z = 2 })
	Ui.text(words, { name = "Title", text = string.upper(q.name), size = 29, color = "yellow", align = "left", box = UDim2.new(1, 0, 0, 31), fit = true })
	local does = Ui.text(words, { name = "Does", text = q.text, size = 23, color = "cream", align = "left", wrap = true, fit = true, at = { 0, 32 }, box = UDim2.new(1, 0, 0, 52) })
	local place = Ui.box(row, { name = "Place", at = UDim2.new(1, -8, 0.5, 0), pin = { 1, 0.5 }, box = UDim2.new(0, BUY, 1, -14), z = 2 })
	local low = deal and 34 or 0 -- over the button of a bundle stands what its parts cost one by one
	parts[q.id] = Ui.button(place, { name = "Buy", icon = "check", isize = 44, at = { 0, low }, box = UDim2.new(1, 0, 1, -low), size = 36, color = "green", click = function() press(q) end,
		refused = function() sorry(q) end })
	local single = deal and Ui.text(place, { name = "Alone", text = "", size = 21, color = "cream", box = UDim2.new(1, 0, 0, 30), fit = true })
	local mark = deal and chips(words, q, { at = { 0, 88 }, box = UDim2.new(1, 0, 0, CHIP) })
	local have = Ui.plate(place, { name = "Have", color = "navydark", round = 12, ink = 3, shine = false, at = { 0, low }, box = UDim2.new(1, 0, 1, -low) })
	Ui.icon(have, "check", { at = UDim2.new(0, 8, 0.5, 0), pin = { 0, 0.5 }, box = { 48, 48 }, z = 2 })
	Ui.text(have, { text = "YOURS!", size = 28, at = { 58, 0 }, box = UDim2.new(1, -64, 1, 0), z = 2, fit = true })
	gui.rows[q.id] = { gui = row, does = does, have = have, alone = single, mark = mark }
end
local function drawRow(q, v)
	local row, b = gui.rows[q.id], parts[q.id]
	local trial = tries(v, q)
	local owns = v.owns[q.id] == true and not trial
	row.gui.Visible = table.find(v.show, q.id) ~= nil
	if row.does then
		local n = row.mark and row.mark(v) or 0
		row.does.Text = trial and "You try it until you leave. Do you want to keep it?" or not owns and n > 0 and "You have " .. n .. " of these " .. #q.gives .. " already. The rest costs less together!" or q.text
		row.have.Visible = owns and not q.wear and not q.place
		b.gui.Visible = not row.have.Visible
	end
	if row.alone then
		local sum, now_ = alone(q), Offers.robux(q)
		row.alone.Text = not owns and sum and now_ and sum > now_ and "one by one: " .. ROBUX .. sum or ""
	end
	if row.more then -- counted with the prices that he really sees
		local first, a, b_ = row.first, Offers.robux(row.first), Offers.robux(q)
		local more = a and b_ and math.floor((q.build / b_) / (first.build / a) * 100 - 100 + 0.5) or 0
		row.more.Text = more > 0 and "+" .. more .. "% MORE" or ""
	end
	if owns and q.wear then
		local on = v.look[q.wear] == q.id
		b:set({ text = on and "ON" or "OFF", small = on and "take it off" or "put it on", icon = on and "check" or false, color = on and "real" or "navy", on = busy == nil })
	elseif q.place then -- first he looks at it on his own shop
		local face = Offers.face(q.id)
		b:set({ text = owns and "PAINT!" or "TRY IT!", small = owns and "" or face.text == "SOON!" and "SOON! " .. face.small or face.text, icon = false, color = owns and "teal" or "green", on = true })
	elseif q.id == "host" and (v.hosts > 0 or v.turn) then b:set({ text = "MY SHOW", small = "", icon = false, color = "purple", on = true, glow = v.turn == nil })
	else
		local face = Offers.face(q.id)
		b:set({ text = face.text, small = face.small, icon = false, color = "green", on = face.on or q.id == "host", glow = false })
	end
end

---------------------------------------------------------------- the page of the host
local function choice(parent, what, i, q, count) -- one kind of music, or of light
	local first = q.colors and Color3.fromRGB(table.unpack(q.colors[1])) or Ui.color("teal")
	local b = Ui.button(parent, { name = what .. "_" .. q.id, text = q.name, size = 24, color = first, at = UDim2.new((i - 1) / count, 0, 0, 0), box = UDim2.new(1 / count, -8, 1, 0), click = function()
		if picks[what] == q.id then return end
		picks[what] = q.id
		if what == "music" then Sounds.try("music_" .. q.id) end
		render()
		if me().turn then State.ask("offer", { act = "host", music = picks.music, lights = picks.lights }) end -- I stand in the line already: only the choice is new
	end })
	for n, c in q.colors or {} do Ui.plate(b.face, { color = Color3.fromRGB(table.unpack(c)), round = 7, ink = 2, shine = false, at = UDim2.new(0.5, (n - (#q.colors + 1) / 2) * 18, 1, -7), pin = { 0.5, 1 }, box = { 14, 14 }, z = 5 }) end
	if q.colors then b.label.Size = UDim2.new(1, -8, 1, -20) end
	parts[what .. "_" .. q.id] = b
end
local function buildHost(body)
	local page = Ui.box(body, { name = "Host", hide = true })
	gui.host = page
	local left = Ui.box(page, { name = "Left", box = UDim2.new(1, -306, 1, 0) })
	for i, q in { { "music", "YOUR MUSIC" }, { "lights", "YOUR LIGHTS" } } do
		local y = (i - 1) * 118
		Ui.text(left, { text = q[2], size = 25, color = "yellow", align = "left", at = { 4, y }, box = UDim2.new(1, -8, 0, 30) })
		local row = Ui.box(left, { name = q[1], at = { 0, y + 34 }, box = UDim2.new(1, 0, 0, 72) })
		for n, x in SHOW[q[1]] do choice(row, q[1], n, x, #SHOW[q[1]]) end
	end
	parts.back = Ui.button(left, { name = "Back", text = "BACK", size = 25, color = "gray", at = { 0, 246 }, box = { 170, 66 }, pad = Enum.KeyCode.ButtonL1, click = function() hosting = false; Sounds.try(nil); render(); choose() end })
	local card = Ui.paper(page, { name = "Card", at = UDim2.new(1, 0, 0, 0), pin = { 1, 0 }, box = UDim2.new(0, 292, 0, 226) })
	Ui.icon(card, "mic", { at = { 10, 8 }, box = { 76, 76 }, z = 2 })
	Ui.text(card, { text = "YOUR SHOW!", size = 29, color = "ink", ink = false, font = "sign", align = "left", wrap = true, line = 0.9, at = { 92, 10 }, box = UDim2.new(1, -102, 0, 72), fit = true, z = 2 })
	Ui.text(card, { text = "Your name hangs over the stage, and you stand at the big desk!", size = 22, color = "ink", ink = false, wrap = true, fit = true, line = 0.94, at = { 14, 88 }, box = UDim2.new(1, -28, 0, 72), z = 2 })
	gui.turn = Ui.text(card, { name = "Turn", text = "", size = 23, color = "fake", ink = false, wrap = true, fit = true, line = 0.92, at = { 14, 164 }, box = UDim2.new(1, -28, 0, 54), z = 2 })
	parts.turn = Ui.button(page, { name = "Take", text = "", size = 31, color = "green", at = UDim2.new(1, 0, 0, 236), pin = { 1, 0 }, box = { 292, 76 }, click = function()
		if me().hosts > 0 then
			if busy then return end
			busy, asked = "host", os.clock()
			if State.ask("offer", { act = "host", music = picks.music, lights = picks.lights }) then Ui.sound("win") end
			busy = nil
			render()
		else buy(list.host) end
	end, refused = function()
		render() -- perhaps somebody has come in this second, then he can press again
		if me().turn or parts.turn.on then return end
		local p = prices[list.host.asset]
		sorry(list.host, p and p[1] and Offers.people() < SHOW.least and "A show needs " .. SHOW.least .. " players here!")
	end })
end
local function drawHost(v)
	for _, what in { "music", "lights" } do
		for _, q in SHOW[what] do parts[what .. "_" .. q.id]:set({ glow = picks[what] == q.id }) end
	end
	local p, n = prices[list.host.asset], place(v)
	local few = Offers.people() < SHOW.least
	gui.turn.Text = v.turn and (n == 1 and "You host the next auction!" or "You host in " .. n .. " auctions!")
		or v.hosts == 0 and few and "It needs " .. SHOW.least .. " players here." or n == 1 and "Your turn: the next auction!" or "Your turn: in " .. n .. " auctions."
	if v.turn then parts.turn:set({ text = "IN LINE!", small = "", on = false })
	elseif v.hosts > 0 then parts.turn:set({ text = "TAKE MY TURN", small = "", on = busy == nil })
	elseif paid and busy == "host" then parts.turn:set({ text = "COMING!", small = "", on = false })
	elseif list.host.asset == 0 or p and p[1] == false then parts.turn:set({ text = "SOON!", small = ROBUX .. " " .. list.host.robux, on = false })
	else parts.turn:set({ text = p and p[1] or "...", small = "", on = busy == nil and p ~= nil and not few }) end
end

---------------------------------------------------------------- the window
function choose(q) -- where a controller starts: at the offer q, or at the first one with a button
	if hosting then Ui.choose(parts["music_" .. picks.music]) return end
	if q and gui.rows[q.id].gui.Visible and parts[q.id].gui.Visible then Ui.choose(parts[q.id]) return end
	for _, q in Config.OFFERS do if q.page == now.name and gui.rows[q.id].gui.Visible and parts[q.id].gui.Visible then Ui.choose(parts[q.id]) return end end
	Ui.choose(parts[now.name])
end
local function turn(p)
	if now == p or os.clock() - since < EARLY then return end
	now = p
	render()
	choose()
end
function Offers.build(root)
	local panel = Ui.panel(root, { title = "SHOP", icon = "cart", color = "pink", at = UDim2.new(0.5, 0, 0.5, 14), box = UDim2.new(1, -44, 1, -52), close = function() Screens.close("Offers") end, also = Enum.KeyCode.B })
	Ui.make("UISizeConstraint", panel.gui, { MaxSize = Vector2.new(980, 520) })
	gui.panel = panel
	local pages = Ui.box(panel.body, { name = "Pages" })
	gui.pages = pages
	for i, p in PAGES do
		parts[p.name] = Ui.button(pages, { name = p.title, text = p.title, icon = p.icon, isize = 56, size = 28, color = p.color, at = { (i - 1) * 196, 0 }, box = { 188, TAB }, key = p.key, pad = p.pad, click = function() turn(p) end })
		p.at = i
		local scroll = Ui.scroll(pages, { name = p.name, at = { 0, TAB + GAP + 2 }, box = UDim2.new(1, 8, 1, -TAB - GAP - 2) })
		Ui.pad(scroll, { 4, 4, 4, 8 })
		Ui.list(scroll, { gap = GAP + 2 })
		gui.lists[p.name] = scroll
		gui.notes[p.name] = Ui.text(scroll, { name = "Note", text = p.note or "", size = 24, color = "cream", fit = true, box = UDim2.new(1, -14, 0, NOTE), order = 0 })
	end
	gui.empty = Ui.text(pages, { name = "Empty", text = "Come to your first auction. Then you find more here!", size = 30, color = "cream", wrap = true, at = { 40, TAB + 80 }, box = UDim2.new(1, -80, 0, 120), hide = true })
	for i, q in Config.OFFERS do buildRow(q, i) end
	buildHost(panel.body)
	listen()
end
local function there(p) -- the page DEALS goes away when there is nothing on it, for example when he has everything
	if p.name ~= "deals" then return true end
	for _, id in me().show do if list[id].page == p.name then return true end end
	return false
end

function render()
	for _, fn in others do fn() end
	if Screens.now ~= "Offers" then return end
	local v = me()
	gui.pages.Visible, gui.host.Visible = not hosting, hosting
	gui.panel.title.Text = hosting and "HOST A SHOW" or "SHOP"
	if hosting then drawHost(v) return end
	local some = false
	for _, q in Config.OFFERS do
		drawRow(q, v)
		if q.page == now.name and gui.rows[q.id].gui.Visible then some = true end
	end
	sides()
	gui.empty.Visible = not some
	local mine = State.me.build or 0
	gui.notes.coins.Text = mine > 0 and "You have " .. Rules.money(mine) .. " Builder Coins for shop levels, tools and paint!" or BUILD
	local n, all = 0, 0
	for _, p in PAGES do if there(p) then all += 1 end end
	for _, p in PAGES do
		local tab, is = parts[p.name], there(p)
		gui.lists[p.name].Visible = p == now
		tab.gui.Visible = is
		tab.gui.Position, tab.gui.Size = UDim2.fromScale(n / all, 0), UDim2.new(1 / all, -8, 0, TAB)
		tab:set({ color = p == now and p.color or "navylight" })
		if is then n += 1 end
	end
end
function Offers.open(what)
	since = os.clock()
	local q = list[what]
	now = there(PAGES[1]) and PAGES[1] or PAGES[2]
	for _, p in PAGES do if p.name == (q and q.page or what) and there(p) or what == "host" and p.name == "show" then now = p end end
	hosting = what == "host"
	render()
	if q and not hosting then
		gui.lists[now.name].CanvasPosition = Vector2.zero
		task.defer(function() -- a tap on a card leads to exactly this offer
			local row, scroll = gui.rows[q.id].gui, gui.lists[now.name]
			scroll.CanvasPosition = Vector2.new(0, math.max(row.AbsolutePosition.Y - scroll.AbsolutePosition.Y - 8, 0))
			Ui.pop(row, 1.05)
			if Screens.now == "Offers" and not hosting then choose(q) end -- a button outside of the picture cannot be chosen, so not before
		end)
	else choose() end
	State.tell("offer", { act = "open" })
	task.spawn(Offers.ask, "Offers")
end
function Offers.close() Sounds.try(nil) end

---------------------------------------------------------------- one offer on a card
local function drawCard()
	local q = Card.id and list[Card.id]
	if Screens.now ~= "Card" or not q then return end
	local face = Offers.face(q.id)
	Card.parts.view:set({ text = q.place and "TRY IT" or "VIEW", small = face.on and face.text or "" })
end
function Card.build(root)
	local function shut() if os.clock() - Card.since > SUDDEN then Screens.close("Card") end end
	local panel = Ui.panel(root, { title = "", icon = "gift", color = "pink", box = { 580, 350 }, close = shut })
	Card.panel = panel
	Card.icon = Ui.icon(panel.body, "gift", { at = { 6, 14 }, box = { 150, 150 } })
	Card.text = Ui.text(panel.body, { text = "", size = 27, color = "cream", wrap = true, fit = true, at = { 170, 6 }, box = UDim2.new(1, -176, 0, 170) })
	Card.parts.view = Ui.button(panel.body, { name = "View", text = "VIEW", size = 30, color = "green", at = UDim2.new(1, 0, 1, 0), pin = { 1, 1 }, box = UDim2.new(0.5, -8, 0, 78), key = Enum.KeyCode.E, click = function()
		if os.clock() - Card.since < SUDDEN then return end
		local q = list[Card.id]
		Screens.open(q.place and "Paint" or "Offers", q.id)
	end })
	Card.parts.no = Ui.button(panel.body, { name = "No", text = "NOT NOW", size = 30, color = "blue", at = UDim2.new(0, 0, 1, 0), pin = { 0, 1 }, box = UDim2.new(0.5, -8, 0, 78), click = shut })
	Offers.on(drawCard)
end
function Card.open(id)
	local q = list[id]
	Card.id, Card.since = id, os.clock()
	Card.panel.title.Text = string.upper(q.name)
	Card.icon.Image = Ui.ICONS[q.icon] or Ui.ICONS.gift
	Card.text.Text = q.text
	if Card.chips then Card.chips:Destroy(); Card.chips = nil end
	Card.text.Size = UDim2.new(1, -176, 0, q.gives and 112 or 170)
	if q.gives then
		chips(Card.panel.body, q, { at = { 172, 124 }, box = UDim2.new(1, -176, 0, CHIP) })(me())
		Card.chips = Card.panel.body.Chips
	end
	drawCard()
	Ui.choose(Card.parts.view)
	State.tell("offer", { act = "seen", id = id })
	task.spawn(function() if Offers.price(q) then drawCard() end end)
end

function Offers.watch()
	local good, hurt = false, false -- what this auction has brought him
	local turn = 0 -- goes up: a card that is still waiting comes too late
	local shown = false -- one card is enough for a visit
	local function wants() return not shown and (State.me.settings or {}).offers ~= false end
	local function off() turn += 1 end
	local function stamp() -- the news for him and the news for everybody come one after the other: they count only when both are about the same thing
		local v, mine = State.lot, State.lotMe
		if not v or not mine or not v.truth or v.run ~= "big" or mine.run ~= v.run or mine.n ~= v.n then return end
		hurt = hurt or mine.mine and v.busted == true or mine.won and v.price ~= nil and v.truth == "fake" -- no price: it was caught before he had to pay
		good = good or mine.right or v.price ~= nil and (mine.won or mine.mine)
	end
	State.on("lot", stamp)
	State.on("lotMe", stamp)
	State.on("phase", function(phase) if phase == "Bell" then good, hurt = false, false; off() end end)
	State.on("toast", function(v) if v.kind == "bad" then off() end end) -- never right after something that hurts
	State.on("back", off)
	State.on("toast", function(v) -- he would like to buy something and has no room for it: when he has put it down, he hears that there can be more
		if v.text ~= FULL or not me().room or not wants() then return end
		if Line.turn("card", { life = LIFE, still = function() return me().room == true and wants() end }) then shown = true; Screens.open("Card", "bigback") end
	end)
	State.on("results", function(r) -- the auction is over, and he was there until the end
		off()
		if not r or hurt or not good or not wants() then return end
		local mine = turn
		Offers.wait(AFTER)
		if Line.turn("card", { life = LIFE, still = function() return mine == turn and me().card ~= nil and wants() end }) then shown = true; Screens.open("Card", me().card) end
	end)
end
function Offers.start()
	Offers.watch()
	MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player, asset, bought) if player == Players.LocalPlayer then Offers.closed(asset, bought) end end)
	MarketplaceService.PromptProductPurchaseFinished:Connect(function(id, asset, bought) if id == Players.LocalPlayer.UserId then Offers.closed(asset, bought) end end)
end

return Offers
