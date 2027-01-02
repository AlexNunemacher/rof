-- The small messages on every screen: they lie on no button, not on the Guidebook, the bubble, the receipt, the verdict of the auction or the sentence of the Coach, and their words can be read
-- Stand-ins: none
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
local Client = game:GetService("StarterPlayer").StarterPlayerScripts.Game
local Device, Walls = require(script.Parent.Device), require(script.Parent.Walls)

return function(t)
	local Lines = require(Game.Lines)
	local d = Device.new(t, { screens = { "Counter", "Auction", "Settings", "Book" }, start = { require(Server.Stock) } })
	local Ui, State, Screens, soon = d.Ui, d.State, d.Screens, d.soon
	local walls = Walls.new(d)
	function Ui.show(x, is) x.Visible = is end
	function Ui.pop() end
	require(Client.Inspector).ready = function() return true end
	local Coach, Hud, Toasts = require(Client.Coach), require(Client.Hud), d.Toasts
	local Counter, Auction = Screens.get("Counter"), Screens.get("Auction")
	Counter.drawer, Auction.drawer = d.drawer, d.drawer
	Hud.start(); Toasts.start(); Counter.start(); Auction.start(); Coach.start()
	d.me:SetAttribute("Learning", nil)
	State.set("me", { coins = 1250, shop = 1, first = { guests = 2, open = true }, extra = { nights = 1 }, jobs = {}, goal = { text = "New Fake of the Day!", icon = "eye", go = "daily" } })

	local LOOK = { Bubble = true, Head = true, Result = true, Guide = true, Low = true, Word = true, Why = true, Left = true, Hint = true, Goal = true } -- what he reads
	local function toasts() local out = {}; for _, x in Ui.home.Toasts:GetDescendants() do if x.Name == "Toast" and x.Visible then table.insert(out, x) end end return out end
	local function area(x) -- on the whole screen: the bar of Roblox pushes some layers down, here they only are shorter
		local a, layer = walls.area(x), x:FindFirstAncestorWhichIsA("SurfaceGui")
		if layer.Name == "HudTop" or layer.Name == "HudLevel" then return { a[1], 29 - (a[4] - a[2]) / 2, a[3], 29 + (a[4] - a[2]) / 2 } end -- these two lie in the bar itself
		local down = Coach.parts.plate:FindFirstAncestorWhichIsA("SurfaceGui").CanvasSize.Y - layer.CanvasSize.Y
		return { a[1], a[2] + down, a[3], a[4] + down }
	end
	local bad = {}
	local function look(note)
		task.wait(); task.wait()
		local list = toasts()
		if #list == 0 then table.insert(bad, note .. ": there is no message") end
		for i, q in list do
			local a, words = area(q), q:FindFirstChildWhichIsA("TextLabel")
			if a[1] < 0 or a[3] > area(q:FindFirstAncestor("Root"))[3] + 1 then table.insert(bad, note .. ": it sticks out of the screen") end
			if words.TextBounds.Y < 1 or not words.TextFits then table.insert(bad, note .. ": the words do not fit: " .. words.Text) end
			for _, x in Ui.home:GetDescendants() do
				local button = x:IsA("TextButton") and x.Name ~= "Glass" or x:IsA("GuiObject") and LOOK[x.Name]
				if button and not x:IsDescendantOf(Ui.home.Toasts) and x:FindFirstAncestorWhichIsA("SurfaceGui") and Ui.seen(x) and walls.touch(a, area(x), 1) then
					table.insert(bad, string.format("%s: message %d of %d lies on %s", note, i, #list, x.Name == "Tap" and x.Parent.Name or x.Name))
				end
			end
		end
	end
	local function say(n) -- the longest ones that can come there
		for i = 1, n do Toasts.show({ text = ({ "That one is WANTED! Bring it to the board at the gate.", "3 things sold: $12,400", "New in your Guidebook: Captain Duckworth!" })[i], kind = "good", long = true }) end
	end
	local function hush() for _, x in toasts() do x.Visible = false; x.Parent = nil end end

	local n = 0
	local function thing(key) local m = Instance.new("Model"); m.Name = key; m.Parent = d.drawer end
	local function talk(more)
		n += 1
		local v = { kind = "counter", id = "tincrownoflombardo", key = "talk" .. n, ask = 12800, hearts = 3, most = 3, found = {}, tried = {}, tests = {}, reward = 10, cheap = 5, say = "Look how it shines in the sun! It was my grandpa's best friend's!", mood = "normal", who = "Patrick" }
		for k, x in more or {} do v[k] = x end
		thing(v.key); State.set("deal", v)
		soon(function() return Screens.now == "Counter" and Counter.bench.look ~= nil end, "the talk is open")
		return v
	end
	local function lot(stage, more, mine)
		n += 1; thing("lot" .. n)
		local v = { run = "big" .. n, n = 1, of = 5, stage = stage, ends = State.now() + 60, id = "bleepo", level = "Common", seller = "Patrick_Grandmaster7", line = "There is only one in the whole world!", calls = 1, callers = 4, small = 25, big = 50, people = {}, top = stage == "bid" and 25 or nil, topId = "bot1", topName = "Captain Crumb" }
		local m = { run = "big" .. n, n = 1, key = "lot" .. n, tests = {}, left = 2, purse = 150, row = 0, next = 10 }
		for k, x in more or {} do v[k] = x end
		for k, x in mine or {} do m[k] = x end
		State.set("lot", nil); State.set("lotMe", nil); if Screens.now then Screens.close() end
		State.set("lotMe", m); State.set("lot", v)
		soon(function() return Screens.now == "Auction" end, "the auction is open")
		return v, m
	end
	local function street() State.set("deal", false); State.set("lot", nil); State.set("lotMe", nil); if Screens.now then Screens.close() end; task.wait() end
	local LONG = Lines.hints.fake

	for name, size in Walls.sizes do
		t.test("no message lies on something else: " .. name, function()
			table.clear(bad); walls.screen(size); street(); hush()
			say(3); look("street"); Coach.say("hint", { key = "a", text = LONG, tab = "TIP" }); look("street with a sentence"); Coach.clear("hint"); hush()
			d.open("Settings"); task.wait(0.4); LOOK.Head = nil; say(3); task.wait(0.5); look("a window"); if Ui.phone then t.equal(#toasts(), 1, "only the newest one") end LOOK.Head = true; hush(); street() -- in a window they lie on its title
			d.open("Book"); task.wait(0.4); LOOK.Head = nil; say(3); task.wait(0.5); look("the Guidebook with its second button"); LOOK.Head = true; hush(); street()
			talk(); say(2); Coach.say("hint", { key = "b", text = LONG, tab = "TIP" }); look("talk"); Coach.clear("hint"); hush()
			local v = talk({ found = { count = "There are 3 buttons" } }); say(2); look("a mistake"); v = table.clone(v); v.stamped = true; State.set("deal", v); look("stamped"); hush()
			v = talk(); v = table.clone(v); v.over = { how = "bought", price = 12800, coins = -12800, uid = "x1", slot = 1 }; State.set("deal", v); say(2); look("prices"); task.wait(0.3); look("prices, a moment later"); hush()
			v = talk(); v = table.clone(v); v.over = { how = "sent", price = 0, truth = "fake", coins = 120, flaws = { count = "There are 3 buttons", label = "BLEEP0" } }; State.set("deal", v); say(2); look("sent away"); hush(); street()
			State.set("phase", "Bell"); talk(); soon(function() return Ui.seen(Counter.parts.auction.gui) end, "the bell"); say(2); Coach.say("hint", { key = "c", text = LONG, tab = "TIP" }); look("the bell"); Coach.clear("hint"); hush(); street(); State.set("phase", "Auction")
			lot("inspect"); say(2); Coach.say("hint", { key = "d", text = LONG, tab = "TIP" }); look("looking"); Coach.clear("hint"); hush()
			lot("inspect", nil, { mine = true, lines = { "It was my grandpa's best friend's!", "Look how it shines in the sun!", "My cat sleeps next to it every night!" } }); say(2); look("his own thing"); hush()
			lot("bid", nil, { call = "real" }); say(2); look("bidding"); Coach.say("hint", { key = "e", text = LONG, tab = "TIP" }); hush(); say(1); look("bidding with a sentence"); Coach.clear("hint"); hush()
			local l, m = lot("bid", nil, { call = "real" })
			say(2); l = table.clone(l); l.stage = "reveal"; State.set("lot", l); look("the stamp falls")
			l, m = table.clone(l), table.clone(m); l.truth, l.tier, l.fooled, l.busted, l.flaws, l.said, l.price, l.winnerId, l.worth = "fake", "Good", 2, true, { seams = "Pink shadow beside the monster", serial = "The number starts with VV instead of W" }, {}, 90, "bot1", 100
			m.right, m.coins, m.eye = false, 0, 0; State.set("lotMe", m); State.set("lot", l); task.wait(0.5); hush(); say(2); look("the verdict")
			soon(function() return Ui.seen(Auction.parts.next.gui) end, "his sheet", 6); hush(); say(2); look("his sheet"); hush(); street(); State.set("phase", "Shop")
			t.equal(bad, {})
		end)
	end
end
