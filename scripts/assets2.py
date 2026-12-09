from lib import *
from hero import (HEART, HEART_P, COIN, COIN_P, STAR, STAR_P, PAD_, PAD_P, GHOST, GHOST_P,
                  FLOPPY, FLOPPY_P, ROBOT, ROBOT_P, CASSETTE, CASSETTE_P, PLANT, PLANT_P, pad)

BAR_BG = "#0a0f2e"
BAR_BORDER = "#1f2a70"
NEON_DEFS = (
    f'<linearGradient id="neon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/>'
    f'<stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
)


def sprite_size(rows):
    return len(rows[0]), len(rows)


# ── section headers ─────────────────────────────────────────────────────────
def header(fname, title, sprite, pal, accent, out):
    W, H, P = 480, 22, 2
    S = Svg(W, H, P, title=title, desc=f"Section header: {title}", defs=NEON_DEFS)
    S.panel(0, 0, W, H, BAR_BG, border=BAR_BORDER, notch=2)
    S.rect(3, 3, 2, H - 6, accent)
    sw, sh = sprite_size(sprite)
    S.sprite(sprite, pal, 10, (H - sh) // 2, cls="bob")
    tx = 10 + sw + 7
    w = S.text(title, tx, 4, "url(#neon)", scale=2)
    # fading dotted rule + sparkles on the right
    x0 = tx + w + 10
    n = 0
    x = x0
    while x < W - 14:
        S.rect(x, 10, 2, 2, accent, opacity=max(0.12, 0.9 - n * 0.045))
        x += 5
        n += 1
    S.rect(W - 10, 7, 1, 1, CYAN, extra=' class="tw"')
    S.rect(W - 8, 13, 1, 1, PINK, extra=' class="tw" style="animation-delay:-1.4s"')
    S.save(f"{out}/{fname}")


# ── typing animation (pure SMIL, no external service) ──────────────────────
def typing(out):
    W, H, P = 480, 20, 2
    phrases = [
        "BUILDING INTELLIGENT SYSTEMS",
        "AI-POWERED APPLICATIONS & AGENTS",
        "RAG PIPELINES + MULTI-AGENT LLMS",
        "THINGS THAT ACTUALLY WORK",
    ]
    slot, typeT = 5.5, 2.2
    T = slot * len(phrases)
    S = Svg(W, H, P, title="Typing animation: Building intelligent systems, AI-powered applications and things that actually work",
            desc="Animated pixel text cycling through: " + "; ".join(p.title() for p in phrases))
    S.panel(0, 0, W, H, BAR_BG, border=BAR_BORDER, notch=2)
    y = (H - 7) // 2
    S.text(">", 8, y, PINK)
    S.rect(W - 8 - 1, 4, 1, 1, CYAN, extra=' class="tw"')
    cur_t, cur_x = [0.0], [8 + 8]
    for pi, ph in enumerate(phrases):
        wt = text_width(ph)
        x0 = (W - wt) // 2
        t_start = (pi * slot + 0.05) / T
        if pi > 0:
            cur_t.append(t_start); cur_x.append(x0)
        else:
            cur_t.append(t_start); cur_x.append(x0)
        t_off = ((pi + 1) * slot - 0.35) / T
        N = len(ph)
        for ci, ch in enumerate(ph):
            t_on = (pi * slot + 0.05 + typeT * (ci + 1) / N) / T
            if ch != " ":
                base = 1 if (pi == 0) else 0
                S.raw(f'<g opacity="{base}">')
                S.text(ch, x0 + ci * 6, y, CYAN)
                S.raw(
                    f'<animate attributeName="opacity" calcMode="discrete" dur="{T}s" repeatCount="indefinite" '
                    f'keyTimes="0;{t_on:.4f};{t_off:.4f}" values="0;1;0"/></g>'
                )
            cur_t.append(t_on); cur_x.append(x0 + (ci + 1) * 6)
    kt = ";".join(f"{t:.4f}" for t in cur_t)
    vx = ";".join(str(x * P) for x in cur_x)
    S.raw(
        f'<g class="blink"><rect x="{cur_x[0]*P}" y="{y*P}" width="{3*P}" height="{7*P}" fill="{PINK}">'
        f'<animate attributeName="x" calcMode="discrete" dur="{T}s" repeatCount="indefinite" keyTimes="{kt}" values="{vx}"/>'
        f"</rect></g>"
    )
    S.save(f"{out}/typing.svg")


# ── title / subtitle ───────────────────────────────────────────────────────
def subtitle(out):
    W, H, P = 480, 16, 2
    txt = "AI/ML ENGINEER | SOFTWARE DEVELOPER | GENAI ENTHUSIAST"
    S = Svg(W, H, P, title="AI/ML Engineer | Software Developer | GenAI Enthusiast", desc="Subtitle", defs=NEON_DEFS)
    w = text_width(txt)
    x = (W - w) // 2
    S.text(txt, x, 4, "url(#neon)")
    S.rect(x - 14, 7, 3, 3, PINK); S.rect(x + w + 11, 7, 3, 3, CYAN)
    S.save(f"{out}/subtitle.svg")


# ── player card (About) ────────────────────────────────────────────────────
def player_card(out):
    W, H, P = 170, 136, 2
    S = Svg(W, H, P, title="Player card for Navdeep: AI/ML engineer, B.Tech CSE (AI & ML) at MAIT, graduating 2027, CGPA 8.04, ML intern at Maruti Suzuki",
            desc="RPG-style status card", defs=NEON_DEFS)
    S.rect(3, 3, W - 2, H - 2, PURPLE, opacity=0.35)  # floating shadow
    S.panel(0, 0, W - 2, H - 2, "#0a0f2e", border=PURPLE, notch=2)
    S.rect(2, 2, W - 6, 26, "#111a45")
    S.sprite(ROBOT, ROBOT_P, 7, 5, scale=2, cls="bob")
    S.text("PLAYER 1", 38, 7, DIM)
    S.text("NAVDEEP", 38, 17, "url(#neon)", scale=1)
    S.rect(2, 28, W - 6, 1, PURPLE, opacity=0.8)
    rows = [
        ("CLASS", "AI/ML ENGINEER"),
        ("GUILD", "MAIT, DELHI"),
        ("DEGREE", "B.TECH CSE"),
        ("BRANCH", "AI & ML"),
        ("GRAD", "2027"),
        ("CGPA", "8.04"),
        ("QUEST", "ML INTERN"),
        ("", "MARUTI SUZUKI"),
    ]
    y = 36
    for lab, val in rows:
        if lab:
            S.text(lab, 8, y, DIM)
        if lab == "CGPA":
            S.text(val, 58, y, WARM)
            S.rect(88, y + 1, 60, 5, DIMMER)
            S.rect(88, y + 1, int(60 * 8.04 / 10), 5, GREEN)
            S.path_rects([(88 + i * 6, y + 1, 1, 5) for i in range(1, 10)], "#0a0f2e")
        else:
            S.text(val, 58, y, TEXT if lab else DIM)
        y += 11
    S.rect(8, H - 14, 3, 3, PINK, extra=' class="tw"'); S.rect(14, H - 14, 3, 3, CYAN, extra=' class="tw" style="animation-delay:-1s"')
    S.rect(20, H - 14, 3, 3, PURPLE, extra=' class="tw" style="animation-delay:-2s"')
    S.save(f"{out}/player-card.svg")


# ── chips ──────────────────────────────────────────────────────────────────
CHIP_H = 13
SPARK = pad(["....y....", "....y....", "...yyy...", "yyyyyyyyy", ".yyyyyyy.", "..yyyyy..", "..yy.yy..", ".yy...yy."])
SPARK_P = {"y": "#ffd447"}


def chip_h(font):
    return 13 if font == 5 else 9


def chip_layout(items, maxw, gap=3, padx=4, font=5):
    res, x, y = [], 0, 0
    ch = chip_h(font)
    for it in items:
        w = text_width(it, font) + 2 * padx
        if x > 0 and x + w > maxw:
            x, y = 0, y + ch + gap
        res.append((it, x, y, w))
        x += w + gap
    return res, y + ch


def draw_chips(S, layout, ox, oy, accent, font=5, padx=4):
    ch = chip_h(font)
    for (it, x, y, w) in layout:
        S.panel(ox + x, oy + y, w, ch, "#0d1440", border=accent, notch=1)
        S.text(it, ox + x + padx, oy + y + (3 if font == 5 else 2), TEXT, font=font)


# ── project cards ──────────────────────────────────────────────────────────
BOLT = pad(["....yy.", "...yy..", "..yy...", ".yyyyy.", "...yy..", "..yy...", ".yy...."])
BOLT_P = {"y": "#ffd447"}
BOOK = pad([".bbbb.bbbb.", "bwwwwbwwwwb", "bwkkwbwkkwb", "bwwwwbwwwwb", "bwkkwbwkkwb", "bwwwwbwwwwb", ".bbbbbbbbb."])
BOOK_P = {"b": "#5a6fe0", "w": "#e4e9ff", "k": "#9d5cff"}
ROUTE = pad(["....ppp....", "....ppp....", ".....p.....", "..ppppppp..", "..p..p..p..", "ccc.ccc.ccc", "ccc.ccc.ccc"])
ROUTE_P = {"p": PINK, "c": CYAN}
CAR = pad(["...rrrrrr....", "..rwwrwwrr...", ".rrwwrwwrrr..", "rrrrrrrrrrrrr", "rrrrrrrrrrrrr", "rrkkrrrrrkkrr", ".kkkk...kkkk.", "..kk......kk."])
CAR_P = {"r": "#ff5a6e", "w": "#bfe9ff", "k": "#10163d"}

PROJECTS = [
    dict(file="project-chargewise.svg", title="CHARGEWISE", sub="EV CHARGING ASSISTANT", accent=CYAN,
         sprite=BOLT, pal=BOLT_P,
         feats=["VOICE-FIRST EV TRIP PLANNING", "LIVE GPS + MULTI-STOP CHARGING", "PHYSICS-BASED BATTERY ESTIMATES"],
         tags=["JAVASCRIPT", "FASTAPI", "SCIKIT-LEARN", "LEAFLET", "OSRM", "OPENSTREETMAP", "GROQ API"],
         cta="VIEW REPOSITORY >",
         alt="Chargewise: voice-first EV trip planning assistant with live GPS, multi-stop charging plans and battery estimates"),
    dict(file="project-study-assistant.svg", title="AI STUDY ASSISTANT", sub="NOTES & MIND MAP APP", accent=PURPLE,
         sprite=BOOK, pal=BOOK_P,
         feats=["UPLOAD PDF, DOCX & TXT FILES", "AI-GENERATED STUDY NOTES", "INTERACTIVE MIND MAPS"],
         tags=["REACT", "FASTAPI", "MONGODB", "GEMINI"],
         cta="VIEW REPOSITORY >",
         alt="AI Study Assistant: turns PDF, DOCX and TXT uploads into AI study notes and interactive mind maps"),
    dict(file="project-cognitive-rag.svg", title="COGNITIVE ROUTING & RAG", sub="MULTI-AGENT LLM SYSTEM", accent=PINK,
         sprite=ROUTE, pal=ROUTE_P,
         feats=["MULTI-STAGE LLM PIPELINE", "SEMANTIC SEARCH + PROMPT ROUTING", "CONTEXT-AWARE RAG ON LANGGRAPH"],
         tags=["LANGGRAPH", "FAISS", "SENTENCE TRANSFORMERS", "GROQ"],
         cta="VIEW REPOSITORY >",
         alt="Cognitive Routing and RAG: a multi-agent LLM system with semantic search, prompt routing and context-aware retrieval"),
    dict(file="project-vehicle-detection.svg", title="VEHICLE DETECTION & COUNTING", sub="COMPUTER VISION", accent=WARM,
         sprite=CAR, pal=CAR_P,
         feats=["REAL-TIME DETECTION & TRACKING", "CUSTOM POLYGON COUNT REGIONS", "UNIQUE VEHICLE IDS WITH SORT"],
         tags=["YOLOV5", "OPENCV", "SORT"],
         cta="BROWSE REPOSITORIES >",
         alt="Vehicle Detection and Counting: real-time YOLOv5 detection, tracking and counting in custom regions"),
]


def project_cards(out):
    W, P = 215, 2
    layouts = [chip_layout(pr["tags"], W - 21, padx=3, font=3) for pr in PROJECTS]
    H = 82 + max(h for _, h in layouts) + 29
    for pr, (lay, h) in zip(PROJECTS, layouts):
        S = Svg(W, H, P, title=pr["alt"], desc=pr["alt"], defs=NEON_DEFS)
        S.rect(3, 3, W - 3, H - 3, pr["accent"], opacity=0.28)
        S.panel(0, 0, W - 3, H - 3, "#0a0f2e", border=pr["accent"], notch=2)
        S.rect(2, 2, W - 7, 2, pr["accent"], opacity=0.9)
        sw, sh = sprite_size(pr["sprite"])
        S.sprite(pr["sprite"], pr["pal"], W - 3 - 10 - sw * 2, 35 - sh * 2, scale=2, cls="bob")
        assert text_width(pr["title"]) <= W - 21, pr["title"]
        S.text(pr["title"], 9, 10, "url(#neon)")
        S.text(pr["sub"], 9, 22, pr["accent"])
        S.rect(9, 38, W - 21, 1, pr["accent"], opacity=0.45)
        for i, f in enumerate(pr["feats"]):
            yy = 45 + i * 11
            assert text_width(f) + 15 <= W - 8, (f, text_width(f))
            S.rect(9, yy + 2, 3, 3, pr["accent"])
            S.text(f, 16, yy, TEXT)
        draw_chips(S, lay, 9, H - 29 - h, pr["accent"], font=3, padx=3)
        S.rect(9, H - 22, W - 21, 1, pr["accent"], opacity=0.3)
        S.text(pr["cta"], 9, H - 17, pr["accent"], font=5)
        S.rect(W - 18, H - 17, 3, 7, pr["accent"], extra=' class="blink"')
        S.save(f"{out}/{pr['file']}")


# ── experience cards ───────────────────────────────────────────────────────
def experience(out):
    items = [
        ("exp-maruti.svg", "MACHINE LEARNING INTERN", "MARUTI SUZUKI INDIA LIMITED - GURUGRAM", "JUN 2025 - AUG 2025", CASSETTE, CASSETTE_P, CYAN),
        ("exp-gdg.svg", "CREATIVE HEAD", "GOOGLE DEVELOPER GROUPS (GDG) ON CAMPUS MAIT", "SEP 2024 - MAY 2025", SPARK, SPARK_P, PINK),
    ]
    for fname, role, org, date, spr, pal, accent in items:
        W, H, P = 480, 40, 2
        S = Svg(W, H, P, title=f"{role.title()} at {org.title()}, {date.title()}", desc="Experience card", defs=NEON_DEFS)
        S.rect(3, 3, W - 3, H - 3, accent, opacity=0.25)
        S.panel(0, 0, W - 3, H - 3, BAR_BG, border=accent, notch=2)
        sw, sh = sprite_size(spr)
        S.panel(8, 7, 26, 26, "#111a45", border=DIMMER)
        S.sprite(spr, pal, 8 + (26 - sw) // 2, 7 + (26 - sh) // 2, cls="bob")
        S.text(role, 42, 7, "url(#neon)", scale=2)
        S.text(org, 42, 26, DIM)
        dw = text_width(date) + 10
        S.panel(W - 3 - 8 - dw, 7, dw, 13, "#111a45", border=accent)
        S.text(date, W - 3 - 8 - dw + 5, 10, TEXT)
        S.save(f"{out}/{fname}")


# ── tech stack panels ──────────────────────────────────────────────────────
STACK = [
    ("stack-languages.svg", "LANGUAGES", CYAN, ["PYTHON", "JAVASCRIPT", "TYPESCRIPT", "SQL", "C++"], 232),
    ("stack-web.svg", "FRONTEND & BACKEND", PURPLE, ["REACT", "FASTAPI", "REST APIS", "TAILWIND CSS"], 232),
    ("stack-ai.svg", "AI / ML", PINK, ["MACHINE LEARNING", "LLMS", "RAG", "LANGCHAIN", "LANGGRAPH", "FAISS",
                                        "SENTENCE TRANSFORMERS", "SCIKIT-LEARN", "TENSORFLOW", "NLP", "OPENCV", "YOLOV5"], 480),
    ("stack-databases.svg", "DATABASES", WARM, ["MONGODB", "MYSQL"], 232),
    ("stack-tools.svg", "TOOLS", GREEN, ["GIT", "GITHUB", "JUPYTER", "POWER BI"], 232),
]


def stack(out):
    P = 2
    lays = [chip_layout(items, w - 23) for (_, _, _, items, w) in STACK]
    head = 22
    hts = [head + h + 12 for (_, h) in lays]
    row_h = {"half1": max(hts[0], hts[1]), "ai": hts[2], "half2": max(hts[3], hts[4])}
    hmap = [row_h["half1"], row_h["half1"], row_h["ai"], row_h["half2"], row_h["half2"]]
    for (fname, title, accent, items, w), (lay, _), H in zip(STACK, lays, hmap):
        S = Svg(w, H, P, title=f"{title.title()}: " + ", ".join(i.title() for i in items), desc="Tech stack panel", defs=NEON_DEFS)
        S.rect(3, 3, w - 3, H - 3, accent, opacity=0.25)
        S.panel(0, 0, w - 3, H - 3, BAR_BG, border=accent, notch=2)
        S.rect(10, 9, 4, 4, accent, extra=' class="tw"')
        S.text(title, 19, 7, accent)
        S.rect(10, 18, w - 23, 1, accent, opacity=0.35)
        draw_chips(S, lay, 10, 24, accent)
        S.save(f"{out}/{fname}")


# ── currently exploring: floating pills ────────────────────────────────────
def exploring(out):
    W, H, P = 500, 66, 2
    S = Svg(W, H, P, title="Currently exploring: multi-agent AI systems, advanced RAG architectures, AI-powered automation, full-stack development, production-ready AI applications",
            desc="Floating animated tags", defs=NEON_DEFS)
    S.panel(0, 0, W, H, BAR_BG, border=BAR_BORDER, notch=2)
    row1 = [("MULTI-AGENT AI SYSTEMS", CYAN), ("ADVANCED RAG ARCHITECTURES", PURPLE), ("AI-POWERED AUTOMATION", PINK)]
    row2 = [("FULL-STACK DEVELOPMENT", WARM), ("PRODUCTION-READY AI APPLICATIONS", GREEN)]
    def place(row, y0, delays):
        ws = [text_width(t) + 16 for t, _ in row]
        gap = 10
        total = sum(ws) + gap * (len(row) - 1)
        x = (W - total) // 2
        for i, ((t, c), w) in enumerate(zip(row, ws)):
            S.raw(f'<g class="bob" style="animation-delay:{delays[i]}s">')
            S.rect(x + 2, y0 + 2, w, 15, c, opacity=0.25)
            S.panel(x, y0, w, 15, "#0d1440", border=c, notch=1)
            S.rect(x + 5, y0 + 6, 3, 3, c)
            S.text(t, x + 11, y0 + 4, TEXT)
            S.raw("</g>")
            x += w + gap
    place(row1, 10, [0, -.8, -1.6])
    place(row2, 37, [-1.2, -.4])
    for (x, y, c, d) in [(8, 8, CYAN, 0), (492, 6, PINK, -1), (14, 52, PURPLE, -2), (492, 58, CYAN, -.5), (250, 31, DIMMER, -1.5)]:
        S.rect(x, y, 2, 2, c, extra=f' class="tw" style="animation-delay:{d}s"')
    S.save(f"{out}/exploring.svg")


# ── link buttons ───────────────────────────────────────────────────────────
GH = pad(["c.......c", "cc.....cc", "ccccccccc", "ccccccccc", "ckcccccck", "ccccccccc", ".ccccccc.", "..c.c.c.."])
GLOBE = pad(["..ccccc..", ".c..c..c.", "c...c...c", "ccccccccc", "c...c...c", "c...c...c", ".c..c..c.", "..ccccc.."])
MAIL = pad(["ccccccccccc", "cddcccccddc", "cccddcddccc", "ccccccdcccc", "ccccccccccc", "ccccccccccc"])


def buttons(out):
    specs = [
        ("btn-github.svg", "GITHUB", CYAN, GH, {"c": CYAN, "k": "#0a0f2e"}, "GitHub profile"),
        ("btn-linkedin.svg", "LINKEDIN", BLUE, None, None, "LinkedIn profile"),
        ("btn-portfolio.svg", "PORTFOLIO", PURPLE, GLOBE, {"c": PURPLE}, "Portfolio website"),
        ("btn-email.svg", "EMAIL", PINK, MAIL, {"c": PINK, "d": "#0a0f2e"}, "Send an email"),
    ]
    for fname, label, accent, spr, pal, alt in specs:
        W, H, P = 88, 20, 2
        S = Svg(W, H, P, title=alt, desc=alt)
        S.rect(2, 2, W - 2, H - 2, accent, opacity=0.3)
        S.panel(0, 0, W - 2, H - 2, BAR_BG, border=accent, notch=2)
        if spr:
            sw, sh = sprite_size(spr)
            S.sprite(spr, pal, 8 + (11 - sw) // 2, (H - 2 - sh) // 2)
        else:
            S.panel(8, 4, 11, 11, accent, notch=1)
            S.text("IN", 10, 7, "#0a0f2e", font=3)
        S.text(label, 24, 5, TEXT)
        S.save(f"{out}/{fname}")


# ── footer ─────────────────────────────────────────────────────────────────
def footer(out):
    W, H, P = 480, 30, 2
    msg = "THANKS FOR VISITING MY LITTLE CORNER OF THE INTERNET."
    S = Svg(W, H, P, title="Thanks for visiting my little corner of the internet.", desc="Footer", defs=NEON_DEFS)
    S.panel(0, 0, W, H, BAR_BG, border=BAR_BORDER, notch=2)
    w = text_width(msg)
    x = (W - w) // 2
    S.text(msg, x, 11, "url(#neon)")
    S.sprite(HEART, HEART_P, x - 16, 10, cls="bob")
    S.sprite(HEART, HEART_P, x + w + 7, 10, cls="bob", style="animation-delay:-1.2s")
    for (sx, sy, c, d) in [(14, 8, CYAN, 0), (40, 20, PINK, -1), (440, 9, PURPLE, -.6), (462, 20, CYAN, -1.8), (90, 6, PURPLE, -2.2), (390, 22, PINK, -.3)]:
        S.rect(sx, sy, 2, 2, c, extra=f' class="tw" style="animation-delay:{d}s"')
    S.save(f"{out}/footer.svg")


def build_all(out):
    heads = [
        ("header-about.svg", "ABOUT ME", HEART, HEART_P, PINK),
        ("header-projects.svg", "FEATURED PROJECTS", PAD_, PAD_P, PURPLE),
        ("header-experience.svg", "EXPERIENCE", COIN, COIN_P, WARM),
        ("header-stack.svg", "TECH STACK", CASSETTE, CASSETTE_P, CYAN),
        ("header-stats.svg", "GITHUB STATS", STAR, STAR_P, BLUE),
        ("header-exploring.svg", "CURRENTLY EXPLORING", ROBOT, ROBOT_P, GREEN),
    ]
    for f, t, s, p, a in heads:
        header(f, t, s, p, a, out)
    typing(out); subtitle(out); player_card(out); project_cards(out)
    experience(out); stack(out); exploring(out); buttons(out); footer(out)
