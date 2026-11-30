# The Luck of Fate — Oyun Tasarım Dokümanı (GDD)

> **Evren:** Drakmor  
> **Tür:** Karanlık Orta Çağ Anlatı RPG (Narrative Survival RPG)  
> **Platform / Teknoloji:** Flutter (Dart, Null-Safe)  
> **Rol:** Tüm alt ajanlar ve geliştiriciler için tekil gerçeklik kaynağı (Single Source of Truth).

---

## 1. Genel Bakış ve Evren (Drakmor)

*The Luck of Fate*, oyuncuyu lanetli sislerle örtülü, çöküşteki feodal topraklar olan **Drakmor** diyarında 7 günlük bir hayatta kalma ve kader sınavına sokan, dallanan anlatı yapısına sahip bir karanlık orta çağ rol yapma oyunudur.

### Temel Atmosfer ve Temalar
- **Karanlık Orta Çağ Gerçekçiliği:** Kaynak kıtlığı, soğuk, açlık, susuzluk ve güvenilmez yol arkadaşları her sahnede baskı kurar.
- **Kader ve Şansın Bedeli:** Oyuncu salt kaba kuvvetle değil, 36 yüzlü kader zarı (`d36`) ve kısıtlı sayıdaki **Kader Jetonu** müdahaleleriyle ölümcül sonuçları lehine çevirmeye çalışır.
- **Sonuçların Kalıcılığı:** Yapılan seçimler ve zar sonuçları karakterin kaynaklarını değiştirmekle kalmaz; hikaye bayrakları (`flags`) aracılığıyla sonraki günlerin olay örgüsünü ve ulaşılacak finali belirler.

---

## 2. Temel Mekanik: 36 Yüzlü Zar (`d36`) Sistemi

Oyundaki riskli seçimler (`requires_dice: true`), `1` ile `36` arasında (ikisi de dahil) tekdüze dağılımla çalışan 36 yüzlü bir zar (`d36`) ile çözümlenir.

### 2.1. 5 Sonuç Bandı Tablosu

Her `d36` zar atışı aşağıdaki 5 kesin sonuç bandından birine düşer. JSON veri dosyalarında (`docs/SCHEMA.md`) her zarlı seçenek için **5 bandın tamamı eksiksiz tanımlanmalıdır**:

| Zar Aralığı | Kod Anahtarı (`DiceOutcomeTier`) | Türkçe Etiket | Anlam ve Etki Profili |
| :--- | :--- | :--- | :--- |
| **1 – 6** | `critical_failure` | Kritik Başarısızlık | Ağır felaket, yüksek can/kaynak kaybı veya ölümcül tuzak. |
| **7 – 15** | `failure` | Başarısızlık | Kötü talih; hedefe ulaşılamaz veya ağır bir bedel ödenir. |
| **16 – 25** | `neutral` | Nötr | Bedelli denge; kısmi ilerleme veya ufak kayıplarla kurtulma. |
| **26 – 33** | `success` | Başarı | Olumlu sonuç; risk aşılır, kaynak veya hikaye avantajı kazanılır. |
| **34 – 36** | `critical_success` | Kritik Başarı | Kaderin lütfu; en yüksek ödül, gizli yol veya nadir hikaye bayrağı açılır. |

---

## 3. Kader Jetonu (Fate Token) Mekaniği

Kader Jetonu, oyuncunun kötü gelen bir zar sonucuna doğrudan müdahale etmesini sağlayan stratejik kaynaktır.

### 3.1. Kurallar ve Sınırlar
- **Başlangıç Miktarı:** `3`
- **Minimum Değer:** `0`
- **Maksimum Değer:** `5`
- **Kullanım Kuralı:** Bir zar atıldıktan sonra, sonuç henüz onaylanmadan önce (`DiceOverlay` ekranında) **atış başına en fazla 1 adet** Kader Jetonu harcanabilir. Müdahale yapıldıktan sonra aynı zar atışında ikinci bir jeton kullanılamaz.

### 3.2. Müdahale Türleri

1. **Yeniden At (`reroll`):** Mevcut `d36` zarını tamamen iptal eder ve `1–36` arasında yeni bir zar atar.
2. **+4 Müdahale (`nudge_plus_4`):** Mevcut zar değerine `+4` ekler (*Zarı Bük* yeteneği ile `+6`). Sonuç `36` tavanında sabitlenir (`clamp(1, 36)`).
*(Not: Motor geriye dönük uyumluluk için `nudge_minus_4` aksiyonunu barındırsa da kullanıcı arayüzünden işlevsiz bir tuzak olmaması için `-4` müdahale seçeneği kaldırılmıştır.)*

---

## 4. Kaynaklar (Statlar) ve Hayatta Kalma Ekonomisi

Oyuncunun durumu beş temel kaynak üzerinden takip edilir:

| Kaynak | Kod Adı | Başlangıç | Alt Sınır | Üst Sınır | Açıklama |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Can** | `health` | `100` | `0` | `100` | `0`'a düştüğünde oyun derhal **Ölüm** finaline geçer. |
| **Tokluk** | `hunger` | `100` | `0` | `100` | Her sahne geçişinde düşer; sıfırlandığında can kaybına yol açar. |
| **Susuzluk** | `thirst` | `100` | `0` | `100` | Her sahne geçişinde düşer; sıfırlandığında can kaybına yol açar. |
| **Altın** | `gold` | `50` | `0` | Sınırsız | Ticaret, rüşvet, konaklama ve erzak satın alma birimi. |
| **Kader Jetonu** | `fate_tokens` | `3` | `0` | `5` | Zar sonuçlarını manipüle etmek için harcanan nadir kaynak. |

### 4.1. Sahne Geçişi Tüketimi ve Cezalar
- **Otomatik Sahne Tüketimi:** Her normal sahne geçişinde **Tokluk `-3`** ve **Susuzluk `-4`** otomatik olarak düşer.
  - *İstisna:* `skip_scene_drain: true` olarak işaretlenen sahnelerde (açılış sahnesi veya final sahneleri) otomatik düşüş uygulanmaz.
- **Açlık ve Susuzluk Cezası:** Sahne geçişi tüketimi uygulandıktan sonra:
  - `hunger == 0` ise Can **`-15`** azalır.
  - `thirst == 0` ise Can **`-15`** azalır.
  - Her ikisi de `0` ise toplam Can kaybı **`-30`** olur.
- **Ölüm Kuralı:** Herhangi bir stat değişimi veya sahne geçişi sonrasında `health <= 0` gerçekleşirse oyun başka sahneye ilerlemeden derhal **Ölüm (`death`)** finaline geçer.

---

## 5. 7 Günlük Akış Yapısı

Oyun verisi 7 ayrı JSON bölüm dosyasına bölünmüştür (`assets/data/day1.json` ... `assets/data/day7.json`). Her dosya kendi gününün giriş sahnesini (`entry_scene_id`) ve dallanan sahnelerini taşır.

| Gün | Veri Dosyası | Yapısal Rol ve Tempo |
| :---: | :--- | :--- |
| **1. Gün** | `assets/data/day1.json` | **Uyanış ve Sis Sınırı:** Dünyanın ve temel kuralların tanıtımı, ilk düşük riskli `d36` sınavları. |
| **2. Gün** | `assets/data/day2.json` | **İlk Yolculuk ve Kıtlık:** Kaynak yönetiminin hissedilmesi, altın/erzak kararları ve ilk kalıcı hikaye bayrakları. |
| **3. Gün** | `assets/data/day3.json` | **Yerleşim ve İhanet:** Karakter etkileşimleri, toplumsal gerilim, rüşvet veya ikna temelli zar sınavları. |
| **4. Gün** | `assets/data/day4.json` | **Karanlık Dönüm Noktası:** Orta oyun kırılması; alınan bayrakların sonuçlarının ortaya çıkması. |
| **5. Gün** | `assets/data/day5.json` | **Derinleşen Lanet:** Yüksek riskli karşılaşmalar; Kader Jetonu ekonomisinin kritik hale gelmesi. |
| **6. Gün** | `assets/data/day6.json` | **Son Hazırlıklar:** Final rotalarını şekillendiren kilit seçimler ve büyük bedelli sınavlar. |
| **7. Gün** | `assets/data/day7.json` | **Hesaplaşma ve Finaller:** Biriken tüm bayraklara ve son `d36` atışlarına göre final kapısının açılması. |

---

## 6. 4 Final (Sonlar)

Oyunda ulaşılabilen 4 kesin son (`EndingType`) vardır. Final sahneleri `is_ending: true` ve `ending_type` alanlarıyla işaretlenir.

1. **Ölüm (`death`):**
   - **Tetikleme:** Herhangi bir günde Can (`health`) değerinin `0`'a düşmesi (doğrudan hasar veya açlık/susuzluk cezası).
   - **Sonuç:** Yolculuk erken sona erer; karakter Drakmor'un isimsiz toprağına karışır.
2. **Sonsuz Döngü (`endless_loop`):**
   - **Tetikleme:** 7. Gün sonunda lanetin kökeni çözülmeden veya yanlış fedakarlıklarla kaçış denendiğinde tetiklenir.
   - **Sonuç:** Sisler zamanı büker; karakter hafızası silinmiş halde yeniden 1. Günün başlangıcına hapsolur.
3. **Huzurlu Dönüş (`peaceful_return`):**
   - **Tetikleme:** Hayatta kalma dengesini koruyup gerçek sırrı kurcalamadan güvenli çıkış yolunu açan seçimlerle tetiklenir.
   - **Sonuç:** Karakter büyük bedeller ödemiş olsa da Drakmor sınırlarından sağ salim çıkar ve sıradan yaşamına döner.
4. **Asıl Hikaye Başlıyor (`true_story_begins`):**
   - **Tetikleme:** 7 gün boyunca belirli gizli hikaye bayraklarının (`flags`) toplanması ve finaldeki yüksek zorluklu `d36` sınavlarının başarıyla aşılmasıyla açılır.
   - **Sonuç:** Sislerin ardındaki büyük gerçek ve Drakmor'un asıl düşmanı ortaya çıkar; hayatta kalma sınavı yerini gerçek destanın başlangıcına bırakır.

---

## 7. Mimari ve Alt Ajan Çalışma Sözleşmesi

Tüm kod ve içerik üretici alt ajanlar aşağıdaki katman sınırlarına uymak zorundadır:

- **`lib/models/` (Veri Katmanı):** Yalnızca veri yapıları (`SceneModel`, `ChoiceModel`, `DiceOutcome`, `StatChanges`, `DayChapterModel`) ve katı JSON ayrıştırma/doğrulama kurallarını içerir. UI veya oyun döngüsü bağımlılığı barındırmaz.
- **`lib/core/` (Çekirdek İş Mantığı):**
  - `dice_engine.dart`: `d36` zar atımı ve Kader Jetonu matematik kurallarını yönetir.
  - `game_state.dart`: `ChangeNotifier` tabanlı merkezi durum yöneticisidir; kaynak değişimleri, sahne tüketimi, ölüm kontrolü ve bayrak takibi yalnızca buradan yapılır.
- **`lib/features/` (Sunum Katmanı):**
  - `game_screen/`: Sahne metinlerini, kaynak barını ve seçimleri ekrana yansıtır; iş kuralı hesaplaması yapmaz, `GameState` ve `DiceEngine` çağrılarını orkestre eder.
  - `dice_overlay/`: Zar sonucunu görselleştirir ve onay öncesi tek seferlik Kader Jetonu müdahalesini sunar.
- **Veri ve Hikaye Sürekliliği:**
  - Yeni bölüm JSON'ları üretilmeden önce mutlaka `docs/SCHEMA.md` kurallarına göre doğrulanmalıdır.
  - Yeni karakter, mekan veya bayrak eklendiğinde mutlaka `docs/STORY_BIBLE.md` kayıtları güncellenmelidir.

---

## 8. RPG Çekirdeği: Çanta, Ekipman, Yetenekler ve Zar Bonusları

### 8.1. 3 Seviyeli Çanta
| Seviye | Çanta | Tüketilebilir Slot |
| :---: | :--- | :---: |
| 1 (başlangıç) | **Yırtık Kese** | 3 |
| 2 | **Deri Heybe** | 6 |
| 3 | **Kaşif Sırt Çantası** | 9 |

- Çanta yalnızca **tüketilebilirleri** tutar: **Su Matarası** (+35 Susuzluk), **Kurutulmuş Et** (+30 Tokluk), **Şifa Merhemi** (+20 Can), **Panzehir** (+15 Can). İstenen anda envanterden ya da Kamp Ateşi'nde **Kullan** ile harcanır.
- **Çanta doluysa** satın alınan/bulunan tüketilebilir **hemen kullanılır** (eşya kaybolmaz).
- Başlangıç çantası: 1 Su Matarası + 1 Kurutulmuş Et.
- **Hikâye eşyaları** (Kader Zarı, Kule Günlüğü, Kefe Mührü…) çanta slotu yemez, satılamaz; ilgili hikâye bayrağına bağlıdır ve envanterde ayrı bölümde görünür.

### 8.2. Ekipman (3 Slot)
| Slot | Etki |
| :--- | :--- |
| **Silah** | Etiketli `combat` zarlarına +1 (Paslı Hançer, Kıvrık Hançer) / +2 (Kemik Uçlu Hançer) / +3 (Demir Kılıç; Çelik Kısa Kılıç: +3 ve çatışma hasarı -1) |
| **Zırh / Pelerin** | Çatışma/tuzak hasarını azaltır (Deri Yelek) **veya** `stealth` zarlarına bonus verir (Yırtık Pelerin +1, Kapüşonlu Pelerin +2, Kül Pelerini `stealth` +2 ve `social` +1) |
| **Tılsım / Yadigâr** | Maks. Kader Jetonu +1, `lore` bonusu, `survival`/`stealth` bonusu (Bataklık Tılsımı), Gümüş Tılsım (`lore` +2) ya da özel kilit açma (`required_unlocks`) |

Ekipman çanta slotu kaplamaz; **Ekipman Deposu**'nda durur ve **Kuşan** / **Çıkar** ile değiştirilir. Boş slota gelen ekipman otomatik kuşanılır.

### 8.3. Yetenek Ağacı ve Gün Sonu Kamp Ateşi
Her gün tamamlandığında yeni güne geçmeden önce **Kamp Ateşi** açılır: gün özeti, çantadan erzak kullanma, **+1 Yetenek Puanı** ve **"Şafakla Yola Çık"**. Kamptan çıkılınca yeni gün başlar (Kaderin Nabzı yenilenir).

3 dal × 3 kademe; bir kademe, önceki kademe öğrenilmeden açılmaz.

| Dal | 1. Kademe | 2. Kademe | 3. Kademe |
| :--- | :--- | :--- | :--- |
| **Kılıç** | *Sert Kabuk*: çatışma/tuzak hasarı -3 | *Kanlı Azim*: Can <%40 iken `combat` zarlarına +3 | *Ölüme Meydan Oku*: oyunda 1 kez Can 0 olunca 20 Can ile hayatta kal |
| **Gölge** | *Keskin Göz*: kazanılan altın +%50 | *Hileli Bilek*: günde 1 ücretsiz zar yeniden atma | *Gölge Yürüyüşü*: `stealth` zarında 1–6 Felaket → 7–15 Kötü Talih |
| **İrfan** | *Kaderin Nabzı*: maks. Jeton 7, gün başında +1 Jeton | *Rün Okuyucu*: `required_skills` ile antik/lanetli seçenekler | *Zarı Bük*: Jeton müdahalesi +4 yerine +6 |

### 8.4. Zar Bonusları (`dice_tag`)
Zarlı seçimler isteğe bağlı bir **zar etiketi** taşır: `combat`, `stealth`, `lore`, `social`, `survival`, `trap`. Etiketli zarda aşağıdaki pasif bonuslar **otomatik toplanıp** d36 sonucuna eklenir (toplam pasif bonus en fazla `+4` tavanıyla sınırlandırılır, `clamp(1, 36)`):
- **Ekipman:** kuşanılmış eşyanın etiket bonusu.
- **Yoldaş (+2):** Darya → `combat`, Pip → `stealth`, Marn → `lore`.
- **Yetenek:** Kanlı Azim (`combat`, Can <%40).

Etiketsiz zarlar (şans oyunları, eski içerik) yalnızca ham d36 ile çözülür. Hasar azaltma (zırh + Sert Kabuk) yalnızca `combat`/`trap` etiketli zarların Can kayıplarına uygulanır. Seçim düğmesi toplam bonusu gösterir (`[d36 Zar At · +4 Bonus]`); `DiceOverlay` her kaynağı ve toplamı (`Zar 14 + Bonus 4 = 18`) listeler.

Sıra: **d36 → + bonus (maks +4) → (Gölge Yürüyüşü) → Kader Jetonu müdahalesi (+4/+6) → sonuç bandı.** Atış başına en fazla 1 Jeton kuralı değişmez; Hileli Bilek yeniden atışı Jetondan bağımsızdır.

---

## 9. Anlatı Standardı

- **Dolgu satıcı sahneleri yok.** Her ticaret/erzak noktası bir hikâye gerekçesine, karaktere ve sonuca bağlanır; salt "alışveriş menüsü" sahnesi yazılmaz.
- **Yapay uzunluk kısıtı yok.** Diyaloglar ve anlatı, sahnenin gerektirdiği kadar sürer. Uzun pasajlar okunabilirlik için **4+4 cümle** gibi doğal parçalara bölünür (art arda `dialogue` satırları).
- **Zarlı seçenekler riski ve ödülü hissettirir:** seçenek metni neyin tehlikede olduğunu ve neyin kazanılabileceğini sezdirir; 5 bandın her biri farklı, anlamlı bir sonuç ve bedel taşır; ilgili `dice_tag` ile ekipman/yoldaş/yetenek bonusu anlam kazanır.
- **Soru sorulunca cevap verilir.** Zarsız her soru/konuşma/inceleme seçeneği, sahne değişmeden önce karakterin sesiyle 2–4 satırlık bir `response_dialogue` oynatır. Bilgi/sohbet amaçlı sorular `stay_in_scene: true` kullanır: oyuncu aynı karakterle başka konuları da konuşur, sonra "yola devam" der.
