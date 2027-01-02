--[[
	REAL OR FAKE - what somebody gets for staying with the game: coins, or a paint for his shop that nobody can buy.
	Jobs, Medals, the Fake Book and the Grand Reopening ask here. The lists with the prizes stand in Config (JOBS.prizes, MEDALS.prizes, FAKES.prizes, CROWNS.paints).

	Prizes.give(player, { coins = 1000, paint = "cherry" }, { title = "7 JOB DAYS!", icon = "check" })      gives it at once and tells him with a big moment
	Prizes.due(list, n, given) -> number of the last prize that n has reached (given = so many he has already)
	Message    prize { title, icon, coins, paint, text = the words when there are neither coins nor a paint }
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Net = require(Game.Config), require(Game.Net)
local Profiles, Stock = require(script.Parent.Profiles), require(script.Parent.Stock)
local Prizes = {}
local paints = {}
for _, q in Config.PAINTS do paints[q.id] = q end

function Prizes.due(list, n, given)
	while list[given + 1] and n >= list[given + 1].at do given += 1 end
	return given
end
function Prizes.give(player, q, o)
	local data = Profiles.get(player)
	if not data then return end
	local paint = q.paint and paints[q.paint] and not data.style.paints[q.paint] and q.paint or nil
	if paint then
		data.style.paints[paint] = true
		Profiles.tell(player, { style = data.style })
	end
	if q.coins then Stock.earn(player, q.coins, "prize") end
	Net.send(player, "prize", { title = o.title, icon = o.icon, coins = q.coins, paint = paint, text = o.text })
end

return Prizes
