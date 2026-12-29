--[[
	REAL OR FAKE - takes the shapes of the Blender collectibles along into the private place on Roblox. There scripts have no way to the small file server, and
	Builder/BlenderKit.luau needs the points once: while Publish.luau draws and uploads.

	In the LOCAL place, in Edit mode with the tool execute_luau:
		local m = Instance.new("ModuleScript"); m.Source = game:GetService("HttpService"):GetAsync("http://localhost:8766/Studio/Tools/PutShapes.luau", true)
		return require(m)()                 all things, or require(m)({ "dialtone500" })
	It makes the folder ServerStorage.BlenderShapes and selects it. Copy it (Ctrl+C), open the private place, select ServerStorage, Paste Into, run Publish.all, delete the folder in both places.
	NEVER save a place with this folder in it: it is 10 MB that nobody needs.
]]
local Http, ServerStorage = game:GetService("HttpService"), game:GetService("ServerStorage")
return function(ids)
	local was = ServerStorage:FindFirstChild("BlenderShapes")
	if was then was:Destroy() end
	if not ids then
		ids = {}
		for id in string.gmatch(Http:GetAsync("http://localhost:8766/Studio/Blender/shapes/list.txt", true), "%S+") do table.insert(ids, id) end
	end
	local all, letters = Instance.new("Folder"), 0
	all.Name = "BlenderShapes"
	for _, id in ids do
		local text = Http:GetAsync("http://localhost:8766/Studio/Blender/shapes/" .. id .. ".txt", true)
		local f = Instance.new("Folder"); f.Name = id
		for i = 1, math.ceil(#text / 190000) do
			local v = Instance.new("StringValue"); v.Name = tostring(i); v.Value = string.sub(text, (i - 1) * 190000 + 1, i * 190000); v.Parent = f
		end
		letters += #text
		f.Parent = all
	end
	all.Parent = ServerStorage
	game:GetService("Selection"):Set({ all })
	return string.format("%d things, %.1f million letters. Selected: copy it now", #ids, letters / 1e6)
end
