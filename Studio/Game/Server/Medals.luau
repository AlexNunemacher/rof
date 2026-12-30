--[[
	REAL OR FAKE - the MEDALS in the Guidebook. Every collectible has three, in any order:
	    FOUND     a real one went through his hands (data.found, Progress writes it down)
	    CAUGHT    he has seen through a fake of it: at his counter, at a stall, at the auction or at the Fake of the Day
	    SOLD      he has sold so many real ones (Config.MEDALS.sell)
	The first time a family is complete (all FOUND) he gets coins (Config.MEDALS.found). A family with all its medals (a Mythic is extra) turns gold: people pay even more for it (Config.MEDALS.family).
	After so many medals there is a prize (Config.MEDALS.prizes).

	Medals.start()
	How many he has: Rules.medals(data, id) and Rules.medalCount(data), the same for the device with State.me
	Message    me.medals = { fakes = { [id] = true }, sold = { [id] = n }, prize = so many prizes he has }      this is what lies in the saved game too
	Bus        medal (player, id, n = 1..3)
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Catalog, Rules, Net = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net)
local S = script.Parent
local Bus, Profiles, Prizes = require(S.Bus), require(S.Profiles), require(S.Prizes)
local Medals = {}
local M = Config.MEDALS

local function families(player, data, id) -- the last one of its family that was missing?
	local family = Catalog.items[id].family
	if data.medals.families[family] or not data.found[id] or not Rules.familyDone(data.found, family) then return end
	data.medals.families[family] = true
	Prizes.give(player, { coins = M.found }, { title = "ALL " .. string.upper(family) .. "!", icon = "guide" })
end
local function prizes(player, data)
	local all = Rules.medalCount(data)
	local due = Prizes.due(M.prizes, all, data.medals.prize)
	if due == data.medals.prize then return end
	data.medals.prize = due
	Profiles.tell(player, { medals = data.medals })
	Prizes.give(player, M.prizes[due], { title = M.prizes[due].at .. " MEDALS!", icon = "trophy" })
end
local function new(player, data, id) -- one more than before
	Profiles.tell(player, { medals = data.medals })
	local n, family = Rules.medals(data, id), Catalog.items[id].family
	Bus.fire("medal", player, id, n)
	if data.left or player:GetAttribute("Learning") then return end
	local gold = n == 3 and Catalog.items[id].level ~= "Mythic" and Rules.familyGold(data, family)
	Net.send(player, "toast", { text = gold and "All " .. family .. " are GOLD now! They sell for " .. math.floor(M.family * 100 + 0.5) .. "% more!" or "Medal " .. n .. " of 3 for " .. Catalog.items[id].name .. "!", kind = "good", icon = "trophy", long = gold or nil, later = true })
	prizes(player, data)
end
local function caught(player, id)
	local data = Profiles.get(player)
	if not data or data.medals.fakes[id] or not Catalog.items[id] then return end
	data.medals.fakes[id] = true
	new(player, data, id)
end
local function sold(player, id)
	local data = Profiles.get(player)
	if not data or not Catalog.items[id] then return end
	local need, n = M.sell[Catalog.items[id].level], (data.medals.sold[id] or 0) + 1
	if n > need then return end
	data.medals.sold[id] = n
	if n == need then new(player, data, id) else Profiles.tell(player, { medals = data.medals }) end
end

function Medals.start() -- after Progress: that has written down already what he has found
	Bus.on("caught", function(player, item) if item.fake then caught(player, item.id) end end)
	Bus.on("called", function(player, right, item) if right and item.fake then caught(player, item.id) end end)
	Bus.on("sold", function(player, item)
		if item.fake then return end
		sold(player, item.id)
		local data = Profiles.get(player)
		if data and not data.left then families(player, data, item.id); prizes(player, data) end -- he may have found it with this sale
	end)
	Bus.on("bought", function(player, item, _, from)
		local data = Profiles.get(player)
		if data and from == "auction" and not item.fake then families(player, data, item.id); prizes(player, data) end
	end)
	Bus.on("serve", function(player) -- what his shop completed while he was away: he hears it with his first customer
		local data = Profiles.get(player)
		if not data or player:GetAttribute("Learning") then return end
		for _, ids in Catalog.families do
			for _, id in ids do if data.found[id] then families(player, data, id) break end end
		end
		prizes(player, data)
	end)
end

return Medals
