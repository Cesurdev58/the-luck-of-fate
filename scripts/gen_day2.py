#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2. Gün (25 sahne) üretici: assets/data/day2.json dosyasını yazar.

Revizyon (GDD §8 RPG çekirdeği + §9 anlatı standardı):
* 25 sahne kimliği ve 3. Günün beklediği bayraklar korunur; S25 → d3_s01_kervan_kavsagi.
* Ticaret yalnızca 2 noktada: S15 Kapı Ardı Avlusu ve S23 Kervancı Sabe
  (Deri Heybe, Deri Yelek, Demir Kılıç dahil). Diğer sahnelerde keşif/çatışma/diyalog.
* Güvenli (zarsız) seçimlerde bedava +Can yok; ödül riskle gelir.
* Altın ganimeti (15–30) ve zar/keşifle ücretsiz ekipman / çanta yükseltmesi (`grant_items`).

Kullanım:  python3 scripts/gen_day2.py
Ardından:  python3 scripts/validate_chapter.py assets/data/day2.json --allow-missing d3_s01_kervan_kavsagi --expect-scenes 25
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rpg_migration import migrate  # noqa: E402
from dialogue_responses import apply_responses  # noqa: E402
from day2_branching import apply_branching  # noqa: E402

NEXT_CHAPTER_SCENE = "d2_s14_karantina_kapisi"
DAY3_ENTRY = "d3_s01_kervan_kavsagi"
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


def R(cid, text, nxt, outs, tag=None, pre=None, req=None, gold=0, flags=None):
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
        "id": sid, "day": 2, "title": title, "background_id": bg, "character_id": char,
        "audio_id": audio, "is_ending": False, "ending_type": None,
        "skip_scene_drain": skip, "dialogue": dialogue, "choices": choices,
    }


s02 = "d2_s02_zehirli_su_yollari"
s03 = "d2_s03_karantina_isaretleri"
s04 = "d2_s04_kayikci_iskelesi"
s05 = "d2_s05_karsi_kiyi_kampi"
s06 = "d2_s06_rehber_yuna"
s07 = "d2_s07_muhafiz_pell_barikati"
s08 = "d2_s08_curuk_sazlik"
s09 = "d2_s09_kacakci_kayigi"
s10 = "d2_s10_kitlik_pazari"
s11 = "d2_s11_veba_evi"
s12 = "d2_s12_gece_kulubesi"
s13 = "d2_s13_son_hat"
s15 = "d2_s15_kapi_ardi_avlusu"
s16 = "d2_s16_derin_bataklik"
s17 = "d2_s17_batik_sapel_girisi"
s18 = "d2_s18_batik_sapel_nefi"
s19 = "d2_s19_sapel_mahzeni"
s20 = "d2_s20_sapel_gecesi"
s21 = "d2_s21_kul_muridi_pusu"
s22 = "d2_s22_pusudan_sonra"
s23 = "d2_s23_kervan_yolu_cikisi"
s24 = "d2_s24_kervan_kavsagi_yolu"
s25 = "d2_s25_kervan_kavsagi_surlari"

scenes = []

# ================================================================ S01
scenes.append(scene(
    "d2_s01_sisli_bataklik", "Sisli Bataklığın Eşiği", "sisli_bataklik_siniri", None, "amb_batak_sis",
    [
        N("Şafak, gün ışığı olarak gelmiyor; sis griden süt rengine dönüyor, hepsi bu. Kuleden ayrılırken gecenin her anını hatırlıyorsun: tepeden inen ayak sesleri, ağır, yavaş, tanıdık. Senin adımlarının ritminde. Kemiklerin hâlâ o ritmi taşıyor, sanki vücudun, aklından önce bir şeyi kabullenmiş."),
        N("Şimdi sabahın içinde de duyuyorsun onları. Kuleden uzaklaşıyorsun ama adımlar, sen durduğunda bir an geç duruyor. Sanki biri kendi izini senin izine uydurmaya çalışıyor; sanki öğreniyor, taklit ediyor, bir gün yerine geçmek için."),
        V("Kendi Sesin", "Aşağı bakma. Ayağının altı su, suyun altı kemik. İleri yürü; ben seni geride bırakmam."),
        N("Ses ağzının içinden değil, sisin içinden geliyor. Ama tonu, nefesin arasındaki o küçük takılma, tamı tamına seninki. Önünde ahşap bir yol sisin içine dalıyor; yanında, çürümüş bir tahtaya çakılmış tebeşir yazısı: KARANTİNA. SUYU İÇME."),
        N("Bataklığın üstünde kuş yok, böcek yok, rüzgâr yok. Yalnızca suyun altında ağır bir şeyin yavaşça dönüp durduğunu hissediyorsun; bir çarkın, belki bir çanın, belki de çok eski bir hesabın."),
        N("Cebindeki zar bir an ısınıyor, sonra soğuyor. Bataklık, ilk adımını atmanı bekliyor."),
    ],
    [
        R("c01_sese_kulak_ver", "Sesin kaynağını bulmak için durup dinle: zihnin sisin içinde bölünebilir, ama sesin sırrına dokunursan Taş'ın vaadini duyabilirsin.", s02, [
            ("Ses birden yüzlerce sese bölünüyor, hepsi senin ağzından fısıldıyor. Dizlerin boşalıyor; sazlıklara düşüp bir yudum bataklık suyu yutuyorsun.", {"health": -10, "thirst": 5}, ["ayak_sesi_kendi_sesin", "batak_suyu_icildi"]),
            ("Ses ardından mı geliyor, önünden mi, ayırt edemiyorsun. Bir süre boşuna dinleyip yoruluyorsun.", {"hunger": -4}, ["ayak_sesi_dinlendi"]),
            ("Sesin yalnızca sen durduğunda konuştuğunu fark ediyorsun. Yürümeye devam edince susuyor.", {}, ["ayak_sesi_dinlendi"]),
            ("Sesin hangi taşın üstünden geldiğini buluyorsun: yosunlu bir sınır taşı, üstünde kemik tozuyla bir parmak izi. Parmak izi seninkinden büyük değil.", {}, ["ayak_sesi_dinlendi", "sinir_tasi_parmak_izi"]),
            ("Ses bir an için söz söylüyor: 'Dördüncü gün, kapı açılır.' Zar elinde bir kez çarpıp susuyor. İçinde tuhaf bir güven kalıyor.", {"fate_tokens": 1}, ["ayak_sesi_dinlendi", "ayak_sesi_vaadi"]),
        ], tag="lore"),
        C("c01_gunluk_sayfa", "Kulede bulduğun günlüğün son sayfasını yeniden aç.", s02,
          flags=["gunluk_son_sayfa_okundu"], req=["kule_gunlugu_bulundu"]),
        C("c01_maskeyi_dinle", "Taş maskeyi cebinden çıkar; fısıldadığı ismi bir daha dinle.", s02,
          flags=["maske_ismi_duyuldu"], req=["kule_maskesi_bulundu"]),
        C("c01_siluet_hatirla", "'Günaydın, kardeşim.' diyen silueti zihninde yeniden canlandır.", s02,
          stats={"health": -3}, flags=["siluet_hatirlandi"], req=["otuz_altinci_yolcu_goruldu"]),
        C("c01_yuru", "Hiçbirine bakma; ahşap yola adım at ve yürü.", s02, flags=["bataklik_sessiz_girildi"]),
    ],
    skip=True))

# ================================================================ S02
scenes.append(scene(
    s02, "Zehirli Su Yolları", "batak_tahta_yol", None, "amb_batak_su",
    [
        N("Yolun iki yanında su durmuyor; akıyor ve rengi yanlış. Yağlı yeşil, yer yer kurşun grisi. Yüzeyde ölmüş balıklar yatıyor ve üstlerinde ince bir köpük, sanki bataklık kendi tuzunu yeniden pişirmiş."),
        N("Boğazın kuru. Her sahne geçişinde biraz daha. Kemik kadar kuru, acı bir susuzluk. Suyun kenarına çömelmiş eski bir tahta levha duruyor: 'DİPTEKİ SUYU İÇENİN YOLU KISALIR.'"),
        N("Biri levhanın altına, küçük harflerle başka bir şey kazımış: 'Ya da uzar.' Altındaki çizik, bir terazinin yarım kalmış çizimi."),
        N("Su, ayaklarının altındaki tahtaların aralarından sızıyor ve her sızışta çok hafif bir ses çıkarıyor: sanki biri adını fısıldamaya çalışıp vazgeçiyor."),
    ],
    [
        R("c02_batak_suyu_ic", "Suyu avucuna doldur ve iç: zehir seni yere serebilir, ama köpüğün altında temiz bir göz bulabilirsen susuzluğun biter.", s03, [
            ("Sudaki acılık boğazına yapışıyor; ciğerlerine gri bir ateş iniyor. Kusarak yola uzanıyorsun.", {"health": -22, "thirst": 5, "hunger": -6}, ["batak_suyu_icildi", "batak_zehirlenmesi"]),
            ("Su metalik bir tat bırakıyor; mide kramplarıyla yarım saat yürüyorsun.", {"health": -12, "thirst": 12}, ["batak_suyu_icildi"]),
            ("Kötü ama dayanılır; bir iki yudum yetiyor.", {"health": -5, "thirst": 15}, ["batak_suyu_icildi"]),
            ("Yüzeydeki köpüğü kenara çekip derinden alıyorsun; su sahiden içilebilir çıkıyor.", {"thirst": 22}, []),
            ("Tahtanın altından sızan bir pınar gözü buluyorsun; su buz gibi ve temiz. Kayalığın dibinde birisi bir şişe unutmuş.", {"thirst": 32, "health": 4}, ["batak_pinari_bulundu"], ["su_matarasi"]),
        ], tag="survival"),
        C("c02_temiz_pinar", "Daha önce işaretlediğin bataklık pınarına git.", s03,
          stats={"thirst": 20}, flags=["pinar_suyu_icildi"], req=["batak_pinari_bulundu"]),
        C("c02_mavi_fener", "Sisin içinde sönük bir mavi fener ışığını izle.", s03,
          flags=["mavi_fener_yola_cikardi"], req=["mavi_fener_izlendi"]),
        C("c02_yavas_gec", "Hiç içme; dudaklarını ıslatıp yola devam et.", s03,
          stats={"thirst": 3, "health": -2}, flags=["batak_suyuna_dokunulmadi"]),
    ]))

# ================================================================ S03
scenes.append(scene(
    s03, "Karantina İşaret Taşları", "karantina_isaret_taslari", None, "amb_karantina_can",
    [
        N("Yol bir tepeciğe tırmanıyor ve orada, sisin içinden beyaz kireçle boyanmış sınır taşları çıkıyor. Her birinde yarı silinmiş kırmızı bir damga: kapalı bir göz. Kıtlık ve veba hükümlerinin imzası."),
        N("Taşların arkasında yanık kulübe iskeletleri duruyor. Kapıları dışarıdan çivilenmiş; çiviler yeni, ahşap eski. İçeriden ses gelmiyor; bir süre önce gelmesi bitmiş."),
        N("Yolun ortasındaki taşa bir çuval bağlı ve çuvalın üstünde kuru bir not var: 'Yiyecek isteyen karantina kapısına başvursun. Hırsız, taşların ötesine geçemez.'"),
        N("Kapı çivilerinin yeni olması içini ürpertiyor. Biri bu insanları hasta oldukları için mi, yoksa yardım etmesinler diye mi içeri kapatmış? Çiviler dışarıdan çakılmış; ama hiçbir çivi taze kanla lekeli değil."),
    ],
    [
        R("c03_kulubeleri_ara", "Çivili kulübeleri kırıp erzak ara: çürük kirişler üstüne çökebilir ve veba kokan kapıların ardı kolay kolay boş çıkmaz, ama ölen köylünün sakladığı bir kese seni yola uzun süre taşır.", s04, [
            ("Kapıyı kırarken çürük kiriş üstüne çöküyor. İçeride yalnızca kemik ve sıçan yuvası var.", {"health": -18, "hunger": -4}, ["kulube_cokmesi"]),
            ("Hiçbir şey bulamıyorsun ama kapıdaki çivilerin dışarıdan çakıldığını görüp ürperiyorsun.", {"health": -4}, []),
            ("Bir kavanozda kurumuş bir parça peynir buluyorsun.", {"hunger": 10}, ["karantina_kulubesi_arandi"]),
            ("Çatıdaki gizli bir gözde saklı bir erzak torbası: kuru bakla, bir avuç tuz ve birkaç bakır.", {"hunger": 14, "gold": 8}, ["karantina_kulubesi_arandi"]),
            ("Yatağın altında ölüm döşeğindeki köylünün saklı altın kesesi; yanında 'geç kaldın' notu. Kesenin ağırlığı, yazıdan daha acı.", {"gold": 18, "hunger": 10}, ["karantina_kulubesi_arandi", "olu_koylu_kesesi"]),
        ], tag="survival"),
        C("c03_damga_goster", "Karantina damgasını göster; taşların önünden resmî yolcu olarak geç.", s04,
          flags=["karantina_damgasi_gosterildi"], req=["karantina_damgasi_alindi"]),
        C("c03_tespih_isareti", "Sevra'nın tespih parçasını işaret taşına dokundur; Kefe işaretini ara.", s04,
          flags=["kefe_isareti_bulundu"], req=["tespih_parcasi_alindi"]),
        C("c03_sessiz_gec", "Taşlara dokunmadan geç.", s04, flags=["tasa_dokunulmadi"]),
    ]))

# ================================================================ S04  (Dorn: satıcı değil, kaçakçı)
scenes.append(scene(
    s04, "Kayıkçı İskelesi", "kayikci_iskelesi", "kayikci_dorn", "amb_kayik_su",
    [
        N("Çürümüş bir iskelenin ucunda siyah suya dalmış bir kayık duruyor ve kayığın üstünde, bir fener gibi sarkmış, tek kulağında bakır halka olan bir adam: Kayıkçı Dorn. Elinde tuttuğu kancayı kemik gibi sallıyor, gözleri senin değil, cebindeki şeyin ağırlığında."),
        V("Dorn", "Karantina vergisini ödemeyen herkesin dostuyum. Ama dostluk bedava değildir, yolcu. Kimse onu sana satmaz; ya kazanırsın ya kaybedersin."),
        V("Dorn", "Arkamdaki sandıklarda mührü kazınmış çuvallar var: karantinadan sızdırılmış erzak. Taşımama yardım edersen bir tulum su ve bir kese verir, sormam. Ya da sandıklara kendin göz at; ama ben görürsem kancam senin ellerini ve cesaretini tartar."),
        N("Kayıkçı sırıtıyor. Sırıtışının altında, çok altında, bu bataklığın bütün sırlarını yutmuş bir yorgunluk var."),
    ],
    [
        C("c04_yuk_tasi", "Dorn'un kaçak sandıklarını kayığa yüklemesine yardım et: ağır iş, ama Dorn hakkını ödeyen biridir.", s05,
          stats={"health": -4, "gold": 8}, flags=["dorn_dostu", "dorn_yuk_tasidi", "temiz_su_matarasi_alindi"], grant=["su_matarasi"]),
        R("c04_pazarlik", "Dorn'la kaçak yük pazarlığına gir: sorusuz geçiş ve bir sır karşılığında erzak kopar, ama kayıkçının sabrını taşırırsan kancası konuşur.", s05, [
            ("Dorn kancasını boğazına dayıyor: 'Pazarlık ederek beni tüccar yerine koyma.' Cebinden altın kaptırıyorsun.", {"gold": -8, "health": -6}, ["dorn_sinirlendi"]),
            ("Dorn gülmüyor. Hiçbir şey vermeden seni yola savuruyor.", {}, ["dorn_sinirlendi"]),
            ("Dorn başını sallıyor: 'Yarım yük, yarım ücret.' Bir tulum su ve kısa bir selam.", {"gold": 5}, ["dorn_tanidi", "temiz_su_matarasi_alindi"], ["su_matarasi"]),
            ("Dorn bir su tulumu, kurutulmuş balık ve bir kese uzatıyor: 'Bu seferlik, yolcu.'", {"gold": 12}, ["dorn_dostu", "temiz_su_matarasi_alindi", "kurutulmus_et_alindi"], ["su_matarasi", "kurutulmus_et"]),
            ("Dorn gözlerini kısıp zarı fark ediyor: 'Çatlak yüz mü? Al şunu, para yok.' Bir tulum su, et ve ağır bir kese.", {"gold": 22, "fate_tokens": 1}, ["dorn_dostu", "dorn_zari_gordu", "temiz_su_matarasi_alindi", "kurutulmus_et_alindi"], ["su_matarasi", "kurutulmus_et"]),
        ], tag="social"),
        R("c04_sandik_kurcala", "Dorn arkasını dönerken kaçak sandıklardan birini kurcala: yakalanırsan kanca sana iner, ama karantinadan sızdırılan her şey bir servet olabilir.", s05, [
            ("Dorn kancayı omzuna geçiriyor. Yere yığılıp kanayarak kendini suya atmamaya çalışıyorsun.", {"health": -12}, ["dorn_sinirlendi"]),
            ("Sandık çivili; açamıyorsun ve Dorn'un bakışını boynunda hissediyorsun.", {}, []),
            ("Sandıkta kurutulmuş balık ve bir şişe var; birkaçını koynuna atıyorsun.", {"hunger": 8}, ["dorn_sandigi_soyuldu"]),
            ("Mühürlü bir torbada karantina kesesi: soruşturma sırasında yoldan çıkarılmış bakırlar.", {"gold": 15}, ["dorn_sandigi_soyuldu"]),
            ("Tahta tabanın altında bir gözde bir kese altın ve mühürlü bir kemik şişe. Dorn fark ediyor ama gözünü kapatıyor.", {"gold": 22}, ["dorn_sandigi_soyuldu", "dorn_tanidi"], ["kurutulmus_et"]),
        ], tag="stealth"),
        C("c04_damga_indirimi", "Karantina damgasını göster; Dorn defterine seni 'vergili yolcu' yazsın.", s05,
          flags=["dorn_dostu", "temiz_su_matarasi_alindi"], req=["karantina_damgasi_alindi"], grant=["su_matarasi"]),
        C("c04_garrik_adi", "Garrik'in adını an; karşı kıyıya geçmek istediğini söyle.", s05,
          flags=["dorn_garrik_bilgisi"], req=["garrik_surgun"]),
        C("c04_pas_gec", "Dorn'la konuşmadan yoluna devam et.", s05, flags=["dorn_reddedildi"]),
    ]))

# ================================================================ S05
scenes.append(scene(
    s05, "Karşı Kıyı Kampı", "karsi_kiyi_kampi", None, "amb_karantina_can",
    [
        N("Karşı kıyıda kıtlık kamp kurmuş. Çadır bezleri yağmur ve külle kararmış; kamp ateşlerinin etrafında çocuklar, yaşlılar, yarı baygın bir yolcu kafilesi yatıyor. Kimse konuşmuyor: konuşmak enerji."),
        N("Kampın ortasında bir kazan kaynıyor ve başında bir kadın duruyor. Çorba mı, yoksa bir şey mi, karar veremiyorsun. Kazanın altındaki odun mezar haçı kadar kara."),
        V("Aşçı Kadın", "Kazan boş kalmadı, ama dolu da değil. Kim odun taşır, kim su getirir, o yer. Para çorba için değil; çorba artık bir şey satın almıyor, yolcu."),
        N("Bir kenarda yırtık bir battaniyeye sarılmış küçük bir kız çocuğu bakıyor. Gözleri Tilda'nın gözleri gibi yaşından büyük; içlerinde bir şeyin bitmiş olduğuna dair kuru bir kesinlik."),
    ],
    [
        R("c05_kazana_yardim", "Kazanın başında odun ve su taşımaya yardım et: ağır iş seni yorar, ama aşçı payını bölüştürmekte cömert davranırsa karnın doyar.", s06, [
            ("Odun yüküyle kayıp düşüyorsun; sırtına bir kütük iniyor. Kimse yardıma gelmiyor.", {"health": -8}, []),
            ("İş ağır ve karşılığı yok; yorgun düşüp bir yudum su bile içemiyorsun.", {"thirst": -3}, []),
            ("Aşçı sana bir kepçe çorba uzatıyor.", {"hunger": 14}, ["kamp_corbasi_icildi"]),
            ("Aşçı sana iki kepçe çorba ve kuru ekmek veriyor; kimse yan gözle bakmıyor.", {"hunger": 24, "thirst": 10}, ["kamp_corbasi_icildi"]),
            ("Kazanın dibinden, kimsenin dokunmadığı ağır bir kese çıkıyor: biri kıtlığın ortasında altınını saklamış. Aşçı sana payını veriyor ve çorbayı doldurup uzatıyor.", {"hunger": 26, "thirst": 14, "gold": 15}, ["kamp_corbasi_icildi", "kamp_cocuguna_yardim"]),
        ], tag="survival"),
        C("c05_cocuga_ver", "Çantandaki erzaktan bir parçayı çocukla paylaş.", s06,
          stats={"hunger": -5}, flags=["kamp_cocuguna_yardim"]),
        C("c05_garrik_kizi", "Kızı Garrik'in kızı olarak tanı; ona kurtardığın babayı anlat.", s06,
          stats={"hunger": 14, "thirst": 10}, flags=["garrik_kizi_babasini_buldu"], req=["garrik_kurtuldu"]),
        C("c05_garrik_sakat_kiz", "Sakat kalmış Garrik'in kızına babasının sağ olduğunu söyle.", s06,
          stats={"hunger": 10}, flags=["garrik_kizi_umit_etti"], req=["garrik_sakat"]),
        C("c05_garrik_oldu_kiz", "Garrik'in kızına babasının ölümünü yalan söylemeden anlat.", s06,
          stats={"health": -4}, flags=["garrik_kizi_gercegi_ogrendi"], req=["garrik_oldu"]),
        R("c05_kamp_ara", "Kampın tenha çadırlarında kimsenin görmediği erzak ara: bıçaklı bir sahip seni yaralayabilir, ama ölen bir yolcunun kesesi kıtlıkta bir servet.", s06, [
            ("Bir çadır sahibi bıçakla çıkıyor. Yara alıp geri çekiliyorsun.", {"health": -16}, ["kamp_hirsizlik_yakalandi"]),
            ("Hiçbir şey bulamıyorsun; üstelik biri seni görmüş gibi.", {"hunger": -3}, []),
            ("Bir torba kuru yemiş çalıyorsun, utancı midene ağır geliyor.", {"hunger": 12}, ["kamp_hirsizligi"]),
            ("Yetim bir sandıkta kurutulmuş meyve ve birkaç bakır buluyorsun.", {"hunger": 18, "thirst": 6, "gold": 8}, []),
            ("Ölmüş bir yolcunun bıraktığı kese: erzak ve ağır bir altın kesesi. Yolcunun gözleri hâlâ açık, ama seni izlemiyor.", {"hunger": 20, "gold": 20}, ["olu_yolcu_kesesi"]),
        ], tag="stealth"),
        C("c05_gec", "Kampı olduğu gibi bırakıp ilerle.", s06, flags=["kampi_atladi"]),
    ]))

# ================================================================ S06
scenes.append(scene(
    s06, "Bataklık Rehberi Yuna", "batak_rehber_kulubesi", "rehber_yuna", "amb_batak_su",
    [
        N("Kampın hemen ötesinde, kazıklar üstünde bir kulübe duruyor. Kapısında bir fener, çatısında çınlayan kurutulmuş kurbağa kemikleri. Eşikte oturan kısa saçlı genç kadın, bakışlarıyla seni tartıyor: kaç adım yürüyeceğini, nerede çökeceğini."),
        V("Yuna", "Rehber Yuna. Sisli Bataklık'ta on beş yıl yürüdüm; sisin altında yirmi yedi gömülü köy sayarım. Karantina kapısına çıkan tek güvenli yolu bilirim. Ücret on beş altın."),
        V("Yuna", "Tek başına yürürsen yollar seni bataklığın altındaki yatağa götürür. Bu sular yürüyenleri yer; boş yere yutmaz, hepsini sayar."),
        N("Kulübenin duvarında kemik işaretler asılı; her biri, onun yürüttüğü ve geri getiremediği bir yolcu için."),
    ],
    [
        C("c06_yuna_tut", "Yuna'yı rehber tut (15 altın): güvenli geçidi o bilir.", s07,
          stats={"gold": -15}, flags=["yuna_rehber_tutuldu"], gold=15),
        R("c06_yuna_ikna", "Rehberliği daha az altına yapması için ikna et: sert bir kadın, ama sözün doğru yere değerse kapıyı sana açar.", s07, [
            ("Yuna hakareti hiç ayıp bulmuyor; kapıyı yüzüne çarpıp seni dışarıda bırakıyor.", {"health": -4}, ["yuna_kizdi"]),
            ("Yuna omuz silkiyor: 'Fiyat fiyattır.' Hiçbir şey kazanmıyorsun.", {}, ["yuna_reddetti"]),
            ("Yuna on iki altına inip rehber oluyor.", {"gold": -12}, ["yuna_rehber_tutuldu"]),
            ("Yuna sana bir yol haritası bırakıp ücretsiz yönlendiriyor.", {"hunger": -2}, ["yuna_haritasi_alindi"]),
            ("Zarı gören Yuna ürperiyor, ücret almıyor: 'Çatlak yüzün sahibi buradan geçti.' Yolunu açıp sana bir kese altın ve Kefe izi veriyor.", {"fate_tokens": 1, "gold": 15}, ["yuna_rehber_tutuldu", "yuna_zari_gordu", "kefe_izi_yuna"]),
        ], tag="social"),
        C("c06_sevra_sor", "Kefe Rahibeleri'nin buradan geçip geçmediğini sor.", s07,
          flags=["yuna_sevra_bilgisi", "kefe_izi_yuna"], req=["sevra_kiz_kardesi_otuz_altinci"]),
        C("c06_pinar_sor", "Daha önce bulduğun pınarın yerini ona göster; karşılığında su iste.", s07,
          stats={"thirst": 20}, flags=["yuna_pinar_dostu"], req=["batak_pinari_bulundu"]),
        C("c06_yalniz", "Tek başına yürümeyi seç.", s07, flags=["yuna_yok_sayildi"]),
    ]))

# ================================================================ S07
scenes.append(scene(
    s07, "Muhafız Pell'in Barikatı", "karantina_barikati", "muhafiz_pell", "amb_karantina_can",
    [
        N("Ahşap yol iki sivri uçlu kazığın arasında kapanıyor. Önünde bir barikat, arkasında üç nöbetçi, ortada ağzına yüz bezi bağlamış bir adam duruyor: Karantina Muhafızı Pell. Meşalelerin ışığı, kürkünün üstünde kızıl lekeler bırakıyor."),
        V("Pell", "Dur. Damga göster. Şüpheli bataklık işaretin varsa söyle. Karantina yüzünden benim bile karım yirmi gündür evimden uzakta."),
        V("Pell", "Kimsenin geçmesine izin yok; ama yolun iki ucunda iki bin kişi var. Yapabilirsem hepsini sıraya koyardım."),
        N("Yüz bezinin üstünden gözleri yorgun ve sinirli. Sahiden bir sorumluluk altında ezilmiş biri; belki de komuta ettiği şeyden çok, ona sahip çıkmaya çalışan."),
    ],
    [
        C("c07_damga", "Karantina damgasını göster.", s08,
          flags=["pell_gecis_izni"], req=["karantina_damgasi_alindi"]),
        C("c07_nobetci", "Köprüdeki nöbetçinin minnetini hatırlat.", s08,
          stats={"thirst": 10}, flags=["pell_gecis_izni", "pell_nobetci_bilgisi"], req=["nobetci_minneti"]),
        C("c07_varn_cagri", "Kaptan Varn'ın seni not ettiğini söyle.", s08,
          stats={"health": -3}, flags=["pell_varn_bilgisi", "pell_dikkat_cekti"], req=["kaptan_varn_sarsildi"]),
        C("c07_rusvet", "Pell'e rüşvet ver (15 altın).", s08,
          stats={"gold": -15}, flags=["pell_rusveti_alindi", "pell_gecis_izni"], gold=15),
        R("c07_gizlice", "Barikatın kenarındaki çürük kazıkların arasından gizlice geç: yakalanırsan nöbetçiler seni suya iter, ama sis seni örtebilir.", s08, [
            ("Pell'in adamları seni suya itip dövüyor; yarı baygın biçimde sazlığa atılıyorsun.", {"health": -20, "thirst": 4}, ["pell_dikkat_cekti", "barikatta_yakalandi"]),
            ("Seni görüyorlar ama kovalamıyorlar; omuzlarına ağır bir yük, boşa harcanmış zaman.", {"health": -6}, ["pell_dikkat_cekti"]),
            ("Dikkat çekmeden yan patikadan çıkıyorsun.", {}, ["barikat_gizlice_asildi"]),
            ("Sis seni örtüyor; nöbetçiler başka yöne bakıyor. Bir nöbetçinin bıraktığı küçük bir kese yolda duruyor.", {"gold": 6}, ["barikat_gizlice_asildi"]),
            ("Nöbetçilerden biri zarı görüp gözlerini kaçırıyor: 'Geç.' Barikatın ardında ceket cebine saklı bir kese bırakılmış.", {"fate_tokens": 1, "gold": 10}, ["barikat_gizlice_asildi", "pell_zari_gordu"]),
        ], tag="stealth"),
        C("c07_pell_dinle", "Pell'in derdini dinle; karantina nöbetinden bahsetmesini sağla.", s08,
          stats={"hunger": -3}, flags=["pell_derdi_dinlendi"]),
    ]))

# ================================================================ S08
scenes.append(scene(
    s08, "Çürük Sazlıklar", "curuk_sazlik", None, "amb_batak_su",
    [
        N("Barikatın ardında ahşap yol çürümüş; bir kısmı suya gömülü, bir kısmı sazlara dolanmış. Havada tatlı, bayat, boğucu bir koku var: çürüyen bitkiler ve bir şey daha."),
        N("Sis, burada yer yer sarıya dönüyor. Soluduğunda ağzında bir metal tadı kalıyor; gözlerin yaşarıyor, ciğerlerin yanıyor. Sazlar hem seni saklıyor hem de her adımda sana bir şey fısıldıyor."),
        N("Bir yerde sazların arasına dolanmış bir ceset görüyorsun. Karantina muhafızı üniformasının kalıntıları üstünde; kolları hâlâ sıkıca bir çuval tutuyor. Yüzü bezle örtülü."),
        N("Cesedin göğsünde, çürümüş kürkün altında sağlam bir deri yelek parlıyor. Birisi ya bunu çıkarmaya cesaret edememiş ya da geri dönmeye vakti kalmamış."),
    ],
    [
        R("c08_cuvali_al", "Cesedin sıkıca tuttuğu çuvalı ve sağlam yeleği çekip almayı dene: sazların altında zehirli gaz birikmiş olabilir, ama bir muhafızın deri yeleği ve çuvalı seni bataklıkta uzun süre taşır.", s09, [
            ("Ceset suya devriliyor, çuvaldan gaz çıkıyor. Zehirli soluklarla öksürerek kaçıyorsun.", {"health": -20, "thirst": -6}, ["batak_gazi_solundu"]),
            ("Çuval boş çıkıyor; ama yakında bir şey sana bakıyor gibi hissediyorsun.", {"health": -4}, []),
            ("Çuvalda yalnızca bir avuç çürük ekmek ve birkaç bakır var.", {"hunger": 8, "gold": 5, "health": -4}, []),
            ("Çuvalda temiz bir tuz bloku, kurutulmuş balık ve bir kese var; yeleğe dokunmaya cesaret edemiyorsun.", {"hunger": 18, "gold": 15, "thirst": -3}, ["ceset_cuvali_alindi"]),
            ("Çuvalda bir hazine kesesi, yanında bir not: 'Kapı yalnızca yetmişinci günde açılır.' Cesedin sağlam deri yeleğini de soyuyorsun; hâlâ bir ölünün sıcaklığını taşıyor gibi.", {"gold": 25, "hunger": 10}, ["ceset_cuvali_alindi", "karantina_kapisi_notu", "muhafiz_yeleki_alindi"], ["deri_yelek"]),
        ], tag="trap"),
        C("c08_rehber_yolu", "Yuna'nın gösterdiği güvenli yoldan yürü.", s09,
          flags=["guvenli_yoldan_yurundu"], req=["yuna_rehber_tutuldu"]),
        C("c08_matara_yika", "Matarandan bir bezi ıslat; yüzünü ört ve gaza karşı nefes al.", s09,
          stats={"thirst": -6}, flags=["bezle_nefes_alindi"], req=["temiz_su_matarasi_alindi"]),
        C("c08_hizli_gec", "Nefesini tutup koşar adım geç.", s09,
          stats={"health": -10, "thirst": -4}, flags=["sazlikta_kosuldu"]),
    ]))

# ================================================================ S09
scenes.append(scene(
    s09, "Kaçakçı Kayığı", "kara_su_kanali", "kayikci_dorn", "amb_kayik_su",
    [
        N("Ahşap yol bir kanala çarpıp kesiliyor: Kara Su Kanalı. Karşı kıyı sisin içinde belli belirsiz. Kıyıda bir kayık bağlı. Tanıdık bir bakır halka sisin içinden parlıyor: Dorn buraya senden önce varmış."),
        V("Dorn", "Köprü yıkıldı. Kimse yüzemez; sular bir şey yiyor. Kayık on iki altın ve sorusuz yolculuk."),
        V("Dorn", "Ya da kenardan dolaşırsın. Üç gün sürer, ama kemiklerin kuru kalır."),
        N("Kayığın dibinde ıslak çuvallar duruyor ve çuvalların üstünde, şapkasını yüzüne indirmiş, başka bir yolcu sessizce oturuyor. Kıpırdamıyor; nefes alıp almadığı bile belli değil."),
    ],
    [
        C("c09_kayik_bin", "Kayığa bin (12 altın): güvenli geçiş.", s10,
          stats={"gold": -12, "thirst": -3}, flags=["kayikla_gecildi"], gold=12),
        R("c09_yuzerek_gec", "Kanalı yüzerek geçmeyi dene: sular seni dibe çekebilir, ama batık kayığın sandığına denk gelirsen kıyıya servetle çıkarsın.", s10, [
            ("Sular seni aşağı çekiyor; bir şey ayağından yakalıyor. Yarı boğulmuş vaziyette karşı kıyıya vuruyorsun.", {"health": -28, "thirst": 6, "hunger": -5}, ["kanalda_boguldu"]),
            ("Su akıntısı seni sürüklüyor; yorgun düşüp zar zor çıkıyorsun.", {"health": -14, "hunger": -6}, []),
            ("Kanalı güçlükle geçiyorsun, ıslak ve donmuş.", {"health": -5, "thirst": 2}, []),
            ("Kolayca geçiyorsun; suyun altından bir şey seni itiyor. Ayağın batık bir sandığın kapağına çarpıyor ve birkaç sikke avucuna giriyor.", {"gold": 15}, ["kanalin_gizemli_yardimi"]),
            ("Suyun altında bir el seni karşıya itiyor; yüzünü görmüyorsun. Zar ısınıyor. Dipte batık bir kayığın sandığı: içinde ağır, sudan çıkmış altınlar.", {"fate_tokens": 1, "health": 4, "gold": 25}, ["kanalin_gizemli_yardimi", "kanalda_el_goruldu"]),
        ], tag="survival"),
        C("c09_dorn_dost", "Dorn'a daha önce yaptığınız anlaşmayı hatırlat.", s10,
          stats={"thirst": 10}, flags=["kayikla_gecildi", "dorn_ucretsiz_gecis"], req=["dorn_dostu"]),
        C("c09_yolcu_sor", "Kayıktaki şapkalı yolcuya kim olduğunu sor (kayık ücreti 12 altın).", s10,
          stats={"gold": -12, "thirst": -2}, flags=["sapkali_yolcu_soruldu", "kayikla_gecildi"], req=["kule_maskesi_bulundu"], gold=12),
        C("c09_dolas", "Kanalın kenarından dolaşarak güvenli ama yorucu yolu seç.", s10,
          stats={"hunger": -10, "thirst": -8}, flags=["kanal_dolasildi"]),
    ]))

# ================================================================ S10  (satıcı yok: kara pazar, kumar, hırsızlık)
scenes.append(scene(
    s10, "Kıtlık Pazarı", "kitlik_pazari", None, "amb_pazar_mirilti",
    [
        N("Karşı kıyıda bir hurda mavna, bir pazar kuruyor. Üstünde yarım düzine tezgâh, her biri bir çuval erzak, bir tutam umut. Kıtlık, fiyatları dişlerinin arasında sıkıyor: burada altın yetmiyor, çünkü satacak hiçbir şey kalmamış."),
        N("Bir tüccar, bakır bir kâse içinde bataklık suyu gösteriyor; üstünde mavi kireçle 'AYRIŞTIRILMIŞ' yazıyor, hiç kimse kâseye elini sürmüyor. Bir başkası, kurutulmuş sıçan etini kuş diye yağlıyor. En arkada, kalın bir branda altında kilitli bir ambar: kimsenin yaklaşmaya cesaret edemediği yer."),
        V("Tezgâhtar", "Burada alınmış şey yok, yolcu; yalnızca el değiştirmiş şeyler var. Altının varsa zar oyna; yoksa ambara yaklaşma."),
        N("Ambarın kapısında dövme bir terazi: karantina mührü. Birisi onu kırmaya çalışmış; ahşap oyulmuş, ama kilit hâlâ sağlam."),
    ],
    [
        R("c10_zar_oyunu", "Tezgâhtarla bir tur zar oyna: hileli zarla kaybedebilirsin, ama kazanırsan masadaki bütün altın senin olur.", s11, [
            ("Tezgâhtar hileli bir zar kullanıyor; kaybediyorsun ve dalga geçiliyorsun.", {"gold": -12, "health": -3}, ["pazar_hile_yedi"]),
            ("Tezgâhtar kazanıyor; birkaç altın kaybediyorsun.", {"gold": -6}, []),
            ("Berabere; kimse kazanmıyor.", {}, []),
            ("Kazanıyorsun; tezgâhtar küfrederek altınını sürüyor.", {"gold": 15, "hunger": 6}, ["pazar_zar_kazandi"]),
            ("Zar taşın dibinde çatlak yüzünü gösteriyor; tezgâhtar dehşetle bütün masasını sürüyor.", {"gold": 28, "hunger": 15, "thirst": 10, "fate_tokens": 1}, ["pazar_zar_kazandi", "pazar_zari_gordu"]),
        ]),
        R("c10_pazar_ambari", "Gece boyunca ambarın arkasından sızıp karantina mühürlü sandıkları kurcala: yakalanırsan nöbetçiler seni suya atar, ama içeride kıtlığın gerçek hazinesi var.", s11, [
            ("Nöbetçiler seni yakalayıp ambarın duvarına çarpıyor. Burnundan kan akarken suya atılıyorsun.", {"health": -14}, ["pazar_ambar_yakalandi"]),
            ("Kilit çok sağlam; ancak duvarın dibinden birkaç çürük ekmek çalabiliyorsun.", {"hunger": 6}, ["pazar_ambari_soyuldu"]),
            ("Ambardan kuru et ve peksimet çalıp gölgeye karışıyorsun.", {"hunger": 18, "thirst": 6}, ["pazar_ambari_soyuldu"]),
            ("Ambarın içinde karantina kasası: içinde altın ve bir şişe şifa merhemi.", {"gold": 18}, ["pazar_ambari_soyuldu"], ["sifa_merhemi"]),
            ("Ambarın dibinde mühürlü bir sandık: karantinanın kaçak maaş kesesi, ağır, soğuk ve altın dolu. Yanında bir şişe panzehir.", {"gold": 28, "hunger": 10}, ["pazar_ambari_soyuldu", "pazar_takasi_yapildi"], ["panzehir"]),
        ], tag="stealth"),
        C("c10_kervan_hazine", "Enkazdan aldığın kervan sikkelerini kara pazara sür; en değerli olanları altına çevir.", s11,
          stats={"gold": 20}, flags=["pazar_takasi_yapildi"], req=["kervan_hazinesi_bulundu"]),
        C("c10_pas", "Hiçbir şeye bulaşmadan pazardan ayrıl.", s11, flags=["pazar_atlandi"]),
    ]))

# ================================================================ S11
scenes.append(scene(
    s11, "Veba Evi", "veba_evi", None, "amb_veba_inleme",
    [
        N("Pazarın arkasında, kapısı kırmızı kireçle işaretlenmiş uzun bir ev duruyor: Veba Evi. İçeriden inlemeler, öksürükler ve çok kısık bir ilahi geliyor. Kapının önünde, yüzü bezle örtülü bir rahibe tahta bir kâseyle çorba dağıtıyor."),
        V("Rahibe", "İçeri girenin çıkması yok. Ama çıkmayacak olanlara bir yudum su vermek yasak değil. Verecek bir şeyin var mı?"),
        N("Duvarda, mezarcı arabalarının tahta işaretleri yan yana sıralanmış. Her işaretin üstünde ince bir çentik: günlük ölü sayısı. Çentikler artıyor, artıyor, ve bir noktadan sonra sayılmaz oluyor."),
        N("İçeriden gelen ilahinin sözleri Kefe'ye ait. Sevra'nın tespihinde duyduğun aynı kelimeler, aynı yarım kalmış hece: 'Terazi şaşırdı...'"),
    ],
    [
        R("c11_hastalara_yardim", "İçeri girip hastalara su ve ekmek dağıtmaya yardım et: hastalık sana bulaşabilir, ama rahibenin minneti ve gizli bir Kefe duası kaderini değiştirebilir.", s12, [
            ("Hastalık sana bulaşıyor; gece boyunca titreyerek yürüyorsun.", {"health": -24, "hunger": -6, "thirst": -6}, ["veba_bulasti"]),
            ("Bir hasta seni elinden kavrıyor; ürperiyorsun ama sağ çıkıyorsun.", {"health": -10}, ["veba_evine_girildi"]),
            ("Hastaların ellerini tutup su veriyorsun; rahibe sana minnetle bakıyor.", {"health": -3, "hunger": 6}, ["veba_evine_girildi", "rahibe_minnetli"]),
            ("Bir hasta, ölmeden önce sana yolun sırrını fısıldıyor.", {"hunger": 10, "thirst": 8}, ["veba_evine_girildi", "rahibe_minnetli", "veba_evinden_sir_alindi"]),
            ("Rahibe zarı görüp alnına dokunuyor: 'Kefe seninle.' Sana bir şifa duası okuyor ve eline şifa otu merhemi bırakıyor.", {"health": 14, "fate_tokens": 1}, ["veba_evine_girildi", "rahibe_minnetli", "kefe_duasi_alindi"], ["sifa_merhemi"]),
        ], tag="survival"),
        R("c11_olu_cebi", "Pazarın arka sokağındaki ölülerin cebini yokla: veba kapabilirsin, ama ölüler altınlarını yanlarında götürmemiş olabilir.", s12, [
            ("Bir ölünün cebinden sana bir şey geçiyor; hastalık tutuyor ve ellerin yanıyor.", {"health": -18, "thirst": -4}, ["veba_bulasti", "olu_cebi_arandi"]),
            ("Hiçbir şey bulamıyorsun; ölülerin gözleri seni izliyor.", {"health": -3}, ["olu_cebi_arandi"]),
            ("Birkaç bakır buluyorsun; utanç seni geri çekmiyor.", {"gold": 6}, ["olu_cebi_arandi"]),
            ("Bir tüccarın göğüs cebinde ağır bir altın kese buluyorsun.", {"gold": 16}, ["olu_cebi_arandi"]),
            ("Ölü bir kervancının kuşağında hâlâ sıkı duran bir kese ve içinde bir kemik şişe: panzehir.", {"gold": 22}, ["olu_cebi_arandi"], ["panzehir"]),
        ], tag="survival"),
        C("c11_altin_birak", "Hastalar için 5 altın bırak.", s12,
          stats={"gold": -5}, flags=["veba_evine_altin_birakildi", "rahibe_minnetli"], gold=5),
        C("c11_oss_arabasi", "Mezar arabalarının işaretlerinde Oss'un damgasını tanı; ona selam gönder.", s12,
          flags=["oss_selami_gonderildi"], req=["oss_a_yardim_edildi"]),
        C("c11_kefe_sor", "Rahibeye Sevra'yı ve Kefe Rahibeleri'ni sor.", s12,
          stats={"thirst": 6}, flags=["kefe_izi_bulundu", "veba_evinden_sir_alindi"], req=["sevra_hikayesini_dinledi"]),
        C("c11_gec", "Kapıdan geri dön; hastalığa yaklaşma.", s12, flags=["veba_evinden_uzak_durdu"]),
    ]))

# ================================================================ S12
scenes.append(scene(
    s12, "Bataklık Gecesi", "batak_gece_kulubesi", None, "amb_gece_batak",
    [
        N("Gece, sis koyulaşıyor. Kazıklar üstünde terk edilmiş bir avcı kulübesi buluyorsun: tavan eğri, ocağın külü ıslak, ama duvarları var. Dışarıda su, yutkunur gibi sesler çıkarıyor; her yutkunuşun ardından uzak bir çan bir kez çalıyor."),
        N("Ateş yakıp yakmayacağına karar vermeden önce, yine o ayak seslerini duyuyorsun. Kulübenin etrafında yavaş yavaş dönüyorlar; ritimleri, kendi nefesinin ritmi. Kapıyı kimse çalmıyor ama eşiğin altından soğuk bir hava sızıyor."),
        V("Kendi Sesin", "Uyuma. Uyursan ben içeri girerim. Ama uyumazsan yarın yürüyemezsin. Seç."),
        N("Köşede, eski bir avcının sandığı duruyor; kapağı yarı açık, kilidi paslanmış. Avcı gitmiş; ya da sandığı bırakıp gitmeye mecbur kalmış."),
    ],
    [
        R("c12_uyu", "Ocağı yak ve uyumaya çalış: ayak sesleri rüyana sızarsa yarın daha kötü kalkarsın, ama doğru uyursan zarın bir kapıyı gösterir.", s13, [
            ("Rüyanda aynı ayak sesleri sana ad takıyor; uyandığında ağzında kan tadı var.", {"health": -16, "hunger": -5, "thirst": -5}, ["ruya_kabusu_gun2"]),
            ("Rahatsız, bölünmüş bir uyku; hiç dinlenmeden kalkıyorsun.", {"health": -4}, []),
            ("Kısa ama derin bir uyku; sabaha biraz dinç çıkıyorsun.", {"health": 6}, ["gece_dinlendi"]),
            ("Rüyanda kulübenin bir köşesinde seni izleyen çatlak yüzlü kadın var; ona selam veriyorsun.", {"health": 10}, ["gece_dinlendi", "ruya_siluet_gun2"]),
            ("Rüyada kule anahtarını elinde buluyorsun; uyandığında avucunda soğuk bir demir izi.", {"health": 12, "fate_tokens": 1}, ["gece_dinlendi", "kule_anahtari_izi", "ruya_siluet_gun2"]),
        ], tag="survival"),
        R("c12_sandik_ara", "Avcının eski sandığını ara: paslı kilit parmaklarını koparabilir, ama avcı bataklığın tüm sırlarını bu sandığa tıkmış olabilir.", s13, [
            ("Paslı kilit elini ısırıyor; zehirli bir diken parmağını deliyor.", {"health": -12}, []),
            ("Sandık boş; yalnızca kuru yosun ve kırık bir tuzak.", {}, []),
            ("Sandıkta kuru ot ve birkaç bakır buluyorsun.", {"hunger": 8, "gold": 6}, ["avci_sandigi_arandi"]),
            ("Sandığın dibinde kurutulmuş balık, bir kese bakır ve avcının notları.", {"hunger": 14, "gold": 15}, ["avci_sandigi_arandi"]),
            ("Sandığın çift dibini kaldırıyorsun: altında sağlam bir deri heybe, eski avcının hazine kesesi ve kemik işaretli bir harita. Heybe, çantana tam oturuyor.", {"gold": 20}, ["avci_sandigi_arandi", "avci_heybesi_bulundu"], ["deri_heybe"]),
        ], tag="survival"),
        C("c12_sese_cevap", "Ayak seslerine cevap ver: 'Kimsin?'", s13,
          stats={"health": -5}, flags=["ayak_sesine_cevap_verildi"]),
        C("c12_sese_sirt", "Ateşi söndür, sese sırtını dön, karanlıkta bekle.", s13,
          stats={"health": -3, "thirst": -3}, flags=["karanlikta_beklendi"]),
    ]))

# ================================================================ S13
scenes.append(scene(
    s13, "Kapıya Giden Son Hat", "karantina_kapisi_yolu", None, "amb_karantina_can",
    [
        N("Sabah, bataklığın sonunda uzun bir taş yol beliriyor. Sağ ve sol tarafta ahşap iskeleler yükseliyor; iskelelerin üstünde yüzlerce çıplak kazık, her birinin ucunda bir kafatası. Karantina kapısına giden son hattın sınırları bunlar."),
        N("Uzakta, sisin içinde iri bir taş yapı seçiliyor: Karantina Kapısı. Üstünde nöbetçi fenerleri, altında sonu görünmeyen bir bekleyen kuyruk. Hava, çürük ekmek ve yağlı dumanla ağır."),
        V("Kendi Sesin", "Kapı seni içeri almayabilir. Ama ben seni dışarıda bırakmam. Hazırlan."),
        N("Cebindeki zar bir kez çarpıyor ve sonra sessizleşiyor. Kazıkların dibinde, geçmiş yolcuların kemikleriyle birlikte unuttuğu şeyler duruyor: keseler, kemik tılsımlar, eski bir mektup."),
    ],
    [
        R("c13_kuyruga_gir", "Kuyruğun arasından sıyrılıp öne geçmeye çalış: bekleyenler seni dövebilir, ama kuyruktaki biri seni tanıyıp yer açabilir.", NEXT_CHAPTER_SCENE, [
            ("Kuyruktakiler seni yakalayıp dövüyor; kapıya yarı baygın varıyorsun.", {"health": -20}, ["kuyrukta_dovuldu"]),
            ("Seni geri itiyorlar ama yine de sıranın ortasına yerleşiyorsun.", {"health": -5}, []),
            ("Kimseyle kavga etmeden ilerliyorsun.", {}, ["kuyrukta_ilerledi"]),
            ("Kuyruktaki biri seni tanıyıp yer açıyor.", {"hunger": 6}, ["kuyrukta_ilerledi", "kuyrukta_tanindi"]),
            ("Zarı gören bekleyenler yol veriyor; nöbetçiler fısıldaşıyor.", {"fate_tokens": 1}, ["kuyrukta_ilerledi", "kuyrukta_zari_gordu"]),
        ], tag="social"),
        R("c13_kazik_ara", "Kafatası kazıklarının dibindeki eski yolcu eşyalarını ara: çürük iskele çökebilir, ama kapıya varamayanlar altınlarını yanlarında bırakmış olabilir.", NEXT_CHAPTER_SCENE, [
            ("İskele çöküyor; kazıkların arasına düşüp yaralanıyorsun.", {"health": -14}, []),
            ("Kemikten başka bir şey bulamıyorsun.", {"hunger": -2}, []),
            ("Birkaç bakır ve kuru ekmek buluyorsun.", {"hunger": 8, "gold": 6}, []),
            ("Bir kazığın dibinde eski bir kese: ağır, soğuk ve dolu.", {"gold": 16}, ["kazik_keseleri_bulundu"]),
            ("En yüksek kazığın dibinde bir yolcunun kemik tılsımı ve ağır bir kese: kimse buraya kadar çıkamamış.", {"gold": 22, "fate_tokens": 1}, ["kazik_keseleri_bulundu"]),
        ], tag="trap"),
        C("c13_garrik_mektup", "Garrik'in kızının sana verdiği haberi kapı nöbetçisine ilet.", NEXT_CHAPTER_SCENE,
          stats={"hunger": 8}, flags=["garrik_mektubu_iletildi"], req=["garrik_kizi_babasini_buldu"]),
        C("c13_yuna_son", "Yuna'dan son bir uyarıyı dinle.", NEXT_CHAPTER_SCENE,
          flags=["yuna_son_uyarisi"], req=["yuna_rehber_tutuldu"]),
        C("c13_dorn_notu", "Dorn'un bıraktığı notu aç: 'Kapı yalnızca sırayı bilene açılır.'", NEXT_CHAPTER_SCENE,
          flags=["dorn_notu_okundu"], req=["dorn_dostu"]),
        C("c13_dogrudan", "Kuyruğa katıl; sıranı bekle.", NEXT_CHAPTER_SCENE,
          stats={"thirst": -2}, flags=["kuyruga_girildi"]),
    ]))

# ================================================================ S14
scenes.append(scene(
    NEXT_CHAPTER_SCENE, "Karantina Kapısı", "karantina_kapisi", "yargic_orwen", "amb_kapi_gong",
    [
        N("Kapı, bir kapıdan çok bir ağız. Kara taştan iki kule, aralarında demir dişli bir kanat; üstünde kemikten oyulmuş tek bir kelime: ARINMA. Kuyruk kapının önünde yılan gibi kıvrılıp bekliyor, her yirmi kişide bir kapı gonguyla birini içeri alıyor."),
        N("Kapının gölgesinde oturan, kırmızı kürkle kaplı bir adam sorguyu yönetiyor: Karantina Yargıcı Orwen. Elinde tahta bir tokmak ve yanında bir tartı; her yolcunun boğazına bakıyor, cebine bakıyor, adına bakıyor."),
        V("Orwen", "Kapıdan üç tür insan geçer: temizler, ödeyenler ve bilenler. Hangisisin? Ve yalan söyleme; tartı yalanın ağırlığını bilir."),
        N("Sırada senden önce gelenler tartıdan geçerken biri yere yığılıyor. Orwen, gözünü kırpmadan tokmağını vuruyor: 'Sıradaki.'"),
        N("Tartının kefesinde, taşla dolu bir tabak duruyor. Yolcular her gün buraya bir şey bırakıyor: bir yüzük, bir saç tutamı, bir söz. Kapı, bırakılan şeye göre açılıyor."),
    ],
    [
        C("c14_damga", "Karantina damgasını göster.", s15,
          flags=["kapi_damgayla_gecildi"], req=["karantina_damgasi_alindi"]),
        C("c14_pell_muhru", "Muhafız Pell'in verdiği geçiş iznini ibraz et.", s15,
          flags=["kapi_pell_muhruyle_gecildi"], req=["pell_gecis_izni"]),
        C("c14_garrik_sozu", "Garrik'in kızının haberini ve adını an; Orwen'in yüzü değişsin.", s15,
          stats={"hunger": 6}, flags=["kapi_garrik_sozuyle_gecildi"], req=["garrik_mektubu_iletildi"]),
        C("c14_dorn_sirasi", "Dorn'un notundaki sırayı fısılda: 'Sırayı bilen geçer.'", s15,
          flags=["kapi_gizli_sira_bilindi"], req=["dorn_notu_okundu"]),
        C("c14_panzehir", "Hastalık şüphesine karşı panzehir şişesini göster.", s15,
          flags=["kapi_panzehirle_gecildi"], req=["veba_bulasti", "panzehir_alindi"]),
        C("c14_rusvet", "Orwen'in tartısına gizlice 15 altın bırak.", s15,
          stats={"gold": -15}, flags=["kapi_rusvetle_gecildi", "orwen_rusveti_aldi"], gold=15),
        R("c14_yargic_ikna", "Orwen'i sözle ikna et; yolculuğun kıtlığı bitirmek için olduğunu söyle: yalan söylersen tartı seni ele verir, ama ikna edersen kapı açılır.", s15, [
            ("Orwen yüzünü eğiyor: 'Yalan.' Tartı yana yatıyor; iki nöbetçi seni yere yıkıp ceza kemiğini boynuna asıyor.", {"health": -20, "gold": -8}, ["orwen_yalani_yakaladi"]),
            ("Orwen bir saat seni tartının önünde bekletiyor. Sonunda 'Geç' diyor ama gözleri seni bırakmıyor.", {"hunger": -6, "thirst": -6}, ["orwen_dikkat_cekti"]),
            ("Orwen kısa bir hükümle seni sıraya alıyor.", {}, ["kapi_sozle_gecildi"]),
            ("Orwen sözlerinden etkileniyor; yanındaki sürahiden bir su ikram ediyor.", {"thirst": 14}, ["kapi_sozle_gecildi", "orwen_minnetli"]),
            ("Orwen zarın izini cebinde görüp sesini alçaltıyor: 'Çatlak yüzün yolcusu. Geç; tartıyı kimseye göstermem.' Tartı kefesindeki ağır bir keseyi sana bırakıyor.", {"fate_tokens": 1, "thirst": 8, "gold": 15}, ["kapi_sozle_gecildi", "orwen_minnetli", "orwen_zari_gordu"]),
        ], tag="social"),
        R("c14_gizli_gecit", "Kuyruğun kenarındaki taş lağımdan gizlice içeri sızmayı dene: lağım hastalık kapmana yol açabilir, ama içinde Kefe'nin sakladığı bir şey olabilir.", s15, [
            ("Lağımın kafesi çürük çıkıyor; çamurlu pislikte boğulacak gibi olup zorla çıkıyorsun. Hastalık kapıyor.", {"health": -22, "thirst": -6}, ["lagimda_hastalandi", "veba_bulasti"]),
            ("Lağımda bir sıçan sürüsüyle karşılaşıp ısırılıyorsun.", {"health": -10}, ["sican_isirigi"]),
            ("Dar ve iğrenç ama sorunsuz bir geçiş.", {"thirst": -3}, ["kapi_lagimla_gecildi"]),
            ("Lağımın ucunda bir nöbetçi göz yumuyor.", {}, ["kapi_lagimla_gecildi", "lagim_nobetcisi_minneti"]),
            ("Lağımın duvarında Kefe işaretli bir taş buluyorsun; arkasında kuru erzak ve ağır bir kese saklı.", {"hunger": 16, "thirst": 8, "gold": 18}, ["kapi_lagimla_gecildi", "kefe_lagim_isareti"]),
        ], tag="stealth"),
        C("c14_kuyruk", "Sıranı bekle; tartıya çıkarken kaderine güven.", s15,
          stats={"hunger": -8, "thirst": -8}, flags=["kapi_kuyrukta_beklendi"]),
    ]))

# ================================================================ S15  (TİCARET 1/2)
scenes.append(scene(
    s15, "Kapı Ardı Avlusu", "kapi_ardi_avlusu", None, "amb_pazar_mirilti",
    [
        N("Kapının ardı bir kurtuluş değil, ikinci bir bekleme odası: sivri taşlarla çevrili, ortasında kuru bir çeşmenin etrafında kıvrılmış yüzlerce yolcu. Duvarlara kireçle yazılmış sıra numaraları, altlarında silinmiş adlar."),
        N("Avlunun köşesinde karantina revirinin ikramı: yarısı boş bir sepet ekmek, bir fıçı su ve bir tahta tabure üstünde, kolu bandajlı bir hemşire. Devlet hizmeti olduğunu söylüyorlar; fiyat tahtası ise başka bir şey söylüyor."),
        N("Revirin yanında, ölü yolcuların eşyalarını toplayıp satan yaşlı bir leşçi kadın oturuyor. Önünde sağlam deri heybeler, yelekler ve boynuz kabzalı bir kılıç var; kimse onlara dokunmuyor, ölülerin sıcaklığı hâlâ üstlerinde."),
        N("Duvardaki ilanın en altında el yazısıyla bir uyarı: 'Ana yol veba arabalarıyla kapalı. Kervan Kavşağı'na yalnızca eski bataklık geçidi gider. Batık Şapel'in gölgesinden kaçının.'"),
    ],
    [
        C("c15_su", "Revir fıçısından su al (10 altın).", s16,
          stats={"gold": -10}, flags=["avluda_su_alindi", "temiz_su_matarasi_alindi"], gold=10, grant=["su_matarasi"]),
        C("c15_ekmek", "Karantina ekmeği ve kurutulmuş et al (12 altın).", s16,
          stats={"gold": -12}, flags=["avluda_ekmek_alindi", "kurutulmus_et_alindi"], gold=12, grant=["kurutulmus_et"]),
        C("c15_merhem", "Hemşireden yara merhemi al (12 altın).", s16,
          stats={"gold": -12}, flags=["merhem_alindi"], gold=12, grant=["sifa_merhemi"]),
        C("c15_panzehir", "Hemşireden panzehir şişesi al (15 altın).", s16,
          stats={"gold": -15}, flags=["panzehir_alindi"], gold=15, grant=["panzehir"]),
        C("c15_deri_heybe", "Leşçi kadından sağlam bir Deri Heybe al (15 altın): çanta 6 slota çıkar.", s16,
          stats={"gold": -15}, flags=["avluda_heybe_alindi"], gold=15, grant=["deri_heybe"]),
        C("c15_deri_yelek", "Leşçi kadından Deri Yelek al (18 altın): çatışma/tuzak hasarı -2.", s16,
          stats={"gold": -18}, flags=["avluda_yelek_alindi"], gold=18, grant=["deri_yelek"]),
        C("c15_veba_tedavi", "Hastalığın için revirde tedavi ol (15 altın).", s16,
          stats={"gold": -15, "health": 22}, flags=["veba_tedavi_edildi"], req=["veba_bulasti"], gold=15),
        C("c15_kefe_duasi", "Hemşireye Veba Evi rahibesinin Kefe duasını fısılda.", s16,
          stats={"thirst": 10}, flags=["hemsire_kefe_bildi"], req=["kefe_duasi_alindi"]),
        C("c15_dorn_adami", "Dorn'un adamına kıyı sözünü hatırlat; kaçak su iste.", s16,
          stats={"thirst": 12}, flags=["dorn_avluda_yardim"], req=["dorn_dostu"]),
        R("c15_revir_dinlen", "Revir köşesinde kimseye görünmeden dinlenmeye çalış: hasta bir yolcu yanına çökebilir, ama hemşirenin sessiz yardımı seni toparlayabilir.", s16, [
            ("Bir hasta kusarak yanına çöküyor; kalan gücünü yitirip daha kötü kalkıyorsun.", {"health": -10, "thirst": -4}, ["avlu_hasta_temasi"]),
            ("Uyku tutmuyor; yarım saat sonra yerinden fırlıyorsun.", {}, []),
            ("Kısa ama dinlendirici bir uyku.", {"health": 6}, ["avluda_dinlendi"]),
            ("Hemşire sana sessizce bir kâse sıcak su getiriyor.", {"health": 8, "thirst": 12}, ["avluda_dinlendi", "hemsire_minnetli"]),
            ("Rüyanda çatlak yüzlü kadın bir şapel kapısını işaret ediyor; uyandığında zar sıcak.", {"health": 10, "fate_tokens": 1}, ["avluda_dinlendi", "ruya_sapel_kapisi"]),
        ], tag="survival"),
        C("c15_cik", "Hiçbir şey almadan bataklık geçidine yönel.", s16, flags=["avlu_atlandi"]),
    ]))

# ================================================================ S16
scenes.append(scene(
    s16, "Derin Bataklık", "derin_bataklik", None, "amb_batak_su",
    [
        N("Eski bataklık geçidi, kapının arkasındaki taş kalkan sonunda ahşap kazıklara dönüşüyor ve karanlık bir su tünelinin içine giriyor. Sazlar insan boyundan uzun; üstlerinde bulutlar gibi sivrisinek bulutu. Bir şey, bu bataklığı insan yürümek için yapmamış."),
        N("Su burada dümdüz, yağ gibi duruyor ve her adımında sıcaklık değişiyor: bir an buz gibi, bir an kan gibi. Bir yerde, suyun altında yavaş yavaş dönen ağır bir çan sesi duyuyorsun. Batık Şapel yakında."),
        V("Kendi Sesin", "Çan çalıyor. Seni çağırıyor. Ama çağıran çan değil; altında duran şey. Dikkat et."),
        N("Işık burada yok oluyor; gün ışığı ile fener ışığı arasındaki fark siliniyor. Yalnızca suyun yüzünde, uzak bir yerde, çok soluk bir yeşil çizgi var."),
    ],
    [
        C("c16_yuna_yolu", "Yuna'nın tanıdığı eski geçidi izle.", s17,
          flags=["yuna_gecidinden_yurundu"], req=["yuna_rehber_tutuldu"]),
        C("c16_fener", "Sisin içinde mavi feneri izle.", s17,
          flags=["fener_sapele_goturdu"], req=["mavi_fener_izlendi"]),
        R("c16_kendi_yolun", "Sazların arasından kendi yolunu bul: yanlış basarsan batakçı seni yutar, ama suyun altındaki kazık sırasını bulursan çan seni şapele kadar götürür ve bir sandık bulursun.", s17, [
            ("Ayağın bir batakçıya takılıyor; sürüklenip yarı boğulmuş vaziyette karaya çıkıyorsun.", {"health": -24, "hunger": -6, "thirst": 4}, ["batakciya_dustu"]),
            ("Yolu kaybedip bir saat dönüp duruyorsun.", {"hunger": -8, "thirst": -8}, ["derin_bataklikta_kayboldu"]),
            ("Zorlu ama doğru bir rota buluyorsun.", {"hunger": -3}, []),
            ("Suyun altında yatan kuru bir kazık sırası buluyorsun; yürümesi kolay. Kazığın dibinde batık bir kese duruyor.", {"gold": 15}, ["kazik_sirasi_bulundu"]),
            ("Bir kuş sürüsü sana yol gösteriyor; çanın yanında temiz bir su gözü ve batık bir sandık buluyorsun.", {"thirst": 24, "health": 5, "gold": 20}, ["kazik_sirasi_bulundu", "sapel_pinari_bulundu"]),
        ], tag="survival"),
        R("c16_cani_izle", "Çan sesinin geldiği yöne doğrudan yürü: ses seni kör bir çukura çekebilir, ama doğru ritmi yakalarsan şapele kısa yoldan varırsın.", s17, [
            ("Çan sesi yön değiştiriyor; seni kör bir çukura çekiyor. Kemiklerine kadar ıslanıp soğuktan titriyorsun.", {"health": -16, "thirst": -4}, ["can_sesi_yanilti"]),
            ("Çanın yönü sürekli değişiyor ama sonunda bir şapel çatısını görüyorsun.", {"hunger": -4}, []),
            ("Çan, adımlarınla aynı ritimde çalıyor; kolayca ilerliyorsun.", {}, ["can_ritmi_duyuldu"]),
            ("Çan seni doğrudan şapele götürüyor.", {"thirst": 4}, ["can_ritmi_duyuldu"]),
            ("Çan, adını söylüyor gibi: bir ses 'Gel' diyor. Zar ısınıp yönü gösteriyor.", {"fate_tokens": 1}, ["can_ritmi_duyuldu", "can_adini_soyledi"]),
        ], tag="lore"),
    ]))

# ================================================================ S17
scenes.append(scene(
    s17, "Batık Şapel", "batik_sapel_girisi", "bekci_ilse", "amb_sapel_su",
    [
        N("Şapel, bataklığın göbeğinde yarı gömülmüş duruyor: çatısının yarısı suyun üstünde, çan kulesi eğik; kapının eşiği su altında. Pencereler kör gözler gibi ışık yutuyor. Girişte yosunla kaplı bir taş merdiven, suyun içine iniyor."),
        N("Merdivenin ucunda, ıslak bir kürkle sarınmış yaşlı bir kadın balık ayıklıyor. Kemikleri kuş gibi ince, ellerinde balık pulları. Seni görünce bıçağını bırakmadan gülümsüyor; gülümsemesi, bir kapının gıcırtısına benziyor."),
        V("Bekçi İlse", "Kapıdan geçen çok oldu, çıkan az. Ama sen zarı taşıyorsun; hissediyorum. Acıktıysan çorbam var. Para almam; ağlarımı topla, ya da bana yeni bir hikâye anlat."),
        N("Çanın sesi yine geliyor. Bu kez daha yakından ve çan kimse çekmeden çalıyor. Her çalışta suyun yüzeyi bir kez titriyor, sanki şapelin altında bir kalp atıyor."),
    ],
    [
        C("c17_hizmet", "İlse'nin balık ağlarını toplamasına yardım et: sırtın ağrır, ama İlse çorbasını bedelsiz verir.", s18,
          stats={"health": -2, "hunger": 20, "thirst": 8}, flags=["ilse_corbasi_icildi", "ilse_dostu"]),
        C("c17_pinar", "Şapel pınarından su iç.", s18,
          stats={"thirst": 24}, flags=["sapel_pinari_icildi"], req=["sapel_pinari_bulundu"]),
        C("c17_sevra_adi", "Sevra'nın adını an ve tespihteki kemik parçasını göster.", s18,
          stats={"hunger": 14, "thirst": 10}, flags=["ilse_kefe_baglantisi", "ilse_ikrami"], req=["tespih_parcasi_alindi"]),
        C("c17_kefe_izi", "İlse'ye Kefe Rahibeleri'nin buradan geçtiğini bildiğini söyle.", s18,
          stats={"thirst": 8}, flags=["ilse_kefe_baglantisi", "ilse_sir_verdi"], req=["kefe_izi_bulundu"]),
        R("c17_pencere", "İlse'yi bekleyip pencere kırıklığından şapele gizlice gir: cam bileğini kesebilir, ama İlse göz yumarsa dostluğunu kazanırsın.", s18, [
            ("Pencere camı bileğini kesiyor; kanla suya düşüyorsun. İlse bıçağını seninle gözlerinin arasında tutuyor.", {"health": -16}, ["sapele_zorla_girildi", "ilse_sinirlendi"]),
            ("Ayağın çürük bir kirişe takılıp ıslanıyorsun.", {"health": -6, "thirst": 2}, ["sapele_zorla_girildi"]),
            ("Gizlice giriyorsun; İlse arkandan gülüyor.", {}, ["sapele_zorla_girildi"]),
            ("İlse omuz silkiyor: 'Pencere de kapı sayılır.'", {"hunger": 6}, ["sapele_zorla_girildi", "ilse_dostu"]),
            ("Pencerenin altında bir çuval iskele bulup erzaktan çalmadan geçiyorsun; İlse fark ettiği halde ses çıkarmıyor.", {"hunger": 12}, ["sapele_zorla_girildi", "ilse_dostu"]),
        ], tag="stealth"),
        C("c17_ilse_dinle", "İlse'yle sohbet et; şapelin geçmişini sor.", s18,
          stats={"hunger": -2}, flags=["ilse_hikayesi_dinlendi"]),
    ]))

# ================================================================ S18
scenes.append(scene(
    s18, "Batık Şapel'in Nefi", "batik_sapel_ici", None, "amb_sapel_org",
    [
        N("Şapelin içi beline kadar su dolu. Sıralar yüzüyor, haçlar baş aşağı asılı; sunağın üstünde otuz altı kuyu kazılmış: otuz beşinde söner mum parçaları, otuz altıncısı boş ve temiz. Suyun yüzeyinde mumlardan çıkan yağ, ışık gibi parlıyor."),
        N("Duvarlar boyunca kemik tozuyla yazılmış satırlar: Kefe Rahibeleri'nin kayıtları. Ama okuyabildiğin tek şey bir tekrar: 'ZAR, TAŞA DÖNER. TAŞ, ZARI İSTER.'"),
        N("Su, her sıra arasında bir yüz taşıyor gibi: soluk, yarı silik, gözleri kapalı. Yüzlerin hepsi sunağa dönük; ağızları aynı yarım cümleyi tekrarlıyor, ama ses çıkmıyor."),
        N("Sunağın arkasında yosunlu bir kapak; altından rüzgâr gibi soğuk bir hava çıkıyor. Zar cebinde sessizce bir kez çarpıyor."),
    ],
    [
        R("c18_sunagi_ara", "Sunağın çevresini ve mum kuyularını ara: taş yerinden kayıp seni ezebilir, ama Kefe'nin koruyucu bir tılsımı bu sunakta bekliyor olabilir.", s19, [
            ("Sunağın taşı yerinden kayıp ayağını eziyor; soğuk suya yığılıyorsun.", {"health": -18, "thirst": 3}, ["sunak_ezdi"]),
            ("Hiçbir şey bulamıyorsun; yalnızca mumların acı dumanı gözlerini yakıyor.", {"health": -4, "thirst": -3}, []),
            ("Otuz altıncı kuyunun içinde taze kemik tozu: biri yakın zamanda buraya bakmış.", {}, ["sunakta_taze_toz"]),
            ("Mum kuyularının birinde gizli bir tuz keseciği, kuru ekmek ve bir kese altın buluyorsun.", {"hunger": 10, "gold": 15}, ["sunakta_erzak_bulundu"]),
            ("Otuz altıncı kuyuya zar bırakmak istiyormuşsun gibi elin gidiyor; zar parlıyor ve kapak kendiliğinden aralanıyor. Kuyunun dibinde, Kefe'nin bırakmış olduğu bir kemik tılsım ve bir kese altın.", {"fate_tokens": 1, "gold": 25}, ["sapel_kapagi_acildi", "otuz_altinci_kuyu", "batak_tilsimi_bulundu"], ["batak_tilsimi"]),
        ], tag="trap"),
        R("c18_kapagi_zorla", "Yosunlu kapağı zorla kaldır: çürük tahtalar altına düşebilir, ama mahzenin kapısı bir Kefe fenerini saklıyor olabilir.", s19, [
            ("Kapak elinde parçalanıyor; çürük tahtalar altına düşüyor.", {"health": -14}, ["kapakla_yaralandi"]),
            ("Kapak çok ağır; yorulup bırakıyorsun.", {"hunger": -4, "thirst": -3}, []),
            ("Zar zor aralayıp içeri sızıyorsun.", {}, ["sapel_kapagi_acildi"]),
            ("Kapak kolayca açılıyor; aşağıda bir merdiven var.", {"thirst": -2}, ["sapel_kapagi_acildi"]),
            ("Kapağın altından kefe işaretli bir fener sallanıp düşüyor; çatlak yüzlü zarın ışığıyla yanıyor.", {"fate_tokens": 1}, ["sapel_kapagi_acildi", "kefe_feneri_alindi"]),
        ], tag="trap"),
        C("c18_ilse_anahtar", "İlse'nin sana işaret ettiği gizli anahtarı kullan.", s19,
          flags=["sapel_kapagi_acildi", "ilse_anahtari_kullanildi"], req=["ilse_kefe_baglantisi"]),
        C("c18_kule_anahtari", "Avucundaki kule anahtarı izini kapağın kilidine dokundur.", s19,
          flags=["sapel_kapagi_acildi", "kule_anahtari_kapagi_acti"], req=["kule_anahtari_izi"]),
        C("c18_dua", "Dizlerini suya bırak ve Kefe duasını fısılda.", s19,
          stats={"thirst": -3}, flags=["sapel_kapagi_acildi", "sapelde_dua_edildi"], req=["kefe_duasi_alindi"]),
        C("c18_mumlari_yak", "Elindeki ateşle otuz altıncı mumu yak ve bekle.", s19,
          stats={"health": -5, "thirst": -3}, flags=["otuz_altinci_mum_yakildi"]),
    ]))

# ================================================================ S19
scenes.append(scene(
    s19, "Şapel Mahzeni", "sapel_mahzeni", None, "amb_arsiv_sessizlik",
    [
        N("Mahzen kuru. Bu, suyun ortasında olduğu için daha da tuhaf. Duvarlarda raflar, raflarda şişeler; şişelerin içinde kemik tozuyla yazılmış katlanmış parşömenler duruyor. Ortada taş bir masa ve masanın üstünde tek bir defter: kalın, cildi yarılmış, bir elin yağından kararmış."),
        N("Defterin kapağında bir terazi. İlk sayfa otuz beş adla dolu, her ismin yanında bir tarih ve tek bir kelime: 'yedinci'. Hepsi zarı taşımış, hepsi yedinci günde bir şey olmuş."),
        N("Sayfalar arasında kurumuş bir çiçek, bir saç teli, bir parça yırtık tespih. Her ad, biri tarafından sevilmiş; her ad, birinin elinde şimdi bir hatıra."),
        V("Kendi Sesin", "Otuz altıncı satırı oku. Ama okuduğunu bil: bir daha yazılamaz."),
        N("Son sayfada otuz altıncı satır boş. Fakat boşluğun altında, ince bir elle yazılmış tek bir cümle seni bekliyor."),
    ],
    [
        R("c19_defteri_oku", "Defterin son sayfasındaki cümleyi oku: zihnin kanayabilir, ama cümle Taş'ın en büyük sırrını açar.", s20, [
            ("Satırları okurken gözlerin kanıyor; harfler gözlerinin içinde yanıyor. Defteri yere atıp çığlık atıyorsun.", {"health": -20}, ["defter_gozunu_yakti"]),
            ("Satırlar bulanıklaşıyor; yalnızca 'yedinci gün' ve 'kapı' kelimelerini seçebiliyorsun.", {"health": -4}, ["defter_kismen_okundu"]),
            ("Cümle: 'Zarı taşıyan, yedinci günde ya kapıyı açar ya kapı olur.'", {}, ["defter_okundu", "yedinci_gun_kapisi"]),
            ("Cümlenin altında bir ikinci satır beliriyor: 'Aramızdaki son dönen, ben değil.'", {"fate_tokens": 1}, ["defter_okundu", "yedinci_gun_kapisi", "son_donen_ipucu"]),
            ("Defter ellerinde ısınıp sana boşluğa adını yazdırıyor; yazdığın isim kanıyor ve kendi yazın gibi görünüyor.", {"fate_tokens": 1, "health": 6}, ["defter_okundu", "yedinci_gun_kapisi", "otuz_altinci_satir_yazildi"]),
        ], tag="lore"),
        C("c19_sevra_sayfasi", "Otuz altıncı Yolcu'nun sayfasını Sevra'nın anlattıklarına göre ara.", s20,
          stats={"thirst": -2}, flags=["sevra_kardesi_sayfasi_bulundu", "defter_okundu"], req=["sevra_kiz_kardesi_otuz_altinci"]),
        C("c19_gunluk_esle", "Kule günlüğünün son sayfasını bu defterle karşılaştır.", s20,
          stats={"thirst": -2}, flags=["gunluk_defter_eslesti", "defter_okundu"], req=["kule_gunlugu_bulundu"]),
        C("c19_sise_al", "Raftaki şişelerden bir parşömen çal ve oradan ayrıl.", s20,
          stats={"health": -3}, flags=["sapel_parsomeni_alindi"]),
        C("c19_cik", "Defteri kapat; hiçbir şeye dokunmadan yukarı çık.", s20, flags=["defter_kapatildi"]),
    ]))

# ================================================================ S20
scenes.append(scene(
    s20, "Şapel Gecesi", "sapel_cati_odasi", "bekci_ilse", "amb_sapel_su",
    [
        N("Gece, çatı odasında. Burası şapelin tek kuru yeri: eğri bir kiriş, bir köşede yosunlu bir yatak, ocağı olmayan ama sıcak bir kor tavası. İlse balık çorbasını ısıtıyor; ışığı yüzündeki çizgileri daha da derinleştiriyor."),
        V("Bekçi İlse", "Kefe Rahibeleri benden önce de geldi, sonra da gelecekler. Ama bu gece bir başkası geldi: kül tozu bırakan, adımları sessiz olanlar. Sen uyurken aşağıda üç ışık gördüm. Kül Müritleri."),
        V("Bekçi İlse", "Zarı arıyorlar. Hepsi şu ana kadar bir yolcunun peşinden geldiler ama hiçbiri ilk gün onlardan kaçamadı. Sen kaçabilirsin."),
        N("Pencereden aşağı bakıyorsun: suyun yüzünde üç gri ışık yavaşça yaklaşıyor. Işıkların ardında, çok uzakta, bir çan her ışık için bir kez çalıyor."),
    ],
    [
        C("c20_corba_ikram", "İlse'nin ikramını kabul et.", s21,
          stats={"hunger": 20, "thirst": 10}, flags=["gece_ilse_ikrami"], req=["ilse_dostu"]),
        C("c20_ilse_ikram_kefe", "İlse'nin Kefe bağlantın için hazırladığı şifalı çayı iç.", s21,
          stats={"thirst": 12}, flags=["gece_kefe_cayi"], req=["ilse_kefe_baglantisi"]),
        R("c20_uyu", "Bir saat uyumaya çalış: üç gri ışık rüyana girebilir, ama uykuda bir kaçış yolu bulabilirsin.", s21, [
            ("Rüyanda üç gri ışık seni çağırıyor; uyandığında dudakların külden kararmış.", {"health": -14, "hunger": -4}, ["gece_kul_ruyasi"]),
            ("Uyku bölük pörçük; ayak sesleri sürekli aşağıdan geliyor.", {"health": -2}, []),
            ("Kısa bir uyku.", {"health": 8}, ["gece_dinlendi_sapelde"]),
            ("İlse'nin ninnisi sana huzur veriyor.", {"health": 12, "hunger": 3}, ["gece_dinlendi_sapelde", "ilse_ninnisi"]),
            ("Rüyada çatlak yüzlü kadın, kül ışıklarının önünde duruyor: 'Çıkış arkada.' Uyandığında kaçış yolunu biliyorsun.", {"health": 14, "fate_tokens": 1}, ["gece_dinlendi_sapelde", "sapel_kacis_yolu_bilindi"]),
        ], tag="survival"),
        C("c20_nobet", "Uyuma; pencerede nöbet tut.", s21,
          stats={"health": -2, "thirst": -3}, flags=["gece_nobet_sapelde", "muritler_gozetlendi"]),
        C("c20_sorular", "İlse'ye Kül Müritleri'ni sor.", s21,
          stats={"hunger": -3}, flags=["muritler_hakkinda_bilgi"]),
    ]))

# ================================================================ S21
scenes.append(scene(
    s21, "Kül Müritleri'nin Pususu", "kul_muridi_pusu", "murit_vesk", "amb_pusu_sessizlik",
    [
        N("Şafağa karşı, şapelin eşiğinde üç figür suyun üstünde yürüyor gibi duruyor. Kapüşonları kül grisi, yüzleri kül boyalı; eldivenleri kemik beyazı. Ortadaki, boynunda terazi şeklinde bir zincir taşıyor: Kül Müritleri'nin elçisi Vesk."),
        V("Vesk", "Yolcu. Üç gündür seni gözetliyoruz. Kader Zarı'nı taşıyorsun; yirmi yıldır aradığımız zar. Ver, kimsenin canı yanmaz."),
        V("Vesk", "Kader Zarı yalnızca bir kişiye ait değildir. Taş'a aittir. Bizler taşın hizmetkârlarıyız. Zarı bize ver; sana bir yol açalım."),
        N("Arkalarındaki iki figür kemik uçlu mızraklarını doğrultuyor. Çan, tek bir vuruşla sessizleşiyor. Su, nefesini tutuyor."),
        N("Vesk'in gözlerinde nefret yok; yalnızca yorgun, uzun ve sabırlı bir inanç var. Sanki seni, bir adamı değil, bir hükmü karşısına almış gibi bakıyor."),
    ],
    [
        R("c21_savas", "Mızrağı kap ve karşı koy: yenilirsen ağır yaralanırsın, ama kazanırsan Müritler'in ganimeti ve kemik hançeri senin olur.", s22, [
            ("Ellerinde mızrağı tutamıyorsun; bir müridin sapıyla başına vuruluyorsun.", {"health": -26}, ["pusuda_yenildi", "kul_damgasi_yendi"]),
            ("Bir mızrak kolunu yırtıyor; yine de geri çekilip kaçıyorsun.", {"health": -14}, ["pusudan_kacildi"]),
            ("Dövüş eşit; müritler çekiliyor ve bir kese bırakıyorlar.", {"health": -6, "gold": 15}, ["pusudan_kacildi", "muritlerle_dovusuldu"]),
            ("Bir mürit mızrağını düşürüyor; kaçarken eşyasından ağır bir kese alıyorsun.", {"gold": 22}, ["pusudan_kacildi", "muritlerle_dovusuldu"]),
            ("Zar elinde parlıyor; müritler diz çöküp yere kapanıyor. Vesk geri adım atıyor. Düşen kemik uçlu hançeri alıyorsun; ganimet kesesi kalın.", {"fate_tokens": 1, "gold": 30}, ["pusuda_zar_parladi", "muritlerle_dovusuldu"], ["murit_hanceri"]),
        ], tag="combat"),
        R("c21_kac", "Batık nefe atlayıp su altından kaç: suda boğulabilirsin, ama müritlerin bilmediği arka çıkışı bulabilirsin.", s22, [
            ("Suyun altında bir kemik çubuğa takılıp boğulma noktasına geliyorsun.", {"health": -24, "thirst": 6}, ["pusudan_kacildi", "sapelde_boguldu"]),
            ("Kaçıyorsun ama müritler izini sürüyor.", {"health": -8, "hunger": -4}, ["pusudan_kacildi", "muritler_izini_surdu"]),
            ("Kaçış başarılı; sazların arasından çıkıyorsun.", {"thirst": -3}, ["pusudan_kacildi"]),
            ("Suyun altındaki bir geçit seni şapelin arkasına çıkarıyor.", {}, ["pusudan_kacildi", "sapel_arka_cikis"]),
            ("Su seni bir el gibi itip karaya bırakıyor; çatlak yüzlü bir gölge suya karışıyor. Cebinde, suyun tuttuğu ağır bir kese.", {"health": 6, "fate_tokens": 1, "gold": 18}, ["pusudan_kacildi", "sapel_arka_cikis", "kanal_eli_geri_geldi"]),
        ], tag="stealth"),
        R("c21_zari_goster", "Zarı göster; ne istediklerini dinle: Vesk zarı kapıp kaçabilir, ama çatlak yüzü tanırsa sana yol açar.", s22, [
            ("Vesk zarı kapıp kaçıyor; yarım saat sonra geri dönüp yüzüne atıyor. 'Sahte,' diyor. Bedelini yüzünde hissediyorsun.", {"health": -18, "gold": -6}, ["vesk_zari_kapti", "vesk_zar_sahte_saniyor"]),
            ("Vesk zarı inceliyor ve cebine geri sokuyor: 'Henüz sırası gelmedi.'", {"health": -4}, ["vesk_zari_gordu"]),
            ("Vesk sana bir kül damgası bırakıp çekiliyor: 'Yedinci günde tekrar.'", {}, ["vesk_zari_gordu", "kul_damgasi_alindi"]),
            ("Vesk bir kemik zar parçasını çıkarıp sana veriyor: 'Biri bizden önce buraya geldi.'", {"fate_tokens": 1}, ["vesk_zari_gordu", "kul_damgasi_alindi", "murit_kemik_parcasi"]),
            ("Vesk, zarın çatlak yüzünü görünce dizlerinin üstüne çöküyor: 'Kardeşim, geldin.' Müritler eğilir. Vesk, sana ağır bir kese ve bir kemik parçası uzatıyor.", {"fate_tokens": 1, "health": 8, "gold": 20}, ["vesk_zari_gordu", "kul_damgasi_alindi", "muritler_egildi"]),
        ], tag="social"),
        C("c21_sahte_zar", "Borga'nın kemik zar ipucunu kullan; çantadaki kemik parçasını sahte zar diye ver.", s22,
          stats={"health": -2}, flags=["sahte_zar_verildi", "vesk_aldatildi"], req=["borga_kemik_zar_ipucu"]),
        C("c21_sevra_adi", "Sevra'nın adını an; Kefe'nin bu zarı yıllardır koruduğunu söyle.", s22,
          stats={"health": -6}, flags=["vesk_sevra_adini_duydu", "muritler_kefe_dusmani"], req=["sevra_ile_tanisildi"]),
        C("c21_teslim", "Zarı bırak; Vesk'in önünde diz çök ve konuşmaya razı ol.", s22,
          stats={"health": -4, "hunger": -4}, flags=["vesk_ile_konusuldu"]),
    ]))

# ================================================================ S22
scenes.append(scene(
    s22, "Pusudan Sonra", "kul_muridi_pusu", None, "amb_batak_sis",
    [
        N("Bir süre sonra sazların arasında, çamurlu bir kıyıda nefes nefese kalıyorsun. Müritlerin ayak sesleri uzaklaşmış; ama havada kül kokusu kalmış. Yağan çamur, avcunda yarım parmak izi bırakmış."),
        N("Avucunu açınca bir şey fark ediyorsun: orada, derinin altında, kül grisi bir terazi şekli. Sanki biri kalemle değil, dumanla çizmiş."),
        V("Kendi Sesin", "Onlar seni işaretledi. Artık her şehir kapısında, her tüccar gözünde bu iz parlayacak. Gizlenemezsin; yalnızca hazır olabilirsin."),
        N("Karnın gurulduyor; ağzın kuru. Kıyıda bataklığın kıtlığı bir kez daha kendini hatırlatıyor. Uzaklarda, çok uzaklarda, bir kervanın çan sesini duyuyorsun."),
    ],
    [
        R("c22_yaralari_sar", "Yaralarını sar; bataklık otlarıyla ilk yardım yap: zehirli ot yarana kötü gelebilir, ama doğru otu bulursan hızla toparlanırsın.", s23, [
            ("Otlar zehirli çıkıyor; yaran kızarıp şişiyor.", {"health": -12}, ["yara_zehirlendi"]),
            ("Bez yetersiz; kanama bir süre devam ediyor.", {"health": -3}, []),
            ("Yaralar sarılıyor; kısa bir dinlenme.", {"health": 8}, ["yara_sarildi"]),
            ("Doğru otları buluyorsun; yaraların hızla kapanıyor.", {"health": 14}, ["yara_sarildi", "bataklik_otu_bilgisi"]),
            ("Zar yanında ısındıkça yaraların ışıldıyor; acı bir anda kesiliyor.", {"health": 20, "fate_tokens": 1}, ["yara_sarildi", "zar_sifasi"]),
        ], tag="survival"),
        R("c22_murit_esyalari", "Müritlerin kaçarken bıraktığı eşyaları topla: kemik uçlu hançerler kesebilir, ama düşen bir kesenin altında sır olabilir.", s23, [
            ("Bir mürit, ölü numarası yapmış; sırtına bir hançer saplıyor.", {"health": -16}, ["murit_tuzagina_dustu"]),
            ("Eşyaları kül ve kemik tozuyla dolu; kendini yoruyor ve hiçbir şey bulamıyorsun.", {"hunger": -3}, []),
            ("Birkaç bakır ve kuru ekmek topluyorsun.", {"hunger": 8, "gold": 8}, ["murit_ganimeti_toplandi"]),
            ("Bir müridin kuşağında ağır bir kese buluyorsun.", {"gold": 18}, ["murit_ganimeti_toplandi"]),
            ("Vesk'in kaçarken düşürdüğü kese: yirmi yıllık Müritler aidatı, ağır ve soğuk. İçinden kemik bir şişe de çıkıyor.", {"gold": 28}, ["murit_ganimeti_toplandi"], ["sifa_merhemi"]),
        ], tag="survival"),
        C("c22_matara", "Matarandan içip bezle yüzünü yıka.", s23,
          stats={"thirst": 14}, flags=["pusudan_sonra_matara_icildi"], req=["temiz_su_matarasi_alindi"]),
        C("c22_izleri_sur", "Müritlerin çamurlu izlerini birkaç adım takip et.", s23,
          stats={"hunger": -4, "thirst": -4}, flags=["muritlerin_izi_surdu", "murit_kampi_isareti"]),
        C("c22_ilse_geri", "Geri dön; İlse'ye yaşadığını göster.", s23,
          stats={"hunger": 10, "thirst": 8}, flags=["ilse_ile_vedalasildi"], req=["ilse_dostu"]),
        C("c22_cik", "Hiçbir şeyle uğraşma; kervan yoluna yürü.", s23,
          stats={"health": -2}, flags=["pusudan_sonra_hizli_gidildi"]),
    ]))

# ================================================================ S23  (TİCARET 2/2)
scenes.append(scene(
    s23, "Kervan Yolu Çıkışı", "kervan_yolu_cikisi", "kervanci_sabe", "amb_kervan_yolu",
    [
        N("Bataklık aniden bitiyor. Çürük sazların bittiği yerde sert, kuru, gri bir toprak yol başlıyor: Eski Kervan Yolu. Kenarında üç araba, bir tente ve bir ateş. Ateşin başında, şapkasını gözüne kadar indirmiş, yüzü hırsız gibi samimi bir kadın tezgâh kurmuş."),
        V("Sabe", "Kervancı Sabe. Bataklıktan çıkanlara su satarım; bataklığa girenlere hiçbir şey. Su on altın, et on iki, arabada yer on iki. Ve evet, bu kılıç: Demir Kılıç, yirmi iki. Kıtlık fiyatı, söylediğim bu."),
        V("Sabe", "Hayır, kül izine bakmam. Çoğu yolcunun üstünde bir iz var. Ama birinin cebinde bir altın daha var mı, ona bakarım."),
        N("Arabaların ardında Kervan Kavşağı'nın surları ince bir gri çizgi halinde görünüyor. Yolun sonunda, şehre her yönden yürüyen yüzlerce silüet: tüccarlar, kaçaklar, dilenciler, bir de tek başına yürüyen gri kapüşonlu bir adam."),
    ],
    [
        C("c23_su", "Sabe'den su al (10 altın).", s24,
          stats={"gold": -10}, flags=["sabeden_su_alindi"], gold=10, grant=["su_matarasi"]),
        C("c23_et", "Sabe'den kurutulmuş et al (12 altın).", s24,
          stats={"gold": -12}, flags=["sabeden_et_alindi"], gold=12, grant=["kurutulmus_et"]),
        C("c23_demir_kilic", "Sabe'den Demir Kılıç al (22 altın): çatışma zarlarına +3.", s24,
          stats={"gold": -22}, flags=["sabeden_kilic_alindi"], gold=22, grant=["demir_kilic"]),
        C("c23_araba", "Arabada yer al; yolu dinlenerek git (12 altın).", s24,
          stats={"gold": -12, "health": 8, "hunger": 4}, flags=["kervanla_gidildi"], gold=12),
        R("c23_pazarlik", "Sabe'yle toptan pazarlık et: sert bir kadın, ama sözün değerse fiyatı yarıya indirir; değmezse seni arabadan atar.", s24, [
            ("Sabe bir şey söylemeden seni arabanın dışına itiyor; boynun tuhaf bir açıyla acıyor.", {"health": -8}, ["sabe_sinirlendi"]),
            ("Sabe başını sallıyor: 'Bu fiyat son fiyat.' Hiçbir şey kazanmıyorsun.", {}, []),
            ("Sabe, bir parça et ve yarım matara veriyor; karşılığında kuşağından bir şey alıyor.", {"gold": -8}, ["sabe_pazarligi"], ["kurutulmus_et", "su_matarasi"]),
            ("Sabe tam bir matara ve et paketi uzatıyor: 'Bir şey bilen yolcuya hakkını vermem.'", {"gold": -12}, ["sabe_pazarligi", "sabe_dostu"], ["su_matarasi", "kurutulmus_et"]),
            ("Sabe zarın izini görüp bütün paketi bedavaya uzatıyor: 'Bataklık gösteriyor mu? Al.' Üstüne bir kese altın da ekliyor.", {"fate_tokens": 1, "gold": 15}, ["sabe_dostu", "sabe_zari_gordu"], ["su_matarasi", "kurutulmus_et"]),
        ], tag="social"),
        C("c23_hazine", "Kervan enkazından aldığın hazine sikkelerini Sabe'ye sat.", s24,
          stats={"gold": 20}, flags=["sabe_takasi_yapildi"], req=["kervan_hazinesi_bulundu"]),
        C("c23_pas", "Hiçbir şey almadan sura yürü.", s24, flags=["kervan_atlandi"]),
    ]))

# ================================================================ S24
scenes.append(scene(
    s24, "Kervan Kavşağı Yolu", "kervan_kavsagi_yolu", None, "amb_kervan_yolu",
    [
        N("Yol, yaklaştıkça genişliyor; at izleri, araba tekerlekleri, ayak çukurları üst üste binmiş. Yol kenarında yüzlerce yolcu, bir ateşin etrafında üşüyen tüccar çocukları, hasta atları sulayan arabacılar. Surların gölgesi ağır, uzun."),
        N("Yan yana yürüyen iki tüccar fısıldaşıyor: 'Kül Müritleri şehre girmiş. Hepsi gri kapüşonlu. Gece fener taşıyanlar... Kapılar kapanacak.' Bir başkası ekliyor: 'Surlarda tuhaf bir şey var. Sur üstünde... biri durmuş. Kimse konuşmuyor.'"),
        V("Kendi Sesin", "Surun üstündeki. Ona bak. Ama bak, çünkü sen bakacaksın; o seni çoktan görmüş."),
        N("Gün ağarmak üzere. Son bir adım kaldı."),
    ],
    [
        R("c24_sebil", "Yol kenarındaki eski kuyu başında su ara: yosunlu taş kayabilir, ama tüccar çocuklarının bildiği temiz bir göz olabilir.", s25, [
            ("Kuyunun yosunlu taşı kayıp sırtını yere çarpıyorsun; su da bozuk çıkıyor.", {"health": -14, "thirst": 4}, ["kuyu_basinda_yaralandi"]),
            ("Kuyu kurumuş; kimse yok.", {"thirst": -3}, []),
            ("Kuyunun dibinde biraz çamurlu su.", {"thirst": 10, "health": -3}, []),
            ("Tüccar çocukları kuyunun temiz gözünü gösteriyor.", {"thirst": 24}, ["kuyu_basinda_su_bulundu"]),
            ("Bir arabacı, yarım matara temiz su ve parça ekmek ikram ediyor; kuyu başında ayrıca kimsenin almadığı bir kese buluyorsun.", {"thirst": 22, "hunger": 16, "gold": 15}, ["kuyu_basinda_su_bulundu", "arabaci_ikrami"]),
        ], tag="survival"),
        R("c24_tuccar_dinle", "Tüccarların dedikodusunu dinle; surun içi hakkında bilgi topla: kül izini tanıyan biri seni ele verebilir, ama sur nöbetçisinin Kefe sempatizanı olduğunu öğrenirsen kapı kolaylaşır.", s25, [
            ("Tüccarlar seni kül izinden tanıyıp fısıldaşıyor; bir tanesi seni göstererek bağırıyor. Taş yiyorsun.", {"health": -14}, ["surda_taniniyor"]),
            ("Dedikodular karışık; hiçbir şey öğrenemiyorsun.", {"hunger": -3}, []),
            ("Kapıda yalnızca üç nöbetçinin açık olduğunu öğreniyorsun.", {}, ["sur_kapisi_bilgisi"]),
            ("Sur nöbetçilerinden birinin Kefe sempatizanı olduğunu öğreniyorsun.", {"thirst": 4}, ["sur_kapisi_bilgisi", "sur_nobetcisi_kefe"]),
            ("Bir tüccar sana şehre girmek için gizli bir sepet kapısı gösteriyor.", {"hunger": 6, "fate_tokens": 1}, ["sur_kapisi_bilgisi", "sepet_kapisi_bilgisi"]),
        ], tag="social"),
        C("c24_sabe_notu", "Sabe'nin bıraktığı kül izi ipucunu uygula; yüzünü ve avucunu sar.", s25,
          stats={"hunger": -2}, flags=["kul_izi_gizlendi"], req=["sabe_dostu"]),
        C("c24_yuna_haber", "Yuna'nın sana söylediği Kefe geçit sözünü hatırla.", s25,
          flags=["yuna_sozu_hatirlandi"], req=["yuna_son_uyarisi"]),
        C("c24_garrik_kizi", "Garrik'in kızından aldığın küçük hatırayı sur nöbetçisine göster.", s25,
          stats={"hunger": 8}, flags=["garrik_hatirasi_gosterildi"], req=["garrik_kizi_babasini_buldu"]),
        C("c24_yuru", "Duraksamadan kalabalığa karışıp sura yürü.", s25,
          stats={"thirst": -3}, flags=["surlara_kalabalikla_yurundu"]),
    ]))

# ================================================================ S25  (DÖNÜM NOKTASI)
scenes.append(scene(
    s25, "Kervan Kavşağı Surları", "kervan_kavsagi_surlari", None, "amb_sur_ruzgar",
    [
        N("Surlar, bir şehirden çok bir nefret anıtı gibi yükseliyor: yirmi arşın kara taş, üstünde mızraklı nöbetçiler, her kulede bir sönük gri bayrak. Kervan Kavşağı'nın dev kapısı önünde yüzlerce arabacı, tüccar ve mülteci sıralanmış; biri bağırıyor, biri ağlıyor, biri yalnızca sessiz."),
        N("Kapının yanındaki levhaya taze bir ilan çakılmış. Kırmızı mürekkeple: 'ÇATLAK YÜZLÜ ZARIN TAŞIYICISI ARANIYOR. SAĞ YA DA ÖLÜ. ÖDÜL: 500 ALTIN. KÜL MÜRİTLERİ ADINA.' Altında bir resim: yüzü kapüşonla gizlenmiş, avucunda zar."),
        N("Ve sonra surun tepesinde, kule bayrağının dibinde duran bir figür seni fark ediyor. Kapüşonlu değil; yüzü açık. Senin yüzün. Elini kaldırıp ağır ağır sallıyor. Yüzündeki gülümseme tanıdık: ayna gibi. Çünkü bu, senin gülümsemen."),
        V("Kendi Sesin", "Dön bak. Ayak sesleri hiç kendin değildi. O, hep önde yürüyendi. Ve şimdi, surun tepesinde beklediği kişi sensin."),
        N("Sur üstündeki figür, tek bir kelime fısıldıyor. Duyamıyorsun ama dudaklarından okuyorsun: 'Gün.' Üç. Gün üç başlıyor."),
        N("Ardında, yolun çok uzağında, bir çan yeniden çalıyor. Bu kez bir kez değil, otuz altı kez. Ve her çalışta kapının taşları nefes alıyor gibi hafifçe kabarıp sönüyor."),
    ],
    [
        R("c25_figuru_cagir", "Surdaki figüre seslen: 'Kimsin? Neden yüzün benim yüzüm?': nöbetçilerin dikkatini çekebilirsin, ama figür sana cevap verirse kaderin yön değiştirir.", DAY3_ENTRY, [
            ("Figür düşer gibi sur kenarından atlıyor; nöbetçiler yüzüne bakıp bağırmaya başlıyor. Kalabalık seni itip kakıyor; kenara fırlıyorsun.", {"health": -20}, ["surda_yuzumle_karsilasildi", "surda_kovalandi"]),
            ("Figür kaybolup duman gibi dağılıyor; kimse bir şey görmemiş.", {"health": -3}, ["surda_yuzumle_karsilasildi"]),
            ("Figür parmağıyla kapıyı gösteriyor ve sonra seni.", {}, ["surda_yuzumle_karsilasildi", "figur_kapiyi_gosterdi"]),
            ("Figür 'Yeniden gör beni, kapı ardında' diyor; surda bir nöbetçi onu görmemiş gibi bakıyor.", {"fate_tokens": 1}, ["surda_yuzumle_karsilasildi", "figur_kapiyi_gosterdi", "figur_konustu"]),
            ("Figür senin sesinle 'Üçüncü günde buluşuruz' diyor; surun taşı bir an eriyor ve kapı seni içeri çağırıyor.", {"fate_tokens": 1, "health": 10}, ["surda_yuzumle_karsilasildi", "figur_konustu", "figur_vaadi", "kapi_kendiliginden_acildi"]),
        ], tag="lore"),
        R("c25_ilani_yirt", "İlanı yırtıp yüzünü bezle ört; kalabalığın içinde kaybol: yakalanırsan nöbetçiler seni döver, ama ilanın arkasındaki mührü okuyabilirsen Müritler'in şehirdeki ayağını öğrenirsin.", DAY3_ENTRY, [
            ("Bir nöbetçi seni görüyor ve başına bir mızrak sapı indiriyor; baygın biçimde kervan sıralarına atılıyorsun.", {"health": -22, "gold": -8}, ["ilan_yirtildi", "surda_yakalandi"]),
            ("İlanı yırtarken tüccarlar yüzünü görüyor; çığlıklar yükseliyor. Kaçıyorsun.", {"health": -8}, ["ilan_yirtildi", "surda_kovalandi"]),
            ("İlanı yırtıp saklıyorsun; kimse dönüp bakmıyor.", {}, ["ilan_yirtildi"]),
            ("İlanın arkasında Kül Müritleri'nin mühür numarası: 'Vesk'in kardeşi'. Yeni bir ipucu.", {"thirst": -2}, ["ilan_yirtildi", "ilan_muhru_okundu"]),
            ("İlan avcunda yanıp kül oluyor; ateşte çatlak yüz bir an gülümsüyor. Küllerin arasında bir kese altın kalıyor.", {"fate_tokens": 1, "gold": 15}, ["ilan_yirtildi", "ilan_muhru_okundu", "ilan_yandi"]),
        ], tag="stealth"),
        C("c25_zari_goster", "Sur nöbetçisine zarı göster; 'Çatlak yüz benim' de.", DAY3_ENTRY,
          stats={"health": -8, "fate_tokens": 1}, flags=["surda_zar_ifsa_edildi"]),
        C("c25_damga", "Karantina damgasını göster; kapıdan resmî yolcu olarak geç.", DAY3_ENTRY,
          stats={"hunger": -3}, flags=["kapidan_damgayla_gecildi"], req=["karantina_damgasi_alindi"]),
        C("c25_sur_nobetcisi", "Kefe sempatizanı nöbetçiye gizlice yaklaş; yolunu sor.", DAY3_ENTRY,
          stats={"thirst": 6}, flags=["kapidan_kefe_nobetcisiyle_gecildi"], req=["sur_nobetcisi_kefe"]),
        C("c25_sepet", "Gizli sepet kapısından sızıp şehre gir.", DAY3_ENTRY,
          stats={"hunger": -3, "health": -2}, flags=["sepet_kapisindan_girildi"], req=["sepet_kapisi_bilgisi"]),
        C("c25_ucret", "Giriş harcını öde (15 altın) ve sıradan bir yolcu gibi geç.", DAY3_ENTRY,
          stats={"gold": -15}, flags=["kapidan_ucretle_gecildi"], gold=15),
        C("c25_kul_damgasi", "Avucundaki kül terazisini gizlemeden kapıya yürü.", DAY3_ENTRY,
          stats={"health": -6}, flags=["kapidan_kul_damgasiyla_gecildi"], req=["kul_damgasi_alindi"]),
        C("c25_bekle", "Kalabalıkla birlikte sıranı bekle ve olanı izle.", DAY3_ENTRY,
          stats={"hunger": -4, "thirst": -4}, flags=["kapida_beklendi"]),
    ]))

chapter = {
    "day": 2,
    "day_title": "Sisli Bataklık ve Kıtlık",
    "entry_scene_id": "d2_s01_sisli_bataklik",
    "scenes": scenes,
}

chapter = apply_branching(chapter)  # gerçek dallanma + NPC sohbetleri
chapter = migrate(chapter)
chapter = apply_responses(chapter, 2)  # soru/konuşma seçeneklerine karakter cevapları  # RPG çekirdeği (etiketsiz düğümler için; mevcutlar değişmez)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "day2.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(chapter, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"day2.json yazıldı: {len(scenes)} sahne")
