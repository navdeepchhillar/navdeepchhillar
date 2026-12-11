"""Hand-built, shaded sprites at half-pixel resolution (draw with scale=0.5)."""
from fine import R

OL = "#0c0a22"  # outline

# ── dark grey cat, sitting on the lap, facing right (20 x 15 room pixels) ──
def cat_dark():
    r = R(40, 30)
    r.ell(17, 19, 16, 9, "b", "l", None, "d")          # body
    r.ell(10, 21, 9, 7, "b", "l", None, "d")            # haunch
    for x in (13, 17, 21):                              # tabby stripes
        r.rect(x, 11, 1, 4, "d")
    r.ell(30, 13.5, 8, 7.5, "b", "l", "h", "d")        # head
    r.poly([(23, 9), (23, 1), (29, 6)], "b"); r.poly([(37, 9), (37, 1), (32, 6)], "b")
    r.poly([(24, 7), (24, 3.5), (27, 6)], "p"); r.poly([(36, 7), (36, 3.5), (33, 6)], "p")
    r.put(23, 2, "h"); r.put(37, 2, "h"); r.put(24, 1, "h")
    r.ell(32.5, 17, 3.2, 2.2, "m")                      # muzzle
    r.rect(32, 15, 2, 1, "p")                           # nose
    r.ell(30, 27, 4.5, 2.2, "b", "l", None, "d")        # front paw
    r.outline({"b": "Q", "l": "Q", "h": "Q", "d": "q", "p": "Q", "m": "Q"}, OL)
    return r

CAT_DARK_P = {"b": "#555d7e", "l": "#6b7497", "h": "#8c96bc", "d": "#3d4463", "p": "#ff8fc0", "m": "#8590b2",
              "Q": "#2b3050", "q": "#1c2040", "O": OL}
CAT_DARK_EYES = [(27, 11, 3, 3), (33, 11, 3, 3)]  # half-pixel coords inside the sprite


def cat_dark_tail():
    r = R(12, 22)
    r.line(10, 19, 6, 19, 4, "b", "d"); r.line(4.5, 17, 3, 9, 4, "b", "d"); r.line(3, 8, 5, 3, 4, "l")
    r.outline({"b": "Q", "l": "Q", "d": "q"}, OL)
    return r


# ── light grey cat, sleeping loaf on the desk, facing left (26 x 13) ──
def cat_light():
    r = R(54, 27)
    r.ell(31, 16, 22, 9.5, "b", "l", "h", "d")          # body
    for x in (27, 32, 37):                              # soft stripes
        r.rect(x, 7, 2, 3, "d")
    r.ell(12, 17, 10.5, 8.5, "b", "l", "h", "d")        # head
    r.poly([(3, 12), (4, 2), (11, 8)], "b"); r.poly([(22, 12), (20, 2), (13, 8)], "b")
    r.poly([(5, 10), (5.5, 5), (9, 8.5)], "p"); r.poly([(20, 10), (19, 5), (15.5, 8.5)], "p")
    for (x, y) in [(5, 16), (6, 17), (7, 17), (8, 16), (15, 16), (16, 17), (17, 17), (18, 16)]:
        r.put(x, y, "e")                                 # closed happy eyes
    r.rect(11, 19, 2, 1, "p"); r.put(10, 20, "d"); r.put(13, 20, "d")
    r.ell(33, 23, 17, 2.6, "b", "l", None, "d")          # tail lying along the front
    r.ell(7, 24, 3.2, 1.8, "b", "l", None, "d")          # paws
    r.ell(16, 24, 3.2, 1.8, "b", "l", None, "d")
    r.outline({"b": "Q", "l": "Q", "h": "Q", "d": "q", "p": "Q", "e": "Q"}, OL)
    return r

CAT_LIGHT_P = {"b": "#d8dded", "l": "#e9edf8", "h": "#ffffff", "d": "#a7b0ca", "p": "#ff9ac4", "e": "#2a3270",
               "Q": "#6f7898", "q": "#505980", "O": OL}

# ── the developer (back view, 3/4 turn) ──
SKIN, SKIN_L, SKIN_D = "#f4b896", "#ffd0b4", "#cf8a6c"
HAIR, HAIR_L, HAIR_H = "#2d1a2c", "#47283e", "#744a6c"
TEE, TEE_L, TEE_D, DOT = "#9a86f5", "#b3a5ff", "#7560dc", "#e8e2ff"
PERSON_P = {"H": HAIR, "M": HAIR_L, "L": HAIR_H, "s": SKIN, "t": SKIN_L, "k": SKIN_D,
            "T": TEE, "u": TEE_L, "v": TEE_D, "d": DOT, "e": "#2d1a2c", "b": "#ff9aa2",
            "Q": "#1a0f1a", "q": "#a86a58", "z": "#4c3f9a", "O": OL}


def _hair(r, dx=0, dy=0):
    r.ell(17 + dx, 15 + dy, 15, 13, "H", "M", "L")
    r.ell(8 + dx, 6 + dy, 5.5, 4.5, "H", "M", "L"); r.ell(17 + dx, 3.5 + dy, 6.5, 4.5, "H", "M", "L")
    r.ell(26 + dx, 6 + dy, 5.5, 4.5, "H", "M", "L")
    r.ell(17 + dx, 24 + dy, 12, 5, "H", "M", None)


def head_back():
    r = R(34, 34)
    r.rect(12, 26, 10, 7, "s"); r.rect(12, 30, 10, 3, "k")                     # neck
    r.ell(2, 18, 2.2, 3, "s", "t"); r.ell(32, 18, 2.2, 3, "s", None, None, "k")  # ears
    _hair(r)
    for (x, y) in [(9, 8), (10, 7), (11, 7), (22, 6), (23, 6), (24, 7), (15, 4), (16, 3), (17, 3), (13, 14), (14, 13)]:
        r.put(x, y, "L")
    r.outline({"H": "Q", "M": "Q", "L": "Q", "s": "q", "k": "q", "t": "q"}, OL)
    return r


def head_turn():
    r = R(34, 34)
    r.rect(12, 26, 10, 7, "s"); r.rect(12, 30, 10, 3, "k")
    r.ell(7, 19, 6.5, 8, "s", "t", None, "k")                                   # cheek / face turned to the left
    r.ell(31.5, 18, 2.2, 3, "s", None, None, "k")
    r.rect(0, 19, 2, 2, "s")                                                    # nose
    _hair(r, 2, 0)
    for (x, y) in [(11, 8), (12, 7), (13, 7), (24, 6), (25, 6), (26, 7), (17, 4), (18, 3), (19, 3)]:
        r.put(x, y, "L")
    r.rect(9, 14, 4, 1, "H")                                                    # eyebrow
    for (x, y) in [(3, 17), (4, 18), (5, 18), (6, 17)]:
        r.put(x, y, "e")                                                        # closed smiling eye
    r.rect(2, 21, 2, 1, "b"); r.rect(1, 24, 3, 1, "k")                          # blush, smile
    r.outline({"H": "Q", "M": "Q", "L": "Q", "s": "q", "k": "q", "t": "q"}, OL)
    return r


def torso():
    r = R(68, 58)
    r.poly([(23, 0), (45, 0), (56, 3), (64, 9), (68, 18), (68, 58), (0, 58), (0, 18), (4, 9), (12, 3)], "T")
    for y in range(58):
        for x in range(68):
            if r.get(x, y) == "T":
                if x >= 52 or y >= 50: r.put(x, y, "v")
                elif x <= 3 and y > 8: r.put(x, y, "u")
    r.rect(33, 4, 2, 54, "v")                                                    # spine seam
    r.rect(24, 0, 20, 4, "v")                                                    # collar
    for j, y in enumerate(range(9, 56, 7)):
        for x in range(4 + (j % 2) * 5, 66, 10):
            if r.get(x, y) in ("T", "u"): r.rect(x, y, 2, 2, "d")
    r.outline({"T": "z", "u": "z", "v": "z", "d": "z"}, OL)
    return r


def cushion():
    r = R(54, 50)
    r.ell(27, 25, 26.5, 24.5, "C", "a", "f", "g")
    for (x, y) in [(15, 14), (35, 12), (26, 27), (10, 31), (41, 30), (22, 41), (36, 41)]:
        r.ell(x, y, 2.6, 2.6, "w")
    r.outline({"C": "Q", "a": "Q", "f": "Q", "g": "Q", "w": "Q"}, OL)
    return r

CUSHION_P = {"C": "#ec4f80", "a": "#ff6e9a", "f": "#ff94b6", "g": "#c23a68", "w": "#ffe3ec", "Q": "#7c1e48", "O": OL}


def arm(points, sleeve=True, hand=True, fingers="up", t=9):
    """points in half-px. With sleeve=True the first segment is the sleeve, the rest bare skin."""
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    pad = 10
    x0, y0 = int(min(xs)) - pad, int(min(ys)) - pad
    r = R(int(max(xs)) - x0 + pad, int(max(ys)) - y0 + pad)
    P = [(x - x0, y - y0) for x, y in points]
    start = 0
    if sleeve:
        r.line(*P[0], *P[1], t + 2, "T", "v"); start = 1
    for i in range(start, len(P) - 1):
        r.line(*P[i], *P[i + 1], t - 2, "s", "k")
    if hand:
        hx, hy = P[-1]
        r.ell(hx, hy, 5.2, 4.2, "s", "t", None, "k")
        if fingers == "up":
            for dx in (-3, 0, 3):
                r.rect(int(hx) + dx - 1, int(hy) - 7, 2, 4, "s")
        else:
            for dy in (-2, 1, 4):
                r.rect(int(hx) - 9, int(hy) + dy - 1, 5, 2, "s")
    r.outline({"T": "z", "v": "z", "s": "q", "k": "q", "t": "q"}, OL)
    return r, x0, y0


LEG_P = {"s": SKIN, "k": SKIN_D, "t": SKIN_L, "P": "#38449a", "p": "#262e74", "W": "#eef1ff", "w": "#b8c0ec",
         "n": "#ff4fd8", "Q": "#a86a58", "q": "#0c0a22", "O": OL}


def leg():
    """thigh pointing left, shin down, sneaker. 62 x 50 half-px"""
    r = R(62, 50)
    r.line(54, 10, 12, 12, 13, "s", "k")
    r.line(10, 14, 9, 36, 10, "s", "k")
    r.rect(44, 2, 16, 16, "P"); r.rect(44, 13, 16, 5, "p"); r.rect(44, 2, 16, 2, "P")
    r.poly([(0, 37), (14, 37), (17, 42), (17, 46), (0, 46)], "W"); r.rect(0, 43, 17, 3, "w"); r.rect(0, 46, 17, 2, "n")
    r.rect(5, 37, 8, 1, "w")
    r.outline({"s": "Q", "k": "Q", "P": "q", "p": "q", "W": "q", "w": "q", "n": "q"}, OL)
    return r


MOUSE_P = {"m": "#2f3c8c", "l": "#4a5fd0", "h": "#8294ff", "d": "#141a45", "p": "#ff4fd8", "Q": "#0c0a22", "O": OL}


def mouse():
    r = R(12, 18)
    r.ell(6, 9, 5.8, 8.8, "m", "l", "h", "d")
    r.rect(6, 1, 1, 7, "d"); r.rect(2, 8, 9, 1, "d"); r.rect(5, 3, 2, 3, "p")
    r.outline({"m": "Q", "l": "Q", "h": "Q", "d": "Q", "p": "Q"}, OL)
    return r
