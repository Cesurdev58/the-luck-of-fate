#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""3. Gün: gerçek dallanma (sahne atlama + özel paralel sahneler) ve zengin NPC / yoldaş sohbetleri.

`gen_day3.py` bölümü kurduktan sonra, `migrate()` öncesinde `apply_branching(chapter)` çağrılır.

Dallar
  * S01 → S02b/S03 : 2. Gün S25'in `giris_*` bayraklarına tepki. Sepet kapısı (`c01_sepet_yolu`) Arananlar Duvarı'nı (S02)
                     atlayıp `d3_s02b_arka_sokak`a gider; giriş harcı pulu S02'yi atlayıp S03'e götürür.
  * S12/S13 → S14b : `c12_geri` ve `c13_gizli_gecit` muhafız kapısını (S14) atlayıp `d3_s14b_yan_gecit` → S15.
  * S18 → S19 → S21: Vael'in haritası S19'da gizli kestirme açar (S20 atlanır).
  * S19 → S20b/S20c: yoldaşa göre ayrı kaçış: Pip `d3_s20b_cati_kacisi`, Marn `d3_s20c_tuzak_kacisi`, Darya/yalnız S20. S21'de birleşir.
Sohbetler: Vael, Lenor, Vesk, Bram, yoldaşlar (S10 tanışma + S23 gece). Avantaj bayrakları:
  `lenor_arsiv_gecidi` (S17), `bram_tunel_sifresi` (S22), `darya_ilgi` (S10: ücretsiz Darya).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from day1_branching import N_, choice, dice, lines, new_scene, N, V  # noqa: E402,F401
from day2_branching import trim_gold  # noqa: E402

S01 = "d3_s01_kervan_kavsagi"
S02 = "d3_s02_ilan_duvari"
S02B = "d3_s02b_arka_sokak"
S03 = "d3_s03_altin_meydan"
S12 = "d3_s12_ambar_baskini"
S13 = "d3_s13_mahzen_yolu"
S14 = "d3_s14_lonca_mahzeni"
S14B = "d3_s14b_yan_gecit"
S15 = "d3_s15_gizli_arsiv"
S17 = "d3_s17_mahzen_tuzagi"
S18 = "d3_s18_vaelin_gizli_odasi"
S19 = "d3_s19_kul_muritleri_baskini"
S20 = "d3_s20_yanan_sokaklar"
S20B = "d3_s20b_cati_kacisi"
S20C = "d3_s20c_tuzak_kacisi"
S21 = "d3_s21_kanalizasyon_girisi"
S22 = "d3_s22_gizli_tunel"
S23 = "d3_s23_tunelin_kuru_odasi"

# ---------------------------------------------------------------- S01: giriş bayraklarına tepki
GIRIS_TEPKI = [
    ("c01_giris_ucret", "giris_ucret",
     "Kapıda ödediğin giriş harcının mühürlü pulunu göster: ilan duvarındaki nöbetçiler ücretli yolcuyu sorgulamaz.",
     S03, ["harc_pulu_kullanildi"], [
         ("Nöbetçi", "Mühürlü pul. Ücretli yolcu. İlan duvarına uğramana gerek yok, yolcu; geç."),
         (N_, "Pul, avucunda soğuk bir mühür gibi kalıyor; kalabalığın içinde seni bir ücretli yolcunun huzurlu yürüyüşüyle öne taşıyor."),
     ]),
    ("c01_giris_damga", "giris_damga",
     "Kapıda karantina damgası gösterip resmî giriş yaptığını hatırla: kapı yazıcısının verdiği yolcu kâğıdını çıkar.",
     S02, ["yolcu_kagidi_alindi"], [
         ("Kapı Yazıcısı", "(hatıra) Resmî yolcu kâğıdın. Nöbetçiye göster; senin yüzünü değil, damgayı okur."),
         (N_, "Kâğıt, kenarları yanık bir damga izi taşıyor; sanki o iz, avucundaki yanıkla konuşuyor."),
     ]),
    ("c01_giris_zar", "giris_zar",
     "Surda zarı gösterdiğini hatırla: söylenti senden önce şehre ulaşmış olabilir; yüzünü yere eğip yürü.",
     S02, ["zar_soylentisi_yayildi"], [
         (N_, "Kapıda zarı gösterdiğin an bir nöbetçinin gözlerinin büyüdüğünü hatırlıyorsun; haber, bir at kadar hızlı yayılır."),
         (N_, "Pazarda iki kadın fısıldaşıyor; birinin parmağı senin yönüne doğru kısa bir an kıpırdıyor. Yüzünü yere eğip yürüyorsun."),
     ]),
    ("c01_giris_ilan", "giris_ilan",
     "İlanı yırtıp yüzünü bezle ördüğünü hatırla: bezin altında nefes al, ama kalabalıkta başını eğik tut.",
     S02, ["yuz_bezle_ortuldu"], [
         (N_, "Yüzündeki bez her nefeste ıslanıyor; ilanlardaki çizim seninkine benzemiyor, ama bezin altındaki gözlerin, çizimden fazla senin."),
         (N_, "İlanın yırtık parçası cebinde hâlâ sert bir kâğıt gibi duruyor: kendi yüzünün yarım hâli."),
     ]),
    ("c01_giris_figur", "giris_figur",
     "Sur figürüne seslendiğini hatırla: kalabalığın içinde ona benzer birini ara; yüzünü seninle paylaşan adamı.",
     S02, ["figur_izi_arandi"], [
         (N_, "Kalabalığın içinde kendi yüzünün ışığını arıyorsun; her pazar tezgâhında bir yansıma, her pencerede bir an."),
         ("Kendi Sesin", "Önde yürüyen o. Sen ise onun ayak izlerini izliyorsun; çoğu zaman bir adım geride."),
     ]),
    ("c01_giris_bekle", "giris_bekle",
     "Kapıda sıra beklediğini hatırla: kalabalığın seni sıradan bir yolcu saydığı bu kısa mühleti kullan.",
     S02, ["kalabalikta_gozlemlendi"], [
         (N_, "Sıra beklerken kimse seni fark etmedi: bir yolcu daha, bir ağırlık daha. Bu sıradanlık, şehirde bir tür zırh."),
         (N_, "Yine de arkanda, kapının gölgesinde, bir çift göz seni ölçüyor. Ayakkabılarının çamuru yeni; senin değil."),
     ]),
]

# ---------------------------------------------------------------- NPC / yoldaş sohbetleri
CHAT = {
    "s10": [
        ("c10_darya_konus", "Darya'yla konuş: bıçağını bilerken neden senin yanında durmak istediğini sor.", [
            ("Darya", "Babamın zarında bir sıcaklık vardı; seninkinde de aynısı. Bana bir şey söyleme: bir şey göster."),
            (N_, "Darya bıçağı yavaşça bırakıp ilk kez gözlerinin içine bakıyor; bakışında bir hesaplaşmadan çok, bir tanımlama var."),
        ], ["darya_ilgi"]),
        ("c10_pip_konus", "Pip'e borcunu ve neden hâlâ şehirde dolaştığını sor.", [
            ("Pip", "Borç mu? Ben 'yatırım' diyorum. Sana yaramazlık edip hayatta kalmayı öğrettim; hesap eşit."),
            ("Pip", "Bir şey daha: annemin şarkısını hatırlayan bir kilit buldum. Hâlâ açamadım."),
        ], []),
        ("c10_marn_konus", "Marn'a hesap defterine ne yazdığını sor.", [
            ("Marn", "Seni. Üçüncü sayfadan beri yalnızca seni: olasılıklar, gözlemler, bir tahmin."),
            ("Marn", "Henüz sonuç çıkmadı. Çıkarsa kimseye söylemem; sayılar da yargılar."),
        ], []),
    ],
    "s11": [
        ("c11_vael_lonca", "Vael'e Lonca'nın şehirdeki yerini sor.", [
            ("Vael", "Lonca bir kurum değil, bir borç ağı. Kime borçlu olduğunu bilmeyen kimse içinde ölmez."),
            ("Vael", "Ben kethüdayım: borçların defterini tutarım. Defter yandığında şehir de yanar."),
        ], []),
        ("c11_vael_dedikodu", "Vael'e şehirdeki son dedikoduları sor.", [
            ("Vael", "Bu hafta üç kervan geç kaldı, dört kapı kapandı. Zar hakkında sorular soran bir adam da sokakta bulundu; kafası yoktu."),
            ("Vael", "Şehir bir kervan gibi, yolcu: ağır olan sonda kalır."),
        ], []),
        ("c11_vael_ucret", "Vael'e teklifin neden bu kadar cömert olduğunu sor.", [
            ("Vael", "Cömert değil. Zarın değeri teklifin yüz katı; ben ucuza almıyorum, sana güveniyorum."),
            ("Vael", "Güven pahalıdır. Karşılığında ben de senden ucuz bir şey istemem."),
        ], []),
    ],
    "s15": [
        ("c15_lenor_kim", "Lenor'a arşivde kaç yıldır kaldığını sor.", [
            ("Lenor", "Otuz yıl. Her raftaki her harfi okudum; yalnızca bir harfi okuyamıyorum: kendi adımı."),
            ("Lenor", "Kendi dosyam yok. Ya da ben kendimi hiç yazmadım."),
            (N_, "Konuşurken çekmecesinden kuru incir ve sert bir arşiv ekmeği çıkarıp sana uzatıyor: 'Okuyan yorulur; yorgun okuyan yanlış okur.'"),
        ], ["lenor_tayini_alindi"]),
        ("c15_lenor_gecit", "Lenor'a arşivden başka bir çıkış olup olmadığını sor.", [
            ("Lenor", "Doğu duvarında bir kitap rafı var; üçüncü rafta 'Çürük Kayıtlar' etiketli boş bir defter. Çek: raf yana kayar, mahzen tuzaklarının altından geçen bir kuyu yolu açılır."),
            ("Lenor", "Ben kullanmadım. Kullanırsan görmedim."),
        ], ["lenor_arsiv_gecidi"]),
        ("c15_lenor_defter", "Lenor'a Kefe defterlerinin doğruluğunu sor.", [
            ("Lenor", "Üç yüz yıl önce yazıldılar; bir kısmı yanlış. Yazan, gördüğünü değil, görmek istediğini yazmış."),
            ("Lenor", "Bu yüzden arşivde en doğru kayıt, hiç yazılmamış olandır."),
        ], []),
    ],
    "s18": [
        ("c18_vael_oda", "Vael'e bu gizli odanın amacını sor.", [
            ("Vael", "Babamın odası. Her kapıda iki anahtar var: biri Loncanın, biri benim. İkincisini hiç kullanmadım."),
            (N_, "Duvarda kemik bir terazi asılı; sol kefesi boş, sağ kefesi bir anahtar tutuyor."),
        ], []),
        ("c18_vael_murit", "Vael'e Müritlerle ne zaman anlaştığını sor.", [
            ("Vael", "Vesk'le yirmi yıl önce tanıştık; kardeşi benim ortağımdı. Yedinci günde kaybolduğunda anlaşma kendiliğinden kuruldu."),
            ("Vael", "Sonrasını sorma. Sorarsan cevap vermem; ama sana bir fiyat söylerim."),
        ], []),
        ("c18_vael_korku", "Vael'e neden bu kadar gergin göründüğünü sor.", [
            ("Vael", "Gerginlik, açık kalan bir kapının yanında oturanın sağlığıdır. Kapı açık, yolcu."),
            ("Vael", "Senden önceki taşıyıcı da kapıyı açık bıraktı. Ben o kapıyı hâlâ kapatmaya çalışıyorum."),
        ], []),
    ],
    "s19": [
        ("c19_vesk_kapi", "Vesk'e yedinci günde açılacak kapının ne olduğunu sor.", [
            ("Vesk", "Kapı bir yer değil, bir karar. Karar da taşıyıcının ağzından çıkar."),
            ("Vesk", "Gürültüyü temizlemek, kapıyı dinlemenin tek yolu."),
        ], []),
        ("c19_vesk_kardes", "Vesk'e kardeşinin zarla ne ilgisi olduğunu sor.", [
            ("Vesk", "Kardeşim zarı ilk deneyendi. Bir sabah yok oldu; arkasında kemik tozundan bir terazi bıraktı."),
            (N_, "Vesk elindeki zincirli tartıyı sıkıyor; kapüşonun altında yüzü bir an taş gibi çatlıyor."),
        ], []),
        ("c19_vesk_ates", "Vesk'e şehri neden yaktığını sor.", [
            ("Vesk", "Ateş bir şehri temizlemez; yalnızca söyletir. Yanarken herkes gerçek adını söyler."),
            ("Vesk", "Sen de söyleyeceksin."),
        ], []),
    ],
    "s21": [
        ("c21_bram_tunel", "Bram'a tünelin kim tarafından kazıldığını sor.", [
            ("Bram", "Yüz yıllık. Lonca kazdı, kaçakçılar kullandı, ben bekliyorum. Her ay biri girip çıkmıyor; ben defterime düzgünce yazıyorum."),
            (N_, "Bram defterini kapatıp kafesin demirini bir kez okşuyor; kimsenin görmediği bir alışkanlık gibi."),
        ], []),
        ("c21_bram_kafes", "Bram'a kafesin neden bu kadar ağır olduğunu sor.", [
            ("Bram", "Kafes yalnızca insanı değil, korkuyu da durdurur. İçeri girince korkun arkanda kalır."),
            ("Bram", "Çıkınca geri almak istersen ücret ayrı."),
        ], []),
        ("c21_bram_borc", "Bram'a borç defterinde kaç kişinin yazılı olduğunu sor.", [
            ("Bram", "Yirmi iki borçlu. Hepsi canlı. Ölenlerin borcunu sildim: ölü borçlu yazılmaz."),
            (N_, "Bram defteri kapatırken sayfaların arasından bir kemik tespih boncuğu düşüyor; hiçbir şey demeden yerden alıyor."),
        ], []),
    ],
    "s22": [
        ("c22_bram_sifre", "Bram'a tünelin ortasındaki kuru odanın kapısını sor.", [
            ("Bram", "Kapısı sesle açılır: 'Kefe geçti, kapı kaldı.' Kimseye söyleme; ben söylemedim."),
            ("Bram", "Kapının arkası boş değil, ama ölü de değil. İçeride bir şey yedi yıldır seni bekliyor."),
        ], ["bram_tunel_sifresi"]),
        ("c22_bram_balik", "Bram'a kurutulmuş balığın nereden geldiğini sor.", [
            ("Bram", "Bataklıktan değil; tünelin kenarındaki gizli göletten. Orada gözsüz balıklar yaşar. Yiyen de gözlerini zamanla kaybeder."),
            ("Bram", "Ben kaybetmedim; yalnızca kapattım."),
        ], []),
        ("c22_bram_neden", "Bram'a tünelde neden kaldığını sor.", [
            ("Bram", "Bir kız çocuğu vardı. Tünelde kayboldu. Aramaya başladım; bulamadım; kalmaya karar verdim."),
            (N_, "Bram'ın sesi bir an kendi yankısından önce kesiliyor; sonra yine bir borç defteri tutan adamın düzgün tonuna dönüyor."),
        ], []),
    ],
    "s23": [
        ("c23_darya_korku", "Darya'ya korkup korkmadığını sor.", [
            ("Darya", "Korkmuyorum diyemem. Babam hiç korkmazdı; zar onu korkutmadı, korkusuz bıraktı."),
            ("Darya", "Ben korkmak istiyorum. Korkmak, sağ kaldığımı hatırlatıyor."),
        ], [], ["yoldas_darya"]),
        ("c23_pip_ruya", "Pip'e rüyasını sor.", [
            ("Pip", "Hep aynı kapı: kilidi yok. Açmaya uğraşırken kapı bana bakıp gülüyor."),
            ("Pip", "Annem 'kilitsiz kapı en tehlikelisi' demişti. O zaman anlamamıştım."),
        ], [], ["yoldas_pip"]),
        ("c23_marn_sayi", "Marn'a otuz altının bir sayıdan fazlası olup olmadığını sor.", [
            ("Marn", "Otuz altı bir sayı değil, bir sıra: bir, iki, ... otuz altı. Ama bir sıra, bir kapı olabilir."),
            ("Marn", "Kapının sayısını bilmiyorum; kaç kişinin geçtiğini biliyorum: otuz beş."),
        ], [], ["yoldas_marn"]),
        ("c23_tunel_sesleri", "Tünelin duvarlarından gelen damla seslerini dinle.", [
            (N_, "Damlalar bir ritimle düşüyor: yedi, bir duraklama, yedi. Sanki biri, çok uzaktan, bir sayıyı tekrarlıyor."),
            (N_, "Dinledikçe sayının bir ad olduğunu fark ediyorsun; ama adı çıkaramadan duvar susuyor."),
        ], [], []),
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


def _add_flag(node, flag):
    if flag not in node["set_flags"]:
        node["set_flags"].append(flag)


def apply_branching(chapter):
    scenes = chapter["scenes"]
    by = {s["id"]: s for s in scenes}

    # ------------------------------------------------ S01: giriş tepkileri + sepet → S02b
    s01 = by[S01]
    sepet = _find(s01, "c01_sepet_yolu")
    sepet["text"] = ("Sepet kapısının arka sokağından kalabalıktan uzak yürü: Arananlar Duvarı'na uğramadan, "
                     "nöbetçisiz bir sokağa çık.")
    sepet["next_scene_id"] = S02B
    sepet["set_flags"] = list(dict.fromkeys(sepet["set_flags"] + ["arka_sokaktan_gecildi"]))
    reactions = [choice(cid, text, nxt, flags=flags, req=[req], resp=ls)
                 for cid, req, text, nxt, flags, ls in GIRIS_TEPKI]
    # Gizli/arka giriş tercih edenler de S02b'ye düşer: yüzünü örtenler, Kefe işaretçisini izleyenler ve herkes için yan sokak.
    for r in reactions:
        if r["id"] == "c01_giris_ilan":
            r["next_scene_id"] = S02B
            r["set_flags"] = list(dict.fromkeys(r["set_flags"] + ["arka_sokaktan_gecildi"]))
    kefe = _find(s01, "c01_kefe_isaretcisi")
    kefe["next_scene_id"] = S02B
    kefe["set_flags"] = list(dict.fromkeys(kefe["set_flags"] + ["arka_sokaktan_gecildi"]))
    reactions.append(choice(
        "c01_yan_sokak",
        "Ana caddeyi bırakıp çöp arabalarının sıkıştığı dar yan sokağa sap: kalabalık seyrek, ama sokak kimsenin gözetiminde değil.",
        S02B, flags=["arka_sokaktan_gecildi"],
        resp=[
            (N_, "Caddenin kenarındaki dar aralığa sapıyorsun; kalabalığın uğultusu bir duvar kadar kalın bir sessizliğe çarpıp geride kalıyor."),
            (N_, "Burada ilan yok, nöbetçi yok; yalnızca yosun, tekerlek izi ve tanıdık olmayan bir kedi. Kimse seni durdurmuyor, ama kimse seni de beklemiyor."),
        ]))
    s01["choices"][0:0] = reactions

    # S02: damga/kâğıt sahibi için kısa yol
    s02 = by[S02]
    s02["choices"].insert(0, choice(
        "c02_yolcu_kagidi",
        "Kapı yazıcısının verdiği resmî yolcu kâğıdını nöbetçiye göster: damganın izi seni temiz yolcu yapar.",
        S03, flags=["nobetciye_damga_gosterildi"], req=["yolcu_kagidi_alindi"],
        resp=[
            ("Nöbetçi", "Resmî kâğıt. Kapı yazıcısı kendi elinden vermiş; ilan duvarı sana bakmaz."),
            (N_, "Nöbetçi, kâğıdı bir kez havaya tutup damganın yanık izini ışığa karşı okuyor; kâğıdı geri uzatırken eli bir an gevşiyor."),
        ]))

    # S02b: yeni paralel sahne (sepet kapısı rotası)
    scenes.insert(scenes.index(s02) + 1, new_scene(
        S02B, "Arka Sokak", "ilan_duvari",
        [
            N("Arka sokak, ilan duvarının yarısı kadar geniş. Duvarlarda çöp arabalarının tekerlek izleri, yosun ve pas; kalabalığın uğultusu "
              "bir nehir gibi uzaklaşıyor."),
            N("Burada kimse avucuna bakmıyor. Yalnızca bir kedi, kapı eşiğinde uyuyan yaşlı bir hizmetkâr ve süpürgesini bırakmış bir çocuk "
              "var; sepet kapısından gelenleri kimse sorgulamıyor."),
            N("Duvarın dibinde, çöp arabalarının arasında bir sandık: iki kemik kilit ve üstüne atılmış bir bez. Daha ileride sokak, Altın "
              "Meydan'ın gürültüsüne açılıyor."),
        ],
        [
            choice("c02b_isaret_oku", "Hizmetkârın başucundaki kemik terazi işaretini incele.", S03, stay=True, resp=[
                (N_, "Küçük bir Kefe işareti: sepet kapısını kullananlara bir selam. Altında yarım bir cümle: 'sisten çıkanlara...' gerisi yosunla örtülmüş."),
                (N_, "Hizmetkâr uyumuyor; gözlerini hiç açmadan, parmağıyla sokağın ucundaki bir kapıyı gösteriyor ve yeniden uyur gibi yapıyor."),
            ]),
            dice("c02b_sandik",
                 "Çöp arabalarının arasındaki sandığı sessizce yokla: hizmetkâr uyanırsa seni sopayla kovalar, ama bezin altında bir pelerin olabilir.",
                 S03, "stealth",
                 [
                     ("Hizmetkâr uyanıp seni sopayla kovalıyor; sırtına iki sert darbe yiyip sokaktan fırlıyorsun.", {"health": -8}, []),
                     ("Sandıkta yalnızca çürük bez ve bir yığın boş şişe var.", {}, []),
                     ("Sandıkta birkaç bakır ve eski bir kapüşon: pelerin sayılabilir.", {"gold": 4}, ["pelerin_alindi"]),
                     ("Sandıkta yırtık ama sıcak bir pelerin ve on altın.", {"gold": 10}, ["pelerin_alindi"], ["yirtik_pelerin"]),
                     ("Sandıkta eski bir Kül Müritleri pelerini ve on sekiz altın: kapüşonu yüzünü tamamen örtüyor.", {"gold": 18}, ["pelerin_alindi"], ["kul_pelerini"]),
                 ]),
            choice("c02b_devam", "Sokağın ucundan Altın Meydan'ın gürültüsüne çık.", S03, flags=["arka_sokaktan_cikildi"]),
        ],
        day=3, audio="amb_sehir_kapisi",
    ))

    # ------------------------------------------------ S12 / S13 → S14b
    s12 = by[S12]
    geri = _find(s12, "c12_geri")
    geri["text"] = ("Hiçbir şeye dokunmadan ambardan geri çekil ve ambarın yan kapısından sıyrıl: kapının ardındaki dar geçit "
                    "mahzene iniyor ve muhafız kapısını atlıyor.")
    geri["next_scene_id"] = S14B
    geri["set_flags"] = list(dict.fromkeys(geri["set_flags"] + ["yan_gecit_kullanildi"]))
    geri["response_dialogue"] = lines(
        (N_, "Ambarın yan kapısı, kasaların arkasında yarı gizli: eski bir hizmetkâr kapısı, yalnızca tek bir yöne açılıyor."),
        (N_, "Müritler ve muhafızlar birbirine bakarken sen duvarın gölgesinde eriyorsun; arkandaki kasaların gürültüsü, sana duyulmamış bir uyarı gibi."),
    )
    s13 = by[S13]
    gg = _find(s13, "c13_gizli_gecit")
    gg["text"] = ("Lonca muhafızının dikkatini dağıtıp yan geçitten in ve mahzen kapısını atla: kaygan basamaklar seni düşürebilir, "
                  "ama eski hizmetkâr yoluna girersen kimse seni görmez.")
    for o in gg["dice_outcomes"].values():
        o["next_scene_id"] = S14B
        _add_flag(o, "yan_gecit_kullanildi")

    s14 = by[S14]
    scenes.insert(scenes.index(s14) + 1, new_scene(
        S14B, "Yan Geçit", "lonca_mahzeni_yolu",
        [
            N("Merdivenin yanındaki nemli duvarın ardında, hizmetkârların eskiden kullandığı dar bir yan geçit açılıyor. Meşale yok; yalnızca "
              "duvarın nemini izleyen parmakların yolu var."),
            V("Kendi Sesin", "Burası resmî bir yol değil. Ama arşive giden her resmî yolun bir kaçak kardeşi var."),
            N("Geçit boyunca duvarlarda kandil nişleri, her birinde tükenmiş bir mum ve bir kemik parçası. Sonunda, arşivin yan duvarında bir "
              "ahşap kapı: üç kilit yok, yalnızca bir ip."),
        ],
        [
            choice("c14b_nisleri_oku", "Duvardaki kandil nişlerinin altındaki kazıları oku.", S15, stay=True, resp=[
                (N_, "Her nişin altına bir ad kazınmış; hepsi aynı elin yazısı. Adların arasında bir boşluk: tam otuz altıncı niş, mumsuz."),
                (N_, "Nişin içinde kuru bir kemik parçası ve kazınmış tek bir hece: 'Dön.' Mum yok; hece, yanıyormuş gibi sıcak."),
            ]),
            dice("c14b_nisleri_topla",
                 "Nişlerdeki kemik parçalarını topla: bazıları tuzak mekanizmasına bağlı olabilir, ama bazıları Kefe'nin bıraktığı iyilikler.",
                 S15, "trap",
                 [
                     ("Bir kemik parçası çekilince duvardan bir şiş fırlıyor; kolunu yarıyor.", {"health": -10}, []),
                     ("Parçalar çürümüş ve değersiz; elin boş.", {}, []),
                     ("Bir nişte unutulmuş birkaç bakır: on altın.", {"gold": 10}, []),
                     ("Kefe'nin bıraktığı mühürlü bir kese: on beş altın ve şifa merhemi.", {"gold": 15}, [], ["sifa_merhemi"]),
                     ("Nişin gizli gözünde bir panzehir ve yirmi beş altın: yüz yıldır kimse açmamış.", {"gold": 25}, [], ["panzehir"]),
                 ]),
            dice("c14b_ipi_cek",
                 "Arşivin yan kapısındaki ipi dikkatle çek: ip bir çana bağlıysa muhafızlar duyar, ama kapı sessiz açılırsa arşive kimse bilmeden girersin.",
                 S15, "stealth",
                 [
                     ("İp bir çana bağlıymış; çan çalıyor ve bir muhafız yüzüne sert bir tokat atıyor.", {"health": -8}, []),
                     ("İp koparak elinde kalıyor; kapıyı omzunla zorla açıyorsun.", {"thirst": -3}, []),
                     ("Kapı sessizce açılıyor; arşivin tozlu havası yüzüne vuruyor.", {}, []),
                     ("Kapı açılırken arkasında bir parça kuru ekmek ve su buluyorsun.", {"hunger": 10, "thirst": 8}, []),
                     ("Kapının ardındaki rafta bir kese ve dolu bir su tulumu: on beş altın ve su matarası.", {"gold": 15}, [], ["su_matarasi"]),
                 ]),
            choice("c14b_devam", "Yan kapıdan geçip Gizli Arşiv'e gir.", S15, flags=["yan_gecitten_arsive_girildi"]),
        ],
        day=3, audio="amb_mahzen_damla",
    ))

    # ------------------------------------------------ S17: Lenor'un arşiv geçidi
    s17 = by[S17]
    s17["choices"].insert(0, choice(
        "c17_lenor_gecidi",
        "Lenor'un söylediği kitap rafını bul: boş defteri çek, kuyu yolunu aç ve mahzen tuzaklarının altından geç.",
        S18, flags=["lenor_gecidi_kullanildi"], req=["lenor_arsiv_gecidi"],
        resp=[
            (N_, "Boş defter, Lenor'un söylediği yerde. Çekiyorsun; raf yana kayıyor ve arkasından kuyu gibi dar, soğuk bir yol açılıyor."),
            ("Lenor", "(hatıra) Ben kullanmadım. Kullanırsan görmedim."),
            (N_, "Yolun sonunda Vael'in gizli odasının alt kapağı: tuzaklar, tavanda yankılanan bir hışırtıdan başka bir şey değil."),
        ]))

    # ------------------------------------------------ S19: harita kestirmesi + yoldaş kaçışları
    s19 = by[S19]
    s19["choices"].insert(0, choice(
        "c19_harita_kestirme",
        "Vael'in verdiği tünel haritasını çıkar: salonun altından geçen servis merdivenini kullan ve yanan sokakları atlayıp doğrudan kanalizasyona in.",
        S21, stats={"health": -2}, flags=["harita_kestirmesi_kullanildi"], req=["vael_tunel_haritasi_alindi"],
        resp=[
            (N_, "Harita, salonun altından geçen eski bir servis merdivenini gösteriyor. Yanan halıların altında, duvar kemiğine gömülü bir kapak."),
            (N_, "Kapak ardında soğuk bir nefes: tünelin başlangıcı. Sokaklar yanarken sen altından geçiyorsun; şehir senin üstünde bir kızıl gök."),
        ]))
    pip = _find(s19, "c19_pip_yol")
    pip["next_scene_id"] = S20B
    marn = _find(s19, "c19_marn_hesap")
    marn["next_scene_id"] = S20C

    s20 = by[S20]
    scenes.insert(scenes.index(s20) + 1, new_scene(
        S20B, "Çatı Kaçışı", "yanan_sokaklar",
        [
            N("Pip'in peşinden bir saçak oluğuna tırmanıyorsun; kiremitler ayağının altında ısınmış, her adımda bir yangın gibi çıtırdıyor. "
              "Aşağıda şehir kızıl bir nehir gibi akıyor, yukarıda gece kapkara."),
            V("Pip", "Aşağıya bakma! Çatı, hırsızın tapınağıdır; yukarı bak, tehlikeler aşağıda."),
            N("Çatılar arasındaki boşlukları tek tek atlıyorsunuz. Uzakta, bir çan kulesinin tepesinde Müritlerin gri feneri bir göz gibi "
              "kıpırdıyor; ama çatıların üstünde kimse sizi aramıyor."),
        ],
        [
            choice("c20b_pip_cati", "Pip'e çatılarda neden hiç kaybolmadığını sor.", S21, stay=True, resp=[
                ("Pip", "Annem 'yukarı bak' derdi. Aşağıdakiler hep birbirinin ayağına basar; yukarıda yalnızca rüzgâr ve kedi var."),
                ("Pip", "Bir kere düştüm, sonra bir daha düşmemeyi öğrendim. Düşmek de bir öğretmen."),
            ]),
            choice("c20b_sehre_bak", "Yanan şehre yukarıdan bak.", S21, stay=True, resp=[
                (N_, "Şehir, bir haritadan çok bir yara gibi: sokaklar kızıl çizgiler, meydanlar kor kesilmiş yuvarlaklar. Lonca Salonu'nun çatısı çökmek üzere."),
                (N_, "Kaçanların çoğu tek yöne akıyor: kuzeydeki kapıya. Senin yolun ise güneyde, çatıların bittiği yerde."),
            ]),
            dice("c20b_kiremit",
                 "Pip'in işaret ettiği kiremit yamacında atla: kiremit kayarsa düşersin, ama doğru ritmi yakalarsan sokakların üstünden süzülürsün.",
                 S21, "stealth",
                 [
                     ("Kiremit ayağının altında kayıyor; saçaktan yuvarlanıp çamurlu bir çatı arasına çakılıyorsun.", {"health": -12}, []),
                     ("Atlayış yarım kalıyor; tırnaklarını kiremide geçirip güçlükle tırmanıyorsun.", {"thirst": -3}, []),
                     ("Ritim tutuyor; çatılar boyunca sorunsuz ilerliyorsun.", {}, []),
                     ("Bir çatı odasında unutulmuş bir çıkın: on beş altın ve bir su tulumu.", {"gold": 15}, [], ["su_matarasi"]),
                     ("Çatıda saklanmış bir hırsız deposu: yirmi beş altın ve şifa merhemi. Pip: 'Bu benimdi, ama sana bırakıyorum.'", {"gold": 25}, [], ["sifa_merhemi"]),
                 ]),
            choice("c20b_in", "Çatıdan inip kanalizasyon girişine yürü.", S21, flags=["cati_kacisi_yapildi"]),
        ],
        day=3, audio="amb_yangin",
    ))
    scenes.insert(scenes.index(by[S20]) + 2, new_scene(
        S20C, "Tuzak Kaçışı", "yanan_sokaklar",
        [
            N("Marn'ın işaretlediği ara sokak, ilk bakışta çıkmaz. Ama duvarın dibinde Müritlerin gerdiği ince kemik telleri, ağ gibi örülmüş; "
              "her tel bir çana bağlı."),
            V("Marn", "Telleri yedi adımda bir gevşek bırakmışlar; tam ortalarından geçeceğiz. Ben sayıyorum, sen yürü."),
            N("Marn'ın parmağı havada ritim tutuyor; sen onun sayısına göre adım atıyorsun. Telin biri çanı sallıyor, ama çan susuyor. "
              "Şehrin gürültüsü uzaklarda, burası sayıların sessiz dünyası."),
        ],
        [
            choice("c20c_marn_say", "Marn'a hesabını sor.", S21, stay=True, resp=[
                ("Marn", "Her yedi adımda bir gevşeklik. Ama ağın kendisi sayıya uyuyor, sanki onu bir hesapçı kurmuş."),
                ("Marn", "Bu bir tuzak değil, bir bulmaca. Bulmacayı kuran, çözmemizi istemiş."),
            ]),
            choice("c20c_telleri_dinle", "Kemik tellerin çıkardığı sesi dinle.", S21, stay=True, resp=[
                (N_, "Teller rüzgârda bir akor gibi titreşiyor; her teli çalan yedi saniyede bir bir ad fısıldıyor."),
                (N_, "Adlar tanıdık değil; ama dördüncü ad, bir an için, senin adınmış gibi kulağında çınlıyor."),
            ]),
            dice("c20c_tuzak_boz",
                 "Marn'ın işaret ettiği gevşek teli kes: tel bir çana bağlıysa alarm çalar, ama doğru kesersen Müritlerin tuzağı sana hizmet eder.",
                 S21, "trap",
                 [
                     ("Tel kesilirken çan çalıyor; Müritlerin sesi sokakta yankılanıyor ve bir kemik ok omzuna saplanıyor.", {"health": -12}, []),
                     ("Tel yanlış çıkıyor; sessizce geri çekilip başka yol arıyorsun.", {"thirst": -3}, []),
                     ("Tel sessizce kesiliyor; ağ arkanda gevşiyor.", {}, []),
                     ("Telin ucunda bir Mürit kesesi: on beş altın ve kuru et.", {"gold": 15}, [], ["kurutulmus_et"]),
                     ("Ağın merkezinde bir Mürit sandığı: yirmi beş altın ve mühürlü bir panzehir.", {"gold": 25}, [], ["panzehir"]),
                 ]),
            choice("c20c_in", "Ağın ardındaki dar sokaktan kanalizasyon girişine yürü.", S21, flags=["tuzak_kacisi_yapildi"]),
        ],
        day=3, audio="amb_yangin",
    ))

    # ------------------------------------------------ S22: Bram'ın şifresi
    s22 = by[S22]
    s22["choices"].insert(0, choice(
        "c22_sifre_kullan",
        "Bram'ın verdiği şifreyi fısılda: 'Kefe geçti, kapı kaldı.' Tünelin ortasındaki kuru odanın gizli kapısı açılsın.",
        S23, flags=["tunel_sifresi_kullanildi"], req=["bram_tunel_sifresi"], grant=["kurutulmus_et"],
        resp=[
            (N_, "Şifreyi fısıldadığında duvardaki kemik oyuk bir iç çekişle yana kayıyor; ardında yedi yıldır kimsenin dokunmadığı bir erzak köşesi."),
            ("Bram", "(hatıra) Kapının arkası boş değil, ama ölü de değil."),
        ]))

    # ------------------------------------------------ Gün 3 açlık dengesi (dolgu satıcı yok)
    s23 = by[S23]
    s23["choices"].insert(0, choice(
        "c23_tayin_cuvali",
        "Kuru odanın köşesindeki unutulmuş kervan tayın çuvalını aç: kuru ekmek, tuzlu peynir ve bir testi su; ateşin başında yiyip dinlen.",
        "d3_s24_orman_siniri_yolu", stats={"hunger": 16, "thirst": 6}, flags=["tunelde_dinlenildi", "tunelde_tayin_yenildi"],
        resp=[
            (N_, "Çuvalın ağzındaki ip kendiliğinden çözülüyor: içinde kuru ekmek, tuzlu peynir ve mühürlü bir testi. Üstünde kemik tozuyla çizilmiş küçük bir terazi var."),
            (N_, "Bir kervan için ayrılmış bir tayın bu; sahibi dönmemiş. Ateşin başında yarısını yiyip yarısını yarına saklıyorsun."),
        ]))
    shares = {"c23_darya": 14, "c23_pip": 14, "c23_marn": 12}
    for cid, h in shares.items():
        c = _find(s23, cid)
        c["stat_changes"]["hunger"] = h
        if "erzağını seninle paylaşıyor" not in c["text"]:
            c["text"] = c["text"].rstrip() + " (Yoldaş ateşin başında erzağını seninle paylaşıyor.)"

    # ------------------------------------------------ NPC sohbetleri
    for key, chats in CHAT.items():
        scene = next(s for s in scenes if s["id"][3:6] == key and not s["id"][5:6].isalpha())
        nxt = _main_next(scene)
        added = []
        for item in chats:
            cid, text, ls, flags = item[:4]
            req = item[4] if len(item) > 4 else []
            added.append(choice(cid, text, nxt, flags=flags, req=req, resp=ls, stay=True))
        scene["choices"][0:0] = added
    _find(by[S15], "c15_lenor_kim")["stat_changes"]["hunger"] = 12
    trim_gold(chapter)
    return chapter
