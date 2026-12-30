-- Colors for a whole shop: the numbers of the Color Wheel, the shades of the map builder, and on the real buildings: every part is found, gets its new shade, and gets its old color back.
-- The buildings of the map are painted here for one moment without a pause, and everything is put back
local ServerStorage, Game = game:GetService("ServerStorage"), game:GetService("ReplicatedStorage").Game
return function(t)
	local Config, Paint = require(Game.Config), require(Game.Paint)
	local function far(a, b) return math.max(math.abs(a.R - b.R), math.abs(a.G - b.G), math.abs(a.B - b.B)) * 255 end

	t.test("the Color Wheel: 61 studs in five rows, every number is one color and one place", function()
		t.equal({ #Paint.spots, Paint.ROWS, Paint.COLORS }, { 61, 5, 305 })
		local seen = {}
		for n = 0, Paint.COLORS - 1 do
			local spot, row = Paint.where(n)
			t.equal(Paint.number(spot, row), n)
			local key = Paint.color(n):ToHex(); t.no(seen[key], key .. " is there twice"); seen[key] = true
		end
		t.ok(far(Paint.color(0), Color3.new(1, 1, 1)) < 1, "white in the middle"); t.ok(select(3, Paint.color(Paint.COLORS - 1):ToHSV()) > 0.25, "never black: black walls would look broken")
		for i, a in Paint.spots do
			local near, close = math.huge, 0
			for k, b in Paint.spots do if k ~= i then local d = math.sqrt((a[1] - b[1]) ^ 2 + (a[2] - b[2]) ^ 2); near = math.min(near, d); if d < 1.01 then close += 1 end end end
			t.near(near, 1, 0.001); t.ok(close >= 3 and close <= 6, "like honeycomb")
		end
		t.ok(Paint.COLORS - 1 < 2 ^ 31)
	end)
	t.test("what somebody saves is a color for ever: these numbers must never move", function()
		for n, hex in { [0] = "ffffff", [60] = "ff3b00", [61] = "dbdbdb" } do t.equal(Paint.color(n):ToHex(), hex, n) end
	end)
	t.test("a shade and the way back", function()
		for _, main in { Color3.fromRGB(226, 58, 54), Color3.fromRGB(255, 206, 84), Color3.fromRGB(44, 120, 220), Color3.fromRGB(120, 72, 40) } do
			for _, k in { 0.45, 0.62, 0.78, 0.9, 1, 1.12, 1.3, 1.6 } do
				local c = Paint.shade(main, k); c = Color3.fromRGB(math.round(c.R * 255), math.round(c.G * 255), math.round(c.B * 255)) -- the map stores whole numbers
				local back = Paint.level(c, main); t.ok(back, k); t.near(back, k, 0.03)
			end
			for _, other in { Color3.fromRGB(255, 255, 255), Color3.fromRGB(0, 0, 0), Color3.fromRGB(128, 128, 128), Color3.fromRGB(60, 200, 90) } do t.equal(Paint.level(other, main), nil) end
		end
	end)
	t.test("every paint and every theme has a color for each part", function()
		for _, q in Config.PAINTS do t.equal(#q.colors, #Config.PAINT, q.id); for _, c in q.colors do for _, x in c do t.ok(x >= 0 and x <= 255) end end end
		for id, colors in Config.THEMES do t.equal(#colors, #Config.PAINT, id) end
		local five = Paint.of(Config.PAINTS[1].colors); for _, a in Config.PAINT do t.ok(five[a.id], a.id) end
		t.equal(Config.PAINTS[1].price, 0, "the first one is a gift")
	end)

	local MAIN = Color3.fromRGB(226, 58, 54)
	local function part(parent, color, tag, clear) local p = Instance.new("Part"); p.Anchored, p.Color, p.Transparency, p.Parent = true, color, clear or 0, parent; if tag then p:AddTag(tag) end return p end
	local function model(parent, name) local m = Instance.new("Model"); m.Name, m.Parent = name, parent return m end
	t.test("a small building: each part goes to its area, goods and wood and glass stay", function()
		local house = model(workspace.GameTest, "House")
		local wall, brick = part(house, Color3.new(1, 0, 1), "Theme_Wall"), part(house, Paint.shade(Paint.shade(MAIN, 1.12), 0.8))
		local cloth, door = part(model(house, "Awning"), Paint.shade(MAIN, 0.8)), part(house, MAIN)
		local sign = model(house, "BigSign"); local word, plate = part(sign, Color3.fromRGB(255, 250, 240)), part(sign, Color3.fromRGB(20, 20, 26))
		local floor = part(house, Color3.fromRGB(230, 210, 180), "Theme_Floor")
		local still = { plate, part(model(house, "Samples"), MAIN), part(house, Color3.fromRGB(150, 100, 60)), part(house, MAIN, nil, 1) }
		local olds = {}; for _, x in still do olds[x] = x.Color end
		local all = {}; for _, x in { wall, brick, cloth, door, word, floor } do all[x] = x.Color end
		local list = Paint.scan(house, MAIN); t.equal(#list, 6)
		local new = { walls = Color3.fromRGB(100, 200, 100), roof = Color3.fromRGB(10, 60, 250), trim = Color3.fromRGB(250, 200, 10), letters = Color3.fromRGB(1, 2, 3), floor = Color3.fromRGB(9, 9, 90) }
		Paint.put(list, new)
		t.ok(far(wall.Color, new.walls) < 1 and far(door.Color, new.trim) < 1 and far(word.Color, new.letters) < 1 and far(floor.Color, new.floor) < 1, "exactly the color he has picked")
		t.ok(far(cloth.Color, Paint.shade(new.roof, 0.8)) < 3, "the darker stripe is still darker"); t.ok(far(brick.Color, Paint.shade(new.walls, 0.8)) < 6)
		for x, c in olds do t.equal(x.Color, c) end
		Paint.put(list, { roof = new.roof }); t.ok(far(wall.Color, Color3.new(1, 0, 1)) < 1, "what he has not picked gets its old color back")
		Paint.put(list, {}); for x, c in all do t.ok(far(x.Color, c) < 1) end
	end)
	t.test("every building of the map: all five areas are there, and afterwards it is as it was", function()
		local C, slow, few = require(ServerStorage.MapBuilder.Kit).C, 0, {}
		local new = Paint.of(Config.PAINTS[4].colors)
		for _, street in { workspace.Map.Shops, ServerStorage.ShopLevels } do for _, house in street:GetChildren() do
			t.breathe()
			local before = {}
			for _, x in house:GetDescendants() do if x:IsA("BasePart") then before[x] = x.Color end end
			local from = os.clock()
			local list, n = Paint.scan(house, C[house:GetAttribute("Color")]), {}
			slow = math.max(slow, os.clock() - from)
			for _, q in list do n[q.area] = (n[q.area] or 0) + 1 end
			Paint.put(list, new)
			local left = 0
			for x, c in before do if x.Transparency < 1 and x:HasTag("Theme_Wall") and x.Color == c then left += 1 end end
			Paint.put(list, {})
			local name = house.Name .. " level " .. tostring(house:GetAttribute("Level"))
			for x, c in before do if x.Color ~= c then table.insert(few, name .. ": " .. x.Name .. " has not got its color back"); break end end
			for _, a in Config.PAINT do if (n[a.id] or 0) < 1 then table.insert(few, name .. " has no " .. a.id) end end
			if left > 0 then table.insert(few, name .. ": " .. left .. " walls kept their color") end
		end end
		t.equal(few, {}); t.log(string.format("the slowest building: %.1f ms", slow * 1000)); t.ok(slow < 0.06, slow)
	end)
end
