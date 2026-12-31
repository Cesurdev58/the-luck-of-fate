import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

DayChapterModel _load(int day) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$day.json').readAsStringSync()) as Map<String, dynamic>,
    );

Set<String> _exits(SceneModel s) => {
      for (final c in s.choices) ...[
        if (c.nextSceneId != null) c.nextSceneId!,
        for (final t in DiceOutcomeTier.values)
          if (c.diceOutcomes?[t] != null) c.diceOutcomes![t]!.nextSceneId,
      ],
    };

Set<String> _reachable(DayChapterModel ch) {
  final seen = <String>{};
  final stack = [ch.entrySceneId];
  while (stack.isNotEmpty) {
    final id = stack.removeLast();
    final scene = ch.findScene(id);
    if (scene == null || !seen.add(id)) continue;
    stack.addAll(_exits(scene));
  }
  return seen;
}

void main() {
  final days = {for (final d in [4, 5, 6, 7]) d: _load(d)};

  test('Günler zincirlenir: 4→5→6→7; her günün tek bölüm dışı hedefi sonraki günün girişidir', () {
    for (final d in [4, 5, 6]) {
      final missing = <String>{
        for (final s in days[d]!.scenes)
          for (final id in _exits(s))
            if (days[d]!.findScene(id) == null) id,
      };
      expect(missing, {days[d + 1]!.entrySceneId}, reason: '$d. gün');
    }
    final missing7 = <String>{
      for (final s in days[7]!.scenes)
        for (final id in _exits(s))
          if (days[7]!.findScene(id) == null) id,
    };
    expect(missing7, isEmpty);
  });

  test('Her günün tüm sahneleri girişten erişilebilir; sahne sayıları hedef aralıkta', () {
    for (final e in days.entries) {
      expect(_reachable(e.value).length, e.value.scenes.length, reason: '${e.key}. gün erişilemeyen sahne');
    }
    expect(days[5]!.scenes.length, inInclusiveRange(24, 30));
    expect(days[6]!.scenes.length, inInclusiveRange(20, 30));
    expect(days[4]!.scenes.length, 33); // v3: iki başarısızlık varyantı
    expect(days[7]!.scenes.length, inInclusiveRange(20, 40));
  });

  test('7. Gün 4 ana finali içerir ve dördüne de girişten ulaşılabilir', () {
    final ch = days[7]!;
    final endings = {
      for (final s in ch.scenes)
        if (s.isEnding) s.endingType!: s.id,
    };
    expect(endings.keys.toSet(), EndingType.values.toSet());
    final reach = _reachable(ch);
    for (final id in endings.values) {
      expect(reach, contains(id));
    }
  });

  test('Son karar sahnesi: 4 final yolu, ölüm ve döngü her zaman açık, huzur/gerçek final koşullu', () {
    final s = days[7]!.findScene('d7_s17_son_karar')!;
    ChoiceModel c(String id) => s.choices.firstWhere((x) => x.id == id);
    expect(c('c17_dongu').requiredFlags, isEmpty);
    expect(c('c17_feda').requiredFlags, isEmpty);
    expect(c('c17_huzur').requiredFlags, containsAll(['mira_iz_bulundu', 'kule_maskesi_bulundu']));
    expect(c('c17_kafes_sadik').requiredFlags,
        containsAll(['gercek_final_kilidi_acildi', 'arsiv_gercegi_cozuldu', 'yoldas_sadik']));
    expect(c('c17_kafes_run').requiredSkills, ['irfan_run_okuyucu']);
  });

  test('Gerçek final zarı (v3 denge): 1–15 ölüm, 16–25 Huzur (kafes çatlar), 26+ gerçek final', () {
    final s = days[7]!.findScene('d7_s18_kafes_sinavi')!;
    final o = s.choices.single.diceOutcomes!;
    expect(o[DiceOutcomeTier.criticalFailure]!.setFlags, contains('final_olum'));
    expect(o[DiceOutcomeTier.failure]!.setFlags, contains('final_olum'));
    expect(o[DiceOutcomeTier.neutral]!.setFlags, contains('final_huzur'));
    expect(o[DiceOutcomeTier.success]!.setFlags, contains('final_gercek'));
    expect(o[DiceOutcomeTier.criticalSuccess]!.setFlags, contains('final_gercek'));
    for (final t in DiceOutcomeTier.values) {
      expect(o[t]!.nextSceneId, 'd7_s19b_son_atis_yankisi');
    }
  });

  test('Asıl Hikâye zinciri: yarım okuma ve yarım çözüm sonraki günde tamamlanabilir', () {
    final state = GameState();
    ChoiceModel pick(int day, String scene, String id) =>
        (day == 2 ? _load(2) : days[day]!).findScene(scene)!.choices.firstWhere((c) => c.id == id);

    // G2: zarsız, bedelli okuma defteri okutur; zaten okuyana görünmez.
    final yavas = pick(2, 'd2_s19_sapel_mahzeni', 'c19_defteri_yavas');
    expect(yavas.requiresDice, isFalse);
    expect(yavas.setFlags, contains('defter_okundu'));
    state.addFlags(['defter_okundu']);
    expect(state.isChoiceVisible(yavas), isFalse);

    // G5: yarım okunan kehanet tabletlerle tamamlanır.
    state.reset();
    final kismi = pick(5, 'd5_s14_tablet_salonu', 'c15_kismi_defter');
    expect(state.isChoiceVisible(kismi), isFalse);
    state.addFlags(['defter_kismen_okundu']);
    expect(state.isChoiceVisible(kismi), isTrue);
    expect(kismi.setFlags, contains('defter_okundu'));

    // G5: levha zarı 26+ tam çözer; 16–25 yarım çözümü G6'da Mira tamamlar.
    final zar = pick(5, 'd5_s16_ilk_muhur_odasi', 'c17_zar').diceOutcomes!;
    expect(zar[DiceOutcomeTier.success]!.setFlags, contains('arsiv_gercegi_cozuldu'));
    expect(zar[DiceOutcomeTier.neutral]!.setFlags, contains('arsiv_gercegi_kismi'));
    state.reset();
    final mira = pick(6, 'd6_s17_gecmisin_perdesi', 'c17_levha_mira');
    expect(state.isChoiceVisible(mira), isFalse);
    state.addFlags(['arsiv_gercegi_kismi']);
    expect(state.isChoiceVisible(mira), isTrue);
    expect(mira.setFlags, contains('arsiv_gercegi_cozuldu'));
    expect(mira.stayInScene, isTrue);
  });

  test('İrade zarı (v3 denge): normal yolda 16–25 Döngü; döngüyü reddedince 7–15 ölüm, 16–25 Huzur; bonus etiketi yok', () {
    final s = days[7]!.findScene('d7_s19_irade_sinavi')!;
    final byId = {for (final c in s.choices) c.id: c};
    for (final id in ['c19_irade', 'c19_irade_tas_bedeli']) {
      final o = byId[id]!.diceOutcomes!;
      expect(byId[id]!.diceTag, isNull, reason: id);
      expect(byId[id]!.forbiddenFlags, contains('dongu_reddedildi'), reason: id);
      expect(o[DiceOutcomeTier.failure]!.setFlags, contains('final_dongu'), reason: id);
      expect(o[DiceOutcomeTier.neutral]!.setFlags, contains('final_dongu'), reason: id);
      expect(o[DiceOutcomeTier.success]!.setFlags, contains('final_huzur'), reason: id);
    }
    for (final id in ['c19_irade_reddet', 'c19_irade_reddet_tas_bedeli']) {
      final o = byId[id]!.diceOutcomes!;
      expect(byId[id]!.requiredFlags, contains('dongu_reddedildi'), reason: id);
      expect(o[DiceOutcomeTier.failure]!.setFlags, contains('final_olum'), reason: id);
      expect(o[DiceOutcomeTier.neutral]!.setFlags, contains('final_huzur'), reason: id);
    }
    // Aynı bayrak durumunda tam olarak bir İrade seçeneği görünür.
    final state = GameState();
    for (final flags in [<String>[], ['tas_kaydi_3'], ['dongu_reddedildi'], ['dongu_reddedildi', 'tas_kaydi_3']]) {
      state.reset();
      state.addFlags(flags);
      expect(s.choices.where(state.isChoiceVisible).length, 1, reason: '$flags');
    }
  });

  test('Epilog köprüsü: her final bayrağı × yoldaş durumu için tam olarak bir görünür yön vardır', () {
    final bridge = days[7]!.findScene('d7_s19b_son_atis_yankisi')!;
    final state = GameState();
    for (final final_ in ['final_olum', 'final_dongu', 'final_huzur', 'final_gercek']) {
      for (final comp in [null, 'yoldas_darya', 'yoldas_pip', 'yoldas_marn']) {
        state.reset();
        state.addFlags([final_, ?comp]);
        final routes = [
          for (final c in bridge.choices)
            if (!c.stayInScene && state.isChoiceVisible(c)) c,
        ];
        expect(routes.length, 1, reason: '$final_ / $comp');
        final target = days[7]!.findScene(routes.single.nextSceneId!)!;
        expect(target.isEnding, isTrue);
      }
    }
  });

  test('16 final varyantı: her ending_type için 4 sahne (3 yoldaş + yalnız)', () {
    final byType = <EndingType, int>{};
    for (final s in days[7]!.scenes) {
      if (s.isEnding) byType[s.endingType!] = (byType[s.endingType!] ?? 0) + 1;
    }
    expect(byType.keys.toSet(), EndingType.values.toSet());
    expect(byType.values.every((n) => n == 4), isTrue);
  });

  test('Sevra epilog notları: üç duruma göre sohbette kalan seçenek vardır', () {
    final bridge = days[7]!.findScene('d7_s19b_son_atis_yankisi')!;
    final stays = bridge.choices.where((c) => c.stayInScene).map((c) => c.id).toSet();
    expect(stays, {'c19b_sevra_fedakar', 'c19b_sevra_muttefik', 'c19b_sevra_dusman'});
  });

  test('Marn arşiv arkı: yakmak yoldaşı siler, korumak bağı güçlendirir', () {
    final s = days[5]!.findScene('d5_s14_tablet_salonu')!;
    final yak = s.choices.firstWhere((c) => c.id == 'c15_arsivi_yak');
    final koru = s.choices.firstWhere((c) => c.id == 'c15_arsivi_koru');
    expect(yak.removeFlags, contains('yoldas_marn'));
    expect(koru.setFlags, contains('yoldas_bag_guclu'));
    expect(yak.requiredFlags, ['yoldas_marn']);
  });

  test('Darya ayrılık kontrolü: gaddar bayraklar yüzleşmeye, yoksa doğrudan avluya götürür', () {
    final router = days[6]!.findScene('d6_s14a_ortak_yol')!;
    ChoiceModel c(String id) => router.choices.firstWhere((x) => x.id == id);
    expect(c('c14a_darya_koru').nextSceneId, 'd6_s14b_darya_yuzlesmesi');
    expect(c('c14a_darya_vael').nextSceneId, 'd6_s14b_darya_yuzlesmesi');
    expect(c('c14a_devam').forbiddenFlags, containsAll(['gaddar_secim_koru', 'gaddar_secim_vael']));
    final conf = days[6]!.findScene('d6_s14b_darya_yuzlesmesi')!;
    expect(conf.choices.firstWhere((x) => x.id == 'c14b_savun').removeFlags, contains('yoldas_darya'));
    final ikna = conf.choices.firstWhere((x) => x.id == 'c14b_ikna');
    expect(ikna.diceOutcomes![DiceOutcomeTier.criticalFailure]!.removeFlags, contains('yoldas_darya'));
  });

  test('Darya yüzleşmesi: köprü ve rota çıkışları yüzleşme kontrolüne bağlanır', () {
    final reach = _reachable(days[6]!);
    expect(reach, contains('d6_s14a_ortak_yol'));
    expect(reach, contains('d6_s14b_darya_yuzlesmesi'));
    final into15 = [
      for (final s in days[6]!.scenes)
        if (_exits(s).contains('d6_s15_kule_avlusu')) s.id,
    ];
    expect(into15.toSet(), {'d6_s14c_avlu_nobeti'});
    final into14c = [
      for (final s in days[6]!.scenes)
        if (_exits(s).contains('d6_s14c_avlu_nobeti')) s.id,
    ];
    expect(into14c.toSet(), {'d6_s14a_ortak_yol', 'd6_s14b_darya_yuzlesmesi'});
  });

  test('5. Gün: Vael mührü kırılırsa lonca_anlasmasi silinir; Marn tabletleri yoldaş gerektirir', () {
    final s = days[5]!.findScene('d5_s17_vael_muhru')!;
    final kir = s.choices.firstWhere((c) => c.id == 'c18_kir');
    expect(kir.removeFlags, ['lonca_anlasmasi']);
  });

  test('6. Gün: üç rota birbirini forbidden_flags ile kapatır', () {
    final s = days[6]!.findScene('d6_s05_ittifak_karari')!;
    for (final c in s.choices) {
      expect(c.forbiddenFlags, isNotEmpty, reason: c.id);
    }
  });

  test('Huzurlu Dönüş: maske + Mira izi + herhangi bir başka iz yeter; tek seçenek görünür; gaddar bayrak kapatır', () {
    final s = days[7]!.findScene('d7_s17_son_karar')!;
    final huzur = s.choices.where((c) => (c.id ?? '').startsWith('c17_huzur')).toList();
    expect(huzur.length, 7);
    const traces = [
      'tespih_parcasi_alindi', 'kule_gunlugu_bulundu', 'murit_kemik_parcasi',
      'cocugun_kemik_parcasi', 'sapel_parsomeni_alindi', 'arsiv_gercegi_cozuldu', 'kaide_kemik_parcasi',
    ];
    final state = GameState();
    int visible() => huzur.where(state.isChoiceVisible).length;
    for (final t in traces) {
      state.reset();
      state.addFlags(['mira_iz_bulundu', 'kule_maskesi_bulundu', t]);
      expect(visible(), 1, reason: t);
    }
    state.reset();
    state.addFlags(['mira_iz_bulundu', 'kule_maskesi_bulundu', ...traces]);
    expect(visible(), 1, reason: 'tüm izler');
    state.reset();
    state.addFlags(['mira_iz_bulundu', 'kule_maskesi_bulundu', 'tespih_parcasi_alindi', 'gaddar_secim_koru']);
    expect(visible(), 0, reason: 'gaddar bayrak');
    state.reset();
    state.addFlags(['mira_iz_bulundu', 'tespih_parcasi_alindi']);
    expect(visible(), 0, reason: 'maske yok');
  });

  test('Zar temposu: 4, 6 ve 7. Günde yoldaştan bağımsız zorunlu (yalnız zarlı) gerilim sahneleri vardır', () {
    bool diceOnly(DayChapterModel ch, String id) {
      final sc = ch.findScene(id)!;
      return sc.choices.isNotEmpty && sc.choices.every((c) => c.requiresDice);
    }

    expect(diceOnly(days[4]!, 'd4_s22b_ucurum_gecidi'), isTrue);
    expect(diceOnly(days[4]!, 'd4_s24b_devriye_pusu'), isTrue);
    expect(diceOnly(days[6]!, 'd6_s14c_avlu_nobeti'), isTrue);
    expect(diceOnly(days[6]!, 'd6_s19_basrahip_baskini'), isTrue);
    expect(diceOnly(days[7]!, 'd7_s05_tas_muhafizi'), isTrue);
    expect(diceOnly(days[7]!, 'd7_s11b_merdiven_cokusu'), isTrue);
  });

  test('Üçüncü kemik parçası: 3. Günde Nötr banttan itibaren, 5. Günde kaide ve Vesk/Sevra yollarıyla alınabilir', () {
    final d3 = _load(3);
    final aile = d3.findScene('d3_s20_yanan_sokaklar')!.choices.firstWhere((c) => c.id == 'c20_yardim_et');
    expect(aile.diceOutcomes![DiceOutcomeTier.neutral]!.setFlags, contains('cocugun_kemik_parcasi'));
    expect(aile.diceOutcomes![DiceOutcomeTier.failure]!.setFlags, isNot(contains('cocugun_kemik_parcasi')));
    final heykel = days[5]!.findScene('d5_s15_heykel_odasi')!.choices.firstWhere((c) => c.id == 'c16_kaide');
    expect(heykel.diceTag, 'trap');
    expect(heykel.diceOutcomes![DiceOutcomeTier.success]!.setFlags, contains('kaide_kemik_parcasi'));
    expect(heykel.diceOutcomes![DiceOutcomeTier.success]!.setFlags, isNot(contains('cocugun_kemik_parcasi')));
    for (final t in DiceOutcomeTier.values) {
      expect(heykel.diceOutcomes![t]!.setFlags, contains('kaide_denendi'));
    }
    expect(heykel.diceOutcomes![DiceOutcomeTier.criticalFailure]!.statChanges.health, lessThan(-20));
    final vesk = days[5]!.findScene('d5_s08_vesk_bulusmasi')!.choices.firstWhere((c) => c.id == 'c08_vesk_kemik');
    expect(vesk.diceOutcomes![DiceOutcomeTier.success]!.setFlags, contains('murit_kemik_parcasi'));
    expect(vesk.diceOutcomes![DiceOutcomeTier.neutral]!.setFlags, isNot(contains('murit_kemik_parcasi')));
    final sevra = days[5]!.findScene('d5_s11_sevra_muttefik')!.choices.firstWhere((c) => c.id == 'c11_tespih');
    expect(sevra.setFlags, contains('tespih_parcasi_alindi'));
    expect(sevra.stayInScene, isTrue);
  });
}
