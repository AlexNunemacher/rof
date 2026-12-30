--[[
	REAL OR FAKE - the GRAND REOPENING: who has the biggest shop can begin again with a small one, and gets a CROWN for it. That is the late game. The numbers: Config.CROWNS.
	He pays for it with coins he has earned, never with Builder Coins: nobody can buy a crown with Robux. His building becomes the Stall again. Everything else stays: all his things, tools, paints, medals, his Eye Rank and the big back room.
	Every crown stays for ever: his shelves bring more coins (Rules.crownPrice), better customers come from the first day on (Rules.fame), and it stands on the sign of his shop.

	Crowns.start()
	Crowns.price(crowns) -> coins for the next one, nil = he has all of them
	WISH       reopen
	Bus        crown (player, n)
	SAVED      data.crowns
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Net, Rules = require(Game.Config), require(Game.Net), require(Game.Rules)
local S = script.Parent
local Bus, Live, Prizes, Profiles, Shops, Stock = require(S.Bus), require(S.Live), require(S.Prizes), require(S.Profiles), require(S.Shops), require(S.Stock)
local Crowns = {}

function Crowns.price(crowns) return Config.CROWNS.price[crowns + 1] end
local function sign(player, n)
	local plot = Shops.plot(player)
	if plot then Live.set(Live.shop(plot), { Crowns = n }) end
end

function Crowns.start()
	Bus.on("ready", function(player, data) sign(player, data.crowns) end)
	Bus.on("leaving", function(player) sign(player, 0) end)
	Net.handle("reopen", {}, function(player)
		local data = Profiles.get(player)
		if not data then return false, "loading" end
		local price = Crowns.price(data.crowns)
		if data.shop < #Config.SHOP then return false, "Build the biggest shop first!" end
		if not price then return false, "You have all the crowns there are!" end
		if not Stock.pay(player, price, "crown") then return false, Stock.why(player, price) end
		data.crowns += 1
		data.shop = 1
		for uid, item in table.clone(Stock.items(player)) do if type(item.at) == "number" then Stock.move(player, uid, "back") end end -- nothing gets lost: his things wait in the back room
		Profiles.tell(player, { crowns = data.crowns, shop = 1 })
		sign(player, data.crowns)
		Bus.fire("level", player, 1)
		Bus.fire("crown", player, data.crowns)
		local paint = Config.CROWNS.paints[data.crowns]
		Prizes.give(player, { paint = paint }, { title = "CROWN " .. data.crowns .. "!", icon = "crown", text = "Everybody sees it on your sign!\nBuyers pay you " .. Rules.round(Config.CROWNS.sells * data.crowns * 100) .. "% more now!" })
		task.spawn(Profiles.save, player)
		return true
	end)
end

return Crowns
