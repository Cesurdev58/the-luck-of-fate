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


const s01 = 'd3_s01_kervan_kavsagi';
const s02 = 'd3_s02_ilan_duvari';
const s02b = 'd3_s02b_arka_sokak';
const s03 = 'd3_s03_altin_meydan';
const s10 = 'd3_s10_yoldas_adaylari';
const s11 = 'd3_s11_lonca_kethudasi';
const s12 = 'd3_s12_ambar_baskini';
const s13 = 'd3_s13_mahzen_yolu';
const s14 = 'd3_s14_lonca_mahzeni';
const s14b = 'd3_s14b_yan_gecit';
const s15 = 'd3_s15_gizli_arsiv';
const s17 = 'd3_s17_mahzen_tuzagi';
const s18 = 'd3_s18_vaelin_gizli_odasi';
const s19 = 'd3_s19_kul_muritleri_baskini';
const s20 = 'd3_s20_yanan_sokaklar';
const s20b = 'd3_s20b_cati_kacisi';
const s20c = 'd3_s20c_tuzak_kacisi';
const s21 = 'd3_s21_kanalizasyon_girisi';
const s22 = 'd3_s22_gizli_tunel';
const s23 = 'd3_s23_tunelin_kuru_odasi';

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
  late DayChapterModel day3;
  late DayChapterModel day2;
  setUpAll(() {
    day3 = _read(3);
    day2 = _read(2);
  });

  GameState withFlags(List<String> flags, {int gold = 0}) =>
      GameState()..applyChoiceEffects(flags: flags, stats: StatChanges(gold: gold));

  group('Dallanma grafiği (3. Gün)', () {
    test('Yeni sahne kimlikleri günü doğru çözer', () {
      for (final id in [s02b, s14b, s20b, s20c]) {
        expect(StoryRepository.dayOfSceneId(id), 3, reason: id);
      }
    });

    test('S01: sepet rotası Arananlar Duvarı\'nı (S02) atlayıp S02b\'ye; harç pulu S03\'e; diğerleri S02\'ye gider', () {
      expect(_exits(day3.findScene(s01)!), {s02, s02b, s03});
      expect(_choice(day3, s01, 'c01_sepet_yolu').nextSceneId, s02b);
      expect(_choice(day3, s01, 'c01_giris_ucret').nextSceneId, s03);
      expect(_exits(day3.findScene(s02b)!), {s03});
      expect(_exits(day3.findScene(s02)!), {s03});
    });

    test('S01 giriş tepkileri: her biri 2. Günün bıraktığı giris_* bayrağına bağlıdır ve 2. Günde kazanılabilir', () {
      final day2Flags = <String>{};
      for (final s in day2.scenes) {
        for (final c in s.choices) {
          day2Flags.addAll(c.setFlags);
          for (final o in c.diceOutcomes?.values ?? const <DiceOutcome>[]) {
            day2Flags.addAll(o.setFlags);
          }
        }
      }
      const reacts = {
        'c01_giris_ucret': 'giris_ucret', 'c01_giris_damga': 'giris_damga', 'c01_giris_zar': 'giris_zar',
        'c01_giris_ilan': 'giris_ilan', 'c01_giris_figur': 'giris_figur', 'c01_giris_bekle': 'giris_bekle',
      };
      for (final e in reacts.entries) {
        final c = _choice(day3, s01, e.key);
        expect(c.requiredFlags, [e.value]);
        expect(day2Flags, contains(e.value));
        expect(c.responseDialogue!.length, inInclusiveRange(2, 4), reason: e.key);
      }
      // Sepet / sur / kül damgası mevcut seçeneklerle karşılanır.
      expect(_choice(day3, s01, 'c01_sepet_yolu').requiredFlags, ['sepet_kapisindan_girildi']);
      expect(_choice(day3, s01, 'c01_kefe_isaretcisi').requiredFlags, ['sur_nobetcisi_kefe']);
      expect(_choice(day3, s01, 'c01_kul_damgasi').requiredFlags, ['kul_damgasi_alindi']);
      // Damga kâğıdı S02'de kısa yol açar.
      expect(_choice(day3, s02, 'c02_yolcu_kagidi').requiredFlags, ['yolcu_kagidi_alindi']);
    });

    test('S12/S13: muhafız kapısı (S14) atlanır; yan geçit (S14b) ikisinden de erişilir ve S15\'e bağlanır', () {
      expect(_choice(day3, s12, 'c12_geri').nextSceneId, s14b);
      for (final o in _choice(day3, s13, 'c13_gizli_gecit').diceOutcomes!.values) {
        expect(o.nextSceneId, s14b);
        expect(o.setFlags, contains('yan_gecit_kullanildi'));
      }
      expect(_exits(day3.findScene(s13)!), {s14, s14b});
      expect(_exits(day3.findScene(s14b)!), {s15});
      expect(_exits(day3.findScene(s14)!), {s15});
      expect(_choice(day3, s12, 'c12_geri').setFlags, containsAll(['ambardan_geri_cekildi', 'yan_gecit_kullanildi']));
    });

    test('S18–S21: harita S19\'da kestirme açar (S20 atlanır); Pip/Marn ayrı kaçış sahnelerine; hepsi S21\'de birleşir', () {
      final k = _choice(day3, s19, 'c19_harita_kestirme');
      expect(k.requiredFlags, ['vael_tunel_haritasi_alindi']);
      expect(k.nextSceneId, s21);
      expect(_choice(day3, s19, 'c19_pip_yol').nextSceneId, s20b);
      expect(_choice(day3, s19, 'c19_marn_hesap').nextSceneId, s20c);
      expect(_choice(day3, s19, 'c19_darya_kalkan').nextSceneId, s20);
      expect(_exits(day3.findScene(s19)!), {s20, s20b, s20c, s21});
      expect(_exits(day3.findScene(s20b)!), {s21});
      expect(_exits(day3.findScene(s20c)!), {s21});
      expect(_exits(day3.findScene(s20)!), {s21});
      // S18'de harita alma yolları bayrak bırakır.
      for (final id in ['c18_tunel_satin_al', 'c18_defter_santaj', 'c18_anlasma_hatirla', 'c18_vesk_bilgisi', 'c18_darya_tehdit', 'c18_pip_harita']) {
        expect(_choice(day3, s18, id).setFlags, contains('vael_tunel_haritasi_alindi'), reason: id);
      }
    });

    test('Avantaj bayrakları ileride kullanılır: Lenor→S17, Bram→S22, Darya ilgisi→S10', () {
      expect(_choice(day3, s15, 'c15_lenor_gecit').setFlags, ['lenor_arsiv_gecidi']);
      expect(_choice(day3, s17, 'c17_lenor_gecidi').requiredFlags, ['lenor_arsiv_gecidi']);
      expect(_choice(day3, s17, 'c17_lenor_gecidi').nextSceneId, s18);
      expect(_choice(day3, s22, 'c22_bram_sifre').setFlags, ['bram_tunel_sifresi']);
      final sifre = _choice(day3, s22, 'c22_sifre_kullan');
      expect(sifre.requiredFlags, ['bram_tunel_sifresi']);
      expect(sifre.grantItems, ['kurutulmus_et']);
      expect(_choice(day3, s10, 'c10_darya_konus').setFlags, ['darya_ilgi']);
      expect(_choice(day3, s10, 'c10_darya_ilgi').requiredFlags, ['darya_ilgi']); // ücretsiz Darya
      for (final c in [
        _choice(day3, s15, 'c15_lenor_gecit'),
        _choice(day3, s22, 'c22_bram_sifre'),
        _choice(day3, s10, 'c10_darya_konus'),
      ]) {
        expect(c.stayInScene, isTrue);
        expect(c.statChanges.isEmpty, isTrue, reason: c.id);
      }
    });

    test('Her sahne erişilebilir; her yol d4_s01\'e varır; kapısız, S02\'siz ve S20\'siz yollar vardır', () {
      final seen = <String>{day3.entrySceneId};
      final stack = [day3.entrySceneId];
      var reaches = false;
      while (stack.isNotEmpty) {
        final s = day3.findScene(stack.removeLast());
        if (s == null) continue;
        for (final n in _exits(s)) {
          if (n == 'd4_s01_fisilti_korusu') reaches = true;
          if (seen.add(n) && day3.findScene(n) != null) stack.add(n);
        }
      }
      for (final s in day3.scenes) {
        expect(seen, contains(s.id), reason: '${s.id} erişilemez');
      }
      expect(reaches, isTrue);
      // Sahne dizilerinin çeşitliliği (S01→S25).
      final paths = <String>{};
      void walk(String id, List<String> trail) {
        final s = day3.findScene(id);
        if (s == null) {
          paths.add(trail.join('>'));
          return;
        }
        if (trail.length > 40) return;
        for (final n in _exits(s)) {
          walk(n, [...trail, id]);
        }
      }

      walk(s01, []);
      expect(paths.any((p) => p.contains(s02b) && !p.contains('$s02>')), isTrue);
      expect(paths.any((p) => p.contains(s14b) && !p.contains('$s14>')), isTrue);
      expect(paths.any((p) => p.contains(s20b)), isTrue);
      expect(paths.any((p) => p.contains(s20c)), isTrue);
      expect(paths.any((p) => p.contains(s19) && p.contains('$s19>$s21>')), isTrue);
      expect(paths.length, greaterThanOrEqualTo(30));
    });
  });

  group('İçerik kuralları (3. Gün)', () {
    test('Yeni dallardaki zarlar etiketli, yüksek bantlarda ödüllü, 1–6 bandı ödüllendirmez', () {
      const dice = {
        s02b: ['c02b_sandik'], s14b: ['c14b_nisleri_topla', 'c14b_ipi_cek'], s20b: ['c20b_kiremit'], s20c: ['c20c_tuzak_boz'],
      };
      for (final e in dice.entries) {
        for (final id in e.value) {
          final c = _choice(day3, e.key, id);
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
                  o.grantItems.isNotEmpty ||
                  o.setFlags.isNotEmpty,
              isTrue,
              reason: '$id $t',
            );
          }
        }
      }
      // Sepet rotası pelerin ödülü verir (Gün 3 S20 `pelerin_alindi` seçeneğini açar).
      final sandik = _choice(day3, s02b, 'c02b_sandik');
      expect(sandik.diceOutcomes![DiceOutcomeTier.criticalSuccess]!.grantItems, ['kul_pelerini']);
      expect(sandik.diceOutcomes![DiceOutcomeTier.success]!.setFlags, contains('pelerin_alindi'));
    });

    test('Yeni paralel sahneler zengin: ≥3 satır, ≤520 karakter, koşulsuz çıkış, stay seçeneği, ses ve arka plan', () {
      for (final id in [s02b, s14b, s20b, s20c]) {
        final s = day3.findScene(id)!;
        expect(s.dialogue.length, greaterThanOrEqualTo(3), reason: id);
        for (final l in s.dialogue) {
          expect(l.text.length, lessThan(520), reason: id);
        }
        expect(s.choices.any((c) => c.stayInScene), isTrue, reason: id);
        expect(s.choices.any((c) => !c.stayInScene && !c.requiresDice && c.requiredFlags.isEmpty), isTrue, reason: id);
        expect(s.backgroundId, isNotEmpty);
      }
      // Kaçış rotalarında yoldaşın sesi duyulur.
      expect(day3.findScene(s20b)!.dialogue.any((l) => l.speaker == 'Pip'), isTrue);
      expect(day3.findScene(s20c)!.dialogue.any((l) => l.speaker == 'Marn'), isTrue);
      expect(day3.findScene(s20b)!.choices.where((c) => c.stayInScene).length, greaterThanOrEqualTo(2));
      expect(day3.findScene(s20c)!.choices.where((c) => c.stayInScene).length, greaterThanOrEqualTo(2));
    });

    test('Kilit NPC ve yoldaş sahnelerinde 3\'er yeni sohbet var; her cevap 2–4 satır; sohbet mekanik ödül vermez', () {
      const scenes = {s10: 3, s11: 3, s15: 3, s18: 3, s19: 3, s21: 3, s22: 3, s23: 4};
      var depth = 0;
      for (final e in scenes.entries) {
        final stays = day3.findScene(e.key)!.choices.where((c) => c.stayInScene).toList();
        expect(stays.length, greaterThanOrEqualTo(e.value), reason: e.key);
        for (final c in stays) {
          expect(c.requiresDice, isFalse);
          expect(c.responseDialogue!.length, inInclusiveRange(2, 4), reason: '${e.key}/${c.id}');
          expect(c.statChanges.gold, lessThanOrEqualTo(0));
          expect(c.statChanges.health, lessThanOrEqualTo(0));
          if (c.setFlags.isEmpty) depth++;
        }
      }
      expect(depth, greaterThanOrEqualTo(20));
    });

    test('Sohbet karakterleri kendi sesiyle konuşur', () {
      void speaks(String scene, String id, String who) {
        expect(_choice(day3, scene, id).responseDialogue!.any((l) => l.speaker == who), isTrue, reason: '$id → $who');
      }

      speaks(s10, 'c10_darya_konus', 'Darya');
      speaks(s10, 'c10_pip_konus', 'Pip');
      speaks(s10, 'c10_marn_konus', 'Marn');
      speaks(s11, 'c11_vael_lonca', 'Vael');
      speaks(s15, 'c15_lenor_kim', 'Lenor');
      speaks(s18, 'c18_vael_murit', 'Vael');
      speaks(s19, 'c19_vesk_kapi', 'Vesk');
      speaks(s21, 'c21_bram_kafes', 'Bram');
      speaks(s22, 'c22_bram_neden', 'Bram');
      speaks(s23, 'c23_darya_korku', 'Darya');
      speaks(s23, 'c23_pip_ruya', 'Pip');
      speaks(s23, 'c23_marn_sayi', 'Marn');
      speaks(s20b, 'c20b_pip_cati', 'Pip');
      speaks(s20c, 'c20c_marn_say', 'Marn');
    });

    test('S23 gece sohbetleri yoldaşa özeldir; genel tünel sesi herkese açıktır', () {
      expect(_choice(day3, s23, 'c23_darya_korku').requiredFlags, ['yoldas_darya']);
      expect(_choice(day3, s23, 'c23_pip_ruya').requiredFlags, ['yoldas_pip']);
      expect(_choice(day3, s23, 'c23_marn_sayi').requiredFlags, ['yoldas_marn']);
      expect(_choice(day3, s23, 'c23_tunel_sesleri').requiredFlags, isEmpty);
    });

    test('4. Günün ve sonraki günlerin okuduğu kritik bayraklar korunur', () {
      final available = <String>{};
      for (final d in [1, 2, 3]) {
        for (final s in _read(d).scenes) {
          for (final c in s.choices) {
            available.addAll(c.setFlags);
            for (final o in c.diceOutcomes?.values ?? const <DiceOutcome>[]) {
              available.addAll(o.setFlags);
            }
          }
        }
      }
      for (final f in [
        'yoldas_darya', 'yoldas_pip', 'yoldas_marn', 'orman_bedeli_yoldas', 'fisilti_tilsimi_alindi',
        'koru_siniri_darya_adi', 'koru_siniri_tilsimla', 'vael_tunel_haritasi_alindi', 'lonca_anlasmasi', 'darya_ilgi', 'pelerin_alindi',
      ]) {
        expect(available, contains(f), reason: f);
      }
      for (final s in day3.scenes) {
        for (final c in s.choices) {
          for (final f in c.requiredFlags) {
            expect(available, contains(f), reason: '${s.id}/${c.id}: $f');
          }
        }
      }
    });
  });

  group('Oyun akışı (3. Gün, widget)', () {
    testWidgets('Sepet kapısı: Arananlar Duvarı atlanır, Arka Sokak açılır ve sohbet sahnede kalır; sonra S03', (tester) async {
      final state = await _pump(tester, day3, s01, state: withFlags(['sepet_kapisindan_girildi']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s01, 'c01_sepet_yolu').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s02b);
      expect(find.text('Arka Sokak'), findsOneWidget);
      expect(state.flags, containsAll(['arka_sokaktan_gecildi', 'sepet_yolu_sehirde']));
      await _finishDialogue(tester);
      final chat = _choice(day3, s02b, 'c02b_isaret_oku');
      await _tap(tester, chat.text);
      expect(state.currentSceneId, s02b);
      await _playResponse(tester);
      expect(find.text(chat.text), findsNothing);
      await _tap(tester, _choice(day3, s02b, 'c02b_devam').text);
      expect(state.currentSceneId, s03);
    });

    testWidgets('Giriş harcı pulu: giris_ucret sahip oyuncu S02\'yi atlayıp doğrudan S03\'e gider', (tester) async {
      final state = await _pump(tester, day3, s01, state: withFlags(['giris_ucret']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s01, 'c01_giris_ucret').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s03);
      expect(state.flags, contains('harc_pulu_kullanildi'));
    });

    testWidgets('Giriş bayrağı yoksa tepki seçeneği görünmez', (tester) async {
      await _pump(tester, day3, s01);
      await _finishDialogue(tester);
      expect(find.text(_choice(day3, s01, 'c01_giris_ucret').text), findsNothing);
      expect(find.text(_choice(day3, s01, 'c01_sepet_yolu').text), findsNothing);
    });

    testWidgets('Ambardan çekilmek mahzen kapısını atlayıp yan geçide, oradan arşive götürür', (tester) async {
      final state = await _pump(tester, day3, s12);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s12, 'c12_geri').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s14b);
      expect(find.text('Yan Geçit'), findsOneWidget);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s14b, 'c14b_devam').text);
      expect(state.currentSceneId, s15);
      expect(state.flags, containsAll(['yan_gecit_kullanildi', 'yan_gecitten_arsive_girildi']));
    });

    testWidgets('Lenor\'dan arşiv geçidi bilgisi → S17\'de kuyu yolu seçeneği açılır', (tester) async {
      final state = await _pump(tester, day3, s15);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s15, 'c15_lenor_gecit').text);
      expect(state.currentSceneId, s15);
      await _playResponse(tester);
      expect(state.flags, contains('lenor_arsiv_gecidi'));
      state.transitionToScene(day3.findScene(s17)!);
      await tester.pumpWidget(MaterialApp(home: GameScreen(key: UniqueKey(), gameState: state, diceEngine: DiceEngine(), chapter: day3)));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s17, 'c17_lenor_gecidi').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s18);
      expect(state.flags, contains('lenor_gecidi_kullanildi'));
    });

    testWidgets('Vael\'in haritası: S19\'da gizli kestirme S20\'yi atlayıp doğrudan kanalizasyona götürür', (tester) async {
      final state = await _pump(tester, day3, s19, state: withFlags(['vael_tunel_haritasi_alindi']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s19, 'c19_harita_kestirme').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s21);
      expect(state.flags, contains('harita_kestirmesi_kullanildi'));
    });

    testWidgets('Pip ile kaçış: Çatı Kaçışı sahnesi (S20b) açılır, sohbet sahnede kalır, S21\'de birleşir', (tester) async {
      final state = await _pump(tester, day3, s19, state: withFlags(['yoldas_pip']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s19, 'c19_pip_yol').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s20b);
      expect(find.text('Çatı Kaçışı'), findsOneWidget);
      await _finishDialogue(tester);
      final chat = _choice(day3, s20b, 'c20b_pip_cati');
      await _tap(tester, chat.text);
      expect(state.currentSceneId, s20b);
      await _playResponse(tester);
      await _tap(tester, _choice(day3, s20b, 'c20b_in').text);
      expect(state.currentSceneId, s21);
      expect(state.flags, contains('cati_kacisi_yapildi'));
    });

    testWidgets('Marn ile kaçış: Tuzak Kaçışı (S20c) açılır ve S21\'e bağlanır', (tester) async {
      final state = await _pump(tester, day3, s19, state: withFlags(['yoldas_marn']));
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s19, 'c19_marn_hesap').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s20c);
      expect(find.text('Tuzak Kaçışı'), findsOneWidget);
      await _finishDialogue(tester);
      await _tap(tester, _choice(day3, s20c, 'c20c_in').text);
      expect(state.currentSceneId, s21);
      expect(state.flags, contains('tuzak_kacisi_yapildi'));
    });

    testWidgets('Bram\'ın şifresi: S22\'de kuru oda seçeneği açılır ve erzak verir', (tester) async {
      final state = await _pump(tester, day3, s22);
      await _finishDialogue(tester);
      expect(find.text(_choice(day3, s22, 'c22_sifre_kullan').text), findsNothing);
      await _tap(tester, _choice(day3, s22, 'c22_bram_sifre').text);
      await _playResponse(tester);
      expect(state.flags, contains('bram_tunel_sifresi'));
      await _tap(tester, _choice(day3, s22, 'c22_sifre_kullan').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s23);
      expect(state.flags, contains('tunel_sifresi_kullanildi'));
    });

    testWidgets('Yoldaş tanışması (S10): Darya sohbeti ilgi bayrağı verir ve ücretsiz kiralama seçeneğini açar', (tester) async {
      final state = await _pump(tester, day3, s10);
      await _finishDialogue(tester);
      expect(state.isChoiceVisible(_choice(day3, s10, 'c10_darya_ilgi')), isFalse);
      await _tap(tester, _choice(day3, s10, 'c10_darya_konus').text);
      await _playResponse(tester);
      expect(state.currentSceneId, s10);
      expect(state.flags, contains('darya_ilgi'));
      expect(state.isChoiceVisible(_choice(day3, s10, 'c10_darya_ilgi')), isTrue);
    });
  });
}
