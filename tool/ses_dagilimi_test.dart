// Sahnelerin hangi müzik/ortam sesine düştüğünü sayar: flutter test tool/ses_dagilimi_test.dart
import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/scene_audio.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

void main() {
  test('dağılım', () {
    final pair = <String, int>{}, bgm = <String, int>{}, amb = <String, int>{};
    final perDay = <int, Set<String>>{};
    for (var d = 1; d <= 7; d++) {
      final ch = DayChapterModel.fromJson(jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>);
      for (final s in ch.scenes) {
        final (b, a) = resolveSceneAudio(s);
        pair['${b.name}+${a.name}'] = (pair['${b.name}+${a.name}'] ?? 0) + 1;
        bgm[b.name] = (bgm[b.name] ?? 0) + 1;
        amb[a.name] = (amb[a.name] ?? 0) + 1;
        perDay.putIfAbsent(d, () => {}).add(b.name);
      }
    }
    String fmt(Map<String, int> m) => (m.entries.toList()..sort((x, y) => y.value - x.value)).map((e) => '${e.key}:${e.value}').join('  ');
    // ignore: avoid_print
    print('BGM  ${fmt(bgm)}\nAMB  ${fmt(amb)}\nÇİFT ${fmt(pair)}\nGÜN  $perDay');
  });
}
