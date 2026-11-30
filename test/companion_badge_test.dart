import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/turkish_text.dart';
import 'package:the_luck_of_fate/features/game_screen/companion_badge.dart';
import 'package:the_luck_of_fate/features/game_screen/resource_bar.dart';

Future<void> _pumpBar(WidgetTester tester, GameState state) async {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
  await tester.pumpWidget(
    MaterialApp(
      home: Scaffold(
        body: ListenableBuilder(
          listenable: state,
          builder: (context, _) => ResourceBar(gameState: state),
        ),
      ),
    ),
  );
  await tester.pump();
}

void main() {
  test('Companion.fromFlags: gerçek STORY_BIBLE bayraklarına göre eşleşir', () {
    expect(Companion.fromFlags({'yoldas_darya', 'yoldas_secildi'})?.name, 'Darya');
    expect(Companion.fromFlags({'yoldas_pip'})?.name, 'Pip');
    expect(Companion.fromFlags({'yoldas_marn'})?.name, 'Marn');
    expect(Companion.fromFlags({'yoldas_secilmedi', 'yalniz_yolcu'}), isNull);
    expect(Companion.fromFlags(<String>{}), isNull);
  });

  testWidgets('Yoldaş yokken rozet gösterilmez', (tester) async {
    final state = GameState();
    await _pumpBar(tester, state);
    expect(find.byKey(const Key('companion_badge')), findsNothing);
  });

  testWidgets('Yalnız yolcuyken (yoldas_secilmedi / yalniz_yolcu) rozet gösterilmez',
      (tester) async {
    final state = GameState()..addFlags(['yoldas_secilmedi', 'yalniz_yolcu']);
    await _pumpBar(tester, state);
    expect(find.byKey(const Key('companion_badge')), findsNothing);
  });

  for (final c in Companion.all) {
    testWidgets('${c.flag} bayrağı: ${c.name} adı ve uzmanlığı rozette görünür', (tester) async {
      final state = GameState()..addFlags(['yoldas_secildi', c.flag]);
      await _pumpBar(tester, state);
      expect(find.byKey(const Key('companion_badge')), findsOneWidget);
      expect(find.text(toTurkishUpper(c.name)), findsOneWidget);
      expect(find.text(c.expertise), findsOneWidget);
    });
  }

  testWidgets('Yoldaş bayrağı oyun sırasında eklenince rozet canlı olarak belirir',
      (tester) async {
    final state = GameState();
    await _pumpBar(tester, state);
    expect(find.byKey(const Key('companion_badge')), findsNothing);
    state.addFlags(['yoldas_marn']);
    await tester.pump();
    expect(find.text('MARN'), findsOneWidget);
  });
}
