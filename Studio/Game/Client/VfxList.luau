--[[
	REAL OR FAKE - what every effect is made of. Client/Vfx draws them. The pictures are ours: Art/Effects.

	The rules, for every new effect too:
	1. Many layers, and every layer has one job: dark (behind everything, or light is lost in front of a bright sky), flash, pow (the jagged star), ring, wave (a ring on the ground),
	   sparks, chunks (stud bricks), dust and smoke (studded clouds that fall apart), glint, mark (what stays on the floor), light.
	2. They never go away together: the flash after 0.15 seconds, the sparks after half a second, the bricks after 1 to 2, the smoke last.
	3. Biggest after a quarter of its life, then slower and slower. Nothing grows evenly.
	4. Everything has a weight and a material: the stamp is heavy iron, a tomato is wet, an egg cracks, a pie is soft.
	5. glow only for what is light. By day everything else needs real color.

	One layer: pic = the picture, n = how many, t = when it begins (seconds), life = how long it lives { from, to }, size = studs { at first, after a quarter, at the end },
	speed = { from, to }, wide = degrees around up (180 = everywhere), out = flat over the ground, down = downwards, fall = how hard it is pulled down, drag = how soon it slows down,
	color = one, or a list for its life ("*" = the color of this moment), colors = n of every one, clear = { how clear, until when }, glow 0 to 1, bright, lit = how much the light of the place counts,
	z = nearer to the eye, film = "once" / "turn" (pictures with 16 small ones), streak = flies head first, flat = lies on the ground, ground = begins on the ground, box = begins anywhere in it,
	vary = so different their sizes are (0.28), at = beside the middle, spin = degrees per second, turn = false: stands straight, extra = not on weak devices, rate = per second (only in a loop), locked = goes with its place (only in a loop).
	Instead of a picture: light = { range, brightness, color }, screen = so much lighter becomes the picture, kick = so much it shakes.
	On the screen all lengths are units of the window, and size is the whole width. angle = where they fly (0 = up), wide = in how many degrees (360 = everywhere), glow and lit do nothing there.
]]
local List = {}
List.PICTURES = {
	Flash = "rbxassetid://106305028463808", Ring = "rbxassetid://129151940185693", Spark = "rbxassetid://132037664676290", Pow = "rbxassetid://116680568523470",
	Crack = "rbxassetid://132810070982594", Drop = "rbxassetid://117039964299013", Bolt = "rbxassetid://126068905671155", Twinkle = "rbxassetid://83643209080006",
	Bricks = "rbxassetid://83478859737603", Smoke = "rbxassetid://74733939609259",
}

local NIGHT, PLUM, SEA, EARTH = { 26, 22, 58 }, { 48, 12, 40 }, { 12, 46, 62 }, { 84, 48, 20 } -- the dark layers. Never quite black
local SAND, DUST, SOOT = { 236, 208, 160 }, { 204, 182, 158 }, { 104, 92, 122 }
local STAY = { { 0, 0.4 }, { 0.06, 1 }, { 0.78, 1 }, { 1, 0 } } -- a brick keeps its size and is gone at the end
local function brick(n) local out = {}; for i, q in STAY do out[i] = { q[1], q[2] * n } end; return out end

List.world = {
	---------------------------------------------------------------- the giant stamp hits the table
	fake = { far = 230, rigs = 2, always = true, -- always = also when the air is full already
		{ job = "dark", pic = "glow", life = 0.8, size = { 12, 24, 26 }, color = PLUM, clear = { 0.3, 0.45 }, z = -4 },
		{ job = "flash", pic = "Flash", life = 0.15, size = { 10, 27, 18 }, color = { "white", "orange" }, glow = 0.7, bright = 1.15, z = 6, clear = { 0, 0.4 } },
		{ job = "pow", pic = "Pow", life = 0.34, size = { 8, 20, 21 }, color = { "yellow", "fake", "fake" }, glow = 0.1, z = 4, clear = { 0, 0.5 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.02, life = 0.5, size = { 6, 25, 31 }, color = { "white", "orange", "fake" }, glow = 0.2, bright = 1.3, z = 3, clear = { 0, 0.9 } },
		{ job = "wave", pic = "Ring", film = "once", t = 0.02, life = 0.75, size = { 10, 36, 46 }, color = { "white", "orange", "fake" }, glow = 0.2, flat = true, ground = true, clear = { 0, 0.9 } },
		{ job = "mark", pic = "Crack", t = 0.02, life = 3, size = { 14, 18, 18 }, color = NIGHT, flat = true, ground = true, clear = { 0, 0.8 } },
		{ job = "sparks", pic = "Spark", n = 26, t = 0.03, life = { 0.3, 0.7 }, size = { 3.4, 3, 0 }, speed = { 45, 90 }, drag = 4, fall = 40, color = { "white", "yellow", "orange", "fake" }, glow = 0.6, bright = 1.6, streak = 0, z = 2 },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 13, t = 0.04, life = { 1.1, 1.9 }, size = brick(1.15), speed = { 28, 52 }, wide = 62, drag = 0.8, fall = 72, colors = { "fake", "orange", "navy" }, lit = 0.4, spin = 90 },
		{ job = "dust", pic = "Smoke", film = "once", n = 12, t = 0.06, life = { 0.9, 1.3 }, size = { 3, 7, 8 }, speed = { 18, 30 }, out = true, ground = true, at = { 0, 1.4, 0 }, drag = 3.5, color = DUST, lit = 0.5, clear = { 0, 0.95 }, spin = 40 },
		{ job = "smoke", pic = "Smoke", film = "once", n = 5, t = 0.28, life = { 1.6, 2.3 }, size = { 3, 6, 7.5 }, speed = { 2, 5 }, wide = 20, box = { 11, 1, 5 }, color = SOOT, lit = 0.5, clear = { 0, 0.95 }, spin = 25, z = -3, extra = true },
		{ light = { 30, 1.8, "fake" }, life = 0.4 }, { screen = 0.05 }, { kick = 1 },
	},
	real = { far = 230, rigs = 2, always = true,
		{ job = "dark", pic = "glow", life = 1, size = { 13, 27, 30 }, color = SEA, clear = { 0.3, 0.5 }, z = -5 },
		{ job = "rays", pic = "rays", life = 1.7, size = { 10, 31, 34 }, color = { "white", "yellow", "gold" }, glow = 0.35, z = -4, clear = { 0.1, 0.35 }, spin = 40 },
		{ job = "flash", pic = "Flash", life = 0.17, size = { 10, 27, 18 }, color = { "white", "yellow" }, glow = 0.7, bright = 1.15, z = 6, clear = { 0, 0.4 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.02, life = 0.5, size = { 6, 24, 30 }, color = { "white", "real" }, glow = 0.2, bright = 1.3, z = 3, clear = { 0, 0.9 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.12, life = 0.6, size = { 5, 20, 27 }, color = { "white", "yellow" }, glow = 0.3, bright = 1.3, z = 3, clear = { 0, 0.9 }, extra = true },
		{ job = "wave", pic = "Ring", film = "once", t = 0.02, life = 0.75, size = { 10, 36, 46 }, color = { "white", "real" }, glow = 0.2, flat = true, ground = true, clear = { 0, 0.9 } },
		{ job = "sparks", pic = "Spark", n = 20, t = 0.03, life = { 0.35, 0.7 }, size = { 3.2, 2.8, 0 }, speed = { 40, 75 }, drag = 4, fall = 30, color = { "white", "yellow", "gold" }, glow = 0.6, bright = 1.6, streak = 0, z = 2 },
		{ job = "dust", pic = "Smoke", film = "once", n = 9, t = 0.05, life = { 0.8, 1.1 }, size = { 2.5, 6, 7 }, speed = { 16, 26 }, out = true, ground = true, at = { 0, 1.2, 0 }, drag = 3.5, color = "cream", lit = 0.5, clear = { 0, 0.95 }, spin = 40 },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 8, t = 0.06, life = { 1.9, 2.8 }, size = brick(1), speed = { 38, 62 }, wide = 34, at = { -7, -1, 0 }, drag = 2, fall = 26, colors = { "real", "yellow", "blue", "pink" }, lit = 0.4, spin = 120 },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 8, t = 0.32, life = { 1.9, 2.8 }, size = brick(1), speed = { 38, 62 }, wide = 34, at = { 7, -1, 0 }, drag = 2, fall = 26, colors = { "real", "yellow", "blue", "pink" }, lit = 0.4, spin = 120 },
		{ job = "glint", pic = "Twinkle", n = 12, t = 0.3, life = { 0.5, 1 }, size = { 0, 2.1, 0 }, box = { 14, 11, 7 }, color = { "white", "yellow" }, glow = 0.5, bright = 1.8, turn = false, z = 3 },
		{ job = "glint", pic = "Twinkle", n = 10, t = 1, life = { 0.5, 1.1 }, size = { 0, 2, 0 }, box = { 18, 12, 8 }, color = { "white", "yellow" }, glow = 0.5, bright = 1.8, turn = false, z = 3, extra = true },
		{ light = { 30, 1.4, "yellow" }, life = 0.5 }, { screen = 0.05 }, { kick = 0.8 },
	},
	arrive = { far = 200, -- the next item stands on the stage
		{ job = "dark", pic = "glow", life = 0.5, size = { 6, 13, 14 }, color = NIGHT, clear = { 0.45, 0.4 }, z = -4 },
		{ job = "ring", pic = "Ring", film = "once", life = 0.5, size = { 3, 13, 16 }, color = { "white", "royal" }, glow = 0.2, z = 2, clear = { 0, 0.9 } },
		{ job = "dust", pic = "Smoke", film = "once", n = 8, t = 0.02, life = { 0.6, 0.95 }, size = { 2, 4, 4.6 }, speed = { 9, 15 }, out = true, at = { 0, -2.5, 0 }, drag = 3.5, color = "cream", lit = 0.4, clear = { 0, 0.95 }, spin = 40 },
		{ job = "glint", pic = "Twinkle", n = 7, t = 0.15, life = { 0.4, 0.8 }, size = { 0, 1.7, 0 }, box = { 8, 6, 5 }, color = { "white", "yellow" }, glow = 0.5, bright = 1.6, turn = false, z = 3 },
	},

	---------------------------------------------------------------- what is thrown: wet, brittle, soft. No flash and no light, food does not burn
	tomato = { far = 160, rigs = 6,
		{ job = "pow", pic = "Pow", life = 0.24, size = { 2, 6.4, 6.8 }, color = { "red", { 178, 24, 34 } }, z = 1.5, clear = { 0, 0.55 } },
		{ job = "drops", pic = "Drop", n = 16, life = { 0.45, 0.8 }, size = { 1.5, 1.3, 0 }, speed = { 14, 30 }, wide = 110, drag = 0.6, fall = 62, color = { "red", { 196, 30, 40 } }, streak = 0, lit = 0.3, z = 1 },
		{ job = "seeds", pic = "Drop", n = 6, t = 0.02, life = { 0.4, 0.7 }, size = { 0.5, 0.45, 0 }, speed = { 16, 26 }, wide = 100, fall = 55, color = { 255, 214, 120 }, streak = 0, lit = 0.3, z = 1.2, extra = true },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 3, t = 0.02, life = { 0.7, 1.1 }, size = brick(0.7), speed = { 12, 22 }, wide = 80, fall = 50, colors = { "red", "green" }, lit = 0.4, spin = 90 },
		{ job = "smoke", pic = "Smoke", film = "once", n = 3, t = 0.05, life = { 0.5, 0.8 }, size = { 1.4, 3, 3.6 }, speed = { 2, 6 }, drag = 3, color = { 255, 128, 118 }, lit = 0.3, clear = { 0.1, 0.9 } },
		{ job = "drip", pic = "Drop", n = 3, t = 0.22, life = { 0.5, 0.8 }, size = { 0.4, 0.8, 0.6 }, speed = { 0.5, 1 }, down = true, wide = 10, box = { 2.6, 1.4, 0.4 }, fall = 16, color = { 206, 32, 42 }, streak = 0, lit = 0.3, z = 1.5, extra = true },
	},
	egg = { far = 160, rigs = 6,
		{ job = "pow", pic = "Pow", life = 0.2, size = { 1.8, 5.4, 5.8 }, color = { "white", "cream" }, z = 1.5, clear = { 0, 0.5 } },
		{ job = "shell", pic = "Bricks", film = "turn", n = 9, life = { 0.6, 1 }, size = brick(0.55), speed = { 18, 32 }, wide = 100, drag = 0.8, fall = 60, color = "white", lit = 0.4, spin = 200 }, -- the shell flies first and far, it is light and brittle
		{ job = "yolk", pic = "Drop", n = 8, t = 0.03, life = { 0.6, 0.95 }, size = { 1.6, 1.4, 0 }, speed = { 8, 16 }, wide = 100, drag = 1.6, fall = 34, color = { "yellow", "orange" }, streak = 0.3, lit = 0.2, z = 1.4 }, -- the yolk is thick, it follows slowly
		{ job = "drops", pic = "Drop", n = 6, t = 0.02, life = { 0.4, 0.7 }, size = { 0.8, 0.7, 0 }, speed = { 12, 22 }, wide = 110, fall = 50, color = "cream", clear = { 0.15, 0.7 }, streak = 0, lit = 0.3, z = 1, extra = true },
		{ job = "smoke", pic = "Smoke", film = "once", n = 2, t = 0.04, life = { 0.4, 0.6 }, size = { 1.2, 2.4, 2.8 }, speed = { 2, 5 }, drag = 3, color = "cream", lit = 0.3, clear = { 0.15, 0.9 } },
		{ job = "drip", pic = "Drop", n = 3, t = 0.25, life = { 0.7, 1 }, size = { 0.4, 1, 0.7 }, speed = { 0.3, 0.8 }, down = true, wide = 8, box = { 2, 1, 0.4 }, fall = 9, color = "yellow", streak = 0.4, lit = 0.2, z = 1.5, extra = true },
	},
	pie = { far = 160, rigs = 6,
		{ job = "pow", pic = "Pow", life = 0.22, size = { 1.8, 5, 5.4 }, color = { "cream", "white" }, z = 1.2, clear = { 0, 0.5 } },
		{ job = "cream", pic = "Smoke", film = "once", n = 6, life = { 0.8, 1.2 }, size = { 1.6, 3.8, 4.6 }, speed = { 7, 13 }, wide = 120, drag = 4.5, fall = 5, color = "white", lit = 0.3, clear = { 0, 0.95 }, spin = 50, z = 1 }, -- soft: slow at once, and it stays longest
		{ job = "crust", pic = "Bricks", film = "turn", n = 5, t = 0.02, life = { 0.7, 1.2 }, size = brick(0.75), speed = { 14, 26 }, wide = 90, drag = 0.6, fall = 55, colors = { "brown", "orange" }, lit = 0.4, spin = 120 },
		{ job = "crumbs", pic = "Bricks", film = "turn", n = 8, t = 0.02, life = { 0.4, 0.8 }, size = brick(0.35), speed = { 16, 30 }, wide = 110, drag = 1, fall = 50, color = { 222, 156, 92 }, lit = 0.4, extra = true },
		{ job = "drops", pic = "Drop", n = 5, t = 0.05, life = { 0.5, 0.8 }, size = { 0.8, 0.7, 0 }, speed = { 10, 18 }, wide = 100, fall = 45, color = "red", streak = 0, lit = 0.3, z = 1.4 },
	},

	---------------------------------------------------------------- the looks people buy (Fx)
	stars = { far = 230, -- the first moment. The stars that fall afterwards: starfall
		{ job = "dark", pic = "glow", life = 1.2, size = { 10, 24, 27 }, color = NIGHT, clear = { 0.35, 0.5 }, z = -5 },
		{ job = "rays", pic = "rays", life = 1.9, size = { 8, 27, 30 }, color = { "yellow", "pink" }, glow = 0.35, z = -4, clear = { 0.25, 0.4 }, spin = 35 },
		{ job = "flash", pic = "Flash", life = 0.18, size = { 8, 24, 16 }, color = { "white", "yellow" }, glow = 0.7, bright = 1.15, z = 5, clear = { 0, 0.4 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.03, life = 0.6, size = { 4, 20, 26 }, color = { "white", "yellow", "pink" }, glow = 0.3, z = 3, clear = { 0, 0.9 } },
		{ job = "sparks", pic = "Spark", n = 18, t = 0.03, life = { 0.4, 0.8 }, size = { 3, 2.4, 0 }, speed = { 30, 60 }, drag = 3.5, fall = 24, color = { "white", "yellow", "pink" }, glow = 0.6, bright = 1.6, streak = 0, z = 2 },
		{ job = "stars", pic = "star", n = 12, t = 0.05, life = { 1, 1.6 }, size = { { 0, 0.5 }, { 0.12, 1.7 }, { 0.7, 1.5 }, { 1, 0 } }, speed = { 24, 42 }, wide = 110, drag = 1.6, fall = 34, spin = 160, z = 1 },
		{ job = "glint", pic = "Twinkle", n = 14, t = 0.5, life = { 0.5, 1 }, size = { 0, 2, 0 }, box = { 20, 14, 8 }, color = { "white", "yellow" }, glow = 0.5, bright = 1.8, turn = false, z = 3 },
		{ job = "dust", pic = "Twinkle", n = 16, t = 1.2, life = { 1, 1.8 }, size = { 0, 0.9, 0 }, box = { 20, 12, 8 }, speed = { 1, 3 }, down = true, wide = 20, color = { "yellow", "pink" }, glow = 0.4, bright = 1.5, turn = false, extra = true },
		{ light = { 28, 1.2, "yellow" }, life = 0.5 },
	},
	starfall = { far = 230, rigs = 5,
		{ job = "stars", pic = "star", n = 4, life = { 1.3, 1.8 }, size = { { 0, 0.4 }, { 0.12, 1.7 }, { 0.8, 1.5 }, { 1, 0 } }, box = { 22, 1, 6 }, at = { 0, 0, -4 }, z = -2, speed = { 9, 14 }, down = true, wide = 8, fall = 9, spin = 140 },
		{ job = "tail", pic = "Spark", n = 5, t = 0.02, life = { 0.7, 1.1 }, size = { 3, 2.6, 0 }, box = { 22, 1, 6 }, at = { 0, 0, -4 }, z = -2, speed = { 16, 24 }, down = true, wide = 6, color = { "white", "yellow" }, glow = 0.5, streak = 0 },
	},
	cloud = { far = 230, rigs = 1, -- it gets dark over the item, then the lightning comes out of it
		{ job = "dark", pic = "glow", life = 2.6, size = { 16, 34, 34 }, color = NIGHT, clear = { 1, 0.35, 0.7 }, z = -2 },
		{ job = "cloud", pic = "Smoke", film = "once", n = 9, life = { 2.4, 3 }, size = { 5, 10, 12 }, box = { 17, 2, 6 }, speed = { 0.5, 1.5 }, color = { 88, 84, 134 }, lit = 0.3, clear = { 0, 0.95 }, spin = 14 },
		{ job = "cloud", pic = "Smoke", film = "once", n = 5, t = 0.15, life = { 2.2, 2.8 }, size = { 4, 7, 8 }, box = { 13, 1, 4 }, speed = { 0.5, 1.5 }, color = { 142, 138, 190 }, lit = 0.3, clear = { 0, 0.95 }, spin = 14, z = 2 },
	},
	strike = { far = 230, rigs = 4, -- where the lightning hits
		{ job = "dark", pic = "glow", life = 0.6, size = { 7, 15, 17 }, color = NIGHT, clear = { 0.3, 0.4 }, z = -3 },
		{ job = "flash", pic = "Flash", life = 0.14, size = { 7, 17, 12 }, color = { "white", "yellow" }, glow = 0.8, bright = 1.3, z = 4, clear = { 0, 0.4 } },
		{ job = "pow", pic = "Pow", life = 0.26, size = { 4, 9.5, 10 }, color = { "white", "yellow" }, glow = 0.3, z = 3, clear = { 0, 0.4 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.02, life = 0.45, size = { 3, 12, 16 }, color = { "white", "yellow" }, glow = 0.3, z = 2, clear = { 0, 0.9 } },
		{ job = "mark", pic = "Crack", t = 0.02, life = 1.8, size = { 6, 8, 8 }, color = NIGHT, flat = true, ground = true, clear = { 0, 0.7 } },
		{ job = "sparks", pic = "Spark", n = 18, t = 0.02, life = { 0.25, 0.6 }, size = { 2.4, 2, 0 }, speed = { 30, 65 }, drag = 4, fall = 50, color = { "white", "yellow", "orange" }, glow = 0.7, bright = 1.8, streak = 0, z = 2 },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 8, t = 0.03, life = { 0.6, 1.1 }, size = brick(0.7), speed = { 18, 34 }, wide = 70, fall = 65, colors = { "yellow", "navylight" }, lit = 0.3, spin = 120 },
		{ job = "smoke", pic = "Smoke", film = "once", n = 4, t = 0.18, life = { 0.9, 1.4 }, size = { 2, 4, 5 }, speed = { 3, 6 }, wide = 25, color = SOOT, lit = 0.4, clear = { 0.1, 0.9 }, z = -1 },
		{ light = { 30, 2, "yellow" }, life = 0.22 }, { screen = 0.05 }, { kick = 0.55 },
	},
	boom = { far = 280, rigs = 5, -- a rocket bursts. "*" = its color
		{ job = "dark", pic = "glow", life = 1.1, size = { 8, 24, 28 }, color = NIGHT, clear = { 0.4, 0.4 }, z = -4 },
		{ job = "flash", pic = "Flash", life = 0.15, size = { 5, 16, 11 }, color = "white", glow = 0.8, bright = 1.3, z = 3, clear = { 0, 0.4 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.02, life = 0.5, size = { 3, 17, 22 }, color = { "white", "*" }, glow = 0.3, z = 1, clear = { 0, 0.9 }, extra = true },
		{ job = "shell", pic = "Spark", n = 34, life = { 0.9, 1.3 }, size = { { 0, 3 }, { 0.3, 2.7 }, { 1, 0 } }, speed = { 30, 34 }, drag = 2.6, fall = 9, color = { "white", "*", "*" }, glow = 0.35, bright = 1.8, streak = 0 },
		{ job = "bricks", pic = "Bricks", film = "turn", n = 24, t = 0.04, life = { 1.2, 1.8 }, size = brick(1.15), speed = { 17, 22 }, drag = 2.2, fall = 9, color = "*", bright = 1.3, spin = 90 },
		{ job = "heart", pic = "Bricks", film = "turn", n = 9, t = 0.06, life = { 0.9, 1.3 }, size = brick(0.85), speed = { 6, 10 }, drag = 2, fall = 7, color = "yellow", bright = 1.3, extra = true },
		{ job = "smoke", pic = "Smoke", film = "once", n = 4, t = 0.2, life = { 1.4, 2 }, size = { 3, 5.5, 7 }, speed = { 3, 7 }, drag = 2, color = { 196, 190, 220 }, clear = { 0.25, 0.85 }, lit = 0.4, z = -3, extra = true },
		{ job = "crackle", pic = "Twinkle", n = 14, t = 0.75, life = { 0.2, 0.5 }, size = { 0, 2, 0 }, box = { 17, 15, 12 }, color = { "white", "yellow" }, glow = 0.6, bright = 2, turn = false, z = 1 },
	},
	tail = { -- flies with the rocket
		{ job = "glow", pic = "glow", rate = 14, life = 0.25, size = { 1.5, 1.5, 0.5 }, color = { "white", "orange" }, glow = 0.8, locked = true, z = 0.5 },
		{ job = "sparks", pic = "Spark", rate = 46, life = { 0.25, 0.5 }, size = { 1.7, 1.4, 0 }, at = { 0, -0.7, 0 }, speed = { 6, 14 }, down = true, wide = 24, fall = 12, color = { "white", "yellow", "orange" }, glow = 0.6, bright = 1.6, streak = 0 },
		{ job = "smoke", pic = "Smoke", film = "once", rate = 15, life = { 0.5, 0.9 }, size = { 0.7, 1.7, 2 }, at = { 0, -0.9, 0 }, speed = { 1, 3 }, down = true, wide = 30, color = "cream", lit = 0.4, clear = { 0.1, 0.9 }, extra = true },
	},
	launch = { far = 280, rigs = 5, -- the rocket leaves the ground
		{ job = "flash", pic = "Flash", life = 0.12, size = { 2, 5, 3 }, color = { "white", "orange" }, glow = 0.7, bright = 1.15, clear = { 0, 0.4 }, z = 1 },
		{ job = "smoke", pic = "Smoke", film = "once", n = 4, life = { 0.6, 1 }, size = { 1.2, 2.6, 3.2 }, speed = { 5, 10 }, drag = 3, color = "cream", lit = 0.4, clear = { 0, 0.9 } },
	},

	---------------------------------------------------------------- my shop
	sale = { far = 120, rigs = 4, -- something was sold: where it stood
		{ job = "dark", pic = "glow", life = 0.4, size = { 1.6, 4.4, 4.8 }, color = EARTH, clear = { 0.4, 0.4 }, z = -0.6 },
		{ job = "flash", pic = "Flash", life = 0.14, size = { 1.4, 5, 3.4 }, color = { "white", "yellow" }, glow = 0.6, bright = 1.2, z = 1, clear = { 0, 0.4 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.03, life = 0.42, size = { 1, 4.4, 5.6 }, color = { "white", "yellow" }, glow = 0.3, z = 0.8, clear = { 0, 0.9 } },
		{ job = "coins", pic = "coin", n = 7, t = 0.04, life = { 0.8, 1.1 }, size = { { 0, 0.3 }, { 0.1, 0.95 }, { 0.75, 0.85 }, { 1, 0 } }, speed = { 10, 16 }, wide = 32, drag = 0.4, fall = 34, spin = 120, z = 1 },
		{ job = "sparks", pic = "Spark", n = 9, t = 0.03, life = { 0.25, 0.5 }, size = { 1, 0.8, 0 }, speed = { 9, 18 }, drag = 4, fall = 12, color = { "white", "yellow", "gold" }, glow = 0.6, streak = 0, z = 0.8, extra = true },
		{ job = "glint", pic = "Twinkle", n = 6, t = 0.16, life = { 0.4, 0.8 }, size = { 0, 1.1, 0 }, box = { 3.4, 3, 2 }, color = { "white", "yellow" }, glow = 0.5, bright = 1.6, turn = false, z = 1.2 },
	},
	site = { far = 200, rigs = 2, -- the old shop is gone, the new one begins to fall into place. size 1 = 30 studs wide
		{ job = "dark", pic = "glow", life = 0.9, size = { 20, 44, 48 }, color = NIGHT, clear = { 0.5, 0.4 }, z = -6, at = { 0, 8, 0 } },
		{ job = "wave", pic = "Ring", film = "once", life = 0.8, size = { 16, 52, 64 }, color = { "white", "yellow" }, glow = 0.2, flat = true, ground = true, clear = { 0, 0.9 } },
		{ job = "dust", pic = "Smoke", film = "once", n = 20, t = 0.03, life = { 1.1, 1.7 }, size = { 4, 9, 11 }, speed = { 26, 40 }, out = true, ground = true, at = { 0, 3, 0 }, drag = 3, color = SAND, lit = 0.6, clear = { 0, 0.95 }, spin = 30 },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 9, t = 0.05, life = { 1, 1.6 }, size = brick(1.5), speed = { 26, 44 }, wide = 55, fall = 62, colors = { "cream", "orange" }, lit = 0.5, spin = 90, ground = true },
	},
	knock = { far = 200, rigs = 4, -- a row of bricks lands
		{ job = "dust", pic = "Smoke", film = "once", n = 7, life = { 0.6, 1 }, size = { 2.5, 5, 6 }, speed = { 14, 22 }, out = true, drag = 3.5, color = SAND, lit = 0.6, clear = { 0, 0.95 }, spin = 30 },
		{ job = "sparks", pic = "Spark", n = 8, life = { 0.25, 0.5 }, size = { 2.4, 2, 0 }, speed = { 20, 36 }, wide = 90, drag = 3, fall = 30, color = { "white", "yellow" }, glow = 0.5, streak = 0, extra = true },
	},
	built = { far = 200, rigs = 2, -- and there it stands
		{ job = "dark", pic = "glow", life = 1, size = { 22, 50, 54 }, color = SEA, clear = { 0.45, 0.45 }, z = -14 },
		{ job = "rays", pic = "rays", life = 2, size = { 16, 58, 64 }, color = { "white", "yellow" }, glow = 0.35, z = -12, clear = { 0.2, 0.4 }, spin = 30 },
		{ job = "flash", pic = "Flash", life = 0.18, size = { 14, 44, 30 }, color = { "white", "yellow" }, glow = 0.6, bright = 1.1, z = 14, clear = { 0, 0.4 } },
		{ job = "wave", pic = "Ring", film = "once", t = 0.03, life = 0.9, size = { 16, 58, 72 }, color = { "white", "yellow", "gold" }, glow = 0.3, flat = true, ground = true, clear = { 0, 0.9 } },
		{ job = "dust", pic = "Smoke", film = "once", n = 12, t = 0.03, life = { 0.9, 1.4 }, size = { 3, 7, 9 }, speed = { 24, 38 }, out = true, ground = true, at = { 0, 2, 0 }, drag = 3, color = "cream", lit = 0.6, clear = { 0, 0.95 }, spin = 30 },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 8, t = 0.08, life = { 2, 3 }, size = brick(1.5), speed = { 46, 74 }, wide = 32, at = { -12, 4, 0 }, drag = 1.8, fall = 26, colors = { "real", "yellow", "blue", "pink" }, lit = 0.4, spin = 120 },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 8, t = 0.3, life = { 2, 3 }, size = brick(1.5), speed = { 46, 74 }, wide = 32, at = { 12, 4, 0 }, drag = 1.8, fall = 26, colors = { "real", "yellow", "blue", "pink" }, lit = 0.4, spin = 120 },
		{ job = "glint", pic = "Twinkle", n = 16, t = 0.35, life = { 0.5, 1.1 }, size = { 0, 4, 0 }, box = { 30, 24, 30 }, color = { "white", "yellow" }, glow = 0.5, bright = 1.8, turn = false, z = 6 },
		{ light = { 40, 1.2, "yellow" }, life = 0.6 },
	},

	---------------------------------------------------------------- goes on and on: something very rare stands here. "*" = the color of its level. Quiet, it must not hide a flaw
	aura = { far = 110,
		{ job = "dark", pic = "glow", rate = 0.9, life = 2.4, size = { { 0, 5 }, { 0.5, 6.4 }, { 1, 5 } }, color = NIGHT, clear = { 1, 0.62, 0.6 }, z = -2.8, locked = true, speed = { 0, 0 } },
		{ job = "glow", pic = "glow", rate = 1.1, life = 2, size = { { 0, 3.6 }, { 0.5, 5 }, { 1, 3.6 } }, color = "*", clear = { 1, 0.6, 0.55 }, glow = 0.3, z = -2.5, locked = true },
		{ job = "rays", pic = "rays", rate = 0.45, life = 4.4, size = { { 0, 6 }, { 0.5, 7.6 }, { 1, 6 } }, color = "*", clear = { 1, 0.55, 0.6 }, glow = 0.35, z = -2.6, spin = 22, locked = true },
		{ job = "dust", pic = "Twinkle", rate = 5, life = { 1.4, 2.2 }, size = { 0, 0.42, 0 }, box = { 4.4, 0.6, 3 }, at = { 0, -1.8, 0 }, speed = { 1.4, 2.4 }, wide = 8, color = { "white", "*" }, glow = 0.5, bright = 1.6, turn = false },
		{ job = "glint", pic = "Twinkle", rate = 1.6, life = { 0.45, 0.8 }, size = { 0, 0.85, 0 }, box = { 3.6, 3.8, 2.4 }, color = "white", glow = 0.6, bright = 1.8, turn = false, z = 1 },
	},
}

---------------------------------------------------------------- on the screen
List.screen = {
	stamp = { -- my own stamp comes down. "*" = its color. Behind the word, so it can always be read
		{ job = "dark", pic = "glow", life = 0.6, size = { 260, 560, 600 }, color = NIGHT, clear = { 0.35, 0.45 } },
		{ job = "pow", pic = "Pow", life = 0.3, size = { 180, 470, 490 }, color = { "white", "*" }, clear = { 0.05, 0.45 } },
		{ job = "flash", pic = "Flash", life = 0.15, size = { 180, 620, 420 }, color = "white", glow = 0.8, clear = { 0, 0.35 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.02, life = 0.45, size = { 130, 480, 600 }, color = { "white", "*" }, glow = 0.2, clear = { 0, 0.9 } },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 11, t = 0.03, life = { 0.6, 1 }, size = brick(40), speed = { 320, 620 }, drag = 0.5, fall = 1500, colors = { "*", "navylight" } },
		{ job = "dust", pic = "Smoke", film = "once", n = 7, t = 0.05, life = { 0.6, 1 }, size = { 50, 120, 140 }, box = { 260, 40 }, speed = { 90, 210 }, drag = 2, color = "cream", clear = { 0.05, 0.9 }, spin = 40 },
	},
	stars = { -- the same looks as in the world, small
		{ job = "rays", pic = "rays", life = 1.3, size = { 200, 560, 600 }, color = { "yellow", "pink" }, glow = 0.2, clear = { 0.35, 0.4 }, spin = 40 },
		{ job = "ring", pic = "Ring", film = "once", t = 0.05, life = 0.5, size = { 100, 430, 540 }, color = { "white", "yellow" }, glow = 0.3, clear = { 0, 0.9 } },
		{ job = "stars", pic = "star", n = 13, t = 0.02, life = { 0.8, 1.3 }, size = { { 0, 12 }, { 0.15, 60 }, { 0.7, 52 }, { 1, 0 } }, speed = { 420, 720 }, drag = 2, fall = 620, spin = 160 },
		{ job = "glint", pic = "Twinkle", n = 12, t = 0.3, life = { 0.4, 0.8 }, size = { 0, 44, 0 }, box = { 460, 260 }, color = { "white", "yellow" }, glow = 0.5, turn = false },
	},
	thunder = {
		{ job = "ring", pic = "Ring", film = "once", life = 0.4, size = { 100, 460, 580 }, color = { "white", "yellow" }, glow = 0.4, clear = { 0, 0.9 } },
		{ job = "bolts", pic = "bolt", n = 8, life = { 0.5, 0.9 }, size = { { 0, 20 }, { 0.12, 74 }, { 0.6, 62 }, { 1, 0 } }, speed = { 480, 780 }, drag = 2.6, fall = 500, spin = 60 },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 12, t = 0.03, life = { 0.5, 0.9 }, size = brick(30), speed = { 380, 700 }, drag = 0.6, fall = 1400, color = "yellow" },
		{ job = "smoke", pic = "Smoke", film = "once", n = 5, t = 0.12, life = { 0.8, 1.2 }, size = { 60, 130, 160 }, box = { 240, 60 }, speed = { 30, 90 }, color = SOOT, clear = { 0.15, 0.9 } },
	},
	fireworks = {
		{ job = "ring", pic = "Ring", film = "once", life = 0.5, size = { 90, 480, 620 }, color = { "white", "pink" }, glow = 0.3, clear = { 0, 0.9 } },
		{ job = "shell", pic = "Bricks", film = "turn", n = 9, t = 0.02, life = { 0.8, 1.2 }, size = brick(40), speed = { 560, 640 }, drag = 2.2, fall = 420, colors = { "yellow", "pink", "blue" } },
		{ job = "heart", pic = "Bricks", film = "turn", n = 9, t = 0.05, life = { 0.6, 1 }, size = brick(30), speed = { 240, 300 }, drag = 2, fall = 380, color = "white" },
		{ job = "crackle", pic = "Twinkle", n = 14, t = 0.45, life = { 0.2, 0.5 }, size = { 0, 50, 0 }, box = { 520, 320 }, color = { "white", "yellow" }, glow = 0.5, turn = false },
	},
	reward = { -- a big moment: rank up, a new shop, the first tool. "*" = its color
		{ job = "dark", pic = "glow", life = 1.6, size = { 420, 900, 960 }, color = NIGHT, clear = { 0.3, 0.5 } },
		{ job = "flash", pic = "Flash", t = 0.04, life = 0.18, size = { 200, 760, 500 }, color = "white", glow = 0.8, clear = { 0, 0.35 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.05, life = 0.55, size = { 120, 620, 780 }, color = { "white", "*" }, glow = 0.3, clear = { 0, 0.9 } },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 7, t = 0.1, life = { 1.2, 1.9 }, size = brick(40), at = { -170, 60 }, speed = { 520, 900 }, angle = -18, wide = 60, drag = 1.4, fall = 760, colors = { "*", "yellow", "white" } },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 7, t = 0.24, life = { 1.2, 1.9 }, size = brick(40), at = { 170, 60 }, speed = { 520, 900 }, angle = 18, wide = 60, drag = 1.4, fall = 760, colors = { "*", "yellow", "white" } },
		{ job = "glint", pic = "Twinkle", n = 12, t = 0.4, life = { 0.4, 0.9 }, size = { 0, 58, 0 }, box = { 520, 300 }, color = { "white", "yellow" }, glow = 0.5, turn = false },
		{ job = "glint", pic = "Twinkle", n = 9, t = 1.1, life = { 0.4, 0.9 }, size = { 0, 46, 0 }, box = { 560, 320 }, color = { "white", "yellow" }, glow = 0.5, turn = false, extra = true },
	},
	party = { -- the lesson is over: two cannons from below, and it rains from above. Not green and red: they mean REAL and FAKE
		{ job = "confetti", pic = "Bricks", film = "turn", n = 7, life = { 2, 3 }, size = brick(42), at = { -430, 260 }, speed = { 900, 1350 }, angle = 22, wide = 40, drag = 1.3, fall = 620, colors = { "yellow", "pink", "blue", "purple", "orange", "teal" } },
		{ job = "confetti", pic = "Bricks", film = "turn", n = 7, t = 0.2, life = { 2, 3 }, size = brick(42), at = { 430, 260 }, speed = { 900, 1350 }, angle = -22, wide = 40, drag = 1.3, fall = 620, colors = { "yellow", "pink", "blue", "purple", "orange", "teal" } },
		{ job = "rain", pic = "Bricks", film = "turn", n = 5, t = 0.7, life = { 2.4, 3.4 }, size = brick(34), box = { 960, 20 }, at = { 0, -320 }, speed = { 40, 120 }, angle = 180, wide = 30, drag = 0.8, fall = 220, colors = { "yellow", "pink", "blue", "purple", "orange", "teal" }, extra = true },
		{ job = "glint", pic = "Twinkle", n = 16, t = 0.5, life = { 0.5, 1 }, size = { 0, 56, 0 }, box = { 900, 420 }, color = { "white", "yellow" }, glow = 0.5, turn = false },
	},
	burst = { -- coins jump out of here
		{ job = "dark", pic = "glow", life = 0.45, size = { 70, 200, 220 }, color = EARTH, clear = { 0.35, 0.4 } },
		{ job = "flash", pic = "Flash", life = 0.14, size = { 60, 210, 150 }, color = { "white", "yellow" }, glow = 0.7, clear = { 0, 0.4 } },
		{ job = "ring", pic = "Ring", film = "once", t = 0.02, life = 0.4, size = { 40, 170, 220 }, color = { "white", "yellow" }, glow = 0.3, clear = { 0, 0.9 } },
		{ job = "glint", pic = "Twinkle", n = 7, t = 0.06, life = { 0.3, 0.6 }, size = { 0, 34, 0 }, speed = { 60, 240 }, drag = 3, color = { "white", "yellow" }, glow = 0.5, turn = false },
	},
	coin = { -- one of them arrives
		{ job = "ring", pic = "Ring", film = "once", life = 0.3, size = { 20, 76, 94 }, color = { "white", "yellow" }, glow = 0.3, clear = { 0, 0.9 } },
		{ job = "glint", pic = "Twinkle", n = 5, life = { 0.25, 0.5 }, size = { 0, 26, 0 }, speed = { 60, 170 }, drag = 3, color = { "white", "yellow" }, glow = 0.5, turn = false },
	},
	tick = { -- a small stamp on a card
		{ job = "ring", pic = "Ring", film = "once", life = 0.35, size = { 40, 130, 160 }, color = { "white", "*" }, glow = 0.2, clear = { 0, 0.9 } },
		{ job = "dust", pic = "Smoke", film = "once", n = 5, life = { 0.4, 0.7 }, size = { 16, 40, 48 }, speed = { 70, 150 }, drag = 3, color = "cream", clear = { 0.1, 0.9 } },
		{ job = "chunks", pic = "Bricks", film = "turn", n = 6, life = { 0.4, 0.7 }, size = brick(20), speed = { 140, 280 }, drag = 0.8, fall = 800, color = "*" },
	},
}
return List
