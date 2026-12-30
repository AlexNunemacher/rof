--[[
	REAL OR FAKE - the shop themes: things that turn a shop into a candy store or a space station. Only looks. The colors that belong to them stand in Config.THEMES.

	ShopThemes.all() -> text                     ServerStorage.ShopThemes: candy1 .. candy4, space1 .. space4, one for each of the four buildings (stall, corner shop, boutique, gallery)
	ShopThemes.build(parent, theme, level)       one of them, in the space of a shop: middle of the plot, on the ground, front +Z

	The pivot of each is the marker InspectSpot of its building, so Server/Style can put it on every plot. Everything sits on places that all eight shops of a level have in common
	(they differ in their roof line, and in what stands in front of them): the posts, the edge under the roof, the cloth roof, the roof corners.
	Nothing is solid, nothing stands on the way of a customer, and the places of the OPEN sign stay free.
	What moves has the tag ThemeMove and the attribute Move: "roll" (turns like a wheel), "turn" (round itself), "float" (up and down). Client/Themes moves it on every device.
]]
local CollectionService = game:GetService("CollectionService")
local Kit = require(script.Parent.Kit)
local C, shade = Kit.C, Kit.shade
local ShopThemes = {}
local V, CF, rad = Vector3.new, CFrame.new, math.rad
local c = Color3.fromRGB
local DECO = { solid = false, shadow = false }
local SOFT = { solid = false }
local LAMP = { solid = false, shadow = false }
local function rx(d) return CFrame.Angles(rad(d), 0, 0) end
local function ry(d) return CFrame.Angles(0, rad(d), 0) end
local function rz(d) return CFrame.Angles(0, 0, rad(d)) end

--[[ the four buildings
	posts  { x, z, from, to, how thick, a ring at this height }     both sides
	edge   { y, z, x }               the front edge under the roof: here the icing runs down. calm = so far from the middle the name hangs below it, there it runs only a little
	brim   { y, z, x, free from, free to }      on the front of the cloth roof. The free place belongs to the OPEN sign
	tall   { x, y, z, how high the middle is over y, how big }      on both sides of the roof: here stands the biggest thing
	ship   { x, y, z }               the air beside the shop
	up     { how big, how high }     the big letters stand in front of this roof: so the rocket is taking off, and one sees it above them ]]
local HOUSES = {
	{ posts = { { 9.5, 6, 2, 11, 1.75, 6.75 } }, edge = { 16.5, 6.5, 10.5, calm = 7.6 }, brim = { 11.75, 10.7, 9.4, -11.5, -3.8 }, tall = { 8, 13, -2, 8, 5.6 }, ship = { -13.4, 17.5, 8 }, up = { 0.85, 6.5 } },
	{ posts = { { 12.5, 8.5, 2, 14, 3.1, 8.25 } }, edge = { 19, 10.5, 14.5, calm = 13.4 }, brim = { 13.15, 14, 12.6, -11.6, -3.6 }, tall = { 11.4, 17, -5, 13.4, 7.6 }, ship = { -16, 22.5, 9 }, up = { 1.2, 10 } },
	{ posts = { { 12.75, 9, 2.5, 12.5, 2.2, 7.5 } }, edge = { 19, 10.5, 14.5, calm = 13.4 }, brim = { 13.55, 13.15, 11.6, -12.6, -4.6 }, tall = { 13.7, 19, 9.9, 8, 5 }, ship = { -17.5, 24, 6 } },
	{ posts = { { 10.5, 9, 3.6, 14.8, 3.16, 9.2 }, { 14.3, 9, 3.6, 14.8, 3.16, 9.2 } }, edge = { 25, 11.4, 15.8, calm = 11.6 }, tall = { 13.2, 26, 0, 9, 7 }, ship = { -19, 31, 6 }, banner = true },
}
local function moves(b, how, speed)
	b.model:SetAttribute("Move", how)
	b.model:SetAttribute("Speed", speed)
	CollectionService:AddTag(b.model, "ThemeMove")
end
local function both(fn) for _, s in { -1, 1 } do fn(s) end end

---------------------------------------------------------------- candy
local PINK, CREAM, MINT = c(255, 92, 160), c(255, 250, 244), c(108, 220, 194)
local DROPS = { c(255, 92, 160), c(96, 216, 200), c(255, 206, 70), c(168, 116, 246), c(255, 144, 72) }
local function lollipop(p, cf, high, d, color) -- cf = its foot. high = from there to the middle of the candy
	local b = p:sub("Lollipop", cf)
	b:cyl(0, 0, 0, d * 0.13, high, CREAM, "Smooth", SOFT)
	for y = 0.7, high - d / 2 - 0.6, 1.5 do b:cylCF(CF(0, y, 0) * rz(90 + 24), d * 0.145, 0.42, color, "Smooth", DECO) end
	local w = b:sub("Candy", CF(0, high, 0))
	w:cylZ(0, 0, 0, d, d * 0.15, CREAM, "Smooth", SOFT)
	w:cylZ(0, 0, 0, d * 0.9, d * 0.19, color, "Plain", SOFT)
	local n = 20 -- the swirl, seen from both sides
	for i = 1, n do
		local k = i / n
		local r, a = d * (0.03 + 0.375 * k), k * 760
		w:part(rz(a) * CF(r, 0, 0) * rz(12), V(d * 0.085, 0.3 + d * 0.105 * k * 1.5, d * 0.225), CREAM, "Smooth", { solid = false, shadow = false, keep = true })
	end
	moves(w, "roll", 16)
	-- a bow round the neck
	local y = high - d / 2 - 0.25
	b:ball(0, y, d * 0.1, d * 0.17, MINT, "Smooth", DECO)
	both(function(s) b:part(CF(s * d * 0.17, y, d * 0.1) * rz(s * 18), V(d * 0.24, d * 0.2, d * 0.1), MINT, "Smooth", { solid = false, shadow = false, keep = true }) end)
	return b
end
local function cane(b, x, z, y0, y1, d, ring) -- a post turns into a candy cane
	b:cyl(x, y0, z, d, y1 - y0, CREAM, "Smooth", DECO)
	for y = y0 + 0.9, y1 - 0.7, math.max(d * 0.62, 1.5) do
		if math.abs(y - ring) > 0.8 then b:cylCF(CF(x, y, z) * rz(90 + 20), d * 1.07, d * 0.24, PINK, "Smooth", DECO) end
	end
	b:cyl(x, ring - 0.25, z, d * 1.28, 0.5, C.gold, "Smooth", DECO)
end
local RUN = { 0.7, 1.5, 1, 1.9, 0.6, 1.3, 1.7, 0.9 } -- so far the icing runs down, one stream after the other
local function icing(b, y, z, x, calm)
	b:box(0, y - 0.62, z - 0.35, 2 * x + 0.7, 0.8, 1.5, CREAM, "Smooth", DECO)
	local w = 1.32
	local n = math.floor(2 * x / w)
	for i = 1, n do
		local at = (i - (n + 1) / 2) * 2 * x / n
		local long = RUN[i % #RUN + 1] * (math.abs(at) < calm and 0.28 or 1)
		b:box(at, y - 0.6 - long, z + 0.02, w * 0.84, long + 0.2, 0.52, CREAM, "Smooth", { solid = false, shadow = false, keep = true })
		b:cylZ(at, y - 0.6 - long, z + 0.02, w * 0.84, 0.52, CREAM, "Smooth", DECO)
	end
	for i = 1, math.floor(x * 1.1) do -- sprinkles
		local at = -x + (i - 0.5) * 2 * x / math.floor(x * 1.1)
		b:part(CF(at, y - 0.2 + i % 2 * 0.12, z + 0.43) * rz(i * 47), V(0.55, 0.2, 0.12), DROPS[i % #DROPS + 1], "Smooth", { solid = false, shadow = false, keep = true })
	end
end
local function gumdrops(b, y, z, x, from, to)
	local n = math.floor(2 * x / 2.1)
	for i = 0, n do
		local at = -x + i * 2 * x / n
		if at < from or at > to then b:ball(at, y + 0.35, z, 1.35, DROPS[i % #DROPS + 1], "Smooth", DECO) end
	end
end
local function sweet(p, cf, d, color) -- a candy in its paper
	local b = p:sub("Sweet", cf)
	b:ball(0, 0, 0, d, color, "Plain", SOFT)
	b:cylCF(rz(24), d * 1.05, d * 0.24, CREAM, "Smooth", DECO)
	both(function(s)
		for i, q in { { 0.62, 0.42 }, { 0.8, 0.72 }, { 0.98, 0.98 } } do b:cylCF(CF(s * d * q[1], 0, 0), d * q[2], d * 0.19, i % 2 == 0 and CREAM or color, "Smooth", DECO) end
	end)
end
local function candy(b, h, level)
	for _, q in h.posts do both(function(s) cane(b, s * q[1], q[2], q[3], q[4], q[5], q[6]) end) end
	icing(b, h.edge[1], h.edge[2], h.edge[3], h.edge.calm)
	if h.brim then gumdrops(b, table.unpack(h.brim)) end
	local t = h.tall
	both(function(s) lollipop(b, CF(s * t[1], t[2], t[3]) * rz(-s * 5), t[4], t[5], s < 0 and PINK or c(60, 190, 230)) end)
	if level == 1 then both(function(s) sweet(b, CF(s * 9.4, 17.2, 5) * rz(s * 14), 1.7, DROPS[s + 3]) end)
	elseif level == 2 then both(function(s) sweet(b, CF(s * 13.4, 20.1, 9.6) * rz(s * 14), 2, DROPS[s + 3]) end)
	elseif level == 3 then both(function(s) sweet(b, CF(s * 4.25, 20.3, 10.6) * rz(s * 10), 1.6, DROPS[s + 3]) end)
	else both(function(s) sweet(b, CF(s * 8.2, 26.2, 11.6) * rz(s * 12), 2, DROPS[s + 3]) end) end
end

---------------------------------------------------------------- space
local HULL, NIGHT, CYAN, GLOW = c(244, 246, 252), c(44, 40, 92), c(70, 214, 255), c(255, 226, 110)
local function rocket(p, cf, k, up) -- cf = its foot, k = size. 1 = 11 high. up = so high it has taken off already
	local b = p:sub("Rocket", cf)
	local function y(n) return n * k end
	b:cyl(0, 0, 0, y(3.4), y(0.5), NIGHT, "Smooth", DECO) -- its stand
	if up then
		b = b:sub("Body", CF(0, up, 0))
		for i, q in { { 1.9, 0.62, c(255, 120, 50) }, { 1.35, 0.8, c(255, 176, 60) }, { 0.8, 1, GLOW } } do -- the flames, the inner ones are brighter and longer
			for n = 0, 3 do b:cyl(0, y(1.4) - (n + 1) * up * 0.2 * q[2], 0, y(q[1]) * (1 - n * 0.2) + i * 0.02, up * 0.2 * q[2], q[3], "Neon", { solid = false, shadow = false, t = i == 1 and 0.35 or 0 }) end
		end
		moves(b, "float", 1.3)
	else
		both(function(s) b:box(s * y(1.35), y(0.4), 0, y(0.3), y(1.4), y(0.3), C.gold, "Smooth", DECO) end)
		b:cyl(0, y(0.55), 0, y(0.7), y(0.5), GLOW, "Neon", LAMP)
		b:cyl(0, y(0.95), 0, y(1.15), y(0.5), c(255, 146, 60), "Neon", LAMP)
	end
	b:cyl(0, y(1.4), 0, y(1.9), y(0.6), NIGHT, "Smooth", DECO)
	b:cyl(0, y(2), 0, y(2.9), y(1), HULL, "Plain", SOFT)
	b:cyl(0, y(3), 0, y(3.3), y(3.6), HULL, "Plain", SOFT)
	b:cyl(0, y(3.35), 0, y(3.42), y(0.45), C.red, "Smooth", DECO)
	b:cyl(0, y(6.2), 0, y(3.42), y(0.45), C.red, "Smooth", DECO)
	for i, q in { { 3, 0.8 }, { 2.5, 0.8 }, { 1.85, 0.75 }, { 1.1, 0.7 } } do b:cyl(0, y(5.8 + i * 0.78), 0, y(q[1]), y(q[2]), C.red, i < 3 and "Plain" or "Smooth", SOFT) end
	b:ball(0, y(9.75), 0, y(0.75), C.gold, "Smooth", DECO)
	b:cylZ(0, y(4.95), y(1.45), y(1.75), y(0.6), C.gold, "Smooth", DECO)
	b:cylZ(0, y(4.95), y(1.5), y(1.25), y(0.62), CYAN, "Neon", LAMP)
	for i = 0, 3 do
		local f = b:sub("Fin", ry(45 + i * 90))
		f:wedgeCF(CF(0, y(2.9), y(2.15)) * ry(180), V(y(0.45), y(2.4), y(1.7)), C.red, "Smooth", DECO)
		f:box(0, y(0.9), y(2.7), y(0.45), y(0.9), y(0.6), C.red, "Smooth", DECO)
	end
	return b
end
local function planet(p, cf, high, d) -- on a thin stand, with a ring round it
	local b = p:sub("Planet", cf)
	b:cyl(0, 0, 0, d * 0.42, 0.4, NIGHT, "Smooth", DECO)
	b:cyl(0, 0.3, 0, d * 0.09, high - d / 2, HULL, "Smooth", DECO)
	local g = b:sub("Globe", CF(0, high, 0) * rz(-20) * rx(10))
	g:ball(0, 0, 0, d * 0.78, c(255, 142, 74), "Plain", SOFT)
	for _, q in { { 0.17, 0.72, c(255, 196, 110) }, { -0.14, 0.74, c(226, 92, 92) } } do g:cylCF(CF(0, q[1] * d, 0) * rz(90), q[2] * d, d * 0.09, q[3], "Smooth", DECO) end
	for i, q in { { 1.32, C.gold }, { 1.08, NIGHT } } do g:cylCF(rz(90), q[1] * d, d * (0.035 + i * 0.012), q[2], "Smooth", DECO) end
	g:cylCF(rz(90), d * 0.98, d * 0.075, c(255, 232, 160), "Smooth", DECO)
	g:ball(d * 0.62, 0, d * 0.12, d * 0.13, HULL, "Smooth", DECO) -- a small moon, so one sees it turn
	moves(g, "turn", 14)
end
local function ufo(p, cf, k)
	local b = p:sub("Ufo", cf)
	b:ball(0, 0.55 * k, 0, 2.5 * k, CYAN, "Glass", { solid = false, shadow = false, t = 0.35 })
	b:ball(0, 0.75 * k, 0, 1.15 * k, c(120, 226, 110), "Smooth", DECO) -- somebody sits in it
	both(function(s) b:ball(s * 0.22 * k, 0.9 * k, 0.5 * k, 0.3 * k, C.ink, "Smooth", DECO) end)
	b:cyl(0, 0.1 * k, 0, 3.4 * k, 0.5 * k, HULL, "Smooth", DECO)
	b:cyl(0, -0.35 * k, 0, 5 * k, 0.5 * k, c(150, 120, 246), "Plain", SOFT)
	b:cyl(0, -0.75 * k, 0, 3.2 * k, 0.45 * k, NIGHT, "Smooth", DECO)
	b:cyl(0, -0.95 * k, 0, 1.6 * k, 0.3 * k, GLOW, "Neon", LAMP)
	for i = 0, 7 do local a = ry(i * 45) * CF(0, -0.1 * k, 2.42 * k); b:ball(a.X, a.Y, a.Z, 0.5 * k, i % 2 == 0 and GLOW or C.pink, "Neon", LAMP) end
	moves(b, "float", 1)
end
local function star(b, cf, d, color) -- four points
	for i, q in { { 1, 0.2 }, { 0.2, 1 }, { 0.42, 0.42 } } do b:part(cf * rz(i == 3 and 45 or 0), V(q[1] * d, q[2] * d, 0.24 + i * 0.03), color, "Neon", { solid = false, shadow = false, keep = true }) end
end
local function space(b, h, level)
	for _, q in h.posts do both(function(s) -- rings of light round the posts
		for _, y in { q[3] + 0.6, (q[3] + q[6]) / 2, q[6], (q[4] + q[6]) / 2, q[4] - 0.6 } do
			if not (h.banner and math.abs(y - 9.2) < 0.1) then
				b:cyl(s * q[1], y - 0.35, q[2], q[5] * 1.12, 0.7, NIGHT, "Smooth", DECO)
				b:cyl(s * q[1], y - 0.13, q[2], q[5] * 1.18, 0.26, CYAN, "Neon", LAMP)
			end
		end
	end) end
	local y, z, x = table.unpack(h.edge)
	b:box(0, y - 0.75, z - 0.3, 2 * x + 0.7, 1, 1.4, NIGHT, "Smooth", DECO) -- a dark band with small lights
	for i = 1, math.floor(x) do b:ball(-x + (i - 0.5) * 2 * x / math.floor(x), y - 0.25, z + 0.42, i % 3 == 0 and 0.62 or 0.4, i % 3 == 0 and GLOW or CYAN, "Neon", LAMP) end
	if h.brim then
		local n = 6
		for i = 0, n do
			local at = -h.brim[3] + i * 2 * h.brim[3] / n
			if at < h.brim[4] or at > h.brim[5] then star(b, CF(at, h.brim[1] + 0.95 + i % 2 * 0.25, h.brim[2] + 0.1) * rz(i * 9 - 20), i % 2 == 0 and 2 or 1.4, i % 2 == 0 and GLOW or c(255, 250, 230)) end
		end
	end
	local t = h.tall
	rocket(b, CF(t[1], t[2], t[3]) * rz(-3), h.up and h.up[1] or (t[4] + t[5] / 2) / 10.2, h.up and h.up[2])
	planet(b, CF(-t[1], t[2], t[3]), t[4], t[5])
	ufo(b, CF(table.unpack(h.ship)), level == 1 and 0.85 or level == 4 and 1.3 or 1.05)
	if level == 4 then both(function(s) star(b, CF(s * 8.4, 27, 11.6) * rz(s * 10), 2.4, GLOW) end) end
end

function ShopThemes.build(parent, name, level)
	local b = Kit.new(name .. level, parent, CFrame.new());
	(name == "candy" and candy or space)(b, HOUSES[level], level)
	b.model.WorldPivot = CF(4, 4.7, 4.2) * ry(180) -- as the marker InspectSpot stands (ShopParts, ShopStall)
	b.model.ModelStreamingMode = Enum.ModelStreamingMode.Atomic
	return b
end
function ShopThemes.all()
	local store = game:GetService("ServerStorage")
	local f = Instance.new("Folder")
	f.Name = "ShopThemes"
	local out = {}
	for _, name in { "candy", "space" } do
		for level = 1, #HOUSES do
			local before = Kit.made
			ShopThemes.build(f, name, level)
			table.insert(out, name .. level .. " " .. Kit.made - before)
		end
	end
	local old = store:FindFirstChild("ShopThemes")
	if old then old:Destroy() end
	f.Parent = store
	return "shop themes: " .. table.concat(out, ", ")
end

return ShopThemes
