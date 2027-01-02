--[[
	REAL OR FAKE - what is always on the screen while you walk around: coins, reputation, the clock of the market day, the big buttons and the goal.
	Coins, stars and clock lie in the bar of the Roblox buttons, so a phone keeps its whole picture.

	WHAT IS THERE   A beginner does not get everything at once. During the lesson there are only his coins. After it: ITEMS, SHOP (for Robux, also with the plus at his coins), gear, the goal, and HOME whenever he is
	                far away from his shop. AUCTION and BOOK come after his first two customers, JOBS after his first real auction (Server/Jobs) (AUCTION earlier when the auction can be reached now).
	                A button that is there stays for this visit. One that comes later jumps in, and never behind a window: he shall see it.
	THE CORNERS     with fingers the big buttons stand in the upper half, the thumbs are at the bottom. With a mouse or a controller they stand in the lower corners, because Roblox puts the chat and the list
	                of all players into the upper ones, over everything of ours. With one player the list ends just above AUCTION, with three it lies on it.
	THE GOAL        what he could do next (me.goal, Server/Progress). A tap leads there. When it is about the auction it is purple.
	                His first real auction goes before all other goals as long as he can still go there, and AUCTION leads straight to the stage then.

	THE AUCTION     a purple button at the top in the middle: AUCTION SOON with the seconds (the last Config.DAY.WARN of them), the bell, and THE AUCTION IS ON with the item that is on the stage. A tap does what AUCTION does.
	                Not in the lesson, not in a window (there a message says it once), and not when he takes part or has his place already.

	MY SHOP LEVEL   always stands in the upper right corner, also at the counter and at the auction: the level, and how much of the coins for the next one he has. A tap opens BIGGER SHOP.
	                Only on a phone it goes away while he looks at an item: there the corner belongs to the buttons.

	Hud.start()
	Hud.parts          coins, stars, clock, level, stock, book, extras = SHOP, jobs, shop = HOME, auction, gear, goal, show = the purple one at the top: for the hand of the Coach and for flying coins
	Hud.hush(bool)     true: the goal is away, a sentence of the Coach stands in its place
	Hud.low()          so far down the purple button at the top reaches, in units. 0 = it is not there. What else comes from the top begins below it
	Hud.corners()      puts the big buttons where they belong now
	Hud.auction()      what AUCTION does
	Hud.left()         seconds until the next auction begins. 0 when it is on
	Hud.soon()         only beginners are here, so the shop time stands still (Server/Clock). Nobody can say when the auction comes: write SOON! instead of a time
	Hud.where()        where he stands, nil = nowhere yet
	Hud.sells()        may he see the packs of coins?
	Hud.far()          is he far away from his shop?          Hud.home(plot) -> the middle of a shop
	Hud.stand()        the wish: bring me to my place at the auction -> bool, why not
	Hud.waits()        he has got his place, and the bell still rings. Only the answer to that wish says so: whoever just walks there has none
]]
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Players = game:GetService("Players")
local RunService, UserInputService = game:GetService("RunService"), game:GetService("UserInputService")
local Config, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Folk = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.Folk)
local Hud = { parts = {} }
local parts = Hud.parts
local GUESTS, NIGHTS = 2, 1 -- so many of his first customers have to be over for AUCTION and BOOK. When nobody has told us how many real auctions he has seen, it was so many
local FAR = 60 -- studs: further away from his shop HOME is there
local EVERY = 0.25 -- seconds between two looks where he is
local WIDE = 100 -- the big buttons at the edge: the longest word (AUCTION) has room without shrinking
local SHOW = { 6, 400, 66, 6 } -- the purple button: how far from the top, its width, its height, the air below it
local COINS = { 176, 214 } -- how wide his coins are, without and with the plus
local LEVEL, TOPROW = { 190, 290 }, 440 + COINS[2] -- how wide the shop level may be, and what coins, stars and clock take beside it
local LESS = { [0] = 0, 94, 182 } -- so much less they take when they move together: one star with a number instead of five, a narrower plate for the coins, smaller gaps. 2: no stars at all. The buttons of Roblox take 164 pixels at the left, on a small phone that is a quarter of the screen
local THUMB = 216 -- pixels: so far from the lower edge the jump button of a tablet begins, and a little air
local WORDS = { Shop = "AUCTION IN", Bell = "BELL!", Auction = "AUCTION", Results = "RESULTS" }
local FIRST = { text = "Go to the auction!", icon = "hammer", go = "stand" } -- his first real auction
local top, side, left, right
local hushed = false
local tight = 0 -- how close together coins, stars and clock stand, see LESS

---------------------------------------------------------------- where he is
local function spot(plot, name) -- a marker of a shop
	local map = workspace:FindFirstChild("Map")
	local shop = map and map:FindFirstChild("Shops") and map.Shops:FindFirstChild("Shop " .. plot)
	local x = shop and shop:FindFirstChild(name, true)
	return x and x.Position
end
local function away(name) -- studs from this marker of his own shop. 0 when nobody knows where he is. A shop that this device has not loaded is far away: a weak phone keeps only what is near
	local at, plot = Hud.where(), State.me.plot
	if not at or not plot then return 0 end
	local home = spot(plot, name)
	return home and (at - home).Magnitude or math.huge
end
function Hud.where()
	local body = Players.LocalPlayer and Players.LocalPlayer.Character
	return body and body:GetPivot().Position
end
function Hud.home(plot) return spot(plot, "OwnerSpot") end
function Hud.far() return away("OwnerSpot") > FAR end
function Hud.left() return math.max((workspace:GetAttribute("NextAuction") or State.ends or 0) - State.now(), 0) end
function Hud.soon() return State.phase == "Shop" and workspace:GetAttribute("Waits") == true end

---------------------------------------------------------------- what is there now
local function guests() return State.me.first and State.me.first.guests or GUESTS end -- nobody has told us anything about him: he knows the game
local function nights() return State.me.extra and State.me.extra.nights or NIGHTS end
local function first() return State.stage() and nights() == 0 and not State.lotMe end -- his first real auction can be reached, and he does not take part yet
local came -- the market day on which he has got his place at the auction
function Hud.waits() return came ~= nil and came == State.day and not State.lotMe end
local function aim() -- the goal. nil = nothing: he waits for his first auction, then no other goal shall lead him away
	if State.me.first and State.me.first.open == false then return nil end -- the lesson is over, and the window YOUR SHOP IS OPEN comes in a moment. Nothing else to press before it
	if nights() == 0 and Hud.waits() then return nil end
	return first() and FIRST or State.me.goal
end
local NEEDS = {
	stock = function() return true end,
	gear = function() return true end,
	auction = function() return guests() >= GUESTS or State.stage() end,
	book = function() return guests() >= GUESTS end,
	jobs = function() return State.me.jobs ~= nil end, -- the server says when
	extras = function() return true end,
}
local there = {} -- the buttons that he has got on this visit
local begun = false -- what is there from the start does not jump in
local said -- the words of the goal
local function look()
	local lesson = State.learning() or not State.ready
	if State.lotMe then came = nil end -- it has begun. Whoever leaves it in the middle needs a new place
	parts.stars.Visible, parts.clock.Visible = not lesson and tight < 2, not lesson
	if lesson then table.clear(there) end
	local new = false
	for name, needs in NEEDS do
		if not lesson and not there[name] and needs() and not (begun and Screens.now) then
			there[name] = true
			if begun then new = true; Ui.pop(parts[name].gui, 0.4) end
		end
		parts[name].gui.Visible = there[name] == true
	end
	if new then Ui.sound("pop") end
	begun = begun or State.ready
	parts.shop.gui.Visible = not lesson and Hud.far() and not (nights() == 0 and Hud.waits()) -- he waits for his first auction. There he stays
	local plus = there.extras == true and Hud.sells()
	parts.plus.Visible, parts.buy.Visible = plus, plus
	parts.coins.Size = UDim2.fromOffset(plus and tight > 0 and 192 or COINS[plus and 2 or 1], 46)
	-- the goal
	local goal, g = parts.goal, aim()
	goal.gui.Visible = g ~= nil and not lesson and not hushed
	if not g then said = nil return end
	local royal = g.go == "stand" or g.go == "tonight"
	goal:set({ color = royal and "royal" or "cream" })
	goal.words.Text, goal.words.TextColor3, goal.ink.Enabled = g.text, royal and Ui.C.white or Ui.C.ink, royal
	goal.picture.Image = Ui.ICONS[g.icon] or Ui.ICONS.star
	local counts = g.have ~= nil and g.need ~= nil and g.need > 0
	goal.meter.gui.Visible = counts
	goal.words.Size = UDim2.new(1, -72, 1, counts and -30 or -8)
	if counts then goal.meter:set(math.clamp(g.have / g.need, 0, 1)) end
	if said and said ~= g.text then Ui.pop(goal.gui, 1.08) end
	said = g.text
end
function Hud.hush(on)
	if hushed == on then return end
	hushed = on
	if parts.goal then look() end
end

---------------------------------------------------------------- soon, the bell, it is on
local warned, rang -- the market day on which a message has said it, and the part of the day for which the button has jumped in
local function soon() -- -> what stands on the purple button, and below it. nil = nothing to say
	if State.learning() or not State.ready or State.lotMe or State.due or Hud.waits() or State.me.first and State.me.first.open == false then return nil end
	local lot = State.lot
	if State.phase == "Shop" then
		local left = Hud.left()
		if Hud.soon() or left > Config.DAY.WARN + Config.DAY.BELL or left <= 0 then return nil end
		local sendable = false
		for _, item in State.items do sendable = sendable or Rules.sendable(item) end
		return "AUCTION SOON! " .. Rules.clock(left), State.me.send and "your item is in" or sendable and "tap to send an item" or "get ready"
	elseif not State.stage() then return nil
	elseif State.phase == "Bell" then return "AUCTION IN " .. Rules.clock(State.left()), "tap to take your place" end
	return "AUCTION IS ON!", lot.stage == "wait" and "tap to join" or "item " .. lot.n .. " of " .. lot.of .. ", tap to join"
end
local function call()
	local b = parts.show
	local text, small = soon()
	local there, can = text ~= nil, not Screens.now
	if there then
		b:set({ text = text, small = small })
		if can and not b.gui.Visible then
			b.gui.Visible = true
			local now = tostring(State.day) .. tostring(State.phase)
			if rang ~= now then rang = now; Ui.pop(b.gui, 0.5); Ui.sound("pop") end -- not again after every window
		end
		if Screens.now and not Screens.busy() and State.phase == "Shop" and warned ~= State.day then -- he looks into a window: there only a message says it
			State.set("toast", { text = "The auction begins soon!", kind = "info", icon = "hammer" })
		end
		warned = State.day
	end
	if not there or not can then b.gui.Visible = false end
end
local function high() return math.max(SHOW[1], 64 - top.AbsoluteSize.Y / Ui.scale) end -- on a big screen the plates of the bar hang further down, see lower
function Hud.low() return parts.show and parts.show.gui.Visible and not Screens.now and high() + SHOW[3] + SHOW[4] or 0 end

---------------------------------------------------------------- where the buttons lead
local function home() State.ask("go", { to = "shop" }) end
function Hud.stand()
	local ok, why = State.ask("stand")
	if ok then
		came = State.day
		if parts.goal then look() end
	end
	return ok, why
end
function Hud.auction() -- from the bell on: go there. Before that, or when nothing is sent in yet: first choose something for tonight. But not for his first real auction, that one he only has to see
	local something = false
	for _, item in State.items do something = something or Rules.sendable(item) end
	if State.stage() and (first() or State.phase ~= "Bell" or State.me.send or not something) then Hud.stand() else Screens.toggle("Tonight") end
end
function Hud.sells() -- can he buy coins? Not everybody may, and not before the packs have a number at Roblox
	local show = State.me.extra and State.me.extra.show or {}
	for _, q in Config.OFFERS do if q.page == "coins" and q.asset ~= 0 and table.find(show, q.id) then return true end end
	return false
end
local WAYS = { -- the goals
	shop = function() if away("InspectSpot") < Config.CUSTOMERS.near and Folk.waiting(State.me.plot) then State.ask("serve") else home() end end, -- the server measures it in the same way
	daily = function() State.ask("go", { to = "daily" }) end,
	tools = function() State.ask("go", { to = "tools" }) end,
	stock = function() Screens.open("Stock") end,
	upgrade = function() Screens.open("Upgrade") end,
	book = function() Screens.open("Book") end,
	tonight = function() Screens.open("Tonight") end,
	stand = function() Hud.auction() end,
}

---------------------------------------------------------------- building
local function pill(parent, o) -- a dark plate with an icon that sticks out
	local f = Ui.plate(parent, { color = "navy", clear = 0.12, round = 14, ink = 3, studs = 0.12, stud = 16, shine = false, at = o.at, box = o.box, pin = o.pin, name = o.name, order = o.order })
	if o.icon then Ui.icon(f, o.icon, { at = UDim2.new(0, -6, 0.5, 0), pin = { 0, 0.5 }, box = { 50, 50 }, z = 3 }) end
	return f
end
local function lower(root) return math.max(27 - root.AbsoluteSize.Y / Ui.scale / 2, 0) end -- on a big screen our plates are higher than the bar of Roblox: so much further down they do not stick out at the top
local function buildTop() -- the bar
	local gui
	top, gui = Ui.layer("HudTop", 3, "top")
	local row = Ui.box(top, { name = "Bar", at = { 8, 0 }, box = UDim2.new(1, -16, 1, 0) })
	Ui.make("UISizeConstraint", row, { MaxSize = Vector2.new(5000, 96) })
	local function sink() row.Position = UDim2.fromOffset(8, lower(top)) end
	sink()
	top:GetPropertyChangedSignal("AbsoluteSize"):Connect(sink)
	local gaps = Ui.list(row, { side = "x", gap = 16, align = "left" })
	local coins = pill(row, { name = "Coins", icon = "coin", box = { COINS[1], 46 }, order = 1 })
	parts.coins = coins
	local money = Ui.text(coins, { text = "...", size = 28, align = "center", at = { 42, 0 }, box = UDim2.new(0, COINS[1] - 50, 1, 0), fit = true, z = 3 })
	parts.plus = Ui.plate(coins, { name = "Plus", color = "green", round = 11, ink = 3, studs = 0.4, stud = 19, at = UDim2.new(1, -4, 0.5, 0), pin = { 1, 0.5 }, box = { 38, 38 }, z = 3, hide = true })
	Ui.icon(parts.plus, "plus", { at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 }, box = { 28, 28 }, z = 4 })
	parts.buy = Ui.make("TextButton", coins, { Name = "Glass", Text = "", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 6, AutoButtonColor = false, Selectable = false, Visible = false }) -- all of it can be tapped, the plus alone is small for a thumb
	parts.buy.Activated:Connect(function()
		if Screens.busy() then return end
		Ui.sound("tap")
		Screens.toggle("Offers", "coins")
	end)
	local last
	State.on("coins", function(n)
		if last and n ~= last then
			Ui.count(money, last, n, Rules.short)
			Ui.pop(coins, n > last and 1.15 or 0.92)
			money.TextColor3 = n > last and Ui.shade(Ui.C.real, 0.45) or Ui.shade(Ui.C.fake, 0.5)
			Ui.tween(money, 0.9, { TextColor3 = Ui.C.white }, "Quad", "In")
		else money.Text = Rules.short(n) end
		last = n
	end)
	local stars = pill(row, { name = "Stars", box = { 138, 46 }, order = 2 })
	parts.stars = stars
	local five = Ui.row(stars, { n = 5, icon = "star", empty = "starempty", size = 26, step = 25, at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 } })
	local one = Ui.box(stars, { name = "One", box = UDim2.fromScale(1, 1) })
	Ui.icon(one, "star", { at = UDim2.new(0, 5, 0.5, 0), pin = { 0, 0.5 }, box = { 30, 30 } })
	local count = Ui.text(one, { text = "", size = 27, align = "center", at = { 34, 0 }, box = UDim2.new(1, -38, 1, 0), fit = true, z = 3 })
	State.on("rep", function(rep) five:set(Rules.stars(rep)); count.Text = tostring(Rules.stars(rep)) end)
	function parts.squeeze(n) -- 0, 1 or 2, see LESS
		tight = n
		gaps.Padding = UDim.new(0, n > 0 and 10 or 16)
		five.gui.Visible, one.Visible = n == 0, n > 0
		stars.Size = UDim2.fromOffset(n > 0 and 78 or 138, 46)
		money.Size = UDim2.new(0, n > 0 and 104 or COINS[1] - 50, 1, 0)
	end
	parts.squeeze(0)
	local clock = pill(row, { name = "Clock", icon = "hammer", box = { 240, 46 }, order = 3 })
	parts.clock = clock
	local word = Ui.text(clock, { text = "", size = 21, align = "center", at = { 42, 0 }, box = UDim2.new(1, -124, 1, 0), fit = true, z = 3, wrap = true, line = 0.85, color = "cream" })
	local time = Ui.text(clock, { text = "", size = 27, align = "center", at = UDim2.new(1, -76, 0, 0), box = UDim2.new(0, 70, 1, 0), z = 3, color = "yellow", fit = true })
	local shown
	RunService.Heartbeat:Connect(function()
		local phase = State.phase
		if not phase then return end
		local t, title = nil, WORDS[phase] or phase
		if Hud.soon() then t, title = "SOON!", "AUCTION"
		elseif phase == "Shop" then t = Rules.clock(Hud.left())
		elseif phase == "Auction" then
			local lot = State.lot
			if lot and lot.stage == "wait" then t, title = Rules.clock(lot.ends - State.now()), "TAKE PART!" -- it begins with the first player who comes
			else t = lot and lot.n .. " / " .. lot.of or "" end
		else t = Rules.clock(State.left()) end
		if word.Text ~= title then word.Text = title end
		if t ~= shown then
			shown = t
			time.Text = t
			if phase == "Bell" then Ui.pop(clock, 1.1) end
		end
	end)
	Screens.on(function(_, mode) gui.Enabled = not mode end)
end
local function buildLevel() -- the upper right corner
	local root = Ui.layer("HudLevel", 45, "top")
	local b = Ui.button(root, { name = "ShopLevel", color = "navylight", at = UDim2.new(1, -8, 0.5, 0), pin = { 1, 0.5 }, box = { LEVEL[2], 48 }, hint = false, click = function()
		if State.ready and not State.learning() and not Screens.busy() then Screens.toggle("Upgrade") end
	end })
	b.gui.Selectable = false
	parts.level = b
	Ui.icon(b.face, "shop", { at = UDim2.new(0, 2, 0.5, 0), pin = { 0, 0.5 }, box = { 44, 44 }, z = 4 })
	local word = Ui.text(b.face, { name = "Word", text = "", size = 23, color = "yellow", align = "left", at = { 48, 0 }, box = UDim2.new(0, 58, 1, 0), fit = true, z = 4 })
	local bar = Ui.bar(b.face, { color = "yellow", at = UDim2.new(0, 108, 0.5, 0), pin = { 0, 0.5 }, box = UDim2.new(1, -116, 0, 26), z = 4 })
	local need = Ui.text(bar.gui, { name = "Need", text = "", size = 21, fit = true, at = { 4, 0 }, box = UDim2.new(1, -8, 1, 0), z = 6 })
	local could
	local function show()
		local level = State.me.shop or 1
		local new = Config.SHOP[level + 1]
		local coins = (State.me.coins or 0) + (new and State.me.build or 0) -- a crown costs coins he has earned
		local price = new and new.price or Config.CROWNS.price[(State.me.crowns or 0) + 1] -- after the last level: the Grand Reopening
		word.Text = "LV " .. level
		local medals, least = Rules.medalCount(State.me), new and new.medals or 0
		local rich = price ~= nil and coins >= price
		local can = rich and medals >= least
		bar:set(price and math.clamp(rich and least > 0 and medals / least or coins / price, 0, 1) or 1, (can or not price) and "green" or "yellow")
		need.Text = not price and "MAX!" or can and (new and "LEVEL UP!" or "REOPEN!") or rich and medals .. "/" .. least .. " MEDALS" or Rules.short(coins) .. " / " .. Rules.short(price)
		if can and could == false then Ui.pop(b.gui, 1.15) end
		could = can
	end
	for _, key in { "coins", "build", "shop", "crowns", "medals", "found" } do State.on(key, show) end
	show()
	local function fit() -- between the clock and the edge
		local free = root.AbsoluteSize.X / Ui.scale - TOPROW
		local n = 0
		while n < 2 and free + LESS[n] < LEVEL[1] do n += 1 end
		if n ~= tight then parts.squeeze(n) end -- the next look sees to the rest
		free += LESS[n]
		b.gui.Size = UDim2.fromOffset(math.clamp(free, LEVEL[1], LEVEL[2]), 48)
		b.gui.Position = UDim2.new(1, -8, 0.5, lower(root))
	end
	fit()
	root:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)
	Ui.resized(fit)
	local function see() b.gui.Visible = not (Screens.busy() and Ui.phone) end
	Screens.on(see)
	Ui.resized(see)
end
function Hud.corners()
	local touch = Ui.touch()
	for i, f in { left, right } do
		f.AnchorPoint = Vector2.new(i - 1, touch and 0 or 1)
		local y = Ui.phone and 0.02 or 0.14 -- a phone is so low that three of them only fit above the thumbs when they begin right at the top
		if not Ui.phone then y = math.clamp(1 - (THUMB + 271 * Ui.scale) / math.max(Ui.size.Y * Ui.scale - 58, 1), 0.02, 0.14) end -- a small tablet is low too. 58: the bar of Roblox
		f.Position = UDim2.new(i - 1, i == 1 and 14 or -14, touch and y or 1, touch and 0 or -14)
	end
end
local function buildSides() -- the big buttons left and right
	local gui
	side, gui = Ui.layer("HudSide", 2)
	left = Ui.box(side, { name = "Left", box = { WIDE, 271 } }) -- three big ones
	Ui.list(left, { gap = 14 })
	right = Ui.box(side, { name = "Right", box = { WIDE, 271 } }) -- three big ones, and the gear beside JOBS: four in one column would reach into the list of all players
	Ui.list(right, { gap = 14 }) -- the light around AUCTION needs this distance
	Hud.corners()
	UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(Hud.corners)
	Ui.resized(Hud.corners)
	local function big(parent, name, o)
		parts[name] = Ui.button(parent, { name = name, icon = o.icon, isize = 56, small = o.word, color = o.color, box = { WIDE, 81 }, order = o.order, key = o.key, click = o.click, hide = true })
		return parts[name]
	end
	big(left, "stock", { icon = "box", word = "ITEMS", color = "orange", order = 1, key = Enum.KeyCode.Q, click = function() Screens.toggle("Stock") end })
	big(left, "book", { icon = "guide", word = "BOOK", color = "teal", order = 2, key = Enum.KeyCode.G, click = function() Screens.toggle("Book") end })
	big(left, "extras", { icon = "cart", word = "SHOP", color = "pink", order = 3, key = Enum.KeyCode.B, click = function() Screens.toggle("Offers") end })
	big(right, "auction", { icon = "hammer", word = "AUCTION", color = "royal", order = 1, key = Enum.KeyCode.T, click = function() Hud.auction() end })
	local mid = Ui.box(right, { name = "Mid", order = 2, box = { WIDE, 81 } })
	big(mid, "jobs", { icon = "check", word = "JOBS", color = "green", key = Enum.KeyCode.J, click = function() Screens.toggle("Jobs") end })
	local low = Ui.box(right, { name = "Low", order = 3, box = { WIDE, 81 } })
	big(low, "shop", { icon = "shop", word = "HOME", color = "blue", key = Enum.KeyCode.H, click = home })
	big(low, "gear", { icon = "gear", word = "", color = "gray", click = function() Screens.toggle("Settings") end })
	parts.gear.gui.Size, parts.gear.gui.AnchorPoint, parts.gear.gui.Position = UDim2.fromOffset(66, 66), Vector2.new(1, 1), UDim2.new(0, -14, 1, 0)
	local function beside() -- as long as there are no JOBS it waits beside HOME. Beside HOME it would lie under the hand that points at HOME
		local on = parts.jobs.gui.Visible
		mid.Visible, parts.gear.gui.Parent = on, on and mid or low
	end
	parts.jobs.gui:GetPropertyChangedSignal("Visible"):Connect(beside)
	beside()
	State.on("jobs", function(j) -- so many of the three jobs of today are done
		local n = 0
		for _, q in j and j.list or {} do if q.done then n += 1 end end
		parts.jobs:set({ small = j and j.list and "JOBS " .. n .. "/" .. #j.list or "JOBS" })
	end)
	State.on("phase", function(phase)
		local now = phase == "Bell" or phase == "Auction"
		parts.clock.BackgroundColor3 = now and Ui.C.royal or Ui.C.navy
		parts.auction:set({ glow = now })
	end)
	-- how many things are in the back room. His trophies stay there, they are nothing to do
	local dot = Ui.plate(parts.stock.gui, { color = "red", round = 13, ink = 2.5, at = { -6, -10 }, box = { 36, 30 }, z = 7, name = "Dot", hide = true })
	local n = Ui.text(dot, { text = "", size = 21, z = 8, ink = false })
	State.on("items", function(items)
		local c = 0
		for _, item in items do if item.at == "back" and not item.trophy then c += 1 end end
		n.Text = tostring(c)
		dot.Visible = c > 0
	end)
	return gui
end
local function buildGoal() -- bottom centre
	local b = Ui.button(side, { name = "Goal", color = "cream", at = UDim2.new(0.5, 0, 1, -14), pin = { 0.5, 1 }, box = { 430, 66 }, hide = true, hint = false, click = function()
		local g = aim()
		if g and WAYS[g.go] then WAYS[g.go]() end
	end })
	parts.goal = b
	b.picture = Ui.icon(b.face, "star", { at = UDim2.new(0, -4, 0.5, 0), pin = { 0, 0.5 }, box = { 60, 60 }, z = 4 })
	b.words = Ui.text(b.face, { text = "", size = 23, color = "ink", ink = 3, fit = true, align = "left", at = { 60, 4 }, box = UDim2.new(1, -72, 1, -8), z = 4 })
	b.ink = b.words:FindFirstChildOfClass("UIStroke")
	b.meter = Ui.bar(b.face, { color = "green", at = UDim2.new(0, 60, 1, -8), pin = { 0, 1 }, box = UDim2.new(1, -72, 0, 15), z = 4 })
end
local function buildShow() -- top centre
	parts.show = Ui.button(side, { name = "Show", text = "", small = " ", icon = "hammer", isize = 58, size = 28, color = "royal", at = UDim2.new(0.5, 0, 0, SHOW[1]), pin = { 0.5, 0 }, box = { SHOW[2], SHOW[3] }, hide = true, hint = false, glow = true, click = function() Hud.auction() end })
	parts.show:set({ glow = true })
	local function fit()
		parts.show.gui.Size = UDim2.fromOffset(SHOW[2] * Ui.popup, SHOW[3]) -- as high as ever: a finger has to hit it
		parts.show.gui.Position = UDim2.new(0.5, 0, 0, high())
	end
	fit()
	top:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)
	Ui.resized(fit)
end

function Hud.start()
	buildTop()
	buildLevel()
	local gui = buildSides()
	buildGoal()
	buildShow()
	local function all() look(); call() end
	Screens.on(function(now) gui.Enabled = now == nil; all() end)
	for _, key in { "me", "phase", "lot", "lotMe" } do State.on(key, all) end
	task.spawn(function() -- he walks, the seconds run, and the lesson ends
		while gui.Parent do task.wait(EVERY); all() end
	end)
end

return Hud
