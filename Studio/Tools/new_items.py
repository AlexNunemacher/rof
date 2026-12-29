"""REAL OR FAKE - puts the words of the collectibles from Blender into the game.
    <python of Blender> -I -B Studio/Tools/new_items.py          checks Studio/Blender/facts/*.lua and says what is wrong
    ... new_items.py write                                       ... and writes Game/Shared/Catalog.luau and Game/Shared/Marks.luau
What it writes stands between two lines "from Blender" in both files, so it can run again after every change.
A thing of an old family goes to its family too: the Guidebook sorts by family. The python is /c/Program Files/Blender Foundation/Blender 5.3/5.3/python/bin/python.exe
"""
import json, os, re, sys

STUDIO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVELS = ["Common", "Rare", "Epic", "Legendary", "Mythic"]
NEW = ["Phones", "Figures", "Music", "Treasures", "Consoles", "Space", "Fossils", "Instruments", "Coins", "Trains"] # in this order in the Guidebook
LATER = {"Instruments", "Coins", "Trains", "Teddies", "Cameras", "Watches", "Crowns"} # they come with a weekly drop (Config.DROPS)
KINDS = ["count", "color", "label", "seams"]
REAL = os.path.join(os.path.dirname(STUDIO), "References", "Item Photos", "real things.txt") # id, tab, the real thing. Stays on this PC: the page on GitHub is public
bad = []
real_things = {}
if os.path.exists(REAL):
    for r in open(REAL, encoding="utf8"):
        if "\t" in r: k, v = r.rstrip("\n").split("\t", 1); real_things[k] = v

def read(p):
    with open(os.path.join(STUDIO, p), encoding="utf8", newline="") as h: return h.read()
def write(p, s):
    with open(os.path.join(STUDIO, p), "w", encoding="utf8", newline="") as h: h.write(s)
STR = r'"((?:[^"\\]|\\.)*)"'

catalog, marks = read("Game/Shared/Catalog.luau"), read("Game/Shared/Marks.luau")
BEGIN, END = "-- from Blender (written by Studio/Tools/new_items.py)\n", "-- end of what comes from Blender\n"
def without(s): return re.sub(r"\t?" + re.escape(BEGIN) + ".*?" + re.escape(END), "", s, flags=re.S)
catalog, marks = without(catalog), without(marks)
known = set(re.findall(r"^\t(\w+) = \{", marks, re.M))
old = {m[3]: m for m in re.findall(r'^add\("([^"]+)", (\w+), "(\w+)", "(\w+)", "([^"]+)"', catalog, re.M)}

items, pictures = [], {}
folder = os.path.join(STUDIO, "Blender", "facts")
for f in sorted(os.listdir(folder)):
    id = f[:-4]
    s = read("Blender/facts/" + f).replace("\r", "")
    q = re.search(r"^-- real: *(.+)\n?", s, re.M)
    if q: # the name of the real thing goes to the list on this PC
        real_things[id] = q[1].strip(); s = s.replace(q[0], ""); write("Blender/facts/" + f, s)
    def no(why): bad.append(f"{id}: {why}")
    m = re.search(r'add\(' + STR + r',\s*(\w+),\s*' + STR + r',\s*' + STR + r',\s*' + STR + r',\s*' + STR + r',\s*(.*?)\)\s*(?:\n--|\Z)', s, re.S)
    if not m: no("the call add(...) looks different"); continue
    family, _, level, id2, name, about, rest = m.groups()
    if id2 != id: no("the file has another name than the item")
    if id in old: no("this item exists already")
    pairs = re.findall(r"\{\s*" + STR + r"\s*,\s*" + STR + r"\s*\}", rest)
    if len(pairs) < 5: no("4 pairs of words and the serial letters are needed"); continue
    words, serial = pairs[:4], pairs[-1]
    weight = re.search(r"\{\s*(\d+)\s*,\s*(\d+)\s*\}", rest)
    uv = re.search(r'mark\(' + STR + r',\s*' + STR + r',\s*' + STR + r'\)', rest)
    if not weight or not uv: no("weight or mark(...) is missing"); continue
    if len(about) > 48: no(f"about has {len(about)} letters, 48 are possible")
    for kind, pair in zip(KINDS, words):
        for w in pair:
            if len(w) > 32: no(f"{kind}: '{w}' has {len(w)} letters, 32 are possible")
        if pair[0] == pair[1]: no(f"{kind}: both are the same")
    if int(weight[2]) == int(weight[1]) or serial[0] == serial[1] or uv[2] == uv[3]: no("weight, serial or mark: real and fake are the same")
    if len(uv[2]) > 17 or len(uv[3]) > 17: no("the place of the mark is too long (17 letters)")
    part = os.path.join(STUDIO, "Blender", "parts", id + ".json")
    if not os.path.exists(part): no("no model in Blender/parts")
    else:
        d = json.load(open(part))
        for k, v in (("family", family), ("level", level), ("name", name)):
            if d.get(k) != v: no(f"{k}: the model says {d.get(k)}, the words say {v}")
        spelled = json.dumps(d)
        if words[2][0].upper() not in spelled.upper(): print(f"look: {id}: the model does not have the word '{words[2][0]}' (label)")
        if words[2][1].upper() not in spelled.upper(): print(f"look: {id}: the model does not have the word '{words[2][1]}' (label of the fake)")
    for what in ("uv", "uvwrong"):
        if not re.search(rf"^-- {what}: *-?[\d.]+(, *-?[\d.]+){{4}}\s*$", s, re.M): no(f"the line '-- {what}: x, y, z, yaw, pitch' is missing")
    q = re.search(r"^-- mark: *(\w+)[^\n]*\n((?:-- [.#]{9}\s*\n){9})", s, re.M)
    if q:
        if q[1] != uv[1]: no("the picture of the mark has another name than the mark")
        if q[1] in known or pictures.get(q[1], q[2]) != q[2]: no(f"there is a mark {q[1]} already, with another picture")
        pictures[q[1]] = q[2]
    elif uv[1] not in known: no(f"nobody knows the mark '{uv[1]}': add its picture")
    launch = "false" if family in LATER else "true"
    text = (f'add("{family}", {launch}, "{level}", "{id}", "{name}", "{about}",\n\t'
        + ", ".join(f'{{ "{a}", "{b}" }}' for a, b in words)
        + f',\n\t{{ {weight[1]}, {weight[2]} }}, mark("{uv[1]}", "{uv[2]}", "{uv[3]}"), {{ "{serial[0]}", "{serial[1]}" }})\n')
    if family not in NEW and not re.search(rf'^add\("{re.escape(family)}"', catalog, re.M): no("nobody knows the family " + family)
    if level not in LEVELS: no("nobody knows the level " + level)
    items.append((family, LEVELS.index(level), id, name, text))

with open(REAL, "w", encoding="utf8", newline="\n") as h: h.write("".join(f"{k}\t{v}\n" for k, v in sorted(real_things.items())))
names = [i[3] for i in items] + [m[4] for m in old.values()]
for n in set(names):
    if names.count(n) > 1: bad.append("two things have the name " + n)
count = {}
for i in items: count.setdefault(i[0], []).append(LEVELS[i[1]])
print(f"{len(items)} new, {len(old)} old = {len(items) + len(old)}")
for family, l in count.items(): print(f"  {family}: {', '.join(sorted(l, key=LEVELS.index))}")
print("\n".join("WRONG " + b for b in bad) or "all words are fine")

if "write" in sys.argv[1:]:
    if bad: sys.exit("nothing written")
    for family, _, id, _, text in sorted((i for i in items if i[0] not in NEW), key=lambda i: i[1]): # into its old family, in front of the first thing of a higher level
        level = LEVELS.index(re.search(r'add\("[^"]+", \w+, "(\w+)"', text)[1])
        spots = [m for m in re.finditer(rf'^add\("{re.escape(family)}", \w+, "(\w+)".*?\}}\)\n', catalog, re.M | re.S)]
        at = next((m.start() for m in spots if LEVELS.index(m[1]) > level), spots[-1].end())
        catalog = catalog[:at] + BEGIN + text + END + catalog[at:]
    out = ""
    for family in NEW:
        l = sorted((i for i in items if i[0] == family), key=lambda i: i[1])
        if l: out += "---------------------------------------------------------------- " + family + "\n" + "".join(i[4] for i in l) + "\n"
    catalog = catalog.replace("\nreturn Catalog", "\n" + BEGIN + out.rstrip("\n") + "\n" + END + "\nreturn Catalog")
    catalog = re.sub(r"about all \d+ items", f"about all {len(items) + len(old)} items", catalog)
    write("Game/Shared/Catalog.luau", catalog)
    body = "".join(f"\t{n} = {{\n" + "".join(f'\t\t"{r[3:12]}",\n' for r in rows.strip("\n").split("\n")) + "\t},\n" for n, rows in sorted(pictures.items()))
    at = marks.index("\n}\n", marks.index("local Marks = {")) + 1
    write("Game/Shared/Marks.luau", marks[:at] + ("\t" + BEGIN + body + "\t" + END if body else "") + marks[at:])
    print("written")

if "notes" in sys.argv[1:]: # Item List.md and Item Sources.md. Rows that are there already are written again, so it can run after every change
    if bad: sys.exit("nothing written")
    PRICE = {"Common": "200", "Rare": "800", "Epic": "3,000", "Legendary": "12,000", "Mythic": "40,000"}
    FROM = {"Common": "customers, stalls", "Rare": "customers, daily special place, auction", "Epic": "customers, daily special place, auction",
            "Legendary": "Corner Shop customers, daily special place, auction", "Mythic": "**only** the special item at the auction"}
    INTRO = {"Phones": "Phones", "Figures": "Figures (vinyl toys)", "Music": "Music", "Treasures": "Treasures", "Consoles": "Consoles", "Space": "Space", "Fossils": "Fossils",
             "Instruments": "Instruments", "Coins": "Coins (big ones, on a stand)", "Trains": "Trains"}
    HEAD = "| Item | Looks like | Count | Color | Label | Print, seams | Weight | UV mark | Serial starts with |\n|---|---|---|---|---|---|---|---|---|\n"
    GAME = os.path.dirname(STUDIO)
    def note(p): return open(os.path.join(GAME, p), encoding="utf8", newline="").read().replace("\r\n", "\n")
    def gram(n): return f"{int(n) / 1000:g} kg" if int(n) >= 1000 else f"{n} g"
    def low(s): return s[0].lower() + s[1:] if len(s) > 1 and not s[1].isupper() else s
    def put(s, head, first, row): # a row in the table that begins with the line head: the old one with the same start goes, the new one comes to the end
        at = s.index(head); end = s.index("\n\n", at) if "\n\n" in s[at:] else len(s)
        rows = [r for r in s[at:end].split("\n") if not r.startswith(first)]
        return s[:at] + "\n".join(rows + [row]) + s[end:]
    l, src = note("Item List.md"), note("Item Sources.md")
    for level, price in PRICE.items(): l = re.sub(rf"(\| {level} \| |\| \*\*{level}\*\* \| )[\d,]+ \|", rf"\g<1>{price} |", l)
    order = [m for m in re.findall(r'^add\("([^"]+)", \w+, "(\w+)", "(\w+)", "([^"]+)"', read("Game/Shared/Catalog.luau"), re.M) if m[2] not in old]
    nr = len(old)
    for family, level, id, name in order:
        nr += 1
        text = next(i[4] for i in items if i[2] == id)
        f = read("Blender/facts/" + id + ".lua")
        pairs = re.findall(r"\{\s*" + STR + r"\s*,\s*" + STR + r"\s*\}", text)
        w, uv = re.search(r"\{ (\d+), (\d+) \}", text), re.search(r'mark\("(\w+)", "([^"]+)", "([^"]+)"\)', text)
        about = re.search(r'"' + re.escape(name) + r'", ' + STR, text)[1]
        moves = re.search(r"^-- moves: *(.+)$", f, re.M)
        n = lambda s: s.replace('\\"', '"').replace("|", "/")
        lv = f"**{level}**" if level == "Mythic" else level
        l = re.sub(rf"^\| \d+ \| \*\*{re.escape(name)}\*\* .*\n", "", l, flags=re.M)
        l = put(l, "| # | Item | Family |", f"| {nr} |", f"| {nr} | **{name}** | {family} | {lv} | {PRICE[level]} | {FROM[level]} |")
        row = f"| **{name}** | {low(n(about))} | " + " | ".join(f"**{low(n(a))}** / {low(n(b))}" for a, b in pairs[:4]) + f" | **{gram(w[1])}** / {gram(w[2])} | **{uv[1]}, {uv[2]}** / none or {uv[3]} | **{pairs[-1][0]}** / {pairs[-1][1]} |"
        title = "### " + INTRO.get(family, family)
        if not re.search("^" + re.escape("### " + family) + r"\b", l, re.M):
            l = l.replace("\n## 3. What moves", f"\n{title}\n![[Items {family}.jpg]]\n\nLeft the real one, right the fake with its four mistakes (a few are on a side you do not see here):\n![[Real or fake {family}.jpg]]\n\n{HEAD}\n## 3. What moves")
        at = re.search("^" + re.escape("### " + family) + r"\b", l, re.M).start()
        l = l[:at] + put(l[at:], "| Item | Looks like |", f"| **{name}** |", row)
        l = put(l, "| Item | Movement |", f"| {name} |", f"| {name} | {moves[1] if moves else ''} |")
        src = re.sub(rf"^\| \d+ \| \*\*{re.escape(name)}\*\* .*\n", "", src, flags=re.M)
        src = put(src, "| # | Item | Based on |", f"| {nr} |", f"| {nr} | **{name}** | {real_things.get(id, '')} |")
    for p, s in (("Item List.md", l), ("Item Sources.md", src)):
        with open(os.path.join(GAME, p), "w", encoding="utf8", newline="") as h: h.write(s)
    print("notes written:", nr, "items")
