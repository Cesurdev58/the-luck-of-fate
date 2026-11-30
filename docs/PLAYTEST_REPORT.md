# Playtest / Denge Raporu (seed=20260101, 200 koşu x 4 profil = 800 oyun)

Motor: -3 Tokluk / -4 Susuzluk, çanta (3/6/9), ekipman bonusları, yetenekler, d36 bantları, dallanma, `stay_in_scene`.

## 1. Genel sonuç

| Profil | Tamamladı (Gün 3 sonu) | Öldü | Takıldı | Ort. adım | Ort. sahne |
|---|---|---|---|---|---|
| Temkinli | 100% | 0% | 0% | 78 | 76.0 |
| Riskçi/Yağmacı | 72% | 28% | 0% | 71 | 70.4 |
| Sohbetçi/Dedektif | 92% | 8% | 0% | 162 | 74.9 |
| Rastgele | 14% | 86% | 0% | 87 | 64.4 |

**Toplam ölüm oranı: 30.6%**

## 2. Gün sonu ortalamaları (o güne ulaşıp hayatta bitirenler)

### Gün 1 sonu
| Profil | Hayatta kalan | Can | Tokluk | Susuzluk | Altın (ort / medyan / p90) | Jeton | Çanta | Ekipman | Savaş bonusu | Zırh |
|---|---|---|---|---|---|---|---|---|---|---|
| Temkinli | 200/200 | 100 | 87 | 77 | 47 / 47 / 47 | 3.0 | 3.0 | 0.0 | +0.0 | -0.0 |
| Riskçi/Yağmacı | 200/200 | 89 | 88 | 83 | 70 / 69 / 97 | 0.3 | 3.0 | 0.4 | +0.2 | -0.0 |
| Sohbetçi/Dedektif | 200/200 | 100 | 87 | 77 | 43 / 43 / 43 | 3.0 | 3.0 | 0.0 | +0.0 | -0.0 |
| Rastgele | 200/200 | 84 | 81 | 69 | 51 / 49 / 74 | 3.2 | 2.8 | 0.2 | +0.1 | -0.0 |

Tüm profiller: Can 93, Tokluk 86, Susuzluk 76, Altın 53.

### Gün 2 sonu
| Profil | Hayatta kalan | Can | Tokluk | Susuzluk | Altın (ort / medyan / p90) | Jeton | Çanta | Ekipman | Savaş bonusu | Zırh |
|---|---|---|---|---|---|---|---|---|---|---|
| Temkinli | 200/200 | 89 | 89 | 60 | 42 / 47 / 51 | 2.5 | 2.0 | 0.0 | +0.0 | -0.0 |
| Riskçi/Yağmacı | 170/200 | 54 | 66 | 63 | 109 / 107 / 153 | 0.4 | 2.5 | 0.7 | +0.3 | -0.2 |
| Sohbetçi/Dedektif | 200/200 | 84 | 78 | 67 | 26 / 21 / 35 | 4.4 | 2.9 | 0.0 | +0.0 | -0.0 |
| Rastgele | 175/200 | 49 | 43 | 38 | 44 / 41 / 85 | 4.6 | 2.3 | 0.5 | +0.3 | -0.2 |

Tüm profiller: Can 70, Tokluk 70, Susuzluk 57, Altın 53.

### Gün 3 sonu
| Profil | Hayatta kalan | Can | Tokluk | Susuzluk | Altın (ort / medyan / p90) | Jeton | Çanta | Ekipman | Savaş bonusu | Zırh |
|---|---|---|---|---|---|---|---|---|---|---|
| Temkinli | 200/200 | 90 | 47 | 62 | 14 / 12 / 22 | 5.0 | 2.0 | 0.2 | +0.0 | -0.0 |
| Riskçi/Yağmacı | 143/170 | 50 | 52 | 52 | 95 / 91 / 153 | 0.7 | 1.3 | 3.0 | +0.9 | -0.3 |
| Sohbetçi/Dedektif | 185/200 | 73 | 64 | 49 | 11 / 9 / 24 | 6.5 | 2.2 | 0.0 | +0.0 | -0.0 |
| Rastgele | 27/175 | 36 | 27 | 24 | 24 / 18 / 43 | 5.7 | 1.0 | 1.6 | +0.6 | -0.1 |

Tüm profiller: Can 71, Tokluk 53, Susuzluk 53, Altın 35.

## 3. Ölüm oranı (güne göre) ve en tehlikeli sahneler

| Profil | Gün 1 | Gün 2 | Gün 3 |
|---|---|---|---|
| Temkinli | 0.0% | 0.0% | 0.0% |
| Riskçi/Yağmacı | 0.0% | 15.0% | 13.5% |
| Sohbetçi/Dedektif | 0.0% | 0.0% | 7.5% |
| Rastgele | 0.0% | 12.5% | 74.0% |

En çok ölünen sahneler:
- `d3_s19_kul_muritleri_baskini`: 35 ölüm (4.4%)
- `d3_s18_vaelin_gizli_odasi`: 15 ölüm (1.9%)
- `d2_s19_sapel_mahzeni`: 14 ölüm (1.8%)
- `d3_s17_mahzen_tuzagi`: 14 ölüm (1.8%)
- `d3_s20_yanan_sokaklar`: 11 ölüm (1.4%)
- `d3_s13_mahzen_yolu`: 11 ölüm (1.4%)
- `d3_s11_lonca_kethudasi`: 10 ölüm (1.2%)
- `d3_s16_zar_sahipleri_dosyasi`: 9 ölüm (1.1%)

Ölüm nedeni (Tokluk/Susuzluk 0 iken mi, yoksa doğrudan hasarla mı):

| Profil | Açlık/Susuzluk | Hasar (zar/seçim) |
|---|---|---|
| Temkinli | 0 | 0 |
| Riskçi/Yağmacı | 10 | 47 |
| Sohbetçi/Dedektif | 15 | 0 |
| Rastgele | 139 | 34 |

### Tokluk/Susuzluk krizi (kaynak 0'a düşünce -15 Can)

| Profil | Ort. açlık krizi | Ort. susuzluk krizi | Kriz yaşayan koşu | Çanta taşması (eşya anında kullanıldı) |
|---|---|---|---|---|
| Temkinli | 0.00 | 0.00 | 0% | 2.00 |
| Riskçi/Yağmacı | 0.01 | 0.27 | 13% | 3.61 |
| Sohbetçi/Dedektif | 0.66 | 0.00 | 10% | 3.38 |
| Rastgele | 0.55 | 2.15 | 75% | 1.93 |

## 4. Zar dağılımı

| Profil | Ort. zar / koşu | Felaket 1–6 | Kötü 7–15 | Nötr 16–25 | Başarı 26–33 | Kritik 34–36 | Harcanan jeton |
|---|---|---|---|---|---|---|---|
| Temkinli | 1.0 | 3% | 16% | 30% | 30% | 21% | 0.5 |
| Riskçi/Yağmacı | 59.5 | 12% | 23% | 29% | 23% | 12% | 8.0 |
| Sohbetçi/Dedektif | 2.0 | 2% | 20% | 32% | 24% | 22% | 1.1 |
| Rastgele | 26.3 | 17% | 25% | 27% | 22% | 9% | 0.0 |

## 5. Ekonomi

| Profil | Kazanılan altın / koşu | Harcanan altın / koşu | Harcama oranı | Gün 3 sonu altın (ort / p90 / max) |
|---|---|---|---|---|
| Temkinli | 35 | 71 | 202% | 14 / 22 / 22 |
| Riskçi/Yağmacı | 138 | 96 | 69% | 95 / 153 / 262 |
| Sohbetçi/Dedektif | 31 | 69 | 225% | 11 / 24 / 34 |
| Rastgele | 75 | 92 | 124% | 24 / 43 / 184 |

Tüketilebilir kullanımı (ortalama / koşu): su_matarasi 1.7, kurutulmus_et 0.9, sifa_merhemi 0.2, panzehir 0.1

## 6. Sahne erişimi

- Hiç girilmeyen sahne: **0** / 87
- %1'den az koşuda girilen sahneler: `d3_s20b_cati_kacisi` (2)

Profil bazında hiç girilmeyen sahneler:
- Temkinli: 11 → `d1_s10b_arka_patika`, `d1_s15_varn_minnet`, `d1_s15_varn_yarim`, `d1_s24a_gizli_patika`, `d2_s07b_yuna_kestirmesi`, `d2_s14b_lagim_gecidi`, `d2_s21b_arka_kacis`, `d3_s02b_arka_sokak`, `d3_s14b_yan_gecit`, `d3_s20_yanan_sokaklar`, `d3_s20b_cati_kacisi`
- Riskçi/Yağmacı: 6 → `d1_s10b_arka_patika`, `d1_s24b_kervan_yolu`, `d3_s02b_arka_sokak`, `d3_s14_lonca_mahzeni`, `d3_s20b_cati_kacisi`, `d3_s20c_tuzak_kacisi`
- Sohbetçi/Dedektif: 10 → `d1_s10b_arka_patika`, `d1_s15_varn_minnet`, `d1_s15_varn_yarim`, `d1_s24a_gizli_patika`, `d2_s07b_yuna_kestirmesi`, `d3_s02b_arka_sokak`, `d3_s14b_yan_gecit`, `d3_s20_yanan_sokaklar`, `d3_s20b_cati_kacisi`, `d3_s20c_tuzak_kacisi`
- Rastgele: 0

Dallanma kullanımı (tüm koşularda sahneye giriş oranı):
- `d1_s10b_arka_patika`: 9% (gün içine giren koşuların %9%'i)
- `d1_s24a_gizli_patika`: 38% (gün içine giren koşuların %38%'i)
- `d1_s24b_kervan_yolu`: 62% (gün içine giren koşuların %62%'i)
- `d2_s07b_yuna_kestirmesi`: 28% (gün içine giren koşuların %28%'i)
- `d2_s14b_lagim_gecidi`: 24% (gün içine giren koşuların %24%'i)
- `d2_s21b_arka_kacis`: 18% (gün içine giren koşuların %18%'i)
- `d3_s02b_arka_sokak`: 6% (gün içine giren koşuların %6%'i)
- `d3_s14b_yan_gecit`: 26% (gün içine giren koşuların %28%'i)
- `d3_s20b_cati_kacisi`: 0% (gün içine giren koşuların %0%'i)
- `d3_s20c_tuzak_kacisi`: 25% (gün içine giren koşuların %27%'i)
- `d2_s07_muhafiz_pell_barikati`: 72% (gün içine giren koşuların %72%'i)
- `d2_s22_pusudan_sonra`: 76% (gün içine giren koşuların %76%'i)
- `d3_s02_ilan_duvari`: 86% (gün içine giren koşuların %92%'i)
- `d3_s14_lonca_mahzeni`: 58% (gün içine giren koşuların %63%'i)
- `d3_s20_yanan_sokaklar`: 25% (gün içine giren koşuların %26%'i)
- `d1_s10_terk_degirmen`: 91% (gün içine giren koşuların %91%'i)
- `d1_s17_kul_ovasi`: 96% (gün içine giren koşuların %96%'i)
- `d2_s14_karantina_kapisi`: 99% (gün içine giren koşuların %99%'i)

## 7. Seçim kapsamı

- Toplam seçim: 548; hiç görünür olmayan (bayrak/yetenek/kilit koşulu hiç sağlanmayan): **5**
  - `d2_s14_karantina_kapisi/c14_panzehir`, `d3_s01_kervan_kavsagi/c01_sepet_yolu`, `d3_s14_lonca_mahzeni/c14_kule_anahtari`, `d3_s14_lonca_mahzeni/c14_kefe_isareti`, `d3_s18_vaelin_gizli_odasi/c18_vesk_bilgisi`
- Görünür olup hiç seçilmeyen: **25**
  - `d2_s14_karantina_kapisi/c14_garrik_sozu`, `d2_s18_batik_sapel_nefi/c18_kule_anahtari`, `d2_s18_batik_sapel_nefi/c18_dua`, `d2_s25_kervan_kavsagi_surlari/c25_sepet`, `d3_s01_kervan_kavsagi/c01_figur_vaadi`, `d3_s01_kervan_kavsagi/c01_kapi_lutfu`, `d3_s02_ilan_duvari/c02_kul_damgasi_sar`, `d3_s04_bilgi_simsari_orlu/c04_sevra_haber`, `d3_s06_tilsim_carsisi/c06_kefe_feneri`, `d3_s10_yoldas_adaylari/c10_pip_borc`, `d3_s11_lonca_kethudasi/c11_vesk`, `d3_s18_vaelin_gizli_odasi/c18_defter_santaj`, `d3_s19_kul_muritleri_baskini/c19_sahte_zar`, `d3_s19_kul_muritleri_baskini/c19_kul_damgasi`, `d3_s20_yanan_sokaklar/c20_ilan_pelerin`, `d3_s20b_cati_kacisi/c20b_in`, `d3_s20c_tuzak_kacisi/c20c_telleri_dinle`, `d3_s20c_tuzak_kacisi/c20c_tuzak_boz`, `d3_s21_kanalizasyon_girisi/c21_orlu`, `d3_s21_kanalizasyon_girisi/c21_pip_kafes`, `d3_s23_tunelin_kuru_odasi/c23_kefe_muhru`, `d3_s24_orman_siniri_yolu/c24_defter`, `d3_s25_fisilti_korusu_siniri/c25_pip_adi`, `d3_s25_fisilti_korusu_siniri/c25_figuru_bekle`, `d3_s25_fisilti_korusu_siniri/c25_orman_cagri`

### Hiç görünür olmayan seçimlerin gerekçesi

- `d2_s14_karantina_kapisi/c14_panzehir`: `veba_bulasti` ← `c11_hastalara_yardim`, `c11_olu_cebi`, `c14_gizli_gecit`; `panzehir_alindi` ← `c15_panzehir`
- `d3_s01_kervan_kavsagi/c01_sepet_yolu`: `sepet_kapisindan_girildi` ← `c25_sepet`
- `d3_s14_lonca_mahzeni/c14_kule_anahtari`: `kule_anahtari_kapagi_acti` ← `c18_kule_anahtari`
- `d3_s14_lonca_mahzeni/c14_kefe_isareti`: `mahzen_kefe_isareti` ← `c13_gizli_gecit`
- `d3_s18_vaelin_gizli_odasi/c18_vesk_bilgisi`: `vael_vesk_bilgisi` ← `c11_vesk`

### Yetenek kapılı seçimlerin erişilebilirliği (Kamp Ateşi puanı gün sonunda verilir: Gün N'de N-1 puan)

- `d2_s18_batik_sapel_nefi/c18_run_oku`: `irfan_kaderin_nabzi` (kademe 1) → o gün 1 puan → OK
- `d3_s16_zar_sahipleri_dosyasi/c16_run_oku`: `irfan_run_okuyucu` (kademe 2) → o gün 2 puan → OK
- `d3_s25_fisilti_korusu_siniri/c25_run_oku`: `irfan_run_okuyucu` (kademe 2) → o gün 2 puan → OK

## 8. Takılma / döngü

- Takılan koşu yok (her durumda seçilebilir bir seçenek vardı; döngü tespit edilmedi).

## 9. Otomatik bulgular

- Ölüm yok: Temkinli profilinde ölüm oranı %0 (zorluk düşük olabilir).
- **Yüksek ölüm**: Riskçi/Yağmacı profilinde ölüm oranı %28.
- **Yüksek ölüm**: Rastgele profilinde ölüm oranı %86.
- 5 seçim hiçbir koşuda görünür olmadı (bayrak zinciri kopuk olabilir).
