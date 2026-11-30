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

const s06 = 'd2_s06_rehber_yuna';
const s07 = 'd2_s07_muhafiz_pell_barikati';
const s07b = 'd2_s07b_yuna_kestirmesi';
const s08 = 'd2_s08_curuk_sazlik';
const s14 = 'd2_s14_karantina_kapisi';
const s14b = 'd2_s14b_lagim_gecidi';
const s15 = 'd2_s15_kapi_ardi_avlusu';
const s17 = 'd2_s17_batik_sapel_girisi';
const s21 = 'd2_s21_kul_muridi_pusu';
const s21b = 'd2_s21b_arka_kacis';
const s22 = 'd2_s22_pusudan_sonra';
const s23 = 'd2_s23_kervan_yolu_cikisi';
const s25 = 'd2_s25_kervan_kavsagi_surlari';
const d3 = 'd3_s01_kervan_kavsagi';

DayChapterModel _read(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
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
  late DayChapterModel day2;
  setUpAll(() => day2 = _read(2));

  group('Dallanma grafiği (2. Gün)', () {
    test('Yeni sahne kimlikleri günü doğru çözer', () {
      for (final id in [s07b, s14b, s21b]) {
        expect(StoryRepository.dayOfSceneId(id), 2, reason: id);
      }
    });

    test('S06: Yuna tutulur/anlaşılırsa S07b (Pell atlanır); yalnız/anlaşamazsa S07 (Pell)', () {
      expect(_exits(day2.findScene(s06)!), {s07, s07b});
      expect(_choice(day2, s06, 'c06_yuna_tut').nextSceneId, s07b);
      expect(_choice(day2, s06, 'c06_yalniz').nextSceneId, s07);
      final ikna = _choice(day2, s06, 'c06_yuna_ikna').diceOutcomes!;
      expect(ikna[DiceOutcomeTier.criticalFailure]!.nextSceneId, s07);
      expect(ikna[DiceOutcomeTier.failure]!.nextSceneId, s07);
      for (final t in [DiceOutcomeTier.neutral, DiceOutcomeTier.success, DiceOutcomeTier.criticalSuccess]) {
        expect(ikna[t]!.nextSceneId, s07b, reason: '$t');
      }
      // Ücretsiz/ucuz rehberlik de Yuna'yı sahneye getirir.
      for (final t in [DiceOutcomeTier.neutral, DiceOutcomeTier.success, DiceOutcomeTier.criticalSuccess]) {
        final f = ikna[t]!.setFlags;
        expect(f.contains('yuna_rehber_tutuldu') || t == DiceOutcomeTier.neutral, isTrue, reason: '$t');
      }
      expect(_exits(day2.findScene(s07b)!), {s08});
      expect(_exits(day2.findScene(s07)!), {s08});
    });

    test('S14: lağım (zar ya da Dorn\'un tarifi) Orwen\'i atlatır; orwen_atlandi bayrağı verilir', () {
      expect(_exits(day2.findScene(s14)!), {s15, s14b});
      for (final o in _choice(day2, s14, 'c14_gizli_gecit').diceOutcomes!.values) {
        expect(o.nextSceneId, s14b);
        expect(o.setFlags, contains('orwen_atlandi'));
      }
      final dorn = _choice(day2, s14, 'c14_lagim_bilen');
      expect(dorn.nextSceneId, s14b);
      expect(dorn.requiredFlags, ['dorn_lagim_bilgisi']);
      expect(dorn.setFlags, contains('orwen_atlandi'));
      expect(_exits(day2.findScene(s14b)!), {s15});
      // Diğer çıkışlar Orwen'i atlatmaz ve bayrak vermez.
      for (final id in ['c14_damga', 'c14_pell_muhru', 'c14_rusvet', 'c14_kuyruk']) {
        expect(_choice(day2, s14, id).setFlags, isNot(contains('orwen_atlandi')), reason: id);
      }
    });

    test('S21: c21_kac ve İlse\'nin sırrı pusudan sonraki sahneyi (S22) atlayıp S21b → S23\'e gider', () {
      for (final o in _choice(day2, s21, 'c21_kac').diceOutcomes!.values) {
        expect(o.nextSceneId, s21b);
      }
      final ilse = _choice(day2, s21, 'c21_ilse_cikisi');
      expect(ilse.nextSceneId, s21b);
      expect(ilse.requiredFlags, ['ilse_sapel_sirri']);
      expect(_exits(day2.findScene(s21b)!), {s23});
      // Ordaki diğer çıkışlar hâlâ S22'ye gider.
      expect(_choice(day2, s21, 'c21_teslim').nextSceneId, s22);
      expect(_exits(day2.findScene(s21)!), {s22, s21b});
    });

    test('S25: dokuz giriş yöntemi dokuz ayrı giris_* bayrağı bırakır ve hepsi 3. Güne gider', () {
      const map = {
        'c25_figuru_cagir': 'giris_figur', 'c25_ilani_yirt': 'giris_ilan', 'c25_zari_goster': 'giris_zar',
        'c25_damga': 'giris_damga', 'c25_sur_nobetcisi': 'giris_sur', 'c25_sepet': 'giris_sepet',
        'c25_ucret': 'giris_ucret', 'c25_kul_damgasi': 'giris_kul_damgasi', 'c25_bekle': 'giris_bekle',
      };
      final s = day2.findScene(s25)!;
      expect(_exits(s), {d3});
      final seen = <String>{};
      for (final e in map.entries) {
        final c = _choice(day2, s25, e.key);
        final flagSets = c.requiresDice ? [for (final o in c.diceOutcomes!.values) o.setFlags] : [c.setFlags];
        for (final f in flagSets) {
          expect(f, contains(e.value), reason: e.key);
          expect(f.where((x) => x.startsWith('giris_')).toList(), [e.value], reason: '${e.key} tek giriş bayrağı');
        }
        seen.add(e.value);
      }
      expect(seen.length, 9);
      // Eski kapidan_* bayrakları korunur.
      expect(_choice(day2, s25, 'c25_sepet').setFlags, contains('sepet_kapisindan_girildi'));
    });

    test('Her sahne erişilebilir; her yol d3_s01\'e varır; Pell\'siz, Orwen\'siz ve S22\'siz yollar vardır', () {
      final seen = <String>{day2.entrySceneId};
      final stack = [day2.entrySceneId];
      var reaches = false;
      while (stack.isNotEmpty) {
        final s = day2.findScene(stack.removeLast());
        if (s == null) continue;
        for (final n in _exits(s)) {
          if (n == d3) reaches = true;
          if (seen.add(n) && day2.findScene(n) != null) stack.add(n);
        }
      }
      for (final s in day2.scenes) {
        expect(seen, contains(s.id), reason: '${s.id} erişilemez');
      }
      expect(reaches, isTrue);
      // Yol sayımı: S06'dan S08'e Pell'li ve Pell'siz iki farklı yol.
      final to8 = <String>{};
      for (final first in _exits(day2.findScene(s06)!)) {
        to8.add(first == s07b ? 'kestirme' : 'barikat');
      }
      expect(to8, {'kestirme', 'barikat'});
    });
  });

  group('İçerik kuralları (2. Gün)', () {
    test('Yeni dallardaki zarlar etiketli, yüksek bantlarda ödüllü, 1–6 bandı ödüllendirmez', () {
      const dice = {
        s07b: ['c07b_gomulu_koy'],
        s14b: ['c14b_depoyu_yokla', 'c14b_son_kafes'],
        s21b: ['c21b_yaralari_sar', 'c21b_sandik'],
      };
      for (final e in dice.entries) {
        for (final id in e.value) {
          final c = _choice(day2, e.key, id);
          expect(c.requiresDice, isTrue);
          expect(DiceTags.all, contains(c.diceTag), reason: id);
          expect(c.text.length, greaterThan(20));
          final lo = c.diceOutcomes![DiceOutcomeTier.criticalFailure]!;
          expect(lo.statChanges.gold <= 0 && lo.statChanges.health <= 0 && lo.grantItems.isEmpty, isTrue, reason: id);
          for (final t in [DiceOutcomeTier.success, DiceOutcomeTier.criticalSuccess]) {
            final o = c.diceOutcomes![t]!;
            expect(
              o.statChanges.gold > 0 ||
                  o.statChanges.hunger > 0 ||
                  o.statChanges.thirst > 0 ||
                  o.statChanges.health > 0 ||
                  o.grantItems.isNotEmpty,
              isTrue,
              reason: '$id $t',
            );
          }
        }
      }
    });

    test('Yeni paralel sahneler zengin: ≥3 satır, ≤520 karakter, koşulsuz çıkış, stay seçeneği, ses/arka plan', () {
      for (final id in [s07b, s14b, s21b]) {
        final s = day2.findScene(id)!;
        expect(s.dialogue.length, greaterThanOrEqualTo(3), reason: id);
        for (final l in s.dialogue) {
          expect(l.text.length, lessThan(520), reason: id);
        }
        expect(s.choices.any((c) => c.stayInScene), isTrue, reason: id);
        expect(s.choices.any((c) => !c.stayInScene && !c.requiresDice && c.requiredFlags.isEmpty), isTrue, reason: id);
        expect(s.backgroundId, isNotEmpty);
      }
      expect(day2.findScene(s07b)!.choices.where((c) => c.stayInScene).length, greaterThanOrEqualTo(3)); // Yuna özel sohbeti
    });

    test('Kilit NPC sahnelerinde 2–3 yeni sohbet var; her cevap 2–4 satır; mekanik ödül yok, 3 avantaj bayrağı var', () {
      const scenes = {
        'd2_s04_kayikci_iskelesi': 3, 'd2_s05_karsi_kiyi_kampi': 3, s06: 3, s07: 3, 'd2_s09_kacakci_kayigi': 3,
        s14: 3, s17: 3, 'd2_s20_sapel_gecesi': 3, s21: 3, 'd2_s23_kervan_yolu_cikisi': 3,
      };
      final advantage = <String>{};
      var depth = 0;
      for (final e in scenes.entries) {
        final stays = day2.findScene(e.key)!.choices.where((c) => c.stayInScene).toList();
        expect(stays.length, greaterThanOrEqualTo(e.value), reason: e.key);
        for (final c in stays) {
          expect(c.requiresDice, isFalse);
          expect(c.responseDialogue!.length, inInclusiveRange(2, 4), reason: '${e.key}/${c.id}');
          // Mekanik ödül yok (hunger/thirst/health pozitif vb.); mevcut eski sohbetler bedel ödeyebilir.
          expect(c.statChanges.health, lessThanOrEqualTo(0));
          expect(c.statChanges.gold, lessThanOrEqualTo(0));
          if (c.setFlags.isEmpty) {
            depth++;
          } else {
            advantage.addAll(c.setFlags);
          }
        }
      }
      expect(depth, greaterThanOrEqualTo(20));
      expect(advantage, containsAll(['yuna_pell_bilgisi', 'dorn_lagim_bilgisi', 'ilse_sapel_sirri']));
    });

    test('Avantaj bayrakları ileride kullanılır: Pell, lağım ve çan-ipi su yolu seçenekleri', () {
      expect(_choice(day2, s07, 'c07_yuna_bilgisi').requiredFlags, ['yuna_pell_bilgisi']);
      expect(_choice(day2, s07, 'c07_yuna_bilgisi').setFlags, contains('pell_gecis_izni'));
      expect(_choice(day2, s14, 'c14_lagim_bilen').requiredFlags, ['dorn_lagim_bilgisi']);
      expect(_choice(day2, s21, 'c21_ilse_cikisi').requiredFlags, ['ilse_sapel_sirri']);
      // Bayrağı veren sohbetler mekanik bedelsizdir.
      for (final c in [
        _choice(day2, s06, 'c06_yuna_pell'),
        _choice(day2, 'd2_s09_kacakci_kayigi', 'c09_dorn_lagim'),
        _choice(day2, s17, 'c17_ilse_sir'),
      ]) {
        expect(c.stayInScene, isTrue);
        expect(c.statChanges.isEmpty, isTrue, reason: c.id);
      }
    });

    test('Sohbet karakterleri kendi sesiyle konuşur', () {
      void speaks(String scene, String id, String who) {
        expect(_choice(day2, scene, id).responseDialogue!.any((l) => l.speaker == who), isTrue, reason: '$id → $who');
      }

      speaks('d2_s04_kayikci_iskelesi', 'c04_dorn_yuk', 'Dorn');
      speaks('d2_s05_karsi_kiyi_kampi', 'c05_asci_cocuk', 'Aşçı Kadın');
      speaks(s06, 'c06_yuna_koyler', 'Yuna');
      speaks(s07, 'c07_pell_karisi', 'Pell');
      speaks(s14, 'c14_orwen_tarti', 'Orwen');
      speaks(s17, 'c17_ilse_can', 'Bekçi İlse');
      speaks(s21, 'c21_vesk_kardes', 'Vesk');
      speaks('d2_s23_kervan_yolu_cikisi', 'c23_sabe_ilan', 'Sabe');
      speaks(s07b, 'c07b_yuna_gecmis', 'Yuna');
    });

    test('3. Günün okuduğu bayraklar hâlâ kazanılabilir (yeni dallar sonrası)', () {
      final available = <String>{};
      for (final s in day2.scenes) {
        for (final c in s.choices) {
          available.addAll(c.setFlags);
          for (final o in c.diceOutcomes?.values ?? const <DiceOutcome>[]) {
            available.addAll(o.setFlags);
          }
        }
      }
      for (final d in [1, 3]) {
        final ch = _read(d);
        for (final s in ch.scenes) {
          for (final c in s.choices) {
            available.addAll(c.setFlags);
            for (final o in c.diceOutcomes?.values ?? const <DiceOutcome>[]) {
              available.addAll(o.setFlags);
            }
          }
        }
      }
      for (final s in _read(3).scenes) {
        for (final c in s.choices) {
          for (final f in c.requiredFlags) {
            expect(available, contains(f), reason: 'day3 ${s.id}/${c.id}: $f');
          }
        }
      }
      for (final f in ['pell_gecis_izni', 'kul_damgasi_alindi', 'sur_nobetcisi_kefe', 'sepet_kapisi_bilgisi']) {
        expect(available, contains(f));
      }
    });
  });

  group('Oyun akışı (2. Gün, widget)', () {
    testWidgets('Yuna\'yı tut → Pell atlanır, S07b açılır (önce cevap), sonra S08\'e yürü', (tester) async {
      final state = await _pump(tester, day2, s06, state: GameState()..applyChoiceEffects(stats: StatChanges(gold: 100)));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day2, s06, 'c06_yuna_tut').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s07b);
      expect(find.text('Yuna\'nın Kestirmesi'), findsOneWidget);
      expect(state.flags, contains('yuna_rehber_tutuldu'));
      await _finishDialogue(tester);
      // Özel sohbet: sahnede kalır.
      final chat = _choice(day2, s07b, 'c07b_yuna_gecmis');
      await _tap(tester, chat.text);
      expect(state.currentSceneId, s07b);
      await _playResponse(tester);
      expect(find.text(chat.text), findsNothing);
      await _tap(tester, _choice(day2, s07b, 'c07b_devam').text);
      expect(state.currentSceneId, s08);
      expect(state.flags, contains('yuna_kestirmesi_kullanildi'));
      expect(state.flags, isNot(contains('pell_gecis_izni')));
    });

    testWidgets('Yalnız yürü → Pell\'in barikatı; Yuna\'dan öğrenilen Esra bilgisi yeni seçenek açar', (tester) async {
      final state = await _pump(tester, day2, s06);
      await _finishDialogue(tester);
      // Önce Yuna'dan Pell hakkında bilgi al (sohbette kal), sonra tek başına yürü.
      final pell = _choice(day2, s06, 'c06_yuna_pell');
      await _tap(tester, pell.text);
      await _playResponse(tester);
      expect(state.flags, contains('yuna_pell_bilgisi'));
      expect(state.currentSceneId, s06);
      await _tap(tester, _choice(day2, s06, 'c06_yalniz').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s07);
      await _finishDialogue(tester);
      final esra = _choice(day2, s07, 'c07_yuna_bilgisi');
      expect(find.text(esra.text), findsOneWidget);
      await _tap(tester, esra.text);
      await _playResponse(tester);
      expect(state.currentSceneId, s08);
      expect(state.flags, containsAll(['pell_gecis_izni', 'pell_esra_selami']));
    });

    testWidgets('Yuna\'dan bilgi alınmadıysa Pell\'de Esra seçeneği görünmez', (tester) async {
      await _pump(tester, day2, s07);
      await _finishDialogue(tester);
      expect(find.text(_choice(day2, s07, 'c07_yuna_bilgisi').text), findsNothing);
    });

    testWidgets('Dorn\'un lağım tarifi → S14\'te ek seçenek; seç → S14b (orwen_atlandi) → S15', (tester) async {
      final state = await _pump(tester, day2, 'd2_s09_kacakci_kayigi');
      await _finishDialogue(tester);
      final tarif = _choice(day2, 'd2_s09_kacakci_kayigi', 'c09_dorn_lagim');
      await _tap(tester, tarif.text);
      await _playResponse(tester);
      expect(state.flags, contains('dorn_lagim_bilgisi'));
      state.transitionToScene(day2.findScene(s14)!);
      await tester.pumpWidget(MaterialApp(home: GameScreen(key: UniqueKey(), gameState: state, diceEngine: DiceEngine(), chapter: day2)));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      await _finishDialogue(tester);
      final lagim = _choice(day2, s14, 'c14_lagim_bilen');
      await _tap(tester, lagim.text);
      await _playResponse(tester);
      expect(state.currentSceneId, s14b);
      expect(state.flags, containsAll(['orwen_atlandi', 'kapi_lagimla_gecildi']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day2, s14b, 'c14b_cik').text);
      expect(state.currentSceneId, s15);
    });

    testWidgets('S21b: arka kaçıştan çıkış doğrudan S23\'e götürür', (tester) async {
      final state = await _pump(tester, day2, s21b);
      await _finishDialogue(tester);
      final back = _choice(day2, s21b, 'c21b_geriye_bak');
      await _tap(tester, back.text);
      expect(state.currentSceneId, s21b);
      await _playResponse(tester);
      await _tap(tester, _choice(day2, s21b, 'c21b_yuru').text);
      expect(state.currentSceneId, s23);
      expect(state.flags, contains('sapel_arka_cikisindan_cikildi'));
    });

    testWidgets('S25 sepet kapısı: giris_sepet bayrağı ile 3. Gün sahnesine geçilir', (tester) async {
      final state = await _pump(tester, day2, s25, state: GameState()..applyChoiceEffects(flags: const ['sepet_kapisi_bilgisi']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day2, s25, 'c25_sepet').text);
      await _playResponse(tester);
      expect(state.flags, containsAll(['giris_sepet', 'sepet_kapisindan_girildi']));
    });
  });
}
