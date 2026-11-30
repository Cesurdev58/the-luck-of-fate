import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/dice_bonus.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

DayChapterModel _read(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
    );

class _Node {
  _Node(this.sceneId, this.choiceId, this.band, this.stats, this.flags, this.grants);

  final String sceneId;
  final String choiceId;
  final String band;
  final StatChanges stats;
  final List<String> flags;
  final List<String> grants;
}

Iterable<_Node> _nodes(DayChapterModel ch) sync* {
  for (final s in ch.scenes) {
    for (final c in s.choices) {
      if (c.requiresDice) {
        for (final t in DiceOutcomeTier.values) {
          final o = c.diceOutcomes![t]!;
          yield _Node(s.id, c.id ?? '', t.key, o.statChanges, o.setFlags, o.grantItems);
        }
      } else {
        yield _Node(s.id, c.id ?? '', 'direct', c.statChanges, c.setFlags, c.grantItems);
      }
    }
  }
}

Set<String> _exits(SceneModel s) => {
      for (final c in s.choices) ...[
        if (c.nextSceneId != null) c.nextSceneId!,
        for (final t in DiceOutcomeTier.values)
          if (c.diceOutcomes?[t] != null) c.diceOutcomes![t]!.nextSceneId,
      ],
    };

/// Bir zar bandındaki sonucu gerçek bir oyun durumuna uygular.
GameState _apply(DayChapterModel ch, String sceneId, String choiceId, DiceOutcomeTier tier, {GameState? into}) {
  final s = ch.findScene(sceneId)!;
  final c = s.choices.firstWhere((c) => c.id == choiceId);
  final o = c.diceOutcomes![tier]!;
  final state = into ?? GameState();
  final next = ch.findScene(o.nextSceneId) ?? s;
  state.transitionToScene(
    next,
    statChanges: state.mitigate(
      StatChanges(
        health: c.statChanges.health + o.statChanges.health,
        hunger: c.statChanges.hunger + o.statChanges.hunger,
        thirst: c.statChanges.thirst + o.statChanges.thirst,
        gold: c.statChanges.gold + o.statChanges.gold,
        fateTokens: c.statChanges.fateTokens + o.statChanges.fateTokens,
      ),
      c.diceTag,
    ),
    addFlags: [...c.setFlags, ...o.setFlags],
    grantItems: [...c.grantItems, ...o.grantItems],
  );
  return state;
}

void main() {
  late DayChapterModel day2;
  setUpAll(() => day2 = _read(2));

  test('28 sahne (25 eski + 3 paralel); eski kimlikler sırayla korunur; yalnızca d3_s01 bölüm dışı', () {
    expect(day2.scenes.length, 28);
    expect(day2.entrySceneId, 'd2_s01_sisli_bataklik');
    expect(day2.findScene(day2.entrySceneId)!.skipSceneDrain, isTrue);
    const expected = [
      'd2_s01_sisli_bataklik', 'd2_s02_zehirli_su_yollari', 'd2_s03_karantina_isaretleri',
      'd2_s04_kayikci_iskelesi', 'd2_s05_karsi_kiyi_kampi', 'd2_s06_rehber_yuna',
      'd2_s07_muhafiz_pell_barikati', 'd2_s08_curuk_sazlik', 'd2_s09_kacakci_kayigi',
      'd2_s10_kitlik_pazari', 'd2_s11_veba_evi', 'd2_s12_gece_kulubesi', 'd2_s13_son_hat',
      'd2_s14_karantina_kapisi', 'd2_s15_kapi_ardi_avlusu', 'd2_s16_derin_bataklik',
      'd2_s17_batik_sapel_girisi', 'd2_s18_batik_sapel_nefi', 'd2_s19_sapel_mahzeni',
      'd2_s20_sapel_gecesi', 'd2_s21_kul_muridi_pusu', 'd2_s22_pusudan_sonra',
      'd2_s23_kervan_yolu_cikisi', 'd2_s24_kervan_kavsagi_yolu', 'd2_s25_kervan_kavsagi_surlari',
    ];
    // Paralel sahneler (s07b, s14b, s21b) ana sıranın arasında yer alır; çıkarınca eski sıra aynıdır.
    expect([for (final s in day2.scenes) if (!RegExp(r'^d2_s\d{2}b_').hasMatch(s.id)) s.id], expected);
    expect(day2.findScene('d2_s07b_yuna_kestirmesi'), isNotNull);
    expect(day2.findScene('d2_s14b_lagim_gecidi'), isNotNull);
    expect(day2.findScene('d2_s21b_arka_kacis'), isNotNull);
    final missing = <String>{
      for (final s in day2.scenes)
        for (final id in _exits(s))
          if (day2.findScene(id) == null) id,
    };
    expect(missing, {'d3_s01_kervan_kavsagi'});
    expect(_exits(day2.findScene('d2_s13_son_hat')!), {'d2_s14_karantina_kapisi'});
    expect(_exits(day2.findScene('d2_s25_kervan_kavsagi_surlari')!), {'d3_s01_kervan_kavsagi'});
  });

  test('3. Günün beklediği 19 kritik bayrak 2. Günde hâlâ kazanılabilir', () {
    final obtainable = <String>{for (final n in _nodes(day2)) ...n.flags};
    const critical = [
      'defter_okundu', 'dorn_dostu', 'figur_vaadi', 'garrik_kizi_babasini_buldu', 'ilan_yirtildi',
      'ilse_dostu', 'kapi_kendiliginden_acildi', 'kefe_feneri_alindi', 'kul_damgasi_alindi',
      'kule_anahtari_kapagi_acti', 'murit_kemik_parcasi', 'sabe_dostu', 'sepet_kapisindan_girildi',
      'sevra_kardesi_sayfasi_bulundu', 'sur_nobetcisi_kefe', 'temiz_su_matarasi_alindi',
      'vesk_aldatildi', 'vesk_zar_sahte_saniyor', 'yedinci_gun_kapisi',
    ];
    for (final f in critical) {
      expect(obtainable, contains(f), reason: f);
    }
    // 3. Günün okuduğu tüm bayraklar 1. ve 2. Günden (ya da 3. Günün kendisinden) gelebilir.
    final available = <String>{
      ...obtainable,
      for (final n in _nodes(_read(1))) ...n.flags,
      for (final n in _nodes(_read(3))) ...n.flags,
    };
    for (final s in _read(3).scenes) {
      for (final c in s.choices) {
        for (final f in c.requiredFlags) {
          expect(available, contains(f), reason: 'day3 ${s.id}/${c.id}: $f');
        }
      }
    }
    // 2. Günün kendi içinde okuduğu bayraklar da bir yerde set ediliyor.
    final all2 = {...obtainable, for (final n in _nodes(_read(1))) ...n.flags};
    for (final s in day2.scenes) {
      for (final c in s.choices) {
        for (final f in c.requiredFlags) {
          expect(all2, contains(f), reason: '${s.id}/${c.id}: $f');
        }
      }
    }
  });

  test('Anlatı genişledi: her sahnede en az 3 satır, toplam uzunluk eski sürümün (~14K) belirgin üstünde', () {
    final chars = [for (final s in day2.scenes) for (final l in s.dialogue) l.text.length].fold(0, (a, b) => a + b);
    expect(chars, greaterThan(17000));
    for (final s in day2.scenes) {
      expect(s.dialogue.length, greaterThanOrEqualTo(3), reason: s.id);
      for (final l in s.dialogue) {
        expect(l.text.length, lessThan(560), reason: '${s.id}: ${l.text.substring(0, 24)}');
      }
    }
  });

  test('Güvenli (zarsız) seçimler bedava +Can vermez; yalnızca iki ticaret hizmeti Can verir', () {
    final allowed = {'c15_veba_tedavi', 'c23_araba'};
    for (final n in _nodes(day2).where((n) => n.band == 'direct')) {
      if (n.stats.health > 0) {
        expect(allowed, contains(n.choiceId), reason: '${n.sceneId}/${n.choiceId}');
        expect(n.stats.gold, lessThan(0), reason: 'ücretli hizmet olmalı: ${n.choiceId}');
      }
    }
    // Derin Bataklık'taki güvenli geçitler yalnızca geçiş sağlar.
    for (final id in ['c16_yuna_yolu', 'c16_fener']) {
      final c = day2.findScene('d2_s16_derin_bataklik')!.choices.firstWhere((c) => c.id == id);
      expect(c.statChanges.isEmpty, isTrue, reason: id);
    }
    for (final id in ['c08_rehber_yolu', 'c07_damga', 'c14_damga', 'c14_panzehir']) {
      final c = [for (final s in day2.scenes) ...s.choices].firstWhere((c) => c.id == id);
      expect(c.statChanges.health, lessThanOrEqualTo(0), reason: id);
    }
  });

  test('Ticaret yalnızca 2 noktada: S15 Kapı Ardı Avlusu ve S23 Kervancı Sabe', () {
    final purchaseScenes = <String>{
      for (final n in _nodes(day2).where((n) => n.band == 'direct'))
        if (n.stats.gold < 0 &&
            (n.stats.hunger > 0 || n.stats.thirst > 0 || n.stats.health > 0 || n.grants.isNotEmpty))
          n.sceneId,
    };
    expect(purchaseScenes, {'d2_s15_kapi_ardi_avlusu', 'd2_s23_kervan_yolu_cikisi'});
    // Eski dağınık satıcı seçenekleri yok.
    final ids = {for (final s in day2.scenes) for (final c in s.choices) c.id};
    for (final gone in [
      'c04_matara_al', 'c04_et_al', 'c05_corba_al', 'c05_cocuga_ver_altin', 'c10_su_al', 'c10_et_al',
      'c10_sifa_al', 'c10_deri_heybe', 'c13_son_erzak', 'c17_corba', 'c20_corba', 'c24_su'
    ]) {
      expect(ids, isNot(contains(gone)), reason: gone);
    }
    // Anlamlı ekipman ve çanta yükseltmesi ticaret noktalarında.
    final s15 = day2.findScene('d2_s15_kapi_ardi_avlusu')!;
    final g15 = <String>{for (final c in s15.choices) ...c.grantItems};
    expect(g15, containsAll(['deri_heybe', 'deri_yelek', 'su_matarasi', 'kurutulmus_et', 'sifa_merhemi', 'panzehir']));
    final s23 = day2.findScene('d2_s23_kervan_yolu_cikisi')!;
    final g23 = <String>{for (final c in s23.choices) ...c.grantItems};
    expect(g23, containsAll(['demir_kilic', 'su_matarasi', 'kurutulmus_et']));
  });

  test('Zarlı seçimler: yüksek bantlar gerçek ödül verir, felaket bandı ödüllendirmez, metin riski sezdirir', () {
    var dice = 0;
    for (final s in day2.scenes) {
      for (final c in s.choices.where((c) => c.requiresDice)) {
        dice++;
        bool reward(DiceOutcome o) =>
            o.statChanges.gold > 0 ||
            o.statChanges.hunger > 0 ||
            o.statChanges.thirst > 0 ||
            o.statChanges.health > 0 ||
            o.statChanges.fateTokens > 0 ||
            o.grantItems.isNotEmpty ||
            o.setFlags.isNotEmpty;
        expect(reward(c.diceOutcomes![DiceOutcomeTier.success]!), isTrue, reason: '${s.id}/${c.id} 26–33');
        expect(reward(c.diceOutcomes![DiceOutcomeTier.criticalSuccess]!), isTrue, reason: '${s.id}/${c.id} 34–36');
        final lo = c.diceOutcomes![DiceOutcomeTier.criticalFailure]!;
        expect(lo.statChanges.gold <= 0 && lo.statChanges.health <= 0 && lo.grantItems.isEmpty, isTrue,
            reason: '${s.id}/${c.id} 1–6');
        expect(c.text.length, greaterThan(20), reason: '${s.id}/${c.id}');
        if (c.id != 'c10_zar_oyunu') {
          expect(c.diceTag, isNotNull, reason: '${s.id}/${c.id}');
        }
      }
    }
    expect(dice, greaterThanOrEqualTo(35));
  });

  test('Ganimet: en az 6 sahnede 15–30 altın (keşif/çatışma), ekipman/çanta yükseltmesi zar ve keşifle kazanılır', () {
    final goldScenes = <String>{
      for (final n in _nodes(day2).where((n) => n.band != 'direct'))
        if (n.stats.gold >= 15 && n.stats.gold <= 30) n.sceneId,
    };
    expect(goldScenes.length, greaterThanOrEqualTo(6), reason: '$goldScenes');
    // Anahtar noktalar: sazlık enkazı, Batık Şapel, Müritler pususu.
    expect(goldScenes, containsAll([
      'd2_s08_curuk_sazlik', 'd2_s18_batik_sapel_nefi', 'd2_s21_kul_muridi_pusu',
    ]));
    final freeGear = <String, String>{
      for (final n in _nodes(day2).where((n) => n.band != 'direct'))
        for (final g in n.grants)
          if (ItemCatalog.byId(g)?.kind != ItemKind.consumable) g: n.sceneId,
    };
    expect(freeGear.keys, containsAll(['deri_yelek', 'deri_heybe', 'batak_tilsimi', 'murit_hanceri']));
    expect(freeGear.length, greaterThanOrEqualTo(2));
  });

  test('Ganimet akışı S08: kritik bant 20 altın (törpülenmiş) + Deri Yelek verir ve yelek kuşanılır', () {
    final s = _apply(day2, 'd2_s08_curuk_sazlik', 'c08_cuvali_al', DiceOutcomeTier.criticalSuccess);
    expect(s.gold, 70);
    expect(s.equippedIn(EquipSlot.armor)?.id, 'deri_yelek');
    expect(s.damageReductionFor('trap'), 2);
    expect(s.flags, containsAll(['muhafiz_yeleki_alindi', 'karantina_kapisi_notu']));
  });

  test('Ganimet akışı S12: sandığın kritik bandı Deri Heybe verir; çanta 6 slota çıkar', () {
    final s = _apply(day2, 'd2_s12_gece_kulubesi', 'c12_sandik_ara', DiceOutcomeTier.criticalSuccess);
    expect(s.bagTier, BagTier.satchel);
    expect(s.bagSlots, 6);
    expect(s.gold, 66);
  });

  test('Ganimet akışı S18: sunak kritik bandı Bataklık Tılsımı + 25 altın; tılsım survival/stealth bonusu verir', () {
    final s = _apply(day2, 'd2_s18_batik_sapel_nefi', 'c18_sunagi_ara', DiceOutcomeTier.criticalSuccess);
    expect(s.gold, 70);
    expect(s.equippedIn(EquipSlot.charm)?.id, 'batak_tilsimi');
    ItemCatalog.byId('batak_tilsimi')!.tagBonuses.forEach((tag, v) {
      expect(v, greaterThan(0));
    });
    final survivalChoice = day2.findScene('d2_s16_derin_bataklik')!.choices.firstWhere((c) => c.id == 'c16_kendi_yolun');
    final b = DiceBonus.compute(s, survivalChoice);
    expect(b.total, 2);
    expect(b.lines.single.label, 'Bataklık Tılsımı');
    final stealthChoice = day2.findScene('d2_s07_muhafiz_pell_barikati')!.choices.firstWhere((c) => c.id == 'c07_gizlice');
    expect(DiceBonus.compute(s, stealthChoice).total, 1);
  });

  test('Ganimet akışı S21: Müritler pususu kritik bandı 30 altın + Kemik Uçlu Hançer (combat +2) verir', () {
    final s = _apply(day2, 'd2_s21_kul_muridi_pusu', 'c21_savas', DiceOutcomeTier.criticalSuccess);
    expect(s.gold, 73);
    expect(s.equippedIn(EquipSlot.weapon)?.id, 'murit_hanceri');
    final fight = day2.findScene('d2_s21_kul_muridi_pusu')!.choices.firstWhere((c) => c.id == 'c21_savas');
    expect(fight.diceTag, 'combat');
    expect(DiceBonus.compute(s, fight).total, 2);
    expect(s.fateTokens, 4);
  });

  test('Ticaret akışı: Kapı Ardı Avlusu\'nda Deri Yelek ve Deri Heybe satın alınır (altın düşer)', () {
    final s15 = day2.findScene('d2_s15_kapi_ardi_avlusu')!;
    final state = GameState();
    for (final id in ['c15_deri_heybe', 'c15_deri_yelek']) {
      final c = s15.choices.firstWhere((c) => c.id == id);
      expect(state.canSelectChoice(c), isTrue);
      state.transitionToScene(
        day2.findScene(c.nextSceneId!)!,
        statChanges: c.statChanges,
        addFlags: c.setFlags,
        grantItems: c.grantItems,
      );
    }
    expect(state.gold, 50 - 15 - 18);
    expect(state.bagTier, BagTier.satchel);
    expect(state.equippedIn(EquipSlot.armor)?.id, 'deri_yelek');
    // Altın yetmiyorsa seçim kilitli.
    final broke = GameState()..applyStatChanges(const StatChanges(gold: -45));
    expect(broke.canSelectChoice(s15.choices.firstWhere((c) => c.id == 'c15_deri_heybe')), isFalse);
  });

  test('Ticaret akışı: Kervancı Sabe Demir Kılıç satar (combat +3)', () {
    final s23 = day2.findScene('d2_s23_kervan_yolu_cikisi')!;
    final c = s23.choices.firstWhere((c) => c.id == 'c23_demir_kilic');
    expect(c.requiredGold, 22);
    final state = GameState();
    state.transitionToScene(
      day2.findScene(c.nextSceneId!)!,
      statChanges: c.statChanges,
      addFlags: c.setFlags,
      grantItems: c.grantItems,
    );
    expect(state.equippedIn(EquipSlot.weapon)?.id, 'demir_kilic');
    expect(state.gold, 28);
    final fight = day2.findScene('d2_s21_kul_muridi_pusu')!.choices.firstWhere((c) => c.id == 'c21_savas');
    expect(DiceBonus.compute(state, fight).total, 3);
  });

  test('Dorn artık satıcı değil: kaçak yük taşıma, pazarlık ve sandık kurcalama; hâlâ dorn_dostu / temiz_su_matarasi_alindi verir', () {
    final s04 = day2.findScene('d2_s04_kayikci_iskelesi')!;
    final help = s04.choices.firstWhere((c) => c.id == 'c04_yuk_tasi');
    expect(help.statChanges.gold, greaterThan(0));
    expect(help.setFlags, containsAll(['dorn_dostu', 'temiz_su_matarasi_alindi']));
    expect(help.grantItems, ['su_matarasi']);
    expect(s04.choices.where((c) => c.statChanges.gold < 0 && !c.requiresDice), isEmpty);
    expect(s04.choices.firstWhere((c) => c.id == 'c04_sandik_kurcala').diceTag, 'stealth');
  });

  test('Rün Okuyucu seçeneği Batık Şapel\'de hâlâ yetenekle açılır', () {
    final s18 = day2.findScene('d2_s18_batik_sapel_nefi')!;
    final run = s18.choices.firstWhere((c) => c.id == 'c18_run_oku');
    // Gün 2'de yalnızca 1 yetenek puanı vardır: kapı İrfan 1. kademe (Kaderin Nabzı) yeteneğine bağlıdır.
    expect(run.requiredSkills, ['irfan_kaderin_nabzi']);
    expect(run.text, startsWith('Kaderin Nabzı: sunağın'));
  });

  test('Çıkmaz yok ve tüm sahneler erişilebilir', () {
    for (final s in day2.scenes) {
      expect(
        s.choices.any((c) =>
            c.requiredFlags.isEmpty &&
            c.requiredGold == 0 &&
            c.requiredSkills.isEmpty &&
            c.requiredUnlocks.isEmpty),
        isTrue,
        reason: s.id,
      );
    }
    final seen = <String>{};
    final stack = [day2.entrySceneId];
    while (stack.isNotEmpty) {
      final id = stack.removeLast();
      final s = day2.findScene(id);
      if (s == null || !seen.add(id)) continue;
      stack.addAll(_exits(s));
    }
    expect(seen.length, 28);
  });
}
