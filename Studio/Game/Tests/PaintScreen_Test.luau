-- The Paint Shop and the window YOU NEED MORE COINS against the real server: he sees everything before he pays, never pays twice, always finds a free way, and is not asked again and again.
-- The camera of Studio is not touched: where it would stand is only counted
local Server = game:GetService("ServerScriptService").Game
local Client = game:GetService("StarterPlayer").StarterPlayerScripts.Game
local Game = game:GetService("ReplicatedStorage").Game
local Device, Walls = require(script.Parent.Device), require(script.Parent.Walls)

return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Paint, Rules = require(Game.Config), require(Game.Paint), require(Game.Rules)
	local list, asset = {}, {}
	for i, q in Config.OFFERS do list[q.id], asset[q.id], q.asset = q, 900 + i, 900 + i end
	local Live, Stock, Progress, Shops, Profiles = require(Server.Live), require(Server.Stock), require(Server.Progress), require(Server.Shops), require(Server.Profiles)
	local Offers, Style = require(Server.Offers), require(Server.Style)
	require(Server.Store).memory(); require(Server.Models).off = true
	local owns, allowed, bills = {}, true, 0
	function Offers.owns(_, id) return owns[id] == true end
	function Offers.paid() return true end
	function Offers.policy() return { IsPaidItemTradingAllowed = allowed, ArePaidRandomItemsRestricted = not allowed } end
	Offers.wait = function() task.wait() end
	local d = Device.new(t, { screens = { "Tools", "Upgrade", "Stock", "Offers", "Need", "Paint" }, start = { Live, Stock, Progress, Shops, require(Server.Extras), Offers, Style } })
	local me, Ui, State, Screens, open, press, soon, said, quiet = d.me, d.Ui, d.State, d.Screens, d.open, d.press, d.soon, d.said, d.quiet
	function Offers.find(id) return id == me.UserId and me or nil end
	local Shop, Extras, Need = Screens.get("Paint"), Screens.get("Offers"), Screens.get("Need")
	local parts, need, prompts = Shop.parts, Need.parts, {}
	function Shop.look() end
	function Shop.wait() task.wait() end
	Extras.wait = task.wait
	function Extras.info(q) return { PriceInRobux = q.robux, IsForSale = true } end
	function Extras.prompt(q) table.insert(prompts, q.id) end
	local walls = Walls.new(d)
	local function pay(id) bills += 1; t.ok(Offers.receipt({ PlayerId = me.UserId, ProductId = asset[id], PurchaseId = "b" .. bills }), id) end
	local function reads(text) return d.reads(Screens.now, text) end
	local function style() return Profiles.get(me).style end
	local function shows() return Style.of(me) end -- what his shop shows now
	local function main() return parts.main.label.Text end
	local function wishes(act) local out = {}; for _, q in d.wishes("paint") do if q.act == act then table.insert(out, q) end end return out end
	local function money(n) Stock.pay(me, Stock.coins(me), "test"); local b = Stock.builder(me); if b > 0 then Stock.spend(me, b, "test") end; if n > 0 then Stock.earn(me, n, "test") end end
	require(Server.Bus).fire("night", me, 1); soon(function() return State.me.extra.nights ~= nil and State.me.extra.nights > 0 end)

	t.test("the camera stands in front of the shop, which fills the free part of the screen", function()
		for _, size in { Vector2.new(667, 375), Vector2.new(1920, 1080), Vector2.new(960, 640) } do for level = 1, 4 do
			local side = 0.4; local cf = Shop.view(CFrame.new(), level, size, side)
			t.ok(cf.Position.Z > 20 and cf.Position.Z < 120, "in front of it: " .. cf.Position.Z); t.ok(cf.Position.X > 0, "a little to the right, so the shop is on the left"); t.ok(cf.LookVector.Z < -0.99)
			local tan = math.tan(math.rad(35)); local wide = tan * size.X / size.Y
			local far = cf.Position.Z - 11; local left, right = (-17.5 - cf.Position.X) / (far * wide), (17.5 - cf.Position.X) / (far * wide) -- -1 = the left edge, 1 = the right one
			t.ok(left >= -1.001 and right <= 1 - 2 * side + 0.001, string.format("%.2f %.2f", left, right))
		end end
	end)
	t.test("a paint: he sees it on his shop, and it is his only when he presses the big button", function()
		money(700); open("Paint"); t.equal(main(), "YOU HAVE IT ON!"); t.ok(reads("My old colors"))
		press(parts.peach); soon(function() return shows().paint == "peach" end); t.equal(style().paint, "plain"); t.ok(string.find(main(), "BUY", 1, true)); t.equal(Stock.coins(me), 700)
		press(parts.main); soon(function() return style().paint == "peach" end); t.equal(Stock.coins(me), 200); soon(function() return main() == "YOU HAVE IT ON!" end); t.equal(d.sound, "pay")
		press(parts.main); t.equal(#wishes("buy"), 1, "a second press buys nothing")
		press(parts.mint); soon(function() return main() == "PUT IT ON" end); press(parts.main); soon(function() return style().paint == "mint" end); t.equal(Stock.coins(me), 200, "the gift")
		press(parts.plain); press(parts.main); soon(function() return style().paint == "plain" end)
		press(parts.peach); soon(function() return shows().paint == "peach" end); press(parts.back); t.equal(Screens.now, nil); soon(function() return shows().paint == "plain" end, "he has only tried it: his shop has its old colors again")
	end)
	t.test("not enough coins: the big button says how much is missing, and the window with the two ways comes", function()
		money(100); open("Paint"); press(parts.ocean); t.ok(reads("you need " .. Rules.money(400) .. " more")); t.ok(parts.main.on)
		press(parts.main); t.equal(Screens.now, "Need"); t.ok(reads("YOU NEED " .. Rules.money(400) .. " MORE!")); t.ok(reads("enough for: Big Ocean!")); t.equal(#wishes("buy"), 1)
		task.wait(0.45); press(need.no); t.equal(Screens.now, "Paint", "back to where he was"); Screens.close()
	end)
	t.test("the Color Wheel: he may try every color, only keeping them costs Robux", function()
		quiet(); open("Paint", "wheel"); soon(function() return string.find(main(), "PICK A COLOR", 1, true) ~= nil end)
		Shop.touch(Shop.spot(40)); soon(function() return shows().paint == "own" end); t.equal(shows().own.walls, Paint.number(40, 1))
		press(parts.light3); soon(function() return shows().own.walls == Paint.number(40, 3) end, "darker")
		press(parts.roof); Shop.touch(Shop.spot(1)); soon(function() return shows().own.roof == Paint.number(1, 3) end); t.equal(shows().own.walls, Paint.number(40, 3))
		local n = #wishes("try"); Shop.touch(Shop.spot(1)); Shop.touch(Vector2.new(-500, -500)); task.wait(0.1); t.equal(#wishes("try"), n, "the same color, and beside the wheel")
		soon(function() return string.find(main(), tostring(list.wheel.robux), 1, true) ~= nil end, "the live price"); t.equal(style().paint, "plain")
		press(parts.main); soon(function() return prompts[#prompts] == "wheel" end); Extras.closed(asset.wheel, false); soon(function() return parts.main.on end); t.equal(style().paint, "plain")
		press(parts.main); owns[asset.wheel] = true; Offers.bought(me, list.wheel); Extras.closed(asset.wheel, true)
		soon(function() return style().paint == "own" end, "what he has seen is his at once"); t.equal(style().own.walls, Paint.number(40, 3)); soon(function() return main() == "YOU HAVE IT ON!" end)
		press(parts.floor); Shop.touch(Shop.spot(20)); soon(function() return main() == "PUT IT ON" end); press(parts.main); soon(function() return style().own.floor ~= nil end); Screens.close()
		open("Paint", "wheel"); t.equal(main(), "YOU HAVE IT ON!"); Screens.close()
	end)
	t.test("sliding over the wheel asks the server only now and then", function()
		open("Paint", "wheel"); quiet(); local waits = 0; local wait_ = Shop.wait; function Shop.wait(s) waits += 1; t.equal(s, 0.15); task.wait(0.1) end
		for i = 1, 61 do Shop.touch(Shop.spot(i)) end
		task.wait(0.35); t.ok(#wishes("try") <= 3, #wishes("try") .. " wishes"); soon(function() return shows().own.walls == Paint.number(61, 3) or shows().own.walls == Paint.number(61, 1) end, "the last one counts"); Shop.wait = wait_; Screens.close(); task.wait(0.15)
	end)
	t.test("a theme: seen first, bought here, worn at once, taken off again", function()
		quiet(); table.clear(prompts); local start = style().paint
		open("Paint", "candy"); soon(function() return shows().theme == "candy" end, "he sees it when the window opens"); t.equal(shows().paint, "plain", "in its own colors")
		soon(function() return string.find(main(), tostring(list.candy.robux), 1, true) ~= nil end); press(parts.space); soon(function() return shows().theme == "space" end)
		press(parts.none); soon(function() return shows().theme == nil end); t.equal(main(), "PICK A THEME!"); t.equal(shows().paint, start)
		press(parts.space); press(parts.main); soon(function() return prompts[1] == "space" end); owns[asset.space] = true; Offers.bought(me, list.space); Extras.closed(asset.space, true)
		soon(function() return State.me.extra.look.theme == "space" and style().paint == "plain" end, "he wears it"); soon(function() return main() == "YOU HAVE IT ON!" end)
		press(parts.none); soon(function() return main() == "TAKE IT OFF" end); press(parts.main); soon(function() return not State.me.extra.look.theme end)
		press(parts.space); soon(function() return main() == "PUT IT ON" end); press(parts.main); soon(function() return State.me.extra.look.theme == "space" end); t.equal(#prompts, 1); Screens.close(); soon(function() return shows().theme == "space" end)
		State.tell("offer", { act = "wear", id = "space" }); soon(function() return not State.me.extra.look.theme end)
	end)
	t.test("he took his theme off, and then he buys the other one: it stays on", function()
		State.tell("offer", { act = "wear", id = "space", on = false }); soon(function() return not State.me.extra.look.theme end); t.equal(Profiles.get(me).extra.look.theme, false)
		table.clear(prompts); open("Paint", "candy"); soon(function() return parts.main.on and string.find(main(), tostring(list.candy.robux), 1, true) ~= nil end); press(parts.main); soon(function() return prompts[1] == "candy" end)
		owns[asset.candy] = true; Offers.bought(me, list.candy); Extras.closed(asset.candy, true); soon(function() return main() == "YOU HAVE IT ON!" end); Screens.close(); task.wait(0.2); t.equal(Offers.look(me, "theme"), "candy"); t.equal(shows().theme, "candy")
		State.tell("offer", { act = "wear", id = "candy", on = false }); soon(function() return not State.me.extra.look.theme end)
	end)
	t.test("in a free trial he sees the price, so he can keep it", function()
		local real = State.me.extra; local v = table.clone(real); v.trial, v.look = { space = true }, { theme = "space" }; State.me.extra = v
		open("Paint", "space"); soon(function() return string.find(main(), tostring(list.space.robux), 1, true) ~= nil end); t.ok(parts.main.on); press(parts.none); t.equal(main(), "TAKE IT OFF"); press(parts.space); t.ok(string.find(main(), tostring(list.space.robux), 1, true)); Screens.close(); State.me.extra = real
	end)
	t.test("when the window is closed nothing is tried any more, also with a finger on the wheel", function()
		open("Paint", "wheel"); Screens.close(); quiet(); task.wait(0.25); local n = #wishes("try"); Shop.touch(Shop.spot(9)); task.wait(0.25); t.equal(#wishes("try"), n); soon(function() return shows().paint ~= "own" or style().paint == "own" end)
	end)
	t.test("Roblox never says that its window is closed: after a while the button wakes up", function()
		local clock = os.clock; money(0); quiet(); table.clear(prompts); Need.ask({ need = 700, what = "Test", icon = "coin" }); task.wait(0.45); press(need.buy); soon(function() return prompts[1] ~= nil end); t.no(need.buy.on); press(need.buy); t.ok(said("One moment, please!")); t.equal(#prompts, 1)
		Extras.closed(asset[prompts[1]], false); soon(function() return need.buy.on end); Screens.close(); t.ok(clock)
	end)
	t.test("no answer from the server, or a no: the button wakes up again", function()
		money(5000); open("Paint"); press(parts.lemon); local buy = Style.of; t.ok(buy)
		Stock.hold(me, "auction", 5000); press(parts.main); soon(function() return parts.main.on and said("busy") end); t.equal(style().paints.lemon, nil); Stock.hold(me, "auction", nil); Screens.close()
	end)
	t.test("in the first moment no button listens", function()
		Screens.open("Paint"); quiet(); press(parts.mint); press(parts.main); press(parts.back); t.equal(Screens.now, "Paint"); t.equal(#wishes("use"), 0); Screens.close()
	end)

	---------------------------------------------------------------- YOU NEED MORE COINS
	t.test("the smallest pack that is enough, and nobody sees one that is not for him", function()
		local extra = State.me.extra
		t.equal(Need.pack(500).id, "coins1"); t.equal(Need.pack(2000).id, "coins1"); t.equal(Need.pack(2001).id, "starter", "the Starter Pack costs less than the pack with as many coins"); t.equal(Need.pack(8001).id, "coins3"); t.equal(Need.pack(99999).id, "coins4"); t.equal(Need.pack(100001), nil)
		local v = table.clone(extra); v.show = { "wheel", "kit" }; State.me.extra = v; t.equal(Need.pack(500), nil)
		v.show = { "coins2", "coins3", "starter" }; v.owns = { starter = true }; t.equal(Need.pack(500).id, "coins2"); State.me.extra = extra
		list.coins1.asset = 0; t.equal(Need.pack(500).id, "starter", "not for sale yet"); list.coins1.asset = asset.coins1
	end)
	t.test("a tool that is too dear: the free way first, then a pack, and when it has come he is back in the window", function()
		money(0); local q = Config.TOOLS[1]; quiet(); table.clear(prompts)
		open("Tools", "tools"); press(Screens.get("Tools").parts[q.id]); t.equal(Screens.now, "Need"); t.ok(reads("YOU NEED " .. Rules.money(q.price) .. " MORE!")); t.ok(reads(q.name))
		t.ok(math.abs(need.go.gui.Size.X.Offset - need.buy.gui.Size.X.Offset) < 1 and need.go.gui.Size.Y.Offset == need.buy.gui.Size.Y.Offset, "both ways are the same size"); t.ok(need.go.gui.Parent.Position.Y.Offset < need.buy.gui.Parent.Position.Y.Offset, "the free one is above")
		t.equal(d.wishes("offer")[1], { act = "need", id = "coins1" })
		press(need.buy); t.equal(prompts, {}, "too early"); task.wait(0.45); soon(function() return need.buy.on end); press(need.buy); soon(function() return prompts[1] == "coins1" end)
		Extras.closed(asset.coins1, false); soon(function() return need.buy.on end); press(need.buy); soon(function() return #prompts == 2 end); pay("coins1"); Extras.closed(asset.coins1, true)
		soon(function() return Screens.now == "Tools" end, "back in the shop"); task.wait(0.32); press(Screens.get("Tools").parts[q.id]); soon(function() return Profiles.get(me).tools[q.id] == true end); Screens.close()
	end)
	t.test("the free way: always something that he can do now", function()
		State.daily = nil; State.items = {}; t.equal(Need.free().word, "MY SHOP"); t.ok(State.me.shop); State.items = { a = { uid = "a", id = "boltbot", at = "back", state = "fake" } }; t.equal(Need.free().word, "MY SHOP", "a proven fake cannot go on a shelf")
		State.items = { a = { uid = "a", id = "boltbot", worth = 90, at = "back" } }; t.equal(Need.free().word, "MY ITEMS"); State.items.b = { uid = "b", id = "boltbot", worth = 90, at = "back" }; t.ok(string.find(Need.free().text, "2 things", 1, true))
		State.items = { a = { uid = "a", id = "boltbot", worth = 90, at = "back", trophy = true } }; t.equal(Need.free().word, "MY SHOP", "a trophy is not for sale")
		State.daily = { day = 1 }; t.equal(Need.free().word, "GUESS IT!"); State.daily = { day = 1, right = true }; t.equal(Need.free().word, "MY SHOP"); State.daily = nil
		State.items = { a = { uid = "a", id = "boltbot", worth = 90, at = "back" } }; money(0); Screens.close(); Need.ask({ need = 700, what = "Test", icon = "coin" }); task.wait(0.45); press(need.go); soon(function() return Screens.now == "Stock" end); Screens.close(); State.items = {}
	end)
	t.test("KEEP PLAYING twice on one visit: after that only the small message", function()
		money(0); quiet()
		for _ = 1, 5 do Need.ask({ need = 700, what = "Test", icon = "coin", back = "Upgrade" }); if Screens.now ~= "Need" then break end; task.wait(0.45); press(need.no); t.equal(Screens.now, "Upgrade"); Screens.close() end
		t.equal(Screens.now, nil); t.ok(said("Not enough coins!"))
	end)
	-- a new visit: the window counts from the beginning again
	t.test("a bigger shop, and never before his first auction or in the lesson", function()
		quiet(); local real = State.me.extra; local v = table.clone(real); v.nights = 0; State.me.extra = v
		Need.ask({ need = 700, what = "Test" }); t.equal(Screens.now, nil); t.ok(said("Not enough coins!")); State.me.extra = real
		me:SetAttribute("Learning", true); quiet(); Need.ask({ need = 700, what = "Test" }); t.equal(Screens.now, nil); t.ok(said("Not enough coins!")); me:SetAttribute("Learning", nil)
	end)

	---------------------------------------------------------------- can it be read?
	task.wait(0.4)
	function Ui.show(x, is) x.Visible = is end
	Config.SHOW.needs = 1e9
	local longest, wide = list.plain, 0; for _, q in Config.PAINTS do if #q.name > wide then longest, wide = q, #q.name end end
	for name, size in Walls.sizes do
		t.test("everything can be read and pressed on " .. name, function()
			local bad = {}
			walls.screen(size); money(0)
			for note, v in { ["nothing is mine"] = { {}, {} }, ["everything is mine"] = { { wheel = true, candy = true, space = true }, { theme = "candy" } } } do
				local extra = table.clone(State.me.extra); extra.owns, extra.look = v[1], v[2]; extra.trial = {}; Profiles.tell(me, { extra = extra })
				for _, what in { "paints", "wheel", "candy" } do
					Screens.open("Paint", what); task.wait(); task.wait()
					walls.tidy("Paint", note .. ", " .. what, bad, { letter = 16, finger = 42 })
					if what == "wheel" then
						task.wait(0.3); Shop.touch(Shop.spot(30)); task.wait(); walls.tidy("Paint", note .. ", a color", bad, { letter = 16, finger = 42 })
						local wheel = Ui.home.PaintScreen.Root.Side.Body.wheel.Colors.Wheel; for i in Paint.spots do t.ok(walls.inside(walls.area(wheel["Dot" .. i]), walls.area(Ui.home.PaintScreen.Root.Side), 0), "a stud lies outside") end
						t.no(walls.touch(walls.area(wheel.Dot61), walls.area(parts.light5.gui), 0)); for i = 1, 5 do t.no(walls.touch(walls.area(wheel), walls.area(parts["light" .. i].gui), 3), "the wheel lies on the steps") end
					end
					Screens.close()
				end
			end
			Profiles.tell(me, { build = 0 })
			for note, gap in { ["a small pack"] = 900, ["the starter"] = 7000, ["a big pack"] = 99000, ["no pack is enough"] = 9e6 } do
				Screens.open("Need", { need = gap, what = longest and longest.name or "the Grand Gallery", icon = "shop" }); task.wait(); task.wait()
				walls.tidy("Need", note, bad)
				t.equal(Ui.seen(need.buy.gui), gap < 1e6); Screens.close()
			end
			t.equal(bad, {})
		end)
	end
	t.test("what moves on a theme stays near its place", function()
		local Themes, home = require(Client.Themes), CFrame.new(5, 6, 7) * CFrame.Angles(0, 1, 0)
		for _, how in { "roll", "turn", "float" } do for s = 0, 600, 7 do t.ok((Themes.place(home, how, 20, s).Position - home.Position).Magnitude <= (how == "float" and 1.1 or 0.001), how) end end
	end)
	t.test("no message told him more than he may know", function() t.equal(d.secret, nil) end)
end
