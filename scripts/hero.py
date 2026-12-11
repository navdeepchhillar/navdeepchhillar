import random
from PIL import Image, ImageEnhance
from lib import *
from sprites_new import *
from sprites_new import cat_dark, cat_dark_tail, cat_light, head_back, head_turn, torso, cushion, arm, leg, mouse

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
        "@keyframes pk{0%{transform:translateY(0)}33%{transform:translateY(28px)}66%{transform:translateY(28px);opacity:0}}"
        ".flick{animation:fl 8s steps(1,end) infinite}"
        "@keyframes fl{0%{opacity:1}88%{opacity:.15}90%{opacity:1}93%{opacity:.2}95%{opacity:1}}"
        # --- seated person + cats (one 12s loop) ---
        ".hC,.aP{opacity:0}"
        ".hM{animation:hM 12s steps(1,end) infinite}@keyframes hM{0%{opacity:1}30%{opacity:0}70%{opacity:1}}"
        ".hC{animation:hC 12s steps(1,end) infinite}@keyframes hC{0%{opacity:0}30%{opacity:1}70%{opacity:0}}"
        ".aK{animation:aK 12s steps(1,end) infinite}@keyframes aK{0%{opacity:1}40%{opacity:0}80%{opacity:1}}"
        ".aP{animation:aP 12s steps(1,end) infinite}@keyframes aP{0%{opacity:0}40%{opacity:1}80%{opacity:0}}"
        ".ty{animation:ty .6s steps(1,end) infinite}@keyframes ty{0%{transform:translateY(0)}50%{transform:translateY(2px)}}"
        ".pt{animation:pt 1s steps(1,end) infinite}@keyframes pt{0%{transform:translateX(0)}25%{transform:translateX(-2px)}50%{transform:translateX(-4px)}75%{transform:translateX(-2px)}}"
        ".ms{animation:ms 3.6s steps(1,end) infinite}@keyframes ms{0%{transform:translate(0,0)}20%{transform:translate(4px,0)}40%{transform:translate(4px,-4px)}60%{transform:translate(0,-4px)}80%{transform:translate(-4px,0)}}"
        ".fl1{animation:fl1 3.2s steps(1,end) infinite}@keyframes fl1{0%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
        ".fl2{animation:fl1 3.8s steps(1,end) -1.3s infinite}"
        ".sh1{animation:sh1 3.2s steps(1,end) infinite}@keyframes sh1{0%{opacity:.55}50%{opacity:.3}}"
        ".sh2{animation:sh1 3.8s steps(1,end) -1.3s infinite}"
        ".zz{animation:zz 3.6s steps(1,end) infinite}@keyframes zz{0%{opacity:0;transform:translate(0,4px)}15%{opacity:1;transform:translate(0,0)}45%{opacity:1;transform:translate(4px,-4px)}75%{opacity:.5;transform:translate(8px,-8px)}90%{opacity:0;transform:translate(8px,-8px)}}"
        ".hrt{animation:hrt 1.6s steps(1,end) infinite}@keyframes hrt{0%{opacity:1;transform:translateY(0)}35%{opacity:1;transform:translateY(-4px)}70%{opacity:.6;transform:translateY(-8px)}90%{opacity:0;transform:translateY(-12px)}}"
        ".bk{transform-box:fill-box;transform-origin:50% 50%;animation:bk 4s steps(1,end) infinite}@keyframes bk{0%{transform:scaleY(1)}90%{transform:scaleY(.2)}95%{transform:scaleY(1)}}"
        ".tl{animation:tl 1.6s steps(1,end) infinite}@keyframes tl{0%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
    )
    S = Svg(W, H, P,
            title="NAVDEEP's pixel-art developer room",
            desc="A pixel-art gaming and AI workstation: a dark room with a neon NAVDEEP sign, a monitor showing Python code and an AI agent flow, a laptop playing Aujla SZN 1, an RGB keyboard and a glowing mouse, a developer seen from behind in a gaming chair (right hand on the mouse, left hand switching between the keyboard and petting a dark grey cat on their lap, head turning between the monitor and the cat), a light grey cat sleeping on the desk, a warm desk lamp and floating retro objects.",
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

    def put(r, pal, gx, gy, **kw):
        S.sprite(r.rows(), pal, gx, gy, scale=0.5, **kw)

    # ── framed pixel poster (moved over the laptop) ────────────────────
    S.open_g('transform="translate(124 0)"')
    S.panel(12, 49, 19, 17, "#0e1550", border="#3a4590")
    S.text("LVL", 16, 52, CYAN, font=3)
    S.text("99", 15, 58, PINK)
    S.path_rects([(14, 63, 1, 1), (28, 54, 1, 1), (27, 62, 1, 1)], WARM)

    S.close_g()
    # ── laptop (moved closer to the monitor) ───────────────────────────
    S.open_g('transform="translate(100 0)"')
    S.rect(6, 70, 44, 30, "#b23a48", opacity=0.22, extra=' filter="url(#glow2)"')
    S.panel(8, 72, 40, 25, "#171d48", border="#2f3a85")
    S.rect(27, 72, 2, 1, "#6c78c8")  # camera
    S.rect(10, 74, 36, 21, "#05070f")
    im = album_pixels(cover_path, 21)
    px = im.load()
    for y in range(21):
        x = 0
        while x < 21:
            c = px[x, y]
            k = x
            while k < 21 and px[k, y] == c:
                k += 1
            S.rect(10 + x, 74 + y, k - x, 1, "#%02x%02x%02x" % c)
            x = k
    S.rect(32, 74, 14, 21, "#0b1d22")
    S.rect(31, 74, 1, 21, "#e0504a")
    S.text("SZN", 34, 76, TEXT, font=3)
    S.text("AUJ", 34, 82, DIM, font=3)
    for i, d in enumerate([0, -.4, -.8]):
        S.rect(34 + i * 4, 88, 2, 4, "#e0504a" if i % 2 == 0 else PINK, extra=f' class="eq" style="animation-delay:{d}s"')
    S.rect(34, 93, 10, 1, DIMMER); S.rect(34, 93, 5, 1, "#e0504a")
    S.panel(5, 97, 46, 3, "#222a62", border="#3a4590")
    S.path_rects([(9 + i * 3, 98, 2, 1) for i in range(13)], CYAN, opacity=0.55)

    S.close_g()
    # ── main monitor (centre, small) ───────────────────────────────────
    S.rect(77, 45, 70, 49, BLUE, opacity=0.34, extra=' filter="url(#glow2)"')
    S.rect(109, 91, 6, 8, "#1a2046"); S.rect(109, 91, 2, 8, "#2a3270")
    S.rect(100, 98, 24, 3, "#1a2046"); S.rect(100, 98, 24, 1, "#3a4590")
    S.panel(80, 48, 64, 43, "#141a3f", border="#2f3a85")
    S.rect(111, 89, 2, 1, PINK)  # power led
    SX, SY = 82, 50
    S.rect(SX, SY, 60, 36, "#080c22")
    S.rect(SX, SY, 60, 6, "#121838")                       # title bar + tab
    S.path_rects([(84, 52, 2, 2), (87, 52, 2, 2), (90, 52, 2, 2)], HOT)
    S.rect(87, 52, 2, 2, WARM); S.rect(90, 52, 2, 2, GREEN)
    S.rect(94, SY, 34, 6, "#080c22"); S.rect(94, SY, 34, 1, CYAN)
    S.text("AGENT.PY", 96, 51, TEXT, font=3)
    S.rect(SX, 56, 4, 22, "#0d1236")                       # activity bar
    S.rect(SX, 57, 1, 3, CYAN)
    S.path_rects([(83, 57, 2, 2), (83, 61, 2, 2), (83, 65, 2, 2)], DIMMER); S.rect(83, 57, 2, 2, DIM)
    S.rect(86, 56, 12, 22, "#0a0f2c")                      # explorer
    files = [(0, WARM, 5), (1, CYAN, 6), (1, CYAN, 4), (0, WARM, 4), (1, PINK, 5), (1, GREEN, 4), (1, CYAN, 3)]
    for i, (ind, col, ln) in enumerate(files):
        yy = 57 + i * 3
        S.rect(88 + ind * 2, yy, 2, 2, col)
        S.rect(91 + ind * 2, yy, ln, 1, DIM if i != 1 else TEXT, opacity=0.9)
    S.rect(98, 56, 26, 22, "#080c22")                      # editor
    code = [(0, [(4, PURPLE), (6, CYAN), (3, TEXT)]), (0, [(3, PURPLE), (5, CYAN), (3, PURPLE)]),
            (2, [(4, GREEN), (7, "#2c7a62")]), (2, [(5, CYAN), (2, TEXT), (5, PINK)]),
            (2, [(3, PURPLE), (6, CYAN), (2, PINK)]), (4, [(4, CYAN), (2, TEXT), (4, WARM)]),
            (2, [(5, PURPLE), (4, TEXT)])]
    for i, (ind, toks) in enumerate(code):
        yy = 57 + i * 3
        S.rect(99, yy, 1, 1, DIMMER)
        cx = 101 + ind
        for (ln, col) in toks:
            S.rect(cx, yy, ln, 2, col, opacity=0.95)
            cx += ln + 1
    S.rect(109, 57 + 6 * 3, 1, 2, TEXT, extra=' class="blink"')
    S.rect(124, 56, 18, 22, "#0b1236"); S.rect(124, 56, 1, 22, "#1a2466")   # agent flow
    for i, (lab, col) in enumerate([("USER", BLUE), ("LLM", PURPLE), ("RAG", CYAN)]):
        yy = 56 + i * 7
        S.rect(125, yy, 17, 7, col)
        S.text(lab, 125 + (17 - text_width(lab, 3)) // 2, yy + 1, "#070b22", font=3)
    S.rect(132, 57, 3, 2, "#ffffff", extra=' class="pk"')
    S.rect(SX, 78, 60, 8, "#06091c"); S.rect(SX, 78, 60, 1, "#1a2466")        # terminal
    S.text("> RAG OK 0.94", 84, 80, GREEN, font=3)
    S.rect(137, 80, 2, 5, TEXT, extra=' class="blink"')
    S.path_rects([(130, 50, 8, 1), (127, 51, 8, 1)], "#ffffff", opacity=0.05)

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
    S.panel(180, 132, 28, 8, "#0d1236", border="#2a3a8f")      # PC tower
    S.rect(183, 135, 22, 1, CYAN, extra=' class="pulse"')
    S.rect(183, 134, 22, 3, CYAN, opacity=0.35, extra=' filter="url(#glow1)"')
    S.path_rects([(184, 138, 4, 1), (190, 138, 4, 1)], PURPLE)

    # ── desk items (scaled to a real person: keyboard ~ 2.6 heads wide) ─
    S.rect(86, 112, 40, 8, PINK, opacity=0.35, extra=' filter="url(#glow)"')
    S.rect(104, 112, 22, 8, CYAN, opacity=0.30, extra=' filter="url(#glow)"')
    S.panel(84, 106, 43, 11, "#0c1030", border="#2a3070")
    for i in range(12):
        x = 87 + i * 3
        S.open_g(f'class="k" style="animation-delay:-{i * 0.27:.2f}s"')
        S.path_rects([(x, 108, 2, 1), (x, 110, 2, 1), (x, 112, 2, 1)], None)
        S.close_g()
    S.open_g('class="k" style="animation-delay:-3s"')
    S.path_rects([(87, 114, 2, 1), (90, 114, 2, 1), (93, 114, 2, 1), (97, 114, 14, 1), (113, 114, 2, 1), (116, 114, 2, 1), (119, 114, 2, 1), (122, 114, 2, 1)], None)
    S.close_g()
    S.panel(133, 103, 20, 15, "#090d27", border="#1f5f86")      # mouse pad
    S.rect(139.5, 113, 8, 6, PINK, opacity=0.5, extra=' filter="url(#glow)"')
    put(mouse(), MOUSE_P, 140, 106)
    S.rect(10, 107, 11, 10, CYAN, opacity=0.18, extra=' filter="url(#glow1)"')
    S.sprite(GLASS, GLASS_P, 12, 107)
    S.rect(10, 116, 11, 1, "#05071a", opacity=0.6)
    S.sprite(PHONES, PHONES_P, 24, 106)
    S.rect(22, 117, 17, 1, "#05071a", opacity=0.55)
    S.sprite(BIGPLANT, PLANT_P, 224, 101)

    # ── dark grey cat, now sitting on the desk (floating a little) ─────
    S.rect(160, 119, 16, 1, "#05071a", opacity=0.5, extra=' class="sh1"')
    S.open_g('class="fl1"')
    put(cat_dark_tail(), CAT_DARK_P, 156, 107, cls="tl")
    put(cat_dark(), CAT_DARK_P, 160, 103)
    for (ex, ey, ew, eh) in CAT_DARK_EYES:
        S.rect(160 + ex * .5, 103 + ey * .5, ew * .5, eh * .5, "#ffd447", extra=' class="bk"')
        S.rect(160 + (ex + 1) * .5, 103 + ey * .5, .5, eh * .5, "#1a1426", extra=' class="bk"')
    S.close_g()

    # light grey cat sleeping on the desk (right side), floating a little
    S.rect(199, 121, 20, 1, "#05071a", opacity=0.5, extra=' class="sh2"')
    S.open_g('class="fl2"')
    put(cat_light(), CAT_LIGHT_P, 196, 106)
    S.close_g()
    for (zx, zy, d) in [(198, 99, 0), (203, 96, -1.2), (208, 93, -2.4)]:
        S.open_g(f'class="zz" style="animation-delay:{d}s"')
        S.text("Z", zx, zy, "#cfe8ff", font=3)
        S.close_g()

    # ── vignette ───────────────────────────────────────────────────────
    S.rect(0, 0, W, H, "url(#vig)")
    return S
