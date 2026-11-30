#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2. Gün: gerçek dallanma (sahne atlama + özel paralel sahneler) ve zengin NPC sohbetleri.

`gen_day2.py` bölümü kurduktan sonra, `migrate()` öncesinde `apply_branching(chapter)` çağrılır.

Dallar
  * S06 → S07b  : Yuna'yı tutan (15 altın) ya da zarla anlaşan Pell'in Barikatı'nı (S07) atlar ve
                  `d2_s07b_yuna_kestirmesi` üzerinden S08'e varır. Anlaşamayan/yalnız giden S07'ye düşer.
  * S14 → S14b  : lağım yolu (zar ya da Dorn'un tarifi) Orwen'in tartısını atlatır: `d2_s14b_lagim_gecidi`, `orwen_atlandi`.
  * S21 → S21b  : `c21_kac` ve İlse'nin sırrı pusudan sonraki sahneyi (S22) atlayıp `d2_s21b_arka_kacis` → S23.
  * S25         : her giriş yöntemi net bir `giris_*` bayrağı bırakır (3. Gün için).
Sohbetler: Dorn, Aşçı Kadın, Yuna, Pell, Orwen, İlse, Vesk, Sabe için `stay_in_scene` seçenekleri.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from day1_branching import N_, choice, dice, lines, new_scene, N, V  # noqa: E402,F401

S06 = "d2_s06_rehber_yuna"
S07 = "d2_s07_muhafiz_pell_barikati"
S07B = "d2_s07b_yuna_kestirmesi"
S08 = "d2_s08_curuk_sazlik"
S14 = "d2_s14_karantina_kapisi"
S14B = "d2_s14b_lagim_gecidi"
S15 = "d2_s15_kapi_ardi_avlusu"
S21 = "d2_s21_kul_muridi_pusu"
S21B = "d2_s21b_arka_kacis"
S22 = "d2_s22_pusudan_sonra"
S23 = "d2_s23_kervan_yolu_cikisi"
S25 = "d2_s25_kervan_kavsagi_surlari"

# S25 giriş yöntemi -> bayrak
GIRIS = {
    "c25_figuru_cagir": "giris_figur", "c25_ilani_yirt": "giris_ilan", "c25_zari_goster": "giris_zar",
    "c25_damga": "giris_damga", "c25_sur_nobetcisi": "giris_sur", "c25_sepet": "giris_sepet",
    "c25_ucret": "giris_ucret", "c25_kul_damgasi": "giris_kul_damgasi", "c25_bekle": "giris_bekle",
}

# ---------------------------------------------------------------- NPC SOHBETLERİ
CHAT = {
    "s04": [
        ("c04_dorn_kayik", "Dorn'a kayığın ve bu kanalın hikâyesini sor.", [
            ("Dorn", "Babamdan kalma. Kıç tahtasında üç eski bıçak izi var; üçü de benim bıçağım değil."),
            ("Dorn", "Bu kanal bir zamanlar tuz yoluydu. Kıtlık gelince tuz ekmekten pahalı oldu; ben de tuzdan vazgeçtim."),
        ], []),
        ("c04_dorn_yuk", "Sandıkların içinde ne taşıdığını sor.", [
            ("Dorn", "Kemik tespih, mum, tuz... ve ilaç. Kimse ilaç taşıdığını söylemez; söylerse müşteri artar, ben de ölürüm."),
            ("Dorn", "Karantina yasağı koyduğundan beri ilaç iki kat pahalı. Ben ucuz tutuyorum. Ama bunu bilen olmasın."),
        ], []),
        ("c04_dorn_sis", "Bataklıkta neden hiç sis dinmediğini sor.", [
            ("Dorn", "Aşağıda bir şey ısınıyor, derler. Yirmi yedi köy suyun altında; hepsi aynı yıl battı, hepsinin bir zarı vardı."),
            ("Dorn", "'Zar' dediğimde yüzünü buruşturdun. İyi; ben de buruşturuyorum."),
        ], []),
    ],
    "s05": [
        ("c05_asci_kamp", "Aşçı kadına kampta kimlerin beklediğini sor.", [
            ("Aşçı Kadın", "Karantinaya alınmayı bekleyenler. Üç hafta oldu. Kimi kapıyı görmeden öldü, kimi kapıya varıp geri çevrildi."),
            ("Aşçı Kadın", "Bekleyenlerin yarısı bahane, yarısı hakikat. Hangisinin hangisi olduğunu bataklık söyler; sabaha kadar yaşarsa hakikattir."),
        ], []),
        ("c05_asci_corba", "Kazandaki çorbanın nelerden yapıldığını sor.", [
            ("Aşçı Kadın", "Kazan tek: kimi gün kurbağa, kimi gün tahıl kabuğu. Bugün de bir şeyin kemiği. Sorma, ye."),
            (N_, "Kadın kepçeyi çevirirken yüzünü buharın içine saklıyor; sesinde yorgunluktan öte bir utanç var."),
        ], []),
        ("c05_asci_cocuk", "Kazan başındaki çocuğu sor.", [
            ("Aşçı Kadın", "Annesini üç gün önce bataklığa gömdük. Adını söylemiyor; ona 'Kül' diyoruz."),
            ("Aşçı Kadın", "Başka çocuklar gibi oynamıyor. Kazanın başında oturuyor, ısınıyor. Belki ısınmak da bir dua."),
        ], []),
    ],
    "s06": [
        ("c06_yuna_pell", "Yuna'ya barikattaki Pell'i sor.", [
            ("Yuna", "Pell iyi adamdır. Karısı yirmi gündür evinde, o barikatta. Bir gece sarhoş olmadan söyledi: 'Karım Esra, ona bir mektup bile geçiremiyorum.'"),
            ("Yuna", "Esra'nın adını bir sır olarak değil, bir selam olarak kullanırsan kapı açılır. Ama bunu benden duyduğunu söyleme."),
        ], ["yuna_pell_bilgisi"]),
        ("c06_yuna_koyler", "Suyun altındaki gömülü köyleri sor.", [
            ("Yuna", "Yirmi yedi. Hepsinin çanı hâlâ suyun altında çalar; duyanlar gece uyanmaz. Ben kulağımı pamukla tıkarım."),
            ("Yuna", "Dinlemeyi bırakmadım, yalnızca cevap vermeyi bıraktım. Çanlar bazen bir isim çağırır."),
        ], []),
        ("c06_yuna_yol", "Rehbersiz yürümenin neden ölümcül olduğunu sor.", [
            ("Yuna", "Suyun altı yatak gibi görünür: yumuşak, sıcak. Ayağını koyarsın; yatak seni yutar."),
            ("Yuna", "Kazıkların her üç adımda biri kısadır; kısa olan sağ sazları gösterir. Bunu bilmeyen doğru yolda bile yanlış yürür."),
        ], []),
    ],
    "s07": [
        ("c07_pell_karisi", "Pell'e karısını sor.", [
            ("Pell", "Esra. Yirmi gündür görmedim. Kapıdan bir mektup bile geçiremiyorlar."),
            ("Pell", "Kapıyı kapatan benim; açan da olabilirim. Ama sonra karım ne olur, kimse söylemiyor."),
        ], []),
        ("c07_pell_barikat", "Pell'e barikatta neden iki bin kişinin beklediğini sor.", [
            ("Pell", "Karantina kapısı günde yirmi kişi alıyor. İki bin kişi demek yüz gün; yüz gün de kimsenin ekmeği yok."),
            ("Pell", "Kimi bekler, kimi sazlığa dalar. İkincilerin sayısını tutmuyorum."),
        ], []),
        ("c07_pell_nobetci", "Pell'e nöbetçilerin kim olduğunu sor.", [
            ("Pell", "Üçü de köyümden. Biri sıtmadan oğlunu kaybetti, ötekinin gözleri sisle bozuldu."),
            ("Pell", "Onları buraya mecbur bırakan kural değil; açlık. Kural yalnızca üstünü örtüyor."),
        ], []),
    ],
    "s09": [
        ("c09_dorn_lagim", "Dorn'a Karantina Kapısı'na kestirme bir yol bilip bilmediğini sor.", [
            ("Dorn", "Lağım. Kuyruğun doğusunda taş bir kafes; soldan üçüncü çubuk gevşektir. İçeride Kefe işaretli bir taş var; çevir, kapak açılır."),
            ("Dorn", "Bunu bedava söylemiyorum: ileride bir iyilik isterim."),
        ], ["dorn_lagim_bilgisi"]),
        ("c09_dorn_kanal", "Kanalın neden ölü sular taşıdığını sor.", [
            ("Dorn", "Üstte karantina, altta kanal. Kapıdan atılan ne varsa buraya gelir: giysi, kemik, ölü hayvan. Ben balık tutmayı bıraktım; ağım cenaze çıkarıyor."),
            (N_, "Dorn küreğini suya sokup çıkarıyor; ucunda bir çocuk ayakkabısı sallanıyor. Hiçbir şey demeden onu tekrar suya bırakıyor."),
        ], []),
        ("c09_dorn_yolcu", "Kayıktaki şapkalı yolcunun kim olduğunu sor.", [
            ("Dorn", "Üç gündür bu kayıkta. Konuşmaz, ücretini öder; her gece gözü karşı kıyıdaki kuleye. Bir kere ismini sordum: 'Henüz yok,' dedi."),
            (N_, "Şapkalı yolcu bu sözlere tepki vermiyor; yalnızca elindeki bardağı çeviriyor."),
        ], []),
    ],
    "s14": [
        ("c14_orwen_tarti", "Orwen'e tartının nasıl çalıştığını sor.", [
            ("Orwen", "Bir kefede yolcunun adı, ötekinde yolcunun sözü. Söz ağır gelirse yolcu hafiftir; hafiflerin kapıdan geçmesi yasak."),
            ("Orwen", "Ağırlık yalnızca altın değil: bir yüzük, bir saç tutamı, bir söz."),
        ], []),
        ("c14_orwen_sira", "Orwen'e günde kaç kişi aldığını sor.", [
            ("Orwen", "Yirmi. Yirmi bir olursa bir önceki yirmi geri döner. Bu kapı sayıyı sever."),
            (N_, "Orwen tokmağını bir kez vuruyor; sıradaki kadının omuzları çöküyor."),
        ], []),
        ("c14_orwen_kefe", "Orwen'e Kefe Rahibeleri hakkında ne düşündüğünü sor.", [
            ("Orwen", "Kefe tartıyı icat etti; ben onu kullanıyorum. Bunu bilmeyi bırak."),
            ("Orwen", "Borcum öyle ağır ki bir gün tartı beni tartacak."),
        ], []),
    ],
    "s17": [
        ("c17_ilse_sir", "İlse'ye şapelde bir arka çıkış olup olmadığını sor.", [
            ("Bekçi İlse", "Şapelin tabanında kemerli bir su yolu var; bataklığın altından kervan yoluna iner. İlk bekçiler yapmış, kaçacak olan için. Ağzı, kuzey duvarında çan ipinin altında."),
            ("Bekçi İlse", "Söylediğimi kimseye söyleme: bu şapel her şeyden önce bir sığınak."),
        ], ["ilse_sapel_sirri"]),
        ("c17_ilse_can", "İlse'ye şapelin çanını sor.", [
            ("Bekçi İlse", "Yedi yüz yıllık. Her gün bir kez çalarım; sesi suyun altındaki köyleri çağırır. Biri duydu mu, bilmem."),
            ("Bekçi İlse", "Sabahları ipin ucunda nemli bir el izi buluyorum. Benim elim değil."),
        ], []),
        ("c17_ilse_ag", "İlse'ye balık ağlarına dair söylentileri sor.", [
            ("Bekçi İlse", "Ağlara balık değil, ayakkabı takılıyor. Hepsi sol ayak, hepsi aynı numara."),
            (N_, "İlse ağı düğümlerken bakışını kaçırıyor; elleri, sanki bu sözlerden sonra daha hızlı çalışıyor."),
        ], []),
    ],
    "s20": [
        ("c20_ilse_gece", "İlse'ye gece pencerelerdeki gri ışıkları sor.", [
            ("Bekçi İlse", "Müritlerin fenerleri. Üç gece önce de geldiler; dua okuyup gittiler. Zar sizdeyse yarın duasız gelirler."),
            (N_, "İlse perdeyi çekiyor; ışıklar suyun üstünde yarım bir daire çiziyor."),
        ], []),
        ("c20_ilse_ocak", "İlse'ye şapelde neden yalnız kaldığını sor.", [
            ("Bekçi İlse", "Kocam çanı çalan sondu; bir sabah ipin ucunda buldum. Çocuk yok."),
            ("Bekçi İlse", "Bataklık bana ev verdi, ben de ona hizmet ediyorum. Adil bir takas."),
        ], []),
        ("c20_ilse_sevra", "İlse'ye Sevra'yı ne kadar tanıdığını sor.", [
            ("Bekçi İlse", "Sevra bir kış burada yattı; hasta, yorgun. Bir rahibenin ağladığını ilk kez gördüm."),
            ("Bekçi İlse", "Tespihini sayarken kardeşinin adını fısıldıyordu. Adı bana söylemedi; ama sayıyı biliyorum: otuz altı."),
        ], []),
    ],
    "s21": [
        ("c21_vesk_inanc", "Vesk'e Müritlerin neye inandığını sor.", [
            ("Vesk", "Taş kırıldığında dünya bir yöne eğildi. Biz onu dengeleriz. Zar kırık yüzü geri getirir; dünyayı düzeltir."),
            ("Vesk", "Sen zarı taşıyorsun. Taşıdığın bir silah değil, bir yük."),
        ], []),
        ("c21_vesk_kardes", "Vesk'e kardeşini sor.", [
            ("Vesk", "Kardeşim yedinci günde yok oldu. Taş onu çağırdı; o gitti. Ben de kefenin öbür ucunu aramaya başladım."),
            (N_, "Vesk'in sesi ilk kez titriyor; kapüşonun altında bir an yalnız bir adam konuşuyor."),
        ], []),
        ("c21_vesk_neden", "Vesk'e neden öldürmek yerine konuşmak istediğini sor.", [
            ("Vesk", "Ölü bir taşıyıcı taşı daha çok kırar. Diri taşıyıcı onu onarabilir; ama yalnızca bize teslim olursa."),
            ("Vesk", "Bunu merhamet sanma, yolcu. Bu bir hesap."),
        ], []),
    ],
    "s23": [
        ("c23_sabe_kervan", "Sabe'ye kervanın nereden geldiğini sor.", [
            ("Sabe", "Tuz Kıyısı'ndan. Üç hafta önce çıktık, yirmi araba. Şimdi yedi. Kayıpları saymayı bıraktım; sattığım her şeyin hesabını tutuyorum."),
            (N_, "Sabe parmaklarını bir tespih gibi kaydırıyor; her boncuk bir arabanın adı, her ad bir mezar."),
        ], []),
        ("c23_sabe_sehir", "Sabe'ye Kervan Kavşağı'nın içeriden nasıl göründüğünü sor.", [
            ("Sabe", "Dışı sur, içi pazar. Pazarın altında Lonca; Loncanın altında bir kuyu. Hancılar, hırsızlar, tüccarlar: hepsi Vael'i tanır."),
            ("Sabe", "Sen onu tanıma. Ya da tanı, ama beni anma."),
        ], []),
        ("c23_sabe_ilan", "Sabe'ye surlardaki ilanı bilip bilmediğini sor.", [
            ("Sabe", "Beş yüz altın. Bir kervan yedi altınla yaşar; seni teslim edersem on kervan alırım."),
            ("Sabe", "Ama zarlı bir adamı satmak kervana uğursuzluk getirir. Ben bunu öğrendim."),
        ], []),
    ],
}


GOLD_TRIM = 0.78  # Denge yaması: 2–3. Gün yüksek altın ödüllerini ~%22 törpüle
GOLD_TRIM_MIN = 10  # yalnızca bu değer ve üstündeki ödüller (küçük harçlıklar korunur)


def trim_gold(chapter, factor=GOLD_TRIM, minimum=GOLD_TRIM_MIN):
    """Pozitif altın ödüllerini (>= minimum) `factor` ile çarpıp yuvarlar; harcamalara (negatif) dokunmaz."""
    def fix(stats):
        g = stats.get("gold", 0)
        if g >= minimum:
            stats["gold"] = max(minimum - 2, int(g * factor + 0.5))

    for s in chapter["scenes"]:
        for c in s["choices"]:
            fix(c["stat_changes"])
            for o in (c.get("dice_outcomes") or {}).values():
                fix(o["stat_changes"])
    return chapter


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


def _add_flag(node, flag):
    if flag not in node["set_flags"]:
        node["set_flags"].append(flag)


def apply_branching(chapter):
    scenes = chapter["scenes"]
    by = {s["id"]: s for s in scenes}

    # ------------------------------------------------ S06 → S07 / S07b
    s06 = by[S06]
    tut = _find(s06, "c06_yuna_tut")
    tut["text"] = ("Yuna'yı rehber tut (15 altın): güvenli geçidi o bilir; seni Pell'in barikatını atlayan kestirmeden götürür.")
    tut["next_scene_id"] = S07B
    ikna = _find(s06, "c06_yuna_ikna")
    ikna["text"] = ("Rehberliği daha az altına yapması için ikna et: anlaşırsan kestirmeden gidersin, anlaşamazsan Pell'in "
                    "barikatına düşersin; sert bir kadın, ama sözün doğru yere değerse kapıyı sana açar.")
    for band, o in ikna["dice_outcomes"].items():
        o["next_scene_id"] = S07 if band in ("1-6", "7-15") else S07B
    _add_flag(ikna["dice_outcomes"]["26-33"], "yuna_rehber_tutuldu")
    ikna["dice_outcomes"]["26-33"]["outcome_text"] = (
        "Yuna sana bir yol haritası bırakıp ücretsiz rehberlik ediyor: 'Kestirmeyi bir kez gösteririm; ikinci sefer senin işin.'")

    # S07: Yuna'dan öğrenilen bilgiyle Pell'e kestirme yolu
    s07 = by[S07]
    yb = choice(
        "c07_yuna_bilgisi",
        "Yuna'nın fısıldadığı adı kullan: Pell'e karısı Esra'dan selam söyle; yirmi gündür ilk kez bir haber alsın.",
        "d2_s08_curuk_sazlik", flags=["pell_gecis_izni", "pell_esra_selami"], req=["yuna_pell_bilgisi"],
        resp=[
            ("Pell", "Esra... Sen onu nereden... (bezin üstündeki gözleri doluyor) Yuna konuştu, demek. Geç, yolcu."),
            (N_, "Pell nöbetçilerden birine başını sallıyor; kazıklar iki yana ayrılıyor. Barikatın ardında sis, sana bir selam gibi açılıyor."),
        ],
    )
    s07["choices"].insert(0, yb)

    # S07b: yeni paralel sahne
    scenes.insert(scenes.index(s07) + 1, new_scene(
        S07B, "Yuna'nın Kestirmesi", "batak_tahta_yol",
        [
            N("Yuna fenerini kulübenin arkasındaki kazık sırasına tutuyor. Sıra, kaçakçıların yarım yüzyıl önce açtığı bir kestirmeyi "
              "gösteriyor: Pell'in barikatının altından, sisin içinde yarım daire çizen sazlıklı bir geçit."),
            V("Yuna", "Barikat güvenlidir ama uzundur: sıra, sorgu, tartı. Bizim yol sazın altından geçer. Ayağını benim ayağımın yerine koy; "
                      "şaşırırsan bataklık seni borçlu yazar."),
            N("Kazıklar bir ritimle gidiyor: iki uzun, bir kısa. Suyun altında bir çan sesi, çok uzaktan, yarım nefesle çalıp susuyor. "
              "Yuna'nın kulaklarında pamuk tıkaç olduğunu şimdi fark ediyorsun."),
            N("Kestirme, barikatın hemen ötesinde, Çürük Sazlıklar'ın girişinde bitiyor. Ama önce, yolun bir kıvrımında, suyun üstünden "
              "yalnızca tepesi görünen batık bir çan kulesi beliriyor."),
        ],
        [
            choice("c07b_yuna_gecmis", "Yuna'ya bataklığa neden indiğini sor.", S08 and "d2_s08_curuk_sazlik", stay=True, resp=[
                ("Yuna", "Kocam bir yolcuyu karşıya geçirirken battı. Cesedi bulamadım; ben de bulamadığımı bulmaya başladım."),
                ("Yuna", "On beş yıl oldu. Her gömülü köyü sayarken kendi adımı da sayıyorum: yirmi sekizinci."),
            ]),
            choice("c07b_yuna_fener", "Yuna'ya feneri ve kurbağa kemiklerini sor.", "d2_s08_curuk_sazlik", stay=True, resp=[
                ("Yuna", "Fener yolcuyu değil, yolu çağırır. Kemikler rüzgâr çalsın diye; rüzgâr çalarsa bataklık uyanık kalır."),
                (N_, "Yuna feneri hafifçe çeviriyor; ışık suya düşüyor ve suyun altında, bir an için, bir kapı eşiği görünüyor."),
            ]),
            choice("c07b_yuna_kestirme", "Kestirmenin kaçakçılardan başka kimin işine yaradığını sor.", "d2_s08_curuk_sazlik", stay=True, resp=[
                ("Yuna", "Kefe'nin. Rahibeler Pell'in barikatını sevmez; sorgudan kaçınanlara bu yolu ben göstermişim, onlar bana su."),
                ("Yuna", "Barikatsız yol, iyilik değil; borçtur. Borcu yazan kâğıt bataklığın dibinde."),
            ]),
            dice(
                "c07b_gomulu_koy",
                "Yuna'nın işaret ettiği batık çan kulesinin tepesine dokun: sazlar seni yutabilir, ama suyun altındaki köyün sakladıkları sende kalır.",
                "d2_s08_curuk_sazlik", "lore",
                [
                    ("Kule tepesi çürük; ayağın kayıp çamurlu suya gömülüyorsun. Yuna seni saçından çekip çıkarıyor.", {"health": -12}, []),
                    ("Kuleden çın sesi dışında bir şey çıkmıyor; elin boş.", {}, []),
                    ("Çan zincirine takılı bir bakır halka: köyün son nöbetçisinin cebi.", {"gold": 10}, []),
                    ("Kulenin kovuğunda bir köylünün çıkını: on beş altın ve kuru et.", {"gold": 15}, ["gomulu_koy_bulundu"], ["kurutulmus_et"]),
                    ("Çanın içinde bir kese: yirmi beş altın ve gümüş bir tılsım. Yuna ilk kez gülümsüyor.", {"gold": 25}, ["gomulu_koy_bulundu"], ["gumus_tilsim"]),
                ],
            ),
            choice("c07b_devam", "Kestirmenin sonuna kadar yürü; Çürük Sazlıklar'a çık.", "d2_s08_curuk_sazlik", flags=["yuna_kestirmesi_kullanildi"]),
        ],
        day=2, audio="amb_batak_sis",
    ))

    # ------------------------------------------------ S14 → S14b
    s14 = by[S14]
    gg = _find(s14, "c14_gizli_gecit")
    gg["text"] = ("Kuyruğun kenarındaki taş lağımdan gizlice sız ve Orwen'in tartısını atla: lağım hastalık kapmana yol açabilir, "
                  "ama içinde Kefe'nin sakladığı bir şey olabilir.")
    for o in gg["dice_outcomes"].values():
        o["next_scene_id"] = S14B
        _add_flag(o, "orwen_atlandi")
    lg = choice(
        "c14_lagim_bilen",
        "Dorn'un tarif ettiği lağım ağzını bul: soldan üçüncü çubuğu gevşet, Kefe taşını çevir ve Orwen'in tartısını atla.",
        S14B, flags=["orwen_atlandi", "kapi_lagimla_gecildi"], req=["dorn_lagim_bilgisi"],
        resp=[
            (N_, "Çubuk, Dorn'un söylediği gibi gevşek; Kefe işaretli taş bir iç çekişle dönüyor ve kafes aralanıyor."),
            (N_, "Yukarıdan Orwen'in tokmağı boğuk bir sesle iniyor; kuyruk, senin yokluğunu fark etmiyor."),
        ],
    )
    s14["choices"].insert(0, lg)
    scenes.insert(scenes.index(s14) + 1, new_scene(
        S14B, "Lağım Geçidi", "karantina_kapisi_yolu",
        [
            N("Lağımın kafesi arkandan kapanıyor. Karantinanın atıkları nehre bu alt geçitten taşınıyor: kemik, kül, giysi parçaları. "
              "Havada tuz, çürük ve eski bir korku kokusu."),
            N("Tavan alçak; başını eğip yürüyorsun. Yukarıdan, Orwen'in tokmağının boğuk sesi geliyor; her vuruşta tavandan toz ve kemik kırıntısı dökülüyor."),
            N("Duvarlarda kaçakçıların kazıdığı işaretler var: bir göz, bir terazi, bir ok. Ok, avluya açılan son kafesi gösteriyor; "
              "ama yolun yarısında, yan bir nişte, eski bir deponun kapağı aralık."),
        ],
        [
            choice("c14b_isaretleri_oku", "Duvardaki kaçakçı işaretlerini ve terazi kazısını oku.", S15, stay=True, resp=[
                (N_, "Bir göz, bir terazi, bir ok: Dorn'un adamlarının yol işareti. Terazinin altında kazınmış bir tarih: 'yedinci yıl'."),
                (N_, "Lağım yalnızca kaçakçılara değil, Kefe'ye de hizmet etmiş. Işık altında terazinin sol kefesi boş, sağ kefesi bir kemik parçasıyla dolu."),
            ]),
            dice("c14b_depoyu_yokla",
                 "Lağımın yan nişindeki eski kaçakçı deposunu yokla: tavan çökebilir ve gaz ciğerlerini yakabilir, ama Kefe'nin sakladığı bir şey olabilir.",
                 S15, "survival",
                 [
                     ("Tavan sana doğru çöküyor; zehirli gaz ciğerlerini yakıyor. Sürünerek geri çıkıyorsun.", {"health": -14}, []),
                     ("Depo yarı çökmüş ve boş; elin boş dönüyorsun.", {}, []),
                     ("Çürümüş bir çuvalda birkaç bakır: on altın.", {"gold": 10}, []),
                     ("Kefe işaretli bir sandık: on beş altın ve bez sarılı bir merhem.", {"gold": 15}, [], ["sifa_merhemi"]),
                     ("Kefe'nin sakladığı çıkın: yirmi beş altın ve mühürlü bir panzehir şişesi.", {"gold": 25}, ["kefe_lagim_isareti"], ["panzehir"]),
                 ]),
            dice("c14b_son_kafes",
                 "Avluya açılan son kafese tırman: kayarsan nöbetçi seni görür, ama doğru anı kollarsan kimse bilmez ve kafesin arkasında bir şey bırakılmış olabilir.",
                 S15, "stealth",
                 [
                     ("Ayağın kayıyor; nöbetçi sesi duyup sopayla seni geri savuruyor. Sırılsıklam, bere içinde çıkıyorsun.", {"health": -10}, []),
                     ("Çıkış sessiz ama zorlu; susuzluğun artıyor.", {"thirst": -4}, []),
                     ("Kafesin dibinde bir bardak kirli su: çekinmeden içiyorsun.", {"thirst": 8}, []),
                     ("Nöbetçi uykulu; kafesin altında bir parça kuru ekmek ve su buluyorsun.", {"hunger": 10, "thirst": 8}, []),
                     ("Kafesin arkasına bırakılmış bir kese ve dolu bir tulum: on beş altın ve su matarası.", {"gold": 15}, [], ["su_matarasi"]),
                 ]),
            choice("c14b_cik", "Lağımın ucundaki kafese ulaşıp Kapı Ardı Avlusu'na çık.", S15, stats={"thirst": -3}),
        ],
        day=2, audio="amb_karantina_can",
    ))

    # ------------------------------------------------ S21 → S22 / S21b
    s21 = by[S21]
    kac = _find(s21, "c21_kac")
    kac["text"] = ("Batık nefe atlayıp su altından kaç: suda boğulabilirsin, ama müritlerin bilmediği arka çıkışı bulabilirsin "
                   "ve pusudan sonraki kıyıya hiç uğramazsın.")
    for o in kac["dice_outcomes"].values():
        o["next_scene_id"] = S21B
    ic = choice(
        "c21_ilse_cikisi",
        "İlse'nin sırrını kullan: çan ipinin altındaki su yoluna dal ve Müritlerin bilmediği arka çıkıştan sıyrıl.",
        S21B, stats={"health": -2}, flags=["pusudan_kacildi", "sapel_arka_cikis"], req=["ilse_sapel_sirri"],
        resp=[
            ("Vesk", "Nereye gidiyorsun, yolcu? Su yolu yok..."),
            (N_, "Çan ipinin altındaki kemer, İlse'nin dediği gibi: karanlık, soğuk ve senin boyuna göre. Vesk'in sesi suyun altında yutuluyor."),
        ],
    )
    s21["choices"].insert(0, ic)
    scenes.insert(scenes.index(s21) + 1, new_scene(
        S21B, "Arka Kaçış", "derin_bataklik",
        [
            N("Su altındaki kemer seni karanlıkta bir iple çekiyormuş gibi iletiyor. Kanalın ucunda, şapelin duvarından çok uzakta, "
              "alçak bir sazlıktan baş yukarı çıkıyorsun. Ciğerlerin yanıyor; ama Müritlerin mızrakları artık çok geride."),
            N("Geriye baktığında şapelin çan kulesi sisin içinde kayboluyor. Ana kapının önünde Müritlerin feneri hâlâ kıpırdamıyor: "
              "arka çıkıştan haberleri yok, seni orada bekliyorlar."),
            N("Kanalın duvarında, su çizgisinin hemen üstünde, bir terazi kazısı var. Çok eski. Bu yol bir sığınaktan çok, "
              "yüzyıllardır bekleyen bir cevap gibi."),
        ],
        [
            choice("c21b_geriye_bak", "Kıyıda soluklanıp geriye, şapele bak.", S23, stay=True, resp=[
                (N_, "Mızrakların suya vuruşu uzaktan geliyor; Müritler ana kapıyı bekliyor. Vesk'in sesi bir an yükseliyor: 'Zar bizi bulur.'"),
                (N_, "Sonra sazlar susuyor. Ardında kalan şapel, ilk kez bir kale gibi değil, bir mezar gibi görünüyor."),
            ]),
            choice("c21b_ilse_sozu", "İlse'nin tarifini hatırla: kanalın ağzı çan ipinin altındaydı.", S23, stay=True, req=["ilse_sapel_sirri"], resp=[
                (N_, "İlse haklıymış. Kanalın duvarında kemik bir çan ipi ucu, tavanda yarım bir Kefe işareti var."),
                ("Bekçi İlse", "(hatıra) Bu şapel, her şeyden önce bir sığınak."),
            ]),
            dice("c21b_yaralari_sar",
                 "Kanalın çıkışında yaralarını bataklık otlarıyla sar: zehirli ot yarana kaçabilir, ama doğru otu bulursan iyileşirsin.",
                 S23, "survival",
                 [
                     ("Zehirli ot yarana işliyor; kolun uyuşuyor ve ateşin yükseliyor.", {"health": -8}, []),
                     ("Otlar işe yaramıyor; yarayı bezle sıkıca sarıp devam ediyorsun.", {}, []),
                     ("Doğru otu buluyorsun; yaran serinliyor.", {"health": 6}, []),
                     ("Kefe'nin anlattığı kök otunu hatırlıyorsun; yara hızla kapanıyor.", {"health": 14}, []),
                     ("Bataklığın en nadir otu: yara kapanıyor, ağrı bir nefeste siliniyor.", {"health": 22}, []),
                 ]),
            dice("c21b_sandik",
                 "Kanal duvarındaki Kefe kapaklı sandığı zorla: kapağın tuzağı elini koparabilir, ama içindekiler Kefe'nin sana bıraktığı olabilir.",
                 S23, "trap",
                 [
                     ("Kapak kapanırken tuzak ateşleniyor; avucun ezilip kanıyor.", {"health": -12}, []),
                     ("Sandık boş; yalnızca çürümüş bir bez ve bir kemik parçası.", {}, []),
                     ("Sandıkta birkaç bakır ve bir tespih boncuğu: on altın.", {"gold": 10}, []),
                     ("Sandıkta mühürlü bir panzehir ve on beş altın.", {"gold": 15}, [], ["panzehir"]),
                     ("Kefe'nin bıraktığı mühürlü bir kese: yirmi beş altın ve bir şifa merhemi.", {"gold": 25}, [], ["sifa_merhemi"]),
                 ]),
            choice("c21b_yuru", "Kanalın ucundaki sazlıktan çıkıp kervan yoluna yürü.", S23, flags=["sapel_arka_cikisindan_cikildi"]),
        ],
        day=2, audio="amb_sapel_su",
    ))

    # ------------------------------------------------ S25: net giriş bayrakları
    s25 = by[S25]
    for c in s25["choices"]:
        flag = GIRIS.get(c["id"])
        if not flag:
            continue
        if c["requires_dice"]:
            for o in c["dice_outcomes"].values():
                _add_flag(o, flag)
        else:
            _add_flag(c, flag)

    # ------------------------------------------------ NPC sohbetleri
    for key, chats in CHAT.items():
        scene = next(s for s in scenes if s["id"][3:6] == key and s["id"] not in (S07B, S14B, S21B))
        nxt = _main_next(scene)
        added = [choice(cid, text, nxt, flags=flags, resp=ls, stay=True) for cid, text, ls, flags in chats]
        scene["choices"][0:0] = added
    trim_gold(chapter)
    return chapter
