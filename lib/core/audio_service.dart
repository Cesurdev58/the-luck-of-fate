/// Prosedürel ses efektleri, döngülü ortam sesleri ve fon müziği (BGM) için tek merkezli ses servisi.
///
/// * 3 bağımsız kanaldan çalar:
///   - **SFX**: kısa ses efektleri için 4'lü oynatıcı havuzu
///   - **Ambient**: döngülü ortam sesi oynatıcısı (yumuşak geçişli)
///   - **BGM**: döngülü fon müziği oynatıcısı (yumuşak geçişli)
/// * Sessiz (mute) tercihi `SharedPreferences` ile kalıcıdır.
/// * Eksik ses dosyaları (ör. henüz eklenmemiş `bgm/*.mp3` dosyaları) veya test ortamı
///   (`flutter test`) asla hata fırlatmaz: sessizce atlanır ya da no-op arka uca düşer.
library;

import 'dart:io' show Platform;

import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart' show AppLifecycleState;
import 'package:shared_preferences/shared_preferences.dart';

/// Kısa ses efektleri (`assets/audio/<dosya>`).
enum Sfx {
  uiClick('ui_click.wav', 0.55),
  pageTurn('page_turn.wav', 0.6),
  diceRoll('dice_roll.wav', 0.8),
  diceDisaster('dice_disaster.wav', 0.9),
  diceGood('dice_good.wav', 0.75),
  diceCrit('dice_crit.wav', 0.9),
  coinClink('coin_clink.wav', 0.7),
  itemUse('item_use.wav', 0.7),
  heartbeat('sfx_heartbeat.wav', 0.75),
  whisperStinger('sfx_whisper.wav', 0.65),
  horrorRiser('sfx_horror_riser.wav', 0.72),
  metalScrape('sfx_metal_scrape.wav', 0.65),
  bellToll('sfx_bell_toll.wav', 0.70),
  crowScreech('sfx_crow.wav', 0.60),
  damageHit('sfx_damage.wav', 0.80),
  deathBell('sfx_death.wav', 0.85);

  const Sfx(this.file, this.volume);

  final String file;
  final double volume;
}

/// Döngülü ortam sesleri (`assets/audio/<dosya>`).
enum Ambient {
  wind('ambient_wind.wav', 0.35),
  campfire('ambient_campfire.wav', 0.45),
  tavern('ambient_tavern.wav', 0.35),
  swamp('ambient_swamp.wav', 0.38),
  cave('ambient_cave.wav', 0.38),
  storm('ambient_storm.wav', 0.42),
  fire('ambient_fire.wav', 0.42),
  whispers('ambient_whispers.wav', 0.36),
  heartbeat('ambient_heartbeat.wav', 0.40),
  river('ambient_river.wav', 0.36),
  forest('ambient_forest.wav', 0.36),
  church('ambient_church.wav', 0.38),
  crowd('ambient_crowd.wav', 0.30),
  drip('ambient_drip.wav', 0.40),
  gong('ambient_gong.wav', 0.36),
  night('ambient_night.wav', 0.34);

  const Ambient(this.file, this.volume);

  final String file;
  final double volume;
}

/// Döngülü fon müziği parçaları (`assets/audio/<dosya>`).
enum BgmTrack {
  kulKoyu('bgm/bgm_kul_koyu.m4a', 0.34),
  sehirHan('bgm/bgm_sehir_han.m4a', 0.32),
  sisKoru('bgm/bgm_sis_koru.m4a', 0.34),
  mahzen('bgm/bgm_mahzen.m4a', 0.32),
  catisma('bgm/bgm_catisma.m4a', 0.36),
  finalTema('bgm/bgm_final.m4a', 0.35),
  yolculuk('bgm/bgm_yolculuk.m4a', 0.32),
  manastir('bgm/bgm_manastir.m4a', 0.34),
  kule('bgm/bgm_kule.m4a', 0.34),
  hukum('bgm/bgm_hukum.m4a', 0.35),
  kamp('bgm/bgm_kamp.m4a', 0.30),
  ruya('bgm/bgm_ruya.m4a', 0.32);

  const BgmTrack(this.file, this.volume);

  final String file;
  final double volume;
}

/// Gerçek oynatıcıyı soyutlar (test için sahte arka uç yazılabilir).
abstract class AudioBackend {
  Future<void> playSfx(Sfx sfx);
  Future<void> startAmbient(Ambient ambient);
  Future<void> stopAmbient();
  Future<void> startBgm(BgmTrack track);
  Future<void> stopBgm();
}

/// Hiçbir şey çalmayan güvenli arka uç (testler, desteklenmeyen platformlar).
class NoopAudioBackend implements AudioBackend {
  const NoopAudioBackend();

  @override
  Future<void> playSfx(Sfx sfx) async {}

  @override
  Future<void> startAmbient(Ambient ambient) async {}

  @override
  Future<void> stopAmbient() async {}

  @override
  Future<void> startBgm(BgmTrack track) async {}

  @override
  Future<void> stopBgm() async {}
}

/// `audioplayers` tabanlı arka uç:
/// * SFX için 4'lü oynatıcı havuzu
/// * Ortam (Ambient) için döngülü oynatıcı + ~500 ms yumuşak geçiş
/// * Fon müziği (BGM) için döngülü oynatıcı + ~500 ms yumuşak geçiş
class PlatformAudioBackend implements AudioBackend {
  PlatformAudioBackend({
    this.fadeDuration = const Duration(milliseconds: 500),
    @visibleForTesting Future<bool> Function(String assetPath)? assetExists,
  }) : _assetExistsOverride = assetExists;

  static const int _poolSize = 4;
  static const int _fadeSteps = 5;

  /// Geçiş toplam süresi (yarısı fade-out, yarısı fade-in).
  final Duration fadeDuration;
  final Future<bool> Function(String assetPath)? _assetExistsOverride;

  final List<AudioPlayer> _pool = [];
  int _next = 0;

  AudioPlayer? _ambient;
  Ambient? _activeAmbient;
  double _ambientVolume = 0;
  bool _ambientPlaying = false;
  int _ambientOp = 0;

  AudioPlayer? _bgm;
  BgmTrack? _activeBgmTrack;
  double _bgmVolume = 0;
  bool _bgmPlaying = false;
  int _bgmOp = 0;

  double _bgmScale = 1.0;
  double _ambientScale = 1.0;
  double _sfxScale = 1.0;

  Set<String>? _knownAssets;
  bool _contextConfigured = false;

  double _scaledBgm(BgmTrack track) => (track.volume * _bgmScale).clamp(0.0, 1.0);
  double _scaledAmbient(Ambient ambient) =>
      (ambient.volume * _ambientScale).clamp(0.0, 1.0);
  double _scaledSfx(Sfx sfx) => (sfx.volume * _sfxScale).clamp(0.0, 1.0);

  /// BGM, ortam sesi ve SFX kanal ses çarpanlarını (`0.0..1.0`) günceller.
  Future<void> setChannelVolumes({
    double? bgm,
    double? ambient,
    double? sfx,
  }) async {
    if (bgm != null) {
      _bgmScale = bgm.clamp(0.0, 1.0);
      if (_bgmPlaying && _bgm != null && _activeBgmTrack != null) {
        final target = _scaledBgm(_activeBgmTrack!);
        _bgmVolume = target;
        await _bgm!.setVolume(target);
      }
    }
    if (ambient != null) {
      _ambientScale = ambient.clamp(0.0, 1.0);
      if (_ambientPlaying && _ambient != null && _activeAmbient != null) {
        final target = _scaledAmbient(_activeAmbient!);
        _ambientVolume = target;
        await _ambient!.setVolume(target);
      }
    }
    if (sfx != null) {
      _sfxScale = sfx.clamp(0.0, 1.0);
    }
  }

  /// Tüm alt `AudioPlayer` örneklerini durdurup bellekten temizler.
  Future<void> dispose() async {
    ++_ambientOp;
    ++_bgmOp;
    for (final p in _pool) {
      await p.dispose();
    }
    _pool.clear();
    _next = 0;
    await _ambient?.dispose();
    _ambient = null;
    _activeAmbient = null;
    _ambientPlaying = false;
    _ambientVolume = 0;
    await _bgm?.dispose();
    _bgm = null;
    _activeBgmTrack = null;
    _bgmPlaying = false;
    _bgmVolume = 0;
  }

  Future<void> _ensureAudioContext() async {
    if (_contextConfigured) {
      return;
    }
    _contextConfigured = true;
    if (!kIsWeb && Platform.environment.containsKey('FLUTTER_TEST')) {
      return;
    }
    try {
      await AudioPlayer.global.setAudioContext(
        AudioContextConfig(
          focus: AudioContextConfigFocus.mixWithOthers,
        ).build(),
      );
    } catch (_) {
      // Platform desteği veya test ortamında sessizce atlanır.
    }
  }

  Future<AudioPlayer> _acquireSfxPlayer() async {
    if (_pool.length < _poolSize) {
      final p = AudioPlayer();
      await p.setReleaseMode(ReleaseMode.stop);
      _pool.add(p);
      return p;
    }
    final p = _pool[_next];
    _next = (_next + 1) % _poolSize;
    return p;
  }

  Future<Set<String>> _loadKnownAssets() async {
    return _knownAssets ??= (await AssetManifest.loadFromAssetBundle(
      rootBundle,
    )).listAssets().toSet();
  }

  /// Asset paketinde dosyanın bulunup bulunmadığını kontrol eder.
  /// Manifest okunamazsa `true` döner (çalma denemesi `_safe` içinde korunur).
  Future<bool> _assetExists(String assetPath) async {
    if (_assetExistsOverride != null) {
      return _assetExistsOverride(assetPath);
    }
    try {
      final assets = await _loadKnownAssets();
      return assets.contains(assetPath);
    } catch (_) {
      return true;
    }
  }

  /// Özel `.mp3` eklendiyse onu, yoksa üretilen `.m4a` BGM dosyasını seçer.
  Future<String?> _resolveBgmAsset(BgmTrack track) async {
    final defaultPath = 'audio/${track.file}';
    final mp3Path = 'audio/${track.file.replaceFirst('.m4a', '.mp3')}';
    if (_assetExistsOverride != null) {
      if (await _assetExistsOverride('assets/$mp3Path')) {
        return mp3Path;
      }
      if (await _assetExistsOverride('assets/$defaultPath')) {
        return defaultPath;
      }
      return null;
    }
    try {
      final assets = await _loadKnownAssets();
      if (assets.contains('assets/$mp3Path')) {
        return mp3Path;
      }
      if (assets.contains('assets/$defaultPath')) {
        return defaultPath;
      }
      return null;
    } catch (_) {
      return defaultPath;
    }
  }

  Future<void> _fadeVolume({
    required AudioPlayer player,
    required double from,
    required double to,
    required Duration duration,
    required bool Function() isCancelled,
    required void Function(double) onVolume,
  }) async {
    if (duration <= Duration.zero || _fadeSteps <= 0) {
      if (!isCancelled()) {
        onVolume(to);
        await player.setVolume(to);
      }
      return;
    }
    final stepDelay = Duration(
      microseconds: duration.inMicroseconds ~/ _fadeSteps,
    );
    for (var i = 1; i <= _fadeSteps; i++) {
      if (isCancelled()) {
        return;
      }
      final v = from + (to - from) * (i / _fadeSteps);
      onVolume(v);
      await player.setVolume(v);
      if (i < _fadeSteps) {
        await Future<void>.delayed(stepDelay);
      }
    }
  }

  Duration get _halfFade =>
      Duration(microseconds: fadeDuration.inMicroseconds ~/ 2);

  Future<AudioPlayer> _obtainLoopPlayer(
    AudioPlayer? current,
    void Function(AudioPlayer) assign,
  ) async {
    if (current != null) {
      return current;
    }
    final created = AudioPlayer();
    await created.setReleaseMode(ReleaseMode.loop);
    assign(created);
    return created;
  }

  @override
  Future<void> playSfx(Sfx sfx) async {
    final path = 'audio/${sfx.file}';
    if (!await _assetExists('assets/$path')) {
      return;
    }
    await _ensureAudioContext();
    final player = await _acquireSfxPlayer();
    await player.stop();
    await player.play(AssetSource(path), volume: _scaledSfx(sfx));
  }

  @override
  Future<void> startAmbient(Ambient ambient) async {
    final op = ++_ambientOp;
    bool cancelled() => op != _ambientOp;

    final path = 'audio/${ambient.file}';
    if (!await _assetExists('assets/$path') || cancelled()) {
      return;
    }
    await _ensureAudioContext();
    if (cancelled()) {
      return;
    }

    final player = await _obtainLoopPlayer(_ambient, (p) => _ambient = p);

    if (_ambientPlaying && _ambientVolume > 0) {
      await _fadeVolume(
        player: player,
        from: _ambientVolume,
        to: 0,
        duration: _halfFade,
        isCancelled: cancelled,
        onVolume: (v) => _ambientVolume = v,
      );
      if (cancelled()) {
        return;
      }
      await player.stop();
      _ambientPlaying = false;
    }

    if (cancelled()) {
      return;
    }

    _activeAmbient = ambient;
    _ambientVolume = 0;
    await player.play(AssetSource(path), volume: 0);
    _ambientPlaying = true;

    await _fadeVolume(
      player: player,
      from: 0,
      to: _scaledAmbient(ambient),
      duration: _halfFade,
      isCancelled: cancelled,
      onVolume: (v) => _ambientVolume = v,
    );
  }

  @override
  Future<void> stopAmbient() async {
    final op = ++_ambientOp;
    bool cancelled() => op != _ambientOp;

    final player = _ambient;
    if (player == null) {
      return;
    }
    if (_ambientPlaying && _ambientVolume > 0) {
      await _fadeVolume(
        player: player,
        from: _ambientVolume,
        to: 0,
        duration: _halfFade,
        isCancelled: cancelled,
        onVolume: (v) => _ambientVolume = v,
      );
      if (cancelled()) {
        return;
      }
    }
    await player.stop();
    _ambientPlaying = false;
    _ambientVolume = 0;
  }

  @override
  Future<void> startBgm(BgmTrack track) async {
    final op = ++_bgmOp;
    bool cancelled() => op != _bgmOp;

    final path = await _resolveBgmAsset(track);
    if (path == null || cancelled()) {
      return;
    }
    await _ensureAudioContext();
    if (cancelled()) {
      return;
    }

    final player = await _obtainLoopPlayer(_bgm, (p) => _bgm = p);

    if (_bgmPlaying && _bgmVolume > 0) {
      await _fadeVolume(
        player: player,
        from: _bgmVolume,
        to: 0,
        duration: _halfFade,
        isCancelled: cancelled,
        onVolume: (v) => _bgmVolume = v,
      );
      if (cancelled()) {
        return;
      }
      await player.stop();
      _bgmPlaying = false;
    }

    if (cancelled()) {
      return;
    }

    _activeBgmTrack = track;
    _bgmVolume = 0;
    await player.play(AssetSource(path), volume: 0);
    _bgmPlaying = true;

    await _fadeVolume(
      player: player,
      from: 0,
      to: _scaledBgm(track),
      duration: _halfFade,
      isCancelled: cancelled,
      onVolume: (v) => _bgmVolume = v,
    );
  }

  @override
  Future<void> stopBgm() async {
    final op = ++_bgmOp;
    bool cancelled() => op != _bgmOp;

    final player = _bgm;
    if (player == null) {
      return;
    }
    if (_bgmPlaying && _bgmVolume > 0) {
      await _fadeVolume(
        player: player,
        from: _bgmVolume,
        to: 0,
        duration: _halfFade,
        isCancelled: cancelled,
        onVolume: (v) => _bgmVolume = v,
      );
      if (cancelled()) {
        return;
      }
    }
    await player.stop();
    _bgmPlaying = false;
    _bgmVolume = 0;
  }
}

class AudioService extends ChangeNotifier {
  AudioService({AudioBackend? backend})
    : _backend = backend ?? _defaultBackend();

  /// Uygulama genelinde paylaşılan örnek.
  static final AudioService instance = AudioService();

  static const String mutedPrefKey = 'audio_muted';

  static AudioBackend _defaultBackend() {
    try {
      if (!kIsWeb && Platform.environment.containsKey('FLUTTER_TEST')) {
        return const NoopAudioBackend();
      }
      return PlatformAudioBackend();
    } catch (_) {
      return const NoopAudioBackend();
    }
  }

  AudioBackend _backend;
  bool _muted = false;
  bool _loaded = false;
  bool _backgrounded = false;
  Ambient? _desiredAmbient;
  BgmTrack? _desiredBgm;

  bool get muted => _muted;
  bool get loaded => _loaded;
  bool get backgrounded => _backgrounded;

  /// İstenen (sessize alınmış olsa bile hatırlanan) ortam sesi.
  Ambient? get desiredAmbient => _desiredAmbient;

  /// İstenen (sessize alınmış olsa bile hatırlanan) fon müziği parçası.
  BgmTrack? get desiredBgm => _desiredBgm;

  /// Arka ucu değiştirir (test/özel platform).
  // ignore: use_setters_to_change_properties
  void useBackend(AudioBackend backend) => _backend = backend;

  /// Kayıtlı sessiz tercihini okur. Eklenti yoksa/hata olursa sessizce atlanır.
  Future<void> init() async {
    if (_loaded) {
      return;
    }
    try {
      final prefs = await SharedPreferences.getInstance();
      _muted = prefs.getBool(mutedPrefKey) ?? false;
    } catch (_) {
      _muted = false;
    }
    _loaded = true;
    notifyListeners();
  }

  Future<void> setMuted(bool value) async {
    if (_muted == value && _loaded) {
      return;
    }
    _muted = value;
    _loaded = true;
    notifyListeners();
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setBool(mutedPrefKey, value);
    } catch (_) {
      // Kalıcılık başarısız olsa da oturum içi tercih geçerlidir.
    }
    if (value) {
      await _safe(_backend.stopAmbient);
      await _safe(_backend.stopBgm);
    } else if (!_backgrounded) {
      if (_desiredAmbient != null) {
        final a = _desiredAmbient!;
        await _safe(() => _backend.startAmbient(a));
      }
      if (_desiredBgm != null) {
        final b = _desiredBgm!;
        await _safe(() => _backend.startBgm(b));
      }
    }
  }

  Future<void> toggleMute() => setMuted(!_muted);

  /// Uygulama arka plana alınınca döngülü kanalları durdurur; ön plana dönünce devam ettirir.
  Future<void> handleLifecycleChange(AppLifecycleState state) async {
    switch (state) {
      case AppLifecycleState.paused:
      case AppLifecycleState.inactive:
      case AppLifecycleState.hidden:
      case AppLifecycleState.detached:
        if (_backgrounded) {
          return;
        }
        _backgrounded = true;
        if (!_muted) {
          await _safe(_backend.stopAmbient);
          await _safe(_backend.stopBgm);
        }
      case AppLifecycleState.resumed:
        if (!_backgrounded) {
          return;
        }
        _backgrounded = false;
        if (!_muted) {
          if (_desiredAmbient != null) {
            final a = _desiredAmbient!;
            await _safe(() => _backend.startAmbient(a));
          }
          if (_desiredBgm != null) {
            final b = _desiredBgm!;
            await _safe(() => _backend.startBgm(b));
          }
        }
    }
  }

  /// Kısa bir ses efekti çalar (sessizdeyse ya da arka plandaysa hiçbir şey yapmaz).
  Future<void> playSfx(Sfx sfx) async {
    if (_muted || _backgrounded) {
      return;
    }
    await _safe(() => _backend.playSfx(sfx));
  }

  /// Döngülü ortam sesini başlatır; aynı ses zaten isteniyorsa yeniden başlatmaz.
  Future<void> playAmbient(Ambient ambient) async {
    if (_desiredAmbient == ambient) {
      return;
    }
    _desiredAmbient = ambient;
    if (_muted || _backgrounded) {
      return;
    }
    await _safe(() => _backend.startAmbient(ambient));
  }

  Future<void> stopAmbient() async {
    _desiredAmbient = null;
    await _safe(_backend.stopAmbient);
  }

  /// Döngülü fon müziğini başlatır; aynı parça zaten isteniyorsa yeniden başlatmaz.
  Future<void> playBgm(BgmTrack track) async {
    if (_desiredBgm == track) {
      return;
    }
    _desiredBgm = track;
    if (_muted || _backgrounded) {
      return;
    }
    await _safe(() => _backend.startBgm(track));
  }

  Future<void> stopBgm() async {
    _desiredBgm = null;
    await _safe(_backend.stopBgm);
  }

  /// Kanal ses seviyelerini (`0.0..1.0`) günceller (yalnızca [PlatformAudioBackend]).
  Future<void> setChannelVolumes({
    double? bgm,
    double? ambient,
    double? sfx,
  }) async {
    final b = _backend;
    if (b is PlatformAudioBackend) {
      await _safe(() => b.setChannelVolumes(bgm: bgm, ambient: ambient, sfx: sfx));
    }
  }

  /// Oynatıcı kaynaklarını temizler (yalnızca [PlatformAudioBackend]).
  Future<void> disposePlayers() async {
    final b = _backend;
    if (b is PlatformAudioBackend) {
      await _safe(b.dispose);
    }
  }

  Future<void> _safe(Future<void> Function() action) async {
    try {
      await action();
    } catch (e) {
      if (kDebugMode) {
        debugPrint('AudioService: ses çalınamadı ($e)');
      }
    }
  }
}
