--[[
	REAL OR FAKE - how much room do the letters need? Roblox draws every letter once into one big picture (the font atlas), for each font, size and outline anew. On a phone that picture is soon full,
	and then words flicker or disappear. This counts what is in it now.

	local G = require(game:GetService("ReplicatedStorage").Glyphs)        in a playtest that Ready.play has made ready, on the client
	G.now(3) -> { all, screen, floating, signs, sizes }     3 = pixels per point of the phone. Area in thousands of real pixels: 1024 x 1024 = 1049, 2048 x 2048 = 4194
	G.watch(5, 3) -> the same for everything that was drawn in the next 5 seconds together, for example while the camera turns
	G.list(3) -> the biggest ones, for finding out where it comes from
]]
local G = {}
local TextService = game:GetService("TextService")
local Players = game:GetService("Players")
local wide = {} -- [font .. text] = its width at 100 pixels
local function width(t)
	local key = tostring(t.FontFace) .. t.Text
	if not wide[key] then
		wide[key] = #t.Text * 62
		local p = Instance.new("GetTextBoundsParams")
		p.Text, p.Font, p.Size, p.Width = t.Text, t.FontFace, 100, 1e5
		task.spawn(function() local ok, v = pcall(TextService.GetTextBoundsAsync, TextService, p); if ok then wide[key] = v.X end end)
	end
	return wide[key]
end
local function visible(x, top) -- the signs of a thing in a small 3D picture are never drawn: a ViewportFrame does not know them
	while x and x ~= top do if x:IsA("GuiObject") and not x.Visible or x:IsA("LayerCollector") then return false end; x = x.Parent end
	return true
end
local function scale(x, top) -- all UIScales above it
	local k = 1
	while x and x ~= top do local s = x:FindFirstChildOfClass("UIScale"); if s then k *= s.Scale end; x = x.Parent end
	local s = x and x:FindFirstChildOfClass("UIScale")
	return s and k * s.Scale or k
end
local function size(t, top) -- how big the engine draws it, in points
	if not t.TextScaled then return t.TextSize * scale(t, top) end
	local w, h = t.AbsoluteSize.X, t.AbsoluteSize.Y
	local pad = t:FindFirstChildOfClass("UIPadding")
	if pad then w *= 1 - pad.PaddingLeft.Scale - pad.PaddingRight.Scale; h *= 1 - pad.PaddingTop.Scale - pad.PaddingBottom.Scale end
	local most = t:FindFirstChildOfClass("UITextSizeConstraint")
	most = most and most.MaxTextSize or 100
	local best, full = 0, math.max(width(t), 1)
	for lines = 1, t.TextWrapped and 5 or 1 do best = math.max(best, math.min(h / lines / 1.05, w * lines * (lines > 1 and 0.88 or 1) / full * 100)) end
	return math.min(best, most)
end
local function stroke(t, px)
	local s = t:FindFirstChildOfClass("UIStroke")
	if not s or not s.Enabled or s.Transparency >= 1 then return 0 end
	return s.StrokeSizingMode == Enum.StrokeSizingMode.ScaledSize and s.Thickness * px or s.Thickness
end
local function collect(into, dpi)
	local cam = workspace.CurrentCamera
	local function add(kind, gui, k)
		for _, t in gui:GetDescendants() do
			if not (t:IsA("TextLabel") or t:IsA("TextButton") or t:IsA("TextBox")) or t.Text == "" or t.TextTransparency >= 1 or not visible(t, gui) then continue end
			local px = size(t, gui)
			if px < 3 then continue end
			local line = math.round(stroke(t, px) * k)
			px = math.round(px * k)
			local face = t.FontFace.Family .. t.FontFace.Weight.Name
			for _, c in utf8.codes(t.Text) do
				if c == 32 or c == 10 then continue end
				for _, r in line > 0 and { 0, line } or { 0 } do
					local key = face .. px .. "/" .. r .. "/" .. c
					if not into[key] then into[key] = { kind, (px * 0.66 + 2 * r + 2) * (px * 0.95 + 2 * r + 2), px .. "/" .. r, gui:GetFullName() } end
				end
			end
		end
	end
	for _, g in Players.LocalPlayer.PlayerGui:GetDescendants() do
		if g:IsA("ScreenGui") and g.Enabled then add("screen", g, dpi)
		elseif g:IsA("BillboardGui") and g.Enabled and g.Adornee then
			local p = g.Adornee:IsA("Attachment") and g.Adornee.WorldPosition or g.Adornee.Position
			local _, on = cam:WorldToViewportPoint(p)
			if on and (p - cam.CFrame.Position).Magnitude < (g.MaxDistance > 0 and g.MaxDistance or 1e9) then add("floating", g, dpi) end
		end
	end
	for _, g in workspace:GetDescendants() do
		if g:IsA("SurfaceGui") and g.Enabled then
			local part = g.Adornee or g.Parent
			if not part or not part:IsA("BasePart") then continue end
			local p = part.Position
			local _, on = cam:WorldToViewportPoint(p)
			local look = part.CFrame:VectorToWorldSpace(Vector3.fromNormalId(g.Face))
			if on and (p - cam.CFrame.Position).Magnitude < (g.MaxDistance > 0 and g.MaxDistance or 1e9) and look:Dot(cam.CFrame.Position - p) > 0 then add("signs", g, 1) end
		end
	end
	return into
end
local function sum(all)
	local out, sizes, n = { all = 0, screen = 0, floating = 0, signs = 0, letters = 0 }, {}, 0
	for _, q in all do out[q[1]] += q[2] / 1000; out.all += q[2] / 1000; out.letters += 1; if not sizes[q[1] .. q[3]] then sizes[q[1] .. q[3]] = true; n += 1 end end
	for k, v in out do out[k] = math.round(v) end
	out.sizes = n
	return out
end
function G.now(dpi) collect({}, dpi or 3); task.wait(0.5); return sum(collect({}, dpi or 3)) end
function G.watch(seconds, dpi)
	local all, t = {}, os.clock()
	while os.clock() - t < seconds do collect(all, dpi or 3); task.wait(0.05) end
	return sum(all), all
end
function G.list(dpi, all)
	local by = {}
	for _, q in all or collect({}, dpi or 3) do local k = q[1] .. " " .. q[3] .. "  " .. q[4]; by[k] = (by[k] or 0) + q[2] / 1000 end
	local out = {}
	for k, v in by do table.insert(out, { k, math.round(v) }) end
	table.sort(out, function(a, b) return a[2] > b[2] end)
	local s = {}
	for i = 1, math.min(#out, 40) do s[i] = out[i][2] .. "  " .. out[i][1] end
	return table.concat(s, "\n")
end
return G
