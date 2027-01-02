--[[
	REAL OR FAKE - hands for PlayLab: runs inside of the game on the player's device during a playtest, because what the tools of Studio start themselves has copies of its own of all scripts and can open no window.
	Ready.play puts it into StarterPlayerScripts, Ready.save takes it out. Nobody calls it directly: PlayLab writes a wish into the attribute Hands of the player, the answer stands in HandsDone.

	open Stock            opens a window, for some with an example as args (see ARGS)      open Tools snacks      close
	throw 12              throws so many things at the stage of the auction                  auction    writes down by itself how the auction goes. auction again gives it back
	until thief 30        waits up to so many seconds until the auction has this stage (inspect, bid, hammer, reveal, stamp, thief, caught, over)
	say Some words        the small message at the top                                   plate Some words       the plate of the Coach
]]
local me = game:GetService("Players").LocalPlayer
local Client = script.Parent:WaitForChild("Game")
local function get(name) return require(Client:WaitForChild(name)) end
local function first(fits) -- something that he has
	for uid, v in get("State").items do if fits(v) then return uid end end
	return nil
end
local ARGS = {
	Item = function() return { uid = first(function(v) return v.at ~= "auction" end), back = "Stock" } end,
	Look = function() return { uid = first(function(v) return v.at ~= "auction" end), back = "Stock" } end,
	Need = function() return { need = 90000, what = "the Bigger shop", icon = "shop" } end,
	Open = function() return { gift = 100, party = false } end,
	Back = function() return { hours = 9, coins = 940, sold = { { id = "boltbot", price = 110 }, { id = "yeti350", price = 420, new = true }, { id = "aibark", price = 330 }, { id = "winklo", price = 80 } }, back = { "rubaduck" }, empty = 2 } end,
	Card = function() return "kit" end,
}
local DO = {}
function DO.open(name, args)
	local q = ARGS[name] and ARGS[name]() or args ~= "" and args or nil
	if name == "Book" and q then q = { fakes = true, id = q ~= "fakes" and q or nil } end -- open Book fakes, open Book boltbot = its page in the Fake Book
	return get("Screens").open(name, q) and "open" or "not now"
end
function DO.throw(times) -- faster than the server allows is not possible
	local Throws, flown = get("Throws"), 0
	for i = 1, tonumber(times) or 3 do if Throws.throw(({ "tomato", "egg", "pie" })[i % 3 + 1]) then flown += 1 end; task.wait(0.26) end
	return flown .. " thrown"
end
local notes, heard
function DO.auction()
	local State = get("State")
	if heard then return table.concat(notes, "\n") end
	notes = {}
	local last
	heard = State.on("lot", function(lot)
		if not lot then table.insert(notes, string.format("%.1f  no auction", os.clock())) return end
		local q = lot.thief
		local k = string.format("%d of %d %s %s %s", lot.n, lot.of, lot.stage, lot.round or "", lot.top and "$" .. lot.top or "") .. (lot.truth and " " .. lot.truth or "") .. (q and string.format(" %d/%d %s", q.hits, q.need, q.done or "") or "")
		if k ~= last then last = k; table.insert(notes, string.format("%.1f  %s, %.1f left", os.clock(), k, lot.ends - State.now())) end
	end) or true
	return "I write"
end
DO["until"] = function(what, seconds)
	local State, t0 = get("State"), os.clock()
	local function is()
		local lot = State.lot
		if what == "over" then return lot == nil or lot == false or lot.stage == "over" end
		if not lot then return false end
		if what == "hammer" then return lot.stage == "bid" and lot.top ~= nil and lot.ends - State.now() < 1.2 end
		if what == "stamp" then return lot.truth ~= nil end
		if what == "caught" then return lot.thief ~= nil and lot.thief.done ~= nil end
		return lot.stage == what
	end
	while not is() and os.clock() - t0 < (tonumber(seconds) or 30) do task.wait() end
	return is() and "now" or "it did not come"
end
function DO.close() get("Screens").close() return "closed" end
function DO.say(a, b) get("Toasts").show({ text = a .. (b ~= "" and " " .. b or ""), kind = "good", long = true }) return "said" end
function DO.plate(a, b) get("Coach").say("hint", { key = a .. b, text = a .. (b ~= "" and " " .. b or ""), tab = "TIP" }) return "said" end
local n = 0
me:GetAttributeChangedSignal("Hands"):Connect(function()
	local text = me:GetAttribute("Hands")
	if not text then return end
	me:SetAttribute("Hands", nil)
	local what, name, args = string.match(text, "^(%a+) ?(%S*) ?(.*)$")
	local ok, answer = pcall(DO[what] or function() error("no wish " .. tostring(what)) end, name, args)
	n += 1
	me:SetAttribute("HandsDone", n .. " " .. tostring(answer))
end)
