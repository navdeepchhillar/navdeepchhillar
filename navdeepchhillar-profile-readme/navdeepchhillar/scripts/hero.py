import random
from PIL import Image, ImageEnhance
from lib import *

# ── sprites ────────────────────────────────────────────────────────────────
def pad(rows):
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]

HEART = pad([".pp...pp.", "pwpp.pppp", "ppppppppp", "ppppppppp", ".ppppppp.", "..ppppp..", "...ppp...", "....p...."])
HEART_P = {"p": PINK, "w": "#ffd6f6"}
COIN = pad(["..yyyy..", ".yYYYYy.", "yYYwoYYy", "yYYwoYYy", "yYYooYYy", "yYYooYYy", ".yYYYYy.", "..yyyy.."])
COIN_P = {"y": "#c98a12", "Y": "#ffd447", "w": "#fff3b0", "o": "#ffb347"}
STAR = pad(["....c....", "....c....", "...ccc...", "ccccwcccc", "...ccc...", "....c....", "....c...."])
STAR_P = {"c": CYAN, "w": "#ffffff"}
PAD_ = pad(["..bbbbbbbbbb..", ".bbbwbbbbpbbb.", "bbbwwwbbpbcbbb", "bbbbwbbbbcbbbb", "bbbbbbbbbbbbbb", "bbb..bbbb..bbb", ".bb........bb."])
PAD_P = {"b": "#6a4be0", "w": "#e4e9ff", "p": PINK, "c": CYAN}
GHOST = pad(["...wwww...", "..wwwwww..", ".wwwwwwww.", ".wwkwwkww.", ".wwkwwkww.", ".wwwwwwww.", ".wwwwwwww.", ".wwwwwwww.", ".wwwwwwww.", ".ww.ww.ww.", ".w..w..w.."])
GHOST_P = {"w": "#bcd0ff", "k": "#1b2a6b"}
FLOPPY = pad(["bbbbbbbbbb.", "bbmmmmmmbbb", "bbmmmmkmbbb", "bbmmmmmmbbb", "bbbbbbbbbbb", "bwwwwwwwwwb", "bwwwwwwwwwb", "bwwccccwwwb", "bwwwwwwwwwb", "bwwwwwwwwwb", "bbbbbbbbbbb"])
FLOPPY_P = {"b": "#3b6fd6", "m": "#aab4d8", "k": "#1b2a6b", "w": "#e4e9ff", "c": PINK}
ROBOT = pad([".....p.....", ".....p.....", ".bbbbbbbbb.", "bbbbbbbbbbb", "bbcccbcccbb", "bbcwcbcwcbb", "bbcccbcccbb", "bbbbbbbbbbb", "bbbmmmmmbbb", "bbbbbbbbbbb", ".bbbbbbbbb."])
ROBOT_P = {"b": "#5a6fe0", "c": CYAN, "w": "#ffffff", "m": "#2b3a9a", "p": PINK}
CASSETTE = pad(["bbbbbbbbbbbbbb", "bppppppppppppb", "bpwwwwwwwwwwpb", "bpwkkwwwwkkwpb", "bpwkckwwkckwpb", "bpwwkwwwwkwwpb", "bppppppppppppb", "bbdd.bbbb.ddbb", "bbbbbbbbbbbbbb"])
CASSETTE_P = {"b": "#2b3a9a", "p": "#8b5cf6", "w": "#e4e9ff", "k": "#1b2a6b", "c": WARM, "d": "#141d52"}
PLANT = pad(["....g....", ".g..g..g.", ".gg.g.gg.", "..ggGgg..", "...gGg...", "....g....", ".ppppppp.", ".pPPPPPp.", ".pPPPPPp.", "..pPPPp..", "..ppppp.."])
PLANT_P = {"g": "#3fdc8a", "G": "#1e9e5c", "p": "#8b5cf6", "P": "#6a3fd0"}
BIGPLANT = pad([".....gg.....", "....gGGg....", ".gg.gGg.gg..", "gGGggGggGGg.", ".gGGgGgGGg..", "..gGGGGGg...", "....gGg.....", "....gGg.....",
                "..g.gGg.g...", ".gGgGGGgGg..", "..gGGGGGg...", "....gGg.....", "....gGg.....", "...ppppp....", "..pPPPPPp...", "..pPPPPPp...", "...pPPPp...."])
HANDHELD = pad([".pppppppppp.", ".pDDDDDDDDp.", ".pDggggggDp.", ".pDggggggDp.", ".pDDDDDDDDp.", ".ppwpppppcp.", ".pwwwppppcp.", ".pppppppppp."])
HANDHELD_P = {"p": "#7c4ddb", "D": "#101a3a", "g": "#46f0a0", "w": "#e4e9ff", "c": PINK}
GLASS = pad(["w.....w", "w.....w", "w.....w", "wcccccw", "wcccccw", "wcccccw", "wcccccw", ".wcccw.", "..www.."])
PHONES = pad(["...bbbbbbb...", "..b.......b..", ".b.........b.", ".b.........b.", "ppp.......ppp", "pwp...s...pwp", "ppp...s...ppp", ".p....s....p.", "......s......", "......s......", "....sssss...."])
PHONES_P = {"b": "#5a6fe0", "p": PINK, "w": "#ffd6f6", "s": "#2a3270"}
GLASS_P = {"w": "#9fd8ff", "c": "#2a9fd0"}


def line_pts(x0, y0, x1, y1):
    pts = []
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        pts.append((x0, y0, 1, 1))
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy; x0 += sx
        if e2 <= dx:
            err += dx; y0 += sy
    return pts


def album_pixels(path, n=44):
    from PIL import ImageFilter
    base = Image.open(path).convert("RGB")
    lut = [int(255 * ((i / 255) ** 0.7)) for i in range(256)]
    im = base.point(lut * 3)
    im = ImageEnhance.Color(im).enhance(1.3)
    im = ImageEnhance.Contrast(im).enhance(1.15)
    im = im.resize((n, n), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1, percent=120, threshold=2))
    return im.quantize(colors=32, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")


def hero(cover_path):
    W, H, P = 240, 140, 4
    defs = (
        f'<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b24"/><stop offset=".7" stop-color="#0d1548"/><stop offset="1" stop-color="#0b1038"/></linearGradient>'
        f'<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241f5a"/><stop offset="1" stop-color="#110f2e"/></linearGradient>'
        f'<linearGradient id="under" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c24"/><stop offset="1" stop-color="#03040c"/></linearGradient>'
        f'<linearGradient id="neon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>'
        f'<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{WARM}" stop-opacity=".42"/><stop offset="1" stop-color="{WARM}" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a5c"/><stop offset="1" stop-color="#2b3a9a"/></linearGradient>'
        f'<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></radialGradient>'
    )
    css = (
        ".eq{transform-box:fill-box;transform-origin:50% 100%;animation:eq 1.2s steps(1,end) infinite}"
        "@keyframes eq{0%{transform:scaleY(.4)}33%{transform:scaleY(1)}66%{transform:scaleY(.65)}}"
        ".pk{animation:pk 3s steps(1,end) infinite}"
        "@keyframes pk{0%{transform:translateY(0)}33%{transform:translateY(32px)}66%{transform:translateY(32px);opacity:0}}"
        ".flick{animation:fl 8s steps(1,end) infinite}"
        "@keyframes fl{0%{opacity:1}88%{opacity:.15}90%{opacity:1}93%{opacity:.2}95%{opacity:1}}"
    )
    S = Svg(W, H, P,
            title="NAVDEEP's pixel-art developer room",
            desc="A pixel-art gaming and AI workstation: a dark room with a neon NAVDEEP sign, a monitor showing Python code and an AI agent flow, a laptop playing Aujla SZN 1, an RGB keyboard, a glowing mouse, a warm desk lamp and floating retro objects.",
            css=css, defs=defs)
    rnd = random.Random(7)

    # ── wall ───────────────────────────────────────────────────────────
    S.rect(0, 0, W, H, "url(#wall)")
    bricks = []
    for row in range(0, 100, 6):
        bricks.append((0, row, W, 1))
        off = 0 if (row // 6) % 2 == 0 else 8
        for x in range(off, W, 16):
            bricks.append((x, row + 1, 1, 5))
    S.path_rects(bricks, "#1a2468", opacity=0.30)

    # warm lamp wash + cone
    S.raw('<polygon points="296,152 664,152 740,420 220,420" fill="url(#cone)" opacity=".9"/>')
    S.rect(70, 36, 100, 64, WARM, opacity=0.10, extra=' filter="url(#glow2)"')

    # ── round window (night) ───────────────────────────────────────────
    for (y, x0, w) in circle_spans(207, 26, 19):
        S.rect(x0, y, w, 1, "#3b6fd6")
    for (y, x0, w) in circle_spans(207, 26, 17):
        S.rect(x0, y, w, 1, "url(#sky)")
    # moon, clouds, stars
    for (y, x0, w) in circle_spans(198, 17, 4):
        S.rect(x0, y, w, 1, "#ffe9a8")
    for (y, x0, w) in circle_spans(200, 16, 3):
        S.rect(x0, y, w, 1, "#16257a")
    S.path_rects([(212, 14, 1, 1), (219, 20, 1, 1), (214, 31, 1, 1), (222, 34, 1, 1), (196, 33, 1, 1), (216, 10, 1, 1), (201, 38, 1, 1)], "#ffffff", extra=' class="tw"')
    S.path_rects([(211, 36, 9, 2), (213, 34, 5, 2), (196, 28, 7, 1), (198, 27, 3, 1)], "#6f86e8", opacity=0.55)
    # mullions
    S.rect(206, 9, 2, 34, "#3b6fd6")
    S.rect(189, 25, 36, 2, "#3b6fd6")
    S.rect(186, 45, 42, 2, "#5b3fc0")
    S.rect(186, 47, 42, 1, "#2a1f6b")

    # ── neon signs ─────────────────────────────────────────────────────
    S.panel(8, 5, 38, 22, "#060924", border=DIMMER)
    sign_cols = [CYAN, PINK, CYAN]
    for i, ch in enumerate("</>"):
        x = 11 + i * 12
        S.open_g('filter="url(#glow)" opacity=".95"'); S.text(ch, x, 9, sign_cols[i], scale=2); S.close_g()
        S.text(ch, x, 9, sign_cols[i], scale=2)
    S.panel(75, 5, 90, 22, "#060924", border=DIMMER)
    name_cols = [CYAN, "#5fb4ff", BLUE, PURPLE, "#c05cff", PINK, HOT]
    for (dx, dy) in [(77, 7), (161, 7), (77, 23), (161, 23)]:
        S.rect(dx, dy, 2, 2, DIMMER)
    for i, ch in enumerate("NAVDEEP"):
        x = 79 + i * 12
        cls = ' class="flick"' if i == 5 else ""
        S.open_g(f"{cls}")
        S.open_g('filter="url(#glow)" opacity=".95"'); S.text(ch, x, 9, name_cols[i], scale=2); S.close_g()
        S.text(ch, x, 9, name_cols[i], scale=2)
        S.close_g()

    # ── framed AI-chip poster ──────────────────────────────────────────
    S.panel(52, 5, 20, 30, "#0a0f33", border="#8b5cf6")
    pins = []
    for i in range(4):
        o = 57 + i * 3
        pins += [(o, 9, 1, 2), (o, 24, 1, 2), (53 + 1, 12 + i * 3, 2, 1), (66 + 2, 12 + i * 3, 2, 1)]
    S.path_rects(pins, CYAN, opacity=0.8)
    S.panel(56, 11, 12, 14, "#1b2a6b", border=CYAN, notch=1)
    S.text("AI", 59, 15, PINK, font=3)
    S.rect(59, 21, 6, 1, PURPLE)
    S.text("LLM", 56, 27, DIM, font=3)

    # ── shelves ────────────────────────────────────────────────────────
    def shelf(x, y, w):
        S.rect(x, y, w, 1, "#9a7448")
        S.rect(x, y + 1, w, 2, "#5a3f2a")
        S.rect(x, y + 3, w, 1, "#1d1428", opacity=0.6)
        for bx in (x + 3, x + w - 5):
            S.rect(bx, y + 3, 2, 3, "#3a2a22")
    shelf(8, 40, 42)
    S.sprite(ROBOT, ROBOT_P, 11, 29)
    S.sprite(CASSETTE, CASSETTE_P, 25, 31)
    S.sprite(PLANT, PLANT_P, 40, 29)
    shelf(166, 62, 64)
    S.sprite(PLANT, PLANT_P, 170, 51)
    S.sprite(HANDHELD, HANDHELD_P, 184, 54)
    S.sprite(COIN, COIN_P, 202, 54)
    S.sprite(COIN, COIN_P, 212, 54)
    S.sprite(COIN, COIN_P, 207, 46)

    # ── floating objects ───────────────────────────────────────────────
    S.sprite(FLOPPY, FLOPPY_P, 171, 12, cls="bob", style="animation-delay:-.4s")
    S.sprite(STAR, STAR_P, 178, 33, cls="tw")
    S.sprite(HEART, HEART_P, 172, 74, cls="bob", style="animation-delay:-1.2s")
    S.sprite(PAD_, PAD_P, 193, 79, cls="bob", style="animation-delay:-.8s")
    S.sprite(COIN, COIN_P, 218, 73, cls="bob", style="animation-delay:-1.8s")
    S.sprite(GHOST, GHOST_P, 166, 40, cls="bob", style="animation-delay:-.2s")
    S.sprite(STAR, STAR_P, 232, 56, cls="tw", style="animation-delay:-1s")
    for (x, y, c) in [(160, 46, CYAN), (230, 90, PINK), (50, 62, PURPLE), (96, 100 - 70, PINK), (150, 30, CYAN), (236, 36, PURPLE)]:
        S.rect(x, y, 1, 1, c, extra=' class="tw" style="animation-delay:-%.1fs"' % rnd.random())

    # ── lamp bar ───────────────────────────────────────────────────────
    S.rect(74, 35, 94, 2, "#1b2147")
    S.rect(74, 35, 94, 1, "#3a4590")
    S.rect(74, 37, 94, 1, "#fff0c2")
    S.rect(74, 37, 94, 2, WARM, opacity=0.8, extra=' filter="url(#glow1)"')
    S.rect(118, 32, 6, 3, "#1b2147")

    # ── laptop (left) ──────────────────────────────────────────────────
    S.rect(3, 43, 74, 52, "#b23a48", opacity=0.22, extra=' filter="url(#glow2)"')
    S.panel(4, 44, 72, 50, "#171d48", border="#2f3a85")
    S.rect(39, 44, 2, 1, "#6c78c8")  # camera
    S.rect(6, 46, 68, 46, "#05070f")
    im = album_pixels(cover_path, 44)
    px = im.load()
    for y in range(44):
        x = 0
        while x < 44:
            c = px[x, y]
            k = x
            while k < 44 and px[k, y] == c:
                k += 1
            S.rect(7 + x, 47 + y, k - x, 1, "#%02x%02x%02x" % c)
            x = k
    S.rect(52, 47, 22, 44, "#0b1d22")
    S.rect(51, 47, 1, 44, "#e0504a")
    S.text("AUJLA", 54, 50, TEXT, font=3)
    S.text("SZN 1", 54, 56, TEXT, font=3)
    S.text("KARAN", 54, 65, DIM, font=3)
    for i, d in enumerate([0, -.4, -.8, -.2]):
        S.rect(54 + i * 4, 71, 2, 6, "#e0504a" if i % 2 == 0 else PINK, extra=f' class="eq" style="animation-delay:{d}s"')
    S.rect(54, 82, 18, 1, DIMMER)
    S.rect(54, 82, 8, 1, "#e0504a")
    S.rect(54, 85, 3, 3, DIM); S.rect(59, 85, 3, 3, TEXT); S.rect(64, 85, 3, 3, DIM)
    S.rect(6, 94, 68, 1, "#3a4590")
    S.panel(2, 95, 76, 5, "#222a62", border="#3a4590")
    S.path_rects([(7 + i * 3, 97, 2, 1) for i in range(23)], CYAN, opacity=0.55)

    # ── main monitor (centre) ──────────────────────────────────────────
    S.rect(78, 38, 84, 56, BLUE, opacity=0.34, extra=' filter="url(#glow2)"')
    S.rect(116, 92, 8, 8, "#1a2046"); S.rect(116, 92, 2, 8, "#2a3270")
    S.rect(104, 99, 32, 3, "#1a2046"); S.rect(104, 99, 32, 1, "#3a4590")
    S.panel(80, 40, 80, 52, "#141a3f", border="#2f3a85")
    S.rect(120, 90, 1, 1, PINK)  # power led
    SX, SY = 82, 42
    S.rect(SX, SY, 76, 46, "#080c22")
    # title bar + tabs
    S.rect(SX, SY, 76, 6, "#121838")
    S.path_rects([(84, 44, 2, 2), (87, 44, 2, 2), (90, 44, 2, 2)], HOT)
    S.rect(87, 44, 2, 2, WARM); S.rect(90, 44, 2, 2, GREEN)
    S.rect(95, SY, 36, 6, "#080c22")
    S.rect(95, SY, 36, 1, CYAN)
    S.text("AGENT.PY", 97, 43, TEXT, font=3)
    S.text("RAG.PY", 133, 43, DIM, font=3)
    # activity bar
    S.rect(SX, 48, 5, 24, "#0d1236")
    S.rect(SX, 49, 1, 3, CYAN)
    S.path_rects([(83, 49, 3, 3), (83, 54, 3, 3), (83, 59, 3, 3), (83, 64, 3, 3)], DIMMER)
    S.path_rects([(83, 49, 3, 3)], DIM)
    # explorer
    S.rect(87, 48, 17, 24, "#0a0f2c")
    files = [(0, WARM, 8), (1, CYAN, 9), (1, CYAN, 7), (1, CYAN, 8), (0, WARM, 6), (1, PINK, 8), (1, CYAN, 6), (1, GREEN, 5)]
    for i, (ind, col, ln) in enumerate(files):
        yy = 49 + i * 3
        S.rect(89 + ind * 2, yy, 2, 2, col)
        S.rect(92 + ind * 2, yy, ln, 1, DIM if i != 1 else TEXT, opacity=0.9)
    # editor
    S.rect(104, 48, 31, 24, "#080c22")
    S.rect(104, 48, 5, 24, "#0a0f2c")
    code = [
        (0, [(5, PURPLE), (7, CYAN), (4, TEXT)]),
        (0, [(4, PURPLE), (6, CYAN), (3, PURPLE), (4, CYAN)]),
        (0, [(3, PURPLE), (8, CYAN), (3, DIM), (2, TEXT)]),
        (2, [(5, GREEN, ), (9, "#2c7a62")]),
        (2, [(6, CYAN), (2, TEXT), (7, PINK)]),
        (2, [(4, PURPLE), (7, CYAN), (3, PINK)]),
        (4, [(5, CYAN), (2, TEXT), (6, WARM)]),
        (2, [(6, PURPLE), (5, TEXT)]),
    ]
    for i, (ind, toks) in enumerate(code):
        yy = 49 + i * 3
        S.rect(105, yy, 2, 1, DIMMER)
        cx = 110 + ind
        for (ln, col) in toks:
            S.rect(cx, yy, ln, 2, col, opacity=0.95)
            cx += ln + 1
    S.rect(110 + 6 + 3, 49 + 7 * 3, 1, 2, TEXT, extra=' class="blink"')
    # agent flow panel
    S.rect(135, 48, 23, 24, "#0b1236")
    S.rect(135, 48, 1, 24, "#1a2466")
    flow = [("USER", BLUE), ("LLM", PURPLE), ("RAG", CYAN)]
    for i, (lab, col) in enumerate(flow):
        yy = 49 + i * 8
        S.rect(137, yy, 19, 7, col)
        S.text(lab, 137 + (19 - text_width(lab, 3)) // 2, yy + 1, "#070b22", font=3)
        if i < 2:
            S.rect(146, yy + 7, 1, 1, PINK)
    S.rect(145, 56, 3, 2, "#ffffff", extra=' class="pk"')
    # terminal
    S.rect(87, 72, 71, 16, "#06091c")
    S.rect(87, 72, 71, 1, "#1a2466")
    S.text("TERMINAL", 89, 74, DIMMER, font=3)
    S.text("> PYTHON AGENT.PY", 89, 80, GREEN, font=3)
    S.text("RAG OK  ACC 0.94", 89, 86 - 0, CYAN, font=3)
    S.rect(153, 86, 2, 5 - 0, TEXT, extra=' class="blink"')
    # glare
    S.path_rects([(140, 42, 14, 1), (136, 43, 14, 1)], "#ffffff", opacity=0.05)

    # ── desk ───────────────────────────────────────────────────────────
    S.rect(0, 100, W, 26, "url(#desk)")
    S.path_rects([(0, 106, W, 1), (0, 112, W, 1), (0, 119, W, 1)], "#3a2f8a", opacity=0.18)
    S.rect(0, 100, W, 1, "#4a45b0")
    S.rect(0, 126, W, 3, "#0b0e2a")
    S.rect(0, 126, W, 1, "#3a3f9a")
    S.rect(0, 129, W, 2, "url(#neon)")
    S.rect(0, 128, W, 4, "url(#neon)", opacity=0.55, extra=' filter="url(#glow)"')
    S.rect(0, 131, W, 9, "url(#under)")
    S.rect(10, 131, 6, 9, "#0b0f2e"); S.rect(224, 131, 6, 9, "#0b0f2e")
    # PC tower under the desk
    S.panel(180, 132, 28, 8, "#0d1236", border="#2a3a8f")
    S.rect(183, 135, 22, 1, CYAN, extra=' class="pulse"')
    S.rect(183, 134, 22, 3, CYAN, opacity=0.35, extra=' filter="url(#glow1)"')
    S.path_rects([(184, 138, 4, 1), (190, 138, 4, 1)], PURPLE)

    # ── desk items ─────────────────────────────────────────────────────
    # keyboard
    S.rect(64, 114, 86, 9, PINK, opacity=0.35, extra=' filter="url(#glow)"')
    S.rect(100, 114, 50, 9, CYAN, opacity=0.30, extra=' filter="url(#glow)"')
    S.panel(65, 107, 84, 13, "#0c1030", border="#2a3070")
    for i in range(26):
        x = 68 + i * 3
        S.open_g(f'class="k" style="animation-delay:-{i * 0.23:.2f}s"')
        S.path_rects([(x, 109, 2, 1), (x, 111, 2, 1), (x, 113, 2, 1), (x, 115, 2, 1)], None)
        S.close_g()
    S.open_g('class="k" style="animation-delay:-3s"')
    S.path_rects([(68, 117, 2, 1), (71, 117, 2, 1), (74, 117, 2, 1), (78, 117, 30, 1), (110, 117, 2, 1), (113, 117, 2, 1), (128, 117, 2, 1), (131, 117, 2, 1), (134, 117, 2, 1), (137, 117, 2, 1), (140, 117, 2, 1)], None)
    S.close_g()
    # mouse pad + mouse
    S.panel(153, 106, 40, 15, "#090d27", border="#1f5f86")
    S.rect(167, 109, 6, 9, PINK, opacity=0.55, extra=' filter="url(#glow)"')
    S.panel(167, 108, 6, 9, "#1d2556", border="#3a4590", notch=1)
    S.rect(168, 112, 4, 1, "#0a0e28")
    S.rect(169, 109, 1, 2, PINK)
    S.rect(168, 115, 4, 1, PINK)
    # glass of water + headphone stand
    S.rect(16, 107, 11, 10, CYAN, opacity=0.18, extra=' filter="url(#glow1)"')
    S.sprite(GLASS, GLASS_P, 18, 107)
    S.rect(16, 116, 11, 1, "#05071a", opacity=0.6)
    S.sprite(PHONES, PHONES_P, 38, 106)
    S.rect(36, 117, 17, 1, "#05071a", opacity=0.55)
    # desk plant
    S.sprite(BIGPLANT, PLANT_P, 205, 101)

    # ── vignette ───────────────────────────────────────────────────────
    S.rect(0, 0, W, H, "url(#vig)")
    return S
