/// Yerel depolamaya (shared_preferences) otomatik kayıt / yükleme servisi (3 yuva destekli).
library;

import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

import '../models/companion_model.dart';
import 'game_state.dart';

/// Tek bir kayıt yuvasının özet bilgisi.
class SaveSlotInfo {
  const SaveSlotInfo({
    required this.slot,
    required this.day,
    required this.sceneId,
    required this.health,
    required this.gold,
    this.companionName,
    this.savedAtIso,
  });

  final int slot;
  final int day;
  final String? sceneId;
  final int health;
  final int gold;
  final String? companionName;
  final String? savedAtIso;
}

/// [GameState] durumunu yerel depolamada en fazla 3 bağımsız JSON yuvasında saklar.
class SaveService {
  const SaveService();

  static const String saveKey = 'luck_of_fate_save_v1';
  static const String activeSlotKey = 'active_save_slot';
  static const List<String> slotKeys = [
    saveKey,
    'luck_of_fate_save_slot_2',
    'luck_of_fate_save_slot_3',
  ];

  static const String chapterEndKey = 'chapter_end_scene_id';

  /// Gün sonu Kamp Ateşi bekliyorsa, kamptan sonra girilecek sahnenin kimliği.
  static const String campKey = 'camp_pending_scene_id';

  static String keyForSlot(int slot) =>
      slotKeys[slot.clamp(0, slotKeys.length - 1)];

  /// Etkin kayıt yuvası indeksini (`0..2`) döndürür.
  Future<int> getActiveSlot() async {
    final prefs = await SharedPreferences.getInstance();
    return (prefs.getInt(activeSlotKey) ?? 0).clamp(0, slotKeys.length - 1);
  }

  /// Etkin kayıt yuvasını (`0..2`) ayarlar.
  Future<void> setActiveSlot(int slot) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setInt(activeSlotKey, slot.clamp(0, slotKeys.length - 1));
  }

  /// Verilen (veya etkin) yuvada kayıtlı bir oyun olup olmadığını döndürür.
  Future<bool> hasSave({int? slot}) async {
    final prefs = await SharedPreferences.getInstance();
    final target = slot ?? await getActiveSlot();
    return prefs.containsKey(keyForSlot(target));
  }

  /// Oyun durumunu (ve varsa bölüm sonu işaretini) hedef yuvaya kaydeder.
  Future<void> save(
    GameState state, {
    String? chapterEndSceneId,
    String? campSceneId,
    int? slot,
  }) async {
    final prefs = await SharedPreferences.getInstance();
    final target = slot ?? await getActiveSlot();
    final data = <String, dynamic>{
      ...state.toJson(),
      chapterEndKey: chapterEndSceneId,
      campKey: campSceneId,
      'saved_at': DateTime.now().toIso8601String(),
    };
    await prefs.setString(keyForSlot(target), jsonEncode(data));
  }

  /// Kaydı okur; yoksa ya da bozuksa `null` döner.
  Future<Map<String, dynamic>?> load({int? slot}) async {
    final prefs = await SharedPreferences.getInstance();
    final target = slot ?? await getActiveSlot();
    final raw = prefs.getString(keyForSlot(target));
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

  /// Hedef yuvadaki kaydı siler.
  Future<void> clear({int? slot}) async {
    final prefs = await SharedPreferences.getInstance();
    final target = slot ?? await getActiveSlot();
    await prefs.remove(keyForSlot(target));
  }

  /// Tüm 3 kayıt yuvasının özet bilgilerini döndürür (boş yuvalar `null`).
  Future<List<SaveSlotInfo?>> listSlots() async {
    final out = <SaveSlotInfo?>[];
    for (var i = 0; i < slotKeys.length; i++) {
      final data = await load(slot: i);
      if (data == null) {
        out.add(null);
        continue;
      }
      final flags =
          (data['flags'] as List<dynamic>? ?? const []).whereType<String>();
      final companion = Companion.fromFlags(flags);
      out.add(
        SaveSlotInfo(
          slot: i,
          day: (data['current_day'] as int?) ?? 1,
          sceneId: data['current_scene_id'] as String?,
          health: (data['health'] as int?) ?? GameState.initialHealth,
          gold: (data['gold'] as int?) ?? GameState.initialGold,
          companionName: companion?.name,
          savedAtIso: data['saved_at'] as String?,
        ),
      );
    }
    return out;
  }
}
