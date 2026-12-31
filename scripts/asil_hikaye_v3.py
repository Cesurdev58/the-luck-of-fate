#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hikâye v3: Asıl Hikâye zinciri onarımı (KADER_HARITASI K6/K17). Yerinde düzenler; tekrar çalıştırmak güvenlidir.

Teşhis: `defter_kismen_okundu` (G2) ve `arsiv_gercegi_kismi` (G5) hiçbir yerde okunmuyordu — yarım başarı
sonuçsuz kalıyordu. Arşiv levhası zarla yalnız 34–36'da çözülüyordu. Zarsız oyuncu için tek yol İrfan rün becerisiydi.

1. G2 S19: Kefe Defteri'ni zarsız, bedelli (vakit = açlık/susuzluk, göz yorgunluğu) okuma seçeneği.
2. G5 S14: Şapel'de yarım okunan kehanet tabletlerle tamamlanır (defter_kismen_okundu → defter_okundu).
3. G5 S16: levha zarında 26–33 de tam çözüm.
5. G2 S21: Vesk'e zarı göstermek 16–25'te de Mürit kemiğini verir (26+ ek olarak jeton). Sohbetçi/Hedefçi
   bu kemiği zaten %100 alıyor; değişiklik yalnız zarı göze alan oyuncuya ikinci kemik şansı açar.
4. G6 S17: levhada yarım kalan sütunu (arsiv_gercegi_kismi) Mira tamamlar → arsiv_gercegi_cozuldu.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(d):
    return json.load(open(os.path.join(ROOT, "assets", "data", f"day{d}.json"), encoding="utf-8"))


def save(d, data):
    with open(os.path.join(ROOT, "assets", "data", f"day{d}.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def scene(data, sid):
    return next(s for s in data["scenes"] if s["id"] == sid)


def upsert(s, c, before=None):
    ids = [x["id"] for x in s["choices"]]
    if c["id"] in ids:
        s["choices"][ids.index(c["id"])] = c
    elif before in ids:
        s["choices"].insert(ids.index(before), c)
    else:
        s["choices"].append(c)


def line(t):
    return {"speaker": None, "text": t}


# 1) G2 S19 — zarsız, bedelli okuma
d2 = load(2)
s = scene(d2, "d2_s19_sapel_mahzeni")
upsert(s, {
    "id": "c19_defteri_yavas",
    "text": "Mumu dibine kadar yak; defteri acele etmeden, satır satır baştan sona oku.",
    "requires_dice": False, "dice_outcomes": None,
    "stat_changes": {"hunger": -6, "thirst": -10, "health": -4},
    "next_scene_id": "d2_s20_sapel_gecesi", "required_flags": [], "required_gold": 0,
    "set_flags": ["defter_okundu", "yedinci_gun_kapisi"],
    "forbidden_flags": ["defter_okundu"],
    "response_dialogue": [
        line("Saatler geçiyor; mum eriyip taşa yapışıyor, boğazın kuruyor, gözlerin yanıyor. Ama son sayfaya varıyorsun."),
        line("Kemik tozunun altından solgun bir satır beliriyor: 'Zarı taşıyan yedinci günde ya kapıyı açar ya kapı olur.'"),
    ],
}, before="c19_sise_al")
save(2, d2)

# 2) G5 S14 — yarım kehanet tabletlerle tamamlanır
d5 = load(5)
s = scene(d5, "d5_s14_tablet_salonu")
upsert(s, {
    "id": "c15_kismi_defter",
    "text": "Şapel'de yarım okuyabildiğin kehaneti kil tabletlerdeki satırlarla tamamla.",
    "requires_dice": False, "dice_outcomes": None, "stat_changes": {},
    "next_scene_id": "d5_s14_tablet_salonu", "required_flags": ["defter_kismen_okundu"], "required_gold": 0,
    "forbidden_flags": ["defter_okundu"],
    "set_flags": ["defter_okundu"],
    "response_dialogue": [
        line("Şapel'de gözlerin kararmadan önce yakaladığın yarım satırlar burada, bin dört yüz yıllık kilde eksiksiz duruyor."),
        line("Boşlukları tek tek dolduruyorsun: 'Zarı taşıyan yedinci günde ya kapıyı açar ya kapı olur.'"),
    ],
    "stay_in_scene": True,
}, before="c15_kefe_defteri")

# 3) G5 S16 — 26–33 de tam çözüm
s = scene(d5, "d5_s16_ilk_muhur_odasi")
z = next(c for c in s["choices"] if c["id"] == "c17_zar")
z["dice_outcomes"]["26-33"]["set_flags"] = ["arsiv_gercegi_cozuldu", "ilk_muhur_cozuldu"]
save(5, d5)

# 5) G2 S21 — 16–25'te de Mürit kemiği
s = scene(d2, "d2_s21_kul_muridi_pusu")
o = next(c for c in s["choices"] if c["id"] == "c21_zari_goster")["dice_outcomes"]["16-25"]
if "murit_kemik_parcasi" not in o["set_flags"]:
    o["set_flags"].append("murit_kemik_parcasi")
    o["outcome_text"] = ("Vesk avucuna soğuk kül grisi bir terazi damgası bastırıyor, sonra tereddütle cebinden "
                         "bir kemik zar parçası çıkarıp eline bırakıyor: 'Kül Damgası kapıları açar ama izimizi de taşır. "
                         "Bunu da al; birinin taşıması gerek. Yedinci günde tekrar.'")
save(2, d2)

# 4) G6 S17 — Mira yarım sütunu tamamlar
d6 = load(6)
s = scene(d6, "d6_s17_gecmisin_perdesi")
upsert(s, {
    "id": "c17_levha_mira",
    "text": "Manastırdaki obsidyen levhada çözemediğin son sütunu Mira'ya anlat.",
    "requires_dice": False, "dice_outcomes": None, "stat_changes": {},
    "next_scene_id": "d6_s17_gecmisin_perdesi", "required_flags": ["arsiv_gercegi_kismi"], "required_gold": 0,
    "forbidden_flags": ["arsiv_gercegi_cozuldu"],
    "set_flags": ["arsiv_gercegi_cozuldu"],
    "response_dialogue": [
        line("Mira gözlerini kapatıp dudaklarını oynatıyor; sanki yıllar önce o sütunu kendi eliyle kazımış gibi."),
        line("Mira: 'Son satır kayıp değil, saklı. Kafes kapalı; anahtar yolcudadır. Yani sende, kardeşim.'"),
    ],
    "stay_in_scene": True,
}, before="c17_kemikler")
save(6, d6)
print("day2/5/6 güncellendi")
