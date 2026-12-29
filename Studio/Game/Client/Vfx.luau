--[[
	REAL OR FAKE - draws the effects. What they look like stands in VfxList: an effect is made of many layers, every layer has ONE job, its own start and its own life.
	First the flash, then the sparks, the smoke goes last. A soft dark layer behind it all, or nobody would see the light in front of a bright sky.

	Vfx.play("fake", at, { size = 1, color = "red", floor = y })     in the world, only on this device. at = Vector3 or CFrame. size = how big, color = what "*" in the list means,
	                                              floor = how high the ground is there (nothing: at itself). Whoever is too far away sees nothing
	Vfx.screen(root, "stamp", at, { size, color, z })     on the screen, in a window. at = UDim2 of its middle, z = its ZIndex in the window: everything above it stays readable
	Vfx.loop("aura", at, { size, color }) -> stop()       one that goes on until stop is called. at = a part: it flies with it
	Vfx.kick(1)                                   the picture shakes: 1 = the giant stamp hits. Who holds the camera asks Vfx.jolt() for it
	Vfx.jolt() -> CFrame                          so much the camera is moved in this moment
	Vfx.load()                                    fetches all pictures early, so the first effect is not empty
	Vfx.busy() -> number                          so many particles are flying now (worked out, not counted)

	Weak devices and phones get fewer particles, and layers with extra = true not at all. With Reduce Motion nothing flies and nothing flashes: only what stays in its place.
	Everything is made once and used again. A hundred tomatoes in a row cost no new parts.
]]
local ContentProvider, Debris = game:GetService("ContentProvider"), game:GetService("Debris")
local Lighting, RunService = game:GetService("Lighting"), game:GetService("RunService")
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Game"):WaitForChild("Config"))
local Ui, List = require(script.Parent.Ui), require(script.Parent.VfxList)
local Vfx = {}
local V = Vector3.new
local LIMIT = Config.VFX
local key = NumberSequenceKeypoint.new

---------------------------------------------------------------- how much this device can take
local flying = {} -- { till, n }
function Vfx.busy()
	local now, sum = os.clock(), 0
	for i = #flying, 1, -1 do
		if flying[i][1] < now then table.remove(flying, i) else sum += flying[i][2] end
	end
	return sum
end
local function weak()
	local ok, level = pcall(function() return UserSettings():GetService("UserGameSettings").SavedQualityLevel.Value end)
	return Ui.phone or ok and level > 0 and level <= LIMIT.low
end
local function part(weakly) return (weakly and LIMIT.weak or 1) * math.clamp(1.4 - Vfx.busy() / (weakly and LIMIT.phone or LIMIT.most), 0.15, 1) end -- 1 = everything. Less when much is flying already
local function wanted(q, weakly) -- is this layer drawn at all?
	if q.extra and weakly then return false end
	if not Ui.calm() then return true end
	return not q.light and not q.screen and q.job ~= "flash" and (q.speed and q.speed[2] or 0) <= 4
end

---------------------------------------------------------------- the short words of the list
local function curve(v, k, vary) -- 3 = always 3. { 1, 4, 5 } = at the start, after a quarter of its life, at the end: fast at first, then slower and slower. { { t, v }, ... } = exactly so
	if type(v) == "number" then return NumberSequence.new(v * k) end
	local out = {}
	local function add(t, x) table.insert(out, key(t, x, x * (vary or 0))) end -- vary = not all of them are of the same size
	if type(v[1]) == "table" then
		for _, q in v do add(q[1], q[2] * k) end
	else
		local a, b, c = v[1] * k, v[2] * k, v[3] * k
		for _, x in { 0, 0.25, 0.5, 0.75, 1 } do add(x * 0.25, a + (b - a) * (1 - (1 - x) ^ 3)) end
		for _, x in { 0.35, 0.7, 1 } do add(0.25 + x * 0.75, b + (c - b) * (x * x * (3 - 2 * x))) end
	end
	return NumberSequence.new(out)
end
local function clear(v) -- { 0.2, 0.6 } = 20 % clear until 60 % of its life, then it goes away. { 1, 0, 0.6 } = it has to come first
	v = v or { 0, 0.7 }
	if #v == 3 then return NumberSequence.new({ key(0, v[1]), key(0.15, v[2]), key(v[3], v[2]), key(1, 1) }) end
	return NumberSequence.new({ key(0, v[1]), key(v[2], v[1]), key(1, 1) })
end
local function one(c, main)
	if c == "*" then c = main or "white" end
	if type(c) == "table" then return Color3.fromRGB(c[1], c[2], c[3]) end
	return Ui.color(c)
end
local function tint(c, main) -- "red", { 40, 20, 60 }, "*" = the color of this moment, or a list of them: one after the other during its life
	if type(c) ~= "table" or type(c[1]) == "number" then return ColorSequence.new(one(c or "white", main)) end
	local out = {}
	for i, x in c do out[i] = ColorSequenceKeypoint.new((i - 1) / (#c - 1), one(x, main)) end
	return ColorSequence.new(out)
end
local function picture(name) return List.PICTURES[name] or Ui.ICONS[name] or Ui.PICTURES[name] or error("no picture " .. tostring(name)) end
local function both(v) return type(v) == "table" and NumberRange.new(v[1], v[2]) or NumberRange.new(v or 0) end
local function last(q) return type(q.life) == "table" and q.life[2] or q.life or 0 end
local function vary(q) return q.vary or (q.n or q.rate or 1) > 1 and 0.28 or 0 end
local function frames(e, q) -- pictures with 16 small ones: a brick turns over, smoke falls apart
	if not q.film then return end
	e.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
	if q.film == "once" then e.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
	else e.FlipbookMode, e.FlipbookFramerate, e.FlipbookStartRandom = Enum.ParticleFlipbookMode.Loop, NumberRange.new(14, 30), true end
end

---------------------------------------------------------------- in the world
local home
local function place(size) -- an invisible part
	if not home or not home.Parent then home = Ui.make("Folder", workspace, { Name = "GameVfx" }) end
	return Ui.make("Part", home, { Name = "Vfx", Anchored = true, CanCollide = false, CanQuery = false, CanTouch = false, CastShadow = false, Transparency = 1, Size = size or Vector3.one })
end
local function emitter(q, color)
	local e = Instance.new("ParticleEmitter")
	e.Name, e.Enabled, e.Texture, e.Color = q.job or "Layer", false, picture(q.pic), tint(color or q.color)
	e.LightEmission, e.LightInfluence, e.Brightness = q.glow or 0, q.lit or 0, q.bright or 1
	e.Lifetime, e.Transparency, e.Drag = both(q.life), clear(q.clear), q.drag or 0
	e.Rotation, e.RotSpeed = q.turn == false and NumberRange.new(0) or NumberRange.new(0, 360), q.spin and NumberRange.new(-q.spin, q.spin) or NumberRange.new(0)
	e.SpreadAngle = q.out and Vector2.new(0, 180) or Vector2.new(q.wide or 180, q.wide or 180)
	if q.out then e.EmissionDirection = Enum.NormalId.Front elseif q.down then e.EmissionDirection = Enum.NormalId.Bottom end -- out = flat over the ground in all directions
	if q.streak then e.Orientation, e.Rotation, e.Squash = Enum.ParticleOrientation.VelocityParallel, NumberRange.new(-90), NumberSequence.new(q.streak) end -- its head flies first. Roblox lets the right side of a picture fly first, in ours the head is at the top
	if q.flat then -- lies on the ground
		e.Orientation, e.SpreadAngle, e.EmissionDirection = Enum.ParticleOrientation.VelocityPerpendicular, Vector2.zero, Enum.NormalId.Top
	end
	if q.box then e.Shape, e.ShapeStyle = Enum.ParticleEmitterShape.Box, Enum.ParticleEmitterShapeStyle.Volume end
	frames(e, q)
	return e
end
local function scale(e, q, k) -- everything that is measured in studs
	e.Size, e.ZOffset = curve(q.size, k, vary(q)), (q.z or 0) * k
	e.Speed = q.flat and NumberRange.new(0.02) or q.speed and NumberRange.new(q.speed[1] * k, q.speed[2] * k) or NumberRange.new(0)
	e.Acceleration = V(0, -(q.fall or 0) * k, 0)
end

local rigs = {} -- [name] = { next = 1, { layers, ticket, size }, ... }: a few of each kind, they take turns
local function build(name, on)
	local rig = { layers = {}, ticket = 0, new = true }
	local mid = on or place()
	for _, q in ipairs(List.world[name]) do
		if q.pic then
			local holder = q.box and place(V(q.box[1], q.box[2], q.box[3])) or Ui.make("Attachment", mid, { Name = "At" })
			for _, c in q.colors or { q.color or "white" } do
				local e = emitter(q, c)
				e.Parent = holder
				table.insert(rig.layers, { q = q, e = e, holder = holder, color = c })
			end
		else table.insert(rig.layers, { q = q, holder = mid }) end
	end
	rig.mid = mid
	table.sort(rig.layers, function(a, b) return (a.q.t or 0) < (b.q.t or 0) end)
	return rig
end
local function set(rig, at, k, o) -- to its place, in its size and its color
	local low = (o.floor or at.Y) - at.Y
	if at ~= rig.mid.CFrame then rig.mid.CFrame = at end
	for _, x in rig.layers do
		local q = x.q
		local off = q.at and V(q.at[1], q.at[2], q.at[3]) * k or Vector3.zero
		if q.ground then off = V(off.X, low + (q.at and q.at[2] or 0.1), off.Z) end
		if x.holder:IsA("Attachment") then x.holder.Position = off elseif x.holder ~= rig.mid then x.holder.CFrame, x.holder.Size = at * CFrame.new(off), V(q.box[1], q.box[2], q.box[3]) * k end
		if x.e and rig.size ~= k then scale(x.e, q, k) end
		if x.e and rig.color ~= o.color then x.e.Color = tint(x.color, o.color) end
	end
	rig.size, rig.color = k, o.color
end

local dazzled = 0 -- when the whole picture became lighter the last time
local function dazzle(much) -- a little lighter for a moment, never more than twice in one second
	if os.clock() - dazzled < 0.5 then return end
	dazzled = os.clock()
	local c = Ui.make("ColorCorrectionEffect", Lighting, { Name = "FxFlash", Brightness = math.min(much, 0.12), Contrast = 0.05 })
	Ui.tween(c, 0.35, { Brightness = 0, Contrast = 0 })
	Debris:AddItem(c, 0.4)
end
local function shine(q, holder, k, color)
	local l = Ui.make("PointLight", holder, { Color = one(q.light[3], color), Range = math.min(q.light[1] * k, 60), Brightness = q.light[2], Shadows = false })
	Ui.tween(l, q.life, { Brightness = 0 }, "Quad", "In")
	Debris:AddItem(l, q.life + 0.05)
end

function Vfx.play(name, at, o)
	local list = List.world[name]
	if not list then return end
	o = o or {}
	at = typeof(at) == "Vector3" and CFrame.new(at) or at
	local cam = workspace.CurrentCamera
	if cam and (cam.CFrame.Position - at.Position).Magnitude > (list.far or LIMIT.far) then return end
	local weakly = weak()
	local much, full = part(weakly), Vfx.busy() / (weakly and LIMIT.phone or LIMIT.most)
	if full > 1.5 and not list.always then return end -- nobody could see it any more
	local mine = rigs[name]
	if not mine then mine = { next = 0 }; rigs[name] = mine end
	mine.next = mine.next % (list.rigs or 2) + 1
	local rig = mine[mine.next]
	if not rig or not rig.mid.Parent then rig = build(name); mine[mine.next] = rig end
	rig.ticket += 1
	local ticket = rig.ticket
	local most = full > 1 and not list.always and 2 or #rig.layers -- the air is full: only the first two layers, they say what it is
	set(rig, at, o.size or 1, o)
	local sum, long = 0, 0
	for i, x in rig.layers do if i <= most and x.e and wanted(x.q, weakly) then sum += math.ceil((x.q.n or 1) * much); long = math.max(long, (x.q.t or 0) + last(x.q)) end end
	table.insert(flying, { os.clock() + long * 0.7, sum })
	task.spawn(function()
		local since = os.clock() + (rig.new and 0.03 or 0) -- in the moment when they are made they do not listen yet
		rig.new = nil
		for i, x in rig.layers do
			if i > most then return end
			local q = x.q
			local wait = since + (q.t or 0) - os.clock()
			if wait > 0.004 then task.wait(wait) end
			if rig.ticket ~= ticket then return end -- used again already
			if not wanted(q, weakly) then continue end
			if x.e then x.e:Emit(math.max(math.round((q.n or 1) * much), 1))
			elseif q.light and not weakly then shine(q, rig.mid, o.size or 1, o.color)
			elseif q.screen then dazzle(q.screen)
			elseif q.kick then Vfx.kick(q.kick) end
		end
	end)
end

function Vfx.loop(name, at, o)
	o = o or {}
	local on = typeof(at) == "Instance" and at or nil
	local rig, weakly = build(name, on), weak()
	set(rig, on and on.CFrame or typeof(at) == "Vector3" and CFrame.new(at) or at, o.size or 1, o)
	for _, x in rig.layers do
		if x.e and wanted(x.q, weakly) then x.e.Rate, x.e.LockedToPart, x.e.Enabled = (x.q.rate or 1) * (weakly and LIMIT.weak or 1), x.q.locked == true, true end
	end
	return function()
		for _, x in rig.layers do
			if x.e then x.e.Enabled = false end
			Debris:AddItem(x.holder, 3)
		end
		if not on then Debris:AddItem(rig.mid, 3) end
	end
end

---------------------------------------------------------------- on the screen
-- ParticleEmitter2D would be the thing for it, but its Emit does nothing yet (tested 2026-12-29, only a steady stream works). So the pieces are pictures, and this moves them.
local CELL = 256 -- one of the 16 small pictures
local pieces, mover = {}, nil
local function value(keys, t) -- of a NumberSequence at this moment
	for i = 2, #keys do
		local a, b = keys[i - 1], keys[i]
		if t <= b.Time then return a.Value + (b.Value - a.Value) * (t - a.Time) / math.max(b.Time - a.Time, 1e-4) end
	end
	return keys[#keys].Value
end
local function shade(keys, t)
	for i = 2, #keys do
		local a, b = keys[i - 1], keys[i]
		if t <= b.Time then return a.Value:Lerp(b.Value, (t - a.Time) / math.max(b.Time - a.Time, 1e-4)) end
	end
	return keys[#keys].Value
end
local function frame(n) return Vector2.new(n % 4, n // 4) * CELL end
local function move(dt)
	dt = math.min(dt, 0.1)
	for i = #pieces, 1, -1 do
		local p = pieces[i]
		p.age += dt
		local t = p.age / p.life
		if t >= 1 or not p.x.Parent then
			p.x:Destroy()
			p.of.left -= 1
			if p.of.left == 0 then p.of.holder:Destroy() end
			pieces[i] = pieces[#pieces]
			pieces[#pieces] = nil
		elseif t >= 0 then
			local slow = math.exp(-p.drag * dt)
			p.vx, p.vy = p.vx * slow, p.vy * slow + p.fall * dt
			p.px += p.vx * dt
			p.py += p.vy * dt
			p.turn += p.spin * dt
			local d = value(p.size, t) * p.big
			local x = p.x
			x.Position, x.Size = UDim2.new(0.5, p.px, 0.5, p.py), UDim2.fromOffset(d, d)
			x.Rotation = p.streak and math.deg(math.atan2(p.vx, -p.vy)) or p.turn
			x.ImageTransparency = value(p.clear, t)
			if p.changes then x.ImageColor3 = shade(p.color, t) end
			if p.film then x.ImageRectOffset = frame(p.film == "once" and math.min(t * 16, 15) // 1 or (p.first + p.age * p.pace) // 1 % 16) end
			x.Visible = true
		end
	end
	if #pieces == 0 and mover then mover:Disconnect(); mover = nil end
end
local rnd = Random.new()
function Vfx.screen(root, name, at, o)
	local list = List.screen[name]
	if not list or not root then return end
	o = o or {}
	local k, weakly = o.size or 1, weak()
	local much = part(weakly)
	local holder = Ui.make("Frame", root, { Name = "Vfx", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Position = at or UDim2.fromScale(0.5, 0.5), Size = UDim2.fromOffset(2, 2), ZIndex = o.z or 5 })
	local of = { holder = holder, left = 0 }
	for i, q in ipairs(list) do
		if not wanted(q, weakly) then continue end
		local size, see, off, box = curve(q.size, k).Keypoints, clear(q.clear).Keypoints, q.at or { 0, 0 }, q.box or { 0, 0 }
		for _, c in q.colors or { q.color or "white" } do
			local color = tint(c, o.color).Keypoints
			for _ = 1, math.max(math.round((q.n or 1) * much), 1) do
				local life = type(q.life) == "table" and rnd:NextNumber(q.life[1], q.life[2]) or q.life
				local speed = q.speed and rnd:NextNumber(q.speed[1], q.speed[2]) * k or 0
				local way = math.rad((q.angle or 0) + rnd:NextNumber(-0.5, 0.5) * (q.wide or 360))
				local x = Ui.make("ImageLabel", holder, { Name = q.job or "Layer", BackgroundTransparency = 1, AnchorPoint = Vector2.new(0.5, 0.5), Image = picture(q.pic), ImageColor3 = color[1].Value, ZIndex = i, Visible = false })
				if q.film then x.ImageRectSize = Vector2.one * CELL end
				of.left += 1
				table.insert(pieces, {
					of = of, x = x, age = -(q.t or 0), life = life, size = size, clear = see, color = color, big = 1 + rnd:NextNumber(-1, 1) * vary(q),
					px = (off[1] + rnd:NextNumber(-0.5, 0.5) * box[1]) * k, py = (off[2] + rnd:NextNumber(-0.5, 0.5) * box[2]) * k,
					vx = math.sin(way) * speed, vy = -math.cos(way) * speed, drag = q.drag or 0, fall = (q.fall or 0) * k,
					turn = q.turn == false and 0 or rnd:NextNumber(0, 360), spin = rnd:NextNumber(-1, 1) * (q.spin or 0), streak = q.streak ~= nil, changes = color[1].Value ~= color[#color].Value,
					film = q.film, first = rnd:NextInteger(0, 15), pace = rnd:NextNumber(14, 30),
				})
			end
		end
	end
	if of.left == 0 then holder:Destroy(); return end
	mover = mover or RunService.PreRender:Connect(move)
	return holder
end

---------------------------------------------------------------- the picture shakes
local trauma, since = 0, 0
local function left() return math.max(trauma - (os.clock() - since) * LIMIT.calms, 0) end
function Vfx.kick(n)
	if Ui.calm() then return end
	trauma, since = math.min(left() + n, 1), os.clock()
end
function Vfx.jolt()
	local s = left() ^ 2 -- strong at first, then it is over quickly
	if s <= 0 then return CFrame.identity end
	local t = os.clock() * 17
	local a, b, c = math.noise(t, 1.5), math.noise(t, 7.5), math.noise(t, 13.5)
	return CFrame.new(a * s * 2.4, b * s * 2.4, 0) * CFrame.Angles(0, 0, c * s * 0.07)
end

local WARM, TINY = 8, 0.02 -- seconds after he has come, and studs
function Vfx.load() -- a picture is fetched when it is drawn for the first time. So each of them is drawn once now, tiny and almost clear, right before his eyes: later no star is late, and no lightning is a white wall
	local had, all = {}, { List.PICTURES.Bolt }
	local p = place(Vector3.one * 0.1)
	p.Name = "Warm"
	for _, lists in { List.world, List.screen } do
		for _, list in lists do
			for _, q in ipairs(list) do
				if q.pic and not had[q.pic] then
					had[q.pic] = true
					local e = emitter({ pic = q.pic, life = 0.3, clear = { 0.97, 0.9 } }, "white")
					e.Size, e.Rate, e.Enabled, e.Parent = NumberSequence.new(TINY), 4, true, p
					table.insert(all, e.Texture)
				end
			end
		end
	end
	Ui.make("Beam", p, { Attachment0 = Ui.make("Attachment", p, {}), Attachment1 = Ui.make("Attachment", p, { Position = V(0, TINY, 0) }), Width0 = TINY, Width1 = TINY, Texture = List.PICTURES.Bolt, FaceCamera = true, Transparency = NumberSequence.new(0.97) })
	task.spawn(function() pcall(ContentProvider.PreloadAsync, ContentProvider, all) end)
	task.spawn(function()
		local t0 = os.clock()
		while os.clock() - t0 < WARM do
			local cam = workspace.CurrentCamera
			if cam then p.CFrame = cam.CFrame * CFrame.new(0, 0, -3) end
			RunService.PreRender:Wait()
		end
		for _, e in p:GetChildren() do if e:IsA("ParticleEmitter") then e.Enabled = false end end
		p.CFrame = CFrame.new(0, -60, 0) -- it stays, and the pictures stay with it
	end)
end
Vfx.start = Vfx.load
function Vfx.has(id) return ContentProvider:GetAssetFetchStatus(id) == Enum.AssetFetchStatus.Success end -- is this picture here?

return Vfx
