-- The Wanted board: what hangs there on which day, what is paid for it, and that a fake never brings anything. The customers bring these things more often, but not better ones
-- Stand-ins: Shops
local Server, Game = game:GetService("ServerScriptService").Game, game:GetService("ReplicatedStorage").Game
return function(t)
	require(script.Parent.Numbers)(require(Game.Config))
	local Config, Catalog, Rules, Net, Fake = require(Game.Config), require(Game.Catalog), require(Game.Rules), require(Game.Net), require(script.Parent.Fake)
	local Bus, Live, Store, Forge, Profiles, Stock, Models = require(Server.Bus), require(Server.Live), require(Server.Store), require(Server.Forge), require(Server.Profiles), require(Server.Stock), require(Server.Models)
	local Offers, Progress, Wanted = require(Server.Offers), require(Server.Progress), require(Server.Wanted)
	local W, DAY = Config.WANTED, 20818 -- a Thursday: day 0 was one too, and 20818 = 7 * 2974
	Store.memory(); Models.off = true
	function Offers.policy() return {} end
	local time0 = DAY * 86400 + 60
	Profiles.time = function() return time0 end
	local sold, news = {}, {}
	Bus.on("sold", function(p, item, price, how) if how == "wanted" then table.insert(sold, { p.Name, item.id, price }) end end)
	Bus.on("wanted", function(_, item, truth, week) table.insert(news, { item.id, truth, week }) end)
	Live.start(); Stock.start(); Progress.start(); Wanted.start(); Profiles.start()
	local rng = Random.new(5)
	local function new(name) local p = Fake.player(name); Profiles.enter(p); return p end
	local function give(p, id, more) local item = Forge.make(rng, { id = id, fake = false, wear = false }); for k, v in more or {} do item[k] = v end; item.at = "back"; Stock.add(p, item) return item end
	local function fake(p, id) local item = Forge.make(rng, { id = id, fake = true, tier = "Good" }); item.at = "back"; Stock.add(p, item) return item end
	local function hand(p, item) return Net.call("wanted", p, { uid = item.uid }) end
	local function ids(d) local out = {}; for i, q in Wanted.of(d) do out[i] = q.id end return out end

	t.test("four posters: the right levels, and every server finds the same ones", function()
		for d = DAY, DAY + 400 do
			local list = Wanted.of(d); t.equal(#list, #W)
			for i, q in list do
				local item = Catalog.items[q.id]; t.equal({ item.level, item.launch == true, q.week }, { W[i].level, true, W[i].week == true })
				t.equal(q.pays, Rules.round(Rules.price(q.id) * W[i].pays))
				if W[i].shop then t.no(Rules.later(W[i].shop)[q.id], q.id .. " cannot come to a small shop yet") end
			end
			t.equal(ids(d), ids(d)); if d % 50 == 0 then t.breathe() end
		end
	end)
	t.test("three are new every day, the big one stays from Monday to Sunday", function()
		local MONDAY = DAY + 4
		for d = MONDAY, MONDAY + 6 do t.equal(ids(d)[4], ids(MONDAY)[4]) end
		t.no(ids(MONDAY + 7)[4] == ids(MONDAY)[4]); t.no(ids(MONDAY - 1)[4] == ids(MONDAY)[4])
		for d = DAY, DAY + 60 do for i = 1, 3 do t.no(ids(d)[i] == ids(d + 1)[i], "the same thing two days in a row") end end
	end)
	t.test("everything gets its turn before anything comes back", function()
		for i = 1, 3 do
			local all, seen = 0, {}
			for _, id in Catalog.launch do if Catalog.items[id].level == W[i].level and not Rules.later(W[i].shop)[id] then all += 1 end end
			local from = DAY - DAY % all
			for d = from, from + all - 1 do seen[ids(d)[i]] = true end
			local n = 0; for _ in seen do n += 1 end; t.equal(n, all, W[i].level)
		end
	end)
	t.test("it pays more than any shopper", function()
		local most = 0
		for _, q in Config.SHOPPERS.chance do if q[2] >= 0.05 then most = math.max(most, q[1]) end end -- one of twenty would still pay so much
		for _, q in ipairs(W) do t.ok(q.pays >= most, q.level .. ": " .. most) end
	end)

	local ann = new("Ann")
	local function mine() return Bus.helloFor(ann).wanted end
	local list = Wanted.of(DAY)
	t.test("a real one: paid once, gone, and he learns something", function()
		t.equal(mine().day, DAY); t.equal(#mine().list, 4); t.no(mine().list[1].done); t.equal(Fake.secret(mine()), nil)
		local item, coins, data = give(ann, list[1].id), Stock.coins(ann), Profiles.get(ann); local eye, rep = data.eye, data.rep
		local ok, answer = hand(ann, item); t.ok(ok, answer); t.equal(answer, { truth = "real", coins = list[1].pays, eye = W.eye })
		t.equal({ Stock.coins(ann) - coins, data.eye - eye, data.rep - rep, Stock.get(ann, item.uid) }, { list[1].pays, W.eye, W.rep, nil }); t.equal(sold, { { "Ann", list[1].id, list[1].pays } }); t.equal(news, { { list[1].id, "real", false } })
		t.ok(mine().list[1].done); t.equal({ hand(ann, item) }, { false, "gone" }, "sent twice")
		t.equal({ hand(ann, give(ann, list[1].id)) }, { false, "You have brought this one already!" })
	end)
	t.test("a fake: no coins, it comes back as a proven fake, and it costs reputation", function()
		table.clear(news); local item, coins, rep = fake(ann, list[2].id), Stock.coins(ann), Profiles.get(ann).rep
		local ok, answer = hand(ann, item); t.ok(ok, answer); t.equal({ answer.truth, answer.coins, answer.eye }, { "fake", 0, 0 }); t.ok(next(answer.flaws), "he hears why")
		t.equal({ Stock.coins(ann), Profiles.get(ann).rep - rep, Stock.get(ann, item.uid).state }, { coins, W.wrong, "fake" }); t.no(mine().list[2].done, "the poster waits for the real one"); t.equal(news, { { list[2].id, "fake", false } })
		t.equal({ hand(ann, item) }, { false, "They only want a real one!" }, "not again")
		t.equal(#sold, 1)
	end)
	t.test("a Factory Error comes back: it is worth much more", function()
		local item = Forge.make(rng, { id = list[2].id, odd = Config.SEEN[1] }); item.at = "back"; Stock.add(ann, item); local coins = Stock.coins(ann)
		local ok, answer = hand(ann, item); t.ok(ok); t.equal({ answer.truth, answer.coins }, { "odd", 0 }); t.equal({ Stock.get(ann, item.uid).state, Stock.coins(ann) }, { "odd", coins }); t.no(mine().list[2].done)
	end)
	t.test("what cannot be handed in", function()
		local other; for _, id in Catalog.launch do if not table.find(ids(DAY), id) then other = id break end end
		t.equal({ hand(ann, give(ann, other)) }, { false, "Nobody looks for this one today!" })
		local item = give(ann, list[3].id); item.trophy = true; t.equal({ hand(ann, item) }, { false, "They only want a real one!" }); item.trophy = nil
		item.at = "auction"; t.equal({ hand(ann, item) }, { false, "It waits for the auction." }); item.at = "back"
		t.equal({ Net.call("wanted", ann, { uid = "nonsense" }) }, { false, "gone" }); t.equal({ Net.call("wanted", ann, {}) }, { false, "bad data" }); t.equal({ Net.call("wanted", Fake.player("Nobody"), { uid = "x" }) }, { false, "loading" })
		t.ok((hand(ann, item)))
	end)
	t.test("he hears it when he buys one, but not in the lesson, not before his first two customers are over, not about a fake that he knows, and not when it is done", function()
		local function toasts(id, state) local n = #Fake.sent(Net, ann, "toast"); Bus.fire("bought", ann, { id = id, state = state }, 10, "customer"); return #Fake.sent(Net, ann, "toast") - n end
		local first = Profiles.get(ann).first
		first.guests = 1; t.equal(toasts(list[4].id), 0, "one thing after the other"); first.guests = 2
		t.equal(toasts(list[4].id, "fake"), 0, "the board does not take it")
		t.equal({ toasts(list[4].id), toasts(list[2].id), toasts(list[1].id), toasts("nothing") }, { 1, 1, 0, 0 })
		ann:SetAttribute("Learning", true); t.equal(toasts(list[4].id), 0); ann:SetAttribute("Learning", nil)
	end)
	t.test("his customers bring what he still needs", function()
		local s = Wanted.sought(ann); t.equal({ s.Common, s.Rare, s.Epic, s.Legendary }, { nil, { list[2].id, W[2].chance }, nil, { list[4].id, W[4].chance } })
		t.equal(Wanted.sought(Fake.player("Nobody")), {})
		local dice, hunt, plain, got = Random.new(8), {}, {}, 0
		for i = 1, 8000 do
			local a, b = Forge.customer(dice, { level = 5, wanted = s }), Forge.customer(dice, { level = 5 })
			local la, lb = Catalog.items[a.id].level, Catalog.items[b.id].level
			hunt[la], plain[lb] = (hunt[la] or 0) + 1, (plain[lb] or 0) + 1
			if a.id == list[2].id then got += 1 end
			if i % 200 == 0 then t.breathe() end
		end
		for _, level in { "Common", "Rare", "Epic" } do t.near(hunt[level] / 8000, plain[level] / 8000, 0.035, level .. " comes as often as before") end
		t.ok(got / hunt.Rare > W[2].chance, "but this one more often: " .. got / hunt.Rare)
		for _ = 1, 300 do t.no(Forge.customer(dice, { level = 5, wanted = s, last = list[2].id }).id == list[2].id, "never twice in a row") end
	end)
	t.test("midnight: three new ones, also while he plays. The big one of the week stays done", function()
		t.ok((hand(ann, give(ann, list[4].id)))); t.ok(mine().list[4].done)
		local n = #Fake.sent(Net, ann, "wanted"); Wanted.step(); t.equal(#Fake.sent(Net, ann, "wanted"), n, "nothing new")
		time0 += 86400; Wanted.step(); t.equal(#Fake.sent(Net, ann, "wanted"), n + 1); t.equal(mine().day, DAY + 1)
		for i, q in mine().list do t.equal({ q.id, q.done }, { ids(DAY + 1)[i], i == 4 }) end
		time0 += 3 * 86400; Wanted.step(); t.no(mine().list[4].done, "a new week")
	end)
	t.test("what he has brought is there when he comes back", function()
		local now = Wanted.of(DAY + 4); t.ok((hand(ann, give(ann, now[1].id)))); local id = ann.UserId
		Profiles.leave(ann); ann = Fake.player("Ann", id); Profiles.enter(ann); t.ok(mine().list[1].done); t.equal({ hand(ann, give(ann, now[1].id)) }, { false, "You have brought this one already!" })
	end)
	t.equal(Bus.errors, 0)
end
