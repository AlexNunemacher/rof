--[[
	REAL OR FAKE - hands for PlayLab: runs inside of the game on the player's device during a playtest, because what the tools of Studio start themselves has copies of its own of all scripts and can open no window.
	Ready.play puts it into StarterPlayerScripts, Ready.save takes it out. Nobody calls it directly: PlayLab writes a wish into the attribute Hands of the player, the answer stands in HandsDone.

	open Stock            opens a window, for some with an example as args (see ARGS)      open Tools snacks      close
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
	return get("Screens").open(name, q) and "open" or "not now"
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
