#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1–3. Gün içeriğini RPG çekirdeğine (zar etiketleri, çanta eşyaları) uyarlar.

* `dice_tag`: zarlı seçimlere (gün, seçim id) → etiket eşlemesiyle eklenir.
* Tüketilebilir satın almalar: ilgili bayrağı veren seçimlerde pozitif tokluk/susuzluk/can
  kazancı kaldırılır ve `grant_items` ile çantaya eşya verilir (çanta doluysa oyun
  motoru eşyayı hemen kullanır, böylece denge korunur).
* Yeni seçimler: çanta yükseltmeleri, ekipman satıcıları, `required_skills` / `required_unlocks`.

İdempotenttir. Kullanım:
  python3 scripts/rpg_migration.py assets/data/day1.json [assets/data/day2.json ...]
Gen betikleri (`gen_day2.py`, `gen_day3.py`) üretimden sonra `migrate()` çağırır.
"""
import copy
import json
import sys

# (gün, seçim id) -> zar etiketi. Şans oyunları (bahis, zar oyunu) bilerek etiketsizdir.
TAGS = {
    # --- 1. Gün ---
    (1, "c2_kulubeyi_ara"): "survival", (1, "c4_kuyudan_su_cek"): "survival", (1, "c5_pazarlik"): "social",
    (1, "c6_borgayi_sorgula"): "social", (1, "c7_sakin_sor"): "social", (1, "c9_adaklardan_al"): "stealth",
    (1, "c10_dere_suyu"): "survival", (1, "c10_yiyecek_ara"): "survival", (1, "c12_zari_at"): "lore",
    (1, "c12_kaptana_altin"): "social", (1, "c13_nobetciden_su"): "social", (1, "c16_nehre_bak"): "lore",
    (1, "c17_ot_ara"): "survival", (1, "c18_enkazi_ara"): "survival", (1, "c19_ates_yak"): "survival",
    (1, "c20_gizlice_yaklas"): "stealth", (1, "c22_zari_goster"): "social", (1, "c23_ruyayi_zorla"): "lore",
    (1, "c24_patikayi_sec"): "survival", (1, "c25_merdiveni_tirman"): "trap",
    # --- 2. Gün ---
    (2, "c01_sese_kulak_ver"): "lore", (2, "c02_batak_suyu_ic"): "survival", (2, "c03_kulubeleri_ara"): "survival",
    (2, "c04_pazarlik"): "social", (2, "c05_kamp_ara"): "stealth", (2, "c06_yuna_ikna"): "social",
    (2, "c07_gizlice"): "stealth", (2, "c08_cuvali_al"): "trap", (2, "c09_yuzerek_gec"): "survival",
    (2, "c11_hastalara_yardim"): "survival", (2, "c12_uyu"): "survival", (2, "c13_kuyruga_gir"): "social",
    (2, "c14_yargic_ikna"): "social", (2, "c14_gizli_gecit"): "stealth", (2, "c15_revir_dinlen"): "survival",
    (2, "c16_kendi_yolun"): "survival", (2, "c16_cani_izle"): "lore", (2, "c17_pencere"): "stealth",
    (2, "c18_sunagi_ara"): "trap", (2, "c18_kapagi_zorla"): "trap", (2, "c19_defteri_oku"): "lore",
    (2, "c20_uyu"): "survival", (2, "c21_savas"): "combat", (2, "c21_kac"): "stealth",
    (2, "c21_zari_goster"): "social", (2, "c22_yaralari_sar"): "survival", (2, "c23_pazarlik"): "social",
    (2, "c24_sebil"): "survival", (2, "c24_tuccar_dinle"): "social", (2, "c25_figuru_cagir"): "lore",
    (2, "c25_ilani_yirt"): "stealth",
    # --- 3. Gün ---
    (3, "c01_ikizi_ara"): "stealth", (3, "c02_pelerin_calma"): "stealth", (3, "c03_pip_yakala"): "survival",
    (3, "c04_pazarlik"): "social", (3, "c05_hol_uyku"): "survival", (3, "c06_pazarlik"): "social",
    (3, "c07_darya_ikna"): "social", (3, "c09_pusu_karsila"): "combat", (3, "c09_kac"): "stealth",
    (3, "c10_ikna_darya"): "social", (3, "c11_pazarlik"): "social", (3, "c12_gizlice"): "stealth",
    (3, "c12_erzak_calma"): "stealth", (3, "c13_gizli_gecit"): "stealth", (3, "c14_kilidi_ac"): "stealth",
    (3, "c15_lenor_ikna"): "social", (3, "c16_dosyalari_oku"): "lore", (3, "c17_tuzaktan_kac"): "trap",
    (3, "c17_muhafizlara_saldir"): "combat", (3, "c18_vael_ikna"): "social", (3, "c19_vesk_yuzles"): "combat",
    (3, "c19_kacis"): "stealth", (3, "c20_yardim_et"): "survival", (3, "c21_bram_ikna"): "social",
    (3, "c22_tunel_sandik"): "trap", (3, "c23_uyu"): "survival", (3, "c24_pazarlik"): "social",
    (3, "c25_kendi_adin"): "lore",
}

# bayrak -> (eşya id, kaldırılacak pozitif stat anahtarı)
CONSUMABLE_FLAGS = {}
for _f in ["temiz_su_matarasi_alindi", "pazar_suyu_alindi", "meydan_suyu_alindi", "avluda_su_alindi",
           "sabeden_su_alindi", "tunelde_su_alindi", "ormanda_su_alindi"]:
    CONSUMABLE_FLAGS[_f] = ("su_matarasi", "thirst")
for _f in ["kurutulmus_et_alindi", "pazar_eti_alindi", "meydan_eti_alindi", "avluda_ekmek_alindi",
           "sabeden_et_alindi", "tunelde_balik_alindi"]:
    CONSUMABLE_FLAGS[_f] = ("kurutulmus_et", "hunger")
for _f in ["merhem_alindi", "sifa_otu_alindi"]:
    CONSUMABLE_FLAGS[_f] = ("sifa_merhemi", "health")
for _f in ["panzehir_alindi", "tunelde_panzehir_alindi"]:
    CONSUMABLE_FLAGS[_f] = ("panzehir", "health")


def _direct(next_id, cid, text, stats=None, req_gold=0, flags=None, **extra):
    c = {"id": cid, "text": text, "requires_dice": False, "dice_outcomes": None,
         "stat_changes": stats or {}, "next_scene_id": next_id, "required_flags": [],
         "required_gold": req_gold, "set_flags": flags or []}
    c.update(extra)
    return c


# sahne id -> eklenecek seçimler (next_scene_id sahnenin mevcut çıkışından alınır)
EXTRA_CHOICES = {
    "d2_s18_batik_sapel_nefi": [
        dict(cid="c18_run_oku", text="Kaderin Nabzı: sunağın kemik tozu rünlerinin yanında nabzını dinle; mumların sönme ritmini nabzınla say, ritim sırayı fısıldar.",
             stats={"fate_tokens": 1, "health": -2}, required_skills=["irfan_kaderin_nabzi"]),
    ],
    "d3_s14_lonca_mahzeni": [
        dict(cid="c14_maymuncuk", text="Maymuncuk Yadigârı ile üç kilidi sessizce aç.",
             flags=["arsive_kendi_sesinle_girildi"], required_unlocks=["lockpick"]),
    ],
    "d3_s16_zar_sahipleri_dosyasi": [
        dict(cid="c16_run_oku", text="Rün Okuyucu: kemik zar parçalarındaki antik rünleri oku.",
             stats={"fate_tokens": 1, "health": -3}, required_skills=["irfan_run_okuyucu"]),
    ],
    "d3_s25_fisilti_korusu_siniri": [
        dict(cid="c25_run_oku", text="Rün Okuyucu: kazığın rünlerini oku; bedelin gerçek adını bul.",
             stats={"fate_tokens": 1}, required_skills=["irfan_run_okuyucu"]),
    ],
}


def _scene_exit(scene):
    for c in scene["choices"]:
        if c.get("next_scene_id"):
            return c["next_scene_id"]
        for o in (c.get("dice_outcomes") or {}).values():
            return o["next_scene_id"]
    raise ValueError(scene["id"])


def _convert_node(node, flags):
    """Tüketilebilir bayrağı olan düğümde pozitif kazancı eşyaya çevirir."""
    stats = node.get("stat_changes", {})
    grants = list(node.get("grant_items", []))
    for f in flags:
        if f not in CONSUMABLE_FLAGS:
            continue
        item, key = CONSUMABLE_FLAGS[f]
        if stats.get(key, 0) > 0 and item not in grants:
            del stats[key]
            grants.append(item)
    node["stat_changes"] = stats
    if grants:
        node["grant_items"] = grants


def migrate(chapter):
    ch = copy.deepcopy(chapter)
    day = ch["day"]
    for s in ch["scenes"]:
        for c in s["choices"]:
            if c.get("requires_dice"):
                tag = TAGS.get((day, c.get("id")))
                if tag and "dice_tag" not in c:
                    c["dice_tag"] = tag
                for o in c["dice_outcomes"].values():
                    _convert_node(o, o.get("set_flags", []))
            else:
                _convert_node(c, c.get("set_flags", []))
        for extra in EXTRA_CHOICES.get(s["id"], []):
            if any(c.get("id") == extra["cid"] for c in s["choices"]):
                continue
            e = dict(extra)
            nxt = _scene_exit(s)
            c = _direct(nxt, e.pop("cid"), e.pop("text"), e.pop("stats", None),
                        e.pop("req_gold", 0), e.pop("flags", None), **e)
            s["choices"].append(c)
    return ch


def main(paths):
    for p in paths:
        ch = json.load(open(p, encoding="utf-8"))
        out = migrate(ch)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")
        tagged = sum(1 for s in out["scenes"] for c in s["choices"] if c.get("dice_tag"))
        grants = sum(1 for s in out["scenes"] for c in s["choices"]
                     for n in [c] + list((c.get("dice_outcomes") or {}).values()) if n.get("grant_items"))
        print(f"{p}: {tagged} etiketli zar, {grants} eşya veren düğüm")


if __name__ == "__main__":
    main(sys.argv[1:])
