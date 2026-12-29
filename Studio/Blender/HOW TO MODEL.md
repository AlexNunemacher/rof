# How to model a collectible in Blender (since 2026-12-29)
Every new collectible is one Python function that models a real thing in Blender, after photos. The kit of the game then lays the studs on it, makes the light copies, the far copy and the fakes. **The target:** you know at once which real thing it is, it looks half realistic and expensive, and it belongs in our studded world.

**The quality bar:** `dialtone500` in `items/phones.py`. Read it before you start and look at `../Export/blender/dialtone500.jpg` and its photos in `References/Item Photos/Dialtone 500/`.

| File | What it is |
|---|---|
| `rof.py` | The toolbox: shapes, bending, cutting, `m.add`, `m.limb`, `m.text`, the export, the pictures. **Read the functions from "small helpers" to "the item" once, all of it** |
| `items/<your file>.py` | Your items. Only change your own file |
| `run.sh` | Builds one item (about 10 seconds). One Blender at a time on this PC, the others wait in a line |
| `facts/<id>.lua` | What the Guidebook says about the item (section 5) |
| `parts/`, `shapes/`, `../Builder/Blender*.luau`, `../../Art/Blender Models/` | Made by run.sh. Never edit them |

```bash
bash run.sh phones dialtone500                       # real, fake, front | back, side, above -> ../Export/blender/dialtone500.jpg, and the .blend file
bash run.sh phones dialtone500 close 20 10 3 0 8 2    # one big picture: azimuth, height angle, zoom, point to look at. "fake" at the end = the fake
bash run.sh phones dialtone500 quick                  # only build and check
```

## 1. Space
- x = right, **y = up**, z = towards the viewer, also in Python (only the saved .blend stands upright for Blender). Left and right are what the viewer sees. The item stands on y = 0, its middle is x = 0, z = 0.
- 14 to 24 units tall or long, vehicles 24 to 28 long. Cars, trains and shoes lie along x with the nose at **-x**.
- `yaw` = the turn that shows the best side. About 13 studs lie along the longest side. `row=18` to `22` in `@item(...)` makes them smaller, for things with many narrow panels.
- At most 100 objects, 30 thousand triangles (12 to 22 is normal), 20 moving pieces, 6 painted words.

## 2. Modeling
- Use Blender for what it is good at: `cage` (rough rings, then rounded) for bodies, heads, animals; `lathe` for everything turned; `plate` with `r` and `holes` for flat things; `bevel`, `cut`, `melt`, `warp`, `smooth`, `tube`, `coil`, `spin`. You may use bpy and bmesh directly, the result has to be a mesh object.
- **Every object is closed** (the report says OPEN). A sheet gets a thickness with `thick`.
- Rounded edges make things look expensive: a big box gets `r=0.3` to `0.8`, small ones 0.05 to 0.15.
- **Layers:** body, panel, trim, detail. Each one lies 0.05 to 0.3 higher. Never two faces in one plane, they flicker (the lab says DOUBLE).
- Everything touches something, nothing floats. Things of one color that move together: `join` them.
- Small round things with few points: `n=10` for rivets. Look at the number of triangles.
- **Never model studs.** They come by themselves in the game. The preview shows them only roughly.
- **Calm surfaces:** studs need flat or gently bent faces of at least one stud (1.5 units). Fine ribs and zigzags look like a tire.
- Do not name the item function's id with one of these words in it: name, title, word, letter, number, sign, hit, power.
- No random numbers without a seed.

## 3. Look
| Material | For |
|---|---|
| `Stud`, `Smooth` | Dull, with studs: plastic, cloth, fur, wood, leather, rubber, bone, stone |
| `Paint`, `Gloss`, `Chrome` | Shiny, with studs: paint, lacquer, enamel, steel, gold |
| `Flat` | Dull and **never** studded: only a picture on a screen, a print, the face of a clock |
| `Glossy` | Shiny and **never** studded: eyes, lenses, glass (`t=0.6`) |
| `Neon` | Real lights only. It shines twice as bright as its color, take a darker one |

- **Everything has studs, that is the owner's rule.** Plain are only things nobody could read any more with studs: words, screens, eyes, lenses, glass. Clear plastic is `Smooth` or `Gloss` with `t=0.7`: it has studs too.
- **Colors come out brighter and stronger in the game than you write them.** Good ones: steel 142 147 156, light steel 172 177 185, dark steel 104 109 120, gold 222 158 52, deep gold 196 128 24, navy 14 34 92, blue 20 92 196, red 176 20 26, black 20 21 26, white 236 232 224. Never pure black or pure white. Metal looks like metal with a light top part and a darker lower part (`paint=`).
- Three tones per item plus one accent. Look at it from all sides: it turns in the player's hand, the back needs its own details.
- No real logos, brand names, characters or copied artwork: our own name (given in the plan) and simple own signs.
- `paint=function(middle of the face, normal)` colors every face, for stripes, spots, two-tone paint, wood. The border follows the edges of the faces: cut the mesh there first (`cuts=`, more points), or use an extra object.

## 4. Movement, fakes
- `L = m.limb("Arm", (x, y, z), "turn z 8 5")`, then `limb=L` in m.add. Everything is still drawn where it stands. Moves: `turn AXIS DEGREES TIME [WAVE]`, `slide AXIS UNITS TIME`, `spin AXIS TIME`, `tick AXIS STEPS TIME`, `glow LOW TIME`, `frame NUMBER COUNT TIME`. Waves: `sine` both ways, `up` one way and back, `pulse` one short move then rest, `hold`, `shake`. Clockwise for the viewer (axis z) = negative time.
- **Slight and slow**, fitting the real thing: one main movement and one or two small ones. At least one must be seen from the front, also on a shelf. No gap may open and nothing may sink into something else at the largest swing.
- **Exactly four mistakes**, one of each kind:
  - `count`: two objects, `when=m.real("count")` and `when=m.fake("count")`. One less or one more of something one can count (at least 0.5 units big, clear contrast, 3 to 12 of them)
  - `color`: `m.tone(REAL, FAKE)` as the color of ONE clear part, best 5 to 20 % of what one sees from the front. It is the only mistake one sees on a shelf
  - `label`: `m.text(..., "DIALTONE", "DAILTONE")`: one letter wrong, doubled, missing or two swapped
  - `seams`: something straight, even or clean is crooked, uneven or in the wrong place (`m.real("seams")`, `m.fake("seams")`)
- **Fakes are hard to spot, that is what the owner wants.** Who looks closely sees it, from three steps away nobody does. The wrong color is a neighbor of the right one (red and red-orange, gold and pale gold, cream and light yellow), never another color of the rainbow.
- The fake looks as finished as the real one, no holes.

## 5. One item, step by step
1. **Research.** What is the real thing, what do collectors look for, what are its measures? Photos from the front, the side and close up, into `References/Item Photos/<Name>/`:
   `perl Studio/Tools/photos.pl find "words" DIR both 16`, `... cat "Commons category" DIR`, `... wiki "Wikipedia article" DIR`, then `... get DIR LIST NUMBER front` (run it in the folder Real or Fake; the head of the file explains it). Sometimes the search of Wikimedia is busy: then take `wiki`, `cat` or `openverse`. Look at them with the Read tool. Write `brief.md` there, 15 to 25 short lines: what it is (with one source), proportions, the 5 most important details, colors, the four mistakes.
2. Model the biggest shapes, run, look at the picture, compare it with the photo. Fix the silhouette first.
3. Then the details, the most important first. At least three rounds of looking and comparing. `perl Studio/Tools/photos.pl join OUT.jpg photo.jpg render.jpg` puts them side by side.
4. **Into Studio** (tools `mcp__Roblox_Studio__*`, load them with ToolSearch). `execute_luau`, `datamodel_type = "Edit"`, with your own key and x:
```lua
local m = Instance.new("ModuleScript"); m.Source = game:GetService("HttpService"):GetAsync("http://localhost:8766/Studio/Tools/ItemLab.luau", true)
return require(m)({ key = "KEY", files = { "BlenderPhones" }, items = { "dialtone500" }, x = 4000, fake = "both" })
```
   The report names problems and camera places. Then `screen_capture` (Edit) of the front with both, and one of the back. Fix PROBLEM, FLOATING, DOUBLE, CLASH. CUT up to 20 % is fine. `t = 3` shows the movement at second 3. Words are sometimes missing in the first picture.
   Moving pieces that sink into something: `local m = ... Tools/ItemSink.luau ...; return require(m)(shared.rofLabs["KEY"])({ "id" }, false)`. Only `FREE` lines matter.
5. Write `facts/<id>.lua`: one call, exactly this form. Every text is short enough for a phone: `about` up to 48 letters, all others up to 32. Real first, then the fake.
```lua
add("Phones", true, "Rare", "dialtone500", "Dialtone 500", "Red desk phone with a dial and a curly cord",
	{ "10 finger holes in the dial", "Only 9 finger holes" }, { "The card is cream white", "The card is light yellow" }, { "DIALTONE", "DAILTONE" }, { "Metal hook sits at the 0", "The hook sits at the 9" },
	{ 1600, 1150 }, mark("bell", "bottom", "back"), { "DT", "OT" })
-- uv: 0, 0.4, 3, 0, -80
-- uvwrong: 0, 5, -6, 180, 10
-- moves: the dial turns and jumps back, the handset rattles
-- real: what the real thing is, who made it and when
```
   `uv` = where the mark of the UV lamp lies on a real one, `uvwrong` = where a fake has it: x, y, z of a point near the surface, then from where one looks at it (yaw: 0 front, 90 right side, 180 back; pitch: 90 from above, -80 from below). A calm place of at least 2 x 2 units, no moving piece. The signs that exist: star, bone, claw, crown, ring, eye, drop, flame, fullmoon, halfmoon, hand, bolt, snowflake, bee, stars, horseshoe, sun, comet, owl, wings, wing, oar, ghost, wave, anchor, map, note, paw, propeller, needle, rose, fish, eyes, rocket, ghosts, gear, shell, acorn, leaf, arrowleft, arrowright, nail, eagle, dragoneye, scale, cross. Another one: add its picture of 9 x 9 blocks as `-- mark: name` and nine lines `-- ....#....` (like in `Game/Shared/Marks.luau`).
   `Tools/new_items.py` moves the line `-- real:` into a list that stays on this PC, because our page on GitHub is public. So no real brand in the comments of your Python file either.
   In this order: family, true, level, id, name, about, count, color, label, seams, weight in gram (real, fake; the fake is 20 to 40 % lighter), UV mark (a simple sign, where it is, where a fake has it), first letters of the serial number (real; fake looks similar: B and 8, O and 0, V and U). The words must be true for the model: count again.
6. Finished: the item is recognized from the front and from the shelf copy, all sides look good, no problem in the report, all four mistakes visible, something moves.

## 6. Working together
- One Studio for everybody, one Blender at a time. Keep runs short, build only the item you work on. Never start play mode, save, close or publish the place, never touch the map or other plots, never restart the file server, never put scripts into the game.
- A failed call: wait 20 seconds, try again. "studio_id is not connected": `list_roblox_studios`, take the new id of `Real or Fake.rbxl`, build your lab again. No Studio in the list, or the lead has paused: keep on modeling in Blender, look again after some minutes.
- Do not change `rof.py`, the kit or the files of others. A tool you miss goes into your own file. A real mistake in the toolbox: tell the lead in your report.
- Pictures cost memory: do not open more than you need, most of the time the six-picture sheet is enough.
- When you are done with all items: `{ key = "KEY", clear = true }` in the lab.

## 7. What went wrong before (from the first 47 items)
- `move()`, `bake()`, `m.add()` use up the object they get. Need it again: `copy()` first. A helper object that is never added still shows up white in the pictures.
- Boxes that share a whole face inside one joined object count wrong and come out inside out in Studio (it looks broken or invisible). Leave a small gap between them.
- Something clear: the far wall shows only when the inner and the outer wall are joined into one object. A single clear wall looks pale gray in front of the sky. Clear means `t` of 0.4 or more, else the tool for the places sees a wall.
- Words that cover more than about 70 % of a face take all its studs away. Put them on one row of studs. Letters with little feet (serifs) cost about 300 triangles each.
- `plate` fails where an outline has corners or strips smaller than its `r`.
- `common()` can come back empty: use the MANIFOLD solver as `printed()` in `figures.py` does.
- Color differences (`m.tone`) look stronger in the game than in Blender: keep real and fake close together.
- The six-picture sheet cuts off the top of things that are about 24 high: use `close`. It is only the picture.
- `bash run.sh <file>` needs the item id too. Names of moving pieces have no spaces.
- `photos.pl`: use a relative folder, and wait a minute when it finds nothing (the picture sites count requests). Look at every photo: the search also finds pictures that a computer has made up.
- The places for the magnifying glass and the lamp: `Tools/MakeSpots.luau`, `Tools/merge_spots.pl` with the ids, then look at them with `Tools/SpotSheet.luau` (it covers the whole view: take it away afterwards).
