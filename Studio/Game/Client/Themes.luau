--[[
	REAL OR FAKE - what moves on a shop with a theme: the lollipops roll, the planet turns, the little ufo floats (MapBuilder.ShopThemes gives them the tag ThemeMove).
	Themes.start()
	Themes.place(home, how, speed, t) -> CFrame      where it is after t seconds
	Only near the camera, softly, and not at all when he has switched on Reduce Motion.
]]
local CollectionService, RunService = game:GetService("CollectionService"), game:GetService("RunService")
local Ui = require(script.Parent.Ui)
local Themes = {}
local FAR, UP = 170, 0.7 -- studs: further away nobody sees it. And so far it floats up and down
local homes = {} -- [model] = { its first place, how, speed }

function Themes.place(home, how, speed, t)
	if how == "roll" then return home * CFrame.Angles(0, 0, math.rad(speed * t) % (2 * math.pi)) end
	if how == "turn" then return home * CFrame.Angles(0, math.rad(speed * t) % (2 * math.pi), 0) end
	return home * CFrame.new(math.sin(t * 0.6 * speed) * UP * 0.5, math.sin(t * speed) * UP, 0) * CFrame.Angles(0, 0, math.sin(t * 0.8 * speed) * 0.05)
end
function Themes.start()
	local function add(x) if x:IsA("Model") and x:IsDescendantOf(workspace) then homes[x] = { x:GetPivot(), x:GetAttribute("Move"), x:GetAttribute("Speed") or 1 } end end
	CollectionService:GetInstanceAddedSignal("ThemeMove"):Connect(add)
	CollectionService:GetInstanceRemovedSignal("ThemeMove"):Connect(function(x) homes[x] = nil end)
	for _, x in CollectionService:GetTagged("ThemeMove") do add(x) end
	RunService.Heartbeat:Connect(function()
		if not next(homes) or Ui.calm() then return end
		local eye, t = workspace.CurrentCamera.CFrame.Position, os.clock()
		for x, q in homes do
			if (q[1].Position - eye).Magnitude < FAR then x:PivotTo(Themes.place(q[1], q[2], q[3], t)) end
		end
	end)
end

return Themes
