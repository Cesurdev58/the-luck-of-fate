# -*- coding: utf-8 -*-
"""4. Gün — Rota B: Tutsak Konvoyu (S11–S16), ortak Perde III (S17–S18)."""
from day4_kit import C, R, N, V, scene

S11, S12, S13, S14, S15, S16 = ("d4_s11_konvoy_izi", "d4_s12_konvoy_kampi", "d4_s13_konvoya_baskin",
                                 "d4_s14_zincirlerin_kirilmasi", "d4_s15_yasli_tas_ustasi",
                                 "d4_s16_konvoyun_son_gecesi")
S17, S18 = "d4_s17_spor_batagi", "d4_s18_yoldas_ikilemi"
S19D, S19P, S19M, S19Y = ("d4_s19_darya_eski_birlik", "d4_s19b_pip_calinti", "d4_s19c_marn_raporu",
                          "d4_s19d_yalniz_gece")
S20 = "d4_s20_kemik_kokleri"

scenes = []

# ------------------------------------------------------------------ ROTA B
scenes.append(scene(
    S11, "Konvoyun İzi", "koru_konvoy_yolu", None, "amb_orman_yol",
    [
        N("Zincirlerin izi toprağa derin işlemiş: iki sıra tekerlek, onlarca çıplak ayak, ara ara düşmüş bir bez parçası. Ağaçlar burada alçak; dallar yolu kapatıyor, her adımda yüzüne çarpıyor. Uzaktan sürüklenen zincirlerin tıkırtısı geliyor, birinin ağlayıp hemen susturulduğu duyuluyor."),
        N("Konvoyu kuşatan altı Kül Müridi, ikisi atlı, dördü yürüyor. Ortada, üstü örtülü iki araba. Ateş ışığı arabaların ardından görünüyor: kamp kurmaya hazırlanıyorlar."),
    ],
    [
        C("c11_gozetle", "Ağaçların arasından konvoyu uzaktan say.", S11, flags=["konvoy_gozetlendi"], stay=True,
          resp=[N("Altı mürit, ikisi atlı. Arabalarda en az on beş kişi: kadınlar, yaşlılar, bir iki çocuk. Müritlerin gözlerinde alışılmış, yorgun bir kararlılık var; bu işi çok yapmışlar, sevmiyorlar da."),
                V("Kendi Sesin", "Hepsi gönüllü değil. Borç ve veba korkusu, çoğunu getirmiş.")]),
        C("c11_izle", "Kampa kadar gizlice izle.", S12),
    ], hub=False))

scenes.append(scene(
    S12, "Konvoy Kampı", "koru_konvoy_kampi", "murit_komutan_hesper", "amb_ates_citirtisi",
    [
        N("Müritler kampı bir ağaç halkasının içinde kuruyor. Arabalar ortada, tutsaklar zincirli; meşaleler dikilmiş. Komutanları, zırhının üstüne kül rengi bir pelerin atmış, çenesi traşlı bir kadın: Komutan Hesper. Tutsaklara tek tek bakıyor, listesine işaret koyuyor."),
        V("Hesper", "Otuz iki isim. Manastır otuz altı bekliyor. Dört eksiğimiz var, yolcular. Dördü de sabaha kadar bulunacak, bu ormanda kaybolanlar fazla uzağa gidemez."),
        N("Tutsaklardan biri yaşlı bir taş ustası: bir kolu kırık, sargısı kirli, nefesi kesik. Gözleri kapalı ama dudakları hareket ediyor; kendi kendine bir şey sayıyor."),
    ],
    [
        C("c12_komutani_dinle", "Komutanın emirlerini ağaçların ardından dinle.", S12, flags=["hesper_dinlendi"], stay=True,
          resp=[V("Hesper", "Başrahip'in emri açık: otuz altıncı kefaret, otuz altı kişiyle tamamlanacak. Taş'ın yüzü çatladı; çatlağı insan kanı kapatır."),
                V("Hesper", "Ben bu emirden hoşlanmıyorum. Ama Başrahip'i dinlemeyenin kendisi listeye girer. Sorgulamak bir lüks.")]),
        C("c12_yarali_tutsak", "Yaşlı taş ustasının kirli sargısına gizlice panzehir tutuştur.", S12,
          flags=["konvoy_yaralisi_kurtarildi", "merhamet_6"], items=["panzehir"], consume=["panzehir"], stay=True,
          resp=[N("Gece karanlığında sargının ucunu açıyorsun; yaranın kenarı mor, iltihaplı. Panzehiri dikkatle damlatıyorsun. Yaşlı adamın gözleri açılıyor, sana bakıyor, hiçbir şey demeden tekrar kapanıyor.")]),
        C("c12_plan_yap", "Sabaha kadar nasıl harekete geçeceğine karar ver.", S13),
    ], hub=False))

scenes.append(scene(
    S13, "Konvoya Baskın", "koru_konvoy_kampi", "murit_komutan_hesper", "amb_pusu_sessizlik",
    [
        N("Gece yarısı. Müritlerden ikisi uyuyor, ikisi nöbette, ikisi arabaların yanında. Hesper ateşin yanında oturmuş, hâlâ listesine bakıyor. Tutsaklar birbirine sokulmuş; çocuklar ağlamamak için dudaklarını ısırıyor."),
        N("Üç yolun var: doğrudan saldırmak, zincirleri gizlice açmak ya da başka bir yoldan 'resmi' bir hamle yapmak. Hangisini seçersen seç, sabaha kadar saatin var."),
    ],
    [
        R("c13_baskin", "Nöbetçilerin üzerine atıl.", S14, [
            ("Nöbetçinin kılıcı koluna iniyor, ikinci mürit göğsüne yumruk atıyor. Yere yığılıyorsun; kamp alarm veriyor.", {"health": -18}, ["konvoy_baskini_agir_yara", "hesper_alarm_verdi"]),
            ("Nöbetçilerden birini deviriyorsun, ama sesler kampı uyandırıyor. Tutsakların yarısını kurtarıp kaçıyorsunuz.", {"health": -9}, ["konvoy_baskini_yarim"]),
            ("İki nöbetçiyi sessizce yere seriyorsun; kalanlar uyanmadan zincirler kırılıyor.", {"health": -4}, ["konvoy_baskini_temiz"]),
            ("Kılıcın üçüncü savuruşta düşmanı deviriyor; Hesper yenilgiyi kabul edip geri çekiliyor.", {}, ["konvoy_baskini_temiz", "hesper_geri_cekildi"]),
            ("Nöbetçiler birbirine karışıyor; Hesper bile kılıcını bırakıyor: 'Bu emir yanlıştı' diyor. Kampın yarısı sana ağız açmıyor.", {"fate_tokens": 1}, ["konvoy_baskini_temiz", "hesper_geri_cekildi", "hesper_suphe_duydu"]),
        ], "combat"),
        R("c13_gece_kilit", "Zincirleri gece karanlığında tek tek açmaya çalış.", S14, [
            ("Bir zincir şakırdıyor; nöbetçi başını çeviriyor. Kaçarken sırtına bir ok saplanıyor.", {"health": -14}, ["konvoy_kilit_yakalandi"]),
            ("İki tutsağı kurtarıyorsun, ama üçüncü zincir inatla direniyor; geri çekiliyorsun.", {"hunger": -4}, ["konvoy_kilit_yarim"]),
            ("Zincirler sessizce çözülüyor; tutsaklar ormanın içine kayıp gidiyor.", {}, ["konvoy_kilit_temiz"]),
            ("Her kilit ilk denemede açılıyor; yaşlı usta bile seni duymuyor.", {}, ["konvoy_kilit_temiz"]),
            ("Kilitlerin hepsini açıp anahtar halkasını Hesper'in kemerine geri takıyorsun; sabaha kadar kimse fark etmiyor.", {"gold": 10}, ["konvoy_kilit_temiz", "hesper_fark_etmedi"]),
        ], "stealth"),
        C("c13_maymuncuk", "Maymuncuk Yadigârı'yla zincirleri açmaya koyul.", S14, flags=["konvoy_kilit_temiz", "konvoy_maymuncukla_acildi"],
          unlocks=["lockpick"]),
        C("c13_lonca_muhru", "Lonca Mührü'nü komutana göster ve tutsakların Lonca'ya borçlu olduğunu söyle.", S14,
          flags=["konvoya_el_koyuldu", "lonca_konvoy_muhru_kullanildi"], req=["lonca_anlasmasi"]),
        C("c13_geri_cekil", "Kendi güvenliğini düşün; konvoyu kendi yoluna bırak.", S17, flags=["konvoy_birakildi", "gaddar_secim_koru"]),
    ], hub=False))

scenes.append(scene(
    S14, "Zincirlerin Ardı", "koru_konvoy_kampi", None, "amb_orman_yol",
    [
        N("Sabaha yakın, kamp dağılmış. Kurtulan tutsaklar ağaçların arasında küçük gruplar halinde bekliyor; kimi ağlıyor, kimi sessiz. Çocuklardan biri sana yaklaşıyor, ellerini ceketine sürüyor, bir şey söylemeden yanına oturuyor."),
        N("Kurtarılanların açlıktan gözleri çökmüş. Sende de pek bir şey yok; ama onlarda hiçbir şey yok."),
    ],
    [
        C("c14_erzak_paylas", "Kuru etini çocuğa ve yaşlılara paylaştır.", S14, flags=["merhamet_6", "konvoy_erzagi_paylasildi"],
          items=["kurutulmus_et"], consume=["kurutulmus_et"], stay=True,
          resp=[N("Et parçalarını avuçlara dağıtıyorsun. Çocuğun gözleri bir an parlıyor; yaşlı kadın elini tutuyor, tek kelime etmeden başını eğiyor.")]),
        C("c14_yarali_sar", "Yaralıları sar ve su dağıt.", S14, flags=["konvoy_yaralilari_sarildi"], stats={"thirst": -3}, stay=True,
          resp=[N("Kırık bezlerle yaraları sarıyorsun; kimisi acıdan inliyor, kimisi sessizce başını eğiyor. Hiçbiri sana teşekkür etmiyor; teşekkür etmeye çoktan yorulmuşlar.")]),
        C("c14_ikram", "Kurtulanların uzattığı yarım somunu ve su tulumunu kabul et.", S14, flags=["konvoy_ikrami_alindi"],
          forbid=["konvoy_birakildi", "konvoy_ikrami_alindi"], stats={"thirst": 16, "hunger": 14}, stay=True,
          resp=[N("Yaşlı kadın somunu ikiye bölüp yarısını avucuna bırakıyor. Hiçbiri konuşmuyor; verdikleri payın ağırlığı yetiyor.")]),
        C("c14_tas_ustasina_git", "Yaşlı taş ustasının yanına git.", S15),
    ], hub=False))

scenes.append(scene(
    S15, "Yaşlı Taş Ustası", "koru_konvoy_kampi", "tas_ustasi_halvard", "amb_orman_fisilti",
    [
        N("Yaşlı taş ustası bir ağacın dibine yaslanmış. Adı Halvard; otuz yıl Manastır'ın taşlarını yontmuş, beş yıldır ayrıldığı için aranıyormuş. Kolu sargılı, nefesi düzene girmiş. Gözleri keskin, hâlâ taş gibi."),
        V("Halvard", "Beni kurtardın. Bir kefaret borcum var sana, yolcu. Konuş, dinlerim."),
    ],
    [
        C("c15_mira_sor", "Halvard'a çatlak yüzlü bir kadını görüp görmediğini sor.", S15, flags=["mira_koru_notu", "halvard_mira_gordu"], stay=True,
          resp=[V("Halvard", "Gördüm. Manastır'ın altındaki arşive indi. Kemik Arşivi'ne. Kulenin gizli geçidini arıyordu."),
                V("Halvard", "Yüzü korkmuyordu. Yorgundu. Bir kişinin yedinci kez aynı şeyi yaptığındaki yorgunluk gibi.")]),
        C("c15_sevra_dosya", "Sevra'nın kız kardeşinin dosyasını Halvard'a göster.", S15, flags=["sevra_kardes_gercegi", "halvard_liste_dogruladi"],
          req=["sevra_kardesi_dosyasi_bulundu"], stay=True,
          resp=[V("Halvard", "Bu isim Manastır'da bir taş levhanın altında yazılı. Otuz altı kişiden biri. Kendi isteğiyle gittiğini söylerler; ama ben gittiğini hiç görmedim."),
                V("Halvard", "Sevra bunu biliyorsa yedi yıldır susuyor. Bilmiyorsa söylemek ağır.")]),
        C("c15_sevra_bilgi", "Orlu'dan duyduğun Sevra'nın kız kardeşi bilgisini Halvard'a sor.", S15, flags=["sevra_kardes_gercegi", "halvard_liste_dogruladi"],
          req=["orlu_sevra_kardesi_bilgisi"], stay=True,
          resp=[V("Halvard", "Orlu doğru söylemiş. Ama yarısı doğru. Gerisi taş levhada."),
                V("Halvard", "Sevra'nın kız kardeşi isteyerek gitmedi. Ona isteyerek gitti dedirttiler.")]),
        C("c15_devam", "Halvard'a teşekkür et ve yoluna devam et.", S16),
    ], hub=False))

scenes.append(scene(
    S16, "Konvoyun Son Gecesi", "koru_konvoy_kampi", None, "amb_ates_citirtisi",
    [
        N("Sabaha kadar küçük bir ateş yakıyorsunuz. Kurtulanlar ormanın içinde farklı yönlere dağılıyor; her biri sana bir bakış, bir baş eğişi bırakıp gidiyor. Halvard en sona kalıyor; yanında bir tomar kâğıt."),
        V("Halvard", "Manastır'ın altına inmeyi düşünüyorsan Arşiv'in giriş haritası bu. Kullan ya da yak. Ama bilgi taşıdığın sürece, avlanılacaksın."),
        N("Ateş küllenirken Zar avucunda nabız gibi atıyor. Sanki birisi, çok uzaktan, aynı ritimle yürüyor."),
    ],
    [
        C("c16_harita_al", "Halvard'ın haritasını al ve cebine koy.", S17, flags=["arsiv_haritasi_alindi", "konvoy_gecesi_bitti"]),
        C("c16_ates_basi", "Ateşin başında bir süre sessizce otur.", S16, flags=["konvoy_ates_basi"], stay=True,
          resp=[N("Alevin çıtırtısı fısıltıyı bastırıyor. Orman bir an sessizleşiyor. Ateşin yanında oturmak, konuşmaktan daha çok şey söylüyor.")]),
    ], hub=True))

# ------------------------------------------------------------------ ORTAK PERDE III
scenes.append(scene(
    S17, "Spor Bataklığı", "koru_spor_batagi", None, "amb_batak_sis",
    [
        N("Ormanın kalbine yaklaştıkça hava ağırlaşıyor. Ağaçlar arasında yeşil bir sis yükseliyor; sızan sporlar gözünü yakıyor, ciğerlerini kazıyor. Her adımda yerden havalanan toz, parlak yeşil bir bulut."),
        N("Patikanın kenarında, yarı gömülü, bir ceset: tanıdık zırh, tanıdık botlar, tanıdık yırtık pelerin. Yüzü kemikleşmiş; ama göğsündeki altı derin çentik, kendi zırhındaki çentiklerle birebir aynı."),
        V("Kendi Sesin", "Bu bir yankı. Bu bir uyarı. Buraya daha önce geldin; ve bir önceki sen geçemedi."),
    ],
    [
        R("c17_sporlari_gec", "Sporları soluk almadan geçmeye çalış.", S18, [
            ("Ciğerlerin yanıyor, dizlerin çözülüyor; yere kapanıp sürünerek geçiyorsun.", {"health": -14, "thirst": -6}, ["sporlardan_zehirlendi"]),
            ("Nefesini tutarak geçmeye çalışıyorsun ama ortada pes ediyorsun; yarı zehirli çıkıyorsun.", {"health": -7}, []),
            ("Sporlar yüzüne yapışıyor ama iyi nefes alıyorsun; temiz çıkıyorsun.", {"thirst": -3}, []),
            ("Rüzgâr dönüyor, bulut açılıyor; neredeyse hiç soluk almadan geçiyorsun.", {}, []),
            ("Sporların arasında gizli bir yol buluyorsun: toprak sert, hava temiz. Bir sonraki yolcuya da bırakabileceğin bir işaret koyuyorsun.", {"fate_tokens": 1}, ["spor_yolu_isaretlendi"]),
        ], "survival"),
        C("c17_bez_kapat", "Matarandaki suyla bir bezi ıslat ve yüzüne bağla.", S18, flags=["spor_bezle_gecildi"],
          items=["su_matarasi"], consume=["su_matarasi"], stats={"thirst": -2}),
        C("c17_cesede_dokun", "Cesedin zırhındaki altı çentiği incele.", S17, flags=["kendi_cesedi_gorulmus"], stay=True,
          resp=[N("Çentikler tek tek, aynı el tarafından kazınmış. Son çentik taze: zırhın üstünde reçine gibi parlıyor. Cesedin avucunda kemik bir zar var; ama yüzlerinden biri ezilmiş."),
                V("Kendi Sesin", "Altı. Yedinci sen sensin. Bunu aklından çıkarma.")]),
        C("c17_mira_kestirmesi", "Mira'nın haritasındaki kestirmeyi izle.", S18, flags=["harita_kestirmesi_koru"],
          req=["mira_haritasi_incelendi"], forbid=["rota_konvoy"]),
        C("c17_halvard_patikasi", "Halvard'ın gösterdiği ince patikayı tut.", S18, flags=["halvard_patikasi_kullanildi"],
          req=["arsiv_haritasi_alindi"], forbid=["rota_kok_siginagi"]),
    ], hub=False))

scenes.append(scene(
    S18, "Gece Konuşması", "koru_kamp_gecesi", None, "amb_ates_citirtisi",
    [
        N("Sporlar ardında kaldı. Küçük bir açıklıkta ateş yakıyorsun; ağaçlar sessiz. Kısa bir süreliğine fısıltı da dinmiş. Yorgunluk, bütün gün yediğin bir yemek gibi içine çöküyor."),
        N("Ateşin başında gece ağırlaşıyor; bu orman herkesin bir sırrını sorgulayıp çıkarıyor. Kimi susuyor, kimi konuşmaya hazırlanıyor, kimi kendi sesiyle baş başa."),
    ],
    [
        C("c18_darya", "Darya'ya ne düşündüğünü sor.", S19D, req=["yoldas_darya"]),
        C("c18_pip", "Pip'in cebinde sakladığı şeyi görmek için yaklaş.", S19P, req=["yoldas_pip"]),
        C("c18_marn", "Marn'ın defterini kapatıp kapatmadığını sor.", S19M, req=["yoldas_marn"]),
        C("c18_yalniz", "Ateşin başında kendi kendine otur.", S19Y, req=["yalniz_yolcu"]),
        C("c18_nobet", "Kimseyi rahatsız etme; geceyi nöbetle geçir.", S20, flags=["yoldas_ikilemi_atlandi"], forbid=["yalniz_yolcu"]),
    ], hub=True))
