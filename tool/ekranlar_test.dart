// ignore_for_file: invalid_use_of_visible_for_testing_member
// Görsel inceleme aracı: ana ekranların telefon boyutunda PNG görüntülerini üretir.
// Normal `flutter test` bunu çalıştırmaz (test/ dışında).
//
//   flutter test tool/ekranlar_test.dart --update-goldens
//   → tool/ekranlar/*.png
import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/app_theme.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/features/camp/campfire_screen.dart';
import 'package:the_luck_of_fate/features/dice_overlay/dice_overlay.dart';
import 'package:the_luck_of_fate/features/game_screen/end_panels.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/features/inventory/inventory_dialog.dart';
import 'package:the_luck_of_fate/features/journal/character_journal_dialog.dart';
import 'package:the_luck_of_fate/features/menu/main_menu_screen.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

DayChapterModel _day(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
    );

Future<void> _font(String family, List<String> paths) async {
  final loader = FontLoader(family);
  for (final p in paths) {
    final f = File(p);
    if (f.existsSync()) loader.addFont(Future.value(ByteData.view(f.readAsBytesSync().buffer)));
  }
  await loader.load();
}

Future<void> _loadFonts() async {
  final sdk = Platform.environment['FLUTTER_ROOT'] ?? '${Platform.environment['HOME']}/development/flutter';
  final mf = '$sdk/bin/cache/artifacts/material_fonts';
  const sys = '/System/Library/Fonts/Supplemental';
  await _font('Georgia', ['$sys/Georgia.ttf', '$sys/Georgia Bold.ttf', '$sys/Georgia Italic.ttf', '$sys/Georgia Bold Italic.ttf']);
  await _font('Times New Roman', ['$sys/Times New Roman.ttf']);
  await _font('Roboto', ['$mf/Roboto-Regular.ttf', '$mf/Roboto-Bold.ttf', '$mf/Roboto-Medium.ttf']);
  await _font('MaterialIcons', ['$mf/MaterialIcons-Regular.otf']);
  // Oyunun kendi fontları (pubspec ile aynı aile adları).
  const f = 'assets/fonts';
  await _font('EB Garamond', [for (final w in ['400', '400i', '500', '500i', '600', '700']) '$f/EBGaramond-$w.ttf']);
  await _font('IM Fell English SC', ['$f/IMFellEnglishSC-400.ttf']);
  await _font('Pirata One', ['$f/PirataOne-400.ttf']);
}

Future<void> _images(WidgetTester tester) async {
  await tester.runAsync(() async {
    for (final el in find.byType(Image).evaluate()) {
      await precacheImage((el.widget as Image).image, el, onError: (_, __) {});
    }
  });
  await tester.pump(const Duration(milliseconds: 50));
}

Future<void> _shot(WidgetTester tester, String name) async {
  await _images(tester);
  for (var i = 0; i < 10; i++) {
    await tester.pump(const Duration(milliseconds: 300));
  }
  await _images(tester);
  await expectLater(find.byType(MaterialApp).first, matchesGoldenFile('ekranlar/$name.png'));
}

Future<GameState> _app(WidgetTester tester, Widget home, {GameState? state}) async {
  tester.view.physicalSize = const Size(1170, 2532);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
  SharedPreferences.resetStatic();
  SharedPreferences.setMockInitialValues({});
  await tester.pumpWidget(MaterialApp(debugShowCheckedModeBanner: false, theme: buildAppTheme(), home: home));
  await tester.pump();
  return state ?? GameState();
}

GameState _midGame() {
  final s = GameState();
  s.addFlags(['tilda_ya_yardim_edildi', 'yoldas_darya']);
  return s;
}

void main() {
  setUpAll(_loadFonts);

  testWidgets('01 ana menü', (t) async {
    await _app(t, const MainMenuScreen());
    await _shot(t, '01_ana_menu');
  });

  testWidgets('02 kurallar', (t) async {
    await _app(t, const RulesScreen());
    await _shot(t, '02_kurallar');
  });

  Future<void> scene(WidgetTester t, int day, String id, String name, {int taps = 0}) async {
    final ch = _day(day);
    final s = _midGame();
    s.transitionToScene(ch.findScene(id)!);
    await _app(t, GameScreen(gameState: s, diceEngine: DiceEngine(), chapter: ch));
    await t.pump(const Duration(seconds: 1));
    for (var i = 0; i < taps; i++) {
      final cont = find.byKey(const Key('dialogue_continue'));
      if (cont.evaluate().isEmpty) break;
      await t.ensureVisible(cont);
      await t.tap(cont);
      await t.pump(const Duration(seconds: 3));
    }
    await t.pump(const Duration(seconds: 3));
    await _shot(t, name);
  }

  testWidgets('03 sahne diyalog', (t) => scene(t, 1, 'd1_s03_isaretli_sokak', '03_sahne_diyalog'));
  testWidgets('04 sahne seçimler', (t) => scene(t, 1, 'd1_s03_isaretli_sokak', '04_sahne_secimler', taps: 30));
  testWidgets('05 sahne zarlı seçim', (t) => scene(t, 1, 'd1_s06_hanci_borganin_anlattiklari', '05_sahne_zarli', taps: 30));

  testWidgets('06 zar ekranı', (t) async {
    final ch = _day(1);
    final s = _midGame();
    s.transitionToScene(ch.findScene('d1_s06_hanci_borganin_anlattiklari')!);
    final c = ch.findScene('d1_s06_hanci_borganin_anlattiklari')!.choices.firstWhere((c) => c.requiresDice);
    await _app(t, Scaffold(body: DiceOverlay(diceEngine: DiceEngine(), gameState: s, choice: c, onConfirm: (_, __) {})));
    await _shot(t, '06_zar');
  });

  testWidgets('07 kamp', (t) async {
    final s = _midGame();
    s.transitionToScene(_day(1).findScene('d1_s25_terk_edilmis_gozcu_kulesi')!);
    await _app(t, Scaffold(body: SingleChildScrollView(padding: const EdgeInsets.all(20), child: CampfireScreen(gameState: s, day: 1, dayTitle: 'Kül Köyü', onContinue: () {}))));
    await _shot(t, '07_kamp');
  });

  testWidgets('08 envanter', (t) async {
    final s = _midGame();
    await _app(t, Scaffold(body: InventoryDialog(gameState: s)));
    await _shot(t, '08_envanter');
  });

  testWidgets('09 günlük', (t) async {
    final s = _midGame();
    await _app(t, Scaffold(body: CharacterJournalDialog(gameState: s)));
    await _shot(t, '09_gunluk');
  });

  testWidgets('10 final', (t) async {
    final ch = _day(7);
    final sc = ch.findScene('d7_s22_ending_peaceful_return')!;
    await _app(t, Scaffold(body: SingleChildScrollView(padding: const EdgeInsets.all(20), child: EndingPanel(ending: sc.endingType!, scene: sc, onExit: () {}, gameState: GameState()))));
    await _shot(t, '10_final');
  });
}
