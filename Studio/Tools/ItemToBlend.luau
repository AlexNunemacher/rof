--[[
	REAL OR FAKE - sends an item that was drawn in Studio (Builder/Items*.luau) to Blender. Items from Blender have their .blend file already.
	Every point, triangle and color goes to Studio/Export/toblend/<id>_<number>.json, item_to_blend.py makes Art/Blender Models/<Name>.blend out of it.
	Needs the file server (serve.ps1) and an open place. It puts nothing into the place.

	local m = Instance.new("ModuleScript"); m.Source = game:GetService("HttpService"):GetAsync("http://localhost:8766/Studio/Tools/ItemToBlend.luau", true)
	return require(m)({ files = { "ItemsCharon" }, item = "bugnotticharon" })
]]
local Http = game:GetService("HttpService")
local BASE = "http://localhost:8766/Studio/"
local ALL = { count = true, color = true, label = true, seams = true }

return function(o)
	local lab, holder = Instance.new("Folder"), Instance.new("Folder")
	local function load(name)
		local m = Instance.new("ModuleScript")
		m.Name, m.Source = name, Http:GetAsync(BASE .. "Builder/" .. name .. ".luau", true)
		m.Parent = lab
	end
	for _, n in { "Kit", "Shapes", "ShapeIds", "ItemKit", "Thin", "Studs", "Hidden", "Bake", "Layout", "BlenderKit" } do load(n) end
	for _, n in o.files do load(n) end
	local Kit, Items = require(lab.Kit), require(lab.ItemKit)
	for _, n in o.files do require(lab[n])(Items) end

	local function int(x, k) return math.floor(x * k + 0.5) end
	local function rgb(c) return { int(c.R, 255), int(c.G, 255), int(c.B, 255) } end
	local chunk, size, number, triangles = {}, 0, 0, 0
	local function send()
		if #chunk == 0 then return end
		number += 1
		Http:PostAsync(BASE .. string.format("Export/toblend/%s_%02d.json", o.item, number), "[" .. table.concat(chunk, ",\n") .. "]", Enum.HttpContentType.ApplicationJson)
		chunk, size = {}, 0
	end
	local function put(t)
		local s = Http:JSONEncode(t)
		if size + #s > 800000 then send() end -- Roblox posts up to 1 MB
		table.insert(chunk, s); size += #s
	end
	local info = Items.info[o.item] or error("no item " .. o.item)
	put({ kind = "item", id = o.item, name = info.name, row = info.row or 13 })
	local parts = 0
	for _, fake in { false, true } do
		Items.forget()
		local rec = Items.recorder()
		Items.build(o.item, Kit.new("Copy", holder, CFrame.new()), CFrame.new(), 1, { still = true, record = rec, fake = fake and ALL or nil })
		for _, q in rec.parts do
			local p, a = q.part, rec.at[q.part]
			local t = { kind = "part", fake = fake, name = p.Name, mat = q.mat, t = p.Transparency, color = rgb(p.Color) }
			parts += 1
			if a then
				local d = a.data
				local k, v, f, n = a.size / d.size, {}, {}, {}
				for _, x in d.v do local w = a.cf * ((x - d.mid) * k); table.insert(v, int(w.X, 1e4)); table.insert(v, int(w.Y, 1e4)); table.insert(v, int(w.Z, 1e4)) end
				for i, x in d.f do
					for j = 1, 3 do
						table.insert(f, x[j] - 1)
						local w = a.cf:VectorToWorldSpace(d.n[i][j] / k)
						w = w.Magnitude > 1e-6 and w.Unit or Vector3.yAxis
						table.insert(n, int(w.X, 1000)); table.insert(n, int(w.Y, 1000)); table.insert(n, int(w.Z, 1000))
					end
				end
				t.v, t.f, t.n = v, f, n
				if d.c then t.c = {}; for _, x in d.c do table.insert(t.c, int(x.R * p.Color.R, 255) * 65536 + int(x.G * p.Color.G, 255) * 256 + int(x.B * p.Color.B, 255)) end end
				triangles += #d.f
			else
				t.shape = p:IsA("WedgePart") and "Wedge" or p:IsA("CornerWedgePart") and "Corner" or p:IsA("Part") and p.Shape.Name or p.ClassName
				t.size, t.cf = { p.Size.X, p.Size.Y, p.Size.Z }, { p.CFrame:GetComponents() }
			end
			put(t)
			if parts % 20 == 0 then task.wait() end
		end
		for _, q in rec.texts do put({ kind = "text", fake = fake, str = q.str, w = q.w, h = q.h, cf = { q.cf:GetComponents() }, color = rgb(q.o.color or Color3.new(1, 1, 1)) }) end
		task.wait()
	end
	send()
	lab:Destroy(); holder:Destroy()
	return string.format("%s: %d parts (real and fake), %d triangles in %d files", info.name, parts, triangles, number)
end
