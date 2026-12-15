#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diskte olmayan arka plan/portre görsellerini tarar ve docs/MISSING_ASSETS_BATCH.md dosyasını partilere bölerek yazar.

Partiler (Antigravity görsel kotasına uygun, 10–12 görsel):
  PARTİ 1 : 1. Günün eksik görselleri
  PARTİ 2 : ana yoldaş/karakter portreleri + 2–7. günde en sık tekrar eden ilk 6 arka plan
  PARTİ 3+: kalan 2–7. gün arka planları ve yan karakter portreleri (gün sırasıyla, dengeli parçalar)

Kullanım: python3 scripts/gen_missing_batches.py
"""
import glob
import json
import math
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_asset_prompts as G  # noqa: E402

ROOT = G.ROOT
MAIN_PORTRAITS = ["yoldas_darya", "yoldas_pip", "yoldas_marn", "murit_vesk", "lonca_kethudasi_vael", "mira"]
MAX_BATCH = 12


def scan():
    first_bg, first_pt, uses = {}, {}, Counter()
    for path in sorted(glob.glob(os.path.join(ROOT, "assets", "data", "day*.json"))):
        ch = json.load(open(path, encoding="utf-8"))
        for s in ch["scenes"]:
            first_bg.setdefault(s["background_id"], ch["day"])
            if ch["day"] >= 2:
                uses[s["background_id"]] += 1
            if s.get("character_id"):
                first_pt.setdefault(s["character_id"], ch["day"])
    have_bg = {f[:-5] for f in os.listdir(os.path.join(ROOT, "assets/images/backgrounds")) if f.endswith(".webp")}
    have_pt = {f[:-5] for f in os.listdir(os.path.join(ROOT, "assets/images/portraits")) if f.endswith(".webp")}
    return first_bg, first_pt, uses, have_bg, have_pt


def item(kind, key, day):
    if kind == "bg":
        name, desc = G.BG_DESC[key]
        return {"kind": kind, "key": key, "day": day, "name": name, "ratio": "16:9",
                "path": f"assets/images/backgrounds/{key}.png",
                "prompt": f"{desc} {G.BG_STYLE}. {G.NO_TEXT} Wide cinematic landscape composition, 16:9 aspect ratio."}
    name, desc = G.PT_DESC[key]
    return {"kind": kind, "key": key, "day": day, "name": name, "ratio": "1:1",
            "path": f"assets/images/portraits/{key}.png",
            "prompt": f"{desc} {G.PT_STYLE}. {G.NO_TEXT} Square composition, 1:1 aspect ratio."}


def chunk_balanced(items, max_size):
    if not items:
        return []
    n = math.ceil(len(items) / max_size)
    base, extra = divmod(len(items), n)
    out, i = [], 0
    for k in range(n):
        size = base + (1 if k < extra else 0)
        out.append(items[i:i + size])
        i += size
    return out


def main():
    first_bg, first_pt, uses, have_bg, have_pt = scan()
    miss_bg = [k for k in first_bg if k not in have_bg]
    miss_pt = [k for k in first_pt if k not in have_pt]
    used = set()

    def take(lst):
        out = [x for x in lst if x[1] not in used]
        used.update(x[1] for x in out)
        return out

    # PARTİ 1 — 1. Gün
    p1 = [("bg", k, 1) for k in miss_bg if first_bg[k] == 1] + [("pt", k, 1) for k in miss_pt if first_pt[k] == 1]
    p1 = take(p1)
    # PARTİ 2 — ana portreler + en sık tekrar eden ilk 6 arka plan (2–7. gün)
    cand_bg = sorted([k for k in miss_bg if first_bg[k] >= 2 and k not in used],
                     key=lambda k: (-uses[k], list(first_bg).index(k)))[:6]
    p2 = take([("pt", k, first_pt[k]) for k in MAIN_PORTRAITS if k in miss_pt] + [("bg", k, first_bg[k]) for k in cand_bg])
    # PARTİ 3+ — kalanlar gün sırasıyla (arka planlar, sonra o günün portreleri)
    rest = []
    for day in range(2, 8):
        rest += [("bg", k, day) for k in miss_bg if first_bg[k] == day]
        rest += [("pt", k, day) for k in miss_pt if first_pt[k] == day]
    rest = take(rest)
    batches = [("PARTİ 1", "1. Günün eksik görselleri", p1), ("PARTİ 2", "Ana karakter portreleri + 2–7. günde en sık tekrar eden 6 arka plan", p2)]
    for i, ch in enumerate(chunk_balanced(rest, MAX_BATCH), 3):
        days = sorted({d for _, _, d in ch})
        batches.append((f"PARTİ {i}", f"Kalan {days[0]}–{days[-1]}. gün arka planları ve yan karakter portreleri" if days[0] != days[-1]
                        else f"Kalan {days[0]}. gün arka planları ve yan karakter portreleri", ch))

    total = sum(len(b[2]) for b in batches)
    nbg = sum(1 for b in batches for k, _, _ in b[2] if k == "bg")
    L = ["# Eksik Görseller — Parti Planı\n",
         f"> Üreten: `python3 scripts/gen_missing_batches.py` · Kaynak: `assets/data/day1..7.json` ile `assets/images/` karşılaştırması.\n",
         f"**Toplam eksik: {total} görsel** ({nbg} arka plan 16:9, {total - nbg} portre 1:1) · **{len(batches)} parti** (her parti 10–12 görsel).\n",
         "## Kurallar\n",
         "- Her görseli listelenen **tam dosya yoluna** kaydet; arka planlar 16:9 (ör. 1920×1080), portreler 1:1 (ör. 1024×1024), PNG.",
         "- Her promptta zaten **sabit stil bloğu** ve **yazı/metin/çerçeve yok** kuralı ekli; promptu değiştirmeden yapıştır.",
         "- Karakter görünümü tutarlılığı için `docs/ASSET_PROMPTS.md` içindeki **Karakter Tutarlılık Kartı**'na bak (Darya, Pip, Marn, Sevra, Vesk, Vael, Mira).",
         "- Parti tamamlanınca satırdaki kutuyu işaretle ve `flutter test` çalıştır; eksik görselde oyun çökmez (görsel katmanı `errorBuilder` ile boş bırakılır).\n"]
    L.append("## Özet\n")
    L.append("| Parti | Görsel | Kapsam |")
    L.append("| :-- | :-: | :-- |")
    for name, desc, items in batches:
        L.append(f"| {name} | {len(items)} | {desc} |")
    L.append("")
    for name, desc, items in batches:
        nb = sum(1 for k, _, _ in items if k == "bg")
        L.append(f"---\n\n## {name} — {desc} ({len(items)} görsel: {nb} arka plan + {len(items) - nb} portre)\n")
        for i, (kind, key, day) in enumerate(items, 1):
            it = item(kind, key, day)
            L.append(f"- [ ] **{i}. {it['name']}** (Gün {day}) — `{it['path']}` · {it['ratio']}")
            L.append("```")
            L.append(it["prompt"])
            L.append("```")
        L.append("")
    out = os.path.join(ROOT, "docs", "MISSING_ASSETS_BATCH.md")
    open(out, "w", encoding="utf-8").write("\n".join(L))
    print(f"MISSING_ASSETS_BATCH.md: {total} görsel ({nbg} arka plan + {total - nbg} portre), {len(batches)} parti, boyutlar:",
          [len(b[2]) for b in batches])
    # tutarlılık
    assert total == len(miss_bg) + len(miss_pt), (total, len(miss_bg), len(miss_pt))


main()
