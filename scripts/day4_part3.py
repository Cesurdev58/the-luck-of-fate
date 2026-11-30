# -*- coding: utf-8 -*-
"""4. Gün — Yoldaş sınavı (S19), kriz (S20–S21), Dağ Geçidi'ne çıkış (S22–S26)."""
from day4_kit import C, R, N, V, scene

S19D, S19P, S19M, S19Y = ("d4_s19_darya_eski_birlik", "d4_s19b_pip_calinti", "d4_s19c_marn_raporu",
                          "d4_s19d_yalniz_gece")
S20, S21, S22, S23, S24, S25, S26 = ("d4_s20_kemik_kokleri", "d4_s21_kokun_bedeli", "d4_s22_koru_biter",
                                      "d4_s23_elden_veda", "d4_s24_manastirin_golgesi",
                                      "d4_s25_dag_gecidi_yolu", "d4_s26_gun4_sonu")
NEXT_DAY = "d5_s01_kul_yamaci"

scenes = []

# ------------------------------------------------------------------ S19 yoldaş sınavları
scenes.append(scene(
    S19D, "Eski Birlik", "koru_kamp_gecesi", "yoldas_darya", "amb_ates_citirtisi",
    [
        N("Darya'nın yüzü ateşin ışığında taş gibi. Elinde bileği kadar kalın bir kemer tokası; üstünde mühür: eski paralı birliğinin işareti. Sporlardan ve konvoydan sonra bu orman ona ne söylediyse, sonunda kemerini çözmüş."),
        V("Darya", "On iki yıl önce Kül Ovası'nda bir köy yandı. Bunu önce emirle yaptık, sonra emri unuttuk. Bir kadın çıkıp bana baktı; gözlerini hâlâ görüyorum."),
        V("Darya", "Bu akşam onu fısıltının içinde duydum. 'Yargıla beni' dedi. Sen yargıla, yolcu. Ya da yanımda dur. Hangisini yaparsan yap, kabul ederim."),
    ],
    [
        C("c19d_dinle", "Sessizce dinle; konuşmasını kesme.", S19D, flags=["darya_hikayesi_dinlendi_koru"], stay=True,
          resp=[V("Darya", "Köyün adı Kül Ovası'nda yoktu artık. Haritadan silinmişti. Bunu benim yerime Taş yapmadı, ben yaptım."),
                V("Darya", "Bir yıl sonra askerliği bıraktım. Kılıcımı korumaya sürdüm. Kefaret ödenmez, ama ağırlığı paylaşılır.")]),
        C("c19d_savun", "Kılıcının korumaya döndüğünü hatırlat; yanında durduğunu söyle.", S20,
          flags=["darya_affedildi", "yoldas_bag_guclu"], stats={"hunger": -2}),
        C("c19d_yargila", "Yaptığının hesabını sormadan yolu paylaşamayacağını söyle.", S20,
          flags=["darya_yargilandi", "darya_ayrildi", "yoldas_kaybedildi"], remove=["yoldas_darya"]),
    ], hub=True))

scenes.append(scene(
    S19P, "Çalıntı", "koru_kamp_gecesi", "yoldas_pip", "amb_ates_citirtisi",
    [
        N("Pip'in parmakları senin çantanın bağında. Fark ettiğinde donuyor; elinde bir kese, senin kesen. Ateşin ışığı gözlerinde yansıyor: korkmuş, utanmış, hâlâ inatçı."),
        V("Pip", "Çalmak değildi. Yani, öyleydi ama... Şehirde bir kız kardeşim var. Hasta. İlaç borcu, Lonca'ya on beş altın."),
        V("Pip", "Seni aldattım. Biliyorum. İstersen kov. Kimseye söylemem, ama şansını yitirdim, doğru."),
    ],
    [
        C("c19p_borcu_sor", "Kız kardeşinin durumunu ayrıntılı sor.", S19P, flags=["pip_kardesi_sorusu"], stay=True,
          resp=[V("Pip", "Adı Fen. Yedi yaşında. Ateşi düşmüyor, doktor tüccarın hayvanlarına bakıyor, bizi dinlemiyor."),
                V("Pip", "Çalışıyorum. Her gün. Ama bu şehirde çocuk çalışmasının fiyatı yok.")]),
        C("c19p_altin_paylas", "Borcunun on beş altınını ver ve hırsızlığı unut.", S20,
          flags=["pip_borcu_kapandi", "pip_guven", "yoldas_bag_guclu"], gold=15, stats={"gold": -15}),
        C("c19p_affet", "Keseni al, ama onu kovmaktan vazgeç.", S20, flags=["pip_affedildi"]),
        C("c19p_kov", "Güveni yitirdin; defol de.", S20, flags=["pip_kovuldu", "yoldas_kaybedildi"], remove=["yoldas_pip"]),
    ], hub=True))

scenes.append(scene(
    S19M, "Raporlar", "koru_kamp_gecesi", "yoldas_marn", "amb_ates_citirtisi",
    [
        N("Marn defterini kapatmış; kapağın üstünde parmak izleri solmuş, mürekkepten parlıyor. Gözlüğünü çıkarıp ateşe bakıyor; bakışları bir tür yenilgi."),
        V("Marn", "Vael'e gönderdiğim raporlar. Her gün iki satır. Nerede olduğunu, ne yaptığını. Borcum vardı; Lonca silsin diye yaptım."),
        V("Marn", "Zarı gördüm. Taş'ın sistemini gördüm. Artık rapor yazmıyorum, yazmayacağım. Güvenirsen kalırım; yoksa yolumuzu ayırırız."),
    ],
    [
        C("c19m_defteri_sor", "Defterdeki bilgilerin neye yaradığını sor.", S19M, flags=["marn_defteri_okundu"], stay=True,
          resp=[V("Marn", "Her satırda kendi adın geçiyor. Hâlâ okuyabiliyorum: Kervan Kavşağı'na girdiğin saat, hangi tezgâha uğradığın."),
                V("Marn", "Hepsini yakacağım. Ama senin onayınla.")]),
        C("c19m_guven", "Raporları yakmasını iste; ona güvendiğini söyle.", S20, flags=["marn_guvenildi", "yoldas_bag_guclu"]),
        C("c19m_ayrilik", "Yollarınızı burada ayırın.", S20, flags=["marn_ayrildi", "yoldas_kaybedildi"], remove=["yoldas_marn"]),
    ], hub=True))

scenes.append(scene(
    S19Y, "Yalnız Gece", "koru_kamp_gecesi", None, "amb_ruya_fisilti",
    [
        N("Ateşin başında yalnızsın. Ormanın sesi kesildi; yalnızca kendi nefesin var. Gölgeler uzuyor, sonra kısalıyor. Birisi seninle konuşuyor: kendi sesinle, kendi ağzından."),
        V("Kendi Sesin", "Yedinci kez. Her seferinde yalnız yürüdün, her seferinde yalnız düştün. Yine mi?"),
        N("Ses ne yalvarıyor ne suçluyor; yalnızca soruyor."),
    ],
    [
        C("c19y_dinle", "Sesi baştan sona dinle.", S19Y, flags=["yalniz_ses_dinlendi"], stay=True,
          resp=[V("Kendi Sesin", "Yalnız yürüyen kimse kimseye hesap vermez. Ama düşenin de kimseye anlatacak sözü kalmaz."),
                V("Kendi Sesin", "Bu seferki farklı olabilir. Ama bunun için bir şeyi farklı yapmalısın.")]),
        C("c19y_cevap", "Sese cevap ver: bu sefer yürüyeceğini söyle.", S20, flags=["yalniz_sinav_gecti"], stats={"fate_tokens": 1}),
        C("c19y_run", "Rünlerle sesin kaynağını oku.", S20, flags=["yalniz_sinav_gecti", "yalniz_run_okudu"],
          skills=["irfan_run_okuyucu"], stats={"fate_tokens": 1}),
    ], hub=True))

# ------------------------------------------------------------------ S20–S21 kriz
scenes.append(scene(
    S20, "Kemik Kökleri", "koru_kemik_kokleri", None, "amb_pusu_sessizlik",
    [
        N("Sabaha doğru zemin sallanıyor. Önündeki toprak çatlıyor ve içinden kemik gibi beyaz, kalın kökler fışkırıyor. Kökler birbirine dolanıp bir gövde oluşturuyor: kafa yerinde yuvarlak bir düğüm, kolları yerine uzun, sivri dallar."),
        N("Koru Bekçisi. Fısıltının kaynağı, hafıza mezarlığının koruyucusu. Her sene biri onu aşmaya çalışmış, çoğu kemik olmuş. Bedeni yürürken ağaçlar eğiliyor; kendi gölgesini bile yutuyor."),
        V("Bekçi", "Adını bırak. Geçmişini bırak. Geçit için bir hatıra ver. Bir tane, yolcu. Sadece bir."),
    ],
    [
        C("c20_yoldasin_ipi", "Yoldaşının sana uzattığı ipe tutun.", S21, flags=["yoldas_ipten_aldi"], req=["yoldas_bag_guclu"],
          stats={"health": -6}),
        R("c20_kilicla", "Bekçi'nin kök kollarına kılıçla saldır.", S21, [
            ("Bekçi'nin dalı seni yere seriyor; kemikler çatırdıyor, nefesin kesiliyor.", {"health": -28}, ["bekci_agir_yara"]),
            ("Kökleri kesiyorsun, ama sürünerek yeniden bağlanıyorlar; ağır yaralı kaçıyorsun.", {"health": -14, "hunger": -4}, []),
            ("Köklerin yarısını biçiyorsun; Bekçi geri çekiliyor, yolu açıyor.", {"health": -7}, ["bekci_geri_cekildi"]),
            ("Kılıcın gövdenin ortasındaki düğümü yarıyor; Bekçi yere yığılıyor.", {"health": -2}, ["bekci_yenildi"]),
            ("Düğümün içinde kemik bir kalp titriyor; kılıcının ucu ona hafifçe dokunuyor ve Bekçi sana saygıyla eğiliyor.", {"fate_tokens": 1}, ["bekci_yenildi", "bekci_saygi_gosterdi"]),
        ], "combat"),
        R("c20_gizlice", "Köklerin gölgesinde kalıp Bekçi'nin yanından sızmaya çalış.", S21, [
            ("Bir kök ayak bileğini yakalıyor; yere kapanıp sürükleniyorsun, çok kan kaybediyorsun.", {"health": -22}, ["bekci_agir_yara"]),
            ("Köklerden biri omzuna sarılıyor; kurtulsan da derin bir kesikle çıkıyorsun.", {"health": -11}, []),
            ("Köklerin arasından sessizce kayıyorsun; Bekçi seni görmüyor.", {"thirst": -3}, ["bekci_atlatildi"]),
            ("Bekçi'nin gövdesinin altından geçiyorsun; kökler seni tanımıyor gibi.", {}, ["bekci_atlatildi"]),
            ("Gölgelerin içinde adım adım ilerliyorsun; Bekçi bir an dönüp bakıyor, sonra kendi kendine başını çeviriyor.", {"fate_tokens": 1}, ["bekci_atlatildi", "bekci_goremedi"]),
        ], "stealth"),
        R("c20_kokleri_oku", "Köklerin üstündeki çizgileri oku; Bekçi'nin gerçek adını bul.", S21, [
            ("Çizgiler gözünün önünde dönüyor; Bekçi'nin sesi kafatasının içinde yankılanıyor, burnundan kan akıyor.", {"health": -20, "fate_tokens": -1}, ["bekci_agir_yara"]),
            ("Bir iki kelime çözüyorsun ama anlam kaçıyor; Bekçi bir dalıyla seni geri itiyor.", {"health": -9}, []),
            ("Çizgilerin bir döngü olduğunu anlıyorsun; Bekçi bir an duraklıyor.", {}, ["bekci_duraksadi"]),
            ("Köklerin üstündeki adı okuyorsun: bir yolcunun, çok önceki bir otuz altıncının adı. Bekçi yavaşça çöküyor.", {}, ["bekci_duraksadi", "bekci_adi_okundu"]),
            ("Adı sesli söylüyorsun; kökler titreyip çözülüyor ve Bekçi bir yolcu gibi diz çöküp sana yol veriyor. Çatlak bir kemik zar kalıyor.", {"fate_tokens": 1}, ["bekci_adi_okundu", "bekci_yenildi"]),
        ], "lore"),
    ], hub=False))

scenes.append(scene(
    S21, "Kökün Bedeli", "koru_kemik_kokleri", None, "amb_orman_fisilti",
    [
        N("Bekçi'nin düğümlü bedeni yavaşça çürüyüp toprağa karışıyor. Geriye yalnızca kemik beyazı kökler ve bir sessizlik kalıyor. Sessizlik, fısıltıdan bile ağır."),
        N("Kökler arasında hâlâ parlayan küçük bir yeşil damar: Bekçi'nin özü. İçinden sıcak bir koku yükseliyor; reçine ve toprak."),
    ],
    [
        C("c21_kok_ozu", "Yeşil damarın içindeki özü şişeye topla.", S22, flags=["kok_ozu_alindi"], grant=["sifa_merhemi"]),
        C("c21_dinle", "Köklerin hafızasını bir an dinle.", S21, flags=["koru_kok_hafizasi"], stay=True,
          resp=[N("Köklerin arasından sesler akıyor: yüzlerce yolcunun vedaları, yarım kalmış cümleleri. Hepsinde aynı kelime tekrarlanıyor: 'yedinci'.")]),
        C("c21_ilerle", "Köklerin ardından patikayı izle.", S22),
    ], hub=False))

# ------------------------------------------------------------------ S22–S26
scenes.append(scene(
    S22, "Koru Biter", "koru_cikisi", None, "amb_orman_yol",
    [
        N("Ağaçlar seyrekleşiyor. Yapraklar kalktıkça gökyüzü görünüyor: gri, soğuk, düşük bir kubbe. Hava keskinleşiyor; ilk kez saatlerdir burnundan temiz bir nefes alıyorsun. Fısıltı arkanda, ağaçların içinde kaldı."),
        N("Önünde taş bir yamaç başlıyor; sert, çıplak, rüzgâr alan. Yamacın üstünde, çok uzakta, gökyüzüne yaslanmış koyu bir gölge."),
    ],
    [
        C("c22_geri_bak", "Çıktığın ormana son kez dön ve bak.", S22, flags=["koru_geriye_bakildi"], stay=True,
          resp=[N("Ağaçlar tek bir duvar gibi duruyor; içlerinden tek bir fısıltı bile gelmiyor. Orman seni hatırlıyor, ama sana bir şey borçlu değil artık.")]),
        C("c22_dere", "Koru kıyısındaki derenin suyunu tulumuna doldur.", S22, flags=["koru_dere_icildi"], forbid=["koru_dere_icildi"],
          stats={"thirst": 22, "hunger": 4}, stay=True,
          resp=[N("Dere ince ve soğuk; dibindeki beyaz çakıllar kemik gibi parlıyor. İlk kez tadı yalnızca su.")]),
        C("c22_ilerle", "Yamaca doğru yürümeye devam et.", "d4_s22b_ucurum_gecidi"),
    ], hub=False))

scenes.append(scene(
    S23, "Elden'in Veda Şarkısı", "koru_rehber_kulubesi", "kor_ozan_elden", "amb_orman_yol",
    [
        N("Yamacın eteğinde, ormanın son çalısının yanında bir ses duyuyorsun: tek tel, yavaş bir ezgi. Elden, bir taşın üstüne oturmuş; ormandan sana önden gelmiş. Nasıl geldiğini sormuyorsun."),
        V("Elden", "Son şarkımı sana saklamıştım. Bir hatırlatma, yolcu: Manastır'ın içinde bir kadın yedi yıldır tek bir isim taşıyor. İsmi söyleyebilirsen, taş yürekleri bile çözebilirsin."),
    ],
    [
        C("c23_sevra_liste", "Sevra'nın kız kardeşinin Taş'ın kurbanları arasında olup olmadığını Elden'e sor.", S23,
          flags=["sevra_kardes_gercegi", "elden_liste_dogruladi"], req=["sevra_kiz_kardesi_otuz_altinci"],
          forbid=["sevra_kardes_gercegi"], stay=True,
          resp=[V("Elden", "Evet. Yedi yıl önce Kefe'den ayrılıp kuyuya inen o rahibe, Taş'ın otuz altısı içinde yedinci. Otuz altıncı yüz ise başka bir kadının: seninle aynı kandan olanın. Sevra bunu tam bilmiyor; yarısını biliyor. Yarısını taşımak, hiç taşımamaktan ağır."),
                V("Elden", "Bu bilgiyi ona yalnız söyleme. Yanındaki kanıtı da göster.")]),
        C("c23_mira_son", "Mira hakkında bildiği son şeyi sor.", S23, flags=["elden_mira_son_bilgi"], stay=True,
          resp=[V("Elden", "Manastır'ın altındaki arşive indi. Çıktığını görmedim. Ama oradan çıkmak da kolay değil; kapılar bir yönde açılır.")]),
        C("c23_veda", "Elden'e veda et ve yamaca tırman.", S24),
    ], hub=True))

scenes.append(scene(
    S24, "Manastırın Gölgesi", "kul_manastiri_gorunum", None, "amb_kul_ruzgari",
    [
        N("Yamaç üstünde bir sırt, sırtın ardında sarp kayalıklar. Kayalıkların tepesinde gökyüzünü kesen siyah bir yapı: Kül Manastırı. Dumanı gökyüzüne dik bir sütun gibi çıkıyor, rüzgâr onu yatırmıyor."),
        N("Aşağıda, yamaç yolunda, kül rengi pelerinli küçük bir devriye geziniyor; senin yoluna paralel, ama henüz seni fark etmedi."),
    ],
    [
        C("c24_gozetle", "Devriyenin hareketlerini gizlenerek takip et.", S24, flags=["manastir_devriyesi_gozetlendi"], stay=True,
          resp=[N("Üç mürit, her biri birbirinden elli adım uzakta. Gece değişimi güneş batarken; yani bir saat sonra. Yamaç boyunca gölge yok; ama bir kaya çukuru var.")]),
        C("c24_ilerle", "Kaya çukuruna sığınıp geçidin yolunu bul.", "d4_s24b_devriye_pusu"),
    ], hub=False))

scenes.append(scene(
    S25, "Dağ Geçidi Yolu", "dag_gecidi_yolu", None, "amb_sur_ruzgar",
    [
        N("Yol bir kar çizgisinde başlıyor. Rüzgâr iki yandan kayalıkları ıslık gibi çalıyor; toprak donmuş, bacaklarını sürüyorsun. Su ya yok ya da buz tutmuş; her yudum bir yarım adım daha."),
        N("Bir kaya çıkıntısının altında, eski bir kampın kalıntıları: yanık odun, bir yırtık battaniye, tebeşirle çizilmiş bir ok. Geçide giden ok."),
    ],
    [
        R("c25_su_bul", "Kar ve buzdan içilebilir su çıkarmaya çalış.", S26, [
            ("Buzu ısıtırken ellerin donuyor; bir çatlak parmağının üstüne inip kan akıtıyor.", {"health": -8, "thirst": -5}, []),
            ("Biraz su çıkarıyorsun; ama susuzluğun yine de büyük kısmını gidermiyor.", {"thirst": 4}, []),
            ("Buzu yavaşça eritip bir tulum doldurabiliyorsun.", {"thirst": 12}, []),
            ("Kayanın dibinde taze bir kaynak buluyorsun; bol su, bol soğuk.", {"thirst": 18}, ["dag_kaynagi_bulundu"]),
            ("Kaynağın üstündeki taşın altında bir iz buluyorsun: Mira'nın bıraktığı bir su tulumu, hâlâ dolu.", {"thirst": 22, "fate_tokens": 1}, ["dag_kaynagi_bulundu", "mira_tulumu_bulundu"]),
        ], "survival"),
        C("c25_battaniye", "Yırtık battaniyeyi omuzlarına dolayıp ilerle.", S26, flags=["dag_battaniyesi_alindi"], stats={"health": 3}),
        C("c25_yuru", "Soğuğa aldırmadan geçide doğru yürümeye devam et.", S26, stats={"thirst": -4}),
    ], hub=False))

scenes.append(scene(
    S26, "Dağ Geçidi Kampı", "dag_gecidi_kampi", None, "amb_kul_ruzgari",
    [
        N("Kaya çıkıntısının dibinde küçük bir çukur; rüzgâr üstten geçiyor, ateş içeride titrek yanıyor. Üstünde yıldızsız bir gökyüzü, uzakta Kül Manastırı'nın dumanı kızıl ışıkla boyanmış."),
        N("Fısıltı kesildi. Ama Kader Zarı, avucunda, kalp atışı gibi kendi ritmini tutturdu; yavaş, düzenli, sanki başka birinin nabzına uyum sağlıyor."),
        V("Kendi Sesin", "Dördüncü gün bitti. Ormanı aştın; ama asıl kapı yarın. Manastır senin geleceğini biliyor."),
    ],
    [
        C("c26_dinlen", "Ateşin başında sırtını kayaya yasla ve uyu.", NEXT_DAY, flags=["dorduncu_gun_tamamlandi"]),
        C("c26_zari_dinle", "Zar'ın nabzına kulak ver; kimin ritmini tuttuğunu anlamaya çalış.", NEXT_DAY,
          flags=["dorduncu_gun_tamamlandi", "zar_nabiz_atiyor"]),
        C("c26_hazirlik", "Manastır için çantanı toparla ve nöbeti başında geçir.", NEXT_DAY,
          flags=["dorduncu_gun_tamamlandi", "manastira_hazirlandi"], stats={"hunger": -2}),
    ], hub=True))


# ------------------------------------------------------------------ FAZ 4: gerilimli zar karşılaşmaları
scenes.append(scene(
    "d4_s22b_ucurum_gecidi", "Uçurum Geçidi", "koru_ucurum_gecidi", None, "amb_sur_ruzgar",
    [
        N("Yamacın ilk yarısı bir uçurumla bitiyor. Önünde on adım genişliğinde bir yarık, dibinde nehrin sesi; karşı kenara eski bir ip köprü gerilmiş, yarısı çürümüş, yarısı donmuş."),
        N("Geri dönmek ormanı yeniden geçmek demek. Rüzgâr ipi sallıyor; sallandıkça fısıltı da geri dönüyor sanki: 'Yedinci kez aynı yerde.'"),
    ],
    [
        R("c22b_ip_kopru", "İp köprüden, ayağını tahtaların kenarına basarak karşıya geç.", S23, [
            ("Bir tahta altından çöküyor; ipe asılı kalıp kayalara çarpıyorsun, kaburgaların sızlıyor.", {"health": -22, "thirst": -3}, ["ucurum_dustu"]),
            ("Köprü sallanıyor; yarı yolda diz çöküp sürünerek geçiyorsun.", {"health": -9}, []),
            ("Köprüyü ağır ama sağlam geçiyorsun.", {"thirst": -3}, []),
            ("Ritmi tutturup ipin sallanışına uyuyorsun; karşıya sakin ulaşıyorsun.", {}, []),
            ("İpin ortasında rüzgâr aniden diniyor; son adımlarda kenardaki kemik bir çengel bulup sağlama alıyorsun.", {"fate_tokens": 1}, ["ucurum_cengeli_bulundu"]),
        ], "survival"),
        R("c22b_kok_halat", "Yarığın kenarındaki kökleri halat yapıp aşağıdan tırman.", S23, [
            ("Kök koparak boşluğa savruluyorsun; kolun çıkıp ağır yaralı çıkıyorsun.", {"health": -26}, ["ucurum_dustu"]),
            ("Kökler gevşiyor; elin kanayarak yukarı varıyorsun.", {"health": -11}, []),
            ("Köklerin arasından temkinle tırmanıp karşı kenara ulaşıyorsun.", {"thirst": -2}, []),
            ("Köklerden biri sana yol gösteriyor gibi; kolayca çıkıyorsun.", {}, []),
            ("Kökün dibinde eski bir yolcunun çantası takılı; içinden bir tulum su alıyorsun.", {"thirst": 14}, ["ucurum_cantasi_bulundu"]),
        ], "trap"),
        R("c22b_run_oku", "Karşı kenardaki işaret taşının rünlerini oku; güvenli geçidin yerini çöz.", S23, [
            ("Rünler gözünde dönüyor; yanlış basıp yarığa kayıyorsun.", {"health": -15, "fate_tokens": -1}, ["ucurum_dustu"]),
            ("Rünlerden yalnızca yarısını anlıyorsun; riski göze alıp geçiyorsun.", {"health": -6}, []),
            ("Rünler yer altı bir basamak dizisini gösteriyor; geçiyorsun.", {}, []),
            ("Rünlerin işaret ettiği taş sırasına basarak kolayca karşıya varıyorsun.", {}, []),
            ("Rünlerin sonuna gizli bir mühür oyulmuş; geçerken Zar avucunda parlıyor.", {"fate_tokens": 1}, ["ucurum_muhru_okundu"]),
        ], "lore"),
    ], hub=False))

scenes.append(scene(
    "d4_s24b_devriye_pusu", "Devriye Pususu", "kul_manastiri_yamaci", "murit_komutan_hesper", "amb_pusu_sessizlik",
    [
        N("Kaya çukurundan çıkarken rüzgâr yön değiştiriyor ve üç Kül Müridi yamacın gölgesinden birden beliriyor. Biri sana doğru geliyor; ikisi iki yandan kuşatıyor. Pelerinleri kül rengi, kılıçları kemik beyazı."),
        V("Mürit", "Dur, yolcu. Bu yamaç Başrahip'in. Adını söyle, ya da kefaretini."),
        N("Zar avucunda sertçe atıyor. Karar vermek için birkaç nefesin var."),
    ],
    [
        R("c24b_dovus", "Kılıcını çek ve en yakındakine karşılık ver.", S25, [
            ("İkisi birden sırtını ve omzunu doğruyor; yaralı halde yamaçtan yuvarlanıyorsun.", {"health": -24}, ["devriye_agir_yara"]),
            ("Müritlerden birini deviriyorsun ama ikincisi seni yaralıyor.", {"health": -12}, ["devriye_dovuldu"]),
            ("Müritleri geri püskürtüp yolu açıyorsun.", {"health": -4}, ["devriye_dovuldu"]),
            ("Kılıcın birinin kemik kılıcını kırıyor; ikisi geri çekiliyor.", {}, ["devriye_dovuldu"]),
            ("Üçü birden geri adım atıyor; biri 'Yedinci...' diye fısıldayıp yolu açıyor.", {"fate_tokens": 1}, ["devriye_dovuldu", "devriye_yedinci_fisildadi"]),
        ], "combat"),
        R("c24b_gizlen", "Kaya çukuruna geri çekilip gölgeye karış; geçmelerini bekle.", S25, [
            ("Bir mürit tam çukurun üstüne basıyor; seni sürükleyip yamaca fırlatıyor.", {"health": -17}, ["devriye_yakaladi"]),
            ("Seni görmüyorlar ama çukurun taşları soğuk ve çıplak; nöbet seni donduruyor.", {"health": -6, "thirst": -4}, []),
            ("Müritler yürüyüp geçiyor; sen de usulca çıkıyorsun.", {}, ["devriye_atlatildi"]),
            ("Gölgeler seni örtüyor; müritlerin konuşmasından nöbet saatlerini öğreniyorsun.", {}, ["devriye_atlatildi", "devriye_saatleri_ogrenildi"]),
            ("Müritlerden biri çukura bakıp 'boş' diyor ve geçiyor; arkasında bir kemik anahtar halkası bırakıyor.", {"fate_tokens": 1}, ["devriye_atlatildi", "devriye_saatleri_ogrenildi"]),
        ], "stealth"),
        R("c24b_soz", "Hacı kılığıyla elini göğsüne koy; yolculuğunun kefaret için olduğunu söyle.", S25, [
            ("Mürit yalanını anlıyor; kemik kılıcın kabzası yüzüne iniyor.", {"health": -14}, ["devriye_yakaladi"]),
            ("Mürit şüpheyle bakıyor; birkaç sopa darbesiyle yola itiliyorsun.", {"health": -5}, []),
            ("Mürit tespihini kontrol edip yol veriyor.", {}, ["devriye_atlatildi"]),
            ("Dua sözleri yeterince inandırıcı; müritler sana su bile uzatıyor.", {"thirst": 8}, ["devriye_atlatildi"]),
            ("Mürit sesini alçaltıyor: 'Biz de çıkmak istiyoruz.' Sana yarım somun bırakıp gözlerini kaçırıyor.", {"hunger": 12, "fate_tokens": 1}, ["devriye_atlatildi", "murit_tereddut_koru"]),
        ], "social"),
    ], hub=False))
