import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/save_service.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

Map<String, dynamic> _choiceJson({
  required String id,
  required String text,
  String next = 'd1_s02_son',
  List<Map<String, dynamic>>? response,
  bool? stay,
  Map<String, dynamic>? stats,
  List<String> flags = const [],
}) =>
    {
      'id': id,
      'text': text,
      'requires_dice': false,
      'dice_outcomes': null,
      'stat_changes': stats ?? <String, dynamic>{},
      'next_scene_id': next,
      'required_flags': <String>[],
      'required_gold': 0,
      'set_flags': flags,
      'response_dialogue': ?response,
      'stay_in_scene': ?stay,
    };

List<Map<String, dynamic>> _lines(String who, String a, String b) => [
      {'speaker': who, 'text': a},
      {'speaker': null, 'text': b},
    ];

DayChapterModel _fixture() => DayChapterModel.fromJson({
      'day': 1,
      'day_title': 'Sohbet Denemesi',
      'entry_scene_id': 'd1_s01_sohbet',
      'scenes': [
        {
          'id': 'd1_s01_sohbet',
          'day': 1,
          'title': 'Hald\'ın Ocağı',
          'background_id': 'bg',
          'character_id': null,
          'dialogue': [
            {'text': 'Ocak cılız yanıyor.'},
          ],
          'choices': [
            _choiceJson(
              id: 'sor_tas',
              text: 'Kırık taşı sor.',
              response: _lines('Hald', 'Taş bir yerde değil, evlat; bir zamanda.', 'Alev bir an yana yatıyor.'),
              stay: true,
              stats: {'gold': -3},
              flags: ['tas_soruldu'],
            ),
            _choiceJson(
              id: 'sor_zar',
              text: 'Zarı sor.',
              response: _lines('Hald', 'Zar, kırık yüzün gölgesidir.', 'İhtiyar susuyor.'),
              stay: true,
              flags: ['zar_soruldu'],
            ),
            _choiceJson(
              id: 'veda',
              text: 'Veda et.',
              response: _lines('Hald', 'Git, evlat.', 'Kapı arkandan kapanıyor.'),
              flags: ['veda_edildi'],
            ),
            _choiceJson(id: 'sessiz', text: 'Hiçbir şey söylemeden çık.'),
          ],
        },
        {
          'id': 'd1_s02_son',
          'day': 1,
          'title': 'Sonraki Sahne',
          'background_id': 'bg',
          'character_id': null,
          'dialogue': [
            {'text': 'Yol devam ediyor.'},
          ],
          'choices': [
            _choiceJson(id: 'devam', text: 'İlerle.', next: 'd1_s02_son'),
          ],
        },
      ],
    });

/// Cevap satırları `RichText` (daktilo efekti) olarak çizilir; düz metne göre bulur.
Finder _rich(String part) => find.byWidgetPredicate(
      (w) => w is RichText && w.text.toPlainText().contains(part),
    );

void _phone(WidgetTester tester) {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
}

Future<GameState> _pump(WidgetTester tester, DayChapterModel ch, {String? start}) async {
  _phone(tester);
  SharedPreferences.resetStatic();
  SharedPreferences.setMockInitialValues({});
  final state = GameState();
  state.transitionToScene(ch.findScene(start ?? ch.entrySceneId)!);
  await tester.pumpWidget(MaterialApp(
    home: GameScreen(gameState: state, diceEngine: DiceEngine(), chapter: ch),
  ));
  await tester.pump();
  await tester.pump(const Duration(seconds: 1));
  return state;
}

Future<void> _finishMainDialogue(WidgetTester tester) async {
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

/// Cevap satırlarını sonuna kadar oynatır; "Devam ▸" görünene dek bekler.
Future<void> _typeResponse(WidgetTester tester) async {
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
}

Future<void> _tapContinue(WidgetTester tester) async {
  final go = find.byKey(const Key('response_continue'));
  expect(go, findsOneWidget);
  await tester.ensureVisible(go);
  await tester.pump();
  await tester.tap(go);
  await tester.pump();
  await tester.pump(const Duration(seconds: 1));
}

Future<void> _tapChoice(WidgetTester tester, String text) async {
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

DayChapterModel _readDay(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
    );

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  group('Model: response_dialogue / stay_in_scene', () {
    test('Ayrıştırılır, geri yazılır ve usageKey kararlıdır', () {
      final c = ChoiceModel.fromJson(_choiceJson(
        id: 'a',
        text: 'Sor.',
        response: _lines('Hald', 'Cevap bir.', 'Cevap iki.'),
        stay: true,
      ));
      expect(c.responseDialogue!.length, 2);
      expect(c.responseDialogue!.first.speaker, 'Hald');
      expect(c.responseDialogue!.last.speaker, isNull);
      expect(c.stayInScene, isTrue);
      expect(c.usageKey, 'a');
      final json = c.toJson();
      expect(json['stay_in_scene'], true);
      expect((json['response_dialogue'] as List).length, 2);
      expect(ChoiceModel.fromJson(json).responseDialogue!.last.text, 'Cevap iki.');
      // id yoksa metin anahtardır.
      final noId = ChoiceModel.fromJson({..._choiceJson(id: 'x', text: 'Metin.')}..remove('id'));
      expect(noId.usageKey, 'Metin.');
    });

    test('Alanlar yoksa varsayılanlar: cevap null, stay false (eski JSON uyumu)', () {
      final c = ChoiceModel.fromJson(_choiceJson(id: 'a', text: 'Düz.'));
      expect(c.responseDialogue, isNull);
      expect(c.stayInScene, isFalse);
      expect(c.toJson().containsKey('response_dialogue'), isFalse);
      expect(c.toJson().containsKey('stay_in_scene'), isFalse);
    });

    test('Geçersiz birleşimler FormatException fırlatır', () {
      // stay ama cevap yok
      expect(() => ChoiceModel.fromJson(_choiceJson(id: 'a', text: 'x', stay: true)), throwsFormatException);
      // boş cevap listesi
      expect(() => ChoiceModel.fromJson(_choiceJson(id: 'a', text: 'x', response: [])), throwsFormatException);
      // stay bool değil
      final bad = _choiceJson(id: 'a', text: 'x', response: _lines('A', 'b', 'c'))..['stay_in_scene'] = 'evet';
      expect(() => ChoiceModel.fromJson(bad), throwsFormatException);
      // zarlı seçimde cevap yok
      final dice = <String, dynamic>{
        'text': 'Zar',
        'requires_dice': true,
        'dice_outcomes': {
          for (final k in ['1-6', '7-15', '16-25', '26-33', '34-36'])
            k: {'outcome_text': 'x', 'stat_changes': <String, dynamic>{}, 'next_scene_id': 'd1_s02_son'},
        },
        'stat_changes': <String, dynamic>{},
        'next_scene_id': null,
        'response_dialogue': _lines('A', 'b', 'c'),
      };
      expect(() => ChoiceModel.fromJson(dice), throwsFormatException);
    });
  });

  group('GameState: sahne boyunca kullanılan seçenekler', () {
    final ch = _fixture();
    final scene = ch.findScene('d1_s01_sohbet')!;
    final ask = scene.choices.first;

    test('markChoiceUsed seçeneği gizler; sahne değişince yeniden açılır', () {
      final s = GameState()..transitionToScene(scene);
      expect(s.isChoiceVisible(ask), isTrue);
      s.markChoiceUsed(ask);
      expect(s.isChoiceUsed(ask), isTrue);
      expect(s.isChoiceVisible(ask), isFalse);
      expect(s.canSelectChoice(ask), isFalse);
      expect(s.isChoiceVisible(scene.choices[1]), isTrue); // diğerleri etkilenmez
      s.transitionToScene(ch.findScene('d1_s02_son')!);
      expect(s.isChoiceUsed(ask), isFalse);
      expect(s.isChoiceVisible(ask), isTrue);
    });

    test('Kayıt/yükleme: kullanılmış seçenekler korunur; reset temizler', () {
      final a = GameState()..transitionToScene(scene);
      a.markChoiceUsed(ask);
      final json = jsonDecode(jsonEncode(a.toJson())) as Map<String, dynamic>;
      expect(json['used_choice_keys'], ['sor_tas']);
      final b = GameState()..loadFromJson(json);
      expect(b.isChoiceUsed(ask), isTrue);
      b.reset();
      expect(b.isChoiceUsed(ask), isFalse);
      // Eski kayıt (alan yok) sorunsuz yüklenir.
      final c = GameState()..loadFromJson({'health': 50});
      expect(c.isChoiceUsed(ask), isFalse);
    });
  });

  group('GameScreen: sohbette kal (stay_in_scene)', () {
    testWidgets('Cevap aynı sahnede oynar; seçenek gizlenir; diğerleri kalır; etkiler bir kez uygulanır', (tester) async {
      final ch = _fixture();
      final state = await _pump(tester, ch);
      await _finishMainDialogue(tester);
      expect(find.text('Kırık taşı sor.'), findsOneWidget);
      final gold0 = state.gold;

      await _tapChoice(tester, 'Kırık taşı sor.');
      // Sahne değişmedi; etkiler hemen uygulandı.
      expect(state.currentSceneId, 'd1_s01_sohbet');
      expect(find.text('Hald\'ın Ocağı'), findsOneWidget);
      expect(state.gold, gold0 - 3);
      expect(state.flags, contains('tas_soruldu'));
      // Cevap yazılırken seçenekler gizli.
      expect(find.text('Veda et.'), findsNothing);

      await _typeResponse(tester);
      expect(_rich('Taş bir yerde değil'), findsOneWidget);
      expect(_rich('Alev bir an yana yatıyor.'), findsOneWidget);
      expect(find.text('» Kırık taşı sor.'), findsOneWidget);

      await _tapContinue(tester);
      // Hâlâ aynı sahnedeyiz; sorulan seçenek gizli, diğerleri görünür; cevap günlükte kalır.
      expect(state.currentSceneId, 'd1_s01_sohbet');
      expect(find.byKey(const Key('response_continue')), findsNothing);
      expect(find.text('Kırık taşı sor.'), findsNothing);
      expect(find.text('Zarı sor.'), findsOneWidget);
      expect(find.text('Veda et.'), findsOneWidget);
      expect(find.text('Hiçbir şey söylemeden çık.'), findsOneWidget);
      expect(_rich('Taş bir yerde değil'), findsOneWidget); // günlük
      expect(state.gold, gold0 - 3); // tekrar düşmedi
    });

    testWidgets('Birden fazla konu: ikinci soru da cevaplanır, ikisi de günlükte kalır, sonra yola devam edilir', (tester) async {
      final ch = _fixture();
      final state = await _pump(tester, ch);
      await _finishMainDialogue(tester);

      await _tapChoice(tester, 'Kırık taşı sor.');
      await _typeResponse(tester);
      await _tapContinue(tester);
      await _tapChoice(tester, 'Zarı sor.');
      await _typeResponse(tester);
      expect(_rich('Zar, kırık yüzün gölgesidir.'), findsOneWidget);
      await _tapContinue(tester);

      expect(state.flags, containsAll(['tas_soruldu', 'zar_soruldu']));
      expect(_rich('Taş bir yerde değil'), findsOneWidget);
      expect(_rich('Zar, kırık yüzün gölgesidir.'), findsOneWidget);
      expect(find.text('Kırık taşı sor.'), findsNothing);
      expect(find.text('Zarı sor.'), findsNothing);

      // Ana kararını ver: cevapsız bir çıkış seçeneği hemen sahne değiştirir.
      await _tapChoice(tester, 'Hiçbir şey söylemeden çık.');
      expect(state.currentSceneId, 'd1_s02_son');
      expect(find.text('Sonraki Sahne'), findsOneWidget);
      expect(find.text('Hald\'ın Ocağı'), findsNothing);
    });

    testWidgets('Kullanılan seçenek kayda yazılır (devam edilirse yeniden sorulamaz)', (tester) async {
      final ch = _fixture();
      await _pump(tester, ch);
      await _finishMainDialogue(tester);
      await _tapChoice(tester, 'Kırık taşı sor.');
      await _typeResponse(tester);
      final data = await tester.runAsync(() => const SaveService().load());
      expect(data?['used_choice_keys'], ['sor_tas']);
      expect(data?['current_scene_id'], 'd1_s01_sohbet');
    });
  });

  group('GameScreen: cevap sonra geçiş (response_dialogue, stay yok)', () {
    testWidgets('Seçim önce cevabı mevcut sahnede oynatır; "Devam ▸" ile sonraki sahneye geçer', (tester) async {
      final ch = _fixture();
      final state = await _pump(tester, ch);
      await _finishMainDialogue(tester);

      await _tapChoice(tester, 'Veda et.');
      // Cevap oynarken sahne ve durum DEĞİŞMEDİ (etkiler geçişte uygulanır).
      expect(state.currentSceneId, 'd1_s01_sohbet');
      expect(find.text('Hald\'ın Ocağı'), findsOneWidget);
      expect(state.flags, isNot(contains('veda_edildi')));
      expect(find.byKey(const Key('response_continue')).evaluate().isEmpty || tester.widget<FilledButton>(find.byKey(const Key('response_continue'))).onPressed == null, isTrue);

      await _typeResponse(tester);
      expect(_rich('Git, evlat.'), findsOneWidget);
      expect(_rich('Kapı arkandan kapanıyor.'), findsOneWidget);
      expect(state.currentSceneId, 'd1_s01_sohbet'); // oyuncu "Devam ▸"a basana dek

      await _tapContinue(tester);
      expect(state.currentSceneId, 'd1_s02_son');
      expect(state.flags, contains('veda_edildi'));
      expect(find.text('Sonraki Sahne'), findsOneWidget);
      // Yeni sahnede eski sohbet günlüğü yok.
      expect(_rich('Git, evlat.'), findsNothing);
    });

    testWidgets('Cevapsız seçim eskisi gibi doğrudan geçer', (tester) async {
      final ch = _fixture();
      final state = await _pump(tester, ch);
      await _finishMainDialogue(tester);
      await _tapChoice(tester, 'Hiçbir şey söylemeden çık.');
      expect(state.currentSceneId, 'd1_s02_son');
      expect(find.byKey(const Key('response_continue')), findsNothing);
    });
  });

  group('Gerçek içerik: 1. Gün Hald ile sohbet', () {
    testWidgets('"Kırık taşın yerini sor." cevabı gösterir ve sahnede bırakır; "Veda et" sonra sonraki sahneye götürür', (tester) async {
      final ch = _readDay(1);
      final state = await _pump(tester, ch, start: 'd1_s08_terazi_tasinin_hikayesi');
      await _finishMainDialogue(tester);

      await _tapChoice(tester, 'Kırık taşın yerini sor.');
      expect(state.currentSceneId, 'd1_s08_terazi_tasinin_hikayesi'); // atlamadı
      await _typeResponse(tester);
      expect(_rich('Taş bir yerde değil, evlat; bir zamanda.'), findsOneWidget);
      expect(_rich('açlıktan, ihanetten'), findsOneWidget);
      expect(state.flags, containsAll(['kirik_tas_ipucu', 'hald_terazi_bilgisi']));
      await _tapContinue(tester);

      expect(find.text('Kırık taşın yerini sor.'), findsNothing);
      expect(find.text('Veda et ve yoluna devam et.'), findsOneWidget);

      await _tapChoice(tester, 'Veda et ve yoluna devam et.');
      expect(state.currentSceneId, 'd1_s08_terazi_tasinin_hikayesi');
      await _typeResponse(tester);
      expect(_rich('Dönersen çay bende'), findsOneWidget);
      await _tapContinue(tester);
      expect(state.currentSceneId, 'd1_s09_mezar_arabasi');
    });
  });

  group('İçerik denetimi: 1–3. Gün', () {
    final days = {for (final d in [1, 2, 3]) d: _readDay(d)};

    test('Her cevap 2–4 satırdır; stay yalnızca zarsız seçimde, cevapla birlikte', () {
      var total = 0;
      var stays = 0;
      for (final e in days.entries) {
        for (final s in e.value.scenes) {
          for (final c in s.choices) {
            final r = c.responseDialogue;
            if (r != null) {
              total++;
              expect(c.requiresDice, isFalse, reason: '${s.id}/${c.id}');
              expect(r.length, inInclusiveRange(2, 4), reason: '${s.id}/${c.id}');
              for (final l in r) {
                expect(l.text.trim(), isNotEmpty);
                if (l.speaker != null) expect(l.speaker!.trim(), isNotEmpty);
              }
            }
            if (c.stayInScene) {
              stays++;
              expect(r, isNotNull, reason: '${s.id}/${c.id}');
              expect(c.requiresDice, isFalse);
            }
          }
        }
      }
      expect(total, greaterThanOrEqualTo(220));
      expect(stays, greaterThanOrEqualTo(30));
    });

    test('Her sahnede sohbette kalmayan, koşulsuz bir çıkış seçeneği vardır (sohbet çıkmaza girmez)', () {
      for (final e in days.entries) {
        for (final s in e.value.scenes) {
          final exits = s.choices.where((c) =>
              !c.stayInScene &&
              c.requiredFlags.isEmpty &&
              c.requiredGold == 0 &&
              c.requiredSkills.isEmpty &&
              c.requiredUnlocks.isEmpty);
          expect(exits, isNotEmpty, reason: s.id);
        }
      }
    });

    test('Kilit karakter seçenekleri cevap verir: Hald, Sevra, Garrik, Yuna, İlse, Orlu, Varn, Vael, Bram, Ysolde', () {
      const key = {
        1: [
          'c7_zari_goster', 'c8_kirik_tasi_sor', 'c8_veda_et', 'c20_acikca_yaklas', 'c21_guvec_ye',
          'c21_reddet_sor', 'c22_dinle', 'c14_garrik_kurtuldu', 'c14_garrik_oldu', 'c14_garrik_surgun',
          'c14_garrik_sakat', 'c14_sessiz_kal', 'c15a_ekmegi_al', 'c15a_reddet', 'c25_seslen',
          'c3_tildaya_yardim', 'c5_sadece_soru', 'c9_oss_a_yardim',
        ],
        2: [
          'c05_garrik_kizi', 'c05_garrik_sakat_kiz', 'c05_garrik_oldu_kiz', 'c06_yuna_tut', 'c06_sevra_sor',
          'c06_yalniz', 'c17_hizmet', 'c17_sevra_adi', 'c17_kefe_izi', 'c17_ilse_dinle', 'c20_sorular',
          'c04_yuk_tasi', 'c04_garrik_adi', 'c07_pell_dinle', 'c14_damga', 'c14_garrik_sozu', 'c21_teslim',
          'c11_kefe_sor', 'c13_dorn_notu',
        ],
        3: [
          'c04_ikiz_bilgisi', 'c04_murit_bilgisi', 'c04_lonca_bilgisi', 'c04_sevra_haber', 'c04_defter_goster',
          'c04_pip_notu', 'c07_darya_sor', 'c08_marn_dinle', 'c11_resim', 'c11_kabul', 'c18_tunel_satin_al',
          'c21_gecis', 'c22_bram_dostu', 'c24_sevra_ismi', 'c24_defter', 'c06_tespih', 'c15_rehber',
          'c05_oda', 'c05_dorn_notu',
        ],
      };
      for (final e in key.entries) {
        final byId = {
          for (final s in days[e.key]!.scenes)
            for (final c in s.choices) c.id: c,
        };
        for (final id in e.value) {
          expect(byId[id], isNotNull, reason: 'day${e.key}/$id yok');
          expect(byId[id]!.responseDialogue, isNotNull, reason: 'day${e.key}/$id cevapsız');
        }
      }
    });

    test('Bilgi/sohbet soruları sahnede kalır: Hald, Orlu, Yuna, İlse, Marn, Darya, Ysolde', () {
      const stays = {
        1: ['c8_kirik_tasi_sor'],
        2: ['c06_sevra_sor', 'c17_ilse_dinle', 'c20_sorular', 'c04_garrik_adi', 'c11_kefe_sor'],
        3: [
          'c04_ikiz_bilgisi', 'c04_murit_bilgisi', 'c04_lonca_bilgisi', 'c04_defter_goster', 'c07_darya_sor',
          'c08_marn_dinle', 'c08_defter_marn', 'c11_resim', 'c24_sevra_ismi', 'c24_defter', 'c06_tespih',
        ],
      };
      for (final e in stays.entries) {
        final byId = {
          for (final s in days[e.key]!.scenes)
            for (final c in s.choices) c.id: c,
        };
        for (final id in e.value) {
          expect(byId[id]!.stayInScene, isTrue, reason: 'day${e.key}/$id');
        }
      }
    });

    test('Yoldaş seçenekleri (Darya/Pip/Marn) kendi sesleriyle cevap verir', () {
      var n = 0;
      for (final s in days[3]!.scenes) {
        for (final c in s.choices) {
          final who = c.requiredFlags.contains('yoldas_darya')
              ? 'Darya'
              : c.requiredFlags.contains('yoldas_pip')
                  ? 'Pip'
                  : c.requiredFlags.contains('yoldas_marn')
                      ? 'Marn'
                      : null;
          if (who == null) continue;
          n++;
          expect(c.responseDialogue, isNotNull, reason: '${s.id}/${c.id}');
          expect(c.responseDialogue!.any((l) => l.speaker == who), isTrue, reason: '${s.id}/${c.id} → $who konuşmalı');
        }
      }
      expect(n, greaterThanOrEqualTo(30));
    });

    test('Konuşma/soru/inceleme seçeneklerinin hiçbiri cevapsız geçiş yapmaz (hareket/alışveriş hariç)', () {
      // Metinde konuşma fiili geçen zarsız seçimler cevaplı olmalı; yalnızca hareket, satın alma ve
      // saf eylem seçenekleri istisnadır.
      const exceptions = {
        'c1_zari_avuca_al', 'c1_zari_bezle_sar', 'c9_gec_git', 'c16_sarnic_suyu', 'c16_hemen_gec', 'c17_yola_devam',
        'c23_sakin_uyu', 'c24_yoldan_gitme', 'c01_yuru', 'c03_sessiz_gec', 'c08_rehber_yolu', 'c08_matara_yika',
        'c09_dolas', 'c10_kervan_hazine', 'c10_pas', 'c11_gec', 'c15_cik', 'c17_pinar', 'c22_matara', 'c22_cik',
        'c23_pas', 'c24_yuru', 'c02_yuru', 'c05_gec', 'c06_gec', 'c07_gec', 'c09_hancer', 'c12_geri', 'c13_in',
        'c24_gec', 'c25_gir', 'c18_run_oku', 'c25_bekle', 'c25_ucret', 'c13_dogrudan', 'c13_karakola_yuru', 'c11_sessizce_ilerle',
      };
      final talk = RegExp(r'(sor|söyle|hatırla|dinle|incele|göster|konuş|anlat|fısılda|selam|ibraz)', caseSensitive: false);
      final offenders = <String>[];
      for (final e in days.entries) {
        for (final s in e.value.scenes) {
          for (final c in s.choices) {
            if (c.requiresDice || c.responseDialogue != null) continue;
            if (!talk.hasMatch(c.text)) continue;
            if (RegExp(r'\(\d+ altın\)').hasMatch(c.text)) continue; // satın alma
            if (exceptions.contains(c.id)) continue;
            offenders.add('day${e.key}/${s.id}/${c.id}');
          }
        }
      }
      expect(offenders, isEmpty);
    });
  });
}
