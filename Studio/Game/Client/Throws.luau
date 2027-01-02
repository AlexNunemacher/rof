--[[
	REAL OR FAKE - tomatoes, eggs and pies that fly to the stage. During the whole auction, for everybody, for free. Only for show: nothing changes because of them, and nobody can throw at a player.
	Only the pigeon that steals the coins (Thief) feels them.

	WHERE THEY LAND   before the stamp: on the round floor beside the thing, where everybody can see it, and now and then on the rooster, who complains. After the stamp: on the thing. The pigeon: always on it.

	Throws.start()                      everybody sees what everybody throws (message `throw`)
	Throws.build(root, mid)             the buttons (AuctionScreen): three big ones at the bottom left, and a small one in the middle column for the time when he looks and bids. It throws one after the other
	Throws.show("small" or "big" or nil, words)      which of them are there. words = what stands above the big ones, glow = a fake lies there, or the pigeon is here
	Throws.parts                        tomato, egg, pie, one (the small button)
	Throws.fly(what, from)              one of them flies from this place to the stage
	Throws.target = fn or nil           -> where the pigeon is now, and fn(true) = it has been hit (Thief)
	Throws.pattern(name)                what it looks like. A test can replace it
]]
local CollectionService, Players, RunService = game:GetService("CollectionService"), game:GetService("Players"), game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Game"):WaitForChild("Config"))
local Net = require(ReplicatedStorage.Game:WaitForChild("Net"))
local Ui, State, Vfx = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Vfx)
local Throws = { parts = {} }
Throws.target = nil -- a function as long as the pigeon is here (Thief)

local SHOW = Config.SHOW
local TABLE = Vector3.new(0, 9, -112) -- where the item stands
local FLOOR = 5.8 -- the round floor of the stage
local FLY, FAR = 0.75, 230 -- seconds, studs: from further away nobody sees it
local MOST = 40 -- so many things may lie there
local LOOK = { tomato = { "red", "red" }, egg = { "yellow", "cream" }, pie = { "orange", "orange" } } -- the button, and the streak behind it in the air. How it bursts: VfxList
local rnd = Random.new()
local lies = {} -- what lies on the stage, the oldest first
local bar, count, mode
local lotKey = 0 -- the number of the thing on the stage, 0 = none yet
local turn = 0 -- so many he has thrown with the small button
local KEEP = 0.25 -- so often the rooster gets one before the stamp
local threw = 0 -- when I threw the last one
local parts = Throws.parts

function Throws.pattern(name) -- made by MapBuilder.ShowThings
	local assets = ReplicatedStorage:FindFirstChild("GameAssets")
	return assets and assets:FindFirstChild("Show") and assets.Show:FindFirstChild(name)
end
local function keep(m)
	table.insert(lies, m)
	if #lies > MOST then table.remove(lies, 1):Destroy() end
end
local function sweep() for _, m in lies do m:Destroy() end; table.clear(lies) end
local function streak(m, what) -- behind it in the air: so the eye can follow it
	local p = m:FindFirstChildWhichIsA("BasePart", true)
	if not p or Ui.calm() then return end
	local a, b = Ui.make("Attachment", p, { Position = Vector3.new(0, 0.55, 0) }), Ui.make("Attachment", p, { Position = Vector3.new(0, -0.55, 0) })
	Ui.make("Trail", p, { Attachment0 = a, Attachment1 = b, Lifetime = 0.2, FaceCamera = true, LightInfluence = 0.3, Color = ColorSequence.new(Ui.color(LOOK[what][2])),
		Transparency = NumberSequence.new(0.35, 1), WidthScale = NumberSequence.new(1, 0.1) })
end

---------------------------------------------------------------- one throw. Where it lands is by chance on every device, only the look of the floor differs
local function land(what, m, at, who, spot)
	m:Destroy()
	Vfx.play(what, at)
	Ui.sound("splat", { at = at })
	if who == "thief" then if Throws.target then Throws.target(true) end return end
	if who == "host" then workspace:SetAttribute("HostSays", "OUCH") return end -- only on this device. Scripts/MarketFolk makes words out of it
	local s = Throws.pattern("splat_" .. what)
	if not s then return end
	s = s:Clone()
	local a = rnd:NextNumber(0, 6.28)
	spot = spot or Vector3.new(TABLE.X + math.cos(a) * 5, FLOOR, TABLE.Z + math.abs(math.sin(a)) * 5)
	s:PivotTo(CFrame.new(spot + Vector3.new(0, #lies % 5 * 0.01, 0)) * CFrame.Angles(0, a * 3, 0))
	s.Parent = workspace
	keep(s)
end
local function rooster() -- where his head is, nil = he takes a break, or this device does not have him
	if (workspace:GetAttribute("Host") or "") ~= "" then return nil end
	for _, m in CollectionService:GetTagged("Folk") do
		if m:GetAttribute("Kind") == "rooster" then return m:GetPivot().Position + Vector3.new(0, 5, 1) end
	end
	return nil
end
local function aim() -- -> the place, who is there, and where its splat lies
	local lot = State.lot
	if Throws.target then return Throws.target(), "thief" end
	if lot and lot.stage == "reveal" and (lot.truth or lot.ran) then return TABLE + Vector3.new(rnd:NextNumber(-1.2, 1.2), rnd:NextNumber(0.6, 3.4), 2.2) end
	local host = rnd:NextNumber() < KEEP and rooster()
	if host then return host, "host" end
	local a, r = rnd:NextNumber(-1.2, 1.2), rnd:NextNumber(6, 10)
	local spot = Vector3.new(TABLE.X + math.sin(a) * r, FLOOR, TABLE.Z + math.cos(a) * r)
	return spot + Vector3.new(0, 0.5, 0), nil, spot
end
function Throws.fly(what, from)
	local m = Throws.pattern(what)
	if not m then return end
	m = m:Clone()
	local goal, who, spot = aim()
	m:PivotTo(CFrame.new(from))
	m.Parent = workspace
	streak(m, what)
	Ui.sound("whoosh", { at = from })
	local t0, key = os.clock(), lotKey
	local con
	con = RunService.PreRender:Connect(function()
		local k = (os.clock() - t0) / FLY
		if not m.Parent or lotKey ~= key then con:Disconnect(); m:Destroy() return end -- the next item is here, and this was not meant for it
		if who == "thief" and Throws.target then goal = Throws.target() end -- it flies on meanwhile
		if k >= 1 then
			con:Disconnect()
			land(what, m, goal, who, spot)
			return
		end
		local p = from:Lerp(goal, k) + Vector3.new(0, 4 * 7 * k * (1 - k), 0)
		m:PivotTo(CFrame.new(p) * CFrame.Angles((1 - k) * 7, (1 - k) * 4, 0)) -- turns over and over
	end)
end
local function hand(id) -- where the one who throws stands
	if type(id) == "string" then -- a computer bidder: his stand
		local map = workspace:FindFirstChild("Map")
		for _, p in State.lot and State.lot.people or {} do
			if p.id ~= id or not p.spot then continue end
			local x = map
			for _, name in { "Yard", "Auction yard", "Bid stand " .. p.spot, "BidSpot_" .. p.spot } do x = x and x:FindFirstChild(name) end
			if x then return x.Position + Vector3.new(0, 3, 0) end
		end
		return TABLE + Vector3.new(0, 0, 40)
	end
	local player = Players:GetPlayerByUserId(id)
	local root = player and player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	return root and root.Position + Vector3.new(0, 3, 0) or TABLE + Vector3.new(0, 0, 40)
end

---------------------------------------------------------------- the buttons
local function next() return SHOW.throws[turn % #SHOW.throws + 1] end
function Throws.build(root, mid)
	parts.one = Ui.button(mid, { name = "Throw", icon = next(), isize = 40, small = "THROW", color = "pink", at = UDim2.new(0, 14, 1, -12), pin = { 0, 1 }, box = { 92, 82 }, key = Enum.KeyCode.T, pad = Enum.KeyCode.ButtonL1, click = function()
		if not Throws.throw(next()) then return end
		turn += 1
		parts.one:set({ icon = next() })
	end })
	parts.one.gui.Visible = false
	bar = Ui.box(root, { name = "Throws", at = UDim2.new(0, 14, 1, -14), pin = { 0, 1 }, box = { 392, 128 }, hide = true, z = 6 })
	count = Ui.text(bar, { name = "Count", text = "", size = 24, color = "cream", align = "left", at = { 4, 0 }, box = UDim2.new(1, -4, 0, 32), fit = true })
	for i, what in SHOW.throws do
		parts[what] = Ui.button(bar, { name = what, icon = what, isize = 66, color = LOOK[what][1], at = { (i - 1) * 100, 36 }, box = { 92, 92 }, key = Enum.KeyCode[({ "One", "Two", "Three" })[i]],
			pad = Enum.KeyCode[({ "ButtonX", "ButtonY", "ButtonB" })[i]], click = function() Throws.throw(what) end })
	end
end
function Throws.show(want, words, glow)
	if not bar then return end
	parts.one.gui.Visible = want == "small"
	if want == "big" then
		if words and count.Text ~= words then count.Text = words; if mode == "big" then Ui.pop(count, 1.1) end end
		parts.tomato:set({ glow = glow == true })
	end
	if mode == want then return end
	local was = mode
	mode = want
	if want == "big" then Ui.show(bar, true) elseif was == "big" then Ui.show(bar, false, want == "small" and 0 or nil) end -- small: the card of the next thing comes now, and it lies in the same place
end
function Throws.throw(what) -- -> true when it flies
	if not mode or os.clock() - threw < SHOW.free * 1.3 then return false end
	threw = os.clock()
	Net.tell("throw", { what = what }) -- nobody waits for an answer
	return true
end

function Throws.start()
	Net.on("throw", function(v)
		if v.n == lotKey and (workspace.CurrentCamera.CFrame.Position - TABLE).Magnitude < FAR and table.find(SHOW.throws, v.what) then Throws.fly(v.what, hand(v.by)) end
	end)

	State.on("lot", function(lot) -- a new item: somebody has cleaned the stage
		local key = lot and lot.run == "big" and lot.stage ~= "over" and lot.n or 0
		if key ~= lotKey then lotKey = key; sweep() end
	end)
end

return Throws
