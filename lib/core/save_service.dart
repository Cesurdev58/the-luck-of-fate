/// Yerel depolamaya (shared_preferences) otomatik kayıt / yükleme servisi.
library;

import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

import 'game_state.dart';

/// [GameState] durumunu tek bir JSON kaydı olarak saklar.
class SaveService {
  const SaveService();

  static const String saveKey = 'luck_of_fate_save_v1';
  static const String chapterEndKey = 'chapter_end_scene_id';

  /// Gün sonu Kamp Ateşi bekliyorsa, kamptan sonra girilecek sahnenin kimliği.
  static const String campKey = 'camp_pending_scene_id';

  /// Kayıtlı bir oyun olup olmadığını döndürür.
  Future<bool> hasSave() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.containsKey(saveKey);
  }

  /// Oyun durumunu (ve varsa bölüm sonu işaretini) kaydeder.
  Future<void> save(
    GameState state, {
    String? chapterEndSceneId,
    String? campSceneId,
  }) async {
    final prefs = await SharedPreferences.getInstance();
    final data = <String, dynamic>{
      ...state.toJson(),
      chapterEndKey: chapterEndSceneId,
      campKey: campSceneId,
    };
    await prefs.setString(saveKey, jsonEncode(data));
  }

  /// Kaydı okur; yoksa ya da bozuksa `null` döner.
  Future<Map<String, dynamic>?> load() async {
    final prefs = await SharedPreferences.getInstance();
    final raw = prefs.getString(saveKey);
    if (raw == null) {
      return null;
    }
    try {
      final decoded = jsonDecode(raw);
      return decoded is Map<String, dynamic> ? decoded : null;
    } on FormatException {
      return null;
    }
  }

  /// Kaydı siler (ör. oyun bittiğinde).
  Future<void> clear() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(saveKey);
  }
}
