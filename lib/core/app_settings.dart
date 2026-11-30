/// Kalıcı kullanıcı ayarları: ses kanalı seviyeleri, daktilo hızı ve metin ölçeği.
library;

import 'package:flutter/foundation.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'audio_service.dart';

/// Diyalog daktilo animasyonu hız seçenekleri.
enum TypingSpeed {
  normal('normal', 'Normal'),
  fast('fast', 'Hızlı'),
  instant('instant', 'Anında');

  const TypingSpeed(this.key, this.label);

  final String key;
  final String label;

  static TypingSpeed fromKey(String? key) {
    for (final v in values) {
      if (v.key == key) {
        return v;
      }
    }
    return TypingSpeed.normal;
  }
}

/// Uygulama genelinde paylaşılan ses ve okuma ayarları yöneticisi.
class AppSettings extends ChangeNotifier {
  AppSettings({AudioService? audioService})
      : _audio = audioService ?? AudioService.instance;

  static final AppSettings instance = AppSettings();

  static const String bgmVolumeKey = 'settings_bgm_volume';
  static const String ambientVolumeKey = 'settings_ambient_volume';
  static const String sfxVolumeKey = 'settings_sfx_volume';
  static const String typingSpeedKey = 'settings_typing_speed';
  static const String textScaleKey = 'settings_text_scale';

  static const List<double> textScaleOptions = [1.0, 1.15, 1.3];

  final AudioService _audio;

  double _bgmVolume = 1.0;
  double _ambientVolume = 1.0;
  double _sfxVolume = 1.0;
  TypingSpeed _typingSpeed = TypingSpeed.normal;
  double _textScale = 1.0;
  bool _loaded = false;

  double get bgmVolume => _bgmVolume;
  double get ambientVolume => _ambientVolume;
  double get sfxVolume => _sfxVolume;
  TypingSpeed get typingSpeed => _typingSpeed;
  double get textScale => _textScale;
  bool get loaded => _loaded;

  /// Kayıtlı ayarları yükler; eklenti yoksa veya hata oluşursa varsayılanlarda kalır.
  Future<void> init() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      _bgmVolume = (prefs.getDouble(bgmVolumeKey) ?? 1.0).clamp(0.0, 1.0);
      _ambientVolume = (prefs.getDouble(ambientVolumeKey) ?? 1.0).clamp(0.0, 1.0);
      _sfxVolume = (prefs.getDouble(sfxVolumeKey) ?? 1.0).clamp(0.0, 1.0);
      _typingSpeed = TypingSpeed.fromKey(prefs.getString(typingSpeedKey));
      _textScale = (prefs.getDouble(textScaleKey) ?? 1.0).clamp(1.0, 1.3);
    } catch (_) {
      _bgmVolume = 1.0;
      _ambientVolume = 1.0;
      _sfxVolume = 1.0;
      _typingSpeed = TypingSpeed.normal;
      _textScale = 1.0;
    }
    _loaded = true;
    await _syncAudio();
    notifyListeners();
  }

  Future<void> setBgmVolume(double value) async {
    _bgmVolume = value.clamp(0.0, 1.0);
    notifyListeners();
    await _syncAudio();
    await _saveDouble(bgmVolumeKey, _bgmVolume);
  }

  Future<void> setAmbientVolume(double value) async {
    _ambientVolume = value.clamp(0.0, 1.0);
    notifyListeners();
    await _syncAudio();
    await _saveDouble(ambientVolumeKey, _ambientVolume);
  }

  Future<void> setSfxVolume(double value) async {
    _sfxVolume = value.clamp(0.0, 1.0);
    notifyListeners();
    await _syncAudio();
    await _saveDouble(sfxVolumeKey, _sfxVolume);
  }

  Future<void> setTypingSpeed(TypingSpeed speed) async {
    _typingSpeed = speed;
    notifyListeners();
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(typingSpeedKey, speed.key);
    } catch (_) {}
  }

  Future<void> setTextScale(double scale) async {
    _textScale = scale.clamp(1.0, 1.3);
    notifyListeners();
    await _saveDouble(textScaleKey, _textScale);
  }

  /// Tüm ayarları varsayılana döndürür.
  Future<void> resetDefaults() async {
    _bgmVolume = 1.0;
    _ambientVolume = 1.0;
    _sfxVolume = 1.0;
    _typingSpeed = TypingSpeed.normal;
    _textScale = 1.0;
    notifyListeners();
    await _syncAudio();
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.remove(bgmVolumeKey);
      await prefs.remove(ambientVolumeKey);
      await prefs.remove(sfxVolumeKey);
      await prefs.remove(typingSpeedKey);
      await prefs.remove(textScaleKey);
    } catch (_) {}
  }

  Future<void> _syncAudio() async {
    await _audio.setChannelVolumes(
      bgm: _bgmVolume,
      ambient: _ambientVolume,
      sfx: _sfxVolume,
    );
  }

  Future<void> _saveDouble(String key, double value) async {
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setDouble(key, value);
    } catch (_) {}
  }
}
