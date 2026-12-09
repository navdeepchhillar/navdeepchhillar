"""Self-hosted GitHub stats cards (no third-party image services at view time).

Writes four pixel-art SVGs into ../assets:
    stats-card.svg      contributions, commits, PRs, issues, stars, repos
    stats-streak.svg    total / current streak / longest streak
    stats-langs.svg     most-used languages
    stats-activity.svg  52-week contribution heatmap

Data source, in order:
    1. GitHub GraphQL API  (needs GITHUB_TOKEN / GH_TOKEN - the Actions workflow provides it)
    2. scripts/stats_seed.json  (snapshot, so the cards can never be blank or broken)

Usage:  python3 stats.py            # live if a token is set, otherwise snapshot
        python3 stats.py --offline  # snapshot only
Env:    GH_USER (default: navdeepchhillar), GITHUB_TOKEN or GH_TOKEN
"""
import datetime as dt
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib import *  # noqa: E402,F403

OUT = os.path.join(HERE, "..", "assets")
SEED = os.path.join(HERE, "stats_seed.json")
USER = os.environ.get("GH_USER", "navdeepchhillar")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")

BAR_BG, BAR_BORDER = "#0a0f2e", "#1f2a70"
LANG_COLORS = [PINK, CYAN, PURPLE, WARM, GREEN, BLUE, HOT, "#c05cff"]
HEAT = ["#121a47", "#2a3a8f", "#6a4be0", PINK, WARM]
NEON = (
    f'<linearGradient id="neon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/>'
    f'<stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
)

# ── data ────────────────────────────────────────────────────────────────────
QUERY = """
query($login:String!){ user(login:$login){
  followers{totalCount}
  pullRequests{totalCount}
  issues{totalCount}
  repositories(ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,first:100){
    totalCount
    nodes{ stargazerCount languages(first:8,orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name } } } }
  }
  contributionsCollection{
    totalCommitContributions
    contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } }
  }
}}"""


def fetch_live():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        res = json.load(r)
    u = res["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    days = [[d["date"], d["contributionCount"]] for w in cal["weeks"] for d in w["contributionDays"]]
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return {
        "user": USER,
        "updated": dt.date.today().isoformat(),
        "repos": u["repositories"]["totalCount"],
        "followers": u["followers"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
        "commits": u["contributionsCollection"]["totalCommitContributions"],
        "prs": u["pullRequests"]["totalCount"],
        "issues": u["issues"]["totalCount"],
        "contribs": cal["totalContributions"],
        "days": days,
        "langs": sorted(langs.items(), key=lambda kv: -kv[1]),
    }


def load():
    seed = json.load(open(SEED))
    if "--offline" in sys.argv or not TOKEN:
        print("stats: using snapshot", "(offline)" if "--offline" in sys.argv else "(no token)")
        return seed
    try:
        live = fetch_live()
        seed.update({k: v for k, v in live.items() if v not in (None, [], "")})
        print("stats: live data for", USER)
    except Exception as e:  # never leave a broken image behind
        print("stats: live fetch failed (", e, ") - using snapshot")
    return seed


def streaks(days):
    counts = [c for _, c in sorted(days)]
    dates = [d for d, _ in sorted(days)]
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    cur, i = 0, len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today may not have any activity yet
        i -= 1
    while i >= 0 and counts[i] > 0:
        cur += 1
        i -= 1
    return cur, longest, dates


# ── drawing helpers ─────────────────────────────────────────────────────────
def fmt(v):
    return "-" if v is None else (f"{v/1000:.1f}K" if v >= 10000 else str(v))


def shell(W, H, title, desc, heading, right=None):
    S = Svg(W, H, 4, title=title, desc=desc, defs=NEON)
    S.panel(0, 0, W, H, BAR_BG, border=BAR_BORDER, notch=2)
    S.rect(3, 4, 2, 7, PINK)
    S.text(heading, 8, 4, "url(#neon)")
    if right:
        S.text(right, W - 6 - text_width(right, 3), 6, DIM, font=3)
    S.rect(8, 13, W - 16, 1, BAR_BORDER)
    return S


def stats_card(d):
    cells = [
        ("CONTRIBS (1Y)", d["contribs"], CYAN), ("COMMITS (1Y)", d["commits"], PINK),
        ("PULL REQUESTS", d["prs"], PURPLE), ("ISSUES", d["issues"], WARM),
        ("STARS EARNED", d["stars"], "#ffd447"), ("PUBLIC REPOS", d["repos"], GREEN),
    ]
    S = shell(128, 62, "GitHub stats", "Contributions, commits, pull requests, issues, stars and repositories",
              "GITHUB STATS", d["updated"])
    for i, (lab, val, col) in enumerate(cells):
        x, y = 8 + (i % 2) * 60, 17 + (i // 2) * 14
        S.rect(x, y, 2, 12, col)
        S.text(lab, x + 4, y, DIM, font=3)
        S.text(fmt(val), x + 4, y + 6, TEXT)
    return S


def streak_card(d):
    cur, longest, dates = streaks(d["days"])
    total = d["contribs"]
    S = shell(128, 62, "GitHub contribution streak", "Total contributions, current streak and longest streak",
              "STREAK", "LAST 12 MONTHS")
    cols = [("TOTAL", total, CYAN), ("CURRENT", cur, PINK), ("LONGEST", longest, WARM)]
    for i, (lab, val, col) in enumerate(cols):
        cx = 22 + i * 42
        s = str(val)
        w = text_width(s, 5, 2)
        S.text(s, cx - w // 2, 22, col, scale=2)
        S.text(lab, cx - text_width(lab, 3) // 2, 40, DIM, font=3)
        S.text("DAYS" if i else "CONTRIBS", cx - text_width("DAYS" if i else "CONTRIBS", 3) // 2, 47, DIMMER, font=3)
        if i < 2:
            S.rect(cx + 21, 20, 1, 30, BAR_BORDER)
    # little flame above the current streak
    flame = ["..y..", ".yoy.", "yoooy", "yowoy", ".yoy."]
    S.sprite(flame, {"y": WARM, "o": HOT, "w": "#fff3b0"}, 22 + 42 - 3, 16, cls="bob")
    return S


def langs_card(d):
    langs = [(n, v) for n, v in d["langs"] if v > 0][:6]
    tot = sum(v for _, v in langs) or 1
    S = shell(128, 62, "Most used languages", "Share of code by language across public repositories",
              "TOP LANGUAGES")
    x, bw = 8, 112
    ends = []
    acc = 0
    for i, (n, v) in enumerate(langs):
        acc += v
        ends.append(round(bw * acc / tot))
    prev = 0
    for i, e in enumerate(ends):
        S.rect(x + prev, 17, max(1, e - prev), 5, LANG_COLORS[i % len(LANG_COLORS)])
        prev = e
    for i, (n, v) in enumerate(langs):
        cx, cy = 8 + (i // 3) * 60, 27 + (i % 3) * 10
        S.rect(cx, cy, 3, 3, LANG_COLORS[i % len(LANG_COLORS)])
        name = n.upper().replace("JUPYTER NOTEBOOK", "JUPYTER")[:10]
        S.text(name, cx + 5, cy - 1, TEXT, font=3)
        pct = f"{100 * v / tot:.0f}%"
        S.text(pct, cx + 56 - text_width(pct, 3), cy - 1, DIM, font=3)
    return S


def activity_card(d):
    days = sorted(d["days"])[-371:]
    first = dt.date.fromisoformat(days[0][0])
    pad_ = (first.weekday() + 1) % 7  # Sunday-first columns
    nz = sorted(c for _, c in days if c > 0)
    cuts = [nz[len(nz) * k // 4] for k in (1, 2, 3)] if nz else [1, 2, 3]

    def level(c):
        return 0 if c <= 0 else 1 + sum(c > t for t in cuts)

    W, H = 240, 62
    S = shell(W, H, "GitHub contribution graph", "Heatmap of contributions over the last year",
              "CONTRIBUTION GRAPH", f"{d['contribs']} IN THE LAST YEAR")
    ox, oy = 14, 24
    for j, lab in ((1, "M"), (3, "W"), (5, "F")):
        S.text(lab, 6, oy + j * 4 - 1, DIMMER, font=3)
    months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    last_month = None
    for idx, (ds, c) in enumerate(days):
        col, row = (idx + pad_) // 7, (idx + pad_) % 7
        x, y = ox + col * 4, oy + row * 4
        if x > W - 8:
            break
        S.rect(x, y, 3, 3, HEAT[level(c)])
        if idx == len(days) - 1:
            S.rect(x, y, 3, 3, "#ffffff", opacity=0.9, extra=' class="blink"')
        m = ds[5:7]
        if row == 0 and m != last_month and x < W - 24:
            S.text(months[int(m) - 1], x, 17, DIM, font=3)
            last_month = m
    ly = oy + 7 * 4 + 3
    lx = W - 8 - 60
    S.text("LESS", lx, ly - 1, DIMMER, font=3)
    for i, c in enumerate(HEAT):
        S.rect(lx + 19 + i * 4, ly, 3, 3, c)
    S.text("MORE", lx + 19 + 5 * 4 + 2, ly - 1, DIMMER, font=3)
    return S


def main():
    d = load()
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("stats-card.svg", stats_card), ("stats-streak.svg", streak_card),
                     ("stats-langs.svg", langs_card), ("stats-activity.svg", activity_card)):
        fn(d).save(os.path.join(OUT, name))
    print("stats cards written to", os.path.abspath(OUT))


if __name__ == "__main__":
    main()
