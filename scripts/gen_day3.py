#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""3. Gün (Sahne 1-25) üretici: assets/data/day3.json dosyasını yazar.

Revizyon (GDD §8–§9): sahne kimlikleri, yoldaş seçimi/kritik anları ve kritik bayraklar korunur; ticaret yalnızca
S06 Zehra ve S22 Bram'da; bedava +Can yok; anlatı genişletildi; altın (20–40) ve ekipman/çanta ganimeti eklendi
(`REVİZYON KATMANI` bölümü).

Kullanım:  python3 scripts/gen_day3.py
Ardından:  python3 scripts/validate_chapter.py assets/data/day3.json --allow-missing d4_s01_fisilti_korusu --expect-scenes 25
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rpg_migration import migrate  # noqa: E402
from dialogue_responses import apply_responses  # noqa: E402
from day3_branching import apply_branching  # noqa: E402

NEXT_CHAPTER_SCENE = "d3_s14_lonca_mahzeni"
BANDS = ["1-6", "7-15", "16-25", "26-33", "34-36"]


def S(**kw):
    return {k: v for k, v in kw.items() if v}


def C(cid, text, nxt, stats=None, flags=None, req=None, gold=0, grant=None):
    """Doğrudan (zarsız) seçim."""
    c = {
        "id": cid, "text": text, "requires_dice": False, "dice_outcomes": None,
        "stat_changes": S(**(stats or {})), "next_scene_id": nxt,
        "required_flags": req or [], "required_gold": gold, "set_flags": flags or [],
    }
    if grant:
        c["grant_items"] = grant
    return c


def R(cid, text, nxt, outs, pre=None, req=None, gold=0, flags=None, tag=None):
    """Zarlı seçim; outs = 5 bant için (metin, stat, bayraklar[, eşyalar]) demetleri."""
    assert len(outs) == 5, cid
    d = {}
    for band, o in zip(BANDS, outs):
        node = {"outcome_text": o[0], "stat_changes": S(**o[1]), "next_scene_id": nxt, "set_flags": o[2]}
        if len(o) > 3 and o[3]:
            node["grant_items"] = o[3]
        d[band] = node
    c = {
        "id": cid, "text": text, "requires_dice": True, "dice_outcomes": d,
        "stat_changes": S(**(pre or {})), "next_scene_id": None,
        "required_flags": req or [], "required_gold": gold, "set_flags": flags or [],
    }
    if tag:
        c["dice_tag"] = tag
    return c


def N(text):
    return {"speaker": None, "text": text}


def V(who, text):
    return {"speaker": who, "text": text}


def scene(sid, title, bg, char, audio, dialogue, choices, skip=False):
    return {
        "id": sid, "day": 3, "title": title, "background_id": bg, "character_id": char,
        "audio_id": audio, "is_ending": False, "ending_type": None,
        "skip_scene_drain": skip, "dialogue": dialogue, "choices": choices,
    }


s02 = "d3_s02_ilan_duvari"
s03 = "d3_s03_altin_meydan"
s04 = "d3_s04_bilgi_simsari_orlu"
s05 = "d3_s05_altin_kadeh_hani"
s06 = "d3_s06_tilsim_carsisi"
s07 = "d3_s07_yeralti_kapisi"
s08 = "d3_s08_kader_masasi"
s09 = "d3_s09_kumar_sonrasi_sokak"
s10 = "d3_s10_yoldas_adaylari"
s11 = "d3_s11_lonca_kethudasi"
s12 = "d3_s12_ambar_baskini"
s13 = "d3_s13_mahzen_yolu"

scenes = []

# ---------------------------------------------------------------- S01
scenes.append(scene(
    "d3_s01_kervan_kavsagi", "Kervan Kavşağı", "kervan_kavsagi_kapi_ici", None, "amb_sehir_kapisi",
    [
        N("Kapıdan nasıl geçtiğin artık önemli değil; arkanda taş dişli kanat kapanırken içeri dolan koku seni karşılıyor: sıcak ekmek, kızgın demir, yağlı tütün ve çok fazla altın. Kervan Kavşağı, Drakmor'un sisinde tek yanan şehir."),
        N("Her duvarda aynı ilan: çatlak yüzlü zarın taşıyıcısı, sağ ya da ölü, beş yüz altın. Bazıları yüzünü kâğıda çizdirmiş; hiçbiri sana benzemiyor. Ama bakışlar, ilanlardan çok sana bakıyor. Belki sadece sen öyle sanıyorsun."),
        N("Gece boyunca sur tepesinde seni gören figür yok artık. Ama gün ışığında bile bir çift göz kalabalığın arasından ensende hissediliyor. Kendi yüzünü gördüğün biri bu şehirde bir yerde yürüyor."),
        V("Kendi Sesin", "Üçüncü gün. Altın konuşur burada, kader pazarlıkla ölçülür. Önce kim olduğunu kimsenin bilmediği bir yer bul, sonra sorular sor."),
    ],
    [
        R("c01_ikizi_ara", "Kalabalıkta sur üstündeki ikizi gördüğün yöne bak.", s02, [
            ("Kalabalık seni itip kakıyor; bir el cebine giriyor ve çıkıyor. Dönüp bakınca bin yüz, bin yüz aynı yüz.", {"gold": -8, "health": -3}, ["ikiz_pesinde_dikkat_cekti"]),
            ("Hiçbir şey göremiyorsun; yalnızca gözlerin yorulup zaman kaybediyorsun.", {"hunger": -4}, []),
            ("Kapüşonlu bir başın ara sokağa dalıp kaybolduğunu görüyorsun.", {}, ["ikiz_izi_goruldu"]),
            ("İkiz figürün Altın Kadeh Hanı'nın kapısından girdiğini görüyorsun.", {}, ["ikiz_izi_goruldu", "ikiz_han_izi"]),
            ("Figür bir an dönüp sana bakıyor; sonra bir sikke bırakıp kalabalığa karışıyor. Sikkenin üstünde kemik tozundan bir terazi.", {"gold": 5, "fate_tokens": 1}, ["ikiz_izi_goruldu", "ikiz_han_izi", "ikiz_sikkesi_alindi"]),
        ]),
        C("c01_ilan_parcasi", "Surda yırttığın ilanın parçasını cebinden çıkarıp mühre bir daha bak.", s02,
          flags=["ilan_parcasi_incelendi"], req=["ilan_yirtildi"]),
        C("c01_figur_vaadi", "Figürün 'üçüncü günde buluşuruz' sözünü hatırla; kalabalıkta onu bekle.", s02,
          stats={"thirst": -2}, flags=["figur_beklendi"], req=["figur_vaadi"]),
        C("c01_kul_damgasi", "Avucundaki kül terazisini bez parçasıyla sar.", s02,
          flags=["kul_damgasi_sarildi"], req=["kul_damgasi_alindi"]),
        C("c01_sepet_yolu", "Sepet kapısının arka sokağından kalabalıktan uzak yürü.", s02,
          stats={"health": 2}, flags=["sepet_yolu_sehirde"], req=["sepet_kapisindan_girildi"]),
        C("c01_kapi_lutfu", "Kendiliğinden açılan kapının hatırasına güven; omuzlarını dik tut.", s02,
          flags=["kapi_lutfu_sehirde"], req=["kapi_kendiliginden_acildi"]),
        C("c01_kefe_isaretcisi", "Kefe nöbetçisinin söylediği işaretçiyi kalabalıkta ara.", s02,
          stats={"thirst": 6}, flags=["kefe_isaretcisi_sehirde"], req=["sur_nobetcisi_kefe"]),
        C("c01_yuru", "Kalabalığa karış ve ilk sokaktan şehre dal.", s02, flags=["sehre_kalabalikla_girildi"]),
    ],
    skip=True))

# ---------------------------------------------------------------- S02  (TİCARET 1: pelerin/maske)
scenes.append(scene(
    s02, "Arananlar Duvarı", "ilan_duvari", None, "amb_sehir_kapisi",
    [
        N("Meydana açılan ilk sokağın duvarı baştan sona arananlar levhalarıyla kaplı: katiller, borçlular, kaçak köleler ve en üstte, kırmızı mürekkeple, çatlak yüzlü zarın taşıyıcısı. Resimde yüz yok, yalnızca bir kapüşon ve avucunda zar. Ama altına el yazısıyla biri eklemiş: 'Kül izli olan.'"),
        N("Yan yana iki nöbetçi, her geçenin avucuna bakıyor. Bir kadın ağlıyor: avucundaki yanık izi yüzünden dövülüyor. Bir tüccar, bir ihbarın bedelini tartıyor."),
        N("Duvarın dibinde, kapüşonlu pelerinler satan ufak bir tezgâh: 'Şehirde herkes yüz değiştirir. Biri satın alır, biri çalar.'"),
    ],
    [
        C("c02_pelerin", "Kapüşonlu pelerin al (10 altın).", s03,
          stats={"gold": -10}, flags=["pelerin_alindi"], gold=10),
        C("c02_maske", "Dar bir yüz bezi ve hasta maskesi al (6 altın).", s03,
          stats={"gold": -6, "health": 2}, flags=["maske_alindi"], gold=6),
        R("c02_pelerin_calma", "Tezgâhtar bakmazken pelerini çalmayı dene.", s03, [
            ("Tezgâhtar kolunu kapıp bağırıyor; nöbetçiler seni yere devirip tekmeliyor.", {"health": -18, "gold": -10}, ["pelerin_calindi_yakalandi", "nobetci_dikkat_cekti"]),
            ("Yakalanmıyorsun ama pelerin yırtılıyor; yarım parça elinde.", {"gold": -3}, ["nobetci_dikkat_cekti"]),
            ("Pelerin cebinde; kimse fark etmiyor.", {}, ["pelerin_calindi"]),
            ("Hem pelerin hem küçük bir kesecik elinde.", {"gold": 6}, ["pelerin_calindi"]),
            ("Tezgâhtar fark ediyor ama göz yumuyor: 'Bugün bedava, yarın bedel.'", {"fate_tokens": 1}, ["pelerin_calindi", "tezgahtar_borclu"]),
        ]),
        C("c02_sabe_indirimi", "Sabe'nin adını an; tezgâhtardan kervancı indirimi iste.", s03,
          stats={"gold": -4}, flags=["pelerin_alindi", "sabe_indirimi_kullanildi"], req=["sabe_dostu"], gold=4),
        C("c02_orwen_damga", "Karantina damgasını göster; temiz yolcu muamelesi gör.", s03,
          flags=["nobetciye_damga_gosterildi"], req=["karantina_damgasi_alindi"]),
        C("c02_kul_damgasi_sar", "Kül damgasını pelerinle gizle (bez hâlâ sarılıysa).", s03,
          flags=["kul_damgasi_gizlendi_sehirde"], req=["kul_damgasi_sarildi"]),
        C("c02_yuru", "Pelerin almadan sokaktan geç.", s03, flags=["ilan_duvarindan_gecildi"]),
    ]))

# ---------------------------------------------------------------- S03  (TİCARET 2: yemek/su + Pip)
scenes.append(scene(
    s03, "Altın Meydan", "altin_meydan", "yoldas_pip", "amb_meydan_gurultusu",
    [
        N("Altın Meydan, şehrin kalbi. Ortasında bakır bir tartı kulesi: her gün öğlen çalınan gonguyla altının o günkü fiyatını ilan ediyor. Etrafında yüzlerce tezgâh, loncaların renkli flamaları, kazan dumanı, çığlıklar, pazarlıklar. Kıtlık burada da var ama burada para konuşur ve para konuşunca açlık susar."),
        N("Su satan bir çocuk, ucuz çorba satan bir kadın, kuru et dizen iri yarı bir adam. Fiyat tahtalarında bir kuşak: su 10, sıcak yemek 12. Sırada beklerken kalabalığın içinden küçük bir gölge sana çarpıyor."),
        V("Pip", "Pardon, efendim! Çok pardon!"),
        N("Çocuk kıvrak bir hareketle senden uzaklaşıyor. Ama elinde yabancı olmayan bir şey parlıyor: kendi kesen."),
    ],
    [
        R("c03_pip_yakala", "Çocuğun peşinden koş ve kesenin hesabını sor.", s04, [
            ("Çocuk seni bir yük arabasının altına çekip kaybolur; arabacı sana bağırıp bir tekme savuruyor.", {"health": -10, "gold": -6}, ["pip_kacti"]),
            ("Kalabalıkta çocuğu kaybediyorsun; kese de gidiyor.", {"gold": -10}, ["pip_kacti"]),
            ("Çocuğun bileğini yakalıyorsun; keseyi geri veriyor, ama gözlerinde alay var.", {}, ["pip_tanisildi", "pip_yakalandi"]),
            ("Çocuğun kolunu bükmeden kesenin yarısını ve bir ipucunu alıyorsun.", {"gold": 4}, ["pip_tanisildi", "pip_yakalandi", "pip_ipucu_verdi"]),
            ("Çocuk, zarı cebinden fark edip gözlerini kocaman açıyor: 'Çatlak yüz! Sana bir iyilik borcum var.'", {"fate_tokens": 1, "gold": 6}, ["pip_tanisildi", "pip_yakalandi", "pip_zari_gordu", "pip_borclu"]),
        ]),
        C("c03_su", "Çocuktan değil, tezgâhtan su al (10 altın).", s04,
          stats={"gold": -10, "thirst": 34}, flags=["meydan_suyu_alindi"], gold=10),
        C("c03_yemek", "Sıcak yemek al (12 altın).", s04,
          stats={"gold": -12, "hunger": 32, "thirst": 6}, flags=["meydan_yemegi_alindi"], gold=12),
        C("c03_garrik_haber", "Garrik'in kızının sana verdiği adı sor; pazar yerinde onun izini ara.", s04,
          stats={"hunger": 8}, flags=["meydanda_garrik_izi_arandi"], req=["garrik_kizi_babasini_buldu"]),
        C("c03_pazarlik_et", "Etçiyle kuru et pazarlığı yap (8 altın).", s04,
          stats={"gold": -8, "hunger": 22}, flags=["meydan_eti_alindi"], gold=8),
        C("c03_pip_birak", "Çocuğu kovalama; kesenin kendi sorunu olmadığını düşün.", s04, stats={"gold": -3},
          flags=["pip_birakildi"]),
    ]))

# ---------------------------------------------------------------- S04  (BİLGİ SİMSARI)
scenes.append(scene(
    s04, "Bilgi Simsarı Orlu", "bilgi_simsari_odasi", "bilgi_simsari_orlu", "amb_simsar_odasi",
    [
        N("Meydanın arkasında, bir mum satıcısının dükkânının üstünde dar bir oda. Kapısında bir tabela yok; yalnızca kapının önünde sıralanmış on iki küçük çan: yabancı biri yaklaşırsa çalıyor. Çanlar sen girerken kendi kendine hiç çalmıyor."),
        N("İçeride bir masa, masanın başında altın çerçeveli gözlük takmış, yaşından büyük bir kadın: Bilgi Simsarı Orlu. Elinde bir defter, defterde şehrin yarısının sırrı."),
        V("Orlu", "Çatlak yüz, ha? Şehir seni konuşuyor. Bilgi satarım; fiyat bilginin ağırlığına göre, on beş altın baştan. Öğrenmek istediğin ne? Kendi yüzünün sahibi mi, yoksa seni kimin aradığı mı?"),
        V("Orlu", "Dikkat et: her bilgiyi bir bedel kovalar. Bazıları sadece altınla ödenir."),
    ],
    [
        C("c04_ikiz_bilgisi", "Sur üstündeki ikizin kim olduğunu sor (15 altın).", s05,
          stats={"gold": -15}, flags=["orlu_ikiz_bilgisi", "ikiz_ipucu_alindi"], gold=15),
        C("c04_murit_bilgisi", "Kül Müritleri'nin şehirdeki kamp yerini sor (15 altın).", s05,
          stats={"gold": -15}, flags=["orlu_murit_bilgisi", "murit_sehir_kampi_biliniyor"], gold=15),
        C("c04_lonca_bilgisi", "Lonca Kethüdası'nın seni neden aradığını sor (15 altın).", s05,
          stats={"gold": -15}, flags=["orlu_lonca_bilgisi"], gold=15),
        R("c04_pazarlik", "Orlu'yla fiyat üzerinde pazarlık et.", s05, [
            ("Orlu gözlüğünü çıkarıp sana uzun uzun bakıyor: 'Pazarlık eden, bedelini bilmez.' İki adamı seni kapının dışına atıyor.", {"health": -12, "gold": -8}, ["orlu_sinirlendi"]),
            ("Orlu kabul etmiyor; fiyatı iki katına çıkarıyor.", {"gold": -6}, ["orlu_sinirlendi"]),
            ("Fiyat aynı kalıyor; yarım bilgiyle yetinmen gerekiyor.", {}, ["orlu_yarim_bilgi"]),
            ("Orlu yarı fiyata bir ipucu veriyor.", {"gold": -7}, ["orlu_yarim_bilgi", "orlu_ikiz_bilgisi"]),
            ("Orlu zarı görüp gülümsüyor: 'Bu seferlik bedava; ama hesabım sonra kesilir.'", {"fate_tokens": 1}, ["orlu_ikiz_bilgisi", "orlu_murit_bilgisi", "orlu_borcu_var"]),
        ]),
        C("c04_sevra_haber", "Sevra'nın kız kardeşi hakkında kayıtlı bir şey var mı diye sor.", s05,
          stats={"hunger": -2}, flags=["orlu_sevra_kardesi_bilgisi"], req=["sevra_kardesi_sayfasi_bulundu"]),
        C("c04_defter_goster", "Kefe defterinden öğrendiğini söyle; Orlu'nun cevabını ölç.", s05,
          stats={"thirst": -2}, flags=["orlu_defter_biliyor"], req=["defter_okundu"]),
        C("c04_pip_notu", "Pip'in sana verdiği ipucunu Orlu'ya göster; karşılığında bir şey ver.", s05,
          stats={"thirst": 8}, flags=["orlu_pip_ipucu_dogruladi"], req=["pip_ipucu_verdi"]),
        C("c04_cik", "Hiçbir şey satın alma; teşekkür edip çık.", s05, flags=["orlu_atlandi"]),
    ]))

# ---------------------------------------------------------------- S05  (HAN ODASI: DİNLENME)
scenes.append(scene(
    s05, "Altın Kadeh Hanı", "altin_kadeh_hani", None, "amb_han_gece",
    [
        N("Altın Kadeh Hanı, şehrin tek yarı temiz yeri. Tavanında yüzlerce küçük pirinç kadeh sarkıyor ve her biri farklı bir tüccarın hatırası. Salon sıcak, pahalı ve gürültülü; tezgâhtaki kadının duruşunda hiçbir pazarlığa yer yok."),
        V("Hancı", "Oda on beş altın; sıcak yatak, yıkama kazanı, kahvaltı. Oda yoksa hol bir altın. Hol uykusunun nasıl bir şey olduğunu şimdiden söyleyeyim: uyuyamazsın."),
        N("Bir köşede, şapkasının altından seni izleyen bir adam var. Gözleri, ilanlardaki kapüşon gibi gölgede. İzliyor mu, yoksa sadece öyle mi sanıyorsun?"),
    ],
    [
        C("c05_oda", "Bir oda tut (15 altın); yıkan, ye, yat.", s06,
          stats={"gold": -15, "health": 24, "hunger": 16, "thirst": 14}, flags=["han_odasi_tutuldu", "han_dinlendi"], gold=15),
        C("c05_hol", "Hol'da bir köşe tut (1 altın).", s06,
          stats={"gold": -1, "health": 6}, flags=["han_holunda_yatildi"], gold=1),
        C("c05_dorn_notu", "Dorn'un adını söyle; hancıdan kaçakçı indirimi iste.", s06,
          stats={"gold": -8, "health": 22, "hunger": 14, "thirst": 12}, flags=["han_odasi_tutuldu", "han_dinlendi", "han_dorn_indirimi"],
          req=["dorn_dostu"], gold=8),
        C("c05_ilse_notu", "İlse'nin verdiği Kefe işaretini hancıya göster; Kefe misafirliği iste.", s06,
          stats={"health": 16, "hunger": 10, "thirst": 10}, flags=["han_kefe_misafiri", "han_dinlendi"], req=["ilse_dostu"]),
        R("c05_hol_uyku", "Hol'da kimseye görünmeden uyumayı dene.", s06, [
            ("Hol'da biri cebini yokluyor; kalkınca daha da yorgunsun.", {"health": -8, "gold": -5}, ["han_holunda_soyuldu"]),
            ("Uyumak mümkün değil; yarım saat sonra kalkıyorsun.", {"hunger": -3}, []),
            ("Kısa ve kırık bir uyku.", {"health": 6}, ["han_holunda_yatildi"]),
            ("Hancının kedisi yanına kıvrılıyor; sıcacık bir uyku.", {"health": 10}, ["han_holunda_yatildi", "han_kedisi"]),
            ("Rüyada sur tepesindeki figür sana bir kapı gösteriyor; uyandığında zar hafifçe ısınıyor.", {"health": 12, "fate_tokens": 1}, ["han_holunda_yatildi", "ruya_lonca_kapisi"]),
        ]),
        C("c05_golgedeki_adam", "Köşedeki adama yaklaşıp kim olduğunu sor.", s06,
          stats={"thirst": -2}, flags=["han_golgedeki_adamla_konusuldu"]),
        C("c05_gec", "Hiçbir şey satın alma; hana uğramadan yola devam et.", s06, flags=["han_atlandi"]),
    ]))

# ---------------------------------------------------------------- S06  (TİLSİM / SİLAH TÜCCARI)
scenes.append(scene(
    s06, "Tılsım Çarşısı", "tilsim_carsisi", "tilsim_tuccari_zehra", "amb_meydan_gurultusu",
    [
        N("Han'ın arkasında bakır çekiçlerin sürekli çınladığı dar bir çarşı: Tılsım Çarşısı. Duvarlarda asılı kemik tılsımlar, kuş pençesi kolyeler, ince kıvrık hançerler, bir koldaki zırh parçaları. Her biri 'şans', 'kader', 'korunma' sözleriyle satılıyor; hiçbirinin sahiden işe yaradığı kimse bilmiyor."),
        N("Çarşının en ucunda, kolları sarılı bir kadın tezgâhını sessizce düzenliyor. Her tılsımın yanında gümüş bir kart; her kartta bir isim ve bir uyarı."),
        V("Zehra", "Zehra. Şans satmam; olasılık satarım. Kader jetonu bozmak isteyen her gün gelir, ama jeton bozulmaz. Ancak tılsım jetona başka bir yüz verir. Fiyat on beş."),
        V("Zehra", "Hançer on iki, panzehir tılsımı on iki. Kemik zar seviyorsan söyle."),
    ],
    [
        C("c06_tilsim", "Kader Gözü tılsımı al (15 altın): bir Kader Jetonu kazandırır.", s07,
          stats={"gold": -15, "fate_tokens": 1}, flags=["kader_gozu_tilsimi_alindi"], gold=15),
        C("c06_hancer", "Kıvrık bir hançer al (12 altın).", s07,
          stats={"gold": -12}, flags=["hancer_alindi"], gold=12),
        C("c06_panzehir", "Panzehir tılsımı al (12 altın).", s07,
          stats={"gold": -12, "health": 8}, flags=["panzehir_tilsimi_alindi"], gold=12),
        R("c06_pazarlik", "Zehra'yla tılsım fiyatında pazarlık et.", s07, [
            ("Zehra, tezgâhtaki kartlardan birini yırtıp önüne atıyor: 'Kartıma güvenmeyenle iş yapmam.' Dışarı atılıyorsun.", {"health": -6}, ["zehra_sinirlendi"]),
            ("Zehra sessizce başını iki yana sallıyor.", {}, []),
            ("Fiyat on iki altına iniyor.", {"gold": -12, "fate_tokens": 1}, ["kader_gozu_tilsimi_alindi"]),
            ("Zehra iki tılsımı birlikte yirmi altına veriyor.", {"gold": -20, "fate_tokens": 1, "health": 8}, ["kader_gozu_tilsimi_alindi", "panzehir_tilsimi_alindi"]),
            ("Zehra zarı görüp tılsımı elinden alıyor: 'Bu senin hakkın.' Ücretsiz.", {"fate_tokens": 1, "health": 6}, ["kader_gozu_tilsimi_alindi", "zehra_zari_gordu", "zehra_dostu"]),
        ]),
        C("c06_tespih", "Sevra'nın tespih parçasını Zehra'ya göster; ne dediğini dinle.", s07,
          stats={"thirst": -2}, flags=["zehra_tespihi_inceledi", "zehra_kemik_bilgisi"], req=["tespih_parcasi_alindi"]),
        C("c06_kefe_feneri", "Kefe fenerini göster; Zehra'nın tepkisini ölç.", s07,
          stats={"thirst": -2}, flags=["zehra_kefe_feneri_gordu"], req=["kefe_feneri_alindi"]),
        C("c06_vesk_kemik", "Vesk'in verdiği kemik zar parçasını incelet.", s07,
          stats={"hunger": -2}, flags=["zehra_murit_kemigi_inceledi"], req=["murit_kemik_parcasi"]),
        C("c06_gec", "Hiçbir şey almadan çarşıdan geç.", s07, flags=["tilsim_carsisi_atlandi"]),
    ]))

# ---------------------------------------------------------------- S07  (YERALTI KAPISI + DARYA)
scenes.append(scene(
    s07, "Yeraltı Kapısı", "yeralti_kapisi", "yoldas_darya", "amb_yeralti_fisilti",
    [
        N("Çarşının en dar yerinde, balıkçı ağlarıyla örtülü bir kapı. Üstünde yalnızca bir terazi işareti kazınmış ve altında bir zar: Kader Masaları'nın girişi. İçeriden bir gürültü, kahkaha, çığlık, taşa çarpan zar sesi geliyor."),
        N("Kapının önünde yüksek bir tabureye oturmuş bir kadın bıçağını bileyleyip duruyor: uzun boylu, çenesinde bir yara izi, yüzünde sıkıntılı bir sakinlik. Alnındaki kırmızı kuşak bir paralı asker işareti."),
        V("Darya", "Giriş on altın. Altın yoksa isim ver; isim varsa yeterli. Mahzende dövüş yok; burada sadece zar konuşur. Ama kim yüzüne bakıp yalan söylerse, bıçağım ondan önce konuşur."),
        V("Darya", "Ve evet, o ilanı gördüm. Altınla ilgilenmiyorum; yalnızca düzenle."),
    ],
    [
        C("c07_giris", "Giriş ücretini öde (10 altın).", s08,
          stats={"gold": -10}, flags=["yeralti_girildi"], gold=10),
        C("c07_dorn_isareti", "Dorn'un bakır halkalı işaretini göster; ücretsiz gir.", s08,
          stats={"thirst": 4}, flags=["yeralti_girildi", "darya_dorn_isareti"], req=["dorn_dostu"]),
        C("c07_orlu_ismi", "Orlu'nun adını fısılda; giriş ücretini ona yazdır.", s08,
          flags=["yeralti_girildi", "darya_orlu_ismi"], req=["orlu_borcu_var"]),
        C("c07_sabe_notu", "Sabe'nin kervan notunu göster; kervancı olarak gir.", s08,
          flags=["yeralti_girildi", "darya_sabe_notu"], req=["sabe_dostu"]),
        R("c07_darya_ikna", "Darya'yı sözle ikna et; ücreti geç.", s08, [
            ("Darya bıçağını bir an boynuna yaklaştırıyor: 'İhtiyar bir sahtekâr.' İtiliyorsun.", {"health": -14, "gold": -5}, ["darya_sinirlendi"]),
            ("Darya omuz silkiyor: 'Fiyat fiyattır.'", {}, []),
            ("Darya, sözlerinden hoşlanıyor; ücret yarıya iniyor.", {"gold": -5}, ["yeralti_girildi", "darya_ilgi"]),
            ("Darya kapıyı sana açıyor: 'İçeri.'", {}, ["yeralti_girildi", "darya_ilgi"]),
            ("Darya zarı gördüğünde bir an gözleri doluyor: 'Babam da böyle bir zar taşırdı.' Kapı ücretsiz açılıyor.", {"fate_tokens": 1}, ["yeralti_girildi", "darya_ilgi", "darya_zari_gordu"]),
        ]),
        C("c07_darya_sor", "Darya'yla sohbet et; kim olduğunu ve neden bu kapıda durduğunu sor.", s08,
          stats={"hunger": -2}, flags=["darya_hikayesi_dinlendi"], gold=0),
        C("c07_gec", "Kapıdan girmeden uzaklaş.", s08, flags=["yeralti_kapisi_atlandi"]),
    ]))

# ---------------------------------------------------------------- S08  (KADER MASASI)
scenes.append(scene(
    s08, "Kader Masası", "kader_masasi_salonu", "yoldas_marn", "amb_zar_masasi",
    [
        N("Merdiven iniyor, iniyor ve bir yerde şehrin altındaki devasa bir mahzene açılıyor. Burada gün ışığı yok; yalnızca yüzlerce yağ kandili ve dumanlı havada asılı pirinç terazi. Her masada farklı bir oyun: kemik zar, çift zar, kart ve ortada, ağır, kara taş bir masa: Kader Masası."),
        N("Kader Masası'nda dönen zarın otuz altı yüzü var. Masanın başındaki krupiyer, her atıştan sonra bir söz söylüyor: 'Kader sana güler ya da ağlar.' Masanın etrafındaki oyuncular, titreyen ellerle altınlarını itiyor."),
        N("Masanın bir ucunda, ceketi yarı yırtık, gözlüklü, parmakları mürekkep lekeli bir adam bir torba altını iki eliyle sıkıyor. Yanına oturanlar ona 'Marn' diyor. Her atıştan önce bir hesap tutuyor gibi dudakları kıpırdıyor."),
        V("Marn", "Olasılık hesaplarım yanlış değil; yalnızca zar benimle aynı fikirde değil."),
    ],
    [
        R("c08_bahis_10", "Küçük bir bahis oyna: 10 altın.", s09, [
            ("Zar, krupiyerin elinde şüpheli bir sesle yuvarlanıyor; kaybediyorsun ve itiraz edince bir adam seni kolundan yakalıyor.", {"health": -10}, ["masada_kaybedildi", "masada_hile_suphesi"]),
            ("Zar altını yutuyor.", {}, ["masada_kaybedildi"]),
            ("Bahsini geri alıyorsun.", {"gold": 10}, []),
            ("Bahis tutuyor: kazancın ikiye katlanıyor.", {"gold": 20}, ["masada_kazanildi"]),
            ("Zar parlayarak yuvarlanıp otuz altıda duruyor; masada çığlıklar yükseliyor.", {"gold": 40, "fate_tokens": 1}, ["masada_kazanildi", "masada_ates_gecesi"]),
        ], pre={"gold": -10}, gold=10),
        R("c08_bahis_25", "Orta bahis oyna: 25 altın.", s09, [
            ("Zar sana ağlıyor; bahis gidiyor ve krupiyer kıkırdıyor.", {"health": -8}, ["masada_kaybedildi", "masada_agir_kayip"]),
            ("Zar altını yutuyor.", {}, ["masada_kaybedildi"]),
            ("Bahsini geri alıyorsun.", {"gold": 25}, []),
            ("Bahis tutuyor; masa seni alkışlıyor.", {"gold": 50}, ["masada_kazanildi"]),
            ("Kader sana gülüyor: otuz altı, dört kat bahis.", {"gold": 100, "fate_tokens": 1}, ["masada_kazanildi", "masada_ates_gecesi"]),
        ], pre={"gold": -25}, gold=25),
        R("c08_kader_zari", "Kader Zarı'nı masaya koy; riski tamamen kadere bırak.", s09, [
            ("Zar masada patlayıcı bir ışıkla yuvarlanıyor; masanın başındaki taş çatlıyor. Muhafızlar seni sudan çıkarır gibi çekip alıyor.", {"health": -20, "gold": -15}, ["zar_masada_oynadi", "masada_ates_gecesi", "masa_catladi"]),
            ("Zar masada hiçbir şey yapmıyor; krupiyer kaşını kaldırıyor.", {"hunger": -3}, ["zar_masada_oynadi"]),
            ("Zar tuhaf bir ses çıkarıyor; krupiyer elini bırakıyor.", {"gold": 6}, ["zar_masada_oynadi"]),
            ("Zar parlıyor; masadaki herkes bir an sessizleşiyor ve bahsin altın yağmuruna dönüşüyor.", {"gold": 25, "fate_tokens": 1}, ["zar_masada_oynadi", "masada_kazanildi"]),
            ("Zar, çatlak yüzünü gösteriyor; masa titriyor. Krupiyer dizlerinin üstüne çöküp 'Taş seni seçti' diyor ve bahsini ikiye katlıyor.", {"gold": 50, "fate_tokens": 2}, ["zar_masada_oynadi", "masada_kazanildi", "tas_masa_secti"]),
        ]),
        C("c08_marn_borcu", "Marn'ın masadaki borcunu ödemesine yardım et (20 altın).", s09,
          stats={"gold": -20}, flags=["marn_borcu_odendi", "marn_tanisildi"], gold=20),
        C("c08_marn_dinle", "Marn'la konuş; olasılık hesaplarını dinle.", s09,
          stats={"hunger": -2}, flags=["marn_tanisildi", "marn_hesabi_dinlendi"]),
        C("c08_defter_marn", "Kefe defterindeki 35 adı Marn'a göster; hesabı yapmasını iste.", s09,
          stats={"hunger": -2}, flags=["marn_tanisildi", "marn_defter_hesabi"], req=["defter_okundu"]),
        C("c08_izle", "Masaya girmeden bir süre oyunu izle.", s09, stats={"thirst": -3}, flags=["masa_izlendi"]),
    ]))

# ---------------------------------------------------------------- S09
scenes.append(scene(
    s09, "Kumar Sonrası Sokak", "kumar_sonrasi_sokak", None, "amb_sokak_gece",
    [
        N("Mahzenin merdiveni seni geceye çıkarıyor. Şehir şimdi başka bir yüz takmış: fenerler, yarı karanlık sokaklar, köşelerde fısıldaşan gölgeler. Sırtında altınların sıcağı, ya da yokluğu."),
        N("Arkandan hafif ayak sesleri geliyor. Bu kez kendi adımların değil; iki üç farklı yürüyüş. Duvarda kül kokulu bir terazi işareti, yeni çizilmiş."),
        V("Kendi Sesin", "Dön. Sakın koşma. Koşan, avdır."),
        N("Sokağın sonunda gri bir kapüşon belirip kayboluyor: Kül Müritleri. Şehirde kamp kurmuşlar; çatlak yüzün izini bu gece sürüyorlar."),
    ],
    [
        R("c09_pusu_karsila", "Sokağın ortasında durup izleyenlere karşı koy.", s10, [
            ("Üç mürit birden saldırıyor; bir kemik uçlu hançer omzunu yırtıyor. Kaçarak kurtuluyorsun.", {"health": -22}, ["sokakta_muritlerle_dovusuldu", "kul_damgasi_yendi_sehirde"]),
            ("Dövüşte alt oluyorsun; kemik kolun sızlıyor, kaçıyorsun.", {"health": -10}, ["sokakta_muritlerle_dovusuldu"]),
            ("Dövüş eşit; müritler çekiliyor.", {"health": -4}, ["sokakta_muritlerle_dovusuldu"]),
            ("Bir mürit hançerini düşürüyor; onu alıp kaçıyorsun.", {"gold": 6}, ["sokakta_muritlerle_dovusuldu", "murit_hanceri_alindi"]),
            ("Zar elinde parlıyor; müritler diz çöküp geri çekiliyor.", {"fate_tokens": 1}, ["sokakta_muritlerle_dovusuldu", "sokakta_zar_parladi"]),
        ]),
        R("c09_kac", "Çatıların ve ara sokakların arasından kaç.", s10, [
            ("Çürük bir çatı çöküyor; sokağa düşüp yaralanıyorsun.", {"health": -16}, ["sokakta_kovalandi"]),
            ("Kaçıyorsun ama bir müritle burun buruna geliyorsun.", {"health": -6, "hunger": -3}, ["sokakta_kovalandi"]),
            ("Kaçış başarılı; yorgun ve nefes nefese.", {"hunger": -4, "thirst": -3}, []),
            ("Ara sokakta saklı bir çuval erzak buluyorsun.", {"hunger": 12}, ["sokak_erzagi_bulundu"]),
            ("Bir bacadan inen çocuk elini uzatıp seni çatıdan çekiyor; Pip.", {"fate_tokens": 1}, ["pip_kurtardi", "pip_tanisildi"]),
        ]),
        C("c09_pip_yardim", "Pip'e borcunu hatırlat; kaçış sokağını göstermesini iste.", s10,
          stats={"hunger": 6}, flags=["pip_kurtardi"], req=["pip_borclu"]),
        C("c09_pelerin", "Pelerinle yüzünü ört; kalabalığa gir.", s10,
          stats={"health": 2}, flags=["sokakta_pelerinle_gecildi"], req=["pelerin_alindi"]),
        C("c09_kefe_isareti", "Kefe işaretçisinin seni yönlendirdiği sokağa gir.", s10,
          stats={"health": 3}, flags=["sokakta_kefe_yardimi"], req=["kefe_isaretcisi_sehirde"]),
        C("c09_hancer", "Aldığın hançeri çek; kimseyle uğraşmadan yürü.", s10,
          stats={"hunger": -2}, flags=["sokakta_hancer_cekildi"], req=["hancer_alindi"]),
        C("c09_yuru", "Sakince yürümeye devam et; sakin görünmek en büyük kalkan.", s10,
          stats={"hunger": -3, "thirst": -3}, flags=["sokakta_sakin_yurundu"]),
    ]))

# ---------------------------------------------------------------- S10  (YOLDAŞ SEÇİMİ)
scenes.append(scene(
    s10, "Yoldaş Adayları", "han_avlusu", None, "amb_han_gece",
    [
        N("Han'ın avlusunda bir fener yanıyor. Soğuk, gri bir gece; yolculuğun geri kalanında yalnız yürümek hem zor hem tehlikeli. Avlunun üç köşesinde üç ayrı gölge sana yaklaşmak için bekliyor."),
        N("Birincisi uzun boylu, kırmızı kuşaklı Darya: kapıdaki paralı asker. Kılıcını yere bırakmış, bakışlarını kaçırmıyor. İkincisi küçük, kıvrak Pip: çocuk hırsız, bir ayağı duvarda. Üçüncüsü gözlüklü Marn: mürekkep lekeli parmaklarıyla bir deftere hesap tutuyor."),
        V("Darya", "Kılıcım kiralık; ama bu kez yüzüne bakınca fiyatı unuttum."),
        V("Pip", "Ben ucuzum. Ama ben ucuz yanıldığım kadar pahalı doğru söylerim."),
        V("Marn", "Hesapladım: tek başına yedi günden fazla yaşama olasılığın yüzde on bir. Benimle on dokuz."),
        N("Yalnızca bir yoldaşa yer var: yolculuk ve zar, ikili bir yük taşımaz. Seç."),
    ],
    [
        C("c10_darya_tut", "Darya'yı kirala (25 altın): kılıcı ve gözü sağlam.", s11,
          stats={"gold": -25, "health": 6}, flags=["yoldas_darya", "yoldas_secildi"], gold=25),
        C("c10_darya_ilgi", "Darya'nın sana duyduğu ilgiyi kullan; ücret almadan gelmesini iste.", s11,
          stats={"health": 6}, flags=["yoldas_darya", "yoldas_secildi", "darya_ucretsiz"], req=["darya_ilgi"]),
        C("c10_pip_tut", "Pip'i yanına al (8 altın: 'aylığı').", s11,
          stats={"gold": -8}, flags=["yoldas_pip", "yoldas_secildi"], gold=8),
        C("c10_pip_borc", "Pip'in sana olan borcunu yoldaşlıkla öde.", s11,
          stats={"gold": 6}, flags=["yoldas_pip", "yoldas_secildi", "pip_ucretsiz"], req=["pip_borclu"]),
        C("c10_marn_tut", "Marn'ı yanına al (10 altın: hesap defteri ve mürekkep).", s11,
          stats={"gold": -10, "fate_tokens": 1}, flags=["yoldas_marn", "yoldas_secildi"], gold=10),
        C("c10_marn_borc", "Marn'a borcunu ödediğin için yoldaşlığını iste.", s11,
          stats={"fate_tokens": 1}, flags=["yoldas_marn", "yoldas_secildi", "marn_ucretsiz"], req=["marn_borcu_odendi"]),
        R("c10_ikna_darya", "Darya'yı fiyatı konuşmadan ikna et.", s11, [
            ("Darya hiç tereddüt etmeden bıçağını boynuna dayıyor: 'Kimseye ait değilim.'", {"health": -12}, ["darya_sinirlendi"]),
            ("Darya iki yana başını sallıyor ve gözlerini kaçırıyor.", {}, []),
            ("Darya yarı fiyata geliyor.", {"gold": -12, "health": 6}, ["yoldas_darya", "yoldas_secildi"]),
            ("Darya kendiliğinden yanına geliyor.", {"health": 8}, ["yoldas_darya", "yoldas_secildi", "darya_ucretsiz"]),
            ("Darya zarın çatlak yüzünü görüp dizlerinin üstüne çöküyor: 'Babam sizi yıllarca aradı.'", {"health": 10, "fate_tokens": 1}, ["yoldas_darya", "yoldas_secildi", "darya_ucretsiz", "darya_zari_gordu"]),
        ]),
        C("c10_yalniz", "Hiçbirini seçme; yalnız yürü.", s11,
          stats={"hunger": -2}, flags=["yalniz_yolcu", "yoldas_secilmedi"]),
    ]))

# ---------------------------------------------------------------- S11  (LONCA KETHÜDASI)
scenes.append(scene(
    s11, "Lonca Kethüdası", "lonca_salonu", "lonca_kethudasi_vael", "amb_lonca_salonu",
    [
        N("Ertesi sabah, bir haberci sana bir davetiye bırakıyor: altın kenarlı, mührü terazili. Kervan Kavşağı Tüccar Loncası'nın salonu: yüksek tavan, kırmızı halılar, duvarlarda her şehrin altın damgası. Salonun başında geniş bir koltukta oturan, parmaklarında yüzük yerine tartı ağırlıkları takan bir adam: Lonca Kethüdası Vael."),
        V("Vael", "Çatlak yüz. Bu şehirde ismin altından daha ağır. Kül Müritleri seni ölü istiyor. Ben canlı isterim, çünkü canlı biri hem pahalıdır hem de çalıştırılır."),
        V("Vael", "Teklifim basit: Loncanın mahzeninde bir şey var. Zar'a ait bir şey. Mahzene yalnız loncanın açabileceği bir kapıdan inilir. Karşılığında Müritler'e karşı korunma, bir kese altın ve en iyi han odası. Ne dersin?"),
        N("Arkasındaki duvarda, sur üstündeki figürün çizilmiş hâli: senin yüzün. Resmin altındaki yazı: 'Birinci.'"),
    ],
    [
        C("c11_kabul", "Teklifi kabul et (20 altın peşin).", s12,
          stats={"gold": 20, "hunger": -2}, flags=["lonca_anlasmasi", "lonca_himayesi"]),
        R("c11_pazarlik", "Teklifte pazarlık et; daha fazla altın ve gerçek bir bilgi iste.", s12, [
            ("Vael'in bakışı donuyor. Muhafızlar seni sertçe tutup geri itiyor.", {"health": -14}, ["vael_sinirlendi"]),
            ("Vael kısa bir sessizlikten sonra teklifi değiştirmiyor.", {"hunger": -3}, ["lonca_anlasmasi"]),
            ("Vael on beş altın ekliyor.", {"gold": 15}, ["lonca_anlasmasi", "lonca_himayesi"]),
            ("Vael yirmi beş altın ve bir ipucu veriyor.", {"gold": 25}, ["lonca_anlasmasi", "lonca_himayesi", "vael_ipucu_verdi"]),
            ("Vael zarı gördüğünde nefesini tutuyor: 'Sen gerçekten o musun?' Teklifi iki katına çıkarıyor.", {"gold": 40, "fate_tokens": 1}, ["lonca_anlasmasi", "lonca_himayesi", "vael_zari_gordu"]),
        ]),
        C("c11_reddet", "Teklifi reddet; kimseye ait olmadığını söyle.", s12,
          stats={"health": -4}, flags=["lonca_reddedildi", "vael_dikkat_cekti"]),
        C("c11_resim", "Duvardaki resmin kim olduğunu sor.", s12,
          stats={"hunger": -2}, flags=["vael_resim_sorusu", "birinci_yazisi_okundu"]),
        C("c11_darya", "Yoldaşın Darya'yı öne sür; Vael'in muhafızlarını ölçmesine izin ver.", s12,
          stats={"hunger": -2}, flags=["vael_darya_ile_tanisti"], req=["yoldas_darya"]),
        C("c11_pip", "Yoldaşın Pip'e Vael'in cebini yoklamasını işaret et.", s12,
          stats={"gold": 6}, flags=["pip_vael_cebini_yokladi"], req=["yoldas_pip"]),
        C("c11_marn", "Yoldaşın Marn'dan Vael'in sözlerini olasılıkla ölçmesini iste.", s12,
          stats={"hunger": -2}, flags=["marn_vael_hesabi", "vael_yalan_suphesi"], req=["yoldas_marn"]),
        C("c11_murit_bilgisi", "Müritlerin şehirdeki kampını bildiğini söyle; Vael'e karşı koz olarak kullan.", s12,
          stats={"hunger": -2}, flags=["vael_murit_kampi_kozu"], req=["orlu_murit_bilgisi"]),
        C("c11_vesk", "Vesk'in seni gördüğünü ve zarı sahte sandığını söyle.", s12,
          stats={"hunger": -2}, flags=["vael_vesk_bilgisi"], req=["vesk_zar_sahte_saniyor"]),
    ]))

# ---------------------------------------------------------------- S12  (AMBAR BASKINI)
scenes.append(scene(
    s12, "Ambar Baskını", "lonca_ambari", None, "amb_ambar_ruzgar",
    [
        N("Loncanın bir ambarına gece sızman isteniyor. Ya da öyle sanıyorsun. Ambarın dışında Vael'in iki muhafızı; içinde, kasalar dolusu kıtlık fiyatıyla satılacak un, tuz ve kurutulmuş et. Vael sana yük taşıtırken kendi cebini dolduruyor."),
        N("Ama ambarda fark ediyorsun: gri kül kokusu. Müritler de burada. Bir kasanın arkasında kül boyalı iki figür kasaların altına küçük bir terazi işareti çiziyor. Vael ile Müritler çalışıyor mu, yoksa yalnızca aynı ambarda mı?"),
        V("Kendi Sesin", "Seçeceğin her seçim sana bir düşman, bir dost kazandıracak. Ama bu kez en tehlikelisi, kimin kimin için çalıştığını anlamak."),
    ],
    [
        R("c12_gizlice", "Gölgeden sızıp Müritlerin ne yaptığına yaklaş.", s13, [
            ("Bir kasa devriliyor; müritler seni görüyor. Hançerle sırtını yırtıp kaçıyorsun.", {"health": -22}, ["ambarda_yakalandi", "kul_damgasi_yendi_sehirde"]),
            ("Yakalanmıyorsun ama bir fıçı unun içine düşüyor ve yorgunluktan nefes nefese kalıyorsun.", {"hunger": -4, "thirst": -3}, ["ambarda_dikkat_cekti"]),
            ("Müritlerin işaret çizdiğini görüyorsun: bir terazi ve yedi çentik.", {}, ["murit_ambar_isareti"]),
            ("Müritler ile Vael'in adamı arasında kısa bir konuşma duyuyorsun: 'Yedinci günde, kapı.'", {"fate_tokens": 1}, ["murit_ambar_isareti", "vael_murit_baglantisi"]),
            ("Müritlerin cebinden düşen bir sipariş defteri buluyorsun: Vael'in mührüyle.", {"gold": 10, "fate_tokens": 1}, ["murit_ambar_isareti", "vael_murit_baglantisi", "murit_defteri_bulundu"]),
        ]),
        R("c12_erzak_calma", "Kasalardan erzak çal; sonra kaçış yolu bul.", s13, [
            ("Muhafızlar seni yakalayıp dövüyor.", {"health": -20, "gold": -8}, ["ambarda_yakalandi", "lonca_dikkat_cekti"]),
            ("Hiçbir şey alamadan geri çekiliyorsun.", {"hunger": -3}, []),
            ("Yarım çuval un ve kuru et sırtında.", {"hunger": 14}, ["ambardan_erzak_calindi"]),
            ("Bir çuval tuz ve et alıp sorunsuz çıkıyorsun.", {"hunger": 22, "thirst": -3}, ["ambardan_erzak_calindi"]),
            ("Kasanın gizli bölmesinde altın dolu bir kese buluyorsun.", {"hunger": 18, "gold": 20}, ["ambardan_erzak_calindi", "ambar_kesesi_bulundu"]),
        ]),
        C("c12_darya_savas", "Darya'ya muhafızları oyalamasını söyle.", s13,
          stats={"health": 3}, flags=["ambarda_darya_oyaladi"], req=["yoldas_darya"]),
        C("c12_pip_kasa", "Pip'e kasa kilitlerini açtır.", s13,
          stats={"hunger": 16, "gold": 8}, flags=["ambarda_pip_kilit_acti", "ambardan_erzak_calindi"], req=["yoldas_pip"]),
        C("c12_marn_defter", "Marn'a ambar kayıtlarını okutup hesap yaptır.", s13,
          stats={"hunger": -2}, flags=["ambarda_marn_kayit_okudu", "vael_murit_baglantisi"], req=["yoldas_marn"]),
        C("c12_matara", "Temiz matarandan kana kana su iç; sonra sessizce çık.", s13,
          stats={"thirst": 16}, flags=["ambarda_su_icildi"], req=["temiz_su_matarasi_alindi"]),
        C("c12_vael_ihbar", "Vael'in muhafızlarına Müritler'i ihbar et; kendini aklamaya çalış.", s13,
          stats={"hunger": -2}, flags=["murit_vael_muhafizlara_ihbar"]),
        C("c12_geri", "Hiçbir şeye dokunmadan ambardan geri çekil.", s13, flags=["ambardan_geri_cekildi"]),
    ]))

# ---------------------------------------------------------------- S13  (MAHZEN YOLU — hepsi S14'e)
scenes.append(scene(
    s13, "Mahzen Yolu", "lonca_mahzeni_yolu", None, "amb_mahzen_damla",
    [
        N("Lonca Salonu'nun arkasında bir taş merdiven, aşağıya iniyor. Basamaklar nemli, korkuluklar kemik beyazı; duvarlarda lonca damgaları sırayla küçülüp küçülüp bir noktaya kadar iniyor. Mahzen yolu."),
        N("Merdivenin başında bir muhafız seni sorguluyor: 'Davetiye. Yoksa isim.' Arkanda Kervan Kavşağı'nın sesleri yavaş yavaş çekiliyor; havada çürümüş tahıl ve eski kağıt kokusu."),
        V("Kendi Sesin", "Burada ayak seslerim yok. Sadece seninkiler. İlk kez yalnız yürüyeceksin."),
        N("Aşağıda bir kapı, kapının ardında bir şey seni bekliyor. Son bir hazırlık fırsatın var."),
    ],
    [
        C("c13_erzak", "Mahzen kapısındaki satıcıdan son erzağı al (12 altın).", NEXT_CHAPTER_SCENE,
          stats={"gold": -12, "hunger": 26, "thirst": 14}, flags=["mahzen_son_erzak_alindi"], gold=12),
        C("c13_lonca_muhru", "Vael'in mührünü göster; mahzen kapısı açılsın.", NEXT_CHAPTER_SCENE,
          stats={"health": 3}, flags=["mahzene_lonca_muhruyle_inildi"], req=["lonca_anlasmasi"]),
        R("c13_gizli_gecit", "Lonca muhafızının dikkatini dağıtıp yan geçitten in.", NEXT_CHAPTER_SCENE, [
            ("Merdivenden yuvarlanıp yarı baygın biçimde mahzen kapısına varıyorsun.", {"health": -20}, ["mahzene_yan_gecitle_inildi", "mahzene_yaralandi"]),
            ("Yan geçit dar ve kaygan; yorgun bir şekilde inip nefes nefese kalıyorsun.", {"hunger": -4, "thirst": -3}, ["mahzene_yan_gecitle_inildi"]),
            ("Sorunsuz iniyorsun.", {}, ["mahzene_yan_gecitle_inildi"]),
            ("Gizli geçitte bir erzak çuvalı bulup alıyorsun.", {"hunger": 14}, ["mahzene_yan_gecitle_inildi", "mahzen_gecidinde_erzak"]),
            ("Yan geçitte eski bir Kefe işareti buluyorsun; arkasında bir parşömen ve altın.", {"hunger": 8, "gold": 12, "fate_tokens": 1}, ["mahzene_yan_gecitle_inildi", "mahzen_kefe_isareti"]),
        ]),
        C("c13_darya_on", "Darya'yı öne gönder; muhafızı yumuşatsın.", NEXT_CHAPTER_SCENE,
          stats={"health": 4}, flags=["mahzene_darya_ile_inildi"], req=["yoldas_darya"]),
        C("c13_pip_anahtar", "Pip'e mahzen kapısının kilidini yoklat.", NEXT_CHAPTER_SCENE,
          stats={"gold": 6}, flags=["mahzene_pip_ile_inildi"], req=["yoldas_pip"]),
        C("c13_marn_dil", "Marn'dan mahzen kapısındaki kazıyı okumasını iste.", NEXT_CHAPTER_SCENE,
          stats={"fate_tokens": 1}, flags=["mahzene_marn_ile_inildi"], req=["yoldas_marn"]),
        C("c13_in", "Doğrudan merdivenden aşağı in.", NEXT_CHAPTER_SCENE,
          stats={"thirst": -2}, flags=["mahzene_dogrudan_inildi"]),
    ]))

# ================================================================ 2. YARI (S14-S25)
DAY4_ENTRY = "d4_s01_fisilti_korusu"
s15 = "d3_s15_gizli_arsiv"
s16 = "d3_s16_zar_sahipleri_dosyasi"
s17 = "d3_s17_mahzen_tuzagi"
s18 = "d3_s18_vaelin_gizli_odasi"
s19 = "d3_s19_kul_muritleri_baskini"
s20 = "d3_s20_yanan_sokaklar"
s21 = "d3_s21_kanalizasyon_girisi"
s22 = "d3_s22_gizli_tunel"
s23 = "d3_s23_tunelin_kuru_odasi"
s24 = "d3_s24_orman_siniri_yolu"
s25 = "d3_s25_fisilti_korusu_siniri"

# ---------------------------------------------------------------- S14
scenes.append(scene(
    NEXT_CHAPTER_SCENE, "Lonca Mahzeni", "lonca_mahzeni", None, "amb_mahzen_damla",
    [
        N("Merdivenin dibinde yuvarlak, tavanı kemerli kocaman bir oda açılıyor: Lonca Mahzeni. Duvarlar boyunca demir kasalar, tahıl çuvalları, altın sandıkları; ortada, ayakta duran bir tartı kadar yüksek bir kapı. Kapının üstünde kemik oyması bir yazı: ARŞİV."),
        N("Kapının iki yanında iki muhafız, hiç kıpırdamadan duruyor. Gözleri açık ama bakmıyorlar; sanki yüzlerinin arkasında bir yerde başka biri izliyor. Kapının demirine kazınmış terazi, senin avucundaki şekle çok benziyor."),
        V("Kendi Sesin", "Burası, aşağı indiğin ilk yer. Yukarıda kimse seni duymaz. Ama aşağıda her şey seni duyar."),
        N("Kapı kilitli. Üç farklı kilit: altın, kemik ve ses."),
    ],
    [
        C("c14_lonca_muhru", "Vael'in mührünü göster; kapı açılsın.", s15,
          stats={"health": 3}, flags=["arsive_lonca_muhruyle_girildi"], req=["lonca_anlasmasi"]),
        C("c14_kule_anahtari", "Avucundaki kule anahtarı izini ses kilidine dokundur.", s15,
          stats={"health": 3}, flags=["arsive_anahtar_izle_girildi"], req=["kule_anahtari_kapagi_acti"]),
        C("c14_kefe_isareti", "Mahzen yan geçidinde bulduğun Kefe işaretini kemik kilide bastır.", s15,
          stats={"thirst": -2}, flags=["arsive_kefe_isaretiyle_girildi"], req=["mahzen_kefe_isareti"]),
        C("c14_pip_kilit", "Pip'e altın ve kemik kilitleri açtır.", s15,
          stats={"gold": 6}, flags=["arsive_pip_ile_girildi"], req=["yoldas_pip"]),
        C("c14_darya_kapi", "Darya'dan muhafızları oyalamasını iste.", s15,
          stats={"health": 3}, flags=["arsive_darya_ile_girildi"], req=["yoldas_darya"]),
        C("c14_marn_kazi", "Marn'dan kapıdaki ses kilidinin kazısını çözmesini iste.", s15,
          stats={"fate_tokens": 1}, flags=["arsive_marn_ile_girildi"], req=["yoldas_marn"]),
        R("c14_kilidi_ac", "Üç kilidi kendi başına açmayı dene.", s15, [
            ("Kilidin tuzağı elini sıkıştırıyor; kemikler çatırdıyor. Muhafızlar tek hareketle seni geriye itiyor.", {"health": -20}, ["arsiv_kilidinde_yaralandi", "lonca_dikkat_cekti"]),
            ("Kilitler karışıyor; bir saat boşuna uğraşıyorsun.", {"hunger": -4, "thirst": -3}, []),
            ("Altın kilit açılıyor, kemik kilit açılıyor; ses kilidinde yalnızca kendi sesini söylüyorsun.", {}, ["arsive_kendi_sesinle_girildi"]),
            ("Üç kilit birden açılıyor; kapı sessizce kayıyor.", {"hunger": -2}, ["arsive_kendi_sesinle_girildi"]),
            ("Ses kilidi, zarın çarpmasıyla açılıyor; muhafızlar gözlerini kapatıp seni geçiriyor.", {"fate_tokens": 1}, ["arsive_kendi_sesinle_girildi", "arsiv_zarla_acildi"]),
        ]),
        C("c14_yumrukla", "Kapıya yumrukla; muhafızların dikkatini çek ve onları konuştur.", s15,
          stats={"health": -3}, flags=["arsive_muhafizla_pazarlik"]),
    ]))

# ---------------------------------------------------------------- S15
scenes.append(scene(
    s15, "Gizli Arşiv", "gizli_arsiv", "arsivci_lenor", "amb_arsiv_sessizlik",
    [
        N("Kapının ardında uçsuz bucaksız bir raf ormanı: yüksek, dar koridorlar; her rafta deri ciltli defterler, kemik kutularda parşömenler, yağ lambası ışığında yanan kâğıt kokusu. Burası, Kervan Kavşağı'nın değil, Drakmor'un hafızası."),
        N("Rafların arasında yüzü kâğıt kadar solgun, parmak uçları mürekkepten kararmış yaşlı bir adam oturuyor: Arşivci Lenor. Elinde bir büyüteç; sana bakmıyor, yalnızca sayfaya."),
        V("Lenor", "Zarlarla ilgili her şey üçüncü koridorda. Ama uyarayım: buradaki her belge, okuyana bir bedel bırakır. Rehberlik on altın; kendi başına bulursan bedel iki katı."),
        V("Lenor", "Ve evet, Vael bu arşivin yarısını sattı. Diğer yarısı hâlâ benim."),
    ],
    [
        C("c15_rehber", "Lenor'un rehberliğini kabul et (10 altın).", s16,
          stats={"gold": -10}, flags=["lenor_rehberligi_alindi"], gold=10),
        C("c15_defter_goster", "Kefe defterinden öğrendiğin 35 adı Lenor'a söyle; ücretsiz rehberlik iste.", s16,
          stats={"thirst": -2}, flags=["lenor_rehberligi_alindi", "lenor_defter_gordu"], req=["defter_okundu"]),
        C("c15_marn_arsiv", "Marn'ın arşiv sistemi hesabıyla doğrudan üçüncü koridora git.", s16,
          stats={"hunger": -2}, flags=["lenor_atlandi", "marn_arsiv_yolu"], req=["yoldas_marn"]),
        C("c15_orlu_ismi", "Orlu'nun adını fısılda; Lenor bilgi simsarının dostuyla konuşuyor.", s16,
          stats={"thirst": 4}, flags=["lenor_rehberligi_alindi", "lenor_orlu_bagi"], req=["orlu_ikiz_bilgisi"]),
        R("c15_lenor_ikna", "Lenor'u kendi başına araştırmana izin vermeye ikna et.", s16, [
            ("Lenor büyüteciyle gözünü kaldırıp alay ediyor; yanındaki bekçi seni dışarı atmaya kalkıyor.", {"health": -12, "gold": -5}, ["lenor_sinirlendi"]),
            ("Lenor omuz silkiyor: 'Kural kuraldır.'", {}, []),
            ("Lenor yarı ücretle razı oluyor.", {"gold": -5}, ["lenor_rehberligi_alindi"]),
            ("Lenor sana anahtarını bırakıp çekiliyor.", {}, ["lenor_rehberligi_alindi", "lenor_anahtari_alindi"]),
            ("Lenor zarı gördüğünde büyüteci elinden düşürüyor: 'Dosyanı yıllardır hazır tutuyorum.'", {"fate_tokens": 1}, ["lenor_rehberligi_alindi", "lenor_zari_gordu", "lenor_dosya_hazir"]),
        ]),
        C("c15_kendi_basina", "Rafları kendi başına karıştır.", s16,
          stats={"thirst": -3, "hunger": -3}, flags=["arsivde_kendi_basina_arandi"]),
    ]))

# ---------------------------------------------------------------- S16
scenes.append(scene(
    s16, "Zar Sahipleri Dosyası", "zar_sahipleri_odasi", None, "amb_arsiv_sessizlik",
    [
        N("Üçüncü koridorun sonunda küçük, kemerli bir oda: Zar Sahipleri Odası. Tek bir masa, masanın üstünde yirmi beş dosya, duvarda ise otuz beş çivi: her çivide bir kemik zar parçası, her parçada tek bir isim. Dosyalar ince; sahipleri kısa yaşamış."),
        N("İlk dosya yüzyıllarca öncesine ait: Zar'ın ilk taşıyıcısı Taş'ın bekçisiydi ve kendi zarını kemiğinden oymuş. Sonraki dosyalar, bir yolcudan diğerine geçen tek bir cümleyle bağlı: 'Kader, ödünç verilir; asla armağan edilmez.'"),
        N("Dosyaların hepsi aynı gün biter: yedinci gün. Hepsi aynı yerde: ya bir kapıda ya bir ormanın kıyısında. Otuz beşinci dosyanın altına yeni bir sayfa eklenmiş. Üstünde tek satır: 'Otuz altıncı: henüz yazılmadı.'"),
        V("Kendi Sesin", "Çiviler yalan söylemez. Ama dosyalar... dosyalar yazanın istediği kadar doğru."),
    ],
    [
        R("c16_dosyalari_oku", "Dosyaları dikkatle oku; zarın geçmiş sahiplerini çöz.", s17, [
            ("Dosyalardan birinin kenarında zehirli bir mürekkep; parmakların kararıyor, gözlerin yanıyor.", {"health": -18}, ["dosyada_zehirlendi"]),
            ("Dosyalar birbirine karışıyor; yalnızca 'yedinci gün' ifadesini seçebiliyorsun.", {"hunger": -3}, ["zar_sahipleri_kismen_okundu"]),
            ("Dosyalardan bir düzen çıkıyor: her sahip, bir öncekinin hatasını tekrarlamış.", {}, ["zar_sahipleri_okundu", "zar_hata_dongusu"]),
            ("Dosyaların arasında bir not buluyorsun: 'Taş, ödünç alınan şeyi geri ister.'", {"fate_tokens": 1}, ["zar_sahipleri_okundu", "zar_hata_dongusu", "tas_odunc_notu"]),
            ("Son dosyada senin elinin yazısına benzer bir satır: 'Bu kez farklı olacak.'", {"fate_tokens": 1, "health": 6}, ["zar_sahipleri_okundu", "zar_hata_dongusu", "tas_odunc_notu", "dosyada_kendi_yazisi"]),
        ]),
        C("c16_sevra_dosyasi", "Otuz altıncı Yolcu'nun dosyasını Sevra'nın anlattıklarına göre ara.", s17,
          stats={"hunger": -2}, flags=["zar_sahipleri_okundu", "sevra_kardesi_dosyasi_bulundu"], req=["sevra_kardesi_sayfasi_bulundu"]),
        C("c16_darya_baba", "Darya'nın babasının dosyasını ara.", s17,
          stats={"health": 2}, flags=["zar_sahipleri_okundu", "darya_babasi_dosyasi"], req=["yoldas_darya", "darya_zari_gordu"]),
        C("c16_marn_hesap", "Marn'a otuz beş adın ölüm tarihlerini hesaplatıp bir desen aratmak.", s17,
          stats={"fate_tokens": 1}, flags=["zar_sahipleri_okundu", "marn_olum_deseni"], req=["yoldas_marn"]),
        C("c16_pip_kopya", "Pip'e en önemli sayfaları kopyalatıp koynuna sakla.", s17,
          stats={"gold": 6}, flags=["zar_sahipleri_okundu", "pip_sayfa_kopyaladi"], req=["yoldas_pip"]),
        C("c16_yedinci_gun", "Defterde okuduğun 'yedinci günde ya kapıyı açar ya kapı olur' cümlesini dosyalarla eşleştir.", s17,
          stats={"thirst": -2}, flags=["zar_sahipleri_okundu", "yedinci_gun_dosyalarla_eslesti"], req=["yedinci_gun_kapisi"]),
        C("c16_kapat", "Dosyalara dokunma; odayı bırak.", s17, flags=["zar_sahipleri_okunmadi"]),
    ]))

# ---------------------------------------------------------------- S17  (YOLDAŞ KRİTİK AN 1)
scenes.append(scene(
    s17, "Mahzen Tuzağı", "mahzen_koridoru", None, "amb_mahzen_damla",
    [
        N("Odadan çıkarken koridorun ışıkları tek tek sönüyor. Arkandan ağır bir demir sesi: arşivin kapısı kapanıyor. Önündeki koridor, aşağıdan gelen bir sessizlikle doluyor ve sonra duvarların içinden dişliler dönmeye başlıyor."),
        N("Bir tuzak. Mahzenin kasalarının önündeki zemin plakaları sırayla çöküyor; tavandan keskin demir dikenler iniyor. Koridorun sonunda, yukarı çıkan merdivenin başında Vael'in iki muhafızı seni bekliyor."),
        V("Muhafız", "Efendi Vael, belgeleri okuyanın dışarı çıkmasını sevmez."),
        N("Ayak seslerin yankılanıyor. Bu kez yalnızca senin değil."),
    ],
    [
        C("c17_darya_kalkan", "Darya öne atılıp dikenleri kılıcıyla kessin, muhafızları oyalasın.", s18,
          stats={"health": -4, "hunger": -2}, flags=["mahzen_tuzaginda_darya_kurtardi"], req=["yoldas_darya"]),
        C("c17_pip_havalandirma", "Pip'in gösterdiği havalandırma deliğinden süzül.", s18,
          stats={"health": -2, "gold": 6}, flags=["mahzen_tuzaginda_pip_kurtardi"], req=["yoldas_pip"]),
        C("c17_marn_desen", "Marn'ın plaka desenini çözmesini bekle; adım adım yürü.", s18,
          stats={"hunger": -3}, flags=["mahzen_tuzaginda_marn_kurtardi"], req=["yoldas_marn"]),
        C("c17_lonca_muhru", "Vael'in mührünü muhafızlara göster; 'Efendi sizi çağırdı' de.", s18,
          stats={"health": -2}, flags=["mahzen_tuzaginda_muhurle_gecildi"], req=["lonca_anlasmasi"]),
        R("c17_tuzaktan_kac", "Plakaların üzerinden sıçrayarak koridoru geç.", s18, [
            ("Bir plaka çöküyor; dikenlerin üstüne düşüyorsun. Kanlı bir yaralanmayla merdivenin başına sürünüyorsun.", {"health": -26}, ["mahzen_tuzaginda_yaralandi"]),
            ("Dikenler omzunu yırtıyor; kanayarak geçiyorsun.", {"health": -12}, ["mahzen_tuzaginda_yaralandi"]),
            ("Dar bir sıçrayışla geçiyorsun; nefes nefese kalıyorsun.", {"hunger": -4, "thirst": -3}, []),
            ("Plakaların çökme sırasını fark ediyorsun; kolayca geçiyorsun.", {"thirst": -2}, ["mahzen_tuzagi_cozuldu"]),
            ("Zar cebinde ısınıyor; plakalar sen basmadan çöküyor, sanki seni geçirmek için.", {"fate_tokens": 1}, ["mahzen_tuzagi_cozuldu", "mahzen_zar_gecirdi"]),
        ]),
        R("c17_muhafizlara_saldir", "Muhafızlara doğrudan saldır.", s18, [
            ("Muhafızlar seni yere devirip dövüyor; bir kaburgan çatırdıyor.", {"health": -24}, ["mahzen_tuzaginda_yaralandi", "muhafizlarla_dovusuldu"]),
            ("Dövüş sert; kolun kesiliyor.", {"health": -12}, ["muhafizlarla_dovusuldu"]),
            ("Eşit dövüş; muhafızlardan biri çekiliyor.", {"health": -5}, ["muhafizlarla_dovusuldu"]),
            ("Bir muhafızı devirip diğerini kaçırıyorsun.", {"health": -2, "gold": 8}, ["muhafizlarla_dovusuldu", "muhafiz_yenildi"]),
            ("Zar elinde parlıyor; muhafızlar gözlerini kapatıp çekiliyor.", {"fate_tokens": 1}, ["muhafizlarla_dovusuldu", "muhafiz_yenildi", "muhafiz_zar_gordu"]),
        ]),
        C("c17_geri", "Arşive geri kaç ve kapıyı içeriden kilitle.", s18,
          stats={"health": -8, "hunger": -3}, flags=["mahzen_tuzagindan_arsive_kacildi"]),
    ]))

# ---------------------------------------------------------------- S18
scenes.append(scene(
    s18, "Vael'in Gizli Odası", "vael_gizli_odasi", "lonca_kethudasi_vael", "amb_lonca_salonu",
    [
        N("Merdivenin başında, mahzenin en üstündeki gizli bir oda: kırmızı mum, koyu kadife perde, masanın üstünde altın bir tartı ve yanında bir kâse üzüm. Vael seni bekliyor; elinde bir kadeh, yüzünde aynı yumuşak, tehditkâr gülümseme."),
        V("Vael", "Arşivi okudun. Demek bildiklerinin hepsi bende. Güzel. Artık ikimiz de aynı hikâyenin iki ucundayız."),
        V("Vael", "Doğru, Müritlerle çalışıyorum. Kadim bir ticaret: ben altını veririm, onlar bana şehri korurlar. Ama bu sabah o ticaret bozuldu. Müritler şehri istiyor. Ben, yalnızca hayatta kalmak istiyorum."),
        V("Vael", "Seni onlara teslim edebilirim. Ya da sana bir tünel gösterebilirim. Fiyat adil olacak."),
        N("Odanın penceresinden dışarı bakıyorsun: şehrin kuzey tarafında dumanlar yükseliyor. Gri bayraklar sokaklara iniyor. Baskın başlıyor."),
    ],
    [
        C("c18_tunel_satin_al", "Vael'den tünel haritasını satın al (20 altın).", s19,
          stats={"gold": -20}, flags=["vael_tunel_haritasi_alindi"], gold=20),
        C("c18_defter_santaj", "Müritlerin sipariş defterini göster; Vael'i tünel haritasını vermeye zorla.", s19,
          stats={"hunger": -2}, flags=["vael_tunel_haritasi_alindi", "vael_santaj_edildi"], req=["murit_defteri_bulundu"]),
        C("c18_anlasma_hatirla", "Loncaya olan anlaşmanı hatırlat; himaye talep et.", s19,
          stats={"health": 3}, flags=["vael_tunel_haritasi_alindi", "vael_himaye_sozu"], req=["lonca_himayesi"]),
        C("c18_vesk_bilgisi", "Vesk'in zarı sahte sandığını ve Vael'in bu yüzden hâlâ güvende olduğunu söyle.", s19,
          stats={"hunger": -2}, flags=["vael_vesk_ile_pazarlik", "vael_tunel_haritasi_alindi"], req=["vael_vesk_bilgisi"]),
        R("c18_vael_ikna", "Vael'i tünel haritasını bedelsiz vermeye ikna et.", s19, [
            ("Vael kadehini yere fırlatıp zili çalıyor. Muhafızlar seni sürükleyip dışarı atıyor.", {"health": -18}, ["vael_sinirlendi", "vael_ihanet_etti"]),
            ("Vael yüzünü ekşitip 'olmaz' diyor.", {"hunger": -2}, []),
            ("Vael yarı fiyata razı oluyor.", {"gold": -10}, ["vael_tunel_haritasi_alindi"]),
            ("Vael haritayı parşömen kutusuyla uzatıyor.", {}, ["vael_tunel_haritasi_alindi"]),
            ("Vael zarı gördüğü an kekeleyerek haritayı veriyor: 'Bana zarar verme.'", {"fate_tokens": 1}, ["vael_tunel_haritasi_alindi", "vael_zardan_korktu"]),
        ]),
        C("c18_darya_tehdit", "Darya'nın bıçağını Vael'in boğazına dayamasını işaret et.", s19,
          stats={"health": 2}, flags=["vael_tunel_haritasi_alindi", "vael_darya_tehdit_edildi"], req=["yoldas_darya"]),
        C("c18_pip_harita", "Pip'in Vael'in masasındaki haritayı çalmasını sağla.", s19,
          stats={"gold": 6}, flags=["vael_tunel_haritasi_alindi", "pip_harita_caldi"], req=["yoldas_pip"]),
        C("c18_gec", "Teklifi reddet; tüneli kendi başına bulmaya çalış.", s19,
          stats={"health": -3}, flags=["vael_teklifi_reddedildi"]),
    ]))

# ---------------------------------------------------------------- S19
scenes.append(scene(
    s19, "Kül Müritleri Baskını", "yanan_lonca_salonu", "murit_vesk", "amb_yangin",
    [
        N("Lonca Salonu'nun kapısı patlıyor. İçeri gri kapüşonlular akıyor; kasalar yağmalanıyor, halılar tutuşuyor. Kırmızı halıdan dumanlar yükseliyor; havada kül, yağ ve bir de ağır, ağır bir koku: yanmış kemik."),
        N("Salonun ortasında Vesk duruyor; elinde zincirli bir tartı, gözlerinde soğuk bir huşu. Seni gördüğünde yüzünde bir gülümseme beliriyor."),
        V("Vesk", "Çatlak yüz. Bu şehre geldiğin gün, ben şehri yaktım. Ama zar bana ait değil, Taş'a ait. Ver ve bu sokaklar yanmasın."),
        V("Vesk", "Yalan söylüyorum elbet; sen vermeden de yanacaklar. Ama sen verirsen daha az acı çekerler."),
        N("Salonun dört bir yanında müritler. Kaçış yolu tek: arkadaki servis kapısı."),
    ],
    [
        R("c19_vesk_yuzles", "Vesk'e doğrudan karşı koy; zarı onunla pazarlık konusu yap.", s20, [
            ("Vesk zincirli tartıyla yüzüne vuruyor; yere yığılıyorsun. Müritler seni sürüklemeye başlıyor.", {"health": -26}, ["vesk_ile_dovusuldu", "vesk_yaraladi"]),
            ("Vesk geri çekiliyor ama müritler seni yaralıyor.", {"health": -12}, ["vesk_ile_dovusuldu"]),
            ("Vesk seni dinliyor; kısa bir sessizlikten sonra yolunu kesmiyor.", {"hunger": -3}, ["vesk_ile_konusuldu_sehirde"]),
            ("Vesk, zarın yalnızca sana cevap verdiğini görüp bir an duraksıyor; bu fırsatla kaçıyorsun.", {}, ["vesk_ile_konusuldu_sehirde", "vesk_duraksadi"]),
            ("Zar parlıyor; Vesk dizlerinin üstüne çökerken müritler geri çekiliyor.", {"fate_tokens": 1, "health": 6}, ["vesk_ile_konusuldu_sehirde", "vesk_duraksadi", "vesk_zar_onunde_egildi"]),
        ]),
        R("c19_kacis", "Dumanın içinden servis kapısına koş.", s20, [
            ("Çatıdan bir kiriş düşüyor; sırtını ezip seni yere seriyor.", {"health": -24}, ["yangin_kirisi_yaraladi"]),
            ("Duman ciğerlerini yakıyor; öksürükler içinde kapıya sürünüyorsun.", {"health": -10, "thirst": -6}, []),
            ("Dumandan korunmaya çalışarak koşuyorsun; zor ama başarıyorsun.", {"thirst": -4}, ["yangindan_kacildi"]),
            ("Bir tarafı kapalı koridordan sorunsuz geçiyorsun.", {"thirst": -2}, ["yangindan_kacildi"]),
            ("Alevler önünden yarılıyor; zar sıcak, ama sana zarar vermiyor.", {"fate_tokens": 1}, ["yangindan_kacildi", "alevler_yarildi"]),
        ]),
        C("c19_sahte_zar", "Vesk'e sahte zarı verdiğini hatırlat; onun öfkesini kendi aleyhine çevir.", s20,
          stats={"health": -4}, flags=["vesk_aldatilmis_hatirlatildi", "vesk_sasirdi"], req=["vesk_aldatildi"]),
        C("c19_kul_damgasi", "Avucundaki kül damgasını Vesk'e göster; müritlerin tereddüt etmesini bekle.", s20,
          stats={"health": -2}, flags=["muritler_tereddut_etti"], req=["kul_damgasi_alindi"]),
        C("c19_darya_kalkan", "Darya'nın öne çıkıp seni korumasını işaret et.", s20,
          stats={"health": -6}, flags=["baskinda_darya_korudu"], req=["yoldas_darya"]),
        C("c19_pip_yol", "Pip'in dumanın içinden çatı yolunu göstermesine uy.", s20,
          stats={"health": -3, "gold": 6}, flags=["baskinda_pip_yol_gosterdi"], req=["yoldas_pip"]),
        C("c19_marn_hesap", "Marn'ın müritlerin hareket desenini çözmesini bekle.", s20,
          stats={"health": -4, "fate_tokens": 1}, flags=["baskinda_marn_desen_cozdu"], req=["yoldas_marn"]),
        C("c19_yangin_ici", "Yangının içinden kendi başına zorla geç.", s20,
          stats={"health": -10, "thirst": -4}, flags=["yangin_icinden_gecildi"]),
    ]))

# ---------------------------------------------------------------- S20  (YOLDAŞ KRİTİK AN 2)
scenes.append(scene(
    s20, "Yanan Sokaklar", "yanan_sokaklar", None, "amb_yangin",
    [
        N("Servis kapısından çıktığında şehrin gece olduğu anlaşılıyor: ama gece değil, yangın. Sokaklar alev alev; fenerler kırılmış, tüccar arabaları devrilmiş, çığlıklar ve gri bayraklar. Müritler, evlerin kapılarına kırmızı terazi işareti çiziyor: kimin yanacağını, kimin yaşayacağını belirliyorlar."),
        N("Sokağın ortasında küçük bir çeşme hâlâ akıyor; yanında yaralı bir kadın ve çocuğu, bir yük arabasının altında. Yangın onlara yaklaşıyor. Aynı anda arkandan ayak sesleri duyuluyor: müritler seni görmüş."),
        V("Kendi Sesin", "Şimdi seç. Dönüp yardım edersen zaman kaybedersin. Edemezsen..."),
        N("Cümleyi bitirmiyor. Bitirmesine gerek yok."),
    ],
    [
        R("c20_yardim_et", "Yük arabasının altındaki aileyi kurtar.", s21, [
            ("Araba çöküyor; aileyi kurtarırken sırtın ezilip yanıyorsun.", {"health": -24}, ["aile_kurtarildi_agir_bedel"]),
            ("Aileyi güçlükle çıkarıyorsun; yorgunluktan nefesin kesiliyor.", {"health": -10, "thirst": -4}, ["aile_kurtarildi"]),
            ("Aileyi sağ salim çıkarıyorsun; kadın sana bir paket ekmek uzatıyor.", {"hunger": 12}, ["aile_kurtarildi", "kadinin_ekmegi"]),
            ("Aile kurtuluyor; çocuk elindeki küçük bir kemik zar parçasını sana veriyor.", {"hunger": 12, "fate_tokens": 1}, ["aile_kurtarildi", "kadinin_ekmegi", "cocugun_kemik_parcasi"]),
            ("Aileyi kurtardığında çeşmenin suyu birden berraklaşıyor; zar sıcak.", {"hunger": 14, "thirst": 22, "fate_tokens": 1}, ["aile_kurtarildi", "kadinin_ekmegi", "cesme_berraklasti"]),
        ]),
        C("c20_cesme_su", "Çeşmeden hızlıca su iç ve yola devam et.", s21,
          stats={"thirst": 18, "health": -3}, flags=["yanan_sokakta_su_icildi"]),
        C("c20_matara", "Matarandan içip bezi ıslat; dumandan nefes al.", s21,
          stats={"thirst": 12, "health": 3}, flags=["yanan_sokakta_matara_icildi"], req=["temiz_su_matarasi_alindi"]),
        C("c20_darya_kalkan", "Darya'nın müritleri tuttuğu sürede aileyi kurtar.", s21,
          stats={"health": -6, "hunger": 10}, flags=["aile_kurtarildi", "sokakta_darya_tuttu"], req=["yoldas_darya"]),
        C("c20_pip_catilar", "Pip'in çatılar üzerinden bir yol bulmasına uy.", s21,
          stats={"health": 2, "gold": 6}, flags=["sokakta_pip_catilardan_gecti"], req=["yoldas_pip"]),
        C("c20_marn_rota", "Marn'ın yangının yayılma yönünü hesaplamasına güven.", s21,
          stats={"hunger": -2}, flags=["sokakta_marn_rota_cizdi"], req=["yoldas_marn"]),
        C("c20_ilan_pelerin", "Pelerini başına çek; kalabalığın içinde kaybol.", s21,
          stats={"thirst": -2}, flags=["sokakta_pelerinle_kayboldu"], req=["pelerin_alindi"]),
        C("c20_kos", "Hiçbir şeye bakmadan sokaklardan koş.", s21,
          stats={"health": -6, "thirst": -4}, flags=["yanan_sokaktan_kosuldu"]),
    ]))

# ---------------------------------------------------------------- S21
scenes.append(scene(
    s21, "Kanalizasyon Girişi", "kanalizasyon_girisi", "tunel_kacakcisi_bram", "amb_tunel_su",
    [
        N("Şehrin en eski kısmında, taş bir köprünün altında demir kafesli bir ağız: kanalizasyon girişi. Duvarlarda onlarca kaçakçı işareti; bakır halka, çarpık haç, çıplak bir terazi. Kafesin önünde, sırtında yük çuvalı olan geniş omuzlu bir adam oturuyor: Tünel Kaçakçısı Bram."),
        V("Bram", "Tünel benim. Tüccar Loncası'nın bile bilmediği bir yol. Ama bu gece yangın var, yani herkes tünelde. Geçiş on altın. Parasız geçenler tünelde kalır."),
        V("Bram", "Ve sorma: Vael'in haritası da bende. Çünkü harita Vael'in değil, Bram'ın. Vael yalnızca kopyaladı."),
        N("Arkanda alevler yükseliyor. Bram'ın gözü, avucundaki izde ve cebindeki zarda."),
    ],
    [
        C("c21_gecis", "Geçiş ücretini öde (10 altın).", s22,
          stats={"gold": -10}, flags=["tunel_ucreti_odendi"], gold=10),
        C("c21_harita", "Vael'in tünel haritasını göster; Bram indirim yapsın.", s22,
          stats={"gold": -4}, flags=["tunel_ucreti_odendi", "bram_harita_indirimi"], req=["vael_tunel_haritasi_alindi"], gold=4),
        C("c21_dorn", "Dorn'un adını an; kaçakçı kardeşliği hatırlat.", s22,
          stats={"thirst": 4}, flags=["tunel_ucreti_odendi", "bram_dorn_baglantisi"], req=["dorn_dostu"]),
        C("c21_orlu", "Orlu'nun borcunu hatırlat; Bram'ın borç defterine yazılsın.", s22,
          flags=["tunel_ucreti_odendi", "bram_orlu_borcu"], req=["orlu_borcu_var"]),
        R("c21_bram_ikna", "Bram'ı ücretsiz geçişe ikna et.", s22, [
            ("Bram seni yakasından kapıp köprü altına fırlatıyor; sırtın taşa çarpıyor.", {"health": -14, "gold": -5}, ["bram_sinirlendi"]),
            ("Bram omuz silkiyor: 'Fiyat fiyattır.'", {}, []),
            ("Bram yarı fiyata geçirmeyi kabul ediyor.", {"gold": -5}, ["tunel_ucreti_odendi"]),
            ("Bram kafesin kapısını sana açıyor: 'İçeri.'", {}, ["tunel_ucreti_odendi", "bram_dostu"]),
            ("Bram zarı görünce yüzünü buruşturup kafesi açıyor: 'Bugün kimseden altın almam.'", {"fate_tokens": 1}, ["tunel_ucreti_odendi", "bram_dostu", "bram_zari_gordu"]),
        ]),
        C("c21_pip_kafes", "Pip'in kafesin yan çubuğunu bükmesini sağla.", s22,
          stats={"gold": 6}, flags=["tunel_ucreti_odendi", "pip_kafes_acti"], req=["yoldas_pip"]),
        C("c21_darya_bram", "Darya'nın Bram'la bakışarak anlaşmasını bekle.", s22,
          stats={"health": 2}, flags=["tunel_ucreti_odendi", "darya_bram_anlasmasi"], req=["yoldas_darya"]),
        C("c21_marn_harita", "Marn'ın Bram'ın haritasındaki hatayı bulmasına izin ver.", s22,
          stats={"hunger": -2}, flags=["tunel_ucreti_odendi", "marn_bram_haritasi"], req=["yoldas_marn"]),
        C("c21_zorla", "Kafesi zorla kırıp tünele gir.", s22,
          stats={"health": -8}, flags=["tunele_zorla_girildi", "bram_sinirlendi"]),
    ]))

# ---------------------------------------------------------------- S22  (TİCARET)
scenes.append(scene(
    s22, "Gizli Tünel", "gizli_tunel", "tunel_kacakcisi_bram", "amb_tunel_su",
    [
        N("Tünel dar, ıslak ve karanlık. Duvarlarda kaçakçıların oyduğu nişler, her nişte bir mum; yer yer çürük ahşap tabureler, bir köşede küçük bir tezgâh. Bram'ın yan tarafından yürüyen yüzlerce kaçak seni geçiyor: mülteciler, borçlular, firarî kölelerle dolu."),
        N("Bram, yolun bir yerinde durup sırt çuvalını açıyor. İçinde su tulumları, kurutulmuş balık, meşaleler, ve birkaç küçük şişe: panzehir. Kıtlığın altın, tünelin ise tek ticaret olduğu bir yer."),
        V("Bram", "Su on, balık on iki, meşale sekiz, panzehir on iki. Parasızlara hesap yok; tünelin ortasında kimse tezgâh kurmaz."),
        N("Uzakta bir yerlerde, şehrin üstünde bir şey çöküyor. Tavandan toz dökülüyor."),
    ],
    [
        C("c22_su", "Bram'dan su tulumu al (10 altın).", s23,
          stats={"gold": -10, "thirst": 34}, flags=["tunelde_su_alindi"], gold=10),
        C("c22_balik", "Kurutulmuş balık al (12 altın).", s23,
          stats={"gold": -12, "hunger": 30}, flags=["tunelde_balik_alindi"], gold=12),
        C("c22_mesale", "Meşale al (8 altın): tünelin karanlığına karşı.", s23,
          stats={"gold": -8, "health": 3}, flags=["mesale_alindi"], gold=8),
        C("c22_panzehir", "Panzehir şişesi al (12 altın).", s23,
          stats={"gold": -12, "health": 14}, flags=["tunelde_panzehir_alindi"], gold=12),
        C("c22_bram_dostu", "Bram'ın dostluğundan faydalanıp ücretsiz bir parça balık iste.", s23,
          stats={"hunger": 18, "thirst": 8}, flags=["bram_ikrami"], req=["bram_dostu"]),
        R("c22_tunel_sandik", "Tünelin yan nişinde unutulmuş bir sandığı kurcala.", s23, [
            ("Sandığın içinden kaçakçıların tuzağı patlıyor; yüzüne kimyasal bir toz saçılıyor.", {"health": -16, "thirst": -4}, ["tunel_sandigi_tuzagi"]),
            ("Sandık boş; yalnızca küf kokusu var.", {"hunger": -2}, []),
            ("Sandıkta biraz kuru ekmek var.", {"hunger": 12}, ["tunel_sandigi_acildi"]),
            ("Sandıkta bir torba kuru yemiş ve su tulumu bulunuyor.", {"hunger": 16, "thirst": 14}, ["tunel_sandigi_acildi"]),
            ("Sandığın dibinde kaçakçıların birikimi: altın ve bir Kefe mührü.", {"gold": 18, "hunger": 10, "fate_tokens": 1}, ["tunel_sandigi_acildi", "tunel_kefe_muhru"]),
        ]),
        C("c22_pazarlik_yok", "Hiçbir şey satın alma; tünelde yürümeye devam et.", s23, flags=["tunelde_alisveris_yapilmadi"]),
    ]))

# ---------------------------------------------------------------- S23  (DİNLENME + YOLDAŞ KRİTİK AN 3)
scenes.append(scene(
    s23, "Tünelin Kuru Odası", "tunelin_kuru_odasi", None, "amb_tunel_su",
    [
        N("Tünelin ortasında, tavanı yüksek, taşı kuru bir oda var. Kaçakçıların molalarını verdiği yer: yerde minderler, kenarda bir kor tavası, duvarda tebeşirle çizilmiş sayım çentikleri. Yanan şehir burada çok uzak, yalnızca tavandan düşen tozlar anımsatıyor."),
        N("Ateşin başına oturuyorsun. Alevlerin ışığında elin titriyor: yorgunluk, yanık izleri, sabahtan beri tek lokma yememiş olmanın boşluğu. Kızıl terazi avucunda hafifçe parlıyor."),
        V("Kendi Sesin", "Dinlen. Ama bil: bu, son sakin gece. Sonrası orman."),
        N("Tünelin ucundan, çok uzaktan, bir şeyin sesi geliyor: ağaçların fısıltısı. Yer altından bile duyuluyor."),
    ],
    [
        R("c23_uyu", "Biraz uyumaya çalış.", s24, [
            ("Rüyanda kül müritleri sana ad takıyor; uyandığında dudakların yanık.", {"health": -14, "hunger": -4}, ["tunelde_kabus"]),
            ("Uyku bölünüyor; tavandan düşen her toz seni uyandırıyor.", {"health": -2}, []),
            ("Kısa bir uyku; yorgunluğun biraz azalıyor.", {"health": 8}, ["tunelde_dinlenildi"]),
            ("Derin bir uyku; sabaha dinç kalkıyorsun.", {"health": 14}, ["tunelde_dinlenildi"]),
            ("Rüyada sur üstündeki figür yeniden beliriyor ve ormanı işaret ediyor; uyandığında zar sıcak.", {"health": 16, "fate_tokens": 1}, ["tunelde_dinlenildi", "ruya_orman_figuru"]),
        ]),
        C("c23_darya", "Darya'yla ateşin başında konuş; babasının hikâyesini dinle.", s24,
          stats={"health": 10, "hunger": 6}, flags=["tunelde_dinlenildi", "darya_babasinin_hikayesi"], req=["yoldas_darya"]),
        C("c23_pip", "Pip'le ateşin başında konuş; çocukluğunu sor.", s24,
          stats={"health": 8, "hunger": 8}, flags=["tunelde_dinlenildi", "pip_gecmisi_dinlendi"], req=["yoldas_pip"]),
        C("c23_marn", "Marn'la ateşin başında konuş; hesapladığı olasılıkları dinle.", s24,
          stats={"health": 8, "hunger": 4}, flags=["tunelde_dinlenildi", "marn_olasiliklari_dinlendi"], req=["yoldas_marn"]),
        C("c23_balik_ye", "Satın aldığın balığı ateşte pişirip ye.", s24,
          stats={"hunger": 16, "health": 4}, flags=["tunelde_pisirilmis_balik"], req=["tunelde_balik_alindi"]),
        C("c23_su_ic", "Satın aldığın su tulumundan iç; ateşin başında rahatla.", s24,
          stats={"thirst": 14, "health": 3}, flags=["tunelde_su_icildi"], req=["tunelde_su_alindi"]),
        C("c23_kefe_muhru", "Tünelde bulduğun Kefe mührünü ateşte incele.", s24,
          stats={"thirst": -2}, flags=["tunel_kefe_muhru_incelendi"], req=["tunel_kefe_muhru"]),
        C("c23_nobet", "Uyuma; ateşin başında nöbet tut.", s24,
          stats={"health": -2, "thirst": -3}, flags=["tunelde_nobet_tutuldu"]),
    ]))

# ---------------------------------------------------------------- S24  (TİCARET)
scenes.append(scene(
    s24, "Orman Sınırı Yolu", "orman_siniri_yolu", "ot_toplayici_ysolde", "amb_orman_yol",
    [
        N("Tünel bir sulak ağızla sonlanıyor ve bir tepeye açılıyor. Gün ağarıyor; ama aydınlık, ormanın kenarında duruyor. Önünde uçsuz bucaksız bir ağaç duvarı: ağaçlar, hiç görmediğin kadar uzun, kara kabuklu, dalları birbirine sarılmış. Fısıltı Korusu."),
        N("Ormanın kenarındaki taş yolda, tek başına duran bir kulübe. Önünde bir tezgâh, tezgâhta kurutulmuş otlar, şişeler, tılsımlar. Tezgâhın başındaki genç kadın başını kaldırıyor; gözleri yaprak rengi, saçları ağaç kabuğu gibi örgülü: Ot Toplayıcı Ysolde."),
        V("Ysolde", "Orman seninle ilgileniyor; duyuyorum. Girmeden önce hazırlan. Su on, şifa otu on iki, fısıltı tılsımı on beş: ormandaki seslere dayanman için."),
        V("Ysolde", "Ve dinle: orman yalan söylemez ama doğruyu sana göre eğer."),
    ],
    [
        C("c24_su", "Ysolde'den su al (10 altın).", s25,
          stats={"gold": -10, "thirst": 34}, flags=["ormanda_su_alindi"], gold=10),
        C("c24_ot", "Şifa otu al (12 altın).", s25,
          stats={"gold": -12, "health": 18}, flags=["sifa_otu_alindi"], gold=12),
        C("c24_tilsim", "Fısıltı tılsımı al (15 altın).", s25,
          stats={"gold": -15}, flags=["fisilti_tilsimi_alindi"], gold=15),
        R("c24_pazarlik", "Ysolde'yle pazarlık et.", s25, [
            ("Ysolde'nin gözleri kararıyor; etrafındaki ağaçlar eğiliyor. Bir dal seni kolundan savuruyor.", {"health": -14}, ["ysolde_sinirlendi"]),
            ("Ysolde başını sallıyor ve konuşmuyor.", {}, []),
            ("Ysolde, iki ürünü yirmi altına veriyor.", {"gold": -20, "health": 14, "thirst": 14}, ["sifa_otu_alindi", "ormanda_su_alindi"]),
            ("Ysolde tılsımı on iki altına veriyor.", {"gold": -12}, ["fisilti_tilsimi_alindi"]),
            ("Ysolde zarı görüp elini zarın üstüne koyuyor: 'Kardeşim senin gibisini bekliyordu.' Tılsım bedelsiz.", {"fate_tokens": 1, "health": 8}, ["fisilti_tilsimi_alindi", "ysolde_dostu", "ysolde_zari_gordu"]),
        ]),
        C("c24_sevra_ismi", "Sevra'nın adını an; Ysolde'nin Kefe'yi tanıyıp tanımadığını ölç.", s25,
          stats={"thirst": 8}, flags=["ysolde_kefe_bildi"], req=["sevra_ile_tanisildi"]),
        C("c24_defter", "Kefe defterinde okuduğun 'ormanın kıyısında' ibaresini sor.", s25,
          stats={"thirst": 6}, flags=["ysolde_defter_bilgisi"], req=["defter_okundu"]),
        C("c24_ilse", "İlse'nin dostluğunu an; ücretsiz bir tutam ot iste.", s25,
          stats={"health": 8}, flags=["ysolde_ilse_baglantisi", "sifa_otu_alindi"], req=["ilse_dostu"]),
        C("c24_mesale", "Tünelden aldığın meşaleyi orman kenarında yak; yolu aydınlat.", s25,
          stats={"health": 2}, flags=["ormana_mesaleyle_yaklasildi"], req=["mesale_alindi"]),
        C("c24_gec", "Hiçbir şey almadan ormanın kenarına yürü.", s25, flags=["orman_kenarina_hazirliksiz_gidildi"]),
    ]))

# ---------------------------------------------------------------- S25  (DÖNÜM NOKTASI)
scenes.append(scene(
    s25, "Fısıltı Korusu'nun Sınırı", "fisilti_korusu_siniri", None, "amb_orman_fisilti",
    [
        N("Ormanın tam sınırında, ağaçların başladığı çizgide, kazılmış otuz altı kazık duruyor: her biri kemik beyazı, her biri omuz yüksekliğinde. Otuz beşinin tepesinde birer kemik zar; her kazığın dibinde bir isim, kazınmış, çürümüş, yosunla kaplı."),
        N("Otuz altıncı kazık boş: temiz, taze, kokusu hâlâ odun. Sen bakarken, kazığın yüzeyine kendi kendine harfler kazınmaya başlıyor. Kimsenin eli yok, yalnızca rüzgâr ve fısıltı. Ağaçlar tek bir sesle konuşuyor; senin sesinle."),
        V("Orman", "Bedel ödenmeli. Bir ad, bir ad. Ve ad yazıldığında kapı açılır."),
        N("Harfler tamamlanıyor. Kimin adı olduğunu görmek için eğiliyorsun. Ve bir an için, arkandaki ormanın içinden, bir çift ayak sesi yaklaşıyor: yavaş, ağır, tanıdık. Senin adımların."),
    ],
    [
        C("c25_darya_adi", "Kazınan adın 'Darya' olduğunu fark et; Darya'nın yüzüne bak.", DAY4_ENTRY,
          stats={"health": -6}, flags=["koru_siniri_darya_adi", "orman_bedeli_yoldas"], req=["yoldas_darya"]),
        C("c25_pip_adi", "Kazınan adın 'Pip' olduğunu fark et; Pip'in gözlerine bak.", DAY4_ENTRY,
          stats={"health": -6}, flags=["koru_siniri_pip_adi", "orman_bedeli_yoldas"], req=["yoldas_pip"]),
        C("c25_marn_adi", "Kazınan adın 'Marn' olduğunu fark et; Marn'ın yüzündeki soluk gülümsemeye bak.", DAY4_ENTRY,
          stats={"health": -6}, flags=["koru_siniri_marn_adi", "orman_bedeli_yoldas"], req=["yoldas_marn"]),
        R("c25_kendi_adin", "Kazınan adın kendi adın olduğunu kabullen ve kazığa dokun.", DAY4_ENTRY, [
            ("Kazığa dokunduğun anda ağaçlar eğiliyor; bir dal seni sırtından vurup yere seriyor. Kanlı bir ad yazılıyor.", {"health": -24}, ["koru_siniri_kendi_adi", "orman_seni_yaraladi"]),
            ("Kazık sıcak ve titriyor; avucundaki kül terazisi yanıyor.", {"health": -10}, ["koru_siniri_kendi_adi"]),
            ("Kazık sessiz; ağaçlar bir an için susuyor.", {"thirst": -3}, ["koru_siniri_kendi_adi"]),
            ("Kazığın yüzeyinde kendi adın değil, senin için kazınmış 'Dördüncü Gün' yazısı beliriyor.", {"fate_tokens": 1}, ["koru_siniri_kendi_adi", "dorduncu_gun_yazisi"]),
            ("Kazık eriyip toprağa karışıyor; ağaçlar seni içeri çağırıyor ve ayak sesleri duruyor.", {"fate_tokens": 1, "health": 10}, ["koru_siniri_kendi_adi", "dorduncu_gun_yazisi", "kazik_eridi"]),
        ]),
        C("c25_figuru_bekle", "Arkandan yaklaşan ayak seslerini bekle; yüzünü gör.", DAY4_ENTRY,
          stats={"health": -4, "thirst": -3}, flags=["koru_siniri_figuru_bekledi", "figur_ormanda_goruldu"], req=["figur_vaadi"]),
        C("c25_tilsim", "Fısıltı tılsımını sıkıca tut; seslere kulak asma.", DAY4_ENTRY,
          stats={"health": 3}, flags=["koru_siniri_tilsimla", "fisilti_korumasi"], req=["fisilti_tilsimi_alindi"]),
        C("c25_orman_cagri", "Kefe işaretini kazığa bastır; ormanın ne dediğine bak.", DAY4_ENTRY,
          stats={"thirst": -2}, flags=["koru_siniri_kefe_isaretiyle"], req=["tunel_kefe_muhru"]),
        C("c25_zar_kazik", "Kader Gözü tılsımını otuz altıncı kazığın tepesine bırak; bedeli tılsıma yükle.", DAY4_ENTRY,
          stats={"health": -8, "fate_tokens": -1}, flags=["koru_siniri_zar_birakildi", "zar_kaziga_birakildi"], req=["kader_gozu_tilsimi_alindi"]),
        C("c25_gir", "Hiçbir şeye dokunmadan ormana adım at.", DAY4_ENTRY,
          stats={"health": -6, "thirst": -3}, flags=["koru_siniri_dogrudan_girildi"]),
    ]))

# ================================================================ REVİZYON KATMANI (GDD §8 + §9)
# Taban içerik (yukarıdaki 25 sahne) korunur; bu katman: ticareti 2 noktaya indirir, bedava +Can'ı kaldırır,
# anlatıyı genişletir, yoldaş seslerini canlandırır ve altın/ekipman ganimeti ekler.

_SC = {s["id"]: s for s in scenes}


def _ch(sid, cid):
    for c in _SC[sid]["choices"]:
        if c["id"] == cid:
            return c
    raise KeyError(f"{sid}/{cid}")


def drop(sid, *cids):
    for cid in cids:
        _ch(sid, cid)  # yoksa hata ver
    _SC[sid]["choices"] = [c for c in _SC[sid]["choices"] if c["id"] not in cids]


def setst(sid, cid, stats=None, flags=None, text=None, grant=None, gold=None):
    c = _ch(sid, cid)
    if stats is not None:
        c["stat_changes"] = S(**stats)
    if flags is not None:
        c["set_flags"] = flags
    if text is not None:
        c["text"] = text
    if grant is not None:
        c["grant_items"] = grant
    if gold is not None:
        c["required_gold"] = gold


def band(sid, cid, b, stats=None, grant=None, flags=None, text=None):
    o = _ch(sid, cid)["dice_outcomes"][b]
    if stats is not None:
        o["stat_changes"] = S(**stats)
    if grant is not None:
        o["grant_items"] = grant
    if flags is not None:
        o["set_flags"] = flags
    if text is not None:
        o["outcome_text"] = text


def more(sid, *lines):
    _SC[sid]["dialogue"].extend(lines)


def put(sid, idx, *lines):
    _SC[sid]["dialogue"][idx:idx] = list(lines)


def add(sid, choice, before=None):
    ids = [c["id"] for c in _SC[sid]["choices"]]
    pos = ids.index(before) if before else len(ids)
    _SC[sid]["choices"].insert(pos, choice)


# ---- 1) Ticaret budama: yalnızca S06 (Zehra) ve S22 (Bram) -------------------------------------
drop("d3_s02_ilan_duvari", "c02_pelerin", "c02_maske")
setst("d3_s02_ilan_duvari", "c02_sabe_indirimi", stats={}, gold=0,
      text="Sabe'nin adını an; tezgâhtar pelerini senin adına borç yazsın (Sabe'nin hatırı yeter).")
drop("d3_s03_altin_meydan", "c03_su", "c03_yemek", "c03_pazarlik_et")
drop("d3_s13_mahzen_yolu", "c13_erzak")
drop("d3_s12_ambar_baskini", "c12_matara")
drop("d3_s20_yanan_sokaklar", "c20_matara")
drop("d3_s23_tunelin_kuru_odasi", "c23_balik_ye", "c23_su_ic")
drop("d3_s24_orman_siniri_yolu", "c24_su", "c24_ot", "c24_tilsim")

# S06 Zehra: üst kademe ekipman (2. Günde alınan Demir Kılıç / Deri Yelek yerine)
add("d3_s06_tilsim_carsisi", C("c06_celik_kilic", "Zehra'dan Çelik Kısa Kılıç al (48 altın): çatışma zarlarına +3, çatışma hasarı -1.", s07,
                               stats={"gold": -48}, flags=["zehra_celik_kilic_alindi"], gold=48, grant=["celik_kisa_kilic"]), before="c06_tespih")
add("d3_s06_tilsim_carsisi", C("c06_kul_pelerini", "Zehra'dan Kül Pelerini al (38 altın): gizlilik +2, ikna +1.", s07,
                               stats={"gold": -38}, flags=["zehra_kul_pelerini_alindi"], gold=38, grant=["kul_pelerini"]), before="c06_tespih")
add("d3_s06_tilsim_carsisi", C("c06_gumus_tilsim", "Zehra'dan Gümüş Tılsım al (42 altın): irfan (rün/arşiv) zarlarına +2.", s07,
                               stats={"gold": -42}, flags=["zehra_gumus_tilsim_alindi"], gold=42, grant=["gumus_tilsim"]), before="c06_tespih")
add("d3_s06_tilsim_carsisi", C("c06_kasif_cantasi", "Zehra'dan Kaşif Sırt Çantası al (55 altın): çanta 9 slota çıkar.", s07,
                               stats={"gold": -55}, flags=["zehra_kasif_cantasi_alindi"], gold=55, grant=["kasif_sirt_cantasi"]), before="c06_tespih")
add("d3_s06_tilsim_carsisi", C("c06_kader_dislisi", "Zehra'nın vitrininde, kızıl bezle örtülü Kader Dişlisi'ni al (50 altın): zarın kırık yüzüyle yan yana tıkırdayan eski bir mekanizma; anında 2 Kader Jetonu verir.", s07,
                               stats={"gold": -50, "fate_tokens": 2}, flags=["zehra_kader_dislisi_alindi"], gold=50), before="c06_tespih")
add("d3_s06_tilsim_carsisi", C("c06_maymuncuk", "Zehra'dan Maymuncuk Yadigârı al (14 altın): özel kilitleri açar.", s07,
                               stats={"gold": -14}, flags=["zehra_maymuncuk_alindi"], gold=14, grant=["maymuncuk_yadigari"]), before="c06_tespih")

# ---- 2) Hizmet seçenekleri (ham iş / zar) ile ticaretin yerini doldur ---------------------------
add("d3_s03_altin_meydan", R("c03_hamallik", "Meydanda hamallık yap: tüccar yükleri sırtını kırabilir, ama kıtlık günlerinde ağır işin ücreti iyidir; usta çıkarsan gün ücreti ikiye katlanır.", s04, [
    ("Bir çuval omzundan kayıp ayağına iniyor; ayak bileğin çatırdıyor. Ücret yerine küfür alıyorsun.", {"health": -10}, ["hamallik_kazasi"]),
    ("Gün boyu taşıyorsun ama ücret kesilmiş: tüccar 'kıtlık' diyor ve cebini kapatıyor.", {"hunger": -3}, ["hamallik_yapildi"]),
    ("Gün sonunda hakkını alıyorsun.", {"gold": 8}, ["hamallik_yapildi"]),
    ("Ustabaşı seni beğeniyor; yük başına fazla ödüyor.", {"gold": 15, "hunger": 6}, ["hamallik_yapildi", "hamal_ustabasi_tanidi"]),
    ("Bir tüccar, taşıdığın sandığın içinden düşen bir keseyi 'bahşiş' diye sana bırakıyor: gün ücretinin üç katı.", {"gold": 24, "hunger": 8}, ["hamallik_yapildi", "hamal_ustabasi_tanidi"]),
], tag="survival"), before="c03_garrik_haber")
setst("d3_s05_altin_kadeh_hani", "c05_ilse_notu", stats={"hunger": 10, "thirst": 10},
      text="İlse'nin Kefe işaretini hancıya göster; Kefe misafiri olarak sıcak bir çorba ve su iste (oda yok).")
add("d3_s24_orman_siniri_yolu", R("c24_ot_topla", "Ysolde'nin istediği şifa otlarını orman kıyısında topla: orman sınırı ağaçları sana kök salabilir, ama doğru otları getirirsen Ysolde sana Fısıltı Tılsımı'nı bedelsiz verir.", s25, [
    ("Bir kök bileğine dolanıyor ve seni toprağa çekiyor; Ysolde bıçağıyla kökü keserken kolundan kan akıyor.", {"health": -14}, ["ysolde_sinirlendi"]),
    ("Otlar zehirli ya da yanlış çıkıyor; Ysolde başını sallıyor ve seni geri gönderiyor.", {"hunger": -3}, []),
    ("Doğru otları getiriyorsun; Ysolde bir kâse bitki çayı uzatıyor.", {"thirst": 10}, ["ysolde_ot_toplandi"]),
    ("Ysolde otları koklayıp gülümsüyor: 'Orman seni sevdi.' Sana şifa merhemi ve kısa bir bilgi veriyor.", {"thirst": 8}, ["ysolde_ot_toplandi", "ysolde_dostu"], ["sifa_merhemi"]),
    ("Ysolde otların arasında kendi bıraktığı bir işareti buluyor ve elini zarın üstüne koyuyor: 'Kardeşim seni bekliyordu.' Fısıltı Tılsımı elinde; bedeli yok.", {"fate_tokens": 1, "health": 8}, ["ysolde_ot_toplandi", "ysolde_dostu", "ysolde_zari_gordu", "fisilti_tilsimi_alindi"]),
], tag="survival"), before="c24_pazarlik")
# Ysolde'nin pazarlığı artık takas değil, bilgi/hizmet: altın düşmez
for b_ in ("16-25", "26-33"):
    o = _ch("d3_s24_orman_siniri_yolu", "c24_pazarlik")["dice_outcomes"][b_]
    o["stat_changes"] = S(**{k: v for k, v in o["stat_changes"].items() if k != "gold"})
band("d3_s24_orman_siniri_yolu", "c24_pazarlik", "26-33", grant=["sifa_merhemi"])
_ch("d3_s24_orman_siniri_yolu", "c24_pazarlik")["text"] = "Ysolde'yle orman bilgisi üzerine pazarlık et: sabırsız birine kızabilir, ama sözün doğru yere değerse bedelsiz otlar ve bir tılsım kopar."

# ---- 3) Bedava +Can'ı kaldır (ücretli han hizmetleri hariç) -------------------------------------
setst("d3_s01_kervan_kavsagi", "c01_sepet_yolu", stats={})
setst("d3_s09_kumar_sonrasi_sokak", "c09_pelerin", stats={})
setst("d3_s09_kumar_sonrasi_sokak", "c09_kefe_isareti", stats={})
setst("d3_s10_yoldas_adaylari", "c10_darya_tut", stats={"gold": -25})
setst("d3_s10_yoldas_adaylari", "c10_darya_ilgi", stats={})
setst("d3_s12_ambar_baskini", "c12_darya_savas", stats={})
for sid, cid in [("d3_s13_mahzen_yolu", "c13_lonca_muhru"), ("d3_s13_mahzen_yolu", "c13_darya_on"),
                 ("d3_s14_lonca_mahzeni", "c14_lonca_muhru"), ("d3_s14_lonca_mahzeni", "c14_kule_anahtari"),
                 ("d3_s14_lonca_mahzeni", "c14_darya_kapi"), ("d3_s16_zar_sahipleri_dosyasi", "c16_darya_baba"),
                 ("d3_s18_vaelin_gizli_odasi", "c18_anlasma_hatirla"), ("d3_s18_vaelin_gizli_odasi", "c18_darya_tehdit"),
                 ("d3_s20_yanan_sokaklar", "c20_pip_catilar"), ("d3_s21_kanalizasyon_girisi", "c21_darya_bram"),
                 ("d3_s24_orman_siniri_yolu", "c24_mesale"),
                 ("d3_s25_fisilti_korusu_siniri", "c25_tilsim")]:
    st_ = {k: v for k, v in _ch(sid, cid)["stat_changes"].items() if k != "health"}
    setst(sid, cid, stats=st_)
setst("d3_s22_gizli_tunel", "c22_mesale", stats={"gold": -8})
setst("d3_s23_tunelin_kuru_odasi", "c23_darya", stats={"hunger": 6})
setst("d3_s23_tunelin_kuru_odasi", "c23_pip", stats={"hunger": 8})
setst("d3_s23_tunelin_kuru_odasi", "c23_marn", stats={"hunger": 4})

# ---- 4) Zar seçenekleri: risk/ödül metni + gerçek ödüller (1–6 ödül vermez) ---------------------
# Ganimet: altın (20–40) ve ücretsiz ekipman / çanta yükseltmesi
band("d3_s12_ambar_baskini", "c12_gizlice", "26-33", stats={"fate_tokens": 1, "gold": 20})
band("d3_s12_ambar_baskini", "c12_gizlice", "34-36", stats={"gold": 35, "fate_tokens": 1}, grant=["kul_pelerini"],
     text="Müritlerin sipariş defteri elinde ve kasaların altında, kül mühürlü bir çuval: ağır bir altın kesesi ve kül grisi, sessiz bir pelerin. Sipariş defterinin her sayfasında Vael'in mührü.")
_ch("d3_s12_ambar_baskini", "c12_gizlice")["text"] = "Gölgeden sızıp Müritlerin ne yaptığına yaklaş: bir kasa devrilirse hançer sırtına iner, ama sipariş defterini ve kül mühürlü hazineyi ele geçirirsen Lonca'nın ihanetini kanıtlarsın."
band("d3_s12_ambar_baskini", "c12_erzak_calma", "34-36", stats={"hunger": 18, "gold": 30})
_ch("d3_s12_ambar_baskini", "c12_erzak_calma")["text"] = "Kasalardan erzak çal; sonra kaçış yolu bul: muhafızlar seni döver, ama kasanın çift dibinde Lonca'nın saklı kesesi olabilir."
band("d3_s13_mahzen_yolu", "c13_gizli_gecit", "34-36", stats={"hunger": 8, "gold": 20, "fate_tokens": 1})
_ch("d3_s13_mahzen_yolu", "c13_gizli_gecit")["text"] = "Lonca muhafızının dikkatini dağıtıp yan geçitten in: kaygan basamaklar seni düşürebilir, ama eski Kefe gizli geçidinde bir yadigâr ve altın bırakılmış olabilir."
band("d3_s14_lonca_mahzeni", "c14_kilidi_ac", "26-33", stats={"gold": 20})
band("d3_s14_lonca_mahzeni", "c14_kilidi_ac", "34-36", stats={"fate_tokens": 1, "gold": 30},
     text="Üç kilit birden açılıyor; kapının ardında, kimsenin açmadığı küçük bir nişte, eski Lonca kasasının sızdırılmış payı: ağır bir altın kesesi. Zar cebinde sıcak ve minnettar.")
_ch("d3_s14_lonca_mahzeni", "c14_kilidi_ac")["text"] = "Üç kilidi kendi başına açmayı dene: kilitlerin tuzağı elini sıkıştırabilir, ama kapı açılırsa arşivin kasasından payına düşeni alırsın."
band("d3_s16_zar_sahipleri_dosyasi", "c16_dosyalari_oku", "34-36", stats={"fate_tokens": 1, "health": 6}, grant=["gumus_tilsim"],
     text="Son dosyada senin elinin yazısına benzer bir satır: 'Bu kez farklı olacak.' Dosyanın kapağının içine gizlenmiş, gümüş bir tılsım: arşivin bekçisinin bıraktığı bir yadigâr. Yazıyı okumana yardım ediyor.")
_ch("d3_s16_zar_sahipleri_dosyasi", "c16_dosyalari_oku")["text"] = "Dosyaları dikkatle oku; zarın geçmiş sahiplerini çöz: zehirli mürekkep gözlerini yakabilir, ama dosyaların içinde saklı bir yadigâr ve Taş'ın sırrı seni bekliyor."
band("d3_s17_mahzen_tuzagi", "c17_tuzaktan_kac", "34-36", stats={"fate_tokens": 1, "gold": 25})
band("d3_s17_mahzen_tuzagi", "c17_muhafizlara_saldir", "26-33", stats={"health": -2, "gold": 20})
band("d3_s17_mahzen_tuzagi", "c17_muhafizlara_saldir", "34-36", stats={"fate_tokens": 1, "gold": 35}, grant=["celik_kisa_kilic"],
     text="Zar elinde parlıyor; muhafızlar gözlerini kapatıp dizlerinin üstüne çöküyor. Düşen çelik kısa kılıç, Lonca ambarlarının en iyi çeliğinden; kemerindeki keseyle birlikte senin oluyor.")
_ch("d3_s17_mahzen_tuzagi", "c17_muhafizlara_saldir")["text"] = "Muhafızlara doğrudan saldır: kemik kırılabilir, ama kazanırsan Lonca'nın çelik kılıcı ve kesesi senindir."
band("d3_s18_vaelin_gizli_odasi", "c18_vael_ikna", "34-36", stats={"fate_tokens": 1, "gold": 30})
band("d3_s19_kul_muritleri_baskini", "c19_vesk_yuzles", "26-33", stats={"gold": 20})
band("d3_s19_kul_muritleri_baskini", "c19_vesk_yuzles", "34-36", stats={"fate_tokens": 1, "health": 6, "gold": 40})
_ch("d3_s19_kul_muritleri_baskini", "c19_vesk_yuzles")["text"] = "Vesk'e doğrudan karşı koy; zarı onunla pazarlık konusu yap: zincirli tartı yüzüne inebilir, ama zarı gören Vesk geri adım atarsa kesesini bırakıp çekilir."
band("d3_s20_yanan_sokaklar", "c20_yardim_et", "26-33", stats={"hunger": 12, "fate_tokens": 1, "gold": 15})
band("d3_s20_yanan_sokaklar", "c20_yardim_et", "34-36", stats={"hunger": 14, "thirst": 22, "fate_tokens": 1, "gold": 20})
band("d3_s22_gizli_tunel", "c22_tunel_sandik", "34-36", stats={"gold": 40, "hunger": 10, "fate_tokens": 1}, grant=["kasif_sirt_cantasi"],
     text="Sandığın çift dibini kaldırıyorsun: altında kaçakçıların yıllık birikimi, ağır bir altın yığını ve içinde sağlam, geniş bir sırt çantası: yolcuların hayalini kurduğu cinsten. Çantaya kendi çantanın tüm eşyaları sığıyor.")
band("d3_s22_gizli_tunel", "c22_tunel_sandik", "26-33", stats={"hunger": 16, "thirst": 14, "gold": 20})
_ch("d3_s22_gizli_tunel", "c22_tunel_sandik")["text"] = "Tünelin yan nişinde unutulmuş sandığı kurcala: kaçakçıların tuzağı patlayabilir, ama sandığın çift dibinde yıllık birikim ve yolcu çantası olabilir."
for cid, t in [
    ("c01_ikizi_ara", "Kalabalıkta sur üstündeki ikizi gördüğün yöne bak: cebini boşaltan eller olabilir, ama ikizin izini bulursan şehirdeki en büyük sırrı yakalarsın."),
    ("c02_pelerin_calma", "Tezgâhtar bakmazken pelerini çal: yakalanırsan nöbetçiler seni döver, ama iş başarılı olursa bu şehirde gölge olursun."),
]:
    _ch("d3_s01_kervan_kavsagi" if cid.startswith("c01") else "d3_s02_ilan_duvari", cid)["text"] = t

# ---- 4b) Tüm zarlı seçeneklerde risk/ödül metni ---------------------------------------------------
setst("d3_s06_tilsim_carsisi", "c06_panzehir", stats={"gold": -12})
RISK = {
    ("d3_s03_altin_meydan", "c03_pip_yakala"): "Çocuğun peşinden koş ve kesenin hesabını sor: kalabalıkta kaybedersen keseyle birlikte sabrını da yitirirsin, ama yakalarsan hem altınını hem bir dostu kazanabilirsin.",
    ("d3_s04_bilgi_simsari_orlu", "c04_pazarlik"): "Orlu'yla bilgi fiyatında pazarlık et: simsarın sabrını taşırırsan kapı dışarı edilirsin, ama gözüne girersen bedava sır ve bir borç senedi kopar.",
    ("d3_s05_altin_kadeh_hani", "c05_hol_uyku"): "Hol'da kimseye görünmeden uyumayı dene: hırsızlar cebini yoklayabilir, ama sağlam bir uyku bir oda parasından tasarruf ettirir.",
    ("d3_s06_tilsim_carsisi", "c06_pazarlik"): "Zehra'yla tılsım fiyatında pazarlık et: dürüst bir tüccarı kızdırırsan kapı yüzüne kapanır, ama zarı tanıyan Zehra ikinci bir tılsımı bedelsiz uzatabilir.",
    ("d3_s07_yeralti_kapisi", "c07_darya_ikna"): "Darya'yı sözle ikna et; giriş ücretini geç: bıçağı seni sınayabilir, ama sözün işlerse kapı ücretsiz açılır ve Darya senden hoşlanır.",
    ("d3_s08_kader_masasi", "c08_bahis_10"): "Küçük bir bahis oyna (10 altın): zar sana ağlarsa bahis gider ve hile şüphesi yaşarsın; yüksek gelirse kasa bahsini ikiye, otuz altıda dört katına çıkarır.",
    ("d3_s08_kader_masasi", "c08_bahis_25"): "Orta bahis oyna (25 altın): kaybedersen cebin hafifler ve krupiyer güler; kazanırsan masa seni alkışlar, otuz altıda dört kat öder.",
    ("d3_s08_kader_masasi", "c08_kader_zari"): "Kader Zarı'nı masaya koy; riski tamamen kadere bırak: zar taşı çatlatıp seni muhafızlara yakalatabilir, ama çatlak yüz sana dönerse masadaki bütün altın ve jetonlar senin olur.",
    ("d3_s09_kumar_sonrasi_sokak", "c09_pusu_karsila"): "Sokağın ortasında durup izleyenlere karşı koy: üç müridin hançeri sana pahalıya patlayabilir, ama kazanırsan kaçmaktan kurtulur ve zarın gücünü gösterirsin.",
    ("d3_s09_kumar_sonrasi_sokak", "c09_kac"): "Çatıların ve ara sokakların arasından kaç: çürük bir çatı çökebilir, ama sağ kurtulursan izini kaybettirir ve bir saklı erzak ya da yeni bir dost bulursun.",
    ("d3_s10_yoldas_adaylari", "c10_ikna_darya"): "Darya'yı fiyatı konuşmadan ikna et: bıçağı seni uyarabilir, ama sözün zarı gören bir kalbe değerse ücretsiz ve gönüllü bir yoldaş kazanırsın.",
    ("d3_s11_lonca_kethudasi", "c11_pazarlik"): "Teklifte pazarlık et; daha fazla altın ve gerçek bir bilgi iste: Vael'i sinirlendirirsen muhafızlar seni geri iter, ama zarı gösterirsen teklifini iki katına çıkarır.",
    ("d3_s15_gizli_arsiv", "c15_lenor_ikna"): "Lenor'u kendi başına araştırmana izin vermeye ikna et: kural düşkünü bir adamı kızdırırsan seni dışarı attırır, ama yolunu açarsan rehbersiz ve ücretsiz erişirsin.",
    ("d3_s17_mahzen_tuzagi", "c17_tuzaktan_kac"): "Plakaların üzerinden sıçrayarak koridoru geç: dikenler seni parçalayabilir, ama doğru sırayı yakalarsan tuzağın kasasından bir pay alırsın.",
    ("d3_s18_vaelin_gizli_odasi", "c18_vael_ikna"): "Vael'i tünel haritasını bedelsiz vermeye ikna et: Vael sabrını kaybederse muhafızlar seni dövdürür, ama korkarsa haritayı ve bir kese altını hediye eder.",
    ("d3_s19_kul_muritleri_baskini", "c19_kacis"): "Dumanın içinden servis kapısına koş: çöken kirişler seni ezebilir ve ciğerlerin yanar, ama başarırsan Müritler'in ağından kurtulur ve gizli çıkışı bulursun.",
    ("d3_s20_yanan_sokaklar", "c20_yardim_et"): "Yük arabasının altındaki aileyi kurtar: alevler sırtını yakabilir ve müritler yaklaşır, ama kurtarırsan minnet, erzak, altın ve bir hatıra kazanırsın.",
    ("d3_s21_kanalizasyon_girisi", "c21_bram_ikna"): "Bram'ı ücretsiz geçişe ikna et: pazarlıksız bir adamı kızdırırsan seni taşa çarpar, ama zarı tanıyan Bram kapıyı ve tüneli bedelsiz açar.",
    ("d3_s23_tunelin_kuru_odasi", "c23_uyu"): "Tünelin kuru odasında biraz uyumaya çalış: kül müritlerinin rüyaları uykuna sızabilir, ama sağlam bir uyku yarınki ormana güç, bir rüya da yön verir.",
    ("d3_s25_fisilti_korusu_siniri", "c25_kendi_adin"): "Kazınan adın kendi adın olduğunu kabullen ve kazığa dokun: orman kazığa dokunanı yaralayabilir, ama kabullenirsen 'Dördüncü Gün' yazısını ve içeri çağrıyı kazanırsın.",
}
for (sid, cid), text in RISK.items():
    _ch(sid, cid)["text"] = text

# ---- 5) Yoldaşlar canlı: seçenek metinlerine kendi sesleriyle replikler -------------------------
VOICE = {
    ("d3_s11_lonca_kethudasi", "c11_darya"): "Darya omzunu hafifçe öne atıp Vael'in muhafızlarına bakıyor: 'Kaç kişi? Beş mi? Ben beş ederim.' Onu öne sür; Vael'in muhafızlarını ölçsün.",
    ("d3_s11_lonca_kethudasi", "c11_pip"): "Pip kulağına eğiliyor: 'Cebinde iki anahtar, bir kese, bir de mühür. Ben bir göz atsam?' Vael'in cebini yoklamasına izin ver.",
    ("d3_s11_lonca_kethudasi", "c11_marn"): "Marn gözlüğünü düzeltip fısıldıyor: 'Cümlelerinin yüzde seksenini daha önce tekrarlamış. Yalan söylüyor olması muhtemel.' Vael'in sözlerini ölçmesine izin ver.",
    ("d3_s12_ambar_baskini", "c12_darya_savas"): "Darya elini kılıç kabzasına koyuyor: 'Sen gölgeden git, ben kapıyı tutarım.' Muhafızları oyalamasına izin ver.",
    ("d3_s12_ambar_baskini", "c12_pip_kasa"): "Pip bir kasanın üstüne çömelip tırnağıyla kilidi yokluyor: 'Üç dakika.' Kasaları açmasına izin ver.",
    ("d3_s12_ambar_baskini", "c12_marn_defter"): "Marn kasalardaki etiketlere göz gezdiriyor: 'Aynı kod, yedi kez. Bu bir sevkiyat değil, bir sayım.' Ambar kayıtlarını okumasına izin ver.",
    ("d3_s13_mahzen_yolu", "c13_darya_on"): "Darya merdivenin başındaki muhafıza bakıyor, gülümsemiyor: 'Kenara çekilmek ister misin?' Onu öne gönder.",
    ("d3_s13_mahzen_yolu", "c13_pip_anahtar"): "Pip kapı kilidine kulağını dayıyor: 'Ağır. Ama yaşlı.' Kilidi yoklamasına izin ver.",
    ("d3_s13_mahzen_yolu", "c13_marn_dil"): "Marn kapıdaki kazıya parmaklarını gezdiriyor: 'Bu bir kelime değil; bir sayı dizisi. Bir dakika.' Kazıyı okumasına izin ver.",
    ("d3_s14_lonca_mahzeni", "c14_pip_kilit"): "Pip omzunu duvara yaslayıp üç kilide birden bakıyor: 'Altın bana küçük gelir. Kemik güzel. Ses... ses benim.' Kilitleri açmasına izin ver.",
    ("d3_s14_lonca_mahzeni", "c14_darya_kapi"): "Darya muhafızların gözlerine bakıyor: 'Bu kapı senin değil. Bunu ikimiz de biliyoruz.' Onları oyalamasına izin ver.",
    ("d3_s14_lonca_mahzeni", "c14_marn_kazi"): "Marn ses kilidinin kazısını parmağıyla izliyor: 'Bu bir şifre değil; bir tekerleme. Üçüncü satırda terslik var.' Çözmesine izin ver.",
    ("d3_s15_gizli_arsiv", "c15_marn_arsiv"): "Marn raf etiketlerine bakıp başını sallıyor: 'Üçüncü koridor, dördüncü raf, ikinci sıra. Lenor'a gerek yok.' Doğrudan oraya git.",
    ("d3_s16_zar_sahipleri_dosyasi", "c16_darya_baba"): "Darya, babasının adını aradığı dosyaya titreyen bir elle uzanıyor: 'Bana bir şey söyleme. Sadece sayfayı aç.' Babasının dosyasına bakmasına izin ver.",
    ("d3_s16_zar_sahipleri_dosyasi", "c16_marn_hesap"): "Marn otuz beş adın tarihlerini zihninden sıralıyor: 'Hepsi yedinci. Ama aralarında kırk yıl, kırk yıl, kırk yıl...' Ölüm desenini çözmesine izin ver.",
    ("d3_s16_zar_sahipleri_dosyasi", "c16_pip_kopya"): "Pip bir sayfayı yutar gibi okuyup koynuna sokuyor: 'Kâğıt hafif, bilgi ağır; ikisi de benden kaçmaz.' Sayfaları kopyalamasına izin ver.",
    ("d3_s17_mahzen_tuzagi", "c17_darya_kalkan"): "Darya kılıcını çekip dikenlerin altına atılıyor: 'Koş. Ben burada kalıp bunları keserim.' Dikenleri kesip muhafızları oyalamasına izin ver.",
    ("d3_s17_mahzen_tuzagi", "c17_pip_havalandirma"): "Pip tavandaki bir menfeze parmağını gösteriyor: 'Küçük, ama sana yeter. Ben önden.' Havalandırma deliğinden süzül.",
    ("d3_s17_mahzen_tuzagi", "c17_marn_desen"): "Marn plakalara bakıp dudaklarını oynatıyor: 'Çöken sıra: üç, yedi, on iki... Bir sonraki on sekiz.' Desenini çözmesini bekle; adım adım yürü.",
    ("d3_s18_vaelin_gizli_odasi", "c18_darya_tehdit"): "Darya bıçağını Vael'in kadehinin kenarına bırakıyor: 'Güzel kadeh. Kırılırsa yazık.' Bıçağını boğazına dayamasına izin ver.",
    ("d3_s18_vaelin_gizli_odasi", "c18_pip_harita"): "Pip Vael'in masasının altından bir parşömen çekiyor: 'O kadar şişmandı ki fark etmedi.' Haritayı çalmasına izin ver.",
    ("d3_s19_kul_muritleri_baskini", "c19_darya_kalkan"): "Darya önüne geçip kılıcını kaldırıyor: 'Geri çekilme. Ama arkamda dur.' Seni korumasına izin ver.",
    ("d3_s19_kul_muritleri_baskini", "c19_pip_yol"): "Pip dumanın içinden seni çekiyor: 'Çatı, çatı! Beni takip et, düşersen ben tutmam!' Çatı yolunu göstermesine uy.",
    ("d3_s19_kul_muritleri_baskini", "c19_marn_hesap"): "Marn müritlerin hareketlerine bakıp sayıyor: 'Her yedi adımda bir sola. Şimdi.' Desenini çözmesini bekle.",
    ("d3_s20_yanan_sokaklar", "c20_darya_kalkan"): "Darya araba kasasını omzuyla kaldırıyor: 'Çıkar onları! Ben müritleri tutarım!' Müritleri tuttuğu sürede aileyi kurtar.",
    ("d3_s20_yanan_sokaklar", "c20_pip_catilar"): "Pip bir saçak oluğuna zıplıyor: 'Şu yoldan! Alevler aşağıda, ben yukarıdan biliyorum!' Çatılar üzerinden geç.",
    ("d3_s20_yanan_sokaklar", "c20_marn_rota"): "Marn rüzgâra parmağını kaldırıyor: 'Yangın kuzeye gidiyor. Güneyde yetmiş adım boşluk var.' Hesabına güven.",
    ("d3_s21_kanalizasyon_girisi", "c21_pip_kafes"): "Pip demir kafesin yan çubuğunu bükmeye başlıyor: 'Bram uyurken ben açarım.' Kafesi açmasına izin ver.",
    ("d3_s21_kanalizasyon_girisi", "c21_darya_bram"): "Darya Bram'ın gözlerine bakıyor: 'Ben seni bilirim. Sen de beni. Bu seferlik anlaşalım.' Anlaşmasını bekle.",
    ("d3_s21_kanalizasyon_girisi", "c21_marn_harita"): "Marn Bram'ın duvardaki haritasına bakıp kaşlarını çatıyor: 'Bu üçüncü kıvrım yanlış. Biri seni kandırıyor.' Hatayı bulmasına izin ver.",
    ("d3_s23_tunelin_kuru_odasi", "c23_darya"): "Darya ateşin başında bıçağını bilerken konuşmaya başlıyor: 'Babam zarı bulduğunda dokuz yaşındaydım...' Ateşin başında onu dinle.",
    ("d3_s23_tunelin_kuru_odasi", "c23_pip"): "Pip ateşin etrafında dönüp kıkırdıyor: 'Annem bana ilk kilidi şarkıyla öğretti.' Ateşin başında onu dinle.",
    ("d3_s23_tunelin_kuru_odasi", "c23_marn"): "Marn gözlüğünü silerken fısıldıyor: 'Bir yıl hesapladım. Zarın seni seçme olasılığı yüz binde bir.' Ateşin başında onu dinle.",
    ("d3_s25_fisilti_korusu_siniri", "c25_darya_adi"): "Kazınan adın 'Darya' olduğunu görüyorsun; Darya sessizce kılıcını bırakıp gülümsüyor: 'Hâlâ ben hazırım.' Yüzüne bak.",
    ("d3_s25_fisilti_korusu_siniri", "c25_pip_adi"): "Kazınan adın 'Pip' olduğunu görüyorsun; Pip'in kahkahası takılıyor: 'Beni... ben mi?' Gözlerine bak.",
    ("d3_s25_fisilti_korusu_siniri", "c25_marn_adi"): "Kazınan adın 'Marn' olduğunu görüyorsun; Marn gözlüğünü çıkarıp yavaşça gülümsüyor: 'Evet. Hesabım doğruymuş.' Yüzündeki soluk gülümsemeye bak.",
}
for (sid, cid), text in VOICE.items():
    _ch(sid, cid)["text"] = text

# ---- 6) Anlatıyı genişlet (4+4 cümlelik doğal parçalar; yoldaşlar NPC olarak konuşur) ---------
more("d3_s01_kervan_kavsagi",
     N("Kapıdan içeri akan kalabalık, kervan ve tüccar kokusuyla bir nehir gibi: baharat, yağ, ıslak yün, demir. Ama bu kalabalığın altında başka bir şey akıyor; sessiz, yarım fısıltılı, çok eski: yüzlerce kişi aynı anda bir şeyi bilmemeye çalışıyor."),
     N("Kapı kemerinin üstünde, taşa gömülü otuz altı kuyu var; her birinde cılız bir fener. Yalnızca on ikisi yanıyor. Tüccarlar o kuyulara bakmamak için başlarını eğerek yürüyor."))
more("d3_s02_ilan_duvari",
     N("Duvarın en alt kısmında, el boyu bir çocuk resmi çizilmiş: kapüşonlu bir figür, yanında otuz altı nokta. Birisi noktaları teker teker karalamış; otuz beşte durmuş."),
     V("Nöbetçi", "Avucunu göster, yolcu. Kül izi olanın yüzü bu duvarda iki gün durur; sonra boş bir levhaya dönüşür."))
more("d3_s03_altin_meydan",
     N("Meydanın bir köşesinde bir tellal, kıtlık fiyatlarını okuyor: 'Tuz yirmi, buğday yetmiş, zar... zar fiyatsız!' Kalabalık gülüyor; ama gülüş birinin kulağına bir bıçak gibi giriyor."),
     V("Pip", "(bir yük arabasının üstünden, yarım ağızla) Zarı fiyatsız diyorlar, çünkü kimse onun ne kadar ettiğini bilmiyor. Ben biliyorum."))
more("d3_s04_bilgi_simsari_orlu",
     N("Odanın tavanında yüzlerce küçük kâğıt sarkıyor; her biri bir sırrın kısa özeti. Orlu onlara dokunmadan okuyor, parmaklarını havada gezdirerek, bir müzisyen gibi."),
     V("Orlu", "Sevdiğim bir söz vardır: bilgi altından ağırdır; ama altın bilgiden ucuza ölür. Bu şehirde ikisini de taşıyan kimseyi uzun süre görmedim."))
more("d3_s05_altin_kadeh_hani",
     N("Salonun ortasındaki uzun masada bir kumarbaz kadehini kaldırıp 'Kader Masası'na!' diye bağırıyor; kimse cevap vermiyor. Bir kadın gözlerini kapatıp dua gibi bir şey fısıldıyor: sayılar, otuz altıya kadar."),
     N("Hancı, bardakları silerken sana göz kırpıyor: 'Zarını yastığının altına koyma. Geceleri yanından ayak sesleri gelir.'"))
more("d3_s06_tilsim_carsisi",
     N("Tezgâhın arkasında gümüşten yapılmış küçük bir terazi asılı. Kefelerinden birinde bir kemik zar parçası, öbüründe boş bir çukur duruyor. Zehra onu hiç dengeleyememiş."),
     V("Zehra", "Gümüş tılsımlar arşivlerden gelir; çelik kılıçlar Lonca ambarlarından. Hangisinin kime ait olduğunu sorma. Sor, ama cevabı duymaya hazır ol."))
more("d3_s07_yeralti_kapisi",
     N("Kapının üstündeki balık ağlarının arasında kurumuş küçük bir bileklik asılı: kırmızı kuşaklı bir asker bileği. Darya ona bakmadan, ellerini bıçağında tutuyor."),
     V("Darya", "Babam bu kapıdan hiç içeri girmedi. Ama zar sesleri bu mahzenden yayılıp her gece onun rüyasına sızdı. Ben de gelip beklemeye başladım."))
more("d3_s08_kader_masasi",
     N("Kader Masası'nın taşında otuz altı yüz kazılı; yalnızca otuz beşinde zar izi var. Krupiyer her seferinde otuz altıncı yüzü örtüyor: 'O yüz boş masaya ait.'"),
     V("Marn", "(mırıldanarak) Otuz altı yüzlü bir zar için beklenen değer on sekiz buçuk. Ama bu masa on sekiz buçuğu hiç vermiyor. Kader hesabı bozuyor, yolcu."))
more("d3_s09_kumar_sonrasi_sokak",
     N("Duvardaki kül terazisi yeni; kemik tozu hâlâ nemli. Müritler bu sokağı bir gece önce işaretlemiş; yani seni beklemiyorlardı, seni biliyorlardı."),
     V("Kendi Sesin", "Biliyorlardı, çünkü biri sana bakmakla kalmadı, sana sürekli baktı."))
put("d3_s10_yoldas_adaylari", 5,
    N("Üçü de seni bekliyor, ama farklı biçimlerde: Darya hiç kıpırdamadan, Pip sürekli kıpırdayarak, Marn hiç bakmadan. Avlunun ortasındaki fener, üçünün gölgesini tek bir gölgeye birleştiriyor."),
    V("Marn", "Ben sadece sayarım. Ama sayılar, sevdiklerinden önce ölenleri bilir."))
more("d3_s11_lonca_kethudasi",
     N("Duvardaki resmin altında küçük bir bronz levha: 'Birinci — taşıyıcı, yedinci günde.' Vael levhayı yanlışlıkla fark ettiriyormuş gibi omzuyla örtüyor."),
     V("Vael", "Kader hesabı sevmez. Hesabı seven kişiler kaderi hesaplamaya çalışırken ölür. Ben yaşıyorum, yolcu, çünkü hesabımı sağlam tutarım."))
more("d3_s12_ambar_baskini",
     N("Ambarın en derin köşesinde bir çuvalın altında bir kandil yanıyor; kül boyalı bir elin çizdiği terazi işareti, kasaların her birinde. Hepsinin altında yedi çentik: sanki yedinci günü sayıyorlar."),
     N("Gölgeden boğuk bir kahkaha geliyor: biri 'kapı' dedi, biri 'bekle' dedi ve biri sessizce yere kemik tozu döktü."))
more("d3_s13_mahzen_yolu",
     N("Merdivenin korkuluklarındaki kemik oymaları aşağıya indikçe yüz biçimi alıyor: önce silik, sonra ağlayan, en sonunda kendi yüzün."),
     V("Kendi Sesin", "Merdiven seni yutmuyor, yolcu. Seni kendi sonuna taşıyor."))
more("d3_s14_lonca_mahzeni",
     N("Mahzenin kubbesinde yüzlerce küçük ayna, kandil ışığını bir araya toplayıp ARŞİV kapısının üzerine düşürüyor. Işık, kemik oymaların içinden akıyor ve otuz altı çizgi bırakıyor."),
     N("Muhafızlardan biri ağzını açmadan fısıldıyor: bir ad, bir ad daha. Ad senin değil; ama dudaklarının şekli, avucundaki izin şekline benziyor."))
more("d3_s15_gizli_arsiv",
     N("Raflar arasında ağır, sakin bir çan sesi: arşivin saati. Her vuruşta bir defter kendiliğinden hafifçe açılıyor ve ışığını bir an dışarı bırakıyor."),
     V("Lenor", "Gördüğün her kâğıt bir ölüdür. Okuduğun her satır, o ölünün son nefesi. Okumaya hazırsan ilerle; değilsen kapı arkanda."))
more("d3_s16_zar_sahipleri_dosyasi",
     N("Çivilerdeki kemik parçaları kandil ışığında hafifçe titriyor; her biri sahibinin adını mırıldanıyor. Mırıltılar birleşince tek bir cümle oluyor: 'Biz hepimiz yedinci günde bitirdik.'"),
     N("Masanın altında, taşın yarığında, çok eski kurumuş bir çiçek duruyor: biri buraya aşk için gelmiş, sevdiğini aramış, bulamamış."))
more("d3_s17_mahzen_tuzagi",
     N("Tavandan inen dikenlerin ucunda kurumuş kan lekeleri var; çoğu eski, bir tanesi taze. Zemin plakalarının üstünde ayak izleri: tam senin adımlarının ölçüsünde."))
more("d3_s18_vaelin_gizli_odasi",
     N("Vael'in parmaklarındaki tartı ağırlıkları, konuşurken tek tek ışığın içinde dönüyor. Her dönüşte bir ağırlık masaya çarpıp küçük bir çınlama bırakıyor: otuz altı çınlama, ardından sessizlik."),
     V("Vael", "Haritayı sana veririm, çünkü ihaneti sevmem; ben yalnızca hesabı doğru tutarım. Ama hesabın bedeli bir gün ödenir; senden ya da benden."))
more("d3_s19_kul_muritleri_baskini",
     N("Yanan halıların içinden bir ilahi yükseliyor: Müritler Kefe duasını tersten okuyor. Her ters satırda alevler bir adım ilerliyor, sanki dualar sözcüklerle değil ateşle yazılıyor."),
     V("Vesk", "Bu şehir yedinci günde bir kapıya dönüşecek, yolcu. Biz yalnızca kapının önündeki gürültüyü temizliyoruz."))
more("d3_s20_yanan_sokaklar",
     N("Yanan evlerin pencerelerinde gölgeler duruyor: yangından kaçmayanlar, kapıya yaklaşmayanlar. Birinin elinde otuz altı mumu olan küçük bir şamdan; sönmeden yanıyor."),
     N("Çocuğun elindeki kemik parça, yanan sokağın ışığında bir an için senin zarının çatlağıyla aynı biçimi alıyor."))
more("d3_s21_kanalizasyon_girisi",
     N("Köprü altındaki duvarda Bram'ın kendi eliyle çizdiği bir harita: tünellerin her kıvrımı bir kardeşinin adıyla işaretlenmiş. Bazı adların yanında yarım bir çarpı var."),
     V("Bram", "Tünel beni sevmez, yolcu. Ama ben ona borçluyum. Borçlu olan, gideni ücretsiz geçirmez."))
more("d3_s22_gizli_tunel",
     N("Tünel duvarındaki nişlerde unutulmuş şeyler duruyor: kırık bir oyuncak, yarım bir mektup, bir çocuk ayakkabısı. Bram her birini adıyla biliyor; kimin olduğunu sormanı beklemeden söylüyor."),
     N("Tavandan sızan su taşların arasında bir yol çiziyor; yolun sonunda küçük, yeşil bir ışık yanıp sönüyor, bir kandil ya da bir göz."))
more("d3_s23_tunelin_kuru_odasi",
     N("Ateşin başında gölgen duvara düşüyor; gölgelerin biri hep bir tık geç kıpırdıyor. Ama bu gece bu tekinsizlik bile rahatlatıcı: bir şey seni gerçekten izliyor ve yalnızca izliyor."),
     V("Kendi Sesin", "Yarın orman. Orman yalan söylemez. Ama doğruyu sana göre eğer."))
more("d3_s24_orman_siniri_yolu",
     N("Ormanın kenarında ağaçlar, rüzgâr olmadığı hâlde, tek bir yöne eğilmiş: şehre doğru. Yapraklar arasında yüzlerce kısık fısıltı, her biri bir ad, her biri bir bedel."),
     V("Ysolde", "Orman çağırdığı için gelmedin; gelmen gerektiği için çağırdı. Aradaki farkı anlamayan ilk ağaçta kaybolur."))
more("d3_s25_fisilti_korusu_siniri",
     N("Kazıkların her biri farklı bir ağaçtan oyulmuş; ağaç türleri sırayla bir şiir gibi: meşe, kayın, dişbudak, akçaağaç... Otuz altıncısı hiç tanımadığın bir ağaçtan; kabuğu insan teni gibi sıcak."),
     N("Kazıkların dibinde otuz beş ayrı el tarafından bırakılmış otuz beş küçük taş duruyor: her biri bir veda. Otuz altıncı taş boş."))


chapter = {
    "day": 3,
    "day_title": "Tüccar Şehri: Altın ve Kader",
    "entry_scene_id": "d3_s01_kervan_kavsagi",
    "scenes": scenes,
}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "day3.json")
chapter = apply_branching(chapter)  # gerçek dallanma + NPC sohbetleri
chapter = migrate(chapter)
chapter = apply_responses(chapter, 3)  # soru/konuşma seçeneklerine karakter cevapları  # RPG çekirdeği: zar etiketleri + çanta eşyaları
with open(out, "w", encoding="utf-8") as f:
    json.dump(chapter, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"day3.json yazıldı: {len(scenes)} sahne")
