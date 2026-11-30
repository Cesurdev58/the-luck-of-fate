#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assets/data/dayN.json içindeki yeni karakter, mekân ve bayrakları docs/STORY_BIBLE.md'ye işler (idempotent).

Kullanım: python3 scripts/bible_sync.py 5 [6 7]
Karakter adı `CHAR_NAMES` içinde yoksa kimlikten türetilir; mekân adı ilk kullanıldığı sahnenin başlığıdır.
"""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BIBLE = os.path.join(ROOT, "docs", "STORY_BIBLE.md")
CHAR_NAMES = {
    "gezgin_kacakci_dagar": ("Dağar", "Gezgin kaçakçı"), "murit_rahip_tamsin": ("Rahip Tamsin", "Kül Müridi, isyana yatkın"),
    "sifaci_yelda": ("Şifacı Yelda", "Manastır revir şifacısı"), "basrahip_sesi": ("Başrahip", "Taş'ın kör bekçisi"),
    "mira": ("Mira", "Gerçek 36. Yolcu"), "taş_muhafizi": ("Taş Muhafızı", "Başrahip'in Taş'a bağlı bedeni"),
    "tas_muhafizi": ("Taş Muhafızı", "Başrahip'in Taş'a bağlı bedeni"), "halk_sozcusu_ilke": ("İlke", "Halk direnişi sözcüsü"),
    "kervanci_lonca_komutani": ("Lonca Komutanı", "Vael'in paralı askerlerinin başı"),
    "vael_kule_onunde": ("Lonca Reisi Vael", "Kule önünde Lonca ordusuyla"),
    "hukum_tasi": ("Otuz Altı Yüzlü Hüküm", "Dönen obsidyen küre"),
}
AUDIO_OK = set(re.findall(r"`(amb_[a-z_]+)`", open(BIBLE, encoding="utf-8").read()))


def short(t, n=72):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def insert_before(t, marker, rows):
    if not rows:
        return t
    i = t.index(marker)
    return t[:i].rstrip("\n") + "\n" + "\n".join(rows) + "\n\n" + t[i:]


for day in [int(a) for a in sys.argv[1:]]:
    ch = json.load(open(os.path.join(ROOT, "assets", "data", f"day{day}.json"), encoding="utf-8"))
    text = open(BIBLE, encoding="utf-8").read()
    chars, bgs, flags = {}, {}, {}
    for s in ch["scenes"]:
        sn = "S" + re.match(r"d\d_s(\d+)", s["id"]).group(1)
        if s.get("character_id"):
            chars.setdefault(s["character_id"], sn)
        bgs.setdefault(s["background_id"], (s["title"], s.get("audio_id") or "amb_orman_yol"))
        for c in s["choices"]:
            for f in c.get("set_flags", []):
                flags.setdefault(f, (sn, f"{s['title']}: {short(c['text'])}"))
            for o in (c.get("dice_outcomes") or {}).values():
                for f in o.get("set_flags", []):
                    flags.setdefault(f, (sn, f"{s['title']}: {short(o['outcome_text'])}"))
    rc = []
    for k, sn in chars.items():
        if f"`{k}`" in text:
            continue
        name, role = CHAR_NAMES.get(k, (k.replace("_", " ").title(), "Yan karakter"))
        rc.append(f"| `{k}` | {name} | {role} | {day} ({sn}) | {day}. Gün sahnesinde görünür. |")
    rb = [f"| `{k}` | {t} | {day}. Gün mekânı | `{a}` | {day} |" for k, (t, a) in bgs.items() if f"`{k}`" not in text]
    rf = [f"| `{f}` | {day} / {n} | {d.replace('|', '/')} | Day {day}–7 |" for f, (n, d) in sorted(flags.items())
          if f"| `{f}` |" not in text]
    text = insert_before(text, "### 2.2.", rc)
    text = insert_before(text, "### 3.2.", rb)
    text = insert_before(text, "---\n\n### 4.3.", rf)
    open(BIBLE, "w", encoding="utf-8").write(text)
    print(f"day{day}: karakter +{len(rc)}, mekan +{len(rb)}, bayrak +{len(rf)}")
