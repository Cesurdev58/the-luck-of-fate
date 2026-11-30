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

GameState _apply(DayChapterModel ch, String sceneId, String choiceId, DiceOutcomeTier tier, {GameState? into}) {
  final s = ch.findScene(sceneId)!;
  final c = s.choices.firstWhere((c) => c.id == choiceId);
  final o = c.diceOutcomes![tier]!;
  final state = into ?? GameState();
  state.transitionToScene(
    ch.findScene(o.nextSceneId) ?? s,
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

ChoiceModel _choice(DayChapterModel ch, String sceneId, String id) =>
    ch.findScene(sceneId)!.choices.firstWhere((c) => c.id == id);

void main() {
  late DayChapterModel day3;
  setUpAll(() => day3 = _read(3));

  test('30 sahne (25 eski + 5 paralel); eski kimlikler sırayla korunur; yalnızca d4_s01 bölüm dışı', () {
    expect(day3.scenes.length, 30);
    expect(day3.entrySceneId, 'd3_s01_kervan_kavsagi');
    expect(day3.findScene(day3.entrySceneId)!.skipSceneDrain, isTrue);
    const expected = [
      'd3_s01_kervan_kavsagi', 'd3_s02_ilan_duvari', 'd3_s03_altin_meydan', 'd3_s04_bilgi_simsari_orlu',
      'd3_s05_altin_kadeh_hani', 'd3_s06_tilsim_carsisi', 'd3_s07_yeralti_kapisi', 'd3_s08_kader_masasi',
      'd3_s09_kumar_sonrasi_sokak', 'd3_s10_yoldas_adaylari', 'd3_s11_lonca_kethudasi', 'd3_s12_ambar_baskini',
      'd3_s13_mahzen_yolu', 'd3_s14_lonca_mahzeni', 'd3_s15_gizli_arsiv', 'd3_s16_zar_sahipleri_dosyasi',
      'd3_s17_mahzen_tuzagi', 'd3_s18_vaelin_gizli_odasi', 'd3_s19_kul_muritleri_baskini', 'd3_s20_yanan_sokaklar',
      'd3_s21_kanalizasyon_girisi', 'd3_s22_gizli_tunel', 'd3_s23_tunelin_kuru_odasi', 'd3_s24_orman_siniri_yolu',
      'd3_s25_fisilti_korusu_siniri',
    ];
    // Paralel sahneler (s02b, s03b, s14b, s20b, s20c) çıkarılınca eski sıra aynıdır.
    expect([for (final s in day3.scenes) if (!RegExp(r'^d3_s\d{2}[a-z]_').hasMatch(s.id)) s.id], expected);
    for (final id in ['d3_s02b_arka_sokak', 'd3_s14b_yan_gecit', 'd3_s20b_cati_kacisi', 'd3_s20c_tuzak_kacisi']) {
      expect(day3.findScene(id), isNotNull, reason: id);
    }
    final missing = <String>{
      for (final s in day3.scenes)
        for (final id in _exits(s))
          if (day3.findScene(id) == null) id,
    };
    expect(missing, {'d4_s01_fisilti_korusu'});
    expect(_exits(day3.findScene('d3_s13_mahzen_yolu')!), {'d3_s14_lonca_mahzeni', 'd3_s14b_yan_gecit'});
    expect(_exits(day3.findScene('d3_s25_fisilti_korusu_siniri')!), {'d4_s01_fisilti_korusu'});
  });

  test('Yoldaş sistemi bozulmadı: S10 seçimi, yoldaş bayrakları ve kritik anlar (S17, S20, S23, S25)', () {
    final s10 = day3.findScene('d3_s10_yoldas_adaylari')!;
    final flags = <String>{
      for (final c in s10.choices) ...c.setFlags,
      for (final c in s10.choices)
        for (final t in DiceOutcomeTier.values)
          if (c.diceOutcomes?[t] != null) ...c.diceOutcomes![t]!.setFlags,
    };
    expect(flags, containsAll(['yoldas_darya', 'yoldas_pip', 'yoldas_marn', 'yoldas_secildi', 'yoldas_secilmedi', 'yalniz_yolcu']));
    for (final id in [
      'd3_s17_mahzen_tuzagi', 'd3_s20_yanan_sokaklar', 'd3_s23_tunelin_kuru_odasi', 'd3_s25_fisilti_korusu_siniri',
    ]) {
      final s = day3.findScene(id)!;
      for (final f in ['yoldas_darya', 'yoldas_pip', 'yoldas_marn']) {
        expect(s.choices.any((c) => c.requiredFlags.contains(f)), isTrue, reason: '$id / $f');
      }
    }
    // Yoldaşsız yürümek her zaman mümkündür.
    expect(
      s10.choices.any((c) => c.setFlags.contains('yoldas_secilmedi') && c.requiredGold == 0 && c.requiredFlags.isEmpty),
      isTrue,
    );
    // Yoldaş adayları NPC olarak konuşur (S03 Pip, S07 Darya, S08 Marn, S10 hepsi).
    String speakers(String id) => day3.findScene(id)!.dialogue.map((l) => l.speaker ?? '').join('|');
    expect(speakers('d3_s03_altin_meydan'), contains('Pip'));
    expect(speakers('d3_s07_yeralti_kapisi'), contains('Darya'));
    expect(speakers('d3_s08_kader_masasi'), contains('Marn'));
    expect(speakers('d3_s10_yoldas_adaylari'), allOf(contains('Darya'), contains('Pip'), contains('Marn')));
  });

  test('Kritik bayraklar korunur ve S10–S25 bayrak zinciri 4. Güne akmaya devam eder', () {
    final obtainable = <String>{for (final n in _nodes(day3)) ...n.flags};
    const critical = [
      'yoldas_darya', 'yoldas_pip', 'yoldas_marn', 'yoldas_secildi', 'yoldas_secilmedi', 'yalniz_yolcu',
      'darya_ilgi', 'darya_ucretsiz', 'pip_borclu', 'pip_ucretsiz', 'marn_borcu_odendi', 'marn_ucretsiz',
      'lonca_anlasmasi', 'lonca_himayesi', 'lonca_reddedildi', 'vael_murit_baglantisi', 'vael_tunel_haritasi_alindi',
      'murit_defteri_bulundu', 'kul_damgasi_yendi_sehirde', 'zar_sahipleri_okundu', 'yedinci_gun_dosyalarla_eslesti',
      'tunel_kefe_muhru', 'fisilti_tilsimi_alindi', 'mesale_alindi', 'kader_gozu_tilsimi_alindi', 'hancer_alindi',
      'orman_bedeli_yoldas', 'koru_siniri_darya_adi', 'koru_siniri_pip_adi', 'koru_siniri_marn_adi',
      'koru_siniri_kendi_adi', 'dorduncu_gun_yazisi', 'kazik_eridi', 'figur_ormanda_goruldu', 'fisilti_korumasi',
    ];
    for (final f in critical) {
      expect(obtainable, contains(f), reason: f);
    }
    // 3. Günün okuduğu her bayrak 1., 2. ya da 3. Günden gelebilir.
    final available = <String>{
      ...obtainable,
      for (final n in _nodes(_read(1))) ...n.flags,
      for (final n in _nodes(_read(2))) ...n.flags,
    };
    for (final s in day3.scenes) {
      for (final c in s.choices) {
        for (final f in c.requiredFlags) {
          expect(available, contains(f), reason: '${s.id}/${c.id}: $f');
        }
      }
    }
  });

  test('Anlatı genişledi: toplam ~16K → 22K+, her sahnede en az 3 satır, satırlar 4+4 nefesinde', () {
    final chars = [for (final s in day3.scenes) for (final l in s.dialogue) l.text.length].fold(0, (a, b) => a + b);
    expect(chars, greaterThan(21000));
    for (final s in day3.scenes) {
      expect(s.dialogue.length, greaterThanOrEqualTo(3), reason: s.id);
      for (final l in s.dialogue) {
        expect(l.text.length, lessThan(560), reason: '${s.id}: ${l.text.substring(0, 24)}');
      }
    }
    // Sinematik zirve sahneleri belirgin biçimde uzadı.
    for (final id in [
      'd3_s14_lonca_mahzeni', 'd3_s15_gizli_arsiv', 'd3_s16_zar_sahipleri_dosyasi',
      'd3_s19_kul_muritleri_baskini', 'd3_s25_fisilti_korusu_siniri',
    ]) {
      expect(day3.findScene(id)!.dialogue.length, greaterThanOrEqualTo(6), reason: id);
    }
  });

  test('Yoldaş replikleri: yoldaşa bağlı seçenekler kendi sesiyle (tırnaklı replik) yazılmıştır', () {
    var voiced = 0;
    for (final s in day3.scenes) {
      for (final c in s.choices) {
        final companion = c.requiredFlags.any((f) => ['yoldas_darya', 'yoldas_pip', 'yoldas_marn'].contains(f));
        if (companion) {
          voiced++;
          expect(c.text, contains("'"), reason: '${s.id}/${c.id}');
          final who = c.requiredFlags.contains('yoldas_darya')
              ? 'Darya'
              : c.requiredFlags.contains('yoldas_pip')
                  ? 'Pip'
                  : 'Marn';
          expect(c.text, contains(who), reason: '${s.id}/${c.id}');
        }
      }
    }
    expect(voiced, greaterThanOrEqualTo(30));
  });

  test('Güvenli (zarsız) seçimler bedava +Can vermez; yalnızca ücretli han hizmetleri Can verir', () {
    for (final n in _nodes(day3).where((n) => n.band == 'direct')) {
      if (n.stats.health > 0) {
        expect(n.sceneId, 'd3_s05_altin_kadeh_hani', reason: '${n.sceneId}/${n.choiceId}');
        expect(n.stats.gold, lessThan(0), reason: 'ücretli hizmet olmalı: ${n.choiceId}');
      }
    }
    // Eskiden ücretsiz Can veren seçenekler artık Can vermez.
    for (final (sid, cid) in [
      ('d3_s01_kervan_kavsagi', 'c01_sepet_yolu'), ('d3_s09_kumar_sonrasi_sokak', 'c09_pelerin'),
      ('d3_s13_mahzen_yolu', 'c13_darya_on'), ('d3_s14_lonca_mahzeni', 'c14_lonca_muhru'),
      ('d3_s20_yanan_sokaklar', 'c20_pip_catilar'), ('d3_s23_tunelin_kuru_odasi', 'c23_darya'),
      ('d3_s25_fisilti_korusu_siniri', 'c25_tilsim'), ('d3_s05_altin_kadeh_hani', 'c05_ilse_notu'),
    ]) {
      expect(_choice(day3, sid, cid).statChanges.health, lessThanOrEqualTo(0), reason: cid);
    }
    // Ücretli han odası hâlâ Can yeniler.
    final inn = _choice(day3, 'd3_s05_altin_kadeh_hani', 'c05_oda');
    expect(inn.statChanges.gold, -15);
    expect(inn.statChanges.health, greaterThanOrEqualTo(20));
  });

  test('Ticaret yalnızca 3 noktada eşya satar: S06 Zehra, S22 Bram ve S24 Ysolde (diyalogdaki fiyat listesi); erzak satıcıları budandı', () {
    final itemSellers = <String>{
      for (final n in _nodes(day3).where((n) => n.band == 'direct'))
        if (n.stats.gold < 0 && n.grants.isNotEmpty) n.sceneId,
    };
    expect(itemSellers, {'d3_s06_tilsim_carsisi', 'd3_s22_gizli_tunel', 'd3_s24_orman_siniri_yolu'});
    // Yiyecek/içecek karşılığı altın harcayan zarsız seçim yalnızca han (ücretli hizmet).
    final foodPurchases = <String>{
      for (final n in _nodes(day3).where((n) => n.band == 'direct'))
        if (n.stats.gold < 0 && (n.stats.hunger > 0 || n.stats.thirst > 0)) n.sceneId,
    };
    expect(foodPurchases, {'d3_s05_altin_kadeh_hani'});
    final ids = {for (final s in day3.scenes) for (final c in s.choices) c.id};
    for (final gone in [
      'c02_pelerin', 'c02_maske', 'c03_su', 'c03_yemek', 'c03_pazarlik_et', 'c06_demir_kilic', 'c06_deri_yelek',
      'c12_matara', 'c13_erzak', 'c20_matara', 'c23_balik_ye', 'c23_su_ic', 'c24_su', 'c24_ot', 'c24_tilsim',
      'c22_kasif_cantasi',
    ]) {
      expect(ids, isNot(contains(gone)), reason: gone);
    }
  });

  test('Zehra (S06): üst kademe ekipman; 2. Günde alınan Demir Kılıç / Deri Yelek artık satılmaz', () {
    final s06 = day3.findScene('d3_s06_tilsim_carsisi')!;
    final grants = <String>{for (final c in s06.choices) ...c.grantItems};
    expect(grants, containsAll(['celik_kisa_kilic', 'kul_pelerini', 'gumus_tilsim', 'kasif_sirt_cantasi', 'maymuncuk_yadigari']));
    expect(grants, isNot(contains('demir_kilic')));
    expect(grants, isNot(contains('deri_yelek')));
    // Katalog değerleri.
    final celik = ItemCatalog.byId('celik_kisa_kilic')!;
    expect(celik.slot, EquipSlot.weapon);
    expect(celik.tagBonuses[DiceTags.combat], 3);
    expect(celik.damageReduction, 1);
    final kul = ItemCatalog.byId('kul_pelerini')!;
    expect(kul.slot, EquipSlot.armor);
    expect(kul.tagBonuses, {DiceTags.stealth: 2, DiceTags.social: 1});
    final gumus = ItemCatalog.byId('gumus_tilsim')!;
    expect(gumus.slot, EquipSlot.charm);
    expect(gumus.tagBonuses, {DiceTags.lore: 2});
    expect(ItemCatalog.byId('kasif_sirt_cantasi')!.bagTier, 3);
    // Bram (S22) erzak satar; çanta artık Zehra'da.
    final g22 = <String>{
      for (final c in day3.findScene('d3_s22_gizli_tunel')!.choices.where((c) => !c.requiresDice)) ...c.grantItems,
    };
    expect(g22, {'su_matarasi', 'kurutulmus_et', 'panzehir'});
  });

  test('Ticaret akışı: Zehra\'dan Çelik Kısa Kılıç + Kül Pelerini alınır; yoldaşla bonus toplanır', () {
    final s06 = day3.findScene('d3_s06_tilsim_carsisi')!;
    final state = GameState()
      ..applyStatChanges(const StatChanges(gold: 40))
      ..addFlags(['yoldas_darya']);
    for (final id in ['c06_celik_kilic', 'c06_kul_pelerini']) {
      final c = s06.choices.firstWhere((c) => c.id == id);
      expect(state.canSelectChoice(c), isTrue, reason: id);
      state.transitionToScene(
        day3.findScene(c.nextSceneId!)!,
        statChanges: c.statChanges,
        addFlags: c.setFlags,
        grantItems: c.grantItems,
      );
    }
    expect(state.gold, 90 - 48 - 38);
    expect(state.equippedIn(EquipSlot.weapon)?.id, 'celik_kisa_kilic');
    expect(state.equippedIn(EquipSlot.armor)?.id, 'kul_pelerini');
    // Darya (+2) + Çelik Kısa Kılıç (+3) = +5 ham; +4 tavanına kırpılır.
    final fight = _choice(day3, 'd3_s17_mahzen_tuzagi', 'c17_muhafizlara_saldir');
    expect(DiceBonus.compute(state, fight).rawTotal, 5);
    expect(DiceBonus.compute(state, fight).total, DiceBonus.maxTotalBonus);
    // Çelik Kısa Kılıç çatışma hasarını 1 azaltır.
    expect(state.mitigate(const StatChanges(health: -10), 'combat').health, -9);
    // Kül Pelerini: stealth +2 ve social +1.
    expect(DiceBonus.compute(state, _choice(day3, 'd3_s12_ambar_baskini', 'c12_gizlice')).total, 2);
    expect(DiceBonus.compute(state, _choice(day3, 'd3_s18_vaelin_gizli_odasi', 'c18_vael_ikna')).total, 1);
    // Altın yetmiyorsa kilitli.
    final poor = GameState()..applyStatChanges(const StatChanges(gold: -45));
    expect(poor.canSelectChoice(s06.choices.firstWhere((c) => c.id == 'c06_celik_kilic')), isFalse);
  });

  test('Zarlı seçimler: yüksek bantlar gerçek ödül verir, felaket bandı ödüllendirmez, metin riski sezdirir', () {
    var dice = 0;
    for (final s in day3.scenes) {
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
        final gamble = (c.id ?? '').startsWith('c08_');
        if (!gamble) {
          expect(c.diceTag, isNotNull, reason: '${s.id}/${c.id}');
        }
      }
    }
    expect(dice, greaterThanOrEqualTo(33));
  });

  test('Ganimet: keşif, mahzen, ambar, baskın, tünel sahnelerinde 20–40 altın (kumar hariç, en az 6 sahne)', () {
    final goldScenes = <String>{
      for (final n in _nodes(day3).where((n) => n.band != 'direct' && n.sceneId != 'd3_s08_kader_masasi'))
        if (n.stats.gold >= 20 && n.stats.gold <= 40) n.sceneId,
    };
    expect(goldScenes.length, greaterThanOrEqualTo(6), reason: '$goldScenes');
    expect(goldScenes, containsAll([
      'd3_s12_ambar_baskini', 'd3_s14_lonca_mahzeni', 'd3_s17_mahzen_tuzagi',
      'd3_s19_kul_muritleri_baskini', 'd3_s22_gizli_tunel',
    ]));
    final freeGear = <String, String>{
      for (final n in _nodes(day3).where((n) => n.band != 'direct'))
        for (final g in n.grants)
          if (ItemCatalog.byId(g)?.kind != ItemKind.consumable) g: n.sceneId,
    };
    expect(freeGear.keys, containsAll(['kul_pelerini', 'gumus_tilsim', 'celik_kisa_kilic', 'kasif_sirt_cantasi']));
    expect(freeGear.length, greaterThanOrEqualTo(2));
  });

  test('Ganimet akışı S12: ambar baskını kritik bandı 35 altın + Kül Pelerini; stealth/social bonusu', () {
    final s = _apply(day3, 'd3_s12_ambar_baskini', 'c12_gizlice', DiceOutcomeTier.criticalSuccess);
    expect(s.gold, 77);
    expect(s.equippedIn(EquipSlot.armor)?.id, 'kul_pelerini');
    expect(DiceBonus.compute(s, _choice(day3, 'd3_s13_mahzen_yolu', 'c13_gizli_gecit')).total, 2);
    expect(s.flags, contains('murit_defteri_bulundu'));
  });

  test('Ganimet akışı S16: arşivin kritik bandı Gümüş Tılsım verir (lore +2) ve yoldaş Marn ile +4', () {
    final s = GameState()..addFlags(['yoldas_marn']);
    _apply(day3, 'd3_s16_zar_sahipleri_dosyasi', 'c16_dosyalari_oku', DiceOutcomeTier.criticalSuccess, into: s);
    expect(s.equippedIn(EquipSlot.charm)?.id, 'gumus_tilsim');
    final read = _choice(day3, 'd3_s16_zar_sahipleri_dosyasi', 'c16_dosyalari_oku');
    expect(DiceBonus.compute(s, read).total, 4);
  });

  test('Ganimet akışı S17: muhafız savaşının kritik bandı 35 altın + Çelik Kısa Kılıç', () {
    final s = _apply(day3, 'd3_s17_mahzen_tuzagi', 'c17_muhafizlara_saldir', DiceOutcomeTier.criticalSuccess);
    expect(s.gold, 77);
    expect(s.equippedIn(EquipSlot.weapon)?.id, 'celik_kisa_kilic');
    expect(s.fateTokens, 4);
  });

  test('Ganimet akışı S22: tünel sandığının kritik bandı 40 altın + Kaşif Sırt Çantası (çanta 9 slot)', () {
    final s = _apply(day3, 'd3_s22_gizli_tunel', 'c22_tunel_sandik', DiceOutcomeTier.criticalSuccess);
    expect(s.gold, 81);
    expect(s.bagTier, BagTier.explorer);
    expect(s.bagSlots, 9);
  });

  test('Altın Meydan: hamallık (zar) satıcıların yerini aldı; Pip ile sahneyi paylaşır', () {
    final c = _choice(day3, 'd3_s03b_meydan_isleri', 'c03_hamallik');
    expect(c.diceTag, 'survival');
    expect(c.diceOutcomes![DiceOutcomeTier.criticalSuccess]!.statChanges.gold, 19);
    expect(c.diceOutcomes![DiceOutcomeTier.criticalFailure]!.statChanges.gold, lessThanOrEqualTo(0));
    expect(day3.findScene('d3_s03_altin_meydan')!.characterId, 'yoldas_pip');
  });

  test('Ysolde: diyalogdaki fiyat listesi satın alma seçenekleri olarak vardır; şifa otu zarı tılsımı bedelsiz verebilir', () {
    final s24 = day3.findScene('d3_s24_orman_siniri_yolu')!;
    final buys = s24.choices.where((c) => !c.requiresDice && c.statChanges.gold < 0).toList();
    expect({for (final c in buys) c.id}, {'c24_su_al', 'c24_merhem_al', 'c24_tilsim_al'});
    expect({for (final c in buys) -c.statChanges.gold}, {10, 12, 15});
    final pazarlik = s24.choices.firstWhere((c) => c.id == 'c24_pazarlik');
    expect(pazarlik.requiredGold, 12);
    expect(pazarlik.diceOutcomes![DiceOutcomeTier.neutral]!.statChanges.gold, -20);
    expect(pazarlik.diceOutcomes![DiceOutcomeTier.success]!.statChanges.gold, -12);
    final gather = s24.choices.firstWhere((c) => c.id == 'c24_ot_topla');
    expect(gather.diceTag, 'survival');
    expect(gather.diceOutcomes![DiceOutcomeTier.criticalSuccess]!.setFlags, contains('fisilti_tilsimi_alindi'));
    final s = _apply(day3, 'd3_s24_orman_siniri_yolu', 'c24_ot_topla', DiceOutcomeTier.criticalSuccess);
    expect(s.equippedIn(EquipSlot.charm)?.id, 'fisilti_tilsimi');
    expect(s.gold, 50);
  });

  test('Maymuncuk ve Rün Okuyucu özel seçenekleri korunur', () {
    expect(_choice(day3, 'd3_s14_lonca_mahzeni', 'c14_maymuncuk').requiredUnlocks, ['lockpick']);
    expect(_choice(day3, 'd3_s16_zar_sahipleri_dosyasi', 'c16_run_oku').requiredSkills, ['irfan_run_okuyucu']);
    expect(_choice(day3, 'd3_s25_fisilti_korusu_siniri', 'c25_run_oku').requiredSkills, ['irfan_run_okuyucu']);
  });

  test('Çıkmaz yok ve tüm sahneler erişilebilir', () {
    for (final s in day3.scenes) {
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
    final stack = [day3.entrySceneId];
    while (stack.isNotEmpty) {
      final id = stack.removeLast();
      final s = day3.findScene(id);
      if (s == null || !seen.add(id)) continue;
      stack.addAll(_exits(s));
    }
    expect(seen.length, 30);
  });
}
