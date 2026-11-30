import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/story_repository.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

const s09 = 'd1_s09_mezar_arabasi';
const s10 = 'd1_s10_terk_degirmen';
const s10b = 'd1_s10b_arka_patika';
const s11 = 'd1_s11_sis_yolu_kuyrugu';
const s16 = 'd1_s16_kopru_gecisi';
const s17 = 'd1_s17_kul_ovasi';
const s18 = 'd1_s18_kervan_enkazi';
const s24 = 'd1_s24_sisli_bataklik_yolu';
const s24a = 'd1_s24a_gizli_patika';
const s24b = 'd1_s24b_kervan_yolu';
const s25 = 'd1_s25_terk_edilmis_gozcu_kulesi';

DayChapterModel _day1() => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day1.json').readAsStringSync()) as Map<String, dynamic>,
    );

Set<String> _exits(SceneModel s) => {
      for (final c in s.choices) ...[
        if (c.nextSceneId != null) c.nextSceneId!,
        if (c.diceOutcomes != null) for (final o in c.diceOutcomes!.values) o.nextSceneId,
      ],
    };

ChoiceModel _choice(DayChapterModel ch, String scene, String id) =>
    ch.findScene(scene)!.choices.firstWhere((c) => c.id == id);

void _phone(WidgetTester tester) {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
}

Future<GameState> _pump(WidgetTester tester, DayChapterModel ch, String start, {GameState? state}) async {
  _phone(tester);
  SharedPreferences.resetStatic();
  SharedPreferences.setMockInitialValues({});
  final s = state ?? GameState();
  s.transitionToScene(ch.findScene(start)!);
  await tester.pumpWidget(MaterialApp(home: GameScreen(gameState: s, diceEngine: DiceEngine(), chapter: ch)));
  await tester.pump();
  await tester.pump(const Duration(seconds: 1));
  return s;
}

Future<void> _finishDialogue(WidgetTester tester) async {
  for (var i = 0; i < 30; i++) {
    final cont = find.byKey(const Key('dialogue_continue'));
    if (cont.evaluate().isEmpty) break;
    await tester.ensureVisible(cont);
    await tester.pump();
    await tester.tap(cont);
    await tester.pump(const Duration(seconds: 3));
  }
  await tester.pump(const Duration(seconds: 3));
}

Future<void> _tap(WidgetTester tester, String text) async {
  final f = find.text(text);
  await tester.scrollUntilVisible(
    f,
    80,
    scrollable: find.descendant(of: find.byType(ListView), matching: find.byType(Scrollable)),
  );
  await tester.ensureVisible(f);
  await tester.pump();
  await tester.tap(f);
  await tester.pump();
  await tester.pump(const Duration(milliseconds: 300));
}

/// Cevabı sonuna kadar oynatır; geçişli cevapta "Devam ▸"a basar, sohbette kalan cevapta da basar.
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
  await tester.pump(const Duration(milliseconds: 600));
  final go = find.byKey(const Key('response_continue'));
  expect(go, findsOneWidget);
  await tester.ensureVisible(go);
  await tester.pump();
  await tester.tap(go);
  await tester.pump();
  await tester.pump(const Duration(seconds: 1));
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  late DayChapterModel day1;
  setUpAll(() => day1 = _day1());

  group('Dallanma grafiği (tren rayı kırıldı)', () {
    test('Yeni sahne kimlikleri günü doğru çözer (s10b / s24a / s24b)', () {
      for (final id in [s10b, s24a, s24b]) {
        expect(StoryRepository.dayOfSceneId(id), 1, reason: id);
      }
    });

    test('S09: pusudan (S10) ya da arka patikadan (S10b) çıkılır; S10b değirmeni atlar ve S11\'e bağlanır', () {
      expect(_exits(day1.findScene(s09)!), {s10, s10b});
      expect(_exits(day1.findScene(s10b)!), {s11});
      expect(_exits(day1.findScene(s10)!), {s11});
      final gec = _choice(day1, s09, 'c9_gec_git');
      expect(gec.nextSceneId, s10b);
      expect(gec.setFlags, contains('arka_patika_kullanildi'));
      expect(gec.responseDialogue!.first.speaker, 'Oss');
    });

    test('S16: hızlı geçiş S17\'yi atlayıp S18\'e gider (ganimetsiz); inceleyenler S17\'ye girer', () {
      final s = day1.findScene(s16)!;
      expect(_exits(s), {s17, s18});
      final hizli = _choice(day1, s16, 'c16_hemen_gec');
      expect(hizli.nextSceneId, s18);
      expect(hizli.statChanges.isEmpty, isTrue);
      expect(hizli.grantItems, isEmpty);
      expect(hizli.responseDialogue!.length, inInclusiveRange(2, 4));
      // Inceleyen yollar S17'ye çıkar.
      expect(_choice(day1, s16, 'c16_alti_incele').diceOutcomes!.values.map((o) => o.nextSceneId).toSet(), {s17});
      expect(_choice(day1, s16, 'c16_nehre_bak').diceOutcomes!.values.map((o) => o.nextSceneId).toSet(), {s17});
      expect(_choice(day1, s16, 'c16_sarnic_suyu').nextSceneId, s17);
      // S17 yalnızca incelemeyle erişilir: S18'e giden başka yol S16'dan S17'yi geçmez.
      expect(_choice(day1, s16, 'c16_alti_incele').diceTag, 'survival');
    });

    test('S24: patika (S24a) ve kervan yolu (S24b) ayrı sahnelerdir; ikisi de S25\'e bağlanır', () {
      expect(_exits(day1.findScene(s24)!), {s24a, s24b});
      expect(_exits(day1.findScene(s24a)!), {s25});
      expect(_exits(day1.findScene(s24b)!), {s25});
      expect(_choice(day1, s24, 'c24_yoldan_gitme').nextSceneId, s24b);
      for (final o in _choice(day1, s24, 'c24_patikayi_sec').diceOutcomes!.values) {
        expect(o.nextSceneId, s24a);
      }
      expect(_choice(day1, s24a, 'c24a_devam').setFlags, ['gizli_patikadan_gecildi']);
      expect(_choice(day1, s24b, 'c24b_devam').setFlags, ['kervan_yolundan_gidildi']);
    });

    test('Her sahne girişten erişilebilir ve her yol d2_s01 / gün sonuna varır', () {
      final seen = <String>{day1.entrySceneId};
      final queue = [day1.entrySceneId];
      var reachesNext = false;
      while (queue.isNotEmpty) {
        final id = queue.removeLast();
        final s = day1.findScene(id);
        if (s == null) {
          reachesNext |= id == 'd2_s01_sisli_bataklik';
          continue;
        }
        for (final n in _exits(s)) {
          if (seen.add(n)) queue.add(n);
        }
      }
      for (final s in day1.scenes) {
        expect(seen, contains(s.id), reason: '${s.id} erişilemez');
      }
      expect(reachesNext, isTrue);
    });

    test('Rota farkı gerçek: S09→S18 yolunda en az iki ayrı sahne dizisi vardır', () {
      // Basit yol sayımı (S09'dan S25'e farklı sahne yolu çeşitliliği).
      final paths = <String>{};
      void walk(String id, List<String> trail) {
        if (id == s25) {
          paths.add(trail.join('>'));
          return;
        }
        final s = day1.findScene(id);
        if (s == null || trail.length > 40) return;
        for (final n in _exits(s)) {
          if (n.startsWith('d1_s15') && trail.any((t) => t.startsWith('d1_s15'))) continue;
          walk(n, [...trail, id]);
        }
      }

      walk(s09, []);
      expect(paths.length, greaterThanOrEqualTo(12)); // 2 (S10) x 2 (S16) x 2 (S24) x S15 varyantları
      expect(paths.any((p) => p.contains(s10b) && !p.contains('$s10>')), isTrue);
      expect(paths.any((p) => p.contains(s16) && !p.contains(s17)), isTrue);
      expect(paths.any((p) => p.contains(s24a)), isTrue);
      expect(paths.any((p) => p.contains(s24b)), isTrue);
    });
  });

  group('İçerik kuralları', () {
    test('Pusuya tuzak: Oss\'un sohbeti bayrağı verir; tuzak seçeneği o bayrakla açılır, ödülü yüksek bantlarda', () {
      final chat = _choice(day1, s09, 'c9_oss_degirmen');
      expect(chat.stayInScene, isTrue);
      expect(chat.setFlags, ['degirmen_uyarisi_alindi']);
      final tuzak = _choice(day1, s10, 'c10_tuzak_kur');
      expect(tuzak.requiredFlags, ['degirmen_uyarisi_alindi']);
      expect(tuzak.diceTag, 'trap');
      final crit = tuzak.diceOutcomes![DiceOutcomeTier.criticalSuccess]!;
      expect(crit.statChanges.gold, 25);
      expect(tuzak.diceOutcomes![DiceOutcomeTier.criticalFailure]!.statChanges.health, lessThan(-10));
      final s = GameState()..transitionToScene(day1.findScene(s10)!);
      expect(s.isChoiceVisible(tuzak), isFalse);
      s.applyChoiceEffects(flags: const ['degirmen_uyarisi_alindi']);
      expect(s.isChoiceVisible(tuzak), isTrue);
    });

    test('Yeni dallardaki zarlar etiketli, yüksek bantlarda ödüllü ve 1–6 bandı ödüllendirmez', () {
      const dice = {
        s10: ['c10_tuzak_kur'],
        s10b: ['c10b_cukuru_yokla'],
        s16: ['c16_alti_incele'],
        s24a: ['c24a_canta_yokla'],
        s24b: ['c24b_kampi_yokla'],
      };
      for (final e in dice.entries) {
        for (final id in e.value) {
          final c = _choice(day1, e.key, id);
          expect(c.requiresDice, isTrue);
          expect(DiceTags.all, contains(c.diceTag));
          expect(c.text.length, greaterThan(20));
          final lo = c.diceOutcomes![DiceOutcomeTier.criticalFailure]!;
          expect(lo.statChanges.gold <= 0 && lo.statChanges.health <= 0 && lo.grantItems.isEmpty, isTrue, reason: id);
          for (final t in [DiceOutcomeTier.success, DiceOutcomeTier.criticalSuccess]) {
            final o = c.diceOutcomes![t]!;
            expect(
              o.statChanges.gold > 0 || o.statChanges.hunger > 0 || o.statChanges.thirst > 0 || o.grantItems.isNotEmpty,
              isTrue,
              reason: '$id $t',
            );
          }
        }
      }
    });

    test('Yeni paralel sahneler zengin: ≥3 satır, ≤520 karakter, koşulsuz çıkış ve stay seçeneği var', () {
      for (final id in [s10b, s24a, s24b]) {
        final s = day1.findScene(id)!;
        expect(s.dialogue.length, greaterThanOrEqualTo(3), reason: id);
        for (final l in s.dialogue) {
          expect(l.text.length, lessThan(520));
        }
        expect(s.choices.any((c) => c.stayInScene), isTrue, reason: id);
        expect(s.choices.any((c) => !c.stayInScene && !c.requiresDice && c.requiredFlags.isEmpty), isTrue, reason: id);
      }
    });

    test('Kilit NPC sahnelerinde 2–3 sohbet seçeneği var; her cevap 2–4 satır; bazıları bayraksız/ödülsüz derinliktir', () {
      const scenes = {
        'd1_s03_isaretli_sokak': 3, 'd1_s05_yanik_saban_hani': 2, 'd1_s06_hanci_borganin_anlattiklari': 3,
        'd1_s07_yasli_hald': 3, s09: 3, 'd1_s12_kopru_karakolu': 3, 'd1_s13_ilk_bedel': 2,
        'd1_s14_sinir_karakolu': 3, 'd1_s15_varn_minnet': 2, 'd1_s15_varn_soguk': 2, 'd1_s15_varn_yarim': 2,
        'd1_s20_uzaktaki_ates': 2, 'd1_s21_rahibe_sevra': 3, 'd1_s22_otuz_alti_yuz': 2,
      };
      var depth = 0; // mekanik ödülü olmayan saf sohbet
      var lore = 0; // bayrak veren ipucu
      for (final e in scenes.entries) {
        final stays = day1.findScene(e.key)!.choices.where((c) => c.stayInScene).toList();
        expect(stays.length, greaterThanOrEqualTo(e.value), reason: '${e.key}: ${stays.length} stay');
        for (final c in stays) {
          expect(c.requiresDice, isFalse);
          expect(c.responseDialogue!.length, inInclusiveRange(2, 4), reason: '${e.key}/${c.id}');
          expect(c.statChanges.isEmpty, isTrue, reason: 'sohbet stat vermez: ${c.id}');
          if (c.setFlags.isEmpty) {
            depth++;
          } else {
            lore++;
          }
        }
      }
      expect(depth, greaterThanOrEqualTo(30));
      expect(lore, greaterThanOrEqualTo(1));
    });

    test('Sohbet karakterleri kendi sesiyle konuşur', () {
      void speaks(String scene, String id, String who) {
        final c = _choice(day1, scene, id);
        expect(c.responseDialogue!.any((l) => l.speaker == who), isTrue, reason: '$id → $who');
      }

      speaks('d1_s03_isaretli_sokak', 'c3_tilda_anne', 'Tilda');
      speaks('d1_s06_hanci_borganin_anlattiklari', 'c6_borga_zar_sor', 'Borga');
      speaks('d1_s07_yasli_hald', 'c7_hald_kefe', 'Hald');
      speaks(s09, 'c9_oss_say', 'Oss');
      speaks('d1_s12_kopru_karakolu', 'c12_garrik_kiz', 'Garrik');
      speaks('d1_s14_sinir_karakolu', 'c14_varn_ova', 'Kaptan Varn');
      speaks('d1_s21_rahibe_sevra', 'c21_sevra_kardes', 'Rahibe Sevra');
      speaks('d1_s22_otuz_alti_yuz', 'c22_sevra_yol', 'Rahibe Sevra');
    });

    test('S22 Sevra\'nın tarifi iki rotayı (patika / kervan yolu) önceden haber verir', () {
      final c = _choice(day1, 'd1_s22_otuz_alti_yuz', 'c22_sevra_yol');
      final text = c.responseDialogue!.map((l) => l.text).join(' ');
      expect(text, contains('patika'));
      expect(text, contains('kervan yolu'));
    });
  });

  group('Oyun akışı (widget)', () {
    testWidgets('Oss\'tan uyarıyı al → S10\'da tuzak seçeneği görünür; seç → S11', (tester) async {
      final state = await _pump(tester, day1, s09);
      await _finishDialogue(tester);
      final warn = _choice(day1, s09, 'c9_oss_degirmen');
      await _tap(tester, warn.text);
      expect(state.currentSceneId, s09); // sohbette kal
      expect(state.flags, contains('degirmen_uyarisi_alindi'));
      await _playResponse(tester);
      expect(find.text(warn.text), findsNothing); // kullanıldı, gizli

      final help = _choice(day1, s09, 'c9_oss_a_yardim');
      await _tap(tester, help.text);
      await _playResponse(tester);
      expect(state.currentSceneId, s10);
      await _finishDialogue(tester);
      final tuzak = _choice(day1, s10, 'c10_tuzak_kur');
      expect(find.text(tuzak.text), findsOneWidget);
    });

    testWidgets('Uyarı alınmadıysa S10\'da tuzak seçeneği yoktur', (tester) async {
      final state = await _pump(tester, day1, s09);
      await _finishDialogue(tester);
      final help = _choice(day1, s09, 'c9_oss_a_yardim');
      await _tap(tester, help.text);
      await _playResponse(tester);
      expect(state.currentSceneId, s10);
      await _finishDialogue(tester);
      expect(find.text(_choice(day1, s10, 'c10_tuzak_kur').text), findsNothing);
    });

    testWidgets('Arka patika: Oss yolu gösterir; pusu sahnesi atlanır ve S10b açılır', (tester) async {
      final state = await _pump(tester, day1, s09);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day1, s09, 'c9_gec_git').text);
      expect(state.currentSceneId, s09); // önce cevap
      await _playResponse(tester);
      expect(state.currentSceneId, s10b);
      expect(state.flags, contains('arka_patika_kullanildi'));
      expect(find.text('Arka Patika'), findsOneWidget);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day1, s10b, 'c10b_devam').text);
      expect(state.currentSceneId, s11);
    });

    testWidgets('Köprüyü hızla geçmek Kül Ovası\'nı (S17) atlayıp doğrudan S18\'e götürür', (tester) async {
      final state = await _pump(tester, day1, s16);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day1, s16, 'c16_hemen_gec').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s18);
      expect(state.flags, contains('kopru_hizli_gecildi'));
      expect(state.gold, GameState().gold); // ganimet yok
    });

    testWidgets('Sarnıçtan içmek S17 keşif sahnesine götürür', (tester) async {
      final state = await _pump(tester, day1, s16);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day1, s16, 'c16_sarnic_suyu').text);
      expect(state.currentSceneId, s17);
    });

    testWidgets('Kervan yolu → S24b (iki sohbet + devam) → S25; yavaş yürüyüş bayrağı korunur', (tester) async {
      final state = await _pump(tester, day1, s24);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day1, s24, 'c24_yoldan_gitme').text);
      expect(state.currentSceneId, s24b);
      expect(state.flags, contains('yavas_yuruyus'));
      expect(find.text('Kervan Yolu'), findsOneWidget);
      await _finishDialogue(tester);
      final stone = _choice(day1, s24b, 'c24b_tasi_oku');
      await _tap(tester, stone.text);
      expect(state.currentSceneId, s24b);
      await _playResponse(tester);
      expect(find.text(stone.text), findsNothing);
      await _tap(tester, _choice(day1, s24b, 'c24b_devam').text);
      expect(state.currentSceneId, s25);
      expect(state.flags, contains('kervan_yolundan_gidildi'));
    });

    testWidgets('Sevra\'nın sohbetleri sahnede kalır; ardından ikram seçimi sahneyi değiştirir', (tester) async {
      const id = 'd1_s21_rahibe_sevra';
      final state = await _pump(tester, day1, id);
      await _finishDialogue(tester);
      for (final cid in ['c21_sevra_kefe', 'c21_sevra_kardes']) {
        await _tap(tester, _choice(day1, id, cid).text);
        expect(state.currentSceneId, id);
        await _playResponse(tester);
      }
      expect(find.text(_choice(day1, id, 'c21_sevra_kefe').text), findsNothing);
      expect(find.text(_choice(day1, id, 'c21_sevra_hancer').text), findsOneWidget);
      await _tap(tester, _choice(day1, id, 'c21_guvec_ye').text);
      await _playResponse(tester); // ikramın cevabı oynar, sonra geçiş
      expect(state.currentSceneId, 'd1_s22_otuz_alti_yuz');
    });
  });
}
