--[[
	REAL OR FAKE - the auction stage, alive on this device: both screens, the two giant stamps, the computer bidders at their stands,
	the camera while the stamp falls, the bought effect of the seller, and the signs with everybody's call. Shows State.lot of the big auction. Decides nothing.

	Stage.start()
	Stage.words(lot, hit, left) -> big, small, big, small      what stands on the left and on the right screen. hit = the stamp has fallen, left = seconds
	The truth comes from the server, then it takes Config.LOT.FALL seconds until the stamp hits the table. AuctionScreen waits just as long with its words.
]]
local CollectionService = game:GetService("CollectionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Game = ReplicatedStorage:WaitForChild("Game")
local Config, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Tools = require(ReplicatedStorage:WaitForChild("MarketTools"))
local Ui, State, Inspector, View, Fx, Vfx = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Inspector), require(script.Parent.View), require(script.Parent.Fx), require(script.Parent.Vfx)
local Stage = {}

local FALL, CROWD, LOT = Config.LOT.FALL, Config.LOT.CROWD, Config.LOT
local SWISH, EARLY = 0.42, 0.04 -- seconds before the hit: the air in front of the stamp, it is silent again when he hits. The hit itself: a loudspeaker is always a little late, and too late is worse than too early
local TABLE, FLOOR = Vector3.new(0, 9, -112), 5.8 -- where the item stands, and the round floor under it
local SHINES = { Legendary = true, Mythic = true }
local FAR = 230 -- studs: from further away nobody sees the show
local STAY, BACK = 2.3, 0.8 -- seconds: the stamp rests on the item, and flies home
local ASIDE = CFrame.new(0, 11.5, 2) -- so far the other stamp goes up meanwhile: out of the picture of the stage camera, and in front of the big letters
local BESIDE = 0.72 -- so much of the small line under the left screen can be seen beside the rooster. Only for those who take part: they look through the camera of the stage
local A = CFrame.Angles
local sin, cos, abs, clamp, rad = math.sin, math.cos, math.abs, math.clamp, math.rad

local moves = Tools.mover()
local lot -- of the big auction, nil = nothing is going on
local hitAt, felt, boom -- when the stamp of this lot hits. felt = it has hit already, boom = it could be heard already
local wobble -- since when both stamps shake

local function at(...) -- a thing of the map, if it has been streamed in
	local x = workspace:FindFirstChild("Map")
	for _, name in { ... } do x = x and x:FindFirstChild(name) end
	return x
end
local function stage(...) return at("Stage", "Auction stage", ...) end
local function near() return (workspace.CurrentCamera.CFrame.Position - TABLE).Magnitude < FAR end
local function smooth(k) k = clamp(k, 0, 1); return k * k * (3 - 2 * k) end

---------------------------------------------------------------- the two screens. The big word has room for about 7 letters, and the small line stands BELOW it: "$75 / SOLD!", never "FAKE! / IT IS"
local own = false -- we wrote on them
local function write(screen, part, text, wide) -- wide = so much of its plate the text may use, from the left
	local x = stage(screen, part)
	local label = x and x:FindFirstChildWhichIsA("TextLabel", true)
	if not label then return end
	if label.Text ~= text then label.Text = text end
	if wide and label.Size.X.Scale ~= wide then label.Size = UDim2.fromScale(wide, 1) end
end
local function short(name) -- the first 12 letters of a name. Some letters are more than one byte long, they must not be cut in the middle
	local n = utf8.len(name)
	return n and n > 12 and string.sub(name, 1, utf8.offset(name, 13) - 1) or name
end
function Stage.words(lot, hit, left)
	local item, top = lot.special and "SPECIAL!" or "ITEM " .. lot.n .. "/" .. lot.of, lot.top and Rules.money(lot.top) or "$ ?"
	if lot.stage == "wait" then return left, "TAKE PART!", "$ ?", "WHO IS IN?" -- it begins with the first player who comes. When the time is over and nobody is there it is cancelled
	elseif lot.stage == "inspect" then return left, item, lot.calls .. "/" .. lot.callers, "CALLS"
	elseif lot.stage == "thief" then
		local q = lot.thief or {}
		return q.done == "hit" and "GOT IT!" or q.done and "OH NO!" or "HIT IT!", "PIGEON!", (q.hits or 0) .. "/" .. (q.need or 0), "HITS"
	elseif lot.stage == "bid" then
		local n = lot.top and tonumber(left) or 99 -- the hammer
		return left, n <= math.ceil(LOT.TWICE) and "TWICE!" or n <= math.ceil(LOT.ONCE) and "GOING ONCE!" or item, top, lot.topName and (type(lot.topId) == "string" and "BOT " or "") .. string.upper(short(lot.topName)) or "FIRST BID" -- a computer has a text as id
	elseif lot.ran then return "NO SALE", item, "BYE!", lot.ran == "bidder" and "BIDDER LEFT" or "SELLER LEFT"
	elseif not hit then return "REAL?", "OR FAKE?", top, "TOP BID" end
	local truth = lot.truth == "fake" and "FAKE!" or "REAL!"
	if lot.busted then return truth, "STAMPED!", "BUSTED", "NOBODY PAYS" end -- a short word: the rooster's head hides the end of a long line
	return truth, "STAMPED!", lot.price and Rules.money(lot.price) or "$0", lot.price and "SOLD!" or "NO BIDS"
end
local function screens()
	if not lot then
		if own then -- the show is over. From the next day on the left one belongs to MarketLife again
			own = false
			write("LotScreen", "Body", "OVER!"); write("LotScreen", "Title", "SEE YOU SOON!", 1); write("BidScreen", "Body", "$ ?"); write("BidScreen", "Title", "TOP BID")
		end
		return
	end
	own = true
	local a, b, c, d = Stage.words(lot, felt, tostring(math.ceil(math.max(lot.ends - State.now(), 0))))
	write("LotScreen", "Body", a); write("LotScreen", "Title", b, State.lotMe and State.lotMe.run == "big" and BESIDE or 1); write("BidScreen", "Body", c); write("BidScreen", "Title", d)
end

local covered
local function cover() -- the covered thing on the table goes away as long as real ones stand there
	local gone = lot ~= nil and lot.stage ~= "wait"
	if not gone and not covered then return end
	covered = gone
	for _, m in CollectionService:GetTagged("MysteryItem") do
		for _, p in m:GetDescendants() do if p:IsA("BasePart") then p.LocalTransparencyModifier = gone and 1 or 0 end end
	end
end

---------------------------------------------------------------- the stamps
local stamps = {} -- REAL, FAKE -> { rig, lift = pivot above the printing face }
local function load()
	for _, word in { "REAL", "FAKE" } do
		local m, home = stage("Stamps", "Stamp_" .. word), stage("StampHome_" .. word)
		if m and home and m.PrimaryPart then
			local r = Tools.rig(m)
			stamps[word] = { rig = r, home = r.home, lift = r.home.Position.Y - home.Position.Y }
		else stamps[word] = nil end
	end
end
local function top() -- how high the item stands, there the stamp stops
	local w = workspace:FindFirstChild("GameWorld")
	local m = w and w:FindFirstChild("Stage") and w.Stage:FindFirstChild("Lot")
	if not m or not m:FindFirstChildWhichIsA("BasePart", true) then return 13 end
	local cf, size = m:GetBoundingBox()
	return clamp(cf.Position.Y + size.Y / 2, 10, 13)
end

local function hit()
	felt = true
	if not near() then return end
	local real = lot.truth ~= "fake"
	Vfx.play(real and "real" or "fake", TABLE + Vector3.new(0, 2, 0), { floor = FLOOR }) -- it also shakes the picture (camera)
	if lot.fx then Fx.play(lot.fx, TABLE + Vector3.new(0, 3, 0)) end -- the seller has bought this show
	local mine = State.lotMe
	task.delay(CROWD, Ui.sound, Rules.crowd(lot, mine), { at = TABLE })
	screens()
end

local shines -- { key, stop }: light round the rarest things as long as they stand there. Everybody knows their level already, it says nothing about real or fake
local function shine()
	local key = lot and near() and SHINES[lot.level] and lot.level and lot.stage ~= "wait" and lot.stage ~= "reveal" and lot.n .. lot.level or nil
	if shines and shines.key ~= key then shines.stop(); shines = nil end
	if key and not shines then shines = { key = key, stop = Vfx.loop("aura", TABLE + Vector3.new(0, 3, 0), { size = 1.7, color = lot.level }) } end
end

function Stage.aside(since) -- like a pair of scales: one stamp falls, the other one flies up and makes room. 0 = at home, 1 = quite up. since = seconds since the hit
	return since < 0 and smooth((since + FALL) / FALL) or 1 - smooth((since - STAY) / BACK)
end
local home = true -- both hang quietly on their rail
local function stampStep(t)
	local word = lot and lot.truth and hitAt and (lot.truth == "fake" and "FAKE" or "REAL")
	local shake = wobble and clamp((t - wobble) / 2.4, 0.15, 1) or 0
	if hitAt then shake = clamp(1 - (t - hitAt + FALL) * 5, 0, 1) end -- the other one calms down
	if shake <= 0 and (not hitAt or t > hitAt + STAY + BACK) then
		if not home then home = true; for _, s in stamps do moves.place(s.rig, s.home) end; moves.flush() end
		return
	end
	if home then home = false; load() end
	for name, s in stamps do
		local side = name == "REAL" and 0 or 1.7
		local cf = s.home * CFrame.new(0, sin(t * 7 + side) * 0.35 * shake, 0) * A(0, 0, sin(t * 26 + side) * 0.055 * shake)
		if name == word then
			local since, y = t - hitAt, s.goal or 13
			local low = CFrame.new(TABLE.X, y + s.lift, TABLE.Z) * s.home.Rotation
			local high = low * CFrame.new(0, 10, 1.5) * A(rad(-14), 0, 0)
			if since < -0.2 then cf = cf:Lerp(high, smooth((since + FALL) / (FALL - 0.2)))
			elseif since < 0 then cf = high:Lerp(low, ((since + 0.2) / 0.2) ^ 2)
			elseif since < STAY then
				local k = since / 0.34
				cf = low * CFrame.new(0, k < 1 and sin(k * math.pi) * 0.9 or 0, 0) -- one little hop
			else cf = low:Lerp(s.home, smooth((since - STAY) / BACK)) * CFrame.new(0, sin(clamp((since - STAY) / BACK, 0, 1) * math.pi) * 3, 0) end
		elseif word then cf *= CFrame.identity:Lerp(ASIDE, Stage.aside(t - hitAt)) end
		moves.place(s.rig, cf)
	end
	moves.flush()
end

---------------------------------------------------------------- the camera. Who takes part looks at the table whenever no item floats in front of him
local eye
local function camera(t)
	local mine = State.lotMe
	local on = lot ~= nil and mine ~= nil and mine.run == "big" and lot.stage ~= "wait" and not Inspector.now
	local cam, spot = workspace.CurrentCamera, on and stage("AuctionCam")
	if not spot then
		if eye then
			eye = nil
			if not Inspector.now then cam.CameraType, cam.FieldOfView = Enum.CameraType.Custom, 70 end
			View.again()
		end
		return
	end
	if not eye then eye = { t = t, from = cam.CFrame, fov = cam.FieldOfView } end
	if cam.CameraType ~= Enum.CameraType.Scriptable then cam.CameraType = Enum.CameraType.Scriptable end
	local k = 1 - (1 - clamp((t - eye.t) / 0.6, 0, 1)) ^ 3
	local fov = 56
	if lot.stage == "reveal" and not Ui.calm() then -- closer and closer until it falls
		if hitAt and t >= hitAt then fov = 44 + 10 * smooth((t - hitAt) / 0.5) else fov = 56 - 12 * smooth((t - (wobble or t)) / (Config.LOT.STAMP + FALL)) end
	end
	cam.FieldOfView = eye.fov + (fov - eye.fov) * k
	cam.CFrame = eye.from:Lerp(spot.CFrame, k) * Vfx.jolt()
	cam.Focus = CFrame.new(TABLE)
end

---------------------------------------------------------------- computer bidders, and what everybody called
local folk, signs = {}, {}
local DESK = 9 -- the place of the host, up on the stage (Server/Auction)
local function spotOf(p) return p.spot == DESK and stage("Host desk", "HostSpot") or p.spot and at("Yard", "Auction yard", "Bid stand " .. p.spot, "BidSpot_" .. p.spot) end
local function crowd()
	local want = {}
	if lot and near() then
		for _, p in lot.people do if p.look and p.spot then want[p.id] = p end end
	end
	for id, f in folk do
		if not want[id] or want[id].spot ~= f.spot then f.model:Destroy(); folk[id] = nil end
	end
	local assets = ReplicatedStorage:FindFirstChild("GameAssets")
	for id, p in want do
		local spot = not folk[id] and spotOf(p)
		local pattern = spot and assets and assets.Figures:FindFirstChild(p.look)
		if pattern then
			local m = pattern:Clone()
			local f = { model = m, spot = p.spot, base = spot.CFrame, limbs = {}, seed = p.spot * 1.7, came = os.clock(), up = -9 }
			local base = m:GetPivot()
			for _, c in m:GetChildren() do
				if c:IsA("Model") then local r = Tools.rig(c); r.joint = base:ToObjectSpace(r.home); f.limbs[c.Name] = r end
			end
			m.Parent = workspace:FindFirstChild("GameFolk")
			folk[id] = f
		end
	end
end
local function folkStep(t)
	for id, f in folk do
		local right = felt and lot and lot.said and lot.said[id] and (lot.said[id] == "fake") == (lot.truth == "fake")
		local wrong = felt and lot and lot.said and lot.said[id] and not right
		local since = hitAt and t - hitAt or 99
		local hop, arm, shake = 0, 0, 0
		if t - f.up < 1.3 then arm = math.min((t - f.up) / 0.15, 1); hop = abs(sin((t - f.up) * 7)) * 0.5 end -- a bid
		if right and since < 2.6 then arm = 1; hop = abs(sin(t * 8 + f.seed)) * 0.9 end
		if wrong and since < 1.8 then shake = sin(since * 17) * 0.45 end
		local new = t - f.came
		if new < 0.5 then hop += sin(new / 0.5 * math.pi) * 1.6 end
		local base = f.base * CFrame.new(0, hop, 0)
		local function pose(name, x, y, z) local r = f.limbs[name]; if r then moves.place(r, base * r.joint * A(0, y or 0, 0) * A(x or 0, 0, z or 0)) end end
		pose("Body"); pose("LegL"); pose("LegR")
		pose("Head", 0.05 * sin(t * 1.4 + f.seed) + (wrong and since < 1.8 and -0.2 or 0), sin(t * 0.7 + f.seed) * 0.3 + shake, 0)
		pose("ArmL", 0, 0, 0.07 + (right and since < 2.6 and 1 or 0) * (2.5 + 0.2 * sin(t * 15)))
		pose("ArmR", 0, 0, -0.07 - arm * (2.6 + 0.15 * sin(t * 18)))
	end
	moves.flush()
end

local function sign(id, spot, icon, text, color) -- floats over a bid stand
	local old = signs[id]
	if old and old.text == text and old.gui.Parent then return end
	if old then old.gui:Destroy() end
	local g = Ui.make("BillboardGui", nil, { Name = "Call", Adornee = spot, Size = UDim2.new(5.4, 26, 2, 10), StudsOffsetWorldSpace = Vector3.new(0, 9, 0), AlwaysOnTop = true, LightInfluence = 0, MaxDistance = 150, ResetOnSpawn = false })
	local f = Ui.make("Frame", g, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Ui.color(color) })
	Ui.make("UICorner", f, { CornerRadius = UDim.new(0.25, 0) })
	Ui.make("UIStroke", f, { Color = Ui.C.ink, StrokeSizingMode = Enum.StrokeSizingMode.ScaledSize, Thickness = 0.06 })
	Ui.icon(f, icon, { at = UDim2.fromScale(0.02, 0.06), box = UDim2.fromScale(0.36, 0.88) })
	local label = Ui.make("TextLabel", f, { BackgroundTransparency = 1, Position = UDim2.fromScale(0.36, 0.14), Size = UDim2.fromScale(0.6, 0.72), FontFace = Ui.FONT.ui, Text = text, TextScaled = true, TextColor3 = Ui.C.white })
	Ui.make("UIStroke", label, { Color = Ui.C.ink, StrokeSizingMode = Enum.StrokeSizingMode.ScaledSize, Thickness = 0.07 })
	g.Parent = Ui.home or game:GetService("Players").LocalPlayer:WaitForChild("PlayerGui")
	signs[id] = { gui = g, text = text }
	Ui.pop(f, 0.4)
end
local function calls()
	local want = {}
	for _, p in lot and lot.people or {} do
		local spot = spotOf(p)
		if spot and lot.stage == "bid" and lot.topId == p.id then want[p.id] = true; sign(p.id, spot, "crown", Rules.money(lot.top), p.gold and "gold" or "purple") -- golden bids: Gold Card
		elseif spot and felt and lot.said and lot.said[tostring(p.id)] then -- on its way from the server a number that is a key becomes a text
			local fake = lot.said[tostring(p.id)] == "fake"
			want[p.id] = true
			sign(p.id, spot, fake and "cross" or "check", fake and "FAKE" or "REAL", fake and "fake" or "real")
		end
	end
	for id, s in signs do if not want[id] then s.gui:Destroy(); signs[id] = nil end end
end

---------------------------------------------------------------- news of the auction
local key, before
local function host(word) workspace:SetAttribute("HostSays", word) end -- only on this device. Scripts/MarketFolk makes words out of it, and the rooster swings his gavel
local said -- the last thing he has said: once, twice
local function hammer() -- at the end of the bids
	local left = lot and lot.stage == "bid" and lot.top and lot.ends - State.now() or 99
	local word = left <= LOT.TWICE and "TWICE" or left <= LOT.ONCE and "ONCE" or nil
	if word ~= said then said = word; if word then host(word) end end
end
local function news(v)
	local old = lot
	lot = v and v.run == "big" and v.stage ~= "over" and v or nil
	local now = lot and lot.n .. lot.stage
	local t = os.clock()
	if not lot or key ~= now then
		if not lot or lot.stage ~= "reveal" then wobble, hitAt, felt, boom = nil, nil, nil, nil; for _, s in stamps do s.goal = nil end end
		if lot and lot.stage == "reveal" and not lot.truth and not lot.ran then wobble = t end
		if lot and lot.stage == "inspect" and old ~= nil and near() then Vfx.play("arrive", TABLE + Vector3.new(0, 3, 0)) end -- the next thing stands on the table
		key = now
	end
	if lot and (lot.truth or lot.ran) then wobble = nil end
	if lot and lot.stage == "reveal" and lot.truth and not hitAt then
		-- somebody who joins afterwards sees the result, but no old show
		local late = State.now() - (lot.ends - Config.LOT.REVEAL + Config.LOT.STAMP)
		if late > 2 then hitAt, felt, boom = t - 60, true, true
		else
			hitAt = t + FALL
			for _, s in stamps do s.goal = top() end
			if near() then task.delay(FALL - SWISH, Ui.sound, "fall", { at = TABLE }) end
		end
	end
	if lot and old and lot.topId ~= before and lot.topId and folk[lot.topId] then folk[lot.topId].up = t end
	before = lot and lot.topId
	if lot and old and lot.stage ~= old.stage and lot.stage == "reveal" and lot.top then host("SOLD") end
	screens(); cover(); crowd(); calls(); shine()
end

function Stage.start()
	State.on("lot", news)
	State.on("lotMe", function() if State.lot then news(State.lot) end end)
	local slow, last = 0, 0
	RunService.PreRender:Connect(function()
		local t = os.clock()
		if hitAt and not boom and t >= hitAt - EARLY and lot then
			boom = true
			if near() then Ui.sound("slam", { at = TABLE, shake = State.lotMe ~= nil }) end -- only the hands of those who take part feel it
		end
		if hitAt and not felt and t >= hitAt and lot then hit(); calls() end
		camera(t)
		if lot == nil and home then
			if t > slow then slow = t + 1; screens(); cover() end
			return
		end
		if t > slow then slow = t + 0.25; screens(); cover(); crowd(); calls(); shine(); hammer() end
		if t - last < 1 / 40 then return end
		last = t
		if near() then stampStep(t); folkStep(t) elseif not home then hitAt, wobble = nil, nil; stampStep(t) end
	end)
end

return Stage
