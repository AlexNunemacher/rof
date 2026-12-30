--[[
	REAL OR FAKE - JOBS: three for today, the big one of the week, the next prize for his job days, and what the special guest of today and of tomorrow brings. All reasons to come back stand in one place.
	There is nothing to collect here: he is paid in the moment a job is done (Server/Jobs). A tap on a job leads to the place where it can be done.

	Screens.open("Jobs")         shows State.me.jobs and State.me.guest
	JobsScreen.parts             job1 .. job3, big
	JobsScreen.words(q) -> "Catch 3 fakes!"      JobsScreen.done() -> so many of the three are done, or nil: the server has said nothing yet
]]
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Config, Rules = require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Hud = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.Hud)
local Jobs = { name = "Jobs", mode = false, parts = {} }
local parts = Jobs.parts
local J, STEPS = Config.JOBS, Config.GUESTS.steps
local EARLY, DAY = 0.3, 86400 -- the press that opened this window must not press a button in it too
local LEFT, GAP, ALL, NOTE = 0.58, 8, 50, 28 -- the column with the jobs, the room between things, the plate under them, the line at the bottom. The three jobs get the rest
local BIG, PRIZE = 0.36, 0.28 -- right: the big job, the next prize. The guest gets the rest
local kinds, paints = {}, {} -- [id] = the job, the paint
for _, group in J.groups do for _, q in group do kinds[q.id] = q end end
for _, q in J.big do kinds[q.id] = kinds[q.id] or q end
for _, q in Config.PAINTS do paints[q.id] = q end
local gui = { rows = {}, steps = {}, dots = {} }
local since = 0
local render

function Jobs.words(q)
	local k = kinds[q.id]
	return k and string.gsub(q.need == 1 and k.one or k.many, "%%d", tostring(q.need)) or ""
end
function Jobs.done()
	local j = State.me.jobs
	if not j or not j.list then return nil end
	local n = 0
	for _, q in j.list do if q.done then n += 1 end end
	return n
end
local function long(seconds) -- 5 days, 7 hours, 12 min
	if seconds >= 2 * DAY then return seconds // DAY .. " days" end
	if seconds >= 7200 then return seconds // 3600 .. " hours" end
	return math.max(seconds // 60, 1) .. " min"
end

---------------------------------------------------------------- a tap leads there
local PLACE = { daily = "daily", stall = "stalls", snack = "tools" }
local function lead(q)
	if os.clock() - since < EARLY or not q or q.done then return end
	Screens.close("Jobs")
	if q.id == "night" or q.id == "calls" or q.id == "send" then
		if State.stage() and q.id ~= "send" then Hud.stand() else Screens.open("Tonight") end
	elseif q.id == "wanted" then Screens.open("Wanted")
	else State.ask("go", { to = PLACE[q.id] or "shop" }) end
end

---------------------------------------------------------------- building
local function job(into, name, o, find) -- one plate with a picture, the words, a bar and what it brings
	o.name, o.color, o.hint = name, "navylight", false
	o.click = function() lead(find()) end
	local b = Ui.button(into, o)
	parts[name] = b
	if name == "big" then -- narrow and high: the bar stands under the words
		Ui.text(b.face, { name = "Title", text = "BIG JOB OF THE WEEK", size = 23, color = "teal", fit = true, at = { 8, 3 }, box = UDim2.new(1, -16, 0, 26), z = 4 })
		b.icon2 = Ui.icon(b.face, "check", { at = UDim2.new(0, 6, 0.5, 12), pin = { 0, 0.5 }, box = { 50, 50 }, z = 4 })
		b.words = Ui.text(b.face, { name = "Words", text = "", size = 24, align = "left", wrap = true, fit = true, line = 0.9, at = { 62, 29 }, box = UDim2.new(1, -70, 1, -29 - 31), z = 4 })
		b.meter = Ui.bar(b.face, { color = "yellow", at = UDim2.new(0, 62, 1, -6), pin = { 0, 1 }, box = UDim2.new(1, -62 - 110, 0, 24), z = 4 })
		b.pays = Ui.text(b.face, { name = "Pays", text = "", size = 26, color = "yellow", fit = true, at = UDim2.new(1, -6, 1, -4), pin = { 1, 1 }, box = { 98, 28 }, z = 4 })
	else
		b.icon2 = Ui.icon(b.face, "check", { at = UDim2.new(0, 6, 0.5, 0), pin = { 0, 0.5 }, box = { 52, 52 }, z = 4 })
		b.words = Ui.text(b.face, { name = "Words", text = "", size = 25, align = "left", wrap = true, fit = true, line = 0.9, at = { 66, 3 }, box = UDim2.new(1, -66 - 136, 1, -6), z = 4 })
		b.pays = Ui.text(b.face, { name = "Pays", text = "", size = 26, color = "yellow", fit = true, at = UDim2.new(1, -8, 0.5, 1), pin = { 1, 1 }, box = { 118, 27 }, z = 4 })
		b.meter = Ui.bar(b.face, { color = "yellow", at = UDim2.new(1, -8, 0.5, 3), pin = { 1, 0 }, box = { 118, 24 }, z = 4 })
	end
	b.count = Ui.text(b.meter.gui, { name = "Count", text = "", size = 21, z = 6 })
	return b
end
local function show(b, q, coins) -- what it says now
	b.words.Text = Jobs.words(q)
	b.icon2.Image = Ui.ICONS[q.done and "check" or kinds[q.id].icon]
	b.meter:set(q.done and 1 or q.n / q.need, q.done and "green" or "yellow")
	b.count.Text = q.done and "DONE!" or q.n .. " OF " .. q.need
	b.pays.Text = "+" .. Rules.short(coins)
	b:set({ color = q.done and "teal" or "navylight" })
end
function Jobs.build(root)
	local panel = Ui.panel(root, { title = "TODAY'S JOBS", icon = "check", color = "green", at = UDim2.new(0.5, 0, 0.5, 14), box = UDim2.new(1, -44, 1, -52), close = function() Screens.close("Jobs") end, also = Enum.KeyCode.J })
	Ui.make("UISizeConstraint", panel.gui, { MaxSize = Vector2.new(980, 488) })
	local left = Ui.box(panel.body, { name = "Left", box = UDim2.new(LEFT, -GAP / 2, 1, 0) })
	for i = 1, #J.groups do
		gui.rows[i] = job(left, "job" .. i, { at = UDim2.new(0, 0, (i - 1) / #J.groups, -(i - 1) * (ALL + NOTE + GAP) / #J.groups), box = UDim2.new(1, 0, 1 / #J.groups, -(ALL + NOTE + GAP) / #J.groups - GAP) }, function() local j = State.me.jobs return j and j.list and j.list[i] end)
	end
	local all = Ui.plate(left, { name = "All", color = "navydark", round = 12, ink = 3, studs = 0.2, at = UDim2.new(0, 0, 1, -NOTE - GAP), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, ALL) })
	gui.all = all
	Ui.icon(all, "gift", { at = UDim2.new(0, 12, 0.5, 0), pin = { 0, 0.5 }, box = { 46, 46 }, z = 2 })
	gui.alltext = Ui.text(all, { name = "AllText", text = "", size = 25, color = "yellow", align = "left", fit = true, at = { 66, 0 }, box = UDim2.new(1, -76, 1, 0), z = 2 })
	gui.note = Ui.text(left, { name = "Note", text = "", size = 23, color = "cream", fit = true, at = UDim2.fromScale(0, 1), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, NOTE) })

	local right = Ui.box(panel.body, { name = "Right", at = UDim2.new(LEFT, GAP / 2, 0, 0), box = UDim2.new(1 - LEFT, -GAP / 2, 1, 0) })
	gui.big = job(right, "big", { box = UDim2.new(1, 0, BIG, -GAP) }, function() local j = State.me.jobs return j and j.big end)
	-- so many job days, and what comes next
	local prize = Ui.plate(right, { name = "Prize", color = "navylight", studs = 0.35, ink = 3.5, at = UDim2.fromScale(0, BIG), box = UDim2.new(1, 0, PRIZE, -GAP) })
	gui.days = Ui.text(prize, { name = "Days", text = "", size = 24, align = "left", fit = true, at = { 12, 3 }, box = UDim2.new(1, -24, 0, 27), z = 2 })
	gui.daybar = Ui.bar(prize, { color = "green", at = UDim2.new(0, 12, 0.5, -11), box = UDim2.new(1, -24, 0, 18), z = 2 })
	gui.next = Ui.text(prize, { name = "Next", text = "", size = 24, color = "yellow", align = "left", fit = true, at = UDim2.new(0, 12, 1, -4), pin = { 0, 1 }, box = UDim2.new(1, -24 - 124, 0, 30), z = 2 })
	for n = 1, 5 do gui.dots[n] = Ui.plate(prize, { name = "Color" .. n, color = "gray", round = 6, ink = 2, shine = false, at = UDim2.new(1, -12 - (5 - n) * 23, 1, -8), pin = { 1, 1 }, box = { 21, 24 }, z = 2 }) end
	-- the special guests
	local guest = Ui.plate(right, { name = "Guest", color = "navylight", studs = 0.35, ink = 3.5, at = UDim2.fromScale(0, BIG + PRIZE), box = UDim2.fromScale(1, 1 - BIG - PRIZE) })
	Ui.text(guest, { text = "SPECIAL GUEST OF THE DAY", size = 23, color = "teal", fit = true, at = { 10, 3 }, box = UDim2.new(1, -20, 0, 26), z = 2 })
	for i, level in STEPS do
		local f = Ui.plate(guest, { name = "Step" .. i, color = level, studs = 0.5, stud = 16, round = 9, ink = 3, at = UDim2.new((i - 0.5) / #STEPS, 0, 0, 32), pin = { 0.5, 0 }, box = UDim2.new(1 / #STEPS, -9, 0, 32), z = 2 })
		gui.steps[i] = { gui = f, check = Ui.icon(f, "check", { at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 }, box = { 34, 34 }, z = 3 }), text = Ui.text(f, { text = tostring(i), size = 24, z = 3 }) }
	end
	gui.who = Ui.text(guest, { name = "Who", text = "", size = 23, color = "cream", wrap = true, fit = true, line = 0.92, at = { 10, 66 }, box = UDim2.new(1, -20, 1, -69), z = 2 })
	for _, key in { "jobs", "guest" } do State.on(key, function() render() end) end
end

---------------------------------------------------------------- show it
local function drawPrize(j)
	local prize = J.prizes[(j.prize or 0) + 1]
	local before = J.prizes[j.prize or 0]
	gui.days.Text = "JOB DAYS: " .. j.days
	gui.daybar:set(prize and math.clamp((j.days - (before and before.at or 0)) / (prize.at - (before and before.at or 0)), 0, 1) or 1, prize and "green" or "gold")
	local paint = prize and prize.paint and paints[prize.paint]
	gui.next.Text = not prize and "You have every prize!" or "Day " .. prize.at .. ": " .. (paint and paint.name or Rules.money(prize.coins))
	for n, dot in gui.dots do
		dot.Visible = paint ~= nil
		if paint then dot.BackgroundColor3 = Color3.fromRGB(table.unpack(paint.colors[n])) end
	end
	gui.next.Size = UDim2.new(1, paint and -24 - 124 or -24, 0, 30)
end
local function drawGuest(g)
	local today = g.day == g.today -- he was here already
	local at = (g.n - (today and 1 or 0)) % #STEPS + 1 -- the guest of today
	for i, x in gui.steps do
		local done = i < at or i == at and today
		x.check.Visible, x.text.Visible = done, not done
		x.gui.BackgroundColor3 = Ui.shade(Ui.color(STEPS[i]), done and -0.35 or 0)
		x.gui.UIStroke.Color = i == at and Ui.C.white or Ui.C.ink
	end
	local level, new = STEPS[at], STEPS[at % #STEPS + 1]
	gui.who.Text = today and "Tomorrow: something " .. string.upper(new) .. "!" or "Today: something " .. string.upper(level) .. ", and cheap!"
end
function render()
	if Screens.now ~= "Jobs" then return end
	local j, g = State.me.jobs, State.me.guest
	if j and j.list then
		for i, b in gui.rows do show(b, j.list[i], j.pay) end
		local n = Jobs.done()
		local coins = Rules.money(j.pay * J.all)
		gui.alltext.Text = n == #j.list and "ALL DONE! See you tomorrow!" or "ALL THREE: +" .. coins .. " and a JOB DAY!"
		gui.all.BackgroundColor3 = n == #j.list and Ui.C.teal or Ui.C.navydark
		show(gui.big, j.big, j.big.pay)
		drawPrize(j)
		local left = math.max((j.day + 1) * DAY - State.now(), 0)
		local week = math.max(((j.week + 1) * 7 - 3) * DAY - State.now(), 0)
		gui.note.Text = "New jobs in " .. long(left) .. ". New big job in " .. long(week) .. "."
	end
	if g then drawGuest(g) end
end
function Jobs.open()
	since = os.clock()
	render()
	Ui.choose(parts.job1)
end

return Jobs
