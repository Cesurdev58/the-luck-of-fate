/// Sahne verisinden (`audioId`, `backgroundId`, `id`, `day`, `isEnding`) uygun
/// `(BgmTrack, Ambient)` çiftini ve sahne giriş gerilim stinger'ını belirleyen saf ses eşleyici.
library;

import '../models/scene_model.dart';
import 'audio_service.dart';

/// Ana menü için varsayılan (BGM, ortam) çifti.
const (BgmTrack, Ambient) mainMenuAudio = (BgmTrack.kulKoyu, Ambient.wind);

/// Gün sonu Kamp Ateşi paneli için (BGM, ortam) çifti.
const (BgmTrack, Ambient) campfireAudio = (BgmTrack.kamp, Ambient.campfire);

const (BgmTrack, Ambient) endingAudio = (BgmTrack.finalTema, Ambient.wind);

/// Bir sahnenin müziği ve ortam sesi.
///
/// Ortam sesi önce sahnenin `audio_id` etiketinden (nehir, gong, org, damla…), yoksa mekândan seçilir.
/// Müzik mekâna ve güne göre seçilir; çatışma/tuzak sahneleri her zaman öndedir.
(BgmTrack, Ambient) resolveSceneAudio(SceneModel scene) {
  final audioKey = scene.audioId == null ? '' : _normalize(scene.audioId!);
  final bgKey = _normalize(scene.backgroundId);
  final idKey = _normalize(scene.id);
  final place = '$bgKey $idKey';

  if (scene.isEnding) {
    return (BgmTrack.finalTema, _hasAny('$audioKey $place', const ['kamp', 'ates']) ? Ambient.campfire : Ambient.wind);
  }
  if (bgKey.contains('mahzen_koridoru') || (place.contains('mahzen') && _hasAny(place, const ['tuzak', 'tuzagi']))) {
    return (BgmTrack.mahzen, Ambient.heartbeat);
  }
  final bgm = _bgmFor('$audioKey $place', scene.day);
  var ambient = _ambientForAudio(audioKey) ?? _ambientForPlace(place, bgm);
  // Hüküm salonundaki "zar masası" etiketi han uğultusu değil, taş salonun boğuk sessizliğidir.
  if (bgm == BgmTrack.hukum && (ambient == Ambient.tavern || ambient == Ambient.crowd)) ambient = Ambient.cave;
  // Çatışmada sıradan "rüzgâr" etiketi yerine mekânın çatışma ortamı (fırtına/yangın/kalp) duyulur.
  if (bgm == BgmTrack.catisma && ambient == Ambient.wind) ambient = _ambientForPlace(place, bgm);
  // Yeraltında yukarıdan gelen gong/rüzgâr etiketi yerine taşın kendi sesi.
  if (bgm == BgmTrack.mahzen && (ambient == Ambient.gong || ambient == Ambient.wind)) ambient = _ambientForPlace(place, bgm);
  return (bgm, ambient);
}

BgmTrack _bgmFor(String key, int day) {
  if (_hasAny(key, const ['yangin', 'yanan', 'pusu', 'tuzak', 'tuzagi', 'baskin', 'savas', 'kopru_ortasi', 'barikat', 'muhafiz', 'basrahip'])) {
    return BgmTrack.catisma;
  }
  if (_hasAny(key, const ['hukum', 'zirve', 'sunak', 'final'])) return BgmTrack.hukum;
  if (_hasAny(key, const ['mezarlik', 'kuyu'])) return BgmTrack.mahzen;
  if (_hasAny(key, const ['kul_koyu', 'kulube_ici', 'hald_', 'degirmen', 'gozcu'])) return BgmTrack.kulKoyu;
  if (_hasAny(key, const ['yanki', 'sanri', 'suret', 'ruya'])) return BgmTrack.ruya;
  if (_hasAny(key, const ['kamp', 'gun_sonu', 'gun4_sonu', 'gun5_sonu', 'gun6_sonu', 'siginagi_gece', 'ates_citirtisi'])) {
    return BgmTrack.kamp;
  }
  if (_hasAny(key, const ['kule', 'ucurum', 'ordugah', 'halk_'])) return BgmTrack.kule;
  if (_hasAny(key, const ['mahzen', 'arsiv', 'tunel', 'lagim', 'kanalizasyon', 'sarnic', 'kuyu', 'mezarlik', 'yeralti', 'muhur', 'tablet', 'heykel'])) {
    return BgmTrack.mahzen;
  }
  if (_hasAny(key, const ['manastir', 'revir', 'sevra_odasi', 'hacilar', 'kemik_ocagi'])) return BgmTrack.manastir;
  if (_hasAny(key, const ['han', 'pazar', 'meydan', 'carsi', 'sehir', 'lonca', 'zar_masasi', 'simsar', 'kumar', 'ilan_duvari', 'kervan_kavsagi_kapi'])) {
    return BgmTrack.sehirHan;
  }
  if (_hasAny(key, const ['bataklik', 'batak', 'sazlik', 'sapel', 'koru', 'orman', 'spor', 'karantina', 'veba', 'sis_'])) {
    return BgmTrack.sisKoru;
  }
  if (_hasAny(key, const ['yol', 'gecit', 'gecidi', 'kopru', 'yamac', 'ova', 'kervan', 'kiyi', 'iskele'])) return BgmTrack.yolculuk;
  return switch (day) {
    1 => BgmTrack.kulKoyu,
    2 || 4 => BgmTrack.sisKoru,
    3 => BgmTrack.sehirHan,
    5 => BgmTrack.manastir,
    6 => BgmTrack.kule,
    _ => BgmTrack.hukum,
  };
}

/// Sahne verisindeki ses etiketine göre ortam sesi (eşleşmezse `null`).
Ambient? _ambientForAudio(String a) {
  if (a.isEmpty) return null;
  if (_hasAny(a, const ['yangin'])) return Ambient.fire;
  if (_hasAny(a, const ['ates_citirtisi'])) return Ambient.campfire;
  if (_hasAny(a, const ['pusu_sessizlik'])) return Ambient.heartbeat;
  if (_hasAny(a, const ['ruya_fisilti', 'sis_fisilti', 'veba_inleme'])) return Ambient.whispers;
  if (_hasAny(a, const ['orman'])) return Ambient.forest;
  if (_hasAny(a, const ['nehir', 'kayik', 'dere'])) return Ambient.river;
  if (_hasAny(a, const ['gong', 'karantina_can'])) return Ambient.gong;
  if (_hasAny(a, const ['mahzen_damla', 'tunel_su', 'kuyu_su', 'arsiv_sessizlik'])) return Ambient.drip;
  if (_hasAny(a, const ['sapel', 'kilise'])) return Ambient.church;
  if (_hasAny(a, const ['pazar', 'meydan', 'sehir_kapisi'])) return Ambient.crowd;
  if (_hasAny(a, const ['han_', 'lonca_salonu', 'zar_masasi', 'simsar'])) return Ambient.tavern;
  if (_hasAny(a, const ['batak'])) return Ambient.swamp;
  if (_hasAny(a, const ['gece'])) return Ambient.night;
  if (_hasAny(a, const ['toprak_kurek'])) return Ambient.cave;
  if (_hasAny(a, const ['ruzgar', 'kervan_yolu', 'karga'])) return Ambient.wind;
  return null;
}

Ambient _ambientForPlace(String key, BgmTrack bgm) {
  if (_hasAny(key, const ['yangin', 'yanan'])) return Ambient.fire;
  if (_hasAny(key, const ['pusu', 'tuzak', 'tuzagi'])) return Ambient.heartbeat;
  if (_hasAny(key, const ['baskin', 'savas', 'kopru_ortasi', 'barikat', 'muhafiz', 'basrahip'])) return Ambient.storm;
  if (_hasAny(key, const ['veba', 'inleme'])) return Ambient.whispers;
  if (_hasAny(key, const ['mahzen', 'arsiv', 'tunel', 'lagim', 'kuyu', 'mezarlik', 'yeralti'])) return Ambient.cave;
  if (_hasAny(key, const ['kamp'])) return Ambient.campfire;
  if (_hasAny(key, const ['pazar', 'meydan', 'carsi'])) return Ambient.tavern;
  if (_hasAny(key, const ['han', 'sehir', 'lonca_salonu', 'zar_masasi', 'simsar', 'kumar'])) return Ambient.tavern;
  if (_hasAny(key, const ['bataklik', 'batak', 'sazlik', 'sapel', 'koru', 'orman', 'spor'])) return Ambient.swamp;
  if (_hasAny(key, const ['manastir'])) return Ambient.church;
  if (_hasAny(key, const ['kopru', 'nehir'])) return Ambient.river;
  return switch (bgm) {
    BgmTrack.mahzen => Ambient.cave,
    BgmTrack.manastir => Ambient.church,
    BgmTrack.ruya => Ambient.whispers,
    _ => Ambient.wind,
  };
}

Sfx? resolveSceneStinger(SceneModel scene) {
  if (scene.isEnding) {
    return scene.endingType == EndingType.death ? Sfx.deathBell : Sfx.bellToll;
  }
  final audioKey = scene.audioId == null ? '' : _normalize(scene.audioId!);
  final bgKey = _normalize(scene.backgroundId);
  final idKey = _normalize(scene.id);
  final combined = '$audioKey $bgKey $idKey';

  if (_hasAny(combined, const [
    'pusu',
    'baskin',
    'tuzak',
    'tuzagi',
    'yangin',
    'yanan',
    'veba',
    'inleme',
  ])) {
    return Sfx.horrorRiser;
  }
  if (_hasAny(combined, const [
    'ruya',
    'fisilti',
    'maske',
    'koru',
    'sis_yolu',
  ])) {
    return Sfx.whisperStinger;
  }
  if (_hasAny(combined, const [
    'mahzen',
    'arsiv',
    'tunel',
    'lagim',
    'yeralti',
    'barikat',
  ])) {
    return Sfx.metalScrape;
  }
  if (_hasAny(combined, const [
    'mezarlik',
    'karantina',
    'sapel',
    'hukum',
    'sunak',
    'can',
    'gong',
  ])) {
    return Sfx.bellToll;
  }
  if (_hasAny(combined, const ['karga', 'enkaz', 'kule', 'kul_koyu_sokak'])) {
    return Sfx.crowScreech;
  }

  return null;
}

bool _hasAny(String text, List<String> keywords) {
  for (final kw in keywords) {
    if (text.contains(kw)) {
      return true;
    }
  }
  return false;
}

String _normalize(String raw) {
  return raw
      .toLowerCase()
      .replaceAll('ı', 'i')
      .replaceAll('ğ', 'g')
      .replaceAll('ü', 'u')
      .replaceAll('ş', 's')
      .replaceAll('ö', 'o')
      .replaceAll('ç', 'c');
}
