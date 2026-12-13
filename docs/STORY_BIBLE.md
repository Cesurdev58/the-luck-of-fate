# The Luck of Fate — Hikaye İncili (`STORY_BIBLE.md`)

> **Durum:** 7 günün tamamı tamamlandı (207 sahne, 4 ana final, 16 final varyantı — `day1.json`–`day7.json` uçtan uca oynanabilir)  
> **Evren:** Drakmor  
> **Amaç:** Anlatı ekibi ve alt ajanların karakter, mekan, bayrak ve olay örgüsü sürekliliğini koruması için ortak hafıza belgesi. Hikaye ve görsel/ses varlıkları üretildikçe ilgili tablolar ve şablon kartları doldurulacaktır.

---

## 1. Evren ve Anlatı Tonu (Drakmor)

- **Dönem ve Atmosfer:** Çöküşteki feodal Drakmor; kül, sis, veba ve kıtlık. Nehirden gelen 'sis' hastalığı ve rüyaları birlikte getirdi (yaklaşık 3 hafta önce). Köyler tebeşir haçlarıyla işaretleniyor; sınır karakolları karantina uyguluyor.
- **Anlatı Dili ve Üslup:** Anlatıcı satırları ikinci tekil şahıs ('...hissediyorsun'), edebi, ağır ve duyusal (koku, soğuk, kuruluk). Diyaloglar kısa, kuru, tehditkâr; modern argo yok. Kahramanın adı yok, portresi yok (`character_id: null`).
- **Korunacak Evren Kuralları:** Para birimi altındır (bakır ufaklık anlatıda geçer). **Terazi Taşı** 36 yüzlü, her yüzü bir erdem/günah; bir yüzü kırık, bu yüzden iyilik/kötülük karşılığını bulmuyor. **Kader Zarı** (siyah kemik, 36 yüz, bir yüzü çatlak) yalnızca *bir başkasının* kaderini değiştirir ve her kullanım Taş'a kaydedilir (bedelsiz kader yoktur). Gri ovada asılı taş küre ve fısıltı kahramanın tekrarlayan rüyasıdır; köyde en az dokuz kişi aynı rüyayı görür.
- **Kaçınılacak Öğeler (Yasaklı Listesi):** Modern argo, ejderha/elf gibi yüksek fantezi klişeleri, sağlık/can 'iksiri' benzeri oyunsal terimler, kahramana isim vermek.

---

## 2. Karakterler

### 2.1. Karakter Kayıt Tablosu

| `character_id` | Karakter Adı | Rol / Unvan | İlk Göründüğü Gün | Durum / Not |
| :--- | :--- | :--- | :---: | :--- |
| `cocuk_tilda` | Tilda | Köylü kız çocuğu, rehber/dilenci | 1 (S03) | Annesi ateşli; kuyunun ipinin son dört metresinin çürük olduğunu söyler. |
| `hanci_borga` | Borga | Yanık Saban Hanı'nın hancısı | 1 (S05–S06) | Kolları kömür gibi kararmış, iri yapılı. Annesinin kemik zarlarından birini gömdüğünü ima eder. |
| `yasli_hald` | Yaşlı Hald | Köyün yaşlısı, kördür; rüya gören köylülerin kaydını tutar | 1 (S07–S08) | Terazi Taşı ve Kader Zarı hakkında bilgi verir. |
| `mezarci_oss` | Mezarcı Oss | Köy mezarcısı | 1 (S09) | Dişleri eksik, kemik beyazı saçlı; kimse onunla konuşmaz. |
| `ciftci_garrik` | Garrik | Köylü çiftçi, 'vebalı' diye idam edilecek | 1 (S12) | Kızı köprünün karşı kıyısında. Kader Zarı'nın ilk kurbanı/kazananı. |
| `muhafiz_kaptan_varn` | Kaptan Varn | Eski Taş Köprü karakol kaptanı | 1 (S12–S15) | Karantinayı uygular; kahramanı 'sıradan yolcu değil' diye not eder. |
| `rahibe_sevra` | Rahibe Sevra | Kefe Rahibeleri'nin son iki rahibesinden biri (diğeri öldü) | 1 (S20–S24) | Kül Ovası'nda kamp ateşi başında. Otuz Altı Yüzlü Hüküm'ü anlatır; otuz altıncı Yolcu'nun kız kardeşi olabilir. |
| `kayikci_dorn` | Kayıkçı Dorn | Kaçakçı kayıkçı | 2 (S04, S09) | Karantinadan sızdırılmış erzak satar; kulağında bakır halka, elinde kanca. |
| `rehber_yuna` | Rehber Yuna | Bataklık rehberi | 2 (S06) | Onbeş yıldır Sisli Bataklık'ta yürür; güvenli yolu 15 altına öğretir. |
| `muhafiz_pell` | Muhafız Pell | Karantina barikatı muhafızı | 2 (S07) | Yüz bezli, yorgun; karısı yirmi gündür evinden uzakta. |
| `yargic_orwen` | Yargıç Orwen | Karantina Kapısı yargıcı | 2 (S14) | Kırmızı kürklü; tartıyla yalanı ölçer; temiz/ödeyen/bilen üç geçiş yolu. |
| `bekci_ilse` | Bekçi İlse | Batık Şapel'in bekçisi | 2 (S17–S20) | Yaşlı, balık ayıklar; Kefe Rahibeleri'yle eski bağı var. |
| `murit_vesk` | Vesk | Kül Müritleri elçisi | 2 (S21) | Boynunda terazi zinciri; Zar'ı yirmi yıldır arar. |
| `kervanci_sabe` | Kervancı Sabe | Gezgin kervancı | 2 (S23) | Bataklıktan çıkanlara su/et/yer satar; kıtlık fiyatı. |
| `bilgi_simsari_orlu` | Bilgi Simsarı Orlu | Şehrin bilgi tüccarı | 3 (S04) | Altın çerçeveli gözlük; 15 altına sır satar, bedel bilgiye göre ağırlaşır. |
| `tilsim_tuccari_zehra` | Zehra | Tılsım/silah tüccarı | 3 (S06) | Kolları sarılı; "şans değil olasılık satarım"; Kader Gözü tılsımı 15 altın. |
| `yoldas_darya` | Darya | Paralı asker, **Yoldaş adayı** | 3 (S07, S10) | Kırmızı kuşaklı, çenesinde yara izi; babası da zar taşırdı. |
| `yoldas_pip` | Pip | Çocuk hırsız, **Yoldaş adayı** | 3 (S03, S10) | Kıvrak; kesenizi çalar, sonra iyilik borcunu öder. |
| `yoldas_marn` | Marn | Defter tutucu / olasılık hesapçısı, **Yoldaş adayı** | 3 (S08, S10) | Gözlüklü, mürekkepli; Kader Masası'nda borçlu. |
| `lonca_kethudasi_vael` | Lonca Kethüdası Vael | Tüccar Loncası kethüdası | 3 (S11) | Tartı ağırlıkları takar; Müritler'le gizli bağı olabilir. |
| `arsivci_lenor` | Arşivci Lenor | Lonca arşivinin bekçisi | 3 (S15) | Mürekkep kararmış parmaklar, büyüteç; arşivin yarısını Vael satmış. |
| `tunel_kacakcisi_bram` | Tünel Kaçakçısı Bram | Gizli tünelin sahibi | 3 (S21–S22) | Geniş omuzlu, sırt çuvalı; tünel geçişi 10 altın. |
| `ot_toplayici_ysolde` | Ot Toplayıcı Ysolde | Fısıltı Korusu kıyısında ot satıcısı | 3 (S24) | Yaprak rengi gözler, ağaç kabuğu örgülü saç; Zar'ı sezer. |
| `kor_ozan_elden` | Kör Ozan Elden | Fısıltı Korusu'nun kör ozanı | 4 (S03, S23) | Gözleri bezli, kucağında tek telli kemik lavta; Taş'ın sildiği hatıraların kökte biriktiğini anlatır. |
| `mira_sanrisi` | Mira'nın Suretindeki Sanrı | Koru sanrısı | 4 (S07) | Çatlak yüzlü, gölgesiz bir kadın; Zar'ı ister. Maske/tılsım/rünle bozulur. |
| `murit_komutan_hesper` | Komutan Hesper | Kül Müritleri konvoy komutanı | 4 (S12–S13) | Kül rengi pelerinli, listesine işaret koyan kadın; emri sorgulamaya yatkın. |
| `tas_ustasi_halvard` | Taş Ustası Halvard | Konvoy tutsağı, eski Manastır taş ustası | 4 (S15) | Kolu sargılı yaşlı usta; Mira'nın Arşiv'e indiğini gördü, Sevra'nın kız kardeşinin levhasını bilir. |
| `gezgin_kacakci_dagar` | Dağar | Gezgin kaçakçı | 5 (S01) | 5. Gün sahnesinde görünür. |
| `murit_rahip_tamsin` | Rahip Tamsin | Kül Müridi, isyana yatkın | 5 (S06) | 5. Gün sahnesinde görünür. |
| `sifaci_yelda` | Şifacı Yelda | Manastır revir şifacısı | 5 (S07) | 5. Gün sahnesinde görünür. |
| `basrahip_sesi` | Başrahip | Taş'ın kör bekçisi | 5 (S19) | 5. Gün sahnesinde görünür. |
| `halk_sozcusu_ilke` | İlke | Halk direnişi sözcüsü | 6 (S02) | 6. Gün sahnesinde görünür. |
| `vael_kule_onunde` | Lonca Reisi Vael | Kule önünde Lonca ordusuyla | 6 (S06) | 6. Gün sahnesinde görünür. |
| `mira` | Mira | Gerçek 36. Yolcu | 6 (S15) | 6. Gün sahnesinde görünür. |
| `tas_muhafizi` | Taş Muhafızı | Başrahip'in Taş'a bağlı bedeni | 7 (S05) | 7. Gün sahnesinde görünür. |
| `hukum_tasi` | Otuz Altı Yüzlü Hüküm | Dönen obsidyen küre | 7 (S12) | 7. Gün sahnesinde görünür. |

### 2.2. Boş Karakter Kartı Şablonu

> Yeni bir karakter eklendiğinde bu şablon kopyalanarak aşağıya eklenmelidir.

```markdown
### [<character_id>] — <Karakter Adı>
- **Rol / Unvan:** 
- **İlk Göründüğü Gün / Sahne:** 
- **Portre Dosyası:** `assets/images/portraits/<character_id>.png`
- **Fiziksel Tanım:** 
- **Motivasyon ve Amaç:** 
- **Gizli Sır:** 
- **Konuşma Tarzı:** 
- **Diğer Karakterlerle İlişkileri:** 
- **İlgili Hikaye Bayrakları (`flags`):** 
```

### [cocuk_tilda] — Tilda
- **Rol / Unvan:** Kül Köyü'nde yoksul kız çocuğu.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s03_isaretli_sokak`
- **Portre Dosyası:** `assets/images/portraits/cocuk_tilda.png`
- **Fiziksel Tanım:** Eteği çamurlu, yaşından büyük gözlü, zayıf.
- **Motivasyon ve Amaç:** Ateşli annesine ekmek almak (3 altın ister).
- **Gizli Sır:** Kuyunun güvenli kullanımını bilir; ileride bilgi kaynağı olabilir.
- **Konuşma Tarzı:** Kısa, pratik, ricacı.
- **İlişkiler:** Kuyu ve han çevresindeki köylülerle bağlantılı.
- **Bayraklar:** `tilda_ya_yardim_edildi`, `tilda_gormezden_gelindi`

### [hanci_borga] — Borga
- **Rol / Unvan:** Yanık Saban Hanı'nın hancısı.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s05_yanik_saban_hani`
- **Portre Dosyası:** `assets/images/portraits/hanci_borga.png`
- **Fiziksel Tanım:** İri yapılı kadın, kolları kömür gibi kararmış, keskin gözlü.
- **Motivasyon ve Amaç:** Hanı ayakta tutmak, köyün çürümesini sessizce izlemek.
- **Gizli Sır:** Annesinin kemik zarlarından birini gömmüş; Hald'a bir borcu var (başka kemik zarlar da mevcut olabilir).
- **Konuşma Tarzı:** Kısa, alaycı, alçak sesli; fiyatı net söyler.
- **İlişkiler:** Hald'la eski bir bağı var; Kaptan Varn'a güvenmez.
- **Bayraklar:** `hanci_ile_konustu`, `borga_dostu`, `borga_sinirlendi`, `borga_kemik_zar_ipucu`

### [yasli_hald] — Yaşlı Hald
- **Rol / Unvan:** Köyün yaşlısı, kâhin benzeri.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s07_yasli_hald`
- **Portre Dosyası:** `assets/images/portraits/yasli_hald.png`
- **Fiziksel Tanım:** Gözleri sütlü beyaz (kör), kemik düğmeli cüppe.
- **Motivasyon ve Amaç:** Rüya gören köylüleri kaydetmek; kahramanı kırık taşa yönlendirmek.
- **Gizli Sır:** Kader Zarı'nı sıcaklığından hisseder; zarın geçmiş sahibini bilebilir.
- **Konuşma Tarzı:** Bilmece gibi, ağır, 'evlat' der.
- **İlişkiler:** Borga'yla eski bağ; kilisenin arkasında yaşar.
- **Bayraklar:** `hald_zari_gordu`, `hald_guveni`, `hald_ruya_defteri`, `hald_terazi_bilgisi`, `kirik_tas_ipucu`

### [mezarci_oss] — Mezarcı Oss
- **Rol / Unvan:** Mezarcı.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s09_mezar_arabasi`
- **Portre Dosyası:** `assets/images/portraits/mezarci_oss.png`
- **Fiziksel Tanım:** Dişleri eksik, kemik beyazı saç, elinde kürek.
- **Motivasyon ve Amaç:** Ölüleri gömmek; mezar adaklarının dokunulmaz olduğunu savunur.
- **Gizli Sır:** Adakları çalan açları gördüğünde görmezden gelir.
- **Konuşma Tarzı:** Kaba, kuru, alaycı.
- **İlişkiler:** Köy tarafından dışlanır.
- **Bayraklar:** `mezar_adagi_calindi`, `oss_a_yardim_edildi`

### [ciftci_garrik] — Garrik
- **Rol / Unvan:** Çiftçi, köprüde tutuklu.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s12_kopru_karakolu`
- **Portre Dosyası:** `assets/images/portraits/ciftci_garrik.png`
- **Fiziksel Tanım:** Yüzü ateşten kızarmış, dudakları çatlak, elleri bağlı.
- **Motivasyon ve Amaç:** Karşı kıyıdaki kızına ulaşmak.
- **Gizli Sır:** Ateşi veba değil sıcak çarpmasıdır (kahraman bunu bilmez, Zar etkisiyle ortaya çıkabilir).
- **Konuşma Tarzı:** Çaresiz, yalvaran.
- **İlişkiler:** Kaptan Varn'ın 'veba' hükmünün kurbanı.
- **Bayraklar:** `garrik_kurtuldu`, `garrik_oldu`, `garrik_sakat`, `garrik_surgun`, `garrik_kaderine_terk_edildi`

### [muhafiz_kaptan_varn] — Kaptan Varn
- **Rol / Unvan:** Eski Taş Köprü karakol kaptanı.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s12_kopru_karakolu`
- **Portre Dosyası:** `assets/images/portraits/muhafiz_kaptan_varn.png`
- **Fiziksel Tanım:** Omzunda kürk, keskin bakışlı.
- **Motivasyon ve Amaç:** Karantinayı sürdürmek; karakoldaki gri ışığın etkisinde olabilir.
- **Gizli Sır:** Nöbetçileri de rüya görüyor (`karakol_gri_isik`).
- **Konuşma Tarzı:** Soğuk, emir kipli.
- **İlişkiler:** Kahramanı 'sıradan yolcu değil' diye not eder; çağrı vaat eder.
- **Bayraklar:** `kaptan_varn_sarsildi`, `karakol_dikkat_cekti`, `nobetci_minneti`


### [rahibe_sevra] — Rahibe Sevra
- **Rol / Unvan:** Kefe Rahibeleri'nin son iki rahibesinden biri.
- **İlk Göründüğü Gün / Sahne:** 1. Gün / `d1_s20_uzaktaki_ates`
- **Portre Dosyası:** `assets/images/portraits/rahibe_sevra.png`
- **Fiziksel Tanım:** Otuzlarında, saçı yarı kazınmış, alnında kül ve kemik tozuyla çizilmiş terazi işareti; elinde kemik yongalarından tespih.
- **Motivasyon ve Amaç:** Taşın otuz altıncı Yolcusunu (kız kardeşi) geri getirmek veya yerine geçecek kişiyi sınamak.
- **Gizli Sır:** Kız kardeşi yedi yıl önce Taş'ın kurbanlarından biri oldu (36. Yolcu DEĞİL; kanon C1, `docs/KADER_HARITASI.md`); 36. Yolcu'nun kahramanın kanından bir kadın olduğunu `c22_zari_goster` başarısında ima eder; tespihindeki kemik, Kader Zarı'nın kemiğiyle aynıdır.
- **Konuşma Tarzı:** Kuru, hesap defteri gibi; 'herkes bana bir soru borçludur' der.
- **İlişkiler:** Hald ve Terazi Taşı bilgisiyle bağlantılı olabilir (Day 2+). Gözcü Kulesi'nden kaçınmaya çalışır.
- **İlgili Hikaye Bayrakları (`flags`):** `sevra_*`, `tespih_parcasi_alindi`, `zar_catlak_yuzun_sahibi`, `tasin_gercek_ipucu`


### [kayikci_dorn] — Kayıkçı Dorn
- **Rol / Unvan:** Kaçakçı kayıkçı, kıtlık tüccarı.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s04_kayikci_iskelesi` (tekrar: `d2_s09_kacakci_kayigi`)
- **Portre Dosyası:** `assets/images/portraits/kayikci_dorn.png`
- **Fiziksel Tanım:** Tek kulağında bakır halka, kancalı; ıslak deri önlük, tütün lekeli sakal.
- **Motivasyon ve Amaç:** Karantinadan erzak sızdırıp satmak; kimseye hesap vermemek.
- **Gizli Sır:** Kayığında "çatlak yüzlü" bir yolcu taşımış olabilir.
- **Konuşma Tarzı:** Kuru, tüccar; "adil değil ama dürüst".
- **Bayraklar:** `dorn_dostu`, `dorn_sinirlendi`, `dorn_tanidi`, `dorn_zari_gordu`, `dorn_ucretsiz_gecis`, `dorn_notu_okundu`

### [rehber_yuna] — Rehber Yuna
- **Rol / Unvan:** Sisli Bataklık rehberi.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s06_rehber_yuna`
- **Portre Dosyası:** `assets/images/portraits/rehber_yuna.png`
- **Fiziksel Tanım:** Kısa saçlı genç kadın, çamurlu çizmeler, kurbağa kemikli tılsım.
- **Motivasyon ve Amaç:** Yolcuları sağ geçirmek; bataklığın altındaki gömülü köyleri saymak.
- **Gizli Sır:** Kefe Rahibeleri'nin Sevra'yla birlikte bataklıktan geçtiğini bilir.
- **Konuşma Tarzı:** Kısa, ölçülü; fiyat konuşur.
- **Bayraklar:** `yuna_rehber_tutuldu`, `yuna_zari_gordu`, `kefe_izi_yuna`, `yuna_sevra_bilgisi`

### [muhafiz_pell] — Muhafız Pell
- **Rol / Unvan:** Karantina barikatı muhafızı.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s07_muhafiz_pell_barikati`
- **Portre Dosyası:** `assets/images/portraits/muhafiz_pell.png`
- **Fiziksel Tanım:** Yüz bezi, yorgun gözler, ıslak kürk pelerin.
- **Motivasyon ve Amaç:** Kuyruğu kontrol altında tutmak; karantinayı ihlal etmeden ailesine dönmek.
- **Gizli Sır:** Kaptan Varn'ın emirlerine tam güvenmiyor.
- **Konuşma Tarzı:** Yorgun, emir kipli ama insani.
- **Bayraklar:** `pell_gecis_izni`, `pell_dikkat_cekti`, `pell_rusveti_alindi`, `pell_zari_gordu`


### [yargic_orwen] — Yargıç Orwen
- **Rol / Unvan:** Karantina Kapısı yargıcı.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s14_karantina_kapisi`
- **Portre Dosyası:** `assets/images/portraits/yargic_orwen.png`
- **Fiziksel Tanım:** Kırmızı kürk, tahta tokmak, yanında bakır tartı; ince, kemikli yüz.
- **Motivasyon ve Amaç:** Kapıdan yalnızca "temiz, ödeyen ya da bilen"leri geçirmek.
- **Gizli Sır:** Tartıyı Kül Müritleri'nden almış olabilir; Zar'ı fark ederse sessizleşir.
- **Konuşma Tarzı:** Hüküm kipinde, soğuk.
- **Bayraklar:** `orwen_minnetli`, `orwen_yalani_yakaladi`, `orwen_rusveti_aldi`, `orwen_zari_gordu`

### [bekci_ilse] — Bekçi İlse
- **Rol / Unvan:** Batık Şapel'in bekçisi.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s17_batik_sapel_girisi` (S17–S20)
- **Portre Dosyası:** `assets/images/portraits/bekci_ilse.png`
- **Fiziksel Tanım:** Yaşlı, ıslak kürk, balık pulu lekeli eller, kuş kemikli.
- **Motivasyon ve Amaç:** Şapeli ve Kefe defterini korumak.
- **Gizli Sır:** Kefe Rahibeleri'nin yıllardır buradan geçen yolcuları saydığını bilir.
- **Konuşma Tarzı:** Sıcak ama tehditkâr; çorba pazarlığı yapar.
- **Bayraklar:** `ilse_dostu`, `ilse_kefe_baglantisi`, `ilse_corbasi_icildi`, `ilse_anahtari_kullanildi`

### [murit_vesk] — Vesk
- **Rol / Unvan:** Kül Müritleri'nin elçisi.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s21_kul_muridi_pusu`
- **Portre Dosyası:** `assets/images/portraits/murit_vesk.png`
- **Fiziksel Tanım:** Kül grisi kapüşon, kül boyalı yüz, boynunda terazi zinciri, kemik beyazı eldivenler.
- **Motivasyon ve Amaç:** Kader Zarı'nı Taş'a teslim etmek; yirmi yıldır arar.
- **Gizli Sır:** Zar'ın çatlak yüzünü görünce eğilir; Sevra'dan ve Kefe'den nefret eder.
- **Konuşma Tarzı:** Yumuşak, ikna edici, mesafeli.
- **Bayraklar:** `vesk_zari_gordu`, `vesk_aldatildi`, `kul_damgasi_alindi`, `muritler_kefe_dusmani`

### [kervanci_sabe] — Kervancı Sabe
- **Rol / Unvan:** Eski Kervan Yolu'nda gezgin kervancı.
- **İlk Göründüğü Gün / Sahne:** 2. Gün / `d2_s23_kervan_yolu_cikisi`
- **Portre Dosyası:** `assets/images/portraits/kervanci_sabe.png`
- **Fiziksel Tanım:** Gözüne kadar inmiş şapka, samimi hırsız gülüşü, tozlu manto.
- **Motivasyon ve Amaç:** Bataklıktan çıkanlara su/erzak satıp kâr etmek.
- **Gizli Sır:** Kül izine bakmaz; kimin ne taşıdığını bilmek istemez.
- **Konuşma Tarzı:** Kısa, esprili; fiyat söyler.
- **Bayraklar:** `sabe_dostu`, `sabe_zari_gordu`, `sabe_pazarligi`


### Yoldaş (Companion) Mekaniği — 3. Gün S10
- S10'da yalnızca **bir** yoldaş seçilir: bayraklar `yoldas_darya` / `yoldas_pip` / `yoldas_marn` (hepsinde `yoldas_secildi`); seçilmezse `yoldas_secilmedi` + `yalniz_yolcu`.
- Yoldaş bayrağı, sonraki sahnelerde `required_flags` ile **ek seçenekler** açar (S11–S13 ve 4. Gün+). Mekanik bonus doğrudan `stat_changes` ile verilir; yeni motor kuralı yoktur.
- **Darya:** dövüş/koruma (can). **Pip:** hırsızlık/kilit/altın. **Marn:** bilgi/hesap/Kader Jetonu.
- Seçim yolları: ücretli (25/8/10 altın), bayrakla ücretsiz (`darya_ilgi`, `pip_borclu`, `marn_borcu_odendi`) ya da Darya için zar ile ikna.

### [bilgi_simsari_orlu] — Bilgi Simsarı Orlu
- **Rol / Unvan:** Bilgi simsarı.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s04_bilgi_simsari_orlu`
- **Portre Dosyası:** `assets/images/portraits/bilgi_simsari_orlu.png`
- **Fiziksel Tanım:** Altın çerçeveli gözlük, yaşından büyük yüz, defter ve kalem.
- **Motivasyon ve Amaç:** Şehrin sırlarını satmak; borç biriktirmek.
- **Gizli Sır:** Kefe defterini biliyor olabilir.
- **Konuşma Tarzı:** Kuru, hesaplı, "her bilginin bedeli var".
- **Bayraklar:** `orlu_ikiz_bilgisi`, `orlu_murit_bilgisi`, `orlu_lonca_bilgisi`, `orlu_borcu_var`

### [tilsim_tuccari_zehra] — Zehra
- **Rol / Unvan:** Tılsım ve silah tüccarı.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s06_tilsim_carsisi`
- **Portre Dosyası:** `assets/images/portraits/tilsim_tuccari_zehra.png`
- **Fiziksel Tanım:** Kolları sarılı, kemik tılsımlar ve gümüş kartlar arasında sakin bir kadın.
- **Motivasyon ve Amaç:** Jeton ve kader üzerine dürüst olasılık satmak.
- **Gizli Sır:** Kemik zar parçalarını tanır (Müritler / Kefe).
- **Konuşma Tarzı:** Kısa, kuru, dürüst.
- **Bayraklar:** `kader_gozu_tilsimi_alindi`, `zehra_dostu`, `zehra_kemik_bilgisi`

### [yoldas_darya] — Darya
- **Rol / Unvan:** Paralı asker, kapıcı; yoldaş adayı.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s07_yeralti_kapisi`
- **Portre Dosyası:** `assets/images/portraits/yoldas_darya.png`
- **Fiziksel Tanım:** Uzun boylu, çenesinde yara izi, alnında kırmızı kuşak.
- **Motivasyon ve Amaç:** Babasının aradığı zarı bulmak.
- **Gizli Sır:** Babası zar taşıyıcısıydı.
- **Konuşma Tarzı:** Sakin, kısa; bıçağını bilerken konuşur.
- **Bayraklar:** `yoldas_darya`, `darya_ilgi`, `darya_ucretsiz`, `darya_zari_gordu`

### [yoldas_pip] — Pip
- **Rol / Unvan:** Çocuk hırsız; yoldaş adayı.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s03_altin_meydan`
- **Portre Dosyası:** `assets/images/portraits/yoldas_pip.png`
- **Fiziksel Tanım:** Küçük, kıvrak, ağzı kulağında, yırtık yelek.
- **Motivasyon ve Amaç:** Hayatta kalmak; borçlarını ödemek.
- **Gizli Sır:** Şehrin çatı yollarını bilir.
- **Konuşma Tarzı:** Hızlı, alaycı, "ben ucuzum".
- **Bayraklar:** `yoldas_pip`, `pip_borclu`, `pip_ucretsiz`, `pip_kurtardi`

### [yoldas_marn] — Marn
- **Rol / Unvan:** Olasılık hesapçısı; yoldaş adayı.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s08_kader_masasi`
- **Portre Dosyası:** `assets/images/portraits/yoldas_marn.png`
- **Fiziksel Tanım:** Gözlüklü, yarı yırtık ceket, mürekkep lekeli parmaklar.
- **Motivasyon ve Amaç:** Kader Masası'nın hesabını çözmek.
- **Gizli Sır:** Kefe defterindeki 35 adın olasılık dizisini görebilir.
- **Konuşma Tarzı:** Kuru, matematiksel.
- **Bayraklar:** `yoldas_marn`, `marn_borcu_odendi`, `marn_ucretsiz`, `marn_defter_hesabi`

### [lonca_kethudasi_vael] — Lonca Kethüdası Vael
- **Rol / Unvan:** Kervan Kavşağı Tüccar Loncası kethüdası.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s11_lonca_kethudasi`
- **Portre Dosyası:** `assets/images/portraits/lonca_kethudasi_vael.png`
- **Fiziksel Tanım:** Parmaklarında yüzük yerine tartı ağırlıkları, altın kenarlı kaftan, geniş koltuk.
- **Motivasyon ve Amaç:** Zar'ı ve çatlak yüzün taşıyıcısını kontrol altında tutmak.
- **Gizli Sır:** Kül Müritleri'yle ambar sevkiyatı yapıyor (`vael_murit_baglantisi`).
- **Konuşma Tarzı:** Yumuşak, tehditkâr, "canlı olan pahalıdır".
- **Bayraklar:** `lonca_anlasmasi`, `lonca_himayesi`, `vael_murit_baglantisi`, `vael_zari_gordu`


### [arsivci_lenor] — Arşivci Lenor
- **Rol / Unvan:** Lonca Gizli Arşivi'nin bekçisi.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s15_gizli_arsiv`
- **Portre Dosyası:** `assets/images/portraits/arsivci_lenor.png`
- **Fiziksel Tanım:** Yaşlı, kâğıt kadar solgun yüz, mürekkep kararmış parmaklar, elinde büyüteç.
- **Motivasyon ve Amaç:** Arşivin kalan yarısını korumak.
- **Gizli Sır:** Çatlak yüzün dosyasını yıllardır hazır tutuyor.
- **Konuşma Tarzı:** Kuru, kural düşkünü.
- **Bayraklar:** `lenor_rehberligi_alindi`, `lenor_zari_gordu`, `lenor_dosya_hazir`

### [tunel_kacakcisi_bram] — Tünel Kaçakçısı Bram
- **Rol / Unvan:** Gizli tünelin sahibi.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s21_kanalizasyon_girisi` (tekrar: `d3_s22_gizli_tunel`)
- **Portre Dosyası:** `assets/images/portraits/tunel_kacakcisi_bram.png`
- **Fiziksel Tanım:** Geniş omuzlu, sırtında yük çuvalı, yara izli eller, bakır halkalı bilek bandı.
- **Motivasyon ve Amaç:** Tünelden geçenlerden ücret almak; Loncaya bağımlı olmamak.
- **Gizli Sır:** Vael'in haritası aslında onun haritasının kopyası.
- **Konuşma Tarzı:** Kısa, pazarlıksız, "fiyat fiyattır".
- **Bayraklar:** `bram_dostu`, `bram_zari_gordu`, `bram_ikrami`

### [ot_toplayici_ysolde] — Ot Toplayıcı Ysolde
- **Rol / Unvan:** Fısıltı Korusu kıyısında ot satıcısı.
- **İlk Göründüğü Gün / Sahne:** 3. Gün / `d3_s24_orman_siniri_yolu`
- **Portre Dosyası:** `assets/images/portraits/ot_toplayici_ysolde.png`
- **Fiziksel Tanım:** Yaprak rengi gözler, ağaç kabuğu gibi örgülü saç, topraklı eller.
- **Motivasyon ve Amaç:** Ormanın bedelini bilen biri olarak yolcuları hazırlamak.
- **Gizli Sır:** Orman, ona "yalan söylemez, doğruyu eğer" diye öğretmiş; Zar'ı sezer.
- **Konuşma Tarzı:** Sakin, imalı.
- **Bayraklar:** `ysolde_dostu`, `ysolde_zari_gordu`, `fisilti_tilsimi_alindi`

---

## 3. Mekanlar

### 3.1. Mekan Kayıt Tablosu

| `background_id` | Mekan Adı | Bölge | Ortam Sesi (`audio_id`) | Kullanıldığı Günler |
| :--- | :--- | :--- | :--- | :---: |
| `kulube_ici_gece` | Kahramanın Kulübesi (gece) | Kül Köyü | `amb_ruya_fisilti` | 1 |
| `kul_koyu_kulube_ici` | Kulübe İçi (gündüz) | Kül Köyü | `amb_ruzgar_kul` | 1 |
| `kul_koyu_sokak` | İşaretli Sokak | Kül Köyü | `amb_karga_kul` | 1 |
| `kul_koyu_kuyu` | Meydan Kuyusu | Kül Köyü | `amb_kuyu_su` | 1 |
| `yanik_saban_hani` | Yanık Saban Hanı | Kül Köyü | `amb_han_ocak` | 1 |
| `hald_kulubesi` | Hald'ın Kulübesi | Kül Köyü (kilise arkası) | `amb_kilise_ruzgar` | 1 |
| `kul_koyu_mezarlik` | Kül Köyü Mezarlığı | Köy çıkışı | `amb_toprak_kurek` | 1 |
| `terk_edilmis_degirmen` | Terk Edilmiş Değirmen | Köy dışı yol | `amb_dere_degirmen` | 1 |
| `sis_yolu` | Sis Yolu | Köprü yaklaşımı | `amb_sis_fisilti` | 1 |
| `eski_tas_kopru` | Eski Taş Köprü ve Sınır Karakolu | Sınır | `amb_kopru_nehir`, `amb_nehir_sis` | 1 |
| `kul_ovasi` | Kül Ovası ve Eski Kervan Yolu | Kül Ovası | `amb_kul_ruzgari` | 1 |
| `kervan_enkazi` | Kervan Enkazı | Eski Kervan Yolu | `amb_kul_ruzgari` | 1 |
| `kul_ovasi_gece` | Kül Ovası (gece) | Kül Ovası | `amb_gece_kul` | 1 |
| `kamp_atesi` | Rahibe Sevra'nın Kamp Ateşi | Kül Ovası | `amb_ates_citirtisi` | 1 |
| `sisli_bataklik_siniri` | Sisli Bataklık Sınırı | Bataklık kıyısı | `amb_batak_sis` | 1 |
| `terk_edilmis_gozcu_kulesi` | Terk Edilmiş Gözcü Kulesi | Sisli Bataklık Sınırı | `amb_kule_ruzgar` | 1 |
| `batak_tahta_yol` | Zehirli Su Yolları | Sisli Bataklık | `amb_batak_su` | 2 |
| `karantina_isaret_taslari` | Karantina İşaret Taşları | Sisli Bataklık | `amb_karantina_can` | 2 |
| `kayikci_iskelesi` | Kayıkçı İskelesi | Sisli Bataklık | `amb_kayik_su` | 2 |
| `karsi_kiyi_kampi` | Karşı Kıyı Kampı | Sisli Bataklık | `amb_karantina_can` | 2 |
| `batak_rehber_kulubesi` | Rehber Yuna'nın Kulübesi | Sisli Bataklık | `amb_batak_su` | 2 |
| `karantina_barikati` | Karantina Barikatı | Sisli Bataklık | `amb_karantina_can` | 2 |
| `curuk_sazlik` | Çürük Sazlıklar | Sisli Bataklık | `amb_batak_su` | 2 |
| `kara_su_kanali` | Kara Su Kanalı | Sisli Bataklık | `amb_kayik_su` | 2 |
| `kitlik_pazari` | Kıtlık Pazarı (Mavna) | Sisli Bataklık | `amb_pazar_mirilti` | 2 |
| `veba_evi` | Veba Evi | Sisli Bataklık | `amb_veba_inleme` | 2 |
| `batak_gece_kulubesi` | Avcı Kulübesi (gece) | Sisli Bataklık | `amb_gece_batak` | 2 |
| `karantina_kapisi_yolu` | Karantina Kapısı Yolu | Karantina Kapısı | `amb_karantina_can` | 2 |
| `karantina_kapisi` | Karantina Kapısı | Karantina Kapısı | `amb_kapi_gong` | 2 |
| `kapi_ardi_avlusu` | Kapı Ardı Avlusu | Karantina Kapısı | `amb_pazar_mirilti` | 2 |
| `derin_bataklik` | Derin Bataklık | Sisli Bataklık | `amb_batak_su` | 2 |
| `batik_sapel_girisi` | Batık Şapel Girişi | Batık Şapel | `amb_sapel_su` | 2 |
| `batik_sapel_ici` | Batık Şapel'in Nefi | Batık Şapel | `amb_sapel_org` | 2 |
| `sapel_mahzeni` | Şapel Mahzeni | Batık Şapel | `amb_sapel_org` | 2 |
| `sapel_cati_odasi` | Şapel Çatı Odası | Batık Şapel | `amb_sapel_su` | 2 |
| `kul_muridi_pusu` | Kül Müritleri'nin Pusu Yeri | Batık Şapel | `amb_pusu_sessizlik` | 2 |
| `kervan_yolu_cikisi` | Kervan Yolu Çıkışı | Eski Kervan Yolu | `amb_kervan_yolu` | 2 |
| `kervan_kavsagi_yolu` | Kervan Kavşağı Yolu | Eski Kervan Yolu | `amb_kervan_yolu` | 2 |
| `kervan_kavsagi_surlari` | Kervan Kavşağı Surları | Tüccar Şehri | `amb_sur_ruzgar` | 2 |
| `kervan_kavsagi_kapi_ici` | Kervan Kavşağı (kapı içi) | Tüccar Şehri | `amb_sehir_kapisi` | 3 |
| `ilan_duvari` | Arananlar Duvarı | Tüccar Şehri | `amb_sehir_kapisi` | 3 |
| `altin_meydan` | Altın Meydan | Tüccar Şehri | `amb_meydan_gurultusu` | 3 |
| `bilgi_simsari_odasi` | Bilgi Simsarı'nın Odası | Tüccar Şehri | `amb_simsar_odasi` | 3 |
| `altin_kadeh_hani` | Altın Kadeh Hanı | Tüccar Şehri | `amb_han_gece` | 3 |
| `tilsim_carsisi` | Tılsım Çarşısı | Tüccar Şehri | `amb_meydan_gurultusu` | 3 |
| `yeralti_kapisi` | Yeraltı Kapısı | Tüccar Şehri | `amb_yeralti_fisilti` | 3 |
| `kader_masasi_salonu` | Kader Masası Salonu | Şehir altı | `amb_zar_masasi` | 3 |
| `kumar_sonrasi_sokak` | Kumar Sonrası Sokak | Tüccar Şehri | `amb_sokak_gece` | 3 |
| `han_avlusu` | Han Avlusu | Tüccar Şehri | `amb_han_gece` | 3 |
| `lonca_salonu` | Lonca Salonu | Tüccar Şehri | `amb_lonca_salonu` | 3 |
| `lonca_ambari` | Lonca Ambarı | Tüccar Şehri | `amb_ambar_ruzgar` | 3 |
| `lonca_mahzeni_yolu` | Lonca Mahzeni Yolu | Şehir altı | `amb_mahzen_damla` | 3 |
| `lonca_mahzeni` | Lonca Mahzeni | Şehir altı | `amb_mahzen_damla` | 3 |
| `gizli_arsiv` | Gizli Arşiv | Şehir altı | `amb_arsiv_sessizlik` | 3 |
| `zar_sahipleri_odasi` | Zar Sahipleri Odası | Şehir altı | `amb_arsiv_sessizlik` | 3 |
| `mahzen_koridoru` | Mahzen Koridoru | Şehir altı | `amb_mahzen_damla` | 3 |
| `vael_gizli_odasi` | Vael'in Gizli Odası | Tüccar Şehri | `amb_lonca_salonu` | 3 |
| `yanan_lonca_salonu` | Yanan Lonca Salonu | Tüccar Şehri | `amb_yangin` | 3 |
| `yanan_sokaklar` | Yanan Sokaklar | Tüccar Şehri | `amb_yangin` | 3 |
| `kanalizasyon_girisi` | Kanalizasyon Girişi | Şehir altı | `amb_tunel_su` | 3 |
| `gizli_tunel` | Gizli Tünel | Şehir altı | `amb_tunel_su` | 3 |
| `tunelin_kuru_odasi` | Tünelin Kuru Odası | Şehir altı | `amb_tunel_su` | 3 |
| `orman_siniri_yolu` | Orman Sınırı Yolu | Fısıltı Korusu kıyısı | `amb_orman_yol` | 3 |
| `fisilti_korusu_siniri` | Fısıltı Korusu'nun Sınırı | Fısıltı Korusu | `amb_orman_fisilti` | 3 |
| `fisilti_korusu_ici` | Fısıldayan Ağaçlar | Fısıltı Korusu | `amb_orman_fisilti` | 4 |
| `koru_eski_kamp` | Sönmüş Kamp | Fısıltı Korusu | `amb_orman_yol` | 4 |
| `koru_rehber_kulubesi` | Elden'in Sığınağı | Fısıltı Korusu | `amb_orman_fisilti` | 4 |
| `koru_yol_ayrimi` | Hafızanın Ayrımı | Fısıltı Korusu | `amb_orman_yol` | 4 |
| `olu_mese_magarasi` | Ölü Meşe | Fısıltı Korusu | `amb_orman_fisilti` | 4 |
| `kok_siginagi_ic` | Kök Sığınağı | Fısıltı Korusu | `amb_orman_fisilti` | 4 |
| `koru_sanri` | Koru Sanrısı | Fısıltı Korusu | `amb_ruya_fisilti` | 4 |
| `kok_kilitli_kutu` | Kilitli Kutu | Fısıltı Korusu | `amb_orman_fisilti` | 4 |
| `koru_konvoy_yolu` | Konvoy Yolu | Fısıltı Korusu | `amb_orman_yol` | 4 |
| `koru_konvoy_kampi` | Konvoy Kampı | Fısıltı Korusu | `amb_ates_citirtisi` | 4 |
| `koru_spor_batagi` | Spor Bataklığı | Fısıltı Korusu | `amb_batak_sis` | 4 |
| `koru_kamp_gecesi` | Koru Kamp Gecesi | Fısıltı Korusu | `amb_ates_citirtisi` | 4 |
| `koru_kemik_kokleri` | Kemik Kökleri | Fısıltı Korusu | `amb_pusu_sessizlik` | 4 |
| `koru_cikisi` | Koru Çıkışı | Fısıltı Korusu / Dağ eteği | `amb_orman_yol` | 4 |
| `kul_manastiri_gorunum` | Kül Manastırı'nın Gölgesi | Dağ yamacı | `amb_kul_ruzgari` | 4 |
| `dag_gecidi_yolu` | Dağ Geçidi Yolu | Dağ yamacı | `amb_sur_ruzgar` | 4 |
| `dag_gecidi_kampi` | Dağ Geçidi Kampı | Dağ yamacı | `amb_kul_ruzgari` | 4 |
| `kul_yamaci` | Kül Yamacı | 5. Gün mekânı | `amb_kul_ruzgari` | 5 |
| `manastir_gozlem` | Manastırın Üç Kapısı | 5. Gün mekânı | `amb_kul_ruzgari` | 5 |
| `kemik_ocagi_baca` | Kemik Ocağı Bacası | 5. Gün mekânı | `amb_ates_citirtisi` | 5 |
| `hacilar_kapisi` | Hacılar Kapısı | 5. Gün mekânı | `amb_kapi_gong` | 5 |
| `eski_su_sarnici` | Eski Su Sarnıcı | 5. Gün mekânı | `amb_tunel_su` | 5 |
| `manastir_avlusu` | Manastır Avlusu | 5. Gün mekânı | `amb_kapi_gong` | 5 |
| `manastir_revir` | Revir | 5. Gün mekânı | `amb_veba_inleme` | 5 |
| `manastir_yan_koridor` | Vesk'in Gizli Buluşması | 5. Gün mekânı | `amb_pusu_sessizlik` | 5 |
| `sevra_odasi` | Sevra'nın Kapısı | 5. Gün mekânı | `amb_kapi_gong` | 5 |
| `arsiv_inis` | Arşiv'e İniş | 5. Gün mekânı | `amb_arsiv_sessizlik` | 5 |
| `arsiv_koridoru` | Arşiv Koridoru | 5. Gün mekânı | `amb_arsiv_sessizlik` | 5 |
| `tablet_salonu` | Tablet Salonu | 5. Gün mekânı | `amb_arsiv_sessizlik` | 5 |
| `heykel_odasi` | Heykel Odası | 5. Gün mekânı | `amb_arsiv_sessizlik` | 5 |
| `ilk_muhur_odasi` | İlk Mühür Odası | 5. Gün mekânı | `amb_arsiv_sessizlik` | 5 |
| `arsiv_muhur_odasi` | Vael'in Mührü | 5. Gün mekânı | `amb_lonca_salonu` | 5 |
| `manastir_kacis` | Küller İçinde Kaçış | 5. Gün mekânı | `amb_yangin` | 5 |
| `manastir_catilar` | Çatılardan | 5. Gün mekânı | `amb_kul_ruzgari` | 5 |
| `manastir_kapi_arka` | Sevra'nın Kapısı | 5. Gün mekânı | `amb_kapi_gong` | 5 |
| `manastir_disi` | Manastırın Dışı | 5. Gün mekânı | `amb_kul_ruzgari` | 5 |
| `kirik_kopru_yamaci` | Kırık Köprü Yamacı | 5. Gün mekânı | `amb_sur_ruzgar` | 5 |
| `kirik_kopru_kampi` | Beşinci Gün Sonu | 5. Gün mekânı | `amb_kul_ruzgari` | 5 |
| `kirik_kopru_sabahi` | Kırık Köprü'de Sabah | 6. Gün mekânı | `amb_kopru_nehir` | 6 |
| `savas_kampi` | Savaş Kampı | 6. Gün mekânı | `amb_ates_citirtisi` | 6 |
| `halk_meclisi` | Halk Meclisi | 6. Gün mekânı | `amb_ates_citirtisi` | 6 |
| `lonca_ordugah` | Vael'in Ordusu | 6. Gün mekânı | `amb_lonca_salonu` | 6 |
| `kirik_kopru_orta` | Köprünün Ortası | 6. Gün mekânı | `amb_kopru_nehir` | 6 |
| `halk_barikati` | Halk Barikatı | 6. Gün mekânı | `amb_sur_ruzgar` | 6 |
| `ucurum_zincirleri` | Uçurum Zincirleri | 6. Gün mekânı | `amb_sur_ruzgar` | 6 |
| `kule_temelleri` | Kule Temelleri | 6. Gün mekânı | `amb_kule_ruzgar` | 6 |
| `kule_avlusu` | Kule Avlusu | 6. Gün mekânı | `amb_kule_ruzgar` | 6 |
| `kule_kapisi` | Yoldaşın Son Sınavı | 6. Gün mekânı | `amb_yangin` | 6 |
| `kule_ici_giris` | Kapı Mühürleniyor | 6. Gün mekânı | `amb_kule_ruzgar` | 6 |
| `kule_siginagi` | Altıncı Gün Sonu | 6. Gün mekânı | `amb_ates_citirtisi` | 6 |
| `siyah_kule_ic` | Siyah Kule'nin İçi | 7. Gün mekânı | `amb_kule_ruzgar` | 7 |
| `yanki_odasi_koy` | Külköy Yankısı | 7. Gün mekânı | `amb_ruya_fisilti` | 7 |
| `yanki_odasi_batak` | Bataklık Yankısı | 7. Gün mekânı | `amb_ruya_fisilti` | 7 |
| `yanki_odasi_sehir` | Şehir Yankısı | 7. Gün mekânı | `amb_ruya_fisilti` | 7 |
| `kule_zirve_oncesi` | Taş Muhafızı | 7. Gün mekânı | `amb_kapi_gong` | 7 |
| `zirve_merdiveni` | Zirve Merdiveni | 7. Gün mekânı | `amb_ates_citirtisi` | 7 |
| `hukum_salonu` | Hüküm Salonu | 7. Gün mekânı | `amb_zar_masasi` | 7 |
| `final_olum` | Final: Kurbanın Ölümü | 7. Gün mekânı | `amb_kule_ruzgar` | 7 |
| `final_dongu` | Final: Sonsuz Döngü | 7. Gün mekânı | `amb_ruya_fisilti` | 7 |
| `final_huzur` | Final: Huzurlu Dönüş | 7. Gün mekânı | `amb_kule_ruzgar` | 7 |
| `final_gercek` | Final: Asıl Hikâye Başlıyor | 7. Gün mekânı | `amb_kule_ruzgar` | 7 |
| `kule_avlusu_girisi` | Köprünün Ötesi | 6. Gün mekânı | `amb_kule_ruzgar` | 6 |
| `koru_ucurum_gecidi` | Uçurum Geçidi | 4. Gün mekânı | `amb_sur_ruzgar` | 4 |
| `kul_manastiri_yamaci` | Devriye Pususu | 4. Gün mekânı | `amb_pusu_sessizlik` | 4 |

### 3.2. Boş Mekan Kartı Şablonu

> Yeni bir mekan eklendiğinde bu şablon kopyalanarak aşağıya eklenmelidir.

```markdown
### [<background_id>] — <Mekan Adı>
- **Bölge:** 
- **Arka Plan Dosyası:** `assets/images/backgrounds/<background_id>.png`
- **Ortam Sesi:** `assets/audio/<audio_id>.mp3`
- **Atmosfer ve Duyusal Detaylar:** 
- **Tehlikeler / Riskler:** 
- **Etkileşime Açık Öğeler / Kaynaklar:** 
- **Görsel Üretim Notları (Prompt Rehberi):** 
```

### [kul_koyu_kuyu] — Meydan Kuyusu
- **Bölge:** Kül Köyü meydanı
- **Arka Plan Dosyası:** `assets/images/backgrounds/kul_koyu_kuyu.png`
- **Ortam Sesi:** `assets/audio/amb_kuyu_su.mp3`
- **Atmosfer ve Duyusal Detaylar:** Külle kaplı taş halka, sessiz sıra, kuyu ağzında sis halkası.
- **Tehlikeler / Riskler:** Bozuk su (can kaybı), ipin son 4 metresi çürük.
- **Etkileşime Açık Öğeler / Kaynaklar:** Su (zarla), yağmur suyu fıçısı (3 altın/tas), dipteki sikke.
- **Görsel Üretim Notları:** Gri tonlar, kül yağışı, yosunlu taş.

### [yanik_saban_hani] — Yanık Saban Hanı
- **Bölge:** Kül Köyü
- **Arka Plan Dosyası:** `assets/images/backgrounds/yanik_saban_hani.png`
- **Ortam Sesi:** `assets/audio/amb_han_ocak.mp3`
- **Atmosfer ve Duyusal Detaylar:** Loş, cılız ocak, kapı üstünde yanık saban demiri; sessiz yolcular.
- **Tehlikeler / Riskler:** Borga'yı kızdırmak (altın kaybı).
- **Etkileşime Açık Öğeler / Kaynaklar:** Çorba (10 altın: +35 tokluk, +15 susuzluk), pazarlık zarı, su tulumu (2 altın).
- **Görsel Üretim Notları:** Turuncu ocak ışığı, duman, ahşap masalar.

### [hald_kulubesi] — Hald'ın Kulübesi
- **Bölge:** Kül Köyü, terk edilmiş kilisenin arkası
- **Arka Plan Dosyası:** `assets/images/backgrounds/hald_kulubesi.png`
- **Ortam Sesi:** `assets/audio/amb_kilise_ruzgar.mp3`
- **Atmosfer ve Duyusal Detaylar:** Yosunlu çatı, ot kokusu, ocak ışığı.
- **Tehlikeler / Riskler:** Yok (bilgi kaybı).
- **Etkileşime Açık Öğeler / Kaynaklar:** Bitki çayı, kurutulmuş meyve, Terazi Taşı bilgisi.
- **Görsel Üretim Notları:** Yosunlu çatı, sıcak turuncu iç mekan.

### [eski_tas_kopru] — Eski Taş Köprü ve Sınır Karakolu
- **Bölge:** Drakmor sınırı
- **Arka Plan Dosyası:** `assets/images/backgrounds/eski_tas_kopru.png`
- **Ortam Sesi:** `assets/audio/amb_kopru_nehir.mp3`
- **Atmosfer ve Duyusal Detaylar:** Kemik gibi kıvrılan taş köprü, sisli nehir, üç nöbetçi.
- **Tehlikeler / Riskler:** Karantina emri, gri ışık, Kaptan Varn.
- **Etkileşime Açık Öğeler / Kaynaklar:** İlk Kader Zarı sınavı (Garrik), rüşvet seçeneği, nöbetçiden su.
- **Görsel Üretim Notları:** Sis, taş kemer, kızıl meşale.


### [terk_edilmis_gozcu_kulesi] — Terk Edilmiş Gözcü Kulesi
- **Bölge:** Sisli Bataklık Sınırı
- **Arka Plan Dosyası:** `assets/images/backgrounds/terk_edilmis_gozcu_kulesi.png`
- **Ortam Sesi:** `assets/audio/amb_kule_ruzgar.mp3`
- **Atmosfer ve Duyusal Detaylar:** Yosunlu, çürümüş diş gibi kule; dönen merdiven; duvarlarda kemik tozuyla kazınmış 35 ad ve boş otuz altıncı satır; tepede sönük gri ışık.
- **Tehlikeler / Riskler:** Çöken basamaklar, mühürlü tepe kapısı, otuz altıncı Yolcu'nun fısıltısı.
- **Etkileşime Açık Öğeler / Kaynaklar:** Kule günlüğü (kendi yazınla), taş maske, merdiven; Day 2 giriş noktası (`d2_s01_sisli_bataklik`).
- **Görsel Üretim Notları:** Gri-mavi sis, alçak ışık, kemik beyazı kazıma yazılar.

### [kamp_atesi] — Rahibe Sevra'nın Kamp Ateşi
- **Bölge:** Kül Ovası, Eski Kervan Yolu kenarı
- **Arka Plan Dosyası:** `assets/images/backgrounds/kamp_atesi.png`
- **Ortam Sesi:** `assets/audio/amb_ates_citirtisi.mp3`
- **Atmosfer ve Duyusal Detaylar:** Karanlık ova, tek ateş, devrik araba gölgesi, arpa-et güvecinin kokusu.
- **Tehlikeler / Riskler:** Sevra'nın hançeri, rüya kabusu.
- **Etkileşime Açık Öğeler / Kaynaklar:** Güveç (+tokluk/susuzluk), dinlenme (can), Otuz Altı Yüz anlatısı.
- **Görsel Üretim Notları:** Turuncu ateş, kül ve kemik tozu, kapüşonlu figür.

### Diğer 1. Gün (14–25) mekanları (kısa notlar)
- `kul_ovasi` / `kul_ovasi_gece`: gri buharlı toprak, kuru ağaç iskeletleri, yara izi gibi kervan yolu; yabani soğan, buğday, yumurta.
- `kervan_enkazi`: devrik yanık arabalar, kazınmış 'Sisten çıkanları bekleyin' yazısı, erzak sandığı, kervan hazinesi (20 altın).
- `sisli_bataklik_siniri`: çürük sazlar, siyah su, eski taş işaretli patika, mavi fener, temiz pınar; Sevra burada ayrılır.

### Diğer 1. Gün mekanları (kısa notlar)
- `kulube_ici_gece` / `kul_koyu_kulube_ici`: kurumuş adaçayı demetleri, soğuk ocak, kırık sandık (arama zarı), zula.
- `kul_koyu_sokak`: tebeşir haçlı kapılar, karga sürüsü, Tilda.
- `kul_koyu_mezarlik`: taze toprak, adak kapları (süt, ekmek, bal), Mezarcı Oss.
- `terk_edilmis_degirmen`: gri dere, gömülü çark, pınar gözü, kapan/av (zar).
- `sis_yolu`: sisin içinde sessiz yolcu sırası, fısıltılar.


### 2. Gün (Sahne 1–13) mekan notları
- `batak_tahta_yol`: çürük ahşap yol, yağlı yeşil zehirli su, 'SUYU İÇME' levhası. Prompt notu: yosun yeşili/kurşun grisi su, sis.
- `karantina_isaret_taslari`: beyaz kireçli sınır taşları, kapalı göz damgası, dışarıdan çivilenmiş yanık kulübeler.
- `kayikci_iskelesi`: çürük iskele, siyah su, kayık ve sandıklar; bakır halkalı kayıkçı Dorn.
- `karsi_kiyi_kampi`: kül kararmış çadırlar, kıtlık kazanı, aç çocuklar; ticaret/çorba noktası.
- `batak_rehber_kulubesi`: kazıklar üstünde kulübe, kurbağa kemikli çan, fener.
- `karantina_barikati`: sivri kazıklı barikat, üç nöbetçi, yüz bezli Pell.
- `curuk_sazlik`: yarı batık ahşap yol, sarı zehirli sis, sazlara dolanmış ceset.
- `kara_su_kanali`: yıkık köprü, geniş kara kanal, bağlı kayık.
- `kitlik_pazari`: hurda mavna üstünde tezgâhlar; fiyatlar kıtlıkla şişmiş (su 10, et 12, panzehir 15).
- `veba_evi`: kırmızı kireçli uzun ev, ölü sayım çentikleri, bezli rahibe.
- `batak_gece_kulubesi`: eğri tavanlı avcı kulübesi, ıslak ocak, dışarıda yutkunan su.
- `karantina_kapisi_yolu`: kafatası kazıklı taş yol, uzakta kapı ve sonsuz kuyruk.


### 2. Gün (Sahne 14–25) mekan notları
- `karantina_kapisi`: kara taş iki kule, demir dişli kanat, "ARINMA" yazısı, kırmızı kürklü yargıç ve tartı.
- `kapi_ardi_avlusu`: sivri taşlı bekleme avlusu, kuru çeşme, revir sepeti (su 10, ekmek 10, merhem 12).
- `derin_bataklik`: insan boyu sazlar, sivrisinek bulutu, yağ gibi düz su, uzaktan çan sesi.
- `batik_sapel_girisi`: yarı batık şapel, eğik çan kulesi, suya inen yosunlu merdiven, balık ayıklayan İlse.
- `batik_sapel_ici`: beline kadar su, yüzen sıralar, otuz altı mum kuyulu sunak, kemik tozu yazıları.
- `sapel_mahzeni`: kuru taş mahzen, şişeli raflar, otuz beş adlı Kefe defteri.
- `sapel_cati_odasi`: şapelin tek kuru yeri, kor tavası, pencereden suya yaklaşan üç gri ışık.
- `kul_muridi_pusu`: şafakta suyun üstünde üç kül grisi kapüşonlu figür, terazi zincirli Vesk.
- `kervan_yolu_cikisi`: bataklığın bittiği sert gri yol, üç araba, tente, ateş başında Sabe.
- `kervan_kavsagi_yolu`: geniş, izlerle dolu yol, kuyu, dedikodu yapan tüccarlar.
- `kervan_kavsagi_surlari`: yirmi arşın kara sur, gri bayraklar, "ÇATLAK YÜZLÜ ZARIN TAŞIYICISI ARANIYOR" ilanı, sur üstünde yolcunun yüzlü figür (dönüm noktası).


### 3. Gün (Sahne 1–13) mekan notları
- `kervan_kavsagi_kapi_ici`: kapı içi kalabalık, her duvarda arananlar ilanı, sıcak ekmek/demir/tütün kokusu.
- `ilan_duvari`: kırmızı mürekkepli "çatlak yüz" ilanı, avuç kontrolü yapan nöbetçiler, pelerin tezgâhı (pelerin 10, maske 6).
- `altin_meydan`: bakır tartı kulesi, loncaların flamaları, su 10 / yemek 12 / et 8.
- `bilgi_simsari_odasi`: on iki çanlı kapı, altın çerçeveli gözlüklü Orlu; her bilgi 15 altın.
- `altin_kadeh_hani`: tavanda yüzlerce pirinç kadeh; oda 15 (Can +24), hol 1 (Can +6).
- `tilsim_carsisi`: kemik tılsımlar, kıvrık hançerler; Kader Gözü 15 (+1 jeton), hançer 12, panzehir tılsımı 12.
- `yeralti_kapisi`: balık ağıyla örtülü kapı, terazi+zar işareti, Darya; giriş 10 altın.
- `kader_masasi_salonu`: yağ kandilleri, otuz altı yüzlü zarlı kara taş masa; bahis 10 / 25 / Kader Zarı.
- `kumar_sonrasi_sokak`: fenerli gece sokakları, duvarda taze kül terazisi, Müritler.
- `han_avlusu`: tek fenerli avlu, üç yoldaş adayı.
- `lonca_salonu`: kırmızı halılar, her şehrin altın damgası, Vael'in koltuğu, duvarda "Birinci" resmi.
- `lonca_ambari`: un/tuz/et kasaları, gri kül kokusu, Müritler'in terazi işareti.
- `lonca_mahzeni_yolu`: nemli taş merdiven, küçülen lonca damgaları, çürümüş tahıl kokusu.


### 3. Gün (Sahne 14–25) mekan notları
- `lonca_mahzeni`: yuvarlak kemerli mahzen, demir kasalar, kemik oymalı "ARŞİV" kapısı (altın/kemik/ses kilidi).
- `gizli_arsiv`: uçsuz raf ormanı, deri ciltli defterler, yağ lambası, Arşivci Lenor.
- `zar_sahipleri_odasi`: küçük kemerli oda, yirmi beş dosyalı masa, duvarda otuz beş çivi ve kemik zar parçaları.
- `mahzen_koridoru`: sönen ışıklar, çöken zemin plakaları, tavandan inen dikenler, Vael'in muhafızları.
- `vael_gizli_odasi`: kırmızı mum, kadife perde, altın tartı, penceresinden yanan şehir.
- `yanan_lonca_salonu`: patlayan kapı, tutuşan halılar, gri kapüşonlu müritler, Vesk.
- `yanan_sokaklar`: alev alev sokaklar, kapılara çizilen kırmızı terazi, çeşme, devrik yük arabası.
- `kanalizasyon_girisi`: köprü altında demir kafesli ağız, kaçakçı işaretleri, Bram.
- `gizli_tunel`: dar ıslak tünel, mumlu nişler, Bram'ın çuvalı (su 10, balık 12, meşale 8, panzehir 12).
- `tunelin_kuru_odasi`: kuru taş oda, kor tavası, sayım çentikleri; Yoldaş sohbeti ve dinlenme.
- `orman_siniri_yolu`: karanlık ağaç duvarı, tek kulübe ve tezgâh (su 10, şifa otu 12, fısıltı tılsımı 15).
- `fisilti_korusu_siniri`: otuz altı kemik kazık (35 zarlı, 36.'sı boş), kendi kendine kazınan ad, ormandan gelen ayak sesleri (dönüm noktası).

---

## 4. Olay Örgüsü (7 Günlük İskelet)

### 4.0. Kanon (Hikâye v3, onaylı 2026-12-13)

- **C1:** 36. Yolcu = Mira = kahramanın kız kardeşi. Sevra'nın kız kardeşi yedi yıl önceki kurbanlardan biri.
- **C2:** Surdaki/kuledeki ikiz figür ve kahramanın kendi ayak sesleri = önceki döngüdeki kahraman (Yankı); bu yedinci deneme. Birinci Yolcu = Başrahip.
- **C3:** Taş ~1400 yıllık; Kefe defterleri 300 yıllık kopyalar; Başrahip yüzyıllardır yaşıyor, 20 yıl önce kör oldu; Vesk'in kardeşi 20 yıl önce zarı Müritlerden çalmaya çalıştı.
- **C4:** Bir gün = şafaktan ertesi şafağa, tek gece. **C5:** Garrik çiftçi. **C6:** Taş'a kayıt yalnız Kader Zarı gerçekten bir başkasının kaderi için atıldığında düşer.


### 4.1. Günlük Akış Şablonları

#### 1. Gün (`assets/data/day1.json`) — *Uyanış ve Kül Köyü* (Sahne 1–25 tamam; GDD §8–§9'a göre revize edildi)
- **Ana Hedef:** Kül Köyü'nden çıkıp Eski Taş Köprü'yü, Kül Ovası'nı ve Sisli Bataklık Sınırı'ndaki Gözcü Kulesi'ni aşarken hayatta kalmak; Otuz Altı Yüzlü Hüküm'ün ilk ciddi ipucunu almak.
- **Ana Çatışma:** Veba/kıtlık, Kader Zarı'nın bedeli (Garrik), Taş'ın otuz altıncı Yolcu'yu çağırması.
- **Giriş Sahnesi (`entry_scene_id`):** `d1_s01_kan_ter_uyanis`
- **Çıkış / Geçiş Sahneleri:** S13 → `d1_s14_sinir_karakolu`; S25 (`d1_s25_terk_edilmis_gozcu_kulesi`) tüm seçenek ve zar bantları → `d2_s01_sisli_bataklik`.
- **Sahne Akışı (1–13):** S01 uyanış → S02 kulübe → S03 sokak/Tilda → S04 kuyu → S05 han → S06 Borga → S07 Hald → S08 Terazi Taşı → S09 mezarlık/Oss → S10 değirmen → S11 sis yolu → S12 köprü karakolu/Garrik → S13 ilk bedel.
- **Sahne Akışı (14–25):** S14 sınır karakolu (Varn, bayraklara göre üç yönlü) → S15 üç varyant: `d1_s15_varn_minnet` (garrik_kurtuldu), `d1_s15_varn_soguk` (garrik_oldu / sessiz kal), `d1_s15_varn_yarim` (garrik_surgun / garrik_sakat) → S16 köprü geçişi → S17 Kül Ovası → S18 kervan enkazı → S19 gece basıyor → S20 uzaktaki ateş (Sevra) → S21 Rahibe Sevra (güveç) → S22 Otuz Altı Yüz (ilk ciddi ipucu) → S23 ateş başında rüya → S24 sisli bataklık yolu → S25 Gözcü Kulesi (cliffhanger).
- **Revizyon (GDD §8–§9):** Sahne kimlikleri ve 2–3. Günün beklediği tüm bayraklar korunarak anlatı uzatıldı/zenginleştirildi (4+4 cümlelik parçalar). Dolgu satıcılar budandı (yalnızca Borga'nın çorbası ve Varn'ın geçiş harcı kaldı). Güvenli yollarda bedava +Can yok. Ganimet: altın (S02, S04, S09, S10, S12, S17, S18, S24) ve eşya (`pasli_hancer`, `yirtik_pelerin`, `sifa_merhemi`, `su_matarasi`, `kurutulmus_et`, `panzehir`). Yeni zarlı seçimler: `c10_haydut_yuzles` (combat), `c11_fisiltilari_dinle` (lore, artık zarlı).
- **Cliffhanger:** Kule duvarında 35 ad, boş otuz altıncı satırın kemik tozu hâlâ sıcak; zar kendiliğinden yuvarlanır; fısıltı 'Otuz altıncı Yolcu... yukarıda ben bekliyorum' der; merdivende kendi adımlarına benzeyen ayak sesleri.
- **Yeme/İçme/Dinlenme Fırsatları (14–25):** S15 (Garrik ekmeği/harç/çorba), S16 sarnıç suyu, S17 yabani yemiş ve soğan, S18 enkaz erzakı, S19 ateş, S21 Sevra güveci, S23 uyku, S24 pınar/fener ekmeği.
- **Kilit `d36` Zar Sınavları (14–25):** `c16_nehre_bak`, `c17_ot_ara`, `c18_enkazi_ara`, `c19_ates_yak`, `c20_gizlice_yaklas`, `c22_zari_goster`, `c23_ruyayi_zorla`, `c24_patikayi_sec`, `c25_merdiveni_tirman`.
- **Not:** 15. sıradaki üç sahne varyantı aynı anlatı konumunu (S15) temsil eder; ID'ler benzersizdir ve hepsi `d1_s16_kopru_gecisi`'ne bağlanır.

#### 2. Gün (`assets/data/day2.json`) — *Sisli Bataklık ve Kıtlık* (Sahne 1–25 tamam; GDD §8–§9'a göre revize edildi)
- **Ana Hedef:** Zehirli Sisli Bataklık'ı aşıp Karantina Kapısı'na (`d2_s14_karantina_kapisi`) ulaşmak; kıtlık fiyatlarıyla boğuşurken tokluk/susuzluğu ayakta tutmak.
- **Ana Çatışma:** Zehirli su, karantina barikatları, kaçakçı ekonomisi, yolcunun kendi sesini taklit eden ayak sesleri.
- **Revizyon (GDD §8–§9):** 25 sahne kimliği ve 3. Günün beklediği 19 bayrak korundu. Ticaret yalnızca **S15 Kapı Ardı Avlusu** (su, et, merhem, panzehir, Deri Heybe, Deri Yelek) ve **S23 Kervancı Sabe** (su, et, Demir Kılıç, araba) noktalarında kaldı; Dorn/kamp/pazar/İlse/son hat artık satıcı değil (keşif, hizmet, kumar, hırsızlık, diyalog). Güvenli yollarda bedava +Can yok. Ganimet: S03, S04, S05, S08, S09, S10, S12, S13, S16, S18, S21, S22 (15–30 altın); ekipman/çanta: S08 `deri_yelek`, S12 `deri_heybe`, S18 `batak_tilsimi`, S21 `murit_hanceri`.
- **Giriş Sahnesi (`entry_scene_id`):** `d2_s01_sisli_bataklik` (`skip_scene_drain: true`)
- **Sahne Akışı (1–13):** S01 bataklık eşiği/ayak sesleri → S02 zehirli su yolları → S03 karantina işaret taşları → S04 Kayıkçı Dorn iskelesi (ticaret) → S05 karşı kıyı kampı (çorba, Garrik'in kızı) → S06 Rehber Yuna (15 altın) → S07 Muhafız Pell barikatı → S08 çürük sazlıklar → S09 kaçakçı kayığı → S10 kıtlık pazarı (ticaret) → S11 Veba Evi → S12 bataklık gecesi → S13 kapıya giden son hat.
- **Çıkış / Geçiş Sahneleri:** S13 tüm seçenek ve zar bantları → `d2_s14_karantina_kapisi`; S25 tüm seçenek ve zar bantları → `d3_s01_kervan_kavsagi`.
- **Ticaret / Erzak Noktaları:** S04 (matara 10, et 12), S05 (çorba 10), S06 (rehber 15), S09 (kayık 12), S10 (su 10, et 12, panzehir 15), S13 (son erzak 12).
- **1. Gün Bayraklarına Tepki:** `kule_*`/`otuz_altinci_yolcu_goruldu` (S01), `batak_pinari_bulundu`/`mavi_fener_izlendi` (S02), `karantina_damgasi_alindi`/`tespih_parcasi_alindi` (S03), `garrik_*` (S04–S05, S13), `sevra_*` (S06, S11), `nobetci_minneti`/`kaptan_varn_sarsildi` (S07), `kervan_hazinesi_bulundu` (S10), `oss_a_yardim_edildi` (S11).
- **Sahne Akışı (14–25):** S14 Karantina Kapısı yargısı (temiz/ödeyen/bilen) → S15 Kapı Ardı Avlusu (ticaret) → S16 Derin Bataklık → S17 Batık Şapel (İlse çorbası) → S18 Şapel Nefi → S19 Şapel Mahzeni (Kefe defteri) → S20 Şapel Gecesi (dinlenme) → S21 Kül Müritleri pususu (Vesk) → S22 Pusudan Sonra → S23 Kervan Yolu (Sabe, ticaret) → S24 Kervan Kavşağı Yolu → S25 Surlar: arama ilanı + sur üstünde yolcunun yüzlü figür (dönüm noktası).
- **Ticaret/Dinlenme (14–25):** S15 (su 10, ekmek 10, merhem 12, veba tedavi 15), S17 (çorba 10), S20 (çorba 10, İlse ikramı, uyku), S23 (su 10, et 12, araba 12), S24 (kuyu zarı), S25 (giriş harcı 15).
- **Cliffhanger:** Yargı ilanı "çatlak yüzlü zarın taşıyıcısı aranıyor"; surdaki figür yolcunun yüzüyle "üçüncü gün" der.
- **Kilit `d36` Zar Sınavları (14–25):** `c14_yargic_ikna`, `c14_gizli_gecit`, `c15_revir_dinlen`, `c16_kendi_yolun`, `c16_cani_izle`, `c17_pencere`, `c18_sunagi_ara`, `c18_kapagi_zorla`, `c19_defteri_oku`, `c20_uyu`, `c21_savas`, `c21_kac`, `c21_zari_goster`, `c22_yaralari_sar`, `c23_pazarlik`, `c24_sebil`, `c24_tuccar_dinle`, `c25_figuru_cagir`, `c25_ilani_yirt`.
- **Kilit `d36` Zar Sınavları (1–13):** `c01_sese_kulak_ver`, `c02_batak_suyu_ic`, `c03_kulubeleri_ara`, `c04_pazarlik`, `c05_kamp_ara`, `c06_yuna_ikna`, `c07_gizlice`, `c08_cuvali_al`, `c09_yuzerek_gec`, `c10_zar_oyunu`, `c11_hastalara_yardim`, `c12_uyu`, `c13_kuyruga_gir`.

#### 3. Gün (`assets/data/day3.json`) — *Tüccar Şehri: Altın ve Kader* (Sahne 1–25 tamam; GDD §8–§9'a göre revize edildi)
- **Ana Hedef:** Kervan Kavşağı'nda gizlenmek, bilgi ve erzak toplamak, bir Yoldaş seçmek; Lonca Mahzeni'ne (`d3_s14_lonca_mahzeni`) inmek.
- **Ana Çatışma:** Çatlak yüz için ilan/ödül, Lonca (Vael) ile Kül Müritleri arasındaki gizli bağ, sur üstündeki ikiz figür.
- **Giriş Sahnesi (`entry_scene_id`):** `d3_s01_kervan_kavsagi` (`skip_scene_drain: true`; 2. Gün S25'ten bağlanır)
- **Sahne Akışı (1–13):** S01 şehre giriş/ikiz → S02 Arananlar Duvarı (pelerin) → S03 Altın Meydan (yemek/su, **Pip**) → S04 Bilgi Simsarı Orlu → S05 Altın Kadeh Hanı (dinlenme) → S06 Tılsım Çarşısı (**Zehra**) → S07 Yeraltı Kapısı (**Darya**) → S08 Kader Masası (kumar, **Marn**) → S09 Kumar Sonrası Sokak (Müritler pususu) → S10 Yoldaş Adayları (**YOLDAŞ SEÇİMİ**) → S11 Lonca Kethüdası Vael → S12 Ambar Baskını → S13 Mahzen Yolu.
- **Çıkış / Geçiş Sahneleri:** S13 tüm seçenek ve zar bantları → `d3_s14_lonca_mahzeni`; S25 tüm seçenek ve zar bantları → `d4_s01_fisilti_korusu`.
- **Sahne Akışı (14–25):** S14 Lonca Mahzeni (üç kilit) → S15 Gizli Arşiv (Lenor) → S16 Zar Sahipleri Dosyası → S17 Mahzen Tuzağı (**yoldaş kritik an 1**) → S18 Vael'in Gizli Odası (ihanet/tünel haritası) → S19 Kül Müritleri Baskını (Vesk) → S20 Yanan Sokaklar (**yoldaş kritik an 2**) → S21 Kanalizasyon Girişi (Bram) → S22 Gizli Tünel (ticaret) → S23 Tünelin Kuru Odası (dinlenme, **yoldaş kritik an 3**) → S24 Orman Sınırı Yolu (Ysolde, ticaret) → S25 Fısıltı Korusu'nun Sınırı (dönüm noktası).
- **Dönüm Noktası (S25):** Otuz altı kazık; 36.'sı boş; kazığa kendi kendine bir ad kazınır (yoldaşın adı ya da yolcunun kendisi), arkadan ikiz figürün ayak sesleri yaklaşır. Bedel: "bir ad".
- **Ticaret/Dinlenme (14–25):** S15 (Lenor rehberliği 10), S20 (çeşme/aile kurtarma), S21 (tünel geçişi 10), S22 (su 10, balık 12, meşale 8, panzehir 12), S23 (uyku, yoldaş sohbeti), S24 (su 10, şifa otu 12, tılsım 15).
- **Kilit `d36` Zar Sınavları (14–25):** `c14_kilidi_ac`, `c15_lenor_ikna`, `c16_dosyalari_oku`, `c17_tuzaktan_kac`, `c17_muhafizlara_saldir`, `c18_vael_ikna`, `c19_vesk_yuzles`, `c19_kacis`, `c20_yardim_et`, `c21_bram_ikna`, `c22_tunel_sandik`, `c23_uyu`, `c24_pazarlik`, `c25_kendi_adin`.
- **Ekonomi:** zar masaları (S08: bahis 10 / 25 altın, Kader Zarı masaya), han odası (S05), tılsım/silah (S06), pelerin/maske (S02), yemek/su (S03), bilgi (S04, 15'er altın), erzak (S13).
- **Kilit `d36` Zar Sınavları (1–13):** `c01_ikizi_ara`, `c02_pelerin_calma`, `c03_pip_yakala`, `c04_pazarlik`, `c05_hol_uyku`, `c06_pazarlik`, `c07_darya_ikna`, `c08_bahis_10`, `c08_bahis_25`, `c08_kader_zari`, `c09_pusu_karsila`, `c09_kac`, `c10_ikna_darya`, `c11_pazarlik`, `c12_gizlice`, `c12_erzak_calma`, `c13_gizli_gecit`.

#### 4. Gün (`assets/data/day4.json`)
- **Ana Hedef:** Fısıltı Korusu'nu aşmak, Mira'nın sığınağındaki ya da tutsak konvoyundaki izleri çözmek, yoldaşının sırrıyla yüzleşmek ve Kül Manastırı'nın eşiğine varmak.
- **Ana Çatışma:** Ormanın hafıza fısıltıları, Mira sanrısı ve Koru Bekçisi'ne karşı kimliğini korumak (`rota_kok_siginagi` ile `rota_konvoy` birbirini dışlar).
- **Giriş Sahnesi (`entry_scene_id`):** `d4_s01_fisilti_korusu`
- **Çıkış / Geçiş Sahneleri:** `d4_s04_hafiza_ayrimi` dallanır → `d4_s17_spor_batagi` → `d4_s18_yoldas_ikilemi` (`d4_s19` / `19b` / `19c` / `19d`) → `d4_s20_kemik_kokleri` → `d4_s26_gun4_sonu` (`d5_s01_kul_yamaci`'na bağlanır).
- **Kilit `d36` Zar Sınavları:** `c02_kabugu_oku`, `c07_sozlerini_oku`, `c09_kilidi_zorla`, `c13_baskin`, `c13_gece_kilit`, `c17_sporlari_gec`, `c20_kilicla`, `c20_gizlice`, `c20_kokleri_oku`, `c22b_ip_kopru`, `c22b_kok_halat`, `c22b_run_oku`, `c24b_dovus`, `c24b_gizlen`, `c24b_soz`, `c25_su_bul`.

#### 5. Gün (`assets/data/day5.json`)
- **Ana Hedef:** Kül Manastırı'na üç kapıdan biriyle sızmak, Rahibe Sevra ve Vesk'le yüzleşip yer altındaki Arşiv'e inmek ve Hüküm Taşı'nın Kafes sırrını çözüp kaçmak.
- **Ana Çatışma:** Başrahip'in otoritesi ve alarm çanları altında geçmişin tabletlerini okumak, Sevra ile müttefik ya da düşman olmak ve Vael'in Kontrol Mührü'ne karar vermek.
- **Giriş Sahnesi (`entry_scene_id`):** `d5_s01_kul_yamaci`
- **Çıkış / Geçiş Sahneleri:** `d5_s02_manastir_gozlem` (`d5_s03` baca / `d5_s04` hacılar / `d5_s05` sarnıç) → `d5_s06_manastir_avlusu` / `d5_s07_revir` → `d5_s08`–`d5_s11b` → `d5_s12_arsiv_inis`–`d5_s18` → `d5_s19_alarm`–`d5_s25_gun5_sonu` (`d6_s01_kirik_kopru_sabahi`'na bağlanır).
- **Kilit `d36` Zar Sınavları:** `c03_tirman`, `c04_hac`, `c05_zorla`, `c08_vesk_kemik`, `c10_zar`, `c12_kilicla`, `c12_ikna`, `c13_zorla`, `c16_kaide`, `c17_zar`, `c21_savas`, `c21_gizlen`, `c22_atla`, `c22_golge_atla`.

#### 6. Gün (`assets/data/day6.json`)
- **Ana Hedef:** Kırık Köprü önündeki üç güç (Halk, Lonca, Gölge) arasında taraf seçip Siyah Kule'nin avlusuna ulaşmak, gerçek Mira'yla buluşmak ve Baskın sırasında Kule kapısını mühürlemek.
- **Ana Çatışma:** Vael'in tiranlık planı ya da halk barikatının yükü, varsa gaddar seçimlerden doğan `d6_s14b_darya_yuzlesmesi`, kemik parçalarının birleşmesi ve Başrahip'in avlu baskını.
- **Giriş Sahnesi (`entry_scene_id`):** `d6_s01_kirik_kopru_sabahi`
- **Çıkış / Geçiş Sahneleri:** `d6_s05_ittifak_karari` (`d6_s06`–`d6_s08` Lonca / `d6_s09`–`d6_s11` Halk / `d6_s12`–`d6_s14` Gölge) → `d6_s14a_ortak_yol` (`d6_s14b`) → `d6_s14c_avlu_nobeti` → `d6_s15_kule_avlusu`–`d6_s22_gun6_sonu` (`d7_s01_siyah_kule_ic`'e bağlanır).
- **Kilit `d36` Zar Sınavları:** `c01_kampa_atik` / `c01_kampa_sis` / `c01_kampa_gozlem`, `c06_asker_nabzi`, `c08_zincir`, `c10_savun` / `c10_sert_kabuk_hat` / `c10_siper_oyala`, `c13_tirman` / `c13_golge`, `c14b_ikna`, `c14c_savas` / `c14c_golge` / `c14c_soz`, `c18_kapi_muhur_zar` / `c18_kapi_yuklen_zar`, `c19_kos` / `c19_kilic_siper` / `c19_sis_siper`, `c20_zar_*` / `c20_yalniz`, `c21_mandal_*`.

#### 7. Gün (`assets/data/day7.json`)
- **Ana Hedef:** Siyah Kule'deki üç yolculuk yankısını aşmak, Başrahip'in Taş Muhafızı'nı devirmek ve Hüküm Taşı'nın sunağında 4 ana finalden birine yürümek.
- **Ana Çatışma:** Geçmişin merhamet ve gaddarlık hesaplaşması (`d7_s02`–`d7_s04`), Birinci Yolcu Başrahip'in direnişi ve sunakta kendi kaderini, döngüyü, Drakmor'u ya da Kafes'in ötesini seçmek.
- **Giriş Sahnesi (`entry_scene_id`):** `d7_s01_siyah_kule_ic`
- **Çıkış / Final Dallanması:** `d7_s17_son_karar` → `d7_s18_kafes_sinavi` / `d7_s19_irade_sinavi` → `d7_s19b_son_atis_yankisi` → 4 ana final × 4 yoldaş durumu (`yalnız`, `darya`, `pip`, `marn`) = 16 final sahnesi (`d7_s20*`, `d7_s21*`, `d7_s22*`, `d7_s23*`).
- **Kilit `d36` Zar Sınavları:** `c05_atil`, `c05_sinsi`, `c07_zirh`, `c08_zincir`, `c09_ad`, `c11b_atla`, `c11b_halat`, `c13_dir`, `c18_kafes`, `c19_irade`.

---

### 4.2. Hikaye Bayrakları (`flags`) Kayıt Tablosu

| Bayrak Anahtarı (`flag_id`) | Kazanıldığı Gün / Sahne | Anlamı | Etkilediği Gün / Final |
| :--- | :---: | :--- | :--- |
| `kader_zari_alindi` | 1 / S01 | Kader Zarı alındı | Tüm oyun; Zar seçenekleri |
| `ruya_fisiltisi_duyuldu` | 1 / S01 | Rüya fısıltısı bilinçli hatırlandı | Day 4–7 final ipuçları |
| `zar_bezle_tasiniyor` | 1 / S01 | Zar çıplak elle tutulmadı | Zar teması, olası lanet/ilişki |
| `kulube_arama_yarasi` | 1 / S02 | Sandıkta el yarası | Küçük sağlık notu |
| `kulube_gizli_zulasi` | 1 / S02 | Kulübenin eski sahibinin zulası bulundu | Kulübenin sahibi sırrı |
| `tilda_ya_yardim_edildi` | 1 / S03 | Tilda'ya altın verildi | Day 2–3 köylü/vicdan |
| `tilda_gormezden_gelindi` | 1 / S03 | Tilda görmezden gelindi | Day 2–3 vicdan |
| `kuyu_suyu_bozuk` | 1 / S04 | Kuyu suyu içilince hastalık yaptı | Veba/su teması |
| `kuyu_sikkesi_bulundu` | 1 / S04 | Kuyuda eski sikke bulundu | Kuyu geçmişi |
| `hanci_ile_konustu` | 1 / S05 | Borga ile konuşuldu | Han ilişkileri |
| `borga_sinirlendi` | 1 / S05/S06 | Borga kızdırıldı | Day 2–3 han/dost ilişkisi |
| `borga_dostu` | 1 / S05/S06 | Borga'nın güveni kazanıldı | Day 2–3 yardım, final bayrak kümesi |
| `hald_ruya_defteri` | 1 / S06 | Hald'ın rüya gören köylüler defteri öğrenildi | Day 2–4 rüya ipuçları |
| `karakol_gri_isik` | 1 / S06 | Karakolda gri ışık/rüya bilgisi | Day 2 karakol, Day 4 final ipuçları |
| `borga_kemik_zar_ipucu` | 1 / S06 | Borga'nın kemik zar ipucu | Başka kemik zarlar, Day 3–5 |
| `hald_zari_gordu` | 1 / S07 | Hald zarı gördü | Hald'ın güveni |
| `hald_guveni` | 1 / S07 | Hald'ın güveni kazanıldı | Day 2–5 bilgi kapıları |
| `kirik_tas_ipucu` | 1 / S08 | Kırık taşın yeri hakkında ipucu | Day 5–7 true_story_begins |
| `hald_terazi_bilgisi` | 1 / S08 | Terazi Taşı bilgisi öğrenildi | Day 5–7 final |
| `mezar_adagi_calindi` | 1 / S09 | Mezar adakları çalındı | Day 3–5 lanet/Oss |
| `oss_a_yardim_edildi` | 1 / S09 | Oss'a yardım edildi | Oss/kemik zar ilişkisi |
| `dere_suyu_bozuk` | 1 / S10 | Dere suyu hastalık yaptı | Sağlık notu |
| `degirmen_pinari_bilgisi` | 1 / S10 | Temiz pınar gözü bulundu | İleride su fırsatı |
| `sican_isirigi` | 1 / S10 | Sıçan ısırığı | Hastalık riski |
| `degirmende_av` | 1 / S10 | Değirmende av yapıldı | Hayatta kalma notu |
| `sis_fisiltisini_dinledi` | 1 / S11 | Sis fısıltısı dinlendi | Day 4–7 sis/lanet kökeni |
| `karakol_bilgisi` | 1 / S11 | Karakol içi bilgisi alındı | Day 2 karakol sahneleri |
| `ilk_kader_degisimi` | 1 / S12 | Kader Zarı ilk kez bir başkası için kullanıldı | Day 2–7 Taş'ın kayıt/bedel çizgisi |
| `garrik_oldu` | 1 / S12 | Garrik öldü | Day 2–3 vicdan/köylü tepkisi |
| `kader_zari_bedeli_odendi` | 1 / S12 | Zar kritik başarısızlık bedeli ödendi | Zar teması, 'bedel' bayrağı |
| `garrik_sakat` | 1 / S12 | Garrik sakat kaldı | Day 2 karşı kıyı karşılaşması |
| `garrik_surgun` | 1 / S12 | Garrik köprüden sürüldü | Day 2 Garrik tekrar görünebilir |
| `garrik_kurtuldu` | 1 / S12 | Garrik kurtuldu | Day 2–3 Garrik yardımı |
| `kaptan_varn_sarsildi` | 1 / S12 | Kaptan Varn Zar etkisiyle sarsıldı | Day 2 Kaptan tutumu, true_story_begins |
| `karakol_dikkat_cekti` | 1 / S12 | Karakolun dikkati çekildi | Day 2 karakol sorguları |
| `garrik_kaderine_terk_edildi` | 1 / S12 | Garrik kaderine terk edildi | Day 3–7 vicdan sonuçları |
| `nobetci_minneti` | 1 / S13 | Nöbetçinin minneti kazanıldı | Day 2 karakoldan geçiş |
| `zar_dinlendirildi` | 1 / S13 | Zar bir süre dinlendirildi | Zar temasının devamı |
| `varn_hesabi_gordu` | 1 / S14 | Varn'la Garrik konusunda yüzleşildi | Day 2 karakol anıları |
| `garrik_minneti` | 1 / S15 | Garrik'in minneti kazanıldı | Day 2–3 Garrik yardımı |
| `karantina_damgasi_alindi` | 1 / S15 | Karantina damgası alındı | Day 2 geçiş/şehir kapıları |
| `garrik_ekmegini_reddetti` | 1 / S15 | Garrik'in ekmeği reddedildi | Garrik ilişkisi (fedakarlık) |
| `varn_harci_odendi` | 1 / S15 | Varn'a geçiş harcı ödendi | Karakol rüşvet çizgisi |
| `sarnic_suyu_icildi` | 1 / S16 | Köprü sarnıcından su içildi | Küçük sağlık notu |
| `nehirde_kendi_yuzu` | 1 / S16 | Nehirde kürenin yüzü yerine kendi yüzü görüldü | True story ipucu |
| `hald_gorunumu` | 1 / S16 | Nehirde Hald'ın görüntüsü | Hald ilişkisi |
| `nehir_lutfu` | 1 / S16 | Nehir kritik başarı lütfu | Kader jetonu çizgisi |
| `zehirli_kok_yendi` | 1 / S17 | Zehirli kök yendi | Sağlık notu |
| `yumurta_bulundu` | 1 / S17 | Yabani yumurta bulundu | Hayatta kalma notu |
| `enkazda_yaralandi` | 1 / S18 | Enkaz ararken yaralanıldı | Sağlık notu |
| `kervan_hazinesi_bulundu` | 1 / S18 | Kervan hazinesi bulundu | Day 2 ticaret |
| `sisten_cikanlar_yazisi` | 1 / S18 | 'Sisten çıkanları bekleyin' yazısı | Day 2–4 sis ipucu |
| `ates_yakildi` | 1 / S19 | Gece ateşi yakıldı | Sevra'ya yaklaşma |
| `uzaktan_isik_goruldu` | 1 / S19 | Uzaktaki ışık görüldü | Sevra'yla karşılaşma |
| `mavi_ates_isareti` | 1 / S19 | Mavi ateş işareti | Sevra/Kefe Rahibeleri bağlantısı |
| `karanlikta_yurundu` | 1 / S19 | Karanlıkta ateşsiz yürüdü | Sağlık/ceza |
| `sevra_ile_tanisildi` | 1 / S20 | Sevra ile tanışıldı | Day 2+ Sevra |
| `sevra_hancer_yarasi` | 1 / S20 | Sevra'nın hançeriyle yaralanıldı | Sevra güveni |
| `sevra_otuz_bes_ad` | 1 / S20 | Sevra'nın otuz beş adı saydığı duyuldu | Kule ipucu |
| `sevra_ayni_kemik` | 1 / S20 | Tespihin zar kemiğiyle aynı olduğu fark edildi | True story ipucu |
| `sevra_guveni_erken` | 1 / S20 | Sevra'nın erken güveni | Sevra ilişkisi |
| `sevra_ikrami` | 1 / S21 | Sevra'nın ikramı kabul edildi | Sevra güveni |
| `sevra_guvensiz` | 1 / S21 | Sevra'nın ikramı reddedildi | Sevra güvensizliği |
| `sevra_ile_gerildi` | 1 / S22 | Sevra ile gerilim | Day 2 Sevra tepkisi |
| `zar_catlak_yuzun_sahibi` | 1 / S22 | Zar çatlak yüzün sahibinin zarı | Day 5–7 true_story_begins |
| `sevra_kiz_kardesi_otuz_altinci` | 1 / S22 | Sevra, kız kardeşinin yedi yıl önce Taş'ın kurbanlarından biri olduğunu söyledi (36. Yolcu ise oyuncunun kız kardeşi Mira) | Day 5–7 final |
| `tespih_parcasi_alindi` | 1 / S22 | Sevra'nın tespih parçası alındı | Day 2+ eşya/ipucu |
| `tasin_gercek_ipucu` | 1 / S22 | Kırık yüzün bir insan olduğu ipucu | Day 5–7 true_story_begins |
| `sevra_hikayesini_dinledi` | 1 / S22 | Sevra'nın hikâyesi dinlendi | Day 2 bilgi |
| `sakin_uyudu` | 1 / S23 | Sakin uyundu | Sağlık notu |
| `ruya_kabusu` | 1 / S23 | Kabus görüldü | Sağlık/ceza |
| `kule_kapisi_ruyasi` | 1 / S23 | Kule kapısı rüyada görüldü | S25 ipucu |
| `kule_anahtari_ruyasi` | 1 / S23 | Kule anahtarı rüyada görüldü | Day 2 kule |
| `ruya_ipucu_kule` | 1 / S23 | Çatlak yüz kule uyarısını verdi | Day 2–4 kule/final |
| `batak_pinari_bulundu` | 1 / S24 | Bataklıkta pınar bulundu | Su fırsatı |
| `mavi_fener_izlendi` | 1 / S24 | Mavi fener izlendi | Day 2 bataklık, gizemli yardımcı |
| `yavas_yuruyus` | 1 / S24 | Yavaş ve güvenli yürünüldü | Day 2 başlangıç durumu |
| `degirmen_uyarisi_alindi` | 1 / S09 | Oss değirmendeki dezertörü anlattı | S10 tuzak seçeneğini açar |
| `arka_patika_kullanildi` | 1 / S09 | Mezarlık arka patikası seçildi; değirmen atlandı | S10b |
| `kopru_hizli_gecildi` | 1 / S16 | Köprü hızla geçildi; Kül Ovası atlandı | S18 |
| `kopru_alti_incelendi` | 1 / S16 | Köprünün altı yoklandı | S17 keşfi |
| `gizli_patikadan_gecildi` | 1 / S24A | Bataklığın gizli patikası kullanıldı | Day 2 bataklık tonu |
| `kervan_yolundan_gidildi` | 1 / S24B | Kervan yolunda yavaş yürünüldü | Day 2 bataklık tonu |
| `kule_dusmesi` | 1 / S25 | Kule merdiveninden düşüldü | Day 2 sağlık |
| `cliff_fisilti_kahkaha` | 1 / S25 | Fısıltı kahkahaya döndü | Day 2 giriş tonu |
| `kule_muhurlu` | 1 / S25 | Tepe kapısı mühürlü | Day 2 kule |
| `kule_gunlugu_bulundu` | 1 / S25 | Kendi yazınla günlük bulundu | Day 2–7 ana ipucu |
| `kule_maskesi_bulundu` | 1 / S25 | Taş maske bulundu | Day 2–7 ana ipucu |
| `otuz_altinci_yolcu_goruldu` | 1 / S25 | Otuz altıncı Yolcu'nun silueti görüldü | Day 2–7 final |
| `kuleye_seslenildi` | 1 / S25 | Kuleye seslenildi | Day 2 giriş |
| `kuleden_geri_cekildi` | 1 / S25 | Kuleden geri çekilindi | Day 2 giriş |
| `degirmen_haydudu_yenildi` | 1 / S10 | Değirmendeki dezertör yenildi, ganimeti alındı | Day 2 sağlık/ekonomi notu |
| `degirmen_haydudu_yarali` | 1 / S10 | Değirmendeki dezertörle dövüşte yaralanıldı | Küçük sağlık notu |
| `tilda_ipucuyla_su_cekildi` | 1 / S04 | Tilda'nın tarifiyle kuyudan güvenle su çekildi | Day 2–3 köylü/vicdan |
| `ayak_sesi_dinlendi` | 2 / S01 | Kendi sesine benzeyen ayak sesleri dinlendi | Day 2–7 "kendi sesin" teması |
| `ayak_sesi_kendi_sesin` | 2 / S01 | Ses yüzlerce kendi sesine bölündü (korku) | Day 2–7 "kendi sesin" teması |
| `ayak_sesi_vaadi` | 2 / S01 | Ses "dördüncü gün kapı açılır" dedi | Day 2–7 "kendi sesin" teması |
| `batak_suyu_icildi` | 2 / S01 | Bataklık suyu içildi | Day 2 sağlık/kaynak notu |
| `bataklik_sessiz_girildi` | 2 / S01 | Bataklığa seslere bakmadan girildi | Day 2 sağlık/kaynak notu |
| `gunluk_son_sayfa_okundu` | 2 / S01 | Kule günlüğünün son sayfası yeniden okundu | Day 2 sağlık/kaynak notu |
| `maske_ismi_duyuldu` | 2 / S01 | Taş maskenin ismi bir kez daha dinlendi | Day 2 sağlık/kaynak notu |
| `siluet_hatirlandi` | 2 / S01 | Çatlak yüzlü silüet ("kardeşim") hatırlandı | Day 4–7 final ipuçları |
| `sinir_tasi_parmak_izi` | 2 / S01 | Sınır taşında kemik tozlu küçük parmak izi bulundu | Day 2 sağlık/kaynak notu |
| `batak_suyuna_dokunulmadi` | 2 / S02 | Bataklık suyuna dokunulmadı | Day 2 sağlık/kaynak notu |
| `batak_zehirlenmesi` | 2 / S02 | Bataklık suyundan ağır zehirlenme | Day 2 sağlık/kaynak notu |
| `mavi_fener_yola_cikardi` | 2 / S02 | Mavi fener izlendi, yol bulundu | Day 2 sağlık/kaynak notu |
| `pinar_suyu_icildi` | 2 / S02 | Temiz bataklık pınarından su içildi | Day 2 sağlık/kaynak notu |
| `karantina_damgasi_gosterildi` | 2 / S03 | Karantina damgası işaret taşlarında gösterildi | Day 2 sağlık/kaynak notu |
| `karantina_kulubesi_arandi` | 2 / S03 | Çivili karantina kulübeleri arandı | Day 2 sağlık/kaynak notu |
| `kefe_isareti_bulundu` | 2 / S03 | Tespih parçasıyla Kefe işareti bulundu | Day 3–7 Kefe/Sevra çizgisi |
| `kulube_cokmesi` | 2 / S03 | Kulübe çökmesinde yaralanıldı | Day 2 sağlık/kaynak notu |
| `olu_koylu_kesesi` | 2 / S03 | Ölü köylünün altın kesesi bulundu | Day 2 sağlık/kaynak notu |
| `tasa_dokunulmadi` | 2 / S03 | İşaret taşlarına dokunulmadı | Day 2 sağlık/kaynak notu |
| `dorn_dostu` | 2 / S04 | Kayıkçı Dorn'un güveni kazanıldı | Day 2–3 kaçakçı ağı |
| `dorn_garrik_bilgisi` | 2 / S04 | Sürgün Garrik hakkında Dorn'a soruldu | Day 2–3 kaçakçı ağı |
| `dorn_reddedildi` | 2 / S04 | Dorn'un ticareti reddedildi | Day 2–3 kaçakçı ağı |
| `dorn_sinirlendi` | 2 / S04 | Pazarlıkta Dorn kızdırıldı | Day 2–3 kaçakçı ağı |
| `dorn_tanidi` | 2 / S04 | Dorn yolcuyu tanıdı (yarı fiyat) | Day 2–3 kaçakçı ağı |
| `dorn_zari_gordu` | 2 / S04 | Dorn Kader Zarı'nı gördü | Day 2–3 kaçakçı ağı |
| `kurutulmus_et_alindi` | 2 / S04 | Kurutulmuş et satın alındı | Day 2 sağlık/kaynak notu |
| `temiz_su_matarasi_alindi` | 2 / S04 | Temiz su matarası edinildi | Day 2 sağlık/kaynak notu |
| `garrik_kizi_babasini_buldu` | 2 / S05 | Garrik'in kızı kurtulan babasını öğrendi | Day 3–7 vicdan sonuçları |
| `garrik_kizi_gercegi_ogrendi` | 2 / S05 | Garrik'in kızı babasının ölümünü öğrendi | Day 3–7 vicdan sonuçları |
| `garrik_kizi_umit_etti` | 2 / S05 | Garrik'in kızına sakat babasının sağ olduğu söylendi | Day 3–7 vicdan sonuçları |
| `kamp_cocuguna_yardim` | 2 / S05 | Kamp çocuğuyla çorba paylaşıldı | Day 2 sağlık/kaynak notu |
| `kamp_corbasi_icildi` | 2 / S05 | Kıtlık kampında çorba içildi | Day 2 sağlık/kaynak notu |
| `kamp_hirsizligi` | 2 / S05 | Kamptan erzak çalındı | Day 2 sağlık/kaynak notu |
| `kamp_hirsizlik_yakalandi` | 2 / S05 | Kamp hırsızlığında yakalanıp yaralanıldı | Day 2 sağlık/kaynak notu |
| `kampi_atladi` | 2 / S05 | Kıtlık kampı atlandı | Day 2 sağlık/kaynak notu |
| `olu_yolcu_kesesi` | 2 / S05 | Ölü yolcunun kesesi bulundu | Day 2 sağlık/kaynak notu |
| `kefe_izi_yuna` | 2 / S06 | Yuna'dan Kefe Rahibeleri'nin izi öğrenildi | Day 3–7 Kefe/Sevra çizgisi |
| `yuna_haritasi_alindi` | 2 / S06 | Yuna'dan ücretsiz yol haritası alındı | Day 2–3 rehber |
| `yuna_kizdi` | 2 / S06 | Yuna kızdırıldı | Day 2–3 rehber |
| `yuna_pinar_dostu` | 2 / S06 | Yuna'yla pınar bilgisi paylaşıldı | Day 2–3 rehber |
| `yuna_reddetti` | 2 / S06 | Yuna ücret indirimini reddetti | Day 2–3 rehber |
| `yuna_rehber_tutuldu` | 2 / S06 | Yuna rehber tutuldu | Day 2–3 rehber |
| `yuna_sevra_bilgisi` | 2 / S06 | Yuna'dan Sevra hakkında bilgi alındı | Day 2–3 rehber |
| `yuna_yok_sayildi` | 2 / S06 | Rehbersiz yola çıkıldı | Day 2–3 rehber |
| `yuna_zari_gordu` | 2 / S06 | Yuna Kader Zarı'nı gördü | Day 2–3 rehber |
| `barikat_gizlice_asildi` | 2 / S07 | Karantina barikatı gizlice aşıldı | Day 2 sağlık/kaynak notu |
| `barikatta_yakalandi` | 2 / S07 | Barikatta yakalanıp dövüldü | Day 2 sağlık/kaynak notu |
| `pell_derdi_dinlendi` | 2 / S07 | Pell'in nöbet derdi dinlendi | Day 2 karantina kapısı |
| `pell_dikkat_cekti` | 2 / S07 | Muhafız Pell'in dikkati çekildi | Day 2 karantina kapısı |
| `pell_gecis_izni` | 2 / S07 | Pell geçiş izni verdi | Day 2 karantina kapısı |
| `pell_nobetci_bilgisi` | 2 / S07 | Pell, köprü nöbetçisinin minnetini hatırladı | Day 2 karantina kapısı |
| `pell_rusveti_alindi` | 2 / S07 | Pell'e rüşvet verildi | Day 2 karantina kapısı |
| `pell_varn_bilgisi` | 2 / S07 | Pell, Varn'ın yolcuyu not ettiğini biliyor | Day 2 karantina kapısı |
| `pell_zari_gordu` | 2 / S07 | Barikat nöbetçisi Zar'ı gördü | Day 2 karantina kapısı |
| `batak_gazi_solundu` | 2 / S08 | Zehirli bataklık gazı solundu | Day 2 sağlık/kaynak notu |
| `bezle_nefes_alindi` | 2 / S08 | Islak bezle nefes alındı | Day 2 sağlık/kaynak notu |
| `ceset_cuvali_alindi` | 2 / S08 | Cesetten çuval alındı | Day 2 sağlık/kaynak notu |
| `guvenli_yoldan_yurundu` | 2 / S08 | Yuna'nın güvenli yolundan yürünüldü | Day 2 sağlık/kaynak notu |
| `karantina_kapisi_notu` | 2 / S08 | Ceset notu: "kapı yalnızca yetmişinci günde açılır" | Day 2 sağlık/kaynak notu |
| `sazlikta_kosuldu` | 2 / S08 | Zehirli sazlıkta koşuldu | Day 2 sağlık/kaynak notu |
| `dorn_ucretsiz_gecis` | 2 / S09 | Dorn ücretsiz kayık geçişi verdi | Day 2–3 kaçakçı ağı |
| `kanal_dolasildi` | 2 / S09 | Kara Su Kanalı dolaşıldı | Day 2 sağlık/kaynak notu |
| `kanalda_boguldu` | 2 / S09 | Kanalda boğulma tehlikesi atlatıldı | Day 2 sağlık/kaynak notu |
| `kanalda_el_goruldu` | 2 / S09 | Kanalda gizemli el gönderdi | Day 2 sağlık/kaynak notu |
| `kanalin_gizemli_yardimi` | 2 / S09 | Kanal altından gizemli yardım alındı | Day 2 sağlık/kaynak notu |
| `kayikla_gecildi` | 2 / S09 | Kayıkla karşıya geçildi | Day 2 sağlık/kaynak notu |
| `sapkali_yolcu_soruldu` | 2 / S09 | Kayıktaki şapkalı yolcuya soruldu | Day 2 sağlık/kaynak notu |
| `panzehir_alindi` | 2 / S10 | Bataklık otu panzehiri alındı | Day 2 sağlık/kaynak notu |
| `pazar_atlandi` | 2 / S10 | Kıtlık pazarı atlandı | Day 2 sağlık/kaynak notu |
| `pazar_eti_alindi` | 2 / S10 | Pazardan et alındı | Day 2 sağlık/kaynak notu |
| `pazar_hile_yedi` | 2 / S10 | Pazarda hileli zarla kaybedildi | Day 2 sağlık/kaynak notu |
| `pazar_suyu_alindi` | 2 / S10 | Pazardan süzülmüş su alındı | Day 2 sağlık/kaynak notu |
| `pazar_takasi_yapildi` | 2 / S10 | Kervan sikkeleriyle takas yapıldı | Day 2 sağlık/kaynak notu |
| `pazar_zar_kazandi` | 2 / S10 | Pazarda zar oyunu kazanıldı | Day 2 sağlık/kaynak notu |
| `pazar_zari_gordu` | 2 / S10 | Tezgâhtar Zar'ın çatlak yüzünü gördü | Day 2 sağlık/kaynak notu |
| `kefe_duasi_alindi` | 2 / S11 | Veba Evi rahibesinden Kefe şifa duası alındı | Day 3–7 Kefe/Sevra çizgisi |
| `kefe_izi_bulundu` | 2 / S11 | Rahibeden Kefe izi öğrenildi | Day 3–7 Kefe/Sevra çizgisi |
| `oss_selami_gonderildi` | 2 / S11 | Mezarcı Oss'a selam gönderildi | Day 2 sağlık/kaynak notu |
| `rahibe_minnetli` | 2 / S11 | Veba Evi rahibesinin minneti | Day 2 sağlık/kaynak notu |
| `veba_bulasti` | 2 / S11 | Veba bulaştı | Day 3 hastalık/sağlık |
| `veba_evinden_sir_alindi` | 2 / S11 | Veba Evi'nde sır öğrenildi | Day 3 hastalık/sağlık |
| `veba_evinden_uzak_durdu` | 2 / S11 | Veba Evi'nden uzak durulundu | Day 3 hastalık/sağlık |
| `veba_evine_altin_birakildi` | 2 / S11 | Veba Evi'ne altın bırakıldı | Day 3 hastalık/sağlık |
| `veba_evine_girildi` | 2 / S11 | Veba Evi'ne girildi | Day 3 hastalık/sağlık |
| `ayak_sesine_cevap_verildi` | 2 / S12 | Ayak seslerine cevap verildi | Day 2–7 "kendi sesin" teması |
| `gece_dinlendi` | 2 / S12 | Bataklık gecesinde dinlenildi | Day 2 sağlık/kaynak notu |
| `gece_nobet_tutuldu` | 2 / S12 | Gece nöbet tutuldu | Day 2 sağlık/kaynak notu |
| `karanlikta_beklendi` | 2 / S12 | Gece ateşsiz karanlıkta beklendi | Day 2 sağlık/kaynak notu |
| `kule_anahtari_izi` | 2 / S12 | Avuçta kule anahtarı demir izi | Day 2 sağlık/kaynak notu |
| `ruya_kabusu_gun2` | 2 / S12 | 2. Gün gece kabusu | Day 4–7 final ipuçları |
| `ruya_siluet_gun2` | 2 / S12 | Rüyada çatlak yüzlü kadın göründü | Day 4–7 final ipuçları |
| `dorn_notu_okundu` | 2 / S13 | Dorn'un kapı notu okundu | Day 2–3 kaçakçı ağı |
| `garrik_mektubu_iletildi` | 2 / S13 | Garrik'in kızının haberi kapı nöbetçisine iletildi | Day 3–7 vicdan sonuçları |
| `kuyruga_girildi` | 2 / S13 | Karantina kuyruğuna girildi | Day 2 sağlık/kaynak notu |
| `kuyrukta_dovuldu` | 2 / S13 | Kuyrukta dövüldü | S14 karantina kapısı |
| `kuyrukta_ilerledi` | 2 / S13 | Kuyrukta öne geçildi | S14 karantina kapısı |
| `kuyrukta_tanindi` | 2 / S13 | Kuyrukta tanındı | S14 karantina kapısı |
| `kuyrukta_zari_gordu` | 2 / S13 | Kuyruktakiler Zar'ı gördü | S14 karantina kapısı |
| `son_erzak_alindi` | 2 / S13 | Kapı yolunda son erzak alındı | Day 2 sağlık/kaynak notu |
| `yuna_son_uyarisi` | 2 / S13 | Yuna'nın son uyarısı dinlendi | Day 2–3 rehber |
| `kapi_damgayla_gecildi` | 2 / S14 | Kapıdan karantina damgasıyla geçildi | Day 3 şehir girişi |
| `kapi_garrik_sozuyle_gecildi` | 2 / S14 | Kapıdan Garrik haberiyle geçildi | Day 3 şehir girişi |
| `kapi_gizli_sira_bilindi` | 2 / S14 | Dorn'un gizli sırasıyla geçildi | Day 3 şehir girişi |
| `kapi_kuyrukta_beklendi` | 2 / S14 | Karantina kapısında kuyrukta beklendi | Day 3 şehir girişi |
| `kapi_lagimla_gecildi` | 2 / S14 | Kapıdan lağımla sızıldı | Day 3 şehir girişi |
| `kapi_panzehirle_gecildi` | 2 / S14 | Panzehirle kapıdan geçildi | Day 3 şehir girişi |
| `kapi_pell_muhruyle_gecildi` | 2 / S14 | Pell izniyle kapıdan geçildi | Day 3 şehir girişi |
| `kapi_rusvetle_gecildi` | 2 / S14 | Orwen'e rüşvetle geçildi | Day 3 şehir girişi |
| `kapi_sozle_gecildi` | 2 / S14 | Orwen sözle ikna edildi | Day 3 şehir girişi |
| `kefe_lagim_isareti` | 2 / S14 | Lağımda Kefe işareti ve erzak bulundu | Day 3 sağlık/kaynak notu |
| `lagim_nobetcisi_minneti` | 2 / S14 | Lağım nöbetçisinin minneti | Day 3 sağlık/kaynak notu |
| `lagimda_hastalandi` | 2 / S14 | Lağımda hastalık kapıldı | Day 3 sağlık/kaynak notu |
| `orwen_dikkat_cekti` | 2 / S14 | Yargıç Orwen'in dikkati çekildi | Day 3–4 şehir kapıları |
| `orwen_minnetli` | 2 / S14 | Yargıç Orwen'in minneti | Day 3–4 şehir kapıları |
| `orwen_rusveti_aldi` | 2 / S14 | Orwen rüşvet aldı | Day 3–4 şehir kapıları |
| `orwen_yalani_yakaladi` | 2 / S14 | Orwen yalanı yakaladı | Day 3–4 şehir kapıları |
| `orwen_zari_gordu` | 2 / S14 | Orwen Zar'ı gördü | Day 3–4 şehir kapıları |
| `avlu_atlandi` | 2 / S15 | Kapı ardı avlusunda alışveriş yapılmadı | Day 3 sağlık/kaynak notu |
| `avlu_hasta_temasi` | 2 / S15 | Avluda hastayla temas edildi | Day 3 sağlık/kaynak notu |
| `avluda_dinlendi` | 2 / S15 | Avluda dinlenildi | Day 3 sağlık/kaynak notu |
| `avluda_ekmek_alindi` | 2 / S15 | Karantina ekmeği alındı | Day 3 sağlık/kaynak notu |
| `avluda_su_alindi` | 2 / S15 | Revir suyu alındı | Day 3 sağlık/kaynak notu |
| `dorn_avluda_yardim` | 2 / S15 | Dorn'un adamı avluda erzak verdi | Day 3 sağlık/kaynak notu |
| `hemsire_kefe_bildi` | 2 / S15 | Revir hemşiresi Kefe duasını tanıdı | Day 3 sağlık/kaynak notu |
| `hemsire_minnetli` | 2 / S15 | Revir hemşiresinin minneti | Day 3 sağlık/kaynak notu |
| `merhem_alindi` | 2 / S15 | Yara merhemi alındı | Day 3 sağlık notu |
| `ruya_sapel_kapisi` | 2 / S15 | Rüyada şapel kapısı görüldü | Day 3 sağlık/kaynak notu |
| `veba_tedavi_edildi` | 2 / S15 | Revirde veba tedavisi görüldü | Day 3 hastalık/sağlık |
| `batakciya_dustu` | 2 / S16 | Derin bataklıkta batakçıya düşüldü | Day 3 sağlık/kaynak notu |
| `can_adini_soyledi` | 2 / S16 | Şapel çanı yolcunun adını söyledi | Day 3–7 çan/ses teması |
| `can_ritmi_duyuldu` | 2 / S16 | Çan sesi adım ritmiyle eşleşti | Day 3–7 çan/ses teması |
| `can_sesi_yanilti` | 2 / S16 | Çan sesi yanıltıp çukura çekti | Day 3–7 çan/ses teması |
| `derin_bataklikta_kayboldu` | 2 / S16 | Derin bataklıkta yön kaybedildi | Day 3 sağlık/kaynak notu |
| `derin_bataklikta_matara_icildi` | 2 / S16 | Derin bataklıkta matara suyu içildi | Day 3 sağlık/kaynak notu |
| `fener_sapele_goturdu` | 2 / S16 | Mavi fener şapele götürdü | Day 3 sağlık/kaynak notu |
| `kazik_sirasi_bulundu` | 2 / S16 | Suyun altında kazık sırası bulundu | Day 3 sağlık/kaynak notu |
| `sapel_pinari_bulundu` | 2 / S16 | Şapel yakınında pınar bulundu | Day 3–5 Kefe/Şapel |
| `yuna_gecidinden_yurundu` | 2 / S16 | Yuna'nın eski geçidinden yürünüldü | Day 3 sağlık/kaynak notu |
| `ilse_corbasi_icildi` | 2 / S17 | İlse'nin balık çorbası içildi | Day 3–5 Kefe/Şapel |
| `ilse_dostu` | 2 / S17 | Bekçi İlse'nin güveni kazanıldı | Day 3–5 Kefe/Şapel |
| `ilse_hikayesi_dinlendi` | 2 / S17 | Şapelin geçmişi dinlendi | Day 3–5 Kefe/Şapel |
| `ilse_ikrami` | 2 / S17 | İlse'nin ikramı kabul edildi | Day 3–5 Kefe/Şapel |
| `ilse_kefe_baglantisi` | 2 / S17 | İlse'nin Kefe bağlantısı öğrenildi | Day 3–5 Kefe/Şapel |
| `ilse_sinirlendi` | 2 / S17 | İlse kızdırıldı | Day 3–5 Kefe/Şapel |
| `ilse_sir_verdi` | 2 / S17 | İlse Kefe sırrı verdi | Day 3–5 Kefe/Şapel |
| `sapel_pinari_icildi` | 2 / S17 | Şapel pınarı içildi | Day 3–5 Kefe/Şapel |
| `sapele_zorla_girildi` | 2 / S17 | Şapele pencereden girildi | Day 3–5 Kefe/Şapel |
| `ilse_anahtari_kullanildi` | 2 / S18 | İlse'nin gizli anahtarı kullanıldı | Day 3–5 Kefe/Şapel |
| `kapakla_yaralandi` | 2 / S18 | Şapel kapağıyla yaralanıldı | Day 3 sağlık/kaynak notu |
| `kefe_feneri_alindi` | 2 / S18 | Kefe feneri alındı | Day 3 sağlık/kaynak notu |
| `kule_anahtari_kapagi_acti` | 2 / S18 | Kule anahtarı izi şapel kapağını açtı | Day 3 sağlık/kaynak notu |
| `otuz_altinci_kuyu` | 2 / S18 | Otuz altıncı mum kuyusu Zar'a tepki verdi | Day 5–7 true_story_begins |
| `otuz_altinci_mum_yakildi` | 2 / S18 | Otuz altıncı mum yakıldı | Day 5–7 true_story_begins |
| `sapel_kapagi_acildi` | 2 / S18 | Şapel mahzen kapağı açıldı | Day 3–5 Kefe/Şapel |
| `sapelde_dua_edildi` | 2 / S18 | Şapelde Kefe duası edildi | Day 3–5 Kefe/Şapel |
| `sunak_ezdi` | 2 / S18 | Sunak taşı ayağı ezdi | Day 3 sağlık/kaynak notu |
| `sunakta_erzak_bulundu` | 2 / S18 | Sunakta erzak bulundu | Day 3 sağlık/kaynak notu |
| `sunakta_taze_toz` | 2 / S18 | Otuz altıncı kuyuda taze kemik tozu | Day 3 sağlık/kaynak notu |
| `defter_gozunu_yakti` | 2 / S19 | Kefe defteri gözleri yaktı | Day 5–7 final (yedinci gün) |
| `defter_kapatildi` | 2 / S19 | Defter okunmadan kapatıldı | Day 5–7 final (yedinci gün) |
| `defter_kismen_okundu` | 2 / S19 | Defter yalnızca kısmen okundu | Day 5–7 final (yedinci gün) |
| `defter_okundu` | 2 / S19 | Kefe defteri (35 ad, yedinci gün) okundu | Day 5–7 final (yedinci gün) |
| `gunluk_defter_eslesti` | 2 / S19 | Kule günlüğü Kefe defteriyle eşleşti | Day 3 sağlık/kaynak notu |
| `otuz_altinci_satir_yazildi` | 2 / S19 | Defterin otuz altıncı satırına ad yazıldı | Day 5–7 true_story_begins |
| `sapel_parsomeni_alindi` | 2 / S19 | Mahzenden parşömen alındı | Day 3–5 Kefe/Şapel |
| `sevra_kardesi_sayfasi_bulundu` | 2 / S19 | Sevra'nın kız kardeşinin defter sayfası bulundu | Day 3 sağlık/kaynak notu |
| `son_donen_ipucu` | 2 / S19 | Defterde "son dönen ben değil" ipucu | Day 5–7 true_story_begins |
| `yedinci_gun_kapisi` | 2 / S19 | "Yedinci günde ya kapıyı açar ya kapı olur" ipucu | Day 5–7 final (yedinci gün) |
| `gece_dinlendi_sapelde` | 2 / S20 | Şapel çatı odasında dinlenildi | Day 3 sağlık notu |
| `gece_ilse_corbasi` | 2 / S20 | İlse'den gece çorbası alındı | Day 3 sağlık notu |
| `gece_ilse_ikrami` | 2 / S20 | İlse'nin gece ikramı kabul edildi | Day 3 sağlık notu |
| `gece_kefe_cayi` | 2 / S20 | Kefe şifalı çayı içildi | Day 3 sağlık notu |
| `gece_kul_ruyasi` | 2 / S20 | Kül ışıklarıyla kabus görüldü | Day 3 sağlık notu |
| `gece_nobet_sapelde` | 2 / S20 | Şapelde gece nöbeti tutuldu | Day 3 sağlık notu |
| `ilse_ninnisi` | 2 / S20 | İlse ninni söyledi | Day 3–5 Kefe/Şapel |
| `muritler_gozetlendi` | 2 / S20 | Müritler pencereden gözetlendi | Day 3–7 Kül Müritleri |
| `muritler_hakkinda_bilgi` | 2 / S20 | İlse'den Kül Müritleri hakkında bilgi alındı | Day 3–7 Kül Müritleri |
| `sapel_kacis_yolu_bilindi` | 2 / S20 | Rüyada şapel kaçış yolu öğrenildi | Day 3–5 Kefe/Şapel |
| `kanal_eli_geri_geldi` | 2 / S21 | Kanalın gizemli eli geri geldi | Day 3 sağlık/kaynak notu |
| `kul_damgasi_alindi` | 2 / S21 | Avuçta Kül Müritleri damgası var | Day 3–7 Kül Müritleri |
| `kul_damgasi_yendi` | 2 / S21 | Pusuda yenilip damga alındı | Day 3–7 Kül Müritleri |
| `murit_kemik_parcasi` | 2 / S21 | Vesk bir kemik zar parçası verdi | Day 3–7 Kül Müritleri |
| `muritler_egildi` | 2 / S21 | Müritler zarın önünde eğildi | Day 3–7 Kül Müritleri |
| `muritler_izini_surdu` | 2 / S21 | Müritler izi sürüyor | Day 3–7 Kül Müritleri |
| `muritler_kefe_dusmani` | 2 / S21 | Müritler Kefe'ye düşman | Day 3–7 Kül Müritleri |
| `muritlerle_dovusuldu` | 2 / S21 | Müritlerle dövüşüldü | Day 3–7 Kül Müritleri |
| `pusuda_yenildi` | 2 / S21 | Pusuda yenildi | Day 3 sağlık / Müritler |
| `pusuda_zar_parladi` | 2 / S21 | Pusuda Zar parladı | Day 3 sağlık / Müritler |
| `pusudan_kacildi` | 2 / S21 | Pusudan kaçıldı | Day 3 sağlık / Müritler |
| `sahte_zar_verildi` | 2 / S21 | Müritlere sahte kemik zar verildi | Day 3 sağlık/kaynak notu |
| `sapel_arka_cikis` | 2 / S21 | Şapelin arka çıkışı bulundu | Day 3–5 Kefe/Şapel |
| `sapelde_boguldu` | 2 / S21 | Şapelde boğulma tehlikesi | Day 3–5 Kefe/Şapel |
| `vesk_aldatildi` | 2 / S21 | Vesk sahte zarla aldatıldı | Day 3–7 Kül Müritleri |
| `vesk_ile_konusuldu` | 2 / S21 | Vesk ile konuşuldu | Day 3–7 Kül Müritleri |
| `vesk_sevra_adini_duydu` | 2 / S21 | Vesk Sevra'nın adını duydu | Day 3–7 Kül Müritleri |
| `vesk_zar_sahte_saniyor` | 2 / S21 | Vesk zarın sahte olduğunu sanıyor | Day 3–7 Kül Müritleri |
| `vesk_zari_gordu` | 2 / S21 | Vesk Kader Zarı'nı gördü | Day 3–7 Kül Müritleri |
| `vesk_zari_kapti` | 2 / S21 | Vesk zarı kapıp geri attı | Day 3–7 Kül Müritleri |
| `bataklik_otu_bilgisi` | 2 / S22 | Şifalı bataklık otları öğrenildi | Day 3 sağlık/kaynak notu |
| `ilse_ile_vedalasildi` | 2 / S22 | İlse'yle vedalaşıldı | Day 3–5 Kefe/Şapel |
| `merhem_kullanildi` | 2 / S22 | Yara merhemi kullanıldı | Day 3 sağlık notu |
| `murit_kampi_isareti` | 2 / S22 | Müritlerin kamp izi bulundu | Day 3–7 Kül Müritleri |
| `muritlerin_izi_surdu` | 2 / S22 | Müritlerin izi birkaç adım sürüldü | Day 3–7 Kül Müritleri |
| `pusudan_sonra_hizli_gidildi` | 2 / S22 | Pusudan sonra hızlıca ayrılındı | Day 3 sağlık / Müritler |
| `pusudan_sonra_matara_icildi` | 2 / S22 | Pusudan sonra su içildi | Day 3 sağlık / Müritler |
| `yara_sarildi` | 2 / S22 | Pusu yaraları sarıldı | Day 3 sağlık notu |
| `yara_zehirlendi` | 2 / S22 | Yara zehirlendi | Day 3 sağlık notu |
| `zar_sifasi` | 2 / S22 | Zar yaraları iyileştirdi | Day 3 sağlık/kaynak notu |
| `avci_heybesi_bulundu` | 2 / S12 | Avcının sandığında Deri Heybe bulundu (çanta 6 slot) | Day 3 çanta/ekipman |
| `avci_sandigi_arandi` | 2 / S12 | Avcının eski sandığı arandı | Küçük ekonomi notu |
| `avluda_heybe_alindi` | 2 / S15 | Leşçi kadından Deri Heybe alındı | Day 3 çanta/ekipman |
| `avluda_yelek_alindi` | 2 / S15 | Leşçi kadından Deri Yelek alındı | Day 3 çanta/ekipman |
| `batak_tilsimi_bulundu` | 2 / S18 | Batık Şapel sunağında Bataklık Tılsımı bulundu | Day 3–7 tılsım |
| `dorn_sandigi_soyuldu` | 2 / S04 | Dorn'un kaçak sandığı soyuldu | Day 3 kaçakçı ağı |
| `dorn_yuk_tasidi` | 2 / S04 | Dorn'un kaçak yükü taşındı (dostluk) | Day 3 kaçakçı ağı |
| `kazik_keseleri_bulundu` | 2 / S13 | Kafatası kazıklarının dibinde eski keseler bulundu | Küçük ekonomi notu |
| `muhafiz_yeleki_alindi` | 2 / S08 | Cesetten karantina muhafızı Deri Yeleği alındı | Day 3 çanta/ekipman |
| `murit_ganimeti_toplandi` | 2 / S22 | Pusudan sonra Müritler'in düşürdüğü ganimet toplandı | Day 3 ekonomi notu |
| `murit_tuzagina_dustu` | 2 / S22 | Müritlerin ölü numarası tuzağına düşüldü | Küçük sağlık notu |
| `olu_cebi_arandi` | 2 / S11 | Pazar arka sokağında ölülerin cebi arandı | Day 3 vicdan/ekonomi |
| `pazar_ambar_yakalandi` | 2 / S10 | Pazar ambarını soyarken yakalanıldı | Küçük sağlık notu |
| `pazar_ambari_soyuldu` | 2 / S10 | Kıtlık Pazarı'nın karantina ambarı soyuldu | Day 3 ekonomi notu |
| `sabeden_kilic_alindi` | 2 / S23 | Kervancı Sabe'den Demir Kılıç alındı | Day 3 çanta/ekipman |
| `figur_beklendi` | 3 / S01 | Figürün "üçüncü gün" sözü beklendi | Day 3–7 "kendi yüzün" teması |
| `ikiz_han_izi` | 3 / S01 | İkiz figürün Altın Kadeh Hanı'na girdiği görüldü | Day 3–7 "kendi yüzün" teması |
| `ikiz_izi_goruldu` | 3 / S01 | Şehirde ikiz figürün izi görüldü | Day 3–7 "kendi yüzün" teması |
| `ikiz_pesinde_dikkat_cekti` | 3 / S01 | İkizi ararken dikkat çekildi | Day 3–7 "kendi yüzün" teması |
| `ikiz_sikkesi_alindi` | 3 / S01 | İkizin bıraktığı kemik tozlu terazili sikke alındı | Day 3–7 "kendi yüzün" teması |
| `ilan_parcasi_incelendi` | 3 / S01 | Yırtılan ilan parçası incelendi | Day 3 sağlık/kaynak notu |
| `kapi_lutfu_sehirde` | 3 / S01 | Kapının kendiliğinden açılması şehirde hatırlandı | Day 3 sağlık/kaynak notu |
| `kefe_isaretcisi_sehirde` | 3 / S01 | Şehirde Kefe işaretçisi arandı | Day 3 sağlık/kaynak notu |
| `kul_damgasi_sarildi` | 3 / S01 | Kül damgası bezle sarıldı | Day 3–7 Kül Müritleri |
| `sehre_kalabalikla_girildi` | 3 / S01 | Şehre kalabalıkla girildi | Day 3 sağlık/kaynak notu |
| `sepet_yolu_sehirde` | 3 / S01 | Sepet kapısı arka sokağı kullanıldı | Day 3 sağlık/kaynak notu |
| `ilan_duvarindan_gecildi` | 3 / S02 | Arananlar duvarından olduğu gibi geçildi | Day 3 sağlık/kaynak notu |
| `kul_damgasi_gizlendi_sehirde` | 3 / S02 | Kül damgası şehirde gizlendi | Day 3–7 Kül Müritleri |
| `maske_alindi` | 3 / S02 | Hasta maskesi alındı | Day 3 sağlık/kaynak notu |
| `nobetci_dikkat_cekti` | 3 / S02 | Nöbetçilerin dikkati çekildi | Day 3 sağlık/kaynak notu |
| `nobetciye_damga_gosterildi` | 3 / S02 | Nöbetçiye karantina damgası gösterildi | Day 3 sağlık/kaynak notu |
| `pelerin_alindi` | 3 / S02 | Kapüşonlu pelerin alındı | Day 3 sağlık/kaynak notu |
| `pelerin_calindi` | 3 / S02 | Pelerin çalındı | Day 3 sağlık/kaynak notu |
| `pelerin_calindi_yakalandi` | 3 / S02 | Pelerin çalarken yakalanıldı | Day 3 sağlık/kaynak notu |
| `sabe_indirimi_kullanildi` | 3 / S02 | Sabe indirimi kullanıldı | Day 3 sağlık/kaynak notu |
| `tezgahtar_borclu` | 3 / S02 | Pelerin tezgâhtarı yolcuya borçlu | Day 3 sağlık/kaynak notu |
| `meydan_eti_alindi` | 3 / S03 | Meydan pazarında et alındı | Day 3 sağlık/kaynak notu |
| `meydan_suyu_alindi` | 3 / S03 | Meydan pazarında su alındı | Day 3 sağlık/kaynak notu |
| `meydan_yemegi_alindi` | 3 / S03 | Meydan pazarında sıcak yemek alındı | Day 3 sağlık/kaynak notu |
| `meydanda_garrik_izi_arandi` | 3 / S03 | Meydanda Garrik'in izi arandı | Day 3 sağlık/kaynak notu |
| `pip_birakildi` | 3 / S03 | Pip kovalanmadı | Day 3–7 Pip/yoldaş |
| `pip_borclu` | 3 / S03 | Pip yolcuya iyilik borçlu | Day 3–7 Pip/yoldaş |
| `pip_ipucu_verdi` | 3 / S03 | Pip ipucu verdi | Day 3–7 Pip/yoldaş |
| `pip_kacti` | 3 / S03 | Pip kaçtı | Day 3–7 Pip/yoldaş |
| `pip_tanisildi` | 3 / S03 | Pip ile tanışıldı | Day 3–7 Pip/yoldaş |
| `pip_yakalandi` | 3 / S03 | Pip yakalandı | Day 3–7 Pip/yoldaş |
| `pip_zari_gordu` | 3 / S03 | Pip Zar'ı gördü | Day 3–7 Pip/yoldaş |
| `ikiz_ipucu_alindi` | 3 / S04 | Orlu'dan ikiz figür bilgisi alındı | Day 3–7 "kendi yüzün" teması |
| `murit_sehir_kampi_biliniyor` | 3 / S04 | Müritlerin şehir kampı öğrenildi | Day 3–7 Kül Müritleri |
| `orlu_atlandi` | 3 / S04 | Bilgi simsarı Orlu atlandı | Day 3–4 bilgi ağı |
| `orlu_borcu_var` | 3 / S04 | Orlu'ya borç / bedava bilgi karşılığı hesap kesilecek | Day 3–4 bilgi ağı |
| `orlu_defter_biliyor` | 3 / S04 | Orlu Kefe defterini biliyor | Day 3–4 bilgi ağı |
| `orlu_ikiz_bilgisi` | 3 / S04 | Orlu'dan ikiz figür bilgisi alındı | Day 3–4 bilgi ağı |
| `orlu_lonca_bilgisi` | 3 / S04 | Orlu'dan Lonca bilgisi alındı | Day 3–4 bilgi ağı |
| `orlu_murit_bilgisi` | 3 / S04 | Orlu'dan Müritler bilgisi alındı | Day 3–4 bilgi ağı |
| `orlu_pip_ipucu_dogruladi` | 3 / S04 | Orlu Pip'in ipucunu doğruladı | Day 3–4 bilgi ağı |
| `orlu_sevra_kardesi_bilgisi` | 3 / S04 | Orlu'dan Sevra'nın kız kardeşi bilgisi | Day 3–4 bilgi ağı |
| `orlu_sinirlendi` | 3 / S04 | Orlu kızdırıldı | Day 3–4 bilgi ağı |
| `orlu_yarim_bilgi` | 3 / S04 | Orlu yarım bilgi verdi | Day 3–4 bilgi ağı |
| `han_atlandi` | 3 / S05 | Hana uğranmadı | Day 3 sağlık notu |
| `han_dinlendi` | 3 / S05 | Han'da dinlenildi | Day 3 sağlık notu |
| `han_dorn_indirimi` | 3 / S05 | Dorn indirimiyle han odası alındı | Day 3 sağlık notu |
| `han_golgedeki_adamla_konusuldu` | 3 / S05 | Han'daki gölgeli adamla konuşuldu | Day 3 sağlık notu |
| `han_holunda_soyuldu` | 3 / S05 | Han holunda soyuldu | Day 3 sağlık notu |
| `han_holunda_yatildi` | 3 / S05 | Han holunda yatıldı | Day 3 sağlık notu |
| `han_kedisi` | 3 / S05 | Han kedisi yanına kıvrıldı | Day 3 sağlık notu |
| `han_kefe_misafiri` | 3 / S05 | Han'da Kefe misafiri sayıldı | Day 3 sağlık notu |
| `han_odasi_tutuldu` | 3 / S05 | Han odası tutuldu | Day 3 sağlık notu |
| `ruya_lonca_kapisi` | 3 / S05 | Rüyada lonca kapısı görüldü | Day 3 sağlık/kaynak notu |
| `hancer_alindi` | 3 / S06 | Kıvrık hançer alındı | Day 3 sağlık notu |
| `kader_gozu_tilsimi_alindi` | 3 / S06 | Kader Gözü tılsımı alındı (+1 jeton) | Day 3 sağlık/kaynak notu |
| `panzehir_tilsimi_alindi` | 3 / S06 | Panzehir tılsımı alındı | Day 3 sağlık/kaynak notu |
| `tilsim_carsisi_atlandi` | 3 / S06 | Tılsım çarşısı atlandı | Day 3 sağlık/kaynak notu |
| `zehra_dostu` | 3 / S06 | Zehra'nın güveni | Day 3–7 tılsım/kemik bilgisi |
| `zehra_kefe_feneri_gordu` | 3 / S06 | Zehra Kefe fenerini gördü | Day 3–7 tılsım/kemik bilgisi |
| `zehra_kemik_bilgisi` | 3 / S06 | Zehra kemik zar bilgisi verdi | Day 3–7 tılsım/kemik bilgisi |
| `zehra_murit_kemigi_inceledi` | 3 / S06 | Zehra Müritler kemik parçasını inceledi | Day 3–7 tılsım/kemik bilgisi |
| `zehra_sinirlendi` | 3 / S06 | Zehra kızdırıldı | Day 3–7 tılsım/kemik bilgisi |
| `zehra_tespihi_inceledi` | 3 / S06 | Zehra Sevra'nın tespih parçasını inceledi | Day 3–7 tılsım/kemik bilgisi |
| `zehra_zari_gordu` | 3 / S06 | Zehra Zar'ı gördü | Day 3–7 tılsım/kemik bilgisi |
| `arsiv_kilidinde_yaralandi` | 3 / S14 | Arşiv kilidinde yaralanıldı | Day 3–4 arşiv |
| `arsiv_zarla_acildi` | 3 / S14 | Arşiv ses kilidi zarla açıldı | Day 3–4 arşiv |
| `arsive_anahtar_izle_girildi` | 3 / S14 | Arşive kule anahtarı iziyle girildi | Day 3–4 arşiv |
| `arsive_darya_ile_girildi` | 3 / S14 | Arşive Darya ile girildi | Day 3–4 arşiv |
| `arsive_kefe_isaretiyle_girildi` | 3 / S14 | Arşive Kefe işaretiyle girildi | Day 3–4 arşiv |
| `arsive_kendi_sesinle_girildi` | 3 / S14 | Arşive kendi sesinle girildi | Day 3–4 arşiv |
| `arsive_lonca_muhruyle_girildi` | 3 / S14 | Arşive Vael mührüyle girildi | Day 3–4 arşiv |
| `arsive_marn_ile_girildi` | 3 / S14 | Arşive Marn ile girildi | Day 3–4 arşiv |
| `arsive_muhafizla_pazarlik` | 3 / S14 | Arşiv muhafızlarıyla pazarlık edildi | Day 3–4 arşiv |
| `arsive_pip_ile_girildi` | 3 / S14 | Arşive Pip ile girildi | Day 3–4 arşiv |
| `arsivde_kendi_basina_arandi` | 3 / S15 | Arşivde rehbersiz aranıldı | Day 3–4 arşiv |
| `lenor_anahtari_alindi` | 3 / S15 | Arşivci Lenor anahtarını bıraktı | Day 3–4 arşiv |
| `lenor_atlandi` | 3 / S15 | Arşivci Lenor atlandı | Day 3–4 arşiv |
| `lenor_defter_gordu` | 3 / S15 | Lenor Kefe defterini duydu | Day 3–4 arşiv |
| `lenor_dosya_hazir` | 3 / S15 | Lenor yolcunun dosyasını hazır tutuyordu | Day 3–4 arşiv |
| `lenor_orlu_bagi` | 3 / S15 | Lenor–Orlu bağı | Day 3–4 arşiv |
| `lenor_rehberligi_alindi` | 3 / S15 | Lenor'un arşiv rehberliği alındı | Day 3–4 arşiv |
| `lenor_sinirlendi` | 3 / S15 | Lenor kızdırıldı | Day 3–4 arşiv |
| `lenor_zari_gordu` | 3 / S15 | Lenor Zar'ı gördü | Day 3–4 arşiv |
| `marn_arsiv_yolu` | 3 / S15 | Marn arşiv yolunu hesapladı | Day 4–7 Marn/yoldaş |
| `darya_babasi_dosyasi` | 3 / S16 | Darya'nın babasının dosyası bulundu | Day 4–7 Darya/yoldaş |
| `dosyada_kendi_yazisi` | 3 / S16 | Dosyada yolcunun kendi el yazısı bulundu | Day 4–7 Zar geçmişi / final |
| `dosyada_zehirlendi` | 3 / S16 | Dosyanın zehirli mürekkebiyle zehirlendi | Day 4–7 Zar geçmişi / final |
| `marn_olum_deseni` | 3 / S16 | Marn zar sahiplerinin ölüm desenini buldu | Day 4–7 Marn/yoldaş |
| `pip_sayfa_kopyaladi` | 3 / S16 | Pip dosya sayfalarını kopyaladı | Day 4–7 Pip/yoldaş |
| `sevra_kardesi_dosyasi_bulundu` | 3 / S16 | Sevra'nın kız kardeşinin dosyası bulundu | Day 5–7 final |
| `tas_odunc_notu` | 3 / S16 | "Taş, ödünç alınan şeyi geri ister" notu | Day 4–7 Taş bağlantısı |
| `yedinci_gun_dosyalarla_eslesti` | 3 / S16 | Yedinci gün cümlesi dosyalarla eşleşti | Day 5–7 final |
| `zar_hata_dongusu` | 3 / S16 | Zar sahiplerinin hata döngüsü çözüldü | Day 4–7 Zar geçmişi / final |
| `zar_sahipleri_kismen_okundu` | 3 / S16 | Zar sahipleri dosyası kısmen okundu | Day 4–7 Zar geçmişi / final |
| `zar_sahipleri_okundu` | 3 / S16 | Zar sahipleri dosyası okundu | Day 4–7 Zar geçmişi / final |
| `zar_sahipleri_okunmadi` | 3 / S16 | Zar sahipleri dosyasına dokunulmadı | Day 4–7 Zar geçmişi / final |
| `hamal_ustabasi_tanidi` | 3 / S03 | Meydan hamal ustabaşısı yolcuyu tanıdı | Day 4 şehir ağı |
| `hamallik_kazasi` | 3 / S03 | Meydanda hamallık yaparken yaralanıldı | Küçük sağlık notu |
| `hamallik_yapildi` | 3 / S03 | Meydanda hamallık yapıldı | Day 3 ekonomi notu |
| `ysolde_ot_toplandi` | 3 / S24 | Ysolde için orman kıyısında şifa otu toplandı | Day 4 Fısıltı Korusu |
| `zehra_celik_kilic_alindi` | 3 / S06 | Zehra'dan Çelik Kısa Kılıç alındı | Day 4–7 ekipman |
| `zehra_gumus_tilsim_alindi` | 3 / S06 | Zehra'dan Gümüş Tılsım alındı | Day 4–7 ekipman |
| `zehra_kasif_cantasi_alindi` | 3 / S06 | Zehra'dan Kaşif Sırt Çantası alındı | Day 4–7 ekipman |
| `zehra_kul_pelerini_alindi` | 3 / S06 | Zehra'dan Kül Pelerini alındı | Day 4–7 ekipman |
| `zehra_maymuncuk_alindi` | 3 / S06 | Zehra'dan Maymuncuk Yadigârı alındı | Day 4–7 ekipman |
| `mahzen_tuzagi_cozuldu` | 3 / S17 | Mahzen tuzağı çözüldü | Day 3–4 mahzen |
| `mahzen_tuzaginda_darya_kurtardi` | 3 / S17 | Mahzen tuzağında Darya kurtardı | Day 3–4 mahzen |
| `mahzen_tuzaginda_marn_kurtardi` | 3 / S17 | Mahzen tuzağında Marn kurtardı | Day 3–4 mahzen |
| `mahzen_tuzaginda_muhurle_gecildi` | 3 / S17 | Mahzen tuzağından Vael mührüyle geçildi | Day 3–4 mahzen |
| `mahzen_tuzaginda_pip_kurtardi` | 3 / S17 | Mahzen tuzağında Pip kurtardı | Day 3–4 mahzen |
| `mahzen_tuzaginda_yaralandi` | 3 / S17 | Mahzen tuzağında yaralanıldı | Day 3–4 mahzen |
| `mahzen_tuzagindan_arsive_kacildi` | 3 / S17 | Mahzen tuzağından arşive geri kaçıldı | Day 3–4 mahzen |
| `mahzen_zar_gecirdi` | 3 / S17 | Mahzen plakaları zarla yolcuyu geçirdi | Day 3–4 mahzen |
| `muhafiz_yenildi` | 3 / S17 | Mahzen muhafızı yenildi | Day 4 sağlık/kaynak notu |
| `muhafiz_zar_gordu` | 3 / S17 | Mahzen muhafızı Zar'ı gördü | Day 4 sağlık/kaynak notu |
| `muhafizlarla_dovusuldu` | 3 / S17 | Mahzen muhafızlarıyla dövüşüldü | Day 4 sağlık/kaynak notu |
| `pip_harita_caldi` | 3 / S18 | Pip Vael'in haritasını çaldı | Day 4–7 Pip/yoldaş |
| `vael_darya_tehdit_edildi` | 3 / S18 | Vael Darya'nın bıçağıyla tehdit edildi | Day 4–5 Lonca entrikası |
| `vael_himaye_sozu` | 3 / S18 | Vael himaye sözünü hatırladı | Day 4–5 Lonca entrikası |
| `vael_ihanet_etti` | 3 / S18 | Vael yolcuya ihanet etti | Day 4–5 Lonca entrikası |
| `vael_santaj_edildi` | 3 / S18 | Vael Müritler defteriyle şantaj edildi | Day 4–5 Lonca entrikası |
| `vael_teklifi_reddedildi` | 3 / S18 | Vael'in tünel teklifi reddedildi | Day 4–5 Lonca entrikası |
| `vael_tunel_haritasi_alindi` | 3 / S18 | Vael'in tünel haritası alındı | Day 4–5 Lonca entrikası |
| `vael_vesk_ile_pazarlik` | 3 / S18 | Vael Vesk ile pazarlık bilgisini kullandı | Day 4–5 Lonca entrikası |
| `vael_zardan_korktu` | 3 / S18 | Vael zardan korktu | Day 4–5 Lonca entrikası |
| `alevler_yarildi` | 3 / S19 | Alevler zarın önünde yarıldı | Day 4 sağlık/kaynak notu |
| `baskinda_darya_korudu` | 3 / S19 | Baskında Darya korudu | Day 4 sağlık/kaynak notu |
| `baskinda_marn_desen_cozdu` | 3 / S19 | Baskında Marn müritlerin desenini çözdü | Day 4 sağlık/kaynak notu |
| `baskinda_pip_yol_gosterdi` | 3 / S19 | Baskında Pip çatı yolu gösterdi | Day 4 sağlık/kaynak notu |
| `muritler_tereddut_etti` | 3 / S19 | Müritler kül damgası karşısında tereddüt etti | Day 4–7 Kül Müritleri |
| `vesk_aldatilmis_hatirlatildi` | 3 / S19 | Vesk'e sahte zar aldatması hatırlatıldı | Day 4–7 Kül Müritleri |
| `vesk_duraksadi` | 3 / S19 | Vesk duraksadı | Day 4–7 Kül Müritleri |
| `vesk_ile_dovusuldu` | 3 / S19 | Vesk ile dövüşüldü | Day 4–7 Kül Müritleri |
| `vesk_ile_konusuldu_sehirde` | 3 / S19 | Şehirde Vesk ile konuşuldu | Day 4–7 Kül Müritleri |
| `vesk_sasirdi` | 3 / S19 | Vesk şaşırdı | Day 4–7 Kül Müritleri |
| `vesk_yaraladi` | 3 / S19 | Vesk yolcuyu yaraladı | Day 4–7 Kül Müritleri |
| `vesk_zar_onunde_egildi` | 3 / S19 | Vesk zarın önünde eğildi | Day 4–7 Kül Müritleri |
| `yangin_icinden_gecildi` | 3 / S19 | Yangının içinden geçildi | Day 4 sağlık/kaynak notu |
| `yangin_kirisi_yaraladi` | 3 / S19 | Yangın kirişi yaraladı | Day 4 sağlık/kaynak notu |
| `yangindan_kacildi` | 3 / S19 | Yangından kaçıldı | Day 4 sağlık/kaynak notu |
| `aile_kurtarildi` | 3 / S20 | Yanan sokakta aile kurtarıldı | Day 4 sağlık/kaynak notu |
| `aile_kurtarildi_agir_bedel` | 3 / S20 | Aile kurtarıldı ama ağır yaralanıldı | Day 4 sağlık/kaynak notu |
| `cesme_berraklasti` | 3 / S20 | Çeşme suyu berraklaştı (zar etkisi) | Day 4 sağlık/kaynak notu |
| `cocugun_kemik_parcasi` | 3 / S20 | Kurtarılan çocuk kemik zar parçası verdi | Day 4 sağlık/kaynak notu |
| `kadinin_ekmegi` | 3 / S20 | Kurtarılan kadın ekmek verdi | Day 4 sağlık/kaynak notu |
| `sokakta_darya_tuttu` | 3 / S20 | Yanan sokakta Darya müritleri tuttu | Day 4 sağlık/kaynak notu |
| `sokakta_marn_rota_cizdi` | 3 / S20 | Yanan sokakta Marn rota çizdi | Day 4 sağlık/kaynak notu |
| `sokakta_pelerinle_kayboldu` | 3 / S20 | Yanan sokakta pelerinle kaybolundu | Day 4 sağlık/kaynak notu |
| `sokakta_pip_catilardan_gecti` | 3 / S20 | Yanan sokakta Pip çatılardan geçirdi | Day 4 sağlık/kaynak notu |
| `yanan_sokakta_matara_icildi` | 3 / S20 | Yanan sokakta matara suyu içildi | Day 4 sağlık/kaynak notu |
| `yanan_sokakta_su_icildi` | 3 / S20 | Yanan sokakta çeşmeden su içildi | Day 4 sağlık/kaynak notu |
| `yanan_sokaktan_kosuldu` | 3 / S20 | Yanan sokaklardan koşuldu | Day 4 sağlık/kaynak notu |
| `bram_dorn_baglantisi` | 3 / S21 | Bram–Dorn kaçakçı bağı | Day 3–4 kaçakçı ağı |
| `bram_dostu` | 3 / S21 | Tünel Kaçakçısı Bram'ın güveni | Day 3–4 kaçakçı ağı |
| `bram_harita_indirimi` | 3 / S21 | Vael haritasıyla Bram indirimi | Day 3–4 kaçakçı ağı |
| `bram_orlu_borcu` | 3 / S21 | Orlu'nun borcu Bram'a yazıldı | Day 3–4 kaçakçı ağı |
| `bram_sinirlendi` | 3 / S21 | Bram kızdırıldı | Day 3–4 kaçakçı ağı |
| `bram_zari_gordu` | 3 / S21 | Bram Zar'ı gördü | Day 3–4 kaçakçı ağı |
| `darya_bram_anlasmasi` | 3 / S21 | Darya Bram ile anlaştı | Day 4–7 Darya/yoldaş |
| `marn_bram_haritasi` | 3 / S21 | Marn Bram'ın haritasındaki hatayı buldu | Day 4–7 Marn/yoldaş |
| `pip_kafes_acti` | 3 / S21 | Pip kanalizasyon kafesini açtı | Day 4–7 Pip/yoldaş |
| `tunel_ucreti_odendi` | 3 / S21 | Tünel geçiş ücreti ödendi/geçildi | Day 3–4 kaçakçı ağı |
| `tunele_zorla_girildi` | 3 / S21 | Tünele zorla girildi | Day 3–4 kaçakçı ağı |
| `bram_ikrami` | 3 / S22 | Bram ücretsiz erzak verdi | Day 3–4 kaçakçı ağı |
| `mesale_alindi` | 3 / S22 | Tünel meşalesi alındı | Day 4 sağlık/kaynak notu |
| `tunel_kefe_muhru` | 3 / S22 | Tünel sandığında Kefe mührü bulundu | Day 3–4 kaçakçı ağı |
| `tunel_sandigi_acildi` | 3 / S22 | Tünel sandığı açıldı | Day 3–4 kaçakçı ağı |
| `tunel_sandigi_tuzagi` | 3 / S22 | Tünel sandığının tuzağına düşüldü | Day 3–4 kaçakçı ağı |
| `tunelde_alisveris_yapilmadi` | 3 / S22 | Tünelde alışveriş yapılmadı | Day 3–4 kaçakçı ağı |
| `tunelde_balik_alindi` | 3 / S22 | Tünelde balık alındı | Day 3–4 kaçakçı ağı |
| `tunelde_panzehir_alindi` | 3 / S22 | Tünelde panzehir alındı | Day 3–4 kaçakçı ağı |
| `tunelde_su_alindi` | 3 / S22 | Tünelde su tulumu alındı | Day 3–4 kaçakçı ağı |
| `darya_babasinin_hikayesi` | 3 / S23 | Darya babasının hikâyesini anlattı | Day 4–7 Darya/yoldaş |
| `marn_olasiliklari_dinlendi` | 3 / S23 | Marn'ın olasılıkları dinlendi | Day 4–7 Marn/yoldaş |
| `pip_gecmisi_dinlendi` | 3 / S23 | Pip'in geçmişi dinlendi | Day 4–7 Pip/yoldaş |
| `ruya_orman_figuru` | 3 / S23 | Rüyada figür ormanı işaret etti | Day 4 sağlık/kaynak notu |
| `tunel_kefe_muhru_incelendi` | 3 / S23 | Tünel Kefe mührü incelendi | Day 3–4 kaçakçı ağı |
| `tunelde_dinlenildi` | 3 / S23 | Tünelin kuru odasında dinlenildi | Day 3–4 kaçakçı ağı |
| `tunelde_kabus` | 3 / S23 | Tünelde kabus görüldü | Day 3–4 kaçakçı ağı |
| `tunelde_nobet_tutuldu` | 3 / S23 | Tünelde nöbet tutuldu | Day 3–4 kaçakçı ağı |
| `tunelde_pisirilmis_balik` | 3 / S23 | Tünelde balık pişirilip yendi | Day 3–4 kaçakçı ağı |
| `tunelde_su_icildi` | 3 / S23 | Tünelde su içildi | Day 3–4 kaçakçı ağı |
| `fisilti_tilsimi_alindi` | 3 / S24 | Fısıltı tılsımı alındı | Day 4 Fısıltı Korusu |
| `orman_kenarina_hazirliksiz_gidildi` | 3 / S24 | Orman kıyısına hazırlıksız gidildi | Day 4 Fısıltı Korusu |
| `ormana_mesaleyle_yaklasildi` | 3 / S24 | Ormana meşaleyle yaklaşıldı | Day 4 Fısıltı Korusu |
| `ormanda_su_alindi` | 3 / S24 | Ysolde'den su alındı | Day 4 Fısıltı Korusu |
| `sifa_otu_alindi` | 3 / S24 | Şifa otu alındı | Day 4 sağlık/kaynak notu |
| `ysolde_defter_bilgisi` | 3 / S24 | Ysolde'den "ormanın kıyısında" bilgisi alındı | Day 4 Fısıltı Korusu |
| `ysolde_dostu` | 3 / S24 | Ot Toplayıcı Ysolde'nin güveni | Day 4 Fısıltı Korusu |
| `ysolde_ilse_baglantisi` | 3 / S24 | Ysolde–İlse bağlantısı | Day 4 Fısıltı Korusu |
| `ysolde_kefe_bildi` | 3 / S24 | Ysolde Kefe'yi tanıdı | Day 4 Fısıltı Korusu |
| `ysolde_sinirlendi` | 3 / S24 | Ysolde kızdırıldı | Day 4 Fısıltı Korusu |
| `ysolde_zari_gordu` | 3 / S24 | Ysolde Zar'ı gördü | Day 4 Fısıltı Korusu |
| `dorduncu_gun_yazisi` | 3 / S25 | Kazıkta "Dördüncü Gün" yazısı çıktı | Day 4–7 Taş/kazık bedeli |
| `figur_ormanda_goruldu` | 3 / S25 | İkiz figür ormanın kıyısında görüldü | Day 3–7 "kendi yüzün" teması |
| `fisilti_korumasi` | 3 / S25 | Fısıltı tılsımı korumasıyla ormana girildi | Day 4 Fısıltı Korusu |
| `kazik_eridi` | 3 / S25 | Otuz altıncı kazık eridi | Day 4–7 Taş/kazık bedeli |
| `koru_siniri_darya_adi` | 3 / S25 | Kazığa "Darya" adı yazıldı | Day 4 Fısıltı Korusu |
| `koru_siniri_dogrudan_girildi` | 3 / S25 | Koruya doğrudan girildi | Day 4 Fısıltı Korusu |
| `koru_siniri_figuru_bekledi` | 3 / S25 | Koru sınırında figürün ayak sesi beklendi | Day 4 Fısıltı Korusu |
| `koru_siniri_kefe_isaretiyle` | 3 / S25 | Kazığa Kefe işareti bastırıldı | Day 4 Fısıltı Korusu |
| `koru_siniri_kendi_adi` | 3 / S25 | Kazığa yolcunun kendi adı yazıldı | Day 4 Fısıltı Korusu |
| `koru_siniri_marn_adi` | 3 / S25 | Kazığa "Marn" adı yazıldı | Day 4 Fısıltı Korusu |
| `koru_siniri_pip_adi` | 3 / S25 | Kazığa "Pip" adı yazıldı | Day 4 Fısıltı Korusu |
| `koru_siniri_tilsimla` | 3 / S25 | Fısıltı tılsımıyla kazık incelendi | Day 4 Fısıltı Korusu |
| `koru_siniri_zar_birakildi` | 3 / S25 | Kader Gözü tılsımı kazığa bırakıldı | Day 4 Fısıltı Korusu |
| `orman_bedeli_yoldas` | 3 / S25 | Orman bedeli olarak yoldaşın adı kazındı | Day 4 Fısıltı Korusu |
| `orman_seni_yaraladi` | 3 / S25 | Orman kazığa dokunanı yaraladı | Day 4 Fısıltı Korusu |
| `zar_kaziga_birakildi` | 3 / S25 | Kader Gözü tılsımı otuz altıncı kazığa bırakıldı | Day 4–7 Zar geçmişi / final |
| `harc_pulu_kullanildi` | 3 / S01 | Giriş harcı pulu gösterilip Arananlar Duvarı atlandı | S03 |
| `yolcu_kagidi_alindi` | 3 / S01 | Resmî yolcu kâğıdı hatırlandı | S02 `c02_yolcu_kagidi` |
| `zar_soylentisi_yayildi` | 3 / S01 | Zarı kapıda gösterdiğin söylentisi yayıldı | Day 3–4 gerilim |
| `yuz_bezle_ortuldu` | 3 / S01 | Yüz bezle örtülü girildi | Day 3–4 kimlik |
| `figur_izi_arandi` | 3 / S01 | Sur figürünün izi kalabalıkta arandı | Day 4 ikiz izi |
| `kalabalikta_gozlemlendi` | 3 / S01 | Sıradan yolcu olarak girildi, gözetlendi | Day 3 notu |
| `arka_sokaktan_gecildi` | 3 / S01 | Sepet kapısı arka sokağı seçildi; Arananlar Duvarı atlandı | S02b |
| `arka_sokaktan_cikildi` | 3 / S02B | Arka sokaktan Altın Meydan'a çıkıldı | Day 3 notu |
| `yan_gecit_kullanildi` | 3 / S12–S13 | Hizmetkâr yan geçidi seçildi; mahzen kapısı atlandı | S14b |
| `yan_gecitten_arsive_girildi` | 3 / S14B | Yan kapıdan arşive girildi | Day 4 arşiv anıları |
| `lenor_arsiv_gecidi` | 3 / S15 | Lenor arşivin gizli kuyu yolunu anlattı | S17 `c17_lenor_gecidi` |
| `lenor_gecidi_kullanildi` | 3 / S17 | Arşiv kuyu yoluyla mahzen tuzağı atlandı | Day 4 Lenor |
| `harita_kestirmesi_kullanildi` | 3 / S19 | Vael'in haritasıyla servis merdiveninden kaçıldı (S20 atlandı) | S21 |
| `cati_kacisi_yapildi` | 3 / S20B | Pip ile çatılardan kaçıldı | Day 4 Pip |
| `tuzak_kacisi_yapildi` | 3 / S20C | Marn ile Müritlerin tuzak ağından kaçıldı | Day 4 Marn |
| `bram_tunel_sifresi` | 3 / S22 | Bram kuru oda şifresini söyledi | S22 `c22_sifre_kullan` |
| `tunel_sifresi_kullanildi` | 3 / S22 | Kuru oda erzak köşesi şifreyle açıldı | S23 |
| `lenor_tayini_alindi` | 3 / S15 | Lenor sohbet sırasında arşiv tayınını (incir, ekmek) paylaştı | Day 3 tokluk dengesi |
| `tunelde_tayin_yenildi` | 3 / S23 | Kuru odadaki unutulmuş kervan tayını yenildi | Day 3 tokluk dengesi |
| `zehra_kader_dislisi_alindi` | 3 / S06 | Zehra'dan Kader Dişlisi alındı (+2 Kader Jetonu, 50 altın) | Day 3 büyük harcama |
| `darya_dorn_isareti` | 3 / S07 | Dorn işaretiyle yeraltına girildi | Day 3–7 Darya/yoldaş |
| `darya_hikayesi_dinlendi` | 3 / S07 | Darya'nın hikâyesi dinlendi | Day 3–7 Darya/yoldaş |
| `darya_ilgi` | 3 / S07 | Darya yolcuyla ilgilendi | Day 3–7 Darya/yoldaş |
| `darya_orlu_ismi` | 3 / S07 | Orlu'nun adıyla yeraltına girildi | Day 3–7 Darya/yoldaş |
| `darya_sabe_notu` | 3 / S07 | Sabe notuyla yeraltına girildi | Day 3–7 Darya/yoldaş |
| `darya_sinirlendi` | 3 / S07 | Darya kızdırıldı | Day 3–7 Darya/yoldaş |
| `darya_zari_gordu` | 3 / S07 | Darya Zar'ı gördü (babası da zar taşırdı) | Day 3–7 Darya/yoldaş |
| `yeralti_girildi` | 3 / S07 | Yeraltı Kader Masaları'na girildi | Day 3 sağlık/kaynak notu |
| `yeralti_kapisi_atlandi` | 3 / S07 | Yeraltı kapısı atlandı | Day 3 sağlık/kaynak notu |
| `marn_borcu_odendi` | 3 / S08 | Marn'ın kumar borcu ödendi | Day 3–7 Marn/yoldaş |
| `marn_defter_hesabi` | 3 / S08 | Marn Kefe defterinin 35 adını hesapladı | Day 3–7 Marn/yoldaş |
| `marn_hesabi_dinlendi` | 3 / S08 | Marn'ın olasılık hesapları dinlendi | Day 3–7 Marn/yoldaş |
| `marn_tanisildi` | 3 / S08 | Marn ile tanışıldı | Day 3–7 Marn/yoldaş |
| `masa_catladi` | 3 / S08 | Kader Masası'nın taşı çatladı | Day 3 kumar/ekonomi |
| `masa_izlendi` | 3 / S08 | Kader Masası izlendi | Day 3 kumar/ekonomi |
| `masada_agir_kayip` | 3 / S08 | Kader Masası'nda ağır kayıp | Day 3 kumar/ekonomi |
| `masada_ates_gecesi` | 3 / S08 | Kader Masası'nda ateşli gece (çok yüksek/düşük sonuç) | Day 3 kumar/ekonomi |
| `masada_hile_suphesi` | 3 / S08 | Masada hile şüphesi | Day 3 kumar/ekonomi |
| `masada_kaybedildi` | 3 / S08 | Kader Masası'nda kaybedildi | Day 3 kumar/ekonomi |
| `masada_kazanildi` | 3 / S08 | Kader Masası'nda kazanıldı | Day 3 kumar/ekonomi |
| `tas_masa_secti` | 3 / S08 | Taş Masa yolcuyu seçti | Day 3–7 Taş bağlantısı |
| `zar_masada_oynadi` | 3 / S08 | Kader Zarı masada oynandı | Day 3 kumar/ekonomi |
| `kul_damgasi_yendi_sehirde` | 3 / S09 | Şehirde Müritlere yenilip damga tazelendi | Day 3–7 Kül Müritleri |
| `murit_hanceri_alindi` | 3 / S09 | Mürit hançeri alındı | Day 3–7 Kül Müritleri |
| `pip_kurtardi` | 3 / S09 | Pip yolcuyu kurtardı | Day 3–7 Pip/yoldaş |
| `sokak_erzagi_bulundu` | 3 / S09 | Sokakta saklı erzak bulundu | Day 3 sağlık/kaynak notu |
| `sokakta_hancer_cekildi` | 3 / S09 | Sokakta hançer çekildi | Day 3 sağlık/kaynak notu |
| `sokakta_kefe_yardimi` | 3 / S09 | Sokakta Kefe işaretçisi yardım etti | Day 3 sağlık/kaynak notu |
| `sokakta_kovalandi` | 3 / S09 | Sokakta kovalandı | Day 3 sağlık/kaynak notu |
| `sokakta_muritlerle_dovusuldu` | 3 / S09 | Sokakta Müritlerle dövüşüldü | Day 3 sağlık/kaynak notu |
| `sokakta_pelerinle_gecildi` | 3 / S09 | Sokakta pelerinle geçildi | Day 3 sağlık/kaynak notu |
| `sokakta_sakin_yurundu` | 3 / S09 | Sokakta sakin yürünüldü | Day 3 sağlık/kaynak notu |
| `sokakta_zar_parladi` | 3 / S09 | Sokakta Zar parladı | Day 3 sağlık/kaynak notu |
| `darya_ucretsiz` | 3 / S10 | Darya ücretsiz yoldaş oldu | Day 3–7 Darya/yoldaş |
| `marn_ucretsiz` | 3 / S10 | Marn borç karşılığı yoldaş oldu | Day 3–7 Marn/yoldaş |
| `pip_ucretsiz` | 3 / S10 | Pip borç karşılığı yoldaş oldu | Day 3–7 Pip/yoldaş |
| `yalniz_yolcu` | 3 / S10 | Yolcu yoldaşsız devam ediyor | Day 3 sağlık/kaynak notu |
| `yoldas_darya` | 3 / S10 | YOLDAŞ: Darya yanında | Day 3–7 YOLDAŞ sistemi |
| `yoldas_marn` | 3 / S10 | YOLDAŞ: Marn yanında | Day 3–7 YOLDAŞ sistemi |
| `yoldas_pip` | 3 / S10 | YOLDAŞ: Pip yanında | Day 3–7 YOLDAŞ sistemi |
| `yoldas_secildi` | 3 / S10 | Bir yoldaş seçildi | Day 3–7 YOLDAŞ sistemi |
| `yoldas_secilmedi` | 3 / S10 | Yoldaş seçilmedi | Day 3–7 YOLDAŞ sistemi |
| `birinci_yazisi_okundu` | 3 / S11 | Lonca duvarındaki "Birinci" yazısı okundu | Day 3 sağlık/kaynak notu |
| `lonca_anlasmasi` | 3 / S11 | Lonca Kethüdası Vael ile anlaşıldı | Day 3–5 Lonca entrikası |
| `lonca_himayesi` | 3 / S11 | Lonca himayesi altına girildi | Day 3–5 Lonca entrikası |
| `lonca_reddedildi` | 3 / S11 | Lonca teklifi reddedildi | Day 3–5 Lonca entrikası |
| `marn_vael_hesabi` | 3 / S11 | Marn Vael'in sözlerini olasılıkla ölçtü | Day 3–7 Marn/yoldaş |
| `pip_vael_cebini_yokladi` | 3 / S11 | Pip Vael'in cebini yokladı | Day 3–7 Pip/yoldaş |
| `vael_darya_ile_tanisti` | 3 / S11 | Vael, Darya ile tanıştırıldı | Day 3–5 Lonca entrikası |
| `vael_dikkat_cekti` | 3 / S11 | Vael'in dikkati çekildi | Day 3–5 Lonca entrikası |
| `vael_ipucu_verdi` | 3 / S11 | Vael ipucu verdi | Day 3–5 Lonca entrikası |
| `vael_murit_kampi_kozu` | 3 / S11 | Vael'e karşı Müritler kampı koz yapıldı | Day 3–5 Lonca entrikası |
| `vael_resim_sorusu` | 3 / S11 | Vael'e duvardaki resim sorusu soruldu | Day 3–5 Lonca entrikası |
| `vael_sinirlendi` | 3 / S11 | Vael kızdırıldı | Day 3–5 Lonca entrikası |
| `vael_vesk_bilgisi` | 3 / S11 | Vael'e Vesk bilgisi verildi | Day 3–5 Lonca entrikası |
| `vael_yalan_suphesi` | 3 / S11 | Vael'in sözlerinde yalan şüphesi | Day 3–5 Lonca entrikası |
| `vael_zari_gordu` | 3 / S11 | Vael Zar'ı gördü | Day 3–5 Lonca entrikası |
| `ambar_kesesi_bulundu` | 3 / S12 | Ambarda gizli altın kesesi bulundu | Day 3 lonca/ambar |
| `ambarda_darya_oyaladi` | 3 / S12 | Darya ambar muhafızlarını oyaladı | Day 3 lonca/ambar |
| `ambarda_dikkat_cekti` | 3 / S12 | Ambarda dikkat çekildi | Day 3 lonca/ambar |
| `ambarda_marn_kayit_okudu` | 3 / S12 | Marn ambar kayıtlarını okudu | Day 3 lonca/ambar |
| `ambarda_pip_kilit_acti` | 3 / S12 | Pip ambar kasalarını açtı | Day 3 lonca/ambar |
| `ambarda_su_icildi` | 3 / S12 | Ambarda matara suyu içildi | Day 3 lonca/ambar |
| `ambarda_yakalandi` | 3 / S12 | Ambarda yakalanıp yaralanıldı | Day 3 lonca/ambar |
| `ambardan_erzak_calindi` | 3 / S12 | Lonca ambarından erzak çalındı | Day 3 lonca/ambar |
| `ambardan_geri_cekildi` | 3 / S12 | Ambardan hiçbir şeye dokunmadan çekildi | Day 3 lonca/ambar |
| `lonca_dikkat_cekti` | 3 / S12 | Loncanın dikkati çekildi | Day 3–5 Lonca entrikası |
| `murit_ambar_isareti` | 3 / S12 | Müritlerin ambara terazi işareti çizdiği görüldü | Day 3–7 Kül Müritleri |
| `murit_defteri_bulundu` | 3 / S12 | Müritlerin sipariş defteri (Vael mührü) bulundu | Day 3–7 Kül Müritleri |
| `murit_vael_muhafizlara_ihbar` | 3 / S12 | Müritler Vael'in muhafızlarına ihbar edildi | Day 3–7 Kül Müritleri |
| `vael_murit_baglantisi` | 3 / S12 | Vael–Kül Müritleri bağlantısı bulundu | Day 3–5 Lonca entrikası |
| `mahzen_gecidinde_erzak` | 3 / S13 | Mahzen yan geçidinde erzak bulundu | Day 3 S14 mahzen |
| `mahzen_kefe_isareti` | 3 / S13 | Mahzen yan geçidinde Kefe işareti bulundu | Day 3 S14 mahzen |
| `mahzen_son_erzak_alindi` | 3 / S13 | Mahzen girişinde son erzak alındı | Day 3 S14 mahzen |
| `mahzene_darya_ile_inildi` | 3 / S13 | Mahzene Darya ile inildi | Day 3 S14 mahzen |
| `mahzene_dogrudan_inildi` | 3 / S13 | Mahzene doğrudan inildi | Day 3 S14 mahzen |
| `mahzene_lonca_muhruyle_inildi` | 3 / S13 | Mahzene Vael'in mührüyle inildi | Day 3 S14 mahzen |
| `mahzene_marn_ile_inildi` | 3 / S13 | Mahzene Marn ile inildi | Day 3 S14 mahzen |
| `mahzene_pip_ile_inildi` | 3 / S13 | Mahzene Pip ile inildi | Day 3 S14 mahzen |
| `mahzene_yan_gecitle_inildi` | 3 / S13 | Mahzene yan geçitle inildi | Day 3 S14 mahzen |
| `mahzene_yaralandi` | 3 / S13 | Mahzene inerken yaralanıldı | Day 3 S14 mahzen |
| `kervan_atlandi` | 2 / S23 | Sabe'nin tezgâhı atlandı | Day 3 ticaret |
| `kervanla_gidildi` | 2 / S23 | Kervan arabasıyla gidildi | Day 3 ticaret |
| `sabe_dostu` | 2 / S23 | Kervancı Sabe'nin güveni | Day 3 ticaret |
| `sabe_pazarligi` | 2 / S23 | Sabe ile pazarlık yapıldı | Day 3 ticaret |
| `sabe_sinirlendi` | 2 / S23 | Sabe kızdırıldı | Day 3 ticaret |
| `sabe_takasi_yapildi` | 2 / S23 | Sabe ile takas yapıldı | Day 3 ticaret |
| `sabe_zari_gordu` | 2 / S23 | Sabe Zar'ı gördü | Day 3 ticaret |
| `sabeden_et_alindi` | 2 / S23 | Sabe'den et alındı | Day 3 ticaret |
| `sabeden_su_alindi` | 2 / S23 | Sabe'den su alındı | Day 3 ticaret |
| `arabaci_ikrami` | 2 / S24 | Arabacı su ve ekmek ikram etti | Day 3 sağlık/kaynak notu |
| `garrik_hatirasi_gosterildi` | 2 / S24 | Garrik'in kızının hatırası nöbetçiye gösterildi | Day 3 sağlık/kaynak notu |
| `kul_izi_gizlendi` | 2 / S24 | Kül izi yüzle birlikte gizlendi | Day 3–7 Kül Müritleri |
| `kuyu_basinda_su_bulundu` | 2 / S24 | Yol kuyusunda temiz su bulundu | Day 3 sağlık/kaynak notu |
| `kuyu_basinda_yaralandi` | 2 / S24 | Yol kuyusunda yaralanıldı | Day 3 sağlık/kaynak notu |
| `sepet_kapisi_bilgisi` | 2 / S24 | Şehrin gizli sepet kapısı öğrenildi | Day 3 şehir girişi |
| `sur_kapisi_bilgisi` | 2 / S24 | Sur kapısı nöbet düzeni öğrenildi | Day 3 şehir girişi |
| `sur_nobetcisi_kefe` | 2 / S24 | Sur nöbetçilerinden biri Kefe sempatizanı | Day 3 şehir girişi |
| `surda_taniniyor` | 2 / S24 | Tüccarlar kül izinden tanıdı | Day 3 şehir girişi |
| `surlara_kalabalikla_yurundu` | 2 / S24 | Sura kalabalıkla yürünüldü | Day 3 şehir girişi |
| `yuna_sozu_hatirlandi` | 2 / S24 | Yuna'nın Kefe geçit sözü hatırlandı | Day 3 sağlık/kaynak notu |
| `figur_kapiyi_gosterdi` | 2 / S25 | Sur üstündeki figür kapıyı gösterdi | Day 3–7 "kendi yüzün" teması |
| `figur_konustu` | 2 / S25 | Sur üstündeki figür konuştu | Day 3–7 "kendi yüzün" teması |
| `figur_vaadi` | 2 / S25 | Figür "üçüncü günde buluşuruz" dedi | Day 3–7 "kendi yüzün" teması |
| `ilan_muhru_okundu` | 2 / S25 | İlan mührü (Vesk'in kardeşi) okundu | Day 3 aranan yolcu |
| `ilan_yandi` | 2 / S25 | İlan avuçta yandı | Day 3 aranan yolcu |
| `ilan_yirtildi` | 2 / S25 | Arama ilanı yırtıldı | Day 3 aranan yolcu |
| `kapi_kendiliginden_acildi` | 2 / S25 | Sur kapısı kendiliğinden açıldı | Day 3 şehir girişi |
| `kapida_beklendi` | 2 / S25 | Sur kapısında beklendi | Day 3 şehir girişi |
| `kapidan_damgayla_gecildi` | 2 / S25 | Sur kapısından damgayla geçildi | Day 3 şehir girişi |
| `kapidan_kefe_nobetcisiyle_gecildi` | 2 / S25 | Kefe sempatizanı nöbetçiyle geçildi | Day 3 şehir girişi |
| `kapidan_kul_damgasiyla_gecildi` | 2 / S25 | Kül damgasını gizlemeden sura girildi | Day 3 şehir girişi |
| `kapidan_ucretle_gecildi` | 2 / S25 | Giriş harcıyla sura girildi | Day 3 şehir girişi |
| `sepet_kapisindan_girildi` | 2 / S25 | Sepet kapısından şehre girildi | Day 3 şehir girişi |
| `yuna_pell_bilgisi` | 2 / S06 | Yuna, Pell'in karısı Esra'yı anlattı | S07 `c07_yuna_bilgisi` |
| `pell_esra_selami` | 2 / S07 | Pell'e karısından selam iletildi | Pell'in minneti |
| `yuna_kestirmesi_kullanildi` | 2 / S07B | Pell'in barikatı atlanıp Yuna'nın kestirmesi geçildi | Day 3 Yuna/bataklık anıları |
| `gomulu_koy_bulundu` | 2 / S07B | Batık çan kulesinin sakladıkları bulundu | Lore, Day 4+ |
| `dorn_lagim_bilgisi` | 2 / S09 | Dorn lağım kapağının tarifini verdi | S14 `c14_lagim_bilen` |
| `orwen_atlandi` | 2 / S14B | Orwen'in tartısı lağımdan atlandı | Day 3 kapı kayıtları |
| `ilse_sapel_sirri` | 2 / S17 | İlse şapelin arka su yolunu anlattı | S21 `c21_ilse_cikisi` |
| `sapel_arka_cikisindan_cikildi` | 2 / S21B | Şapelin arka çıkışından kervan yoluna çıkıldı | Day 3 Müritler izi |
| `giris_figur` | 2 / S25 | Şehre sur figürüne seslenerek yaklaşıldı | Day 3 girişi |
| `giris_ilan` | 2 / S25 | İlan yırtılıp yüz bezle örtülerek girildi | Day 3 girişi |
| `giris_zar` | 2 / S25 | Sur nöbetçisine zar gösterilerek girildi | Day 3 girişi |
| `giris_damga` | 2 / S25 | Karantina damgasıyla resmî giriş | Day 3 girişi |
| `giris_sur` | 2 / S25 | Kefe sempatizanı nöbetçiyle girildi | Day 3 girişi |
| `giris_sepet` | 2 / S25 | Sepet kapısından gizlice girildi | Day 3 girişi |
| `giris_ucret` | 2 / S25 | Giriş harcı ödenerek girildi | Day 3 girişi |
| `giris_kul_damgasi` | 2 / S25 | Kül terazisiyle gizlenmeden girildi | Day 3 girişi |
| `giris_bekle` | 2 / S25 | Kalabalıkla sıra beklenerek girildi | Day 3 girişi |
| `surda_kovalandi` | 2 / S25 | Surda kovalandı | Day 3 şehir girişi |
| `surda_yakalandi` | 2 / S25 | Surda yakalanıp dövüldü | Day 3 şehir girişi |
| `surda_yuzumle_karsilasildi` | 2 / S25 | Sur üstündeki figür (yolcunun yüzü) görüldü | Day 3 şehir girişi |
| `surda_zar_ifsa_edildi` | 2 / S25 | Zar sur nöbetçisine ifşa edildi | Day 3 şehir girişi |
| `arsiv_haritasi_alindi` | 4 / S16 | Konvoyun Son Gecesi: Halvard'ın haritasını al ve cebine koy. | Day 4–7 |
| `bekci_adi_okundu` | 4 / S20 | Kemik Kökleri: Köklerin üstündeki adı okuyorsun: bir yolcunun, çok önceki bir otuz alt… | Day 4–7 |
| `bekci_agir_yara` | 4 / S20 | Kemik Kökleri: Bekçi'nin dalı seni yere seriyor; kemikler çatırdıyor, nefesin kesiliyo… | Day 4–7 |
| `bekci_atlatildi` | 4 / S20 | Kemik Kökleri: Köklerin arasından sessizce kayıyorsun; Bekçi seni görmüyor. | Day 4–7 |
| `bekci_duraksadi` | 4 / S20 | Kemik Kökleri: Çizgilerin bir döngü olduğunu anlıyorsun; Bekçi bir an duraklıyor. | Day 4–7 |
| `bekci_geri_cekildi` | 4 / S20 | Kemik Kökleri: Köklerin yarısını biçiyorsun; Bekçi geri çekiliyor, yolu açıyor. | Day 4–7 |
| `bekci_goremedi` | 4 / S20 | Kemik Kökleri: Gölgelerin içinde adım adım ilerliyorsun; Bekçi bir an dönüp bakıyor, s… | Day 4–7 |
| `bekci_saygi_gosterdi` | 4 / S20 | Kemik Kökleri: Düğümün içinde kemik bir kalp titriyor; kılıcının ucu ona hafifçe dokun… | Day 4–7 |
| `bekci_yenildi` | 4 / S20 | Kemik Kökleri: Kılıcın gövdenin ortasındaki düğümü yarıyor; Bekçi yere yığılıyor. | Day 4–7 |
| `dag_battaniyesi_alindi` | 4 / S25 | Dağ Geçidi Yolu: Yırtık battaniyeyi omuzlarına dolayıp ilerle. | Day 4–7 |
| `dag_kaynagi_bulundu` | 4 / S25 | Dağ Geçidi Yolu: Kayanın dibinde taze bir kaynak buluyorsun; bol su, bol soğuk. | Day 4–7 |
| `darya_affedildi` | 4 / S19 | Eski Birlik: Kılıcının korumaya döndüğünü hatırlat; yanında durduğunu söyle. | Day 4–7 |
| `darya_ayrildi` | 4 / S19 | Eski Birlik: Yaptığının hesabını sormadan yolu paylaşamayacağını söyle. | Day 4–7 |
| `darya_hikayesi_dinlendi_koru` | 4 / S19 | Eski Birlik: Sessizce dinle; konuşmasını kesme. | Day 4–7 |
| `darya_yargilandi` | 4 / S19 | Eski Birlik: Yaptığının hesabını sormadan yolu paylaşamayacağını söyle. | Day 4–7 |
| `dorduncu_gun_tamamlandi` | 4 / S26 | Dağ Geçidi Kampı: Ateşin başında sırtını kayaya yasla ve uyu. | Day 4–7 |
| `elden_dostu` | 4 / S03 | Kör Ozan Elden: Matarandaki suyu ona uzat. | Day 4–7 |
| `elden_koru_sirri` | 4 / S03 | Kör Ozan Elden: Ormanın neden bu kadar çok fısıldadığını sor. | Day 4–7 |
| `elden_liste_dogruladi` | 4 / S23 | Elden'in Veda Şarkısı: Elden'e Sevra'nın kız kardeşini sor: o, Taş'ın otuz altısı içinde yedinci kurban; 36. yüz kahramanın kanından olan kadının (Mira). | Day 4–7 |
| `elden_maske_gordu` | 4 / S03 | Kör Ozan Elden: Taş Maske'yi çıkarıp önüne tut. | Day 4–7 |
| `elden_mira_son_bilgi` | 4 / S23 | Elden'in Veda Şarkısı: Mira hakkında bildiği son şeyi sor. | Day 4–7 |
| `elden_mira_sorusu` | 4 / S03 | Kör Ozan Elden: Burada çatlak yüzlü bir kadının geçip geçmediğini sor. | Day 4–7 |
| `fisilti_koru_berrak` | 4 / S01 | Fısıldayan Ağaçlar: Fısıltı Tılsımı'nı avucunda sıkıca tut. | Day 4–7 |
| `gaddar_secim_koru` | 4 / S13 | Konvoya Baskın: Kendi güvenliğini düşün; konvoyu kendi yoluna bırak. | Day 4–7 |
| `halvard_liste_dogruladi` | 4 / S15 | Yaşlı Taş Ustası: Sevra'nın kız kardeşinin dosyasını Halvard'a göster. | Day 4–7 |
| `halvard_mira_gordu` | 4 / S15 | Yaşlı Taş Ustası: Halvard'a çatlak yüzlü bir kadını görüp görmediğini sor. | Day 4–7 |
| `halvard_patikasi_kullanildi` | 4 / S17 | Spor Bataklığı: Halvard'ın gösterdiği ince patikayı tut. | Day 4–7 |
| `harita_kestirmesi_koru` | 4 / S17 | Spor Bataklığı: Mira'nın haritasındaki kestirmeyi izle. | Day 4–7 |
| `hesper_alarm_verdi` | 4 / S13 | Konvoya Baskın: Nöbetçinin kılıcı koluna iniyor, ikinci mürit göğsüne yumruk atıyor. Ye… | Day 4–7 |
| `hesper_dinlendi` | 4 / S12 | Konvoy Kampı: Komutanın emirlerini ağaçların ardından dinle. | Day 4–7 |
| `hesper_fark_etmedi` | 4 / S13 | Konvoya Baskın: Kilitlerin hepsini açıp anahtar halkasını Hesper'in kemerine geri takıy… | Day 4–7 |
| `hesper_geri_cekildi` | 4 / S13 | Konvoya Baskın: Kılıcın üçüncü savuruşta düşmanı deviriyor; Hesper yenilgiyi kabul edip… | Day 4–7 |
| `hesper_suphe_duydu` | 4 / S13 | Konvoya Baskın: Nöbetçiler birbirine karışıyor; Hesper bile kılıcını bırakıyor: 'Bu emi… | Day 4–7 |
| `kendi_cesedi_gorulmus` | 4 / S17 | Spor Bataklığı: Cesedin zırhındaki altı çentiği incele. | Day 4–7 |
| `kok_ozu_alindi` | 4 / S21 | Kökün Bedeli: Yeşil damarın içindeki özü şişeye topla. | Day 4–7 |
| `kok_siginagindan_cikildi` | 4 / S10 | Kurbanlar Listesi: Mağaradan çık ve patikaya dön. | Day 4–7 |
| `kok_suyu_icildi` | 4 / S08 | Kök Geçidi: Köklerin arasından sızan suyu avuçla. | Day 4–7 |
| `konvoy_ates_basi` | 4 / S16 | Konvoyun Son Gecesi: Ateşin başında bir süre sessizce otur. | Day 4–7 |
| `konvoy_baskini_agir_yara` | 4 / S13 | Konvoya Baskın: Nöbetçinin kılıcı koluna iniyor, ikinci mürit göğsüne yumruk atıyor. Ye… | Day 4–7 |
| `konvoy_baskini_temiz` | 4 / S13 | Konvoya Baskın: İki nöbetçiyi sessizce yere seriyorsun; kalanlar uyanmadan zincirler kı… | Day 4–7 |
| `konvoy_baskini_yarim` | 4 / S13 | Konvoya Baskın: Nöbetçilerden birini deviriyorsun, ama sesler kampı uyandırıyor. Tutsak… | Day 4–7 |
| `konvoy_birakildi` | 4 / S13 | Konvoya Baskın: Kendi güvenliğini düşün; konvoyu kendi yoluna bırak. | Day 4–7 |
| `konvoy_erzagi_paylasildi` | 4 / S14 | Zincirlerin Ardı: Kuru etini çocuğa ve yaşlılara paylaştır. | Day 4–7 |
| `konvoy_gecesi_bitti` | 4 / S16 | Konvoyun Son Gecesi: Halvard'ın haritasını al ve cebine koy. | Day 4–7 |
| `konvoy_gozetlendi` | 4 / S11 | Konvoyun İzi: Ağaçların arasından konvoyu uzaktan say. | Day 4–7 |
| `konvoy_kilit_temiz` | 4 / S13 | Konvoya Baskın: Zincirler sessizce çözülüyor; tutsaklar ormanın içine kayıp gidiyor. | Day 4–7 |
| `konvoy_kilit_yakalandi` | 4 / S13 | Konvoya Baskın: Bir zincir şakırdıyor; nöbetçi başını çeviriyor. Kaçarken sırtına bir o… | Day 4–7 |
| `konvoy_kilit_yarim` | 4 / S13 | Konvoya Baskın: İki tutsağı kurtarıyorsun, ama üçüncü zincir inatla direniyor; geri çek… | Day 4–7 |
| `konvoy_maymuncukla_acildi` | 4 / S13 | Konvoya Baskın: Maymuncuk Yadigârı'yla zincirleri açmaya koyul. | Day 4–7 |
| `konvoy_yaralilari_sarildi` | 4 / S14 | Zincirlerin Ardı: Yaralıları sar ve su dağıt. | Day 4–7 |
| `konvoy_yaralisi_kurtarildi` | 4 / S12 | Konvoy Kampı: Yaşlı taş ustasının kirli sargısına gizlice panzehir tutuştur. | Day 4–7 |
| `konvoya_el_koyuldu` | 4 / S13 | Konvoya Baskın: Lonca Mührü'nü komutana göster ve tutsakların Lonca'ya borçlu olduğunu… | Day 4–7 |
| `koru_cember_cozuldu` | 4 / S02 | Sönmüş Kamp: Çizgiler gözünün önünde yerini buluyor: bu bir uyarı değil, bir sayım.… | Day 4–7 |
| `koru_cember_haritasi` | 4 / S02 | Sönmüş Kamp: Çember bir harita: otuz altı çizgi, otuz altı geri dönüş. En derin kesi… | Day 4–7 |
| `koru_cift_iz` | 4 / S05 | Ölü Meşe: Eğilip iki çift izi birbirine karşılaştır. | Day 4–7 |
| `koru_darya_sesi` | 4 / S01 | Fısıldayan Ağaçlar: Darya'ya bak; çenesindeki izin gerildiğini fark et. | Day 4–7 |
| `koru_dongu_ipucu` | 4 / S02 | Sönmüş Kamp: Çemberin her çizgisinin bir kararı temsil ettiğini fark ediyorsun: kazı… | Day 4–7 |
| `koru_geriye_bakildi` | 4 / S22 | Koru Biter: Çıktığın ormana son kez dön ve bak. | Day 4–7 |
| `koru_kok_hafizasi` | 4 / S21 | Kökün Bedeli: Köklerin hafızasını bir an dinle. | Day 4–7 |
| `koru_kul_karistirildi` | 4 / S02 | Sönmüş Kamp: Sönmüş ateşin külünü sopayla karıştır. | Day 4–7 |
| `koru_marn_sesi` | 4 / S01 | Fısıldayan Ağaçlar: Marn'ın defterini sıkı sıkı tuttuğunu gör; ne duyduğunu sor. | Day 4–7 |
| `koru_pip_sesi` | 4 / S01 | Fısıldayan Ağaçlar: Pip'in omuzlarının kasıldığını gör; ona doğru eğil. | Day 4–7 |
| `koru_yazi_eslesti` | 4 / S02 | Sönmüş Kamp: Kule Günlüğü'nü çıkar ve satırı kendi yazınla karşılaştır. | Day 4–7 |
| `kurbanlar_listesi_okundu` | 4 / S10 | Kurbanlar Listesi: Kutudan çıkan listeyi baştan sona oku. | Day 4–7 |
| `kutu_acildi` | 4 / S09 | Kilitli Kutu: Maymuncuk Yadigârı'yla kilidin dişlerini yokla. | Day 4–7 |
| `kutu_birakildi` | 4 / S09 | Kilitli Kutu: Sandığı olduğu gibi bırak. | Day 4–7 |
| `kutu_kese_bulundu` | 4 / S09 | Kilitli Kutu: Kilit sanki seni bekliyormuş gibi kendiliğinden çözülüyor. İçeride bir… | Day 4–7 |
| `kutu_maymuncukla_acildi` | 4 / S09 | Kilitli Kutu: Maymuncuk Yadigârı'yla kilidin dişlerini yokla. | Day 4–7 |
| `kutu_yaralandi` | 4 / S09 | Kilitli Kutu: Kilit açılırken pimin ucu avucunu deliyor; sandığın içinden küf ve kâğı… | Day 4–7 |
| `lonca_konvoy_muhru_kullanildi` | 4 / S13 | Konvoya Baskın: Lonca Mührü'nü komutana göster ve tutsakların Lonca'ya borçlu olduğunu… | Day 4–7 |
| `manastir_devriyesi_gozetlendi` | 4 / S24 | Manastırın Gölgesi: Devriyenin hareketlerini gizlenerek takip et. | Day 4–7 |
| `manastira_hazirlandi` | 4 / S26 | Dağ Geçidi Kampı: Manastır için çantanı toparla ve nöbeti başında geçir. | Day 4–7 |
| `marn_ayrildi` | 4 / S19 | Raporlar: Yollarınızı burada ayırın. | Day 4–7 |
| `marn_defteri_okundu` | 4 / S19 | Raporlar: Defterdeki bilgilerin neye yaradığını sor. | Day 4–7 |
| `marn_guvenildi` | 4 / S19 | Raporlar: Raporları yakmasını iste; ona güvendiğini söyle. | Day 4–7 |
| `merhamet_6` | 4 / S12 | Konvoy Kampı: Yaşlı taş ustasının kirli sargısına gizlice panzehir tutuştur. | Day 4–7 |
| `mira_gunluk_eslesti` | 4 / S06 | Mira'nın Eşyaları: Kule Günlüğü'nün son sayfasını çıkarıp çizimle karşılaştır. | Day 4–7 |
| `mira_haritasi_incelendi` | 4 / S06 | Mira'nın Eşyaları: Yarım haritaya yaklaşıp çizgileri takip et. | Day 4–7 |
| `mira_koru_notu` | 4 / S07 | Suret: Taş Maske'yi Mira'nın yüzüne tut. | Day 4–7 |
| `mira_notu_okundu` | 4 / S08 | Kök Geçidi: Notu bir kez daha, yavaşça oku. | Day 4–7 |
| `mira_tulumu_bulundu` | 4 / S25 | Dağ Geçidi Yolu: Kaynağın üstündeki taşın altında bir iz buluyorsun: Mira'nın bıraktığı… | Day 4–7 |
| `mira_yarasi_goruldu` | 4 / S06 | Mira'nın Eşyaları: Yaprak yatağın yanındaki kanlı beze dokun. | Day 4–7 |
| `pip_affedildi` | 4 / S19 | Çalıntı: Keseni al, ama onu kovmaktan vazgeç. | Day 4–7 |
| `pip_borcu_kapandi` | 4 / S19 | Çalıntı: Borcunun on beş altınını ver ve hırsızlığı unut. | Day 4–7 |
| `pip_guven` | 4 / S19 | Çalıntı: Borcunun on beş altınını ver ve hırsızlığı unut. | Day 4–7 |
| `pip_kardesi_sorusu` | 4 / S19 | Çalıntı: Kız kardeşinin durumunu ayrıntılı sor. | Day 4–7 |
| `pip_kovuldu` | 4 / S19 | Çalıntı: Güveni yitirdin; defol de. | Day 4–7 |
| `rota_kok_siginagi` | 4 / S04 | Hafızanın Ayrımı: Kök Sığınağı'na inen geçide gir. | Day 4–7 |
| `rota_konvoy` | 4 / S04 | Hafızanın Ayrımı: Zincir ve tekerlek izlerini takip et. | Day 4–7 |
| `sanri_asildi` | 4 / S07 | Suret: Taş Maske'yi Mira'nın yüzüne tut. | Day 4–7 |
| `sevra_kardes_gercegi` | 4 / S10 | Kurbanlar Listesi: Kutudan çıkan listeyi baştan sona oku. | Day 4–7 |
| `spor_bezle_gecildi` | 4 / S17 | Spor Bataklığı: Matarandaki suyla bir bezi ıslat ve yüzüne bağla. | Day 4–7 |
| `spor_yolu_isaretlendi` | 4 / S17 | Spor Bataklığı: Sporların arasında gizli bir yol buluyorsun: toprak sert, hava temiz. B… | Day 4–7 |
| `sporlardan_zehirlendi` | 4 / S17 | Spor Bataklığı: Ciğerlerin yanıyor, dizlerin çözülüyor; yere kapanıp sürünerek geçiyors… | Day 4–7 |
| `yalniz_run_okudu` | 4 / S19 | Yalnız Gece: Rünlerle sesin kaynağını oku. | Day 4–7 |
| `yalniz_ses_dinlendi` | 4 / S19 | Yalnız Gece: Sesi baştan sona dinle. | Day 4–7 |
| `yalniz_sinav_gecti` | 4 / S19 | Yalnız Gece: Sese cevap ver: bu sefer yürüyeceğini söyle. | Day 4–7 |
| `yoldas_bag_guclu` | 4 / S19 | Eski Birlik: Kılıcının korumaya döndüğünü hatırlat; yanında durduğunu söyle. | Day 4–7 |
| `yoldas_ikilemi_atlandi` | 4 / S18 | Gece Konuşması: Yoldaşını rahatsız etme; geceyi nöbetle geçir. | Day 4–7 |
| `yoldas_ipten_aldi` | 4 / S20 | Kemik Kökleri: Yoldaşının sana uzattığı ipe tutun. | Day 4–7 |
| `yoldas_kaybedildi` | 4 / S19 | Eski Birlik: Yaptığının hesabını sormadan yolu paylaşamayacağını söyle. | Day 4–7 |
| `zar_nabiz_atiyor` | 4 / S26 | Dağ Geçidi Kampı: Zar'ın nabzına kulak ver; kimin ritmini tuttuğunu anlamaya çalış. | Day 4–7 |
| `zar_sanriya_uzatildi` | 4 / S07 | Suret: Sözler kafanda yankılanıyor, her biri farklı bir sesle. Dizlerinin bağı… | Day 4–7 |
| `arsiv_anahtari_alindi` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk'in uzattığı Arşiv anahtarını al. | Day 5–7 |
| `arsiv_fisiltisi` | 5 / S12 | Arşiv'e İniş: Kapak açılırken içeriden soğuk bir rüzgâr çıkıyor; rüzgârın içinde 'yed… | Day 5–7 |
| `arsiv_gercegi_cozuldu` | 5 / S16 | İlk Mühür Odası: Parşömen ve rünleri birleştirip levhayı çöz. | Day 5–7 |
| `arsiv_gercegi_kismi` | 5 / S16 | İlk Mühür Odası: Levhanın yarısını anlıyorsun: kafes, yolcu, anahtar. | Day 5–7 |
| `arsiv_runlari_okundu` | 5 / S14 | Tablet Salonu: Rünleri dikkatle oku. | Day 5–7 |
| `arsiv_sifresi_alindi` | 5 / S11 | Sevra Müttefiktir: Sevra'dan Arşiv şifresini al. | Day 5–7 |
| `arsive_anahtarla_inildi` | 5 / S12 | Arşiv'e İniş: Vesk'in anahtarını yuvaya sok. | Day 5–7 |
| `arsive_kilit_acildi` | 5 / S12 | Arşiv'e İniş: Maymuncuk Yadigârı'yla kapağın dişlilerini çöz. | Day 5–7 |
| `arsive_sifreyle_inildi` | 5 / S12 | Arşiv'e İniş: Sevra'dan aldığın şifreyi kapağa gir. | Day 5–7 |
| `baca_gizli_gecis` | 5 / S03 | Kemik Ocağı Bacası: Bacanın ağzında tek bir mürit uyuyor; yanından kimsenin duymadan geçiyo… | Day 5–7 |
| `baca_yanigi` | 5 / S03 | Kemik Ocağı Bacası: Elin kayıyor; kor bir kemiğin üstüne düşüp yanarak yukarı çıkabiliyorsu… | Day 5–7 |
| `besinci_gun_tamamlandi` | 5 / S25 | Beşinci Gün Sonu: Ateşin başında uyu. | Day 5–7 |
| `dagar_cantasi_alindi` | 5 / S01 | Kül Yamacı: Kaşif Sırt Çantası'nı satın al. | Day 5–7 |
| `dagar_dinlendi` | 5 / S01 | Kül Yamacı: Dağar'a Manastır'ı sor. | Day 5–7 |
| `dagar_kilici_alindi` | 5 / S01 | Kül Yamacı: Demir Kılıç'ı satın al. | Day 5–7 |
| `defter_yazildi` | 5 / S25 | Beşinci Gün Sonu: Gün boyu öğrendiklerini kendi defterine yaz. | Day 5–7 |
| `giris_baca` | 5 / S02 | Manastırın Üç Kapısı: Kemik ocağının bacalarına tırman. | Day 5–7 |
| `giris_hacilar` | 5 / S02 | Manastırın Üç Kapısı: Hacıların arasına karışıp kapıya yürü. | Day 5–7 |
| `giris_sarnic` | 5 / S02 | Manastırın Üç Kapısı: Yamacın dibindeki sarnıç ızgarasına in. | Day 5–7 |
| `hac_yakalandi` | 5 / S04 | Hacılar Kapısı: Nöbetçi bileğini kavrıyor: 'Bu kadar temiz bir hacı yok.' Kaçarken omzu… | Day 5–7 |
| `hacilarla_girildi` | 5 / S04 | Hacılar Kapısı: Sevra'nın kemik tespih parçasını nöbetçiye göster. | Day 5–7 |
| `ilk_muhur_birakildi` | 5 / S16 | İlk Mühür Odası: Levhaya dokunmadan odadan çık. | Day 5–7 |
| `ilk_muhur_cozuldu` | 5 / S16 | İlk Mühür Odası: Parşömen ve rünleri birleştirip levhayı çöz. | Day 5–7 |
| `ilk_muhur_kapisi_bulundu` | 5 / S15 | Heykel Odası: Heykellerin arkasındaki duvarı ara. | Day 5–7 |
| `kacista_agir_yara` | 5 / S20 | Küller İçinde Kaçış: Üç mürit birden çullanıyor; kaçarken kılıç sırtını yırtıyor. | Day 5–7 |
| `kacista_murit_yardim_etti` | 5 / S20 | Küller İçinde Kaçış: Duman içinde bir mürit seni tanıyor ve kendi pelerinini sana atıyor; mü… | Day 5–7 |
| `kacista_muritler_yol_acti` | 5 / S20 | Küller İçinde Kaçış: Kılıcın bir mürit zincirini kesiyor; tutsak müritler bir anda sana yol… | Day 5–7 |
| `kopru_nehri_ici` | 5 / S24 | Kırık Köprü Yamacı: Nehirden su doldur. | Day 5–7 |
| `loncali_kilik` | 5 / S04 | Hacılar Kapısı: Lonca Mührü'nü göster ve tüccar kılığında gir. | Day 5–7 |
| `manastir_alarm_erken` | 5 / S10 | Sevra'yla Yüzleşme: Sevra çığlık atıp alarm çalıyor; avlu müritleri koşuyor. | Day 5–7 |
| `manastir_disinda_dinlenildi` | 5 / S23 | Manastırın Dışı: Soluklanmak için bir kaya çıkıntısına otur. | Day 5–7 |
| `manastir_girisleri_incelendi` | 5 / S02 | Manastırın Üç Kapısı: Girişleri tek tek, uzaktan incele. | Day 5–7 |
| `manastirdan_kacildi` | 5 / S22 | Sevra'nın Kapısı: Kapıyı kendin kır. | Day 5–7 |
| `marn_tabletleri_okudu` | 5 / S14 | Tablet Salonu: Marn'dan tabletleri okumasını iste. | Day 5–7 |
| `merhamet_7` | 5 / S07 | Revir: Ateşli çocuğun yanına panzehir bırak. | Day 5–7 |
| `merhamet_8` | 5 / S07 | Revir: Şifa Merhemi'ni yaralı bir mürit için ver. | Day 5–7 |
| `mira_arsiv_notu` | 5 / S18 | Mira'nın Mesajı: Notu bir kez daha, yavaşça oku. | Day 5–7 |
| `parsomen_tabletle_eslesti` | 5 / S14 | Tablet Salonu: Şapel Parşömeni'ni tabletlerle eşleştir. | Day 5–7 |
| `sarnic_kilit_acildi` | 5 / S05 | Eski Su Sarnıcı: Maymuncuk Yadigârı'yla kilidi aç. | Day 5–7 |
| `sarnic_muhurle_girildi` | 5 / S05 | Eski Su Sarnıcı: Tünel Kefe Mührü'nü kilidin yuvasına bastır. | Day 5–7 |
| `sarnic_tulumu_bulundu` | 5 / S05 | Eski Su Sarnıcı: Izgara menteşesinde değil, sapında çürümüş; yan taraftan devrilip yol v… | Day 5–7 |
| `sarnic_yaralandi` | 5 / S05 | Eski Su Sarnıcı: Izgara düşüyor; bir demir çubuk kolunu yarıyor. | Day 5–7 |
| `sevra_ayni_kemik_manastir` | 5 / S10 | Sevra'yla Yüzleşme: Sevra zarın kemiğiyle tespihinin aynı olduğunu görüyor. Titreyen elleri… | Day 5–7 |
| `sevra_dusman` | 5 / S10 | Sevra'yla Yüzleşme: Sevra çığlık atıp alarm çalıyor; avlu müritleri koşuyor. | Day 5–7 |
| `sevra_fedakarlik` | 5 / S22 | Sevra'nın Kapısı: Sevra'nın açtığı kapıdan geç. | Day 5–7 |
| `sevra_guvensiz_manastir` | 5 / S10 | Sevra'yla Yüzleşme: Sevra bir an sarsılıyor ama toparlanıyor: 'Taş'ın hükmü aşılmaz.' | Day 5–7 |
| `sevra_hancer_manastir` | 5 / S11 | Sevra'nın Krizi: Tespihin ucu yanağını yırtıyor; kaçarken kapıyı omuzluyorsun. | Day 5–7 |
| `sevra_kapiyi_tuttu` | 5 / S22 | Sevra'nın Kapısı: Sevra'nın açtığı kapıdan geç. | Day 5–7 |
| `sevra_kirildi` | 5 / S11 | Sevra'nın Krizi: Kılıç tespihin ipini kesiyor; taneler yere dağılıyor. Sevra diz çöküp t… | Day 5–7 |
| `sevra_muttefik` | 5 / S10 | Sevra'yla Yüzleşme: Sevra'ya kız kardeşinin listede yazıldığını söyle. | Day 5–7 |
| `sevra_sessiz_dinlendi` | 5 / S10 | Sevra'yla Yüzleşme: Sessizce dinle; ne söylediğine bak. | Day 5–7 |
| `sevra_suphe_azaldi` | 5 / S10 | Sevra'yla Yüzleşme: Sevra zarı uzun uzun inceliyor, tek kelime etmeden tespihini bırakıyor. | Day 5–7 |
| `sevra_tereddut` | 5 / S11 | Sevra'nın Krizi: Sevra geri çekiliyor; gözlerinde bir tereddüt. | Day 5–7 |
| `sevra_yuzlesme_gecti` | 5 / S10 | Sevra'yla Yüzleşme: Sevra'ya kız kardeşinin listede yazıldığını söyle. | Day 5–7 |
| `tamsin_dinlendi` | 5 / S06 | Manastır Avlusu: Tamsin'e Manastır'ın içini sor. | Day 5–7 |
| `tespihle_girildi` | 5 / S04 | Hacılar Kapısı: Sevra'nın kemik tespih parçasını nöbetçiye göster. | Day 5–7 |
| `vael_ihanet_manastir` | 5 / S17 | Vael'in Mührü: Mührü avucunda kır. | Day 5–7 |
| `vael_muhru_alindi` | 5 / S17 | Vael'in Mührü: Mührü al; Vael'e vermek üzere sakla. | Day 5–7 |
| `vael_muhru_kirildi` | 5 / S17 | Vael'in Mührü: Mührü avucunda kır. | Day 5–7 |
| `vesk_savas_manastir` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk'e kılıç çek; hesaplaşma vaktidir. | Day 5–7 |
| `vesk_yardim_etti` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk'in uzattığı Arşiv anahtarını al. | Day 5–7 |
| `yelda_dostu` | 5 / S07 | Revir: Ateşli çocuğun yanına panzehir bırak. | Day 5–7 |
| `altinci_gun_tamamlandi` | 6 / S22 | Altıncı Gün Sonu: Mira'ya hazır olduğunu söyle. | Day 6–7 |
| `barikat_asildi` | 6 / S10 | Barikatı Savunmak: Müritler çekiliyor, halk ilerliyor. | Day 6–7 |
| `firtina_yaralandi` | 6 / S13 | Fırtına: Bir zincir kopuyor; düşerken diğerini yakalıyorsun, kolun çıkıyor. | Day 6–7 |
| `gaddar_secim_vael` | 6 / S07 | Vael'in Gerçek Niyeti: Vael'e ortak ol; mührün gücünü onunla paylaş. | Day 6–7 |
| `gercek_final_kilidi_acildi` | 6 / S17 | Geçmişin Perdesi: Üç kemik parçasını Mira'nın önüne koy. | Day 6–7 |
| `halk_agir_kayip` | 6 / S10 | Barikatı Savunmak: Oklar omzuna ve kalçana saplanıyor; halkın üçte biri yere düşüyor. | Day 6–7 |
| `halk_cesaretli` | 6 / S10 | Barikatı Savunmak: Kılıcın müritlerin ön safını yarıyor; halk haykırarak geçiyor. | Day 6–7 |
| `halk_cilis` | 6 / S04 | Halk Meclisi: Yalnızca kısa konuş; çıkarıp planı anlat. | Day 6–7 |
| `halk_destek_verdi` | 6 / S02 | Savaş Kampı: Konvoydan kurtardığın insanları hatırlat; onların desteğini iste. | Day 6–7 |
| `halk_guclu` | 6 / S04 | Halk Meclisi: Halka kurtarılan insanlardan söz et; yan yana durmalarını iste. | Day 6–7 |
| `halk_kayip_verdi` | 6 / S10 | Barikatı Savunmak: Barikatı yarıp geçiyorsunuz ama yaralısı çok. | Day 6–7 |
| `halk_yaralilari_sarildi` | 6 / S11 | Barikatın Ardı: Yaralılara su dağıt, sar. | Day 6–7 |
| `halk_zayif_gecis` | 6 / S05 | İttifak Kararı: Halkın az sayısıyla savunmaya geç. | Day 6–7 |
| `kapi_zar_durdurdu` | 6 / S20 | Yoldaşın Son Sınavı: Kapı kapanırken elini taşa vuruyorsun; kapı kendiliğinden bir an duruyo… | Day 6–7 |
| `kemikler_eksik` | 6 / S17 | Geçmişin Perdesi: Elindeki parçalarla Mira'ya durumu anlat. | Day 6–7 |
| `kopru_kenardan_gecildi` | 6 / S08 | Köprünün Ortası: Çatışmaya girmeden köprünün kenarından geç. | Day 6–7 |
| `kopru_zinciri_koptu` | 6 / S08 | Köprünün Ortası: Zincir kopuyor ama köprü sarsılıyor; bir kalas ayağını eziyor. | Day 6–7 |
| `kule_gizli_kapisi_bulundu` | 6 / S13 | Fırtına: Rüzgâr dönüyor ve seni doğrudan temele itiyor. Zincirlerin ucunda bir k… | Day 6–7 |
| `kule_kapisi_muhurlendi` | 6 / S21 | Kapı Mühürleniyor: Kuleye ilk adımı at. | Day 6–7 |
| `lonca_yenildi` | 6 / S08 | Köprünün Ortası: Köprü bir yana yatıyor; Lonca ordusu geri çekiliyor. | Day 6–7 |
| `merhamet_9` | 6 / S11 | Barikatın Ardı: Yaralılara su dağıt, sar. | Day 6–7 |
| `mira_dinlendi` | 6 / S16 | Mira'yla: Mira'yı sessizce dinle. | Day 6–7 |
| `mira_gunluk_gordu` | 6 / S16 | Mira'yla: Kule Günlüğü'nü göster. | Day 6–7 |
| `mira_ile_bulusuldu` | 6 / S15 | Kule Avlusu: Mira'ya yaklaş. | Day 6–7 |
| `mira_ile_hazir` | 6 / S22 | Altıncı Gün Sonu: Mira'ya hazır olduğunu söyle. | Day 6–7 |
| `mira_iz_bulundu` | 6 / S15 | Kule Avlusu: Mira'ya yaklaş. | Day 6–7 |
| `mira_kapiyi_dedi` | 6 / S18 | Parçalar: Mira: 'Taş'ı kapatmak zorunda değiliz. Arkasındaki kapıyı kırabiliriz.' | Day 6–7 |
| `mira_maske_gordu` | 6 / S16 | Mira'yla: Taş Maske'yi göster. | Day 6–7 |
| `muritler_silah_birakti` | 6 / S10 | Barikatı Savunmak: Halk ve sen tek vücut olup barikatı yıkıyorsunuz; müritlerin yarısı sil… | Day 6–7 |
| `muritler_tereddutte` | 6 / S04 | Halk Meclisi: Sevra'nın kapıyı tuttuğunu anlat; müritlerin bir kısmı da yanımızda ola… | Day 6–7 |
| `rota_golge` | 6 / S05 | İttifak Kararı: Köprünün altındaki uçurum zincirlerinden tırman. | Day 6–7 |
| `rota_halk` | 6 / S05 | İttifak Kararı: Halkla birlikte barikatı kır. | Day 6–7 |
| `rota_lonca` | 6 / S05 | İttifak Kararı: Vael'in ordusuyla köprüye yüklen. | Day 6–7 |
| `uc_kemik_birlesti` | 6 / S17 | Geçmişin Perdesi: Üç kemik parçasını Mira'nın önüne koy. | Day 6–7 |
| `vael_ihanet_kule` | 6 / S07 | Vael'in Gerçek Niyeti: Vael'e karşı çık; kılıcını çek. | Day 6–7 |
| `vael_karsi_cikildi` | 6 / S07 | Vael'in Gerçek Niyeti: Vael'e karşı çık; kılıcını çek. | Day 6–7 |
| `vael_muhru_tutuldu` | 6 / S06 | Vael'in Ordusu: Mührü bir sonraki karara kadar yanında tut. | Day 6–7 |
| `vael_muhru_verildi` | 6 / S06 | Vael'in Ordusu: Kontrol Mührü'nü Vael'e uzat. | Day 6–7 |
| `vael_ortagi` | 6 / S07 | Vael'in Gerçek Niyeti: Vael'e ortak ol; mührün gücünü onunla paylaş. | Day 6–7 |
| `vael_sancagi_dustu` | 6 / S08 | Köprünün Ortası: Zincir bir hamlede kopuyor, Vael'in sancağı nehre düşüyor; halk haykırı… | Day 6–7 |
| `vesk_gecit_haritasi` | 6 / S02 | Savaş Kampı: Vesk'in bıraktığı gizli geçit haritasını al. | Day 6–7 |
| `yalniz_agir_bedel` | 6 / S20 | Yoldaşın Son Sınavı: Kapı omzunu eziyor; yarı baygın içeri sürükleniyorsun. | Day 6–7 |
| `yelda_merhem_aldi` | 6 / S02 | Savaş Kampı: Şifacı Yelda'nın gönderdiği merhemi al. | Day 6–7 |
| `yoldas_dustu` | 6 / S20 | Yoldaşın Son Sınavı: Yoldaşın düşüyor; kapı kapanırken son sözü yankılanıyor. | Day 6–7 |
| `yoldas_sadik` | 6 / S20 | Yoldaşın Son Sınavı: Yoldaşının seni kapıdan içeri çekmesine izin ver. | Day 6–7 |
| `zincir_haritayla_gecildi` | 6 / S12 | Uçurum Zincirleri: Vesk'in bıraktığı haritayı kullan. | Day 6–7 |
| `basrahip_adi_okundu` | 7 / S09 | Ad Yolu: Adı tam okuyorsun; taş gözler titriyor. | Day 7–7 |
| `basrahip_agir_yara` | 7 / S07 | Kılıç Yolu: Taş yumruk seni duvara fırlatıyor; kaburgaların çatırdıyor. | Day 7–7 |
| `basrahip_darya_yolu` | 7 / S07 | Kılıç Yolu: Darya'nın kılıç dersini hatırla ve karşılık ver. | Day 7–7 |
| `basrahip_dinlendi` | 7 / S10 | Başrahip'in Son Sözleri: Başrahip'e bir şey sor. | Day 7–7 |
| `basrahip_duraksadi` | 7 / S09 | Ad Yolu: Adı okuyorsun; Muhafız bir an duraklıyor. | Day 7–7 |
| `basrahip_kilit_acildi` | 7 / S08 | Gölge Yolu: Maymuncuk Yadigârı'yla zincir kilidini çöz. | Day 7–7 |
| `basrahip_marn_yolu` | 7 / S09 | Ad Yolu: Marn'ın tabletlerden öğrendiği adı hatırla. | Day 7–7 |
| `basrahip_pip_yolu` | 7 / S08 | Gölge Yolu: Pip'in kilit ustalığını kullanıp zincir mührünü aç. | Day 7–7 |
| `basrahip_run_yolu` | 7 / S09 | Ad Yolu: Rünleri çözerek adı oku. | Day 7–7 |
| `basrahip_sevra_yolu` | 7 / S09 | Ad Yolu: Sevra'nın öğrettiği adı oku. | Day 7–7 |
| `basrahip_yenildi` | 7 / S07 | Kılıç Yolu: Kılıcın Muhafız'ın göğsündeki kemik zarı yarıyor; Başrahip'in sesi çığl… | Day 7–7 |
| `basrahip_zayifladi` | 7 / S08 | Gölge Yolu: Zincirlerin yarısı kesiliyor. | Day 7–7 |
| `basrahip_zirhi_catladi` | 7 / S07 | Kılıç Yolu: Zırh çatlıyor; yaralı ama ayaktasın. | Day 7–7 |
| `basrahip_zirhi_kirildi` | 7 / S07 | Kılıç Yolu: Kılıcın çatlağa giriyor; zırh parçalanıyor. | Day 7–7 |
| `bedelli_zafer` | 7 / S18 | (v3 dengesiyle kullanılmıyor; yerini `kafes_catladi` aldı) | — |
| `dongu_reddedildi` | 7 / S17 | Son Karar: döngüyü reddettin; İrade Sınavı'nda geri dönüş yok (7–15 ölüm, 16+ Huzur). | Day 7–7 |
| `irade_yetmedi` | 7 / S19 | İradenin Sınavı (16–25): sunak çatlıyor ama Taş seni bir sabaha daha geri çekiyor (Döngü). | Day 7–7 |
| `kafes_catladi` | 7 / S18 | Kafesin Sınavı (16–25): kafes çatlar ama kırılmaz; Mira'yla çıkarsın (Huzur). | Day 7–7 |
| `darya_son_soz` | 7 / S15 | Yoldaşın Son Sözü: Darya'ya son sözünü sor. | Day 7–7 |
| `irade_bedelli` | 7 / S19 | İradenin Sınavı: Sunak çatlıyor; bedel ağır ama ayaktasın. | Day 7–7 |
| `irade_yenildi` | 7 / S19 | İradenin Sınavı: Taş'ın sesi kafatasını eziyor; dizlerin çöküyor, zar elinden düşüyor. | Day 7–7 |
| `irade_zayif` | 7 / S19 | İradenin Sınavı: Taş direniyor; zar elinde sönüyor, yeniden denemek zorundasın. | Day 7–7 |
| `kafes_geri_tepti` | 7 / S18 | Kafesin Sınavı: Küre geri tepiyor; ışık yüzünü yakıp seni duvara çarpıyor, nefesin kesi… | Day 7–7 |
| `kafes_kirildi` | 7 / S18 | Kafesin Sınavı: Kafes çatlıyor, kemikler Zar'ın etrafında birleşiyor. | Day 7–7 |
| `kemikler_sunakta` | 7 / S16 | Sunağın Tepkisi: Kemik parçalarını sunağın taşına bırak. | Day 7–7 |
| `kritik_basari_kafes` | 7 / S18 | Kafesin Sınavı: Kafes parçalanıyor; ışık kulenin her penceresinden dışarı taşıyor. | Day 7–7 |
| `marn_son_soz` | 7 / S15 | Yoldaşın Son Sözü: Marn'a son sözünü sor. | Day 7–7 |
| `mira_son_soz_dinlendi` | 7 / S14 | Mira'nın Son Sözü: Mira'nın son sözlerini dinle. | Day 7–7 |
| `mira_su_verdi` | 7 / S11 | Zirve Merdiveni: Mira'ya su matarasını uzat. | Day 7–7 |
| `mira_yarasi_sarildi` | 7 / S11 | Zirve Merdiveni: Yaralarını Şifa Merhemi ile sar. | Day 7–7 |
| `pip_son_soz` | 7 / S15 | Yoldaşın Son Sözü: Pip'e son sözünü sor. | Day 7–7 |
| `sunak_yikildi` | 7 / S19 | İradenin Sınavı: Sunak gürültüyle yıkılıyor. | Day 7–7 |
| `tas_bedeli_soruldu` | 7 / S13 | Taş Konuşur: Taş'a cevap ver: bedelin ne olduğunu sor. | Day 7–7 |
| `tas_sustu` | 7 / S19 | İradenin Sınavı: Sunak kendi iradesiyle çöküyor; Taş susuyor. | Day 7–7 |
| `yanki_gaddar_duyuldu` | 7 / S02 | Külköy Yankısı: Konvoyu terk ettiğini hatırla; sesi dinle. | Day 7–7 |
| `yanki_merhamet_gecti` | 7 / S02 | Külköy Yankısı: Konvoydaki insanları hatırla; vicdanın rahat. | Day 7–7 |
| `yanki_sadakat_duyuldu` | 7 / S04 | Şehir Yankısı: Yoldaşının sadakatini hatırla. | Day 7–7 |
| `yanki_sevra_dinlendi` | 7 / S03 | Bataklık Yankısı: Sevra'nın kapıyı tuttuğunu hatırla. | Day 7–7 |
| `yanki_vael_karsi` | 7 / S04 | Şehir Yankısı: Vael'e karşı çıkışını hatırla. | Day 7–7 |
| `yanki_vesk_dinlendi` | 7 / S03 | Bataklık Yankısı: Vesk'in uzattığı anahtarı hatırla. | Day 7–7 |
| `zar_sunakta_tepki` | 7 / S16 | Sunağın Tepkisi: Zar'ı sunağın kenarına tut. | Day 7–7 |
| `kapi_erzak_paylasildi` | 2 / S14 | Karantina Kapısı: Sıradaki bitkin bir yolcuyla suyunu paylaşıp kapıdaki nöbet değişimini… | Day 2–7 |
| `merhamet_4` | 2 / S14 | Karantina Kapısı: Sıradaki bitkin bir yolcuyla suyunu paylaşıp kapıdaki nöbet değişimini… | Day 2–7 |
| `lonca_suphesi` | 3 / S03 | Altın Meydan: Kalabalığa 'Hırsız!' diye bağırıp meydan muhafızlarını uyar. | Day 3–7 |
| `pip_yon_gosterdi` | 3 / S03 | Altın Meydan: Yük arabasının üstünden seni izleyen çocuğa seslen ve kesenin gittiği y… | Day 3–7 |
| `arsiv_korundu` | 5 / S14 | Tablet Salonu: Marn'a tabletleri koruyacağını söyle ve kopyalarını çıkarmasına izin ve… | Day 5–7 |
| `arsiv_yakildi` | 5 / S14 | Tablet Salonu: Marn'ın itirazına rağmen tabletleri meşaleyle yak; kimse okumasın. | Day 5–7 |
| `marn_arsivi_korudu` | 5 / S14 | Tablet Salonu: Marn'a tabletleri koruyacağını söyle ve kopyalarını çıkarmasına izin ve… | Day 5–7 |
| `marn_ayrildi_arsiv` | 5 / S14 | Tablet Salonu: Marn'ın itirazına rağmen tabletleri meşaleyle yak; kimse okumasın. | Day 5–7 |
| `darya_hesap_sorulmadi` | 6 / S14 | Darya'nın Yüzleşmesi: Kararlarını savun; kimseye hesap vermeyeceğini söyle. | Day 6–7 |
| `darya_ikna_edildi` | 6 / S14 | Darya'nın Yüzleşmesi: Darya iç çekiyor: 'Bir kez daha.' Yanında yürümeye devam ediyor. | Day 6–7 |
| `darya_ozur_dilendi` | 6 / S14 | Darya'nın Yüzleşmesi: Yanlış yaptığını kabul et ve düzeltmeye söz ver. | Day 6–7 |
| `darya_tereddutlu` | 6 / S14 | Darya'nın Yüzleşmesi: Darya tereddüt ediyor; kalıyor ama aranızdaki bağ eskisi gibi değil. | Day 6–7 |
| `darya_yuzlesme_dinlendi` | 6 / S14 | Darya'nın Yüzleşmesi: Darya'yı sonuna kadar dinle. | Day 6–7 |
| `final_olum` | 7 / S17–S19 | Ölüm finaline giden karar verildi | Day 7 epilog köprüsü |
| `final_dongu` | 7 / S17–S19 | Sonsuz Döngü finaline giden karar verildi | Day 7 epilog köprüsü |
| `final_huzur` | 7 / S17–S19 | Huzurlu Dönüş finaline giden karar verildi | Day 7 epilog köprüsü |
| `final_gercek` | 7 / S17–S19 | Asıl Hikâye finaline giden karar verildi | Day 7 epilog köprüsü |
| `elden_ikram_alindi` | 4 / S03 | Kör Ozan Elden: Elden'in uzattığı ağaç özü suyunu ve kuru meyveyi al. | Day 4–7 |
| `konvoy_ikrami_alindi` | 4 / S14 | Zincirlerin Ardı: Kurtulanların uzattığı yarım somunu ve su tulumunu kabul et. | Day 4–7 |
| `koru_dere_icildi` | 4 / S22 | Koru Biter: Koru kıyısındaki derenin suyunu tulumuna doldur. | Day 4–7 |
| `revir_corbasi_icildi` | 5 / S07 | Revir: Revirin ortak kazanından bir kase ilik çorbası iç. | Day 5–7 |
| `tamsin_ikrami_alindi` | 5 / S06 | Manastır Avlusu: Tamsin'den bir kase çorba ve su iste. | Day 5–7 |
| `kamp_kazani_icildi` | 6 / S02 | Savaş Kampı: Kampın ortak kazanından bir kase yemek al. | Day 6–7 |
| `mira_ekmegi_paylasildi` | 6 / S22 | Altıncı Gün Sonu: Mira'nın çantasındaki kuru ekmeği ve suyu paylaş. | Day 6–7 |
| `mira_son_ekmek` | 7 / S11 | Zirve Merdiveni: Mira'yla kalan ekmeği ve suyu paylaş. | Day 7–7 |
| `kaide_denendi` | 5 / S15 | Heykel Odası: Otuz altıncı heykelin boş kaidesinin altındaki oyuğa elini sok. | Day 5–7 |
| `kaide_gizli_bolme` | 5 / S15 | Heykel Odası: Mekanizmayı ritminden çözüyorsun; kemik parça avcuna düşerken kaide, al… | Day 5–7 |
| `kaide_kemigi_alindi` | 5 / S15 | Heykel Odası: Oyuğun dibinde bir kemik zar parçası buluyorsun; mekanizma tam o anda k… | Day 5–7 |
| `kaide_tuzagi_yaraladi` | 5 / S15 | Heykel Odası: Oyuğun içindeki dişli mekanizma elini yakalıyor; kolun kemik gibi ezili… | Day 5–7 |
| `devriye_agir_yara` | 4 / S24 | Devriye Pususu: İkisi birden sırtını ve omzunu doğruyor; yaralı halde yamaçtan yuvarlan… | Day 4–7 |
| `devriye_atlatildi` | 4 / S24 | Devriye Pususu: Müritler yürüyüp geçiyor; sen de usulca çıkıyorsun. | Day 4–7 |
| `devriye_dovuldu` | 4 / S24 | Devriye Pususu: Müritlerden birini deviriyorsun ama ikincisi seni yaralıyor. | Day 4–7 |
| `devriye_saatleri_ogrenildi` | 4 / S24 | Devriye Pususu: Gölgeler seni örtüyor; müritlerin konuşmasından nöbet saatlerini öğreni… | Day 4–7 |
| `devriye_yakaladi` | 4 / S24 | Devriye Pususu: Bir mürit tam çukurun üstüne basıyor; seni sürükleyip yamaca fırlatıyor. | Day 4–7 |
| `devriye_yedinci_fisildadi` | 4 / S24 | Devriye Pususu: Üçü birden geri adım atıyor; biri 'Yedinci...' diye fısıldayıp yolu açı… | Day 4–7 |
| `murit_tereddut_koru` | 4 / S24 | Devriye Pususu: Mürit sesini alçaltıyor: 'Biz de çıkmak istiyoruz.' Sana yarım somun bı… | Day 4–7 |
| `ucurum_cantasi_bulundu` | 4 / S22 | Uçurum Geçidi: Kökün dibinde eski bir yolcunun çantası takılı; içinden bir tulum su al… | Day 4–7 |
| `ucurum_cengeli_bulundu` | 4 / S22 | Uçurum Geçidi: İpin ortasında rüzgâr aniden diniyor; son adımlarda kenardaki kemik bir… | Day 4–7 |
| `ucurum_dustu` | 4 / S22 | Uçurum Geçidi: Bir tahta altından çöküyor; ipe asılı kalıp kayalara çarpıyorsun, kabur… | Day 4–7 |
| `ucurum_muhru_okundu` | 4 / S22 | Uçurum Geçidi: Rünlerin sonuna gizli bir mühür oyulmuş; geçerken Zar avucunda parlıyor. | Day 4–7 |
| `kosuda_agir_yara` | 6 / S19 | Başrahip'in Baskını: Taş Muhafızlarından biri Mira'yı yakalıyor; onu kurtarırken sırtına dar… | Day 6–7 |
| `kosuda_zar_parladi` | 6 / S19 | Başrahip'in Baskını: Koşunun ortasında Zar parlıyor; Başrahip'in sesi bir an kesiliyor ve ka… | Day 6–7 |
| `nobeti_agir_yara` | 6 / S14 | Avlu Nöbetçileri: Taş kılıç omzuna iniyor; zorla halkanın dışına yuvarlanıyorsun. | Day 6–7 |
| `nobeti_muhafiz_egildi` | 6 / S14 | Avlu Nöbetçileri: Muhafızlardan biri taş sesiyle 'Yedinci' diyor ve kenara çekiliyor; mür… | Day 6–7 |
| `nobeti_muhafiz_yikildi` | 6 / S14 | Avlu Nöbetçileri: Kılıcın Muhafız'ın göğsündeki çatlağa denk geliyor; taş gövde dağılıyor… | Day 6–7 |
| `nobeti_murit_yol_acti` | 6 / S14 | Avlu Nöbetçileri: Bir mürit meşalesini bilerek yere indiriyor; sana yol açan, sessiz bir… | Day 6–7 |
| `nobeti_zar_gosterildi` | 6 / S14 | Avlu Nöbetçileri: Zar avucunda parlayınca Muhafızlar başlarını eğiyor. | Day 6–7 |
| `merdiven_dustu` | 7 / S11 | Merdivenin Çöküşü: Basamak ayağının altından kayıyor; kenara tutunup asılı kalıyor, güçlük… | Day 7–7 |
| `merdiven_zar_parladi` | 7 / S11 | Merdivenin Çöküşü: Zar avucunda parlıyor; basamaklar sanki seni taşıyor, son adımı havada… | Day 7–7 |
| `merdiven_zinciri_okundu` | 7 / S11 | Merdivenin Çöküşü: Zincirin ucunda bir işaret: otuz altı halka. Zar halkaları saydıkça kul… | Day 7–7 |
| `muhafiz_agir_yara` | 7 / S05 | Taş Muhafızı: Taş kol seni duvara çarpıyor; nefesin kesilip yarı baygın sürükleniyors… | Day 7–7 |
| `muhafiz_levha_gorulmus` | 7 / S05 | Taş Muhafızı: Korkuluktan Muhafız'ın göğsündeki levhayı görüp adını gizlice ezberliyo… | Day 7–7 |
| `muhafiz_sarsildi` | 7 / S05 | Taş Muhafızı: Muhafız'ın kolu boşluğa sallanıyor; taş gövdesi taşı çatlatıyor ve Başr… | Day 7–7 |
| `tas_sesi_direnildi` | 7 / S13 | Taş Konuşur: Taş'ın sesi bir an için kendi sesine dönüyor; direniyorsun. | Day 7–7 |
| `tas_sesi_ezdi` | 7 / S13 | Taş Konuşur: Ses kafatasını eziyor; dizlerin çözülüp ağır yaralı Mira'nın yanına var… | Day 7–7 |
| `tas_sustu_bir_an` | 7 / S13 | Taş Konuşur: Taş'ın iki sesi birbirine dolanırken Mira'nın sesini ayıklayıp ona doğr… | Day 7–7 |
| `sevra_tespih_verdi` | 5 / S11 | Sevra Müttefiktir: Sevra'nın sana uzattığı kemik tespih tanesini al. | Day 5–7 |
| `vesk_kemik_verdi` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk'in kemerindeki kemik zar parçasını sor. | Day 5–7 |
| `yelda_yaralari_sardi` | 5 / S07 | Revir: Yelda'ya yaralarını sardır. | Day 5–7 |
| `kamp_sifacisi_sardi` | 6 / S02 | Savaş Kampı: Kampın şifacılarına yaralarını sardır. | Day 6–7 |
| `mira_yaralari_sardi` | 6 / S22 | Altıncı Gün Sonu: Mira'nın yaralarını sarmasına izin ver. | Day 6–7 |
| `mira_son_sarma` | 7 / S11 | Zirve Merdiveni: Mira'nın yaralarını sarmasına izin ver. | Day 7–7 |
| `vesk_kemik_denendi` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk'e kemerindeki kemik zar parçasını sor; Zar'ı gördüğünü hatırlat. | Day 5–7 |
| `vesk_kizdi` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk sinirle geri çekiliyor, elini kılıcına atıyor; seni duvara itip uz… | Day 5–7 |
| `vesk_reddetti` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk başını iki yana sallıyor: 'Hayır. Henüz değil.' Kemerini kapatıyor. | Day 5–7 |
| `garrik_gecikmesi_duyuldu` | 2 / S05 | Karşı Kıyı Kampı: Aşçı Kadın'a Garrik'in kızını ve babasının haberini sor. | Day 2–7 |
| `basrahip_adi_ogrenildi` | 5 / S11 | Sevra Müttefiktir: Sevra'dan Arşiv şifresini ve Başrahip'in adını al. | Day 5–7 |
| `kaide_kemik_parcasi` | 5 / S15 | Heykel Odası: Oyuğun dibinde bir kemik zar parçası buluyorsun; mekanizma tam o anda k… | Day 5–7 |
| `kaide_kemigi_birlesti` | 6 / S17 | Geçmişin Perdesi: Manastırın kaidesinden çıkardığın parçayla birlikte üç kemiği Mira'nın… | Day 6–7 |
| `yanki_koy_gaddar` | 7 / S02 | Kül Köyü Yankısı: Garrik'i kaderine terk edişini hatırla; sesi dinle. | Day 7–7 |
| `yanki_koy_merhamet` | 7 / S02 | Kül Köyü Yankısı: Tilda'ya uzattığın ekmeği hatırla. | Day 7–7 |
| `dagar_ikrami_alindi` | 5 / S01 | Kül Yamacı: Dağar'ın uzattığı yarım somunu ve su kabını kabul et. | Day 5–7 |
| `kacista_ekmek_yenildi` | 5 / S23 | Manastırın Dışı: Kaçarken kapıp çıkardığın kuru ekmeği ve su tulumunu aç. | Day 5–7 |
| `meclis_corbasi_icildi` | 6 / S04 | Halk Meclisi: Meclis ateşinde paylaşılan çorbadan iç. | Day 6–7 |
| `vesk_tereddut_etti` | 5 / S08 | Vesk'in Gizli Buluşması: Vesk uzun süre susuyor, parçaya dokunup geri çekiyor: 'Henüz değil. Dön… | Day 5–7 |
| `darya_elden_yorumu` | 4 / S03 | Kör Ozan Elden: Darya'ya kör ozanı süzmesini söyle. | Day 4–7 |
| `darya_konvoy_kurtardi` | 4 / S13 | Konvoya Baskın: Darya'ya işaret ver; iki yanından nöbetçilerin kalkanlarını düşürün. | Day 4–7 |
| `darya_spor_gordu` | 4 / S17 | Spor Bataklığı: Darya'ya yerdeki zırhlı cesedi göster. | Day 4–7 |
| `kutu_keskin_goz` | 4 / S09 | Kilitli Kutu: Kilidin çentiklerindeki ince tuzak telini gör ve mekanizmayı aç. | Day 4–7 |
| `manastir_devriyesi_sayildi` | 4 / S24 | Manastırın Gölgesi: Yoldaşına aşağıda devriye gezen müritlerin sayısını saydır. | Day 4–7 |
| `marn_belge_duzenledi` | 4 / S13 | Konvoya Baskın: Marn'ın yazdığı sahte Lonca sevk belgesini Hesper'e sun. | Day 4–7 |
| `marn_elden_yorumu` | 4 / S03 | Kör Ozan Elden: Marn'ın not defterini Elden'in sözleriyle karşılaştır. | Day 4–7 |
| `marn_spor_gordu` | 4 / S17 | Spor Bataklığı: Marn'ın sporları not etmesini izle. | Day 4–7 |
| `maske_koruda_tamamlandi` | 4 / S06 | Mira'nın Eşyaları: Yaprak yatağın altındaki gevşek taşı kaldır; gizlenen kalıba bak. | Day 4–7 |
| `pip_elden_yorumu` | 4 / S03 | Kör Ozan Elden: Pip'in omuz başından ozanın lavtasına bak. | Day 4–7 |
| `pip_spor_gordu` | 4 / S17 | Spor Bataklığı: Pip'in bezini yüzüne sıkıca bağlamasına yardım et. | Day 4–7 |
| `pip_zincir_acti` | 4 / S13 | Konvoya Baskın: Pip'i gölgelerin arasından gönder; nöbetçiler dönmeden kilitleri açtır. | Day 4–7 |
| `alarm_can_hesaplandi` | 5 / S19 | Alarm: Çanların yankı aralığından nöbetçilerin yer değiştirdiği anı hesapla. | Day 5–7 |
| `arsiv_suyu_icildi` | 5 / S13 | Arşiv Koridoru: Arşiv kenarındaki süzgeçli taş oluktan temiz su iç ve soluklan. | Day 5–7 |
| `baca_keskin_goz` | 5 / S03 | Kemik Ocağı Bacası: Kurum akışını okuyup bacadaki taş çıkıntılardan sessizce süzül. | Day 5–7 |
| `cati_ruzgari_olculdu` | 5 / S21 | Çatılardan: Kiremitlerin eğiminde diz çöküp rüzgârın yönünü tart. | Day 5–7 |
| `catidan_dustu` | 5 / S21 | Çatılardan: Ayağın kaygan külde boşluğa düşüyor; omzun karşı saçaktaki taş çıkıntıy… | Day 5–7 |
| `catilardan_kusursuz_gecti` | 5 / S21 | Çatılardan: Kuş gibi hafif bir sıçrayışla arka kule merdivenine iniyorsun; müritler… | Day 5–7 |
| `catilardan_sessiz_gecti` | 5 / S21 | Çatılardan: Tek bir taş bile oynatmadan dumanın içinden akıp arka kule saçaklarına… | Day 5–7 |
| `duman_kalkanla_asildi` | 5 / S20 | Küller İçinde Kaçış: Sert Kabuk refleksinle yanan kirişin altından zırhını siper edip geç. | Day 5–7 |
| `golgeyle_alarm_asildi` | 5 / S19 | Alarm: Dumanın yönünü izleyip nöbetçilerin kör noktasından dehlize süzül. | Day 5–7 |
| `kilicla_alarm_yarildi` | 5 / S19 | Alarm: Kalkan duruşuyla önündeki iki müridi savuşturup geçide dal. | Day 5–7 |
| `maske_arsivden_alindi` | 5 / S18 | Mira'nın Mesajı: Yazının üstündeki çatlak duvar taşını yokla; arkadaki gizli oyuğa bak. | Day 5–7 |
| `mira_notu_yoldasla` | 5 / S18 | Mira'nın Mesajı: Mira'nın kömürle çizdiği yazıyı yoldaşınla birlikte değerlendir. | Day 5–7 |
| `sevra_kapi_yoldas` | 5 / S09 | Sevra'nın Kapısı: Yoldaşının işaretiyle eşikteki olası bir tuzağı gözden geçir. | Day 5–7 |
| `sevra_merhem_verdi` | 5 / S11 | Sevra Müttefiktir: Sevra'nın Arşiv yolculuğu için verdiği temiz sargı bezini ve şifalı otl… | Day 5–7 |
| `sevra_oda_incelendi` | 5 / S09 | Sevra'nın Kapısı: Sevra arkasını dönmüşken duvardaki tespihi ve kağıtları incele. | Day 5–7 |
| `sevra_sunak_tespihi` | 5 / S09 | Sevra'nın Kapısı: Eşikteki eski Kefe sunağının gevşek taşını yokla. | Day 5–7 |
| `yamac_yoldas_konusuldu` | 5 / S01 | Kül Yamacı: Yoldaşınla yamacın rüzgârına karşı manastır surlarını değerlendir. | Day 5–7 |
| `avlu_golge_kontrol` | 6 / S15 | Kule Avlusu: Mira'ya varmadan önce çeşmenin kenarındaki gölgeyi ve taşı süz. | Day 6–7 |
| `barikat_gizlice_acildi` | 6 / S10 | Barikatı Savunmak: Müritler ne olduğunu anlayamadan sürgüyü indiriyorsun; halk sel gibi ge… | Day 6–7 |
| `barikat_kanli_azim` | 6 / S11 | Barikatın Ardı: Kanlı Azim direncinle yaralıların önünde dik dur; halka son cesareti ve… | Day 6–7 |
| `barikat_kilicla_kirildi` | 6 / S10 | Barikatı Savunmak: Sert Kabuk duruşunla mızrakları kırıyor ve halkın gedikten akmasını sağ… | Day 6–7 |
| `barikat_mukemmel_kirildi` | 6 / S10 | Barikatı Savunmak: Okları tek kolunla savurup müritlerin ön hattını çökertiyorsun; halk ne… | Day 6–7 |
| `barikat_yoldas_plani` | 6 / S09 | Halk Barikatı: Yoldaşınla siper sırasındaki ilk hamleyi paylaş. | Day 6–7 |
| `barikat_zayif_yer_soruldu` | 6 / S09 | Halk Barikatı: İlke'ye barikatın en zayıf kalasının nerede olduğunu sor. | Day 6–7 |
| `baskinda_muhafiz_itildi` | 6 / S19 | Başrahip'in Baskını: Öndeki muhafızın kalkanını yana savurup ikiniz için de temiz bir geçit… | Day 6–7 |
| `darya_kopru_gordu` | 6 / S01 | Kırık Köprü'de Sabah: Darya'nın köprünün önündeki üç orduyu süzmesini dinle. | Day 6–7 |
| `esikten_son_bakis` | 6 / S21 | Kapı Mühürleniyor: Kapanan dar aralıktan dışarıdaki fırtınaya son bir kez bak. | Day 6–7 |
| `kampa_golgeden_girildi` | 6 / S01 | Kırık Köprü'de Sabah: Tek bir taş bile oynatmadan kampa süzülüyorsun; kimse nereden geldiğini… | Day 6–7 |
| `kampa_kusursuz_girildi` | 6 / S01 | Kırık Köprü'de Sabah: Sisin içinde hayalet gibi akıp gözcülerin hemen altındaki unutulmuş kem… | Day 6–7 |
| `kapi_saglam_kilitlendi` | 6 / S21 | Kapı Mühürleniyor: Mandal tek hamlede yuvasına oturuyor; dışarıdaki gürültü bir anda derin… | Day 6–7 |
| `kapi_sessiz_acildi` | 6 / S18 | Parçalar: Taş kilidin ana pimi sessizce yuvasından kayıyor; Mira şaşkınlıkla nefe… | Day 6–7 |
| `kapi_zorla_acildi` | 6 / S18 | Parçalar: Tek bir güçlü hamlede paslı demir sürgüyü büküp aralığı genişletiyorsun. | Day 6–7 |
| `kopru_ayak_burkuldu` | 6 / S01 | Kırık Köprü'de Sabah: Çürük bir tahta ayağının altında kırılıyor; kenardaki halata tutunup ke… | Day 6–7 |
| `kopru_mimar_yolu` | 6 / S01 | Kırık Köprü'de Sabah: İşaretlerin gösterdiği gizli taş çıkıntıyı buluyor ve kampa yara almada… | Day 6–7 |
| `kopru_sirri_cozuldu` | 6 / S01 | Kırık Köprü'de Sabah: Mimar yazıtından köprünün kırılma noktasını bile çözüyorsun; İlke'ye il… | Day 6–7 |
| `kopru_ustaca_gecildi` | 6 / S01 | Kırık Köprü'de Sabah: Rüzgârı bile arkana alarak en sağlam taş kemerlerden uçarcasına geçiyor… | Day 6–7 |
| `kulle_sisle_atlatildi` | 6 / S19 | Başrahip'in Baskını: Müritlerin kör olduğu o saniyede sessizce aralarından süzülüp eşiğe ula… | Day 6–7 |
| `lonca_catlagi_goruldu` | 6 / S06 | Vael'in Ordusu: Birkaç askerin Vael'in emrinden korktuğunu öğrenip safa katılıyorsun. | Day 6–7 |
| `marn_kopru_gordu` | 6 / S01 | Kırık Köprü'de Sabah: Marn'ın haritasından eski köprü ayaklarının tarihini sor. | Day 6–7 |
| `meclis_yoldas_konustu` | 6 / S04 | Halk Meclisi: Yoldaşından kalabalığa halkın neden direnmesi gerektiğini hatırlatmasın… | Day 6–7 |
| `mira_kopru_anildi` | 6 / S01 | Kırık Köprü'de Sabah: Mira'nın kömürle yazdığı son notu avucunda tutup kuleye bak. | Day 6–7 |
| `pip_kopru_gordu` | 6 / S01 | Kırık Köprü'de Sabah: Pip'e kalasların altındaki kör geçiş noktalarını sor. | Day 6–7 |
| `temel_oymalari_goruldu` | 6 / S14 | Kule Temelleri: Temel kapısındaki eski Mimar oymalarını yokla. | Day 6–7 |
| `vael_ordusu_zayifladi` | 6 / S06 | Vael'in Ordusu: Kıdemli onbaşının halk kıyımına katılmamak için geri çekilmeye hazır ol… | Day 6–7 |
| `yoldas_mira_tanidi` | 6 / S15 | Kule Avlusu: Yoldaşına çeşme başındaki kadının kim olduğunu fısılda. | Day 6–7 |
| `yoldas_son_gece_konusuldu` | 6 / S22 | Altıncı Gün Sonu: Son kamp ateşinin başında yoldaşının gözlerine bak. | Day 6–7 |
| `zincir_dugumu_atildi` | 6 / S12 | Uçurum Zincirleri: Hileli Bilek çevikliğinle emniyet düğümlerini bağlayıp hızlı inişe hazı… | Day 6–7 |
| `basrahip_golge_yolu` | 7 / S08 | Gölge Yolu: Gölge Yürüyüşü hızıyla kemik zincirleri tek nefeste kesip boşalt. | Day 7–7 |
| `basrahip_kilic_yolu` | 7 / S07 | Kılıç Yolu: Sert Kabuk darbelerinle taş zırhın göğüs eklemini zarsız parçala. | Day 7–7 |
| `kule_esik_sakin` | 7 / S01 | Siyah Kule'nin İçi: Mira'nın elini sıkıp adımlarını ölçerek tırmanışa başla. | Day 7–7 |
| `kule_maskeleri_goruldu` | 7 / S01 | Siyah Kule'nin İçi: Duvar nişindeki donmuş otuz beş taş yüze yakından bak. | Day 7–7 |
| `salon_aynalar_goruldu` | 7 / S12 | Hüküm Salonu: Salonu çeviren otuz altı kırık aynadaki kendi yüzlerine yakından bak. | Day 7–7 |
| `yoldas_kule_icinde_konustu` | 7 / S01 | Siyah Kule'nin İçi: Yoldaşınla sarmal merdivenlerin yönünü yokla. | Day 7–7 |
| `yoldas_salon_konustu` | 7 / S12 | Hüküm Salonu: Yoldaşınla havada dönen Hüküm Taşı'nın ışığına bak. | Day 7–7 |
| `zar_tasa_kaldirildi` | 7 / S12 | Hüküm Salonu: Avucundaki Kader Zarı'nı Hüküm Taşı'na doğru kaldırarak sunağa yürü. | Day 7–7 |
| `arsiv_yoldas_bakti` | 5 / S13 | Arşiv Koridoru: Yoldaşına duvar raflarındaki tarih sırasını incelet. | Day 5–7 |
| `darya_arsiv_onlem` | 5 / S12 | Arşiv'e İniş: Darya'ya merdiven başını kollamasını söyle. | Day 5–7 |
| `darya_avlu_yorum` | 5 / S06 | Manastır Avlusu: Darya'ya avludaki mürit nöbetçilerinin duruşunu sor. | Day 5–7 |
| `darya_not_yorumu` | 5 / S18 | Mira'nın Mesajı: Darya'ya duvardaki taze kan izini göster. | Day 5–7 |
| `marn_arsiv_onlem` | 5 / S12 | Arşiv'e İniş: Marn'a duvara kazınmış otuz altı sayılarının anlamını sor. | Day 5–7 |
| `marn_avlu_yorum` | 5 / S06 | Manastır Avlusu: Marn'dan Tamsin'in söylediği eski tapınak düzenini doğrulamasını iste. | Day 5–7 |
| `marn_not_yorumu` | 5 / S18 | Mira'nın Mesajı: Marn'la kömür el yazısındaki son cümlenin altını oku. | Day 5–7 |
| `pip_arsiv_onlem` | 5 / S12 | Arşiv'e İniş: Pip'in taş kapağın kenarındaki gizli mandalları yoklamasını iste. | Day 5–7 |
| `pip_avlu_yorum` | 5 / S06 | Manastır Avlusu: Pip'e avlunun gölge köşelerindeki gizli geçişleri gözlet. | Day 5–7 |
| `pip_not_yorumu` | 5 / S18 | Mira'nın Mesajı: Pip'e Mira'nın tebeşirle çizdiği gizli yön okunu incelet. | Day 5–7 |
| `darya_barikat_yorumu` | 6 / S11 | Barikatın Ardı: Darya'ya köprü gedikindeki yaralıların güvenliğini sor. | Day 6–7 |
| `marn_barikat_yorumu` | 6 / S11 | Barikatın Ardı: Marn'ın avlu kapısındaki taş oymaları hakkında ne bildiğini sor. | Day 6–7 |
| `pip_barikat_yorumu` | 6 / S11 | Barikatın Ardı: Pip'in mürit barikatında kalan şifalı keseleri toplamasını izle. | Day 6–7 |
| `avlu_cesme_bakildi` | 6 / S16 | Mira'yla: Çeşme mermerinin üstündeki küllere ve sudaki yansımalara bak. | Day 6–7 |

---


### 4.2b. Hikâye v3 bayrakları (2026-12-13, `docs/KADER_HARITASI.md`)

| Bayrak Anahtarı (`flag_id`) | Kazanıldığı Gün / Sahne | Anlamı | Etkilediği Gün / Final |
| :--- | :---: | :--- | :--- |
| `garrik_zarla_kurtuldu` | 1 / S12 | Garrik Kader Zarı ile kurtarıldı (Taş'a kayıt) | K1: Day 1 Varn, Day 7 Taş okuması |
| `garrik_altinla_kurtuldu` | 1 / S12 | Garrik rüşvetle kurtarıldı (zar atılmadı) | K1: Day 1 Varn iğnelemesi, Day 7 Taş okuması |
| `tas_kaydi_1` | 1 / S12 · 3 / S02, S08 · 6 / S20 | Kader Zarı bir başkasının kaderi için 1. kez atıldı | K2: Day 5 Arşiv, Day 7 S13 |
| `tas_kaydi_2` | 3 / S02, S08 · 6 / S20 | Kader Zarı 2. kez atıldı (merdiven varyantı) | K2: Day 5 Arşiv, Day 7 S13 |
| `tas_kaydi_3` | 3 / S08 · 6 / S20 | Kader Zarı 3. kez atıldı | K2: Day 7 S13; Huzurlu Dönüş'te ek bedel (S19) |
| `kazik_adi_kendi` | 3 / S25 | Kazığa kendi adın kazındı | K10: Day 7 S17 |
| `kazik_adi_yoldas` | 3 / S25 | Kazığa yoldaşın adı kazındı | K10: Day 6 S20 güvenli geçiş kapanır, Day 7 S17 |
| `kazik_adi_silindi` | 3 / S25 | Kazıdaki ad kazınıp silindi | K10: Day 7 S17 |
| `vesk_kardes_gercegi` | 3 / S18–S19 | Vesk'in kardeşinin gerçeği öğrenildi | K14: Day 5 S08 |
| `vesk_doner` | 5 / S08 | Vesk gerçeği öğrenip Başrahip'e karşı döndü (kemik parçasını verir) | K14: Day 6 Gölge rotası rehberi |
| `mira_adi_biliniyor` | 4 / S06 · S15 · 6 / S15 | Mira'nın adı öğrenildi | Kader Bekçisi terim kuralı |
| `onceki_dongu_notu_okundu` | 4 / S17 | Önceki döngüdeki kendi cesedinin notu okundu | K13: Day 7 S17 c17_dongu_reddet |
| `yoldas_zarla_kurtarildi` | 6 / S20 | Yoldaş kapıda Kader Zarı ile kurtarıldı | K2 kaydı |
| `kozmetik_asevi_kuyrugu` | 3 / S03 | Lonca aşevinden çorba (hayatta kalma) | Kozmetik |
| `kozmetik_sazlik_koku` | 2 / S21b | Kaçışta sazlık kökü yendi (hayatta kalma) | Kozmetik |

### 4.3. 4 Final Bağlantı Şablonu

- **1. Ölüm (`death` — `d7_s20` / `20d` / `20p` / `20m`):**
  - *Tetikleme Koşulları:* Herhangi bir günde `health <= 0` ya da `d7_s17_son_karar` içinde `c17_feda` (`final_olum`), ya da `d7_s18_kafes_sinavi` başarısızlığı (`1–15`), `d7_s19_irade_sinavi` kritik başarısızlığı (`1–6`; döngüyü reddettiysen `1–15`).
  - *Anlatı Çerçevesi:* Yolcu kendini Hüküm Taşı'na veya Drakmor'a kurban eder; Mira (ve varsa yoldaşları Darya, Pip veya Marn) kuleden çıkar ve otuz altıncının adı sisin içinde yaşatılır.
- **2. Sonsuz Döngü (`endless_loop` — `d7_s21` / `21d` / `21p` / `21m`):**
  - *Tetikleme Koşulları:* `d7_s17_son_karar` içinde `c17_dongu` (`final_dongu`) ya da `d7_s18` / `d7_s19` zar sınavında yetersiz atış (`7–15`).
  - *Anlatı Çerçevesi:* Hüküm kapanır; Taş anıları siler. Yolcu avucunda 36 yüzlü sıcak kemik zar ve cebinde yarın tarihli kendi uyarısıyla yeni bir döngünün eşiğinde uyanır.
- **3. Huzurlu Dönüş (`peaceful_return` — `d7_s22` / `22d` / `22p` / `22m`):**
  - *Tetikleme Koşulları:* `d7_s17_son_karar` içinde `c17_huzur*` rotası (`mira_iz_bulundu`, `kule_maskesi_bulundu` + bir kanıt bayrağı, `gaddar_secim_koru` / `gaddar_secim_vael` yok) sonrası `d7_s19_irade_sinavi` (`26–36`, `final_huzur`; `16–25` Döngü). Ayrıca `c17_dongu_reddet` → İrade `16–36` ve Kafes `16–25` (kafes çatlar, Mira'yla çıkılır).
  - *Anlatı Çerçevesi:* Zar sunağın kenarında parçalanır, Kule çöker. Drakmor'un sisi ve kıtlığı sona erer; Mira ve hayatta kalanlarla birlikte yeşil vadiye inilir.
- **4. Asıl Hikaye Başlıyor (`true_story_begins` — `d7_s23` / `23d` / `23p` / `23m`):**
  - *Tetikleme Koşulları:* `d6_s17` üç kemik parçası (`gercek_final_kilidi_acildi`) + 5. Gün Arşiv çözümü (`arsiv_gercegi_cozuldu`) + (`yoldas_sadik` veya `irfan_run_okuyucu`) ile `d7_s17_son_karar` (`c17_kafes_sadik` / `c17_kafes_run`) → `d7_s18_kafes_sinavi` (`16–36`, `final_gercek`).
  - *Anlatı Çerçevesi:* Zar birleşen kemik parçalarıyla özgür bir nesneye dönüşür; Drakmor'u saran Kafes kırılır ve ufukta Hüküm Mimarları'nın büyük kıtadaki diğer kulelerinin ateşleri görünür.

---

## 5. Alt Ajan Güncelleme Protokolü

1. Bir sahneye yeni bir `character_id`, `background_id` veya `audio_id` yazan her alt ajan, aynı adımda bu dosyadaki ilgili tabloya ve kart şablonuna giriş eklemek zorundadır.
2. Bir seçenekte veya zar sonucunda `set_flags` tanımlandığında, aynı bayrak anahtarı `4.2. Hikaye Bayrakları Kayıt Tablosu`na kaydedilmelidir.
3. Tüm isimlendirmeler `docs/SCHEMA.md` içindeki `snake_case` kimlik kurallarıyla birebir eşleşmelidir.
