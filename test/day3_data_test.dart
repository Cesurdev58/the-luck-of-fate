import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

void main() {
  late DayChapterModel chapter;

  setUpAll(() {
    final raw = File('assets/data/day3.json').readAsStringSync();
    chapter = DayChapterModel.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  });

  Set<String> exits(SceneModel s) => {
        for (final c in s.choices) ...[
          if (c.nextSceneId != null) c.nextSceneId!,
          for (final t in DiceOutcomeTier.values)
            if (c.diceOutcomes?[t] != null) c.diceOutcomes![t]!.nextSceneId,
        ],
      };

  test('day3.json 30 sahne (25 ana + 5 paralel) içerir; giriş d3_s01 ve gün başı tüketimsiz', () {
    expect(chapter.day, 3);
    expect(chapter.scenes.length, 30);
    expect(chapter.entrySceneId, 'd3_s01_kervan_kavsagi');
    expect(chapter.findScene(chapter.entrySceneId)!.skipSceneDrain, isTrue);
    // Ana sahneler (b/c'li paralel sahneler hariç) sırayla s01..s25'tir.
    final main = [for (final s in chapter.scenes) if (!RegExp(r'^d3_s\d{2}[a-z]_').hasMatch(s.id)) s];
    expect(main.length, 25);
    for (var i = 0; i < 25; i++) {
      expect(main[i].id, startsWith('d3_s${(i + 1).toString().padLeft(2, '0')}_'));
    }
  });

  test('Bağlantılar geçerli; yalnızca d4_s01_fisilti_korusu bölüm dışı', () {
    final missing = <String>{};
    for (final s in chapter.scenes) {
      for (final id in exits(s)) {
        if (chapter.findScene(id) == null) missing.add(id);
      }
    }
    expect(missing, {'d4_s01_fisilti_korusu'});
  });

  test('13. sahnenin çıkışları d3_s14 (kapı) ya da d3_s14b (yan geçit) sahnesine gider', () {
    expect(exits(chapter.findScene('d3_s13_mahzen_yolu')!), {'d3_s14_lonca_mahzeni', 'd3_s14b_yan_gecit'});
    expect(chapter.findScene('d3_s14_lonca_mahzeni'), isNotNull);
  });

  test('25. sahnenin tüm çıkışları d4_s01_fisilti_korusu sahnesine gider', () {
    expect(exits(chapter.findScene('d3_s25_fisilti_korusu_siniri')!), {'d4_s01_fisilti_korusu'});
  });

  test('Yoldaş kritik anları (S17, S20, S23, S25): her yoldaş için ayrı seçenek vardır', () {
    for (final id in [
      'd3_s17_mahzen_tuzagi',
      'd3_s20_yanan_sokaklar',
      'd3_s23_tunelin_kuru_odasi',
      'd3_s25_fisilti_korusu_siniri',
    ]) {
      final s = chapter.findScene(id)!;
      for (final f in ['yoldas_darya', 'yoldas_pip', 'yoldas_marn']) {
        expect(
          s.choices.any((c) => c.requiredFlags.contains(f)),
          isTrue,
          reason: '$id / $f',
        );
      }
    }
  });

  test('Çıkmaz yok: her sahnede koşulsuz seçim; tüm sahneler erişilebilir', () {
    for (final s in chapter.scenes) {
      expect(
        s.choices.any((c) => c.requiredFlags.isEmpty && c.requiredGold == 0),
        isTrue,
        reason: s.id,
      );
    }
    final seen = <String>{};
    final stack = [chapter.entrySceneId];
    while (stack.isNotEmpty) {
      final id = stack.removeLast();
      final s = chapter.findScene(id);
      if (s == null || !seen.add(id)) continue;
      stack.addAll(exits(s));
    }
    expect(seen.length, 30);
  });

  test('Yoldaş seçimi (S10): üç yoldaş bayrağı ve yalnız yürüme seçeneği vardır', () {
    final s10 = chapter.findScene('d3_s10_yoldas_adaylari')!;
    final flags = <String>{
      for (final c in s10.choices) ...c.setFlags,
      for (final c in s10.choices)
        for (final t in DiceOutcomeTier.values)
          if (c.diceOutcomes?[t] != null) ...c.diceOutcomes![t]!.setFlags,
    };
    expect(flags, containsAll(['yoldas_darya', 'yoldas_pip', 'yoldas_marn', 'yoldas_secilmedi']));
    // Yalnız yürümenin koşulu yoktur.
    expect(
      s10.choices.any((c) => c.setFlags.contains('yoldas_secilmedi') && c.requiredGold == 0 && c.requiredFlags.isEmpty),
      isTrue,
    );
  });

  test('Ekonomi: han odası, kumar masası ve tılsım tüccarı mevcuttur', () {
    final inn = chapter.findScene('d3_s05_altin_kadeh_hani')!;
    expect(inn.choices.any((c) => c.statChanges.health >= 20), isTrue);
    final table = chapter.findScene('d3_s08_kader_masasi')!;
    expect(table.choices.where((c) => c.requiresDice).length, greaterThanOrEqualTo(3));
    final charm = chapter.findScene('d3_s06_tilsim_carsisi')!;
    expect(charm.choices.any((c) => c.statChanges.fateTokens > 0), isTrue);
  });

  test('Meydan krizi: Pip\'e seslenme sohbette kalır, "Hırsız!" bağırmak lonca_suphesi verir; hamallık krizde yok', () {
    final s03 = chapter.findScene('d3_s03_altin_meydan')!;
    final seslen = s03.choices.firstWhere((c) => c.id == 'c03_pip_seslen');
    expect(seslen.stayInScene, isTrue);
    expect(seslen.responseDialogue, isNotEmpty);
    final bagir = s03.choices.firstWhere((c) => c.id == 'c03_hirsiz_bagir');
    expect(bagir.setFlags, contains('lonca_suphesi'));
    expect(s03.choices.any((c) => c.id == 'c03_hamallik'), isFalse);
    expect(s03.choices.firstWhere((c) => c.id == 'c03_pip_birak').statChanges.gold, -20);
  });

  test('Meydan: keseyi çalan çocuk Pip\'in çırağıdır; Pip arabadan izler, sahnede çelişki yok', () {
    final s03 = chapter.findScene('d3_s03_altin_meydan')!;
    final lines = [for (final l in s03.dialogue) '${l.speaker}|${l.text}'];
    expect(lines.any((l) => l.startsWith('Küçük Hırsız|')), isTrue);
    expect(lines.any((l) => l.contains('çıraklarından biri')), isTrue);
    expect(s03.dialogue.where((l) => l.speaker == 'Pip').length, 1);
  });
}
