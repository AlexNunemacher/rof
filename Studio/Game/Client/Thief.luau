--[[
	REAL OR FAKE - the pigeon that steals the coins of the auction. Once in an evening, between two things (Config.THIEF): it flies round over the stage with the bag, and everybody throws at it.
	The server counts the hits and says how it ends, here it only flies. The words, the bar and the coins: AuctionScreen. The throws: Throws, they ask here where it is.

	Thief.start()
	Thief.way(t) -> Vector3      where it is t seconds after it has come. Everybody sees it at the same place
]]
local RunService = game:GetService("RunService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Game"):WaitForChild("Config"))
local Tools = require(ReplicatedStorage:WaitForChild("MarketTools"))
local Ui, State, Throws, Vfx = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Throws), require(script.Parent.Vfx)
local Thief = {}

local THIEF = Config.THIEF
local MIDDLE = Vector3.new(0, 15.5, -105) -- of its round, in the picture of the stage camera
local WIDE, HIGH, DEEP = 12, 2.6, 3.5 -- studs, to each side
local FAR, COME, GO = 230, 0.9, 2.2 -- studs: from further away nobody sees it. Seconds: it flies in, and away
local FLAP = 17
local TABLE = Vector3.new(0, 9, -112)
local A, V = CFrame.Angles, Vector3.new
local sin, cos, clamp = math.sin, math.cos, math.clamp
local moves = Tools.mover()
local bird -- { model, limbs, born, done, over = since when, struck = the last hit, at = where it is }
local link

function Thief.way(t)
	local spot = MIDDLE + V(sin(t * 1.5) * WIDE, sin(t * 3.1 + 0.6) * HIGH, cos(t * 1.5) * DEEP)
	if t < COME then return V(34, 27, -108):Lerp(spot, 1 - (1 - t / COME) ^ 2) end
	return spot
end
local function gone()
	if link then link:Disconnect(); link = nil end
	if bird then bird.model:Destroy(); bird = nil end
	Throws.target = nil
end
local function fly()
	local t = os.clock()
	local age = State.now() - bird.born
	local at = bird.at
	local ahead = Thief.way(age + 0.05) - Thief.way(age)
	local flap, roll, turned = FLAP, 0, math.atan2(ahead.X, ahead.Z)
	local bag = true
	if not bird.done then at = Thief.way(age)
	else
		local since = t - bird.over
		if since > GO then gone() return end
		if bird.done == "hit" then -- it lets the bag go, turns over and flies home as fast as it can
			at = bird.from + V(since * 9, math.max(since - 0.35, 0) ^ 2 * 16 - math.min(since, 0.35) * 4, since * 2)
			roll, flap, bag = math.min(since / 0.5, 1) * 6.28, 34, false
		else at = bird.from + V(-since * 16, since ^ 2 * 7, -since * 3); turned = -1.9 end -- with the coins
	end
	bird.at = at
	local hurt = clamp(1 - (t - bird.struck) / 0.3, 0, 1)
	local base = CFrame.new(at + V(0, sin(t * FLAP) * 0.2, 0)) * A(0, turned * 0.75, 0) * A(-0.1, 0, roll + sin(hurt * 12) * 0.5 * hurt) -- never quite from behind: the mask is the joke
	local beat = Ui.calm() and 0.2 or sin(t * flap) * 0.85 + 0.15
	local function pose(name, cf) local r = bird.limbs[name]; if r then moves.place(r, base * r.joint * cf) end end
	pose("Body", CFrame.identity)
	pose("WingL", A(0, 0, -beat)); pose("WingR", A(0, 0, beat))
	if bag then pose("Bag", A(sin(t * 4) * 0.22, 0, sin(t * 3) * 0.16))
	elseif bird.limbs.Bag then -- it falls onto the table, and the coins jump out
		local k = clamp((t - bird.over) / 0.55, 0, 1)
		local low = TABLE + V(0, 3, 3)
		moves.place(bird.limbs.Bag, CFrame.new(bird.from:Lerp(low, k) + V(0, sin(k * math.pi) * 2, 0)) * A(k * 3, 0, 0))
		if k >= 1 then
			Vfx.play("sale", low)
			Vfx.play("stars", low, { size = 0.7 })
			Ui.sound("coins"); Ui.sound("cheer", { at = TABLE })
			bird.limbs.Bag.model:Destroy()
			bird.limbs.Bag = nil
		end
	end
	moves.flush()
end
local function come(lot)
	local pattern = Throws.pattern("Thief")
	if not pattern or (workspace.CurrentCamera.CFrame.Position - TABLE).Magnitude > FAR then return end
	local m = pattern:Clone()
	local home = m:GetPivot()
	bird = { model = m, limbs = {}, born = lot.ends - THIEF.time, struck = -9, at = Thief.way(0) }
	for _, c in m:GetChildren() do
		if c:IsA("Model") then local r = Tools.rig(c); r.joint = home:ToObjectSpace(r.home); bird.limbs[c.Name] = r end
	end
	fly()
	if not bird then return end
	m.Parent = workspace
	function Throws.target(hit) -- a tomato asks where to fly, and says when it is there
		if hit and bird then bird.struck = os.clock(); Ui.sound("wings", { at = bird.at }) end
		return bird and bird.at or TABLE
	end
	link = RunService.PreRender:Connect(fly)
	Ui.sound("wings", { at = bird.at })
	workspace:SetAttribute("HostSays", "THIEF")
end

function Thief.start()
	State.on("lot", function(lot)
		local q = lot and lot.run == "big" and lot.stage == "thief" and lot.thief
		if not q then if bird and not bird.done then gone() end return end -- an end that has begun is seen to its end
		if not bird and not q.done then come(lot) end
		if bird and q.done and not bird.done then
			bird.done, bird.over, bird.from = q.done, os.clock(), bird.at
			Throws.target = nil
			if q.done == "away" then Ui.sound("laugh", { at = TABLE }) end
		end
	end)
end

return Thief
