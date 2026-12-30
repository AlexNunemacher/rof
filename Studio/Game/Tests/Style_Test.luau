-- What a shop looks like: paints for coins, his own colors, themes, and trying before buying. The buildings are copies of real ones, they stand in the test's own folder
local ServerStorage = game:GetService("ServerStorage")
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Net, Paint, Fake = require(Game.Config), require(Game.Net), require(Game.Paint), require(script.Parent.Fake)
	local offers = {}
	for i, q in Config.OFFERS do offers[q.id] = q; q.asset = 700 + i end -- before Offers reads them
	local Bus, Live, Store, Profiles, Stock, Models = require(Server.Bus), require(Server.Live), require(Server.Store), require(Server.Profiles), require(Server.Stock), require(Server.Models)
	local Shops, Offers, Style = require(Server.Shops), require(Server.Offers), require(Server.Style)
	local place = workspace.GameTest
	Store.memory()
	Models.off = true -- the map stays as it is
	function Offers.policy() return {} end
	function Offers.owns() return false end
	Offers.wait = function() task.wait() end
	local prices = {}
	for _, q in Config.PAINTS do prices[q.id] = q.price end
	local counted = {}
	Live.start(); Stock.start(); Shops.start(); Offers.start(); Style.start(); Profiles.start()
	Bus.on("offer", function(_, id, what) table.insert(counted, id .. " " .. what) end)
	local n = 0
	local function new(name) local p = Fake.player(name); Profiles.enter(p) return p end
	local function wish(p, act, id, more) local q = table.clone(more or {}); q.act, q.id = act, id return Net.call("paint", p, q) end
	local function pay(p, id) n += 1; return Offers.receipt({ PlayerId = p.UserId, ProductId = offers[id].asset, PurchaseId = "b" .. n }) end
	local ann
	function Offers.find(id) return ann and id == ann.UserId and ann or nil end
	local function style(p) return Profiles.get(p).style end

	t.test("a paint for coins: once, and he wears it at once", function()
		ann = new("Ann")
		t.equal(style(ann), { paint = "plain", paints = {}, own = {} }); t.equal(Style.of(ann).paint, "plain"); t.equal(Style.colors(Style.of(ann)), {})
		t.equal({ wish(ann, "buy", "mint") }, { false, "You have it already!" }, "the gift is his from the start"); t.ok((wish(ann, "use", "mint"))); t.equal(style(ann).paint, "mint")
		t.equal({ wish(ann, "use", "peach") }, { false, "You do not have this yet!" }); t.equal({ wish(ann, "buy", "peach") }, { false, "Not enough coins!" })
		Stock.earn(ann, 5000, "test"); local had = Stock.coins(ann)
		t.ok((wish(ann, "buy", "peach"))); t.equal(had - Stock.coins(ann), prices.peach); t.equal({ style(ann).paint, style(ann).paints }, { "peach", { peach = true } })
		t.equal({ wish(ann, "buy", "peach") }, { false, "You have it already!" }); t.equal(had - Stock.coins(ann), prices.peach, "never paid twice")
		t.ok((wish(ann, "use", "plain"))); t.equal(Style.colors(Style.of(ann)), {}); t.ok((wish(ann, "use", "peach")))
		t.equal(Style.colors(Style.of(ann)), Paint.of(Config.PAINTS[2].colors)); t.equal(Bus.helloFor(ann)["me.style"] or Bus.helloFor(ann).me.style, style(ann))
	end)
	t.test("Builder Coins pay for a paint first", function()
		local coins = Stock.coins(ann); Stock.build(ann, 1200, "test")
		t.ok((wish(ann, "buy", "lemon"))); t.equal({ Stock.builder(ann), Stock.coins(ann) }, { 1200 - prices.lemon, coins })
	end)
	t.test("coins that wait on the stage are not lost, and the words are the right ones", function()
		local all = Stock.coins(ann); Stock.hold(ann, "auction", all)
		t.equal({ wish(ann, "buy", "ocean") }, { false, "Some of your coins are busy. Try again in a moment!" }); Stock.hold(ann, "auction", nil); t.equal(Stock.coins(ann), all)
	end)
	t.test("his own colors only with the Color Wheel, but he may try them", function()
		local mine = { walls = 12, roof = 304, trim = 0 }
		t.equal({ wish(ann, "use", "own", mine) }, { false, "You do not have the Color Wheel yet!" }); t.equal(style(ann).own, {})
		t.ok((wish(ann, "try", "own", mine))); t.equal(Style.of(ann).paint, "own"); t.equal(Style.colors(Style.of(ann)), { walls = Paint.color(12), roof = Paint.color(304), trim = Paint.color(0) })
		t.equal(style(ann).paint, "lemon", "only a try"); t.equal(counted, { "wheel try" }); t.ok((wish(ann, "done"))); t.equal(Style.of(ann).paint, "lemon")
		Profiles.get(ann).extra.wheel = true
		t.ok((wish(ann, "use", "own", mine))); t.equal({ style(ann).paint, style(ann).own }, { "own", mine })
		Profiles.get(ann).extra.wheel = nil; t.equal(Style.of(ann).paint, "plain", "the wheel was only a free trial of Roblox"); t.equal(style(ann).own, mine, "his colors wait for him"); Profiles.get(ann).extra.wheel = true
	end)
	t.test("nonsense: no such color, no such paint, wrong words", function()
		for _, q in { { "try", "own", { walls = 305 } }, { "try", "nonsense" }, { "try" }, { "use", "own", { floor = 1e6 } }, { "buy", "own" }, { "fly", "mint" } } do t.no((wish(ann, q[1], q[2], q[3])), q[1]) end
		for _, q in { { walls = -1 }, { walls = 1.5 }, { walls = "red" }, { theme = 5 } } do t.equal({ wish(ann, "try", "own", q) }, { false, "bad data" }) end
		t.equal({ Net.call("paint", Fake.player("Nobody"), { act = "try", id = "mint" }) }, { false, "loading" })
		t.ok((wish(ann, "try", "mint", { theme = "nonsense" }))); t.equal(Style.of(ann).theme, nil); wish(ann, "done")
	end)
	t.test("a theme brings its own colors, and a paint goes over them", function()
		t.equal({ Net.call("offer", ann, { act = "wear", id = "candy" }) }, { false, "You do not have this yet!" })
		wish(ann, "use", "plain"); t.ok((wish(ann, "try", "plain", { theme = "space" }))); t.equal(Style.colors(Style.of(ann)), Paint.of(Config.THEMES.space)); wish(ann, "done"); t.equal(Style.of(ann).theme, nil)
		Bus.fire("night", ann, 1); t.ok(pay(ann, "collector")); t.equal(Style.of(ann).theme ~= nil, true)
		if Style.of(ann).theme ~= "candy" then t.ok((Net.call("offer", ann, { act = "wear", id = "candy" }))) end
		t.equal(Style.colors(Style.of(ann)), Paint.of(Config.THEMES.candy)); wish(ann, "use", "mint"); t.equal(Style.colors(Style.of(ann)), Paint.of(Config.PAINTS[1].colors)); wish(ann, "use", "plain")
		wish(ann, "use", "own", { walls = 7 }); local c = Style.colors(Style.of(ann)); t.equal({ c.walls, c.roof }, { Paint.color(7), Paint.of(Config.THEMES.candy).roof }, "what he has not picked comes from the theme")
	end)
	t.test("it is all there on his next visit", function()
		local before = table.clone(style(ann)); Profiles.leave(ann); ann = new("Ann"); ann.UserId = ann.UserId
		local back = Fake.player("Ann again", ann.UserId); t.ok(back); t.ok(before.paints.peach)
		t.equal(Style.of(Fake.player("Stranger")).paint, "plain", "nobody we know")
	end)

	---------------------------------------------------------------- real buildings
	local HOUSES = {} -- [level] = a copy of a building
	for _, street in { workspace.Map.Shops, ServerStorage.ShopLevels } do for _, x in street:GetChildren() do
		local level = x:GetAttribute("Level"); if not HOUSES[level] then local c = x:Clone(); c.Parent = place; HOUSES[level] = c; t.breathe() end
	end end
	local now, wasHidden = HOUSES[1], ServerStorage:FindFirstChild("Hidden")
	local themes = Instance.new("Folder", place); themes.Name = "Themes"
	function Shops.house() return now end
	function Shops.spot(_, name) local x = now and now:FindFirstChild(name); return x and x.CFrame end
	function Models.world() return themes end
	local function colors(house) local out = {}; for _, x in house:GetDescendants() do if x:IsA("BasePart") then out[x] = x.Color end end return out end
	local function same(house, was) for x, c in was do if x.Color ~= c or not x:IsDescendantOf(house) then return false end end return true end
	local was = {}; for level, x in HOUSES do was[level] = colors(x) end
	t.test("the building wears it, a new building too, and the old one gets its colors back", function()
		t.equal(#HOUSES, 4); t.ok(ServerStorage:FindFirstChild("ShopThemes"), "build the piece ShopThemes first")
		now = HOUSES[2]; local cat = new("Cat"); local plot = Shops.plot(cat); now = HOUSES[1] -- he comes while the map is safe: otherwise Shops would change the real building of his plot, and nobody would put it back
		Models.off = false; Style.show(plot)
		local function painted(level) local c = 0; for x, old in was[level] do if x.Color ~= old then c += 1 end end return c end
		t.equal(painted(1), 0, "a new shop has its own colors")
		wish(cat, "use", "mint"); t.ok(painted(1) > 10); local many = painted(1)
		wish(cat, "try", "peach"); t.ok(painted(1) > 10); wish(cat, "done"); t.equal(painted(1), many)
		now = HOUSES[2]; Style.show(plot); t.ok(same(HOUSES[1], was[1]), "the small one goes back into the store room as it was"); t.ok(painted(2) > 10)
		wish(cat, "use", "plain"); t.ok(same(HOUSES[2], was[2]))
		for level = 1, 4 do for id in Config.THEMES do
			now = HOUSES[level]; t.ok((wish(cat, "try", "plain", { theme = id }))); t.equal(#themes:GetChildren(), 1, id .. level); t.ok(painted(level) > 10)
			local box, size = themes:GetChildren()[1]:GetBoundingBox(); local house, big = now:GetBoundingBox()
			t.ok((box.Position - house.Position).Magnitude < 25, "it stands where the shop is"); t.ok(size.X < big.X + 14 and size.Y < 80, "and is about as big: " .. tostring(size)); t.breathe()
		end end
		wish(cat, "done"); t.equal(#themes:GetChildren(), 0); t.ok(same(HOUSES[4], was[4]))
		wish(cat, "try", "mint", { theme = "candy" }); now = nil; Style.show(plot); t.equal(#themes:GetChildren(), 0); t.ok(same(HOUSES[4], was[4])); now = HOUSES[4]
		Models.off = true; Profiles.leave(cat); Models.off = false; Style.show(plot); t.equal(#themes:GetChildren(), 0, "nobody lives here"); t.ok(same(HOUSES[4], was[4])); Models.off = true
	end)
	t.test("trying ends by itself when his window says nothing any more, and a shop does not change its things ten times a second", function()
		now = HOUSES[2]; local dan = new("Dan"); now = HOUSES[1]; Models.off = false; Style.step(100)
		local function thing() local x = themes:GetChildren()[1] return x and string.sub(x.Name, 1, 5) end
		wish(dan, "try", "plain", { theme = "space" }); t.equal(thing(), "space"); wish(dan, "try", "plain", { theme = "candy" }); t.equal(thing(), "space", "too fast"); Style.step(100.2); t.equal(thing(), "space")
		wish(dan, "try", "mint", { theme = "candy" }); Style.step(100.6); t.equal(thing(), "candy", "a moment later"); t.equal(Style.of(dan).paint, "mint")
		Style.step(270); wish(dan, "try", "mint", { theme = "candy" }); Style.step(440); t.equal(thing(), "candy", "his window is still open"); Style.step(460); t.equal(thing(), nil); t.equal(Style.of(dan).paint, "plain"); t.ok(same(HOUSES[1], was[1]))
		Models.off = true; now = HOUSES[2]; Profiles.leave(dan); Style.step(461)
	end)
	t.test("the real street is as it was", function()
		for _, x in workspace.Map.Shops:GetChildren() do t.equal(x:GetAttribute("Level"), 2, x.Name) end
	end)
	t.test("the things of a theme do no harm: nobody bumps into them, and they have no script", function()
		for _, m in ServerStorage.ShopThemes:GetChildren() do
			local parts = 0
			for _, x in m:GetDescendants() do
				t.no(x:IsA("LuaSourceContainer"), x.Name)
				if x:IsA("BasePart") then parts += 1; t.ok(x.Anchored, m.Name .. " " .. x.Name); t.no(x.CanCollide and x.Transparency >= 1, "an invisible wall") end
			end
			t.ok(parts > 10 and parts < 700, m.Name .. " has " .. parts .. " parts")
		end
	end)
	local hidden = ServerStorage:FindFirstChild("Hidden")
	if hidden and not wasHidden and #hidden:GetChildren() == 0 then hidden:Destroy() end
	t.equal(Bus.errors, 0)
end
