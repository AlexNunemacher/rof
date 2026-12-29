--[[
	REAL OR FAKE - shows the effects one after the other, for pictures and films. A tool, nothing of it is in the game. In Play, on the device (datamodel Client):
		local L = require(game:GetService("ReplicatedStorage").VfxLab)
		return L.stage({ "fake", 3, "real", 3, "Fx.thunder", 3.5 })     on the stage, seen by its own camera. A name and the seconds until the next one. "Fx." = a bought look
		return L.at(Vector3 from, Vector3 to, view, { ... }, place, options)     anywhere
		return L.screen({ "stamp", 1.2, "reward", 2 }, color)     on the screen
		L.again()     after a change of the tables in VfxList: everything is made new
	Ready.play brings it, Ready.save takes it out.
]]
local G = game:GetService("Players").LocalPlayer.PlayerScripts:WaitForChild("Game")
local Vfx, Fx, Ui = require(G.Vfx), require(G.Fx), require(G.Ui)
local P = require(game:GetService("ReplicatedStorage"):WaitForChild("PlayLab"))
local L = { list = require(G.VfxList), Vfx = Vfx, Fx = Fx, Ui = Ui, P = P }
local TABLE = Vector3.new(0, 9, -112)
local LOW = { tomato = 3, egg = 3, pie = 3, arrive = 3, cloud = 18 }
function L.again() local f = workspace:FindFirstChild("GameVfx"); if f then f:Destroy() end end
function L.at(from, to, view, list, place, o)
	P.film(from, to, view, 3600)
	task.wait(0.5)
	local t0, out = os.clock(), {}
	for i = 1, #list, 2 do
		table.insert(out, string.format("%s %.1f", list[i], os.clock() - t0))
		local look = string.match(list[i], "^Fx%.(%a+)$")
		if look then Fx.play(look, place, o and o.size) else Vfx.play(list[i], place + Vector3.new(0, LOW[list[i]] or 2, LOW[list[i]] == 3 and 2 or 0), o) end
		task.wait(list[i + 1])
	end
	return table.concat(out, ", ") .. " busy " .. Vfx.busy()
end
function L.stage(list)
	local cam = workspace.Map.Stage["Auction stage"]:FindFirstChild("AuctionCam", true)
	return L.at(cam and cam.Position or Vector3.new(0, 13, -76), TABLE + Vector3.new(0, 2, 0), 54, list, TABLE, { floor = 5.8 })
end
function L.screen(list, color)
	local root = Ui.layer("VfxLab", 90)
	for i = 1, #list, 2 do
		if Fx.names[list[i]] then Fx.screen(root, list[i], UDim2.fromScale(0.5, 0.5)) else Vfx.screen(root, list[i], UDim2.fromScale(0.5, 0.5), { color = color }) end
		task.wait(list[i + 1])
	end
	root.Parent:Destroy()
	return "shown"
end
return L
