--!native
--[[
	REAL OR FAKE - collectibles that were modeled in Blender. The models are made in Studio/Blender (HOW TO MODEL.md there), its run.sh writes one file per family:
	Blender<Family>.luau with the parts of every item (color, material, moving pieces, words, mistakes). This file turns that into a normal item of our kit, so it gets
	its studs, its light copy, its far copy, its fakes and its upload like every other item.

	The points of the shapes are big and only needed while building. They stay outside the game:
		Studio/Blender/shapes/<id>.txt          read from the small file server (the local place)
		ServerStorage.BlenderShapes.<id>        StringValues 1, 2 ... with the same text (the private place, before an upload). Take the folder out again before saving
	The running game never asks for them: it reads recipes and uploaded shapes (Bake.luau, Shapes.luau).

	A line of <id>.txt: name, space, base64 of { points u32, triangles u32, corner 3 x f32, size 3 x f32, has colors u8, 3 empty, points 3 x u16 each, triangles 3 x u16 each, number of the color u8 each }
]]
local Http, ServerStorage = game:GetService("HttpService"), game:GetService("ServerStorage")
local Encoding = game:GetService("EncodingService")
local Shapes = require(script.Parent.Shapes)
local V, CF = Vector3.new, CFrame.new
local KINDS = { "count", "color", "label", "seams" }
local WHITE = Color3.new(1, 1, 1)

local lastId, lastText = nil, nil -- only the item that is being built, all of them together would be 10 MB
local function text(id: string): any
	if lastId ~= id then
		local store = ServerStorage:FindFirstChild("BlenderShapes")
		store = store and store:FindFirstChild(id)
		local all
		if store then
			local t = {}
			for i = 1, #store:GetChildren() do t[i] = store[tostring(i)].Value end
			all = table.concat(t)
		else all = Http:GetAsync("http://localhost:8766/Studio/Blender/shapes/" .. id .. ".txt", true) end
		local list = {}
		for name, code in string.gmatch(all, "(%S+) (%S+)\n") do list[name] = code end
		lastId, lastText = id, list
	end
	return lastText
end
local function read(id: string, name: string): any -- points, triangles, number of the color per triangle (or nil)
	local code = text(id)[name] or error("no shape " .. name .. " in Studio/Blender/shapes/" .. id .. ".txt. Run run.sh again")
	local b = Encoding:Base64Decode(buffer.fromstring(code))
	local nv, nf = buffer.readu32(b, 0), buffer.readu32(b, 4)
	local function three(at) return V(buffer.readf32(b, at), buffer.readf32(b, at + 4), buffer.readf32(b, at + 8)) end
	local low, size = three(8), three(20)
	local many = buffer.readu8(b, 32) == 1
	local v, f, c, at = table.create(nv), table.create(nf), many and table.create(nf) or nil, 36
	for i = 1, nv do
		v[i] = low + V(buffer.readu16(b, at), buffer.readu16(b, at + 2), buffer.readu16(b, at + 4)) / 65535 * size
		at += 6
	end
	for i = 1, nf do
		f[i] = { buffer.readu16(b, at) + 1, buffer.readu16(b, at + 2) + 1, buffer.readu16(b, at + 4) + 1 }
		at += 6
	end
	if c then for i = 1, nf do c[i] = buffer.readu8(b, at) + 1; at += 1 end end
	return v, f, c
end

local function place(a: any) return CF(a[1], a[2], a[3], a[4], a[5], a[6], a[7], a[8], a[9], a[10], a[11], a[12]) end
local function draw(s: any, q: any)
	local wrong = {}
	for _, k in KINDS do wrong[k] = s:check(k, false, true) end
	local function tone(c: any): any -- { r, g, b } or { k = which mistake, r = the real color, f = the one of the fake }
		if c.k then c = wrong[c.k] and c.f or c.r end
		return Color3.fromRGB(c[1], c[2], c[3])
	end
	local function shown(w: any) return w == nil or wrong[w[1]] == w[2] end
	local subs = {}
	for i, l in q.limbs do subs[i] = (l.u and subs[l.u] or s):limb(l.n, place(l.a), l.i) end
	for _, p in q.parts do
		if not shown(p.w) or p.n and s.rec then continue end
		local sub, o = p.l and subs[p.l] or s, { crease = p.e, t = p.t }
		if #p.c == 1 then
			sub:mesh(p.s, function() local v, f = read(q.id, p.s); return { v = v, f = f } end, tone(p.c[1]), p.m, o)
		else -- several colors in one shape: they are a part of the drawing, so another color is another drawing
			local name = p.s
			for _, c in p.c do if c.k and wrong[c.k] then name = p.s .. "~f" end end
			sub:mesh(name, function()
				local v, f, c = read(q.id, p.s)
				local tones, was = {}, {}
				for i, x in p.c do tones[i] = tone(x) end
				local v2, f2, n = Shapes.prepare({ v = v, f = f }, p.e, was)
				local own = table.create(#f2)
				for i in f2 do own[i] = tones[c[was[i]]] end
				return { raw = true, v = v2, f = f2, n = n, c = own }
			end, WHITE, p.m, o)
		end
	end
	for _, t in q.texts do
		if shown(t.x) then
			(t.l and subs[t.l] or s):text(place(t.a), t.w, t.h, t.f and wrong[t.k] and t.f or t.r, { color = tone(t.c), stroke = t.o and Color3.fromRGB(t.o[1], t.o[2], t.o[3]) or false, pad = t.p, font = t.y })
		end
	end
end

return function(Items: any, code: string)
	for _, q in Http:JSONDecode(code) do
		Items.add(q.id, { name = q.name, family = q.family, level = q.level, yaw = q.yaw, row = q.row, blender = true }, function(s) draw(s, q) end)
	end
end
