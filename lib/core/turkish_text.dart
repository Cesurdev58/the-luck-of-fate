/// Türkçe büyük harf dönüşümü ve karakter görüntüleme adları.
library;

/// Türkçe alfabeye uygun büyük harf dönüşümü (`i` → `İ`, `ı` → `I`).
String toTurkishUpper(String text) {
  return text.replaceAll('i', 'İ').replaceAll('ı', 'I').toUpperCase();
}

/// 1–7. gün hikâye dosyalarındaki tüm `character_id` değerleri için Türkçe adlar.
const Map<String, String> kCharacterNames = {
  'arsivci_lenor': 'Arşivci Lenor',
  'basrahip_sesi': 'Başrahip',
  'bekci_ilse': 'Bekçi İlse',
  'bilgi_simsari_orlu': 'Bilgi Simsarı Orlu',
  'ciftci_garrik': 'Çiftçi Garrik',
  'cocuk_tilda': 'Tilda',
  'gezgin_kacakci_dagar': 'Kaçakçı Dağar',
  'halk_sozcusu_ilke': 'Halk Sözcüsü İlke',
  'hanci_borga': 'Hancı Borga',
  'hukum_tasi': 'Otuz Altı Yüzlü Hüküm',
  'kayikci_dorn': 'Kayıkçı Dorn',
  'kervanci_sabe': 'Kervancı Sabe',
  'kor_ozan_elden': 'Kör Ozan Elden',
  'lonca_kethudasi_vael': 'Kethüda Vael',
  'mezarci_oss': 'Mezarcı Oss',
  'mira': 'Mira',
  'mira_sanrisi': 'Mira (Sanrı)',
  'muhafiz_kaptan_varn': 'Kaptan Varn',
  'muhafiz_pell': 'Muhafız Pell',
  'murit_komutan_hesper': 'Komutan Hesper',
  'murit_rahip_tamsin': 'Rahip Tamsin',
  'murit_vesk': 'Elçi Vesk',
  'ot_toplayici_ysolde': 'Ot Toplayıcı Ysolde',
  'rahibe_sevra': 'Rahibe Sevra',
  'rehber_yuna': 'Rehber Yuna',
  'sifaci_yelda': 'Şifacı Yelda',
  'tas_muhafizi': 'Taş Muhafızı',
  'tas_ustasi_halvard': 'Taş Ustası Halvard',
  'tilsim_tuccari_zehra': 'Tılsım Tüccarı Zehra',
  'tunel_kacakcisi_bram': 'Tünel Kaçakçısı Bram',
  'vael_kule_onunde': 'Lonca Reisi Vael',
  'yargic_orwen': 'Yargıç Orwen',
  'yasli_hald': 'Yaşlı Hald',
  'yoldas_darya': 'Darya',
  'yoldas_marn': 'Marn',
  'yoldas_pip': 'Pip',
};

/// Verilen `character_id` için Türkçe görünen adı döndürür.
String characterDisplayName(String id) {
  final known = kCharacterNames[id];
  if (known != null) {
    return known;
  }
  return id
      .split('_')
      .where((p) => p.isNotEmpty)
      .map((p) => toTurkishUpper(p[0]) + p.substring(1))
      .join(' ');
}
