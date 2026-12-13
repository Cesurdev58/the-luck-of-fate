import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/save_service.dart';
import 'package:the_luck_of_fate/core/story_repository.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/main.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

/// `assets/data` dosyalarını doğrudan diskten okuyan, FakeAsync dostu sahte bundle.
/// Dosyası olmayan günler için gerçek bundle gibi [FlutterError] fırlatır.
class _DiskBundle extends CachingAssetBundle {
  @override
  Future<ByteData> load(String key) async {
    final f = File(key);
    if (!f.existsSync()) {
      throw FlutterError('Unable to load asset: "$key".');
    }
    final bytes = f.readAsBytesSync();
    return ByteData.sublistView(Uint8List.fromList(bytes));
  }

  @override
  Future<String> loadString(String key, {bool cache = true}) async {
    final f = File(key);
    if (!f.existsSync()) {
      throw FlutterError('Unable to load asset: "$key".');
    }
    return f.readAsStringSync();
  }
}

DayChapterModel _readDay(int day) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$day.json').readAsStringSync())
          as Map<String, dynamic>,
    );

Future<void> _finishDialogue(WidgetTester tester) async {
  for (var i = 0; i < 80; i++) {
    final cont = find.byKey(const Key('dialogue_continue'));
    if (cont.evaluate().isEmpty) break;
    await tester.ensureVisible(cont);
    await tester.pump();
    await tester.tap(cont);
    await tester.pump(const Duration(seconds: 3));
  }
  await tester.pump(const Duration(seconds: 3));
}


/// Seçimin `response_dialogue` cevabını sonuna kadar oynatıp "Devam ▸"a basar (varsa).
Future<void> _playResponse(WidgetTester tester) async {
  for (var i = 0; i < 40; i++) {
    final rc = find.byKey(const Key('response_continue'));
    if (rc.evaluate().isNotEmpty && tester.widget<FilledButton>(rc).onPressed != null) break;
    final cont = find.byKey(const Key('dialogue_continue'));
    if (cont.evaluate().isNotEmpty) {
      await tester.ensureVisible(cont);
      await tester.pump();
      await tester.tap(cont);
    }
    await tester.pump(const Duration(seconds: 3));
  }
  final go = find.byKey(const Key('response_continue'));
  if (go.evaluate().isNotEmpty) {
    await tester.pump(const Duration(milliseconds: 600)); // AnimatedSize'ın oturması
    await tester.ensureVisible(go);
    await tester.pump();
    await tester.tap(go);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
  }
}

/// Gün sonunda açılan Kamp Ateşi'ni "Şafakla Yola Çık" ile geçer.
Future<void> _leaveCamp(WidgetTester tester) async {
  expect(find.byKey(const Key('campfire_screen')), findsOneWidget);
  final btn = find.byKey(const Key('camp_continue'));
  await tester.ensureVisible(btn);
  await tester.pump();
  await tester.tap(btn);
  await tester.pump();
  await tester.pump(const Duration(seconds: 1));
}

Future<GameState> _pumpGame(
  WidgetTester tester, {
  required DayChapterModel chapter,
  required String startSceneId,
}) async {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
  SharedPreferences.resetStatic();
  SharedPreferences.setMockInitialValues({});

  final state = GameState();
  state.transitionToScene(chapter.findScene(startSceneId)!);
  await tester.pumpWidget(
    MaterialApp(
      home: GameScreen(
        gameState: state,
        diceEngine: DiceEngine(),
        chapter: chapter,
        repository: StoryRepository(bundle: _DiskBundle()),
      ),
    ),
  );
  await tester.pump();
  return state;
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  testWidgets('1. Gün sonu (d1_s25) seçimi 2. Günün d2_s01 sahnesini otomatik yükler',
      (tester) async {
    final state = await _pumpGame(
      tester,
      chapter: _readDay(1),
      startSceneId: 'd1_s25_terk_edilmis_gozcu_kulesi',
    );
    await _finishDialogue(tester);
    final choice = find.text('Aşağıdan seslen: \'Kimsin? Ne istiyorsun?\'');
    expect(choice, findsOneWidget);
    await tester.ensureVisible(choice);
    await tester.tap(choice);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    // "Aşağıdan seslen" artık Fısıltı'nın cevabını oynatır; sahne önce aynı kalır.
    expect(state.currentSceneId, 'd1_s25_terk_edilmis_gozcu_kulesi');
    await _playResponse(tester);
    await _leaveCamp(tester);

    expect(state.currentSceneId, 'd2_s01_sisli_bataklik');
    expect(state.currentDay, 2);
    expect(find.text('Sisli Bataklığın Eşiği'), findsOneWidget);
    expect(find.text('2. Gün'), findsOneWidget);
    expect(find.textContaining('Gün Tamamlandı'), findsNothing);
  });

  testWidgets('2. Gün sonu (d2_s25) seçimi 3. Günün d3_s01 sahnesini otomatik yükler',
      (tester) async {
    final state = await _pumpGame(
      tester,
      chapter: _readDay(2),
      startSceneId: 'd2_s25_kervan_kavsagi_surlari',
    );
    await _finishDialogue(tester);
    final choice = find.text('Kalabalıkla birlikte sıranı bekle ve olanı izle.');
    await tester.scrollUntilVisible(
      choice,
      80,
      scrollable: find.descendant(
        of: find.byType(ListView),
        matching: find.byType(Scrollable),
      ),
    );
    await tester.ensureVisible(choice);
    await tester.pump();
    await tester.tap(choice);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    await _leaveCamp(tester);

    expect(state.currentSceneId, 'd3_s01_kervan_kavsagi');
    expect(state.currentDay, 3);
    expect(find.text('Kervan Kavşağı'), findsOneWidget);
    expect(find.text('3. Gün'), findsOneWidget);
    expect(find.textContaining('Tamamlandı'), findsNothing);
    // skip_scene_drain: gün başında tokluk/susuzluk düşmez (2. Gün S25 geçişi hariç).
    expect(state.flags, contains('kapida_beklendi'));
  });

  testWidgets('3. Gün S13 -> S14: mahzen sahnesi aynı günün içinde yüklenir (kart yok)',
      (tester) async {
    final state = await _pumpGame(
      tester,
      chapter: _readDay(3),
      startSceneId: 'd3_s13_mahzen_yolu',
    );
    await _finishDialogue(tester);
    final choice = find.text('Doğrudan merdivenden aşağı in.');
    await tester.scrollUntilVisible(
      choice,
      80,
      scrollable: find.descendant(
        of: find.byType(ListView),
        matching: find.byType(Scrollable),
      ),
    );
    await tester.ensureVisible(choice);
    await tester.pump();
    await tester.tap(choice);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));

    expect(state.currentSceneId, 'd3_s14_lonca_mahzeni');
    expect(find.text('Lonca Mahzeni'), findsOneWidget);
    expect(find.textContaining('Tamamlandı'), findsNothing);
  });

  testWidgets('3. Gün sonu (d3_s25) 4. Günün d4_s01 sahnesini otomatik yükler', (tester) async {
    final state = await _pumpGame(
      tester,
      chapter: _readDay(3),
      startSceneId: 'd3_s25_fisilti_korusu_siniri',
    );
    await _finishDialogue(tester);
    final choice = find.text('Hiçbir şeye dokunmadan ormana adım at.');
    await tester.scrollUntilVisible(
      choice,
      80,
      scrollable: find.descendant(
        of: find.byType(ListView),
        matching: find.byType(Scrollable),
      ),
    );
    await tester.ensureVisible(choice);
    await tester.pump();
    await tester.tap(choice);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    // Hikâye v3: gün sonu seçimi artık 2 satırlık cevap gösteriyor; kamp cevaptan sonra açılır.
    await _playResponse(tester);
    await _leaveCamp(tester);

    expect(state.currentSceneId, 'd4_s01_fisilti_korusu');
    expect(state.currentDay, 4);
    expect(find.text('Fısıldayan Ağaçlar'), findsOneWidget);
    expect(find.text('4. Gün'), findsOneWidget);
    expect(find.textContaining('Tamamlandı'), findsNothing);
    expect(state.flags, contains('koru_siniri_dogrudan_girildi'));
  });

  testWidgets('4. Gün sonu (d4_s26) 5. Günün d5_s01 sahnesini otomatik yükler', (tester) async {
    final state = await _pumpGame(
      tester,
      chapter: _readDay(4),
      startSceneId: 'd4_s26_gun4_sonu',
    );
    await _finishDialogue(tester);
    final choice = find.text('Ateşin başında sırtını kayaya yasla ve uyu.');
    await tester.scrollUntilVisible(
      choice,
      80,
      scrollable: find.descendant(
        of: find.byType(ListView),
        matching: find.byType(Scrollable),
      ),
    );
    await tester.ensureVisible(choice);
    await tester.pump();
    await tester.tap(choice);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    // Hikâye v3: gün sonu seçimi artık 2 satırlık cevap gösteriyor; kamp cevaptan sonra açılır.
    await _playResponse(tester);
    await _leaveCamp(tester);

    expect(state.currentSceneId, 'd5_s01_kul_yamaci');
    expect(state.currentDay, 5);
    expect(find.text('Kül Yamacı'), findsOneWidget);
    expect(find.textContaining('Tamamlandı'), findsNothing);
    expect(state.flags, contains('dorduncu_gun_tamamlandi'));
  });

  for (final e in {
    'Mira\'nın yerine kendini sunağa kilitle; onun kaçması için bedeli öde.': EndingType.death,
    'Kader Zarı\'nı 36. yüzün boşluğuna yerleştir ve Taş\'ın hükmünü kabul et.': EndingType.endlessLoop,
  }.entries) {
    testWidgets('7. Gün son karar: "${e.key.substring(0, 12)}…" ${e.value.key} finaline götürür',
        (tester) async {
      final state = await _pumpGame(
        tester,
        chapter: _readDay(7),
        startSceneId: 'd7_s17_son_karar',
      );
      await _finishDialogue(tester);
      final choice = find.text(e.key);
      await tester.scrollUntilVisible(
        choice,
        80,
        scrollable: find.descendant(
          of: find.byType(ListView),
          matching: find.byType(Scrollable),
        ),
      );
      await tester.ensureVisible(choice);
      await tester.pump();
      await tester.tap(choice);
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      // Karar önce "Son Atışın Yankısı" köprüsüne gider; final bir adım sonra gelir.
      expect(state.currentSceneId, 'd7_s19b_son_atis_yankisi');
      expect(state.isGameOver, isFalse);
      await _finishDialogue(tester);
      final walk = find.text('Son atışın yankısına doğru yürü.');
      await tester.ensureVisible(walk);
      await tester.pump();
      await tester.tap(walk);
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      expect(state.activeEnding, e.value);
      expect(state.isGameOver, isTrue);
    });
  }

  testWidgets('Sonraki gün dosyası hiç yokken "N. Gün Tamamlandı — N+1. Gün Yakında" gösterilir',
      (tester) async {
    // Gün 3 bölümü, ama tek sahnesi dosyası olmayan 4. Güne bağlanıyor.
    final chapter = DayChapterModel.fromJson(jsonDecode(jsonEncode({
      'day': 3,
      'day_title': 'Deneme Günü',
      'entry_scene_id': 'd3_s01_deneme',
      'scenes': [
        {
          'id': 'd3_s01_deneme',
          'day': 3,
          'title': 'Deneme Sahnesi',
          'background_id': 'bg_deneme',
          'character_id': null,
          'dialogue': [
            {'text': 'Kısa.'},
          ],
          'choices': [
            {
              'text': 'Sonraki güne geç.',
              'requires_dice': false,
              'dice_outcomes': null,
              'stat_changes': {},
              'next_scene_id': 'd4_s01_henuz_yok',
              'set_flags': [],
            },
          ],
        },
      ],
    })) as Map<String, dynamic>);
    await _pumpGame(tester, chapter: chapter, startSceneId: 'd3_s01_deneme');
    await _finishDialogue(tester);
    await tester.tap(find.text('Sonraki güne geç.'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    await _leaveCamp(tester);

    expect(find.text('3. Gün Tamamlandı'), findsOneWidget);
    expect(find.text('4. Gün Yakında'), findsOneWidget);
  });

  testWidgets('Dosya olmayan güne geçiş çökmez; 1. Gün içi geçiş normal çalışır',
      (tester) async {
    await _pumpGame(
      tester,
      chapter: _readDay(1),
      startSceneId: 'd1_s01_kan_ter_uyanis',
    );
    await _finishDialogue(tester);
    final choice = find.text('Kader Zarı\'nı avucuna al.');
    await tester.ensureVisible(choice);
    await tester.tap(choice);
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Kulübenin Eşiği'), findsOneWidget);
  });

  testWidgets('Menüden "Devam Et" 2. Gün kaydını doğru gün dosyasıyla açar', (tester) async {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    SharedPreferences.resetStatic();
    SharedPreferences.setMockInitialValues({
      SaveService.saveKey:
          '{"health":64,"current_day":2,"current_scene_id":"d2_s03_karantina_isaretleri"}',
    });

    await tester.pumpWidget(
      TheLuckOfFateApp(repository: StoryRepository(bundle: _DiskBundle())),
    );
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    await tester.tap(find.text('Yolculuğa Devam Et'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));

    expect(find.text('Karantina İşaret Taşları'), findsOneWidget);
    expect(find.text('2. Gün'), findsOneWidget);
    expect(find.text('64'), findsOneWidget);
  });
}
