"""Half-pixel raster toolkit: draws shaded, outlined sprites at 2x the room's pixel density."""
import math


class R:
    def __init__(s, w, h):
        s.w, s.h = w, h
        s.g = [["."] * w for _ in range(h)]

    def put(s, x, y, c):
        x, y = int(x), int(y)
        if 0 <= x < s.w and 0 <= y < s.h:
            s.g[y][x] = c

    def get(s, x, y):
        return s.g[y][x] if 0 <= x < s.w and 0 <= y < s.h else "."

    def rect(s, x, y, w, h, c):
        for j in range(h):
            for i in range(w):
                s.put(x + i, y + j, c)

    def ell(s, cx, cy, rx, ry, base, light=None, hi=None, dark=None, keep=False):
        """Filled ellipse, lit from the top-left."""
        for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
            for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
                dx, dy = (x + .5 - cx) / rx, (y + .5 - cy) / ry
                if dx * dx + dy * dy <= 1:
                    lit = (-dx - dy) / 1.414
                    ch = base
                    if hi and lit > .66: ch = hi
                    elif light and lit > .22: ch = light
                    elif dark and lit < -.38: ch = dark
                    if not (keep and s.get(x, y) != "."):
                        s.put(x, y, ch)

    def poly(s, pts, c):
        ys = [p[1] for p in pts]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            xs = []
            for i in range(len(pts)):
                (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
                if y0 == y1:
                    continue
                if min(y0, y1) <= y + .5 < max(y0, y1):
                    xs.append(x0 + (y + .5 - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(int(round(a)), int(round(b))):
                    s.put(x, y, c)

    def line(s, x0, y0, x1, y1, t, c, c2=None):
        """Thick line; optional c2 paints the lower/right edge for a bit of volume."""
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            y = y0 + (y1 - y0) * i / n
            s.rect(int(round(x - t / 2)), int(round(y - t / 2)), t, t, c)
        if c2:
            for i in range(n + 1):
                x = x0 + (x1 - x0) * i / n
                y = y0 + (y1 - y0) * i / n
                for k in range(max(1, t // 4)):
                    s.put(int(round(x + t / 2 - 1 - k)), int(round(y + t / 2 - 1)), c2)
                    s.put(int(round(x - t / 2 + k)), int(round(y + t / 2 - 1)), c2)

    def outline(s, omap, default="O"):
        out = [row[:] for row in s.g]
        for y in range(s.h):
            for x in range(s.w):
                if s.g[y][x] != ".":
                    continue
                for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                    ch = s.get(x + dx, y + dy)
                    if ch not in (".", "O"):
                        out[y][x] = omap.get(ch, default)
                        break
        s.g = out

    def rows(s):
        return ["".join(r) for r in s.g]
