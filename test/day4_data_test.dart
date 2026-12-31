import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

void main() {
  late DayChapterModel chapter;

  setUpAll(() {
    final raw = File('assets/data/day4.json').readAsStringSync();
    chapter = DayChapterModel.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  });

  Set<String> exits(SceneModel s) => {
        for (final c in s.choices) ...[
          if (c.nextSceneId != null) c.nextSceneId!,
          for (final t in DiceOutcomeTier.values)
            if (c.diceOutcomes?[t] != null) c.diceOutcomes![t]!.nextSceneId,
        ],
      };

  test('day4.json: 33 sahne (26 ana + 3 yoldaş paralel + 2 gerilim + 2 v3 başarısızlık varyantı); giriş 3. Gün çıkışıyla eşleşir', () {
    expect(chapter.day, 4);
    expect(chapter.scenes.length, 33); // v3: +d4_s14b_dagilan_konvoy, +d4_s21b_koklerden_kacis (başarısızlık varyantları)
    expect(chapter.entrySceneId, 'd4_s01_fisilti_korusu');
    expect(chapter.findScene(chapter.entrySceneId)!.skipSceneDrain, isFalse);
  });

  test('Bağlantılar geçerli; yalnızca d5_s01_kul_yamaci bölüm dışı', () {
    final missing = <String>{};
    for (final s in chapter.scenes) {
      for (final id in exits(s)) {
        if (chapter.findScene(id) == null) missing.add(id);
      }
    }
    expect(missing, {'d5_s01_kul_yamaci'});
    expect(exits(chapter.findScene('d4_s26_gun4_sonu')!), {'d5_s01_kul_yamaci'});
  });

  test('Büyük dallanma: iki rota birbirini forbidden_flags ile kapatır', () {
    final s04 = chapter.findScene('d4_s04_hafiza_ayrimi')!;
    final a = s04.choices.firstWhere((c) => c.id == 'c04_kok_siginagi');
    final b = s04.choices.firstWhere((c) => c.id == 'c04_konvoy');
    expect(a.forbiddenFlags, ['rota_konvoy']);
    expect(b.forbiddenFlags, ['rota_kok_siginagi']);
    expect(a.setFlags, ['rota_kok_siginagi']);
    expect(b.setFlags, ['rota_konvoy']);
  });

  test('Yoldaş kırılma noktası: kovma/ayrılma remove_flags ile yoldaşı siler', () {
    SceneModel s(String id) => chapter.findScene(id)!;
    ChoiceModel c(String sid, String cid) => s(sid).choices.firstWhere((x) => x.id == cid);
    expect(c('d4_s19_darya_eski_birlik', 'c19d_yargila').removeFlags, ['yoldas_darya']);
    expect(c('d4_s19b_pip_calinti', 'c19p_kov').removeFlags, ['yoldas_pip']);
    expect(c('d4_s19c_marn_raporu', 'c19m_ayrilik').removeFlags, ['yoldas_marn']);
    expect(c('d4_s19b_pip_calinti', 'c19p_altin_paylas').setFlags, contains('yoldas_bag_guclu'));
  });

  test('Eşya bağlı seçimler: en az 2 required_items/consume_items kullanılır', () {
    final withItems = [
      for (final s in chapter.scenes)
        for (final c in s.choices)
          if (c.requiredItems.isNotEmpty || c.consumeItems.isNotEmpty) c.id,
    ];
    expect(withItems.length, greaterThanOrEqualTo(2));
  });

  test('Zarlı seçim sayısı 5–18 aralığında ve her zar etiketli', () {
    final dice = [
      for (final s in chapter.scenes) for (final c in s.choices) if (c.requiresDice) c,
    ];
    expect(dice.length, inInclusiveRange(5, 18));
    expect(dice.every((c) => c.diceTag != null), isTrue);
  });

  test('Seçenek metinleri spoiler kalıbı içermez ("olabilir ama")', () {
    for (final s in chapter.scenes) {
      for (final c in s.choices) {
        expect(c.text.toLowerCase().contains('olabilir ama'), isFalse, reason: '${s.id}/${c.id}');
      }
    }
  });
}
