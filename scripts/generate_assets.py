"""Regenerates every SVG in ../assets.  Usage: python3 generate_assets.py [cover.png]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hero import hero
from assets2 import build_all

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
COVER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "reference", "aujla-szn-1-cover.png")
os.makedirs(OUT, exist_ok=True)
hero(COVER).save(os.path.join(OUT, "hero.svg"))
build_all(OUT)
print("assets written to", os.path.abspath(OUT))
print("tip: python3 scripts/stats.py refreshes the stats-*.svg cards")
