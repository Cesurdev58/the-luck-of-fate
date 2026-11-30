#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""day4.json'daki yeni karakter, mekan ve bayrakları docs/STORY_BIBLE.md tablolarına işler (idempotent)."""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BIBLE = os.path.join(ROOT, "docs", "STORY_BIBLE.md")
ch = json.load(open(os.path.join(ROOT, "assets", "data", "day4.json"), encoding="utf-8"))
text = open(BIBLE, encoding="utf-8").read()

CHARS = {
    "kor_ozan_elden": ("Kör Ozan Elden", "Fısıltı Korusu'nun kör ozanı", "4 (S03, S23)", "Gözleri bezli, kucağında tek telli kemik lavta; Taş'ın sildiği hatıraların kökte biriktiğini anlatır."),
    "mira_sanrisi": ("Mira'nın Suretindeki Sanrı", "Koru sanrısı", "4 (S07)", "Çatlak yüzlü, gölgesiz bir kadın; Zar'ı ister. Maske/tılsım/rünle bozulur."),
    "murit_komutan_hesper": ("Komutan Hesper", "Kül Müritleri konvoy komutanı", "4 (S12–S13)", "Kül rengi pelerinli, listesine işaret koyan kadın; emri sorgulamaya yatkın."),
    "tas_ustasi_halvard": ("Taş Ustası Halvard", "Konvoy tutsağı, eski Manastır taş ustası", "4 (S15)", "Kolu sargılı yaşlı usta; Mira'nın Arşiv'e indiğini gördü, Sevra'nın kız kardeşinin levhasını bilir."),
}
BGS = {
    "fisilti_korusu_ici": ("Fısıldayan Ağaçlar", "Fısıltı Korusu", "amb_orman_fisilti"),
    "koru_eski_kamp": ("Sönmüş Kamp", "Fısıltı Korusu", "amb_orman_yol"),
    "koru_rehber_kulubesi": ("Elden'in Sığınağı", "Fısıltı Korusu", "amb_orman_fisilti"),
    "koru_yol_ayrimi": ("Hafızanın Ayrımı", "Fısıltı Korusu", "amb_orman_yol"),
    "olu_mese_magarasi": ("Ölü Meşe", "Fısıltı Korusu", "amb_orman_fisilti"),
    "kok_siginagi_ic": ("Kök Sığınağı", "Fısıltı Korusu", "amb_orman_fisilti"),
    "koru_sanri": ("Koru Sanrısı", "Fısıltı Korusu", "amb_ruya_fisilti"),
    "kok_kilitli_kutu": ("Kilitli Kutu", "Fısıltı Korusu", "amb_orman_fisilti"),
    "koru_konvoy_yolu": ("Konvoy Yolu", "Fısıltı Korusu", "amb_orman_yol"),
    "koru_konvoy_kampi": ("Konvoy Kampı", "Fısıltı Korusu", "amb_ates_citirtisi"),
    "koru_spor_batagi": ("Spor Bataklığı", "Fısıltı Korusu", "amb_batak_sis"),
    "koru_kamp_gecesi": ("Koru Kamp Gecesi", "Fısıltı Korusu", "amb_ates_citirtisi"),
    "koru_kemik_kokleri": ("Kemik Kökleri", "Fısıltı Korusu", "amb_pusu_sessizlik"),
    "koru_cikisi": ("Koru Çıkışı", "Fısıltı Korusu / Dağ eteği", "amb_orman_yol"),
    "kul_manastiri_gorunum": ("Kül Manastırı'nın Gölgesi", "Dağ yamacı", "amb_kul_ruzgari"),
    "dag_gecidi_yolu": ("Dağ Geçidi Yolu", "Dağ yamacı", "amb_sur_ruzgar"),
    "dag_gecidi_kampi": ("Dağ Geçidi Kampı", "Dağ yamacı", "amb_kul_ruzgari"),
}


def short(t, n=72):
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def snum(sid):
    return "S" + re.match(r"d4_s(\d+)", sid).group(1)


# bayrak -> (sahne, açıklama) (ilk geçtiği yer)
flags = {}
for s in ch["scenes"]:
    for c in s["choices"]:
        for f in c.get("set_flags", []):
            flags.setdefault(f, (snum(s["id"]), f"{s['title']}: {short(c['text'])}"))
        for o in (c.get("dice_outcomes") or {}).values():
            for f in o.get("set_flags", []):
                flags.setdefault(f, (snum(s["id"]), f"{s['title']}: {short(o['outcome_text'])}"))

rows_c = [f"| `{k}` | {n} | {r} | {d} | {note} |" for k, (n, r, d, note) in
          ((k, (v[0], v[1], v[2], v[3])) for k, v in CHARS.items()) if f"| `{k}` |" not in text]
rows_b = [f"| `{k}` | {n} | {r} | `{a}` | 4 |" for k, (n, r, a) in BGS.items() if f"| `{k}` |" not in text]
rows_f = [f"| `{f}` | 4 / {n} | {d.replace('|', '/')} | Day 4–7 |" for f, (n, d) in sorted(flags.items())
          if f"| `{f}` |" not in text]


def insert_before(t, marker, rows):
    if not rows:
        return t
    i = t.index(marker)
    j = t.rstrip("\n", ).rfind("\n", 0, i)  # satır sonu
    head, tail = t[:i].rstrip("\n"), t[i:]
    return head + "\n" + "\n".join(rows) + "\n\n" + tail


text = insert_before(text, "### 2.2.", rows_c)
text = insert_before(text, "### 3.2.", rows_b)
text = insert_before(text, "---\n\n### 4.3.", rows_f)
open(BIBLE, "w", encoding="utf-8").write(text)
print(f"karakter +{len(rows_c)}, mekan +{len(rows_b)}, bayrak +{len(rows_f)}")
