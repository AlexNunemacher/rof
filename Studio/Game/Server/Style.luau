--[[
	REAL OR FAKE - what a shop looks like: its colors (the Paint Shop) and its theme. Only looks, never anything that helps to win.

	Style.start()   Style.step(now)
	Style.of(player) -> { paint, own, theme }      what his shop wears now, also while he only tries something
	Style.colors(q) -> { walls = Color3, ... }     the colors of such a look. {} = the shop's own ones
	Style.show(plot)                               dresses the building that stands there now. Shops calls it after every new building and every new owner

	SAVED     data.style = { paint = "plain", a paint of Config.PAINTS, or "own" (picked on the Color Wheel), paints = { peach = true }: what he has bought,
	          own = { walls = 12, ... }: his own colors, numbers of Shared/Paint }. Which theme he wears stands in extra.look.theme (Offers)
	WISHES    paint { act, id, theme, walls, roof, trim, letters, floor }
	          try: his shop shows this until he is done, he does not have to own it. id = "plain", a paint or "own" with the five numbers, theme = the id of a theme or "none"
	          buy: a paint for coins (Builder Coins pay for it too)     use: a paint he has, "plain", or "own" (only with the Color Wheel)     done: the window is closed

	The map is painted here and nowhere else. Every building remembers its old colors (Paint.scan), and it gets them back before it is put away.
]]
local ServerStorage = game:GetService("ServerStorage")
local Game = game:GetService("ReplicatedStorage").Game
local Config, Net, Paint = require(Game.Config), require(Game.Net), require(Game.Paint)
local S = script.Parent
local Bus, Models, Offers, Profiles, Shops, Stock = require(S.Bus), require(S.Models), require(S.Offers), require(S.Profiles), require(S.Shops), require(S.Stock)
local Style = {}
local PLAIN = { paint = "plain", own = {} } -- a shop without an owner
local AREAS = Config.PAINT

local paints = {} -- [id] = paint
for _, q in Config.PAINTS do paints[q.id] = q end
local tries = {} -- [player] = what he tries out now: { paint, own, theme, at = when he has said it }
local HOLD, REST = 180, 0.5 -- seconds: his window says it again every minute, so without news for so long it is closed. And so fast after each other a shop may get other things of a theme
local clock, moved, late = nil, {}, {} -- moved = when his shop got the things of another theme, late = it still has to get them
local worn = {} -- [plot] = { house = the painted building, theme = id, model = its things, away = what of the map is hidden for them }
local scans = {} -- [house] = Paint.scan. The buildings are always the same ones

---------------------------------------------------------------- what he wears
local function saved(player) local data = Profiles.get(player) return data and data.style end
local function has(style, id) return id == "plain" or paints[id] ~= nil and (paints[id].price == 0 or style.paints[id] == true) end
function Style.of(player)
	local style, try = saved(player), tries[player]
	if not style then return PLAIN end
	if try then return try end
	local paint = style.paint
	if paint == "own" and not Offers.has(player, "wheel") or paint ~= "own" and not has(style, paint) then paint = "plain" end -- the trial of the wheel is over
	return { paint = paint, own = style.own, theme = Offers.look(player, "theme") }
end
function Style.colors(q)
	local theme = q.theme and Config.THEMES[q.theme]
	local out = theme and Paint.of(theme) or {}
	if paints[q.paint] then return Paint.of(paints[q.paint].colors) end
	if q.paint == "own" then for _, a in AREAS do if q.own[a.id] then out[a.id] = Paint.color(q.own[a.id]) end end end -- what he has not picked stays as it was
	return out
end
local function tell(player)
	local style = saved(player)
	if style then Profiles.tell(player, { style = style }) end
end

---------------------------------------------------------------- the building
local function strip(plot) -- away with the theme
	local q = worn[plot]
	if q.model then q.model:Destroy() end
	for _, x in q.away do Models.hide(x, false) end
	q.model, q.theme, q.away = nil, nil, {}
end
local function theme(plot, house, id) -- its things. All of them stand where the counter of this building tells it, so one pattern fits every plot
	local q, folder = worn[plot], ServerStorage:FindFirstChild("ShopThemes")
	local pattern = id and folder and folder:FindFirstChild(id .. house:GetAttribute("Level"))
	local spot = pattern and Shops.spot(plot, "InspectSpot")
	if q.theme == id then return end
	strip(plot)
	q.theme = id
	if not spot then return end
	q.model = pattern:Clone()
	q.model:PivotTo(spot)
	q.model.Parent = Models.world("Themes", plot)
	for name in string.gmatch(pattern:GetAttribute("Hides") or "", "[^,]+") do
		for _, x in house:GetDescendants() do if x.Name == name and x:IsA("Model") then table.insert(q.away, x) end end
	end
	for _, x in q.away do Models.hide(x, true) end
end
function Style.show(plot)
	if Models.off then return end
	local house, player = Shops.house(plot), Shops.owner(plot)
	local q = worn[plot]
	if q and q.house ~= house then
		strip(plot)
		Paint.put(scans[q.house] or {}, {}) -- without a list nobody has ever painted it
		worn[plot], q = nil, nil
	end
	if not house then return end
	if not q then q = { house = house, away = {} }; worn[plot] = q end
	local look = player and Style.of(player) or PLAIN
	if not scans[house] then
		if look == PLAIN then return end -- nothing to paint yet: most shops never need this list
		scans[house] = Paint.scan(house, require(ServerStorage.MapBuilder.Kit).C[house:GetAttribute("Color")])
	end
	Paint.put(scans[house], Style.colors(look))
	theme(plot, house, look.theme)
end
local function again(player)
	local plot = Shops.plot(player)
	if plot then Style.show(plot) end
end

---------------------------------------------------------------- what the player wants
local function picked(wish) -- his five numbers. nil = one of them is no color
	local own = {}
	for _, a in AREAS do
		local n = wish[a.id]
		if n and n >= Paint.COLORS then return nil end
		own[a.id] = n
	end
	return own
end
local acts = {}
function acts.try(player, _, wish)
	local own = picked(wish)
	if not own or not (wish.id == "own" or wish.id == "plain" or paints[wish.id]) then return false, "unknown" end
	local on = Config.THEMES[wish.theme or ""] and wish.theme or nil
	local other = Style.of(player).theme ~= on
	tries[player] = { paint = wish.id, own = own, theme = on, at = clock or 0 }
	for _, id in { wish.id == "own" and "wheel" or "", on or "" } do if id ~= "" and not Offers.has(player, id) then Offers.count(player, id, "try") end end
	if other or late[player] then
		if clock and moved[player] and clock - moved[player] < REST then late[player] = true return true end -- a moment later (step)
		moved[player], late[player] = clock or 0, nil
	end
	again(player)
	return true
end
function acts.done(player)
	tries[player], late[player] = nil, nil
	again(player)
	return true
end
function acts.buy(player, style, wish)
	local q = paints[wish.id]
	if not q then return false, "unknown" end
	if has(style, q.id) then return false, "You have it already!" end
	if q.prize then return false, "This one is a prize for " .. q.prize .. "!" end
	if not Stock.spend(player, q.price, "paint") then return false, Stock.why(player, q.price - Stock.builder(player)) end
	style.paints[q.id], style.paint = true, q.id
	if tries[player] then tries[player].paint = q.id end
	again(player)
	tell(player)
	return true
end
function acts.use(player, style, wish)
	if wish.id == "own" then
		if not Offers.has(player, "wheel") then return false, "You do not have the Color Wheel yet!" end
		local own = picked(wish)
		if not own then return false, "unknown" end
		style.own = own
	elseif not (wish.id and has(style, wish.id)) then return false, "You do not have this yet!" end
	style.paint = wish.id
	if tries[player] then tries[player].paint, tries[player].own = wish.id, style.own end
	again(player)
	tell(player)
	return true
end

function Style.step(now)
	clock = now
	for player, q in tries do
		if now - q.at > HOLD then acts.done(player)
		elseif late[player] and now - moved[player] >= REST then moved[player], late[player] = now, nil; again(player) end
	end
end
function Style.start()
	Shops.dress = Style.show
	Bus.hello("me.style", saved)
	Bus.on("dressed", again) -- he has bought a theme, put one on or taken it off (Offers)
	Bus.on("leaving", function(player) tries[player], moved[player], late[player] = nil, nil, nil end)
	local shape = { act = "word", id = "word?", theme = "word?" }
	for _, a in AREAS do shape[a.id] = "int?" end
	Net.handle("paint", shape, function(player, wish)
		local style = saved(player)
		if not style then return false, "loading" end
		if not acts[wish.act] then return false, "unknown" end
		return acts[wish.act](player, style, wish)
	end)
end

return Style
