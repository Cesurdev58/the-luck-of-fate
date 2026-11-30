# -*- coding: utf-8 -*-
"""5. Gün — Kül Manastırı ve Kemik Arşivi."""
from functools import partial
from day4_kit import C, R, N, V, scene as _scene

scene = partial(_scene, day=5)
ids = {
    1: "d5_s01_kul_yamaci", 2: "d5_s02_manastir_gozlem", 3: "d5_s03_baca_girisi", 4: "d5_s04_hacilar_kapisi",
    5: "d5_s05_sarnic_girisi", 6: "d5_s06_manastir_avlusu", 7: "d5_s07_revir", 8: "d5_s08_vesk_bulusmasi",
    9: "d5_s09_sevra_kapisi", 10: "d5_s10_sevra_yuzlesme", 11: "d5_s11_sevra_muttefik", 12: "d5_s11b_sevra_krizi",
    13: "d5_s12_arsiv_inis", 14: "d5_s13_arsiv_koridoru", 15: "d5_s14_tablet_salonu", 16: "d5_s15_heykel_odasi",
    17: "d5_s16_ilk_muhur_odasi", 18: "d5_s17_vael_muhru", 19: "d5_s18_miranin_mesaji", 20: "d5_s19_alarm",
    21: "d5_s20_kul_icinde_kacis", 22: "d5_s21_catilar", 23: "d5_s22_sevranin_kapisi", 24: "d5_s23_manastir_disi",
    25: "d5_s24_yamac", 26: "d5_s25_gun5_sonu",
}
I = ids
NEXT_DAY = "d6_s01_kirik_kopru_sabahi"
scenes = []

scenes.append(scene(I[1], "Kül Yamacı", "kul_yamaci", "gezgin_kacakci_dagar", "amb_kul_ruzgari", [
    N("Yamaç tırmanışı kül yağmuruyla başlıyor. Gökten ince, soluk bir toz iniyor; botlarının altında kemik gibi çatırdıyor. Soğuk dişleri sıkıyor, susuzluk boğazı kazıyor. Yolun kenarında, kayaya yaslanmış bir kervan arabası: üstünde bir kaçakçı, çuvallar arasında oturuyor."),
    V("Dağar", "Manastıra çıkanlar ya çok iman sahibi ya çok borçlu. Ne çok iman sahibisin ne çok borçlu. Bir şey almak ister misin? Son fırsat; daha yukarıda kimse satmaz."),
], [
    C("c01_sirt_cantasi", "Kaşif Sırt Çantası'nı satın al.", I[2], gold=45, stats={"gold": -45}, grant=["kasif_sirt_cantasi"], flags=["dagar_cantasi_alindi"]),
    C("c01_demir_kilic", "Demir Kılıç'ı satın al.", I[2], gold=40, stats={"gold": -40}, grant=["demir_kilic"], flags=["dagar_kilici_alindi"]),
    C("c01_ikram", "Dağar'ın uzattığı yarım somunu ve su kabını kabul et.", I[1], flags=["dagar_ikrami_alindi"], forbid=["dagar_ikrami_alindi"], stats={"hunger": 14, "thirst": 12}, stay=True, resp=[
        V("Dağar", "Bedava değil, yatırım. Manastırdan sağ dönen müşteri nadir; döneni hatırlarım.")]),
    C("c01_su", "Dağar'dan Su Matarası al.", I[1], gold=8, stats={"gold": -8}, grant=["su_matarasi"], stay=True, resp=[V("Dağar", "Sekiz altın. Yukarıda su buz tutmuş, haberin olsun.")]),
    C("c01_et", "Dağar'dan Kurutulmuş Et al.", I[1], gold=10, stats={"gold": -10}, grant=["kurutulmus_et"], stay=True, resp=[V("Dağar", "On altın. Tuzu bol, ömrü uzun.")]),
    C("c01_dagar_dinle", "Dağar'a Manastır'ı sor.", I[1], flags=["dagar_dinlendi"], stay=True, resp=[
        V("Dağar", "Üç giriş var: bacalar, hacı kapısı, eski sarnıç. Bacalar duman ve kurum, hacı kapısı kılık ister, sarnıç kapalıdır. Kapalı olan her şey sonunda açılır.")]),
    C("c01_yukari", "Yamaca tırmanmaya devam et.", I[2], stats={"thirst": -3}),
]))

scenes.append(scene(I[2], "Manastırın Üç Kapısı", "manastir_gozlem", None, "amb_kul_ruzgari", [
    N("Manastır sarp kayalığın tepesinde, siyah taştan örülmüş, damlarından duman çıkıyor. Yukarıdan bakınca üç giriş seçiliyor: kemik ocağının sürekli tüten bacaları, hacıların girdiği taş kapı ve yamacın dibindeki eski su sarnıcının demir ızgarası."),
    N("Her giriş ayrı bir bedel ister: acele, kılık ya da anahtar. Bir sığınakta alçaktan konuşarak planını yapabilirsin."),
], [
    C("c02_gozle", "Girişleri tek tek, uzaktan incele.", I[2], flags=["manastir_girisleri_incelendi"], stay=True, resp=[
        N("Bacalar dar ama kurumla kaplı, bir gölge geçer. Hacı kapısında iki nöbetçi hacıların tespihlerine bakıyor. Sarnıcın ızgarasında paslı bir kilit var; ama su kemeri kalın.")]),
    C("c02_baca", "Kemik ocağının bacalarına tırman.", I[3], flags=["giris_baca"], forbid=["giris_hacilar", "giris_sarnic"]),
    C("c02_hacilar", "Hacıların arasına karışıp kapıya yürü.", I[4], flags=["giris_hacilar"], forbid=["giris_baca", "giris_sarnic"]),
    C("c02_sarnic", "Yamacın dibindeki sarnıç ızgarasına in.", I[5], flags=["giris_sarnic"], forbid=["giris_baca", "giris_hacilar"]),
]))

scenes.append(scene(I[3], "Kemik Ocağı Bacası", "kemik_ocagi_baca", None, "amb_ates_citirtisi", [
    N("Baca darbağırsak gibi, kurum içinde, iki yanında kemik tozu. Isı yukarı doğru artıyor; elinden tutunduğun taşlar sıcak. Aşağıdan bir müritin ocağa kemik kürediği sesi geliyor, kürek taşa her çarptığında baca titriyor."),
], [
    R("c03_tirman", "Isıya ve kuruma aldırmadan bacadan yukarı sürün.", I[6], [
        ("Elin kayıyor; kor bir kemiğin üstüne düşüp yanarak yukarı çıkabiliyorsun.", {"health": -14}, ["baca_yanigi"]),
        ("Kurum gözlerini yakıyor, ama yukarı çıkıyorsun.", {"health": -5, "thirst": -4}, []),
        ("Isı katlanılır; avluya kurumlu ama sağlam çıkıyorsun.", {"thirst": -3}, []),
        ("Bacadaki çıkıntılar iyi bir merdiven; ses çıkarmadan avluya ulaşıyorsun.", {}, []),
        ("Bacanın ağzında tek bir mürit uyuyor; yanından kimsenin duymadan geçiyorsun. Pelerinini kurum bir sessizlik gibi sarıyor.", {"fate_tokens": 1}, ["baca_gizli_gecis"]),
    ], "stealth"),
    C("c03_pelerin", "Kül Pelerini'ni kurumun içinde gölgeye çevir.", I[6], flags=["baca_gizli_gecis"], req=["pelerin_alindi"]),
]))

scenes.append(scene(I[4], "Hacılar Kapısı", "hacilar_kapisi", None, "amb_kapi_gong", [
    N("Hacılar sırayla, tespihleriyle, tek sıra halinde yürüyor. Kapıdaki iki nöbetçi her tespihe bakıyor, her yüze bakıyor. Elleri kılıçta değil; ama bakışları kılıç gibi."),
], [
    C("c04_tespih", "Sevra'nın kemik tespih parçasını nöbetçiye göster.", I[6], flags=["hacilarla_girildi", "tespihle_girildi"], req=["tespih_parcasi_alindi"]),
    C("c04_lonca", "Lonca Mührü'nü göster ve tüccar kılığında gir.", I[6], flags=["hacilarla_girildi", "loncali_kilik"], req=["lonca_anlasmasi"]),
    R("c04_hac", "Sıradaki yaşlı bir hacıyla yürü; sessizce dua eder gibi yap.", I[6], [
        ("Nöbetçi bileğini kavrıyor: 'Bu kadar temiz bir hacı yok.' Kaçarken omzuna bir sopa iniyor.", {"health": -12}, ["hac_yakalandi"]),
        ("Nöbetçi şüpheyle bakıyor, ama sıra ilerliyor; bir iki darbeyle içeri itiliyorsun.", {"health": -4}, []),
        ("Dualarını mırıldanıyorsun; nöbetçi göz ucuyla bakıp geçiriyor.", {}, ["hacilarla_girildi"]),
        ("Yaşlı hacı seni yanına alıyor; kapıdan birlikte giriyorsunuz.", {}, ["hacilarla_girildi"]),
        ("Yaşlı hacı elini tutup başını eğiyor; nöbetçi de eğilip yol açıyor. Manastır yeni gelen her gözü bir iman sanıyor.", {"fate_tokens": 1}, ["hacilarla_girildi"]),
    ], "social"),
]))

scenes.append(scene(I[5], "Eski Su Sarnıcı", "eski_su_sarnici", None, "amb_tunel_su", [
    N("Sarnıcın paslı ızgarası yarı gömülü; altında karanlık, soğuk bir su ağzı. Kilit eskiden güçlüymüş; şimdi yalnızca ince bir tel gibi, ama inatçı. Mahzenin içinden havasız, mantar ve kemik kokusu yükseliyor."),
], [
    C("c05_muhur", "Tünel Kefe Mührü'nü kilidin yuvasına bastır.", I[6], flags=["sarnic_muhurle_girildi"], req=["tunel_kefe_muhru"]),
    C("c05_maymuncuk", "Maymuncuk Yadigârı'yla kilidi aç.", I[6], flags=["sarnic_kilit_acildi"], unlocks=["lockpick"]),
    R("c05_zorla", "Izgarayı omzunla zorla.", I[6], [
        ("Izgara düşüyor; bir demir çubuk kolunu yarıyor.", {"health": -12}, ["sarnic_yaralandi"]),
        ("Izgara gıcırdayarak açılıyor; sular ayaklarına kadar yükseliyor.", {"thirst": -2, "hunger": -3}, []),
        ("Izgara yavaşça açılıyor; ıslak ama sağlam giriyorsun.", {}, []),
        ("Pas çubukları kendiliğinden kopuyor; ses çıkarmadan sızıyorsun.", {}, []),
        ("Izgara menteşesinde değil, sapında çürümüş; yan taraftan devrilip yol veriyor. Mahzende eski bir tulum duruyor.", {"thirst": 8}, ["sarnic_tulumu_bulundu"]),
    ], "survival"),
]))

scenes.append(scene(I[6], "Manastır Avlusu", "manastir_avlusu", "murit_rahip_tamsin", "amb_kapi_gong", [
    N("Avlu kül rengi taşla döşenmiş, ortada kuru bir çeşme, çevresinde sıra sıra mürit. Hepsi aynı sırayla dua ediyor ama yüzlerinde iman yok; bitkinlik var. Bazı kadınlar çocukları yanlarında; çocukların gözleri kızarmış, öksürükleri kesik."),
    V("Rahip Tamsin", "Gönüllü değiliz, yolcu. Borcumuz var; ya da vebadan korkuyoruz. Kimse bunu yüksek sesle söylemez. Ben söylüyorum çünkü yarın burada olmayacağım."),
], [
    C("c06_tamsin_dinle", "Tamsin'e Manastır'ın içini sor.", I[6], flags=["tamsin_dinlendi"], stay=True, resp=[
        V("Tamsin", "Revir yaralıları, Arşiv sırları saklar. Rahibe Sevra'nın odası Arşiv'e inen merdivenin başında. Kimse onu rahatsız etmez; kendisi de kimseyi."),
        V("Tamsin", "Başrahip Taş'ın kör bekçisi; yirmi yıldır tek bir şey görüyor: Taş'ın yüzü.")]),
    C("c06_corba", "Tamsin'den bir kase çorba ve su iste.", I[6], flags=["tamsin_ikrami_alindi"], forbid=["tamsin_ikrami_alindi"], stats={"hunger": 22, "thirst": 20}, stay=True, resp=[
        V("Tamsin", "Avlunun ortak kazanı. Kimse sormaz, kimse saymaz. Al.")]),
    C("c06_revir", "Reviri ara.", I[7]),
    C("c06_sevra", "Sevra'nın odasına giden yan koridora yönel.", I[8]),
], hub=True))

scenes.append(scene(I[7], "Revir", "manastir_revir", "sifaci_yelda", "amb_veba_inleme", [
    N("Revir uzun, alçak, hasta dolu. Müritler ve sivil mültecilerin yan yana yattığı koğuş; mum ışığı yarı gölge. Şifacı Yelda her hasta yatağında, kurumuş otlarla bir şeyler yapıyor."),
    V("Yelda", "Kıtlıkta ilaç ve su aynı. Sana verebileceğim hiçbir şeyim yok. Ama sen verebilir misin?"),
], [
    C("c07_panzehir", "Ateşli çocuğun yanına panzehir bırak.", I[7], flags=["merhamet_7", "yelda_dostu"], items=["panzehir"], consume=["panzehir"], stay=True, resp=[
        N("Yelda şişeyi alıyor, çocuğun dilini ıslatıyor. Birkaç dakika sonra ateş düşüyor. Yelda sana bir bakış atıyor: teşekkür değil, kaydediyor.")]),
    C("c07_merhem", "Şifa Merhemi'ni yaralı bir mürit için ver.", I[7], flags=["merhamet_8", "yelda_dostu"], items=["sifa_merhemi"], consume=["sifa_merhemi"], stay=True, resp=[
        V("Yelda", "Bu mürit dün seni yakalatmak için emir aldı. Bunu bilmeden iyileştiriyorsun. Bu fazla insanlık.")]),
    C("c07_kazan", "Revirin ortak kazanından bir kase ilik çorbası iç.", I[7], flags=["revir_corbasi_icildi"], forbid=["revir_corbasi_icildi"], stats={"hunger": 18, "thirst": 12, "health": 6}, stay=True, resp=[
        V("Yelda", "Hastalara pişen aynı kazan. Midene yeter, vicdanına yetmez.")]),
    C("c07_sar", "Yelda'ya yaralarını sardır.", I[7], flags=["yelda_yaralari_sardi"], forbid=["yelda_yaralari_sardi"], stats={"health": 26}, stay=True, resp=[
        V("Yelda", "Kıpırdama. Yara ağız ağıza açık; bez bir damla sabır ister.")]),
    C("c07_cik", "Reviri bırakıp avluya dön.", I[6]),
], hub=True))

scenes.append(scene(I[8], "Vesk'in Gizli Buluşması", "manastir_yan_koridor", "murit_vesk", "amb_pusu_sessizlik", [
    N("Yan koridorun karanlığında bir siluet bekliyor; boynunda terazi zinciri, elinde boş bir ışık. Vesk. Yüzü eskisinden yorgun, gözleri kızarmış."),
    V("Vesk", "Senden önce bu ormandan geçen biri vardı, dedim. Aynı gözlerle. Sevra'ya söylemedim; emre karşı çıktığımda ne olduğunu biliyorum."),
    V("Vesk", "Arşiv kapısının anahtarı bende. İstersen al; ama Sevra'yı da gör. Onun gözünden çıkmadan oraya inemezsin."),
], [
    R("c08_vesk_kemik", "Vesk'e kemerindeki kemik zar parçasını sor; Zar'ı gördüğünü hatırlat.", I[8], [
        ("Vesk sinirle geri çekiliyor, elini kılıcına atıyor; seni duvara itip uzaklaşıyor.", {"health": -8}, ["vesk_kizdi"]),
        ("Vesk başını iki yana sallıyor: 'Hayır. Henüz değil.' Kemerini kapatıyor.", {}, ["vesk_reddetti"]),
        ("Vesk uzun süre susuyor, parçaya dokunup geri çekiyor: 'Henüz değil. Dönersen, belki.'", {}, ["vesk_tereddut_etti"]),
        ("Vesk parçayı avcuna bırakıyor: 'Yirmi yıl taşıdım, kime ait olduğunu bilmeden. Sana aitmiş.'", {}, ["murit_kemik_parcasi", "vesk_kemik_verdi"]),
        ("Vesk parçayı bırakırken Zar avcunda sıcacık oluyor; 'Bunu hak ettin,' diyor ve alçak sesle bir şifre fısıldıyor.", {"fate_tokens": 1}, ["murit_kemik_parcasi", "vesk_kemik_verdi", "vesk_yardim_etti"]),
    ], "social", req=["vesk_zari_gordu"],
      forbid=["murit_kemik_parcasi", "vesk_kemik_denendi", "vesk_ile_dovusuldu", "vesk_yaraladi", "vesk_zari_kapti"],
      flags=["vesk_kemik_denendi"]),
    C("c08_anahtar", "Vesk'in uzattığı Arşiv anahtarını al.", I[9], flags=["arsiv_anahtari_alindi", "vesk_yardim_etti"], req=["vesk_duraksadi"]),
    C("c08_vesk_savas", "Vesk'e kılıç çek; hesaplaşma vaktidir.", I[9], flags=["vesk_savas_manastir"], stats={"health": -10}),
    C("c08_vesk_gec", "Vesk'e cevap vermeden yürü.", I[9]),
]))

scenes.append(scene(I[9], "Sevra'nın Kapısı", "sevra_odasi", "rahibe_sevra", "amb_kapi_gong", [
    N("Kül Manastırı, Müritler ele geçirmeden önce bir Kefe tapınağıydı; Sevra, Kefe'nin son rahibelerinden biri olduğu için Arşiv bekçisi olarak burada gözetim altında tutuluyor. Ovadaki ateş nöbetlerine yalnızca Başrahip'in izniyle, kefilli çıkabiliyor."),
    N("Sevra'nın odası Arşiv merdiveninin başında, tek mumluk, tek yatak, tek tespih. Duvarda bir kız çocuğunun kemik tespihi asılı. Rahibe sırtını sana dönmüş; bir şeyi parmaklıyor."),
    V("Rahibe Sevra", "Geldin, yolcu. Seni çağırmadım ama beklediğimi biliyordum. Konuşalım; ya da kavga edelim. Hangisine hazırsın?"),
], [
    C("c09_gir", "Sevra'nın karşısına otur.", I[10]),
]))

scenes.append(scene(I[10], "Sevra'yla Yüzleşme", "sevra_odasi", "rahibe_sevra", "amb_ates_citirtisi", [
    N("Sevra tespihini avucuna sarıyor. Alev ışığında yüzünün her çizgisi derin; bir kadın yedi yıldır uykusuz."),
    V("Rahibe Sevra", "Taş'ın otuz altıncı yüzü çatladı. Çatlayan bir insandı; ve o insanı kaçıran kişi senin yüzünü taşıyor. Bunu bildiğim gün Taş'ı koruyan eli kırdım ama kırdığımı kimseye söyleyemedim."),
], [
    C("c10_kardes", "Sevra'ya kız kardeşinin listede yazıldığını söyle.", I[11], flags=["sevra_muttefik", "sevra_yuzlesme_gecti"], req=["sevra_kardes_gercegi", "tespih_parcasi_alindi"]),
    R("c10_zar", "Kader Zarı'nı Sevra'nın gözleri önünde ışığa çıkar.", I[11], [
        ("Sevra çığlık atıp alarm çalıyor; avlu müritleri koşuyor.", {"health": -10}, ["sevra_dusman", "manastir_alarm_erken"], [], ["sevra_muttefik"]),
        ("Sevra bir an sarsılıyor ama toparlanıyor: 'Taş'ın hükmü aşılmaz.'", {"hunger": -3}, ["sevra_guvensiz_manastir"]),
        ("Sevra zarı uzun uzun inceliyor, tek kelime etmeden tespihini bırakıyor.", {}, ["sevra_suphe_azaldi"]),
        ("Sevra gözlerini kapatıyor: 'Kız kardeşin adını duydum bir kez.' Alçak sesle söylüyor.", {}, ["sevra_muttefik"]),
        ("Sevra zarın kemiğiyle tespihinin aynı olduğunu görüyor. Titreyen elleriyle seni tutuyor: 'Ben de aradım.'", {"fate_tokens": 1}, ["sevra_muttefik", "sevra_ayni_kemik_manastir"]),
    ], "social"),
    C("c10_tehdit", "Sevra'ya kılıçla tehdit et.", I[12], flags=["sevra_dusman"], stats={"health": -6}),
    C("c10_dinle", "Sessizce dinle; ne söylediğine bak.", I[12], flags=["sevra_sessiz_dinlendi"]),
]))

scenes.append(scene(I[11], "Sevra Müttefiktir", "sevra_odasi", "rahibe_sevra", "amb_ates_citirtisi", [
    N("Sevra duvardaki küçük tespihi indiriyor, kemik tanelerini bir bir sayıyor. Sesi yırtılırken bile sakin."),
    V("Rahibe Sevra", "Arşiv'in kapısı üç şifreyle açılır; ilkini bilirsin: otuz altı. İkincisi: Kefe'nin ilk yemini. Üçüncüsü: kız kardeşimin adı. Al; artık benim için bir yük."),
    V("Rahibe Sevra", "Bir de şunu al: Başrahip'in unutulmuş adı. Birinci Yolcu'ydu o; Taş'a ilk yemin eden. Adını yalnızca Kefe'nin son iki rahibesi bilirdi; ben tek kaldım. Gerektiğinde sesli söyle."),
], [
    C("c11_tespih", "Sevra'nın sana uzattığı kemik tespih tanesini al.", I[11], flags=["tespih_parcasi_alindi", "sevra_tespih_verdi"],
      forbid=["tespih_parcasi_alindi"], stay=True, resp=[
        V("Rahibe Sevra", "Kız kardeşimin tespihinden kalan son tane. Taş'ın kemiğiyle aynı kemik. Sende daha çok işe yarar."),
        N("Taneyi avcuna bırakırken parmakları titriyor; kemik, Zar'ın yanında bir an sıcacık oluyor.")]),
    C("c11_sifre", "Sevra'dan Arşiv şifresini ve Başrahip'in adını al.", I[13], flags=["arsiv_sifresi_alindi", "basrahip_adi_ogrenildi"]),
]))

scenes.append(scene(I[12], "Sevra'nın Krizi", "sevra_odasi", "rahibe_sevra", "amb_pusu_sessizlik", [
    N("Sevra ayağa kalkıyor; tespih kılıç gibi elinde. Odanın kapısı dışarıdan kilitleniyor. Yankı yankıya, avluda çan çalıyor."),
    V("Rahibe Sevra", "Seni Taş'a götürmeden geçirmeyeceğim, otuz altıncının kaçak kurbanı."),
], [
    R("c12_kilicla", "Sevra'nın tespih saldırısına kılıçla karşılık ver.", I[13], [
        ("Tespihin ucu yanağını yırtıyor; kaçarken kapıyı omuzluyorsun.", {"health": -18}, ["sevra_dusman", "sevra_hancer_manastir"]),
        ("Sevra seni duvara itiyor; birkaç yara ile kaçıyorsun.", {"health": -9}, ["sevra_dusman"]),
        ("Sevra'nın darbesini savuşturup kapıyı kırıyorsun.", {}, ["sevra_dusman"]),
        ("Sevra geri çekiliyor; gözlerinde bir tereddüt.", {}, ["sevra_dusman", "sevra_tereddut"]),
        ("Kılıç tespihin ipini kesiyor; taneler yere dağılıyor. Sevra diz çöküp taneleri toplamaya başlıyor, yol açılıyor.", {"fate_tokens": 1}, ["sevra_dusman", "sevra_kirildi"]),
    ], "combat"),
    R("c12_ikna", "Sevra'ya kız kardeşini hatırlat; kılıcı indirmesini iste.", I[13], [
        ("Sevra kılıcını savuruyor, kolunu tutup kaçıyorsun.", {"health": -11}, ["sevra_dusman"]),
        ("Sevra durmuyor; ama kapı açılıyor ve sen kaçıyorsun.", {"health": -4}, ["sevra_dusman"]),
        ("Sevra bir an donuyor; sen kapıdan çıkıyorsun.", {}, ["sevra_dusman"]),
        ("Sevra tespihi bırakıyor: 'Git. Beni bir daha görme.'", {}, ["sevra_suphe_azaldi"]),
        ("Sevra'nın gözlerinden yaş akıyor: 'Biliyordum.' Kapıyı kendi elleriyle açıyor.", {"fate_tokens": 1}, ["sevra_muttefik", "sevra_kardes_gercegi"]),
    ], "social"),
]))

scenes.append(scene(I[13], "Arşiv'e İniş", "arsiv_inis", None, "amb_arsiv_sessizlik", [
    N("Taş merdiven yer altına doğru sarmal gibi iniyor. Her kıvrımda daha soğuk, daha sessiz. Duvarlarda kazınmış sayılar: otuz altı, otuz altı, otuz altı. Arşiv'in kapısı iri bir taş kapak; üç şifre bekliyor."),
], [
    C("c13_sifreyle", "Sevra'dan aldığın şifreyi kapağa gir.", I[14], flags=["arsive_sifreyle_inildi"], req=["arsiv_sifresi_alindi"]),
    C("c13_anahtarla", "Vesk'in anahtarını yuvaya sok.", I[14], flags=["arsive_anahtarla_inildi"], req=["arsiv_anahtari_alindi"]),
    C("c13_maymuncuk", "Maymuncuk Yadigârı'yla kapağın dişlilerini çöz.", I[14], flags=["arsive_kilit_acildi"], unlocks=["lockpick"]),
    R("c13_zorla", "Kapağı kaldırmak için bütün gücünle yüklen.", I[14], [
        ("Kapak sırtına düşüyor; omzun çıkıyor.", {"health": -14}, []),
        ("Kapak biraz kalkıyor; içeri sıkışıp geçiyorsun.", {"health": -5}, []),
        ("Kapak gıcırdayarak kalkıyor; Arşiv'e iniyorsun.", {}, []),
        ("Kapak kendiliğinden kalkıyor, sanki seni tanıyor.", {}, []),
        ("Kapak açılırken içeriden soğuk bir rüzgâr çıkıyor; rüzgârın içinde 'yedinci' fısıltısı.", {"fate_tokens": 1}, ["arsiv_fisiltisi"]),
    ], "trap"),
]))

scenes.append(scene(I[14], "Arşiv Koridoru", "arsiv_koridoru", None, "amb_arsiv_sessizlik", [
    N("Koridor yüzlerce kil tabletle dolu; duvarlar raf, raflar tablet. Hepsi tek tek numaralı: bir sayı, bir isim, bir tarih. Tozu üstünde parmak izin yok; yıllardır kimse girmemiş."),
    N("Koridorun ortasında bir yol: biri tablet salonuna, biri heykellere."),
], [
    C("c14_tablet", "Tablet salonuna yönel.", I[15]),
    C("c14_heykel", "Heykel odasına yönel.", I[16]),
], hub=True))

scenes.append(scene(I[15], "Tablet Salonu", "tablet_salonu", None, "amb_arsiv_sessizlik", [
    N("Salon geniş, ortada uzun bir taş masa. Masanın üstünde kil tabletler yan yana dizilmiş: bir yüzü rün, bir yüzü Drakmor dili. Rünler okunabiliyor ama anlamı ağır."),
], [
    C("c15_parsomen", "Şapel Parşömeni'ni tabletlerle eşleştir.", I[15], flags=["parsomen_tabletle_eslesti"], req=["sapel_parsomeni_alindi"], stay=True, resp=[
        N("Parşömendeki 'üçüncü kopya' ifadesi bir tabletin altında da yazıyor. Drakmor'daki Taş, başka bir Taş'ın kopyası.")]),
    C("c15_run", "Rünleri dikkatle oku.", I[15], flags=["arsiv_runlari_okundu"], skills=["irfan_run_okuyucu"], stay=True, resp=[
        N("Tabletler tek bir cümleyi tekrarlıyor: 'Kafes kapalı. Anahtar yolcudadır.' Anahtar yolcu, yolcu anahtar.")]),
    C("c15_marn", "Marn'dan tabletleri okumasını iste.", I[15], flags=["marn_tabletleri_okudu"], req=["yoldas_marn"], stay=True, resp=[
        V("Marn", "Bu kayıtlar Lonca defterlerinden yirmi kat eski. Ama sayım aynı: otuz altı kişi, her yıl bir eksik.")]),
    C("c15_arsivi_koru", "Marn'a tabletleri koruyacağını söyle ve kopyalarını çıkarmasına izin ver.", I[16],
      flags=["arsiv_korundu", "marn_arsivi_korudu", "yoldas_bag_guclu"], req=["yoldas_marn"], resp=[
        V("Marn", "Her tablet bir tanık. Yakılan kayıt, ikinci kez öldürülmüş bir insan gibidir. Teşekkür ederim."),
        N("Marn kopyaları defterine geçirmeye koyuluyor; elleri ilk kez titremiyor.")]),
    C("c15_arsivi_yak", "Marn'ın itirazına rağmen tabletleri meşaleyle yak; kimse okumasın.", I[16],
      flags=["arsiv_yakildi", "marn_ayrildi_arsiv", "yoldas_kaybedildi"], req=["yoldas_marn"],
      remove=["yoldas_marn", "yoldas_bag_guclu", "marn_guvenildi"], resp=[
        V("Marn", "Kayıt tutan biri olarak söylüyorum: bugün buraya yazılan en uzun satırı sen yaktın."),
        N("Marn defterini kapatıyor, sana bakmadan merdivenlere yürüyor. Kil tabletler kıpkırmızı çatırdarken peşinden gitmiyorsun.")]),
    C("c15_devam", "Salonu bırakıp heykel odasına geç.", I[16]),
]))

scenes.append(scene(I[16], "Heykel Odası", "heykel_odasi", None, "amb_arsiv_sessizlik", [
    N("Otuz beş taş heykel, yarım daire halinde sıralanmış; hepsi kolları iki yanında, gözleri kapalı. Her heykelin yüzünde bir çatlak: soldan sağa inen aynı çizgi. Otuz altıncı heykelin yeri boş, kaide sadece."),
    N("Kaidenin üstünde bir yazı: 'Kardeşin geçti. İlk Mühür odası arkadaki duvarda.'"),
], [
    R("c16_kaide", "Otuz altıncı heykelin boş kaidesinin altındaki oyuğa elini sok.", I[16], [
        ("Oyuğun içindeki dişli mekanizma elini yakalıyor; kolun kemik gibi ezilirken kendini zor kurtarıyorsun.", {"health": -26}, ["kaide_tuzagi_yaraladi"]),
        ("Mekanizma elini sıyırıyor; kanayan parmaklarınla geri çekiliyorsun.", {"health": -12}, []),
        ("Oyuk boş; yalnızca eski bir kemik tozu avcuna yapışıyor.", {"hunger": -2}, []),
        ("Oyuğun dibinde bir kemik zar parçası buluyorsun; mekanizma tam o anda kilitleniyor.", {"health": -4}, ["kaide_kemik_parcasi", "kaide_kemigi_alindi"]),
        ("Mekanizmayı ritminden çözüyorsun; kemik parça avcuna düşerken kaide, altındaki gizli bölmeyi de açıyor.", {"fate_tokens": 1}, ["kaide_kemik_parcasi", "kaide_kemigi_alindi", "kaide_gizli_bolme"]),
    ], "trap", forbid=["cocugun_kemik_parcasi", "kaide_kemik_parcasi", "kaide_denendi"], flags=["kaide_denendi"]),
    C("c16_duvar", "Heykellerin arkasındaki duvarı ara.", I[17], flags=["ilk_muhur_kapisi_bulundu"]),
]))

scenes.append(scene(I[17], "İlk Mühür Odası", "ilk_muhur_odasi", None, "amb_arsiv_sessizlik", [
    N("Duvar bir kayma sesiyle açılıyor. Küçük, yuvarlak bir oda; ortasında obsidyen bir levha, üstünde tek bir kelime: 'Kafes'. Kelimenin altında üç sütun yazı."),
    N("Yazıyı okumak için bilgi ya da yardım gerekiyor."),
], [
    C("c17_tam_coz", "Parşömen ve rünleri birleştirip levhayı çöz.", I[18], flags=["arsiv_gercegi_cozuldu", "ilk_muhur_cozuldu"], req=["parsomen_tabletle_eslesti", "arsiv_runlari_okundu"], forbid=["arsiv_yakildi"], stats={"fate_tokens": 1}),
    C("c17_marn_coz", "Marn'la birlikte levhayı çöz.", I[18], flags=["arsiv_gercegi_cozuldu", "ilk_muhur_cozuldu"], req=["marn_tabletleri_okudu", "parsomen_tabletle_eslesti"], forbid=["arsiv_yakildi"], stats={"fate_tokens": 1}),
    R("c17_zar", "Levhayı elinle tara, Kader Zarı'nı anlamın üstünde tut.", I[18], [
        ("Zar elinde kızarıyor; levhadan kopan bir kıymık göğsüne saplanıyor.", {"health": -14}, []),
        ("Zar titriyor ama levha sessiz kalıyor.", {"hunger": -3}, []),
        ("Levhanın yarısını anlıyorsun: kafes, yolcu, anahtar.", {}, ["arsiv_gercegi_kismi"]),
        ("Levhanın tüm ilk bölümü açılıyor: Drakmor bir deney.", {}, ["arsiv_gercegi_kismi"]),
        ("Zar levhaya dokunuyor; üç sütun birleşip tek cümle oluyor: 'Sen yedincisin.' Hakikat tamam.", {"fate_tokens": 1}, ["arsiv_gercegi_cozuldu", "ilk_muhur_cozuldu"]),
    ], "lore"),
    C("c17_birak", "Levhaya dokunmadan odadan çık.", I[18], flags=["ilk_muhur_birakildi"]),
]))

scenes.append(scene(I[18], "Vael'in Mührü", "arsiv_muhur_odasi", None, "amb_lonca_salonu", [
    N("Levhanın yanındaki duvarda küçük bir nişte bir mühür duruyor: Lonca'nın Kontrol Mührü. Vael'in sana verdiği sözün karşılığı bu. Mührü almak Vael'e sadık kalmak demek; kırmak Taş'ın ticarete alet edilmesini engellemek."),
], [
    C("c18_vaele_sakla", "Mührü al; Vael'e vermek üzere sakla.", I[19], flags=["vael_muhru_alindi"], req=["lonca_anlasmasi"]),
    C("c18_kir", "Mührü avucunda kır.", I[19], flags=["vael_muhru_kirildi", "vael_ihanet_manastir"], req=["lonca_anlasmasi"], remove=["lonca_anlasmasi"]),
    C("c18_gec", "Mühre dokunma; levhaya dönüp devam et.", I[19]),
]))

scenes.append(scene(I[19], "Mira'nın Mesajı", "arsiv_muhur_odasi", None, "amb_arsiv_sessizlik", [
    N("Mühür odasının kapısında, tebeşirle çizilmiş küçük bir ok ve altında taze bir kan lekesi. Ok yukarı gösteriyor. Lekenin yanında, kömürle çizilmiş el yazısı: 'Siyah Kule'nin köprüsünde seni bekliyorum. Bu son şansımız.'"),
], [
    C("c19_oku", "Notu bir kez daha, yavaşça oku.", I[19], flags=["mira_arsiv_notu"], stay=True, resp=[
        N("Her harf aynı elden: senin yazına benzeyen bir el. 'Son şansımız.' Çoğul yine. Elin titrerken zar avucunda hızla atıyor.")]),
    C("c19_cik", "Arşiv'den çıkış yoluna dön.", I[20]),
], hub=True))

scenes.append(scene(I[20], "Alarm", "manastir_avlusu", "basrahip_sesi", "amb_kapi_gong", [
    N("Yukarı çıktığında çanlar çalıyor; her biri bir ölü yolcunun adıyla çınlıyor. Avluda yüzlerce mürit, meşaleler; ortada, kör gözlü, çok yaşlı bir adam: Başrahip. Gözleri kapalı, ama başı tam sana dönük."),
    V("Başrahip", "Otuz altıncı, yeter. Yedi kez kaçtın. Yedinci de dönecek."),
], [
    C("c20_kos", "Avlunun karşısındaki kapıya doğru koş.", I[21]),
], hub=False))

scenes.append(scene(I[21], "Küller İçinde Kaçış", "manastir_kacis", None, "amb_yangin", [
    N("Meşaleler dama atılıyor; koridorlar duman dolu. Her yön bir yangın; her köşe bir mürit. Yolu bulmak için hızla karar vermelisin."),
], [
    R("c21_savas", "Önüne çıkan müritleri kılıçla aş.", I[22], [
        ("Üç mürit birden çullanıyor; kaçarken kılıç sırtını yırtıyor.", {"health": -22}, ["kacista_agir_yara"]),
        ("İki müritle kapışıyorsun; ağır yaralı kaçıyorsun.", {"health": -12}, []),
        ("Yolu kılıçla açıyorsun.", {"health": -5}, []),
        ("Müritler kılıcından çekiliyor.", {}, []),
        ("Kılıcın bir mürit zincirini kesiyor; tutsak müritler bir anda sana yol açıyor.", {"fate_tokens": 1}, ["kacista_muritler_yol_acti"]),
    ], "combat"),
    R("c21_gizlen", "Dumanın ve duvar çıkıntılarının gölgesinden sızmaya çalış.", I[22], [
        ("Duman gözlerini kör ediyor; bir mürit seni duvara çarpıyor.", {"health": -16}, ["kacista_agir_yara"]),
        ("Duman içinde yön kaybedip yaralanarak çıkıyorsun.", {"health": -8}, []),
        ("Dumana gömülüp yol alıyorsun.", {"thirst": -3}, []),
        ("Duman seni saklıyor; avluyu kimseye görünmeden geçiyorsun.", {}, []),
        ("Duman içinde bir mürit seni tanıyor ve kendi pelerinini sana atıyor; müritler seni arasında kaybediyor.", {"fate_tokens": 1}, ["kacista_murit_yardim_etti"]),
    ], "stealth"),
]))

scenes.append(scene(I[22], "Çatılardan", "manastir_catilar", None, "amb_kul_ruzgari", [
    N("Koridorlar bittiğinde damlar başlıyor: eğik, kül kaplı, kaygan. Aşağıda avlu, yukarıda dumanlı gökyüzü. Çatıdan çatıya atlamak zorundasın."),
], [
    R("c22_atla", "Çatılar arasındaki boşluğu aş.", I[23], [
        ("Ayağın kayıyor; kaldırım taşına düşüp bir kaburgan çatlıyor.", {"health": -20}, []),
        ("Zor iniyorsun; dizlerin bükülüyor.", {"health": -9}, []),
        ("Boşluğu geçiyorsun.", {}, []),
        ("Atlayış temiz, iniş yumuşak.", {}, []),
        ("Çatıdan çatıya atlarken rüzgâr seni taşıyor; müritler seni gölge sanıyor.", {"fate_tokens": 1}, []),
    ], "survival"),
]))

scenes.append(scene(I[23], "Arka Kapı", "manastir_kapi_arka", None, "amb_kapi_gong", [
    N("Çatılardan inen kıvrık bir merdivenin başında ağır bir demir arka kapı var. Arkandan Başrahip'in sesi ve çanlar yükseliyor; müritlerin ayak sesleri merdivende yankılanıyor."),
    N("Kapının yanındaki gölgede biri bekliyor olabilir; ya da kapı yalnızca soğuk demirdir. Karar vermek için birkaç nefesin var."),
], [
    C("c23_kapi", "Kapının yanındaki gölgede bekleyen Sevra'ya yaklaş.", I[24], flags=["sevra_kapiyi_tuttu", "sevra_fedakarlik"], req=["sevra_muttefik"], resp=[
        V("Rahibe Sevra", "Git. Ben kapıyı kilitlerim; onlar bana vurur, sana değil. Bunu yedi yıldır beklediğim bir şey için yapıyorum: kardeşimin adına."),
        N("Anahtar halkası elinde titriyor; kapıyı senin geçmene yetecek kadar aralayıp kendisi geri çekiliyor.")]),
    C("c23_kendin", "Kapıyı kendin kır.", I[24], flags=["manastirdan_kacildi"], stats={"health": -6}),
]))

scenes.append(scene(I[24], "Manastırın Dışı", "manastir_disi", None, "amb_kul_ruzgari", [
    N("Arka kapıdan çıktığında soğuk, keskin bir rüzgâr seni karşılıyor. Yamaç aşağıya doğru kaygan taşla iniyor; gökyüzü ağarıyor. Geride Manastır'ın çanları yavaş yavaş susuyor."),
], [
    C("c24_dinlen", "Soluklanmak için bir kaya çıkıntısına otur.", I[25], flags=["manastir_disinda_dinlenildi"], stats={"health": 14}),
    C("c24_yemek", "Kaçarken kapıp çıkardığın kuru ekmeği ve su tulumunu aç.", I[24], flags=["kacista_ekmek_yenildi"], forbid=["kacista_ekmek_yenildi"], stats={"hunger": 18, "thirst": 14}, stay=True, resp=[
        N("Ekmek kül tadında ama midene iniyor; tulumun suyu soğuk ve yeterli. Ayakta dururken bile gözlerin kapanmak istiyor.")]),
    C("c24_yuru", "Duraksamadan yamaca in.", I[25]),
]))

scenes.append(scene(I[25], "Kırık Köprü Yamacı", "kirik_kopru_yamaci", None, "amb_sur_ruzgar", [
    N("Yamacın dibinde nehir yatağı, nehrin üstünde yarısı çökmüş taş bir köprü. Köprünün ötesinde gökyüzünü delen koyu bir silüet: Siyah Kule. Her pencere bir göz."),
], [
    C("c25_su_ic", "Nehirden su doldur.", I[25], flags=["kopru_nehri_ici"], forbid=["kopru_nehri_ici"], stats={"thirst": 26, "hunger": 6}, stay=True, resp=[
        N("Su buz gibi, ama temiz. İçtiğin her yudum diline soğuk demir tadı bırakıyor.")]),
    C("c25_ilerle", "Köprünün gölgesinde konaklayacak yer ara.", I[26]),
]))

scenes.append(scene(I[26], "Beşinci Gün Sonu", "kirik_kopru_kampi", None, "amb_kul_ruzgari", [
    N("Köprünün altındaki kemerde küçük bir ateş. Üstünde Siyah Kule gece boyunca gökyüzünü kesiyor. Zar avucunda artık sadece atmıyor; yazıyor: her atışta bir kelime belirmek için ışıyor."),
    V("Kendi Sesin", "Beşinci gün bitti. Sırrı öğrendin. Şimdi kulenin önündeki köprüyü geçmek, diğer her şeyden zor."),
], [
    C("c26_dinlen", "Ateşin başında uyu.", NEXT_DAY, flags=["besinci_gun_tamamlandi"]),
    C("c26_not", "Gün boyu öğrendiklerini kendi defterine yaz.", NEXT_DAY, flags=["besinci_gun_tamamlandi", "defter_yazildi"]),
], hub=True))


# --- FAZ 5: zar açığı kapatma ve Sevra zar yönlendirmesi (tek doğruluk kaynağı bu dosya)
for _s in scenes:
    for _c in _s["choices"]:
        if _c["id"] == "c08_vesk_kemik":
            for _o in _c["dice_outcomes"].values():
                _o["set_flags"] = list(_o["set_flags"]) + ["vesk_kemik_denendi"]
        if _c["id"] == "c16_kaide":
            for _o in _c["dice_outcomes"].values():
                _o["set_flags"] = list(_o["set_flags"]) + ["kaide_denendi"]
        if _c["id"] == "c10_zar":
            for _b in ("1-6", "7-15"):
                _c["dice_outcomes"][_b]["next_scene_id"] = I[12]
