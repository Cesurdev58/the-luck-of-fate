import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

DayChapterModel _read(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
    );

/// Bir seçimin tüm düğümleri (zarsız seçim ya da 5 zar bandı) için ortak görünüm.
class _Node {
  _Node(this.sceneId, this.choiceId, this.band, this.stats, this.flags, this.grants);

  final String sceneId;
  final String choiceId;
  final String band;
  final StatChanges stats;
  final List<String> flags;
  final List<String> grants;

  bool get hasReward =>
      stats.gold > 0 ||
      stats.hunger > 0 ||
      stats.thirst > 0 ||
      stats.health > 0 ||
      stats.fateTokens > 0 ||
      grants.isNotEmpty ||
      flags.isNotEmpty;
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

void main() {
  late DayChapterModel day1;
  setUpAll(() => day1 = _read(1));

  test('31 sahne (27 eski + 3 paralel + v3 d1_s06b); eski kimlikler birebir korunur; d2_s01 tek bölüm dışı hedef', () {
    expect(day1.scenes.length, 31); // v3: +d1_s06b_han_esigi (pazarlık 1–6 varyantı)
    expect(day1.entrySceneId, 'd1_s01_kan_ter_uyanis');
    const expected = [
      'd1_s01_kan_ter_uyanis', 'd1_s02_kulube_esigi', 'd1_s03_isaretli_sokak', 'd1_s04_kuyu_basi',
      'd1_s05_yanik_saban_hani', 'd1_s06_hanci_borganin_anlattiklari', 'd1_s06b_han_esigi', 'd1_s07_yasli_hald',
      'd1_s08_terazi_tasinin_hikayesi', 'd1_s09_mezar_arabasi', 'd1_s10_terk_degirmen', 'd1_s10b_arka_patika',
      'd1_s11_sis_yolu_kuyrugu', 'd1_s12_kopru_karakolu', 'd1_s13_ilk_bedel', 'd1_s14_sinir_karakolu',
      'd1_s15_varn_minnet', 'd1_s15_varn_soguk', 'd1_s15_varn_yarim', 'd1_s16_kopru_gecisi',
      'd1_s17_kul_ovasi', 'd1_s18_kervan_enkazi', 'd1_s19_gece_basiyor', 'd1_s20_uzaktaki_ates',
      'd1_s21_rahibe_sevra', 'd1_s22_otuz_alti_yuz', 'd1_s23_ates_basinda_ruya',
      'd1_s24_sisli_bataklik_yolu', 'd1_s24a_gizli_patika', 'd1_s24b_kervan_yolu',
      'd1_s25_terk_edilmis_gozcu_kulesi',
    ];
    expect([for (final s in day1.scenes) s.id], expected);
    final s25 = day1.findScene('d1_s25_terk_edilmis_gozcu_kulesi')!;
    final exits = <String>{
      for (final c in s25.choices) ...[
        if (c.nextSceneId != null) c.nextSceneId!,
        for (final t in DiceOutcomeTier.values)
          if (c.diceOutcomes?[t] != null) c.diceOutcomes![t]!.nextSceneId,
      ],
    };
    expect(exits, {'d2_s01_sisli_bataklik'});
  });

  test('2–3. Günün beklediği 19 kritik bayrak 1. Günde hâlâ kazanılabilir', () {
    final obtainable = <String>{for (final n in _nodes(day1)) ...n.flags};
    const critical = [
      'batak_pinari_bulundu', 'borga_kemik_zar_ipucu', 'garrik_kurtuldu', 'garrik_oldu',
      'garrik_sakat', 'garrik_surgun', 'kaptan_varn_sarsildi', 'karantina_damgasi_alindi',
      'kervan_hazinesi_bulundu', 'kule_gunlugu_bulundu', 'kule_maskesi_bulundu',
      'mavi_fener_izlendi', 'nobetci_minneti', 'oss_a_yardim_edildi',
      'otuz_altinci_yolcu_goruldu', 'sevra_hikayesini_dinledi', 'sevra_ile_tanisildi',
      'sevra_kiz_kardesi_otuz_altinci', 'tespih_parcasi_alindi',
    ];
    for (final f in critical) {
      expect(obtainable, contains(f), reason: f);
    }
    // 2. ve 3. Günün okuduğu hiçbir bayrak kaybolmamış olmalı (önceki günlerden gelenler dahil).
    final available = <String>{...obtainable};
    for (final d in [2, 3]) {
      final ch = _read(d);
      available.addAll({for (final n in _nodes(ch)) ...n.flags});
      for (final s in ch.scenes) {
        for (final c in s.choices) {
          for (final f in c.requiredFlags) {
            expect(available, contains(f), reason: 'day$d ${s.id}/${c.id}: $f');
          }
        }
      }
    }
  });

  test('Anlatı zenginleşti: her sahnede en az 3 satır, toplamda belirgin biçimde daha uzun', () {
    final chars = [for (final s in day1.scenes) for (final l in s.dialogue) l.text.length].fold(0, (a, b) => a + b);
    expect(chars, greaterThan(16000)); // eski sürüm ~13.3K
    for (final s in day1.scenes) {
      expect(s.dialogue.length, greaterThanOrEqualTo(3), reason: s.id);
    }
    // Uzun pasajlar nefes yerlerinden bölünmüş: tek satır aşırı uzamaz.
    for (final s in day1.scenes) {
      for (final l in s.dialogue) {
        expect(l.text.length, lessThan(520), reason: '${s.id}: ${l.text.substring(0, 30)}');
      }
    }
  });

  test('Güvenli (zarsız) seçimler bedava +Can vermez', () {
    for (final n in _nodes(day1).where((n) => n.band == 'direct')) {
      expect(n.stats.health, lessThanOrEqualTo(0), reason: '${n.sceneId}/${n.choiceId}');
    }
  });

  test('Dolgu satıcılar budandı: yalnızca Borga\'nın çorbası ve Varn\'ın geçiş harcı erzak satar', () {
    final buys = <String>{
      for (final n in _nodes(day1).where((n) => n.band == 'direct'))
        if (n.stats.gold < 0 && (n.stats.hunger > 0 || n.stats.thirst > 0)) n.choiceId,
    };
    expect(buys, {'c5_corba_al', 'c15b_harc_ode'});
    // Eski dolgu seçenekleri yok.
    final ids = {for (final s in day1.scenes) for (final c in s.choices) c.id};
    expect(ids, isNot(contains('c4_fici_suyu')));
    expect(ids, isNot(contains('c6_suluk_doldur')));
    expect(ids, isNot(contains('c10_dinlen')));
  });

  test('Zarlı seçimler: yüksek bantlar (26–33, 34–36) gerçek ödül verir; kritik bant en iyisidir', () {
    var dice = 0;
    for (final s in day1.scenes) {
      for (final c in s.choices.where((c) => c.requiresDice)) {
        dice++;
        final hi = c.diceOutcomes![DiceOutcomeTier.success]!;
        final crit = c.diceOutcomes![DiceOutcomeTier.criticalSuccess]!;
        final lo = c.diceOutcomes![DiceOutcomeTier.criticalFailure]!;
        bool reward(DiceOutcome o) =>
            o.statChanges.gold > 0 ||
            o.statChanges.hunger > 0 ||
            o.statChanges.thirst > 0 ||
            o.statChanges.health > 0 ||
            o.statChanges.fateTokens > 0 ||
            o.grantItems.isNotEmpty ||
            o.setFlags.isNotEmpty;
        expect(reward(hi), isTrue, reason: '${s.id}/${c.id} 26–33');
        expect(reward(crit), isTrue, reason: '${s.id}/${c.id} 34–36');
        // Felaket bandı ödüllendirmez.
        expect(
          lo.statChanges.gold <= 0 && lo.statChanges.health <= 0 && lo.grantItems.isEmpty,
          isTrue,
          reason: '${s.id}/${c.id} 1–6',
        );
        // Seçenek metni riski ve/veya ödülü sezdirir (tek cümlelik düz komut değildir).
        if (c.id != 'c12_zari_at' || true) {
          expect(c.text.length, greaterThan(20), reason: '${s.id}/${c.id}');
        }
      }
    }
    expect(dice, greaterThanOrEqualTo(20));
  });

  test('Ganimet: en az 4 farklı sahnede 10–25 altın ve en az 2 sahnede ücretsiz ekipman/tüketilebilir', () {
    final goldScenes = <String>{
      for (final n in _nodes(day1))
        if (n.stats.gold >= 10 && n.stats.gold <= 25) n.sceneId,
    };
    expect(goldScenes.length, greaterThanOrEqualTo(4), reason: '$goldScenes');
    final grantScenes = <String>{
      for (final n in _nodes(day1))
        if (n.grants.isNotEmpty) n.sceneId,
    };
    expect(grantScenes.length, greaterThanOrEqualTo(2), reason: '$grantScenes');
    final grants = <String>{for (final n in _nodes(day1)) ...n.grants};
    // Başlangıç ekipmanı ve tüketilebilirler birlikte bulunur.
    expect(grants, containsAll(['pasli_hancer', 'yirtik_pelerin']));
    expect(grants.any((g) => ItemCatalog.byId(g)?.kind == ItemKind.consumable), isTrue);
    for (final g in grants) {
      expect(ItemCatalog.byId(g), isNotNull, reason: g);
    }
  });

  test('Çatışma zarı eklendi: değirmendeki dezertör (combat) ve ödülü', () {
    final mill = day1.findScene('d1_s10_terk_degirmen')!;
    final fight = mill.choices.firstWhere((c) => c.id == 'c10_haydut_yuzles');
    expect(fight.diceTag, 'combat');
    expect(fight.diceOutcomes![DiceOutcomeTier.criticalSuccess]!.statChanges.gold, 25);
    expect(fight.diceOutcomes![DiceOutcomeTier.criticalSuccess]!.grantItems, ['pasli_hancer']);
    expect(fight.diceOutcomes![DiceOutcomeTier.criticalFailure]!.statChanges.health, lessThan(-10));
  });

  test('Gerçek akış: kulübe zulası altın + Paslı Hançer verir ve hançer otomatik kuşanılır', () {
    final s02 = day1.findScene('d1_s02_kulube_esigi')!;
    final search = s02.choices.firstWhere((c) => c.id == 'c2_kulubeyi_ara');
    final crit = search.diceOutcomes![DiceOutcomeTier.criticalSuccess]!;
    final state = GameState();
    state.transitionToScene(
      day1.findScene(crit.nextSceneId)!,
      statChanges: crit.statChanges,
      addFlags: crit.setFlags,
      grantItems: crit.grantItems,
    );
    expect(state.gold, 65);
    expect(state.equippedIn(EquipSlot.weapon)?.id, 'pasli_hancer');
    expect(state.flags, contains('kulube_gizli_zulasi'));
    // 26–33: Yırtık Pelerin zırh slotuna girer.
    final mid = search.diceOutcomes![DiceOutcomeTier.success]!;
    final s2 = GameState()
      ..transitionToScene(day1.findScene(mid.nextSceneId)!, statChanges: mid.statChanges, grantItems: mid.grantItems);
    expect(s2.equippedIn(EquipSlot.armor)?.id, 'yirtik_pelerin');
  });

  test('Sevra\'nın ikramı çantaya Panzehir ekler; Oss\'a yardım Şifa Merhemi verir', () {
    final sevra = day1.findScene('d1_s21_rahibe_sevra')!.choices.firstWhere((c) => c.id == 'c21_guvec_ye');
    expect(sevra.grantItems, ['panzehir']);
    final state = GameState();
    state.transitionToScene(
      day1.findScene(sevra.nextSceneId!)!,
      statChanges: sevra.statChanges,
      addFlags: sevra.setFlags,
      grantItems: sevra.grantItems,
    );
    expect(state.bagItems.map((i) => i.id), contains('panzehir'));
    final oss = day1.findScene('d1_s09_mezar_arabasi')!.choices.firstWhere((c) => c.id == 'c9_oss_a_yardim');
    expect(oss.grantItems, ['sifa_merhemi']);
    expect(oss.statChanges.gold, 12);
  });

  test('Tüm zarlı seçimler etiketlidir (şans oyunu yok) ve en az 16 etiketli zar vardır', () {
    var tagged = 0;
    for (final s in day1.scenes) {
      for (final c in s.choices.where((c) => c.requiresDice)) {
        expect(c.diceTag, isNotNull, reason: '${s.id}/${c.id}');
        expect(DiceTags.all, contains(c.diceTag));
        tagged++;
      }
    }
    expect(tagged, greaterThanOrEqualTo(16));
  });

  test('Mantıksız bedava ödül yok: serbest yürüyüş seçimleri stat vermez', () {
    for (final id in ['c17_yola_devam', 'c18_yazi_incele', 'c10_yola_devam', 'c13_zari_kilifla', 'c4_susuzluga_katlan']) {
      final c = [for (final s in day1.scenes) ...s.choices].firstWhere((c) => c.id == id);
      expect(c.statChanges.isEmpty, isTrue, reason: id);
    }
    final slow = [for (final s in day1.scenes) ...s.choices].firstWhere((c) => c.id == 'c24_yoldan_gitme');
    expect(slow.statChanges.hunger, lessThanOrEqualTo(0));
    expect(slow.statChanges.thirst, lessThanOrEqualTo(0));
  });
}
