#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hikâye v3 final dengesi (KADER_HARITASI §5). day7.json'u yerinde düzenler; tekrar çalıştırmak güvenlidir.

1. Kafes Sınavı (Asıl Hikâye kapısı) hep-ya-hiç: 7–15 artık ölüm (Kafes seni de içine çeker),
   16–25 artık Huzurlu Dönüş (kafes çatlar ama kırılmaz; Mira'yla çıkarsın). Asıl Hikâye yalnız 26+.
2. İrade Sınavı: 16–25 artık Döngü (sunak çatlar, Taş seni geri çeker); Huzur 26+. dice_tag kaldırıldı → ekipman/yoldaş bonusu yok. Sahne metni zaten "Zar'ın hilelerine
   değil, kendi çıplak iradene dayanıyorsun" diyor; jetonlar (oyuncu iradesi) hâlâ işler.
3. Döngüyü reddetmek (K13) güvenlik ağı olmadan yürümektir: reddet yolundaki İrade Sınavı'nda 7–15
   artık Döngü değil ölüm; 16–25 ise Huzur kalır (normal yolda 16–25 Döngü). Bayrak `dongu_reddedildi`; Taş bedeli (tas_kaydi_3) varyantı korunur.
"""
import copy, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "assets", "data", "day7.json")

data = json.load(open(PATH, encoding="utf-8"))
S = {s["id"]: s for s in data["scenes"]}


def choice(sid, cid):
    return next(c for c in S[sid]["choices"] if c["id"] == cid)


# 1) Kafes
k = choice("d7_s18_kafes_sinavi", "c18_kafes")["dice_outcomes"]
k["7-15"] = {
    "outcome_text": "Taş geri tepiyor; Zar avucunda buz kesilirken Kafes seni de içine çekiyor. Işık, son kez, sönüyor.",
    "stat_changes": {"health": -40}, "next_scene_id": "d7_s19b_son_atis_yankisi",
    "set_flags": ["kafes_geri_tepti", "final_olum"],
}
k["16-25"] = {
    "outcome_text": "Kafes çatlıyor ama kırılmıyor. Çatlaktan uzanıp Mira'nın elini yakalıyorsun; Drakmor ardınızda kafeste kalıyor.",
    "stat_changes": {"health": -22}, "next_scene_id": "d7_s19b_son_atis_yankisi",
    "set_flags": ["kafes_catladi", "final_huzur"],
}

# 2) İrade: bonus yok, reddet yolundan ayrılır; 16–25 artık Döngü (Huzur yalnız 26+)
s19 = S["d7_s19_irade_sinavi"]
for cid in ("c19_irade", "c19_irade_tas_bedeli"):
    c = choice("d7_s19_irade_sinavi", cid)
    c.pop("dice_tag", None)
    c["dice_outcomes"]["16-25"] = {
        "outcome_text": "Sunak çatlıyor ama yıkılmıyor. Taş son anda bileğini yakalıyor ve seni bir sabaha daha geri çekiyor.",
        "stat_changes": {"health": -10}, "next_scene_id": "d7_s19b_son_atis_yankisi",
        "set_flags": ["irade_yetmedi", "final_dongu"],
    }
    fb = c.setdefault("forbidden_flags", [])
    if "dongu_reddedildi" not in fb:
        fb.append("dongu_reddedildi")

# 3) Reddet yolu
red = choice("d7_s17_son_karar", "c17_dongu_reddet")
if "dongu_reddedildi" not in red["set_flags"]:
    red["set_flags"].append("dongu_reddedildi")

VARIANTS = {
    "c19_irade_reddet": ("c19_irade", "Döngüye dönüş yolunu ardında yakarak sunağı yık."),
    "c19_irade_reddet_tas_bedeli": ("c19_irade_tas_bedeli", "Döngüyü ardında yakıp Taş'taki üç kaydının ağırlığıyla sunağı yık."),
}
ids = [c["id"] for c in s19["choices"]]
for nid, (src, text) in VARIANTS.items():
    c = copy.deepcopy(choice("d7_s19_irade_sinavi", src))
    c["id"], c["text"] = nid, text
    c["required_flags"] = sorted(set(c.get("required_flags", [])) | {"dongu_reddedildi"})
    c["forbidden_flags"] = [f for f in c.get("forbidden_flags", []) if f != "dongu_reddedildi"]
    if not c["forbidden_flags"]:
        c.pop("forbidden_flags")
    c["dice_outcomes"]["16-25"] = {  # reddet yolunda 16–25 Huzur kalır: bilginin ödülü
        "outcome_text": "Sunak çatlıyor; bedel ağır ama ayaktasın.",
        "stat_changes": {"health": -10}, "next_scene_id": "d7_s19b_son_atis_yankisi",
        "set_flags": ["irade_bedelli", "final_huzur"],
    }
    c["dice_outcomes"]["7-15"] = {
        "outcome_text": "Taş direniyor. Döngüyü reddettin; bu kez seni bir sabaha daha geri vermiyor.",
        "stat_changes": {"health": -30}, "next_scene_id": "d7_s19b_son_atis_yankisi",
        "set_flags": ["irade_yenildi", "final_olum"],
    }
    if nid in ids:
        s19["choices"][ids.index(nid)] = c
    else:
        s19["choices"].append(c)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("day7.json güncellendi")
