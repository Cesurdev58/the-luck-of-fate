# -*- coding: utf-8 -*-
"""6. Gün — Kırık Köprü ve Siyah Kule'nin Eteği."""
from functools import partial
from day4_kit import C, R, N, V, scene as _scene

scene = partial(_scene, day=6)
I = {
    1: "d6_s01_kirik_kopru_sabahi", 2: "d6_s02_savas_kampi", 3: "d6_s03_ikmal_cadiri", 4: "d6_s04_halk_meclisi",
    5: "d6_s05_ittifak_karari", 6: "d6_s06_vael_ordusu", 7: "d6_s07_vael_niyeti", 8: "d6_s08_vael_karari",
    9: "d6_s09_halk_barikati", 10: "d6_s10_barikat_savunmasi", 11: "d6_s11_barikat_sonrasi",
    12: "d6_s12_ucurum_zincirleri", 13: "d6_s13_firtina", 14: "d6_s14_kule_temelleri",
    15: "d6_s15_kule_avlusu", 16: "d6_s16_mira_ile", 17: "d6_s17_gecmisin_perdesi", 18: "d6_s18_parcalar",
    "14a": "d6_s14a_ortak_yol", "14b": "d6_s14b_darya_yuzlesmesi", "14c": "d6_s14c_avlu_nobeti",
    19: "d6_s19_basrahip_baskini", 20: "d6_s20_yoldas_son_sinav", 21: "d6_s21_kapi_muhurlenir", 22: "d6_s22_gun6_sonu",
}
NEXT_DAY = "d7_s01_siyah_kule_ic"
R14A = I["14a"]
scenes = []

scenes.append(scene(I[1], "Kırık Köprü'de Sabah", "kirik_kopru_sabahi", None, "amb_kopru_nehir", [
    N("Sabah sisi köprünün çökmüş kemerlerinden yükseliyor. Siyah Kule'ye giden tek geçit bu: yarısı nehre dökülmüş, kalanı zincir ve kalasla tutturulmuş. Köprünün ucunda üç ayrı ordu birbirine bakıyor."),
    N("Kül Müritleri köprünün kule tarafını tutuyor. Sağ yakada Lonca'nın paralı askerleri, parlak miğferleriyle, Vael'in sancağı altında. Sol yakada ise kervan kavşağından ve köylerden toplanmış, ne bulduysa elinde silah yapmış bir halk kalabalığı."),
    V("Kendi Sesin", "Altıncı gün. Üç taraf, tek köprü. Hangisiyle yürüyeceğin seni ve Mira'yı belirleyecek."),
], [
    C("c01_kampa", "Halk safındaki kampa doğru yürü.", I[2]),
], hub=False))

scenes.append(scene(I[2], "Savaş Kampı", "savas_kampi", "halk_sozcusu_ilke", "amb_ates_citirtisi", [
    N("Kamp kurutulmuş çamurdan siperler ve yırtık çadırlardan oluşuyor. Kadınlar ekmek bölüyor, yaşlılar mızrak bileyliyor. Kalabalığın arasından sana tanıdık gelen yüzler çıkıyor: kurtardığın, yardım ettiğin, gözünden geçen insanlar."),
    V("İlke", "Ben İlke, bu kalabalığın sözcüsü. Köprüyü geçmek istiyoruz; Kule'nin kapısı açıksa ya da bizi içeri alacaksa, yoksa bile. Sen kimin tarafındasın?"),
], [
    C("c02_halk_destek", "Konvoydan kurtardığın insanları hatırlat; onların desteğini iste.", I[2], flags=["halk_destek_verdi"], req=["merhamet_6"], stay=True, resp=[
        V("İlke", "Halvard'ı kurtaran sensin. Adın kamp ateşlerinde dolaşıyor. Yüz kişi daha geliyor bu sabah."),
        N("Yan taraftan kurtarılan yaşlı taş ustasının sesi duyuluyor: 'Biz borcumuzu öderiz, yolcu.'")]),
    C("c02_yelda_merhem", "Şifacı Yelda'nın gönderdiği merhemi al.", I[2], flags=["yelda_merhem_aldi"], req=["yelda_dostu"], grant=["sifa_merhemi"], stay=True, resp=[
        V("İlke", "Yelda'nın çırağı bu sabah geldi. 'Sana borcu olan kişi' demiş. Al, ücretsiz.")]),
    C("c02_vesk_gecit", "Vesk'in bıraktığı gizli geçit haritasını al.", I[2], flags=["vesk_gecit_haritasi"], req=["vesk_yardim_etti"], stay=True, resp=[
        V("İlke", "Müritlerden biri bir harita bıraktı: köprünün altında zincir merdiveni. Adı Vesk.")]),
    C("c02_kazan", "Kampın ortak kazanından bir kase yemek al.", I[2], flags=["kamp_kazani_icildi"], forbid=["kamp_kazani_icildi"], stats={"hunger": 18, "thirst": 13}, stay=True, resp=[
        V("İlke", "Herkes payını veriyor, kimse fazlasını almıyor. Sen de al; yarın iki kişilik yürüyeceksin.")]),
    C("c02_sar", "Kampın şifacılarına yaralarını sardır.", I[2], flags=["kamp_sifacisi_sardi"], forbid=["kamp_sifacisi_sardi"], stats={"health": 16}, stay=True, resp=[
        N("Genç bir şifacı yaralarına kaynamış ot ve bez uyguluyor; elleri yorgun ama seri. Bu kampta kimsenin tek yarası yok.")]),
    C("c02_devam", "Kamp içini dolaşıp hazırlık yap.", I[3]),
], hub=True))

scenes.append(scene(I[3], "Son İkmal", "savas_kampi", "gezgin_kacakci_dagar", "amb_pazar_mirilti", [
    N("Kamp kenarında Dağar'ın arabası: nasıl geldiğini sormuyorsun. Çuvallar, matara ve bir kutu panzehir. 'Son satış, yolcu. Kule'den dönenler alışveriş yapmaz.'"),
], [
    C("c03_su", "Su Matarası satın al.", I[3], gold=8, stats={"gold": -8}, grant=["su_matarasi"], stay=True, resp=[V("Dağar", "Sekiz altın. Temiz, kaynak suyu.")]),
    C("c03_et", "Kurutulmuş Et satın al.", I[3], gold=10, stats={"gold": -10}, grant=["kurutulmus_et"], stay=True, resp=[V("Dağar", "On altın. Bu kıtlıkta kalan son kuru et.")]),
    C("c03_panzehir", "Panzehir satın al.", I[3], gold=14, stats={"gold": -14}, grant=["panzehir"], stay=True, resp=[V("Dağar", "On dört. Sağlık konusunda pazarlık etmem.")]),
    C("c03_merhem", "Şifa Merhemi satın al.", I[3], gold=12, stats={"gold": -12}, grant=["sifa_merhemi"], stay=True, resp=[V("Dağar", "On iki. Yara için en iyisi, ama yarayı açan sen olursan tersini yapar.")]),
    C("c03_devam", "Meclise git.", I[4]),
], hub=True))

scenes.append(scene(I[4], "Halk Meclisi", "halk_meclisi", "halk_sozcusu_ilke", "amb_ates_citirtisi", [
    N("Kampın ortasına bir ateş yakılmış, çevresinde yüzlerce yüz. İlke ellerini kaldırıyor, sessizlik oluyor. Halkın gücü senin önceki seçimlerinle ölçülüyor: kim kurtulmuş, kim yardım görmüş, kim terk edilmiş."),
], [
    C("c04_corba", "Meclis ateşinde paylaşılan çorbadan iç.", I[4], flags=["meclis_corbasi_icildi"], forbid=["meclis_corbasi_icildi"], stats={"hunger": 10, "thirst": 8}, stay=True, resp=[
        V("İlke", "Kazan herkesin. Yarın kimin sofrası kalmayacak, bilmiyoruz; bugün hepimiz doyuyoruz.")]),
    C("c04_merhamet", "Halka kurtarılan insanlardan söz et; yan yana durmalarını iste.", I[5], flags=["halk_guclu"], req=["merhamet_6"]),
    C("c04_sevra", "Sevra'nın kapıyı tuttuğunu anlat; müritlerin bir kısmı da yanımızda olabilir de.", I[5], flags=["halk_guclu", "muritler_tereddutte"], req=["sevra_fedakarlik"]),
    C("c04_kuru", "Yalnızca kısa konuş; çıkarıp planı anlat.", I[5], flags=["halk_cilis"]),
], hub=True))

scenes.append(scene(I[5], "İttifak Kararı", "savas_kampi", None, "amb_kopru_nehir", [
    N("Köprüyü nasıl geçeceksin? Lonca'nın demir miğferlileriyle ezerek geçebilirsin; halkla omuz omuza bir yol açabilirsin; ya da köprünün altındaki zincirlerden, gölge gibi tırmanabilirsin."),
], [
    C("c05_lonca", "Vael'in ordusuyla köprüye yüklen.", I[6], flags=["rota_lonca"], req=["lonca_anlasmasi", "vael_muhru_alindi"], forbid=["rota_halk", "rota_golge"]),
    C("c05_halk", "Halkla birlikte barikatı kır.", I[9], flags=["rota_halk"], req=["halk_guclu"], forbid=["rota_lonca", "rota_golge"]),
    C("c05_halk_cilis", "Halkın az sayısıyla savunmaya geç.", I[9], flags=["rota_halk", "halk_zayif_gecis"], req=["halk_cilis"], forbid=["rota_lonca", "rota_golge"]),
    C("c05_golge", "Köprünün altındaki uçurum zincirlerinden tırman.", I[12], flags=["rota_golge"], forbid=["rota_lonca", "rota_halk"]),
]))

# --- Rota A: Lonca
scenes.append(scene(I[6], "Vael'in Ordusu", "lonca_ordugah", "vael_kule_onunde", "amb_lonca_salonu", [
    N("Lonca ordugâhı kuru, düzenli, soğuk. Vael çadırının önünde bir masada duruyor; masanın üstünde harita, köprü ve kule çizimi. Yanında yüzlerce miğfer, demir göğüslük. Yüzünde alışılmış iş gülümsemesi."),
    V("Vael", "Mührü getirmişsin. Akıllı. Köprüyü beraber alalım; Kule'nin içine ilk ben gireceğim, sen arkamdan."),
], [
    C("c06_muhru_ver", "Kontrol Mührü'nü Vael'e uzat.", I[7], flags=["vael_muhru_verildi"]),
    C("c06_tut", "Mührü bir sonraki karara kadar yanında tut.", I[7], flags=["vael_muhru_tutuldu"]),
]))

scenes.append(scene(I[7], "Vael'in Gerçek Niyeti", "lonca_ordugah", "vael_kule_onunde", "amb_pusu_sessizlik", [
    N("Köprü geçişi başlıyor. İlk dalgada Lonca halkı ezip geçiyor; mızrak sesleri, çığlıklar, çamurda düşen bedenler. Vael'in yüzünde tek kırışık yok."),
    V("Vael", "Taş'ı kırmayacağım. Taş'ın başına ben geçeceğim. Fısıltı Korusu'nun kervanı bana ödeyecek; Drakmor'un tüm kaderi benim tartımda olacak."),
], [
    C("c07_karsi", "Vael'e karşı çık; kılıcını çek.", I[8], flags=["vael_karsi_cikildi", "vael_ihanet_kule"], stats={"health": -8}),
    C("c07_ortak", "Vael'e ortak ol; mührün gücünü onunla paylaş.", I[8], flags=["vael_ortagi", "gaddar_secim_vael"], stats={"gold": 25}),
]))

scenes.append(scene(I[8], "Köprünün Ortası", "kirik_kopru_orta", None, "amb_kopru_nehir", [
    N("Köprünün ortasında Lonca ordusu halkın çocuklarına, yaşlılarına çarpıyor. Çığlıklar, çığlıklar. Kararın sana ağır geliyor."),
], [
    R("c08_zincir", "Köprü zincirlerini kılıçla kes; Lonca'nın ilerleyişini durdur.", I[15], [
        ("Zincir kopuyor ama köprü sarsılıyor; bir kalas ayağını eziyor.", {"health": -18}, ["kopru_zinciri_koptu"]),
        ("Zinciri kesiyorsun; Lonca'nın yarısı çekiliyor.", {"health": -8}, ["kopru_zinciri_koptu"]),
        ("Zincirler gıcırdayarak gevşiyor.", {}, ["kopru_zinciri_koptu"]),
        ("Köprü bir yana yatıyor; Lonca ordusu geri çekiliyor.", {}, ["kopru_zinciri_koptu", "lonca_yenildi"]),
        ("Zincir bir hamlede kopuyor, Vael'in sancağı nehre düşüyor; halk haykırıyor.", {"fate_tokens": 1}, ["kopru_zinciri_koptu", "lonca_yenildi", "vael_sancagi_dustu"]),
    ], "combat"),
    C("c08_gec", "Çatışmaya girmeden köprünün kenarından geç.", I[15], flags=["kopru_kenardan_gecildi"], stats={"health": -4}),
]))

# --- Rota B: Halk
scenes.append(scene(I[9], "Halk Barikatı", "halk_barikati", "halk_sozcusu_ilke", "amb_sur_ruzgar", [
    N("Kül Müritleri köprünün kule ucuna barikat kurmuş: kalaslar, kemik zincirler, ön safta mızraklılar. Halk senin etrafında diziliyor. Ellerinde ne varsa: tırmık, çomak, kemik kılıç."),
    V("İlke", "Önde sen yürü, biz arkandan yürürüz. Ama sen önde olmazsan yürümeyiz."),
], [
    C("c09_ileri", "Halkın önüne geç ve köprüye doğru yürü.", I[10]),
]))

scenes.append(scene(I[10], "Barikatı Savunmak", "halk_barikati", None, "amb_pusu_sessizlik", [
    N("Müritler karşı koyuyor, okları gökyüzünü çiziyor. Halk senin arkandan ilerliyor ama kalkan olarak sen varsın. Her saniye bir hayat, her hamle bir sayı."),
], [
    R("c10_savun", "Halkın önünde barikatı savun.", I[11], [
        ("Oklar omzuna ve kalçana saplanıyor; halkın üçte biri yere düşüyor.", {"health": -22}, ["halk_agir_kayip"]),
        ("Barikatı yarıp geçiyorsunuz ama yaralısı çok.", {"health": -11}, ["halk_kayip_verdi"]),
        ("Müritler çekiliyor, halk ilerliyor.", {"health": -4}, ["barikat_asildi"]),
        ("Kılıcın müritlerin ön safını yarıyor; halk haykırarak geçiyor.", {}, ["barikat_asildi", "halk_cesaretli"]),
        ("Halk ve sen tek vücut olup barikatı yıkıyorsunuz; müritlerin yarısı silah bırakıyor.", {"fate_tokens": 1}, ["barikat_asildi", "halk_cesaretli", "muritler_silah_birakti"]),
    ], "combat"),
]))

scenes.append(scene(I[11], "Barikatın Ardı", "halk_barikati", "halk_sozcusu_ilke", "amb_ates_citirtisi", [
    N("Barikatın ardında yaralıların arasında İlke, elleri kanlı. Köprünün ötesi açık; ama halkın sesi kısık."),
    V("İlke", "Yaralıları sarıyoruz. Sen git; kuleye bir kapı bul. Biz arkandan kapıyı tutarız."),
], [
    C("c11_sar", "Yaralılara su dağıt, sar.", I[11], flags=["halk_yaralilari_sarildi", "merhamet_9"], stats={"thirst": -3}, stay=True, resp=[N("Yarayı sarıyor, su veriyorsun. Kimse konuşmuyor; konuşmaya yetecek nefesleri yok.")]),
    C("c11_ilerle", "Köprünün ötesine geç.", I[15]),
]))

# --- Rota C: Gölge
scenes.append(scene(I[12], "Uçurum Zincirleri", "ucurum_zincirleri", None, "amb_sur_ruzgar", [
    N("Köprünün altında nehir, karanlık sisin dibinde görünmez olmuş; yalnızca derin, siyah bir boşluk var. Eski zincirler köprü payandalarından aşağıya sarkıyor, rüzgârda tıkırdıyor. Kule'nin temeline kadar uzanan bir demir ağ."),
], [
    C("c12_harita", "Vesk'in bıraktığı haritayı kullan.", I[13], flags=["zincir_haritayla_gecildi"], req=["vesk_gecit_haritasi"]),
    C("c12_in", "Zincirlere tutunup aşağıya sark.", I[13]),
]))

scenes.append(scene(I[13], "Fırtına", "ucurum_zincirleri", None, "amb_kule_ruzgar", [
    N("Zincirlerin ortasındayken fırtına kopuyor. Rüzgâr seni sallıyor, zincirler buz tutuyor, parmakların uyuşuyor. Aşağıdaki boşluk seni çağırıyor."),
], [
    R("c13_tirman", "Fırtınada zincirlere sıkı tutunup tırman.", I[14], [
        ("Bir zincir kopuyor; düşerken diğerini yakalıyorsun, kolun çıkıyor.", {"health": -20}, ["firtina_yaralandi"]),
        ("Buz elini yırtıyor; ama tırmanmaya devam ediyorsun.", {"health": -9, "thirst": -4}, []),
        ("Fırtına dinene kadar zincirde asılı kalıp yukarı çıkıyorsun.", {"thirst": -3}, []),
        ("Zincirleri doğru sırayla tutuyorsun; fırtına seni geçiriyor.", {}, []),
        ("Rüzgâr dönüyor ve seni doğrudan temele itiyor. Zincirlerin ucunda bir kapı var.", {"fate_tokens": 1}, ["kule_gizli_kapisi_bulundu"]),
    ], "survival"),
    R("c13_golge", "Gölge gibi zincirin gölgesine sığınarak ilerle.", I[14], [
        ("Zincir sarsılıyor, bir müritin gözü sana dönüyor; ok sağ omzuna giriyor.", {"health": -16}, ["firtina_yaralandi"]),
        ("Müritler seni görmüyor ama fırtına seni dövüyor.", {"health": -7}, []),
        ("Gölgelerde sessizce ilerliyorsun.", {}, []),
        ("Fırtına seni gizliyor; kimse fark etmiyor.", {}, []),
        ("Gölgeler seni temele kadar taşıyor; gizli bir kapı açılıyor.", {"fate_tokens": 1}, ["kule_gizli_kapisi_bulundu"]),
    ], "stealth"),
]))

scenes.append(scene(I[14], "Kule Temelleri", "kule_temelleri", None, "amb_kule_ruzgar", [
    N("Zincirlerin ucu kulenin temelinde bir taş platforma varıyor. Temelin duvarında eski bir kapı; sürgüsü içeriden çekilmiş, kimse yok. Rüzgâr kapıdan içeri, kule avlusuna doğru uzanıyor."),
], [
    C("c14_gir", "Kapıdan avluya gir.", I[15]),
]))

# --- Darya ayrılık kontrolü
scenes.append(scene(I["14a"], "Köprünün Ötesi", "kule_avlusu_girisi", None, "amb_kule_ruzgar", [
    N("Köprü geride kaldı; kule avlusunun kapısına birkaç adım var. Yürürken son günlerde verdiğin kararların ağırlığını hissediyorsun."),
    N("Rüzgâr ölü bir nehrin kokusunu taşıyor; avlunun kapısındaki iki taş nöbetçi, sen yaklaştıkça sessizce başını çeviriyor."),
], [
    C("c14a_darya_koru", "Darya'nın bakışını karşıla; konvoyu terk ettiğin geceyi hatırla.", I["14b"], req=["yoldas_darya", "gaddar_secim_koru"]),
    C("c14a_darya_vael", "Darya'nın bakışını karşıla; Vael'le yaptığın ortaklığı hatırla.", I["14b"], req=["yoldas_darya", "gaddar_secim_vael"]),
    C("c14a_devam", "Mira'nın beklediği avluya yürü.", I["14c"], forbid=["gaddar_secim_koru", "gaddar_secim_vael"]),
    C("c14a_devam_yalniz", "Mira'nın beklediği avluya yürü.", I["14c"], forbid=["yoldas_darya"]),
], hub=True))

scenes.append(scene(I["14b"], "Darya'nın Yüzleşmesi", "kule_avlusu_girisi", "yoldas_darya", "amb_kule_ruzgar", [
    V("Darya", "Dur. Bir şey soracağım ve dürüst cevap isterim. Kervan Kavşağı'ndan beri kaç kişiyi geride bıraktın?"),
    V("Darya", "Ben de bıraktım, yolcu. Bir köy yandı, ben baktım. Aynı yere geri dönmeyeceğim; seninle bile. Ya bana bunun bir bedeli olduğunu göster ya da yollarımız burada ayrılır."),
], [
    C("c14b_dinle", "Darya'yı sonuna kadar dinle.", I["14b"], flags=["darya_yuzlesme_dinlendi"], stay=True, resp=[
        V("Darya", "Kılıcımı masumun önüne koymak için taşıyorum. Masumun arkasından saklanan birinin yanında yürüyemem."),
        V("Darya", "Yanılıyorsam söyle. Ama bir kez söyle; ikincisine tahammülüm yok.")]),
    R("c14b_ikna", "Darya'ya seçimlerinin sebebini anlat; onu yanında tutmaya çalış.", I["14c"], [
        ("Darya sözünü bitirmene izin vermiyor; kılıcını kınından çıkarıp yere bırakıyor ve arkasını dönüyor.", {"health": -4}, ["darya_ayrildi", "yoldas_kaybedildi"], [], ["yoldas_darya", "yoldas_bag_guclu"]),
        ("Darya sana uzun uzun bakıyor, başını sallayıp kuleye yürümeden yön değiştiriyor.", {}, ["darya_ayrildi", "yoldas_kaybedildi"], [], ["yoldas_darya", "yoldas_bag_guclu"]),
        ("Darya tereddüt ediyor; kalıyor ama aranızdaki bağ eskisi gibi değil.", {}, ["darya_tereddutlu"], [], ["yoldas_bag_guclu"]),
        ("Darya iç çekiyor: 'Bir kez daha.' Yanında yürümeye devam ediyor.", {}, ["darya_ikna_edildi"]),
        ("Darya kılıcını göğsüne vurup selam duruyor: 'Hatanı gördün. Yanındayım.' Yoldaşın bir kez daha sana inanıyor.", {"fate_tokens": 1}, ["darya_ikna_edildi", "yoldas_bag_guclu"]),
    ], "social"),
    C("c14b_ozur", "Yanlış yaptığını kabul et ve düzeltmeye söz ver.", I["14c"], flags=["darya_ozur_dilendi"], remove=["yoldas_bag_guclu"], stats={"fate_tokens": -1}),
    C("c14b_savun", "Kararlarını savun; kimseye hesap vermeyeceğini söyle.", I["14c"], flags=["darya_ayrildi", "yoldas_kaybedildi", "darya_hesap_sorulmadi"],
      remove=["yoldas_darya", "yoldas_bag_guclu"]),
]))

scenes.append(scene(I["14c"], "Avlu Nöbetçileri", "kule_avlusu_girisi", "tas_muhafizi", "amb_pusu_sessizlik", [
    N("Avlunun kapısına varmadan taş döşemenin üzerinde iki Taş Muhafızı hareketleniyor: gözleri kapalı, başları tam sana dönük. Aralarında Başrahip'in nöbetçi müritleri meşalelerle dizilmiş."),
    N("Mira'nın beklediği çeşme, nöbetçi halkasının ardında. Ya gücünle, ya gölgenle, ya sözünle geçeceksin; ama geçmen gerek."),
], [
    R("c14c_savas", "Muhafızlardan birinin kılıcını savuşturup halkayı yar.", I[15], [
        ("Taş kılıç omzuna iniyor; zorla halkanın dışına yuvarlanıyorsun.", {"health": -22}, ["nobeti_agir_yara"]),
        ("Muhafızı geri itiyorsun ama diğeri bacağını yaralıyor.", {"health": -11}, []),
        ("Halkayı yarıp avluya giriyorsun.", {"health": -4}, []),
        ("Muhafızın tökezlemesinden yararlanıp temiz geçiyorsun.", {}, []),
        ("Kılıcın Muhafız'ın göğsündeki çatlağa denk geliyor; taş gövde dağılıyor ve müritler geri çekiliyor.", {"fate_tokens": 1}, ["nobeti_muhafiz_yikildi"]),
    ], "combat"),
    R("c14c_golge", "Meşalelerin ışığından kaçınıp halkanın arkasından süzül.", I[15], [
        ("Bir meşale yüzünü aydınlatıyor; ok kolunu sıyırıp yamaçtan atıyor.", {"health": -17}, ["nobeti_agir_yara"]),
        ("Gölgen duvara düşüyor; seni görmeyen bir mürit sadece bir tekme savuruyor.", {"health": -6}, []),
        ("Gölgeden gölgeye geçip avluya sızıyorsun.", {}, []),
        ("Nöbet değişim anını yakalayıp temiz geçiyorsun.", {}, []),
        ("Bir mürit meşalesini bilerek yere indiriyor; sana yol açan, sessiz bir el.", {"fate_tokens": 1}, ["nobeti_murit_yol_acti"]),
    ], "stealth"),
    R("c14c_soz", "Muhafızlara Taş'ın yedinci yolcusu olduğunu söyle; sana kapıyı açmalarını iste.", I[15], [
        ("Muhafız yalanı hissediyor; taş yumruğu karnına iniyor.", {"health": -19, "fate_tokens": -1}, ["nobeti_agir_yara"]),
        ("Muhafızlar tereddüt ediyor ama müritler sana saldırıyor; yaralı geçiyorsun.", {"health": -8}, []),
        ("Muhafızlar bir adım çekiliyor; geçidi açıyorlar.", {}, []),
        ("Zar avucunda parlayınca Muhafızlar başlarını eğiyor.", {}, ["nobeti_zar_gosterildi"]),
        ("Muhafızlardan biri taş sesiyle 'Yedinci' diyor ve kenara çekiliyor; müritler dizlerinin üstüne çöküyor.", {"fate_tokens": 1}, ["nobeti_zar_gosterildi", "nobeti_muhafiz_egildi"]),
    ], "social"),
]))

# --- Merge: Mira
scenes.append(scene(I[15], "Kule Avlusu", "kule_avlusu", "mira", "amb_kule_ruzgar", [
    N("Kule avlusu geniş, taş zeminli, ortada kırık bir çeşme. Çeşmenin başında bir kadın duruyor: sana benzeyen yüz, çatlak yanağı soldan sağa iniyor. Bu sefer gölgesi var."),
    V("Mira", "Yedinci kez. Yedinci kez seni buraya çektiler. Seni kurtarmak için kaçtım; ama çağırdılar."),
], [
    C("c15_yaklas", "Mira'ya yaklaş.", I[16], flags=["mira_iz_bulundu", "mira_ile_bulusuldu"]),
]))

scenes.append(scene(I[16], "Mira'yla", "kule_avlusu", "mira", "amb_ruya_fisilti", [
    N("Mira seni görünce dizlerinin üstüne çöküyor, ellerinle yüzünü kapatıyor. Sonra başını kaldırıp hiç söylemediği bir şey söylüyor."),
    V("Mira", "Küçükken ikimiz de aynı kemik işaretiyle doğduk, hatırlıyor musun? Bir yüzün çatlaması gerekiyordu. Ben yüz oldum."),
], [
    C("c16_dinle", "Mira'yı sessizce dinle.", I[16], flags=["mira_dinlendi"], stay=True, resp=[
        V("Mira", "Taş bir yüzün çatlaksız kalmasını istedi. Ben çatlağı seçtim; çünkü seçmezsem sen çatlayacaktın."),
        V("Mira", "Her seferinde seni getirdiler. Her seferinde kaçtım. Her seferinde yeniden denedim.")]),
    C("c16_gunluk", "Kule Günlüğü'nü göster.", I[16], flags=["mira_gunluk_gordu"], req=["kule_gunlugu_bulundu"], stay=True, resp=[
        V("Mira", "Bu senin el yazın. 'Yarın' tarihli. Bir öncekin bunu buraya bırakmış. İşte son sayfa.")]),
    C("c16_maske", "Taş Maske'yi göster.", I[16], flags=["mira_maske_gordu"], req=["kule_maskesi_bulundu"], stay=True, resp=[
        V("Mira", "Benim yüzüm. Ama taştan. Yüzümü ben çatlattım; ama sen bunu hatırlamamışsın.")]),
    C("c16_devam", "Mira'nın elini tut.", I[17]),
]))

scenes.append(scene(I[17], "Geçmişin Perdesi", "kule_avlusu", "mira", "amb_ruya_fisilti", [
    N("Mira seni çeşmenin yanına çekiyor, kırık taşın üstüne oturtuyor. Bir sır paylaşıyor: kendi yüzünü kırdığında bir kemik parçası düşmüş. O parçalar Drakmor'a dağılmış."),
], [
    C("c17_kemikler", "Üç kemik parçasını Mira'nın önüne koy.", I[18], flags=["gercek_final_kilidi_acildi", "uc_kemik_birlesti"], req=["tespih_parcasi_alindi", "murit_kemik_parcasi", "cocugun_kemik_parcasi"]),
    C("c17_kemikler_kaide", "Manastırın kaidesinden çıkardığın parçayla birlikte üç kemiği Mira'nın önüne koy.", I[18], flags=["gercek_final_kilidi_acildi", "uc_kemik_birlesti", "kaide_kemigi_birlesti"], req=["tespih_parcasi_alindi", "murit_kemik_parcasi", "kaide_kemik_parcasi"], forbid=["cocugun_kemik_parcasi"]),
    C("c17_eksik", "Elindeki parçalarla Mira'ya durumu anlat.", I[18], flags=["kemikler_eksik"]),
]))

scenes.append(scene(I[18], "Parçalar", "kule_avlusu", "mira", "amb_ates_citirtisi", [
    N("Mira anlattıklarına ve varsa getirdiğin kemik parçalarına bakıyor; gözlerinde uzun zamandır görmediğin bir ışık. Ya da hiç görmediğin."),
], [
    C("c18_kapi", "Mira: 'Taş'ı kapatmak zorunda değiliz. Arkasındaki kapıyı kırabiliriz.'", I[19], flags=["mira_kapiyi_dedi"], req=["gercek_final_kilidi_acildi"], stay=False),
    C("c18_hazirlan", "Başrahip'in gelişini beklemeden kapıya yönel.", I[19]),
]))

scenes.append(scene(I[19], "Başrahip'in Baskını", "kule_avlusu", "basrahip_sesi", "amb_kapi_gong", [
    N("Avlunun kapıları gürleyerek açılıyor. Başrahip, yanında Taş Muhafızları; hepsi taştan zırhlı, gözleri kapalı. Müritler arkalarında yayılıyor. Kule'nin ana kapısı kapanmaya başlıyor."),
    V("Başrahip", "Yedinci döngü bitiyor. Otuz altıncı, Taş'a dön."),
], [
    R("c19_kos", "Mira'yla birlikte kapıya doğru koş.", I[20], [
        ("Taş Muhafızlarından biri Mira'yı yakalıyor; onu kurtarırken sırtına darbe yiyorsun.", {"health": -23}, ["kosuda_agir_yara"]),
        ("Müritlerin oklarından kaçarken yaralanıyorsun.", {"health": -11}, []),
        ("Avlu boyunca koşup kapıya zar zor ulaşıyorsunuz.", {"thirst": -3}, []),
        ("Koşarken Mira'yı çekip kestirme bir geçide dalıyorsun.", {}, []),
        ("Koşunun ortasında Zar parlıyor; Başrahip'in sesi bir an kesiliyor ve kapıya engelsiz varıyorsunuz.", {"fate_tokens": 1}, ["kosuda_zar_parladi"]),
    ], "survival"),
]))

scenes.append(scene(I[20], "Yoldaşın Son Sınavı", "kule_kapisi", None, "amb_yangin", [
    N("Kapının önünde son adımda bir yol var: biri kapıyı tutmalı. Yoldaşın ya da sen. Zaman daralıyor."),
], [
    C("c20_sadik", "Yoldaşının seni kapıdan içeri çekmesine izin ver.", I[21], flags=["yoldas_sadik"], req=["yoldas_bag_guclu"]),
    *[R(f"c20_zar_{n}", f"{ad} ile beraber kapıyı iterek içeri girmeye çalış.", I[21], [
        (f"{ad} düşüyor; kapı kapanırken son sözü yankılanıyor.", {"health": -10}, ["yoldas_dustu", "yoldas_kaybedildi"], [], [f"yoldas_{n}"]),
        (f"{ad} yaralı; kapıdan birlikte giriyorsunuz.", {"health": -8}, []),
        ("Kapıdan birlikte giriyorsunuz.", {}, []),
        (f"{ad} seni çekip içeri alıyor.", {}, ["yoldas_sadik"]),
        (f"Kapı kapanmadan {ad} seni de içeri itiyor; Mira da yanınızda.", {"fate_tokens": 1}, ["yoldas_sadik"]),
    ], {"darya": "combat", "pip": "stealth", "marn": "lore"}[n], req=[f"yoldas_{n}"]) for n, ad in (("darya", "Darya"), ("pip", "Pip"), ("marn", "Marn"))],
    R("c20_yalniz", "Tek başına kapıyı tutup içeri atıl.", I[21], [
        ("Kapı omzunu eziyor; yarı baygın içeri sürükleniyorsun.", {"health": -24, "fate_tokens": -1}, ["yalniz_agir_bedel"]),
        ("Kapı seni yaralıyor ama içeri giriyorsun.", {"health": -12}, []),
        ("Kapıdan son anda geçiyorsun.", {"health": -4}, []),
        ("Kapı seni geçiriyor.", {}, []),
        ("Kapı kapanırken elini taşa vuruyorsun; kapı kendiliğinden bir an duruyor.", {"fate_tokens": 1}, ["kapi_zar_durdurdu"]),
    ], "survival"),
]))

scenes.append(scene(I[21], "Kapı Mühürleniyor", "kule_ici_giris", "mira", "amb_kule_ruzgar", [
    N("Kule kapısı ardınızdan kapanıyor. Taş gürültüyle yerine otururken zaman bir an donuyor; dışarıdaki çığlıklar bir fısıltıya dönüşüyor. Geri dönüş yok."),
    V("Mira", "Artık tek yön var, kardeşim. Yukarı."),
], [
    C("c21_devam", "Kuleye ilk adımı at.", I[22], flags=["kule_kapisi_muhurlendi"]),
]))

scenes.append(scene(I[22], "Altıncı Gün Sonu", "kule_siginagi", "mira", "amb_ates_citirtisi", [
    N("Merdivenlerin altında sessiz bir sığınak. Küçük bir ateş; sağ kalanlar ve Mira. Dışarıdan hiçbir ses gelmiyor. Son kamp ateşinin başında Kader Zarı sıcak bir kor gibi atıyor."),
    V("Mira", "Yarın Taş'ın karşısına çıkacağız. Hazır mısın?"),
], [
    C("c22_ekmek", "Mira'nın çantasındaki kuru ekmeği ve suyu paylaş.", I[22], flags=["mira_ekmegi_paylasildi"], forbid=["mira_ekmegi_paylasildi"], stats={"hunger": 14, "thirst": 12}, stay=True, resp=[
        V("Mira", "Dün gece kuleye çıkarken buldum bunları. İkimizin bile yetmez, ama bölüşürüz.")]),
    C("c22_yara", "Mira'nın yaralarını sarmasına izin ver.", I[22], flags=["mira_yaralari_sardi"], forbid=["mira_yaralari_sardi"], stats={"health": 14}, stay=True, resp=[
        V("Mira", "Küçükken bana yaptığın gibi: önce acıtır, sonra geçer.")]),
    C("c22_hazir", "Mira'ya hazır olduğunu söyle.", NEXT_DAY, flags=["altinci_gun_tamamlandi", "mira_ile_hazir"]),
    C("c22_sessiz", "Sessizce ateşe bak; yarını düşün.", NEXT_DAY, flags=["altinci_gun_tamamlandi"]),
], hub=True))


# Köprü/rota sahnelerinin çıkışı Darya kontrol sahnesine bağlanır.
for _s in scenes:
    if _s["id"] in (I[8], I[11], I[14]):
        for _c in _s["choices"]:
            if _c["next_scene_id"] == I[15]:
                _c["next_scene_id"] = R14A
            for _o in (_c.get("dice_outcomes") or {}).values():
                if _o["next_scene_id"] == I[15]:
                    _o["next_scene_id"] = R14A
