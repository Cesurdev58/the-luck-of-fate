#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""assets/data/day1..7.json içindeki tüm hikâyeyi tek bir düz metin dosyasına döker.

Kullanım: python3 scripts/export_story.py [çıktı.txt] [başlangıç_sahne_kimliği]
  Başlangıç sahnesi verilirse o günün sahneleri kimlik sırasıyla o sahneden başlar, sonraki günler tam gelir.
"""
import json, os, sys, textwrap

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "docs", "TUM_HIKAYE.txt")
FROM = sys.argv[2] if len(sys.argv) > 2 else None
BANDS = {"1-6": "Felaket (1-6)", "7-15": "Başarısızlık (7-15)", "16-25": "Nötr (16-25)", "26-33": "Başarı (26-33)", "34-36": "Kritik Başarı (34-36)"}
STAT = {"health": "Can", "hunger": "Tokluk", "thirst": "Susuzluk", "gold": "Altın", "fate_tokens": "Kader Jetonu"}
ENDING = {"death": "ÖLÜM", "endless_loop": "SONSUZ DÖNGÜ", "peaceful_return": "HUZURLU DÖNÜŞ", "true_story_begins": "ASIL HİKÂYE BAŞLIYOR"}
W = 100


def wrap(text, indent=""):
    return textwrap.fill(text, W, initial_indent=indent, subsequent_indent=indent + "  " if indent.strip() else indent)


def stats(st):
    return ", ".join(f"{'+' if v > 0 else ''}{v} {STAT[k]}" for k, v in st.items() if v)


def conds(c):
    out = []
    if c.get("required_flags"): out.append("gerekli: " + ", ".join(c["required_flags"]))
    if c.get("forbidden_flags"): out.append("yasak: " + ", ".join(c["forbidden_flags"]))
    if c.get("required_items"): out.append("eşya: " + ", ".join(c["required_items"]))
    if c.get("consume_items"): out.append("harcar: " + ", ".join(c["consume_items"]))
    if c.get("required_skills"): out.append("yetenek: " + ", ".join(c["required_skills"]))
    if c.get("required_unlocks"): out.append("kilit: " + ", ".join(c["required_unlocks"]))
    if c.get("required_gold"): out.append(f"{c['required_gold']} Altın gerekir")
    return out


def effects(c):
    out = []
    if stats(c.get("stat_changes", {})): out.append(stats(c["stat_changes"]))
    if c.get("grant_items"): out.append("eşya: " + ", ".join(c["grant_items"]))
    if c.get("set_flags"): out.append("bayrak+: " + ", ".join(c["set_flags"]))
    if c.get("remove_flags"): out.append("bayrak-: " + ", ".join(c["remove_flags"]))
    return out


def line(l):
    return f"{l['speaker']}: {l['text']}" if l.get("speaker") else l["text"]


L = []
days = [json.load(open(os.path.join(ROOT, "assets", "data", f"day{d}.json"), encoding="utf-8")) for d in range(1, 8)]
if FROM:
    start_day = int(FROM[1])
    out_days = []
    for d in days:
        if d["day"] < start_day:
            continue
        if d["day"] == start_day:
            scenes = sorted(d["scenes"], key=lambda sc: sc["id"])
            ids = [sc["id"] for sc in scenes]
            if FROM not in ids:
                raise SystemExit(f"Sahne yok: {FROM}")
            d = dict(d, scenes=scenes[ids.index(FROM):])
        out_days.append(d)
    days = out_days
nscenes = sum(len(d["scenes"]) for d in days)
title = "TÜM HİKÂYE" if not FROM else f"HİKÂYE — {FROM} SAHNESİNDEN İTİBAREN"
L += ["=" * W, f"THE LUCK OF FATE — {title}", "=" * W,
      f"{len(days)} gün bölümü, {nscenes} sahne. assets/data/day*.json dosyalarından otomatik dökülmüştür."
      + (f" 4. Günün ikinci yarısı ({FROM}, iki rotanın birleştiği yer) ile başlar; 5, 6 ve 7. Gün tamdır." if FROM else ""),
      "", "Okuma notu:",
      "  [Sahne kimliği] Başlık   (günlük tüketim yoksa 'sakin sahne' yazar)",
      "  » seçenek metni  → hedef sahne",
      "  d36 zarı: 5 bant sonucu ayrı ayrı yazılır. Koşullar ve etkiler köşeli parantez içindedir.",
      "  'Sohbette kalır' seçeneklerde cevap oynar ve oyuncu aynı sahnede kalır.", ""]
for ch in days:
    L += ["", "=" * W, f"{ch['day']}. GÜN — {ch['day_title'].upper()}", "=" * W, ""]
    for s in ch["scenes"]:
        tag = "  (sakin sahne)" if s.get("skip_scene_drain") else ""
        if s.get("is_ending"):
            tag = f"  *** FİNAL: {ENDING[s['ending_type']]} ***"
        L += ["-" * W, f"[{s['id']}] {s['title']}{tag}", "-" * W]
        for d in s["dialogue"]:
            L += [wrap(line(d)), ""]
        for c in s["choices"]:
            meta = conds(c)
            head = f"» {c['text']}"
            if c.get("requires_dice"):
                head += f"   [d36 · {c.get('dice_tag') or 'etiketsiz'}]"
            elif c.get("stay_in_scene"):
                head += "   [sohbette kalır]"
            else:
                head += f"  → {c['next_scene_id']}"
            L.append(wrap(head))
            if meta: L.append(wrap("   [koşul] " + "; ".join(meta)))
            if not c.get("requires_dice"):
                ef = effects(c)
                if ef: L.append(wrap("   [etki] " + "; ".join(ef)))
            for r in c.get("response_dialogue") or []:
                L.append(wrap("      " + line(r)))
            if c.get("requires_dice"):
                for band, o in c["dice_outcomes"].items():
                    ef = effects(o)
                    L.append(wrap(f"      {BANDS[band]}: {o['outcome_text']}"))
                    L.append(wrap(f"         → {o['next_scene_id']}" + (f"  [{'; '.join(ef)}]" if ef else "")))
            L.append("")
        L.append("")
open(OUT, "w", encoding="utf-8").write("\n".join(L))
print(f"{OUT}: {nscenes} sahne, {os.path.getsize(OUT)//1024} KB")
