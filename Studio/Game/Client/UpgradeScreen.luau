--[[
	REAL OR FAKE - BIGGER SHOP: what the next shop has, what it costs and how much I have already.
	UpgradeScreen.parts      build: for the arrow of the tutorial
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

local function odds(n) -- what the customers of this shop bring, in percent. Builder Coins cost Robux, so everybody has to see before what they change (rules of Roblox about paid random items)
	local out = {}
	for _, q in Rules.brings(n, State.me.rep or Config.REP.start) do
		if q.part > 0 then table.insert(out, string.format("%s %.1f%%", q.level, q.part * 100)) end
	end
	return "Customers bring: " .. string.gsub(table.concat(out, ", "), "%.0%%", "%%")
end
local function level() return State.me.shop or 1 end
local function build()
	if busy or os.clock() - since < EARLY then return end
	busy = true
	render()
	local old, new = Config.SHOP[level()], Config.SHOP[level() + 1]
	local ok = State.ask("upgrade")
	busy = false
	if ok then
		Screens.close("Upgrade")
		local news = Rules.news(level())
		Toasts.big({ title = string.upper(new.name) .. "!", text = "Shop level " .. level() .. (news and "! Customers bring " .. news .. " now!" or new.buyers > (old.buyers or 1) and "! More buyers come now!" or "! There is room for more now!"), icon = "shop", color = "blue", sound = "win" })
	else render() end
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
		Ui.icon(f, q[3], { at = UDim2.new(0, 10, 0.4, 0), pin = { 0, 0.5 }, box = { 76, 76 }, z = 2 })
		local now = Ui.text(f, { size = 40, color = "cream", at = UDim2.new(0, 90, 0.4, 0), pin = { 0, 0.5 }, box = { 46, 60 }, fit = true, z = 2 })
		Ui.icon(f, "arrow", { at = UDim2.new(0, 137, 0.4, 0), pin = { 0, 0.5 }, box = { 50, 50 }, z = 2 })
		local new = Ui.text(f, { size = 66, color = "yellow", ink = 5, at = UDim2.new(0, 188, 0.4, 0), pin = { 0, 0.5 }, box = UDim2.new(1, -196, 0, 78), fit = true, z = 2 })
		Ui.text(f, { text = q[2], size = 25, at = UDim2.new(0, 8, 1, -8), pin = { 0, 1 }, box = UDim2.new(1, -16, 0, 34), fit = true, z = 2 })
		gui.tiles[q[1]] = { now, new }
	end
	gui.why = Ui.text(more, { name = "Why", text = "Rarer things come to a bigger shop!", size = 27, color = "yellow", at = UDim2.new(0, 0, 1, -LOW - BAR - GAP * 1.5), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, WORDS), fit = true, z = 2 })
	gui.news = Ui.text(more, { name = "News", size = 29, color = "teal", at = UDim2.new(0, 0, 1, -LOW - BAR - WORDS - GAP * 1.5), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, NEWS), fit = true, z = 2 })
	gui.bar = Ui.bar(more, { color = "yellow", at = UDim2.new(0, 0, 1, -LOW - GAP), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, BAR) })
	gui.coins = Ui.text(gui.bar.gui, { size = 25, z = 3 })
	parts.build = Ui.button(more, { name = "Build", icon = "hammer", isize = 64, size = 40, color = "green", at = UDim2.fromScale(0.5, 1), pin = { 0.5, 1 }, box = { 520, LOW }, key = Enum.KeyCode.E, click = build,
		refused = function()
			local new = Config.SHOP[level() + 1]
			if new and not busy and Screens.now == "Upgrade" then Need.ask({ need = new.price, what = "the " .. new.name, icon = "shop", back = "Upgrade" }) end
		end })
	-- nothing bigger to build
	local most = Ui.box(panel.body, { name = "Most", hide = true })
	gui.most = most
	Ui.icon(most, "crown", { at = UDim2.fromScale(0.5, 0.38), pin = { 0.5, 0.5 }, box = { 190, 190 }, z = 2 })
	Ui.text(most, { text = "You have the biggest shop!", size = 40, font = "sign", ink = 5, at = UDim2.fromScale(0, 0.72), box = UDim2.new(1, 0, 0, 60), fit = true, z = 2 })
	for _, key in { "coins", "build", "shop", "rep" } do State.on(key, function() render() end) end
end

function render()
	if Screens.now ~= "Upgrade" then return end
	local now, new = Config.SHOP[level()], Config.SHOP[level() + 1]
	gui.more.Visible, gui.most.Visible = new ~= nil, new == nil
	gui.title.Text = new and "LEVEL " .. level() + 1 .. ": " .. string.upper(new.name) or "BIGGER SHOP"
	if not new then return end
	for what, q in gui.tiles do
		q[1].Text, q[2].Text = tostring(now[what]), tostring(new[what])
		q[2].TextColor3 = Ui.color(new[what] > now[what] and "yellow" or "cream")
	end
	gui.why.Text = odds(level() + 1) .. (new.buyers > now.buyers and ". Faster buyers!" or "")
	local news = Rules.news(level() + 1)
	gui.news.Text = news and "NEW: customers bring " .. news .. "!" or "Rarer things come to a bigger shop!"
	local coins = (State.me.coins or 0) + (State.me.build or 0)
	local enough = coins >= new.price
	gui.bar:set(coins / new.price, enough and "green" or "yellow")
	local built = State.me.build or 0 -- the bar at the top shows only his normal coins
	gui.coins.Text = enough and "You have enough coins!" or Rules.money(coins) .. " of " .. Rules.money(new.price) .. (built > 0 and " (with " .. Rules.money(built) .. " Builder Coins)" or "")
	parts.build:set({ text = "BUILD IT! " .. Rules.money(new.price), on = enough and not busy, glow = enough and not busy })
end

function Upgrade.open()
	since = os.clock() -- busy stays: a wish that is still on its way must not be sent twice
	render()
	Ui.choose(parts.build)
end

return Upgrade
