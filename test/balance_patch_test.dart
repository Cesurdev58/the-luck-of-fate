import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

DayChapterModel _read(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
    );

ChoiceModel _c(DayChapterModel ch, String scene, String id) => ch.findScene(scene)!.choices.firstWhere((c) => c.id == id);

Iterable<(String, StatChanges)> _golds(DayChapterModel ch) sync* {
  for (final s in ch.scenes) {
    final ids = s.choices.map((c) => c.id).toSet();
    for (final c in s.choices) {
      // Hikâye v3 Taş defteri merdiveni (c08_kader_zari / _2 / _3): varyantlar birbirini
      // required/forbidden ile dışlar, oyuncu yalnız birini görür → ekonomi bir kez sayılır.
      final m = RegExp(r'^(.+)_\d$').firstMatch(c.id ?? '');
      if (m != null && ids.contains(m.group(1))) continue;
      yield ('${s.id}/${c.id}', c.statChanges);
      for (final o in c.diceOutcomes?.values ?? const <DiceOutcome>[]) {
        yield ('${s.id}/${c.id}', o.statChanges);
      }
    }
  }
}

void main() {
  late DayChapterModel d2;
  late DayChapterModel d3;
  setUpAll(() {
    d2 = _read(2);
    d3 = _read(3);
  });

  group('Denge yaması: yetenek kapısı', () {
    test('Gün 2 `c18_run_oku` İrfan 1. kademe (Kaderin Nabzı) ister: Gün 2\'de 1 puanla erişilebilir', () {
      final c = _c(d2, 'd2_s18_batik_sapel_nefi', 'c18_run_oku');
      expect(c.requiredSkills, ['irfan_kaderin_nabzi']);
      expect(c.text, startsWith('Kaderin Nabzı:'));
      final s = GameState()..grantSkillPoint();
      expect(s.canLearnSkill('irfan_kaderin_nabzi'), isTrue); // tek puan yeter
      s.learnSkill('irfan_kaderin_nabzi');
      expect(s.isChoiceVisible(c), isTrue);
      expect(GameState().isChoiceVisible(c), isFalse);
    });
  });

  group('Denge yaması: 3. Gün tokluk', () {
    test('Zarsız/sohbetli oyuncular için iki doğal erzak kaynağı: Lenor\'un tayını ve kuru odanın tayın çuvalı', () {
      final lenor = _c(d3, 'd3_s15_gizli_arsiv', 'c15_lenor_kim');
      expect(lenor.stayInScene, isTrue);
      expect(lenor.statChanges.hunger, 12);
      expect(lenor.setFlags, ['lenor_tayini_alindi']);
      expect(lenor.responseDialogue!.length, inInclusiveRange(2, 4));
      final cuval = _c(d3, 'd3_s23_tunelin_kuru_odasi', 'c23_tayin_cuvali');
      expect(cuval.stayInScene, isFalse);
      expect(cuval.requiredFlags, isEmpty); // herkese açık, satıcı değil
      expect(cuval.requiredGold, 0);
      expect(cuval.statChanges.hunger, 16);
      expect(cuval.statChanges.gold, 0);
      expect(cuval.nextSceneId, 'd3_s24_orman_siniri_yolu');
    });

    test('Yoldaşın gece erzak paylaşımı güçlendi (Darya 14, Pip 14, Marn 12)', () {
      expect(_c(d3, 'd3_s23_tunelin_kuru_odasi', 'c23_darya').statChanges.hunger, 14);
      expect(_c(d3, 'd3_s23_tunelin_kuru_odasi', 'c23_pip').statChanges.hunger, 14);
      expect(_c(d3, 'd3_s23_tunelin_kuru_odasi', 'c23_marn').statChanges.hunger, 12);
    });
  });

  group('Denge yaması: arka sokak içeriği ölü kalmaz', () {
    test('S02b birden çok yoldan girilir: sepet, yüz bezi, Kefe işaretçisi ve herkese açık yan sokak', () {
      const s01 = 'd3_s01_kervan_kavsagi';
      const s02b = 'd3_s02b_arka_sokak';
      for (final id in ['c01_sepet_yolu', 'c01_giris_ilan', 'c01_kefe_isaretcisi', 'c01_yan_sokak']) {
        final c = _c(d3, s01, id);
        expect(c.nextSceneId, s02b, reason: id);
        expect(c.setFlags, contains('arka_sokaktan_gecildi'), reason: id);
      }
      final open = _c(d3, s01, 'c01_yan_sokak');
      expect(open.requiredFlags, isEmpty);
      expect(open.requiredGold, 0);
      expect(open.responseDialogue!.length, inInclusiveRange(2, 4));
      // Ana yol hâlâ Arananlar Duvarı'dır.
      expect(_c(d3, s01, 'c01_yuru').nextSceneId, 'd3_s02_ilan_duvari');
    });
  });

  group('Denge yaması: altın ekonomisi', () {
    test('2. Gün: yüksek altın ödülleri ~%22 törpülendi (en büyük ödül ≤ 23, toplam ≤ 850)', () {
      var total = 0;
      var maxG = 0;
      for (final (_, st) in _golds(d2)) {
        if (st.gold > 0) {
          total += st.gold;
          if (st.gold > maxG) maxG = st.gold;
        }
      }
      expect(maxG, lessThanOrEqualTo(23));
      expect(total, lessThanOrEqualTo(850));
    });

    test('3. Gün: bahis dışında hiçbir ödül 31 altını aşmaz (eskiden 35–40); toplam ≤ 1000', () {
      var total = 0;
      for (final (id, st) in _golds(d3)) {
        if (st.gold > 0) {
          total += st.gold;
          if (!id.contains('c08_bahis') && !id.contains('c08_kader_zari')) {
            expect(st.gold, lessThanOrEqualTo(31), reason: id);
          }
        }
      }
      expect(total, lessThanOrEqualTo(1000));
    });

    test('Zehra\'nın üst kademe ekipmanı 35–55 altın bandında; büyük harcama: 50 altına +2 Kader Jetonu', () {
      const s06 = 'd3_s06_tilsim_carsisi';
      const prices = {'c06_celik_kilic': 48, 'c06_kul_pelerini': 38, 'c06_gumus_tilsim': 42, 'c06_kasif_cantasi': 55};
      for (final e in prices.entries) {
        final c = _c(d3, s06, e.key);
        expect(c.requiredGold, e.value, reason: e.key);
        expect(c.statChanges.gold, -e.value, reason: e.key);
        expect(c.requiredGold, inInclusiveRange(35, 55));
        expect(c.text, contains('(${e.value} altın)'));
      }
      final big = _c(d3, s06, 'c06_kader_dislisi');
      expect(big.requiredGold, 50);
      expect(big.statChanges.gold, -50);
      expect(big.statChanges.fateTokens, 2);
      final s = GameState()..applyStatChanges(const StatChanges(gold: 20));
      expect(s.canSelectChoice(big), isTrue);
      s.applyChoiceEffects(stats: big.statChanges, flags: big.setFlags);
      expect(s.fateTokens, 5);
      expect(s.gold, 20);
      expect((GameState()..applyStatChanges(const StatChanges(gold: -1))).canSelectChoice(big), isFalse); // 49 altın yetmez
    });
  });
}
