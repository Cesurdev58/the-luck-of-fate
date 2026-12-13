/// Ortak mekân eşlemesi: aynı yerde geçen sahneler tek arka plan görselini paylaşır.
///
/// Sahne verisindeki `background_id` değişmez (ses ve atmosfer eşlemeleri onu kullanır);
/// yalnız görsel dosyası bu tabloyla çözülür. Bir sahneye özel görsel eklenince
/// o satırı buradan silmek yeterlidir.
library;

const Map<String, String> backgroundAliases = {
  // 2. Gün — bataklık ve karantina
  'batak_tahta_yol': 'sisli_bataklik_siniri',
  'curuk_sazlik': 'sisli_bataklik_siniri',
  'derin_bataklik': 'sisli_bataklik_siniri',
  'karantina_isaret_taslari': 'sisli_bataklik_siniri',
  'kara_su_kanali': 'kayikci_iskelesi',
  'karsi_kiyi_kampi': 'kayikci_iskelesi',
  'batak_rehber_kulubesi': 'batak_kulubesi',
  'batak_gece_kulubesi': 'batak_kulubesi',
  'karantina_barikati': 'karantina_kapisi',
  'karantina_kapisi_yolu': 'karantina_kapisi',
  'kapi_ardi_avlusu': 'karantina_kapisi',
  'batik_sapel_girisi': 'batik_sapel',
  'batik_sapel_ici': 'batik_sapel',
  'sapel_cati_odasi': 'sapel_mahzeni',
  'kervan_yolu_cikisi': 'kervan_yolu',
  'kervan_kavsagi_yolu': 'kervan_yolu',
  // 3. Gün — Kervan Kavşağı
  'kervan_kavsagi_kapi_ici': 'kervan_kavsagi_surlari',
  'ilan_duvari': 'sehir_meydani',
  'altin_meydan': 'sehir_meydani',
  'kumar_sonrasi_sokak': 'sehir_meydani',
  'tilsim_carsisi': 'sehir_meydani',
  'altin_kadeh_hani': 'han_ici',
  'han_avlusu': 'han_ici',
  'kader_masasi_salonu': 'han_ici',
  'bilgi_simsari_odasi': 'han_ici',
  'yanan_lonca_salonu': 'lonca_salonu',
  'vael_gizli_odasi': 'lonca_salonu',
  'lonca_ambari': 'lonca_mahzeni',
  'lonca_mahzeni_yolu': 'lonca_mahzeni',
  'mahzen_koridoru': 'lonca_mahzeni',
  'yeralti_kapisi': 'lonca_mahzeni',
  'zar_sahipleri_odasi': 'gizli_arsiv',
  'kanalizasyon_girisi': 'tunel',
  'gizli_tunel': 'tunel',
  'tunelin_kuru_odasi': 'tunel',
  'orman_siniri_yolu': 'orman_siniri',
  'fisilti_korusu_siniri': 'orman_siniri',
  // 4. Gün — Fısıltı Korusu ve dağ geçidi
  'koru_cikisi': 'orman_siniri',
  'fisilti_korusu_ici': 'fisilti_korusu',
  'koru_yol_ayrimi': 'fisilti_korusu',
  'koru_sanri': 'fisilti_korusu',
  'koru_konvoy_yolu': 'fisilti_korusu',
  'koru_eski_kamp': 'koru_kampi',
  'koru_konvoy_kampi': 'koru_kampi',
  'koru_kamp_gecesi': 'koru_kampi',
  'koru_rehber_kulubesi': 'koru_kulube',
  'olu_mese_magarasi': 'kok_siginagi',
  'kok_siginagi_ic': 'kok_siginagi',
  'kok_kilitli_kutu': 'kok_siginagi',
  'koru_spor_batagi': 'spor_batagi',
  'koru_kemik_kokleri': 'kemik_kokleri',
  'dag_gecidi_yolu': 'dag_gecidi',
  'koru_ucurum_gecidi': 'dag_gecidi',
  'dag_gecidi_kampi': 'kamp_atesi',
  // 5. Gün — Kül Manastırı
  'kul_manastiri_gorunum': 'manastir_dis',
  'kul_manastiri_yamaci': 'manastir_dis',
  'kul_yamaci': 'manastir_dis',
  'manastir_gozlem': 'manastir_dis',
  'manastir_disi': 'manastir_dis',
  'hacilar_kapisi': 'manastir_girisi',
  'manastir_kapi_arka': 'manastir_girisi',
  'kemik_ocagi_baca': 'manastir_catilar',
  'eski_su_sarnici': 'tunel',
  'manastir_kacis': 'manastir_avlusu',
  'manastir_revir': 'manastir_ic',
  'manastir_yan_koridor': 'manastir_ic',
  'sevra_odasi': 'manastir_ic',
  'arsiv_inis': 'manastir_arsivi',
  'arsiv_koridoru': 'manastir_arsivi',
  'tablet_salonu': 'manastir_arsivi',
  'heykel_odasi': 'muhur_odasi',
  'ilk_muhur_odasi': 'muhur_odasi',
  'arsiv_muhur_odasi': 'muhur_odasi',
  'kirik_kopru_yamaci': 'kirik_kopru',
  'kirik_kopru_kampi': 'kamp_atesi',
  // 6. Gün — Kırık Köprü ve Siyah Kule
  'kirik_kopru_sabahi': 'kirik_kopru',
  'kirik_kopru_orta': 'kirik_kopru',
  'halk_meclisi': 'savas_kampi',
  'halk_barikati': 'savas_kampi',
  'kule_temelleri': 'ucurum_zincirleri',
  'kule_avlusu_girisi': 'kule_avlusu',
  'kule_kapisi': 'kule_avlusu',
  'kule_ici_giris': 'kule_ici',
  'kule_siginagi': 'kule_ici',
  // 7. Gün
  'siyah_kule_ic': 'kule_ici',
  'yanki_odasi_koy': 'kul_koyu_sokak',
  'yanki_odasi_batak': 'sisli_bataklik_siniri',
  'yanki_odasi_sehir': 'yanan_sokaklar',
  'zirve_merdiveni': 'kule_zirve_oncesi',
};

/// Bir sahnenin arka plan görselinin dosya adı (uzantısız).
String backgroundImageKey(String backgroundId) => backgroundAliases[backgroundId] ?? backgroundId;

/// Aynı karakterin farklı görünümleri için ortak portre.
const Map<String, String> portraitAliases = {
  'mira_sanrisi': 'mira',
  'vael_kule_onunde': 'lonca_kethudasi_vael',
};

/// Bir karakter portresinin dosya adı (uzantısız).
String portraitImageKey(String characterId) => portraitAliases[characterId] ?? characterId;
