import 'dart:math';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/features/dice_overlay/dice_overlay.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

Map<String, dynamic> _buildValidDayJson() {
  return {
    'day': 1,
    'day_title': 'Test Günü',
    'entry_scene_id': 'd1_s01_giris',
    'scenes': [
      {
        'id': 'd1_s01_giris',
        'day': 1,
        'title': 'Sisli Geçit',
        'background_id': 'bg_sisli_gecit',
        'character_id': 'chr_yolcu',
        'audio_id': 'amb_ruzgar',
        'is_ending': false,
        'ending_type': null,
        'skip_scene_drain': false,
        'dialogue': [
          {'speaker': null, 'text': 'Soğuk sislerin içinden geçiyorsun.'},
          {'speaker': 'Yolcu', 'text': 'Bu geçidi aşmak için şansa ihtiyacın var.'},
        ],
        'choices': [
          {
            'id': 'c1_zar',
            'text': 'Dar köprüden koşarak geç.',
            'requires_dice': true,
            'dice_outcomes': {
              '1-6': {
                'outcome_text': 'Taşlar kaydı ve düştün.',
                'stat_changes': {'health': -25},
                'next_scene_id': 'd1_s02_vadi',
                'set_flags': ['kopru_dususu'],
              },
              '7-15': {
                'outcome_text': 'Dizini yaraladın.',
                'stat_changes': {'health': -10},
                'next_scene_id': 'd1_s02_vadi',
                'set_flags': <String>[],
              },
              '16-25': {
                'outcome_text': 'Zor da olsa karşıya geçtin.',
                'stat_changes': <String, int>{},
                'next_scene_id': 'd1_s02_vadi',
                'set_flags': <String>[],
              },
              '26-33': {
                'outcome_text': 'Dengeni koruyup güvenle ulaştın.',
                'stat_changes': {'gold': 5},
                'next_scene_id': 'd1_s02_vadi',
                'set_flags': ['cevik_gecis'],
              },
              '34-36': {
                'outcome_text': 'Kader yolunu açtı, gizli keseyi buldun.',
                'stat_changes': {'gold': 20, 'fate_tokens': 1},
                'next_scene_id': 'd1_s02_vadi',
                'set_flags': ['kader_lutuf'],
              },
            },
            'stat_changes': <String, int>{},
            'next_scene_id': null,
            'required_flags': <String>[],
            'required_gold': 0,
            'set_flags': <String>[],
          },
          {
            'id': 'c2_dogrudan',
            'text': 'Köprünün altındaki patikayı dolaş.',
            'requires_dice': false,
            'dice_outcomes': null,
            'stat_changes': {'hunger': -5},
            'next_scene_id': 'd1_s02_vadi',
            'required_flags': <String>[],
            'required_gold': 0,
            'set_flags': ['patika_secildi'],
          },
        ],
      },
      {
        'id': 'd1_s02_vadi',
        'day': 1,
        'title': 'Vadi Kampı',
        'background_id': 'bg_vadi',
        'character_id': null,
        'is_ending': false,
        'ending_type': null,
        'skip_scene_drain': false,
        'dialogue': [
          {'speaker': null, 'text': 'Gece çökerken vadiye ulaştın.'},
        ],
        'choices': <Map<String, dynamic>>[],
      },
    ],
  };
}

void main() {
  group('DiceEngine testleri', () {
    test('1000 zar atışı 1..36 aralığında kalır', () {
      final engine = DiceEngine(random: Random(42));
      for (var i = 0; i < 1000; i++) {
        final result = engine.roll();
        expect(result.rawRoll, inInclusiveRange(1, 36));
        expect(result.finalRoll, inInclusiveRange(1, 36));
        expect(result.wasModified, isFalse);
      }
    });

    test('5 sonuç bandı sınır değerlerini doğru eşler', () {
      final engine = DiceEngine();
      expect(engine.evaluateTier(1), DiceOutcomeTier.criticalFailure);
      expect(engine.evaluateTier(6), DiceOutcomeTier.criticalFailure);
      expect(engine.evaluateTier(7), DiceOutcomeTier.failure);
      expect(engine.evaluateTier(15), DiceOutcomeTier.failure);
      expect(engine.evaluateTier(16), DiceOutcomeTier.neutral);
      expect(engine.evaluateTier(25), DiceOutcomeTier.neutral);
      expect(engine.evaluateTier(26), DiceOutcomeTier.success);
      expect(engine.evaluateTier(33), DiceOutcomeTier.success);
      expect(engine.evaluateTier(34), DiceOutcomeTier.criticalSuccess);
      expect(engine.evaluateTier(36), DiceOutcomeTier.criticalSuccess);
      expect(() => engine.evaluateTier(0), throwsRangeError);
      expect(() => engine.evaluateTier(37), throwsRangeError);
    });

    test('Kader Jetonu +4, -4 sınırlandırması, reroll ve tek kullanım kuralı', () {
      final engine = DiceEngine(random: Random(7));

      const highResult = DiceRollResult(
        rawRoll: 35,
        finalRoll: 35,
        tier: DiceOutcomeTier.criticalSuccess,
      );
      final plusClamped = engine.applyFateToken(
        highResult,
        FateTokenAction.nudgePlus4,
      );
      expect(plusClamped.rawRoll, 35);
      expect(plusClamped.finalRoll, 36);
      expect(plusClamped.wasModified, isTrue);

      const lowResult = DiceRollResult(
        rawRoll: 2,
        finalRoll: 2,
        tier: DiceOutcomeTier.criticalFailure,
      );
      final minusClamped = engine.applyFateToken(
        lowResult,
        FateTokenAction.nudgeMinus4,
      );
      expect(minusClamped.rawRoll, 2);
      expect(minusClamped.finalRoll, 1);
      expect(minusClamped.wasModified, isTrue);

      final rerolled = engine.applyFateToken(
        lowResult,
        FateTokenAction.reroll,
      );
      expect(rerolled.rawRoll, 2);
      expect(rerolled.finalRoll, inInclusiveRange(1, 36));
      expect(rerolled.appliedAction, FateTokenAction.reroll);

      expect(
        () => engine.applyFateToken(plusClamped, FateTokenAction.nudgeMinus4),
        throwsStateError,
      );
    });
  });

  group('GameState testleri', () {
    test('Başlangıç statları GDD değerleriyle eşleşir', () {
      final state = GameState();
      expect(state.health, 100);
      expect(state.hunger, 100);
      expect(state.thirst, 100);
      expect(state.gold, 50);
      expect(state.fateTokens, 3);
      expect(state.currentDay, 1);
      expect(state.isGameOver, isFalse);
    });

    test('Normal sahne geçişi -3 tokluk ve -4 susuzluk düşürür; skipSceneDrain atlar', () {
      final state = GameState();
      const normalScene = SceneModel(
        id: 'd1_s02_normal',
        day: 1,
        title: 'Normal Sahne',
        backgroundId: 'bg_test',
        dialogue: [DialogueLine(text: 'Deneme')],
        choices: [],
      );
      const skipScene = SceneModel(
        id: 'd1_s03_skip',
        day: 1,
        title: 'Tüketimsiz Sahne',
        backgroundId: 'bg_test',
        skipSceneDrain: true,
        dialogue: [DialogueLine(text: 'Deneme')],
        choices: [],
      );

      state.transitionToScene(normalScene);
      expect(state.hunger, 97);
      expect(state.thirst, 96);
      expect(state.health, 100);

      state.transitionToScene(skipScene);
      expect(state.hunger, 97);
      expect(state.thirst, 96);
    });

    test('Tokluk/susuzluk 0 olduğunda can cezası ve ölüm finali tetiklenir', () {
      final state = GameState();
      const normalScene = SceneModel(
        id: 'd2_s01_col',
        day: 2,
        title: 'Kurak Yol',
        backgroundId: 'bg_col',
        dialogue: [DialogueLine(text: 'Susuzluk bastırıyor.')],
        choices: [],
      );

      // 100 tokluk/susuzluk; -3/-4 ile: 24 geçişte tokluk 28, susuzluk 4 kalır (ceza yok).
      for (var i = 0; i < 24; i++) {
        state.transitionToScene(normalScene);
      }
      expect(state.hunger, 28);
      expect(state.thirst, 4);
      expect(state.health, 100);

      // 25. geçiş: susuzluk 0 -> -15 can.
      state.transitionToScene(normalScene);
      expect(state.thirst, 0);
      expect(state.health, 85);
      expect(state.isGameOver, isFalse);

      // 26–30. geçişler: susuzluk 0 kaldıkça her geçişte -15 can -> 10.
      for (var i = 0; i < 5; i++) {
        state.transitionToScene(normalScene);
      }
      expect(state.health, 10);
      expect(state.hunger, 10);

      // 31. geçiş: -15 can -> ölüm.
      state.transitionToScene(normalScene);
      expect(state.health, 0);
      expect(state.isDead, isTrue);
      expect(state.isGameOver, isTrue);
      expect(state.activeEnding, EndingType.death);
    });

    test('spendFateToken jeton azaltır ve 0 iken false döner', () {
      final state = GameState();
      expect(state.spendFateToken(), isTrue);
      expect(state.fateTokens, 2);
      expect(state.spendFateToken(), isTrue);
      expect(state.spendFateToken(), isTrue);
      expect(state.fateTokens, 0);
      expect(state.spendFateToken(), isFalse);
      expect(state.fateTokens, 0);
    });
  });

  group('SceneModel / DayChapterModel ve DiceOverlay testleri', () {
    test('Geçerli bölüm JSON ayrıştırma ve toJson döngüsü', () {
      final chapter = DayChapterModel.fromJson(_buildValidDayJson());
      expect(chapter.day, 1);
      expect(chapter.entrySceneId, 'd1_s01_giris');
      expect(chapter.scenes, hasLength(2));

      final entryScene = chapter.findScene('d1_s01_giris');
      expect(entryScene, isNotNull);
      expect(
        entryScene!.backgroundAssetPath,
        'assets/images/backgrounds/bg_sisli_gecit.webp',
      );
      expect(
        entryScene.portraitAssetPath,
        'assets/images/portraits/chr_yolcu.webp',
      );
      expect(entryScene.audioAssetPath, 'assets/audio/amb_ruzgar.wav');

      final serialized = chapter.toJson();
      final reparsed = DayChapterModel.fromJson(serialized);
      expect(reparsed.entrySceneId, chapter.entrySceneId);
      expect(reparsed.scenes.first.choices.first.requiresDice, isTrue);
    });

    test('Zar gerektiren seçenekte eksik zar bandı FormatException fırlatır', () {
      final invalidJson = _buildValidDayJson();
      final scenes = invalidJson['scenes'] as List<dynamic>;
      final firstScene = scenes.first as Map<String, dynamic>;
      final choices = firstScene['choices'] as List<dynamic>;
      final diceChoice = choices.first as Map<String, dynamic>;
      final outcomes = diceChoice['dice_outcomes'] as Map<String, dynamic>;
      outcomes.remove('34-36');

      expect(
        () => DayChapterModel.fromJson(invalidJson),
        throwsFormatException,
      );
    });

    testWidgets('DiceOverlay +4 butonuna basıldığında jeton azalır ve zar güncellenir', (
      WidgetTester tester,
    ) async {
      tester.view.physicalSize = const Size(900, 1600);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);
      final chapter = DayChapterModel.fromJson(_buildValidDayJson());
      final diceChoice = chapter.scenes.first.choices.first;
      final gameState = GameState();
      final diceEngine = DiceEngine(random: Random(1));
      DiceRollResult? confirmedResult;
      DiceOutcome? confirmedOutcome;

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: DiceOverlay(
              diceEngine: diceEngine,
              gameState: gameState,
              choice: diceChoice,
              initialResult: const DiceRollResult(
                rawRoll: 23,
                finalRoll: 23,
                tier: DiceOutcomeTier.neutral,
              ),
              onConfirm: (result, outcome) {
                confirmedResult = result;
                confirmedOutcome = outcome;
              },
            ),
          ),
        ),
      );

      expect(find.text('23 / 36'), findsOneWidget);
      expect(find.text('Nötr'), findsOneWidget);
      expect(find.text('Kader Jetonu Kullan (Kalan: 3)'), findsOneWidget);
      expect(find.text('Yeniden At (-1 Jeton)'), findsOneWidget);
      // -4 Çıkar butonu kaldırıldı (işlevsiz tuzak).
      expect(find.text('-4 Çıkar (-1 Jeton)'), findsNothing);

      await tester.tap(find.text('+4 Ekle (-1 Jeton)'));
      await tester.pump();
      await tester.pump(const Duration(seconds: 2));

      expect(gameState.fateTokens, 2);
      expect(find.text('27 / 36'), findsOneWidget);
      expect(find.text('Başarı'), findsOneWidget);
      expect(find.text('Ham Zar: 23 • +4 Müdahale'), findsOneWidget);

      await tester.tap(find.text('Kaderini Kabul Et'));
      await tester.pump();

      expect(confirmedResult?.finalRoll, 27);
      expect(confirmedResult?.tier, DiceOutcomeTier.success);
      expect(confirmedOutcome?.nextSceneId, 'd1_s02_vadi');
    });
  });
}
