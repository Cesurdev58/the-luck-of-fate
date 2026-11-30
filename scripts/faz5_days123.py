#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FAZ 5: 1–3. Gün JSON yamaları (bu günlerin üretici betikleri eski; JSON tek doğruluk kaynağıdır). İdempotent."""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def load(n):
    return json.load(open(os.path.join(ROOT, "assets", "data", f"day{n}.json"), encoding="utf-8"))


def save(n, d):
    p = os.path.join(ROOT, "assets", "data", f"day{n}.json")
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(p, "a").write("\n")


def scene(d, sid):
    return next(s for s in d["scenes"] if s["id"] == sid)


def choice(d, sid, cid):
    return next(c for c in scene(d, sid)["choices"] if c["id"] == cid)


def sub_all(d, pairs, regex=()):
    """Tüm anlatı/seçenek/cevap/zar metinlerinde düz ve regex değiştirme."""
    def fix(t):
        for a, b in pairs:
            t = t.replace(a, b)
        for a, b in regex:
            t = re.sub(a, b, t)
        return t
    for s in d["scenes"]:
        for l in s["dialogue"]:
            l["text"] = fix(l["text"])
        for c in s["choices"]:
            c["text"] = fix(c["text"])
            for r in c.get("response_dialogue") or []:
                r["text"] = fix(r["text"])
            for o in (c.get("dice_outcomes") or {}).values():
                o["outcome_text"] = fix(o["outcome_text"])


def N(t): return {"speaker": None, "text": t}
def V(w, t): return {"speaker": w, "text": t}


def base(**k):
    c = {"requires_dice": False, "dice_outcomes": None, "stat_changes": {}, "required_flags": [], "required_gold": 0, "set_flags": []}
    c.update(k)
    return c


MONEY = [("bakır paralar", "sikkeler"), ("ağır bakırlar", "ağır sikkeler"), ("Üç bakır", "Üç altın"), ("yoldan çıkarılmış bakırlar", "yoldan çıkarılmış sikkeler"),
         ("bir kese bakır", "bir kese sikke"), ("birkaç bakır", "birkaç sikke"), ("kese, bakır paralar", "kese, sikkeler")]

# ------------------------------------------------------------------ GÜN 1
d = load(1)
sub_all(d, MONEY + [("ağır eski sikkeler", "ağır eski sikkeler")])
sub_all(d, [("ağır, ağır", "ağır")])
sub_all(d, [("başkan yok", "başkası yok"), ("dezertörün", "firarinin"), ("dezertörü", "firariyi"), ("Dezertör", "Firari"), ("dezertör", "firari")])
choice(d, "d1_s07_yasli_hald", "c7_sakin_sor")["text"] = "Zarı gizleyip sakin sorular sor; Hald'ın güvenini kazanmaya çalış."
choice(d, "d1_s10_terk_degirmen", "c10_tuzak_kur")["text"] = "Oss'un uyarısını hatırla; kapıyı tersten ört ve ipi ilk basamağa bağla."
choice(d, "d1_s12_kopru_karakolu", "c12_kaptana_altin")["text"] = "Kaptan Varn'a 10 altın uzat ve adamı serbest bırakmasını iste."
choice(d, "d1_s13_ilk_bedel", "c13_nobetciden_su")["text"] = "Nöbetçiden bir tulum su dile."
# yalnızca sor -> cevap oynar, sonra Borga sahnesine geçer
c = choice(d, "d1_s05_yanik_saban_hani", "c5_sadece_soru")
c.pop("stay_in_scene", None)
c["next_scene_id"] = "d1_s06_hanci_borganin_anlattiklari"
# Sevra kanonu: yoldaşı (kan bağı yok) vs. yedi yıl önce kaybolan öz kız kardeş
s21 = scene(d, "d1_s21_rahibe_sevra")
for ch in s21["choices"]:
    if ch["id"] == "c21_sevra_kardes":
        ch["text"] = "Bu sabah ölen diğer rahibeyi sor."
        ch["response_dialogue"][0]["text"] = "Yoldaşım. Yıllardır kardeşim dediğim tek kişi; kan bağımız yoktu, yemin bağımız vardı. Beni bu ateşin başında bıraktı: 'Ben otuz altıncıyı bulacağım,' dedi. Sabah haberi geldi; sis onu aldı."
    if ch["id"] == "c21_reddet_sor":
        ch["response_dialogue"][0]["text"] = "Neden burada? Çünkü öz kız kardeşim yedi yıl önce buradan geçti ve dönmedi."
s22 = scene(d, "d1_s22_otuz_alti_yuz")
z = choice(d, "d1_s22_otuz_alti_yuz", "c22_zari_goster")
z["dice_outcomes"]["26-33"]["outcome_text"] = "Sevra gözyaşlarını silip fısıldıyor: 'Otuz altıncı Yolcu bir kadındı; senin kanından. Benim kız kardeşim de Taş'ın kurbanlarından biriydi, yedi yıl önce. İkimizin kaybı aynı Taş'tan.' Sana kısa bir tespih parçası uzatıyor."
s24 = scene(d, "d1_s24_sisli_bataklik_yolu")
s24["dialogue"][1:3] = [
    N("Sevra eliyle bir noktayı gösteriyor: sisin içinde zor seçilen eğri bir siluet, bir kule."),
    V("Rahibe Sevra", "Burası artık yolun sonu, yolcu. Ben geri dönüyorum. Kefenin öbür ucunda sana ihtiyacımız var, ama orada olmayacağım."),
    N("Sırtını dönüp gidiyor. Gidişi bir hayal gibi: sis onu yutuyor, ayak sesleri bir anda kesiliyor."),
]
save(1, d)

# ------------------------------------------------------------------ GÜN 2
d = load(2)
sub_all(d, MONEY)
c = choice(d, "d2_s14_karantina_kapisi", "c14_panzehir")
c["required_flags"] = ["veba_bulasti"]
c["required_items"] = ["panzehir"]
c = choice(d, "d2_s14_karantina_kapisi", "c14_erzak_paylas")
c["response_dialogue"] = [
    V("Bitkin Yolcu", "Su... Allah razı olsun. Nöbet değişimi geceyarısı; yirmi nefes boyunca kapıda kimse durmuyor."),
    N("Yolcunun gösterdiği boşlukta, nöbetçiler birbirine selam verirken iskele direğinin arkasından kapıdan sızıp avluya geçiyorsun.")]
c = choice(d, "d2_s04_kayikci_iskelesi", "c04_pas_gec")
c["response_dialogue"] = c["response_dialogue"] + [N("Kıyıdaki sığ sazlıkların içinden, eski bir tahta geçidin çürük kirişleri üstünden yürüyerek karşı kıyıya ulaşıyorsun.")]
# kapağı zorla: kırılma/çatlama -> mahzene düşüş
k = choice(d, "d2_s18_batik_sapel_nefi", "c18_kapagi_zorla")["dice_outcomes"]
k["1-6"]["outcome_text"] = "Kapak elinde parçalanıyor; çürük tahtalarla birlikte aşağıdaki mahzene düşüyorsun."
k["7-15"]["outcome_text"] = "Kapak çok ağır; yorulup bırakıyorsun. Bir süre sonra taşlar kendi ağırlığıyla çatlayıp yarılıyor ve sen aralıktan mahzene kayıp iniyorsun."
m = choice(d, "d2_s18_batik_sapel_nefi", "c18_mumlari_yak")
m["response_dialogue"] = m["response_dialogue"] + [N("Mumun ısısı taşı çatlatıyor; sunağın dibindeki kapak yarılıp seni mahzene düşürüyor.")]
# Garrik'in kızı: halası
for l in scene(d, "d2_s05_karsi_kiyi_kampi")["choices"]:
    if l["id"] == "c05_asci_cocuk":
        for r in l["response_dialogue"]:
            r["text"] = r["text"].replace("Annesini üç gün önce bataklığa gömdük.", "Halasını üç gün önce bataklığa gömdük.")
s05 = scene(d, "d2_s05_karsi_kiyi_kampi")
if not any(c["id"] == "c05_asci_garrik" for c in s05["choices"]):
    s05["choices"].insert(0, base(id="c05_asci_garrik", text="Aşçı Kadın'a Garrik'in kızını ve babasının haberini sor.", next_scene_id="d2_s05_karsi_kiyi_kampi",
                                  required_flags=["garrik_kurtuldu"], set_flags=["garrik_gecikmesi_duyuldu"], stay_in_scene=True,
                                  response_dialogue=[V("Aşçı Kadın", "Babası mı? Köprüden kurtulduğunu duydum ama yolda gecikmiş. Karantinadan geçememiş olmalı; kız her sabah yola bakıyor."),
                                                     N("Kızın solgun yüzü kazanın buharında seçilmiyor; bir an için gözlerini sana çevirip yeniden yola bakıyor.")]))
save(2, d)

# ------------------------------------------------------------------ GÜN 3
d = load(3)
sub_all(d, MONEY)
c = choice(d, "d3_s07_yeralti_kapisi", "c07_gec"); c["next_scene_id"] = "d3_s09_kumar_sonrasi_sokak"
z = choice(d, "d3_s07_yeralti_kapisi", "c07_darya_ikna")["dice_outcomes"]
z["1-6"]["next_scene_id"] = "d3_s09_kumar_sonrasi_sokak"
z["1-6"]["outcome_text"] = "Darya bıçağını bir an boynuna yaklaştırıyor: 'İhtiyar bir sahtekâr.' Kapıdan itiliyorsun; içeri girmeden sokağa savruluyorsun."
z["7-15"]["next_scene_id"] = "d3_s09_kumar_sonrasi_sokak"
z["7-15"]["outcome_text"] = "Darya omuz silkiyor: 'Fiyat fiyattır.' Kapıdan geri çevriliyorsun; içeri giremeden sokağa dönüyorsun."
choice(d, "d3_s08_kader_masasi", "c08_bahis_10")["text"] = "Küçük bir bahis oyna (10 altın)."
choice(d, "d3_s08_kader_masasi", "c08_bahis_25")["text"] = "Orta bahis oyna (25 altın)."
k = choice(d, "d3_s14_lonca_mahzeni", "c14_kilidi_ac")["dice_outcomes"]
k["1-6"]["outcome_text"] = "Kilidin tuzağı elini sıkıştırıyor; kemikler çatırdıyor. Muhafızlar seni geriye itiyor; yaralı halde, yan servis mazgalından sürünerek arşive sızıyorsun."
k["7-15"]["outcome_text"] = "Kilitler karışıyor; bir saat boşuna uğraşıyorsun. Muhafızın dikkati dağıldığında, arkasındaki yan servis mazgalından yatıp süzülerek arşive giriyorsun."
g = choice(d, "d3_s17_mahzen_tuzagi", "c17_geri")
g["response_dialogue"] = g["response_dialogue"] + [N("Arşivin arka duvarında eski bir servis merdiveni var; tırmanıp bir kapağı itiyorsun ve kendini Vael'in gizli odasının yan kapısında buluyorsun.")]
b = choice(d, "d3_s21_kanalizasyon_girisi", "c21_bram_ikna")["dice_outcomes"]
b["1-6"]["outcome_text"] = "Bram seni yakasından kapıp köprü altına fırlatıyor; sırtın taşa çarpıyor. Yaralı halde yan mazgaldan sürünüp tünele sızıyorsun."
b["7-15"]["outcome_text"] = "Bram omuz silkiyor: 'Fiyat fiyattır.' Kafesin yanındaki dar mazgaldan sürünerek, kendi başına tünele sızıyorsun."
for ch in scene(d, "d3_s15_gizli_arsiv")["choices"]:
    for r in ch.get("response_dialogue") or []:
        r["text"] = r["text"].replace("O adamın sırlarını", "O kadının sırlarını")
s24 = scene(d, "d3_s24_orman_siniri_yolu")
paz = choice(d, "d3_s24_orman_siniri_yolu", "c24_pazarlik")
paz["required_gold"] = 12
paz["dice_outcomes"]["16-25"]["stat_changes"] = {"gold": -20}
paz["dice_outcomes"]["26-33"]["stat_changes"] = {"gold": -12}
if not any(c["id"] == "c24_su_al" for c in s24["choices"]):
    i = [c["id"] for c in s24["choices"]].index("c24_gec")
    s24["choices"][i:i] = [
        base(id="c24_su_al", text="Ysolde'den Su Matarası al (10 altın).", next_scene_id="d3_s24_orman_siniri_yolu", required_gold=10,
             stat_changes={"gold": -10}, grant_items=["su_matarasi"], stay_in_scene=True,
             response_dialogue=[V("Ysolde", "Pınardan, bu sabahın. Orman suyu kıskanç; tulumu sıkı tut."), N("Pınar kuruyor; her damla artık altınla tartılıyor.")]),
        base(id="c24_merhem_al", text="Ysolde'den Şifa Merhemi al (12 altın).", next_scene_id="d3_s24_orman_siniri_yolu", required_gold=12,
             stat_changes={"gold": -12}, grant_items=["sifa_merhemi"], stay_in_scene=True,
             response_dialogue=[V("Ysolde", "Kızılcık özü ve reçine. Yarayı kapatır, korkuyu kapatmaz."), N("Yarayı açma, korkuyu açma; ikisi de ormanda bedel ister.")]),
        base(id="c24_tilsim_al", text="Ysolde'den Fısıltı Tılsımı al (15 altın).", next_scene_id="d3_s24_orman_siniri_yolu", required_gold=15,
             stat_changes={"gold": -15}, set_flags=["fisilti_tilsimi_alindi"], forbidden_flags=["fisilti_tilsimi_alindi"], stay_in_scene=True,
             response_dialogue=[V("Ysolde", "Orman seslerine dayanman için. Boynundan çıkarma; ağaçlar bunu kişisel alır."), N("Seslere cevap verme; cevap verirsen ağaçlar sana bir ad verir.")]),
    ]
save(3, d)
print("FAZ 5 / 1–3. Gün yamaları uygulandı")
