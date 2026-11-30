/// Sahne verisinden (`audioId`, `backgroundId`, `id`, `day`, `isEnding`) uygun
/// `(BgmTrack, Ambient)` çiftini ve sahne giriş gerilim stinger'ını belirleyen saf ses eşleyici.
library;

import '../models/scene_model.dart';
import 'audio_service.dart';

/// Ana menü için varsayılan (BGM, ortam) çifti.
const (BgmTrack, Ambient) mainMenuAudio = (BgmTrack.kulKoyu, Ambient.wind);

/// Gün sonu Kamp Ateşi paneli için (BGM, ortam) çifti.
const (BgmTrack, Ambient) campfireAudio = (
  BgmTrack.finalTema,
  Ambient.campfire,
);

/// Oyun sonu / final paneli için (BGM, ortam) çifti.
const (BgmTrack, Ambient) endingAudio = (BgmTrack.finalTema, Ambient.wind);

/// Verilen [scene] için en uygun `(BgmTrack, Ambient)` çiftini döndürür.
///
/// Öncelik sırası:
/// 1. `scene.isEnding` ise final teması (`kamp`/`ates` geçiyorsa `campfire`, yoksa `wind`).
/// 2. `mahzen_koridoru` veya (`mahzen` + `tuzak`) sahneleri → `(mahzen, heartbeat)`.
/// 3. `scene.audioId` doluysa anahtar kelime eşleşmesi.
/// 4. `scene.backgroundId` üzerinde anahtar kelime eşleşmesi.
/// 5. `scene.id` üzerinde anahtar kelime eşleşmesi.
/// 6. `scene.day >= 7` ise final teması + rüzgâr.
/// 7. Varsayılan: `(BgmTrack.kulKoyu, Ambient.wind)`.
(BgmTrack, Ambient) resolveSceneAudio(SceneModel scene) {
  final audioKey = scene.audioId == null ? null : _normalize(scene.audioId!);
  final bgKey = _normalize(scene.backgroundId);
  final idKey = _normalize(scene.id);
  final combined = '${audioKey ?? ''} $bgKey $idKey';

  if (scene.isEnding) {
    final ambient = _hasAny(combined, const ['kamp', 'ates'])
        ? Ambient.campfire
        : Ambient.wind;
    return (BgmTrack.finalTema, ambient);
  }

  if (bgKey.contains('mahzen_koridoru') ||
      (combined.contains('mahzen') &&
          _hasAny(combined, const ['tuzak', 'tuzagi']))) {
    return (BgmTrack.mahzen, Ambient.heartbeat);
  }

  if (audioKey != null && audioKey.isNotEmpty) {
    final byAudio = _matchKeywords(audioKey);
    if (byAudio != null) {
      return byAudio;
    }
  }

  final byBg = _matchKeywords(bgKey);
  if (byBg != null) {
    return byBg;
  }

  final byId = _matchKeywords(idKey);
  if (byId != null) {
    return byId;
  }

  if (scene.day >= 7) {
    return (BgmTrack.finalTema, Ambient.wind);
  }

  return (BgmTrack.kulKoyu, Ambient.wind);
}

/// Sahneye girildiğinde atmosferi anında geren tek seferlik korku/gerilim SFX'ini döndürür.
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

(BgmTrack, Ambient)? _matchKeywords(String key) {
  // Çatışma / Yangın / Pusu / Baskın
  if (_hasAny(key, const ['yangin', 'yanan'])) {
    return (BgmTrack.catisma, Ambient.fire);
  }
  if (_hasAny(key, const ['pusu', 'tuzak', 'tuzagi'])) {
    return (BgmTrack.catisma, Ambient.heartbeat);
  }
  if (_hasAny(key, const [
    'baskin',
    'savas',
    'kopru_ortasi',
    'barikat',
    'muhafiz',
    'basrahip',
  ])) {
    return (BgmTrack.catisma, Ambient.storm);
  }

  // Psikolojik Korku / Veba / Sis Fısıltıları
  if (_hasAny(key, const ['veba', 'inleme', 'sis_fisilti'])) {
    return (BgmTrack.sisKoru, Ambient.whispers);
  }

  // Mahzen / Arşiv / Yeraltı / Mezarlık
  if (_hasAny(key, const [
    'mahzen',
    'arsiv',
    'tunel',
    'lagim',
    'kuyu',
    'mezarlik',
    'yeralti',
  ])) {
    return (BgmTrack.mahzen, Ambient.cave);
  }

  // Kamp / Hüküm / Sunak / Final
  if (_hasAny(key, const ['kamp', 'ates_citirtisi'])) {
    return (BgmTrack.finalTema, Ambient.campfire);
  }
  if (_hasAny(key, const ['hukum', 'sunak', 'final'])) {
    return (BgmTrack.finalTema, Ambient.wind);
  }

  // Şehir / Han / Pazar / Meydan / Çarşı
  if (_hasAny(key, const [
    'han',
    'pazar',
    'meydan',
    'carsi',
    'sehir',
    'lonca_salonu',
    'zar_masasi',
    'simsar',
    'kumar',
  ])) {
    return (BgmTrack.sehirHan, Ambient.tavern);
  }

  // Bataklık / Sazlık / Şapel / Koru / Orman / Spor
  if (_hasAny(key, const [
    'bataklik',
    'batak',
    'sazlik',
    'sapel',
    'koru',
    'orman',
    'spor',
  ])) {
    return (BgmTrack.sisKoru, Ambient.swamp);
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
