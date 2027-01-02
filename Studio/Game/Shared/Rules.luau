--[[
	REAL OR FAKE - small rules that server and players both need. Only calculation, no services.
]]
local Config = require(script.Parent.Config)
local Catalog = require(script.Parent.Catalog)
local Rules = {}

---------------------------------------------------------------- words for numbers
function Rules.commas(n) -- 12345 -> 12,345
	local s = tostring(math.floor(math.abs(n) + 0.5))
	s = string.reverse((string.gsub(string.reverse(s), "(%d%d%d)", "%1,")))
	if string.sub(s, 1, 1) == "," then s = string.sub(s, 2) end
	return (n < 0 and "-" or "") .. s
end
function Rules.money(n) return (n < 0 and "-$" or "$") .. Rules.commas(math.abs(n)) end -- $1,500
function Rules.short(n) -- for small places: $1,500  $15.3K  $2.4M
	local a = math.abs(n)
	if a < 10000 then return Rules.money(n) end
	local s = a < 1e6 and string.format("%.1fK", math.floor(a / 100) / 10) or string.format("%.1fM", math.floor(a / 1e5) / 10)
	return (n < 0 and "-$" or "$") .. string.gsub(s, "%.0", "")
end
function Rules.clock(seconds) -- 95 -> 1:35
	seconds = math.max(0, math.ceil(seconds))
	return string.format("%d:%02d", seconds // 60, seconds % 60)
end
function Rules.weight(grams) -- 120 g, 2.4 kg
	if grams < 2000 then return Rules.commas(grams) .. " g" end
	return string.gsub(string.format("%.2f", grams / 1000), "%.?0+$", "") .. " kg"
end

function Rules.fooled(f) -- how many were wrong about the Fake of the Day, as a big word and a small one. f = { n = guesses of today, wrong = } or false: nobody knows it yet
	if not f then return "?", "" end
	if f.n == 0 then return "?", "Be the first!" end
	if f.n < Config.DAILY.few then return f.wrong .. " OF " .. f.n, "were fooled" end
	return math.floor(f.wrong / f.n * 100 + 0.5) .. "%", "of " .. Rules.commas(f.n) .. " players were fooled"
end

local APART = { fullmoon = "full moon", halfmoon = "half moon", arrowleft = "arrow left", arrowright = "arrow right", dragoneye = "dragon eye" }
function Rules.uv(uv) return (APART[uv.mark] or uv.mark) .. ", " .. uv.at end -- the hidden mark in words: full moon, back

---------------------------------------------------------------- prices
local function step(n) return n < 50 and 1 or n < 1000 and 5 or n < 5000 and 25 or n < 20000 and 100 or 250 end
function Rules.step(n) return step(n) end -- by how much the + and - of a price jumps
function Rules.round(n) local s = step(n); return math.max(math.floor(n / s + 0.5) * s, 1) end -- a price that looks like a price

function Rules.price(id) return Config.LEVELS[Catalog.items[id].level].price end -- V, the normal price in the Guidebook
function Rules.looks(item) return Rules.round(Rules.price(item.id) * (item.wear and item.wear.k or 1)) end -- worth, if it is real. Everybody may know this
function Rules.worth(item) -- what people pay for it, with everything that is proven. Shelf prices and shoppers go by this
	if item.state == "fake" then return Rules.round(Rules.price(item.id) * Config.FAKE_WORTH) end
	if item.state == "odd" then return Rules.price(item.id) * Config.ODD.times end
	return Rules.looks(item)
end
function Rules.value(item) -- what it is really worth. Only the server can know
	if item.fake then return Rules.round(Rules.price(item.id) * Config.FAKE_WORTH) end
	if item.odd then return Rules.price(item.id) * Config.ODD.times end
	return Rules.looks(item)
end

---------------------------------------------------------------- the auction
function Rules.sendable(v) -- may this thing go to the auction tonight? v = what the device knows about it (Stock.view), not the item itself. What stands on a show stand is not meant either: he wants to show it
	return v.at ~= "auction" and not (type(v.at) == "number" and v.at > Config.STAND) and not v.trophy and not v.ran and v.state ~= "odd"
end
function Rules.firstBid(id) return Rules.round(Rules.price(id) * Config.AUCTION.start) end
function Rules.mostBid(id) return Rules.price(id) * Config.AUCTION.most end
function Rules.nextBids(id, top) -- the two bid buttons: a small and a big one. top = highest bid so far or nil. nil = nobody can go higher
	local most = Rules.mostBid(id)
	if not top then return Rules.firstBid(id), math.min(Rules.round(Rules.price(id) * Config.AUCTION.start * 2), most) end
	if top >= most then return nil, nil end
	local small = math.min(math.max(Rules.round(top * (1 + Config.AUCTION.step)), top + step(top)), most)
	local big = math.min(math.max(Rules.round(top * (1 + Config.AUCTION.jump)), small), most)
	return small, big
end
function Rules.crowd(lot, me) -- what the people say when the stamp has come down: the name of a sound. lot = its truth, busted and fooled, price and worth, me = the part of this player or nil
	if lot.truth == "odd" then return "magic" end -- a Factory Error: nobody has ever seen one
	if lot.truth ~= "fake" then return me and me.won and lot.price and lot.worth and lot.price > lot.worth and "aww" or "cheer" end -- he has paid more than it is worth: he hears no cheering
	local fooled = (lot.fooled or 0) > 0 and not lot.busted
	if me and me.mine then return fooled and "cheer" or "aww" end -- it is his own fake: nobody laughs at him
	return (fooled or me and (me.won or me.right == false)) and "gasp" or "laugh" -- and nobody laughs at somebody who has believed it too
end

---------------------------------------------------------------- progress
function Rules.brings(shop, rep) -- { { level, part = 0..1 } }: how often a customer of this shop level brings a thing of this level, with this reputation
	local rich, all, out = Config.REP.rich[1] + (Config.REP.rich[2] - Config.REP.rich[1]) * rep / 100, 0, {}
	for _, level in Config.LEVEL_ORDER do
		local w = Config.LEVELS[level].bring[shop] * (level == "Common" and 1 or rich)
		all += w
		table.insert(out, { level = level, part = w })
	end
	for _, q in out do q.part /= all end
	return out
end
function Rules.later(shop) -- { [id] = true }: things that no customer brings to a shop of this level yet (news of the bigger ones)
	local out = {}
	for n = shop + 1, #Config.SHOP do
		for _, family in Config.SHOP[n].news or {} do
			for _, id in Catalog.families[family] or {} do out[id] = true end
		end
	end
	return out
end
function Rules.news(shop) -- "Phones and Figures": what customers bring from this level on, or nil
	local list = Config.SHOP[shop] and Config.SHOP[shop].news
	return list and table.concat(list, " and ")
end
function Rules.rank(eye) -- number and data of the rank, data of the next one or nil, and how far it is to the next (0..1)
	local n = 1
	for i, r in Config.RANKS do if eye >= r.at then n = i end end
	local now, nxt = Config.RANKS[n], Config.RANKS[n + 1]
	return n, now, nxt, nxt and (eye - now.at) / (nxt.at - now.at) or 1
end
function Rules.stars(rep) return math.clamp(math.floor(rep / 10 + 0.5) / 2, 0, 5) end -- 0 to 5 in half steps
function Rules.familyDone(found, family) -- found = { [id] = true }. A Mythic is extra
	for _, id in Catalog.families[family] do
		if Catalog.items[id].level ~= "Mythic" and Catalog.items[id].launch and not found[id] then return false end
	end
	return true
end

---------------------------------------------------------------- medals and crowns. me = his saved game on the server, State.me on his device
function Rules.medals(me, id) -- how many of the three, and which: found, caught, sold, so many he has sold, so many he needs
	local m, need = me.medals or {}, Config.MEDALS.sell[Catalog.items[id].level]
	local n = (m.sold or {})[id] or 0
	local a, b, c = (me.found or {})[id] == true, (m.fakes or {})[id] == true, n >= need
	return (a and 1 or 0) + (b and 1 or 0) + (c and 1 or 0), a, b, c, math.min(n, need), need
end
function Rules.medalCount(me) -- so many he has, and so many there are
	local n, all = 0, 0
	for _, id in Catalog.launch do n += Rules.medals(me, id); all += 3 end
	return n, all
end
function Rules.familyGold(me, family) -- all medals of a family. A Mythic is extra
	for _, id in Catalog.families[family] do
		if Catalog.items[id].level ~= "Mythic" and Catalog.items[id].launch and Rules.medals(me, id) < 3 then return false end
	end
	return true
end
function Rules.fakeCount(me) -- so many pages of his Fake Book are filled, and so many there are
	local got, n = (me.fakes or {}).got or {}, 0
	for _, id in Catalog.launch do if got[id] then n += 1 end end
	return n, #Catalog.launch
end
function Rules.fakeFamily(me, family) return Rules.familyDone((me.fakes or {}).got or {}, family) end -- all fakes of a family. A Mythic is extra
function Rules.familyBonus(me, family) return Rules.familyGold(me, family) and Config.MEDALS.family or Rules.familyDone(me.found or {}, family) and Config.FAMILY_BONUS or 0 end -- people find so much more fair for it
function Rules.fame(shop, crowns) return math.min(shop + (crowns or 0) * Config.CROWNS.lift, #Config.SHOP) end -- as if his shop had this level: what his customers bring
function Rules.back(shop, crowns) return Config.SHOP[(crowns or 0) > 0 and #Config.SHOP or shop].back end -- places in his back room. Who has a crown keeps the biggest one
function Rules.crownPrice(price, crowns) return (crowns or 0) > 0 and price + Rules.round(price * Config.CROWNS.sells * crowns) or price end -- what a shopper really gives him for a thing with this price

---------------------------------------------------------------- weekly drops. day = number of the UTC day
function Rules.dropDay(date) return date and DateTime.fromIsoDate(date .. "T00:00:00Z").UnixTimestamp // 86400 or nil end -- "2027-01-15"
function Rules.drops(day) -- everything that has come by this day is in the game afterwards. -> the newest family and how many days it is here, or nil: there was no drop yet
	local family, since
	for _, q in Config.DROPS do
		local from = Rules.dropDay(q.date)
		if from and from <= day then
			family, since = q.family, day - from
			for _, id in Catalog.families[family] do
				if not Catalog.items[id].launch then Catalog.items[id].launch = true; table.insert(Catalog.launch, id) end
			end
		end
	end
	return family, since
end

---------------------------------------------------------------- chance. rng = a Random, or anything with :NextNumber()
function Rules.pick(rng, weights) -- { Common = 80, Rare = 20 } -> "Common"
	local names, sum = {}, 0
	for k, w in weights do if w > 0 then table.insert(names, k); sum += w end end
	table.sort(names) -- the same dice always give the same result
	local at = rng:NextNumber() * sum
	for _, k in names do at -= weights[k]; if at < 0 then return k end end
	return names[#names]
end
function Rules.between(rng, range) return range[1] + (range[2] - range[1]) * rng:NextNumber() end
function Rules.one(rng, list) return list[math.min(math.floor(rng:NextNumber() * #list) + 1, #list)] end

return Rules
