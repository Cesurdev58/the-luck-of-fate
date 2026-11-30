import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/story_repository.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

void main() {
  late DayChapterModel chapter;

  setUpAll(() {
    final raw = File('assets/data/day2.json').readAsStringSync();
    chapter = DayChapterModel.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  });

  /// Sahnenin tüm çıkış hedefleri (zarsız + 5 zar bandı).
  Set<String> exits(SceneModel s) => {
        for (final c in s.choices) ...[
          if (c.nextSceneId != null) c.nextSceneId!,
          for (final t in DiceOutcomeTier.values)
            if (c.diceOutcomes?[t] != null) c.diceOutcomes![t]!.nextSceneId,
        ],
      };

  test('day2.json 28 sahne (25 ana + 3 paralel) içerir ve giriş sahnesi d2_s01', () {
    expect(chapter.day, 2);
    expect(chapter.scenes.length, 28);
    expect(chapter.entrySceneId, 'd2_s01_sisli_bataklik');
    expect(chapter.findScene(chapter.entrySceneId), isNotNull);
    // Ana sahneler (b'li paralel sahneler hariç) sırayla s01..s25'tir.
    final main = [for (final s in chapter.scenes) if (!RegExp(r'^d2_s\d{2}b_').hasMatch(s.id)) s];
    expect(main.length, 25);
    for (var i = 0; i < 25; i++) {
      expect(main[i].id, startsWith('d2_s${(i + 1).toString().padLeft(2, '0')}_'));
    }
  });

  test('Tüm bağlantılar geçerli; yalnızca d3_s01_kervan_kavsagi bölüm dışı', () {
    final missing = <String>{};
    for (final s in chapter.scenes) {
      for (final id in exits(s)) {
        if (chapter.findScene(id) == null) missing.add(id);
      }
    }
    expect(missing, {'d3_s01_kervan_kavsagi'});
  });

  test('13. sahnenin tüm çıkışları d2_s14_karantina_kapisi sahnesine gider', () {
    final s13 = chapter.findScene('d2_s13_son_hat')!;
    expect(exits(s13), {'d2_s14_karantina_kapisi'});
    expect(chapter.findScene('d2_s14_karantina_kapisi'), isNotNull);
  });

  test('25. sahnenin tüm çıkışları d3_s01_kervan_kavsagi sahnesine gider', () {
    expect(exits(chapter.findScene('d2_s25_kervan_kavsagi_surlari')!), {'d3_s01_kervan_kavsagi'});
  });

  test('Her sahnede koşulsuz seçilebilir en az bir seçim vardır (çıkmaz yok)', () {
    for (final s in chapter.scenes) {
      expect(
        s.choices.any((c) => c.requiredFlags.isEmpty && c.requiredGold == 0),
        isTrue,
        reason: s.id,
      );
    }
  });

  test('Tüm sahneler girişten erişilebilir', () {
    final seen = <String>{};
    final stack = [chapter.entrySceneId];
    while (stack.isNotEmpty) {
      final id = stack.removeLast();
      final s = chapter.findScene(id);
      if (s == null || !seen.add(id)) continue;
      stack.addAll(exits(s));
    }
    expect(seen.length, 28);
  });

  test('StoryRepository.dayOfSceneId sahne ön ekinden günü çıkarır', () {
    expect(StoryRepository.dayOfSceneId('d1_s01_kan_ter_uyanis'), 1);
    expect(StoryRepository.dayOfSceneId('d2_s25_kervan_kavsagi_surlari'), 2);
    expect(StoryRepository.dayOfSceneId('d7_s03_x'), 7);
    expect(StoryRepository.dayOfSceneId('ending_death'), isNull);
    expect(StoryRepository.dayOfSceneId('d9_s01_x'), isNull);
    expect(StoryRepository.dayOfSceneId(null), isNull);
  });
}
