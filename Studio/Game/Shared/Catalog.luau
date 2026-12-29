--[[
	REAL OR FAKE - what the Guidebook knows about all 94 items. The words come from Item List.md, short enough for a phone.
	The models are built by MapBuilder.Collection, the names of the items (boltbot ...) are the same there.

	Catalog.items.boltbot = {
		id = "boltbot", name = "Boltbot", family = "Robots", level = "Common", launch = true, about = "one short sentence",
		count = { "6 big rivets on the chest", "Only 5 big rivets" },      -- the real one, the fake. The same for color, label, seams
		weight = { 120, 80 },                                          -- gram: real, fake
		uv = { mark = "star", at = "left foot", wrong = { ... } },     -- wrong = what a fake can show: { mark, at } or {} for nothing at all
		serial = { "B", "8" },                                         -- first letters of the number: real, fake. "" = no number, only a line
	}
	Catalog.order     all ids in the order of the Guidebook
	Catalog.families  { Robots = { "boltbot", ... }, ... }   and   Catalog.familyOrder
	Catalog.launch    only the ids that are in the game now
]]
local Catalog = { items = {}, order = {}, families = {}, familyOrder = {}, launch = {} }

local function add(family, launch, level, id, name, about, count, color, label, seams, weight, uv, serial)
	local mark = { mark = uv[1], at = uv[2], wrong = {} }
	for i = 3, #uv do table.insert(mark.wrong, uv[i]) end
	Catalog.items[id] = {
		id = id, name = name, family = family, level = level, launch = launch, about = about,
		count = count, color = color, label = label, seams = seams, weight = weight, uv = mark, serial = serial,
	}
	table.insert(Catalog.order, id)
	if not Catalog.families[family] then Catalog.families[family] = {}; table.insert(Catalog.familyOrder, family) end
	table.insert(Catalog.families[family], id)
	if launch then table.insert(Catalog.launch, id) end
end
-- the usual fake marks: nothing at all, or the right mark in the wrong place
local function mark(name, at, wrongAt) return { name, at, {}, { name, wrongAt } } end

---------------------------------------------------------------- Robots
add("Robots", true, "Common", "boltbot", "Boltbot", "Teal wind-up robot with a red pan as a hat",
	{ "6 big rivets on the chest", "Only 5 big rivets" }, { "Left eye is red", "Left eye is orange" }, { "BOLTBOT", "BOLTB0T" }, { "Fold on the chest is straight", "The fold is crooked" },
	{ 120, 80 }, mark("star", "left foot", "right foot"), { "B", "8" })
add("Robots", true, "Rare", "aibark", "Aibark", "Silver robot puppy with a glass face",
	{ "3 toes on every paw", "One paw has 2 toes" }, { "Gold ring on the chest button", "The ring is pale gold" }, { "AIBARK", "AIBRAK" }, { "Grooves in the ears are straight", "One groove is crooked" },
	{ 180, 130 }, mark("bone", "belly", "back"), { "A", "4" })
add("Robots", true, "Epic", "grimjaw", "Grimjaw", "Gray robot dinosaur with a big jaw",
	{ "5 plates on the back", "Only 4 plates" }, { "Gold toes", "Toes are pale gold" }, { "GRIMJAW", "GRIMJAV" }, { "2 clean red bars on the legs", "The red bars are smeared" },
	{ 350, 260 }, mark("claw", "tail", "leg"), { "GJ", "CJ" })
add("Robots", true, "Legendary", "goldenboltbot", "Golden Boltbot", "The robot from the fountain, in deep gold",
	{ "8 big rivets on the chest", "Only 6 big rivets" }, { "Left eye is red", "Left eye is orange" }, { "BOLTBOT GOLD", "BOLTBOT G0LD" }, { "Clean gold everywhere", "Teal shines through the gold" },
	{ 900, 120 }, { "crown", "left foot", { "star", "left foot" } }, { "G", "6" })
add("Robots", true, "Mythic", "machinoman", "Machino Man", "Big red tin robot in a coat, full of gears",
	{ "7 gears in the chest", "Only 6 gears" }, { "Both ear lamps are amber", "One ear lamp is pale" }, { "MACHINO MAN", "MACHINO MEN" }, { "All gears turn each other", "One gear is only painted" },
	{ 95, 120 }, { "ring", "inside the chest", { "ring", "outside the chest" } }, { "00", "OO" })

---------------------------------------------------------------- Cards
add("Cards", true, "Common", "winklo", "Winklo", "Yellow card, a one-eyed monster waves",
	{ "3 stars beside BIG WINK", "Only 2 stars" }, { "The 40 is red", "The 40 is dark red" }, { "WINKLO", "WINKL0" }, { "The picture is sharp", "Pink shadow beside the monster" },
	{ 30, 22 }, mark("eye", "top left", "top right"), { "W", "VV" })
add("Cards", true, "Rare", "splashtle", "Splashtle", "Blue card, a water snail with a fountain",
	{ "5 drops beside SPLASH SPIN", "Only 4 drops" }, { "Yellow border", "Border is too pale" }, { "SPLASHTLE", "SPLASHTEL" }, { "Border is even on both sides", "Border is wider on the right" },
	{ 32, 24 }, mark("drop", "bottom left", "bottom right"), { "SP", "SB" })
add("Cards", true, "Epic", "blazard", "Blazard", "Red card, a lizard with a burning collar",
	{ "4 flame signs", "Only 3 flame signs" }, { "Gold bar under the picture", "The gold is too pale" }, { "BLAZARD", "BLAZZARD" }, { "Shiny streaks run sideways", "Streaks run up and down" },
	{ 36, 27 }, mark("flame", "back", "front"), { "BZ", "B2" })
add("Cards", true, "Legendary", "midnightlotus", "Midnight Lotus", "A night-blue flower in front of the full moon",
	{ "The flower has 7 petals", "Only 6 petals" }, { "Black border", "Dark gray border" }, { "MIDNIGHT LOTUS", "MIDNIGHT LOTIS" }, { "Very round corners", "Corners are nearly square" },
	{ 40, 30 }, { "fullmoon", "back", { "halfmoon", "back" } }, { "M", "N" })
add("Cards", true, "Mythic", "winklopainter", "Winklo Painter", "Silver card, Winklo paints with a big brush",
	{ "4 screws in the frame", "Only 3 screws" }, { "The title plate is gold", "The plate is lemon yellow" }, { "Signed Wim", "Signed Vim" }, { "Brush touches the top edge", "There is a gap above the brush" },
	{ 44, 30 }, { "hand", "back", { "eye", "back" } }, { "001", "OO1" })

---------------------------------------------------------------- Sneakers
add("Sneakers", true, "Common", "skyhoopster1", "Sky Hoopster 1", "Red, white and black basketball shoe",
	{ "4 black lace bars", "Only 3 lace bars" }, { "Black collar", "Dark blue collar" }, { "SKY HOOPSTER", "SKY HOOPSTERR" }, { "2 straight stitch lines", "The stitches jump out of line" },
	{ 400, 320 }, mark("bolt", "tongue", "heel"), { "SH", "5H" })
-- from Blender (written by Studio/Tools/new_items.py)
add("Sneakers", true, "Common", "chuckster", "Chuckster 70", "Canvas basketball shoe with a white rubber toe",
	{ "8 silver eyelets on each side", "Only 7 silver eyelets" }, { "Toe and sole are white rubber", "Toe and sole are yellowish" }, { "CHUCKSTER", "CHUKCSTER" }, { "Black sole line runs straight", "Black sole line is wavy" },
	{ 480, 335 }, mark("comet", "under the sole", "on the side"), { "CH", "CK" })
-- end of what comes from Blender
add("Sneakers", true, "Rare", "yeti350", "Yeti 350", "Ice-blue knitted runner with a snowflake",
	{ "Snowflake has 6 arms", "Only 5 arms" }, { "Milky white sole", "The sole is yellow" }, { "YETI 350", "YETI 530" }, { "2 seams down the toe", "Only 1 seam" },
	{ 380, 300 }, mark("snowflake", "sole", "tongue"), { "Y", "V" })
add("Sneakers", true, "Epic", "timberlog", "Timberlog", "Wheat-colored work boot with rope laces",
	{ "7 lace rings on each side", "Only 6 lace rings" }, { "Red-brown sole", "Black sole" }, { "TIMBERLOG", "TIMBERLOGG" }, { "Lace rings have 6 corners", "The lace rings are round" },
	{ 520, 430 }, mark("bee", "heel", "toe"), { "TL", "TI" })
add("Sneakers", true, "Legendary", "dasherwings", "Dasher Wings", "Gold high-top with beating wings",
	{ "5 long feathers on each wing", "Only 4 feathers" }, { "Gold wings", "Silver wings" }, { "DASHER WINGS", "DASHER WINGZ" }, { "Dark line around every feather", "The dark lines have gaps" },
	{ 450, 360 }, { "stars", "sole", { "star", "sole" } }, { "DW", "OW" })
add("Sneakers", true, "Mythic", "nitemag", "Nite Mag", "Gray boot from the future that laces itself",
	{ "3 colored lights in the heel", "Only 2 lights" }, { "Glows aqua", "Glows violet" }, { "1 OF 100", "1 0F 100" }, { "The sole has speckles", "The sole is plain gray" },
	{ 700, 410 }, { "bolt", "inside the sole", { "bolt", "tongue" } }, { "X", "K" })

---------------------------------------------------------------- Cars
add("Cars", true, "Epic", "mustank", "Mustank", "Red muscle car with two white stripes",
	{ "3 bars in each tail light", "Only 2 bars" }, { "White stripes", "The stripes are cream" }, { "MUSTANK", "MUSTANC" }, { "Stripes run over the roof", "Stripes stop at the glass" },
	{ 2400, 1700 }, mark("horseshoe", "hood", "roof"), { "MK", "NK" })
add("Cars", true, "Epic", "manxter", "Manxter", "Orange beach buggy with fat tires",
	{ "5 spokes in every wheel", "The wheels have 6 spokes" }, { "Tail lights orange and red", "Both are nearly red" }, { "MANXTER", "MANXTOR" }, { "Deep grooves in the tires", "The tires are flat" },
	{ 2100, 1500 }, mark("sun", "under the floor", "seat"), { "MX", "NX" })
add("Cars", true, "Legendary", "velocari250", "Velocari 250", "Red racing classic with wire wheels",
	{ "3 half-moons in the nose", "Only 2 half-moons" }, { "Silver wire wheels", "Pale gold wheels" }, { "VELOCARI 250", "VELOCARI 205" }, { "Doors close without a gap", "The doors have a wide gap" },
	{ 3200, 2200 }, mark("comet", "trunk", "hood"), { "V", "U" })
add("Cars", true, "Legendary", "bugnottinoir", "Bugnotti Noir", "Black hypercar with a silver line",
	{ "6 exhaust pipes", "Only 5 pipes" }, { "Blue brakes", "Purple brakes" }, { "BUGNOTTI", "BUGNOTI" }, { "Red light band in one piece", "The band has a dark gap" },
	{ 2800, 2000 }, mark("owl", "roof", "door"), { "BN", "BM" })
add("Cars", true, "Legendary", "seagull300", "Seagull 300", "Silver classic, its doors open like wings",
	{ "2 chrome bars on each side", "There are 3 chrome bars" }, { "Red leather seats", "Orange-red seats" }, { "SEAGULL 300", "SEAGUL 300" }, { "Doors are one clean piece", "Yellow glue on the doors" },
	{ 4500, 2100 }, { "wings", "hood", { "wing", "hood" } }, { "SG", "SC" })
add("Cars", true, "Legendary", "bugnotticharon", "Bugnotti Charon", "Hypercar in two blues with a big silver C",
	{ "4 lamps in each headlight", "Only 3 lamps" }, { "The big C is silver", "The big C is gold" }, { "BUGNOTTI", "BUGNOTI" }, { "The blues meet at the C", "Dark blue runs onto the door" },
	{ 2900, 2100 }, mark("oar", "under the wing", "hood"), { "CH", "GH" })
add("Cars", true, "Mythic", "rollschoicezero", "Rolls-Choice Zero", "Open car in mother of pearl, built once",
	{ "12 bars in the grille", "Only 10 bars" }, { "Violet seats", "Blue seats" }, { "ROLLS-CHOICE 0/1", "ROLLS-CHOICE 1/1" }, { "Paint shimmers like pearl", "The paint is plain white" },
	{ 3900, 2600 }, { "ghost", "driver seat", { "ghost", "hood" } }, { "RC", "PC" })

---------------------------------------------------------------- Ducks
add("Ducks", true, "Common", "rubaduck", "Ruba Duck", "Round yellow bath duck",
	{ "3 feathers on each wing", "Only 2 feathers" }, { "Orange beak", "Red-orange beak" }, { "RUBA DUCK", "RUBBA DUCK" }, { "Eyes at the same height", "One eye is lower" },
	{ 60, 40 }, mark("wave", "bottom", "wing"), { "RD", "RO" })
add("Ducks", true, "Common", "captainduckworth", "Captain Duckworth", "Duck in a white captain's jacket",
	{ "2 gold stripes on each sleeve", "There are 3 stripes" }, { "Blue scarf", "Teal scarf" }, { "DUCKWORTH", "DUCKWROTH" }, { "The anchor stands straight", "The anchor is tilted" },
	{ 75, 50 }, mark("anchor", "bottom", "hat"), { "CD", "CO" })
add("Ducks", true, "Rare", "floaty92", "Floaty '92", "Lost at sea in 1992, bleached by the sun",
	{ "5 seaweed leaves", "Only 4 leaves" }, { "Pale yellow", "Pure white" }, { "FLOATY 92", "FLOATY 29" }, { "Rough from the salt", "Smooth and shiny" },
	{ 90, 65 }, mark("map", "bottom", "back"), { "92", "29" })
add("Ducks", true, "Epic", "discoducky", "Disco Ducky", "Duck made of mirror tiles on a small stage",
	{ "8 big mirrors on the neck", "Only 7 mirrors" }, { "Pink glasses", "Glasses are too red" }, { "DISCO DUCKY", "DISKO DUCKY" }, { "Tiles in even rows", "Two rows jump up and down" },
	{ 240, 150 }, mark("note", "bottom", "beak"), { "DD", "OD" })
-- from Blender (written by Studio/Tools/new_items.py)
add("Ducks", true, "Legendary", "swarduckski", "Swarduckski", "Duck of cut crystal on a turning mirror",
	{ "5 blue stones on the collar", "Only 4 blue stones on the collar" }, { "Wings and tail are ice blue", "Wings and tail are sea green" }, { "SWARDUCKSKI", "SWARDUKCSKI" }, { "Both eyes are level", "One eye sits lower" },
	{ 620, 430 }, mark("drop", "bottom", "back of the stand"), { "SD", "5D" })
-- end of what comes from Blender

---------------------------------------------------------------- Teddies
add("Teddies", false, "Common", "theodore1902", "Theodore 1902", "Slim old teddy with very long arms",
	{ "4 claws on each hand", "Only 3 claws" }, { "Red bow", "Pink-red bow" }, { "THEODORE", "THEODOR" }, { "Mouth like an upside-down V", "The mouth is one line" },
	{ 300, 220 }, mark("paw", "left foot", "right foot"), { "T", "I" })
add("Teddies", false, "Rare", "farnelflyer", "Farnel Flyer", "Pilot bear with helmet and goggles",
	{ "4 patches on the jacket", "Only 3 patches" }, { "Amber goggles", "Yellow goggles" }, { "FARNEL", "FARMEL" }, { "Zipper in the middle", "The zipper sits to one side" },
	{ 340, 250 }, mark("propeller", "back", "belly"), { "FF", "EF" })
add("Teddies", false, "Epic", "builditbear", "Build-It Bear", "Bear sewn from colored patches",
	{ "9 squares on the belly", "Only 8 squares" }, { "Green ears", "Blue-green ears" }, { "BUILD-IT", "BIULD-IT" }, { "Cross stitches", "The stitches are straight" },
	{ 380, 280 }, mark("needle", "left ear", "right ear"), { "BB", "8B" })
add("Teddies", false, "Legendary", "beanyprincess", "Beany Princess", "Purple bean bag bear with a white rose",
	{ "4 leaves under the rose", "Only 3 leaves" }, { "Purple fur", "Blue-purple fur" }, { "BEANY PRINCESS", "BEANY PRINCES" }, { "Double gold edge on the tag", "Flat yellow edge" },
	{ 600, 300 }, { "rose", "back", { "paw", "back" } }, { "BP", "8P" })
-- from Blender (written by Studio/Tools/new_items.py)
add("Teddies", false, "Mythic", "steiflouie", "Steifton Louie", "The dearest teddy ever, with coat and trunk",
	{ "7 brass nails on the trunk lid", "Only 6 brass nails" }, { "Leather trim is honey brown", "Leather trim is orange brown" }, { "STEIFTON", "STIEFTON" }, { "Trunk pattern runs straight", "Trunk pattern runs crooked" },
	{ 1900, 1350 }, mark("crown", "under the trunk", "on the trunk lid"), { "SL", "5L" })
-- end of what comes from Blender

---------------------------------------------------------------- Cameras
add("Cameras", false, "Common", "snappo", "Snappo", "Flat family camera with a flash tower",
	{ "5 light rings in the lens", "Only 4 rings" }, { "Red badge", "Red-orange badge" }, { "SNAPPO", "SNAPO" }, { "Even squares in the window", "The squares are crooked" },
	{ 250, 180 }, mark("eye", "bottom", "lens"), { "S", "5" })
add("Cameras", false, "Rare", "nikonaut", "Nikonaut", "Black diving camera with a huge lens",
	{ "4 screws on the flash shoe", "Only 3 screws" }, { "Orange panels", "Panels are too red" }, { "NIKONAUT", "NIKONUAT" }, { "Grooves are straight", "The grooves are wavy" },
	{ 310, 230 }, mark("fish", "bottom", "strap"), { "NK", "MK" })
add("Cameras", false, "Epic", "rolliflip", "Rolliflip", "Tall black camera with two lenses",
	{ "8 ridges at the name plate", "Only 7 ridges" }, { "Both lenses are blue", "One lens is teal" }, { "ROLLIFLIP", "ROLLYFLIP" }, { "Leather is grained", "The leather is smooth" },
	{ 480, 350 }, { "eyes", "back", { "eye", "back" } }, { "RF", "PF" })
add("Cameras", false, "Legendary", "hasselblast", "Hasselblast", "Silver camera that flew to the moon",
	{ "4 arrows on the sticker", "Only 3 arrows" }, { "Orange sticker", "Sticker is too yellow" }, { "HASSELBLAST", "HASELBLAST" }, { "5 small crosses on the glass", "The crosses are missing" },
	{ 700, 420 }, { "rocket", "inside the lid", { "rocket", "bottom" } }, { "HB", "H8" })
-- from Blender (written by Studio/Tools/new_items.py)
add("Cameras", false, "Mythic", "leikah", "Leikah Null", "Black camera with worn brass edges",
	{ "6 screws in the front leather", "5 screws in the front leather" }, { "The leather is black", "The leather is dark brown" }, { "LEIKAH NULL", "LIEKAH NULL" }, { "Ring sight over the lens middle", "Ring sight left of the middle" },
	{ 480, 340 }, mark("eye", "back", "bottom"), { "LN", "1N" })
-- end of what comes from Blender

---------------------------------------------------------------- Handheld games
add("Handheld games", true, "Common", "bleepo", "Bleepo", "Gray brick, a ghost walks on its screen",
	{ "2 round buttons", "There are 3 buttons" }, { "Berry-red buttons", "Bright red buttons" }, { "BLEEPO", "BLEEP0" }, { "Speaker slots are even", "The slots are uneven" },
	{ 150, 110 }, mark("ghost", "back", "front"), { "BL", "8L" })
add("Handheld games", true, "Common", "tamagotcha", "Tamagotcha", "Red egg on a chain with a tiny pet",
	{ "3 buttons", "Only 2 buttons" }, { "White buttons", "Pale yellow buttons" }, { "TAMAGOTCHA", "TAMAGOCHA" }, { "The star frame is even", "It is wider on the right" },
	{ 50, 35 }, mark("ghost", "back", "ring"), { "TG", "TC" })
add("Handheld games", true, "Rare", "bleepogrape", "Bleepo Grape", "See-through purple Bleepo",
	{ "4 chips on the board", "Only 3 chips" }, { "Green board", "Teal board" }, { "BLEEPO GRAPE", "BLEEPO GARPE" }, { "Copper lines stand out", "The lines are flat and pale" },
	{ 140, 105 }, mark("ghost", "on a chip", "case"), { "BG", "BC" })
add("Handheld games", true, "Epic", "gameandclock", "Game & Clock", "Orange case with two screens",
	{ "2 hinges", "Only 1 hinge" }, { "Orange case", "Case is too yellow" }, { "GAME & CLOCK", "GAME & CLOK" }, { "Screens sit in one line", "The upper screen is shifted" },
	{ 280, 200 }, { "ghosts", "inside", { "ghost", "inside" } }, { "GC", "CG" })
-- from Blender (written by Studio/Tools/new_items.py)
add("Handheld games", true, "Legendary", "swytch", "Swytch Neon", "Handheld with a blue and a red controller",
	{ "6 gold coins on the screen", "Only 5 gold coins on screen" }, { "The right side is coral red", "The right side is orange red" }, { "SWYTCH", "SWYCTH" }, { "Right stick below the letters", "Right stick above the letters" },
	{ 720, 500 }, mark("bolt", "back", "bottom"), { "SN", "5N" })
-- end of what comes from Blender

---------------------------------------------------------------- Watches
-- from Blender (written by Studio/Tools/new_items.py)
add("Watches", false, "Common", "cassio", "Cassio F-19", "Light black watch with a gray green display",
	{ "3 steel keys on the sides", "Only 2 steel keys" }, { "The display is gray green", "The display is yellow green" }, { "CASSIO", "CASSOI" }, { "Blue line on top is straight", "Blue line on top is crooked" },
	{ 21, 14 }, mark("wave", "bottom", "back"), { "CB", "C8" })
-- end of what comes from Blender
add("Watches", false, "Rare", "walthum", "Walthum", "Old silver pocket watch with an open lid",
	{ "11 Roman numerals", "The IX is missing" }, { "Blue hands", "Hands are blue-gray" }, { "WALTHUM", "WALTHUN" }, { "Round badge on the lid", "The badge is a narrow oval" },
	{ 110, 75 }, mark("gear", "lid", "back"), { "WA", "VA" })
add("Watches", false, "Epic", "rollosubmarino", "Rollo Submarino", "Steel diving watch with a black ring",
	{ "6 marks on the ring", "The 40 is missing" }, { "Black ring", "Dark blue ring" }, { "SUBMARINO", "SUBMARINA" }, { "The dot at 4 is straight", "The dot at 4 is crooked" },
	{ 190, 130 }, mark("shell", "back", "strap"), { "RS", "PS" })
add("Watches", false, "Epic", "grandsekai", "Grand Sekai", "Deep blue dial full of waves",
	{ "11 hour bars", "Only 10 hour bars" }, { "Dark blue dial", "Blue-green dial" }, { "Grand Sekai", "Grand Sekia" }, { "Waves run sideways", "Waves run up and down" },
	{ 112, 80 }, mark("wave", "back", "strap"), { "SK", "ZK" })
add("Watches", false, "Legendary", "royalacorn", "Royal Acorn", "Eight-sided watch, you see the wheels turn",
	{ "8 screws on the ring", "Only 7 screws" }, { "Ruby-red stones", "Purple stones" }, { "ROYAL ACORN", "ROYAL ACRON" }, { "All wheels touch", "The big wheel hangs free" },
	{ 160, 115 }, { "acorn", "back", { "leaf", "back" } }, { "RA", "PA" })
add("Watches", false, "Mythic", "patrickgrandmaster", "Patrick Grandmaster", "Thick rose-gold watch with two faces",
	{ "4 buttons at the side", "Only 3 buttons" }, { "Brown strap", "Strap is too dark" }, { "PATRICK", "PATRIK" }, { "Leaves follow the ring", "Some leaves point back" },
	{ 230, 160 }, { "arrowleft", "second face", { "arrowright", "second face" } }, { "99", "66" })

---------------------------------------------------------------- Crowns
-- from Blender (written by Studio/Tools/new_items.py)
add("Crowns", false, "Common", "burgercrown", "Burger Crown", "Paper crown from a burger restaurant",
	{ "4 blue gems on each side", "Only 3 blue gems on one side" }, { "Band is bright red", "Band is pinkish red" }, { "BURGER CROWN", "BURGER CORWN" }, { "Tab at the back sits straight", "Tab at the back is crooked" },
	{ 340, 230 }, mark("crown", "bottom", "bun"), { "BC", "8C" })
-- end of what comes from Blender
add("Crowns", false, "Rare", "tincrownoflombardo", "Tin Crown of Lombardo", "Broad gold ring with flowers and stones",
	{ "4 flowers at the front stone", "Only 3 flowers" }, { "Dark red stones", "Pink-red stones" }, { "LOMBARDO", "LOMBARDI" }, { "Every flower is different", "All flowers are the same" },
	{ 200, 140 }, mark("nail", "inside", "outside"), { "TC", "IC" })
add("Crowns", false, "Epic", "empresseugenia", "Empress Eugenia", "Gold crown carried by eight birds",
	{ "8 birds", "Only 6 birds" }, { "Green stones", "Teal stones" }, { "EUGENIA", "EUGENA" }, { "Feathers in rows", "The wings are smooth" },
	{ 420, 300 }, mark("eagle", "inside", "outside"), { "EE", "EF" })
add("Crowns", false, "Legendary", "ninedragoncrown", "Nine Dragon Crown", "Blue crown full of gold dragons",
	{ "9 dragons", "Only 8 dragons" }, { "Green cap", "Teal cap" }, { "Stamp shows a 9", "Stamp shows a 6" }, { "Clouds have gold edges", "Clouds are only painted" },
	{ 980, 610 }, { "dragoneye", "inside", { "scale", "inside" } }, { "ND", "MD" })
add("Crowns", false, "Mythic", "henryslostcrown", "Henry's Lost Crown", "Gold crown, one lily is broken off",
	{ "5 crosses", "Only 4 crosses" }, { "Light blue stones", "Stones are too dark" }, { "No stamp at all", "GOLD on the front" }, { "The break is rough", "The break is cut clean" },
	{ 1300, 700 }, { "map", "inside", { "cross", "inside" } }, { "", "H" })



-- from Blender (written by Studio/Tools/new_items.py)
---------------------------------------------------------------- Phones
add("Phones", true, "Common", "nokio3310", "Nokio 3310", "The phone of 2000 that never breaks",
	{ "5 slots above the name", "Only 4 slots above the name" }, { "The screen is gray green", "The screen is yellow green" }, { "NOKIO", "NOIKO" }, { "Keys * and # tilt upwards", "Keys * and # tilt downwards" },
	{ 133, 92 }, mark("snake", "back", "side"), { "NK", "MK" })
add("Phones", true, "Rare", "dialtone500", "Dialtone 500", "Red desk phone with a dial and a curly cord",
	{ "10 finger holes in the dial", "Only 9 finger holes" }, { "The card is cream white", "The card is light yellow" }, { "DIALTONE", "DAILTONE" }, { "Metal hook sits at the 0", "The hook sits at the 9" },
	{ 1600, 1150 }, mark("bell", "bottom", "back"), { "DT", "OT" })
add("Phones", true, "Epic", "brickola", "Brickola 8000", "The first mobile phone, as big as a brick",
	{ "7 red digits in the window", "Only 6 red digits" }, { "The keys are cream white", "The keys are light yellow" }, { "BRICKOLA", "BRIKCOLA" }, { "The red key is on the right", "The red key is in the middle" },
	{ 790, 540 }, mark("bolt", "back", "bottom"), { "B8", "88" })
add("Phones", true, "Legendary", "pearphone", "Pear Phone One", "The first phone that is all screen, in its dock",
	{ "12 apps above the gray bar", "Only 11 apps above the bar" }, { "The rim is silver", "The rim is pale gold" }, { "PEAR PHONE", "PEAR PHNOE" }, { "Square on the button is straight", "The square is crooked" },
	{ 135, 95 }, mark("leaf", "back", "bottom"), { "P1", "R1" })

---------------------------------------------------------------- Figures
add("Figures", true, "Common", "funkoopup", "Funkoo Pup", "Big-head vinyl puppy in an orange space suit",
	{ "4 red buttons on the chest box", "Only 3 red buttons" }, { "Ears are dark brown", "Ears are reddish brown" }, { "FUNKOO PUP", "FUNOKO PUP" }, { "White head stripe is straight", "White head stripe is crooked" },
	{ 120, 85 }, mark("comet", "bottom", "on the base"), { "FP", "EP" })
add("Figures", true, "Rare", "bearbrix", "Bearbrix 1000", "Glossy block bear with the night sky on it",
	{ "7 linked stars on the belly", "Only 6 linked stars" }, { "Hands and shoes are gold", "Hands and shoes are pale gold" }, { "BEARBRIX", "BEARBIRX" }, { "Mountains match on both legs", "Mountains do not match" },
	{ 2600, 1900 }, mark("fullmoon", "back", "under the shoe"), { "BX", "8X" })
add("Figures", true, "Epic", "lalubu", "Lalubu", "Furry forest monster with a grin, on a key ring",
	{ "9 pointed teeth in the grin", "Only 8 pointed teeth" }, { "Face and paws are light peach", "Face and paws are orange peach" }, { "LALUBU", "LALUFU" }, { "Both eyes sit level", "One eye sits lower" },
	{ 110, 75 }, mark("leaf", "belly", "under the foot"), { "LU", "LV" })
add("Figures", true, "Legendary", "kaijuro", "Kaijuro", "Japanese vinyl monster with a drum as its belly",
	{ "8 black tacks around the drum", "Only 7 black tacks" }, { "Shells and spikes are gold", "Shells and spikes are copper" }, { "KAIJURO", "KAJIURO" }, { "The nose horn stands straight", "The nose horn leans sideways" },
	{ 240, 170 }, mark("shell", "under the foot", "on the leg"), { "KJ", "XJ" })

---------------------------------------------------------------- Music
add("Music", true, "Common", "walkmate", "Walkmate", "First pocket player for tapes, with headphones",
	{ "4 silver keys on the side", "Only 3 silver keys" }, { "The ear pads are orange", "The ear pads are yellow orange" }, { "WALKMATE", "WAKLMATE" }, { "The white arrow points up", "The white arrow points down" },
	{ 390, 270 }, mark("note", "back", "bottom"), { "W7", "VV7" })
add("Music", true, "Rare", "boomblaster", "Boom Blaster", "Huge silver street radio with two big speakers",
	{ "6 keys under the cassette", "Only 5 keys" }, { "The long stripe is red", "The stripe is orange red" }, { "BOOM BLASTER", "BOOM BLASTRE" }, { "Cassette window is straight", "The cassette window is crooked" },
	{ 10400, 7100 }, mark("wave", "back", "top"), { "BB", "B8" })
add("Music", true, "Epic", "wurlibox", "Wurlibox 1015", "Jukebox from 1946 with bubbles and glowing tubes",
	{ "8 red song buttons", "Only 7 buttons" }, { "The side tubes are green", "Side tubes are yellow green" }, { "WURLIBOX", "WURLIOBX" }, { "The red crown is in the middle", "The crown sits too far right" },
	{ 155000, 118000 }, mark("star", "back", "right side"), { "WB", "W8" })
add("Music", true, "Legendary", "grammo", "Grammo Viktor", "Wind-up record player from 1903 with a big horn",
	{ "The horn has 8 petals", "The horn has only 7" }, { "The panels are golden oak", "The panels are reddish oak" }, { "GRAMMO", "GARMMO" }, { "Both columns stand straight", "The right column leans" },
	{ 12700, 8900 }, mark("bone", "left side", "back"), { "GV", "6V" })

---------------------------------------------------------------- Treasures
add("Treasures", true, "Common", "luckykitty", "Lucky Kitty", "White lucky cat that waves money to its owner",
	{ "4 claws on the waving paw", "Only 3 claws on that paw" }, { "The cushion is cherry red", "The cushion is orange red" }, { "LUCKY", "LUKCY" }, { "Bell hangs in the middle", "The bell hangs to one side" },
	{ 900, 620 }, mark("fish", "back of the head", "bottom"), { "LK", "IK" })
add("Treasures", true, "Epic", "mingdragon", "Ming Dragon Vase", "Blue and white vase with the emperor's dragon",
	{ "5 claws on every dragon paw", "Only 4 claws on every paw" }, { "The wave band is cobalt blue", "The wave band is violet blue" }, { "MING DRAGON", "MING DARGON" }, { "Lines on the neck are level", "One line on the neck is crooked" },
	{ 4200, 2900 }, mark("flame", "bottom", "shoulder"), { "MD", "MO" })
add("Treasures", true, "Legendary", "faberjay", "Faberjay Egg", "Golden Easter egg with a tiny coach inside",
	{ "7 diamonds on the rim in front", "Only 6 diamonds on the rim" }, { "The coach is ruby red", "The coach is raspberry red" }, { "FABERJAY", "FABREJAY" }, { "Every little crown is upright", "One crown is upside down" },
	{ 1300, 850 }, mark("crown", "bottom", "inside the lid"), { "FJ", "EJ" })
add("Treasures", true, "Mythic", "kingtoot", "King Toot's Mask", "Gold mask of a young king of old Egypt",
	{ "9 turquoise drops on the collar", "Only 8 turquoise drops" }, { "Collar rows are orange red", "Those collar rows are dark red" }, { "KING TOOT", "KING TOTO" }, { "The long beard hangs straight", "The long beard hangs crooked" },
	{ 10230, 7100 }, mark("sun", "bottom", "back of the cloth"), { "KT", "XT" })

---------------------------------------------------------------- Consoles
add("Consoles", true, "Common", "ataroo", "Ataroo 2600", "Game console with a wooden front and a joystick",
	{ "6 silver switches", "Only 5 silver switches" }, { "The wood is walnut brown", "The wood is reddish brown" }, { "ATAROO", "ATARRO" }, { "Cartridge sits straight", "Cartridge sits crooked" },
	{ 2300, 1600 }, mark("paw", "bottom", "back"), { "RO", "R0" })
add("Consoles", true, "Rare", "nintoaster", "Nintoaster", "Gray game console with a flap like a toaster",
	{ "6 light ribs on top", "Only 5 light ribs on top" }, { "The lower half is warm gray", "The lower half is bluish gray" }, { "NINTOASTER", "NINTOATSER" }, { "Red lamp left of the keys", "Red lamp right of the keys" },
	{ 1250, 850 }, mark("sun", "bottom", "back"), { "NB", "N8" })
add("Consoles", true, "Epic", "munchyman", "Munchy Cabinet", "Yellow arcade machine with a maze on the screen",
	{ "Munchy chases 4 cubes in front", "Munchy chases only 3 cubes" }, { "The rubber edge is orange", "The rubber edge is red-orange" }, { "MUNCHY", "MUNCYH" }, { "The coin door is straight", "The coin door hangs crooked" },
	{ 5200, 3700 }, mark("ghost", "back", "bottom"), { "MU", "MV" })
add("Consoles", true, "Legendary", "superplay", "Super Play Prototype", "The only console for cartridges and discs",
	{ "6 yellow keys on top", "Only 5 yellow keys on top" }, { "The front turned dark yellow", "The front is pale yellow" }, { "SUPER PLAY", "SUPPER PLAY" }, { "Both sockets at one height", "The right socket sits higher" },
	{ 2600, 1850 }, mark("comet", "bottom", "back"), { "SP", "5P" })

---------------------------------------------------------------- Space
add("Space", true, "Common", "saturnus", "Saturnus V", "Plastic model of the moon rocket with its tower",
	{ "5 arms hold the rocket", "Only 4 arms" }, { "The launch tower is red", "The launch tower is orange red" }, { "SATURNUS V", "SATRUNUS V" }, { "All black squares sit in one row", "One black square sits crooked" },
	{ 1180, 820 }, mark("rocket", "bottom", "top of the table"), { "S5", "SS" })
add("Space", true, "Rare", "sputnip", "Sputnip 1", "The first satellite, polished, it still beeps",
	{ "2 bolts on the front seam", "Only 1 bolt on the front seam" }, { "The stand is brown wood", "The stand is red brown wood" }, { "SPUTNIP 1", "SPUNTIP 1" }, { "All four antennas are straight", "One antenna is bent at the end" },
	{ 1660, 1120 }, mark("comet", "bottom", "top of the stand"), { "SP", "S1" })
add("Space", true, "Epic", "moonbuggy", "Moon Buggy '71", "Model of the car that drove on the Moon",
	{ "10 white ribs in the gold dish", "Only 9 white ribs in the dish" }, { "The fenders are orange", "The fenders are red orange" }, { "MOON BUGGY", "MOON BUGY" }, { "Flag: star right of the moon", "Flag: star left of the moon" },
	{ 4200, 2950 }, mark("rocket", "under the floor", "on the front"), { "MB", "XB" })
add("Space", true, "Legendary", "apollahelmet", "Apolla 11 Helmet", "Helmet from the first walk on the Moon",
	{ "5 latches on the neck ring", "Only 4 latches on the ring" }, { "The neck ring is blue", "The neck ring is violet blue" }, { "APOLLA 11", "APPOLA 11" }, { "Both side tabs at one height", "The left tab sits higher" },
	{ 5200, 3700 }, mark("comet", "back of the shell", "under the base"), { "AH", "AB" })

---------------------------------------------------------------- Fossils
add("Fossils", true, "Common", "trilobyte", "Trilobyte", "Sea animal turned to stone with many eye lenses",
	{ "8 body rings, one for each bit", "Only 7 body rings" }, { "The fossil is dark brown", "The fossil is olive brown" }, { "TRILOBYTE", "TRILOBTYE" }, { "Both eyes are equally high", "The left eye sits lower" },
	{ 1380, 960 }, mark("shell", "bottom", "on the stand"), { "TB", "T8" })
add("Fossils", true, "Rare", "megabite", "Megabite Tooth", "Giant blue-gray shark tooth on a black stand",
	{ "5 barnacles sit on the root", "Only 4 barnacles on the root" }, { "The band over the root is black", "The band is dark brown" }, { "MEGABITE", "MEGABTIE" }, { "Both edges are jagged all along", "Right edge is smooth at the end" },
	{ 1400, 1000 }, mark("anchor", "under the stand", "back of the root"), { "MB", "MD" })
add("Fossils", true, "Epic", "buzzamber", "Buzz in Amber", "Clear orange amber with a mosquito inside",
	{ "The mosquito has 6 legs", "The mosquito has only 5 legs" }, { "The moss is yellow-green", "The moss is blue-green" }, { "BALTIC AMBER", "BATLIC AMBER" }, { "Both wings are equally long", "One wing is shorter" },
	{ 640, 420 }, mark("leaf", "under the stand", "on the stand"), { "BA", "8A" })
add("Fossils", true, "Mythic", "stanleyrex", "Stanley Rex", "Real T. rex skull with long teeth on a stand",
	{ "9 lower teeth on each side", "One lower tooth is missing" }, { "The rock bed is red-brown", "The rock bed is orange-brown" }, { "STANLEY REX", "STANELY REX" }, { "Small window by the nose is open", "The small window is filled up" },
	{ 9800, 6900 }, mark("claw", "under the stand", "on the rock bed"), { "SR", "5R" })

---------------------------------------------------------------- Instruments
add("Instruments", false, "Common", "ukulele", "Kamako Ukulele", "Small Hawaiian guitar of streaky koa wood",
	{ "5 petals on the flower", "6 petals on the flower" }, { "The hole has a sea green ring", "The ring is sea blue" }, { "KAMAKO", "KAMOKA" }, { "The bridge sits straight", "The bridge sits crooked" },
	{ 420, 300 }, mark("wave", "under the stand", "back"), { "KU", "KV" })
add("Instruments", false, "Rare", "benttrumpet", "The Bent Trumpet", "Brass trumpet with a bell that points up",
	{ "5 golden notes on the stand", "Only 4 golden notes" }, { "The 3 valves are silver", "The valves are pale gold" }, { "BEBOP", "BEBOB" }, { "Bar in the front bow is upright", "The bar in the bow leans" },
	{ 1050, 780 }, mark("note", "under the stand", "back of the stand"), { "BP", "BB" })
add("Instruments", false, "Epic", "stratoblaster", "Stratoblaster '54", "Electric guitar in sunburst with two horns",
	{ "6 tuners on the head", "Only 5 tuners on the head" }, { "The big front plate is white", "The front plate is cream" }, { "BLASTER", "BLASTRE" }, { "The middle pickup sits straight", "Middle pickup sits crooked" },
	{ 3600, 2500 }, mark("bolt", "under the stand", "back of the body"), { "05", "O5" })
add("Instruments", false, "Mythic", "stradivarious", "Stradivarious 1716", "Orange-red violin with golden pegs and its bow",
	{ "4 golden pegs in the head", "Only 3 golden pegs" }, { "The velvet is deep green", "The velvet is blue-green" }, { "CREMONA 1716", "CREMOMA 1716" }, { "Both f-holes sit equally high", "The right f-hole sits lower" },
	{ 480, 340 }, mark("rose", "under the stand", "back"), { "AS", "A5" })

---------------------------------------------------------------- Coins
add("Coins", false, "Common", "wheatpenny", "Wheat Penny 1909", "Copper cent, a bearded man and two wheat ears",
	{ "9 grains on every wheat ear", "One wheat ear has only 8" }, { "The rim is red copper", "The rim is brown brass" }, { "LIBERTY", "LIBRETY" }, { "1909 stands in a straight line", "The last 9 of 1909 sags" },
	{ 640, 470 }, mark("leaf", "bottom", "board"), { "WP", "VP" })
add("Coins", false, "Rare", "owlcoin", "Owl of Athena", "Thick silver coin of Athens with a big-eyed owl",
	{ "3 olive leaves next to the owl", "Only 2 olive leaves" }, { "The cushion is royal blue", "The cushion is violet blue" }, { "ATHENS 440 BC", "ATHNES 440 BC" }, { "Both owl eyes have one size", "The right owl eye is smaller" },
	{ 920, 660 }, mark("owl", "bottom", "back"), { "OA", "QA" })
add("Coins", false, "Epic", "pieceofeight", "Piece of Eight", "Pirate silver with two pillars, stuck in a reef",
	{ "4 flowers around the pillars", "Only 3 flowers" }, { "The starfish is orange", "The starfish is red" }, { "PIECE OF EIGHT", "PEICE OF EIGHT" }, { "Both pillars are equally high", "The right pillar is shorter" },
	{ 1480, 1050 }, mark("anchor", "bottom", "back of the rock"), { "P8", "PB" })
add("Coins", false, "Mythic", "doublebeagle", "Double Beagle 1933", "The gold coin with the flying beagle",
	{ "9 rays around the rising sun", "Only 8 rays" }, { "The sun is rose gold", "The sun is orange gold" }, { "DOUBLE BEAGLE", "DOUBLE BAEGLE" }, { "The sun rises in the middle", "The sun sits too far left" },
	{ 3340, 2250 }, mark("paw", "bottom", "top of the base"), { "DB", "D8" })

---------------------------------------------------------------- Trains
add("Trains", false, "Common", "tinnyexpress", "Tinny Express", "Tin wind-up engine with a big key in its side",
	{ "8 spokes in every wheel", "Only 7 spokes in every wheel" }, { "The roof is dark red", "The roof is orange-red" }, { "TINNY", "TINY" }, { "The middle ring is straight", "The middle ring is crooked" },
	{ 420, 300 }, mark("gear", "bottom", "roof"), { "TE", "TF" })
add("Trains", false, "Rare", "shinkanzen", "Shinkanzen 0", "The first bullet train, white and blue",
	{ "8 windows on each side", "Only 7 windows on each side" }, { "Window band as blue as the skirt", "Window band is greenish blue" }, { "SHINKANZEN", "SHINKAZEN" }, { "Windshield post in the middle", "Windshield post off the middle" },
	{ 1450, 1050 }, mark("rocket", "bottom", "roof"), { "SO", "S0" })
add("Trains", false, "Epic", "scotsmin", "Flying Scotsmin", "Apple green steam engine with moving rods",
	{ "5 white rings around the boiler", "Only 4 white rings on the boiler" }, { "Wheels as green as the boiler", "The wheels are bluish green" }, { "FLYING SCOTSMIN", "FLYING SCOSTMIN" }, { "The handrail runs level", "The handrail slopes down" },
	{ 3200, 2300 }, mark("crown", "bottom", "roof"), { "FS", "F5" })
add("Trains", false, "Legendary", "bigboi", "Big Boi 4014", "The biggest steam engine, two sets of wheels",
	{ "6 steel plugs before the cab", "Only 5 plugs before the cab" }, { "Boiler front is stone gray", "Boiler front is bluish gray" }, { "BIG BOI", "BIG BIO" }, { "Headlight in the middle", "Headlight off the middle" },
	{ 5400, 3800 }, mark("bolt", "bottom", "roof"), { "BB", "B8" })
-- end of what comes from Blender

return Catalog
