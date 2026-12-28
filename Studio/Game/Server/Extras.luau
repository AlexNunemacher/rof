--[[
	REAL OR FAKE - what the two stalls without collectibles sell: tools for ever (Digby), snacks for this market day and the next one (Chilly).

	Extras.start()
	Extras.legs(player)                    how fast he runs, and what flies behind him. Whoever changes one of them calls this
	Extras.perk(player) -> { run = 1.35, trail = "trail" or nil }      what he has bought. Offers sets it
	Extras.has(player, "cup") -> bool      this snack still works. cup: customers have one heart more, and a false accusation costs half. popcorn: one more test in the auction, and more for what he sells there. icecream: he runs faster, and his shelves sell faster (Config.SNACK)
	Wishes     tool, snack
]]
local StarterPlayer = game:GetService("StarterPlayer")
local Game = game:GetService("ReplicatedStorage").Game
local Config, Net = require(Game.Config), require(Game.Net)
local S = script.Parent
local Bus, Clock, Profiles, Stock = require(S.Bus), require(S.Clock), require(S.Profiles), require(S.Stock)
local Extras = { perk = function() return { run = 1 } end }
local RAINBOW = { { 255, 72, 84 }, { 255, 150, 40 }, { 255, 220, 60 }, { 90, 225, 110 }, { 70, 160, 255 }, { 176, 96, 255 } } -- from the top down
local STRIPE, LOW = 0.42, -1.5 -- studs: how high one of them is, and where the lowest one begins

-- data.snacks = { job = the server where he ate them, cup = the last market day on which it works }. Every server counts its days from 1
local function find(list, id)
	for _, q in list do if q.id == id then return q end end
	return nil
end

function Extras.has(player, id)
	local data = Profiles.get(player)
	local snacks = data and data.snacks
	return snacks ~= nil and snacks.job == game.JobId and id ~= "job" and (snacks[id] or 0) >= Clock.day
end

local function rainbow(root, on)
	local old = root:FindFirstChild("Rainbow")
	if not on then if old then old:Destroy() end return end
	if old then return end
	local folder = Instance.new("Folder")
	folder.Name = "Rainbow"
	local dots = {}
	for i = 0, #RAINBOW do
		local a = Instance.new("Attachment") -- an attachment works only right under a part
		a.Name, a.Position, a.Parent = "RainbowDot", Vector3.new(0, LOW + (#RAINBOW - i) * STRIPE, 0.5), root
		dots[i] = a
	end
	folder.Destroying:Once(function() for _, a in dots do a:Destroy() end end)
	for i, c in RAINBOW do
		local t = Instance.new("Trail")
		t.Attachment0, t.Attachment1, t.Color = dots[i - 1], dots[i], ColorSequence.new(Color3.fromRGB(table.unpack(c)))
		t.Transparency, t.Lifetime, t.MinLength = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.1), NumberSequenceKeypoint.new(0.6, 0.35), NumberSequenceKeypoint.new(1, 1) }), 0.9, 0.2
		t.LightInfluence, t.LightEmission, t.Parent = 0.4, 0.15, folder
	end
	folder.Parent = root
end
function Extras.legs(player)
	local character, perk = player.Character, Extras.perk(player)
	local body, root = character and character:FindFirstChildOfClass("Humanoid"), character and character:FindFirstChild("HumanoidRootPart")
	if body then body.WalkSpeed = StarterPlayer.CharacterWalkSpeed * math.max(perk.run, Extras.has(player, "icecream") and Config.RUN or 1) end -- both together are not faster than one of them
	if root then rainbow(root, perk.trail ~= nil) end
end
local pace = Extras.legs
local function clear(player, data) -- what he ate on another day or another server does not count any more
	local old, left = data.snacks, nil
	if not old then return end
	for _, q in Config.SNACKS do
		if Extras.has(player, q.id) then left = left or { job = game.JobId }; left[q.id] = old[q.id] end
	end
	data.snacks = left
	Profiles.tell(player, { snacks = left or false })
	pace(player)
end

function Extras.start()
	Bus.on("ready", function(player, data)
		clear(player, data)
		if typeof(player) ~= "Instance" then return end
		player.CharacterAdded:Connect(function(character)
			if character:WaitForChild("Humanoid", 10) and character:WaitForChild("HumanoidRootPart", 10) then pace(player) end
		end)
		pace(player)
	end)
	Bus.on("phase", function(phase)
		if phase == "Shop" then for player, data in Profiles.all() do clear(player, data) end end
	end)

	Net.handle("tool", { id = "word" }, function(player, wish)
		local data, q = Profiles.get(player), find(Config.TOOLS, wish.id)
		if not data then return false, "loading" end
		if not q then return false, "unknown" end
		if data.tools[q.id] then return false, "You have it already!" end
		if not Stock.spend(player, q.price, "tool") then return false, Stock.why(player, q.price - Stock.builder(player)) end
		data.tools[q.id] = true
		Profiles.tell(player, { tools = data.tools })
		return true
	end)
	Net.handle("snack", { id = "word" }, function(player, wish)
		local data, q = Profiles.get(player), find(Config.SNACKS, wish.id)
		if not data then return false, "loading" end
		if not q then return false, "unknown" end
		if Extras.has(player, q.id) then return false, "It still works!" end
		if not Stock.pay(player, q.price, "snack") then return false, Stock.why(player, q.price) end
		if not data.snacks or data.snacks.job ~= game.JobId then data.snacks = { job = game.JobId } end
		data.snacks[q.id] = Clock.day + Config.SNACK.days - 1
		Profiles.tell(player, { snacks = data.snacks })
		pace(player)
		return true
	end)
end

return Extras
