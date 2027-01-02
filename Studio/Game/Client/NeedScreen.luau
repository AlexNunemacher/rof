--[[
	REAL OR FAKE - YOU NEED MORE COINS: he wants a tool, a bigger shop or a paint and has not enough. Two ways, both are the same size: one that is free, and the smallest pack of Builder Coins that is enough.
	Never for bids, customers, stalls and snacks: Builder Coins do not pay for them, and nobody shall buy coins for something that may be a fake.

	NeedScreen.ask({ need = the price, what = "Lamp", icon = "lamp", back = "Tools", args = "tools" })      back = the window that opens again when he has enough, or when he goes on playing
	        Only the small message "Not enough coins!" comes: before his first real auction, and when he has said KEEP PLAYING already Config.SHOW.needs times on this visit
	NeedScreen.pack(gap) -> offer or nil      the cheapest offer for sale that brings at least so many Builder Coins. nil also for players who may not see them (guard), then there is only the free way
	NeedScreen.free() -> { text, icon, word, go }      what he can do for coins now
	NeedScreen.parts      go: the free way      buy      no: KEEP PLAYING
]]
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Config, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Offers = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.OffersScreen)
local Need = { name = "Need", mode = false, small = "popup", parts = {} }
local parts = Need.parts
local EARLY = 0.4 -- the press that opened this window must not press a button in it too
local ROW, GAP, BUTTON, LOW = 104, 12, 214, 72 -- one way, the room between things, its button, KEEP PLAYING
local gui = {}
local now -- what he needs it for
local pack, free -- the two ways in the window
local since, noes = 0, 0 -- noes = so often he has gone on playing on this visit
local render

local function extra() return State.me.extra or { show = {}, nights = 0 } end
local function coins() return (State.me.coins or 0) + (State.me.build or 0) end

---------------------------------------------------------------- the two ways
function Need.pack(gap)
	local best, least = nil, math.huge
	for _, q in Config.OFFERS do
		if q.build and q.build >= gap and q.asset ~= 0 and table.find(extra().show, q.id) and not (extra().owns or {})[q.id] then
			local n = Offers.robux(q) or q.robux
			if n < least then best, least = q, n end
		end
	end
	return best
end
function Need.free()
	if State.daily and State.daily.right == nil then
		return { text = "Guess the Fake of the Day. It pays coins every day!", icon = "eye", word = "GUESS IT!", go = function() State.ask("go", { to = "daily" }) end }
	end
	local shop, back, taken = Config.SHOP[State.me.shop or 1], 0, 0
	for _, v in State.items do
		if v.at == "back" and not v.trophy and v.state ~= "fake" then back += 1 elseif type(v.at) == "number" and v.at < Config.STAND then taken += 1 end
	end
	if back > 0 and taken < shop.slots then
		return { text = back == 1 and "One thing waits in your back room. Put it on your shelf!" or back .. " things wait in your back room. Put them on your shelf!", icon = "box", word = "MY ITEMS", go = function() Screens.open("Stock") end }
	end
	return { text = "Serve your customers and sell what you buy!", icon = "hand", word = "MY SHOP", go = function() State.ask("go", { to = "shop" }) end }
end
function Need.ask(o)
	if noes >= Config.SHOW.needs or (extra().nights or 0) == 0 or State.learning() or not Screens.get("Need") then
		State.say("Not enough coins!", "bad", "coin")
		return
	end
	if Screens.busy() then Screens.close() end -- the Paint Shop fills the whole screen
	Screens.open("Need", o)
end

---------------------------------------------------------------- what he does
local function early() return os.clock() - since < EARLY end
local function back()
	local q = now
	Screens.close("Need")
	if q and q.back then Screens.open(q.back, q.args) end
end
local function no()
	if early() then return end
	noes += 1
	back()
end
local function way(body, i, name, color, press, sorry) -- picture, words, button
	local f = Ui.plate(body, { name = name, color = "navylight", studs = 0.3, at = { 0, (i - 1) * (ROW + GAP) }, box = UDim2.new(1, 0, 0, ROW) })
	local pic = Ui.icon(f, "coin", { at = UDim2.new(0, 10, 0.5, 0), pin = { 0, 0.5 }, box = { 80, 80 }, z = 2 })
	local text = Ui.text(f, { name = "Does", text = "", size = 25, align = "left", color = "cream", wrap = true, fit = true, at = { 102, 8 }, box = UDim2.new(1, -102 - BUTTON - 22, 1, -16), z = 2 })
	parts[name] = Ui.button(f, { name = "Press", text = "", size = 31, color = color, at = UDim2.new(1, -10, 0.5, 0), pin = { 1, 0.5 }, box = { BUTTON, ROW - 20 }, z = 2, key = i == 1 and Enum.KeyCode.E or nil, click = press, refused = sorry })
	return { gui = f, pic = pic, text = text }
end
function Need.build(root)
	local panel = Ui.panel(root, { title = "", icon = "coin", color = "gold", at = UDim2.new(0.5, 0, 0.5, 12), box = { 720, 400 }, close = no })
	gui.panel = panel
	gui.go = way(panel.body, 1, "go", "blue", function()
		if early() then return end
		Screens.close("Need")
		free.go()
	end)
	gui.buy = way(panel.body, 2, "buy", "green", function() if not early() and pack then Offers.get(pack.id) end end, function() if pack then Offers.sorry(pack.id) end end)
	parts.no = Ui.button(panel.body, { name = "No", text = "KEEP PLAYING", size = 30, color = "teal", at = UDim2.fromScale(0.5, 1), pin = { 0.5, 1 }, box = { 330, LOW }, click = no })
	State.on("build", function() -- it has come: back to what he wanted
		if Screens.now == "Need" and now and coins() >= now.need then back() else render() end
	end)
	State.on("coins", function() render() end)
	Offers.on(function() render() end)
end
function render()
	if Screens.now ~= "Need" or not now then return end
	local gap = math.max(now.need - coins(), 0)
	gui.panel.title.Text = "YOU NEED " .. Rules.money(gap) .. " MORE!"
	gui.go.text.Text, gui.go.pic.Image = free.text, Ui.ICONS[free.icon]
	parts.go:set({ text = free.word })
	gui.buy.gui.Visible = pack ~= nil
	gui.panel.gui.Size = UDim2.fromOffset(720, pack and 400 or 400 - ROW - GAP)
	if not pack then return end
	local face = Offers.face(pack.id)
	gui.buy.pic.Image = Ui.ICONS[pack.icon]
	gui.buy.text.Text = (pack.gives and pack.name .. ": " or "") .. Rules.money(pack.build) .. " Builder Coins. " .. (pack.build >= gap and "That is enough for: " .. now.what .. "!" or "")
	parts.buy:set({ text = face.text, small = face.small, on = face.on })
end
function Need.open(o)
	now, since = o, os.clock()
	pack, free = Need.pack(now.need - coins()), Need.free()
	render()
	Ui.choose(parts.go)
	if not pack then return end
	State.tell("offer", { act = "need", id = pack.id })
	task.spawn(Offers.ask, "Need")
end

return Need
