--[[
	REAL OR FAKE - the Wanted board at the gate: collectors look for four things, and they pay more than any shopper. Three are new every day, the MOST WANTED one hangs there for a week.
	They are the same for every player in the world and change at midnight UTC, also while the server runs. The numbers: Config.WANTED.

	Wanted.start()   Wanted.step()
	Wanted.of(day) -> { { id, pays, week }, ... }      what hangs there on this day. Every server finds the same
	Wanted.sought(player) -> { Common = { id, chance }, ... }      what he can still bring. Counter gives it to Forge.customer: then his customers bring these things more often.
	                               Only which thing comes is changed, never how rare it is, and never if it is real
	Wish       wanted { uid }: he hands this thing in. -> { truth, coins, eye, flaws }
	           real: the collector pays, and it is gone. fake: he gets it back as a proven fake, it costs him some reputation, and the poster stays for him.
	           odd (a Factory Error that he had not seen): he gets it back, because it is worth much more than that
	Message    wanted: { day, list = { { id, pays, week, done } } } to one player

	SAVED      data.wanted = { day, done = { [id] = true }, week, most = true }: what he has brought today, and if he has brought the big one of this week
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Catalog, Rules, Net = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net)
local S = script.Parent
local Bus, Forge, Profiles, Progress, Stock = require(S.Bus), require(S.Forge), require(S.Profiles), require(S.Progress), require(S.Stock)
local Wanted = {}
local W = Config.WANTED
local GUESTS = 2 -- so many customers are arranged for him after the lesson (Tutorial)

local day, week, list = nil, nil, {} -- what hangs there now

---------------------------------------------------------------- what they look for
local function number(d, long) return long and (d + 3) // 7 or d end -- of the week, it begins on Monday: day 0 was a Thursday. Or of the day
local function pool(q, since) -- everything that can hang there, always in the same order. A family that comes in the middle of a week does not change the poster of this week
	local without, out = Rules.later(q.shop or #Config.SHOP), {}
	for _, x in Config.DROPS do
		local from = Rules.dropDay(x.date)
		if from and from > since then for _, id in Catalog.families[x.family] do without[id] = true end end
	end
	for _, id in Catalog.launch do if Catalog.items[id].level == q.level and not without[id] then table.insert(out, id) end end
	table.sort(out)
	return out
end
local function order(ids, turn, n) -- one after the other: nothing comes back before all the others were there
	local out = table.clone(ids)
	Random.new(turn * 10 + n):Shuffle(out)
	return out
end
function Wanted.of(d)
	Rules.drops(d)
	local out = {}
	for n, q in ipairs(W) do
		local i = number(d, q.week)
		local ids = pool(q, q.week and i * 7 - 3 or d)
		if #ids == 0 then continue end
		local turn, now = i // #ids, i % #ids + 1
		local all = order(ids, turn, n)
		if #ids > 2 and all[1] == order(ids, turn - 1, n)[#ids] then all[1], all[2] = all[2], all[1] end -- it hung there yesterday
		local id = all[now]
		table.insert(out, { id = id, pays = Rules.round(Rules.price(id) * q.pays), week = q.week == true, level = q.level, chance = q.chance })
	end
	return out
end

---------------------------------------------------------------- one player
local function mine(data) -- what he has brought counts only for this day, and for this week
	local own = data.wanted
	if own.day ~= day then own.day, own.done = day, {} end
	if own.week ~= week then own.week, own.most = week, nil end
	return own
end
local function done(data, q)
	local own = mine(data)
	if q.week then return own.most == true end
	return own.done[q.id] == true
end
local function find(id) for _, q in list do if q.id == id then return q end end return nil end
local function view(player)
	local data, out = Profiles.get(player), {}
	if not data then return nil end
	for i, q in list do out[i] = { id = q.id, pays = q.pays, week = q.week, done = done(data, q) } end
	return { day = day, list = out }
end
local function tell(player) Net.send(player, "wanted", view(player)) end
function Wanted.sought(player)
	local data, out = Profiles.get(player), {}
	if not data then return out end
	for _, q in list do if not done(data, q) then out[q.level] = { q.id, q.chance } end end
	return out
end

local function begin(d)
	day, week, list = d, number(d, true), Wanted.of(d)
	for player in Profiles.all() do tell(player) end
end
function Wanted.step()
	local d = Profiles.time() // 86400
	if d ~= day then begin(d) end
end

function Wanted.start()
	begin(Profiles.time() // 86400)
	Bus.hello("wanted", view)
	Bus.on("bought", function(player, item) -- from a customer, a stall or the auction
		local data, q = Profiles.get(player), find(item.id)
		if data and q and item.state ~= "fake" and not done(data, q) and not player:GetAttribute("Learning") and data.first.guests >= GUESTS then -- the board takes no fake that he knows himself, and his first two customers are about something else
			Net.send(player, "toast", { text = "That one is WANTED! Bring it to the board at the gate.", kind = "good", icon = "wanted", long = true })
		end
	end)
	Net.handle("wanted", { uid = "word" }, function(player, wish)
		local data, item = Profiles.get(player), Stock.get(player, wish.uid)
		if not data then return false, "loading" end
		if not item then return false, "gone" end
		local q = find(item.id)
		if not q then return false, "Nobody looks for this one today!" end
		if done(data, q) then return false, "You have brought this one already!" end
		if item.at == "auction" then return false, "It waits for the auction." end
		if item.trophy or item.state == "fake" then return false, "They only want a real one!" end
		local truth = item.fake and "fake" or item.odd and "odd" or "real"
		Stock.remove(player, item.uid)
		if truth == "real" then
			local own = mine(data)
			if q.week then own.most = true else own.done[q.id] = true end
			Stock.earn(player, q.pays, "wanted")
			Progress.eye(player, W.eye)
			Progress.rep(player, W.rep)
			Bus.fire("sold", player, item, q.pays, "wanted")
		else
			item.state = truth
			Stock.add(player, item)
			if truth == "fake" then Progress.rep(player, W.wrong) end
		end
		Bus.fire("wanted", player, item, truth, q.week)
		tell(player)
		return true, { truth = truth, coins = truth == "real" and q.pays or 0, eye = truth == "real" and W.eye or 0, flaws = truth ~= "real" and Forge.flaws(item) or nil }
	end)
end

return Wanted
