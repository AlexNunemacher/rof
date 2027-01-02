--[[
	REAL OR FAKE - the words on the signs of the market, for phones and tablets.
	Roblox draws every letter once into one picture, for each size and each outline anew, and all words on the screen share it. There are about 360 signs, and every one had letters of its own size.
	On a phone that picture was full as soon as he turned the camera, and then words flickered or disappeared everywhere, also on our buttons (2027-01-02, a real phone).
	So here all signs share a few sizes and one kind of outline, and they are drawn with fewer pixels. A sign looks as big as before. Computers keep the sharp ones: they have room enough.

	Signs.start()       waits until he plays with his fingers, then it goes through all signs, and through every new one
	Signs.fit(gui)      one sign, at once. Not the words on a collectible: there every letter is a clue
	Measured with Studio/Tools/Glyphs.luau.
]]
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")
local Ui = require(script.Parent.Ui)
local Signs = {}
local SIZES = { 48, 32, 21, 14 } -- pixels: the biggest words of a sign get exactly one of these ...
local SMALL = { 40, 32, 26, 21, 17, 14, 11 } -- ... and the other words of a board one of these
local PART = 0.62 -- of the pixels that it had on a computer
local LINE = 0.07 -- how thick an outline is, part of the letters
local BUSY = 10 -- so many signs in one frame
local AIR = 1.03 -- a little more room than the letters need: rounding must not break a line
local was = setmetatable({}, { __mode = "k" }) -- [sign] = { pps, [outline] = how thick }: as it was built
local heard = setmetatable({}, { __mode = "k" }) -- [label] = true: a new text makes the sign new
local queue, waits = {}, {}

local function step(list, n) -- the biggest size that is not too big
	for _, q in list do if q <= n then return q end end
	return n
end
local function natural(t, most) -- how big the letters can be in their box
	local low, high = 1, most
	t.TextScaled = false
	t.TextSize = high
	if t.TextFits then return high end
	for _ = 1, 7 do
		local mid = (low + high) / 2
		t.TextSize = mid
		if t.TextFits then low = mid else high = mid end
	end
	return low
end
local function clue(g) -- on a collectible
	local x = g.Parent
	while x and x ~= workspace do if x:HasTag("Item") then return true end; x = x.Parent end
	return false
end

function Signs.fit(g)
	if g.SizingMode ~= Enum.SurfaceGuiSizingMode.PixelsPerStud or clue(g) then return end
	local old, labels, lines, big = was[g], {}, {}, 0
	if not old then old = { pps = g.PixelsPerStud }; was[g] = old end
	for _, x in g:GetDescendants() do
		if x:IsA("UIStroke") then old[x] = old[x] or x.Thickness; table.insert(lines, x)
		elseif x:IsA("TextLabel") and x.Text ~= "" then table.insert(labels, x) end
		if x:IsA("TextLabel") and not heard[x] then
			heard[x] = true
			x:GetPropertyChangedSignal("Text"):Connect(function() Signs.later(g) end)
		end
	end
	local sizes, full = {}, g.PixelsPerStud / old.pps
	for _, t in labels do
		if t.AbsoluteSize.X < 1 then continue end
		local most = t:FindFirstChildOfClass("UITextSizeConstraint")
		sizes[t] = natural(t, math.min(100, most and most.MaxTextSize or 100)) / full
		big = math.max(big, sizes[t])
	end
	if big == 0 then return end
	local main = step(SIZES, big * PART)
	local k = main / big
	g.PixelsPerStud = old.pps * k * AIR
	for t, n in sizes do t.TextSize = n == big and main or step(SMALL, n * k) end
	for _, s in lines do
		local t = s.Parent
		s.Thickness = t:IsA("TextLabel") and math.max(math.round(t.TextSize * LINE), 1) or old[s] * k
	end
end
function Signs.later(g)
	if waits[g] then return end
	waits[g] = true
	table.insert(queue, g)
end

local on = false
function Signs.start()
	local function go()
		if on or not Ui.touch() then return end
		on = true
		for _, x in workspace:GetDescendants() do if x:IsA("SurfaceGui") then Signs.later(x) end end
		workspace.DescendantAdded:Connect(function(x)
			if x:IsA("SurfaceGui") then Signs.later(x)
			elseif x:IsA("TextLabel") then
				local g = x:FindFirstAncestorWhichIsA("SurfaceGui")
				if g then Signs.later(g) end
			end
		end)
		RunService.Heartbeat:Connect(function()
			for _ = 1, math.min(BUSY, #queue) do
				local g = table.remove(queue)
				waits[g] = nil
				if g.Parent then Signs.fit(g) end
			end
		end)
	end
	UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(go)
	go()
end

return Signs
