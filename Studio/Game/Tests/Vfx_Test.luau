-- the effects: the rules of VfxList are kept by every one of them, all of them can be played, nothing is left behind, and a weak device gets less
local Client = game:GetService("StarterPlayer").StarterPlayerScripts.Game
local Config = require(game:GetService("ReplicatedStorage").Game.Config)

return function(t)
	local Ui, Vfx, List, Fx = require(Client.Ui), require(Client.Vfx), require(Client.VfxList), require(Client.Fx)
	local home, calm, phone = Ui.home, Ui.calm, Ui.phone
	Ui.home = Instance.new("Folder", workspace.GameTest)
	local root = Ui.layer("Effects", 1)
	local eye = workspace.CurrentCamera.CFrame.Position
	local HERE = eye + Vector3.new(0, 400, 0) -- nobody sees it, but with far = 1000 it is near enough
	local far = {}
	for name, list in List.world do far[name] = list.far; list.far = 1000 end
	local function ends(q) return (q.t or 0) + (type(q.life) == "table" and q.life[2] or q.life or 0) end
	local function rigs() local f, n = workspace:FindFirstChild("GameVfx"), 0; for _, x in f and f:GetChildren() or {} do if x.Name == "Vfx" then n += 1 end end return n end
	local function pieces(holder, moving) local n = 0; for _, x in holder and holder:GetChildren() or {} do if not moving or x.Name == moving then n += 1 end end return n end
	local LOOP = { aura = true, tail = true }
	local FOOD = { tomato = true, egg = true, pie = true }

	t.test("the rules: the flash is short, there is something dark behind the light, and the layers do not end together", function()
		for kind, all in { world = List.world, screen = List.screen } do
			for name, list in all do
				local has, times, n = {}, {}, 0
				for i, q in ipairs(list) do
					local at = kind .. " " .. name .. " " .. i
					if not q.pic then t.ok(q.light or q.screen or q.kick, at .. " is nothing"); continue end
					has[q.job] = true
					t.ok(List.PICTURES[q.pic] or Ui.PICTURES[q.pic] or Ui.ICONS[q.pic], at .. ": no picture " .. q.pic)
					t.ok(type(q.job) == "string" and q.size and q.life, at .. " has no job, size or life")
					t.ok((q.glow or 0) <= 1 and (q.bright or 1) <= 2, at .. " is too bright")
					if q.job == "flash" then t.ok(q.life <= 0.2, at .. ": the flash is too long") end
					if FOOD[name] then t.ok((q.glow or 0) == 0, at .. ": food does not shine") end
					times[math.floor(ends(q) * 10)] = true
					n += (q.n or 1) * (q.colors and #q.colors or 1)
				end
				if has.flash and kind == "world" and name ~= "launch" then t.ok(has.dark, name .. ": nothing dark behind the light, by day nobody sees it") end
				local many = 0; for _ in times do many += 1 end
				if #list >= 6 and not LOOP[name] then t.ok(many >= 4, name .. ": too much goes away at the same moment") end
				t.ok(n <= Config.VFX.phone, name .. ": " .. n .. " pieces at once")
			end
		end
	end)
	t.test("every effect can be played, small and big, with a color and with a floor", function()
		for name in List.world do if not LOOP[name] then Vfx.play(name, HERE, { size = 0.5, color = "red", floor = HERE.Y - 3 }); Vfx.play(name, CFrame.new(HERE), { size = 2 }) end end
		task.wait(0.3)
		for name in LOOP do local stop = Vfx.loop(name, HERE, { color = "Mythic", size = 1.5 }); task.wait(); stop() end
		Vfx.play("there is nothing like that", HERE); t.no(Vfx.screen(root, "nor that"))
		for name in Fx.names do Fx.play(name, HERE, 1); Fx.play(name, HERE, 2, true) end
		task.wait(0.2)
	end)
	t.test("a hundred tomatoes in a row: the same few parts all the time, and in the end hardly any new pieces", function()
		for _ = 1, 12 do Vfx.play("tomato", HERE) end
		local before = rigs()
		for _ = 1, 100 do Vfx.play("tomato", HERE) end
		t.equal(rigs(), before)
		t.ok(Vfx.busy() < Config.VFX.most * 1.6, Vfx.busy())
	end)
	t.test("from far away nothing is made", function()
		List.world.sale.far = 120
		local before = Vfx.busy(); Vfx.play("sale", HERE); t.ok(Vfx.busy() <= before)
		List.world.sale.far = 1000
	end)
	t.test("on the screen: it comes, it moves, and nothing is left of it", function()
		repeat task.wait(0.1) until Vfx.busy() < 20
		for name in List.screen do
			local holder = Vfx.screen(root, name, UDim2.fromScale(0.5, 0.5), { color = "fake", size = 1.2 })
			t.ok(pieces(holder) > 3, name)
		end
		local t0 = os.clock()
		repeat task.wait(0.1) until not root:FindFirstChild("Vfx") or os.clock() - t0 > 8
		t.no(root:FindFirstChild("Vfx"))
	end)
	t.test("a phone gets less, and Reduce Motion lets nothing fly", function()
		repeat task.wait(0.1) until Vfx.busy() < 20
		local many = pieces(Vfx.screen(root, "party"))
		Ui.phone = true
		local few = pieces(Vfx.screen(root, "party"))
		t.ok(few < many * 0.7, many .. " and on a phone " .. few)
		Ui.phone = phone
		function Ui.calm() return true end
		local still = Vfx.screen(root, "stamp", nil, { color = "fake" })
		t.ok(pieces(still) > 0); t.equal(pieces(still, "chunks") + pieces(still, "dust") + pieces(still, "flash"), 0)
		t.equal(pieces(Vfx.screen(root, "party"), "confetti"), 0)
		Vfx.kick(1); t.equal(Vfx.jolt(), CFrame.identity)
		Ui.calm = calm
	end)
	t.test("the picture shakes hard at first, and soon it stands still again", function()
		Vfx.kick(1)
		local most = 0
		for _ = 1, 6 do most = math.max(most, Vfx.jolt().Position.Magnitude); task.wait() end
		t.ok(most > 0.02, most)
		task.wait(1 / Config.VFX.calms + 0.1)
		t.equal(Vfx.jolt(), CFrame.identity)
	end)

	for name, n in far do List.world[name].far = n end
	Ui.home, Ui.calm, Ui.phone = home, calm, phone
	local f = workspace:FindFirstChild("GameVfx"); if f then f:Destroy() end
end
