#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1–3. Gün: zarsız soru/konuşma/inceleme seçeneklerine karakter cevapları (`response_dialogue`).

Her giriş: sahne anahtarı (örn. "s08" ya da s15 varyantları için "s15_varn_minnet") -> seçim id'si ->
  S(...)  : cevap oynar, oyuncu AYNI sahnede kalır (`stay_in_scene: true`; seçenek gizlenir)
  T(...)  : cevap oynar, ardından "Devam ▸" ile `next_scene_id` sahnesine geçilir
Satırlar (konuşan, metin) çiftleridir; konuşan None ise anlatıcı.

Gen betikleri üretimden sonra `apply_responses(chapter, gün)` çağırır. Tanımsız sahne/seçim anahtarı
hata verir (yazım hatalarını yakalamak için).
"""

N_ = None  # anlatıcı


def S(*lines):
    return ("stay", list(lines))


def T(*lines):
    return ("go", list(lines))


RESP = {1: {}, 2: {}, 3: {}}

# =============================================================== 1. GÜN
RESP[1] = {
    "s03": {
        "c3_tildaya_yardim": T(
            ("Tilda", "Üç bakır... Annem bu akşam ekmek yiyecek. Sana bir şey borçlu kalmam."),
            (N_, "Kız avucundaki paraları sıkıca kapatıp bir kerpiç evin karanlığına kayboluyor; çocuk adımları neredeyse hiç ses çıkarmıyor.")),
        "c3_gormezden_gel": T(
            (N_, "Arkandan küçük bir ses geliyor: 'Kuyuda ipi çek, salma.' Sonra bir kapının kapanma sesi."),
            (N_, "Başını çevirmiş olsan da kızın sözü seninle birlikte yürüyor; vicdan, kerpiç duvarlardan daha ince.")),
    },
    "s04": {
        "c4_tilda_ipucu": T(
            (N_, "Kovayı çürük ipten uzak tutup yavaşça çekiyorsun; ip bir an inliyor ama dayanıyor."),
            (N_, "Su, Tilda'nın dediği gibi, taşın en serin köşesinden geliyor: berrak, buz gibi ve içinde hiçbir ölü yok.")),
    },
    "s05": {
        "c5_corba_al": T(
            ("Borga", "Ye. Konuşma. Çorba soğuyunca insan fazla düşünür."),
            (N_, "Çorba acı otlarla kaynamış; ilk kaşıktan sonra ellerinin titremesi azalıyor, ama gözlerin bir an için ocağın közüne takılıp kalıyor.")),
        "c5_sadece_soru": S(
            ("Borga", "Soru bedava; cevap değil. Otur, kulağım müsait. Ama sesini alçalt: duvarlar bu köyde kulaksız değil."),
            (N_, "Borga bardağı silerken gözlerini kısıyor; sorunun nereye varacağını, senden önce biliyor gibi.")),
    },
    "s06": {
        "c6_dinle_cik": T(
            ("Borga", "Hald'a git. Ve yolcu... Kapıdan çıkarken arkana bakma. Sisin bakışı bu köyde herkese yapışır."),
            (N_, "Borga başını bir kez sallıyor ve tezgâhın altından bir bez çıkarıp, hiç olmamış gibi, silmeye başlıyor.")),
    },
    "s07": {
        "c7_zari_goster": T(
            ("Hald", "Hmm. Sıcak... çok sıcak. Bu zar ellerin değil, kırık yüzün ağırlığıyla yürüyor, evlat."),
            ("Hald", "Kimseye gösterme dediğim şeyi bana gösterdin. Demek ki bana güveniyorsun. Ya da güvenecek başkan yok."),
            (N_, "İhtiyar parmaklarını havada gezdiriyor; zarın çatlağını, sanki gözleriyle görür gibi, tam yerinde durduruyor.")),
    },
    "s08": {
        "c8_kirik_tasi_sor": S(
            ("Hald", "Kırık taşın yeri mi? Taş bir yerde değil, evlat; bir zamanda. Yedinci günde, karanlığın en incelendiği anda, iki kefenin ortasında bulunur."),
            ("Hald", "Ama ona ulaşmadan önce üç kapıdan geçersin: açlıktan, ihanetten, bir de kendi sesinden."),
            (N_, "Ocağın alevi, 'kendi sesinden' derken bir an yana yatıyor.")),
        "c8_veda_et": T(
            ("Hald", "Git, evlat. Dönersen çay bende; dönmezsen ocağım seni hatırlar."),
            (N_, "İhtiyar elini tekrar ateşe uzatıyor; kapı sen çıkarken kendiliğinden aralanıp arkandan kapanıyor.")),
    },
    "s09": {
        "c9_oss_a_yardim": T(
            ("Oss", "Hmf. Elin çürüğe alışık değil ama sırtın dayanıyor. Al hakkını."),
            (N_, "Oss avucuna ağır bakırlar ve acı otlarla yoğrulmuş küçük bir merhem bırakıyor. 'Yarın ihtiyacın olur,' diyor, sonra yeniden küreğine dönüyor.")),
    },
    "s11": {
        "c11_dedikodu_al": S(
            ("Yolcu", "(alçak sesle, parayı kavrayarak) Karakolda üç nöbetçi var, ama gece dört. Kaptan Varn uyumuyor. Sorgu yok; kimse sormaz, yalnızca bakarlar."),
            (N_, "Yolcu başını öne eğiyor; sis, iki yabancıyı yeniden birbirinden ayırıyor.")),
    },
    "s12": {
        "c12_arada_kalma": T(
            (N_, "Başını çeviriyorsun. Arkanda Garrik'in yalvarışı bir an yükseliyor, sonra bir çığlığa dönüşüyor; nehir her şeyi yutuyor."),
            ("Kaptan Varn", "Akıllıca. Kuralın yanında durmak kolay olandır, yolcu. Çoğu zaman da en pişman edeni.")),
    },
    "s13": {
        "c13_zari_kilifla": T(
            (N_, "Zarı deri kılıfın içine bırakıyorsun. Avucundaki sıcaklık yavaş yavaş çekiliyor; kemik, sanki soğuyarak sana bir şey öğretiyor."),
            (N_, "Kulağında rüyadaki fısıltının yankısı bir kez daha çınlayıp susuyor.")),
    },
    "s14": {
        "c14_garrik_kurtuldu": T(
            ("Kaptan Varn", "Kurtuldu. Evet. Bir adamın kaderi bir zarın sesiyle değişti ve ben kenarda durup izledim."),
            ("Kaptan Varn", "Bunu bir kez söyleyeceğim: hiç hoşuma gitmedi. Ama itiraz da etmedim; bu, beni senden daha iyi yapmıyor.")),
        "c14_garrik_oldu": T(
            ("Kaptan Varn", "Sessizlik de bir cevap, yolcu. Bazen en ağırı."),
            (N_, "Varn damga demirini ocağın içine daha derin sokuyor; kıvılcımlar bir an için yüzünde kırmızı çizgiler bırakıyor.")),
        "c14_garrik_surgun": T(
            ("Kaptan Varn", "Köye geri dönmesi... Yarım bir merhamet. Ama yarım merhamet bile bu bölgede nadir."),
            (N_, "Varn omzundaki kürkü düzeltip bakışını sana değil, nehre çeviriyor.")),
        "c14_garrik_sakat": T(
            ("Kaptan Varn", "Sakat ama nefes alıyor. Ben bu işte hayatta kalanları sayarım; sayı arttıkça uyku kaçar."),
            (N_, "Nöbetçilerden biri istemsizce sakat bir adımın taklidini yapıp sonra utanarak duruyor.")),
        "c14_sessiz_kal": T(
            (N_, "Susuyorsun. Varn bir süre bekliyor, sonra damga demirini ocağa daha da yaklaştırıyor: sessizlik de bir tür ifade."),
            ("Kaptan Varn", "Konuşmayanlar çoğu zaman en çok şeyi söyleyenlerdir.")),
    },
    "s15_varn_minnet": {
        "c15a_ekmegi_al": T(
            ("Garrik", "Ye, yolcu. Zor günlerin ekmeği iki kat tatlı gelir."),
            (N_, "Garrik'in elleri hâlâ bağların izini taşıyor; ama bohçayı uzatırken titremiyor.")),
        "c15a_reddet": T(
            ("Garrik", "Hayır... al, ben—"),
            ("Garrik", "(sesi kırılıp) Kızıma götüreceğim. Söz. Senin için bir şey bıraktığını söylerim."),
            (N_, "Garrik bohçayı göğsüne bastırıyor; Varn bu sahnede bakışını başka yöne çevirmeyi seçiyor.")),
    },
    "s15_varn_soguk": {
        "c15b_harc_ode": T(
            ("Nöbetçi", "(fısıltıyla) Bu bir harç değil; bir vicdan parası. Kaptan fark etmedi."),
            (N_, "Nöbetçi, tulumu uzatırken parmaklarını senin avucuna bir an fazla bırakıyor: teşekkür gibi, özür gibi.")),
        "c15b_sessiz_gec": T(
            (N_, "Tuluma uzanırken nöbetçi başını çeviriyor; Varn'ın bakışı tam o an başka yöne dönüyor."),
            (N_, "Bir kuralın yarığından geçmiş gibisin; ama yarık, birinin yüzü yüzünden yırtılmış.")),
    },
    "s15_varn_yarim": {
        "c15c_corba_ic": T(
            (N_, "Çorba kemiklerine kadar iniyor; karakolun ocağındaki kızıl ışık bir an avucunda parlıyor."),
            ("Kaptan Varn", "Yarım adam, yarım çorba. Bu bölge yarım şeylerle yaşıyor.")),
        "c15c_tesekkur": T(
            ("Kaptan Varn", "Teşekkür etme. Bu bölgede kimse bir şeyi hak ederek almaz."),
            (N_, "Damga demiri avucuna değdiğinde bir an için sıcak bir mühür gibi yanıyor; sonra yalnızca bir iz kalıyor.")),
    },
    "s18": {
        "c18_yazi_incele": T(
            (N_, "Yazı kemikle kazınmış: 'Sisten çıkanları bekleyin.' Altında, daha küçük, daha taze bir satır: 'Beklemeyin.'"),
            (N_, "Kimin elinden çıktığını bilmiyorsun; ama iki yazının aynı kemik parçasıyla kazındığını fark ediyorsun.")),
    },
    "s20": {
        "c20_acikca_yaklas": T(
            ("Rahibe Sevra", "Cesaretin bana yetmez; sabrın yeter. Otur, ellerini ısıt. Zarın sesi yorgunluğundan yüksek."),
            (N_, "Sevra hançerini yavaşça kınına itiyor; ateşin ışığı bir an gözlerinde yarım bir hüzün olarak kalıyor.")),
    },
    "s21": {
        "c21_guvec_ye": T(
            ("Rahibe Sevra", "Ye. Aç bir yolcu yanlış cevap verir."),
            (N_, "Güveç acı otlar ve kuru etle yoğrulmuş; her kaşıkta boğazından bir şey eriyor. Sevra, mumla mühürlü küçük şişeyi yanına bırakıp 'Bataklık için,' diyor.")),
        "c21_reddet_sor": T(
            ("Rahibe Sevra", "Dürüst soru, dürüst cevap hak eder. Ben Sevra'yım; burada, ateşin çevresinde, benden önce giden yolcuların kemiklerini sayıyorum."),
            ("Rahibe Sevra", "Neden burada? Çünkü kız kardeşim buradan geçti ve dönmedi."),
            (N_, "Sevra çorbayı yine de kaseye boşaltıp sana uzatıyor; reddedişini bir hakaret olarak değil, bir bekleyiş olarak karşılıyor.")),
    },
    "s22": {
        "c22_dinle": T(
            ("Rahibe Sevra", "Sessiz kalmayı seçtin. Bu bir tür cevap bile. Ama dinle: Taş, yolcusuna yalan söylemez; yalnızca eksik söyler."),
            ("Rahibe Sevra", "Kefe Rahibeleri otuz altıncıyı aramak için yüz yıldır yürüyor. Ben, son iki kişiden biriyim; diğeri bu sabah yarım kalan bir cümleyle öldü.")),
    },
    "s25": {
        "c25_seslen": T(
            ("Fısıltı", "Kimsin diye soruyorsun, Yolcu. Soru yanlış. 'Kimdin' diye sor."),
            (N_, "Cevap bitmeden tepeden ağır bir kapı kapanıyor; ayak sesleri duruyor, sanki seni dinliyorlar."),
            (N_, "Sonra, çok alçak, bir kahkahanın yarısı duyuluyor; öteki yarısı hiç gelmiyor.")),
        "c25_zari_al_geri_cekil": T(
            (N_, "Zarı yerden aldığında soğuktan kemiklerin sızlıyor; çatlak yüz avcunda bir an için sana gülümsüyor."),
            (N_, "Kuleden çekilirken ayak seslerinin senden bir adım geride yürüdüğünü hissediyorsun: sabaha kadar.")),
    },
}

# =============================================================== 2. GÜN
RESP[2] = {
    "s01": {
        "c01_gunluk_sayfa": S(
            (N_, "Günlüğün son sayfası yarın tarihli. Altına kendi el yazınla tek satır eklenmiş: 'Ayak sesleri seninle yürümüyor; seni yürütüyor.' Mürekkep hâlâ ıslak."),
            (N_, "Sayfayı kapattığında parmaklarında kemik tozu kalıyor.")),
        "c01_maskeyi_dinle": S(
            ("Maske", "(fısıltıyla) Adım... adım... duyabilirsen söyle. Beni unuttular."),
            (N_, "Taş maske, sen susunca bile bir an daha fısıldıyor; yalnızca ismin ilk hecesi kulağında kalıyor.")),
        "c01_siluet_hatirla": S(
            ("Silüet", "(hatıranın içinden) Günaydın, kardeşim."),
            (N_, "Silüetin elini uzatışını hatırlıyorsun: parmakları senin ellerin gibi kısa ve çatlak. İçinde bir şey ağlamak istiyor, ama ne olduğunu bilmiyor.")),
    },
    "s02": {
        "c02_mavi_fener": T(
            (N_, "Sisin içinde sönük mavi bir ışık yanıp sönüyor; her ışıkta bir yön, her yönde bir ahşap tahta beliriyor."),
            (N_, "Fenerin sahibi görünmüyor; ama yol sanki seni bilirmiş gibi önünde açılıyor.")),
    },
    "s03": {
        "c03_damga_goster": T(
            (N_, "Damgayı taşların önünde kaldırıyorsun; beyaz kireçli taşlardaki kapalı göz bir an için açılıp sana bakıyor, sonra yeniden kapanıyor."),
            (N_, "Yolun üstündeki çuval kendiliğinden gevşiyor: karantina seni yolcu sayıyor.")),
        "c03_tespih_isareti": S(
            (N_, "Kemik parçasını taşa dokundurunca beyaz kireç çatlıyor ve altında kemikle çizilmiş küçük bir terazi beliriyor: Kefe işareti."),
            (N_, "Altında yarım bir cümle: 'sisin altından geçin...' Gerisi yosunla örtülmüş.")),
    },
    "s04": {
        "c04_yuk_tasi": T(
            ("Dorn", "Sırtın sağlam. Çoğu yolcu üçüncü sandıkta yere çöker."),
            ("Dorn", "Su tulumu bu; ağzını sıkı tut. Karantinanın suyunu bataklık içer; ben sattım diye bilmesin.")),
        "c04_damga_indirimi": T(
            ("Dorn", "(defterine bir çentik atarak) Vergili yolcu. Dostluk demektir bu; ama dostluk da hesaplıdır."),
            (N_, "Dorn tulumu uzatırken kulağındaki bakır halkayı bir kez çekiştiriyor: sanki bir söz veriyor.")),
        "c04_garrik_adi": S(
            ("Dorn", "Garrik'in adı mı? Köprüden sürülen çiftçi, evet. Kızı karşı kıyıda; kamp ateşlerinin ilkinin yanında oturuyor."),
            ("Dorn", "Ona haber taşırsan iyilik olur; taşımazsan da kimse seni suçlamaz. Kıtlıkta iyilik pahalı.")),
        "c04_pas_gec": T(
            ("Dorn", "Git, yolcu. Bataklık seni sevmeyecek ama ben incinmem."),
            (N_, "Kayıkçı kancasını suya daldırıyor; sırtında, bakışlarının ağırlığını hissediyorsun.")),
    },
    "s05": {
        "c05_cocuga_ver": T(
            (N_, "Erzak parçasını uzatıyorsun; kız çocuğu kemirmeden önce sana uzun uzun bakıyor."),
            ("Kız", "Annem 'yabancıdan alma' derdi. Ama annem artık söylemiyor.")),
        "c05_garrik_kizi": T(
            ("Garrik'in Kızı", "Babam... sağ mı? Sağ mı gerçekten?"),
            (N_, "Gözleri doluyor, ama ağlamıyor; ağlamak yorgunlara göre. Küçük elleriyle yırtık battaniyeyi sıkıca kavrıyor.")),
        "c05_garrik_sakat_kiz": T(
            ("Garrik'in Kızı", "Sakat mı? Yürüyemese de... gelebilir, değil mi? Ben onu sırtımda taşırım."),
            (N_, "Küçücük omuzlarında o söz, bir yük gibi değil, bir bayrak gibi duruyor.")),
        "c05_garrik_oldu_kiz": T(
            (N_, "Yalan söylemeden anlatıyorsun: köprü, kaptan, zarın sessizliği. Kızın yüzü taş gibi sertleşiyor."),
            ("Garrik'in Kızı", "Öyle yapacağını biliyordum. Herkes giderken geriye dönmez.")),
    },
    "s06": {
        "c06_yuna_tut": T(
            ("Yuna", "On beş altın... bataklığın hesabı kolay. Yürürken fener tutacağım; sen sadece ayağını benim ayağımın yerine koy."),
            (N_, "Yuna kuşağına bir kemik tılsım takıp seni bir kez baştan aşağı süzüyor; kararını vermiş.")),
        "c06_sevra_sor": S(
            ("Yuna", "Kefe Rahibeleri mi? Üç gün önce iki kadın geçti: biri yaralıydı, biri sessizdi. Şapele doğru gittiler."),
            ("Yuna", "Batık Şapel'den dönenler az; ama girenler hep vardır.")),
        "c06_pinar_sor": T(
            ("Yuna", "O pınarı sen mi buldun? Peki. Burada su borç olarak verilmez; ama dostluk için bir tulum."),
            (N_, "Yuna suyu uzatırken gözlerinde ilk kez, yarım bir gülümsemeye benzer bir şey beliriyor.")),
        "c06_yalniz": T(
            ("Yuna", "Aptalca ama cesurca. Bataklık cesurları sever, yutmak için."),
            (N_, "Kapı eşiğinden çekilirken Yuna fenerini söndürmüyor; senin arkandan bir süre yanmaya devam ediyor.")),
    },
    "s07": {
        "c07_damga": T(
            ("Pell", "Damga gerçek. Geç, ama yürürken sağa sola bakma."),
            (N_, "Pell bezle kapalı yüzünü bir an indirip yorgun bir nefes alıyor; sonra bezi tekrar bağlıyor.")),
        "c07_nobetci": T(
            ("Pell", "Köprüdeki nöbetçi benim kardeşimdir. Minnetini borç bilirim."),
            (N_, "Pell barikatın bir yanını açıyor; nöbetçilerden biri hiçbir şey söylemeden suyunu uzatıyor.")),
        "c07_varn_cagri": T(
            ("Pell", "Varn seni not etmiş mi? O zaman bu geçiş benim imzamla değil, onun gölgesiyle."),
            (N_, "Pell kenara çekiliyor; ama sana bakarken içindeki sorunun ağırlığı yüz bezinden taşıyor.")),
        "c07_rusvet": T(
            ("Pell", "(parayı cebine kaydırarak) Bu bir rüşvet değil; barikatın bakım ücreti."),
            (N_, "Nöbetçilerden biri bakışını kaçırıyor; kıtlıkta altının sesi herkesin kulağında yankılanıyor.")),
        "c07_pell_dinle": S(
            ("Pell", "İki bin kişi... Her gün biri ölüyor, her gün biri doğuyor, ama ben yalnızca ölenleri sayabiliyorum."),
            ("Pell", "Karım yirmi gündür evinde, ben burada. Kimseyi suçlamıyorum; ama bir gün biri bu yolu açmalı.")),
    },
    "s09": {
        "c09_dorn_dost": T(
            ("Dorn", "Tanıyorum seni. Ödemeden geç. Ama bir dahaki sefere bana da bir iyilik borçlusun."),
            (N_, "Dorn kayığın yanındaki halatı çözerken ağzında kısık, kaçakçıya özgü bir ıslık var.")),
        "c09_yolcu_sor": T(
            ("Şapkalı Yolcu", "(başını kaldırmadan) Soru sormak kolaydır. Cevap vermek ise bir hesaptır; ve hesabım henüz kapanmadı."),
            (N_, "Şapkanın altından bir an için tanıdık bir çene çizgisi görüyorsun; sonra yolcu yine kıpırtısız.")),
    },
    "s11": {
        "c11_altin_birak": T(
            ("Rahibe", "Altın hastalara değil, onlara bakan ellere gider. Ama minnetimi alırsın."),
            (N_, "Rahibe parayı kâseye bırakıp başını eğiyor; içeriden gelen ilahi bir an için daha yüksek çıkıyor.")),
        "c11_oss_arabasi": S(
            (N_, "Mezar arabalarının kenarında Oss'un tırnakla kazıdığı küçük bir terazi var. 'Selam,' diyorsun."),
            (N_, "Rüzgâr, çentikli bir tahtanın ucunda kısa bir cevap mırıldanıyor; kimin sesi olduğunu çıkaramıyorsun.")),
        "c11_kefe_sor": S(
            ("Rahibe", "Sevra... Kefe'nin son rahibesi. Buradan geçti, ama kalmadı. Bize bir dua bıraktı: 'Dengesizlik bile bir denge.'"),
            ("Rahibe", "Eğer onu görürsen söyle: Veba Evi'nin ilahisi hâlâ onun sesiyle başlıyor.")),
    },
    "s12": {
        "c12_sese_cevap": T(
            ("Kendi Sesin", "Kimsin diye sorma. Kim olduğumu biliyorsun."),
            (N_, "Ayak sesleri bir an duruyor; sonra tek bir adım daha atılıyor, tam senin adımının yankısı.")),
        "c12_sese_sirt": T(
            (N_, "Ateşi söndürüp sırtını dönüyorsun. Karanlık, ayak seslerini daha da yakınlaştırıyor; sanki biri koltuğunun arkasına oturuyor."),
            (N_, "Gece boyunca nefesinin ritmini onunkine uydurmamaya çalışıyorsun.")),
    },
    "s13": {
        "c13_garrik_mektup": T(
            ("Nöbetçi", "Garrik'in kızından mı? Garrik'i hatırlarım; köprüde zarın sesini herkes duydu."),
            (N_, "Nöbetçi mührünü bir an alnına değdirip kuyruğa yer açıyor: köprüdeki o gün, kapıdan da geçmiş.")),
        "c13_yuna_son": T(
            ("Yuna", "(hatıra) Kapıda adını verme; yalnızca sırayı. Orwen insanı yüzünden değil, bıraktığı şeyden tartar."),
            (N_, "Yuna'nın sesi, kazıkların arasından gelen yel gibi, bir son kez kulağında dolaşıyor.")),
        "c13_dorn_notu": T(
            (N_, "Notu açıyorsun: 'Kapı yalnızca sırayı bilene açılır. Sırayı kimse bilmez; ama herkes bilmediğini bilmez.'"),
            (N_, "Dorn'un el yazısı, kancası gibi eğri; ama son kelimenin altına küçük bir terazi çizmiş.")),
    },
    "s14": {
        "c14_damga": T(
            ("Orwen", "Damga gerçek. Ama gerçek damgayı sahte yolcular da taşır. Tartıya!"),
            (N_, "Tartı yavaşça dengeleniyor; kefenin birinde damganın gölgesi, ötekinde hiçbir şey.")),
        "c14_pell_muhru": T(
            ("Orwen", "Pell'in mührü... Pell bana borçludur. Geç."),
            (N_, "Orwen tokmağını bir kez vuruyor; kuyruktaki yüzlerce göz sana dönüyor.")),
        "c14_garrik_sozu": T(
            ("Orwen", "Garrik... Evet. Kızının adı dosyamda. Köprüden sürülen adamın kızı. Bir şey diyorsun ve doğru. Geç."),
            (N_, "Yargıcın sesi bir an için insan sesine benziyor; sonra yeniden hüküm kipine dönüyor.")),
        "c14_dorn_sirasi": T(
            ("Orwen", "(bir an durup) Sırayı bilen... Dorn'un adamı. Tartıya gerek yok."),
            (N_, "Orwen elini kaldırıp bir nöbetçiye işaret ediyor; yan kapının zinciri tangırdıyor.")),
        "c14_panzehir": T(
            ("Orwen", "Panzehir hastalığı kapatmaz, erteler. Ama erteleme bile bir kanıt."),
            (N_, "Tartının kefesine panzehir şişesini koyuyorsun; kefe yarım bir nefes kadar öne eğiliyor, sonra duruyor.")),
        "c14_rusvet": T(
            ("Orwen", "(tartının kefesine bakmadan) Bu bir altın değil; bir tartı hatası. Hata düzeltilir, yolcu."),
            (N_, "Kefenin içindeki altın bir an parlayıp kayboluyor; tartı kendiliğinden dengeleniyor.")),
        "c14_kuyruk": T(
            (N_, "Sıranı bekliyorsun. Tartının önünde bir kadın ağlıyor, biri gülüyor, biri sessiz kalıyor; sen kendi nefesini sayıyorsun."),
            (N_, "Gong bir kez daha çalıyor: yirmi kişiden biri içeri alınıyor. Sıra, bir adım daha yaklaşıyor.")),
    },
    "s15": {
        "c15_kefe_duasi": T(
            ("Hemşire", "Bu dua... Veba Evi'nin duası. Bende de kayıtlı. Su ver, yolcuya; Kefe'nin yoldaşıdır."),
            (N_, "Hemşire bandajlı koluyla bir tas suyu uzatıyor; gözlerinde ilk kez yorgunluğun altındaki umut görünüyor.")),
        "c15_dorn_adami": T(
            ("Dorn'un Adamı", "Dorn'un yolcusu... Kaçak suyum bu, ağzını sıkı tut."),
            (N_, "Adam tulumu bir çuvalın içinden çıkarıp, hiçbir şey görmemiş gibi başka yöne bakıyor.")),
    },
    "s16": {
        "c16_yuna_yolu": T(
            (N_, "Yuna'nın tarif ettiği eski geçit sazlıkların altında uzanıyor; ahşap kazıklar tam sana göre aralıklı."),
            (N_, "Her adımda yirmi yedi gömülü köyden biri nefes alıyor gibi.")),
        "c16_fener": T(
            (N_, "Mavi fener sisin içinde bir kez yanıp sönüyor, sonra bir kez daha; seni şapele değil, şapelin önündeki kapıya götürüyor."),
            (N_, "Fenerin ışığı suya düştüğünde, yansımasında seninkinden başka bir yüz görüyorsun; yalnızca bir an.")),
    },
    "s17": {
        "c17_hizmet": T(
            ("İlse", "Ağlarımı topladın, ben de çorbamı ısıttım. Bu şehrin tek adil takası."),
            (N_, "İlse çorbayı eski bir kemik kaseye boşaltıp sana uzatıyor; buharın içinde balık ve kekik kokusu var.")),
        "c17_sevra_adi": T(
            ("İlse", "Sevra! Kızım gibiydi. Kemik tespih... evet, aynısı. Gel, otur; kardeşinden haber var mı?"),
            (N_, "İlse'nin elleri bir an titriyor; sonra bıçağını bırakıp seni ocağın başına çekiyor.")),
        "c17_kefe_izi": T(
            ("İlse", "Kefe'nin izi mi? Bu şapel onun ilk durağıydı. Tavan arasında hâlâ bir yatakları var."),
            (N_, "İlse gözlerini şapel kapısına çeviriyor; bir an için çanın sesi, onun fısıltısıyla karışıyor.")),
        "c17_ilse_dinle": S(
            ("İlse", "Şapel eskiden bataklıkta değildi, yolcu. Su yükseldi, çünkü insanlar ağladı. Taş gözyaşına dayanamaz."),
            ("İlse", "Her gün çanı bir kez çalarım, biri duyduğunu söylesin diye. Henüz kimse söylemedi.")),
    },
    "s18": {
        "c18_ilse_anahtar": T(
            (N_, "İlse'nin işaret ettiği demir anahtar, sunağın dibindeki bir çukurda duruyor. Kapağın kilidine tam oturuyor; sanki yıllardır seni bekliyormuş."),
            (N_, "Kilit döndüğünde suyun altında uzak bir çan, bir an için seni onaylar gibi çalıyor.")),
        "c18_kule_anahtari": T(
            (N_, "Avucundaki izi kilitle buluşturuyorsun; demir bir ısıyla uyanıyor ve kapağın yosunlu kilidi tek bir tıkırtıyla açılıyor."),
            (N_, "Kule ile şapel, aynı eli tanıyor.")),
        "c18_dua": T(
            (N_, "Dizlerin suya gömülüyor ama dua dudaklarından akıyor: 'Terazi şaşırdı...' Kapağın altından hafif bir ışık yükseliyor."),
            (N_, "Sular çekiliyor; sanki dua, bir kapıyı değil, bir göğsü açmış.")),
        "c18_mumlari_yak": T(
            (N_, "Otuz altıncı mum yanıyor; küçük alevin içinde bir yüz beliriyor, sonra siliniyor."),
            ("Kapağın Altındaki Ses", "Hâlâ erken.")),
    },
    "s19": {
        "c19_sevra_sayfasi": S(
            (N_, "Defterin ortasında kıvrılmış bir sayfa: 'Kız kardeşim... yedinci günde kapı olmayı seçti.' El yazısı Sevra'nın tespihindeki harflere benziyor."),
            (N_, "Sayfanın kenarında kurumuş tek bir damla var: bir gözyaşı ya da bir mühür.")),
        "c19_gunluk_esle": S(
            (N_, "Kule günlüğünü defterin yanına koyuyorsun. İki yazı birbirine uyuyor: aynı elden, farklı yüzyıllarda."),
            (N_, "Sayfaların kenarlarında aynı küçük terazi; her ikisinde de terazinin sol kefesi boş.")),
        "c19_sise_al": T(
            (N_, "Şişedeki parşömeni koynuna sokup mahzenden çıkıyorsun; tozu hâlâ sıcak."),
            (N_, "Arkandan defterin kapağı kendiliğinden bir kez çarpıp kapanıyor.")),
        "c19_cik": T(
            (N_, "Defteri kapatıyorsun. Kapaktaki terazi bir an titriyor; sanki bir gün tekrar açılacağını biliyor."),
            (N_, "Mahzenden çıkarken raflar arkandan, tek bir iç çekişle, birbirine yaklaşıyor.")),
    },
    "s20": {
        "c20_corba_ikram": T(
            ("İlse", "Ye, yolcu. Yarın ben değil, bataklık seni besleyecek."),
            (N_, "Çorbanın buharı pencereye çarpıp küçük bir yüz çiziyor; sonra siliniyor.")),
        "c20_ilse_ikram_kefe": T(
            ("İlse", "Kefe çayı: yedi ot, bir dua. Bu gece rüya görmen için değil, görmeyesin diye."),
            (N_, "Çay acı ve sıcak; boğazından geçerken zar cebinde bir kez rahat bir nefes gibi çarpıyor.")),
        "c20_nobet": T(
            (N_, "Pencerede nöbet tutuyorsun. Gri ışıklar suyun üstünde bir yarım daire çiziyor; her yaklaşışta çan bir kez, daha alçak bir sesle çalıyor."),
            (N_, "Sabaha karşı ışıklardan biri senin pencerene doğru bir saniye durup dönüyor.")),
        "c20_sorular": S(
            ("İlse", "Kül Müritleri... yirmi yıldır aynı rüyayı görüyorlar: zarın düştüğü an. Onlar için zar bir kader değil, bir mühür."),
            ("İlse", "Başlarındaki adam Vesk. Gözleri yorgun ama eli sağlam. Ona acıma; acımak, onların silahı.")),
    },
    "s21": {
        "c21_sahte_zar": T(
            (N_, "Sahte zarı uzatırken parmaklarının titremesini bastırıyorsun. Vesk onu avucunda çeviriyor."),
            ("Vesk", "(kemiği tartarak) Bu kemik, bir kemikçinin kemiği. Ama kemikçiler de bazen yanılır."),
            (N_, "Müritlerin arasında bir fısıltı dolaşıyor; yalan için yeterince zaman kazanıyorsun.")),
        "c21_sevra_adi": T(
            ("Vesk", "Sevra... O kadın yüz yıl daha hesap tutsun, taş yine kırık."),
            (N_, "Müritlerin kapüşonları rüzgârda tek bir yöne kayıyor; Sevra'nın adı onları yaralamış gibi.")),
        "c21_teslim": T(
            ("Vesk", "Diz çöken iyi bir yolcu. Konuşalım. Ama bil: sözcüklerim de hançerim kadar keskin."),
            (N_, "Suyun yüzeyi, dizlerinin altında bir an dalgasız donuyor.")),
    },
    "s22": {
        "c22_izleri_sur": T(
            (N_, "Çamurlu izler üç kişiye ait; ama üçüncü iz, diğerlerinden hafif, bir çocuğun adımı gibi."),
            (N_, "Kül müritlerinin kampında bir çocuk mu var? Düşünce, yürürken ayağına bir taş gibi takılıyor.")),
        "c22_ilse_geri": T(
            ("İlse", "Hayattasın. Çan bir kez daha çalacak; bu seferki senin için."),
            (N_, "İlse gözlerini yumup çanın sesine kulak veriyor; sana el sallamıyor, yalnızca yola bakıyor.")),
    },
    "s23": {
        "c23_hazine": T(
            ("Sabe", "Sikkeler gerçek... Kervan kimsenin değil; ama hazine her zaman birinin."),
            (N_, "Sabe sikkeleri ağzında çevirip dişiyle sınıyor; sonra gülümseyip kesesinin ağzını açıyor.")),
    },
    "s24": {
        "c24_sabe_notu": T(
            (N_, "Sabe'nin söylediği gibi bezi avcuna sarıyorsun; kül terazisi bezin altında bir kor gibi sızlıyor."),
            (N_, "Yüzünü bir şal ile örtüp kalabalığa karışırken, bir çocuk dönüp sana bakıyor; sonra gülümsüyor.")),
        "c24_yuna_haber": T(
            ("Yuna", "(hatıra) Kapıda adını verme; yalnızca bir sözü: 'Kefe geçti.' Gerisini sur kendisi tamamlar."),
            (N_, "Yuna'nın sesi, sazlıkların hışırtısıyla karışarak son bir kez kulağında dolaşıyor.")),
        "c24_garrik_kizi": T(
            (N_, "Hatırayı nöbetçiye gösteriyorsun: kızın saçından örülmüş küçük bir bileklik. Nöbetçi bir an gözlerini kısıyor."),
            ("Nöbetçi", "Garrik'in kızı... Biz de bir şey borçluyuz ona.")),
    },
    "s25": {
        "c25_zari_goster": T(
            ("Nöbetçi", "(dehşetle geri çekilip) Çatlak yüz? İlanın... hayır, bu gerçek."),
            (N_, "Nöbetçinin elindeki mızrak titriyor; kalabalık fısıldaşmaya başlıyor, kapının üstündeki bayrak bir an rüzgârsız dalgalanıyor.")),
        "c25_damga": T(
            ("Nöbetçi", "Damga geçer. Ama avucuna dikkat et; bu şehirde bir iz iki iz doğurur."),
            (N_, "Nöbetçi damgayı muayene ederken kapı demirinin soğuğu bir an avucuna sızıyor.")),
        "c25_sur_nobetcisi": T(
            ("Nöbetçi", "(fısıltıyla) Kefe seninle. Kapıdan değil, saman arabasının ardından. Dilsiz numara yap."),
            (N_, "Nöbetçi yüzünü çevirip tek bir ölü bakışla kalabalığı süzüyor; planı yapılmış bir oyun gibi.")),
        "c25_sepet": T(
            (N_, "Sepet kapısı, kesilmiş hayvan atıkları taşıyan bir arabanın ardında duruyor. İçeri sızarken ardında kapı gıcırdıyor; sanki surlar seni yutuyor."),
            (N_, "Sepetin içinde bir an, kendi nefesinin kokusunu başka birine aitmiş gibi duyuyorsun.")),
        "c25_kul_damgasi": T(
            (N_, "Avucunu açık tutarak yürüyorsun. Müritler bir an öne çıkıyor, sonra damgayı görüp geri çekiliyor; kalabalık ise senden iki adım uzak duruyor."),
            (N_, "Kapıdan geçerken kül terazisi avucunda sıcak bir mühür gibi atıyor.")),
    },
}

# =============================================================== 3. GÜN
RESP[3] = {
    "s01": {
        "c01_ilan_parcasi": S(
            (N_, "Yırtık parça cebinden çıkıyor: kenarında kemik tozuyla basılmış bir mühür. Üstünde, ince bir elle: 'Vesk'in kardeşi, yedinci gün.'"),
            (N_, "Mührün altında, daha küçük: 'Lonca bilir.' İki kelime, bir şehrin yarısını ele veriyor.")),
        "c01_figur_vaadi": T(
            (N_, "'Üçüncü günde buluşuruz,' diyen sesi hatırlıyorsun. Kalabalığın gözlerinde onun yüzünü arıyorsun, ama herkesin yüzü senin yüzün gibi kapanıp kayboluyor."),
            (N_, "Kapının gölgesinde bir an için tanıdık bir silüet duruyor; sonra yalnızca duman.")),
        "c01_kul_damgasi": S(
            (N_, "Bez avucuna sarılırken kül terazisi kıpırdıyor, sanki sızlıyor. Sargının altındaki iz bir an kırmızıya dönüyor."),
            (N_, "Birkaç adım ötede bir çocuk, senin sarılı elini fark edip kendi elini ağzına kapatıyor.")),
        "c01_sepet_yolu": T(
            (N_, "Arka sokak dar ve yosunlu; çöp arabalarının arasından geçerken kalabalığın uğultusu bir nehir gibi uzaklaşıyor."),
            (N_, "Duvarların kenarında kemik tozuyla çizilmiş sayısız küçük terazi var; hepsi aynı yöne bakıyor.")),
        "c01_kapi_lutfu": T(
            (N_, "Kendiliğinden açılan kapıyı düşünüyorsun; omuzlarını dik tutunca nöbetçiler senden gözlerini kaçırıyor."),
            (N_, "Kapının lütfü, bir korumadan çok bir borç gibi omuzlarında duruyor.")),
        "c01_kefe_isaretcisi": T(
            ("İşaretçi", "(fısıltıyla) Kefe seninle yürüyor. Bu sokağı izle; üçüncü kapıda bekle."),
            (N_, "Kapüşonlu bir figür kalabalığın içinde bir elini sallayıp kayboluyor; elinde kemik bir terazi parlıyor.")),
    },
    "s02": {
        "c02_sabe_indirimi": T(
            ("Tezgâhtar", "Sabe'nin adı mı? O kadının kefili yeter. Al şunu, borç yazılır."),
            (N_, "Tezgâhtar kapüşonlu pelerini omzuna atıp defterine bir satır ekliyor; Sabe'nin adı orada, birçok yerde var.")),
        "c02_orwen_damga": T(
            ("Nöbetçi", "Karantina damgası... Orwen'in mührü. Peki, geç; ama avucunu iki kez kontrol edeceğim."),
            (N_, "Nöbetçi damgayı bir mum alevine tutup gözlerini kısıyor; sonra başını sallıyor.")),
        "c02_kul_damgasi_sar": T(
            (N_, "Pelerinin kolluğunu avucunun üstüne çekiyorsun; kül terazisi kumaşın altında bir nabız gibi atıyor."),
            (N_, "Nöbetçiler avuçlarını kontrol ederken senin elin, gölgenin altında, görünmez bir yumruk.")),
    },
    "s03": {
        "c03_garrik_haber": S(
            ("Pazarcı", "Garrik'in kızı mı? Evet, kapı yakınında bir çocuk soruyordu. Kapüşonlu bir adam ona bir kemik parçası verdi."),
            (N_, "Sözlerin sonunda pazarcının gözleri kaçıyor; bir şey saklıyor ve sakladığı, bir şehir kadar ağır.")),
        "c03_pip_birak": T(
            (N_, "Çocuğun peşinden gitmiyorsun. Kalabalığın içinde onun kıkırtısı bir an duyuluyor."),
            ("Pip", "(uzaktan) Bir gün borcumu ödeyeceğim, yabancı!")),
    },
    "s04": {
        "c04_ikiz_bilgisi": S(
            ("Orlu", "Sur üstündeki figür... İkiz değil, senin 'birinci' denen taşıyıcınmış. Yüzü seninki çünkü zar bir yüz verir ve onu geri alamaz."),
            ("Orlu", "Şu anda Kervan Kavşağı'ndaki en tehlikeli şey, ikizin değil; onun peşinden gelen Müritler.")),
        "c04_murit_bilgisi": S(
            ("Orlu", "Müritler Kuyu Sokağı'nın altındaki eski bir tahıl ambarında kamp kuruyor. Gece fener taşıyorlar; gündüz hamallık yapıp altın topluyorlar."),
            ("Orlu", "Lonca ambarlarından birinde ise onlarla ortak bir iş var; ama bunu sana ayrı satarım.")),
        "c04_lonca_bilgisi": S(
            ("Orlu", "Vael seni aramıyor, yolcu; zarı arıyor. Çatlak yüz onun elinde bir servet; karşılığında Müritler'den himaye alıyor."),
            ("Orlu", "Teklifini kabul edersen koruma da alırsın, bağımlılık da. Reddedersen ikisini de kaybedersin.")),
        "c04_sevra_haber": S(
            ("Orlu", "Sevra'nın kız kardeşi... Kayıtlarda adı yok, yalnızca bir terazi işareti. Şehrin altındaki eski bir kuyuya inmiş, bir daha çıkmamış."),
            (N_, "Orlu defterinde bir satırın üstünü gölgeleyip sayfayı çeviriyor: bazı sırlar kayıtlı olsa bile yazılmaz.")),
        "c04_defter_goster": S(
            ("Orlu", "Kefe defteri! O defteri okuyanı hâlâ yaşayan olarak görmek... bu şehir için bir mucize."),
            ("Orlu", "Otuz beş ad, otuz beş yedinci gün. Doğru. Otuz altıncı satırı ise yalnızca bir kişi yazabilir.")),
        "c04_pip_notu": S(
            ("Orlu", "Pip... o çocuk bana iki yıldır borçlu. İpucunu doğrulamak için bir şey bırakıyorsun, doğru."),
            (N_, "Orlu defterine bir satır ekliyor; mürekkep kuruyor, sır büyüyor.")),
        "c04_cik": T(
            ("Orlu", "Hiçbir şey almamak da bir satın almadır, yolcu. Genelde en pahalısı."),
            (N_, "Kapının çanları sen çıkarken tek tek, nazik bir sesle çalıyor; son çan hiç susmuyor.")),
    },
    "s05": {
        "c05_oda": T(
            ("Hancı", "On beş altın, sıcak su, yumuşak yatak. Bir şey duyarsan, kapıyı açma."),
            (N_, "Anahtar elinde ağır; üst katın koridorunda her kapının altından ince bir ışık sızıyor, her ışığın ardında başka bir kâbus.")),
        "c05_hol": T(
            ("Hancı", "Bir altın, bir köşe. Yastık sende, rüya sende."),
            (N_, "Holün taşları soğuk ve kalabalık; uyuyanların nefesi tek bir ritimde yükselip alçalıyor.")),
        "c05_dorn_notu": T(
            ("Hancı", "Dorn'un adamı mı? O kayıkçı bana hâlâ üç altın borçlu. Neyse; indirim senin için, borç ise onun için."),
            (N_, "Hancı kıkırdarken tezgâhın altından bir anahtar çıkarıp sana uzatıyor: Dorn'un adı, bu şehirde kapılar açıyor.")),
        "c05_ilse_notu": T(
            ("Hancı", "Kefe işareti... İlse'nin balıkçı kuşağından. Otur, yolcu; Kefe'nin misafirine çorba bedava."),
            (N_, "Hancı tezgâhın yanındaki köşeyi gösteriyor; ocağın ışığı, oturduğun yere uzun bir terazi gölgesi düşürüyor.")),
        "c05_golgedeki_adam": S(
            ("Gölgedeki Adam", "(başını kaldırmadan) Kim olduğum önemli değil. Önemli olan, kimin beni sana gönderdiği."),
            (N_, "Kapüşonunun altından bir an için kemik beyazı bir eldiven parlıyor; sonra yeniden gölge. Adam, tek bir kelime daha etmiyor.")),
    },
    "s06": {
        "c06_tespih": S(
            ("Zehra", "Bu kemik... zar kemiğiyle aynı. Kefe'nin Taş'tan çaldığı bir parça."),
            ("Zehra", "Tespih bir sayaç değil, bir anahtardır. Ama hangi kapının, söylemem.")),
        "c06_kefe_feneri": S(
            ("Zehra", "Kefe feneri... Yanmayı bırakmadan yanan tek fener. Taşıyan, ona borçludur."),
            (N_, "Zehra fenerin camına parmak ucuyla dokunuyor; alevin içinde yirmi yıl öncesine ait küçük bir gölge geçiyor.")),
        "c06_vesk_kemik": S(
            ("Zehra", "Müritler'in kemiği. Daha kaba, daha taze. Taşın değil, bir insanın kemiği."),
            ("Zehra", "Bu zarın bir kopyası; ya da ilk denemesi.")),
    },
    "s07": {
        "c07_dorn_isareti": T(
            ("Darya", "Dorn'un bakırı. Dorn borçlarını unutmaz; ben de. Geç."),
            (N_, "Darya taburesinden inip kapının ağlarını tek elle kaldırıyor; arkasından mahzenin gürültüsü bir dalga gibi çarpıyor.")),
        "c07_orlu_ismi": T(
            ("Darya", "Orlu'nun adı... Defter tutar, biliyorum. İçeri; ama sırrını burada bırak."),
            (N_, "Darya bıçağını bilemeye devam ederken kapıyı tek ayağıyla itiyor.")),
        "c07_sabe_notu": T(
            ("Darya", "Sabe'nin kervan notu. İyi bir kadın; ama notu kervanın dışında okumam."),
            (N_, "Darya notu bir kez kokluyor, sonra sana geri uzatıyor: bataklık, yağ ve gülümseme kokuyor.")),
        "c07_darya_sor": S(
            ("Darya", "Bu kapıda dururum çünkü babamın bir zar yüzünden öldüğünü biliyorum. Başka bir şey bilmiyorum."),
            ("Darya", "Bıçağımı bilerim, çünkü bıçak soru sormaz. Sen sorular sorar gibisin; belki biraz daha yaşarsın.")),
    },
    "s08": {
        "c08_marn_borcu": T(
            ("Marn", "(şaşkınlıkla) Borcumu... Ödeyeceğine inanmıyordum. Hesabım yanlış çıktı; seni sevdim."),
            (N_, "Marn kesesini sıkıca kavrayıp masadan kalkıyor; gözlüğünün arkasındaki gözleri ilk kez parlıyor.")),
        "c08_marn_dinle": S(
            ("Marn", "Kader Masası'nın zarı adil değil. Otuz altı yüzün olasılığı eşit olmalı; ama bu masada on yedi gelme olasılığı iki kat."),
            ("Marn", "Yani biri zarı hileli yapmış; ya da zar, birinin elini tanıyor.")),
        "c08_defter_marn": S(
            ("Marn", "Otuz beş ad, otuz beş yedinci gün. Aralarındaki mesafe kırk yıl, kırk yıl, kırk yıl. Bir düzen var."),
            ("Marn", "Otuz altıncı kişi ise bu düzene ait değil; ya da düzeni bozan.")),
        "c08_izle": S(
            (N_, "Masanın etrafında altı oyuncu, bir krupiyer, bir ölü sessizlik. Her atışta krupiyerin sesi bir tık değişiyor: kazanana güler gibi, kaybedene ağlar gibi."),
            (N_, "Zar yuvarlanırken otuz altıncı yüz hep aşağıda kalıyor.")),
    },
    "s09": {
        "c09_pip_yardim": T(
            ("Pip", "Borcum mu? Tamam, tamam... Şu duvara yaslan ve ses çıkarma."),
            (N_, "Pip bir kapağı kaldırıp karanlık bir deliğe işaret ediyor; çocukça bir kahkahayla fısıldıyor: 'Hoş geldin.'")),
    },
    "s10": {
        "c10_darya_tut": T(
            ("Darya", "Yirmi beş altın. Ucuz sayılır; ama ben ucuzum diye düşünme."),
            (N_, "Darya kılıcını kabzasından kavrayıp bir yay çiziyor; gözleri ilk kez gülümsüyor.")),
        "c10_darya_ilgi": T(
            ("Darya", "Ücret değil, bir söz. Babamın zarını nerede bulduğunu bana anlat; yeter."),
            (N_, "Darya kılıcını omzuna alıp yanında yürümeye başlıyor; adımları, senin adımlarına yarım tık geç uyuyor.")),
        "c10_pip_tut": T(
            ("Pip", "Sekiz altın! Süper. Beni al, ama borçları hâlâ benden alacaksın."),
            (N_, "Pip parayı havaya atıp yakalıyor; bir göz kırpışla kaybolup bir sonraki gölgeden yeniden beliriyor.")),
        "c10_pip_borc": T(
            ("Pip", "Borcumu ödemek için bir yoldaşlık! Bu ilk kez bir borcu ödüyormuşum gibi hissettirdi."),
            (N_, "Pip omzundaki çantayı düzeltirken kıkırdıyor; küçük bir çocuğun büyük bir kararı gibi.")),
        "c10_marn_tut": T(
            ("Marn", "On altın... Hesaplarım yanlış çıkmadıkça, benimle yürürsün."),
            (N_, "Marn defterini koltuğunun altına alıp bir kalem kulağına yerleştiriyor; yola hazır.")),
        "c10_marn_borc": T(
            ("Marn", "Borcumu ödedin; ben de kendi payımı ödeyeceğim. Yoldaşlık hesaba dahil."),
            (N_, "Marn gözlüğünü düzeltip ilk kez bir sayıya değil, sana bakıyor.")),
        "c10_yalniz": T(
            ("Kendi Sesin", "Tek başına yürümek ya cesaret ya kibir. Orman hangisi olduğunu bilir."),
            (N_, "Avluda üç gölge birbirinden ayrılıp kendi karanlıklarına çekiliyor; fener, tek bir gölgeyle kalıyor: seninkiyle.")),
    },
    "s11": {
        "c11_kabul": T(
            ("Vael", "Akıllı seçim. Altın peşin, gerisi sonra."),
            (N_, "Vael bir kese altını masanın üstünden sana doğru kaydırıyor; tartı ağırlıklarından biri küçük bir çınlama bırakıyor.")),
        "c11_reddet": T(
            ("Vael", "Reddetmek, kimseye ait olmamaktır. Bu şehirde hiç kimse yalnız yürümez, yolcu."),
            (N_, "Vael'in gülümsemesi bir an için sertleşiyor; muhafızlarından biri bir adım öne çıkıyor.")),
        "c11_resim": S(
            ("Vael", "Resim mi? Birinci taşıyıcı. Yüzü çatlak, adı kayıp. Duvarımda durur, çünkü onu unutmak istemiyorum."),
            ("Vael", "Yüzü sana benziyor mu? Hayır... Ama yüzünüz bir şeyin parçası. Ben yalnızca onu koruyorum.")),
        "c11_darya": T(
            ("Darya", "Beş değil, yedi. Ama yedisi de aynı."),
            (N_, "Vael'in muhafızları gözlerini Darya'dan alamıyor; biri sessizce eli kılıcında geri çekiliyor.")),
        "c11_pip": T(
            ("Pip", "(fısıltıyla) Anahtar bir cebinde, kese öbüründe, mühür bileğinde. Üçünü de aldım, geri koydum."),
            (N_, "Pip tek bir göz kırpışla yeniden senin yanında; elleri boş, gözleri zafer dolu.")),
        "c11_marn": T(
            ("Marn", "(fısıltıyla) Yirmi sekizinci cümlede yalan söyledi. Tonu değişti, kelimeler aynı kaldı."),
            (N_, "Marn defterine küçük bir çizgi çekiyor: Vael, hesaplanmış bir adam.")),
        "c11_murit_bilgisi": T(
            ("Vael", "(bir an donuklaşıp) Kampı biliyorsun... Peki. Bunu konuşmadan önce Orlu'ya hesap vermem gerekir."),
            (N_, "Vael'in parmakları tartı ağırlıklarının üzerinde bir an titriyor; sonra susuyor.")),
        "c11_vesk": T(
            ("Vael", "Vesk zarı sahte sanıyor... Hmm. Bu bana yarar. Sana da."),
            (N_, "Vael kadehini kaldırıp duvardaki resme doğru yarım bir selam veriyor.")),
    },
    "s12": {
        "c12_darya_savas": T(
            ("Darya", "(sırtını kapıya yaslayıp) Üç nefes. Sonra arkandayım."),
            (N_, "Darya muhafızların yanına doğru sakin adımlarla yürüyor; kılıç kabzasındaki eli, kıpırtısız.")),
        "c12_pip_kasa": T(
            ("Pip", "(tırnağını kilitte çevirerek) Tık. Bir daha. Tık. Hepsi açık; içeriden korkma."),
            (N_, "Kasaların kapakları tek tek aralanıyor; Pip, kıkırdayarak gölgelerin arasında kayboluyor.")),
        "c12_marn_defter": T(
            ("Marn", "Yedi kez aynı kod: Vael'in ambar numarası. Bu sevkiyat Müritler'e gidiyor."),
            (N_, "Marn kayıtları kapatıp yaşlı bir hesapçının huzursuzluğuyla gözlüğünü düzeltiyor: sayılar bir ihaneti çiziyor.")),
        "c12_vael_ihbar": T(
            ("Muhafız", "Müritler mi? Burada mı? (yüzü bembeyaz) Hemen toplanın!"),
            (N_, "Ambarda kargaşa çıkıyor; bu kargaşa seni de ele verebilir.")),
    },
    "s13": {
        "c13_lonca_muhru": T(
            ("Muhafız", "Efendi Vael'in mührü. Geç, yolcu; ama burası hiçbir mühür için yeterince derin değil."),
            (N_, "Muhafız meşalesini bir adım yana çekiyor; merdivenin ilk basamağı ışıkta, sonrası karanlıkta.")),
        "c13_darya_on": T(
            ("Darya", "(muhafıza yaklaşıp) Kenara çekil. Bir daha söylemeyeceğim."),
            (N_, "Muhafız, Darya'nın gözlerine bakıp bir adım yana çekiliyor; kavga bile çıkmadan.")),
        "c13_pip_anahtar": T(
            ("Pip", "(kulağını kilide dayayıp) Kilit yorgun. Tek bir dokunuş, bitti."),
            (N_, "Kilidin içinden küçük bir 'tık' geliyor; Pip zafer işareti yapıyor.")),
        "c13_marn_dil": T(
            ("Marn", "Kazı 'inen çıkmaz' diyor. Eski bir Lonca özdeyişi; ama sayı dizisi bir tuzağı işaret ediyor, dikkat."),
            (N_, "Marn parmağını kazının son çizgisinde durduruyor: basamağın altı boş.")),
    },
    "s14": {
        "c14_lonca_muhru": T(
            ("Muhafız", "Mühür Efendi'nin. Kapı açılıyor; ama arşivde ne bulacağını bilmiyorsun."),
            (N_, "Demir kanat, bir nefes gibi gıcırdayarak aralanıyor; içeriden eski kâğıdın tozlu kokusu geliyor.")),
        "c14_kule_anahtari": T(
            (N_, "Avucundaki iz ses kilidinin kemiğine değiyor; kapı, bir iç çeker gibi gıcırdayarak aralanıyor."),
            (N_, "Kule ile mahzen, aynı elden çıkmış iki kilit gibi birbirini tanıyor.")),
        "c14_kefe_isareti": T(
            (N_, "Kefe işaretini kemik kilide bastırıyorsun; kilidin içinde eski bir dua yankılanıyor ve mekanizma sessizce yer değiştiriyor."),
            (N_, "Muhafızlar hiçbir şey duymamış gibi gözlerini önlerine dikiyor.")),
        "c14_pip_kilit": T(
            ("Pip", "Üç kilit, üç saniye. Kemik güzel; altın küçük; ses benim."),
            (N_, "Pip kapıya eğilip kendi sesiyle kilide bir ninni mırıldanıyor; kilit, uykulu bir çocuk gibi teslim oluyor.")),
        "c14_darya_kapi": T(
            ("Darya", "(muhafızlara bakıp) Bu kapı senin değil. İkimiz de biliyoruz."),
            (N_, "Muhafızlar tek kelime etmeden gözlerini kaçırıyor; kapı yavaşça aralanıyor.")),
        "c14_marn_kazi": T(
            ("Marn", "Ses kilidi bir tekerleme: 'Terazi şaşar, kefe taşar, gün yedinci olur.' Söyle, açılır."),
            (N_, "Tekerlemeyi fısıldadığında kapının içinde bir dişli bir adım geri çekiliyor.")),
        "c14_yumrukla": T(
            ("Muhafız", "(boğuk) Gürültü yapma, yolcu. Kapı açılmak istediğinde açılır."),
            (N_, "Muhafızın gözleri bir an kapıya, bir an sana kayıyor: sanki aynı kapıya iki ayrı anahtar bekliyorlar.")),
        "c14_maymuncuk": T(
            (N_, "Maymuncuk Yadigârı'nın ince çeliği üç kilide sırayla süzülüyor. Altın, kemik, ses: hiçbiri sesli olmuyor."),
            (N_, "Kapı bir nefes gibi açılıyor; muhafızlar hâlâ yerinde duruyor, hiçbir şey fark etmemiş gibi.")),
    },
    "s15": {
        "c15_rehber": T(
            ("Lenor", "On altın. Okuyacaksın ve unutacaksın; arşiv sır tutmaz, tutuyor görünür."),
            (N_, "Lenor büyüteciyle bir rafı işaret ediyor ve seni, kâğıt kokulu bir koridora doğru yürütüyor.")),
        "c15_defter_goster": T(
            ("Lenor", "(gözlüğünü indirip) Kefe defteri... 35 ad. Demek sen okudun. Rehberlik ücretsiz; ama okuduğunu burada anlat."),
            (N_, "Lenor'un parmakları bir anda heyecanla titriyor; yıllardır yalnızca ölüleri dinlemiş bir adamın ilk dinleyicisi sensin.")),
        "c15_marn_arsiv": T(
            ("Marn", "(raflara bakıp) Üçüncü koridor, dördüncü raf, ikinci sıra. Lenor'a gerek yok."),
            (N_, "Marn yürürken parmağıyla rafları sayıyor; kâğıt kokusu içinde ilk kez rahat soluyor.")),
        "c15_orlu_ismi": T(
            ("Lenor", "Orlu'nun arkadaşı mı? O adamın sırlarını bana sattığını sanıyor; hiç satmadı."),
            (N_, "Lenor kıkırdarken tozlu bir defter yere düşüyor; ikinizin bakışları aynı anda sayfaya iniyor.")),
        "c15_kendi_basina": T(
            (N_, "Rafların arasında yürürken defterlerin bir kısmı sen yaklaştıkça hafifçe titriyor; bir kısmı ise nefesini tutuyor."),
            (N_, "Üçüncü koridorun girişinde yerde bir iz buluyorsun: ayakkabı izi, taze ve yalın ayak değil.")),
    },
    "s16": {
        "c16_sevra_dosyasi": T(
            (N_, "Dosya ince: bir kadının adı, bir tarih, bir kuyu. Altına el yazısıyla: 'Terazi, kardeşim için.'"),
            (N_, "Sayfanın köşesinde kurumuş bir saç teli; Sevra'nın alnındaki kül çizgisinin aynı rengi.")),
        "c16_darya_baba": T(
            ("Darya", "(sayfayı çevirirken sesi titriyor) Baba... demek buradaymış. Bir satır: 'Zarı sevdiği için değil, bıraktığı için öldü.'"),
            (N_, "Darya sayfayı göğsüne bastırıyor; kılıcını tutan el ilk kez gevşiyor.")),
        "c16_marn_hesap": T(
            ("Marn", "Kırk yıl, kırk yıl, kırk yıl. Ve en son kırk yıl kırk gün. Otuz altıncı kişi bu aralığa sığmıyor."),
            (N_, "Marn kalemini defterde durdurup sana dönüyor: hesabın dışında kalan, senin.")),
        "c16_pip_kopya": T(
            ("Pip", "Üç sayfa, bir cümle, bir isim. Gerisi hafızamda."),
            (N_, "Pip koynundan çıkardığı kopyaları, tek bir hareketle yeniden saklıyor; gözleri ilk kez dalgın.")),
        "c16_yedinci_gun": T(
            (N_, "Defterdeki cümleyi dosyalarla karşılaştırıyorsun: her dosyanın son satırı aynı kelimeyle bitiyor: 'kapı'."),
            (N_, "Kelime, kandilin ışığında bir an için bir kapı eşiğinin gölgesine dönüşüyor.")),
        "c16_kapat": T(
            (N_, "Dosyaların üzerindeki kandil ışığı titreyerek sönüyor. Odayı bırakırken çivilerdeki kemik parçaları arkandan tek bir ses halinde fısıldıyor."),
            (N_, "Tek bir kelime: 'Dön.'")),
    },
    "s17": {
        "c17_darya_kalkan": T(
            ("Darya", "(kılıcıyla bir dikeni kesip) Sol tarafa koş! Ben arkanı tutarım!"),
            (N_, "Dikenlerin biri Darya'nın kılıcına çarpıp kıvılcım saçıyor; geçidin sonunda muhafızlar geri çekiliyor.")),
        "c17_pip_havalandirma": T(
            ("Pip", "(menfezden süzülürken) Gel, gel! Dar ama sana yeter!"),
            (N_, "Menfezin içi nem ve toz kokuyor; ileride Pip'in kıkırtısı bir fener gibi yol gösteriyor.")),
        "c17_marn_desen": T(
            ("Marn", "Çöken sıra: üç, yedi, on iki... Şimdi on sekiz. Yürü!"),
            (N_, "Plakalar, Marn'ın saydığı sırayla birer birer çöküyor; sen her seferinde bir adım önde kalıyorsun.")),
        "c17_lonca_muhru": T(
            ("Muhafız", "(yüzünü buruşturarak) 'Efendi çağırdı...' Neden bana söylenmedi? Geç; ama Efendi'ye hesap vereceğim."),
            (N_, "Muhafızlar yol veriyor; arkandan tavandaki dikenlerin yeniden yükseldiğini duyuyorsun.")),
        "c17_geri": T(
            (N_, "Arşive geri koşup kapıyı içeriden sürgüler gibi kilitliyorsun. Dışarıda dikenler tavandan inip çıkarken bir ses:"),
            ("Muhafız", "Kaçarak çözülmez, yolcu.")),
    },
    "s18": {
        "c18_tunel_satin_al": T(
            ("Vael", "Yirmi altın. Tünelin haritası; ama harita yolun kendisi değil."),
            (N_, "Vael parşömeni masanın üstünde yuvarlayıp sana uzatıyor; mürekkebi hâlâ ıslak: sabahtan çizilmiş.")),
        "c18_defter_santaj": T(
            ("Vael", "(yüzü kül gibi) O defter... Nerede buldun? Pekâlâ. Harita senin; defter benim sırrım."),
            (N_, "Vael'in parmakları tartı ağırlıklarını bir bir sıkıyor; hepsi aynı anda çınlıyor.")),
        "c18_anlasma_hatirla": T(
            ("Vael", "Anlaşmamız geçerliydi, ama bu sabah bozuldu. Yine de himaye sözünü tutarım; haritayı veriyorum."),
            (N_, "Vael'in gözleri bir an için gerçek bir yorgunlukla kararıyor; sonra yeniden hesapçı bir adamın gülümsemesi.")),
        "c18_vesk_bilgisi": T(
            ("Vael", "Vesk zarı sahte sanıyor... Bu bana vakit kazandırır. Harita senin."),
            (N_, "Vael haritayı uzatırken gülümsüyor; ama o gülümsemenin altında hiç ısınmayan bir şey var.")),
        "c18_darya_tehdit": T(
            ("Darya", "(kadehi eğerek) Güzel kadeh. Kırılırsa yazık."),
            ("Vael", "(sesi titreyerek) Haritayı alın!")),
        "c18_pip_harita": T(
            ("Pip", "(parşömeni göğsüne sokarak) O kadar şişmandı ki fark etmedi."),
            (N_, "Vael masadan kalkarken yanlış bir şeyin eksildiğini hissediyor; ama bakışı sende değil, kadehinde kalıyor.")),
        "c18_gec": T(
            ("Vael", "Reddet. Ama tünelin yarısı benim; ve yarısı yanıyor."),
            (N_, "Vael elini bir kez çırpıyor; muhafızlar seni kapıya kadar yan yana yürütüyor.")),
    },
    "s19": {
        "c19_sahte_zar": T(
            ("Vesk", "(öfkesi kısa bir an dalgalanıp) Sahte... Beni kandırdın. Bu bedeli ödeyeceksin."),
            (N_, "Müritlerin sıraları bir an bozuluyor; Vesk'in öfkesi onların ürkekliğini yakıyor.")),
        "c19_kul_damgasi": T(
            (N_, "Avucundaki kül terazisini kaldırıyorsun. Müritlerin kapüşonları öne eğiliyor; mızraklar bir an yere iniyor."),
            ("Vesk", "Damga... Bu bir ihanet değil, bir hatırlatma.")),
        "c19_darya_kalkan": T(
            ("Darya", "(kılıcını kaldırıp) Geri çekilme. Ama arkamda dur."),
            (N_, "Darya'nın kılıcı alevin ışığında bir yay çiziyor; üç mürit tek hamlede geri itiliyor.")),
        "c19_pip_yol": T(
            ("Pip", "Çatı, çatı! Beni takip et, düşersen ben tutmam!"),
            (N_, "Pip kirişlerin üstünde bir kedi gibi ilerliyor; sen onun gölgesine basarak yol alıyorsun.")),
        "c19_marn_hesap": T(
            ("Marn", "Her yedi adımda bir sola. Şimdi... şimdi!"),
            (N_, "Müritlerin ağı, Marn'ın saydığı yedinci adımda bir boşluk bırakıyor; tam oradan süzülüyorsun.")),
        "c19_yangin_ici": T(
            (N_, "Yangının içinden yürüyorsun; saçların kavruluyor, ama ateş seni yalnızca yalıyor, yutmuyor."),
            (N_, "Arkanda, yanan halıların üstünde bir ilahi yükseliyor; her satır bir öncekinin tersi.")),
    },
    "s20": {
        "c20_cesme_su": T(
            (N_, "Çeşmenin suyu külle karışmış ama soğuk; avuçlarına dolan su seni bir an kendine getiriyor."),
            (N_, "Yüzündeki is, suyun içinde bir terazi biçimine dönüp dağılıyor.")),
        "c20_darya_kalkan": T(
            ("Darya", "(araba kasasını omzuyla kaldırarak) Çıkar onları! Ben müritleri tutarım!"),
            (N_, "Darya'nın omuzları, yanan kirişlerin altında bir dağ gibi duruyor; müritler bir an için bile yaklaşamıyor.")),
        "c20_pip_catilar": T(
            ("Pip", "Şu yoldan! Alevler aşağıda, ben yukarıdan biliyorum!"),
            (N_, "Çatılar boyunca koşuyorsunuz; aşağıda şehir bir kızıl nehir gibi akıyor.")),
        "c20_marn_rota": T(
            ("Marn", "Yangın kuzeye gidiyor. Güneyde yetmiş adım boşluk var. Koş."),
            (N_, "Marn'ın hesabı tuttuğunda, alevlerin arasından yetmiş adımlık sakin bir koridor açılıyor.")),
        "c20_ilan_pelerin": T(
            (N_, "Pelerini başına çekip kalabalığın içine karışıyorsun. Müritler iki sokak ötede seni arıyor; ışıkları senin yanından geçip gidiyor."),
            (N_, "Kapüşonun altında kendi nefesin bile yabancı geliyor.")),
        "c20_kos": T(
            (N_, "Koşuyorsun. Kapıların kırmızı terazileri yanından geçerken her biri bir ad fısıldıyor; hiçbirini duymak istemiyorsun."),
            (N_, "Bir kapıda kendi adının ilk hecesini duyduğunu sanıyorsun; durmuyorsun.")),
    },
    "s21": {
        "c21_gecis": T(
            ("Bram", "On altın. Tünel kendi ücretini alır; ben yalnızca toplarım."),
            (N_, "Bram parayı çuvalına atıp kafesin kilidini tek hamlede çeviriyor; menteşeler, uzun zamandır kullanılmamış bir sırrı açar gibi inliyor.")),
        "c21_harita": T(
            ("Bram", "(haritaya bakıp) Vael'in kopyası. Üçüncü kıvrım yanlış. Yine de dört altın indirim; dürüstlüğün için."),
            (N_, "Bram haritanın kenarına bir çentik atıyor: Vael'in hatası, artık onun hesabında.")),
        "c21_dorn": T(
            ("Bram", "Dorn'un adı... Kardeşlik bu tünelde bir altınla ölçülmez. Geç."),
            (N_, "Bram kapıyı aralayıp bakırdan bir çember çıkarıyor; Dorn'un halkasının kardeşi.")),
        "c21_orlu": T(
            ("Bram", "Orlu'nun borcu... (borç defterini açıp) Tamam. Bu seferlik yazılır."),
            (N_, "Defterin sayfaları, bir yılan gibi dolu satırlarla hışırdıyor.")),
        "c21_pip_kafes": T(
            ("Pip", "(demiri bükerken dişleri sıkılı) Bram uyurken ben açarım."),
            (N_, "Çubuk, Pip'in ellerinde bir ip gibi kıvrılıyor; Bram horluyor ya da uyuyor numarası yapıyor.")),
        "c21_darya_bram": T(
            ("Darya", "Ben seni bilirim. Sen de beni. Bu seferlik anlaşalım."),
            ("Bram", "(homurdanarak) Anlaşalım.")),
        "c21_marn_harita": T(
            ("Marn", "Bu üçüncü kıvrım yanlış. Biri seni kandırıyor."),
            ("Bram", "(sinirle) Kimse beni kandıramaz... (bir an durup) Peki. Bir daha bakayım.")),
        "c21_zorla": T(
            (N_, "Kafesin çubuğunu omzuyla kırıyorsun; Bram'ın kükremesi tünelde bir çan gibi yankılanıyor."),
            (N_, "İçeri süzülürken arkandan bir kapı kapanıyor: yalnızca Bram'ın öfkesi değil, tünelin kendi hafızası.")),
    },
    "s22": {
        "c22_bram_dostu": T(
            ("Bram", "Dostluk bedava değil, ama bu balık bedava. Ye ve unut."),
            (N_, "Bram balığı bir yaprağa sarıp uzatıyor; ağzının kenarında yarım bir gülümseme, tünelin ilk gülümsemesi.")),
    },
    "s23": {
        "c23_darya": T(
            ("Darya", "Babam zarı bulduğunda dokuz yaşındaydım. Bir gün eve geldi, elleri titriyordu. 'Bir şey duyuyorum,' dedi. O günden sonra hiç konuşmadı."),
            (N_, "Ateşin ışığında Darya'nın çenesindeki yara izi bir an derinleşiyor; bıçağı bilemeyi bırakıp ateşe bakıyor.")),
        "c23_pip": T(
            ("Pip", "Annem bana ilk kilidi şarkıyla öğretti: 'Çevir, çevir, gıcırdasın...' Sonra bir gün şarkıyı unuttu."),
            (N_, "Pip gülümsüyor; ama gülüşün altında sürekli bir yorgunluk var, yaşını aşan.")),
        "c23_marn": T(
            ("Marn", "Bir yıl hesapladım. Zarın seni seçme olasılığı yüz binde bir. Ama seçildin."),
            ("Marn", "Bu, hesabın yanlış olduğu anlamına gelmez; yalnızca hesaplanamayanın var olduğu anlamına gelir.")),
        "c23_kefe_muhru": T(
            (N_, "Kefe mührünü ateşin ışığında çeviriyorsun: kenarında yedi küçük çentik; ortasında yarım bir terazi."),
            (N_, "Mühür ısındıkça çentikler birer birer parlıyor; yedincisi, hiç sönmüyor.")),
        "c23_nobet": T(
            (N_, "Ateşin başında nöbet tutuyorsun. Tünelin ucundan gelen fısıltılar her saatte biraz daha yakınlaşıyor."),
            (N_, "Sabaha doğru fısıltıların bir cümle oluşturduğunu fark ediyorsun; cümle, senin adınla başlıyor.")),
    },
    "s24": {
        "c24_sevra_ismi": S(
            ("Ysolde", "Sevra... Kefe'nin Rahibesi. Bu ormanın kenarından yedi yıl önce geçti; bir ağaca bir ad yazdı: 'Kardeşim.' Ağaç hâlâ o adı taşıyor."),
            (N_, "Ysolde bir ağacın kabuğuna elini dayıyor; ağaç, rüzgâr olmadığı hâlde, yarım bir iç çekiş gibi titriyor.")),
        "c24_defter": S(
            ("Ysolde", "'Ormanın kıyısında' ibaresi... Bu, yedinci günde kazığa kazınacak ad için bir işaret. Ama kimin adı, orman son anda seçer."),
            ("Ysolde", "Seçimi yoldaşların değil, bedelin belirler. Bu yüzden ormana giren çoğu kez ikiye ayrılır.")),
        "c24_ilse": T(
            ("Ysolde", "İlse'nin dostu... Kefe ve orman yan yana yürür. Al bu otu; ücretsiz."),
            (N_, "Ysolde otları sarıp uzatırken yaprak renkli gözleri bir an için nemleniyor.")),
        "c24_mesale": T(
            (N_, "Meşaleyi ormanın kıyısında yakıyorsun; ağaçların gölgeleri alevden kaçıp bir adım geri çekiliyor."),
            (N_, "Orman, ışığa bile sabırla bakıyor: bir gün onu da yutacağını biliyormuş gibi.")),
    },
    "s25": {
        "c25_darya_adi": T(
            ("Darya", "(kılıcını bırakıp) Hâlâ ben hazırım. Eğer bu bedel benimse, öde."),
            (N_, "Darya omzunu dik tutuyor; ama gözleri kazığa değil, senin yüzüne bakıyor.")),
        "c25_pip_adi": T(
            ("Pip", "(kahkahası takılıp) Beni... ben mi? Hayır, olmaz. Ben henüz..."),
            (N_, "Pip'in gözleri yaşla doluyor ama güldüğünü sanıyor; kazık ise sessiz, sabırlı.")),
        "c25_marn_adi": T(
            ("Marn", "Hesabım doğruymuş. Ama bu sefer doğru olmak istemezdim."),
            (N_, "Marn gözlüğünü silip yeniden takıyor; elleri, ilk kez hesap tutmadan, kendi kendine titriyor.")),
        "c25_figuru_bekle": T(
            (N_, "Ayak sesleri yaklaşırken ormanın nefesi duruyor. Arkanda, kazıkların ışığında, senin yüzünü taşıyan bir figür seni izliyor."),
            (N_, "Figür elini kaldırıyor ve hiçbir şey demiyor; bu kez gülümsemiyor da.")),
        "c25_tilsim": T(
            (N_, "Fısıltı Tılsımı'nı sıkıca tutuyorsun; ağaçların sesi bir an kısılıyor, tılsım ısınıp soğuyor."),
            (N_, "Kulağındaki yüzlerce fısıltı birleşip tek bir kelimeye dönüşüyor, sonra o da siliniyor.")),
        "c25_orman_cagri": T(
            (N_, "Kefe işaretini kazığa bastırıyorsun; ahşap bir yankı gibi cevap veriyor:"),
            ("Orman", "Bir ad. Bir bedel. Henüz değil.")),
        "c25_zar_kazik": T(
            (N_, "Kader Gözü tılsımını kazığın tepesine bırakıyorsun; kazığın ahşabı onu emerken yüzeyindeki harfler bir an karıncalanıp duruyor."),
            (N_, "Bedeli tılsıma yüklemeyi başardın mı, yoksa orman bunu sana bir alay olarak mı geri verecek? Henüz bilmiyorsun.")),
    },
}


def apply_responses(chapter, day):
    """Bölüm sözlüğüne `response_dialogue` / `stay_in_scene` alanlarını işler (yerinde değiştirir)."""
    table = RESP.get(day, {})
    scenes = {s["id"]: s for s in chapter["scenes"]}
    used = set()
    for key, choices in table.items():
        targets = [s for sid, s in scenes.items() if sid[3:6] == key or sid[3:] == key]
        if key.startswith("s") and len(key) == 3:
            # "s15" gibi kısa anahtar yalnızca tam eşleşen tek sahne için geçerlidir.
            targets = [s for sid, s in scenes.items() if sid[3:6] == key]
        if not targets:
            raise KeyError(f"gün {day}: sahne bulunamadı: {key}")
        for cid, (mode, lines) in choices.items():
            hit = False
            for s in targets:
                for c in s["choices"]:
                    if c["id"] == cid:
                        if c.get("requires_dice"):
                            raise ValueError(f"{cid}: zarlı seçime cevap eklenemez")
                        c["response_dialogue"] = [{"speaker": sp, "text": tx} for sp, tx in lines]
                        if mode == "stay":
                            c["stay_in_scene"] = True
                        elif "stay_in_scene" in c:
                            del c["stay_in_scene"]
                        hit = True
                        used.add((day, key, cid))
            if not hit:
                raise KeyError(f"gün {day}: seçim bulunamadı: {key}/{cid}")
    return chapter
