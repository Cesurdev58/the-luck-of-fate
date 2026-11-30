#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""4. Gün (Fısıltı Korusu) üretici: assets/data/day4.json dosyasını yazar.

Kullanım:  python3 scripts/gen_day4.py
Ardından:  python3 scripts/validate_chapter.py assets/data/day4.json --allow-missing d5_s01_kul_yamaci
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from day4_part1 import scenes as p1  # noqa: E402
from day4_part2 import scenes as p2  # noqa: E402
from day4_part3 import scenes as p3  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "assets", "data", "day4.json")

chapter = {
    "day": 4,
    "day_title": "Fısıltı Korusu: Hafıza ve Gölgeler",
    "entry_scene_id": "d4_s01_fisilti_korusu",
    "scenes": p1 + p2 + p3,
}

if __name__ == "__main__":
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(chapter, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{OUT}: {len(chapter['scenes'])} sahne")
