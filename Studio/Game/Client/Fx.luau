--[[
	REAL OR FAKE - what happens round an item when it is revealed: bought looks (Config.OFFERS, wear = "fx"). They never show what is real, they come after the stamp.
	The layers of every moment stand in VfxList. Here stands what comes after what: a cloud, then three strikes. Rockets that fly up first and burst then.

	Fx.play("stars", position, size)      in the world, for everybody. size = 1 on the stage. Every device plays it by itself
	Fx.play("fireworks", position, size, true)   high over the streets: colors that can be seen in front of the bright sky
	Fx.screen(root, "stars", at)          a small one on my own screen, when my own stamp comes down. at = UDim2 of its middle
	Fx.names                              { stars = true, thunder = true, fireworks = true }

	Soft for the eyes: no flash is bright, never more than two in one second.
]]
local Debris = game:GetService("Debris")
local Ui, Vfx, List = require(script.Parent.Ui), require(script.Parent.Vfx), require(script.Parent.VfxList)
local Fx = { names = {} }
local V = Vector3.new
local rnd = Random.new()
local COLORS = { "yellow", "pink", "blue", "real", "orange" }
local SKY = { "red", "yellow", "pink", "real", "orange" } -- no blue: the sky is blue
local STREET = 5.8 -- the floor of the stage: there the lightning leaves its mark

local function thing(o) -- a part that is only there to be seen
	o.Name, o.Anchored, o.CanCollide, o.CanQuery, o.CanTouch, o.CastShadow = "Fx", true, false, false, false, false
	return Ui.make("Part", workspace, o)
end

local play = {}
function play.stars(at, k) -- a shower of stars, and some that jump out of the item
	Vfx.play("stars", at, { size = k })
	for i = 0, 6 do task.delay(0.15 + i * 0.26, Vfx.play, "starfall", at + V(0, 13 * k, 0), { size = k }) end
	Ui.sound("find", { at = at })
	task.delay(0.5, Ui.sound, "sparkle", { at = at })
end

local FLICKER = { { 0, 0 }, { 0.05, 0.75 }, { 0.08, 0 }, { 0.17, 0.15 }, { 0.4, 1 } } -- seconds, how clear: lightning is never there only once
local function bolt(from, to, k)
	local p = thing({ Transparency = 1, Size = Vector3.one, CFrame = CFrame.new(from) })
	Debris:AddItem(p, 0.6)
	local a, b = Ui.make("Attachment", p, {}), Ui.make("Attachment", p, { Position = to - from })
	local beams = {}
	for i, q in { { "yellow", 0.15, 7 }, { "white", 1, 7 } } do -- a real color for the day, and light on top of it
		beams[i] = Ui.make("Beam", p, { Attachment0 = a, Attachment1 = b, Width0 = q[3] * k, Width1 = q[3] * k * 0.8, FaceCamera = true, Segments = 1, Texture = List.PICTURES.Bolt, TextureMode = Enum.TextureMode.Stretch, TextureLength = 1, TextureSpeed = 0,
			Color = ColorSequence.new(Ui.color(q[1])), LightEmission = q[2], LightInfluence = 0, Brightness = 1.5, ZOffset = i * 0.1 })
	end
	task.spawn(function()
		local t0 = os.clock()
		while p.Parent do
			local t, clear = os.clock() - t0, 1
			for i = #FLICKER - 1, 1, -1 do
				local q, n = FLICKER[i], FLICKER[i + 1]
				if t >= q[1] then clear = q[2] + (n[2] - q[2]) * math.min((t - q[1]) / (n[1] - q[1]), 1); break end
			end
			for _, x in beams do x.Transparency = NumberSequence.new(clear) end
			task.wait()
		end
	end)
end
function play.thunder(at, k) -- it gets dark, then lightning strikes three times beside the item
	local top = at + V(0, 15 * k, -2 * k)
	Vfx.play("cloud", top, { size = k })
	for i, x in { -4.6, 4.6, 0 } do
		task.delay(0.35 + (i - 1) * 0.6, function()
			local to = at + V(x, x == 0 and 1.5 or -3, x == 0 and -2.5 or 1) * k
			if not Ui.calm() and Vfx.has(List.PICTURES.Bolt) then bolt(top + V(x * 0.8 + rnd:NextNumber(-2, 2), 0, 0) * k, to, k) end
			Vfx.play("strike", to, { size = k * (i == 3 and 1.35 or 1), floor = at.Y > 40 and at.Y or STREET + 0.1 })
			Ui.sound("thunder", { at = to })
		end)
	end
end
function play.fireworks(at, k, sky) -- five rockets go up behind the item
	for i, x in { -9, 9, -4, 5, 0 } do
		task.delay((i - 1) * 0.38, function()
			local color = (sky and SKY or COLORS)[i]
			local from, to = at + V(x * 0.7, -5, -3) * k, at + V(x, 9 + i % 3 * 2.4, -4) * k
			local p = thing({ Material = Enum.Material.Neon, Color = Ui.color(color), Size = V(0.5, 1.4, 0.5) * k, CFrame = CFrame.new(from) })
			Debris:AddItem(p, 4)
			local stop = Vfx.loop("tail", p, { size = k })
			Vfx.play("launch", from, { size = k })
			Ui.sound("rocket", { at = from })
			Ui.tween(p, 0.5, { CFrame = CFrame.new(to) }, "Quad").Completed:Wait()
			if not p.Parent then return end
			stop()
			p.Transparency = 1
			Vfx.play("boom", to, { size = k, color = color })
			Ui.sound("bang", { at = to })
		end)
	end
end
for id in play do Fx.names[id] = true end

function Fx.play(id, at, size, sky) if play[id] then play[id](at, size or 1, sky) end end

local SOUND = { stars = "sparkle", thunder = "thunder", fireworks = "bang" }
function Fx.screen(root, id, at)
	if not SOUND[id] then return end
	Vfx.screen(root, id, at, { z = 7 })
	Ui.sound(SOUND[id])
end

return Fx
