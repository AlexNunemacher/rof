--[[
	REAL OR FAKE - shows the places of Shared/Spots.luau as small pictures, the way a player sees them: one row for each item,
	columns: count, color, label, seams (each of them first the real one, then the fake), the right mark of the UV lamp, the wrong mark.
	What is different has to lie inside the white ring. For the marks the red cross has to lie flat on a surface that one can see.

	In Edit mode with the tool execute_luau, then screen_capture:
		local m = Instance.new("ModuleScript"); m.Source = game:GetService("HttpService"):GetAsync("http://localhost:8766/Studio/Tools/SpotSheet.luau", true)
		return require(m)(game.ServerStorage.MapBuilder, { "nokio3310", "brickola", "pearphone", "walkmate" })
	Without names it takes everything away again: require(m)()
]]
return function(MapBuilder, ids)
	local home = game:GetService("StarterGui")
	local old = home:FindFirstChild("SpotSheet")
	if old then old:Destroy() end
	if not ids then return "taken away" end
	local Http = game:GetService("HttpService")
	local s = Instance.new("ModuleScript")
	s.Source = Http:GetAsync("http://localhost:8766/Studio/Game/Shared/Spots.luau", true)
	local Spots, Items, Kit = require(s), require(MapBuilder.Collection), require(MapBuilder.Kit)
	local COLS = { { "count" }, { "count", true }, { "color" }, { "color", true }, { "label" }, { "label", true }, { "seams" }, { "seams", true }, { "uv" }, { "uvwrong" } }
	local function make(class, parent, props)
		local x = Instance.new(class)
		for k, v in props do x[k] = v end
		x.Parent = parent
		return x
	end
	local gui = make("ScreenGui", home, { Name = "SpotSheet", IgnoreGuiInset = true, DisplayOrder = 99 })
	local sheet = make("Frame", gui, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.fromRGB(120, 134, 150), BorderSizePixel = 0 })
	local said = {}
	for row, id in ids do
		local models = {}
		for i, fake in { false, true } do
			local f = Instance.new("Folder")
			local b = Items.build(id, Kit.new("Item", f, CFrame.new()), CFrame.new(), 1, { still = true, fake = fake and { count = true, color = true, label = true, seams = true } or nil })
			models[i] = b.model
		end
		local _, size = models[1]:GetBoundingBox()
		local radius = size.Magnitude / 2
		for col, q in COLS do
			local place = Spots.get(id, q[1])
			local cell = make("ViewportFrame", sheet, {
				Position = UDim2.new((col - 1) / #COLS, 1, (row - 1) / #ids, 1), Size = UDim2.new(1 / #COLS, -2, 1 / #ids, -2), BackgroundColor3 = Color3.fromRGB(168, 182, 198), BorderSizePixel = 0,
				Ambient = Color3.fromRGB(170, 170, 176), LightColor = Color3.fromRGB(200, 196, 186), LightDirection = Vector3.new(0.5, -1, 0.7),
			})
			if not place then table.insert(said, id .. " has no " .. q[1]) continue end
			local m = models[q[2] and 2 or 1]:Clone()
			m.Parent = cell
			local at = m:GetPivot()
			local point, eye = at * place.point, at:VectorToWorldSpace(place.normal)
			local ring = place.size * radius * 0.72
			local cam = make("Camera", cell, { FieldOfView = 30 })
			local up = math.abs(eye.Y) > 0.98 and Vector3.zAxis or Vector3.yAxis
			cam.CFrame = CFrame.lookAt(point + eye * math.max(ring * 0.95 / math.tan(math.rad(15)), radius * 0.9), point, up)
			cell.CurrentCamera = cam
			if string.sub(q[1], 1, 2) == "uv" then
				for k = 0, 1 do
					make("Part", cell, { Material = Enum.Material.Neon, Color = Color3.fromRGB(240, 30, 60), Size = Vector3.new(place.size * radius * 0.6, radius * 0.02, radius * 0.004), CFrame = CFrame.lookAt(point + eye * place.lift, point + eye * (place.lift + 1), up) * CFrame.Angles(0, 0, math.rad(45 + 90 * k)) })
				end
			else
				local far = (cam.CFrame.Position - point).Magnitude
				local part = ring / (2 * far * math.tan(math.rad(15)))
				local o = make("Frame", cell, { BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(part, part), SizeConstraint = Enum.SizeConstraint.RelativeYY })
				make("UICorner", o, { CornerRadius = UDim.new(1, 0) })
				make("UIStroke", o, { Color = Color3.new(1, 1, 1), Thickness = 1.5, Transparency = 0.15 })
			end
			make("TextLabel", cell, { Text = (col == 1 and id .. " " or "") .. q[1] .. (q[2] and " FAKE" or ""), Size = UDim2.new(1, -4, 0, 13), Position = UDim2.fromOffset(3, 1), BackgroundTransparency = 1, TextSize = 11, TextXAlignment = Enum.TextXAlignment.Left, TextColor3 = Color3.fromRGB(20, 24, 40), Font = Enum.Font.GothamBold })
		end
		for _, m in models do m:Destroy() end
		task.wait()
	end
	return #ids .. " items " .. table.concat(said, ", ")
end
