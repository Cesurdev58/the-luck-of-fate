# The Luck of Fate

Drakmor'un kül, sis, veba ve kıtlık altındaki kırılmış dünyasında geçen; **36 yüzlü Kader Zarı (`d36`)**, dallanan ahlaki seçimler, yoldaş ilişkileri ve kaynak yönetimi üzerine kurulu **7 günlük etkileşimli karanlık fantezi RPG**.

## Öne Çıkan Özellikler

- **7 Tam Oynanabilir Bölüm (207 Sahne, 16 Final Varyantı):** Kül Köyü'nden başlayıp Sisli Bataklık, Kervan Kavşağı, Fısıltı Korusu, Kül Manastırı ve Kırık Köprü üzerinden Siyah Kule'nin zirvesine uzanan kesintisiz hikâye (`assets/data/day1.json` – `day7.json`).
- **36 Yüzlü Kader Zarı (`d36`):** 5 sonuç bandı (`1–6` Kritik Başarısızlık, `7–15` Başarısızlık, `16–25` Nötr, `26–33` Başarı, `34–36` Kritik Başarı), Kader Jetonu ile yeniden atma veya ±4 / ±6 (`Zarı Bük`) kaydırma ve ekipman/yoldaş etiket bonusları (`+4` tavan).
- **Kaynak ve Envanter Yönetimi:** Her sahne geçişinde Tokluk ve Susuzluk düşer; açlık/susuzluk sıfıra indiğinde Can kaybedilir. Kamp Ateşi dinlenmesi, zırh hasar azaltması, tüketilebilir erzaklar ve genişletilebilir çanta (`3 / 6 / 9` slot).
- **3×3 Yetenek Ağacı:** **Kılıç** (*Sert Kabuk*, *Kanlı Azim*, *Ölüme Meydan Oku*), **Gölge** (*Keskin Göz*, *Hileli Bilek*, *Gölge Yürüyüşü*) ve **İrfan** (*Kaderin Nabzı*, *Rün Okuyucu*, *Zarı Bük*).
- **Yoldaşlık Sistemi:** Darya (Savaş), Pip (Gizlilik) ve Marn (Bilgelik) veya *Yalnız Yolcu* rotası; 4–7. günlerde sadakat sınavları ve finale özel eşlikçi epilogları.
- **3 Bağımsız Kayıt Yuvası, Günlük ve Ayarlar:** `SharedPreferences` destekli 3 kayıt slotu, oyun içi Karakter & Günlük ekranı (`kJournalFlagEntries`), BGM/Ambiyans/SFX ses kanalı ayarları, yazım hızı ve metin ölçeği seçenekleri.

## Kurulum ve Çalıştırma

Gereksinimler: Flutter SDK (`^3.12.2` Dart uyumlu) ve Python 3 (veri doğrulama/simülasyon betikleri için).

```bash
flutter pub get
flutter run
```

## Doğrulama ve Test Komutları

Statik analiz ve tüm birim/widget/veri testleri:

```bash
dart analyze
flutter test --no-pub
```

Bölüm JSON şema ve bağlantı doğrulayıcıları (`scripts/validate_chapter.py`):

```bash
python3 scripts/validate_chapter.py assets/data/day1.json --allow-missing d2_s01_sisli_bataklik --expect-scenes 30
python3 scripts/validate_chapter.py assets/data/day2.json --allow-missing d3_s01_kervan_kavsagi --expect-scenes 28
python3 scripts/validate_chapter.py assets/data/day3.json --allow-missing d4_s01_fisilti_korusu --expect-scenes 30
python3 scripts/validate_chapter.py assets/data/day4.json --allow-missing d5_s01_kul_yamaci --expect-scenes 31
python3 scripts/validate_chapter.py assets/data/day5.json --allow-missing d6_s01_kirik_kopru_sabahi --expect-scenes 26
python3 scripts/validate_chapter.py assets/data/day6.json --allow-missing d7_s01_siyah_kule_ic --expect-scenes 25
python3 scripts/validate_chapter.py assets/data/day7.json --expect-scenes 37
```

7 günlük denge ve final dağılım simülasyonu (`scripts/balance_sim.py` — 5 profil × 400 koşu = 2000 oyun):

```bash
python3 scripts/balance_sim.py --runs 400
```

## Proje Dokümantasyonu

- `docs/GDD.md`: Oyun tasarım kuralları, zar/ekonomi dengesi ve sahne anlatı standartları.
- `docs/SCHEMA.md`: Bölüm JSON veri şeması.
- `docs/STORY_BIBLE.md`: Evren kanonu, karakter/mekan/bayrak kayıt tablosu ve 7 günlük akış.
- `docs/BALANCE_REPORT.md`: Otomatik denge simülasyonu raporu.
