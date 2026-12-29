--[[
	REAL OR FAKE - tomatoes, eggs and pies that fly to a fake when the stamp has come down. For everybody, for free. Only for show: nothing changes because of them, and nobody can throw at a player.

	Throws.start()                      everybody sees what everybody throws (message `throw`)
	Throws.build(root)                  the three buttons at the bottom left (AuctionScreen)
	Throws.offer(lot)                   the truth is out: at a fake everybody may throw, as often as he wants
	Throws.hide()                       the next item comes, or the window closes
	Throws.parts                        tomato, egg, pie: the buttons
	Throws.fly(what, from)              one of them flies from this place to the table
	Throws.pattern(name)                what it looks like. A test can replace it
]]
local Players, RunService = game:GetService("Players"), game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Game"):WaitForChild("Config"))
local Net = require(ReplicatedStorage.Game:WaitForChild("Net"))
local Ui, State = require(script.Parent.Ui), require(script.Parent.State)
local Throws = { parts = {} }

local SHOW = Config.SHOW
local TABLE = Vector3.new(0, 9, -112) -- where the item stands
local FLOOR = 5.8 -- the round floor of the stage
local FLY, FAR = 0.75, 230 -- seconds, studs: from further away nobody sees it
local MOST = 40 -- so many things may lie there
local LOOK = { tomato = { "red", "fake", "red" }, egg = { "yellow", "white", "yellow" }, pie = { "orange", "cream", "orange" } } -- the button, and the two colours that fly around
local rnd = Random.new()
local lies = {} -- what lies on the stage, the oldest first
local bar, lotKey, open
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
local function burst(at, colors, n, speed)
	local p = Ui.make("Part", workspace, { Name = "Fx", Anchored = true, CanCollide = false, CanQuery = false, CanTouch = false, CastShadow = false, Transparency = 1, Size = Vector3.one, CFrame = CFrame.new(at) })
	for _, c in colors do
		local e = Ui.make("ParticleEmitter", p, { Enabled = false, Texture = Ui.PICTURES.brick, Color = ColorSequence.new(Ui.color(c)), Size = NumberSequence.new(0.6), LightInfluence = 0.4, Speed = NumberRange.new(speed * 0.5, speed), SpreadAngle = Vector2.new(180, 180),
			Acceleration = Vector3.new(0, -30, 0), Drag = 1.4, Lifetime = NumberRange.new(0.8, 1.8), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-260, 260) })
		task.delay(0.03, e.Emit, e, n) -- in the moment when it is made it does not listen yet
	end
	task.delay(2.5, function() p:Destroy() end)
end

---------------------------------------------------------------- one throw. Where it lands is by chance on every device, only the look of the floor differs
local function land(what, m, at)
	m:Destroy()
	burst(at, { LOOK[what][2], LOOK[what][3] }, 9, 16)
	Ui.sound("splat", { at = at })
	local s = Throws.pattern("splat_" .. what)
	if not s then return end
	s = s:Clone()
	local a = rnd:NextNumber(0, 6.28)
	s:PivotTo(CFrame.new(TABLE.X + math.cos(a) * 5, FLOOR + #lies % 5 * 0.01, TABLE.Z + math.abs(math.sin(a)) * 5) * CFrame.Angles(0, a * 3, 0))
	s.Parent = workspace
	keep(s)
end
function Throws.fly(what, from)
	local m = Throws.pattern(what)
	if not m then return end
	m = m:Clone()
	local goal = TABLE + Vector3.new(rnd:NextNumber(-1.2, 1.2), rnd:NextNumber(0.6, 3.4), 2.2)
	m:PivotTo(CFrame.new(from))
	m.Parent = workspace
	Ui.sound("whoosh", { at = from })
	local t0, key = os.clock(), lotKey
	local con
	con = RunService.PreRender:Connect(function()
		local k = (os.clock() - t0) / FLY
		if not m.Parent or lotKey ~= key then con:Disconnect(); m:Destroy() return end -- the next item is here, and this was not meant for it
		if k >= 1 then
			con:Disconnect()
			land(what, m, goal)
			return
		end
		local p = from:Lerp(goal, k) + Vector3.new(0, 4 * 7 * k * (1 - k), 0)
		m:PivotTo(CFrame.new(p) * CFrame.Angles((1 - k) * 7, (1 - k) * 4, 0)) -- turns over and over
	end)
end
local function hand(id) -- where the one who throws stands
	local player = Players:GetPlayerByUserId(id)
	local root = player and player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	return root and root.Position + Vector3.new(0, 3, 0) or TABLE + Vector3.new(0, 0, 40)
end

---------------------------------------------------------------- the buttons
function Throws.build(root)
	bar = Ui.box(root, { name = "Throws", at = UDim2.new(0, 14, 1, -14), pin = { 0, 1 }, box = { 392, 128 }, hide = true, z = 6 })
	Ui.text(bar, { name = "Count", text = "IT'S FAKE! THROW ALL YOU WANT!", size = 24, color = "cream", align = "left", at = { 4, 0 }, box = UDim2.new(1, -4, 0, 32), fit = true })
	for i, what in SHOW.throws do
		parts[what] = Ui.button(bar, { name = what, icon = what, isize = 66, color = LOOK[what][1], at = { (i - 1) * 100, 36 }, box = { 92, 92 }, key = Enum.KeyCode[({ "One", "Two", "Three" })[i]],
			pad = Enum.KeyCode[({ "ButtonX", "ButtonY", "ButtonB" })[i]], click = function() Throws.throw(what) end })
	end
end
function Throws.offer(lot)
	if not bar or lot.truth ~= "fake" then return end
	open = lot
	parts.tomato:set({ glow = true })
	Ui.show(bar, true)
end
function Throws.hide()
	if not open then return end
	open = nil
	parts.tomato:set({ glow = false })
	Ui.show(bar, false)
end
function Throws.throw(what)
	if not open or os.clock() - threw < SHOW.free * 1.3 then return end
	threw = os.clock()
	Net.tell("throw", { what = what }) -- nobody waits for an answer
end

function Throws.start()
	Net.on("throw", function(v)
		if v.n == lotKey and (workspace.CurrentCamera.CFrame.Position - TABLE).Magnitude < FAR and table.find(SHOW.throws, v.what) then Throws.fly(v.what, hand(v.by)) end
	end)

	State.on("lot", function(lot) -- a new item: somebody has cleaned the stage
		local key = lot and lot.run == "big" and lot.stage ~= "over" and lot.n or nil
		if key ~= lotKey then lotKey = key; sweep() end
	end)
end

return Throws
