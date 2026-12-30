--[[
	REAL OR FAKE - the PAINT SHOP: my shop gets new colors, or a whole theme. He sees everything at once on his real shop, and trying costs nothing. Only looks, never anything that helps to win.

	Screens.open("Paint")               the paints. "wheel", "candy", "space" (the id of an offer with a place): its page, and that theme is on already
	Three pages    PAINTS: finished ones for coins, his own colors are free        COLOR WHEEL: every part in one of 305 colors, a pass for Robux        THEMES: passes too
	Nobody spins the wheel, he picks a color: with a finger or the mouse he can slide over it, with a controller he walks over the studs and presses A.

	PaintScreen.parts      paints, wheel, themes: the tabs      main: buy it, put it on      back      plain, <paint>: the cards      walls, roof, trim, letters, floor, light1 .. light5: the wheel      none, <theme>
	PaintScreen.touch(point)      a finger on the wheel, in pixels. PaintScreen.spot(i) -> the middle of a stud
	PaintScreen.view(cf, level, size, side) -> CFrame      where the camera stands in front of a shop. size = of the screen, side = so much of its width the window covers
	PaintScreen.look()            the camera, in every frame
	PaintScreen.wait(seconds)     a test can make it shorter

	The server paints (Server/Style). This window only tells it what to show, at most once in REST seconds.
]]
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local ReplicatedStorage, RunService, UserInputService = game:GetService("ReplicatedStorage"), game:GetService("RunService"), game:GetService("UserInputService")
local Config, Paint, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Paint")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Offers, Need, View = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.OffersScreen), require(script.Parent.NeedScreen), require(script.Parent.View)
local Shop = { name = "Paint", mode = true, parts = {} }
local parts = Shop.parts
local AREAS, PAINTS = Config.PAINT, Config.PAINTS
local WIDE, EDGE, TAB, LOW, GAP = 480, 12, 66, 76, 10 -- the window, its edge, the tabs, the buttons at the bottom, the room between things
local CARD, AREA, STEP, LIGHT = 104, 112, 37, 44 -- a paint, the buttons beside the wheel, from stud to stud, the five steps from bright to dark
local LEVEL = 66 -- the level of his shop stands in the corner (Hud): the window begins below it. Not on a phone, there it goes away
local AGAIN = 60 -- seconds: so often the server hears that he still tries this (Style.HOLD)
local EARLY, REST = 0.3, 0.15 -- the press that opened this window must not press a button in it too. And so long between two pictures of his shop
local ANGLE = 70 -- the camera, in degrees
local HALF, FRONT, HIGH = 17.5, 11, { 11.5, 16, 20, 22.5 } -- studs: half a shop with its posts, its front, half the height of the four buildings
local FREE = { id = "plain", name = "My old colors", price = 0 }
local PAGES = {
	{ name = "paints", title = "PAINTS", color = "teal", key = Enum.KeyCode.Q, pad = Enum.KeyCode.ButtonL1 },
	{ name = "wheel", title = "WHEEL", color = "pink", key = Enum.KeyCode.R, pad = Enum.KeyCode.ButtonR1 },
	{ name = "themes", title = "THEMES", color = "purple", key = Enum.KeyCode.F, pad = Enum.KeyCode.ButtonY },
}
local themes, list = {}, { plain = FREE }
for _, q in Config.OFFERS do if q.wear == "theme" then table.insert(themes, q) end end
for _, q in PAINTS do list[q.id] = q end
local gui = { pages = {}, dots = {}, stripes = {} }
local now, since = PAGES[1], 0
local pick = { id = "plain" } -- what his shop shows: a paint, "plain" or "own", and a theme
local mix, area, row = {}, 1, 1 -- his own colors { walls = number, ... }, the part he paints now, how bright
local busy = false -- a wish is on its way
local wish -- the pass whose window of Roblox he has opened here: when it has come, he gets at once what he saw
local shot, asking, again = nil, false, false -- the camera, a picture is on its way, and one more after it
local finger -- the finger or the mouse that slides over the wheel
local said = 0 -- when we have told the server the last time what he tries
local render, choose

local function style() return State.me.style or { paint = "plain", paints = {}, own = {} } end
local function extra() return State.me.extra or { owns = {}, look = {} } end
local function owns(id) return extra().owns[id] == true end -- also in a free trial
local function keeps(id) return owns(id) and not (extra().trial or {})[id] end -- his for ever
local function has(id) return id == "plain" or list[id].price == 0 or style().paints[id] == true end
local function worn() return style().paint end
local function dressed() return extra().look.theme or nil end -- the theme he wears
local function coins() return (State.me.coins or 0) + (State.me.build or 0) end
local function house()
	local map, plot = workspace:FindFirstChild("Map"), State.me.plot
	return map and plot and map:FindFirstChild("Shops") and map.Shops:FindFirstChild("Shop " .. plot)
end

---------------------------------------------------------------- his shop shows it
function Shop.wait(seconds) task.wait(seconds) end
local function words(act)
	local w = { act = act, id = pick.id, theme = pick.theme or "none" }
	for _, a in AREAS do w[a.id] = mix[a.id] end
	return w
end
local function show()
	if Screens.now ~= "Paint" then return end
	if asking then again = true return end
	asking = true
	task.spawn(function()
		repeat
			again = false
			said = os.clock()
			State.tell("paint", words("try"))
			Shop.wait(REST)
		until not again or Screens.now ~= "Paint"
		asking = false
	end)
end
local function near(color) -- the number of the color of the wheel that comes closest
	local best, far = 0, math.huge
	for n = 0, Paint.COLORS - 1 do
		local c = Paint.color(n)
		local d = (c.R - color.R) ^ 2 + (c.G - color.G) ^ 2 + (c.B - color.B) ^ 2
		if d < far then best, far = n, d end
	end
	return best
end
local function start() -- his own colors begin with the ones he sees now, so the shop does not jump when he changes only one part
	if next(mix) or not list[pick.id] or not list[pick.id].colors then return end
	for id, c in Paint.of(list[pick.id].colors) do mix[id] = near(c) end
end

---------------------------------------------------------------- the camera stands in front of the shop, and he sees it beside the window
function Shop.view(cf, level, size, side)
	local tan, aspect = math.tan(math.rad(ANGLE / 2)), size.X / size.Y
	local high = HIGH[level] or HIGH[#HIGH]
	local far = math.max(HALF / (tan * aspect * (1 - side)), high / tan)
	return cf * CFrame.new(side * far * tan * aspect, high + 0.5, FRONT + far)
end
function Shop.look()
	local cam, h, plot = workspace.CurrentCamera, house(), State.me.plot
	if not cam or not h then return end
	local layout, room = ReplicatedStorage:FindFirstChild("MarketLayout"), nil
	for _, r in layout and require(layout).ROOMS or {} do if r.shop == plot then room = r.cf end end
	if not room then return end
	if cam.CameraType ~= Enum.CameraType.Scriptable then cam.CameraType = Enum.CameraType.Scriptable end
	cam.FieldOfView = ANGLE
	cam.CFrame = Shop.view(room, h:GetAttribute("Level") or 1, cam.ViewportSize, gui.side.AbsoluteSize.X / math.max(cam.ViewportSize.X, 1))
	cam.Focus = CFrame.new(room.Position)
end

---------------------------------------------------------------- what he wants
local function early() return os.clock() - since < EARLY end
local function ask(...) -- one wish after the other
	if busy then return false end
	busy = true
	render()
	local ok = State.ask(...)
	busy = false
	return ok
end
local function put() -- he keeps what he sees: a paint he has, his own colors, or his old ones
	if ask("paint", words("use")) then Ui.sound("page") end
	render()
end
local function dress(id) -- a theme brings its own colors along. nil: he takes his off
	local on = dressed()
	if on ~= id and not ask("offer", { act = "wear", id = id or on, on = id ~= nil }) then render() return end
	if id and worn() ~= "plain" then pick.id = "plain"; ask("paint", words("use")) end
	Ui.sound("page")
	render()
end
local function buy(q)
	if coins() < q.price then
		Need.ask({ need = q.price, what = q.name, icon = "paint", back = "Paint" })
		return
	end
	if ask("paint", { act = "buy", id = q.id }) then
		Ui.sound("pay")
		Ui.pop(parts[q.id].gui, 1.06)
	end
	render()
end
local function get(id) wish = id; Offers.get(id) end
local function came() -- what he has bought here is there: his shop keeps it
	if not wish or not keeps(wish) then return end
	local id = wish
	wish = nil
	if Screens.now ~= "Paint" then return end
	if id == "wheel" then if pick.id == "own" then put() end else pick.theme = id; dress(id) end
end
local function turn(p)
	if now == p or early() then return end
	now = p
	if p.name == "wheel" and next(mix) and pick.id ~= "own" and worn() == "own" then pick.id = "own"; show() end
	render()
	choose()
end
local function take(id) -- a card
	if early() then return end
	pick.id = id
	render()
	show()
end
local function wear(id) -- tries a theme on. In its own colors: his paint would hide them
	if early() then return end
	pick.theme, pick.id = id, id and "plain" or worn()
	render()
	show()
end
local function color(n)
	if early() then return end
	local id = AREAS[area].id
	if mix[id] == n and pick.id == "own" then return end
	start()
	mix[id], pick.id = n, "own"
	render()
	show()
end

---------------------------------------------------------------- the wheel
function Shop.spot(i)
	local x, p, k = gui.wheel, Paint.spots[i], gui.wheel.AbsoluteSize.X / gui.wheel.Size.X.Offset
	return x.AbsolutePosition + x.AbsoluteSize / 2 + Vector2.new(p[1], p[2]) * STEP * k
end
function Shop.touch(at)
	local best, far = nil, math.huge
	for i in Paint.spots do
		local d = (Shop.spot(i) - at).Magnitude
		if d < far then best, far = i, d end
	end
	if far > STEP * 1.2 * gui.wheel.AbsoluteSize.X / gui.wheel.Size.X.Offset then return end -- he has slid off the wheel
	color(Paint.number(best, row))
end
local function buildWheel(page)
	for i, a in AREAS do
		local b = Ui.button(page, { name = a.id, text = a.name, size = 21, color = "navylight", at = UDim2.fromScale(0, (i - 1) / #AREAS), box = UDim2.new(0, AREA, 1 / #AREAS, -6), click = function()
			if early() then return end
			area = i
			if mix[a.id] then row = select(2, Paint.where(mix[a.id])) end
			render()
		end })
		b.label.Size = UDim2.new(1, -8, 1, -20)
		b.label.Position = UDim2.fromOffset(4, 0)
		gui.stripes[a.id] = Ui.plate(b.face, { name = "Now", color = "gray", round = 6, ink = 2, shine = false, at = UDim2.new(0, 8, 1, -7), pin = { 0, 1 }, box = UDim2.new(1, -16, 0, 14), z = 5 })
		parts[a.id] = b
	end
	local right = Ui.box(page, { name = "Colors", at = { AREA + 8, 0 }, box = UDim2.new(1, -AREA - 8, 1, 0) })
	local wide, high = STEP * 9, STEP * 8
	local wheel = Ui.box(right, { name = "Wheel", at = UDim2.new(0.5, 0, 0.5, -(LIGHT + GAP) / 2), pin = { 0.5, 0.5 }, box = { wide, high } })
	wheel.Active = true
	gui.wheel = wheel
	for i, p in Paint.spots do
		local dot = Ui.plate(wheel, { name = "Dot" .. i, color = Paint.color(Paint.number(i, 1)), studs = 0.55, stud = STEP - 4, round = 10, ink = 2, shine = false,
			at = UDim2.new(0.5, p[1] * STEP, 0.5, p[2] * STEP), pin = { 0.5, 0.5 }, box = { STEP - 3, STEP - 3 } })
		dot.Selectable = true
		dot.SelectionGained:Connect(function() if Ui.controller() then color(Paint.number(i, row)) end end)
		gui.dots[i] = dot
	end
	gui.ring = Ui.box(wheel, { name = "Ring", pin = { 0.5, 0.5 }, box = { STEP + 5, STEP + 5 }, z = 4, hide = true })
	Ui.round(gui.ring, 13)
	Ui.ink(gui.ring, 5, "white")
	local function tip(i) return i.UserInputType == Enum.UserInputType.Touch or i.UserInputType == Enum.UserInputType.MouseButton1 end
	wheel.InputBegan:Connect(function(i)
		if not tip(i) or i.UserInputState ~= Enum.UserInputState.Begin then return end
		finger = i
		Shop.touch(Vector2.new(i.Position.X, i.Position.Y))
	end)
	UserInputService.InputChanged:Connect(function(i)
		if finger and (i == finger or finger.UserInputType == Enum.UserInputType.MouseButton1 and i.UserInputType == Enum.UserInputType.MouseMovement) then Shop.touch(Vector2.new(i.Position.X, i.Position.Y)) end
	end)
	UserInputService.InputEnded:Connect(function(i) if i == finger or finger and i.UserInputType == finger.UserInputType and i.UserInputType == Enum.UserInputType.MouseButton1 then finger = nil end end)
	for n = 1, Paint.ROWS do -- from bright to dark
		parts["light" .. n] = Ui.button(right, { name = "Light" .. n, color = "gray", at = UDim2.new((n - 1) / Paint.ROWS, 0, 1, 0), pin = { 0, 1 }, box = UDim2.new(1 / Paint.ROWS, -6, 0, LIGHT), click = function()
			if early() then return end
			row = n
			local id = AREAS[area].id
			if mix[id] then color(Paint.number(Paint.where(mix[id]), n)) else render() end
		end })
	end
end

---------------------------------------------------------------- the two other pages
local function buildPaints(page)
	local scroll = Ui.scroll(page, { box = UDim2.new(1, 8, 1, 0) })
	Ui.pad(scroll, { 4, 4, 10, 8 })
	Ui.grid(scroll, { cell = { 214, CARD }, gap = GAP, align = "left" })
	for i, q in { FREE, table.unpack(PAINTS) } do
		local b = Ui.button(scroll, { name = q.id, color = "navylight", order = i, click = function() take(q.id) end })
		parts[q.id] = b
		Ui.text(b.face, { name = "Title", text = q.name, size = 23, fit = true, at = { 8, 6 }, box = UDim2.new(1, -16, 0, 30), z = 4 })
		if q.colors then for n, c in q.colors do Ui.plate(b.face, { name = "Color" .. n, color = Color3.fromRGB(table.unpack(c)), round = 6, ink = 2, shine = false, at = UDim2.new(0, 9 + (n - 1) * 23, 1, -10), pin = { 0, 1 }, box = { 21, 40 }, z = 4 }) end
		else Ui.icon(b.face, "shop", { at = UDim2.new(0, 12, 1, -6), pin = { 0, 1 }, box = { 50, 50 }, z = 4 }) end
		b.price = Ui.text(b.face, { name = "Price", text = "", size = q.prize and 21 or 23, color = "yellow", fit = true, wrap = q.prize ~= nil, line = 0.85, at = UDim2.new(1, -8, 1, -10), pin = { 1, 1 }, box = { 78, 40 }, z = 4 })
		b.check = Ui.icon(b.face, "check", { at = UDim2.new(1, -24, 1, -8), pin = { 1, 1 }, box = { 44, 44 }, z = 4, hide = true })
	end
end
local function buildThemes(page)
	local all = { { id = "none", name = "No theme", icon = "shop" }, table.unpack(themes) }
	for i, q in all do
		parts[q.id] = Ui.button(page, { name = q.id, text = string.upper(q.name), small = " ", icon = q.icon, isize = 84, size = 32, color = "navylight", at = UDim2.fromScale(0, (i - 1) / #all), box = UDim2.new(1, 0, 1 / #all, -GAP),
			click = function() wear(q.id ~= "none" and q.id or nil) end })
	end
end

function Shop.build(root)
	Ui.make("TextButton", root, { Name = "Glass", Text = "", BackgroundTransparency = 1, Size = UDim2.fromScale(1, 1), ZIndex = 0, AutoButtonColor = false, Selectable = false, Modal = true }) -- frees the mouse, see Ui.panel
	local side = Ui.plate(root, { name = "Side", color = "navy", clear = 0.06, round = 18, studs = 0.1, stud = 30, shine = false, ink = 4, pin = { 1, 0 } })
	side.Active = true
	gui.side = side
	Ui.make("UISizeConstraint", side, { MaxSize = Vector2.new(WIDE, 640) })
	local function fit()
		local top = Ui.phone and 10 or LEVEL
		side.Position, side.Size = UDim2.new(1, -10, 0, top), UDim2.new(0, WIDE, 1, -top - 10)
	end
	fit()
	Ui.resized(fit)
	local body = Ui.box(side, { name = "Body", at = { EDGE, EDGE }, box = UDim2.new(1, -EDGE * 2, 1, -EDGE * 2) })
	for i, p in PAGES do
		parts[p.name] = Ui.button(body, { name = p.title, text = p.title, size = 26, color = p.color, at = UDim2.fromScale((i - 1) / #PAGES, 0), box = UDim2.new(1 / #PAGES, -6, 0, TAB), key = p.key, pad = p.pad, click = function() turn(p) end })
		gui.pages[p.name] = Ui.box(body, { name = p.name, at = { 0, TAB + GAP }, box = UDim2.new(1, 0, 1, -TAB - LOW - GAP * 2) })
	end
	buildPaints(gui.pages.paints)
	buildWheel(gui.pages.wheel)
	buildThemes(gui.pages.themes)
	parts.back = Ui.button(body, { name = "Back", text = "BACK", size = 27, color = "red", at = UDim2.fromScale(0, 1), pin = { 0, 1 }, box = { 122, LOW }, key = Enum.KeyCode.X, pad = Enum.KeyCode.ButtonB, click = function() if not early() then Screens.close("Paint") end end })
	parts.main = Ui.button(body, { name = "Main", text = "", icon = "coin", isize = 46, size = 32, at = UDim2.fromScale(1, 1), pin = { 1, 1 }, box = UDim2.new(1, -132, 0, LOW), key = Enum.KeyCode.E, pad = Enum.KeyCode.ButtonX,
		click = function() if not early() and gui.act then gui.act() end end, refused = function() if not early() and gui.sorry then gui.sorry() end end })
	for _, key in { "coins", "build", "style" } do State.on(key, function() render() end) end
	Offers.on(function() came(); render() end)
end

---------------------------------------------------------------- show it
local function main(o, act, sorry) -- the big button. No act: there is nothing to do
	o.on, o.small, o.icon = act ~= nil and not busy, o.small or "", o.icon or false
	o.glow = o.on and o.glow == true
	gui.act, gui.sorry = act, sorry
	parts.main:set(o)
end
local function pay(id, small) -- for Robux: the live price
	local face = Offers.face(id)
	main({ text = face.text, small = face.small ~= "" and face.small or small, color = "green", glow = false }, face.on and function() get(id) end or nil, function() Offers.sorry(id) end)
end
local function drawPaints()
	for id, q in list do
		local b, mine = parts[id], has(id)
		local on = worn() == id
		b:set({ glow = pick.id == id, color = on and "real" or "navylight" })
		b.check.Visible = on
		b.price.Visible = not on
		b.price.Text = mine and (q.price == 0 and "FREE" or "YOURS") or q.prize or Rules.short(q.price)
		b.price.TextColor3 = Ui.color(not mine and q.prize and "pink" or "yellow")
	end
	local q = list[pick.id]
	if not q then main({ text = "PICK A PAINT!", color = "teal" })
	elseif worn() == q.id then main({ text = "YOU HAVE IT ON!", color = "teal" })
	elseif has(q.id) then main({ text = "PUT IT ON", color = "green", glow = true }, put)
	elseif q.prize then main({ text = "A PRIZE!", small = "you get it for " .. q.prize, icon = "lock", color = "purple" }) -- nobody can buy it
	elseif coins() < q.price then main({ text = Rules.money(q.price), small = "you need " .. Rules.money(q.price - coins()) .. " more", icon = "coin", color = "orange" }, function() buy(q) end)
	else main({ text = "BUY " .. Rules.money(q.price), icon = "coin", color = "green", glow = true }, function() buy(q) end) end
end
local function drawWheel()
	for i, a in AREAS do
		parts[a.id]:set({ color = i == area and "pink" or "navylight" })
		local n = mix[a.id]
		gui.stripes[a.id].Visible = n ~= nil
		if n then gui.stripes[a.id].BackgroundColor3 = Paint.color(n) end
	end
	local n = mix[AREAS[area].id]
	local at, step = nil, nil
	if n then at, step = Paint.where(n) end
	if gui.row ~= row then -- the whole wheel gets darker
		gui.row = row
		for i, dot in gui.dots do dot.BackgroundColor3 = Paint.color(Paint.number(i, row)) end
	end
	gui.ring.Visible = at ~= nil and step == row
	if at then gui.ring.Position = gui.dots[at].Position end
	for k = 1, Paint.ROWS do parts["light" .. k]:set({ color = Paint.color(Paint.number(at or 1, k)), glow = k == row }) end
	local same = worn() == "own" and pick.id == "own"
	for _, a in AREAS do same = same and style().own[a.id] == mix[a.id] end
	if pick.id ~= "own" then main({ text = "PICK A COLOR!", color = "teal" })
	elseif same and keeps("wheel") then main({ text = "YOU HAVE IT ON!", color = "teal" })
	elseif not same and owns("wheel") then main({ text = "PUT IT ON", color = "green", glow = true }, put)
	else pay("wheel", "yours for ever") end
end
local function drawThemes()
	local on = dressed()
	for _, q in themes do
		local face, mine = Offers.face(q.id), keeps(q.id)
		parts[q.id]:set({ glow = pick.theme == q.id, color = on == q.id and "real" or "navylight", small = on == q.id and "You have it on!" or mine and "It is yours!" or "Try it, it costs nothing!", text = string.upper(q.name) })
		if not mine and face.on then parts[q.id]:set({ small = "Try it for free! " .. face.text }) end
	end
	parts.none:set({ glow = pick.theme == nil, color = on and "navylight" or "real", small = "just my shop" })
	local id = pick.theme
	if id == on and (not on or keeps(on)) then main({ text = on and "YOU HAVE IT ON!" or "PICK A THEME!", color = "teal" })
	elseif not id then main({ text = "TAKE IT OFF", color = "orange" }, function() dress(nil) end)
	elseif id ~= on and owns(id) then main({ text = "PUT IT ON", color = "green", glow = true }, function() dress(id) end)
	else pay(id, "yours for ever") end
end
function render()
	if Screens.now ~= "Paint" then return end
	for _, p in PAGES do
		gui.pages[p.name].Visible = p == now
		parts[p.name]:set({ color = p == now and p.color or "navylight" })
	end
	if now.name == "paints" then drawPaints() elseif now.name == "wheel" then drawWheel() else drawThemes() end
end
function choose() -- where a controller starts
	Ui.choose(now.name == "paints" and (parts[pick.id] or parts.plain) or now.name == "wheel" and parts[AREAS[area].id] or parts[pick.theme or "none"])
end

function Shop.open(what)
	since = os.clock()
	local offer
	for _, q in Config.OFFERS do if q.id == what then offer = q end end
	now = PAGES[1]
	for _, p in PAGES do if offer and p.name == offer.place then now = p end end
	mix, area, row, wish = table.clone(style().own), 1, 1, nil
	pick = { id = worn(), theme = dressed() }
	if mix.walls then row = select(2, Paint.where(mix.walls)) end
	if offer and offer.wear == "theme" then pick.theme, pick.id = offer.id, "plain" end
	if not house() then State.tell("go", { to = "shop" }) end -- a weak phone has only what is near: it brings him there
	if shot then shot:Disconnect() end
	shot = RunService.RenderStepped:Connect(function()
		Shop.look()
		if os.clock() - said > AGAIN then show() end
	end)
	render()
	show()
	choose()
	task.spawn(Offers.ask, "Paint")
end
function Shop.close()
	if shot then shot:Disconnect(); shot = nil end
	finger, again = nil, false
	State.tell("paint", { act = "done" })
	local cam = workspace.CurrentCamera
	if cam and cam.CameraType == Enum.CameraType.Scriptable then cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 70 end
	View.again()
end

return Shop
