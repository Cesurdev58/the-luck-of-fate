import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/save_service.dart';
import 'package:the_luck_of_fate/core/story_repository.dart';
import 'package:the_luck_of_fate/features/camp/campfire_screen.dart';
import 'package:the_luck_of_fate/features/dice_overlay/dice_overlay.dart';
import 'package:the_luck_of_fate/features/game_screen/choice_button.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/features/game_screen/resource_bar.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';
import 'package:the_luck_of_fate/models/skill_model.dart';

/// `assets/data` dosyalarını doğrudan diskten okuyan, FakeAsync dostu sahte bundle.
class _DiskBundle extends CachingAssetBundle {
  @override
  Future<ByteData> load(String key) async {
    final f = File(key);
    if (!f.existsSync()) {
      throw FlutterError('Unable to load asset: "$key".');
    }
    return ByteData.sublistView(Uint8List.fromList(f.readAsBytesSync()));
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
      jsonDecode(File('assets/data/day$day.json').readAsStringSync()) as Map<String, dynamic>,
    );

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

void _phone(WidgetTester tester) {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
}

ChoiceModel _choice({String? tag, bool dice = true}) {
  Map<String, dynamic> band(String t) => {
        'outcome_text': t,
        'stat_changes': <String, dynamic>{},
        'next_scene_id': 'd1_s02_x',
        'set_flags': <String>[],
      };
  return ChoiceModel.fromJson({
    'id': 'c',
    'text': 'Savaş.',
    'requires_dice': dice,
    'dice_outcomes': dice
        ? {
            '1-6': band('Felaket'),
            '7-15': band('Kötü'),
            '16-25': band('Nötr metin'),
            '26-33': band('Zafer'),
            '34-36': band('Kader'),
          }
        : null,
    'stat_changes': <String, dynamic>{},
    'next_scene_id': dice ? null : 'd1_s02_x',
    'dice_tag': ?tag,
  });
}

Future<void> _pumpBar(WidgetTester tester, GameState state) async {
  _phone(tester);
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
  TestWidgetsFlutterBinding.ensureInitialized();

  group('Çanta butonu ve envanter penceresi', () {
    testWidgets('ResourceBar\'da Çanta butonu dolu/toplam slotu gösterir', (tester) async {
      final s = GameState();
      await _pumpBar(tester, s);
      expect(find.byKey(const Key('bag_button')), findsOneWidget);
      expect(find.byKey(const Key('bag_button')), findsOneWidget);
      expect(find.text('2/3'), findsOneWidget);
      s.grantItem('deri_heybe');
      await tester.pump();
      expect(find.text('2/6'), findsOneWidget);
    });

    testWidgets('Pencere: ekipman slotları, çanta slotları, depo ve hikâye eşyaları görünür', (tester) async {
      final s = GameState()
        ..addFlags(['kader_zari_alindi', 'kule_gunlugu_bulundu'])
        ..grantItem('kivrik_hancer')
        ..grantItem('demir_kilic');
      await _pumpBar(tester, s);
      await tester.tap(find.byKey(const Key('bag_button')));
      await tester.pumpAndSettle();

      expect(find.byKey(const Key('inventory_dialog')), findsOneWidget);
      expect(find.text('Seviye 1 · Yırtık Kese · 2/3 slot'), findsOneWidget);
      expect(find.text('EKİPMAN'), findsOneWidget);
      expect(find.byKey(const Key('equipped_weapon')), findsOneWidget);
      expect(find.text('Kıvrık Hançer'), findsOneWidget);
      expect(find.text('Boş'), findsNWidgets(2)); // zırh + tılsım
      expect(find.text('Su Matarası'), findsOneWidget);
      expect(find.text('Kurutulmuş Et'), findsOneWidget);
      expect(find.text('Boş slot'), findsOneWidget);
      expect(find.text('EKİPMAN DEPOSU'), findsOneWidget);
      expect(find.byKey(const Key('equip_demir_kilic')), findsOneWidget);
      expect(find.byKey(const Key('story_item_kader_zari_alindi')), findsOneWidget);
      expect(find.byKey(const Key('story_item_kule_gunlugu_bulundu')), findsOneWidget);
      expect(find.textContaining('slot yemez'), findsOneWidget);
    });

    testWidgets('Kullan: tüketilebilir etkisi uygulanır ve slot boşalır', (tester) async {
      final s = GameState()..applyStatChanges(const StatChanges(thirst: -60));
      await _pumpBar(tester, s);
      await tester.tap(find.byKey(const Key('bag_button')));
      await tester.pumpAndSettle();
      expect(s.thirst, 40);
      await tester.tap(find.byKey(const Key('use_item_0')));
      await tester.pumpAndSettle();
      expect(s.thirst, 75);
      expect(s.bagUsed, 1);
      expect(find.text('Su Matarası'), findsNothing);
      expect(find.text('Seviye 1 · Yırtık Kese · 1/3 slot'), findsOneWidget);
    });

    testWidgets('Kuşan / Çıkar: ekipman değişir ve bonus metni görünür', (tester) async {
      final s = GameState()
        ..grantItem('kivrik_hancer')
        ..grantItem('demir_kilic');
      await _pumpBar(tester, s);
      await tester.tap(find.byKey(const Key('bag_button')));
      await tester.pumpAndSettle();

      await tester.ensureVisible(find.byKey(const Key('equip_demir_kilic')));
      await tester.tap(find.byKey(const Key('equip_demir_kilic')));
      await tester.pumpAndSettle();
      expect(s.equippedIn(EquipSlot.weapon)?.id, 'demir_kilic');
      expect(find.text('Demir Kılıç'), findsOneWidget);
      expect(find.text('Çatışma zarlarına +3'), findsOneWidget);

      final unequip = find.byKey(const Key('unequip_weapon'));
      await tester.ensureVisible(unequip);
      await tester.tap(unequip);
      await tester.pumpAndSettle();
      expect(s.equippedIn(EquipSlot.weapon), isNull);
      expect(find.byKey(const Key('equip_demir_kilic')), findsOneWidget);
      expect(find.byKey(const Key('equip_kivrik_hancer')), findsOneWidget);
    });

    testWidgets('Çanta yükselince başlıktaki seviye ve slot sayısı güncellenir', (tester) async {
      final s = GameState()..grantItem('kasif_sirt_cantasi');
      await _pumpBar(tester, s);
      await tester.tap(find.byKey(const Key('bag_button')));
      await tester.pumpAndSettle();
      expect(find.text('Seviye 3 · Kaşif Sırt Çantası · 2/9 slot'), findsOneWidget);
      expect(find.text('Boş slot'), findsNWidgets(7));
    });
  });

  group('Seçim butonu ve zar penceresi', () {
    testWidgets('ChoiceButton toplam bonusu gösterir: [d36 Zar At · +4 Bonus]', (tester) async {
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: Column(children: [
            ChoiceButton(choice: _choice(tag: 'combat'), enabled: true, bonus: 4, onPressed: () {}),
            ChoiceButton(choice: _choice(), enabled: true, onPressed: () {}),
          ]),
        ),
      ));
      expect(find.textContaining('[d36 Zar At · +4 Bonus]'), findsOneWidget);
      expect(find.textContaining('[d36 Zar At]'), findsOneWidget);
    });

    testWidgets('ChoiceButton eşya ve yetenek koşulu rozetlerini gösterir', (tester) async {
      final c = ChoiceModel.fromJson({
        'text': 'Satın al.',
        'requires_dice': false,
        'dice_outcomes': null,
        'stat_changes': {'gold': -15},
        'next_scene_id': 'd1_s02_x',
        'grant_items': ['deri_heybe'],
        'required_skills': ['irfan_run_okuyucu'],
      });
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(body: ChoiceButton(choice: c, enabled: true, onPressed: () {})),
      ));
      expect(find.textContaining('Deri Heybe'), findsOneWidget);
      expect(find.textContaining('◆ Rün Okuyucu'), findsOneWidget);
    });

    testWidgets('DiceOverlay: bonus kaynakları tek tek ve toplam olarak listelenir', (tester) async {
      _phone(tester);
      final s = GameState()
        ..addFlags(['yoldas_darya'])
        ..grantItem('demir_kilic');
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: DiceOverlay(
            diceEngine: DiceEngine(random: Random(1)),
            gameState: s,
            choice: _choice(tag: 'combat'),
            initialResult: const DiceRollResult(
              rawRoll: 14,
              finalRoll: 18,
              tier: DiceOutcomeTier.neutral,
              bonus: 4,
            ),
            onConfirm: (_, _) {},
          ),
        ),
      ));
      expect(find.byKey(const Key('dice_bonus_panel')), findsOneWidget);
      expect(find.text('BONUSLAR · Çatışma'), findsOneWidget);
      expect(find.text('Demir Kılıç'), findsOneWidget);
      expect(find.text('Yoldaş Darya'), findsOneWidget);
      expect(find.text('+3'), findsOneWidget);
      expect(find.text('+2'), findsOneWidget);
      expect(find.text('Zar 14 + Bonus 4 (maks +4) = 18'), findsOneWidget);
    });

    testWidgets('DiceOverlay: etiketsiz zarda bonus paneli görünmez (eski içerik)', (tester) async {
      _phone(tester);
      final s = GameState()..addFlags(['yoldas_darya']);
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: DiceOverlay(
            diceEngine: DiceEngine(random: Random(1)),
            gameState: s,
            choice: _choice(),
            initialResult: const DiceRollResult(rawRoll: 14, finalRoll: 14, tier: DiceOutcomeTier.failure),
            onConfirm: (_, _) {},
          ),
        ),
      ));
      expect(find.byKey(const Key('dice_bonus_panel')), findsNothing);
    });

    testWidgets('DiceOverlay: Zarı Bük ile jeton butonları ±6 olur ve uygulanır', (tester) async {
      _phone(tester);
      final s = GameState()..grantSkillPoint(3);
      s.learnSkill(SkillIds.kaderinNabzi);
      s.learnSkill(SkillIds.runOkuyucu);
      s.learnSkill(SkillIds.zariBuk);
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: DiceOverlay(
            diceEngine: DiceEngine(random: Random(1)),
            gameState: s,
            choice: _choice(tag: 'lore'),
            initialResult: const DiceRollResult(rawRoll: 20, finalRoll: 20, tier: DiceOutcomeTier.neutral),
            onConfirm: (_, _) {},
          ),
        ),
      ));
      expect(find.text('+6 Ekle (-1 Jeton)'), findsOneWidget);
      expect(find.text('-6 Çıkar (-1 Jeton)'), findsNothing);
      await tester.tap(find.text('+6 Ekle (-1 Jeton)'));
      await tester.pump();
      await tester.pump(const Duration(seconds: 2));
      expect(find.text('26 / 36'), findsOneWidget);
      expect(s.fateTokens, 2);
    });

    testWidgets('DiceOverlay: Hileli Bilek ücretsiz yeniden atma jeton harcamaz, günde 1 kez', (tester) async {
      _phone(tester);
      final s = GameState()..grantSkillPoint(2);
      s.learnSkill(SkillIds.keskinGoz);
      s.learnSkill(SkillIds.hileliBilek);
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: DiceOverlay(
            diceEngine: DiceEngine(random: Random(5)),
            gameState: s,
            choice: _choice(tag: 'stealth'),
            initialResult: const DiceRollResult(rawRoll: 3, finalRoll: 3, tier: DiceOutcomeTier.criticalFailure),
            onConfirm: (_, _) {},
          ),
        ),
      ));
      final free = find.byKey(const Key('free_reroll'));
      expect(free, findsOneWidget);
      await tester.ensureVisible(free);
      await tester.tap(free);
      await tester.pump();
      await tester.pump(const Duration(seconds: 2));
      expect(s.fateTokens, 3);
      expect(s.freeRerollAvailable, isFalse);
      expect(find.byKey(const Key('free_reroll')), findsNothing);
    });

    testWidgets('DiceOverlay: Gölge Yürüyüşü bilgisi panelde gösterilir', (tester) async {
      _phone(tester);
      final s = GameState()
        ..addFlags(['pelerin_alindi'])
        ..grantSkillPoint(3);
      s.learnSkill(SkillIds.keskinGoz);
      s.learnSkill(SkillIds.hileliBilek);
      s.learnSkill(SkillIds.golgeYuruyusu);
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: DiceOverlay(
            diceEngine: DiceEngine(random: Random(2)),
            gameState: s,
            choice: _choice(tag: 'stealth'),
            initialResult: const DiceRollResult(
              rawRoll: 2,
              finalRoll: 7,
              tier: DiceOutcomeTier.failure,
              bonus: 2,
              canSoften: true,
              softened: true,
            ),
            onConfirm: (_, _) {},
          ),
        ),
      ));
      expect(find.text('Kapüşonlu Pelerin'), findsOneWidget);
      expect(find.textContaining('Gölge Yürüyüşü: Felaket'), findsOneWidget);
      expect(find.textContaining('(Gölge Yürüyüşü)'), findsOneWidget);
    });
  });

  group('Kamp Ateşi', () {
    Future<GameState> pumpCamp(WidgetTester tester, {VoidCallback? onContinue}) async {
      _phone(tester);
      final s = GameState()..grantSkillPoint();
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: SingleChildScrollView(
            child: CampfireScreen(
              gameState: s,
              day: 1,
              dayTitle: 'Uyanış ve Kül Köyü',
              onContinue: onContinue ?? () {},
            ),
          ),
        ),
      ));
      await tester.pump();
      return s;
    }

    testWidgets('Gün özeti, +1 Yetenek Puanı ve Şafakla Yola Çık düğmesi görünür', (tester) async {
      await pumpCamp(tester);
      expect(find.text('Kamp Ateşi'), findsOneWidget);
      expect(find.textContaining('1. Gün Sona Erdi'), findsOneWidget);
      expect(find.text('GÜN ÖZETİ'), findsOneWidget);
      expect(find.textContaining('+1 Yetenek Puanı kazandın · Kullanılabilir: 1'), findsOneWidget);
      expect(find.text('ERZAK · ÇANTADAN KULLAN'), findsOneWidget);
      expect(find.text('Şafakla Yola Çık'), findsOneWidget);
    });

    testWidgets('3 dal × 3 kademe: ağaçta 9 yetenek görünür', (tester) async {
      await pumpCamp(tester);
      expect(find.text('YETENEK AĞACI'), findsOneWidget);
      for (final skill in SkillCatalog.all) {
        expect(find.byKey(Key('skill_${skill.id}')), findsOneWidget, reason: skill.id);
      }
      for (final b in SkillBranch.values) {
        expect(find.textContaining(b.label.toUpperCase()), findsWidgets);
      }
    });

    testWidgets('Yalnızca 1. kademeler öğrenilebilir; öğrenince puan düşer, sonraki açılır', (tester) async {
      final s = await pumpCamp(tester);
      expect(find.byKey(const Key('learn_${SkillIds.sertKabuk}')), findsOneWidget);
      expect(find.byKey(const Key('learn_${SkillIds.keskinGoz}')), findsOneWidget);
      expect(find.byKey(const Key('learn_${SkillIds.kaderinNabzi}')), findsOneWidget);
      expect(find.byKey(const Key('learn_${SkillIds.kanliAzim}')), findsNothing);
      expect(find.byKey(const Key('learn_${SkillIds.zariBuk}')), findsNothing);

      final btn = find.byKey(const Key('learn_${SkillIds.sertKabuk}'));
      await tester.ensureVisible(btn);
      await tester.tap(btn);
      await tester.pump();
      expect(s.hasSkill(SkillIds.sertKabuk), isTrue);
      expect(s.skillPoints, 0);
      expect(find.text('Öğrenildi'), findsOneWidget);
      // Puan bitti: hiçbir "Öğren" düğmesi kalmaz.
      expect(find.byKey(const Key('learn_${SkillIds.kanliAzim}')), findsNothing);
      s.grantSkillPoint();
      await tester.pump();
      expect(find.byKey(const Key('learn_${SkillIds.kanliAzim}')), findsOneWidget);
    });

    testWidgets('Kamp ateşinde çantadan erzak kullanılabilir', (tester) async {
      _phone(tester);
      final s = GameState()..applyStatChanges(const StatChanges(hunger: -50));
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: SingleChildScrollView(
            child: CampfireScreen(gameState: s, day: 1, dayTitle: 'X', onContinue: () {}),
          ),
        ),
      ));
      final use = find.byKey(const Key('use_item_1')); // Kurutulmuş Et
      await tester.ensureVisible(use);
      await tester.tap(use);
      await tester.pump();
      expect(s.hunger, 80);
      expect(s.bagUsed, 1);
    });

    testWidgets('Şafakla Yola Çık geri çağrıyı tetikler', (tester) async {
      var called = 0;
      await pumpCamp(tester, onContinue: () => called++);
      final btn = find.byKey(const Key('camp_continue'));
      await tester.ensureVisible(btn);
      await tester.tap(btn);
      expect(called, 1);
    });
  });

  group('Oyun akışı: gün sonu kampı, kayıt ve eşya bildirimleri', () {
    Future<GameState> pumpGame(
      WidgetTester tester, {
      required DayChapterModel chapter,
      required String startSceneId,
      bool resume = false,
      Map<String, Object> prefs = const {},
    }) async {
      _phone(tester);
      SharedPreferences.resetStatic();
      SharedPreferences.setMockInitialValues(prefs);
      final state = GameState();
      if (resume) {
        final raw = prefs[SaveService.saveKey] as String;
        state.loadFromJson(jsonDecode(raw) as Map<String, dynamic>);
      } else {
        state.transitionToScene(chapter.findScene(startSceneId)!);
      }
      await tester.pumpWidget(MaterialApp(
        home: GameScreen(
          gameState: state,
          diceEngine: DiceEngine(),
          chapter: chapter,
          repository: StoryRepository(bundle: _DiskBundle()),
          resumeChapterEnd: resume,
        ),
      ));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      return state;
    }

    Future<void> finishDialogue(WidgetTester tester) async {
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

    testWidgets('Gün sonu: Kamp Ateşi açılır, +1 puan verilir, kayda kamp işareti yazılır', (tester) async {
      final s = await pumpGame(
        tester,
        chapter: _readDay(1),
        startSceneId: 'd1_s25_terk_edilmis_gozcu_kulesi',
      );
      expect(s.skillPoints, 0);
      await finishDialogue(tester);
      final choice = find.text('Aşağıdan seslen: \'Kimsin? Ne istiyorsun?\'');
      await tester.ensureVisible(choice);
      await tester.tap(choice);
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      await _playResponse(tester);

      expect(find.byKey(const Key('campfire_screen')), findsOneWidget);
      expect(s.skillPoints, 1);
      expect(s.currentSceneId, 'd1_s25_terk_edilmis_gozcu_kulesi'); // henüz yeni güne geçilmedi
      final data = await tester.runAsync(() => const SaveService().load());
      expect(data?[SaveService.campKey], 'd2_s01_sisli_bataklik');
      expect(data?['skill_points'], 1);

      final go = find.byKey(const Key('camp_continue'));
      await tester.ensureVisible(go);
      await tester.pump();
      await tester.tap(go);
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      expect(find.byKey(const Key('campfire_screen')), findsNothing);
      expect(s.currentSceneId, 'd2_s01_sisli_bataklik');
      final after = await tester.runAsync(() => const SaveService().load());
      expect(after?[SaveService.campKey], isNull);
    });

    testWidgets('Kampta çıkılıp devam edilirse kamp yeniden açılır ve puan ikinci kez verilmez', (tester) async {
      final base = GameState()
        ..transitionToScene(_readDay(1).findScene('d1_s25_terk_edilmis_gozcu_kulesi')!)
        ..grantSkillPoint();
      final save = <String, dynamic>{
        ...base.toJson(),
        SaveService.chapterEndKey: null,
        SaveService.campKey: 'd2_s01_sisli_bataklik',
      };
      final s = await pumpGame(
        tester,
        chapter: _readDay(1),
        startSceneId: 'd1_s25_terk_edilmis_gozcu_kulesi',
        resume: true,
        prefs: {SaveService.saveKey: jsonEncode(save)},
      );
      await tester.pump(const Duration(seconds: 1));
      expect(find.byKey(const Key('campfire_screen')), findsOneWidget);
      expect(s.skillPoints, 1);
    });

    testWidgets('Çantaya eşya veren seçim: bildirim gösterilir ve eşya envantere girer', (tester) async {
      final s = await pumpGame(
        tester,
        chapter: _readDay(2),
        startSceneId: 'd2_s15_kapi_ardi_avlusu',
      );
      s.applyStatChanges(const StatChanges(gold: 20));
      s.useConsumable(0); // yer aç
      await finishDialogue(tester);
      final buy = find.textContaining('Revir fıçısından su al');
      await tester.scrollUntilVisible(
        buy,
        80,
        scrollable: find.descendant(of: find.byType(ListView), matching: find.byType(Scrollable)),
      );
      await tester.ensureVisible(buy);
      await tester.pump();
      await tester.tap(buy);
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 600));
      expect(s.bagItems.map((i) => i.id), contains('su_matarasi'));
      expect(find.textContaining('Su Matarası çantana eklendi'), findsOneWidget);
    });

    testWidgets('Etiketli zarlı seçim, ekipman bonusunu düğmede gösterir', (tester) async {
      final s = await pumpGame(
        tester,
        chapter: _readDay(2),
        startSceneId: 'd2_s21_kul_muridi_pusu',
      );
      s.grantItem('demir_kilic');
      await finishDialogue(tester);
      expect(find.textContaining('[d36 Zar At · +3 Bonus]'), findsWidgets);
    });

    testWidgets('Gün 2 Kaderin Nabzı seçeneği yalnızca yetenek öğrenilince görünür (1 puanla erişilebilir)', (tester) async {
      final s = await pumpGame(
        tester,
        chapter: _readDay(2),
        startSceneId: 'd2_s18_batik_sapel_nefi',
      );
      await finishDialogue(tester);
      expect(find.textContaining('Kaderin Nabzı: sunağın'), findsNothing);
      s.grantSkillPoint(1); // Gün 2'de yalnızca Gün 1 Kamp Ateşi puanı vardır
      s.learnSkill(SkillIds.kaderinNabzi);
      await tester.pump();
      final run = find.textContaining('Kaderin Nabzı: sunağın');
      await tester.scrollUntilVisible(
        run,
        80,
        scrollable: find.descendant(of: find.byType(ListView), matching: find.byType(Scrollable)),
      );
      expect(run, findsOneWidget);
    });
  });
}
