--[[
	REAL OR FAKE - turns the gold and purple parts on the dial of the big clock to the lengths of Config.DAY, in the map that is already built (Builder/Stage.luau, clock, makes them for a new one).
	After Config.DAY has changed: change GOLD and PURPLE there and here, and run this once in every place. In Edit. Running it twice changes nothing.
]]
local GOLD, PURPLE = { 8.85, 0.95 }, { 165 / 19, 0.98 } -- degrees of one part, and how wide it is (part of the size of the clock)
local function dial()
	for _, h in game:GetService("CollectionService"):GetTagged("ClockHand") do
		if h.Name == "HourHand" and h:GetAttribute("Side") == 0 and h:IsDescendantOf(workspace) then return h.Parent, h:GetAttribute("Clock") end
	end
	return nil
end
local clock, origin = dial()
if not clock then return "no big clock in this place" end
local face
for _, x in clock:GetDescendants() do if x.Name == "Face" and x:IsA("BasePart") then face = x end end
local k = math.max(face.Size.X, face.Size.Y, face.Size.Z) / 12.4
local gold, purple = {}, {}
for _, p in clock:GetDescendants() do
	if not p:IsA("BasePart") then continue end
	local at = origin:PointToObjectSpace(p.Position)
	local far = Vector2.new(at.X, at.Y).Magnitude / k
	if math.abs(far - 5.3) < 0.05 and math.abs(p.Size.Z - 0.1) < 0.03 and math.abs(p.Size.Y / k - 1.7) < 0.2 then
		table.insert(at.X < 0 and math.deg(math.atan2(at.X, at.Y)) > -25 and gold or purple, { p, math.deg(math.atan2(at.X, at.Y)) % 360 })
	end
end
if #gold ~= 2 or #purple ~= 19 then return string.format("not as expected: %d gold and %d purple parts. Nothing was changed", #gold, #purple) end
for _, q in { { gold, GOLD, -2 }, { purple, PURPLE, 0 } } do
	table.sort(q[1], function(a, b) return a[2] < b[2] end)
	for n, x in q[1] do
		local i = q[3] + n - 1
		local a = math.rad((i + 0.5) * q[2][1])
		x[1].Size = Vector3.new(q[2][2] * k, x[1].Size.Y, x[1].Size.Z)
		x[1].CFrame = origin * CFrame.new(math.sin(a) * 5.3 * k, math.cos(a) * 5.3 * k, 1.45 + i % 2 * 0.02) * CFrame.Angles(0, 0, -a)
	end
end
return "the dial is right: 2 gold and 19 purple parts, size of the clock " .. math.round(k * 100) / 100
