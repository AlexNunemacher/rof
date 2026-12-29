--[[
	REAL OR FAKE - the Market Party (Config.OFFERS): balloons and fireworks over the whole market, and everybody reads who gives it. Only for show.
	The server writes Party (a name) and PartyEnds (the time) onto workspace (Server/Offers), every device draws its own party.

	Party.start()
	Party.on() -> name or nil         is there one now?
	Party.boom(at), Party.balloon(at)      one firework, one balloon that flies away
]]
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Fx, Line, State, Toasts, Ui = require(script.Parent.Fx), require(script.Parent.Line), require(script.Parent.State), require(script.Parent.Toasts), require(script.Parent.Ui)
local Party = { wait = task.wait }

local SKY = { { 0, 30 }, { -45, 60 }, { 45, 60 }, { -45, -20 }, { 45, -20 }, { 0, 90 }, { 0, -45 } } -- over the streets and the fountain: x, z
local HIGH, FAR = 34, 260 -- studs: so high the fireworks are, and from further away nobody sees anything
local BOOM, BALLOONS, RISE = 1.7, 10, 9 -- seconds from one firework to the next, balloons in this time, and so many seconds one of them flies
local MINE = 4 -- so many of them rise round the one who looks
local COLORS = { "red", "yellow", "blue", "real", "pink", "purple" }
local rnd = Random.new()

function Party.on()
	local name, ends = workspace:GetAttribute("Party"), workspace:GetAttribute("PartyEnds")
	return name and ends and State.now() < ends and name or nil
end
local function near(at) return (workspace.CurrentCamera.CFrame.Position - at).Magnitude < FAR end
function Party.boom(at) if near(at) then Fx.play("fireworks", at, 2.8, true) end end
function Party.balloon(at)
	local assets = ReplicatedStorage:FindFirstChild("GameAssets")
	local m = near(at) and assets and assets:FindFirstChild("Show") and assets.Show:FindFirstChild("balloon")
	if not m then return end
	m = m:Clone()
	local skin = m:FindFirstChild("Skin", true)
	if skin then skin.Color = Ui.color(COLORS[rnd:NextInteger(1, #COLORS)]) end
	m:PivotTo(CFrame.new(at))
	m.Parent = workspace
	local root = m:FindFirstChildWhichIsA("BasePart", true)
	for _, p in m:GetDescendants() do -- all other parts hang on this one, so only one has to move
		if p:IsA("BasePart") and p ~= root then
			p.Anchored = false
			local w = Ui.make("WeldConstraint", p, { Part0 = root })
			w.Part1 = p
		end
	end
	Ui.tween(root, RISE, { CFrame = root.CFrame * CFrame.new(rnd:NextNumber(-6, 6), 46, rnd:NextNumber(-6, 6)) }, "Sine", "In").Completed:Once(function() m:Destroy() end)
end

local function run(name) -- until it is over
	task.spawn(function() -- never over a window, a talk goes on behind it
		if Line.turn("rank", { life = 20, still = function() return Party.on() == name end }) then Toasts.big({ title = "MARKET PARTY!", text = "Thank you, " .. name .. "!", icon = "balloon", color = "pink" }) end
	end)
	local i = 0
	while Party.on() == name do
		i += 1
		local q = SKY[i % #SKY + 1]
		if not Ui.calm() then Party.boom(Vector3.new(q[1] + rnd:NextNumber(-8, 8), HIGH, q[2] + rnd:NextNumber(-8, 8))) end
		local eye = workspace.CurrentCamera.CFrame.Position
		for n = 1, BALLOONS do
			local b = SKY[rnd:NextInteger(1, #SKY)]
			local x, z, wide = b[1], b[2], 14
			if n <= MINE then x, z, wide = math.clamp(eye.X, -60, 60), math.clamp(eye.Z, -60, 100), 45 end
			Party.balloon(Vector3.new(x + rnd:NextNumber(-wide, wide), 4, z + rnd:NextNumber(-wide, wide)))
		end
		Party.wait(BOOM)
	end
end
function Party.start()
	local busy = false
	local function look()
		if busy then return end
		busy = true
		while Party.on() do run(Party.on()) end -- the next one may begin at once
		busy = false
	end
	workspace:GetAttributeChangedSignal("Party"):Connect(look)
	task.spawn(look) -- he has come in the middle of one
end

return Party
