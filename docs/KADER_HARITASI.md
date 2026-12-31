# The Luck of Fate — Kader Haritası (Hikâye v3)

> **Durum:** ONAYLANDI (kullanıcı, 2026-12-13: "herşeyi olması gerektiği şekil nasılsa öyle yap tam yetkilisin").
> **Amaç:** Her büyük kararın ne zaman ekildiğini, ne zaman geri döndüğünü ve oyuncunun sonucu nasıl *gördüğünü* tek yerde sabitlemek. Günler bu haritaya göre yeniden yazılır; `scripts/kader_bekcisi.py` haritaya uymayan her şeyi hata sayar.
> **Kaynaklar:** `STORY_BIBLE.md` (evren), `docs/analiz/` (7 Antigravity analiz raporu — doğrulanmamış ipucu), bayrak ölçümü (aşağıda).

---

## 0. Teşhis (2026-12-13 ölçümü)

| Ölçüm | Değer | Anlamı |
|---|---|---|
| Set edilen bayrak | 1.071 | |
| Hiç okunmayan bayrak | ~848 (%79) | Kararların çoğu sonuçsuz; oyuncu "seçimim önemli" hissetmiyor |
| ≥2 gün sonra etkisi görülen | 39 | Uzun vadeli sonuç çok az |
| Okunup hiç set edilmeyen | 0 | Kırık koşul yok (iyi) |
| Temkinli oyuncu | %100 Sonsuz Döngü | Final dengesi bozuk |
| Rastgele oyuncu | %100 ölüm | Hayatta kalma ekonomisi çok sert |
| Asıl Hikâye | yalnız Hedefçi'de %19 | Gerçek final neredeyse gizli |

Doğrulanmış mantık hataları (örnek): 3. Gün `c14_kefe_isareti` ulaşılamaz; 1. Gün rüşvetle kurtarılan Garrik için "zarın sesi" denmesi; 1. Gün sessiz kalınca sağ Garrik'in ölü anlatılması; 2. Gün alınmayan Kül Damgası'nın varmış gibi anlatılması; 4. Gün konvoy rotasında hiç duyulmamış "Mira" adının bilinmesi; 4. Gün başarısız baskının zafer gibi anlatılması; 6. Gün aynı metinli iki seçenek (`c14a_devam` / `c14a_devam_yalniz`); her gün dosyasında 2–3 gece yaşanması.

---

## 1. Kanon kararları (çelişkileri tek cevaba bağlar)

| # | Konu | Çelişki | Önerilen tek gerçek |
|---|---|---|---|
| C1 | 36. Yolcu kim? | Bible kartı "Sevra'nın kız kardeşi", metinlerin çoğu "Mira" | **Mira = 36. Yolcu = kahramanın kız kardeşi.** Sevra'nın kız kardeşi (adsız; ad verilecekse kullanıcıya sorulur) 7 yıl önceki kurbanlardan biri. |
| C2 | Surdaki ikiz figür / kendi ayak seslerin | 3. Gün "Birinci", 6–7. Gün başka | **Önceki döngüdeki sen ("Yankı").** 4. Gün Spor Bataklığı'ndaki kendi cesedinle doğrulanır. "Birinci" yazısı → "Altıncı". Birinci Yolcu yalnız Başrahip. |
| C3 | Kronoloji | 1400 / 300 / 20 yıl | Taş ~1400 yıllık (35 ad × ~40 yıl). Kefe defterleri 300 yıllık kopyalar. Başrahip yüzyıllardır yaşıyor; **20 yıl önce kör oldu** (Tamsin repliği buna çevrilir). Vesk'in kardeşi 20 yıl önce *Müritlerden* zarı ilk çalmaya çalışan; "zarın ilk taşıyıcısı" değil. |
| C4 | Zaman | Her günde 2–3 gece | **Bir gün = bir şafaktan ertesi şafağa, tek gece.** Gece hep gün sonu kampıdır. "Üç gün yürüyüş" gibi sözler "bir günlük yol"a çekilir. |
| C5 | Garrik | çiftçi / marangoz | Çiftçi. |
| C6 | Kader Zarı kullanımı | Rüşvet de "zar sesi" sayılıyor | Yalnız gerçekten zar *Kader Zarı ile* kullanıldığında Taş'a kayıt düşer (`tas_kaydi_*`), metin buna göre ayrışır. |

---

## 2. Kader düğümleri (18)

Her düğüm: **Ekim** (karar), **Hasat** (geri dönüş, en az 1 gün sonra), **Görünür sonuç** (oyuncunun açıkça fark edeceği şey). Bir düğüm hasat edilmiyorsa bekçi hata verir.

### Terazi (gizli merhamet/gaddarlık hesabı)
Taş'ın teması zaten terazi. Düğümlerin çoğu `terazi_merhamet_N` / `terazi_gaddar_N` bırakır. 7. Gün Yankı Odaları bu hesabı okur: Taş kayıtlarını oyuncuya **yüksek sesle okur** ("Köprüde bir çiftçinin kaderini sattın…"). Bu, bütün yolculuğun hesabının tek sahnede önüne gelmesidir.

| # | Düğüm | Ekim | Hasat | Görünür sonuç |
|---|---|---|---|---|
| K1 | **Garrik'in kaderi** | G1 S12 (zar / altın / sessizlik) | G2 S05 kızı; G6 S02 halk kampı; G7 Kül Yankısı | Kızı seni ya kucaklar ya taş atar; G6'da Garrik halkın sözcüsü olabilir (kurtardıysan) ya da kızı kampta yetim (öldüyse) |
| K2 | **Taş defteri** (Kader Zarı kaç kez, kimin için) | G1'den itibaren her gerçek kullanım | G5 Arşiv'de 36. satırda *senin* kullanımların yazılı; G7 Hüküm | Her kullanım finalde bedel olarak okunur; 3+ kullanım Huzurlu Dönüş'ü pahalılaştırır |
| K3 | **Tilda ve annesi** | G1 S03–S04 (kuyu ipi uyarısını dinle / ilaç ver / geç) | G4 konvoyda Tilda tutsak *ya da* G6 halk kampında annesiyle | Yardım ettiysen G6'da Tilda sana Borga'nın kemik zarını getirir (kemik parçası ipucu) |
| K4 | **Sevra'ya güven** | G1 S21–S22 (zarı göster / sakla / sırrını sor) | G5 manastırda müttefik ya da düşman; G5 alarm | Güvendiysen G5'te kendini feda eder (geri dönüşsüz kayıp); güvenmediysen seni Başrahip'e ihbar eder |
| K5 | **Kül Damgası** | G2 S21 Vesk pususu (damgayı al / savaş / kaç) | G3 ilan duvarı; G5 manastır kapısı; G7 Taş Muhafızı | Damga kapıları açar ama Başrahip seni her yerde hisseder (G5 alarm erken çalar) |
| K6 | **Kefe Defteri** | G2 S19 (oku / yırt / bırak) | G5 Arşiv çözümü | Okuduysan "ya kapıyı açar ya kapı olur" kehanetini G7'de doğru yorumlarsın (gerçek final şartı) |
| K7 | **Yoldaş seçimi** | G3 S10 (Darya / Pip / Marn / yalnız) | G4 sır; G6 kapı; G7 yol ve final | Mevcut yapı korunur; her yoldaşın kendi düğümü var (K12) |
| K8 | **Vael'e tavır** | G3 S11–S18 (hizmet et / ifşa et / şantaj) | G6 S05 ittifak seçenekleri | Vael'e hizmet ettiysen Lonca rotası açık ama halk sana düşman; ifşa ettiysen Lonca kapalı |
| K9 | **Yanan sokaklarda aile** | G3 S20 (kurtar / geç) | G6 halk kampı | Kurtardığın aile G6'da barikatta sana geçit açar |
| K10 | **Kazığa kazınan ad** | G3 S25 (kendi adın / yoldaşın adı / adı kazı) | G6 S20 kapıda; G7 Hüküm | Yoldaşın adını kazıttıysan G6 kapısında o yoldaş için zar zorlaşır — bedel kehaneti gerçekleşir |
| K11 | **Kök Sığınağı mı, konvoy mu** | G4 S04 | G5 Mira izi; G6 halk | Sığınak: Mira'nın notunu bulursun (G6'da onu tanırsın). Konvoy: Halvard ve 40 tutsak G6'da halk ordusu olur |
| K12 | **Yoldaşın sırrı** | G4 S18–S19 (affet / yargıla) | G6 S14b; G7 S07–S09 | Affedilen yoldaş G7'de kendi yolunu açar (mevcut), yargılanan gider |
| K13 | **Kendi cesedin** | G4 S17 (önceki döngünün notunu oku / göm / geç) | G7 S17 son karar | Okuduysan G7'de "Döngü" seçeneğinin tuzak olduğunu bilirsin: yeni bir seçenek açılır |
| K14 | **Vesk'in kardeşi** | G3 S19 ipucu (Vael'den öğren) | G5 S08 Vesk; G6 Gölge rotası | Gerçeği söylersen Vesk Başrahip'e karşı döner ve G6'da Gölge rotasında rehberin olur |
| K15 | **Vael'in Kontrol Mührü** | G5 S16–S18 (al / kır / bırak) | G6 Lonca rotası | Mührü Vael'e verirsen G6'da tiranlığı kendi gözünle görürsün (gaddar) |
| K16 | **İttifak** | G6 S05 (Lonca / Halk / Gölge) | G7 Yankı Odaları, final | Seçtiğin güç G7'de kulenin dibinde seni bekler ya da terk eder |
| K17 | **Üç kemik parçası** | G1 S06 Borga ipucu; G5; G6 S17 | G7 Asıl Hikâye | Mevcut kilit korunur ama ipuçları G1'den itibaren ekilir (şu an çok gizli) |
| K18 | **Terazi toplamı** | Bütün düğümler | G7 Yankı Odaları + Huzurlu Dönüş şartı | Taş hesabı yüksek sesle okur; merhamet ağırsa Huzur, gaddarlık ağırsa Döngü baskın |

---

## 3. Soru defteri (merak motoru)

Kural: her gün **en az 1 yeni soru açılır, en az 1 eski soru cevaplanır**; her cevabın ipucu **en az 2 gün önce** ekilmiştir.

| Soru | Açılır | İpuçları | Cevaplanır | Cevap |
|---|---|---|---|---|
| S1 Zar neden bende? | G1 S01 | G1 S22 "senin kanından", G3 S16 dosyalar | G6 S16 | Mira ile aynı kandansın; Taş eksik yüzünü kanla çağırıyor |
| S2 Benim adımlarımla yürüyen kim? | G1 S25 | G2 S25 sur, G3 S01 | G4 S17 | Önceki döngüdeki sen (Yankı); bu yedinci deneme |
| S3 Kırık yüz ne? | G1 S08 | G1 S22, G2 S19 defter | G5 S14 | 36. Yolcu'nun hükmü reddi: Mira kaçtı |
| S4 Müritler zarı neden istiyor? | G2 S21 | G3 S18, G5 S08 | G5 S11 | Başrahip zarla Taş'ı onarıp ölümsüzlüğünü sürdürmek istiyor |
| S5 35 taşıyıcı neden hep 7. günde öldü? | G3 S16 | G2 S19 kehanet, G4 S17 | G7 S17 | Taş her döngüde bir yolcuyu "kapı" yapıyor |
| S6 Vael kimin adamı? | G3 S11 | G3 S12 ambar | G3 S18 | Müritlerle ticaret; bu sabah bozuldu (aynı gün kapanır) |
| S7 Mira nerede, hâlâ o mu? | G4 S06/S11 | G5 S14 iz | G6 S16 | Siyah Kule avlusunda; senden ne hatırladığını sınar |
| S8 Drakmor ne? | G5 S14 "Kafes" | G5 levha, G6 S17 | G7 S23 | Hüküm Mimarları'nın korkuyu hapsettiği kafes; başka kuleler var |
| S9 Kaçıncı döngü bu? | G4 S17 | G1 S25 35 ad, G3 S25 kazık | G7 S21/S23 | Yedinci; döngüyü kırmazsan sekizinci başlar |

---

## 4. Duygu ve tempo kuralları

- **Stres:** Her gün en az bir **geri dönüşü olmayan kayıp** ihtimali (yoldaş, Sevra, Garrik, aile). Kayıp sonraki günlerde *anılır* (yas satırı, boş yer).
- **İkilem:** Her günün büyük kararında iki seçeneğin de bedeli var; "doğru cevap" yok.
- **Zar anları yalnız gerçek riskte:** Güvenli sahnede zar yok. Kritik zar öncesi tek cümlelik gerilim satırı.
- **Tempo dalgası:** sakin → gerilim → zar → nefes. Gün sonu kampı hep "nefes"; ardından cliffhanger.
- **Destan hissi (Yüzüklerin Efendisi tekniği, içeriği değil):** yolun ağırlığı (yorgunluk, mesafe), küçük insanın büyük bedeli, yıkıntılardaki eski tarih, umut–çaresizlik salınımı, kaybedilen yoldaşın yeri. Tolkien'den karakter, yer, olay alınmaz.
- **Spoiler yok:** seçim metninde risk ipucu verilmez (v2 kuralı korunur).

---

## 5. Final dengesi hedefleri

| Profil | Ölüm | Döngü | Huzur | Asıl Hikâye |
|---|---|---|---|---|
| Temkinli | %5–15 | %30–45 | %35–50 | %0–5 |
| Riskçi | %25–40 | %25–35 | %20–30 | %0–5 |
| Sohbetçi/Dedektif | %5–15 | %15–25 | %35–45 | %20–30 |
| Hedefçi | %10–20 | %10–20 | %30–40 | %25–40 |
| Rastgele | %40–60 | %25–40 | %5–15 | %0–5 |

Hiçbir profil tek finale %70'ten fazla düşmez. Ölçüm `scripts/balance_sim.py` ile.

**Ölçüm 2026-12-13 (300 koşu/profil, `scripts/final_dengesi_v3.py` sonrası):**

| Profil | Ölüm | Döngü | Huzur | Asıl Hikâye | Durum |
|---|---|---|---|---|---|
| Temkinli | %15 | %37 | %49 | %0 | Asıl ✗ (zarsız oyuncu kemik zincirini tamamlayamıyor) |
| Riskçi | %45 | %34 | %21 | %0 | Ölüm biraz yüksek, Asıl ✗ |
| Sohbetçi | %13 | %20 | %43 | %24 | ✓ |
| Hedefçi | %11 | %9 | %44 | %36 | Döngü/Huzur sınırda |
| Rastgele | %100 | – | – | – | ✗ hayatta kalma ekonomisi (3. Gün susuzluk), final değil |

**Karar (kullanıcı, 2026-12-13):** Asıl Hikâye kilidi (üç belirli kemik + arşiv + anahtar) olduğu gibi kalır; üç tarafla bağ kurmanın nadir ödülüdür. Temkinli/Riskçi Asıl hedefi %0–5'e çekildi. Zincir onarımı: commit 19d7a52 (ölü yarım-başarı bayrakları bağlandı, zarsız defter okuma).

Değişiklikler: Kafes 1–15 ölüm / 16–25 Huzur / 26+ Asıl; İrade normal yolda 16–25 Döngü, ekipman bonusu yok; döngüyü reddetmek (K13) 7–15'i ölüme çevirir. Simülatöre vicdan (bedelli iyilik) ve merak (güvenli inceleme / yağma) davranışı eklendi; eski sim bunları hiç seçmiyordu.

---

## 6. Otomatik bekçi (`scripts/kader_bekcisi.py`) — kontrol listesi

1. Şema + bağlantı (mevcut `validate_chapter.py`).
2. **Ulaşılabilirlik:** her sahne ve her seçenek en az bir bayrak durumuyla erişilebilir (bayrak-duyarlı arama; örn. `c14_kefe_isareti` hatası).
3. **Hasat:** haritadaki her düğümün bayrağı en az 1 gün sonra okunuyor; düğüm dışı bayrak ya okunur ya `kozmetik_` önekiyle işaretlenir.
4. **Ölü/kayıp karakter:** `*_oldu`, `*_ayrildi`, `yoldas_kaybedildi` sonrası o karakterin konuştuğu seçenek/satır ilgili yasak bayrağı taşımalı.
5. **Eşya/bilgi varsayımı:** metinde adı geçen eşya veya özel isim (ör. "Mira", "pelerin", "damga") ilgili `required_flags`/`required_items` olmadan geçemez (sözlük tabanlı).
6. **Zar sonucu tutarlılığı:** 1–6 bandı başarı sahnesine gidemez (başarısızlık sahnesi ya da varyant gerekir).
7. **Aynı metinli seçenek** aynı bayrak durumunda iki kez görünemez.
8. **Zaman:** gün içinde "gece/şafak" sırası tek döngü (anahtar kelime denetimi, uyarı düzeyi).
9. **Final dağılımı:** §5 hedefleri dışında kalan profil = hata.
10. **Süreklilik okuyucusu (Gemini):** her yeniden yazılan gün Antigravity ajanına `STORY_BIBLE` + kanon (§1) ile okutulur; bulgular doğrulanmadan hata sayılmaz.

---

## 7. Uygulama sırası

1. Bu haritanın onayı (kanon kararları dahil).
2. `kader_bekcisi.py` (mevcut hatalar kırmızı yanar → hedef liste).
3. Gün gün yeniden yazım (G1 → G7). Her gün: harita düğümlerini ek → bekçi yeşil → Gemini okuması → kullanıcı oyun testi.
4. `STORY_BIBLE.md` kanonla güncellenir (tek gerçek kaynak).
