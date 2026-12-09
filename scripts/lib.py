"""Tiny pixel-art toolkit used to generate every SVG in assets/.

Everything is drawn on an integer grid ("pixels") that is scaled by `p`
when written out, so all artwork stays razor sharp at any size.
"""

# ── Palette ────────────────────────────────────────────────────────────────
BG0 = "#050816"
BG1 = "#0a0f2e"
BG2 = "#111a45"
PANEL = "#0d1336"
PANEL2 = "#141d52"
LINE = "#2a3a8f"
BLUE = "#4d7cff"
CYAN = "#2de2ff"
PURPLE = "#9d5cff"
PINK = "#ff4fd8"
HOT = "#ff3d8b"
WARM = "#ffb347"
GREEN = "#46f0a0"
TEXT = "#e4e9ff"
DIM = "#7f8bc4"
DIMMER = "#3c4885"

# ── Bitmap fonts (uppercase only) ──────────────────────────────────────────
_F5 = {
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#",
    "B": "####./#...#/#...#/####./#...#/#...#/####.",
    "C": ".####/#..../#..../#..../#..../#..../.####",
    "D": "####./#...#/#...#/#...#/#...#/#...#/####.",
    "E": "#####/#..../#..../####./#..../#..../#####",
    "F": "#####/#..../#..../####./#..../#..../#....",
    "G": ".####/#..../#..../#.###/#...#/#...#/.####",
    "H": "#...#/#...#/#...#/#####/#...#/#...#/#...#",
    "I": "#####/..#../..#../..#../..#../..#../#####",
    "J": "..###/...#./...#./...#./...#./#..#./.##..",
    "K": "#...#/#..#./#.#../##.../#.#../#..#./#...#",
    "L": "#..../#..../#..../#..../#..../#..../#####",
    "M": "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#",
    "N": "#...#/##..#/#.#.#/#..##/#...#/#...#/#...#",
    "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.",
    "P": "####./#...#/#...#/####./#..../#..../#....",
    "Q": ".###./#...#/#...#/#...#/#.#.#/#..#./.##.#",
    "R": "####./#...#/#...#/####./#.#../#..#./#...#",
    "S": ".####/#..../#..../.###./....#/....#/####.",
    "T": "#####/..#../..#../..#../..#../..#../..#..",
    "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.",
    "V": "#...#/#...#/#...#/#...#/#...#/.#.#./..#..",
    "W": "#...#/#...#/#...#/#.#.#/#.#.#/##.##/#...#",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#",
    "Y": "#...#/#...#/.#.#./..#../..#../..#../..#..",
    "Z": "#####/....#/...#./..#../.#.../#..../#####",
    "0": ".###./#...#/#..##/#.#.#/##..#/#...#/.###.",
    "1": "..#../.##../..#../..#../..#../..#../.###.",
    "2": ".###./#...#/....#/...#./..#../.#.../#####",
    "3": "####./....#/....#/.###./....#/....#/####.",
    "4": "#...#/#...#/#...#/#####/....#/....#/....#",
    "5": "#####/#..../####./....#/....#/#...#/.###.",
    "6": ".###./#..../#..../####./#...#/#...#/.###.",
    "7": "#####/....#/...#./..#../.#.../.#.../.#...",
    "8": ".###./#...#/#...#/.###./#...#/#...#/.###.",
    "9": ".###./#...#/#...#/.####/....#/....#/.###.",
    " ": "...../...../...../...../...../...../.....",
    ".": "...../...../...../...../...../.##../.##..",
    ",": "...../...../...../...../.##../..#../.#...",
    "-": "...../...../...../.###./...../...../.....",
    "+": "...../..#../..#../#####/..#../..#../.....",
    "/": "....#/....#/...#./..#../.#.../#..../#....",
    "<": "...#./..#../.#.../#..../.#.../..#../...#.",
    ">": ".#.../..#../...#./....#/...#./..#../.#...",
    ":": "...../..#../...../...../..#../...../.....",
    "&": ".##../#..#./.##../.#.../#.#.#/#..#./.##.#",
    "(": "...#./..#../.#.../.#.../.#.../..#../...#.",
    ")": ".#.../..#../...#./...#./...#./..#../.#...",
    "!": "..#../..#../..#../..#../..#../...../..#..",
    "_": "...../...../...../...../...../...../#####",
    "|": "..#../..#../..#../..#../..#../..#../..#..",
    "'": "..#../..#../.#.../...../...../...../.....",
    "=": "...../...../#####/...../#####/...../.....",
    "?": ".###./#...#/....#/...#./..#../...../..#..",
    "#": ".#.#./.#.#./#####/.#.#./#####/.#.#./.#.#.",
    "*": "...../#.#.#/.###./#####/.###./#.#.#/.....",
    "%": "##..#/##..#/...#./..#../.#.../#..##/#..##",
}
_F3 = {
    "A": ".#./#.#/###/#.#/#.#", "B": "##./#.#/##./#.#/##.", "C": ".##/#../#../#../.##",
    "D": "##./#.#/#.#/#.#/##.", "E": "###/#../##./#../###", "F": "###/#../##./#../#..",
    "G": ".##/#../#.#/#.#/.##", "H": "#.#/#.#/###/#.#/#.#", "I": "###/.#./.#./.#./###",
    "J": "..#/..#/..#/#.#/.#.", "K": "#.#/#.#/##./#.#/#.#", "L": "#../#../#../#../###",
    "M": "#.#/###/###/#.#/#.#", "N": "##./#.#/#.#/#.#/#.#", "O": ".#./#.#/#.#/#.#/.#.",
    "P": "##./#.#/##./#../#..", "Q": ".#./#.#/#.#/###/.##", "R": "##./#.#/##./#.#/#.#",
    "S": ".##/#../.#./..#/##.", "T": "###/.#./.#./.#./.#.", "U": "#.#/#.#/#.#/#.#/###",
    "V": "#.#/#.#/#.#/#.#/.#.", "W": "#.#/#.#/###/###/#.#", "X": "#.#/#.#/.#./#.#/#.#",
    "Y": "#.#/#.#/.#./.#./.#.", "Z": "###/..#/.#./#../###",
    "0": "###/#.#/#.#/#.#/###", "1": ".#./##./.#./.#./###", "2": "##./..#/.#./#../###",
    "3": "##./..#/.#./..#/##.", "4": "#.#/#.#/###/..#/..#", "5": "###/#../##./..#/##.",
    "6": ".##/#../###/#.#/###", "7": "###/..#/.#./.#./.#.", "8": "###/#.#/###/#.#/###",
    "9": "###/#.#/###/..#/##.",
    "%": "#.#/..#/.#./#../#.#", "(": "..#/.#./.#./.#./..#", ")": "#../.#./.#./.#./#..",
    " ": ".../.../.../.../...", ".": ".../.../.../.../.#.", ",": ".../.../.../.#./#..",
    ">": "#../.#./..#/.#./#..", "<": "..#/.#./#../.#./..#", ":": ".../.#./.../.#./...",
    "-": ".../.../###/.../...", "_": ".../.../.../.../###", "/": "..#/..#/.#./#../#..",
    "=": ".../###/.../###/...", "$": ".##/##./.#./.##/##.", "+": ".../.#./###/.#./...",
}


def _parse(src):
    return {k: [[c == "#" for c in row] for row in v.split("/")] for k, v in src.items()}


FONT = {5: _parse(_F5), 3: _parse(_F3)}
FONT_H = {5: 7, 3: 5}
FONT_W = {5: 5, 3: 3}


def text_width(txt, font=5, scale=1, gap=1):
    return (len(txt) * (FONT_W[font] + gap) - gap) * scale


def g(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return s


class Svg:
    def __init__(self, w, h, p=4, title="", desc="", css="", defs=""):
        self.w, self.h, self.p = w, h, p
        self.title, self.desc = title, desc
        self.css, self.defs = css, defs
        self.parts = []

    # raw output --------------------------------------------------------
    def raw(self, s):
        self.parts.append(s)

    def open_g(self, attrs=""):
        self.parts.append(f"<g {attrs}>")

    def close_g(self):
        self.parts.append("</g>")

    # primitives (grid units) ------------------------------------------
    def rect(self, x, y, w, h, fill, opacity=None, extra=""):
        p = self.p
        o = f' opacity="{opacity}"' if opacity is not None else ""
        self.parts.append(
            f'<rect x="{g(x*p)}" y="{g(y*p)}" width="{g(w*p)}" height="{g(h*p)}" fill="{fill}"{o}{extra}/>'
        )

    def path_rects(self, rects, fill, opacity=None, extra=""):
        if not rects:
            return
        p = self.p
        d = "".join(
            f"M{g(x*p)} {g(y*p)}h{g(w*p)}v{g(h*p)}h-{g(w*p)}z" for (x, y, w, h) in rects
        )
        o = f' opacity="{opacity}"' if opacity is not None else ""
        fa = f' fill="{fill}"' if fill else ""
        self.parts.append(f'<path{fa}{o}{extra} d="{d}"/>')

    def panel(self, x, y, w, h, fill, border=None, notch=1, opacity=None):
        """Rectangle with pixel-notched corners and an optional 1px border."""
        n = notch
        if border:
            self.path_rects(
                [(x + n, y, w - 2 * n, h), (x, y + n, w, h - 2 * n)], border, opacity
            )
            x, y, w, h = x + 1, y + 1, w - 2, h - 2
            n = max(0, n - 1)
        self.path_rects([(x + n, y, w - 2 * n, h), (x, y + n, w, h - 2 * n)] if n else [(x, y, w, h)], fill, opacity)

    def sprite(self, rows, pal, x, y, scale=1, cls=None, style=None, opacity=None):
        by = {}
        for j, row in enumerate(rows):
            i = 0
            while i < len(row):
                ch = row[i]
                if ch in pal:
                    k = i
                    while k < len(row) and row[k] == ch:
                        k += 1
                    by.setdefault(ch, []).append((x + i * scale, y + j * scale, (k - i) * scale, scale))
                    i = k
                else:
                    i += 1
        attrs = ""
        if cls:
            attrs += f' class="{cls}"'
        if style:
            attrs += f' style="{style}"'
        self.parts.append(f"<g{attrs}>")
        for ch, rects in by.items():
            self.path_rects(rects, pal[ch], opacity)
        self.parts.append("</g>")

    def text(self, txt, x, y, fill, font=5, scale=1, gap=1, fills=None, extra=""):
        """Pixel text. `fills` can be a list of per-character colours."""
        glyphs = FONT[font]
        cx = x
        by = {}
        for idx, ch in enumerate(txt):
            glyph = glyphs.get(ch.upper(), glyphs[" "])
            col = fills[idx % len(fills)] if fills else fill
            for j, row in enumerate(glyph):
                i = 0
                while i < len(row):
                    if row[i]:
                        k = i
                        while k < len(row) and row[k]:
                            k += 1
                        by.setdefault(col, []).append((cx + i * scale, y + j * scale, (k - i) * scale, scale))
                        i = k
                    else:
                        i += 1
            cx += (FONT_W[font] + gap) * scale
        for col, rects in by.items():
            self.path_rects(rects, col, extra=extra)
        return cx - x - gap * scale

    # output ------------------------------------------------------------
    def render(self):
        from xml.sax.saxutils import escape, quoteattr
        W, H = self.w * self.p, self.h * self.p
        title_attr = escape(self.title, {'"': "&quot;"})
        title_txt, desc_txt = escape(self.title), escape(self.desc)
        css = COMMON_CSS + self.css
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{title_attr}">\n'
            f"<title>{title_txt}</title>\n<desc>{desc_txt}</desc>\n"
            f"<defs>{GLOW_DEFS}{self.defs}<style>{css}</style></defs>\n"
            + "\n".join(self.parts)
            + "\n</svg>\n"
        )

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.render())


GLOW_DEFS = (
    '<filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter>'
    '<filter id="glow2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>'
    '<filter id="glow1" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter>'
)

COMMON_CSS = (
    ".bob{animation:bob 2.4s steps(1,end) infinite}"
    "@keyframes bob{0%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
    ".tw{animation:tw 3.2s steps(1,end) infinite}"
    "@keyframes tw{0%{opacity:1}50%{opacity:.2}}"
    ".blink{animation:bl 1s steps(1,end) infinite}"
    "@keyframes bl{50%{opacity:0}}"
    ".pulse{animation:pu 3s ease-in-out infinite}"
    "@keyframes pu{0%,100%{opacity:.55}50%{opacity:1}}"
    "@keyframes rgb{0%{fill:#ff3d8b}17%{fill:#ffb347}33%{fill:#46f0a0}50%{fill:#2de2ff}67%{fill:#4d7cff}83%{fill:#9d5cff}100%{fill:#ff3d8b}}"
    ".k{animation:rgb 6s linear infinite}"
    "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
)


def circle_spans(cx, cy, r):
    """Pixel-circle rows as (y, x0, width)."""
    out = []
    for dy in range(-r, r + 1):
        dx = int((r * r - dy * dy) ** 0.5 + 0.5)
        out.append((cy + dy, cx - dx, 2 * dx + 1))
    return out
