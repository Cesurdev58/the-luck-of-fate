import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/save_service.dart';
import 'package:the_luck_of_fate/main.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

/// Gerçek asset/dosya IO'sunun (FakeAsync dışında) tamamlanmasını bekler.
Future<void> _settleIo(WidgetTester tester) async {
  await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 300)));
  await tester.pump();
  await tester.pump(const Duration(seconds: 1));
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  setUp(() {
    rootBundle.evict('assets/data/day1.json');
    SharedPreferences.resetStatic();
    SharedPreferences.setMockInitialValues({});
  });

  void usePhoneViewport(WidgetTester tester) {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
  }

  testWidgets('Ana menü: kayıt yokken Devam Et pasif, Yeni Yolculuk sahneyi açar',
      (tester) async {
    usePhoneViewport(tester);
    await tester.pumpWidget(const TheLuckOfFateApp());
    await tester.pump();

    expect(find.text('THE LUCK OF FATE'), findsOneWidget);
    expect(find.text('Yolculuğa Devam Et'), findsOneWidget);
    expect(find.text('Kader Kuralları (Nasıl Oynanır)'), findsOneWidget);

    await tester.tap(find.text('Yeni Yolculuğa Başla'));
    await tester.pump();
    await _settleIo(tester);

    expect(find.text('Kan Ter İçinde'), findsOneWidget);
    expect(find.text('1. Gün'), findsOneWidget);
    expect(find.text('Can'), findsOneWidget);

    // Diyalog bitene kadar ilerle, seçimler görünmeli.
    for (var i = 0; i < 80; i++) {
      final cont = find.byKey(const Key('dialogue_continue'));
      if (cont.evaluate().isEmpty) break;
      await tester.ensureVisible(cont);
      await tester.pump();
      await tester.tap(cont);
      await tester.pump(const Duration(seconds: 3));
    }
    await tester.pump(const Duration(seconds: 3));
    expect(find.text('Kader Zarı\'nı avucuna al.'), findsOneWidget);

    await tester.ensureVisible(find.text('Kader Zarı\'nı avucuna al.'));
    await tester.tap(find.text('Kader Zarı\'nı avucuna al.'));
    await tester.pump();
    await _settleIo(tester);
    expect(find.text('Kulübenin Eşiği'), findsOneWidget);

    // Otomatik kayıt yazılmış olmalı.
    final data = await tester.runAsync(() => const SaveService().load());
    expect(data?['current_scene_id'], 'd1_s02_kulube_esigi');
    expect((data?['flags'] as List), contains('kader_zari_alindi'));
  });

  testWidgets('Kayıt varsa Devam Et aktif olur', (tester) async {
    SharedPreferences.resetStatic();
    SharedPreferences.setMockInitialValues({
      SaveService.saveKey: '{"health":77,"current_scene_id":"d1_s02_kulube_esigi"}',
    });

    usePhoneViewport(tester);
    await tester.pumpWidget(const TheLuckOfFateApp());
    await _settleIo(tester);
    await tester.tap(find.text('Yolculuğa Devam Et'));
    await tester.pump();
    for (var i = 0; i < 10; i++) {
      await _settleIo(tester);
      if (find.text('Kulübenin Eşiği').evaluate().isNotEmpty) break;
    }
    expect(find.text('Kulübenin Eşiği'), findsOneWidget);
    expect(find.text('77'), findsOneWidget);
  });

  test('day1.json tüm sahne bağlantıları geçerli (yalnızca d2 eksik)', () async {
    final raw = File('assets/data/day1.json').readAsStringSync();
    final chapter =
        DayChapterModel.fromJson(jsonDecode(raw) as Map<String, dynamic>);
    final missing = <String>{};
    void check(String? id) {
      if (id != null && chapter.findScene(id) == null) missing.add(id);
    }

    for (final scene in chapter.scenes) {
      for (final c in scene.choices) {
        check(c.nextSceneId);
        for (final tier in DiceOutcomeTier.values) {
          check(c.diceOutcomes?[tier]?.nextSceneId);
        }
      }
    }
    expect(missing, {'d2_s01_sisli_bataklik'});
  });
}
