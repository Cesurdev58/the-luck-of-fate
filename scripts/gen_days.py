#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""5–7. Gün üreticisi: assets/data/day{5,6,7}.json dosyalarını yazar.

Kullanım:  python3 scripts/gen_days.py [5 6 7]
"""
import importlib, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
META = {
    5: ("Kül Manastırı: Kefaret ve Hakikat", "d5_s01_kul_yamaci"),
    6: ("Kırık Köprü: Savaş ve Bedel", "d6_s01_kirik_kopru_sabahi"),
    7: ("Siyah Kule: Kaderin Son Atışı", "d7_s01_siyah_kule_ic"),
}
for day in [int(a) for a in sys.argv[1:]] or [5, 6, 7]:
    try:
        mod = importlib.import_module(f"day{day}_content")
    except ModuleNotFoundError:
        continue
    out = os.path.join(ROOT, "assets", "data", f"day{day}.json")
    chapter = {"day": day, "day_title": META[day][0], "entry_scene_id": META[day][1], "scenes": mod.scenes}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(chapter, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"day{day}.json: {len(mod.scenes)} sahne")
