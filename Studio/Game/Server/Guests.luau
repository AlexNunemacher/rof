--[[
	REAL OR FAKE - the SPECIAL GUEST: once a day somebody comes to his counter with a better thing than all others, and asks less for it. He may be wrong about it: look closely, as always.
	What the guest of tomorrow brings is said today: that is the reason to come back. Seven guests in a row (Config.GUESTS.steps), then it begins again.
	A day without the game costs nothing: the row waits where it was.

	Guests.start()   Guests.step(now)
	Guests.level(n) -> "Epic"      what the guest after n others brings
	Guests.again(player)           only for the door for testing: today there was nobody yet

	He comes in the shop time, when the owner stands in his shop and has seen his first real auction. He waits as long as it takes, and if the player leaves before they have talked he comes again.
	Message    me.guest = { n = so many have been here, day = when the last one came, today = the number of today }
	Bus        special (player, item, n): they talk
	SAVED      data.guest = { n, day }
]]
local Game = game:GetService("ReplicatedStorage").Game
local Config, Rules, Net = require(Game.Config), require(Game.Rules), require(Game.Net)
local S = script.Parent
local Bus, Clock, Counter, Forge, Profiles, Progress, Shops = require(S.Bus), require(S.Clock), require(S.Counter), require(S.Forge), require(S.Profiles), require(S.Progress), require(S.Shops)
local Guests = { rng = Random.new() }
local G = Config.GUESTS
local day
local since = {} -- [player] = since when he stands in his shop
local sent = {} -- [player] = the thing of the guest who is on his way or waits

function Guests.level(n) return G.steps[n % #G.steps + 1] end
local function view(player)
	local data = Profiles.get(player)
	return data and { n = data.guest.n, day = data.guest.day, today = day } or nil
end
local function tell(player) Profiles.tell(player, { guest = view(player) }) end
local function due(player, data)
	return data.guest.day ~= day and not sent[player] and data.extra.nights > 0 and Clock.phase == "Shop" and not player:GetAttribute("Learning") and Shops.near(player)
end

function Guests.step(now)
	local d = Profiles.time() // 86400
	if d ~= day then
		day = d
		for player in Profiles.all() do tell(player) end
	end
	for player, data in Profiles.all() do
		if not due(player, data) then since[player] = nil continue end
		since[player] = since[player] or now
		if now - since[player] < G.after then continue end
		local level = Guests.level(data.guest.n)
		local item = Forge.customer(Guests.rng, { level = Rules.fame(data.shop, data.crowns), tools = data.tools, rank = Progress.rank(player), only = level })
		local V = Rules.price(item.id) -- a scratch makes it cheaper when the player finds it, as with everybody
		sent[player] = item
		Counter.bring(player, item, { patient = true, special = true, ask = Rules.round(V * G.ask), low = Rules.round(V * G.low) })
		Net.send(player, "toast", { text = "A SPECIAL GUEST comes with something " .. string.upper(level) .. "!", kind = "good", icon = "gift", long = true })
	end
end
function Guests.again(player)
	local data = Profiles.get(player)
	data.guest.day, sent[player] = nil, nil
	tell(player)
end

function Guests.start()
	day = Profiles.time() // 86400
	Bus.hello("me.guest", view)
	Bus.on("serve", function(player, item)
		if sent[player] ~= item then return end
		local data = Profiles.get(player)
		data.guest.n += 1
		data.guest.day = day
		tell(player)
		Bus.fire("special", player, item, data.guest.n)
	end)
	Bus.on("over", function(player, deal)
		if sent[player] ~= deal.item then return end
		sent[player] = nil
		local level = Guests.level(Profiles.get(player).guest.n)
		Net.send(player, "toast", { text = "Tomorrow another guest brings something " .. string.upper(level) .. "!", kind = "info", icon = "gift", long = true, later = true })
	end)
	Bus.on("leaving", function(player) sent[player], since[player] = nil, nil end)
end

return Guests
