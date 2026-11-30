/// `assets/data/dayN.json` bölüm dosyalarını çalışma anında yükler.
library;

import 'dart:convert';

import 'package:flutter/foundation.dart' show FlutterError;
import 'package:flutter/services.dart';

import '../models/scene_model.dart';

class StoryRepository {
  const StoryRepository({this.bundle});

  /// Test için değiştirilebilir asset kaynağı; `null` ise [rootBundle] kullanılır.
  final AssetBundle? bundle;

  static final RegExp _sceneDayPattern = RegExp(r'^d([1-7])_s\d{2}[a-z]?_');

  /// Sahne kimliğinin ön ekinden (`d2_s05_...`) gün numarasını çıkarır.
  /// Final sahneleri (`ending_*`) ve geçersiz kimlikler için `null` döner.
  static int? dayOfSceneId(String? sceneId) {
    if (sceneId == null) {
      return null;
    }
    final match = _sceneDayPattern.firstMatch(sceneId);
    return match == null ? null : int.parse(match.group(1)!);
  }

  /// Verilen günün bölüm verisini asset'ten okuyup doğrular.
  /// Dosya yoksa [FlutterError] fırlatır; bozuksa [FormatException].
  Future<DayChapterModel> loadDay(int day) async {
    final raw = await (bundle ?? rootBundle).loadString(
      'assets/data/day$day.json',
    );
    return _parse(raw);
  }

  /// Gün dosyası henüz yoksa `null` döner ("Yakında" durumu).
  /// Dosya var ama bozuksa hata fırlatmaya devam eder.
  Future<DayChapterModel?> tryLoadDay(int day) async {
    final String raw;
    try {
      raw = await (bundle ?? rootBundle).loadString('assets/data/day$day.json');
    } on FlutterError {
      return null;
    }
    return _parse(raw);
  }

  DayChapterModel _parse(String raw) {
    final decoded = jsonDecode(raw);
    if (decoded is! Map<String, dynamic>) {
      throw const FormatException('Bölüm dosyası bir JSON nesnesi olmalıdır.');
    }
    return DayChapterModel.fromJson(decoded);
  }
}
