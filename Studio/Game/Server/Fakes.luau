--[[
	REAL OR FAKE - the FAKE BOOK: the other half of the Guidebook, a page for the fake of every collectible. So a fake that he keeps, buys by mistake or wins at the auction is worth something too.
	A page is filled as soon as such a fake lies among his things AND he knows that it is one (Stock.touch says "proven"). Whoever has bought one without knowing it hears nothing, or the book would tell him the truth.
	On the page stand the mistakes he has seen on it. Every new page brings coins (Config.FAKES.coins), a whole family too, and after so many pages there is a prize (Config.FAKES.prizes).

	Fakes.start()
	How many he has: Rules.fakeCount(data) and Rules.fakeFamily(data, family), the same for the device with State.me
	Message    me.fakes = { got = { [id] = { is = true, count = true, uv = true } }, families = { [family] = true }, prize = so many prizes he has }      this is what lies in the saved game too.
	           count, color, label, seams, weight, uv, serial: these mistakes he has seen
	In his lesson and while he is away nothing is written down. That happens with his next customer: then the book looks through all his things.
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Catalog, Rules, Net = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net)
local S = script.Parent
local Bus, Profiles, Prizes, Stock = require(S.Bus), require(S.Profiles), require(S.Prizes), require(S.Stock)
local Fakes = {}
local F = Config.FAKES
local MISTAKES = { table.unpack(Config.SEEN) }
table.move(Config.HIDDEN, 1, #Config.HIDDEN, #MISTAKES + 1, MISTAKES)

local function put(data, item) -- -> is the page new, has anything changed
	if item.state ~= "fake" or not item.fake or not Catalog.items[item.id] then return false, false end
	local page = data.fakes.got[item.id]
	local new, more = page == nil, page == nil
	if new then page = { is = true }; data.fakes.got[item.id] = page end
	for _, what in MISTAKES do if item.fake[what] and not page[what] then page[what] = true; more = true end end
	return new, more
end
local function rewards(player, data, new) -- new = the ids of the pages that are new now
	local coins, families = 0, {}
	for _, id in new do coins += F.coins[Catalog.items[id].level]; families[Catalog.items[id].family] = true end
	Stock.earn(player, coins, "prize")
	Net.send(player, "toast", { text = (#new == 1 and "New in your Fake Book: " .. Catalog.items[new[1]].name or #new .. " new fakes in your Fake Book") .. "! +" .. Rules.money(coins), kind = "good", icon = "cross" })
	for _, family in Catalog.familyOrder do
		if families[family] and not data.fakes.families[family] and Rules.fakeFamily(data, family) then
			data.fakes.families[family] = true
			Prizes.give(player, { coins = F.family }, { title = "ALL FAKE " .. string.upper(family) .. "!", icon = "cross" })
		end
	end
	local due = Prizes.due(F.prizes, (Rules.fakeCount(data)), data.fakes.prize)
	if due > data.fakes.prize then
		data.fakes.prize = due
		Prizes.give(player, F.prizes[due], { title = F.prizes[due].at .. " FAKES!", icon = "cross" })
	end
end
local function look(player, things)
	local data = Profiles.get(player)
	if not data or data.left or player:GetAttribute("Learning") then return end
	local new, changed = {}, false
	for _, item in things or data.items do
		local is, more = put(data, item)
		if is then table.insert(new, item.id) end
		changed = changed or more
	end
	if #new > 0 then rewards(player, data, new) end
	if changed then Profiles.tell(player, { fakes = data.fakes }) end
end

function Fakes.start()
	Bus.on("proven", function(player, item) look(player, { item }) end)
	Bus.on("serve", function(player) look(player) end)
end

return Fakes
