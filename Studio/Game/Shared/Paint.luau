--[[
	REAL OR FAKE - colors for a whole shop. Only calculation and coloring, who may have which color is decided in Server/Style.

	Every shop on the map has one main color, and the map builder has made all its other shades out of it (Kit.shade). So this file can find every part that wears the shop's color,
	in every shade, and give it the same shade of another one. What was white, wood or glass stays as it is.

	THE AREAS (Config.PAINT)     walls, roof (the cloth roofs, the dome), trim (all the rest: counter, door, carpets, plant boxes), letters (the big word on the roof), floor

	Paint.scan(house, main) -> list      all parts of this building that can be painted. main = its color (Kit.C[house:GetAttribute("Color")]). Do it before the first paint
	Paint.put(list, colors)              colors = { walls = Color3, ... }. What is missing gets its old color back. {} = the shop's own colors
	Paint.of(five) -> colors             out of a list like in Config.PAINTS
	Paint.shade(color, k)                darker (k below 1) or lighter, the same as Kit.shade          Paint.level(color, main) -> k or nil      the way back

	THE COLOR WHEEL     61 round studs in rings, from white in the middle to full colors at the edge, and 5 steps from bright to dark: 305 colors.
	A color travels and is saved as one number from 0 to Paint.COLORS - 1. Nobody spins this wheel, he picks a color.
	Paint.spots                          { x, y } of the 61 studs, the distance between two neighbours is 1
	Paint.number(spot, row) -> n         Paint.color(n) -> Color3         Paint.where(n) -> spot, row
]]
local Config = require(script.Parent.Config)
local Paint = {}
local NEAR = 1.7 / 255 -- so far a color may be away from the one we have calculated: the map stores whole numbers
local WALL = 1.12 -- the map builder makes the walls this much lighter than the main color. They shall get exactly the color that somebody has picked
local DARK, LIGHT = 0.3, 1.9 -- darker or lighter than this it is black or white, and that belongs to nobody
local RICH = { 0, 0.3, 0.56, 0.8, 1 } -- from the middle to the edge
local BRIGHT = { 1, 0.86, 0.68, 0.48, 0.3 } -- the five rows

---------------------------------------------------------------- shades
function Paint.shade(color, k)
	local h, s, v = color:ToHSV()
	if k <= 1 then return Color3.fromHSV(h, math.clamp(s * (1 + (1 - k) * 0.35), 0, 1), v * k) end
	return color:Lerp(Color3.new(1, 1, 1), math.clamp(k - 1, 0, 1))
end
local shade = Paint.shade
local function same(a, b) return math.abs(a.R - b.R) <= NEAR and math.abs(a.G - b.G) <= NEAR and math.abs(a.B - b.B) <= NEAR end
function Paint.level(color, main) -- how dark or light is it? nil = it was not made out of this main color
	if same(color, main) then return 1 end
	local _, _, v = color:ToHSV()
	local _, _, full = main:ToHSV()
	local k = v / full
	if k < 1 and k >= DARK and same(color, shade(main, k)) then return k end
	local most, at = 0, nil -- lighter: the channel that has the longest way to white tells it best
	for _, c in { "R", "G", "B" } do if 1 - main[c] > most then most, at = 1 - main[c], c end end
	if not at then return nil end
	k = 1 + (color[at] - main[at]) / most
	return k > 1 and k <= LIGHT and same(color, shade(main, k)) and k or nil
end

---------------------------------------------------------------- a building
local function inside(part, name, house) -- does it lie in a model with this name?
	local x = part.Parent
	while x and x ~= house do
		if x.Name == name then return true end
		x = x.Parent
	end
	return false
end
local function skip(x) return x.Name == "Samples" or x:HasTag("Item") end -- goods and the giant thing on the roof keep their colors
function Paint.scan(house, main)
	local out, walls = {}, shade(main, WALL)
	local function look(x)
		for _, part in x:GetChildren() do
			if skip(part) then continue end
			if part:IsA("BasePart") and part.Transparency < 1 then
				local c, area, k = part.Color, nil, nil
				if part:HasTag("Theme_Floor") then area = "floor"
				elseif inside(part, "BigSign", house) then
					local _, _, v = c:ToHSV()
					if v > 0.5 then area = "letters" end -- the plate behind them is black
				else
					k = Paint.level(c, main)
					if part:HasTag("Theme_Wall") or k and math.abs(k - WALL) < 0.02 then area, k = "walls", 1
					elseif k then area = (part:HasTag("Theme_Awning") or inside(part, "Awning", house)) and "roof" or "trim"
					else
						k = Paint.level(c, walls) -- a stack of wall bricks
						if k then area = "walls" end
					end
				end
				if area then table.insert(out, { part = part, area = area, k = k or 1, old = c }) end
			end
			look(part)
		end
	end
	look(house)
	return out
end
function Paint.put(list, colors)
	for _, q in list do
		local c = colors[q.area]
		local new = not c and q.old or q.k == 1 and c or shade(c, q.k)
		if q.part.Color ~= new then q.part.Color = new end
	end
end
function Paint.of(five)
	local out = {}
	for i, q in Config.PAINT do out[q.id] = Color3.fromRGB(table.unpack(five[i])) end
	return out
end

---------------------------------------------------------------- the wheel
local spots = {} -- like honeycomb: every ring has six more than the one before
Paint.spots = spots
for ring = 0, #RICH - 1 do
	for i = 0, math.max(6 * ring, 1) - 1 do
		local side, step = i // math.max(ring, 1), i % math.max(ring, 1)
		local a, b = math.rad(60 * side), math.rad(60 * side + 120)
		table.insert(spots, { math.cos(a) * ring + math.cos(b) * step, math.sin(a) * ring + math.sin(b) * step, ring = ring })
	end
end
Paint.ROWS = #BRIGHT
Paint.COLORS = #spots * #BRIGHT
function Paint.number(spot, row) return (row - 1) * #spots + spot - 1 end
function Paint.where(n) return n % #spots + 1, n // #spots + 1 end
function Paint.color(n)
	local i, row = Paint.where(n)
	local p = spots[i]
	return Color3.fromHSV((math.atan2(-p[2], p[1]) / (2 * math.pi)) % 1, RICH[p.ring + 1], BRIGHT[row])
end

return Paint
