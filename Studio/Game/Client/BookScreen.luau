--[[
	REAL OR FAKE - the GUIDEBOOK: every thing of the game, family by family. What I have found is in color, the rest is dark. A tap on one opens its page: how a real one looks.
	Every thing has three medals: found, seen through a fake of it, sold so many real ones (Server/Medals). The three dots on its card are the medals, on its page stands what is missing.
	A family that is complete shows its medals instead of what I have found. With all of them it is gold.
	The page says the same as the paper beside a customer (Guide) and as the card of a tool (Bench). It never says how a fake looks.
	The other half is the FAKE BOOK (Server/Fakes): the same list, in color is what I had as a fake. Its pages say which mistakes I have seen on one, the others are question marks.

	Screens.open("Book")      Screens.open("Book", { id = "boltbot" })      right to this page      { fakes = true } the Fake Book
	BookScreen.parts.fakes        from one half to the other
	BookScreen.parts              all: from a page back to all things
	BookScreen.cards[id].gui      the card of a thing. Only what is on the screen has one: a 3D picture is hard work for a phone,
	                              so a card that scrolls away is used again for the next thing
]]
local GuiService = game:GetService("GuiService")
local Game = game:GetService("ReplicatedStorage"):WaitForChild("Game")
local Catalog, Config, Marks, Rules = require(Game:WaitForChild("Catalog")), require(Game:WaitForChild("Config")), require(Game:WaitForChild("Marks")), require(Game:WaitForChild("Rules"))
local Ui, State, Screens = require(script.Parent.Ui), require(script.Parent.State), require(script.Parent.Screens)
local Book = { name = "Book", mode = false, parts = {}, cards = {} }
local parts, cards = Book.parts, Book.cards
local AT_ONCE = 2 -- so many new pictures per frame: all in one moment would stop a weak phone
local EARLY = 0.3 -- the press that opened this window must not press a button in it too
local LEFT, FOUND, GAP = 236, 142, 12 -- the column with my rank, the plate under it with what I have found, the room between things
local HEAD = 34 -- the name of a family, over its cards
local NEAR = 90 -- a controller can only go to a card that is there already, so for him the next row comes this much earlier
local WIDE, LOW = 250, 76 -- a page: the picture, the button under it
local GIFT = 98 -- what the next rank brings: so much room has the picture of the stamp, right of it are the coins
local BONUS, GOLD = math.floor(Config.FAMILY_BONUS * 100 + 0.5) .. "%", math.floor(Config.MEDALS.family * 100 + 0.5) .. "%" -- so much more people pay for a family that is complete, and for one with all its medals
local DOT = 14 -- a medal on a card
local BROWN = Ui.shade(Ui.C.brown, -0.35) -- the brown of the kit is too light for small letters on dark paper
local gui = { rows = {}, facts = {} }
local spare = {} -- [id] = a card that nobody needs now. It still shows this thing
local fakes = false -- the Fake Book is open
local page, want, since = nil, nil, 0 -- page = the thing I read about, nil = all of them. want = the card a controller has to stand on as soon as it is there. since = when the window was opened
local render, turn

local TOOLS = {} -- scale -> its data
for _, q in Config.TOOLS do TOOLS[q.id] = q end
local FACTS = { -- what stands on a page, in the order and in the words of the counter. The last three need a tool (Config.TOOL_OF)
	{ "count", "COUNT", function(item) return item.count[1] end },
	{ "color", "COLOR", function(item) return item.color[1] end },
	{ "label", "NAME", function(item) return item.label[1] end },
	{ "seams", "DETAIL", function(item) return item.seams[1] end },
	{ "worn", "LIKE NEW?", function() return "Like new" end },
	{ "weight", "WEIGHT", function(item) return Rules.weight(item.weight[1]) end },
	{ "uv", "UV LIGHT", function(item) return Rules.uv(item.uv) end },
	{ "serial", "NUMBER", function(item) return item.serial[1] == "" and "has no number" or "starts with " .. item.serial[1] end },
}
local function found(id) return (State.me.found or {})[id] == true end
local function fake(id) return ((State.me.fakes or {}).got or {})[id] end -- the page of its fake, nil = still empty
local function has(id) if fakes then return fake(id) ~= nil end; return found(id) end
local WRONG = { -- what stands on the page of a fake: the mistake, in the words of the counter
	count = function(item) return item.count[2] end, color = function(item) return item.color[2] end, label = function(item) return item.label[2] end, seams = function(item) return item.seams[2] end,
	weight = function(item) return Rules.weight(item.weight[2]) .. " instead of " .. Rules.weight(item.weight[1]) end,
	uv = function() return "The hidden mark is wrong" end,
	serial = function(item) return item.serial[1] == "" and "A real one has no number" or "starts with " .. item.serial[2] end,
}

---------------------------------------------------------------- the cards. There are only as many as fit on the screen
local function newCard()
	local c = {}
	c.button = Ui.button(gui.spare, { name = "Card", click = function() turn(c.id) end })
	c.gui = c.button.gui
	c.paper = Ui.plate(c.button.face, { name = "Paper", round = 9, ink = false, shine = false, at = { 6, 6 }, box = UDim2.new(1, -12, 1, -12), z = 2 })
	c.thumb = Ui.thumb(c.paper, nil, { at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 } })
	Ui.make("UIAspectRatioConstraint", c.thumb.gui, {}) -- a square, or long things lose their ends
	c.light = c.thumb.gui.Ambient
	c.sign = Ui.icon(c.gui, "check", { at = UDim2.new(1, 4, 1, -2), pin = { 1, 1 }, box = { 34, 34 }, z = 5 })
	c.dots = {}
	for n = 1, 3 do c.dots[n] = Ui.plate(c.gui, { name = "Medal" .. n, color = "gold", round = DOT // 2, ink = 2.5, shine = false, at = UDim2.new(0, 6 + (n - 1) * (DOT + 4), 1, -6), pin = { 0, 1 }, box = { DOT, DOT }, z = 5 }) end
	return c
end
local function take(id) -- a card that nobody needs, best the one that shows this thing already
	local c = spare[id]
	if not c then c = select(2, next(spare)) end
	if not c then return newCard() end
	spare[c.id] = nil
	return c
end
local function drop(id)
	local c = cards[id]
	cards[id], spare[id] = nil, c
	c.gui.Parent = gui.spare
end
local function dress(c, id, dark) -- from now on this card shows this thing
	local color = Ui.color(Catalog.items[id].level)
	c.button:set({ color = dark and Ui.shade(color, -0.4) or color })
	c.paper.BackgroundColor3 = dark and Ui.shade(Ui.C.navylight, 0.14) or fakes and Ui.C.fake:Lerp(Ui.C.white, 0.66) or Ui.C.cream -- a dark thing needs something lighter behind it
	c.sign.Visible, c.sign.Image = not dark, Ui.ICONS[fakes and "cross" or "check"]
	c.fakes = fakes
	c.thumb.gui.Ambient = c.light -- a dark picture has left it white
	c.thumb:set(id, dark)
	c.id, c.dark = id, dark
end
local function shine(c) -- its medals
	local n = Rules.medals(State.me, c.id)
	for i, dot in c.dots do dot.Visible = not fakes; dot.BackgroundColor3 = i <= n and Ui.C.gold or Ui.C.navydark end
end
local function fill() -- gives a card to everything that is on the screen now
	if Screens.now ~= "Book" or page then return end
	local top, high = gui.scroll.AbsolutePosition.Y, gui.scroll.AbsoluteWindowSize.Y
	local more = (Ui.controller() and NEAR or GAP) * Ui.scale
	local seen, missing = {}, false
	local left = gui.more and 0 or AT_ONCE -- the next frame is ordered already: until then only what costs nothing
	for _, row in gui.rows do
		local y = row.cards.AbsolutePosition.Y - top
		if y < high + more and y + row.cards.AbsoluteSize.Y > -more then table.insert(seen, row)
		else for _, id in row.ids do if cards[id] and cards[id].gui ~= GuiService.SelectedObject then drop(id) end end end -- a controller must not lose the card it stands on
	end
	for _, row in seen do
		for i, id in row.ids do
			local c, dark = cards[id] or spare[id], not has(id)
			local right = c ~= nil and c.dark == dark and c.fakes == fakes -- a card shows it already. Dark before and found now: it needs a new picture
			if cards[id] and right then shine(c) continue end
			if not right and left == 0 then missing = true continue end
			c = cards[id] or take(id)
			cards[id] = c
			c.gui.Parent, c.gui.Position, c.gui.Size = row.cards, UDim2.fromScale((i - 1) / gui.most, 0), UDim2.new(1 / gui.most, -8, 1, 0)
			if not right then dress(c, id, dark); left -= 1 end
			shine(c)
		end
	end
	if cards[want] then Ui.choose(cards[want]); want = nil end
	if missing and not gui.more then
		gui.more = true
		task.delay(0, function() gui.more = nil; fill() end)
	end
end

---------------------------------------------------------------- all things
local function plate(into, name, icon, word, o) -- a picture, a word and something big beside it -> the plate, the big text
	o.name, o.color, o.studs, o.ink = name, "navylight", 0.35, 3.5
	local f = Ui.plate(into, o)
	local box = Ui.box(f, { name = "Inside", at = UDim2.fromScale(0, 0.5), pin = { 0, 0.5 }, box = UDim2.new(1, 0, 0, o.tall), z = 2 }) -- on a computer the plate is higher
	local picture = Ui.icon(box, icon, { at = { 7, 0 }, box = { 64, 64 } })
	local title = Ui.text(box, { text = word, size = 22, color = "cream", align = "left", at = { 79, 5 }, box = UDim2.new(1, -86, 0, 24) })
	return box, Ui.text(box, { name = "Value", size = 32, color = "yellow", align = "left", at = { 79, 29 }, box = UDim2.new(1, -86, 0, 33), fit = true }), title, picture
end
local function buildAll(body)
	local all = Ui.box(body, { name = "All" })
	gui.all = all
	local rank, have
	rank, gui.rank = plate(all, "Rank", "eye", "EYE RANK", { tall = 180, box = UDim2.new(0, LEFT, 1, -FOUND - GAP) })
	gui.eyes = Ui.bar(rank, { color = "teal", at = { 12, 72 }, box = UDim2.new(1, -24, 0, 22) })
	gui.next = Ui.text(rank, { size = 25, at = { 8, 99 }, box = UDim2.new(1, -16, 0, 27), fit = true })
	gui.points = Ui.text(rank, { size = 23, color = "cream", at = { 8, 126 }, box = UDim2.new(1, -16, 0, 24), fit = true })
	gui.gift = Ui.box(rank, { name = "Gift", at = UDim2.new(0.5, 0, 0, 151), pin = { 0.5, 0 } }) -- what he gets on reaching it: his stamp with a frame in a new color, and coins
	Ui.icon(gui.gift, "gift", { box = { 30, 30 } })
	gui.stamp = Ui.plate(gui.gift, { name = "Stamp", color = "cream", round = 7, ink = 4, shine = false, at = { 41, 2 }, box = { 46, 26 } })
	Ui.icon(gui.stamp, "stamp", { at = UDim2.fromScale(0.5, 0.5), pin = { 0.5, 0.5 }, box = { 26, 26 } })
	gui.coins = Ui.text(gui.gift, { size = 26, color = "yellow", align = "left", at = { GIFT, 1 }, box = UDim2.new(1, -GIFT, 0, 28) })
	have, gui.count, gui.word, gui.picture = plate(all, "Found", "check", "FOUND", { tall = 134, at = UDim2.fromScale(0, 1), pin = { 0, 1 }, box = { LEFT, FOUND } })
	gui.have = Ui.bar(have, { color = "green", at = { 12, 68 }, box = UDim2.new(1, -24, 0, 20) })
	gui.hint = Ui.text(have, { size = 22, color = "cream", wrap = true, at = { 8, 90 }, box = UDim2.new(1, -16, 0, 45) })

	gui.spare = Ui.box(all, { name = "Spare", hide = true })
	gui.scroll = Ui.scroll(all, { at = { LEFT + GAP, -8 }, box = UDim2.new(1, -LEFT - GAP, 1, 8) })
	Ui.pad(gui.scroll, { 8, 8, 6, 8 })
	Ui.list(gui.scroll, { gap = GAP })
	for _, what in { "CanvasPosition", "AbsoluteWindowSize" } do gui.scroll:GetPropertyChangedSignal(what):Connect(fill) end
end

local function sort() -- { { family, { id, ... } }, ... }: what is in the game now, and what I have found earlier
	local out = {}
	for _, family in Catalog.familyOrder do
		local ids = {}
		for _, id in Catalog.families[family] do if Catalog.items[id].launch or found(id) or fake(id) then table.insert(ids, id) end end
		if #ids > 0 then table.insert(out, { family, ids }) end
	end
	return out
end
local function buildRows(list) -- a name and a row of cards for every family
	local old, new = gui.rows, {}
	gui.rows, gui.most = {}, 5 -- fill runs in between, as soon as something moves. It must not find rows that are only half there
	for id in table.clone(cards) do drop(id) end
	for _, row in old do row.gui:Destroy() end
	for _, q in list do gui.most = math.max(gui.most, #q[2]) end
	local tall = Ui.phone and 88 or 104
	for n, q in list do
		local f = Ui.box(gui.scroll, { name = q[1], order = n, box = UDim2.new(1, 0, 0, HEAD + tall) })
		local row = { gui = f, family = q[1], ids = q[2], cards = Ui.box(f, { name = "Cards", at = { 0, HEAD }, box = UDim2.new(1, 0, 0, tall) }) }
		Ui.text(f, { text = string.upper(q[1]), size = 28, align = "left", box = { 270, 28 } })
		row.done = Ui.plate(f, { name = "Done", color = "green", round = 8, studs = 0.4, stud = 14, ink = 2.5, at = UDim2.new(1, -112, 0, 0), pin = { 1, 0 }, box = { 158, 28 } })
		Ui.icon(row.done, "check", { at = { 4, -2 }, box = { 30, 30 }, z = 2 })
		row.bonus = Ui.text(row.done, { text = "", size = 23, fit = true, at = { 34, 0 }, box = UDim2.new(1, -38, 1, 0), z = 2 })
		row.cup = Ui.icon(f, "trophy", { name = "Cup", at = UDim2.new(1, -82, 0, -2), pin = { 1, 0 }, box = { 30, 30 }, hide = true })
		row.count = Ui.text(f, { name = "Count", size = 26, color = "yellow", align = "right", at = UDim2.new(1, -8, 0, 1), pin = { 1, 0 }, box = { 100, 26 } })
		new[n] = row
	end
	gui.rows = new
end

local function drawRank()
	local eye = State.me.eye or 0
	local _, now, new, part = Rules.rank(eye)
	gui.rank.Text = string.upper(now.name)
	gui.eyes:set(part, new and "teal" or "gold")
	gui.next.Text = new and "NEXT: " .. string.upper(new.name) or "You are the best!"
	gui.points.Visible, gui.gift.Visible = new ~= nil, new ~= nil
	if not new then return end
	local n = new.at - eye
	gui.points.Text = Rules.commas(n) .. (n == 1 and " point to go" or " points to go")
	gui.coins.Text = Rules.money(new.gift)
	gui.gift.Size = UDim2.fromOffset(GIFT + #gui.coins.Text * 16, 30)
	gui.stamp.UIStroke.Color = Ui.color(new.stamp)
end
local function drawAll()
	drawRank()
	local list = sort()
	local is = tostring(Ui.phone)
	for _, q in list do is ..= " " .. table.concat(q[2], " ") end
	if gui.built ~= is then gui.built = is; buildRows(list) end
	local all, have = 0, 0
	for _, row in gui.rows do
		local n = 0
		for _, id in row.ids do if has(id) then n += 1 end end
		all, have = all + #row.ids, have + n
		if fakes then
			row.count.Text, row.count.Size, row.cup.Visible, row.done.Visible = n .. " OF " .. #row.ids, UDim2.fromOffset(100, 26), false, Rules.fakeFamily(State.me, row.family)
			row.bonus.Text, row.done.BackgroundColor3 = "ALL FAKES!", Ui.C.red
			continue
		end
		local done, gold = Rules.familyDone(State.me.found or {}, row.family), Rules.familyGold(State.me, row.family)
		local got, most = 0, 0
		for _, id in row.ids do if Catalog.items[id].level ~= "Mythic" then got += Rules.medals(State.me, id); most += 3 end end -- a Mythic is extra
		row.count.Text = done and got .. "/" .. most or n .. " OF " .. #row.ids
		row.count.Size = UDim2.fromOffset(done and 72 or 100, 26)
		row.cup.Visible, row.done.Visible = done, done
		row.bonus.Text = "+" .. (gold and GOLD or BONUS) .. " PRICE"
		row.done.BackgroundColor3 = gold and Ui.C.gold or Ui.C.green
	end
	gui.count.Text = have .. " OF " .. all
	gui.have:set(have / math.max(all, 1), have == all and "gold" or fakes and "red" or "green")
	gui.word.Text, gui.picture.Image = fakes and "FAKES" or "FOUND", Ui.ICONS[fakes and "cross" or "check"]
	parts.fakes:set({ text = fakes and "REAL BOOK" or "FAKE BOOK", icon = fakes and "guide" or "cross", color = fakes and "teal" or "red" })
	if fakes then
		local n, most = Rules.fakeCount(State.me)
		local prize = Config.FAKES.prizes[((State.me.fakes or {}).prize or 0) + 1]
		gui.hint.Text = n == 0 and "Keep, buy or win fakes for coins!" or prize and prize.at <= most and "New ones bring coins!\nNext prize at " .. prize.at .. "!" or "New ones bring coins!\nYou have every prize!"
		fill()
		return
	end
	local medals, most = Rules.medalCount(State.me)
	local prize = Config.MEDALS.prizes[((State.me.medals or {}).prize or 0) + 1]
	gui.hint.Text = medals == 0 and "Sell or win real ones!" or medals .. " of " .. most .. " medals\n" .. (prize and prize.at <= most and "Next prize at " .. prize.at .. "!" or "You have every prize!")
	fill()
end

---------------------------------------------------------------- the page of a thing
local function buildPage(body)
	local box = Ui.box(body, { name = "Page", hide = true })
	gui.page = box
	local pic = Ui.plate(box, { name = "Picture", studs = 0.5, ink = 3.5, box = UDim2.new(0, WIDE, 1, -LOW - GAP) })
	gui.pic = pic
	local rays = Ui.make("ImageLabel", pic, { Name = "Rays", BackgroundTransparency = 1, Image = Ui.PICTURES.rays, ImageTransparency = 0.72, ScaleType = Enum.ScaleType.Crop, Size = UDim2.fromScale(1, 1) })
	Ui.round(rays, 14)
	gui.thumb = Ui.thumb(pic, nil, { spin = true, z = 2, at = UDim2.new(0.5, 0, 0.5, -50), pin = { 0.5, 0.5 }, box = UDim2.new(1, -16, 1, -112) })
	Ui.make("UIAspectRatioConstraint", gui.thumb.gui, {})
	-- its three medals
	gui.sign = Ui.plate(pic, { name = "Sign", color = "navydark", clear = 0.12, round = 10, ink = 3, shine = false, at = UDim2.new(0.5, 0, 1, -8), pin = { 0.5, 1 }, box = UDim2.new(1, -16, 0, 104), z = 4 })
	gui.medals = {}
	for i = 1, 3 do
		local row = Ui.box(gui.sign, { name = "Medal" .. i, at = { 0, 4 + (i - 1) * 32 }, box = UDim2.new(1, 0, 0, 32), z = 2 })
		gui.medals[i] = { box = row, icon = Ui.icon(row, "trophy", { at = UDim2.new(0, 6, 0.5, 0), pin = { 0, 0.5 }, box = { 34, 34 } }), text = Ui.text(row, { name = "Words", text = "", size = 24, align = "left", fit = true, at = { 46, 0 }, box = UDim2.new(1, -52, 1, 0) }) }
	end
	-- what the lamp shows
	gui.lamp = Ui.plate(pic, { name = "Mark", color = Ui.shade(Ui.C.purple, -0.72), round = 10, ink = 3, inkcolor = "purple", shine = false, at = UDim2.new(1, -8, 0, 8), pin = { 1, 0 }, box = { 78, 78 }, z = 4 })
	gui.mark = Ui.box(gui.lamp, { name = "Grid", at = { 10, 10 }, box = UDim2.new(1, -20, 1, -20), z = 2 })
	Ui.icon(gui.lamp, "lamp", { at = { -26, -5 }, box = { 44, 44 }, z = 3 })
	parts.all = Ui.button(box, { name = "Back", text = "ALL ITEMS", icon = "guide", isize = 58, size = 30, color = "teal", at = UDim2.fromScale(0, 1), pin = { 0, 1 }, box = { WIDE, LOW }, key = Enum.KeyCode.E, click = function() turn(nil) end })

	local right = Ui.box(box, { name = "Right", at = { WIDE + GAP + 3, 0 }, box = UDim2.new(1, -WIDE - GAP - 3, 1, 0) })
	gui.family = Ui.plate(right, { name = "Family", color = "navylight", studs = 0.35, round = 10 })
	gui.familytext = Ui.text(gui.family, { size = 24, z = 2 })
	gui.price = Ui.text(right, { size = 32, color = "yellow", align = "right", at = UDim2.fromScale(1, 0), pin = { 1, 0 }, box = { 330, 36 } })
	gui.about = Ui.text(right, { size = 24, color = "cream", align = "left", at = { 2, 43 }, box = UDim2.new(1, -4, 0, 26) })
	local paper = Ui.paper(right, { name = "Facts", at = { 0, 76 }, box = UDim2.new(1, 0, 1, -76) })
	for i, q in FACTS do
		local y = (i - 1) / #FACTS
		local row = Ui.plate(paper, { name = q[1], color = "cream", round = 8, ink = false, shine = false, at = UDim2.new(0, 7, y, 6 - 9 * y), box = UDim2.new(1, -14, 1 / #FACTS, -9 / #FACTS - 3) })
		local tool = Config.TOOL_OF[q[1]]
		Ui.icon(row, tool or "glass", { at = UDim2.new(0, 5, 0.5, 0), pin = { 0, 0.5 }, box = { 30, 30 }, z = 2 })
		local icon = Ui.icon(row, "cross", { name = "Cross", at = UDim2.new(1, -5, 0.5, 0), pin = { 1, 0.5 }, box = { 30, 30 }, z = 2, hide = true })
		Ui.text(row, { name = "Word", text = q[2], size = 22, color = BROWN, ink = false, align = "left", at = { 42, 0 }, box = UDim2.new(0, 124, 1, 0), z = 2 })
		local text = Ui.text(row, { name = "Text", size = 26, color = "ink", ink = false, align = "left", at = { 170, 0 }, box = UDim2.new(1, -212, 1, 0), z = 2, raw = q[1] == "label" })
		local lock = tool and Ui.icon(row, "lock", { name = "Lock", at = UDim2.new(1, -5, 0.5, 0), pin = { 1, 0.5 }, box = { 30, 30 }, z = 2 })
		gui.facts[q[1]] = { gui = row, text = text, lock = lock, cross = icon }
	end
end

local function drawMark(name) -- as it glows in the light of the lamp
	Ui.clear(gui.mark)
	local grid = Marks[name]
	for y, line in grid or {} do
		for x, run in string.gmatch(line, "()(#+)") do
			Ui.make("Frame", gui.mark, { BorderSizePixel = 0, BackgroundColor3 = Ui.C.white, Position = UDim2.fromScale((x - 1) / #grid, (y - 1) / #grid), Size = UDim2.new(#run / #grid, 1, 1 / #grid, 1) })
		end
	end
end
local function drawFake() -- the same page for its fake: what I have seen on one
	local item, got = Catalog.items[page], fake(page)
	local n, all = 0, #Config.SEEN + #Config.HIDDEN
	for _, q in FACTS do
		local row, seen = gui.facts[q[1]], got ~= nil and got[q[1]] == true
		if seen then n += 1 end
		row.text.Text = q[1] == "worn" and "Scratches are no mistake" or seen and WRONG[q[1]](item) or "? ? ?"
		row.text.TextColor3 = seen and Ui.C.ink or BROWN
		row.gui.BackgroundColor3 = seen and Ui.C.fake:Lerp(Ui.C.white, 0.78) or Ui.C.paperdark
		row.cross.Visible = seen
		if row.lock then row.lock.Visible = false end
	end
	for i, q in { { got ~= nil, got and "IN YOUR BOOK!" or "NOT YET" }, { n > 0, "MISTAKES: " .. n .. " OF " .. all }, { got ~= nil, (got and "GOT " or "BRINGS ") .. Rules.money(Config.FAKES.coins[item.level]) } } do
		local x = gui.medals[i]
		x.icon.Image = Ui.ICONS[({ "cross", "glass", "coin" })[i]]
		x.icon.ImageTransparency, x.icon.ImageColor3 = q[1] and 0 or 0.45, q[1] and Ui.C.white or Color3.fromRGB(110, 116, 150)
		x.text.Text, x.text.TextColor3 = q[2], q[1] and Ui.C.yellow or Ui.C.cream
	end
	gui.lamp.Visible = false
	gui.about.Text = got and "Mistakes that you have seen on it:" or "Keep, buy or win a fake one to fill this page!"
end
local function drawPage()
	local item, tools = Catalog.items[page], State.me.tools or {}
	if gui.shown ~= page then
		gui.shown = page
		gui.thumb:set(page)
		gui.pic.BackgroundColor3 = Ui.shade(Ui.color(item.level), -0.3)
		gui.familytext.Text = string.upper(item.family)
		gui.family.Size = UDim2.fromOffset(#item.family * 16 + 26, 36)
		gui.price.Text = "worth " .. Rules.money(Rules.price(page))
		drawMark(item.uv.mark)
	end
	gui.price.Visible = not fakes
	if fakes then drawFake() return end
	gui.about.Text = item.about
	local _, a, b, c, sold, need = Rules.medals(State.me, page)
	for i, q in { { a, a and "FOUND!" or "NOT FOUND YET" }, { b, b and "FAKE CAUGHT!" or "CATCH A FAKE" }, { c, c and "SOLD " .. need .. "!" or "SOLD " .. sold .. " OF " .. need } } do
		local x = gui.medals[i]
		x.icon.Image = Ui.ICONS.trophy
		x.icon.ImageTransparency, x.icon.ImageColor3 = q[1] and 0 or 0.45, q[1] and Ui.C.white or Color3.fromRGB(110, 116, 150)
		x.text.Text, x.text.TextColor3 = q[2], q[1] and Ui.C.yellow or Ui.C.cream
	end
	gui.lamp.Visible = tools.lamp == true
	for _, q in FACTS do
		local row, tool = gui.facts[q[1]], Config.TOOL_OF[q[1]]
		local known = not tool or tools[tool] == true
		row.text.Text = known and q[3](item) or "The " .. TOOLS[tool].name .. " shows this"
		row.text.TextColor3 = known and Ui.C.ink or BROWN
		row.cross.Visible = false
		row.gui.BackgroundColor3 = not tool and Ui.C.cream or known and Ui.C.purple:Lerp(Ui.C.white, 0.78) or Ui.C.paperdark
		if tool then row.lock.Visible = not known end
	end
end

---------------------------------------------------------------- turning the pages
local function start(id) -- at this thing in the list, or at the first one: scrolls until its family can be seen
	want = gui.rows[1].ids[1]
	for _, row in gui.rows do
		if table.find(row.ids, id) then
			want = id
			local y = row.gui.AbsolutePosition.Y - gui.scroll.AbsolutePosition.Y
			if y < 0 or y + row.gui.AbsoluteSize.Y > gui.scroll.AbsoluteWindowSize.Y then gui.scroll.CanvasPosition += Vector2.new(0, y - 8 * Ui.scale) end
		end
	end
	fill()
end
function turn(id) -- to the page of this thing, nil = back to all of them
	if os.clock() - since < EARLY then return end
	local from = page
	page = id
	Ui.sound("page")
	render()
	if id then Ui.choose(parts.all) else start(from) end
end

function Book.build(root)
	local panel = Ui.panel(root, { title = "GUIDEBOOK", icon = "guide", color = "teal", at = UDim2.new(0.5, 0, 0.5, 14), box = UDim2.new(1, -44, 1, -52), close = function() Screens.close("Book") end, also = Enum.KeyCode.G })
	Ui.make("UISizeConstraint", panel.gui, { MaxSize = Vector2.new(1080, 500) })
	gui.panel = panel
	gui.level = Ui.plate(panel.head, { name = "Level", color = "navydark", round = 10, ink = 3, shine = false, at = UDim2.new(1, -68, 0.5, -4), pin = { 1, 0.5 }, box = { 180, 38 }, z = 3, hide = true })
	gui.leveltext = Ui.text(gui.level, { size = 26, z = 2 })
	parts.fakes = Ui.button(panel.head, { name = "Fakes", text = "FAKE BOOK", icon = "cross", isize = 50, size = 26, color = "red", at = UDim2.new(1, -64, 0, -10), pin = { 1, 0 }, box = { 226, 66 }, z = 5, key = Enum.KeyCode.E, pad = Enum.KeyCode.ButtonY, click = function() -- to the other half
		if os.clock() - since < EARLY then return end
		fakes = not fakes
		Ui.sound("page")
		gui.scroll.CanvasPosition = Vector2.zero
		render()
	end })
	buildAll(panel.body)
	buildPage(panel.body)
	for _, key in { "found", "eye", "tools", "medals", "fakes" } do State.on(key, function() render() end) end
	Ui.resized(function() render() end)
end

function render()
	if Screens.now ~= "Book" then return end
	local item = page and Catalog.items[page]
	local color = item and Ui.color(item.level) or fakes and Ui.C.red or Ui.C.teal
	gui.all.Visible, gui.page.Visible, gui.level.Visible, parts.fakes.gui.Visible = not item, item ~= nil, item ~= nil, not item
	gui.panel.title.Text = item and (fakes and "FAKE " or "") .. string.upper(item.name) or fakes and "FAKE BOOK" or "GUIDEBOOK"
	parts.all:set({ text = fakes and "ALL FAKES" or "ALL ITEMS" })
	gui.panel.head.Face.BackgroundColor3, gui.panel.head.Lip.BackgroundColor3 = color, Ui.shade(color, -0.42)
	if item then
		gui.leveltext.Text, gui.leveltext.TextColor3 = string.upper(item.level), Ui.shade(color, 0.3)
		drawPage()
	else drawAll() end
end

function Book.open(args)
	since = os.clock()
	page = args and Catalog.items[args.id] and args.id or nil
	fakes = args ~= nil and args.fakes == true
	render()
	if page then Ui.choose(parts.all) return end
	gui.scroll.CanvasPosition = Vector2.zero
	start()
end

return Book
