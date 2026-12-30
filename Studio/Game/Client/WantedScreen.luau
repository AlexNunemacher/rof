--[[
	REAL OR FAKE - the WANTED board: four things that collectors look for, and what they pay for a real one. Three are new every day, the MOST WANTED one hangs there for a week.
	He hands one of his things in. Before that he is asked if he is sure: a fake comes back, and it costs him some reputation.

	Screens.open("Wanted")
	WantedScreen.start()        at his counter, a small message when his customer brings a thing that hangs there
	WantedScreen.find(id) -> poster or nil      does a collector look for it, and he has not brought it yet?      WantedScreen.mine(id) -> { item, ... }      what he can hand in, the best guess first
	WantedScreen.left(day, week) -> seconds until there is a new one
	WantedScreen.parts          give1 .. give4      look, next, give, back: the question      done: the answer
]]
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Catalog, Config, Rules = require(Game:WaitForChild("Catalog")), require(Game:WaitForChild("Config")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens, Line, Vfx = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens), require(script.Parent.Line), require(script.Parent.Vfx)
local Wanted = { name = "Wanted", mode = false, parts = {} }
local parts = Wanted.parts
local DAY, EARLY = 86400, 0.3 -- the press that opened this window must not press a button in it too
local LOW, GAP, NOTE = 72, 12, 32 -- a button, the room between things, the line at the bottom
local NAME, PAYS, GIVE = 54, 40, 82 -- on a poster: the name in two lines, what it brings, its button
local POSTERS = #Config.WANTED
local READS = 4 -- seconds: so long no message comes over the words that say what it was
local RANK = { REAL = 1, FAKE = 3 } -- his own notes: what he takes for real comes first
local gui = { posters = {} }
local page, since = "board", 0 -- "board", "ask" (are you sure?), "end" (what it was)
local which, sought, nth = nil, nil, 1 -- the poster, what hung there when he has pressed it, and which of his things
local over -- what the collector has said
local busy = false
local render

function Wanted.find(id)
	for _, q in State.wanted and State.wanted.list or {} do if q.id == id and not q.done then return q end end
	return nil
end
function Wanted.mine(id)
	local out = {}
	for _, v in State.items do if v.id == id and v.at ~= "auction" and not v.trophy and v.state ~= "fake" then table.insert(out, v) end end
	table.sort(out, function(a, b)
		local x, y = a.state == "real" and 0 or RANK[a.sticker] or 2, b.state == "real" and 0 or RANK[b.sticker] or 2
		if x ~= y then return x < y end
		return a.uid < b.uid
	end)
	return out
end
function Wanted.left(day, week)
	local till = week and ((day + 3) // 7 + 1) * 7 - 3 or day + 1 -- a week begins on Monday, day 0 was a Thursday
	return math.max(till * DAY - State.now(), 0)
end
local function long(seconds) -- 5 days, 7 hours, 12 min
	if seconds >= 2 * DAY then return seconds // DAY .. " days" end
	if seconds >= 7200 then return seconds // 3600 .. " hours" end
	return math.max(seconds // 60, 1) .. " min"
end

---------------------------------------------------------------- what he does
local function early() return os.clock() - since < EARLY end
local function to(new)
	page, since = new, os.clock()
	render()
	Ui.choose(new == "board" and (parts["give" .. (which or 1)]) or new == "ask" and parts.look or parts.done)
end
local function item() local q = State.wanted.list[which]; local all = q.id == sought and Wanted.mine(q.id) or {}; nth = math.clamp(nth, 1, math.max(#all, 1)); return all[nth], q, #all end
local function press(i)
	if early() or busy then return end
	local q = State.wanted and State.wanted.list[i]
	if not q or q.done or #Wanted.mine(q.id) == 0 then return end
	which, sought, nth = i, q.id, 1
	to("ask")
end
local function sorry(i) -- why a gray button does nothing
	local q = State.wanted and State.wanted.list[i]
	if q and not q.done then State.say("You do not have this one yet!", "info", "wanted") end
end
local function give()
	if early() or busy then return end
	local v, q = item()
	if not v then to("board") return end
	busy = true
	render()
	Line.hold(8)
	local ok, answer = State.ask("wanted", { uid = v.uid })
	Line.hold(ok and READS or 0)
	busy = false
	if not ok then to("board") return end
	over = { truth = answer.truth, coins = answer.coins, eye = answer.eye, flaws = answer.flaws, id = q.id }
	if Screens.now ~= "Wanted" then return end
	to("end")
	Ui.sound(answer.truth == "fake" and "bad" or "win")
	if answer.truth ~= "fake" then Vfx.screen(gui.root, "reward", UDim2.fromScale(0.5, 0.5), { z = 9, color = answer.truth == "odd" and "gold" or "green" }) end
end

---------------------------------------------------------------- building
local function poster(body, i)
	local n = POSTERS
	local f = Ui.paper(body, { name = "Poster" .. i, at = UDim2.new((i - 1) / n, (i - 1) * GAP / n, 0, 0), box = UDim2.new(1 / n, -GAP * (n - 1) / n, 1, -NOTE - 6) })
	local name = Ui.text(f, { name = "Title", text = "", size = 24, color = "ink", ink = false, wrap = true, fit = true, at = { 8, 6 }, box = UDim2.new(1, -16, 0, NAME), z = 2 })
	local pic = Ui.plate(f, { name = "Picture", color = Config.WANTED[i].level, studs = 0.5, ink = 3, at = { 10, NAME + 10 }, box = UDim2.new(1, -20, 1, -NAME - 10 - 8 - PAYS - 6 - GIVE - 8), z = 2 })
	local thumb = Ui.thumb(pic, nil, { z = 2, at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 }, box = UDim2.new(1, -8, 1, -8) })
	if Config.WANTED[i].week then
		local sign = Ui.plate(f, { name = "Sign", color = "red", round = 8, ink = 3, shine = false, at = UDim2.new(0.5, 0, 0, NAME + 5), pin = { 0.5, 0 }, box = UDim2.new(1, -8, 0, 32), z = 4 })
		Ui.text(sign, { text = "MOST WANTED", size = 24, fit = true, at = { 6, 0 }, box = UDim2.new(1, -12, 1, 0), z = 2 })
	end
	local bar = Ui.plate(f, { name = "Pays", color = "ink", round = 10, ink = false, shine = false, at = UDim2.new(0, 8, 1, -GIVE - 8 - 6), pin = { 0, 1 }, box = UDim2.new(1, -16, 0, PAYS), z = 2 })
	Ui.icon(bar, "coin", { at = UDim2.new(0, 4, 0.5, 0), pin = { 0, 0.5 }, box = { 34, 34 }, z = 2 })
	local pays = Ui.text(bar, { text = "", size = 28, color = "yellow", fit = true, at = { 42, 0 }, box = UDim2.new(1, -48, 1, 0), z = 2 })
	parts["give" .. i] = Ui.button(f, { name = "Give", text = "HAND IN", size = 27, color = "green", at = UDim2.new(0, 8, 1, -8), pin = { 0, 1 }, box = UDim2.new(1, -16, 0, GIVE), z = 2, click = function() press(i) end, refused = function() sorry(i) end })
	gui.posters[i] = { gui = f, thumb = thumb, name = name, pays = pays }
end
function Wanted.build(root)
	gui.root = root
	local panel = Ui.panel(root, { title = "WANTED", icon = "wanted", color = "orange", at = UDim2.new(0.5, 0, 0.5, 14), box = UDim2.new(1, -44, 1, -52), close = function() Screens.close("Wanted") end })
	Ui.make("UISizeConstraint", panel.gui, { MaxSize = Vector2.new(940, 470) })
	gui.panel = panel
	local board = Ui.box(panel.body, { name = "Board" })
	gui.board = board
	for i = 1, POSTERS do poster(board, i) end
	gui.note = Ui.text(board, { name = "Note", text = "", size = 24, color = "cream", fit = true, at = UDim2.fromScale(0, 1), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, NOTE) })
	-- are you sure?
	local ask = Ui.box(panel.body, { name = "Ask", hide = true })
	gui.ask = ask
	local pic = Ui.plate(ask, { name = "Picture", studs = 0.5, ink = 3.5, box = UDim2.new(0, 290, 1, -LOW - GAP) })
	gui.thumb = Ui.thumb(pic, nil, { spin = true, z = 2, at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 }, box = UDim2.new(1, -20, 1, -20) })
	Ui.make("UIAspectRatioConstraint", gui.thumb.gui, {})
	local right = Ui.box(ask, { name = "Words", at = { 306, 0 }, box = UDim2.new(1, -306, 1, -LOW - GAP) })
	gui.head = Ui.text(right, { name = "Head", text = "", size = 44, font = "sign", ink = 5, fit = true, at = { 0, 6 }, box = UDim2.new(1, 0, 0, 54) })
	gui.says = Ui.text(right, { name = "Says", text = "", size = 27, color = "cream", wrap = true, fit = true, at = { 0, 66 }, box = UDim2.new(1, 0, 1, -66 - 58) })
	gui.mark = Ui.text(right, { name = "Mark", text = "", size = 27, color = "yellow", fit = true, at = UDim2.fromScale(0, 1), pin = { 0, 1 }, box = UDim2.new(1, 0, 0, 50) })
	local function low(name, i, n, o)
		o.name, o.at, o.box = name, UDim2.new((i - 1) / n, (i - 1) * GAP / n, 1, -LOW), UDim2.new(1 / n, -GAP * (n - 1) / n, 0, LOW)
		parts[name] = Ui.button(ask, o)
	end
	low("back", 1, 4, { text = "BACK", size = 28, color = "gray", click = function() if not early() and not busy then to("board") end end })
	low("next", 2, 4, { text = "NEXT ONE", size = 28, color = "blue", click = function() if not early() and not busy then nth = nth % select(3, item()) + 1; render() end end })
	low("look", 3, 4, { text = "LOOK FIRST", icon = "glass", size = 28, color = "teal", click = function() local v = not early() and not busy and item(); if v then Screens.open("Item", { uid = v.uid, look = true, back = "Wanted" }) end end })
	low("give", 4, 4, { text = "HAND IT IN", size = 28, color = "green", key = Enum.KeyCode.E, click = give })
	parts.done = Ui.button(ask, { name = "Done", text = "OK!", size = 36, color = "green", at = UDim2.fromScale(0.5, 1), pin = { 0.5, 1 }, box = { 300, LOW }, key = Enum.KeyCode.E, hide = true, click = function() if not early() then to("board") end end })
	State.on("wanted", function() render() end)
	State.on("items", function() render() end)
end

---------------------------------------------------------------- show it
local function drawBoard()
	local w = State.wanted
	for i, p in gui.posters do
		local q, b = w and w.list[i], parts["give" .. i]
		p.gui.Visible = q ~= nil
		if not q then continue end
		if p.thumb.id ~= q.id then p.thumb:set(q.id) end
		p.name.Text, p.pays.Text = Catalog.items[q.id].name, Rules.money(q.pays)
		local n = #Wanted.mine(q.id)
		b:set({ text = q.done and "DONE!" or n > 0 and "HAND IN" or "FIND IT!", small = not q.done and n > 0 and "you have " .. n or "", color = q.done and "real" or "green", on = q.done or n > 0, glow = not q.done and n > 0 })
	end
	gui.note.Text = w and "New ones in " .. long(Wanted.left(w.day)) .. ". The most wanted one stays " .. long(Wanted.left(w.day, true)) .. "." or "The board is empty right now."
end
local function drawAsk()
	local v, q, n = item()
	if not v and page == "ask" then page = "board"; render() return end
	local ended = page == "end"
	local id = ended and over.id or q.id
	if gui.thumb.id ~= id then gui.thumb:set(id) end
	for _, name in { "back", "look", "give" } do parts[name].gui.Visible = not ended end
	parts.next.gui.Visible = not ended and n > 1
	parts.done.gui.Visible = ended
	if ended then
		local good = over.truth ~= "fake"
		gui.head.Text = over.truth == "real" and "IT IS REAL!" or over.truth == "odd" and "FACTORY ERROR!" or "IT IS A FAKE!"
		gui.head.TextColor3 = Ui.color(good and "yellow" or "fake")
		local _, why = next(over.flaws or {})
		gui.says.Text = over.truth == "real" and "The collector is happy and pays you!" or over.truth == "odd" and "It is worth a fortune! The collector gives it back, so keep it." or "The collector gives it back. " .. (why and why .. "." or "")
		gui.mark.Text = over.truth == "real" and "+" .. Rules.money(over.coins) .. "   +" .. over.eye .. " Eye Points" or over.truth == "odd" and "Lucky you!" or "Look closely next time!"
		return
	end
	gui.head.Text, gui.head.TextColor3 = "ARE YOU SURE?", Ui.C.white
	gui.says.Text = v.state == "real" and "This one is REAL. The collector pays " .. Rules.money(q.pays) .. " for it!" or "The collector pays " .. Rules.money(q.pays) .. " for a real one. A fake comes back, and people trust you less!"
	gui.mark.Text = v.state == "real" and "Proven REAL!" or v.sticker == "REAL" and "Your note says: REAL" or v.sticker == "FAKE" and "Your note says: FAKE" or "You have no note on it."
	parts.give:set({ on = not busy })
end
function render()
	if Screens.now ~= "Wanted" then return end
	gui.board.Visible, gui.ask.Visible = page == "board", page ~= "board"
	if page == "board" then drawBoard() else drawAsk() end
end
function Wanted.open()
	page, since, over = "board", os.clock(), nil
	render()
	Ui.choose(parts.give1)
end

function Wanted.start()
	local last -- the talk he has heard it for
	State.on("deal", function(v)
		if not v then last = nil return end
		if v.key == last or v.over then return end
		last = v.key
		local q = Wanted.find(v.id)
		if q and not State.learning() then State.say("A collector pays " .. Rules.money(q.pays) .. " for a real one!", "info", "wanted", true) end
	end)
end

return Wanted
