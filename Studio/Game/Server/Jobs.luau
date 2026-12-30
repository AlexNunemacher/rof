--[[
	REAL OR FAKE - the JOBS: three small ones for today and a big one for the week. New ones at midnight UTC, the big one on Monday, also while the server runs. The numbers: Config.JOBS.

	Jobs.start()   Jobs.step()
	Jobs.of(day, level, trades, guessed) -> { { id, need }, x3 }, { id, need }      what somebody with a shop of this level gets on this day. trades = false: he may not trade with others, so nothing that needs it.
	                                                                       guessed = true: he has guessed the Fake of the Day already, so he gets another job instead
	Jobs.again(player)      only for the door for testing: new jobs right now

	They begin after his first real auction (Config.JOBS.from): until then State.me.jobs is nil, and the button JOBS is not there.
	One of each group comes every day: something in his shop, something at the auction, something in the market. No job comes two days in a row.
	He is paid in the moment it is done, there is nothing to press and nothing to forget. All three done: more coins, and one more JOB DAY.
	Job days only grow. A day without the game costs nothing, nothing is ever reset. After so many of them there is a prize (Config.JOBS.prizes).

	Message    me.jobs = { day, week, list = { { id, need, n, done } }, big = { ... }, pay = coins of one job, days, prize = so many prizes he has }
	Bus        job (player, id, big), jobs (player, days): all three are done
	SAVED      data.jobs, the same table. What he has to do is written down in the morning, so it does not grow when his shop does
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Catalog, Rules, Net = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net)
local S = script.Parent
local Bus, Profiles, Progress, Stock, Prizes = require(S.Bus), require(S.Profiles), require(S.Progress), require(S.Stock), require(S.Prizes)
local Jobs = {}
local J = Config.JOBS
local kinds = {} -- [id] = the job in Config
for _, group in J.groups do for _, q in group do kinds[q.id] = q end end
local day, week = nil, nil

---------------------------------------------------------------- which ones
local function need(range, level) -- from the first number in a stall to the second one in the biggest shop
	local part = (level - 1) / (#Config.SHOP - 1)
	return math.floor(range[1] + (range[2] - range[1]) * part + 0.5)
end
local function pick(list, n, trades, guessed) -- the n-th one. Who may not do it gets the next one
	for i = 0, #list - 1 do
		local q = list[(n + i) % #list + 1]
		if (trades ~= false or not q.trade) and not (guessed and q.id == "daily") then return q end
	end
	return list[1]
end
function Jobs.of(d, level, trades, guessed)
	local out = {}
	for i, group in J.groups do
		local q = pick(group, d, trades, guessed)
		out[i] = { id = q.id, need = need(q.n, level) }
	end
	local big = pick(J.big, (d + 3) // 7, trades)
	return out, { id = big.id, need = need(big.n, level) }
end
local function guessed(data) return data.daily ~= nil and data.daily.day >= day end
local function open(data) return data.extra.nights > 0 or data.stats.days >= J.from end
local function mine(player, data) -- his jobs of today, new ones when it is another day
	local own = data.jobs
	if own.day ~= day then
		own.day, own.pay = day, J.pay[data.shop]
		own.list = Jobs.of(day, data.shop, Progress.trades and Progress.trades(player), guessed(data))
		for _, q in own.list do q.n = 0 end
	end
	if own.week ~= week then
		own.week = week
		own.big = select(2, Jobs.of(day, data.shop, Progress.trades and Progress.trades(player)))
		own.big.n, own.big.pay = 0, J.pay[data.shop] * J.week
	end
	return own
end
local function tell(player, own) Profiles.tell(player, { jobs = own }) end

---------------------------------------------------------------- he has done something
local function words(q, own) return string.gsub(q.need == 1 and own.one or own.many, "%%d", tostring(q.need)) end
local function paid(player, own, q, coins, big)
	q.done = true
	Stock.earn(player, coins, "job")
	Progress.eye(player, big and J.eye * 3 or J.eye)
	Net.send(player, "toast", { text = (big and "BIG JOB DONE! " or "JOB DONE! ") .. words(q, kinds[q.id]) .. " +" .. Rules.money(coins), kind = "good", icon = "check", coins = coins, long = true, later = true })
	Bus.fire("job", player, q.id, big == true)
	if big then return end
	for _, x in own.list do if not x.done then return end end
	own.days += 1
	Stock.earn(player, own.pay * J.all, "job")
	Net.send(player, "alljobs", { coins = own.pay * J.all, days = own.days })
	local prize = Prizes.due(J.prizes, own.days, own.prize)
	if prize > own.prize then
		own.prize = prize
		Prizes.give(player, J.prizes[prize], { title = own.days .. " JOB DAYS!", icon = "check" })
	end
	Bus.fire("jobs", player, own.days)
end
local function count(player, ...) -- these jobs go on by one
	local data = Profiles.get(player)
	if not data or data.left or player:GetAttribute("Learning") or not open(data) then return end -- what his shop sold while he was away is no job, and the lesson is none either
	local new = data.jobs.day == nil
	local own, news = mine(player, data), new
	if new then Net.send(player, "toast", { text = "NEW: three JOBS for you every day. Tap JOBS!", kind = "good", icon = "check", long = true }) end
	for _, id in { ... } do
		for _, q in own.list do
			if q.id == id and not q.done then
				q.n, news = q.n + 1, true
				if q.n >= q.need then paid(player, own, q, own.pay) end
			end
		end
		local big = own.big
		if big.id == id and not big.done then
			big.n, news = big.n + 1, true
			if big.n >= big.need then paid(player, own, big, big.pay, true) end
		end
	end
	if news then tell(player, own) end
end

local function begin(d)
	day, week = d, (d + 3) // 7 -- a week begins on Monday: day 0 was a Thursday
	for player, data in Profiles.all() do if open(data) then tell(player, mine(player, data)) end end
end
function Jobs.step()
	local d = Profiles.time() // 86400
	if d ~= day then begin(d) end
end
function Jobs.again(player)
	local data = Profiles.get(player)
	data.jobs.day, data.jobs.week = nil, nil
	tell(player, mine(player, data))
end

function Jobs.start()
	begin(Profiles.time() // 86400)
	Bus.hello("me.jobs", function(player)
		local data = Profiles.get(player)
		return data and open(data) and mine(player, data) or nil
	end)
	Bus.on("barred", function(player) -- Roblox answers only after the first list is made: he may not trade with others. Then he gets another job for it
		local data = Profiles.get(player)
		local own = data and data.jobs
		if not own or own.day ~= day then return end
		for i, q in own.list do
			if not kinds[q.id].trade or q.done then continue end
			own.list[i] = Jobs.of(day, data.shop, false, guessed(data))[i]
			own.list[i].n = 0
			tell(player, own)
		end
	end)
	Bus.on("caught", function(player) count(player, "caught") end)
	Bus.on("sold", function(player, item, _, by)
		if item.fake and by == "shopper" then return end -- he comes back with it: that was no sale
		if by == "shopper" then
			if Catalog.items[item.id].level == "Common" then count(player, "sold") else count(player, "sold", "rare") end
		end
	end)
	Bus.on("bought", function(player, _, _, from) if from == "customer" then count(player, "bought") elseif from == "stall" then count(player, "stall") end end)
	Bus.on("pointed", function(player) count(player, "pointed") end)
	Bus.on("night", function(player) count(player, "night") end)
	Bus.on("stage", function(player) count(player, "send") end)
	Bus.on("called", function(player, right, _, what) if what == "daily" then count(player, "daily") elseif right then count(player, "calls") end end)
	Bus.on("coins", function(player, _, why) if why == "snack" then count(player, "snack") end end)
	Bus.on("wanted", function(player, _, truth) if truth == "real" then count(player, "wanted") end end)
end

return Jobs
