# -*- coding: utf-8 -*-
"""7. Gün — Siyah Kule: Otuz Altı Yüzlü Hüküm ve 4 final."""
from functools import partial
from day4_kit import C, R, N, V, scene as _scene

scene = partial(_scene, day=7)
I = {
    1: "d7_s01_siyah_kule_ic", 2: "d7_s02_kul_yankisi", 3: "d7_s03_batak_yankisi", 4: "d7_s04_sehir_yankisi",
    5: "d7_s05_tas_muhafizi", "11b": "d7_s11b_merdiven_cokusu", 6: "d7_s06_basrahip_yolu", 7: "d7_s07_kilic_yolu", 8: "d7_s08_golge_yolu",
    9: "d7_s09_ad_yolu", 10: "d7_s10_basrahip_son_nefes", 11: "d7_s11_zirve_merdiveni", 12: "d7_s12_hukum_salonu",
    13: "d7_s13_tas_konusur", 14: "d7_s14_miranin_son_sozu", 15: "d7_s15_yoldasin_son_sozu",
    16: "d7_s16_sunak_tepkisi", 17: "d7_s17_son_karar", 18: "d7_s18_kafes_sinavi", 19: "d7_s19_irade_sinavi",
    20: "d7_s20_ending_death", 21: "d7_s21_ending_endless_loop", 22: "d7_s22_ending_peaceful_return",
    23: "d7_s23_ending_true_story_begins",
}
DEATH, LOOP, PEACE, TRUE = I[20], I[21], I[22], I[23]
TRACES = ["tespih_parcasi_alindi", "kule_gunlugu_bulundu", "murit_kemik_parcasi", "cocugun_kemik_parcasi",
          "sapel_parsomeni_alindi", "arsiv_gercegi_cozuldu", "kaide_kemik_parcasi"]
scenes = []


def route(choice, targets):
    """Zarlı seçimin her bandını ayrı sahneye bağlar (targets: 5 bant için hedef)."""
    for out, t in zip(choice["dice_outcomes"].values(), targets):
        out["next_scene_id"] = t
    return choice


scenes.append(scene(I[1], "Siyah Kule'nin İçi", "siyah_kule_ic", None, "amb_kule_ruzgar", [
    N("Kule'nin içi zamanın büküldüğü bir sarmal: merdivenler kendi üstüne kıvrılıyor, pencereler başka çağların gökyüzünü gösteriyor. Duvarlarda sıra sıra taş maskeler: önceki otuz beş yolcunun donmuş yüzleri. Hepsi gözlerini kapatmış; hepsi aynı yöne bakıyor."),
    V("Mira", "Burada her adım bir hatıra. Bakma, ama unutma. Üç oda bizi bekliyor; her biri kendi yolculuğumuzun yankısı."),
], [
    C("c01_yuru", "Merdivenlerden yukarı çık.", I[2]),
], hub=False))

scenes.append(scene(I[2], "Kül Köyü Yankısı", "yanki_odasi_koy", None, "amb_ruya_fisilti", [
    N("İlk oda bir köy meydanı: yanmış çatılar, külden insanlar. Kendi sesin ağlayan bir kadından geliyor: 'Gittin. Gittin ve bir şey yapmadın.' Ya da: 'Gittin ve kurtardın.' Yankı senin kararlarını ölçüyor."),
], [
    C("c02_koy_tilda", "Tilda'ya uzattığın ekmeği hatırla.", I[3], flags=["yanki_koy_merhamet"], req=["tilda_ya_yardim_edildi"], stats={"fate_tokens": 1}),
    C("c02_koy_garrik", "Garrik'i köprüden kurtarışını hatırla.", I[3], flags=["yanki_koy_merhamet"], req=["garrik_kurtuldu"], forbid=["tilda_ya_yardim_edildi"], stats={"fate_tokens": 1}),
    C("c02_koy_terk", "Garrik'i kaderine terk edişini hatırla; sesi dinle.", I[3], flags=["yanki_koy_gaddar"], req=["garrik_kaderine_terk_edildi"], stats={"health": -8}),
    C("c02_koy_tilda_terk", "Tilda'yı görmezden gelişini hatırla; sesi dinle.", I[3], flags=["yanki_koy_gaddar"], req=["tilda_gormezden_gelindi"], forbid=["garrik_kaderine_terk_edildi"], stats={"health": -8}),
    C("c02_merhamet", "Konvoydaki insanları hatırla; vicdanın rahat.", I[3], flags=["yanki_merhamet_gecti"], req=["merhamet_6"], stats={"fate_tokens": 1}),
    C("c02_gaddar", "Konvoyu terk ettiğini hatırla; sesi dinle.", I[3], flags=["yanki_gaddar_duyuldu"], req=["gaddar_secim_koru"], stats={"health": -8}),
    C("c02_gec", "Yankıya cevap vermeden yürü.", I[3]),
], hub=True))

scenes.append(scene(I[3], "Bataklık Yankısı", "yanki_odasi_batak", None, "amb_ruya_fisilti", [
    N("İkinci oda bataklık sisi. Sevra'nın ve Vesk'in sesleri birbirine karışıyor: biri yalvarıyor, öbürü soruyor. Yanan çocuk çığlığı bir yerlerden geliyor; sen bir yöne yürüyorsun."),
], [
    C("c03_sevra", "Sevra'nın kapıyı tuttuğunu hatırla.", I[4], flags=["yanki_sevra_dinlendi"], req=["sevra_fedakarlik"], stats={"fate_tokens": 1}),
    C("c03_vesk", "Vesk'in uzattığı anahtarı hatırla.", I[4], flags=["yanki_vesk_dinlendi"], req=["vesk_yardim_etti"], stats={"health": 3}),
    C("c03_gec", "Sislerin içinden geç.", I[4]),
], hub=True))

scenes.append(scene(I[4], "Şehir Yankısı", "yanki_odasi_sehir", None, "amb_ruya_fisilti", [
    N("Üçüncü oda altın ve gürültü: Kervan Kavşağı'nın pazar sesleri, Vael'in kahkahası, yoldaşlarının fısıltıları. Seçimlerin burada tartılıyor: Lonca'yla kurduğun anlaşma, yoldaşına olan sadakatin, kimi korudun, kimi sattın."),
], [
    C("c04_sadik", "Yoldaşının sadakatini hatırla.", I[5], flags=["yanki_sadakat_duyuldu"], req=["yoldas_sadik"], stats={"fate_tokens": 1}),
    C("c04_vael", "Vael'e karşı çıkışını hatırla.", I[5], flags=["yanki_vael_karsi"], req=["vael_karsi_cikildi"], stats={"health": 3}),
    C("c04_gec", "Yankıdan sessizce geç.", I[5]),
], hub=True))

scenes.append(scene(I[5], "Taş Muhafızı", "kule_zirve_oncesi", "tas_muhafizi", "amb_kapi_gong", [
    N("Merdivenin son sahanlığında yol kesiliyor: iki kat boyunda taş bir beden, gözleri kapalı ama başı seni izliyor. Başrahip'in Taş'a bağlı bedeni; her adımda zemin çatırdıyor."),
    V("Taş Muhafızı", "Otuz altıncı. Geri dön. Çatlak yüz kapanmalı."),
], [
    R("c05_atil", "Muhafız'ın kolunun altından kayarak sahanlığın ortasına atıl.", I[6], [
        ("Taş kol seni duvara çarpıyor; nefesin kesilip yarı baygın sürükleniyorsun.", {"health": -24}, ["muhafiz_agir_yara"]),
        ("Muhafız bacağına vuruyor; yerde yuvarlanıp geri kalkıyorsun.", {"health": -12}, []),
        ("Muhafız'ın ağırlığı yavaşlığı; ortasına kayıp çıkıyorsun.", {"health": -3}, []),
        ("Muhafız'ın başını kaldırdığı anda altından temiz geçiyorsun.", {}, []),
        ("Muhafız'ın kolu boşluğa sallanıyor; taş gövdesi taşı çatlatıyor ve Başrahip'in sesi bir an kesiliyor.", {"fate_tokens": 1}, ["muhafiz_sarsildi"]),
    ], "combat"),
    R("c05_sinsi", "Merdiven korkuluğuna tırmanıp Muhafız'ın arkasından süzül.", I[6], [
        ("Korkuluk ayağının altında çatlıyor; boşluğa sarkıp ağır yaralanıyorsun.", {"health": -20}, ["muhafiz_agir_yara"]),
        ("Taşlar kayıyor; omzunu yaralayarak sahanlığa çıkıyorsun.", {"health": -9}, []),
        ("Korkulukta dengeni bulup Muhafız'ın arkasına geçiyorsun.", {}, []),
        ("Taşın gıcırtısı Muhafız'ın uğultusunda kayboluyor; sessizce geçiyorsun.", {}, []),
        ("Korkuluktan Muhafız'ın göğsündeki levhayı görüp adını gizlice ezberliyorsun.", {"fate_tokens": 1}, ["muhafiz_levha_gorulmus"]),
    ], "stealth"),
], hub=False))

scenes.append(scene(I[6], "Başrahip ile Son Çarpışma", "kule_zirve_oncesi", "tas_muhafizi", "amb_pusu_sessizlik", [
    N("Muhafız seni durduramıyor; Başrahip'in sesi taş gövdesinden geliyor. Üç yol var: gücü kırmak, gücünü boşaltmak ya da adını söyleyip iradesini kırmak."),
], [
    C("c06_kilic", "Zırhını kırmak için doğrudan saldır.", I[7]),
    C("c06_golge", "Kemik zincirlerini kesip gücünü boşalt.", I[8]),
    C("c06_ad", "Gerçek adını okuyarak iradesini kır.", I[9]),
], hub=False))

scenes.append(scene(I[7], "Kılıç Yolu", "kule_zirve_oncesi", "tas_muhafizi", "amb_pusu_sessizlik", [
    N("Taş zırh kılıcının altında kıvılcım saçıyor. Her darbe seni kendi taş yumruğuna yaklaştırıyor."),
], [
    route(R("c07_zirh", "Zırhın çatlağına tüm gücünle vur.", I[10], [
        ("Taş yumruk seni duvara fırlatıyor; kaburgaların çatırdıyor. Yarı baygınken Mira'nın fırlattığı taş parçası Muhafız'ın göğsündeki çatlağa denk geliyor ve gövde çekirdeğinden çatlamaya başlıyor.", {"health": -32}, ["basrahip_agir_yara"]),
        ("Muhafız seni geri itiyor; derin bir yarayla yeniden dalıyorsun ve yaralı son darbenle göğsündeki çekirdeği çatlatıyorsun.", {"health": -16}, []),
        ("Zırh çatlıyor; yaralı ama ayaktasın.", {"health": -8}, ["basrahip_zirhi_catladi"]),
        ("Kılıcın çatlağa giriyor; zırh parçalanıyor.", {"health": -2}, ["basrahip_zirhi_kirildi"]),
        ("Kılıcın Muhafız'ın göğsündeki kemik zarı yarıyor; Başrahip'in sesi çığlığa dönüşüyor.", {"fate_tokens": 1}, ["basrahip_zirhi_kirildi", "basrahip_yenildi"]),
    ], "combat"), [I[10]] * 5),
    C("c07_darya", "Darya'nın kılıç dersini hatırla ve karşılık ver.", I[10], flags=["basrahip_darya_yolu"], req=["yoldas_darya", "darya_affedildi"]),
], hub=False))

scenes.append(scene(I[8], "Gölge Yolu", "kule_zirve_oncesi", "tas_muhafizi", "amb_pusu_sessizlik", [
    N("Muhafız'ın gövdesine bağlı kemik zincirler tavandan sunağa doğru uzanıyor. Her biri Taş'tan Başrahip'e güç taşıyor. Kesersen güç boşalır."),
], [
    R("c08_zincir", "Kemik zincirlerini gölgede kesmeye çalış.", I[10], [
        ("Bir zincir tepeni sıyırıyor; kafatasın sızlıyor. Yere düşerken eline geçen son zinciri kesiyorsun ve Muhafız'ın çekirdeği çatırdayarak çözülüyor.", {"health": -26}, ["basrahip_agir_yara"]),
        ("Zincirleri keserken gövdeye çarpıyorsun; son hamlede Mira'nın attığı kemik parçası çekirdeği çatlatıyor.", {"health": -12}, []),
        ("Zincirlerin yarısı kesiliyor.", {"health": -4}, ["basrahip_zayifladi"]),
        ("Zincirler sessizce çözülüyor.", {}, ["basrahip_zayifladi"]),
        ("Son zincir kesildiğinde Muhafız diz çöküyor; Başrahip'in gücü dağılıyor.", {"fate_tokens": 1}, ["basrahip_zayifladi", "basrahip_yenildi"]),
    ], "stealth"),
    C("c08_pip", "Pip'in kilit ustalığını kullanıp zincir mührünü aç.", I[10], flags=["basrahip_pip_yolu"], req=["yoldas_pip", "pip_borcu_kapandi"]),
    C("c08_maymuncuk", "Maymuncuk Yadigârı'yla zincir kilidini çöz.", I[10], flags=["basrahip_kilit_acildi"], unlocks=["lockpick"]),
], hub=False))

scenes.append(scene(I[9], "Ad Yolu", "kule_zirve_oncesi", "tas_muhafizi", "amb_arsiv_sessizlik", [
    N("Muhafız'ın göğsündeki taş levhada çok eski bir ad kazılı. Başrahip'in gerçek adı: birinci Yolcu'nun adı. Okursan iradesi kırılır."),
], [
    R("c09_ad", "Levhadaki adı yüksek sesle oku.", I[10], [
        ("Ad ağzında yanıyor; Muhafız'ın yumruğu sana iniyor. Yere düşerken adın son hecesini fısıldıyorsun ve çekirdek çatlayıp çözülüyor.", {"health": -24, "fate_tokens": -1}, ["basrahip_agir_yara"]),
        ("Adı yarım okuyorsun; Muhafız sarsılıyor ama devam ediyor, ta ki Mira kalan hecesini haykırana kadar; çekirdek çatlıyor.", {"health": -10}, []),
        ("Adı okuyorsun; Muhafız bir an duraklıyor.", {}, ["basrahip_duraksadi"]),
        ("Adı tam okuyorsun; taş gözler titriyor.", {}, ["basrahip_duraksadi", "basrahip_adi_okundu"]),
        ("Adı Başrahip'in kendi sesiyle söylüyorsun; Muhafız yere diz çöküyor.", {"fate_tokens": 1}, ["basrahip_adi_okundu", "basrahip_yenildi"]),
    ], "lore"),
    C("c09_marn", "Marn'ın tabletlerden öğrendiği adı hatırla.", I[10], flags=["basrahip_marn_yolu", "basrahip_adi_okundu"], req=["yoldas_marn", "marn_guvenildi"]),
    C("c09_sevra", "Sevra'nın fısıldadığı Birinci Yolcu'nun adını oku.", I[10], flags=["basrahip_sevra_yolu", "basrahip_adi_okundu"], req=["sevra_muttefik", "basrahip_adi_ogrenildi"]),
    C("c09_run", "Rünleri çözerek adı oku.", I[10], flags=["basrahip_run_yolu", "basrahip_adi_okundu"], skills=["irfan_run_okuyucu"]),
], hub=False))

scenes.append(scene(I[10], "Başrahip'in Son Sözleri", "kule_zirve_oncesi", "basrahip_sesi", "amb_kapi_gong", [
    N("Muhafız dağılıyor; taş parçaları merdivene saçılıyor. Kör Başrahip'in bedeni yere uzanıyor, yüzü gökyüzüne dönük."),
    V("Başrahip", "Taş susarsa Drakmor'u tutan hiçbir şey kalmaz. Ya dışarıdaki Mimarlar gelir, ya da bu diyar kendi ağırlığıyla çöker. Seçimini yap, Otuz Altıncı!"),
], [
    C("c10_dinle", "Başrahip'e bir şey sor.", I[10], flags=["basrahip_dinlendi"], stay=True, resp=[
        V("Başrahip", "Ben ilkiydim. Taş'a ilk yemin eden. Seninle aynı yüzü taşıyorum; ama yüzümü kırmadım, sakladım."),
        V("Başrahip", "Yüz kırılırsa kafes çatlar. Bunu bilmek yetmez; yapmak da gerekir.")]),
    C("c10_gec", "Başrahip'i bırakıp zirveye çık.", I[11]),
], hub=True))

scenes.append(scene(I[11], "Zirve Merdiveni", "zirve_merdiveni", "mira", "amb_ates_citirtisi", [
    N("Zirveye çıkan son merdivenin ortasında bir sahanlık. Mira arkana yaslanmış, yorgun; yaralarını sarıyor. Bir mum yanıyor. Burası son nefes alacağın yer."),
], [
    C("c11_su", "Mira'ya su matarasını uzat.", I[11], flags=["mira_su_verdi"], items=["su_matarasi"], consume=["su_matarasi"], stay=True, resp=[
        V("Mira", "Teşekkür ederim. Uzun zamandır kimse bana su vermedi.")]),
    C("c11_merhem", "Yaralarını Şifa Merhemi ile sar.", I[11], flags=["mira_yarasi_sarildi"], items=["sifa_merhemi"], consume=["sifa_merhemi"], stats={"health": 20}, stay=True, resp=[
        V("Mira", "Bu merhemi sende görünce şaşırmadım. Hep bir şeyleri bölüşürdün.")]),
    C("c11_ekmek", "Mira'yla kalan ekmeği ve suyu paylaş.", I[11], flags=["mira_son_ekmek"], forbid=["mira_son_ekmek"], stats={"hunger": 14, "thirst": 12}, stay=True, resp=[
        V("Mira", "Son bölüşme. Bundan sonra pay yok, yalnızca karar var.")]),
    C("c11_yara", "Mira'nın yaralarını sarmasına izin ver.", I[11], flags=["mira_son_sarma"], forbid=["mira_son_sarma"], stats={"health": 16}, stay=True, resp=[
        V("Mira", "Son sarma. Bundan sonra yaraların kuleye ait.")]),
    C("c11_cik", "Zirveye yürü.", I["11b"]),
], hub=True))

scenes.append(scene(I["11b"], "Merdivenin Çöküşü", "zirve_merdiveni", None, "amb_kule_ruzgar", [
    N("Zirveye çıkan son merdiven kendi ağırlığına dayanamıyor: basamaklar önünde parça parça kopup boşluğa dökülüyor. Kule titriyor; sanki Taş, geldiğini hissetmiş ve seni içine çekmek yerine dışarı atmak istiyor."),
    V("Mira", "Atla! Basamağı bekleme, basamak seni beklemiyor!"),
], [
    R("c11b_atla", "Kopan basamaklardan yukarıdakine atla.", I[12], [
        ("Basamak ayağının altından kayıyor; kenara tutunup asılı kalıyor, güçlükle çıkıyorsun.", {"health": -21}, ["merdiven_dustu"]),
        ("Atlayışın kısa kalıyor; dirseğini taşa çarpıp yukarı sürünüyorsun.", {"health": -9}, []),
        ("Atlayışın yeterli; yukarıdaki sağlam basamağa ulaşıyorsun.", {"health": -2}, []),
        ("Basamaktan basamağa temiz atlıyorsun; Mira da arkandan geliyor.", {}, []),
        ("Zar avucunda parlıyor; basamaklar sanki seni taşıyor, son adımı havada atıyorsun.", {"fate_tokens": 1}, ["merdiven_zar_parladi"]),
    ], "survival"),
    R("c11b_halat", "Duvardaki eski zincire tutunup yukarı çek.", I[12], [
        ("Zincir kopuyor; düşerken diğer zincire asılıp omuzunu çıkarıyorsun.", {"health": -19}, ["merdiven_dustu"]),
        ("Zincir uzun ve soğuk; yorularak yukarı varıyorsun.", {"health": -7, "thirst": -4}, []),
        ("Zinciri omuzluyor, birkaç hamlede yukarı varıyorsun.", {"thirst": -2}, []),
        ("Zincirin ritmini yakalayıp kolayca yukarı çıkıyorsun.", {}, []),
        ("Zincirin ucunda bir işaret: otuz altı halka. Zar halkaları saydıkça kuleye kuvvet veriyor.", {"fate_tokens": 1}, ["merdiven_zinciri_okundu"]),
    ], "trap"),
], hub=False))

scenes.append(scene(I[12], "Hüküm Salonu", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    N("Kule'nin tepesi gökyüzüne açık devasa bir kubbe. Ortada dönen obsidyen bir küre: Otuz Altı Yüzlü Hüküm. Otuz beş yüzü soluk altınla yanıyor; otuz altıncısı paramparça bir boşluk, siyah bir yara."),
    N("Küre döndükçe salonun duvarlarında yüzlerce gölge dans ediyor; her gölge bir yolcu, her yolcu bir bedel."),
], [
    C("c12_yaklas", "Kürenin karşısına geç.", I[13]),
], hub=False))

scenes.append(scene(I[13], "Taş Konuşur", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    V("Hüküm", "Bir yüz eksik. Bedeli öde, sis çekilsin, diyar yaşasın."),
    N("Ses senin ve Mira'nın seslerinin karışımı: biri yalvarıyor, öbürü emrediyor. Küre bir ayna tutuyor; aynada yedi kez yaşadığın yedi gün üst üste biniyor."),
], [
    C("c13_dinle", "Taş'a cevap ver: bedelin ne olduğunu sor.", I[13], flags=["tas_bedeli_soruldu"], stay=True, resp=[
        V("Hüküm", "Bir yüz, bir ömür. Kefenin iki ucunu tutan otuz altı kişi. Biri eksik; o biri sen olabilirsin, o biri Mira olabilir."),
        V("Hüküm", "Ya da bir başkası: tanıdık, sevdiğin, ama senin yerine.")]),
    R("c13_dir", "Taş'ın sesine karşı başını dik tut ve Mira'nın yanına geç.", I[14], [
        ("Ses kafatasını eziyor; dizlerin çözülüp ağır yaralı Mira'nın yanına varıyorsun.", {"health": -22, "fate_tokens": -1}, ["tas_sesi_ezdi"]),
        ("Ses bir an baskın; burnundan kan akıyor ama yürüyebiliyorsun.", {"health": -9}, []),
        ("Sesi duyuyorsun ama yürümeye devam ediyorsun.", {"hunger": -3}, []),
        ("Taş'ın sesi bir an için kendi sesine dönüyor; direniyorsun.", {}, ["tas_sesi_direnildi"]),
        ("Taş'ın iki sesi birbirine dolanırken Mira'nın sesini ayıklayıp ona doğru yürüyorsun; küre bir an susuyor.", {"fate_tokens": 1}, ["tas_sesi_direnildi", "tas_sustu_bir_an"]),
    ], "social"),
], hub=True))

scenes.append(scene(I[14], "Mira'nın Son Sözü", "hukum_salonu", "mira", "amb_ruya_fisilti", [
    N("Mira bir adım öne çıkıyor, elini çatlak yanağına koyuyor. Gözleri sana kaldırmadan konuşuyor."),
    V("Mira", "Ne yaparsan yap, seni suçlamayacağım. Yedi kez denedim; sekizinci olmayacak. Ya biter, ya biz bitiriliriz."),
], [
    C("c14_dinle", "Mira'nın son sözlerini dinle.", I[14], flags=["mira_son_soz_dinlendi"], stay=True, resp=[
        V("Mira", "Beni kurtarmak zorunda değilsin. Ama dünyayı bırakma. Dünya senden daha çok şey borçlu."),
        V("Mira", "Ve eğer kemikler birleşirse... denemek gerekir.")]),
    *[C(f"c14_yoldas_{n}", f"{ad}'a dön.", I[15], req=[f"yoldas_{n}"]) for n, ad in (("darya", "Darya"), ("pip", "Pip"), ("marn", "Marn"))],
    C("c14_sunaga", "Sunağa yaklaş.", I[16], forbid=["yoldas_darya", "yoldas_pip", "yoldas_marn"]),
], hub=True))

scenes.append(scene(I[15], "Yoldaşın Son Sözü", "hukum_salonu", None, "amb_ates_citirtisi", [
    N("Kürenin altında, yorgun yüzlerle, sağ kalanlar duruyor. Hepsinin gözlerinde aynı şey: ne olursa olsun, buradayım."),
], [
    C("c15_darya", "Darya'ya son sözünü sor.", I[15], flags=["darya_son_soz"], req=["yoldas_darya"], stay=True, resp=[
        V("Darya", "Kılıcım senin; ama bir yerde bitiyor. Eğer bu son yerse, yanındayım.")]),
    C("c15_pip", "Pip'e son sözünü sor.", I[15], flags=["pip_son_soz"], req=["yoldas_pip"], stay=True, resp=[
        V("Pip", "Fen'e söyle: kardeşi iyi biriydi. Ya da ben söylerim. Ben hep söylerim.")]),
    C("c15_marn", "Marn'a son sözünü sor.", I[15], flags=["marn_son_soz"], req=["yoldas_marn"], stay=True, resp=[
        V("Marn", "Her şeyi kaydettim. Hangi karar olursa olsun, yazılacak. Ama yazının nasıl biteceği senin elinde.")]),
    C("c15_ilerle", "Sunağa yaklaş.", I[16]),
], hub=True))

scenes.append(scene(I[16], "Sunağın Tepkisi", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    N("Sunağa yaklaştığında Kader Zarı avucunda delirmiş gibi atıyor. Varsa topladığın kemik parçaları soğuk bir nabız gibi atıyor."),
], [
    C("c16_zar", "Zar'ı sunağın kenarına tut.", I[16], flags=["zar_sunakta_tepki"], stay=True, resp=[
        N("Zarın otuz altı yüzü sırayla parlıyor; otuz altıncısı ışıldamıyor. Çatlağın içinde gökyüzünün başka bir rengi görünüyor.")]),
    C("c16_kemik_kaide", "Kaideden çıkan parçayla birlikte kemikleri sunağın taşına bırak.", I[16], flags=["kemikler_sunakta"], req=["tespih_parcasi_alindi", "murit_kemik_parcasi", "kaide_kemik_parcasi"], forbid=["cocugun_kemik_parcasi"], stay=True, resp=[
        N("Üç kemik, taşın üstünde kendiliğinden sıralanıyor; otuz altıncı yüzün şeklini oluşturuyor. Ama eksik bir yer var: bir ortadaki boşluk.")]),
    C("c16_kemik", "Kemik parçalarını sunağın taşına bırak.", I[16], flags=["kemikler_sunakta"], req=["tespih_parcasi_alindi", "murit_kemik_parcasi", "cocugun_kemik_parcasi"], stay=True, resp=[
        N("Üç kemik, taşın üstünde kendiliğinden sıralanıyor; otuz altıncı yüzün şeklini oluşturuyor. Ama eksik bir yer var: bir ortadaki boşluk.")]),
    C("c16_ilerle", "Kararını vermeye hazırlan.", I[17]),
], hub=True))

scenes.append(scene(I[17], "Son Karar", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    N("Salon sessiz. Mira seni izliyor, yoldaşların seni izliyor, küre seni izliyor. Yedi gün, yedi karar, yedi sınav. Hepsinin toplamı bu an."),
    V("Kendi Sesin", "Dört yol. Bir tanesi sadece sana ait."),
], [
    C("c17_dongu", "Kader Zarı'nı 36. yüzün boşluğuna yerleştir ve Taş'ın hükmünü kabul et.", LOOP),
    C("c17_feda", "Mira'nın yerine kendini sunağa kilitle; onun kaçması için bedeli öde.", DEATH),
    # Huzurlu Dönüş: maske + Mira izi + en az bir başka Hakikat İzi (spec: "en az 3 iz"). Her varyant, kendisinden önceki
    # izleri taşımayan oyuncuya görünür; böylece ekranda yalnızca tek bir seçenek çıkar.
    *[C(cid, "Kader Zarı'nı sunağın kenarında parçala ve Hüküm'ü sonsuza dek sustur.", I[19],
        req=["mira_iz_bulundu", "kule_maskesi_bulundu", trace],
        forbid=["gaddar_secim_koru", "gaddar_secim_vael"] + TRACES[:k])
      for k, (cid, trace) in enumerate([("c17_huzur", t) for t in TRACES[:1]] + [(f"c17_huzur_{n}", t) for n, t in zip(
          ("gunluk", "kemik", "cocuk", "parsomen", "arsiv", "kaide"), TRACES[1:])])],
    C("c17_kafes_sadik", "Üç kemik parçasını Kader Zarı'yla birleştir; Drakmor'u çevreleyen dış kafesi kır.", I[18],
      req=["gercek_final_kilidi_acildi", "arsiv_gercegi_cozuldu", "yoldas_sadik"]),
    C("c17_kafes_run", "Rünleri oku, kemikleri birleştir ve kafesin kilidini çöz.", I[18],
      req=["gercek_final_kilidi_acildi", "arsiv_gercegi_cozuldu"], skills=["irfan_run_okuyucu"]),
], hub=False))

scenes.append(scene(I[18], "Kafesin Sınavı", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    N("Kemikler Zar'ın etrafında dönüyor; küre titriyor. Bu son hamle: ya kafes çatlar ya sen. Zar avucunda erimeye başlıyor."),
], [
    route(R("c18_kafes", "Zar'ı son kez at; kafesi kırmaya çalış.", TRUE, [
        ("Küre geri tepiyor; ışık yüzünü yakıp seni duvara çarpıyor, nefesin kesiliyor.", {"health": -40}, ["kafes_geri_tepti"]),
        ("Taş geri tepiyor; Zar avucunda soğuyor. Gücün sana yetmiyor.", {"health": -16}, ["kafes_geri_tepti"]),
        ("Kafes çatlıyor ama bedel ağır: yarı yaralı, bir şeyini feda ediyorsun.", {"health": -22}, ["bedelli_zafer"]),
        ("Kafes çatlıyor, kemikler Zar'ın etrafında birleşiyor.", {"health": -6}, ["kafes_kirildi"]),
        ("Kafes parçalanıyor; ışık kulenin her penceresinden dışarı taşıyor.", {"fate_tokens": 1}, ["kafes_kirildi", "kritik_basari_kafes"]),
    ], "lore"), [DEATH, LOOP, TRUE, TRUE, TRUE]),
], hub=False))

scenes.append(scene(I[19], "İradenin Sınavı", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    N("Zar'ı sunağın kenarına vuruyorsun; kemik parçalara ayrılıyor, ama küre hâlâ dönüyor. Taş son bir kez direniyor: iradeni tartıyor."),
], [
    route(R("c19_irade", "Taş'ın sesine direnerek sunağı yık.", PEACE, [
        ("Taş'ın sesi kafatasını eziyor; dizlerin çöküyor, zar elinden düşüyor.", {"health": -30}, ["irade_yenildi"]),
        ("Taş direniyor; zar elinde sönüyor, yeniden denemek zorundasın.", {"health": -12}, ["irade_zayif"]),
        ("Sunak çatlıyor; bedel ağır ama ayaktasın.", {"health": -10}, ["irade_bedelli"]),
        ("Sunak gürültüyle yıkılıyor.", {"health": -4}, ["sunak_yikildi"]),
        ("Sunak kendi iradesiyle çöküyor; Taş susuyor.", {"fate_tokens": 1}, ["sunak_yikildi", "tas_sustu"]),
    ], "social"), [DEATH, LOOP, PEACE, PEACE, PEACE]),
], hub=False))

# ------------------------------------------------------------------ FİNALLER
scenes.append(scene(DEATH, "Final: Kurbanın Ölümü", "final_olum", None, "amb_kule_ruzgar", [
    N("Taş bedelini alıyor; sunağın taşına bir taş yüz gibi kilitleniyorsun. Mira bir şey söylüyor ama sesi çok uzaktan geliyor. Zar avucunda sönüyor; ışık, bir anda, soluk bir altın gibi çekiliyor."),
    N("Mira kuleden çıkıyor. Sisin içinde bir köylü kadın ona su uzatıyor; birinin adını fısıldıyor: senin adını. Kimse hatırlamıyor, ama ağaçlar hatırlıyor."),
    N("Sen son nefeste bir şey duyuyorsun: otuz altı yüzün otuz altıncısı, ilk kez sessizlikte. Bu bir son; ama bir fedakârlığın da sonu."),
], [], ending="death"))

scenes.append(scene(LOOP, "Final: Sonsuz Döngü", "final_dongu", None, "amb_ruya_fisilti", [
    N("Hüküm kapandı; zar boşluğa kilitleniyor. Küre yavaşça dönüyor, otuz altı yüz bir kez daha tamamlanıyor. Kule'nin sisi bir an çekiliyor; Drakmor'un üstünde güneş görünüyor, hatta bir kuş."),
    N("Sonra Taş senin adını siliyor. Gözlerini açtığında soğuk taş zemindesin; avucunda otuz altı yüzlü sıcak bir kemik zar. Yüzün yabancı, anıların boş."),
    N("Cebinde bir sayfa: kendi el yazınla, yarın tarihli. 'İkinci kez aynı hatayı yapma.' Çan çalıyor. Bir sabah daha."),
], [], ending="endless_loop"))

scenes.append(scene(PEACE, "Final: Huzurlu Dönüş", "final_huzur", None, "amb_kule_ruzgar", [
    N("Zar sunağın kenarında parçalanıyor. Küre bir kez derin bir nefes alıyor, sonra susuyor; otuz beş yüz soluk altından küle dönüşüyor. Kule'nin duvarları çatırdıyor, çatlıyor, çöküyor."),
    N("Mira'nın elinden tutuyorsun. Sağ kalanlarla birlikte külün ötesine yürüyorsunuz: kuru toprak yavaş yavaş yeşile dönüyor, hava ilk kez sisten arınıyor. Ufukta yeşil bir vadi."),
    N("Zar artık sadece sessiz bir kemik parçası. Avucunda ağırlığı yok. Drakmor'un laneti, büyüsü, kıtlığı bitti. Huzurlu, acı-tatlı, kesin bir kapanış."),
], [], ending="peaceful_return"))

scenes.append(scene(TRUE, "Final: Asıl Hikâye Başlıyor", "final_gercek", None, "amb_kule_ruzgar", [
    N("Zar kırık kemiklerle birleşiyor; avucunda yepyeni bir nesne doğuyor: ne Taş'a bağlı ne ona karşı, kendi iradene. Kafes çatlıyor; Drakmor'u çevreleyen sınır sisi ilk kez dış dünyaya açılıyor."),
    N("Kule'nin tepesinden dışarı bakıyorsun: ufukta başka kulelerin ateşleri yanıyor. Drakmor yalnızca bir deney ocağıymış; Hüküm Mimarları büyük kıtada pek çok Taş yetiştirmiş."),
    N("Mira yanında. İkiniz kuleden iniyorsunuz. Yeni bir yol, yeni bir savaş; ama bu kez kaderi sen atıyorsun."),
], [], ending="true_story_begins"))


# ======================================================================
# FAZ 2: Son atış yankısı (epilog köprüsü) ve kişiselleştirilmiş finaller
# ======================================================================
BRIDGE = "d7_s19b_son_atis_yankisi"
FINALS = {  # final sahnesi -> (bayrak, ending_type, taban metin sahnesi)
    DEATH: ("final_olum", "death"),
    LOOP: ("final_dongu", "endless_loop"),
    PEACE: ("final_huzur", "peaceful_return"),
    TRUE: ("final_gercek", "true_story_begins"),
}
COMPANIONS = [("darya", "Darya", "d"), ("pip", "Pip", "p"), ("marn", "Marn", "m")]

# Her final için yoldaşa özel iki cümlelik epilog satırı.
VARIANT_LINES = {
    "final_olum": {
        "darya": "Darya senden bir söz almıştı: 'Masumu yalnız bırakma.' Kılıcını kuleye gömüp Mira'yı sırtlıyor, ardına bakmadan sisin içine iniyor. Her yıl o yamaca bir kılıç saplayacak.",
        "pip": "Pip kuleden en son çıkan oluyor, Fen'in adını yüksek sesle söylüyor ki sis duysun. Sonra senin adını da ekliyor: 'Unutturmam. Ben hep söylerim.'",
        "marn": "Marn defterine son satırı yazıyor: tarihsiz, imzasız, yalnızca senin adın ve bir fedakârlığın tanımı. Kitap kapanıyor ama kayıt silinmiyor.",
        "solo": "Kuleden tek bir yolcu çıkıyor ve senin adını kimse bilmiyor; yalnızca ağaçlar hatırlıyor.",
    },
    "final_dongu": {
        "darya": "Uyandığında yanında hiç kimse yok; ama kemerinde, tanımadığın bir paralı askerin tokası asılı. Üstüne tırnakla bir söz kazınmış: 'Beni bul.'",
        "pip": "Cebinde senin yazın olmayan bir not var, kıvrak bir elden: 'Bir şey çalmadım, yemin ederim. Yalnızca hatırlamanı istedim.'",
        "marn": "Defterin ilk sayfasında, tanımadığın bir hesapçının yazısıyla yedi satır var; sonuncusunun yanında kuru bir mürekkep damlası: bir veda.",
        "solo": "Kimse yok; yalnızca soğuk taş ve kendi el yazın.",
    },
    "final_huzur": {
        "darya": "Darya kılıcını yamaçtaki bir taşa dayıyor, eğilip Mira'nın elinden tutuyor. Uzun yıllar sonra ilk kez bir köyün adını yüksek sesle söylüyor ve kimse ona ceza vermiyor.",
        "pip": "Pip yeşil vadinin kıyısındaki ilk çeşmeden Fen için su dolduruyor. Kardeşi ayağa kalkacak; ama bunu bilen yalnız sensin, çünkü Pip bunu kimseye anlatmıyor.",
        "marn": "Marn defterini vadinin ilk otlağına, bir taşın altına gömüyor. 'Artık yazacak bir hesap kalmadı' diyor, ilk kez gülümseyerek.",
        "solo": "Vadiye yalnız iniyorsun; ama arkandan Mira'nın adımları, önünden bir kuş sesi geliyor. Yalnızlık da artık bir seçim.",
    },
    "final_gercek": {
        "darya": "Darya kılıcını yeni gökyüzüne kaldırıyor: ilk kez bir savaşı seçmek için, mecbur kaldığı için değil. 'Önde yürümeyeceğim' diyor, 'yanında.'",
        "pip": "Pip ufuktaki ateşlere bakıp gülüyor: 'Her kilidin bir anahtarı vardır. Bu kez anahtarı sen çaldın.' Dört yanda başka kulelerin kapıları görünüyor.",
        "marn": "Marn ufukta yanan kuleleri tek tek sayıyor, sonra yeni bir defter çıkarıyor. İlk sayfaya yazdığı tek kelime: 'Başlangıç.'",
        "solo": "Yalnız yürüyorsun ama yalnız değilsin; ufuktaki her ateş, aynı sözü veren başka bir yolcunun.",
    },
}
SEVRA_LINES = {
    "sevra_fedakarlik": "Manastır'ın kapısını arkandan tutan Sevra, hâlâ orada; ellerindeki kemik tespih artık bir yük değil.",
    "sevra_muttefik": "Sevra'nın verdiği şifre hâlâ dilinde; kız kardeşinin adını ilk kez yüksek sesle söylediğini hatırlıyorsun.",
    "sevra_dusman": "Sevra'nın sana dönük bakışı hiç yumuşamadı; Taş susarsa o ilk ağlayan olacak ve kimse nedenini anlamayacak.",
}

# --- 1) Kararların çıkışını köprüye bağla ve final bayrağını işle
_flag_of = {k: v[0] for k, v in FINALS.items()}
for _s in scenes:
    if _s.get("is_ending"):
        continue
    for _c in _s["choices"]:
        _tgt = _c.get("next_scene_id")
        if _tgt in _flag_of:
            _c["next_scene_id"] = BRIDGE
            _c["set_flags"] = list(_c["set_flags"]) + [_flag_of[_tgt]]
        for _o in (_c.get("dice_outcomes") or {}).values():
            _tgt = _o["next_scene_id"]
            if _tgt in _flag_of:
                _o["next_scene_id"] = BRIDGE
                _o["set_flags"] = list(_o["set_flags"]) + [_flag_of[_tgt]]


def _variant_id(base, letter):
    head, tail = base.split("_", 2)[0:2], base.split("_", 2)[2]
    return f"{head[0]}_{head[1]}{letter}_{tail}"


# --- 2) Her final için yoldaş varyantları (taban sahne = yalnız yolcu)
_by_id = {sc["id"]: sc for sc in scenes}
_variants = {}
for base_id, (flag, etype) in FINALS.items():
    base = _by_id[base_id]
    base["dialogue"].insert(2, N(VARIANT_LINES[flag]["solo"]))
    _variants[(flag, "solo")] = base_id
    for key, name, letter in COMPANIONS:
        vid = _variant_id(base_id, letter)
        sc = scene(vid, base["title"], base["background_id"], base["character_id"], base["audio_id"],
                   [dict(l) for l in base["dialogue"]], [], hub=False, ending=etype)
        sc["dialogue"][2] = N(VARIANT_LINES[flag][key])
        if flag == "final_gercek":   # yoldaş varyantında son paragraf yoldaşı da içerir
            sc["dialogue"][-1] = N(f"Mira yanında, {name} arkanda. Üçünüz kuleden iniyorsunuz. Yeni bir yol, yeni bir savaş; ama bu kez kaderi sen atıyorsun.")
        scenes.append(sc)
        _variants[(flag, key)] = vid

# --- 3) Köprü sahnesi: Sevra notları (sohbette kal) + final/yoldaş yönlendirmesi
_bridge_choices = [
    C("c19b_sevra_fedakar", "Manastır kapısını arkandan tutan Sevra'yı hatırla.", BRIDGE, req=["sevra_fedakarlik"], stay=True,
      resp=[N(SEVRA_LINES["sevra_fedakarlik"])]),
    C("c19b_sevra_muttefik", "Sevra'nın verdiği şifreyi ve kız kardeşinin adını hatırla.", BRIDGE,
      req=["sevra_muttefik"], forbid=["sevra_fedakarlik"], stay=True, resp=[N(SEVRA_LINES["sevra_muttefik"])]),
    C("c19b_sevra_dusman", "Sevra'nın sana dönük bakışını hatırla.", BRIDGE, req=["sevra_dusman"], forbid=["sevra_muttefik"], stay=True,
      resp=[N(SEVRA_LINES["sevra_dusman"])]),
]
for (flag, key), vid in _variants.items():
    if key == "solo":
        _bridge_choices.append(C(f"c19b_{flag}_yalniz", "Son atışın yankısına doğru yürü.", vid, req=[flag],
                                 forbid=["yoldas_darya", "yoldas_pip", "yoldas_marn"]))
    else:
        _bridge_choices.append(C(f"c19b_{flag}_{key}", "Son atışın yankısına doğru yürü.", vid, req=[flag, f"yoldas_{key}"]))
_bridge_choices.append(C("c19b_yedek", "Son atışın yankısına doğru yürü.", DEATH,
                         forbid=["final_olum", "final_dongu", "final_huzur", "final_gercek"]))

scenes.append(scene(BRIDGE, "Son Atışın Yankısı", "hukum_salonu", "hukum_tasi", "amb_zar_masasi", [
    N("Karar verildi. Zar avucundan ayrılırken zaman bir an kendi üstüne katlanıyor: duvarlardaki yüz gölge nefesini tutuyor, Mira'nın eli elinde asılı kalıyor, küre dönmeyi bırakıyor."),
    N("Kule seni dinliyor. Yedi gün boyunca verdiğin her söz, her bıraktığın kişi, her taşıdığın yük bir anda tek bir sesin içinde birikiyor. O ses, bundan sonra olacak her şeyin kaynağı."),
], _bridge_choices, hub=True))
