--[[
	REAL OR FAKE - what the two stalls without collectibles sell: tools for ever (Digby), snacks for this market day and the next one (Chilly).

	Extras.start()
	Extras.has(player, "cup") -> bool      this snack still works. cup: customers have one heart more, and a false accusation costs half. popcorn: one more test in the auction, and more for what he sells there. icecream: he runs faster, and his shelves sell faster (Config.SNACK)
	Wishes     tool, snack
]]
local StarterPlayer = game:GetService("StarterPlayer")
local Game = game:GetService("ReplicatedStorage").Game
local Config, Net = require(Game.Config), require(Game.Net)
local S = script.Parent
local Bus, Clock, Profiles, Stock = require(S.Bus), require(S.Clock), require(S.Profiles), require(S.Stock)
local Extras = {}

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

local function pace(player) -- ice cream makes fast legs
	local body = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if body then body.WalkSpeed = StarterPlayer.CharacterWalkSpeed * (Extras.has(player, "icecream") and Config.RUN or 1) end
end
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
			if character:WaitForChild("Humanoid", 10) then pace(player) end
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
