#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1. Gün (30 sahne) üretici: assets/data/day1.json dosyasını yazar.

Revizyon (GDD §8 RPG çekirdeği + §9 anlatı standardı):
* Sahne kimlikleri ve 2–3. Günün beklediği kritik bayraklar korunur.
* Güvenli yollar yalnızca güvenli geçiş sağlar (bedava +Can yok); ödül riskle gelir.
* Zarlı seçenek metinleri neyin tehlikede/kazanılabilir olduğunu sezdirir.
* Keşif / çatışma / cesur zarlarda altın ganimeti ve `grant_items` ekipman-tüketilebilir ganimeti.

Kullanım:  python3 scripts/gen_day1.py
Ardından:  python3 scripts/validate_chapter.py assets/data/day1.json --allow-missing d2_s01_sisli_bataklik --expect-scenes 27
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rpg_migration import migrate  # noqa: E402
from dialogue_responses import apply_responses  # noqa: E402
from day1_branching import apply_branching  # noqa: E402

NEXT_CHAPTER_SCENE = "d2_s01_sisli_bataklik"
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


def R(cid, text, nxt, outs, tag, pre=None, req=None, gold=0, flags=None):
    """Zarlı seçim; outs = 5 bant için (metin, stat, bayraklar[, eşyalar]) demetleri."""
    assert len(outs) == 5, cid
    d = {}
    for band, o in zip(BANDS, outs):
        t, st, fl = o[0], o[1], o[2]
        node = {"outcome_text": t, "stat_changes": S(**st), "next_scene_id": nxt, "set_flags": fl}
        if len(o) > 3 and o[3]:
            node["grant_items"] = o[3]
        d[band] = node
    return {
        "id": cid, "text": text, "requires_dice": True, "dice_tag": tag, "dice_outcomes": d,
        "stat_changes": S(**(pre or {})), "next_scene_id": None,
        "required_flags": req or [], "required_gold": gold, "set_flags": flags or [],
    }


def N(text):
    return {"speaker": None, "text": text}


def V(who, text):
    return {"speaker": who, "text": text}


def scene(sid, title, bg, char, audio, dialogue, choices, skip=False):
    return {
        "id": sid, "day": 1, "title": title, "background_id": bg, "character_id": char,
        "audio_id": audio, "is_ending": False, "ending_type": None,
        "skip_scene_drain": skip, "dialogue": dialogue, "choices": choices,
    }


s02 = "d1_s02_kulube_esigi"
s03 = "d1_s03_isaretli_sokak"
s04 = "d1_s04_kuyu_basi"
s05 = "d1_s05_yanik_saban_hani"
s06 = "d1_s06_hanci_borganin_anlattiklari"
s07 = "d1_s07_yasli_hald"
s08 = "d1_s08_terazi_tasinin_hikayesi"
s09 = "d1_s09_mezar_arabasi"
s10 = "d1_s10_terk_degirmen"
s11 = "d1_s11_sis_yolu_kuyrugu"
s12 = "d1_s12_kopru_karakolu"
s13 = "d1_s13_ilk_bedel"
s14 = "d1_s14_sinir_karakolu"
s15a = "d1_s15_varn_minnet"
s15b = "d1_s15_varn_soguk"
s15c = "d1_s15_varn_yarim"
s16 = "d1_s16_kopru_gecisi"
s17 = "d1_s17_kul_ovasi"
s18 = "d1_s18_kervan_enkazi"
s19 = "d1_s19_gece_basiyor"
s20 = "d1_s20_uzaktaki_ates"
s21 = "d1_s21_rahibe_sevra"
s22 = "d1_s22_otuz_alti_yuz"
s23 = "d1_s23_ates_basinda_ruya"
s24 = "d1_s24_sisli_bataklik_yolu"
s25 = "d1_s25_terk_edilmis_gozcu_kulesi"

scenes = []

# ---------------------------------------------------------------- S01
scenes.append(scene(
    "d1_s01_kan_ter_uyanis", "Kan Ter İçinde", "kulube_ici_gece", None, "amb_ruya_fisilti",
    [
        N("Gri bir ova. Ot yok, rüzgâr yok, gölge yok; ufuk, kül rengi bir perdenin ardında erimiş. Gökyüzünde, hiçbir şeye bağlı olmadan, otuz altı yüzlü devasa bir taş küre asılı duruyor. Yüzlerinden biri kırık, ve o boşluktan bakan karanlık seni görüyor."),
        N("Küre dönmüyor ama her yüzü başka bir yöne bakıyor: biri ağlıyor, biri gülüyor, biri sana işaret ediyor. Ayaklarının altındaki toprak nefes alıyor gibi; ayağını kaldırdığın her yerde bir ad belirip siliniyor."),
        V("Fısıltı", "Terazi şaştı, Yolcu. Günah da sevap da aynı kefede çürüyor. Ya o kırık taşı yerine koyarsın ya da herkesle birlikte karanlığın altında ezilirsin."),
        N("Gözlerini açtığında yorgan ter ve kanla ıslak. Boğazın taş gibi kuru, dilin damağına yapışmış. Bu, aynı rüyanın kaçıncı gecesi? Saymayı bırakalı çok oldu."),
        N("Kulübenin içi gri bir şafağın ilk ışığıyla soluk. Dışarıdan uzak bir çan sesi, ardından boğuk bir öksürük geliyor; Kül Köyü, hiç uyanmayan bir hastanın nefesi gibi."),
        N("Yastığının yanında, hiçbir hatıranın açıklamadığı bir şey duruyor: siyah kemikten oyulmuş, otuz altı yüzlü bir zar. Dokunmadan bile soğuğunu hissediyorsun. Zarın bir yüzü, rüyadaki küre gibi, hafifçe çatlak."),
        N("Onu sen getirmedin. Ama ona bakarken, sanki hep yanında taşımışsın gibi bir yabancılık duyuyorsun: elinin onu tanıdığını, aklının tanımadığını."),
    ],
    [
        C("c1_zari_avuca_al", "Kader Zarı'nı avucuna al.", s02, flags=["kader_zari_alindi", "ruya_fisiltisi_duyuldu"]),
        C("c1_zari_bezle_sar", "Zarı bir bez parçasına sarıp, çıplak elle dokunmadan kuşağına tıkıştır.", s02,
          flags=["kader_zari_alindi", "ruya_fisiltisi_duyuldu", "zar_bezle_tasiniyor"]),
    ],
    skip=True))

# ---------------------------------------------------------------- S02
scenes.append(scene(
    s02, "Kulübenin Eşiği", "kul_koyu_kulube_ici", None, "amb_ruzgar_kul",
    [
        N("Kulübe, sende kalmış bir yabancının evi gibi: bildiğin hiçbir şey yok, ama her şeyin yeri tanıdık. Tavan kirişinden kurumuş adaçayı demetleri sarkıyor, ocak soğumuş ve kül tutmuş, köşedeki sandığın kenarı kırık."),
        N("Kapı aralığından içeri sızan hava kül kokuyor. Köyün adı boşuna Kül Köyü değil; ama bu sabah kokunun içinde bir de tatlımsı, çürümüş bir koku var. Hastalığın kokusu."),
        N("Karnın guruldadı, boğazın yanıyor. Önünde uzun bir yol olduğunu, nereye gittiğini bilmeden bildiğin gibi, açlığın ne kadar süreceğini de biliyorsun."),
        N("Dışarı çıkmadan önce sandığı, ocağın dibini ve gevşek döşeme tahtalarını karıştırabilirsin. Bu kulübenin eski sahibi bir şey saklamış olabilir; ya da sadece bir şeyin tuzağını kurmuş."),
    ],
    [
        R("c2_kulubeyi_ara", "Sandığı, ocağın dibini ve döşeme tahtalarını karıştır: çürük kapak elini yarabilir, ama kulübenin eski sahibi bir zula bırakmış olabilir.", s03, [
            ("Sandığın çürük kapağı elinin üstüne kapanıyor; paslı menteşe etini yarıyor. Altında yalnızca fare pisliği ve küf var.", {"health": -8}, ["kulube_arama_yarasi"]),
            ("Sandık boş. Ocağın dibinde yalnızca soğuk kül ve kemirilmiş bir kabuk duruyor.", {}, []),
            ("Sandığın dibinde taş gibi sertleşmiş bir ekmek kabuğu buluyorsun. Dişlerini kırmadan yemek bir sanat.", {"hunger": 8}, []),
            ("Sandığın altına tıkıştırılmış, yırtık pırtık ama sağlam bir pelerin buluyorsun. Gölgeye karışmak için iş görür; yanında sert bir peynir de var.", {"hunger": 8}, [], ["yirtik_pelerin"]),
            ("Bir döşeme tahtası kalkıyor. Altında kim bilir kimin sakladığı bir kese, bakır paralar ve bezle sarılı paslı bir hançer duruyor. Kulübenin eski sahibi sandığa değil, yere güvenmiş.", {"gold": 15, "hunger": 8}, ["kulube_gizli_zulasi"], ["pasli_hancer"]),
        ], tag="survival"),
        C("c2_hemen_cik", "Vakit kaybetmeden dışarı çık.", s03),
    ]))

# ---------------------------------------------------------------- S03
scenes.append(scene(
    s03, "İşaretli Sokak", "kul_koyu_sokak", "cocuk_tilda", "amb_karga_kul",
    [
        N("Kül Köyü'nün tek sokağı, iki sıra çatlak kerpiç evin arasından bir yılan gibi sürünüyor. Kapıların yarısında tebeşirle çizilmiş beyaz haçlar var: içeridekiler hastalanmış, kimse girmesin, kimse çıkmasın."),
        N("Bir ahırın kapısında karga sürüsü bekleşiyor, gagalarında kül; kuyunun yanından geçen bir kadın, ağzını eşarbıyla örtüp başını çeviriyor. Köyün ciğerlerinde sessizlik, sessizliğin içinde de bir şey yavaşça kemiriyor."),
        N("Eteklerinin ucu çamurlu, yaşından büyük gözlü bir kız çocuğu, elini uzatıp seni durduruyor. Parmakları buz gibi; gözleri ise bir yetişkinin yorgunluğuyla bakıyor."),
        V("Tilda", "Yabancısın. Kuyuya gidiyorsan ipin son dört metresi çürük; kovayı salma, çek. Ben göstermesem boğulursun."),
        V("Tilda", "Annem ateşli, ekmek lazım. Üç bakır yeter. Vermezsen de bir şey demem; herkes böyle yapıyor."),
    ],
    [
        C("c3_tildaya_yardim", "Tilda'ya 3 altın ver.", s04, stats={"gold": -3}, flags=["tilda_ya_yardim_edildi"], gold=3),
        C("c3_gormezden_gel", "Başını çevirip yürü; veba kokan bir kapıya yaklaşmak istemiyorsun.", s04, flags=["tilda_gormezden_gelindi"]),
    ]))

# ---------------------------------------------------------------- S04
scenes.append(scene(
    s04, "Kuyu Başı", "kul_koyu_kuyu", None, "amb_kuyu_su",
    [
        N("Meydanın ortasındaki kuyu, taş halkasının üzerine yosun gibi sinmiş küllerle kaplı. Birkaç kişi sessizce sırada bekliyor; kimse göz göze gelmiyor, kimse konuşmuyor. Kuyuya yaklaşan herkes bir şey fısıldayıp geri çekiliyor, sanki içeri bir dilek ya da bir lanet bırakıyormuş gibi."),
        N("Karşı yamaçtan inen sis, kuyunun ağzında bir an için halka olup dağılıyor. Cebindeki zar ısınıyor, sonra yine soğuyor. Kuyunun dibinden gelen su sesi, bir insanın boğuk nefesine benziyor."),
        N("Kova, yosunlu bir ipin ucunda sallanıyor. Suyun kokusu iyi değil; ama boğazın, bir günü daha taşıyamayacağını söylüyor."),
    ],
    [
        R("c4_kuyudan_su_cek", "Kovayı çürük ipten çek: bozuk su seni hasta edebilir, ama berrak bir kova susuzluğunu bitirir.", s05, [
            ("Su yeşilimsi ve kokuyor. Başka çaren yok; birkaç yudum alıyorsun ve karnın bir yumruk gibi büzülüyor.", {"health": -10, "thirst": 5}, ["kuyu_suyu_bozuk"]),
            ("Su acı ve tuzlu. Çok içemiyorsun ama boğazın biraz ıslanıyor.", {"thirst": 10}, []),
            ("Su soğuk ve hafif topraklı ama içilebilir. Gövden yeniden toparlanıyor.", {"thirst": 20}, []),
            ("Kovayı çekmeden önce ipin çürük kısmını fark ediyor ve ağırlığı dengeliyorsun; kova dolu ve berrak çıkıyor.", {"thirst": 30}, []),
            ("Kovanın dibinde, çamura gömülü eski bir altın sikke parlıyor. Su tertemiz, buz gibi; bu kuyu bir zamanlar iyi bir kuyuymuş.", {"thirst": 40, "gold": 10}, ["kuyu_sikkesi_bulundu"]),
        ], tag="survival"),
        C("c4_tilda_ipucu", "Tilda'nın tarifini uygula: ipin çürük kısmını bil, kovayı yavaşça çek.", s05,
          stats={"thirst": 20}, flags=["tilda_ipucuyla_su_cekildi"], req=["tilda_ya_yardim_edildi"]),
        C("c4_susuzluga_katlan", "Suyu bırak, hana doğru yürü.", s05),
    ]))

# ---------------------------------------------------------------- S05
scenes.append(scene(
    s05, "Yanık Saban Hanı", "yanik_saban_hani", "hanci_borga", "amb_han_ocak",
    [
        N("Yanık Saban Hanı, adını bir yangında kavrulmuş saban demirinden alıyor; demir hâlâ kapının üstünde asılı, kararmış bir kaş gibi. İçerisi loş, ocak cılız. Dört beş yolcu masalara çökmüş, kimse birbirine bakmıyor; kâseler boş, bardaklar boş, gözler daha da boş."),
        N("Tezgâhın arkasında, kolları kömür kadar karardığı hâlde gözleri keskin, iri yapılı bir kadın seni baştan aşağı süzüyor. Süzüş bir tartı gibi: ağırlığını, değerini, ne kadar süreceğini ölçüyor."),
        V("Borga", "Yüzün yabancı değil. Nerede gördüm seni? Neyse. Çorba var, ekmek var; sorusu çok olana kulağım az."),
        V("Borga", "On altın. İster ye, ister kokla. Pazarlık edenin de olur, ama ben fiyatı bir kez söylerim."),
    ],
    [
        C("c5_corba_al", "Sıcak çorba ve ekmek al (10 altın).", s06,
          stats={"gold": -10, "hunger": 35, "thirst": 15}, flags=["hanci_ile_konustu"], gold=10),
        R("c5_pazarlik", "Borga'yla pazarlığa gir: fiyatı kıracak sözün gücünden emin olmalısın, yoksa kapı dışarı edilirsin.", s06, [
            ("Borga, cebindeki zarın hışırtısını duymuş gibi gözlerini kısıyor. Seni 'fala bakan sinsi' sayıp kovuyor; kapıda bir kese altını düşürüyorsun.", {"gold": -5}, ["hanci_ile_konustu", "borga_sinirlendi"]),
            ("Borga pazarlıkta pes etmiyor; tam fiyatı ödüyorsun, çorba bile soğumuş.", {"gold": -10, "hunger": 25, "thirst": 10}, ["hanci_ile_konustu"]),
            ("Borga mırıldanıp kaşını kaldırıyor; altı altına ekmekle çorbayı alıyorsun.", {"gold": -6, "hunger": 35, "thirst": 15}, ["hanci_ile_konustu"]),
            ("Borga'nın yüzü bir an yumuşuyor. Üç altına sıcak bir kâse ve içi dolu bir su tulumu kazanıyorsun.", {"gold": -3, "hunger": 35, "thirst": 10}, ["hanci_ile_konustu"], ["su_matarasi"]),
            ("Borga sana uzun uzun bakıp sessizce başını sallıyor: 'Bu sabah senin gibi ürkek biri geldi mi, hatırlamıyorum. Otur.' Çorba bedava; ayrılırken eline beş altın sıkıştırıyor.", {"hunger": 45, "thirst": 20, "gold": 5}, ["hanci_ile_konustu", "borga_dostu"]),
        ], tag="social"),
        C("c5_sadece_soru", "Yemek isteme; yalnızca sor.", s06, flags=["hanci_ile_konustu"]),
    ]))

# ---------------------------------------------------------------- S06
scenes.append(scene(
    s06, "Borga'nın Anlattıkları", "yanik_saban_hani", "hanci_borga", "amb_han_ocak",
    [
        N("Borga tezgâha kollarını dayıyor. Sesi, ocaktaki odunun çıtırtısından bile alçak; öyle ki yan masadaki yolcular ne dediğini duymasın diye başını bile eğmiyor, sözlerini dudağının kenarından süzüyor."),
        V("Borga", "Üç hafta önce nehirden bir sis geldi. Ardında hastalık kaldı. Kıtlık, veba, her gün bir tabut daha. Eski Taş Köprü'deki karakolun kaptanı Varn kapıyı kapadı: işaretli kimse geçemeyecek, işaretsiz kimse de kolay kolay çıkamayacak. Hepimiz içeride çürüyoruz."),
        V("Borga", "Bir yudum tükürüp devam ediyor: Ve bir şey daha. Köyde en az dokuz kişi aynı rüyayı görüyor. Gri ova, taş küre, o fısıltı. Kimi çıldırdı, kimi geceleri sokağa çıkıp uykusunda yürüyor."),
        V("Borga", "Yaşlı Hald onlarla konuşuyor. Kilisenin arkasında oturur, gözleri kör ama başka şeyleri görür. Git ona. Ve zarını sakla; bu köyde sırrını açık taşıyan, bir hafta yaşamaz."),
        N("Borga'nın bakışı bir an için senin belindeki kuşağa kayıyor, sonra çabucak çekiliyor. Bir şey biliyor. Bildiğini de saklıyor."),
    ],
    [
        R("c6_borgayi_sorgula", "Borga'nın bildiğini ve söylemediğini zorla: ya sırrı kopar ya da tahta kaşıkla kapıya itilirsin.", s07, [
            ("Borga'nın bakışı sertleşiyor. 'Sorgu için karakola git.' Bir tahta kaşık omzuna iniyor ve seni kapıya itiyor.", {"health": -6}, ["borga_sinirlendi"]),
            ("Borga omuz silkip susuyor; bir şey sakladığı belli ama ağzından bir kelime çıkmıyor.", {}, []),
            ("Borga, Hald'ın rüyayı gören köylüleri neden toplayıp not tuttuğunu anlatıyor.", {}, ["hald_ruya_defteri"]),
            ("Borga sesini düşürüyor: karakolda geceleri gri bir ışığın yandığını, nöbetçilerin bile rüya gördüğünü söylüyor.", {}, ["karakol_gri_isik"]),
            ("Borga, tezgâhın altından küçük bir bez kese uzatıyor: 'Annemin kemik zarlarından birini ben de gömdüm. Hald'a sor.' Keseyle birlikte bir tulum temiz su da bırakıyor.", {"hunger": 10}, ["borga_dostu", "borga_kemik_zar_ipucu"], ["su_matarasi"]),
        ], tag="social"),
        C("c6_dinle_cik", "Dinle ve Hald'ı bulmak üzere kalk.", s07),
    ]))

# ---------------------------------------------------------------- S07
scenes.append(scene(
    s07, "Yaşlı Hald", "hald_kulubesi", "yasli_hald", "amb_kilise_ruzgar",
    [
        N("Terk edilmiş küçük kilisenin arkasında, kenarına otlar yosun gibi sinmiş bir kulübe duruyor. Kapıyı çalmana gerek kalmıyor; ahşap kapı, sen elini kaldırdığında kendiliğinden aralanıyor."),
        N("İçeride, gözleri sütlü bir perde gibi beyazlamış ihtiyar bir adam, kemik düğmeli bir cüppeyle ocağın başında oturuyor. Yüzü sana dönük değil ama yönünü biliyor. Etrafta kurutulmuş otlar, kemik tespihler, sayfaları ter lekeli bir defter."),
        V("Hald", "Cebinde sıcaklığını hissediyorum, evlat. Dokunma, bana da gösterme. Önce sor, sonra karar ver."),
        V("Hald", "Bu köyde herkes bir şey arıyor: kimi ekmek, kimi şifa, kimi bir günah affı. Sen ise bir şeyi geri getirmeye geldin. Henüz ne olduğunu bilmiyorsun."),
    ],
    [
        C("c7_zari_goster", "Kader Zarı'nı Hald'a göster.", s08, flags=["hald_zari_gordu"], req=["kader_zari_alindi"]),
        R("c7_sakin_sor", "Zarı gizleyip sakin sorular sor: Hald'ın güvenini kazanırsan bilgiyle birlikte şifa da alırsın, yoksa bilmece içinde kaybolursun.", s08, [
            ("Hald'ın sesi bir an kısılıyor; fazla bilmek isteyen bir yabancıya kapıyı kapamıyor ama çayını da ikram etmiyor.", {"health": -4}, []),
            ("Hald çayını sana vermeden önce duraksıyor; bilmece gibi konuşuyor ve çoğu şeyi anlamıyorsun.", {}, []),
            ("Hald sana kurutulmuş elma ve sıcak bir bitki çayı ikram ediyor.", {"hunger": 8, "thirst": 10}, []),
            ("Hald, ocağın üstündeki kazandan sana sıcak bir kâse çorba ve bitki çayı veriyor.", {"hunger": 12, "thirst": 12}, ["hald_guveni"]),
            ("Hald uzun bir sessizlikten sonra gülüyor: 'Zarı kimseye göstermeyeceğine yemin et.' Sonra sana çorba, çay ve acı otlardan yoğurduğu bir merhem veriyor.", {"hunger": 10, "thirst": 10}, ["hald_guveni"], ["sifa_merhemi"]),
        ], tag="social"),
    ]))

# ---------------------------------------------------------------- S08
scenes.append(scene(
    s08, "Terazi Taşı'nın Hikâyesi", "hald_kulubesi", "yasli_hald", "amb_kilise_ruzgar",
    [
        N("Hald parmaklarını ocağa uzatıyor, ısınmak için değil; ateşin ne söylediğini dinlemek için. Alevler cılız bir sesle çıtırdıyor ve ihtiyarın yüzünde, kırışıklıkların arasında, kızıl bir harita beliriyor."),
        V("Hald", "Eskiden Drakmor'da otuz altı yüzlü bir taş vardı: Terazi Taşı. Her yüzü bir erdem ya da bir günahtı. Taş bütün oldukça kefeler dengedeydi. Bir yüzü kırıldı. Kimse nasıl olduğunu, kimin yaptığını bilmez."),
        V("Hald", "O günden beri ne iyilik karşılığını buluyor ne kötülük cezasını. Kıtlık, veba, sis: hepsi o çatlağın içinden sızıyor, evlat."),
        V("Hald", "Kader Zarı, kırık yüzün gölgesi gibidir. Atan ellerin kaderini değiştirmez; bir başkasınınkini değiştirir. Ve her seferinde taş bunu kaydeder. Bedelsiz kader olmaz."),
        V("Hald", "Köprüdeki karakola gidiyorsan, orada ilk kez seçmen gerekecek. Seçiminle bir canı ya kurtaracaksın ya da ezeceksin. Kimin olduğunu orada anlarsın."),
    ],
    [
        C("c8_kirik_tasi_sor", "Kırık taşın yerini sor.", s09, flags=["kirik_tas_ipucu", "hald_terazi_bilgisi"]),
        C("c8_veda_et", "Veda et ve yoluna devam et.", s09, flags=["hald_terazi_bilgisi"]),
    ]))

# ---------------------------------------------------------------- S09
scenes.append(scene(
    s09, "Mezar Arabası", "kul_koyu_mezarlik", "mezarci_oss", "amb_toprak_kurek",
    [
        N("Köyün çıkışındaki yol, mezarlığın kıyısından geçiyor. Taze toprak yığınları arasında, kemik gibi beyaz saçlı, dişleri eksik bir adam, elindeki kürekle yeni bir çukur açıyor. Yanında üzeri bezle örtülü bir kızak var; bezin altında bir cesedin ayakları görünüyor."),
        N("Mezarcı Oss. Köyde kimse onunla konuşmuyor, kimse onun gömdüğü yere yaklaşmıyor. Ama ölüleri o taşıyor, ölülerin sırrını da onlarla birlikte."),
        V("Oss", "Yardım edersen hakkını öderim; edemezsen yolundan çekil. Şu kabrin başındaki adakları görüyor musun? Süt, ekmek, bal. Ölüler yemiyor. Ama canlıların dokunması günah."),
        V("Oss", "Bana bakma öyle. Bu köyde herkes bir gün buraya gelir; ben yalnızca yol gösteririm."),
    ],
    [
        R("c9_adaklardan_al", "Mezar adaklarından gizlice erzak al: ölülerin payını çalmanın bedeli ağır olabilir, ama aç karna ekmek ekmektir.", s10, [
            ("Ekmek küflü, süt ekşi; yine de açlıkla yutuyorsun. Midene sancı saplanıyor, Oss seni görüp küreğini sallıyor.", {"health": -12, "hunger": 5}, ["mezar_adagi_calindi"]),
            ("Oss seni yakalıyor. Cesedin başında ne iş yapıyorsun sorusuna cevabın yok; bir miktar altın bırakıp çekiliyorsun.", {"gold": -8}, ["mezar_adagi_calindi"]),
            ("Bir ekmek ve bir kap süt kurtarıyorsun. Ölüler karşı çıkmıyor.", {"hunger": 15, "thirst": 5}, ["mezar_adagi_calindi"]),
            ("Taze bal ekmeği ve süt dolu bir testi alıyorsun; Oss başını çeviriyor, görmemiş gibi yapıyor.", {"hunger": 25, "thirst": 10}, ["mezar_adagi_calindi"]),
            ("Adakların arasında, kimsenin dokunmadığı büyük bir kabın içinde bal, ceviz ve kuru incir; dibinde eski, ağır bakır paralar. Oss'un gözleri seni izliyor ama küreği inmiyor.", {"hunger": 25, "thirst": 10, "gold": 12}, ["mezar_adagi_calindi"]),
        ], tag="stealth"),
        C("c9_oss_a_yardim", "Oss'a cesedi kızağa yüklemesinde yardım et (ağır iş, ama Oss hakkını öder).", s10,
          stats={"health": -3, "gold": 12}, flags=["oss_a_yardim_edildi"], grant=["sifa_merhemi"]),
        C("c9_gec_git", "Adaklara dokunmadan ve konuşmadan yoluna devam et.", s10),
    ]))

# ---------------------------------------------------------------- S10
scenes.append(scene(
    s10, "Terk Edilmiş Değirmen", "terk_edilmis_degirmen", None, "amb_dere_degirmen",
    [
        N("Yol, çatısı çökmüş bir su değirmeninin yanından geçiyor. Çarkın yarısı çamura gömülü, diğer yarısı gökyüzüne bir iskelet eli gibi uzanıyor. Dere hâlâ akıyor ama gri, kenarlarda küf gibi bir köpük birikmiş; suyun üstünde hiçbir kuş yok."),
        N("İçeride un çuvallarının kalıntısı, kemirgen izleri, eski bir ateş yeri var. Birisi burada geceyi geçirmiş olmalı; ateşin külü hâlâ tamamen soğumamış."),
        N("Zar kuşağında bir an ısınıyor, sonra yine soğuyor. Üst kattan, tahtaların arasından, kısık bir nefes duyuyorsun: biri ya da bir şey, seni izliyor."),
    ],
    [
        R("c10_dere_suyu", "Dere suyunu bezle süzüp tulumunu doldur: bozuk su seni hasta eder, ama pınar gözü bulursan günlerce yetecek temiz su.", s11, [
            ("Suyun dibinde ölü bir kemirgen var; fark etmeden içmişsin. Karnın kıvrılıyor.", {"health": -10, "thirst": 5}, ["dere_suyu_bozuk"]),
            ("Su bulanık ve ağır; içmek için çok zorlanıyorsun.", {"thirst": 10}, []),
            ("Suyu birkaç kat bezden geçirdin; tadı kötü ama içilebilir.", {"thirst": 20}, []),
            ("Çarkın yamacındaki bir pınardan temiz su çekiyorsun.", {"thirst": 30}, []),
            ("Taş yatağın altında bir pınar gözü buluyorsun: berrak, soğuk ve tatlı. Tulumu doldurup iki avuç daha içiyorsun.", {"thirst": 40}, ["degirmen_pinari_bilgisi"], ["su_matarasi"]),
        ], tag="survival"),
        R("c10_yiyecek_ara", "Değirmenin içini yiyecek için ara ve kapan kur: sıçanlar ısırır, ama şansın yaverse tavşan ya da saklı bir erzak bulursun.", s11, [
            ("Un çuvalının arkasında yuvasını koruyan büyük bir sıçan elini ısırıyor.", {"health": -10}, ["sican_isirigi"]),
            ("Çuvallar boş, tavan akıyor; zamanını boşa harcadın.", {}, []),
            ("Dibinde biraz un kalmış; ıslak un hamurunu pişirmeden yutuyorsun.", {"hunger": 10}, []),
            ("Eski bir ateş yerinin altında gömülü kuru bir ekmek ve kurutulmuş balık buluyorsun.", {"hunger": 20}, []),
            ("Kurduğun kapana yağlı bir tavşan düşmüş. Köz üstünde hızlıca pişiriyorsun; dumanı kimse görmeden. Artanını çantana atıyorsun.", {"hunger": 25}, ["degirmende_av"], ["kurutulmus_et"]),
        ], tag="survival"),
        R("c10_haydut_yuzles", "Üst kattaki gölgeyle yüzleş: saklanan bir dezertör olabilir. Dövüşürsen kan akar, ama kazanırsan sakladığı ganimeti alırsın.", s11, [
            ("Gölge, paslı bir orakla önünü kesiyor. Kolundan derin bir yara alıyor ve merdivenden yuvarlanarak kaçıyorsun.", {"health": -16}, ["degirmen_haydudu_yarali"]),
            ("Dezertör seni itip merdivenden aşağı atıyor ve kaçıyor. Dizin çürüyor ama canın sağ.", {"health": -6}, ["degirmen_haydudu_yarali"]),
            ("Kısa bir boğuşmanın ardından dezertör, bir kese bırakıp çatı boşluğundan kaçıyor. İçinde birkaç bakır var.", {"health": -3, "gold": 10}, ["degirmen_haydudu_yenildi"]),
            ("Dezertörü yere deviriyorsun. Bıçağını elinden alıyorsun; kuşağında karakoldan çaldığı bir kese ve bir tulum su var.", {"gold": 15, "thirst": 10}, ["degirmen_haydudu_yenildi"], ["su_matarasi"]),
            ("Dezertör, zarı görünce dizleri üstüne çöküyor: 'Taşın yolcusu... ' Titreyen elleriyle zulasını uzatıyor: ağır bir kese ve karakoldan kaçırdığı sağlam bir hançer.", {"gold": 25}, ["degirmen_haydudu_yenildi"], ["pasli_hancer"]),
        ], tag="combat"),
        C("c10_yola_devam", "Değirmene girmeden yoluna devam et.", s11),
    ]))

# ---------------------------------------------------------------- S11
scenes.append(scene(
    s11, "Sis Yolu Kuyruğu", "sis_yolu", None, "amb_sis_fisilti",
    [
        N("Yol bir noktada sisin içine dalıyor. Önünde, beş on kişilik bir sıra sessizce ilerliyor: sırtlarında çuvallar, kucaklarında çocuklar. Hepsinin gözü karakola dikili. Ayak sesleri tek bir ritimde; sanki hepsi aynı bedenin parçaları."),
        N("Hiçbirinin yüzünü net görmüyorsun. Sis, sanki onlarla seni birbirinizden ayırıyor. İçlerinden biri, belki de hepsi, arada fısıldıyor. Fısıltı hiçbir dile benzemiyor, ama bir an için anlıyorsun: 'Taş... taş...'"),
        N("Cebindeki zar sıcak. Çok sıcak. Sıradaki yaşlı bir kadın sana dönüp bakıyor ve gözlerinin içinde, bir an, otuz altı küçük yüz görüyorsun."),
    ],
    [
        C("c11_sessizce_ilerle", "Sıraya gir ve sessizce ilerle.", s12),
        R("c11_fisiltilari_dinle", "Fısıltıların kaynağına kulak ver: zihnin sisin içinde kaybolabilir, ama doğru duyarsan Taş'ın sırrından bir parça kazanırsın.", s12, [
            ("Fısıltılar bir anda yükseliyor; kulaklarında bir çığlığa dönüşüyor. Kuyruktaki yaşlı kadın seni kolundan tutup silkeliyor.", {"health": -6, "thirst": -5}, ["sis_fisiltisini_dinledi"]),
            ("Fısıltılar anlaşılmıyor; yalnızca 'taş' kelimesini seçebiliyorsun.", {"thirst": -3}, ["sis_fisiltisini_dinledi"]),
            ("Fısıltının bir kısmını duyuyorsun: 'Otuz altıncı... bekleniyor.'", {}, ["sis_fisiltisini_dinledi"]),
            ("Fısıltılar karakolun içinden geliyor gibi; nöbetçilerin gece görev değiştirdiğini ve gri bir ışığın yandığını duyuyorsun.", {}, ["sis_fisiltisini_dinledi", "karakol_bilgisi"]),
            ("Fısıltılar bir anlığına tek bir sese dönüyor: 'Yolcu, zarı kimseye verme.' Zar elinde ısınıyor ve kaderine bir yüz daha ekleniyor.", {"fate_tokens": 1}, ["sis_fisiltisini_dinledi", "karakol_bilgisi"]),
        ], tag="lore"),
        C("c11_dedikodu_al", "Sıradaki bir yolcuya 4 altına karakolun içini sor.", s12,
          stats={"gold": -4}, flags=["karakol_bilgisi"], gold=4),
    ]))

# ---------------------------------------------------------------- S12
scenes.append(scene(
    s12, "Eski Taş Köprü Karakolu", "eski_tas_kopru", "ciftci_garrik", "amb_kopru_nehir",
    [
        N("Eski Taş Köprü, sisli nehrin üstünde bir kemik gibi kıvrılıyor. Karakolun kapısında üç silahlı nöbetçi, yanlarında kürkü omzunda, bakışı keskin Kaptan Varn duruyor. Meşaleler sisin içinde kızıl birer leke."),
        N("Kapının önünde, elleri bağlı bir köylü diz çökmüş. Garrik, köyün çiftçisi: yüzü sıcaktan kızarmış, dudakları çatlak. Kaptan onu 'veba taşıyor' diye köprüden aşağı atmaya hazırlanıyor."),
        V("Garrik", "Kızım karşı kıyıda! Hasta değilim, tanrı şahidim, ateş yalnızca sıcaktan! Söyle, bana yardım et, yabancı!"),
        V("Kaptan Varn", "Köprüye adım atmadan sınırı geçemezsin. Bu adam sınırı geçemeyecek. Elini cebinden çıkarıp savunmaya kalkarsan, sen de sırada beklersin."),
        N("Cebindeki zar, deri kılıfın içinde sızlıyor. Hald'ın sözü kulağında: 'Bir başkasının kaderini değiştirir.' Seçim senin: zarın gücüne mi güveneceksin, altına mı, yoksa sıraya geri mi döneceksin?"),
    ],
    [
        R("c12_zari_at", "Kader Zarı'nı Garrik'in kaderi için at: kader değişir, ama taş bedelini ister; kötü bir atış Garrik'in ölümü ve senin kanın demektir.", s13, [
            ("Zar avucundan kayıp taş zemine çarpıyor; ölüm yüzü. Kaptan elini kaldırıyor ve Garrik köprüden aşağı itiliyor. Taş bedelini senden alıyor.", {"health": -15, "fate_tokens": -1}, ["ilk_kader_degisimi", "garrik_oldu", "kader_zari_bedeli_odendi"]),
            ("Zar tutuyor ama yarım: Kaptan Garrik'i indirmiyor, onu öldürmüyor da. İki nöbetçi sopa sallıyor, Garrik yarı baygın, bir bacağı sakat halde yere seriliyor.", {"health": -5}, ["ilk_kader_degisimi", "garrik_sakat"]),
            ("Zar, düşmeden önce bir an havada duruyor. Kaptan Garrik'i kovuyor: 'Köye geri dön, bir daha buraya yaklaşma.'", {}, ["ilk_kader_degisimi", "garrik_surgun"]),
            ("Zarın yüzü Garrik'in alnındaki ateşe değer gibi: kaptan bir adım geriliyor. 'Ateş değil, sıcak,' diyor ve bağları kesiyor. Garrik, minnetle cebinden küçük bir kese çıkarıp sana uzatıyor.", {"gold": 10}, ["ilk_kader_degisimi", "garrik_kurtuldu"]),
            ("Zar, dokuz yüzlü bir sessizlik yaratıyor. Kaptan Varn'ın gözleri bir an boşalıyor; sonra bağları kendisi kesiyor. Garrik'in kızı nehrin öbür yanından el sallarken, zar elinde yeni bir kor gibi parlıyor.", {"fate_tokens": 1, "gold": 10}, ["ilk_kader_degisimi", "garrik_kurtuldu", "kaptan_varn_sarsildi"]),
        ], tag="lore", req=["kader_zari_alindi"]),
        R("c12_kaptana_altin", "Kaptan Varn'a 10 altın uzat ve adamı serbest bırakmasını iste: rüşvet işe yarayabilir ya da kaptanı çileden çıkarabilir.", s13, [
            ("Kaptan altını sinirle yere atıyor: 'Bana rüşvet mi?' Garrik'i itiyor; gardiyanlar seni de tehdit ediyor.", {"health": -10, "gold": -10}, ["garrik_oldu", "karakol_dikkat_cekti"]),
            ("Kaptan altını alıp cebine atıyor ama Garrik'i bırakmıyor.", {"gold": -10}, ["garrik_oldu"]),
            ("Kaptan duraksıyor; Garrik'i köprüden atmıyor, ama çıkış kapısına da sokmuyor.", {"gold": -10}, ["garrik_surgun"]),
            ("Kaptan altını sayıp başını sallıyor. Garrik serbest kalıyor, kaptan sana uzun bir bakış fırlatıyor.", {"gold": -10}, ["garrik_kurtuldu", "karakol_dikkat_cekti"]),
            ("Kaptan altını geri uzatıyor: 'Bu vebalı değil, sen hesabını kapat.' Garrik serbest; yanına bir ekmek ve küçük bir kese bırakıyor.", {"hunger": 10, "gold": 8}, ["garrik_kurtuldu"]),
        ], tag="social", gold=10),
        C("c12_arada_kalma", "Araya girme; başını çevirip sıraya geri dön.", s13, flags=["garrik_oldu", "garrik_kaderine_terk_edildi"]),
    ]))

# ---------------------------------------------------------------- S13
scenes.append(scene(
    s13, "İlk Bedel", "eski_tas_kopru", "muhafiz_kaptan_varn", "amb_kopru_nehir",
    [
        N("Garrik'in kaderi artık yazıldı; nehirden yükselen sis, her ne olduysa onu da yutmuş gibi. Karakolun kapısındaki nöbetçiler yeniden yerlerini alıyor, sanki hiçbir şey olmamış."),
        N("Zar avucunda yeni ısınmış bir kor gibi. Hald haklıydı: bir şey eksildi, bir şey kayda geçti. Kulağında, rüyadaki o fısıltının uzak bir yankısı var: 'Bir kefe doldu... bir kefe boş kaldı.'"),
        V("Kaptan Varn", "Sen sıradan bir yolcu değilsin. Ama kapı yalnızca doğru ellere açılır. Bekle, çağrılırsın."),
        N("Kapının önündeki taş sütunlara dayanıp bir an nefes alıyorsun. Susuzluk ve açlık yeniden kemirmeye başlıyor; nöbetçilerden biri, sütunun gölgesinden sana bakıyor."),
    ],
    [
        R("c13_nobetciden_su", "Nöbetçiden bir tulum su dile: kaptanın gözü altında merhamet gösteren biri bulursan şansın var, yoksa mızrak kabzası kaburgana iner.", s14, [
            ("Nöbetçi mızrağıyla seni ittiriyor: 'Geri çekil, işaretli!' Dizin taşa çarpıyor.", {"health": -8}, []),
            ("Nöbetçi omuz silkip yüzünü çeviriyor.", {}, []),
            ("Nöbetçi bir yudum su verip kuyruğa dönmeni söylüyor.", {"thirst": 10}, []),
            ("Nöbetçi, Kaptan'ın gözü üstündeyken bile sana bir tulum su uzatıyor.", {"thirst": 25}, []),
            ("Nöbetçi gizlice sana bir tulum su ve bir parça kuru et uzatıyor: 'Sen Garrik'i hatırlıyorsun. Biz de.'", {"thirst": 10, "hunger": 10}, ["nobetci_minneti"], ["su_matarasi", "kurutulmus_et"]),
        ], tag="social"),
        C("c13_karakola_yuru", "Karakolun kapısına doğru yürü.", s14),
        C("c13_zari_kilifla", "Zarı kılıfına koy ve bir süre dokunma.", s14, flags=["zar_dinlendirildi"]),
    ]))

# ---------------------------------------------------------------- S14
scenes.append(scene(
    s14, "Sınır Karakolu", "eski_tas_kopru", "muhafiz_kaptan_varn", "amb_kopru_nehir",
    [
        N("Karakolun taş avlusu, sabahın değil, bitmeyen bir akşamın ışığıyla yıkanıyor. Meşaleler sis yüzünden kızıl birer leke. Nöbetçiler sana bakmıyor ama kulakları sende."),
        N("Kaptan Varn, kürkünün yakasını kaldırmış, köprünün ucundaki ağır demir kapıyı elinin tersiyle gösteriyor. Gözleri ise bir an için kemer kuşağının üzerinde, zarın durduğu yerde asılı kalıyor."),
        V("Kaptan Varn", "Karantina damgası olmadan kimse geçmez. Ama bugün gördüklerimden sonra... Kapıdaki o işin hesabı bende."),
        V("Kaptan Varn", "Söyle bakalım yolcu, Garrik'e ne yaptığını sen nasıl hatırlıyorsun?"),
    ],
    [
        C("c14_garrik_kurtuldu", "Garrik'in kurtulduğunu ve Kaptan'ın bunu kabul ettiğini hatırlat.", s15a,
          flags=["varn_hesabi_gordu"], req=["garrik_kurtuldu"]),
        C("c14_garrik_oldu", "Garrik'in köprüden gidişini sessizce kabullen.", s15b,
          flags=["varn_hesabi_gordu"], req=["garrik_oldu"]),
        C("c14_garrik_surgun", "Garrik'in köye sürüldüğünü ve sağ kaldığını söyle.", s15c,
          flags=["varn_hesabi_gordu"], req=["garrik_surgun"]),
        C("c14_garrik_sakat", "Garrik'in sakat ama hayatta olduğunu söyle.", s15c,
          flags=["varn_hesabi_gordu"], req=["garrik_sakat"]),
        C("c14_sessiz_kal", "Hiçbir şey söyleme; yalnızca damgayı bekle.", s15b),
    ]))

# ---------------------------------------------------------------- S15 (3 varyant)
scenes.append(scene(
    s15a, "Varn'ın Minneti", "eski_tas_kopru", "ciftci_garrik", "amb_kopru_nehir",
    [
        N("Varn omuz silkip bir adım geri çekiliyor. Nöbetçilerden biri, yırtık bir bezle sarılı bir bohça getiriyor; arkasında, ellerindeki bağların izini ovuşturan Garrik yürüyor. Yüzündeki kızarıklık çekilmiş; geriye yalnızca yorgunluk ve minnet kalmış."),
        V("Garrik", "Kızıma yetişmeden önce sana bir şey bırakmadan gidemem. Ekmek de var, su da. Yarım ekmek, ama yürekten."),
        V("Kaptan Varn", "Damgayı alın, ve beni görmediğinizi unutun."),
        N("Gür sesi, bir an için, korkaktan çok insana benziyor."),
    ],
    [
        C("c15a_ekmegi_al", "Garrik'in bohçasını kabul et.", s16,
          stats={"hunger": 25, "thirst": 25}, flags=["garrik_minneti", "karantina_damgasi_alindi"]),
        C("c15a_reddet", "Ekmeği reddet: 'Kızına götür, onun ihtiyacı var.'", s16,
          stats={"fate_tokens": 1}, flags=["garrik_minneti", "karantina_damgasi_alindi", "garrik_ekmegini_reddetti"]),
    ]))

scenes.append(scene(
    s15b, "Varn'ın Soğukluğu", "eski_tas_kopru", "muhafiz_kaptan_varn", "amb_kopru_nehir",
    [
        N("Varn, damga demirini ocakta döndürürken tek kelime etmiyor. Kapıda asılı kalan sessizlik, köprüden aşağı düşmüş bir çığlığın hâlâ nehirde süzülmesi gibi. Meşalelerin alevi, demirin kızıllığında bir an titriyor."),
        V("Kaptan Varn", "Hiçbirimiz bir şey yapmadık. Kural yaptı. Bu cümleye alışın, yolcu. Yolda sıkça duyacaksın."),
        N("Nöbetçilerden biri bakışını kaçırıyor. Elinde sert bir ekmek parçası ve sızdıran bir tulum var; Kaptan fark etmeden ona doğru uzatıyor."),
    ],
    [
        C("c15b_harc_ode", "Geçiş harcı olarak 5 altın öde; nöbetçiden su ve ekmek al.", s16,
          stats={"gold": -5, "hunger": 20, "thirst": 25}, flags=["karantina_damgasi_alindi", "varn_harci_odendi"], gold=5),
        C("c15b_sessiz_gec", "Harç ödemeden damgayı al ve nöbetçinin bıraktığı tuluma uzan.", s16,
          stats={"hunger": 18, "thirst": 18, "health": -5}, flags=["karantina_damgasi_alindi"]),
    ]))

scenes.append(scene(
    s15c, "Varn'ın Yarım Merhameti", "eski_tas_kopru", "muhafiz_kaptan_varn", "amb_kopru_nehir",
    [
        N("Varn bir süre sana, sonra zarın bulunduğu kuşağa bakıyor. Nehirden gelen soğuk bir rüzgâr meşalelerin dilini yatırıyor. Alevlerin gölgesi, kaptanın yüzünde bir maske gibi duruyor."),
        V("Kaptan Varn", "Ölmedi, ama köprüden geçemeyecek. Yarım bir karar bu. Yarım kararlarla yaşamayı öğrenin. Hepimiz öğreniyoruz."),
        N("Kaptan nöbetçi aşçıya işaret ediyor; kısa süre sonra önüne sıcak bir kâse çorba ve bir tas su konuyor. Hiçbir şey sorulmuyor."),
    ],
    [
        C("c15c_corba_ic", "Çorbayı ve suyu kabul et.", s16,
          stats={"hunger": 25, "thirst": 25}, flags=["karantina_damgasi_alindi"]),
        C("c15c_tesekkur", "Kaptan'a teşekkür edip aceleyle damgayı al; çorbayı sonra düşünürsün.", s16,
          stats={"hunger": 8, "thirst": 8}, flags=["karantina_damgasi_alindi"]),
    ]))

# ---------------------------------------------------------------- S16
scenes.append(scene(
    s16, "Köprü Geçişi", "eski_tas_kopru", None, "amb_nehir_sis",
    [
        N("Demir kapı, bir hayvan ağzı gibi gıcırdayarak açılıyor. Köprünün taşları çatlak, kenarları kaygan; aşağıda nehir sessizce akıyor, rengi gri, kıyıları yosunlu. Yürüdükçe her adımın altında bir şeyin, çok derinlerde, uyanıyormuş gibi kıpırdadığını hissediyorsun."),
        N("Köprünün ortasında, kemerin altındaki kovuğa yağmurlukla kapatılmış küçük bir sarnıç var. Birileri buraya yolcular için bir tas bırakmış. Nehrin sisinden daha temiz görünüyor."),
        N("Karşı kıyıda Kül Ovası uzanıyor. Ufuk yok; gökle toprak aynı külden yapılmış gibi. Zar kuşağında ısınıyor: nehrin yüzünde, sana ait olmayan bir şey seni bekliyor."),
    ],
    [
        C("c16_sarnic_suyu", "Sarnıçtan su iç; kovuğa eğilirken dikkatli ol.", s17,
          stats={"health": -3, "thirst": 20}, flags=["sarnic_suyu_icildi"]),
        R("c16_nehre_bak", "Nehrin yüzündeki yansımaya bak: zar sana bir şey göstermek istiyor, ama aynadaki yüz seni içine çekebilir.", s17, [
            ("Yansımanda otuz altı yüzlü bir taş küre var ve kırık yüzün yerinde kendi yüzün. Ayağın kayıyor; bir an için nehirde kendini boğuluyormuş gibi görüyorsun.", {"health": -10, "thirst": -5}, ["nehirde_kendi_yuzu"]),
            ("Sudaki yansıma bulanıyor; baktığında yalnızca gri bir ışık görüyorsun.", {}, []),
            ("Suyun yüzünde soluk bir halka dolaşıyor; bir fısıltı hatırlıyorsun: 'Sıra sende.'", {"thirst": 10}, ["sis_fisiltisini_dinledi"]),
            ("Nehrin aynasında Hald'ın cüppesinin bir ucu görünüyor; elindeki kemik düğme sana el sallıyor gibi.", {"thirst": 15}, ["hald_gorunumu"]),
            ("Zar ısınıyor; suyun ortasında küçük bir ışık çemberi doğuyor. Çember dağıldığında elinde sıcak bir his ve kaderine eklenmiş bir yüz kalıyor.", {"fate_tokens": 1, "thirst": 20}, ["nehir_lutfu"]),
        ], tag="lore"),
        C("c16_hemen_gec", "Duraksamadan köprüyü geç.", s17),
    ]))

# ---------------------------------------------------------------- S17
scenes.append(scene(
    s17, "Kül Ovası", "kul_ovasi", None, "amb_kul_ruzgari",
    [
        N("Kül Ovası adı gibi: kimin hangi yangında küle döndüğünü kimse bilmiyor ama toprak, ayak bastıkça gri bir buhar gibi yükseliyor. Ufukta kuru ağaç gövdelerinin siyah iskeletleri, gökyüzünde alacalı, hasta bir ışık."),
        N("Eski Kervan Yolu, ovayı bir yara izi gibi ortadan kesiyor. Tekerlek izleri taş gibi sertleşmiş; üzerlerinde geçmiş yılların kervanlarının yankısı var, sanki yürüyenlerin sesi toprağa sinmiş."),
        N("Rüzgâr ensende fısıldıyor, ama sözcük yok, yalnızca soğuk. Havanın kararmak üzere olduğunu hissediyorsun; karnın ise karanlıktan daha çok seni telaşlandırıyor."),
    ],
    [
        R("c17_ot_ara", "Yolun kenarındaki kuru tarla kalıntılarında yiyecek ara: toprak zehirli köklerle dolu, ama sağlam bir kuş yuvası ya da ekin bulursan yolu rahat tamamlarsın.", s18, [
            ("Toprağın altında zehirli bir kök var. Çiğnediğin anda dilin uyuşuyor; midene ağrı saplanıyor.", {"health": -10, "hunger": 3}, ["zehirli_kok_yendi"]),
            ("Kuru saplardan başka bir şey yok; sonuçta ellerin kül oluyor.", {}, []),
            ("Birkaç yabani soğan ve kuru ot kökü buluyorsun. Tatsız ama sıcak.", {"hunger": 12}, []),
            ("Yerde unutulmuş bir çuvalın içinde sert buğday taneleri var. Çiğneyip yutuyorsun, bir avucu da çantana atıyorsun.", {"hunger": 20, "thirst": -3}, [], ["kurutulmus_et"]),
            ("Kuru bir hendeğin dibinde yabani bir kuş yuvası: içinde taze yumurta. Çiğ olsa da değerli; yuvanın altında da eski bir kese gömülü.", {"hunger": 30, "thirst": 5, "gold": 10}, ["yumurta_bulundu"]),
        ], tag="survival"),
        C("c17_yola_devam", "Yiyecek aramadan yürüyüşe devam et.", s18),
    ]))

# ---------------------------------------------------------------- S18
scenes.append(scene(
    s18, "Kervan Enkazı", "kervan_enkazi", None, "amb_kul_ruzgari",
    [
        N("Yolun bir kıvrımında devrilmiş üç araba, yarısı kömürleşmiş. Tekerlekler gökyüzüne bakıyor. Etrafa dağılmış çuvallar, kırık testiler, bir de kuruyup taşlaşmış bir ekmek parçası."),
        N("Cesetler yok; yalnızca iz var: yerde sürüklenme çizgileri, kırık tırnak izleri. Ve duvarın yerine kullanılan bir arabanın kenarında, taze kazınmış bir yazı: 'Sisten çıkanları bekleyin.'"),
        N("Cebindeki zar ağırlaşıyor. Enkazın içinde bir şey var; belki yiyecek, belki bir tuzak. Kervancı kaçmış olabilir, ama hazinesini yanına almış mıydı?"),
    ],
    [
        R("c18_enkazi_ara", "Enkazı karıştırarak erzak ve eşya ara: devrik tahtalar seni ezebilir, ama kervancının saklı hazinesi gece boyu yetecek kadar değerli.", s19, [
            ("Devrik bir arabanın tahtası altında kalıyor; sol omzun çok acıyor. Bir şey bulamadan çıkabiliyorsun.", {"health": -12}, ["enkazda_yaralandi"]),
            ("Çuvallar boş; testilerin hepsi çatlak. Zaman kaybı.", {}, []),
            ("Çatlak bir testide hâlâ biraz su ve kurutulmuş meyve var.", {"hunger": 10, "thirst": 15}, []),
            ("Kervanın erzak sandığı yarı yanık ama içindeki kuru et ve peksimet sağlam; bir de bir kese bakır.", {"hunger": 20, "thirst": 5, "gold": 10}, []),
            ("Yanmamış bir sandığın içinde bir kese altın, bir tulum tatlı su ve kuru incir. Kervancı kaçmış, ama hazinesi kalmış.", {"gold": 25, "hunger": 15}, ["kervan_hazinesi_bulundu"], ["su_matarasi"]),
        ], tag="survival"),
        C("c18_yazi_incele", "Yazıyı incele ve enkazı olduğu gibi bırak.", s19, flags=["sisten_cikanlar_yazisi"]),
    ]))

# ---------------------------------------------------------------- S19
scenes.append(scene(
    s19, "Gece Basıyor", "kul_ovasi_gece", None, "amb_gece_kul",
    [
        N("Gün bir anda sönüyor, sanki biri ışığı avucunun içine almış gibi. Gökyüzü kurşuna dönüyor; ova siyahın her tonunda. Ayaz kemiklerine iniyor."),
        N("Uzakta bir yerde, çok uzakta, bir kurt uluması duyuluyor; sonra susuyor. Sis Sınırı henüz görünmüyor, ama havada bataklık nemi kokusu var."),
        N("Karanlıkta yürümek ya da ateş yakıp beklemek. İkisi de bedel isteyecek: ateş seni ısıtır ama uzaktan görünür kılar; karanlıkta yürümek ise ayağını ve cesaretini sınar."),
    ],
    [
        R("c19_ates_yak", "Yol kenarındaki çalılarla ateş yakmayı dene: kıvılcım çıkmazsa ellerin yanar, ama ateş gürlerse uzaktaki bir ışık sana cevap verebilir.", s20, [
            ("Ateş yanmıyor; kıvılcım ellerini yakıyor, soğuk daha da derinine işliyor.", {"health": -8}, []),
            ("Çalılar nemli. Ateş cılız; yine de biraz ısınıyorsun.", {"health": 2}, []),
            ("Ateş çıkıyor; üstüne ısıttığın birkaç kuru ot kökü kısmen karnını doyuruyor.", {"health": 5, "hunger": 5}, ["ates_yakildi"]),
            ("Ateş gürüldüyor; uzaktan görülen bir ışık, belki de seni bekleyen birine işaret ediyor.", {"health": 8, "thirst": 5}, ["ates_yakildi", "uzaktan_isik_goruldu"]),
            ("Ateş mavi bir ışıkla parlıyor ve ovanın öte yanında başka bir ışık, cevap verir gibi yanıp sönüyor.", {"health": 10}, ["ates_yakildi", "uzaktan_isik_goruldu", "mavi_ates_isareti"]),
        ], tag="survival"),
        C("c19_karanlikta_yuru", "Ateş yakmadan, karanlıkta ışığa doğru yürümeye devam et.", s20,
          stats={"health": -6}, flags=["karanlikta_yurundu"]),
    ]))

# ---------------------------------------------------------------- S20
scenes.append(scene(
    s20, "Uzaktaki Ateş", "kamp_atesi", "rahibe_sevra", "amb_ates_citirtisi",
    [
        N("Ovanın karanlığında, kemerin üzerinde sönük bir ateş. Yaklaştıkça iki yüz adım ötede siyah bir tekerlek izi çizgisi, içinde bir arabanın gölgesi ve yanında kapüşonlu bir figür beliriyor."),
        N("Figür ateşe doğru eğilmiş; ellerinde kemik yongalarından yapılmış bir tespih. Dudakları sessizce oynuyor, sanki bir ayin ya da bir hesap yapıyor. Her parça bir sayıya, her sayı bir isme karşılık geliyor gibi."),
        V("Rahibe Sevra", "Ateşe gel, yolcu. Ayakların üşümüş, karnın boş. Gözlerinde de o rüyadan gelen bir gölge var."),
        N("Sesi alçak, kuru ve yorgun; ama hançerin kınından bir parmak çıkmış olduğunu, ateşin ışığında bakır gibi parladığını görüyorsun."),
    ],
    [
        C("c20_acikca_yaklas", "Ellerini göstererek ateşe yaklaş.", s21, flags=["sevra_ile_tanisildi"]),
        R("c20_gizlice_yaklas", "Karanlıkta sessizce yaklaşıp önce onu gözlemle: kuru bir dal seni ele verirse hançer bulur, ama dikkatli olursan sırrını öğrenirsin.", s21, [
            ("Kuru bir dalı çiğnemişsin; Sevra'nın elindeki hançer parlıyor ve yan omzundan hafifçe sıyrılıyor. 'Bir daha gizlenme,' diyor.", {"health": -8}, ["sevra_ile_tanisildi", "sevra_hancer_yarasi"]),
            ("Sevra seni görmemiş gibi yapıyor ama alçak bir gülümseme belli ediyor.", {}, ["sevra_ile_tanisildi"]),
            ("Sevra'nın ağzından mırıldanılan sözleri duyuyorsun: otuz altı ad sayıyor, otuz beşte duruyor.", {}, ["sevra_ile_tanisildi", "sevra_otuz_bes_ad"]),
            ("Sevra'nın tespihindeki kemik parçalarının zarın kemiğiyle aynı olduğunu fark ediyorsun.", {}, ["sevra_ile_tanisildi", "sevra_ayni_kemik"]),
            ("Sevra gülerek başını çeviriyor: 'İyi gizlendin. Gerçi zarın seni ele veriyordu.' Elinden bir tas sıcak çay uzatıyor.", {"thirst": 15, "hunger": 5}, ["sevra_ile_tanisildi", "sevra_guveni_erken"]),
        ], tag="stealth"),
    ]))

# ---------------------------------------------------------------- S21
scenes.append(scene(
    s21, "Rahibe Sevra", "kamp_atesi", "rahibe_sevra", "amb_ates_citirtisi",
    [
        N("Kapüşonunu geri atıyor: otuzlarında bir kadın, saçları yarı kazınmış, alnında kül ve kemik tozuyla çizilmiş bir terazi işareti. Gözlerinde bir hesap defterinin kuruluğu var; ama kuruluğun altında, çok altında, bir kederin kıvılcımı."),
        V("Rahibe Sevra", "Ben Sevra. Kefe Rahibeleri'nin son iki rahibesinden biri. Diğeri bu sabah öldü. Ateşe gelen herkesi doyururum; ama herkes de bana bir soru borçludur."),
        N("Ateşin üstünde sıcak bir güveç kaynıyor: arpa, kuru et ve acı otlar. Yanında dolu bir su tulumu ve bataklık yolculukları için hazırlanmış, kapağı mumla mühürlü küçük bir şişe."),
    ],
    [
        C("c21_guvec_ye", "Sevra'nın güvecini ve suyunu şükranla kabul et.", s22,
          stats={"hunger": 35, "thirst": 30}, flags=["sevra_ikrami"], grant=["panzehir"]),
        C("c21_reddet_sor", "İkramı reddet; ilk önce kim olduğunu ve neden burada olduğunu sor.", s22,
          stats={"hunger": 5, "thirst": 5}, flags=["sevra_guvensiz"]),
    ]))

# ---------------------------------------------------------------- S22
scenes.append(scene(
    s22, "Otuz Altı Yüz", "kamp_atesi", "rahibe_sevra", "amb_ates_citirtisi",
    [
        N("Sevra tespihini ateşe tutuyor; kemik parçaları kızıllaşıyor. Alevin ışığında taş küreyi andıran yüzlü, ağır bir sessizlik ikinizi sarıyor."),
        V("Rahibe Sevra", "Gördüğün küre bir rüya değil, yolcu. 'Otuz Altı Yüzlü Hüküm' diyoruz ona. Her yüzü bir Yolcu. Her çağda Taş otuz altı kişi seçer: kefenin iki ucunu tutacak kişiler."),
        V("Rahibe Sevra", "Otuz beşi yerinde, otuz altıncı yüz çatladı. Çatlayan yüz bir taş değil, bir insandı. Otuz altıncı Yolcu hükmü taşıyamadı, ya da taşımayı reddetti. Kaçtı, öldü ya da kayboldu; kimse bilmiyor."),
        V("Rahibe Sevra", "Taş, onun yerini dolduracak birini çağırıyor. Fısıltı seni 'Yolcu' diye anıyorsa..."),
        N("Susuyor. Gözleri, kuşağındaki kemik zara iniyor. Zar ısınıyor."),
    ],
    [
        R("c22_zari_goster", "Kader Zarı'nı Sevra'ya göster ve gerçeği zorla: ya sırrı döker ya hançerini çeker; büyük bir başarıyla kız kardeşinin hikâyesini öğrenebilirsin.", s23, [
            ("Sevra zarı görünce irkiliyor, hançerine uzanıyor: 'Bunu bana gösterme!' Ateşin kıvılcımı yüzüne sıçrıyor; seni yaralayarak geri itiyor.", {"health": -10}, ["sevra_ile_gerildi"]),
            ("Sevra yüzünü kederle çeviriyor: 'Daha fazlasını bilmeye hazır değilsin.'", {}, []),
            ("Sevra zarı inceliyor: 'Bu zar çatlak yüzün sahibinin. Başka bir zar olamaz.' Elini çekiyor.", {"hunger": 3}, ["zar_catlak_yuzun_sahibi"]),
            ("Sevra gözyaşlarını silip fısıldıyor: 'Otuz altıncı Yolcu bir kadındı. Kız kardeşimdi.' Sana kısa bir tespih parçası uzatıyor.", {"thirst": 5}, ["sevra_kiz_kardesi_otuz_altinci", "tespih_parcasi_alindi"]),
            ("Zar parlıyor; Sevra'nın dizlerinin dibine bir halka ışık düşüyor. 'Sen... onun yerine seçilmedin. Onu geri getirmek için seçildin.' Tespih parçasını eline bırakıyor.", {"fate_tokens": 1}, ["sevra_kiz_kardesi_otuz_altinci", "tespih_parcasi_alindi", "tasin_gercek_ipucu"]),
        ], tag="social"),
        C("c22_dinle", "Zarı göstermeden Sevra'yı dinlemeye devam et.", s23, flags=["sevra_hikayesini_dinledi"]),
    ]))

# ---------------------------------------------------------------- S23
scenes.append(scene(
    s23, "Ateş Başında Rüya", "kamp_atesi", None, "amb_ruya_fisilti",
    [
        N("Ateş küllenirken, Sevra yorgun bir hayvan gibi yan yatıyor. 'Birkaç saat uyu,' diyor. 'Bataklık sınırı şafakla uyanıyor; yürümek için dinç olmalısın.' Sesi, uykuya meydan okuyan birinin sesi."),
        N("Gözlerini kapatıyorsun. Gri ova yeniden beliriyor: kürenin otuz altı yüzü bu kez birer yüz. Otuz beşi seni tanıyor; otuz altıncısı, çatlak olan, bir kadın yüzü gibi gülümsüyor ve dudağı kıpırdıyor: 'Gözcü Kulesi... kuleye gitme.'"),
        N("Sabaha karşı Sevra seni dürtüyor. Yüzü gölgelenmiş; avucunda bir parça kuru ekmek ve yarım tas su var. Ateşin son kızıl közü, gözlerinde bir an parlayıp sönüyor."),
    ],
    [
        C("c23_sakin_uyu", "Rüyayı unutmaya çalış; dinlen ve kendine gel (güvenli, ama rüyanın sırrı sende kalmaz).", s24,
          stats={"hunger": 5}, flags=["sakin_uyudu"]),
        R("c23_ruyayi_zorla", "Rüyaya geri dön ve çatlak yüze sormaya çalış: zihnin ters dönerse kabus seni yorar, ama doğru dönersen kulenin sırrını öğrenirsin.", s24, [
            ("Rüya seni geri atıyor; uyandığında alnında soğuk ter, kollarında morluklar var.", {"health": -10, "hunger": -5, "thirst": -5}, ["ruya_kabusu"]),
            ("Rüyaya girmek mümkün olmuyor; yarım uykuyla geceyi geçiriyorsun.", {"health": 3}, []),
            ("Çatlak yüz kulenin kapısını gösteriyor: yaşlı demir bir halka, üzerinde otuz altı çentik.", {"health": 8}, ["kule_kapisi_ruyasi"]),
            ("Çatlak yüz adını söylüyor ama duyulmuyor. Yalnızca bir anahtar parlıyor.", {"health": 10}, ["kule_anahtari_ruyasi"]),
            ("Çatlak yüz sana gülümsüyor: 'Zarı kulenin tepesine götürme. Orada seni bekleyenler yok, bekleyen ben varım.' Uyandığında kaderin yenilenmiş gibi.", {"health": 15, "fate_tokens": 1}, ["ruya_ipucu_kule"]),
        ], tag="lore"),
    ]))

# ---------------------------------------------------------------- S24
scenes.append(scene(
    s24, "Sisli Bataklık Yolu", "sisli_bataklik_siniri", "rahibe_sevra", "amb_batak_sis",
    [
        N("Şafak, Kül Ovası'nın sınırında yalnızca kirli bir aydınlık. Kervan yolu bataklığın sisinde yutulurcasına inceliyor; iki yanında dev, çürümüş sazlar ve siyah su birikintileri var. Havada nem, çürük ve bir de uzak bir çan sesi."),
        V("Rahibe Sevra", "Sevra eliyle bir noktayı gösteriyor: sisin içinde zor seçilen eğri bir siluet, bir kule. 'Burası artık yolun sonu, yolcu. Ben geri dönüyorum. Kefenin öbür ucunda sana ihtiyacımız var, ama orada olmayacağım.'"),
        N("Sana kemik tespih parçasını bırakıp sırtını dönüyor. Gidişi bir hayal gibi: sis onu yutuyor, ayak sesleri bir anda kesiliyor."),
    ],
    [
        R("c24_patikayi_sec", "Bataklığın güvenli patikasını bul: yanlış basarsan çamur seni yutar, ama doğru yolu bulursan kule eteğinde bir ödül bekliyor olabilir.", s25, [
            ("Ayağın çürük bir köke takılıyor; çamur dizine kadar yutuyor. Zorlukla çıkıyorsun ama suyun kokusu seni hasta ediyor.", {"health": -12, "thirst": -5}, []),
            ("Patikayı kaybediyorsun; uzun bir dolambaçtan sonra yeniden buluyorsun.", {"hunger": -5, "thirst": -5}, []),
            ("Sazların arasında eski bir tahta yol buluyorsun; temkinle yürüyorsun.", {"health": 2}, []),
            ("Taş işaretlerle belirlenmiş eski kervan patikası seni sağ salim götürüyor; yol kenarında temiz bir pınar buluyorsun.", {"thirst": 25}, ["batak_pinari_bulundu"]),
            ("Sisin içinde mavi bir fener ışığı beliriyor: birisi patikayı işaretlemiş. Işığı izliyorsun; kulenin eteğinde taş bir nişte fener sahibinin bıraktığı bir kese, bir tulum su ve kuru et duruyor.", {"hunger": 15, "thirst": 20, "health": 5, "gold": 12}, ["mavi_fener_izlendi"]),
        ], tag="survival"),
        C("c24_yoldan_gitme", "Kervan yolunda sabırla, yavaş ve güvenli yürü (zaman alır).", s25,
          stats={"hunger": -3, "thirst": -3}, flags=["yavas_yuruyus"]),
    ]))

# ---------------------------------------------------------------- S25
scenes.append(scene(
    s25, "Terk Edilmiş Gözcü Kulesi", "terk_edilmis_gozcu_kulesi", None, "amb_kule_ruzgar",
    [
        N("Kule, bataklığın kıyısında çürümüş bir diş gibi çıkıyor. Taşları yosunla kaplı; tepesindeki gözlem odasında sönük bir ışık yanıp sönüyor: mavi değil, gri."),
        N("Kapı aralık. İçeride dönen bir merdiven yukarı kıvrılıyor ve duvarlar boyunca, tebeşirle değil kemik tozuyla kazınmış adlar sıralanmış. Otuz beşe kadar sayıyorsun. Otuz altıncı satır boş. Ama kazınan çizgilerin tozu hâlâ sıcak."),
        N("Cebindeki zar kendiliğinden titriyor; yere düşüyor ve zemin taşında kendiliğinden yuvarlanıyor. Durduğunda üstte çatlak yüz sana bakıyor. Tepeden, merdivenin sonundan, bir fısıltı iniyor:"),
        V("Fısıltı", "Otuz altıncı Yolcu. Geldin... ama geç kaldın. Taş, aşağıda seni beklemiyor. Yukarıda... ben bekliyorum."),
        N("Aynı anda, merdivenin tepesindeki gri ışık söner. Karanlıkta ayak sesleri duyuluyor: yavaş, ağır, tanıdık. Sanki senin kendi adımların."),
    ],
    [
        R("c25_merdiveni_tirman", "Merdiveni tırman ve fısıltının sahibine ulaş: çürük basamaklar seni düşürebilir, ama tepede cevaplar seni bekliyor.", NEXT_CHAPTER_SCENE, [
            ("Merdivenin basamağı çöküyor; düşüşte kolun kırılıyor. Fısıltı kahkahaya dönüyor: 'Henüz değil.' Yukarıda biri kapıyı kapatıyor.", {"health": -20}, ["kule_dusmesi", "cliff_fisilti_kahkaha"]),
            ("Merdivenin ortasında çatlak yüzlü bir taş parçası buluyorsun; ama yukarı çıkamıyorsun: tepe kapısı mühürlü.", {}, ["kule_muhurlu"]),
            ("Tepeye ulaşıyorsun: odada hiç kimse yok, yalnızca bir masa ve üzerinde kendi yazınla yazılmış bir günlük. Son sayfa yarın tarihli.", {}, ["kule_gunlugu_bulundu"]),
            ("Odanın ortasında bir kız kardeş yüzünü andıran taş bir maske asılı. Zar ısınıyor; maske sana bir isim fısıldıyor. Gün, o isimle bitiyor.", {"fate_tokens": 1}, ["kule_maskesi_bulundu"]),
            ("Tepede, sisin içinde, çatlak yüzlü bir kadının silueti belirir. Zar parlak bir ışıkla yanar; kadın sana elini uzatır: 'Günaydın, kardeşim.' Sonra ışık söner ve karanlık, yarın başlıyor.", {"fate_tokens": 1, "health": 10}, ["otuz_altinci_yolcu_goruldu", "kule_maskesi_bulundu"]),
        ], tag="trap"),
        C("c25_seslen", "Aşağıdan seslen: 'Kimsin? Ne istiyorsun?'", NEXT_CHAPTER_SCENE, flags=["kuleye_seslenildi"]),
        C("c25_zari_al_geri_cekil", "Zarı yerden al ve kuleden geri çekil; sabaha kadar dışarıda kal.", NEXT_CHAPTER_SCENE,
          stats={"health": -5}, flags=["kuleden_geri_cekildi"]),
    ]))

chapter = {
    "day": 1,
    "day_title": "Uyanış ve Kül Köyü",
    "entry_scene_id": "d1_s01_kan_ter_uyanis",
    "scenes": scenes,
}

# Eski içerikle aynı başlık korunur (kayıt/arayüz uyumu).
old_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "data", "day1.json")
if os.path.exists(old_path):
    try:
        chapter["day_title"] = json.load(open(old_path, encoding="utf-8"))["day_title"]
    except (KeyError, ValueError):
        pass

chapter = apply_branching(chapter)  # gerçek dallanma + NPC sohbetleri
chapter = migrate(chapter)
chapter = apply_responses(chapter, 1)  # soru/konuşma seçeneklerine karakter cevapları  # RPG çekirdeği (zaten etiketli/eşyalı düğümler değişmez)
with open(old_path, "w", encoding="utf-8") as f:
    json.dump(chapter, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"day1.json yazıldı: {len(scenes)} sahne")
