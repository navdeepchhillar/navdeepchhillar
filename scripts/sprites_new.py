"""Hand-drawn sprites for the hero: two cats and a seated developer (back view)."""

def pad(rows):
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]

# ── dark grey cat: sitting on the lap, facing right (towards the person) ──
# b base  s shade  h rim-light  e eye  n nose  p inner ear
CAT_DARK = pad([
    "........h...h.",
    ".......hbh.hbh",   # ears
    "......hbpbhbpb",
    "......hbbbbbbb",
    "..hhhhhbeebeeb",
    ".hbbbbbbbbbbbn",
    ".hbbbbbbbbbbbb",
    ".sbbbbbbbbbbs.",
    "..sbbbbbbbbs..",
    "...ssbbbbss...",
])
CAT_DARK_P = {"b": "#555d7e", "s": "#3b4262", "h": "#7e88ad", "p": "#ff8fc0", "n": "#ff8fc0"}
# eyes are drawn separately so they can blink
CAT_DARK_EYES = [(10, 4, 1, 1), (12, 4, 1, 1)]
# tail (separate so it can flick)
CAT_DARK_TAIL = pad([
    "h.",
    "bb",
    ".b",
])

# ── light grey cat: sleeping loaf on the desk, facing left ──
# b base  s shade  h highlight  e closed eye  n nose  p inner ear
CAT_LIGHT = pad([
    "..h...h...............",
    ".hbh.hbh..............",
    ".hpbhbpbh.............",
    ".hbbbbbbbhhhhhhhh.....",
    "hbbbbbbbbbbbbbbbbbh...",
    "hbeebbeebbbbbbbbbbbh..",   # closed eyes
    "hbbbnbbbbbbbbbbbbbbbh.",
    "sbbbbbbbbbbbbbbbbbbbbb",
    "ssbbbbbbbbbbbbbbbbbbbs",
    ".sssbbbbbbbbbbbbbbbbs.",
    "..ssssssssssssssssss..",
])
CAT_LIGHT_P = {"b": "#d3d8e6", "s": "#a2abc4", "h": "#f3f5fb", "e": "#2a3270", "n": "#ff8fc0", "p": "#ff8fc0"}

# ── person (back view, 3/4 turn). 12 x 11 head frames ──
# H hair  h hair-light  s skin  S skin-shade  e eye
HEAD_MON = pad([
    "...HHHHHH...",
    "..HHhhhHHH..",
    ".HHhhHHHHHH.",
    ".HHHHHHHHHH.",
    ".HHHHHHHHHH.",
    ".sHHHHHHHHs.",
    ".sHHHHHHHHs.",
    "..HHHHHHHH..",
    "...HHHHHH...",
    "....ssss....",
    "....SSSS....",
])
HEAD_CAT = pad([
    "...HHHHHH...",
    "..HHhhhHHH..",
    ".HHhhHHHHHH.",
    ".HHHHHHHHHH.",
    "ssHHHHHHHHH.",
    "seSHHHHHHHs.",
    "sssHHHHHHHs.",
    ".ssHHHHHHH..",
    "..sHHHHHH...",
    "....ssss....",
    "....SSSS....",
])
HEAD_P = {"H": "#2d1b33", "h": "#5a3a5e", "s": "#eaa98a", "S": "#c58266", "e": "#2d1b33"}

HEARTS = pad([".p.p.", "ppppp", ".ppp.", "..p.."])
ZED = None
