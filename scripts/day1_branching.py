#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1. Gün: gerçek dallanma (hibrit: sahne atlama + özel paralel sahneler) ve zengin NPC sohbetleri.

`gen_day1.py` bölümü kurduktan sonra, `migrate()` öncesinde `apply_branching(chapter)` çağrılır.

Dallar
  * S09 → arka patika  : `d1_s10b_arka_patika` (değirmen pususu atlanır) ya da Oss'un uyarısıyla pusuya TUZAK kurulur.
  * S16 → hızlı geçiş  : köprüyü hızla geçen, Kül Ovası'nı (S17) atlayıp doğrudan S18'e varır (güvenli ama ganimetsiz);
                         köprünün altını / nehri inceleyen S17'ye girer.
  * S24 → iki rota     : `d1_s24a_gizli_patika` ve `d1_s24b_kervan_yolu`; ikisi de S25'e bağlanır.
Sohbetler: Tilda, Borga, Hald, Oss, Varn (S12–S15), Sevra (S20–S22) için `stay_in_scene` seçenekleri.
"""

BANDS = ["1-6", "7-15", "16-25", "26-33", "34-36"]
N_ = None


def N(text):
    return {"speaker": None, "text": text}


def V(who, text):
    return {"speaker": who, "text": text}


def lines(*items):
    return [{"speaker": sp, "text": tx} for sp, tx in items]


def choice(cid, text, nxt, stats=None, flags=None, req=None, resp=None, stay=False, grant=None):
    c = {
        "id": cid, "text": text, "requires_dice": False, "dice_outcomes": None,
        "stat_changes": {k: v for k, v in (stats or {}).items() if v},
        "next_scene_id": nxt, "required_flags": req or [], "required_gold": 0, "set_flags": flags or [],
    }
    if grant:
        c["grant_items"] = grant
    if resp:
        c["response_dialogue"] = lines(*resp)
    if stay:
        c["stay_in_scene"] = True
    return c


def dice(cid, text, nxt, tag, outs, req=None):
    assert len(outs) == 5, cid
    d = {}
    for band, o in zip(BANDS, outs):
        node = {"outcome_text": o[0], "stat_changes": {k: v for k, v in o[1].items() if v},
                "next_scene_id": nxt, "set_flags": o[2]}
        if len(o) > 3 and o[3]:
            node["grant_items"] = o[3]
        d[band] = node
    return {
        "id": cid, "text": text, "requires_dice": True, "dice_tag": tag, "dice_outcomes": d,
        "stat_changes": {}, "next_scene_id": None, "required_flags": req or [], "required_gold": 0, "set_flags": [],
    }


def new_scene(sid, title, bg, dialogue, choices, day=1, audio=None):
    return {
        "id": sid, "day": day, "title": title, "background_id": bg, "character_id": None,
        "audio_id": audio, "is_ending": False, "ending_type": None, "skip_scene_drain": False,
        "dialogue": dialogue, "choices": choices,
    }


S09 = "d1_s09_mezar_arabasi"
S10 = "d1_s10_terk_degirmen"
S10B = "d1_s10b_arka_patika"
S11 = "d1_s11_sis_yolu_kuyrugu"
S16 = "d1_s16_kopru_gecisi"
S17 = "d1_s17_kul_ovasi"
S18 = "d1_s18_kervan_enkazi"
S24 = "d1_s24_sisli_bataklik_yolu"
S24A = "d1_s24a_gizli_patika"
S24B = "d1_s24b_kervan_yolu"
S25 = "d1_s25_terk_edilmis_gozcu_kulesi"

# ---------------------------------------------------------------- NPC SOHBETLERİ (stay_in_scene)
# sahne kısa anahtarı -> [(id, metin, [(konuşan, satır), ...], bayraklar)]
CHAT = {
    "s03": [
        ("c3_tilda_anne", "Tilda'ya annesinin ne zamandır hasta olduğunu sor.", [
            ("Tilda", "Dokuz gün. Ateşi sabah düşüyor, akşam çıkıyor. Hald'ın otları bitti; doktor yok, doktor olacak kimse de yok."),
            ("Tilda", "Annem eskiden bu kuyunun suyunu içmezdi. 'Ölülerin sesi var,' derdi. Şimdi başka su da yok."),
            (N_, "Kız eteğinin ucunu büküp bırakıyor; çocukluk, bir yerde gözlerinden önce ellerini terk etmiş."),
        ], []),
        ("c3_tilda_kuyu", "Kuyunun neden tehlikeli olduğunu sor.", [
            ("Tilda", "Gece kuyudan ses gelir. Bir kadın, adımı çağırır gibi. Büyükler 'su yankılanıyor' der. Ama yankı kimseyi çağırmaz, değil mi?"),
            ("Tilda", "Sabahları su yine de tatlı. Ölüler bile bir şey bırakıyor, derdi annem."),
        ], []),
        ("c3_tilda_sis", "Sis, haçlar ve köydeki sessizlik hakkında ne bildiğini sor.", [
            ("Tilda", "Tebeşir haçları Kaptan'ın adamları çizdi. İçeridekileri çıkarırsan sen de işaretlenirsin. Ben gece dolaşırım; sis beni görmüyor."),
            ("Tilda", "Sisten önce herkes birbirinin adını bilirdi. Şimdi kapıdan 'kimsin' diye sormaya bile korkuyorlar. Bir tek Borga, ocağı sönmediği için konuşuyor."),
        ], []),
    ],
    "s05": [
        ("c5_borga_han", "Borga'ya hanın adının hikâyesini sor.", [
            ("Borga", "Saban demiri babamındı. Yangında tek o kaldı: tarla, ocak, babam gitti. Demiri kapıya astım ki gelen herkes yanmanın ne olduğunu hatırlasın."),
            ("Borga", "Adı ben koymadım, köy koydu. Köy her şeye ad koyar; kimseye cevap vermez."),
        ], []),
        ("c5_borga_yolcular", "Masalardaki yolcuların kim olduğunu sor.", [
            ("Borga", "Karakoldan geri çevrilenler. Damgası olmayan, parası yetmeyen, yüzü yanlış bulunan. Kimi gerçekten hasta, kimi yalnızca bekliyor."),
            ("Borga", "Şu köşedeki yaşlı üç haftadır aynı çorbayı ısıtıp içmiyor. Bazen insan yemek için değil, sıcak bir masa için öder."),
        ], []),
    ],
    "s06": [
        ("c6_borga_ruya", "Rüyayı görenler hakkında daha fazlasını sor.", [
            ("Borga", "Değirmenci kadının oğlu biri; gece 'taş küre' der, sabah elleri kül tutar. Bir başkası var, adını vermeyeyim."),
            ("Borga", "Hepsinin söylediği tek şey aynı: 'otuz altı.' Çocuk saymayı hep şaşırıyor, ama otuz altı hiç şaşmıyor."),
        ], []),
        ("c6_borga_varn", "Kaptan Varn'ın nasıl biri olduğunu sor.", [
            ("Borga", "Varn kötü adam değil; kuralı seven adam. İkisi arasındaki fark, kıtlıkta bir ekmek kadar ince."),
            ("Borga", "Karısı geçen kış sıtmadan öldü. Kapıyı kapamasının nedeni bu mu, bilmem. Ama kapı kapandığından beri o hiç uyumadı."),
        ], []),
        ("c6_borga_zar_sor", "Kuşağına bakışını fark ettiğini söyleyip ne bildiğini sor.", [
            ("Borga", "Bildiğim bir şey yok. Bildiğini sanan çok."),
            ("Borga", "Bir gece biri kapımdan girdi; aynı kuşağı, aynı sıcaklığı taşıyordu. Sabah gitti. Adı yoktu, ben de sormadım."),
            (N_, "Borga bardağı silmeye devam ediyor; ama bez, tek kelime etmeden aynı yeri iki kez geçiyor."),
        ], []),
    ],
    "s07": [
        ("c7_hald_ruya", "Hald'a rüyalar hakkında sor.", [
            ("Hald", "Rüya, taşın konuşma biçimi. Kimi ona kulak verir, kimi kulağını ateşte yakar."),
            ("Hald", "Dokuz kişi aynı yere bakıyor. Sen ise oraya bakmıyorsun evlat; sen oradan bakıyorsun."),
            (N_, "İhtiyar parmağını havada bir daire gibi gezdirip sessizce bırakıyor."),
        ], []),
        ("c7_hald_goz", "Hald'ın gözlerini ve nasıl 'gördüğünü' sor.", [
            ("Hald", "Gözlerimi sisten yirmi yıl önce kaybettim. Karşılığında bir şey aldım: sesleri, sıcaklığı, ağırlığı."),
            ("Hald", "Senin zarın ağır, evlat. İki kişi taşıyor onu: biri sen, biri senden önce. İkincisinin adı yok."),
        ], []),
        ("c7_hald_kefe", "Hald'a Kefe Rahibeleri'ni bilip bilmediğini sor.", [
            ("Hald", "Kefe... Yürüyen rahibeler; tespihleriyle, sayılarıyla. Biri yakında yolunun üstüne çıkar, bir ateşin başında. Güven, ama sayısını da say."),
            ("Hald", "Sözleri şudur: 'Bir kefe boşsa diğeri de boştur.' Ben henüz anlamadım. Anlayan genelde ölür."),
        ], []),
    ],
    "s09": [
        ("c9_oss_sustu", "Oss'a köyde neden kimsenin onunla konuşmadığını sor.", [
            ("Oss", "Çünkü gömdüklerimi benden önce sevmişlerdi. Ölüyü getiren ona dokunmak istemez; ama gömeni görmek de istemez."),
            ("Oss", "Alışılır. Toprak konuşmaz; ben de konuşmayı unuttum."),
        ], []),
        ("c9_oss_say", "Kaç kişi gömdüğünü sor.", [
            ("Oss", "Üç haftada yüz on iki. Tabut bitti; kefen yok, bez parçası var. Dün bir çocuğu iki ceketle gömdüm, soğumasın diye."),
            (N_, "Oss kürek sapını sıkıyor; eli bir an titriyor, sonra geçiyor."),
        ], []),
        ("c9_oss_degirmen", "Yolun ilerisindeki değirmeni sor.", [
            ("Oss", "Değirmen eskiden babamındı. Üç gündür içinde biri var: karakoldan kaçan bir asker, gözü dönmüş. Bana değil, yola bakıyor."),
            ("Oss", "Pusuya karşı kendi pusunu kur: kapıyı tersten ört, ipi ilk basamağa bağla. Ölüler bile hesap öğretir."),
            (N_, "Oss sözün bittiğini kürekle belli ediyor."),
        ], ["degirmen_uyarisi_alindi"]),
    ],
    "s12": [
        ("c12_varn_neden", "Varn'a Garrik'i neden veba taşıyıcısı saydığını sor.", [
            ("Kaptan Varn", "Ateşi var, kıpkırmızı. Üç gün önce aynı ateşle biri köprüde düştü; o gün kırk kişiyi yedik. Ben ateşe değil, ateşin getirdiğine bakarım."),
            ("Garrik", "Güneşten! Tarlada, güneşte çalışıyorum!"),
            ("Kaptan Varn", "Herkes tarlada, güneşte, çiftçi. Bu yüzden sayarım."),
        ], []),
        ("c12_garrik_kiz", "Garrik'e kızını sor.", [
            ("Garrik", "Dokuz yaşında. Karşı kıyıda halasında; yolum bir hafta önce kapandı. Ona ekmek götürecektim."),
            ("Garrik", "Anası ben tarlaya çıkarken öldü. Ben giderse bir tek halası kalır; o da kendine zor bakıyor."),
        ], []),
        ("c12_varn_kural", "Varn'a bu kuralı kimin koyduğunu sor.", [
            ("Kaptan Varn", "Hükümdarın mührü. Kâğıtta 'kapıyı kapat' yazıyor; 'kimi' yazmıyor. O kısmı ben dolduruyorum."),
            (N_, "Varn bunu bir itiraf gibi değil, bir hesap gibi söylüyor; ama kürkün altında omzu bir an çöküyor."),
        ], []),
    ],
    "s13": [
        ("c13_varn_cagri", "Varn'a 'çağrılırsın' derken neyi kastettiğini sor.", [
            ("Kaptan Varn", "Karantina damgasını yalnızca iki kişi basar: ben ve Orwen. Orwen bataklığın ötesinde, Karantina Kapısı'nda oturur."),
            ("Kaptan Varn", "Seni oraya ben gönderirsem geçersin. Göndermezsem Orwen yüzünü bile görmez."),
        ], []),
        ("c13_nobetci_sor", "Gölgeden bakan nöbetçiye ne gördüğünü fısıltıyla sor.", [
            ("Nöbetçi", "Sizden önce de zar taşıyan biri geçti. Aynı yürüyüş, aynı bakış. Ama o 'Ben dönmeyeceğim' demişti."),
            (N_, "Kaptan döndüğünde nöbetçi tek kelime daha etmiyor; bakışı yeniden sise yapışıyor."),
        ], []),
    ],
    "s14": [
        ("c14_varn_damga", "Varn'a damganın nasıl basıldığını sor.", [
            ("Kaptan Varn", "Demiri ocakta kızartırım; avuç içine bir kez, kısa. Yanık izi kalır ama yara değil: kapı sana 'karantinadan geçti' der."),
            ("Kaptan Varn", "Acısı bedelsiz. Asıl bedel, izin seni her yerde tanıtması."),
        ], []),
        ("c14_varn_ruya", "Varn'a o rüyayı kendisinin de görüp görmediğini sor.", [
            (N_, "Varn uzun süre konuşmuyor; demirin kızıllığı gözlerinde kıpırdıyor."),
            ("Kaptan Varn", "Görüyorum. Kimseye söylemem; rüyası olan adamı kapı tutamaz. Soru sormayı bırak, yolcu."),
        ], []),
        ("c14_varn_ova", "Varn'a köprünün ötesinde seni ne beklediğini sor.", [
            ("Kaptan Varn", "Kül Ovası. Üç gün yürüyüş: bir kervan yolu, bir de patika. Yolda sahipsiz arabalar var. Geceyi ovada geçirirsen ateşi büyük yakma."),
            ("Kaptan Varn", "Ateşi görenler iyi niyetli olmayabilir. Ya da fazla iyi niyetli: onlar daha tehlikelidir."),
        ], []),
    ],
    "s15_varn_minnet": [
        ("c15a_garrik_kizi", "Garrik'e kızına ne söyleyeceğini sor.", [
            ("Garrik", "Babanın bir yabancıya borcu var, diyeceğim. Ödeyemezsem sen öde."),
            ("Garrik", "Güler mi bilmem. Küçük ama ciddi bir kız; hesap tutar."),
        ], []),
        ("c15a_varn_son", "Varn'a bu kez neden fikrini değiştirdiğini sor.", [
            ("Kaptan Varn", "Değiştirmedim. Zarın sesini duydum; kural bile bazen susuyor."),
            ("Kaptan Varn", "Ama bu cümleyi bir daha kurmam."),
        ], []),
    ],
    "s15_varn_soguk": [
        ("c15b_nobetci_fisilti", "Nöbetçiye Garrik'ten geriye bir şey kalıp kalmadığını fısıltıyla sor.", [
            ("Nöbetçi", "Şapkası. Nehrin kıyısında buldum. Kızına götüreceğim; kaptana söyleme."),
            (N_, "Nöbetçi şapkayı kaftanının altına sokuyor; elleri, bir hırsız gibi, ama aslında bir suçlu gibi titriyor."),
        ], []),
        ("c15b_varn_kural", "Varn'a 'kural yaptı' cümlesi üzerine ne düşündüğünü sor.", [
            ("Kaptan Varn", "Düşünmüyorum. Düşünürsem kapıyı açarım; kapıyı açarsam köy bir gecede boşalır."),
            ("Kaptan Varn", "Boşalan köy, daha çok tabut demek."),
        ], []),
    ],
    "s15_varn_yarim": [
        ("c15c_varn_yarim", "Varn'a 'yarım karar' derken neyi kastettiğini sor.", [
            ("Kaptan Varn", "Ne ölen, ne yaşayan. Sakat kalan, geri dönemeyen ama kapıdan da geçemeyen. Köy bunlara ad koymadı."),
            ("Kaptan Varn", "Ben koydum: yarım."),
        ], []),
        ("c15c_asci", "Aşçıya çorbanın içinde ne olduğunu sor.", [
            ("Aşçı", "Arpa, kuru et, bir tutam kekik. Kekik hasta içindir; sen sağlamsın ama yine de iç."),
            (N_, "Aşçı tası uzatırken parmakları titriyor; başka bir hastanın çorbasından ayırdığı belli."),
        ], []),
    ],
    "s20": [
        ("c20_sevra_ates", "Sevra'ya bu ıssız ovada tek başına ne yaptığını sor.", [
            ("Rahibe Sevra", "Sayıyorum. Bu hafta ovadan dört kişi geçti; yalnızca sen ateşe geldin. Gerisi beni görünce yolunu değiştirdi."),
            ("Rahibe Sevra", "Korkmak akıllıca. Ama korkaklar da ateş ister."),
        ], []),
        ("c20_sevra_tespih", "Elindeki kemik tespihin ne olduğunu sor.", [
            ("Rahibe Sevra", "Her parça bir yolcu. Hepsi geçti, kimi dönmedi. Ben onları ezbere bilirim; sayılmak, unutulmaktan iyidir."),
            ("Rahibe Sevra", "Sen de bir gün bu tespihe girersin. Henüz değil."),
        ], []),
    ],
    "s21": [
        ("c21_sevra_kefe", "Kefe Rahibeleri'nin kim olduğunu sor.", [
            ("Rahibe Sevra", "Dengeyi tutanlar. Kimse tutmak istemez; biz tutarız, çünkü başkası tutmuyor. Taşın kırık yüzünü sayanlar."),
            ("Rahibe Sevra", "Eskiden yüzdük. Şimdi iki. Biri benim."),
        ], []),
        ("c21_sevra_kardes", "Bu sabah ölen diğer rahibeyi sor.", [
            ("Rahibe Sevra", "Kız kardeşim. Beni bu ateşin başında bıraktı: 'Ben otuz altıncıyı bulacağım,' dedi. Sabah haberi geldi; sis onu aldı."),
            ("Rahibe Sevra", "Haberi bir kuş getirmedi. Tespihimin bir parçası kendiliğinden çatladı."),
        ], []),
        ("c21_sevra_hancer", "Hançeri neden hâlâ yarı çekili tuttuğunu sor.", [
            ("Rahibe Sevra", "Ateşe gelenlerin hepsi dost değil. Bazısı kuşağındaki sıcaklığı ister. Kimin ne için geldiğini bilmeden kılıfı kapatmam."),
            ("Rahibe Sevra", "Sen beni onu kullanmak zorunda bırakmadın. Bu bir artı."),
        ], []),
    ],
    "s22": [
        ("c22_sevra_neden", "Taşın neden seni değil de otuz altıncıyı çağırdığını sor.", [
            ("Rahibe Sevra", "Beni çağırsa kefeyi tutabilir miydim? Hayır. Ben sayarım, tutmam. Tutmak, ağırlığı bedenle taşımaktır."),
            ("Rahibe Sevra", "Sen zaten taşıyorsun; farkında bile değilsin."),
        ], []),
        ("c22_sevra_yol", "Bataklığa nasıl gidileceğini sor.", [
            ("Rahibe Sevra", "Şafakta, ovanın bittiği yerde iki yol göreceksin: biri patika, biri kervan yolu. Patika kısa, çamurlu, ucu tuzlu; kervan yolu uzun ama toprak."),
            ("Rahibe Sevra", "Hangisini seçersen seç, akşama kule seni bekler."),
        ], []),
    ],
}


def _main_next(scene):
    for c in scene["choices"]:
        if not c["requires_dice"] and not c.get("stay_in_scene"):
            return c["next_scene_id"]
    for c in scene["choices"]:
        if c["requires_dice"]:
            return next(iter(c["dice_outcomes"].values()))["next_scene_id"]
    raise ValueError(scene["id"])


def _find(scene, cid):
    for c in scene["choices"]:
        if c["id"] == cid:
            return c
    raise KeyError(f'{scene["id"]}/{cid}')


def apply_branching(chapter):
    scenes = chapter["scenes"]
    by = {s["id"]: s for s in scenes}

    # ---------------------------------------------------------- S09 → S10 / S10b
    s09 = by[S09]
    gec = _find(s09, "c9_gec_git")
    gec["text"] = ("Adaklara ve Oss'a bakmadan mezarlığın arka duvarını dolan: eski gömü çukurlarının arasından "
                   "kimsenin kullanmadığı bir patika sazlara dalıyor.")
    gec["next_scene_id"] = S10B
    gec["set_flags"] = ["arka_patika_kullanildi"]
    gec["response_dialogue"] = lines(
        ("Oss", "Patika mı? Gençken ben de kullanırdım; mezar taşıyanların yolu. Değirmeni atlar. Pusuyu da."),
        (N_, "Oss başını bile kaldırmıyor, ama küreğiyle duvarın dibindeki yarığı gösteriyor. Sazlar, arkandan kapanıyor."),
    )

    # S10: Oss'un uyarısıyla pusuya tuzak kur
    s10 = by[S10]
    tuzak = dice(
        "c10_tuzak_kur",
        "Oss'un uyarısını hatırla ve pusuyu tersine çevir: kapıyı tersten ört, ipi ilk basamağa bağla. İp tutarsa "
        "dezertör kendi pususuna düşer; tutmazsa seni ilk o fark eder.",
        S11, "trap",
        [
            ("İp bir basamakta gıcırdıyor; dezertör sesi duyup önce davranıyor ve omzunu kıran bir tekmeyle seni duvara yapıştırıyor. Kendi tuzağına kendin takılıyorsun.",
             {"health": -12}, []),
            ("Tuzak kuruluyor ama dezertör kapıdan değil, pencereden kaçıyor. Geride soğumuş bir ateş yeri ve yarım bir korku kalıyor; eli boş çıkıyorsun.",
             {}, []),
            ("İp dezertörün bileğini yakalıyor; bağırmaya fırsat bulamadan yere düşüyor. Cebinde kalan on iki altını bırakıp yalvarıyor, sen de yürüyorsun.",
             {"gold": 12}, ["degirmen_haydudu_yenildi"]),
            ("Tuzak kusursuz işliyor: dezertör kendi kılıcının üstüne yığılıyor. Kuşağındaki su matarasını ve on sekiz altını alıyorsun; adam kovulmayı bile bir lütuf sayıyor.",
             {"gold": 18}, ["degirmen_haydudu_yenildi"], ["su_matarasi"]),
            ("Dezertör tuzağı fark etmeden merdivenden yuvarlanıyor. Üst kattaki gizli bir küpte kuru et ve yirmi beş altın saklıymış; Oss'un öğüdü seni bir adım öne geçirdi.",
             {"gold": 25}, ["degirmen_haydudu_yenildi"], ["kurutulmus_et"]),
        ],
        req=["degirmen_uyarisi_alindi"],
    )
    s10["choices"].insert(0, tuzak)

    # S10b: yeni paralel sahne
    scenes.insert(scenes.index(s10) + 1, new_scene(
        S10B, "Arka Patika", "sis_yolu",
        [
            N("Mezarlığın en uzak köşesinde, çürümüş bir adak direğinin ardında yalnızca ölülerin ve sıçanların bildiği bir patika "
              "sazlara dalıyor. Ayak izi yok; ama taşlar, defalarca basılmış gibi cilalı."),
            N("Değirmenin çarkı buradan görünüyor: uzakta, çatısız bir iskelet. Rüzgâr yön değiştirdiğinde oradan tahtaların gıcırtısı "
              "geliyor; sen ise bambaşka bir sessizliğin içinden yürüyorsun."),
            N("Cebindeki zar bu kez ısınmıyor. Sanki seni pusuya düşürmemeyi seçtiğin için biraz utanıyor, biraz da rahatlıyor. "
              "Patikanın ortasında çökmüş bir gömü çukuru var; kenarında kemikten bir çıngırak sallanıyor."),
        ],
        [
            choice("c10b_izleri_incele", "Patikadaki çizme izlerini ve adak çıngırağını incele.", S11, stay=True, resp=[
                (N_, "İzler değirmene doğru gidiyor: üç gün önceki, ağır çizmelerin izi. Geri dönen iz yok."),
                (N_, "Çıngırağın ipinde kurumuş bir kan lekesi var. Bu patikanın bilinmediğini düşünüyorsun; kimsenin sağ gelmediğini değil."),
            ]),
            dice("c10b_cukuru_yokla",
                 "Patikanın ortasındaki çökmüş gömü çukurunu yokla: kenar çökebilir ve seni ölülerin arasına gömebilir, "
                 "ama mezarcıların unuttuğu bir şey olabilir.",
                 S11, "survival",
                 [
                     ("Çukurun kenarı yosunlu toprak gibi çöküyor; ölülerin arasında dirseklerini parçalayarak doğruluyorsun.", {"health": -10}, []),
                     ("Çamurlu bir çukur ve birkaç çürük kemikten başka bir şey yok.", {}, []),
                     ("Eski bir gömü hediyesi: kararmış bir yüzük. Köyde bozdurulur.", {"gold": 8}, []),
                     ("Çukurun dibinde mezarcıların unuttuğu bir çıkın: on beş altın ve bez sarılı bir merhem.", {"gold": 15}, [], ["sifa_merhemi"]),
                     ("Çürümüş bir tabutun yanında zengin bir gömü: yirmi beş altın ve ağzı mühürlü bir su tulumu.", {"gold": 25}, [], ["su_matarasi"]),
                 ]),
            choice("c10b_devam", "Patikanın sonundaki sisli kavşağa yürü; Sis Yolu'nun kuyruğuna çık.", S11),
        ],
    ))

    # ---------------------------------------------------------- S16 → S17 / S18
    s16 = by[S16]
    hizli = _find(s16, "c16_hemen_gec")
    hizli["text"] = ("Duraksamadan köprüyü hızla geç; kemerlerin altına, nehre ve ovanın girişine bakma. Güvenli ve hızlı, "
                     "ama yolda hiçbir şey bulmazsın.")
    hizli["next_scene_id"] = S18
    hizli["set_flags"] = ["kopru_hizli_gecildi"]
    hizli["response_dialogue"] = lines(
        (N_, "Ayakların taşı saymıyor; yalnızca ileri gidiyor. Sarnıç, kemer, nehir: hepsi sağından solundan akıp geçiyor."),
        (N_, "Karşı kıyıda Kül Ovası seni bekliyor ama sen ona uğramıyorsun; ova, yalnızca bir gri şerit olarak ayağının altından kayıp gidiyor."),
        (N_, "Öğleye doğru yolun bir kıvrımında devrilmiş arabalar beliriyor. Hiçbir şeyi atlamadın; yalnızca bir şeyi görmedin."),
    )
    alti = dice(
        "c16_alti_incele",
        "Köprünün kemerlerinin altına inip sütun diplerini yokla: kaygan taş seni nehre düşürebilir, ama nehrin "
        "sakladığı bir şey bulabilirsin.",
        S17, "survival",
        [
            ("Taş kaygan; ayağın kayıp buz gibi nehre düşüyorsun. Ciğerlerin sıkışıyor, kıyıya zor tırmanıyorsun.", {"health": -14}, []),
            ("Sütun diplerinde yosundan başka bir şey yok; eli boş yukarı çıkıyorsun.", {}, []),
            ("Kemerin altındaki kovukta paslı bir anahtar halkası ve birkaç bakır buluyorsun.", {"gold": 8}, ["kopru_alti_incelendi"]),
            ("Nehrin sakladığı bir çıkın: on beş altın ve kuru et.", {"gold": 15}, ["kopru_alti_incelendi"], ["kurutulmus_et"]),
            ("Köprü yapıcılarının sakladığı bir sandık: yirmi beş altın ve gümüş bir tılsım.", {"gold": 25}, ["kopru_alti_incelendi"], ["gumus_tilsim"]),
        ],
    )
    s16["choices"].insert(1, alti)

    # ---------------------------------------------------------- S24 → S24a / S24b
    s24 = by[S24]
    pat = _find(s24, "c24_patikayi_sec")
    for o in pat["dice_outcomes"].values():
        o["next_scene_id"] = S24A
    _find(s24, "c24_yoldan_gitme")["next_scene_id"] = S24B
    idx = scenes.index(s24) + 1
    scenes.insert(idx, new_scene(
        S24A, "Gizli Patika", "sisli_bataklik_siniri",
        [
            N("Patika, sazlıkların altında yalnızca ayak basanın görebildiği bir şerit gibi uzanıyor. Taşlar yosunlu, tahta kazıklar çürük; "
              "ama yön, sana ait bir hafıza gibi doğru."),
            N("Sis burada daha yoğun, daha sessiz. Kurbağalar susmuş; suyun altından, birinin parmaklarının ahşabı sıyırdığı ince bir ses geliyor."),
            N("Birkaç adım ötede bir kazığa yolcu çantası asılı. Kayışı çürümüş ama düğümü hâlâ taze: biri onu buraya, geri dönmek niyetiyle bağlamış."),
        ],
        [
            choice("c24a_isaret_oku", "Kazığın dibine kazınmış işareti oku.", S25, stay=True, resp=[
                (N_, "Kemikle çizilmiş küçük bir terazi ve altında yedi çentik: bir Kefe işareti. 'Buradan geçen dengeyi bırakmaz.'"),
                (N_, "Çentikler, bu patikadan geçenlerin gün sayısı gibi duruyor. Yedincisi hâlâ taze."),
            ]),
            dice("c24a_canta_yokla",
                 "Kazığa asılı yolcu çantasını yokla: kayış koparken içindeki tuzak seni yaralayabilir, ama yolcunun sakladıkları senin olur.",
                 S25, "trap",
                 [
                     ("Kayış koparken tuzak bir çark gibi ateşleniyor; avucunu yaralıyorsun.", {"health": -10}, []),
                     ("Çanta çürümüş; içinde yalnızca çamur ve kemik var.", {}, []),
                     ("Çantanın dibinde birkaç bakır ve bir çakı: on altın.", {"gold": 10}, []),
                     ("Çantada kuru et ve yolcunun son harçlığı: on beş altın.", {"gold": 15}, [], ["kurutulmus_et"]),
                     ("Çantada bir kese altın (yirmi beş) ve bir şifa merhemi; yolcu ölmeden önce buraya dönmeyi çok istemiş.", {"gold": 25}, [], ["sifa_merhemi"]),
                 ]),
            choice("c24a_devam", "Patikanın sonunda beliren kuleye doğru yürü.", S25, flags=["gizli_patikadan_gecildi"]),
        ],
    ))
    scenes.insert(idx + 1, new_scene(
        S24B, "Kervan Yolu", "kul_ovasi",
        [
            N("Kervan yolu, bataklığın kenarında düzgün ve kasvetli bir bant gibi uzanıyor. Tekerlek izleri yıllardır kurumuş; ama bu sabah "
              "birinin ayak izleri üstlerine yazılmış."),
            N("Yavaş yürüyorsun. Yavaşlık, güvenlik karşılığı ödenen bir bedel gibi: her adımda su tulumu biraz daha hafifliyor, ama toprak sağlam."),
            N("Yolun kıyısında soğumuş bir kamp yeri, devrik bir çömlek ve bir mil taşı var. Taşın üzerinde yağmurla aşınmış oyuk işaretler duruyor."),
        ],
        [
            choice("c24b_tasi_oku", "Mil taşındaki oyuk işaretleri parmağınla oku.", S25, stay=True, resp=[
                (N_, "Oyuklar 'Gözcü Kulesi: iki bin adım' diyor. Altında, başka bir elden, daha taze kazınmış tek kelime: 'Dönme.'"),
                (N_, "Kulenin adı bile bir uyarı gibi. Taşın tepesinde, kuru bir çiçek: biri buraya bir selam bırakmış."),
            ]),
            dice("c24b_kampi_yokla",
                 "Kervan yolunun kenarındaki soğumuş kamp yerini yokla: kalan erzak bozuk olabilir, ama yolcuların bıraktığı su ve yiyecek işine yarar.",
                 S25, "survival",
                 [
                     ("Bozulmuş et seni hasta ediyor; midende bir yangın.", {"health": -10}, []),
                     ("Kül ve kemik; kimse bir şey bırakmamış.", {}, []),
                     ("Çuval dibinde yarım ekmek ve biraz su.", {"hunger": 12, "thirst": 8}, []),
                     ("Saklanmış bir erzak çuvalı: kurutulmuş et ve dolu bir matara.", {"hunger": 18, "thirst": 15}, [], ["kurutulmus_et"]),
                     ("Yolcuların son bıraktığı: bir tulum su, et ve on iki altın.", {"hunger": 22, "thirst": 20, "gold": 12}, [], ["su_matarasi"]),
                 ]),
            choice("c24b_devam", "Kervan yolunun sonundaki kuleye yürü.", S25, flags=["kervan_yolundan_gidildi"]),
        ],
    ))

    # ---------------------------------------------------------- NPC sohbetleri
    for key, chats in CHAT.items():
        scene = next(s for s in scenes if s["id"][3:6] == key[:3] and (len(key) == 3 or s["id"] == f"d1_{key}"))
        nxt = _main_next(scene)
        added = []
        for cid, text, ls, flags in chats:
            added.append(choice(cid, text, nxt, flags=flags, resp=ls, stay=True))
        scene["choices"][0:0] = added
    return chapter
