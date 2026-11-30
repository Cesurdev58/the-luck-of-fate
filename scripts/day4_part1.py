# -*- coding: utf-8 -*-
"""4. Gün — Perde I (S01–S04) ve Rota A: Kök Sığınağı (S05–S10)."""
from day4_kit import C, R, N, V, scene

S01 = "d4_s01_fisilti_korusu"
S02, S03, S04 = "d4_s02_eski_kamp_izi", "d4_s03_koru_rehberi", "d4_s04_hafiza_ayrimi"
S05, S06, S07, S08, S09, S10 = ("d4_s05_olu_mese", "d4_s06_miranin_esyalari", "d4_s07_miranin_suretinde",
                                 "d4_s08_kok_gecidi", "d4_s09_kilitli_kutu", "d4_s10_kurbanlar_listesi")
S11 = "d4_s11_konvoy_izi"
S17 = "d4_s17_spor_batagi"

scenes = []

# ------------------------------------------------------------------ S01
scenes.append(scene(
    "d4_s01_fisilti_korusu", "Fısıldayan Ağaçlar", "fisilti_korusu_ici", None, "amb_orman_fisilti",
    [
        N("Sınır kazıklarını arkanda bırakıyorsun ve ormanın ağzı seni yutuyor. Ağaçlar yukarıda birbirine kenetlenmiş; gün ışığı yaprakların arasından süzülüp yeşil, ağır bir sisle yere iniyor. Burada rüzgâr esmiyor. Ağaçların kendisi konuşuyor."),
        N("Fısıltı her yolcuya kendi kaybettiği kişinin sesiyle sesleniyor. Sana bir kadın sesi sesleniyor: eski, yorgun, tanıdık. Adını söylemiyor; yalnızca 'geç kaldın' diyor. Avucundaki Kader Zarı fısıltıyla birlikte ısınıyor, sanki seslere cevap veriyor."),
        V("Kendi Sesin", "Dördüncü gün. Burada gözlerine değil kulaklarına güvenme. Duyduğun her şey, daha önce duyduğun bir şeyin yankısı."),
    ],
    [
        C("c01_tilsimi_sik", "Fısıltı Tılsımı'nı avucunda sıkıca tut.", S02, flags=["fisilti_koru_berrak"],
          req=["fisilti_tilsimi_alindi"]),
        C("c01_darya_dinle", "Darya'ya bak; çenesindeki izin gerildiğini fark et.", S01,
          flags=["koru_darya_sesi"], req=["yoldas_darya"], stay=True,
          resp=[V("Darya", "Babam konuşuyor. Yirmi yıl önce gömdüğüm babam. Sesi bile aynı, kuru, sabırsız."),
                V("Darya", "Cevap vermeyeceğim. Duymuş gibi yapmak, ona inanmak olur. Sen de yapma.")]),
        C("c01_pip_dinle", "Pip'in omuzlarının kasıldığını gör; ona doğru eğil.", S01,
          flags=["koru_pip_sesi"], req=["yoldas_pip"], stay=True,
          resp=[V("Pip", "Annem... Annem bana ad takmıştı. Çok önce, ben kendime Pip demeden önce."),
                V("Pip", "Sorma. Ben de söylemem. Yalnız yürü işte, ormanın çağırdığı yere değil.")]),
        C("c01_marn_dinle", "Marn'ın defterini sıkı sıkı tuttuğunu gör; ne duyduğunu sor.", S01,
          flags=["koru_marn_sesi"], req=["yoldas_marn"], stay=True,
          resp=[V("Marn", "Rakamlar. Kayıp sayılar. Her biri benim borçlu olduğum, kapatamadığım bir hesap."),
                V("Marn", "Gülünç: orman bana eksik bakiyemi okuyor. Dinlemek zorunda değilim; yine de dinliyorum.")]),
        C("c01_ilerle", "Seslere kulak asma; patikayı izle.", S02, stats={"thirst": -2}),
    ], hub=False))

# ------------------------------------------------------------------ S02
scenes.append(scene(
    S02, "Sönmüş Kamp", "koru_eski_kamp", None, "amb_orman_yol",
    [
        N("Patikanın bir kıvrımında sönmüş ama hâlâ ılık bir kamp ateşi var. Külün üstünde kararmış bir tencere, yanında içinden su damlayan bir deri tulum. Birisi buradan saatler önce kalkmış, aceleyle."),
        N("Ateşin yanındaki meşenin gövdesine, bıçakla kazınmış bir daire var: otuz altı yüzlü bir zarın düz çizimi, bir yüzü eğri çizilmiş. Dairenin altında aynı keskin, eğik el yazısıyla tek satır: 'İkinci kez aynı hatayı yapma.'"),
        N("Yazının şekli tanıdık. Hem de çok."),
    ],
    [
        C("c02_gunlukle_karsilastir", "Kule Günlüğü'nü çıkar ve satırı kendi yazınla karşılaştır.", S03,
          flags=["koru_yazi_eslesti"], req=["kule_gunlugu_bulundu"], stats={"fate_tokens": 1}),
        R("c02_kabugu_oku", "Kabuğa kazınmış çemberin çizgilerini parmaklarınla izle.", S03, [
            ("Çizgiler parmağını kesiyor; kabuktan sızan öz gözüne kaçıyor, bir an her şey bulanıyor.", {"health": -6}, []),
            ("Çemberin yarısını anlayabiliyorsun; gerisi kabuğun altında kayboluyor.", {"hunger": -3}, []),
            ("Çemberin her çizgisinin bir kararı temsil ettiğini fark ediyorsun: kazıyan kişi aynı yolu birden fazla kez denemiş.", {}, ["koru_dongu_ipucu"]),
            ("Çember bir harita: otuz altı çizgi, otuz altı geri dönüş. En derin kesik, 'sağ' tarafı gösteriyor.", {}, ["koru_dongu_ipucu", "koru_cember_haritasi"]),
            ("Çizgiler gözünün önünde yerini buluyor: bu bir uyarı değil, bir sayım. Altı çentik, bir boşluk. Zar avucunda nabız gibi atıyor.", {"fate_tokens": 1}, ["koru_dongu_ipucu", "koru_cember_haritasi", "koru_cember_cozuldu"]),
        ], "lore"),
        C("c02_kulu_karistir", "Sönmüş ateşin külünü sopayla karıştır.", S03,
          flags=["koru_kul_karistirildi"], grant=["kurutulmus_et"]),
        C("c02_gec", "Yazıya bakmadan patikayı izle.", S03),
    ], hub=False))

# ------------------------------------------------------------------ S03
scenes.append(scene(
    S03, "Kör Ozan Elden", "koru_rehber_kulubesi", "kor_ozan_elden", "amb_orman_fisilti",
    [
        N("Patika bir açıklığa varıyor. Dev bir meşenin kökleri arasına kurulmuş basit bir sığınak; çatısı yaprak, duvarı kabuk. Kapıda, gözlerini bezle bağlamış yaşlı bir adam oturuyor; kucağında tek telli bir kemik lavta. Başını sana çeviriyor, bezli gözleri tam yüzüne bakıyor."),
        V("Elden", "Ayak seslerin iki sıra, yabancı. Biri senin; öbürü senden önce buradan geçmiş. Aynı yürüyüş. Aynı korku."),
        N("Kör Ozan Elden. Korunun şarkısını tutan son kişi. Ormanın gözü olmayanlara konuştuğunu söylüyor; gözü olanlar yalnızca kendi seslerini duyar, diyor."),
        V("Elden", "Otur. Fısıltı seni aramadan ben soruları kısaltayım: ne öğrenmek istiyorsun, yolcu?"),
    ],
    [
        C("c03_hafiza_mezarligi", "Ormanın neden bu kadar çok fısıldadığını sor.", S03, flags=["elden_koru_sirri"], stay=True,
          resp=[V("Elden", "Taş silmek ister, ağaç saklar. Taş'ın bir insandan aldığı her hatıra, bu köklerde bir damla reçine olur."),
                V("Elden", "Buna hafıza mezarlığı derler. Yanlış: mezar kapanır. Bu orman kapanmaz.")]),
        C("c03_mira_sor", "Burada çatlak yüzlü bir kadının geçip geçmediğini sor.", S03, flags=["elden_mira_sorusu"], stay=True,
          resp=[V("Elden", "Geçti. Haftalar önce. Adımları senin adımlarınla aynı ritimde. Benden köklerin altındaki sığınağı sordu, sonra bir ses duydu ve koştu."),
                V("Elden", "Peşinden giden çok kişi oldu; dönen azdı. Ama bu orman her gelene aynı yolu iki kez gösterir: bir sağ, bir sol. Seçim sana kalır.")]),
        C("c03_su_ver", "Matarandaki suyu ona uzat.", S03, flags=["elden_dostu"], consume=["su_matarasi"], items=["su_matarasi"], stay=True,
          resp=[V("Elden", "Su. Orman yağmur verir ama içmesini bilmez. Teşekkür ederim, yolcu.")]),
        C("c03_maskeyi_goster", "Taş Maske'yi çıkarıp önüne tut.", S03, flags=["elden_maske_gordu"], req=["kule_maskesi_bulundu"], stay=True,
          resp=[V("Elden", "Parmaklarımın altında bir yüz: dört yıl önce yazdığım bir şarkıdaki yüz. Çatlak yanağı soldan sağa iniyor, değil mi?"),
                V("Elden", "Bu yüzü tanıyorum. Bu yüz senin değil, ama senin gibi. Taş'ın sileceği tek yüz o.")]),
        C("c03_koru_ikrami", "Elden'in uzattığı ağaç özü suyunu ve kuru meyveyi al.", S03, flags=["elden_ikram_alindi"], forbid=["elden_ikram_alindi"],
          stats={"thirst": 18, "hunger": 8}, stay=True,
          resp=[V("Elden", "Köklerin suyu, dalların meyvesi. Orman bu kadarını esirger; fazlasını isteme.")]),
        C("c03_devam", "Teşekkür et ve rotanı sor.", S04),
    ], hub=True))

# ------------------------------------------------------------------ S04
scenes.append(scene(
    S04, "Hafızanın Ayrımı", "koru_yol_ayrimi", "kor_ozan_elden", "amb_orman_yol",
    [
        N("Elden lavtasını tıngırdatıyor; tek telden çıkan ses ormanın içine doğru iki ayrı yöne yayılıyor. Açıklığın sonunda patika ikiye ayrılıyor: sağda köklerin arasından kıvrılıp aşağı inen karanlık bir geçit, solda ise ağaçların arasında zincir ve tekerlek izleri."),
        V("Elden", "Sağdaki: Kök Sığınağı. Çatlak yüzlü kadının geceyi geçirdiği yer; geride bıraktıkları hâlâ orada. Soldaki: Kül Müritleri'nin kafilesi. Kervan Kavşağı'ndan kaçan sivilleri Manastır'a götürüyorlar."),
        V("Elden", "İkisini birden yapamazsın. Gün yetmez, orman izin vermez. Ama iki yol da aynı kapıya varır: Fısıltı Korusu'nun öbür ucuna. Hangisini yürüyeceğine kendin karar ver."),
    ],
    [
        C("c04_kok_siginagi", "Kök Sığınağı'na inen geçide gir.", S05, flags=["rota_kok_siginagi"], forbid=["rota_konvoy"]),
        C("c04_konvoy", "Zincir ve tekerlek izlerini takip et.", S11, flags=["rota_konvoy"], forbid=["rota_kok_siginagi"]),
    ], hub=True))

# ------------------------------------------------------------------ ROTA A: S05–S10
scenes.append(scene(
    S05, "Ölü Meşe", "olu_mese_magarasi", None, "amb_orman_fisilti",
    [
        N("Dev bir meşe, kökünden çatlamış, yıllar önce yıldırım yemiş gibi ortasından yarılmış. Gövdenin altında, kök yumaklarının arasında bir mağara ağzı: içeriden hafif bir duman, yanık ot kokusu. Girişin toprağında iki çift ayak izi var."),
        N("Biri ince, küçük, aceleyle basılmış. Öbürü senin botlarının izi; tıpkı birebir. Aynı çizgiler, aynı eski yırtık. Ama sen bu mağaraya daha önce girmedin."),
    ],
    [
        C("c05_izleri_incele", "Eğilip iki çift izi birbirine karşılaştır.", S05, flags=["koru_cift_iz"], stay=True,
          resp=[N("İnce iz içeri girmiş, bir süre durmuş, çıkmış. Senin izinse içeri giriyor ve hiç çıkmıyor. Sanki biri aynı mağaranın içine girip dönmemiş."),
                V("Kendi Sesin", "Bir önceki sen. Burada kalmış. Neden?")]),
        C("c05_gir", "Köklerin arasından mağaraya gir.", S06),
    ], hub=False))

scenes.append(scene(
    S06, "Mira'nın Eşyaları", "kok_siginagi_ic", None, "amb_orman_fisilti",
    [
        N("Mağara beklediğinden geniş: kök yumaklarının tavanı, yerde kuru yapraktan bir yatak, kenarda tek mumluk bir çıra. Bir kadın haftalarca burada saklanmış: kuru ekmek kabukları, kanlı bir bez, yarım kalmış bir harita. Hepsi dikkatle, biri bir an sonra dönecekmiş gibi düzenlenmiş."),
        N("Haritanın ortasında, kömürle çizilmiş siyah, uzun bir kule: Siyah Kule. Çizim titrek; çizen elin korktuğu belli. Kulenin dibinde küçük, düzgün harflerle yazılmış tek ad: 'Mira'."),
    ],
    [
        C("c06_haritayi_incele", "Yarım haritaya yaklaşıp çizgileri takip et.", S06, flags=["mira_haritasi_incelendi"], stay=True,
          resp=[N("Harita Fısıltı Korusu'nu ve ötesindeki dağ geçidini gösteriyor. Geçidin üstünde dumanlı bir yapı çizilmiş: Kül Manastırı. Altına, kömürle, aceleyle: 'Arşiv burada. Kuleye giden yol buranın altından.'")]),
        C("c06_yatagi_incele", "Yaprak yatağın yanındaki kanlı beze dokun.", S06, flags=["mira_yarasi_goruldu"], stay=True,
          resp=[N("Bez hâlâ ıslak. Kan değil; kan ve çam reçinesi karışımı. Mira yaralı, ama iyileşmeye uğraşıyor. Geçen kişi kaçmıyordu, hazırlanıyordu.")]),
        C("c06_gunluk_esle", "Kule Günlüğü'nün son sayfasını çıkarıp çizimle karşılaştır.", S06, flags=["mira_gunluk_eslesti"], req=["kule_gunlugu_bulundu"], stay=True,
          resp=[N("Kule çizimindeki her pencere, günlüğün son sayfasındaki karalamayla birebir. Aynı el değil; ama aynı korku, aynı baskı."),
                V("Kendi Sesin", "İkiniz de aynı kuleyi çizmişsiniz. Ayrı ayrı. Aynı kâbus.")]),
        C("c06_devam", "Mağaranın derinine ilerle.", S07),
    ], hub=False))

scenes.append(scene(
    S07, "Suret", "koru_sanri", "mira_sanrisi", "amb_ruya_fisilti",
    [
        N("Mağaranın ucunda bir boşluk, kökler arasından süzülen soluk yeşil bir ışık. Işığın ortasında bir kadın duruyor: sana benzeyen bir yüz, çatlak yanağı soldan sağa iniyor. Mira. Yüzünde ne korku ne öfke; yalnızca bitkinlik."),
        V("Mira", "Geldin. Geç kaldın, ama geldin. Zar'ı ver, ben taşıyayım. Bu yük sana fazla. Her seferinde fazla geldi."),
        N("Elini uzatıyor. Elinin üstünde de aynı çatlak çizgi var. Ama gölgesi yerde yok. Hiçbir gölgesi yok."),
    ],
    [
        C("c07_maske_boz", "Taş Maske'yi Mira'nın yüzüne tut.", S08, flags=["sanri_asildi", "mira_koru_notu"],
          req=["kule_maskesi_bulundu"], stats={"fate_tokens": 1}),
        C("c07_tilsim_boz", "Fısıltı Tılsımı'nı Mira'nın gölgesiz ayaklarına doğru tut.", S08,
          flags=["sanri_asildi", "mira_koru_notu"], req=["fisilti_tilsimi_alindi"], stats={"fate_tokens": 1}),
        C("c07_run_boz", "Rünleri oku: gölgesi olmayan bir yüzün adını bul.", S08, flags=["sanri_asildi", "mira_koru_notu"],
          skills=["irfan_run_okuyucu"], stats={"fate_tokens": 1}),
        R("c07_sozlerini_oku", "Sanrının dudaklarının kıpırdayışına dikkatle bak.", S08, [
            ("Sözler kafanda yankılanıyor, her biri farklı bir sesle. Dizlerinin bağı çözülüyor, yere çöküyorsun.", {"health": -12, "fate_tokens": -1}, ["zar_sanriya_uzatildi"]),
            ("Sanrı seni bir an yanılttı; Zar avucundan kayıyor, son anda yakalıyorsun.", {"health": -5}, []),
            ("Ağzının her söze değil, boşluğa kıpırdadığını fark ediyorsun. Geri çekiliyorsun.", {}, ["sanri_asildi"]),
            ("Gölgesiz ayakların ve nefessiz göğsün seni uyarıyor. Sanrı dağılıyor.", {}, ["sanri_asildi", "mira_koru_notu"]),
            ("Sanrının ağzındaki sözün yankı olduğunu çözüyorsun: kendi sesin, ters söylenmiş. Işık sönüyor; yerde kâğıda sarılı bir not kalıyor.", {"fate_tokens": 1}, ["sanri_asildi", "mira_koru_notu"]),
        ], "lore"),
        C("c07_zari_uzat", "Kader Zarı'nı sanrının eline doğru uzat.", S08, stats={"health": -15, "fate_tokens": -1},
          flags=["zar_sanriya_uzatildi"]),
    ], hub=False))

scenes.append(scene(
    S08, "Kök Geçidi", "kok_siginagi_ic", "mira_sanrisi", "amb_orman_fisilti",
    [
        N("Işık söndüğünde mağaranın derininde bir kapı açılıyor; kökler kendiliğinden ayrılıyor. Yerde Mira'nın bıraktığı gerçek not: kanla yazılmış tek paragraf. 'Kuleye köprüden girme. Manastırın altındaki Arşiv'den geç. Orada kemiklerin sayısı yazıyor. Ve bir şey daha: biz bunu daha önce de yaptık.'"),
        N("Mira'nın notunun altında, cebinden düşmüş küçük bir kemik parçası var; ama hemen toz oluyor, sanki parça kendi gerçekliğinden utanmış gibi."),
    ],
    [
        C("c08_notu_oku", "Notu bir kez daha, yavaşça oku.", S08, flags=["mira_notu_okundu"], stay=True,
          resp=[N("'Biz bunu daha önce de yaptık.' Çoğul. Sen ve Mira, yoksa sen ve bir önceki sen? Elin titriyor, ama zar avucunda sakin atıyor.")]),
        C("c08_kok_su", "Köklerin arasından sızan suyu avuçla.", S08, flags=["kok_suyu_icildi"], forbid=["kok_suyu_icildi"], stats={"thirst": 18}, stay=True,
          resp=[N("Su tatlı, soğuk. Dilinde hafif bir yeşil tat bırakıyor: yağmurdan değil, köklerin içinden süzülmüş.")]),
        C("c08_kutuya_git", "Mağaranın dibindeki kilitli kutuya ilerle.", S09),
    ], hub=False))

scenes.append(scene(
    S09, "Kilitli Kutu", "kok_kilitli_kutu", None, "amb_orman_fisilti",
    [
        N("Mağaranın en dibinde, köklerin arasına gömülü bir demir sandık. Kapağı kilitli; kilit çok eski, kabuk bağlamış. Sandığın üstünde bir çentik dizisi: otuz altı küçük kesik, her biri bir parmak boyunda."),
        N("Kutunun içinde bir şey kıpırdıyor: hafif, kâğıt hışırtısı. Kilitle uğraşmak için bir yol bulmalısın; ya da sandığı terk edebilirsin."),
    ],
    [
        C("c09_maymuncuk", "Maymuncuk Yadigârı'yla kilidin dişlerini yokla.", S10, flags=["kutu_acildi", "kutu_maymuncukla_acildi"],
          unlocks=["lockpick"], grant=["fisilti_tilsimi"]),
        R("c09_kilidi_zorla", "Bir çubukla kilidin yuvasını zorla.", S10, [
            ("Kilit açılırken pimin ucu avucunu deliyor; sandığın içinden küf ve kâğıt kokusu yükseliyor.", {"health": -10}, ["kutu_acildi", "kutu_yaralandi"]),
            ("Kilit teslim olmuyor; çubuk kırılıyor. Elinde yalnızca yarım bir parça kalıyor.", {"hunger": -3}, []),
            ("Kilit açılıyor, ama sandığın içindeki şeylerin çoğu çürümüş.", {}, ["kutu_acildi"]),
            ("Kilit tek hamlede veriyor. İçeride düzgün istiflenmiş kâğıtlar ve küçük bir tılsım.", {}, ["kutu_acildi"], ["fisilti_tilsimi"]),
            ("Kilit sanki seni bekliyormuş gibi kendiliğinden çözülüyor. İçeride bir liste, bir tılsım ve mühürlü bir kese.", {"gold": 15}, ["kutu_acildi", "kutu_kese_bulundu"], ["fisilti_tilsimi"]),
        ], "stealth"),
        C("c09_birak", "Sandığı olduğu gibi bırak.", S10, flags=["kutu_birakildi"]),
    ], hub=False))

scenes.append(scene(
    S10, "Kurbanlar Listesi", "kok_siginagi_ic", None, "amb_arsiv_sessizlik",
    [
        N("Mağaranın karanlığında bir köşe: Mira'nın bıraktığı son şey. Kâğıt yığınları, küllenmiş bir mum, bir kalem. Burası sığınak değil, bir çalışma odası. Yığının tepesindeki sayfada tek satır var: 'İlk kurbanlar. Taş'ın ilk otuz altısı.'"),
    ],
    [
        C("c10_listeyi_oku", "Kutudan çıkan listeyi baştan sona oku.", S10, flags=["sevra_kardes_gercegi", "kurbanlar_listesi_okundu"],
          req=["kutu_acildi"], stay=True,
          resp=[N("Otuz altı isim, otuz altı mürekkep; Taş'ın son yüzyıldaki kurbanları. Yedinci satırda bir ad dikkatini çekiyor: Sevra'nın kız kardeşi; yedi yıl önce Kefe'den ayrılıp şehrin altındaki kuyuya inen rahibe. Adının yanında küçük, titrek bir not: 'Kendi isteğiyle gitti. Ama sevmedi.'"),
                V("Kendi Sesin", "Sevra bunu biliyor mu? Bilmiyorsa söylemek zorundasın. Biliyorsa bunu yıllardır taşıyor.")]),
        C("c10_cik", "Mağaradan çık ve patikaya dön.", S17, flags=["kok_siginagindan_cikildi"]),
    ], hub=True))
