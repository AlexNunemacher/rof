--[[
	REAL OR FAKE - small things that the game code brings into the market: what people throw at the auction, and the two signs for a shop.
	All of them lie in ReplicatedStorage.GameAssets.Show (GameCode.assets), every device copies what it needs from there.

	ShowThings.all(parent)      tomato, egg, pie, splat_tomato, splat_egg, splat_pie (what is left of them), balloon (Client/Party paints the parts that are called Skin), OpenSign (lies on the edge of the cloth roof, marker OpenSpot),
	                            Thief (the pigeon that steals the coins of the auction. Its parts WingL, WingR, Bag and Body are models with the joint as pivot, Client/Thief moves them),
	                            GoldName1, GoldName2 (a golden frame round the name of a small and of a big shop, marker = the part OwnerName)
	The pivot of a thrown thing is its middle, of the OPEN sign the middle of its back, of a frame the middle of the name. The front is +Z.
]]
local Kit = require(script.Parent.Kit)
local C = Kit.C
local ShowThings = {}
local V, CF = Vector3.new, CFrame.new
local DECO = { solid = false, shadow = false }
local SOFT = { solid = false }
local function ry(d) return CFrame.Angles(0, math.rad(d), 0) end
local function rz(d) return CFrame.Angles(0, 0, math.rad(d)) end
local NEON = { pink = Color3.fromRGB(255, 60, 150), blue = Color3.fromRGB(30, 200, 255) }

local make = {}
function make.balloon(b) -- its middle is the pivot, the string hangs down
	b:ball(0, 0, 0, 2.4, C.red, "Smooth", { solid = false, shadow = false, name = "Skin" })
	b:box(0, -1.45, 0, 0.45, 0.3, 0.45, C.white, "Smooth", DECO)
	b:box(0, -4, 0, 0.1, 2.6, 0.1, C.white, "Smooth", DECO)
end
function make.egg(b) -- a big ball below, a smaller one above
	b:ball(0, -0.25, 0, 1.7, C.white, "Smooth", DECO)
	b:ball(0, 0.35, 0, 1.35, C.white, "Smooth", DECO)
end
function make.pie(b) -- a tin, cream, and a cherry on top
	b:cyl(0, -0.6, 0, 1.9, 0.35, C.stone, "Smooth", DECO)
	b:cyl(0, -0.3, 0, 2.3, 0.35, C.orange, "Smooth", DECO)
	b:cyl(0, 0.05, 0, 1.9, 0.35, C.white, "Smooth", DECO)
	b:cyl(0, 0.4, 0, 1.2, 0.3, C.white, "Smooth", DECO)
	b:ball(0, 0.95, 0, 0.6, C.red, "Smooth", DECO)
end
function make.tomato(b)
	b:ball(0, 0, 0, 2, C.red, "Smooth", DECO)
	for _, a in { 0, 90 } do b:part(CF(0, 0.95, 0) * ry(a), V(1.3, 0.2, 0.4), C.grassDark, "Smooth", DECO) end
	b:box(0, 1, 0, 0.25, 0.5, 0.25, C.grassDark, "Smooth", DECO)
end
local function puddle(b, color) -- lies flat
	b:cyl(0, 0, 0, 2.2, 0.2, color, "Smooth", DECO)
	for i, q in { { 1.2, 0.3, 1 }, { -1, 0.7, 1.2 }, { 0.2, -1.2, 0.9 }, { -0.8, -0.9, 0.8 }, { 1.8, -0.9, 0.5 }, { -2, -0.1, 0.5 } } do b:cyl(q[1], i % 2 * 0.03, q[2], q[3], 0.16, color, "Smooth", DECO) end
end
function make.splat_egg(b)
	puddle(b, C.white)
	b:cyl(0.1, 0.1, 0, 1, 0.3, C.yellow, "Smooth", DECO)
	for i, q in { { -1.1, 0.8 }, { 1.3, 0.2 }, { 0.2, -1.3 } } do b:part(CF(q[1], 0.3, q[2]) * CFrame.Angles(0.3, i * 2, 0.2), V(0.55, 0.12, 0.45), C.white, "Smooth", DECO) end
end
function make.splat_pie(b)
	puddle(b, C.white)
	for i, q in { { 0.6, 0.5 }, { -0.7, 0.2 }, { 0.1, -0.8 } } do b:part(CF(q[1], 0.25, q[2]) * ry(i * 50), V(0.9, 0.3, 0.45), C.orange, "Smooth", DECO) end
	b:ball(0.2, 0.35, 0.1, 0.5, C.red, "Smooth", DECO)
end
function make.splat_tomato(b)
	b:cyl(0, 0, 0, 2.2, 0.2, C.red, "Smooth", DECO)
	for i, q in { { 1.2, 0.3, 1 }, { -1, 0.7, 1.2 }, { 0.2, -1.2, 0.9 }, { -0.8, -0.9, 0.8 }, { 1.8, -0.9, 0.5 }, { -2, -0.1, 0.5 } } do b:cyl(q[1], i % 2 * 0.03, q[2], q[3], 0.16, i % 3 == 0 and C.fakeDark or C.red, "Smooth", DECO) end
	for _, q in { { 0.3, 0.3 }, { -0.4, 0.1 }, { 0.1, -0.5 } } do b:box(q[1], 0.12, q[2], 0.2, 0.14, 0.2, C.yellow, "Smooth", DECO) end
	b:part(CF(0.5, 0.3, -0.2) * ry(30), V(0.9, 0.15, 0.3), C.grassDark, "Smooth", DECO)
end
function make.Thief(b) -- as long as five studs: everybody has to see it from the bid stands
	local col, wing, dark = Color3.fromRGB(150, 160, 196), Color3.fromRGB(112, 120, 158), Color3.fromRGB(84, 90, 126)
	local body = b:sub("Body", CF())
	body:box(0, -1, 0, 2.2, 2, 3.4, col, "Smooth", DECO)
	body:box(0, -0.1, -2.1, 1.7, 0.56, 1.6, wing, "Smooth", DECO) -- tail in two steps
	body:box(0, -0.4, -2.9, 1.3, 0.5, 1.6, dark, "Smooth", DECO)
	body:box(0, 0.5, 1.5, 1.5, 1, 1.5, C.teal, "Smooth", DECO)
	body:box(0, 1.3, 1.6, 1.7, 1.5, 1.7, col, "Smooth", DECO)
	body:box(0, 1.65, 1.68, 1.9, 0.7, 1.74, C.ink, "Smooth", DECO) -- the mask of a thief
	for _, x in { -1, 1 } do
		body:box(x * 0.5, 1.75, 2.5, 0.5, 0.5, 0.2, C.white, "Smooth", DECO)
		body:box(x * 0.44, 1.82, 2.6, 0.24, 0.28, 0.16, C.ink, "Smooth", DECO)
		body:box(x * 0.5, -1.7, 0.1, 0.3, 0.8, 0.3, C.orange, "Smooth", DECO)
		body:box(x * 0.5, -1.9, 0.3, 0.6, 0.25, 0.8, C.orange, "Smooth", DECO)
	end
	body:box(0, 1.35, 2.7, 0.6, 0.5, 0.9, C.orange, "Smooth", DECO)
	body:box(0, 2.8, 1.5, 1.9, 0.4, 1.9, C.navy, "Smooth", DECO) -- a cap
	body:box(0, 3.15, 1.4, 1.4, 0.45, 1.4, C.navy, "Smooth", DECO)
	body:box(0, 2.75, 2.7, 1.5, 0.25, 0.9, C.navy, "Smooth", DECO)
	for _, s in { -1, 1 } do
		local w = b:sub(s < 0 and "WingL" or "WingR", CF(s * 1.1, 0.6, 0))
		w:box(s * 1.1, -0.2, 0, 2.2, 0.4, 2.6, wing, "Smooth", DECO)
		w:box(s * 2.7, -0.15, -0.3, 1.2, 0.34, 2, dark, "Smooth", DECO)
		w.model.WorldPivot = w.origin
	end
	local bag = b:sub("Bag", CF(0, -2, 0.3)) -- hangs from its feet
	bag:box(0, -0.7, 0, 0.8, 0.7, 0.8, C.goldDark, "Smooth", DECO)
	bag:ball(0, -2, 0, 3, C.gold, "Smooth", DECO)
	bag:box(0, -0.95, 0, 1.2, 0.3, 1.2, C.red, "Smooth", DECO)
	bag:letters("$", CF(0, -2, 1.5), 0.24, 0.2, C.white, "Smooth", { back = C.ink, edge = 0.16, shadow = false })
	for _, q in { body, bag } do q.model.WorldPivot = q.origin end
end
function make.OpenSign(b)
	b:box(0, -1.25, 0.25, 6, 2.5, 0.5, C.gold, "Smooth", SOFT)
	b:box(0, -1, 0.35, 5.5, 2, 0.5, C.ink, "Smooth", DECO)
	b:letters("OPEN", CF(0, 0.16, 0.6), 0.25, 0.15, NEON.pink, "Neon", { shadow = false })
	b:box(0, -0.8, 0.67, 5, 0.15, 0.15, NEON.blue, "Neon", DECO)
	for _, x in { -3, 3 } do for _, a in { 0, 45 } do b:part(CF(x, 1.2, 0.4 + a / 900) * rz(a), V(0.8, 0.8, 0.5), C.yellow, "Smooth", DECO) end end
end
local function gold(b, w) -- w = the width of the dark board behind the name
	local x = w / 2 + 0.2
	for _, s in { -1, 1 } do
		b:part(CF(0, s * 1.4, 0.05), V(w + 0.9, 0.5, 0.6), C.gold, "Smooth", DECO)
		b:part(CF(s * x, 0, 0.05), V(0.5, 2.4, 0.56), C.gold, "Smooth", DECO)
		for _, t in { -1, 1 } do for _, a in { 0, 45 } do b:part(CF(s * x, t * 1.4, 0.2 + a / 900) * rz(a), V(0.9, 0.9, 0.6), C.yellow, "Smooth", DECO) end end -- a star on every corner
	end
	local k = b:sub("Crown", CF(0, 1.55, 0.35))
	k:box(0, 0, 0, 2.6, 0.6, 0.6, C.yellow, "Smooth", DECO)
	for i = -1, 1 do
		k:box(i, 0.6, 0, 0.5, i == 0 and 0.9 or 0.6, 0.5, C.yellow, "Smooth", DECO)
		k:ball(i, i == 0 and 1.7 or 1.4, 0, 0.6, i == 0 and C.red or C.sky, "Smooth", DECO)
	end
end
function make.GoldName1(b) gold(b, 14) end -- ShopStall
function make.GoldName2(b) gold(b, 17) end -- Shop

function ShowThings.all(parent)
	local folder = Instance.new("Folder")
	folder.Name = "Show"
	for name, fn in make do
		local b = Kit.new(name, folder, CF())
		fn(b)
		b.model.WorldPivot = CF()
	end
	folder.Parent = parent
	return folder
end
return ShowThings
