import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/app_settings.dart';
import 'package:the_luck_of_fate/core/audio_service.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/save_service.dart';
import 'package:the_luck_of_fate/core/turkish_text.dart';
import 'package:the_luck_of_fate/features/dice_overlay/dice_overlay.dart';
import 'package:the_luck_of_fate/features/game_screen/end_panels.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/features/game_screen/resource_bar.dart';
import 'package:the_luck_of_fate/features/menu/main_menu_screen.dart';
import 'package:the_luck_of_fate/features/widgets/atmosphere.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

class _SpyAudioBackend implements AudioBackend {
  int stopBgmCount = 0;
  int stopAmbientCount = 0;

  @override
  Future<void> playSfx(Sfx sfx) async {}

  @override
  Future<void> startAmbient(Ambient ambient) async {}

  @override
  Future<void> stopAmbient() async {
    stopAmbientCount += 1;
  }

  @override
  Future<void> startBgm(BgmTrack track) async {}

  @override
  Future<void> stopBgm() async {
    stopBgmCount += 1;
  }
}

Widget _wrapWithApp(Widget child) {
  return MaterialApp(
    theme: ThemeData.dark(useMaterial3: true),
    home: Scaffold(body: child),
  );
}

DayChapterModel _loadDay(int day) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$day.json').readAsStringSync())
          as Map<String, dynamic>,
    );

void main() {
  setUp(() async {
    SharedPreferences.setMockInitialValues({});
    AudioService.instance.useBackend(const NoopAudioBackend());
    await AppSettings.instance.init();
    await AppSettings.instance.resetDefaults();
  });

  tearDown(() async {
    AudioService.instance.useBackend(const NoopAudioBackend());
    await AppSettings.instance.resetDefaults();
  });

  group('1. Türkçe metin ve karakter adları', () {
    test('toTurkishUpper i/I/ğ/ü/ş/ö/ç dönüşümlerini doğru uygular', () {
      expect(toTurkishUpper('Pip'), 'PİP');
      expect(toTurkishUpper('ışık'), 'IŞIK');
      expect(toTurkishUpper('İstanbul'), 'İSTANBUL');
      expect(toTurkishUpper('küğşöç'), 'KÜĞŞÖÇ');
    });

    test('day1..day7 içindeki tüm character_id değerleri Türkçe isim haritasındadır',
        () {
      final seenIds = <String>{};
      for (var d = 1; d <= 7; d++) {
        final chapter = _loadDay(d);
        for (final scene in chapter.scenes) {
          if (scene.characterId != null) {
            seenIds.add(scene.characterId!);
          }
        }
      }
      expect(seenIds, isNotEmpty);
      for (final id in seenIds) {
        expect(
          kCharacterNames.containsKey(id),
          isTrue,
          reason: '$id için kCharacterNames kaydı eksik',
        );
        final display = characterDisplayName(id);
        expect(display.trim(), isNotEmpty);
        expect(display.contains('_'), isFalse, reason: '$id -> $display');
      }
    });
  });

  group('2. AppSettings kalıcılığı ve sıfırlama', () {
    test('ses seviyeleri, yazım hızı ve metin ölçeği kalıcı olarak saklanır',
        () async {
      final settings = AppSettings.instance;
      await settings.setBgmVolume(0.25);
      await settings.setAmbientVolume(0.45);
      await settings.setSfxVolume(0.85);
      await settings.setTypingSpeed(TypingSpeed.instant);
      await settings.setTextScale(1.3);

      await settings.init();
      expect(settings.bgmVolume, closeTo(0.25, 0.001));
      expect(settings.ambientVolume, closeTo(0.45, 0.001));
      expect(settings.sfxVolume, closeTo(0.85, 0.001));
      expect(settings.typingSpeed, TypingSpeed.instant);
      expect(settings.textScale, closeTo(1.3, 0.001));

      await settings.resetDefaults();
      expect(settings.bgmVolume, closeTo(1.0, 0.001));
      expect(settings.ambientVolume, closeTo(1.0, 0.001));
      expect(settings.sfxVolume, closeTo(1.0, 0.001));
      expect(settings.typingSpeed, TypingSpeed.normal);
      expect(settings.textScale, closeTo(1.0, 0.001));
    });
  });

  group('3. SaveService 3 kayıt yuvası', () {
    test('slot 0 legacy anahtarıyla uyumludur, slot 1 ve 2 bağımsız çalışır',
        () async {
      const saves = SaveService();
      final s0 = GameState()
        ..addFlags(['yoldas_darya'])
        ..transitionToScene(
          const SceneModel(
            id: 's0_scene',
            day: 2,
            title: 'İkinci Gün',
            backgroundId: 'swamp',
            dialogue: [DialogueLine(speaker: null, text: 'Test.')],
            choices: [],
          ),
        );
      final s1 = GameState()
        ..addFlags(['yoldas_pip'])
        ..transitionToScene(
          const SceneModel(
            id: 's1_scene',
            day: 4,
            title: 'Dördüncü Gün',
            backgroundId: 'forest',
            dialogue: [DialogueLine(speaker: null, text: 'Test 4.')],
            choices: [],
          ),
        );

      await saves.save(s0, slot: 0);
      await saves.save(s1, slot: 1);

      final prefs = await SharedPreferences.getInstance();
      expect(prefs.containsKey(SaveService.saveKey), isTrue);
      expect(await saves.hasSave(slot: 0), isTrue);
      expect(await saves.hasSave(slot: 1), isTrue);
      expect(await saves.hasSave(slot: 2), isFalse);

      final slots = await saves.listSlots();
      expect(slots.length, 3);
      expect(slots[0], isNotNull);
      expect(slots[0]!.day, 2);
      expect(slots[0]!.companionName, 'Darya');
      expect(slots[0]!.savedAtIso, isNotNull);
      expect(slots[1]!.day, 4);
      expect(slots[1]!.companionName, 'Pip');
      expect(slots[2], isNull);

      await saves.clear(slot: 1);
      expect(await saves.hasSave(slot: 0), isTrue);
      expect(await saves.hasSave(slot: 1), isFalse);
    });
  });

  group('4. MainMenuScreen kayıt onayı, yuvalar ve ayarlar', () {
    testWidgets(
        'kayıt varken Yeni Yolculuğa Başla onay diyalogu açar; yuvalar ve ayarlar diyalogu açılır',
        (tester) async {
      const saves = SaveService();
      await saves.save(GameState(), slot: 0);

      await tester.pumpWidget(
        MaterialApp(
          theme: ThemeData.dark(useMaterial3: true),
          home: const MainMenuScreen(),
        ),
      );
      await tester.pump(const Duration(milliseconds: 300));
      await tester.pump(const Duration(milliseconds: 300));

      final newGameBtn = find.text('Yeni Yolculuğa Başla');
      await tester.ensureVisible(newGameBtn);
      await tester.tap(newGameBtn);
      await tester.pump(const Duration(milliseconds: 250));

      expect(find.byKey(const Key('new_game_confirm_dialog')), findsOneWidget);
      await tester.tap(find.byKey(const Key('new_game_cancel')));
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.byKey(const Key('new_game_confirm_dialog')), findsNothing);

      final slotsBtn = find.byKey(const Key('save_slots_button'));
      await tester.ensureVisible(slotsBtn);
      await tester.tap(slotsBtn);
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.byKey(const Key('save_slots_dialog')), findsOneWidget);
      expect(find.byKey(const Key('save_slot_0')), findsOneWidget);
      final closeSlots = find.text('Kapat');
      await tester.ensureVisible(closeSlots);
      await tester.tap(closeSlots);
      await tester.pump(const Duration(milliseconds: 250));

      await tester.tap(find.byKey(const Key('settings_button')));
      await tester.pump(const Duration(milliseconds: 250));
      expect(find.byKey(const Key('settings_dialog')), findsOneWidget);
    });
  });

  group('5. DiceOverlay sayısal sonuç özeti ve anlık kayıt', () {
    testWidgets(
        'dice_outcome_effects görünür ve jeton kullanımında onStateChanged tetiklenir',
        (tester) async {
      final state = GameState();
      var stateChangeCount = 0;

      final choice = ChoiceModel(
        id: 'test_dice',
        text: 'Riskli atış',
        requiresDice: true,
        diceTag: DiceTags.combat,
        diceOutcomes: const {
          DiceOutcomeTier.criticalFailure: DiceOutcome(
            outcomeText: 'Kritik darbe aldın.',
            statChanges: StatChanges(health: -10, fateTokens: -1),
            nextSceneId: 'next_s',
          ),
          DiceOutcomeTier.failure: DiceOutcome(
            outcomeText: 'Hafif sıyrık.',
            statChanges: StatChanges(health: -3),
            nextSceneId: 'next_s',
          ),
          DiceOutcomeTier.neutral: DiceOutcome(
            outcomeText: 'Dengeli geçiş.',
            statChanges: StatChanges.zero,
            nextSceneId: 'next_s',
          ),
          DiceOutcomeTier.success: DiceOutcome(
            outcomeText: 'Güçlü başarı.',
            statChanges: StatChanges(health: 4),
            grantItems: ['kuru_et'],
            nextSceneId: 'next_s',
          ),
          DiceOutcomeTier.criticalSuccess: DiceOutcome(
            outcomeText: 'Kusursuz zafer.',
            statChanges: StatChanges(fateTokens: 1),
            nextSceneId: 'next_s',
          ),
        },
      );

      await tester.pumpWidget(
        _wrapWithApp(
          DiceOverlay(
            diceEngine: DiceEngine(),
            gameState: state,
            choice: choice,
            initialResult: const DiceRollResult(
              rawRoll: 5,
              finalRoll: 5,
              tier: DiceOutcomeTier.criticalFailure,
            ),
            onConfirm: (result, outcome) {},
            onStateChanged: () => stateChangeCount += 1,
          ),
        ),
      );
      await tester.pump(const Duration(milliseconds: 250));

      final effectsFinder = find.byKey(const Key('dice_outcome_effects'));
      expect(effectsFinder, findsOneWidget);
      expect(
        find.descendant(of: effectsFinder, matching: find.textContaining('-10 Can')),
        findsOneWidget,
      );
      expect(
        find.descendant(of: effectsFinder, matching: find.textContaining('-1 Jeton')),
        findsOneWidget,
      );

      final rerollBtn = find.text('Yeniden At (-1 Jeton)');
      await tester.ensureVisible(rerollBtn);
      await tester.tap(rerollBtn);
      await tester.pump(const Duration(milliseconds: 200));

      expect(stateChangeCount, 1);
      expect(state.fateTokens, 2);
    });
  });

  group('6. GameScreen ölümcül stay_in_scene ve dispose ses davranışı', () {
    testWidgets('ölümcül stay_in_scene seçiminde response_dialogue görünür kalır',
        (tester) async {
      await AppSettings.instance.setTypingSpeed(TypingSpeed.instant);
      final chapter = DayChapterModel(
        day: 1,
        dayTitle: 'Test Günü',
        entrySceneId: 's1',
        scenes: [
          SceneModel(
            id: 's1',
            day: 1,
            title: 'Test Sahnesi',
            backgroundId: 'village_square',
            skipSceneDrain: true,
            dialogue: const [
              DialogueLine(speaker: null, text: 'Sahnede bekliyorsun.'),
            ],
            choices: [
              ChoiceModel(
                id: 'c_lethal_stay',
                text: 'Zehri iç',
                requiresDice: false,
                stayInScene: true,
                nextSceneId: 's1',
                statChanges: const StatChanges(health: -120),
                responseDialogue: const [
                  DialogueLine(
                    speaker: null,
                    text: 'Ölümcül cevap metni görünür kalmalı.',
                  ),
                ],
              ),
              const ChoiceModel(
                id: 'c_next',
                text: 'Devam et',
                requiresDice: false,
                nextSceneId: 's1',
              ),
            ],
          ),
        ],
      );

      final state = GameState()..transitionToScene(chapter.scenes.first);

      await tester.pumpWidget(
        MaterialApp(
          theme: ThemeData.dark(useMaterial3: true),
          home: GameScreen(
            gameState: state,
            diceEngine: DiceEngine(),
            chapter: chapter,
            stopAudioOnDispose: false,
          ),
        ),
      );
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 200));

      final lethalChoice = find.text('Zehri iç');
      await tester.ensureVisible(lethalChoice);
      await tester.tap(lethalChoice);
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));

      expect(state.isDead, isTrue);
      expect(
        find.byKey(const Key('response_c_lethal_stay')),
        findsOneWidget,
      );
      expect(
        find.textContaining(
          'Ölümcül cevap metni görünür kalmalı.',
          findRichText: true,
        ),
        findsOneWidget,
      );
    });

    testWidgets(
        'stopAudioOnDispose false iken arka uç müziği durdurulmaz, true iken durdurulur',
        (tester) async {
      final spy = _SpyAudioBackend();
      AudioService.instance.useBackend(spy);

      const chapter = DayChapterModel(
        day: 1,
        dayTitle: 'Ses Testi',
        entrySceneId: 's1',
        scenes: [
          SceneModel(
            id: 's1',
            day: 1,
            title: 'Başlangıç',
            backgroundId: 'village_square',
            dialogue: [DialogueLine(speaker: null, text: 'Ses kontrolü.')],
            choices: [
              ChoiceModel(
                id: 'c1',
                text: 'İlerle',
                requiresDice: false,
                nextSceneId: 's1',
              ),
            ],
          ),
        ],
      );

      await tester.pumpWidget(
        MaterialApp(
          theme: ThemeData.dark(useMaterial3: true),
          home: GameScreen(
            gameState: GameState(),
            diceEngine: DiceEngine(),
            chapter: chapter,
            stopAudioOnDispose: false,
          ),
        ),
      );
      await tester.pump(const Duration(milliseconds: 100));

      await tester.pumpWidget(const SizedBox.shrink());
      await tester.pump();
      expect(spy.stopBgmCount, 0);
      expect(spy.stopAmbientCount, 0);

      await tester.pumpWidget(
        MaterialApp(
          theme: ThemeData.dark(useMaterial3: true),
          home: GameScreen(
            gameState: GameState(),
            diceEngine: DiceEngine(),
            chapter: chapter,
            stopAudioOnDispose: true,
          ),
        ),
      );
      await tester.pump(const Duration(milliseconds: 100));

      await tester.pumpWidget(const SizedBox.shrink());
      await tester.pump();
      expect(spy.stopBgmCount, greaterThan(0));
      expect(spy.stopAmbientCount, greaterThan(0));
    });
  });

  group('7. CharacterJournalDialog, SettingsDialog ve ResourceBar 360dp', () {
    testWidgets('360dp ekranda taşma olmadan günlük ve ayar diyaloglarını açar',
        (tester) async {
      tester.view.physicalSize = const Size(360, 800);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(() {
        tester.view.resetPhysicalSize();
        tester.view.resetDevicePixelRatio();
      });

      final state = GameState()..addFlags(['yoldas_darya', 'kuf_goz_ilk_temas']);

      await tester.pumpWidget(
        _wrapWithApp(
          ResourceBar(
            gameState: state,
            onMenuTap: () {},
          ),
        ),
      );
      await tester.pump(const Duration(milliseconds: 200));
      expect(tester.takeException(), isNull);

      await tester.tap(find.byKey(const Key('journal_button')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('journal_dialog')), findsOneWidget);
      final journalClose = find.byKey(const Key('journal_close'));
      await tester.ensureVisible(journalClose);
      await tester.pumpAndSettle();
      await tester.tap(journalClose);
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('journal_dialog')), findsNothing);

      await tester.tap(find.byKey(const Key('settings_button')));
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('settings_dialog')), findsOneWidget);
      final instantBtn = find.byKey(const Key('speed_instant'));
      await tester.ensureVisible(instantBtn);
      await tester.pumpAndSettle();
      await tester.tap(instantBtn);
      await tester.pumpAndSettle();
      expect(AppSettings.instance.typingSpeed, TypingSpeed.instant);
      final settingsClose = find.byKey(const Key('settings_close'));
      await tester.ensureVisible(settingsClose);
      await tester.pumpAndSettle();
      await tester.tap(settingsClose);
      await tester.pumpAndSettle();
      expect(find.byKey(const Key('settings_dialog')), findsNothing);
    });
  });

  group('8. EndingPanel yeniden başlatma ve görsel dekorasyon', () {
    testWidgets('EndingPanel SceneBackdrop içerir ve ending_restart çalışır',
        (tester) async {
      var restarted = false;
      const endingScene = SceneModel(
        id: 'd7_s22_ending_peaceful_return',
        day: 7,
        title: 'Huzurlu Dönüş',
        backgroundId: 'ending_peaceful',
        isEnding: true,
        endingType: EndingType.peacefulReturn,
        dialogue: [
          DialogueLine(speaker: null, text: 'Zar sunağın kenarında kırıldı.'),
        ],
        choices: [],
      );

      await tester.pumpWidget(
        _wrapWithApp(
          EndingPanel(
            ending: EndingType.peacefulReturn,
            scene: endingScene,
            gameState: GameState(),
            onExit: () {},
            onRestart: () => restarted = true,
          ),
        ),
      );
      await tester.pump(const Duration(milliseconds: 250));

      expect(find.byType(SceneBackdrop), findsOneWidget);
      final restartBtn = find.byKey(const Key('ending_restart'));
      await tester.ensureVisible(restartBtn);
      await tester.tap(restartBtn);
      await tester.pump();
      expect(restarted, isTrue);
    });
  });

  group('9. 4-7. Gün hikaye ve bayrak kalite güvencesi', () {
    test('tüm 7 günde 40 kelimenin altında sahne yoktur ve d7_s22 notu temizdir',
        () {
      for (var d = 1; d <= 7; d++) {
        final chapter = _loadDay(d);
        for (final scene in chapter.scenes) {
          final words = scene.dialogue
              .map(
                (l) => l.text
                    .split(RegExp(r'\s+'))
                    .where((w) => w.isNotEmpty)
                    .length,
              )
              .fold<int>(0, (a, b) => a + b);
          expect(
            words,
            greaterThanOrEqualTo(40),
            reason: 'Gün $d ${scene.id} yalnız $words kelime içeriyor',
          );
          if (scene.id.startsWith('d7_s22')) {
            final fullText = scene.dialogue.map((l) => l.text).join(' ');
            expect(
              fullText,
              isNot(contains('Huzurlu, acı-tatlı, kesin bir kapanış.')),
            );
          }
        }
      }
    });

    test(
        'c17_kafes_run yoldas_sadik dışlar ve genel yoldaş seçenekleri yoldas_kaybedildi korur',
        () {
      final d7 = _loadDay(7);
      final s17 = d7.findScene('d7_s17_son_karar')!;
      final kafesRun = s17.choices.firstWhere((c) => c.id == 'c17_kafes_run');
      expect(kafesRun.forbiddenFlags, contains('yoldas_sadik'));

      for (var d = 4; d <= 7; d++) {
        final chapter = _loadDay(d);
        for (final scene in chapter.scenes) {
          for (final choice in scene.choices) {
            if (scene.id == 'd4_s18_yoldas_ikilemi' && choice.id == 'c18_nobet') {
              expect(choice.forbiddenFlags, ['yalniz_yolcu']);
              continue;
            }
            if (choice.forbiddenFlags.contains('yalniz_yolcu')) {
              expect(
                choice.forbiddenFlags,
                contains('yoldas_kaybedildi'),
                reason: '${scene.id}/${choice.id} yoldas_kaybedildi içermeli',
              );
            }
          }
        }
      }
    });
  });
}
