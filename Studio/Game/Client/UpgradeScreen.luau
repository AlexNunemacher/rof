--[[
	REAL OR FAKE - BIGGER SHOP: what the next shop has, what it costs and how much I have already.
	From level 6 on coins are not enough, the shop also needs medals (Config.SHOP medals). After the last level: the GRAND REOPENING (Server/Crowns), what he gets, what goes back, what stays.
	UpgradeScreen.parts      build: for the arrow of the tutorial      reopen: the first tap only asks
]]
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Config, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Toasts, Need = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.Toasts), require(script.Parent.NeedScreen)
local Upgrade = { name = "Upgrade", mode = false, parts = {} }
local parts = Upgrade.parts
local LOW, BAR, GAP, WORDS, NEWS = 88, 38, 14, 36, 34 -- the button, the bar over it, the room between them, the sentence over the bar, the line with the new families
local EARLY = 0.3 -- the press that opened this window must not press a button in it too
local gui = { tiles = {} }
local busy, since = false, 0 -- since = when the window was opened
local render

local function odds(n, crowns) -- what the customers of this shop bring, in percent. Builder Coins cost Robux, so everybody has to see before what they change (rules of Roblox about paid random items)
	local out = {}
	for _, q in Rules.brings(Rules.fame(n, crowns or State.me.crowns), State.me.rep or Config.REP.start) do
		if q.part > 0 then table.insert(out, string.format("%s %.1f%%", q.level, q.part * 100)) end
	end
	return "Customers bring: " .. string.gsub(table.concat(out, ", "), "%.0%%", "%%")
end
local function level() return State.me.shop or 1 end
local function news(n) return (State.me.crowns or 0) == 0 and Rules.news(n) or nil end -- with a crown his customers bring all that earlier
local function short(shop) return math.max((shop.medals or 0) - Rules.medalCount(State.me), 0) end -- so many medals are missing
local function build()
	if busy or os.clock() - since < EARLY then return end
	busy = true
	render()
	local old, new = Config.SHOP[level()], Config.SHOP[level() + 1]
	local ok = State.ask("upgrade")
	busy = false
	if ok then
		Screens.close("Upgrade")
		local more = news(level())
		Toasts.big({ title = string.upper(new.name) .. "!", text = "Shop level " .. level() .. (more and "! Customers bring " .. more .. " now!" or new.buyers > (old.buyers or 1) and "! More buyers come now!" or "! There is room for more now!"), icon = "shop", color = "blue", sound = "win" })
	else render() end
end

local sure = 0 -- until then the second tap counts
local function reopen()
	if busy or os.clock() - since < EARLY then return end
	if os.clock() > sure then
		sure = os.clock() + 4
		Ui.sound("tap")
		render()
		task.delay(4.05, function() render() end)
		return
	end
	sure, busy = 0, true
	render()
	local ok = State.ask("reopen")
	busy = false
	if ok then Screens.close("Upgrade") else render() end
end

function Upgrade.build(root)
	local panel = Ui.panel(root, { title = "BIGGER SHOP", icon = "shop", color = "blue", at = UDim2.new(0.5, 0, 0.5, 14), box = UDim2.new(1, -44, 1, -52), close = function() Screens.close("Upgrade") end })
	Ui.make("UISizeConstraint", panel.gui, { MaxSize = Vector2.new(920, 450) })
	gui.title = panel.title
	-- what is new: 4 -> 8
	local more = Ui.box(panel.body, { name = "More" })
	gui.more = more
	for i, q in { { "slots", "SHELVES", "tag" }, { "stands", "SHOW STANDS", "trophy" }, { "back", "BACK ROOM", "box" } } do
		local f = Ui.plate(more, { name = q[1], color = "navylight", studs = 0.35, ink = 3.5, at = UDim2.fromScale((i - 1) / 2, 0), pin = { (i - 1) / 2, 0 }, box = UDim2.new(1 / 3, -GAP * 2 / 3, 1, -LOW - BAR - WORDS - NEWS - GAP * 2) })
		local mid = -17 -- in the middle over the words. On the flattest phones there is just enough room
		Ui.icon(f, q[3], { at = UDim2.new(0, 10, 0.5, mid), pin = { 0, 0.5 }, box = { 76, 76 }, z = 2 })
		local now = Ui.text(f, { size = 40, color = "cream", at = UDim2.new(0, 90, 0.5, mid), pin = { 0, 0.5 }, box = { 46, 60 }, fit = true, z = 2 })
		Ui.icon(f, "arrow", { at = UDim2.new(0, 137, 0.5, mid), pin = { 0, 0.5 }, box = { 50, 50 }, z = 2 })
		local new = Ui.text(f, { size = 66, color = "yellow", ink = 5, at = UDim2.new(0, 188, 0.5, mid), pin = { 0, 0.5 }, box = UDim2.new(1, -196, 0, 76), fit = true, z = 2 })
		Ui.text(f, { text = q[2], size = 25, at = UDim2.new(0, 8, 1, -4), pin = { 0, 1 }, box = UDim2.new(1, -16, 0, 30), fit = true, z = 2 })
		gui.tiles[q[1]] = { now, new }
	end
	gui.why = Ui.text(more, { name = "Why", text = "Rarer things come to a bigger shop!", size = 27, color = "yellow", at = UDim2.new(0, 0, 1, -LOW - BAR - GAP * 1.5), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, WORDS), fit = true, z = 2 })
	gui.news = Ui.text(more, { name = "News", size = 29, color = "teal", at = UDim2.new(0, 0, 1, -LOW - BAR - WORDS - GAP * 1.5), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, NEWS), fit = true, z = 2 })
	gui.bar = Ui.bar(more, { color = "yellow", at = UDim2.new(0, 0, 1, -LOW - GAP), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, BAR) })
	gui.coins = Ui.text(gui.bar.gui, { size = 25, z = 3 })
	parts.build = Ui.button(more, { name = "Build", icon = "hammer", isize = 64, size = 40, color = "green", at = UDim2.fromScale(0.5, 1), pin = { 0.5, 1 }, box = { 520, LOW }, key = Enum.KeyCode.E, click = build,
		refused = function()
			local new = Config.SHOP[level() + 1]
			if not new or busy or Screens.now ~= "Upgrade" then return end
			local miss = short(new)
			if miss > 0 then -- also when he has too few coins: nobody shall buy coins for a shop that he may not build yet
				State.say("You need " .. miss .. (miss == 1 and " more medal" or " more medals") .. ". Look into your BOOK!", "info", "trophy", true)
			else Need.ask({ need = new.price, what = "the " .. new.name, icon = "shop", back = "Upgrade" }) end
		end })
	-- nothing bigger to build
	local most = Ui.box(panel.body, { name = "Most", hide = true })
	gui.most = most
	Ui.icon(most, "crown", { at = UDim2.fromScale(0.5, 0.38), pin = { 0.5, 0.5 }, box = { 190, 190 }, z = 2 })
	Ui.text(most, { text = "The biggest shop and all crowns!", size = 40, font = "sign", ink = 5, at = UDim2.fromScale(0, 0.72), box = UDim2.new(1, 0, 0, 60), fit = true, z = 2 })
	-- the Grand Reopening
	local again = Ui.box(panel.body, { name = "Again", hide = true })
	gui.again = again
	gui.lists = {}
	for i, q in { { "YOU GET", "green", "crown" }, { "GOES BACK", "orange", "shop" }, { "YOU KEEP", "blue", "lock" } } do
		local f = Ui.plate(again, { name = q[1], color = "navylight", studs = 0.35, ink = 3.5, at = UDim2.fromScale((i - 1) / 2, 0), pin = { (i - 1) / 2, 0 }, box = UDim2.new(1 / 3, -GAP * 2 / 3, 1, -LOW - BAR - WORDS - GAP * 2) })
		local head = Ui.plate(f, { name = "Head", color = q[2], round = 10, ink = 3, studs = 0.4, at = { 8, 8 }, box = UDim2.new(1, -16, 0, 42), z = 2 })
		Ui.icon(head, q[3], { at = UDim2.new(0, -4, 0.5, 0), pin = { 0, 0.5 }, box = { 48, 48 }, z = 3 })
		Ui.text(head, { text = q[1], size = 26, fit = true, at = { 46, 0 }, box = UDim2.new(1, -52, 1, 0), z = 3 })
		gui.lists[i] = Ui.text(f, { name = "Words", text = "", size = 23, color = "cream", wrap = true, fit = true, at = { 10, 56 }, box = UDim2.new(1, -20, 1, -62), z = 2 })
	end
	gui.odds = Ui.text(again, { name = "Odds", text = "", size = 24, color = "yellow", fit = true, at = UDim2.new(0, 0, 1, -LOW - BAR - GAP * 1.5), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, WORDS), z = 2 })
	gui.crownbar = Ui.bar(again, { color = "yellow", at = UDim2.new(0, 0, 1, -LOW - GAP), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, BAR) })
	gui.crowncoins = Ui.text(gui.crownbar.gui, { size = 25, z = 3 })
	parts.reopen = Ui.button(again, { name = "Reopen", icon = "crown", isize = 64, size = 36, color = "green", at = UDim2.fromScale(0.5, 1), pin = { 0.5, 1 }, box = { 560, LOW }, key = Enum.KeyCode.E, click = reopen,
		refused = function()
			local price = Config.CROWNS.price[(State.me.crowns or 0) + 1]
			if price and not busy and Screens.now == "Upgrade" then State.say("You need " .. Rules.money(math.max(price - (State.me.coins or 0), 0)) .. " more!", "info", "coin") end
		end })
	for _, key in { "coins", "build", "shop", "rep", "medals", "crowns" } do State.on(key, function() render() end) end
end

local function drawCrown(crowns, price)
	local paint
	for _, q in Config.PAINTS do if q.id == Config.CROWNS.paints[crowns + 1] then paint = q.name end end
	local more = math.floor(Config.CROWNS.sells * (crowns + 1) * 100 + 0.5) .. "%"
	gui.lists[1].Text = "Crown " .. crowns + 1 .. " on your sign, for ever!\nBuyers pay you " .. more .. " more!\nBetter customers from day one!" .. (paint and "\nPaint: " .. paint .. "!" or "")
	gui.lists[2].Text = "You begin with the Stall again, level 1.\nYou build all the shops once more, and it goes faster now!"
	gui.lists[3].Text = "All your things and tools\nYour medals and Eye Rank\nPaints and Robux items\nThe big back room"
	gui.odds.Text = string.gsub(odds(1, crowns + 1), "Customers bring", "New Stall") -- short, so that it can be read on a phone
	local coins = State.me.coins or 0
	local enough = coins >= price
	gui.crownbar:set(coins / price, enough and "green" or "yellow")
	gui.crowncoins.Text = enough and "You have enough coins!" or Rules.money(coins) .. " of " .. Rules.money(price) .. ((State.me.build or 0) > 0 and ". Builder Coins don't count here!" or "")
	parts.reopen:set({ text = os.clock() < sure and "SURE? TAP AGAIN!" or "REOPEN! " .. Rules.money(price), color = os.clock() < sure and "orange" or "green", on = enough and not busy, glow = enough and not busy })
end

function render()
	if Screens.now ~= "Upgrade" then return end
	local now, new = Config.SHOP[level()], Config.SHOP[level() + 1]
	local crowns = State.me.crowns or 0
	local crown = not new and Config.CROWNS.price[crowns + 1] or nil
	gui.more.Visible, gui.most.Visible, gui.again.Visible = new ~= nil, new == nil and crown == nil, crown ~= nil
	gui.title.Text = new and "LEVEL " .. level() + 1 .. ": " .. string.upper(new.name) or crown and "GRAND REOPENING" or "BIGGER SHOP"
	if crown then drawCrown(crowns, crown) end
	if not new then return end
	for what, q in gui.tiles do
		local a, b = now[what], new[what]
		if what == "back" then a, b = Rules.back(level(), crowns), Rules.back(level() + 1, crowns) end -- with a crown it is as big as it gets
		q[1].Text, q[2].Text = tostring(a), tostring(b)
		q[2].TextColor3 = Ui.color(b > a and "yellow" or "cream")
	end
	gui.why.Text = odds(level() + 1) .. (new.buyers > now.buyers and ". Faster buyers!" or "")
	local more, miss = news(level() + 1), short(new)
	gui.news.Text = new.medals and (miss > 0 and "You also need " .. new.medals .. " medals. You have " .. new.medals - miss .. "!" or "You have the " .. new.medals .. " medals it needs!") or more and "NEW: customers bring " .. more .. "!" or "Rarer things come to a bigger shop!"
	gui.news.TextColor3 = Ui.color(miss > 0 and "orange" or "teal")
	local coins = (State.me.coins or 0) + (State.me.build or 0)
	local enough = coins >= new.price
	gui.bar:set(coins / new.price, enough and "green" or "yellow")
	local built = State.me.build or 0 -- the bar at the top shows only his normal coins
	gui.coins.Text = enough and "You have enough coins!" or Rules.money(coins) .. " of " .. Rules.money(new.price) .. (built > 0 and " (with " .. Rules.money(built) .. " Builder Coins)" or "")
	parts.build:set({ text = "BUILD IT! " .. Rules.money(new.price), on = enough and miss == 0 and not busy, glow = enough and miss == 0 and not busy })
end

function Upgrade.open()
	since, sure = os.clock(), 0 -- busy stays: a wish that is still on its way must not be sent twice
	render()
	Ui.choose(Config.SHOP[level() + 1] and parts.build or parts.reopen)
end

return Upgrade
