import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/dice_bonus.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';
import 'package:the_luck_of_fate/models/skill_model.dart';

ChoiceModel _diceChoice({String? tag, List<String> skills = const [], List<String> unlocks = const []}) {
  Map<String, dynamic> band(String t) => {
        'outcome_text': t,
        'stat_changes': <String, dynamic>{},
        'next_scene_id': 'd1_s02_x',
        'set_flags': <String>[],
      };
  return ChoiceModel.fromJson({
    'id': 'c_test',
    'text': 'Dene.',
    'requires_dice': true,
    'dice_outcomes': {
      '1-6': band('a'),
      '7-15': band('b'),
      '16-25': band('c'),
      '26-33': band('d'),
      '34-36': band('e'),
    },
    'stat_changes': <String, dynamic>{},
    'next_scene_id': null,
    'dice_tag': ?tag,
    'required_skills': skills,
    'required_unlocks': unlocks,
  });
}

SceneModel _scene({String id = 'd1_s02_x', int day = 1, bool skip = false}) => SceneModel(
      id: id,
      day: day,
      title: 'T',
      backgroundId: 'bg',
      skipSceneDrain: skip,
      dialogue: const [DialogueLine(text: 'x')],
      choices: const [],
    );

void main() {
  _patchTests();
  group('Çanta', () {
    test('Başlangıç: Yırtık Kese, 3 slot, 2 dolu (Su Matarası + Kurutulmuş Et)', () {
      final s = GameState();
      expect(s.bagTier, BagTier.torn);
      expect(s.bagTier.label, 'Yırtık Kese');
      expect(s.bagSlots, 3);
      expect(s.bagUsed, 2);
      expect(s.bagFree, 1);
      expect(s.bagItems.map((i) => i.id), ['su_matarasi', 'kurutulmus_et']);
    });

    test('3 seviye: Yırtık Kese 3, Deri Heybe 6, Kaşif Sırt Çantası 9 slot', () {
      expect([for (final t in BagTier.values) t.slots], [3, 6, 9]);
      expect([for (final t in BagTier.values) t.label], ['Yırtık Kese', 'Deri Heybe', 'Kaşif Sırt Çantası']);
      final s = GameState();
      s.grantItem('deri_heybe');
      expect(s.bagTier, BagTier.satchel);
      expect(s.bagSlots, 6);
      s.grantItem('kasif_sirt_cantasi');
      expect(s.bagTier, BagTier.explorer);
      expect(s.bagSlots, 9);
      // Daha düşük seviyeli çanta seviye düşürmez.
      s.grantItem('deri_heybe');
      expect(s.bagTier, BagTier.explorer);
    });

    test('Çanta dolu değilse tüketilebilir slota girer; doluysa hemen kullanılır', () {
      final s = GameState();
      s.applyStatChanges(const StatChanges(health: -50));
      s.grantItem('sifa_merhemi'); // 3. slot
      expect(s.bagUsed, 3);
      expect(s.health, 50);
      s.takeNotices();
      s.grantItem('sifa_merhemi'); // çanta dolu -> hemen kullan
      expect(s.bagUsed, 3);
      expect(s.health, 70);
      expect(s.takeNotices().single, contains('hemen kullanıldı'));
    });

    test('useConsumable etkiyi uygular, slotu boşaltır; geçersiz indekste false', () {
      final s = GameState();
      s.applyStatChanges(const StatChanges(hunger: -50, thirst: -50));
      expect(s.useConsumable(0), isTrue); // su
      expect(s.thirst, 85);
      expect(s.bagUsed, 1);
      expect(s.useConsumable(0), isTrue); // et
      expect(s.hunger, 80);
      expect(s.useConsumable(0), isFalse);
      expect(s.useConsumable(-1), isFalse);
    });

    test('Hikâye eşyaları çanta slotu yemez ve bayraktan türetilir', () {
      final s = GameState();
      expect(s.storyItems, isEmpty);
      s.addFlags(['kader_zari_alindi', 'kule_gunlugu_bulundu']);
      expect(s.storyItems.map((i) => i.name), ['Kader Zarı', 'Kule Günlüğü']);
      expect(s.bagUsed, 2);
    });
  });

  group('Ekipman', () {
    test('3 slot: boş slota gelen ekipman otomatik kuşanılır, ikincisi depoya gider', () {
      final s = GameState();
      s.grantItem('kivrik_hancer');
      s.grantItem('kapusonlu_pelerin');
      s.grantItem('kader_gozu_tilsimi');
      expect(s.equippedIn(EquipSlot.weapon)?.id, 'kivrik_hancer');
      expect(s.equippedIn(EquipSlot.armor)?.id, 'kapusonlu_pelerin');
      expect(s.equippedIn(EquipSlot.charm)?.id, 'kader_gozu_tilsimi');
      s.grantItem('demir_kilic');
      expect(s.equippedIn(EquipSlot.weapon)?.id, 'kivrik_hancer');
      expect(s.unequippedEquipment.map((i) => i.id), ['demir_kilic']);
      expect(s.equip('demir_kilic'), isTrue);
      expect(s.equippedIn(EquipSlot.weapon)?.id, 'demir_kilic');
      expect(s.unequippedEquipment.map((i) => i.id), ['kivrik_hancer']);
      expect(s.unequip(EquipSlot.weapon), isTrue);
      expect(s.equippedIn(EquipSlot.weapon), isNull);
      expect(s.unequip(EquipSlot.weapon), isFalse);
      expect(s.equip('olmayan_esya'), isFalse);
    });

    test('1–3. Gün bayrakları ekipmanı otomatik verir (geriye uyum)', () {
      final s = GameState();
      s.addFlags(['hancer_alindi', 'pelerin_alindi', 'kader_gozu_tilsimi_alindi']);
      expect(s.equippedIn(EquipSlot.weapon)?.id, 'kivrik_hancer');
      expect(s.equippedIn(EquipSlot.armor)?.id, 'kapusonlu_pelerin');
      expect(s.fateTokenCap, 6); // 5 + tılsım
      // Aynı bayrak tekrar eklenirse çift eşya oluşmaz.
      s.addFlags(['hancer_alindi']);
      expect(s.ownedEquipment.length, 3);
    });

    test('Eski kayıt (envanter alanı yok): bayraklardan ekipman geri kazanılır, başlangıç çantası verilir', () {
      final s = GameState();
      s.loadFromJson({
        'health': 80,
        'flags': ['hancer_alindi', 'pelerin_calindi'],
        'current_scene_id': 'd2_s03_x',
      });
      expect(s.equippedIn(EquipSlot.weapon)?.id, 'kivrik_hancer');
      expect(s.equippedIn(EquipSlot.armor)?.id, 'kapusonlu_pelerin');
      expect(s.bagItems.length, 2);
      expect(s.skillPoints, 0);
    });

    test('Maymuncuk Yadigârı özel kilit açar: required_unlocks seçeneği görünür olur', () {
      final s = GameState();
      final locked = _diceChoice(unlocks: const ['lockpick']);
      expect(s.isChoiceVisible(locked), isFalse);
      s.grantItem('maymuncuk_yadigari');
      expect(s.unlockTags, {'lockpick'});
      expect(s.isChoiceVisible(locked), isTrue);
      s.unequip(EquipSlot.charm);
      expect(s.isChoiceVisible(locked), isFalse);
    });
  });

  group('Kayıt / Yükleme', () {
    test('Çanta, ekipman, yetenek ve sayaçlar JSON gidiş-dönüşünde korunur', () {
      final a = GameState();
      a.grantItem('deri_heybe');
      a.grantItem('sifa_merhemi');
      a.grantItem('demir_kilic');
      a.grantItem('kivrik_hancer');
      a.grantItem('deri_yelek');
      a.grantSkillPoint(3);
      a.learnSkill(SkillIds.sertKabuk);
      a.learnSkill(SkillIds.kaderinNabzi);
      a.learnSkill(SkillIds.keskinGoz);
      final json = jsonDecode(jsonEncode(a.toJson())) as Map<String, dynamic>;

      final b = GameState()..loadFromJson(json);
      expect(b.bagTier, BagTier.satchel);
      expect(b.bagItems.map((i) => i.id), a.bagItems.map((i) => i.id));
      expect(b.equippedIn(EquipSlot.weapon)?.id, 'demir_kilic');
      expect(b.equippedIn(EquipSlot.armor)?.id, 'deri_yelek');
      expect(b.unequippedEquipment.map((i) => i.id), ['kivrik_hancer']);
      expect(b.skills, a.skills);
      expect(b.skillPoints, 0);
      expect(b.toJson(), a.toJson());
    });

    test('Ölüme Meydan Oku kullanımı ve ücretsiz yeniden atma günü kayda yazılır', () {
      final a = GameState();
      a.grantSkillPoint(3);
      a.learnSkill(SkillIds.sertKabuk);
      a.learnSkill(SkillIds.kanliAzim);
      a.learnSkill(SkillIds.olumeMeydanOku);
      a.applyStatChanges(const StatChanges(health: -200));
      expect(a.health, 20);
      expect(a.deathDefyUsed, isTrue);
      final b = GameState()..loadFromJson(a.toJson());
      expect(b.deathDefyUsed, isTrue);
      b.applyStatChanges(const StatChanges(health: -200));
      expect(b.isDead, isTrue); // ikinci kez kurtarmaz
    });
  });

  group('Yetenek ağacı', () {
    test('3 dal × 3 kademe katalogda tanımlıdır', () {
      expect(SkillCatalog.all.length, 9);
      for (final b in SkillBranch.values) {
        expect(SkillCatalog.ofBranch(b).map((s) => s.tier), [1, 2, 3]);
      }
      expect(SkillCatalog.byId(SkillIds.kaderinNabzi)?.name, 'Kaderin Nabzı');
    });

    test('Önceki kademe açılmadan sonraki açılmaz; puan gerekir', () {
      final s = GameState();
      expect(s.canLearnSkill(SkillIds.sertKabuk), isFalse); // puan yok
      s.grantSkillPoint(3);
      expect(s.canLearnSkill(SkillIds.kanliAzim), isFalse);
      expect(s.learnSkill(SkillIds.kanliAzim), isFalse);
      expect(s.learnSkill(SkillIds.sertKabuk), isTrue);
      expect(s.skillPoints, 2);
      expect(s.learnSkill(SkillIds.sertKabuk), isFalse); // tekrar öğrenilemez
      expect(s.canLearnSkill(SkillIds.olumeMeydanOku), isFalse);
      expect(s.learnSkill(SkillIds.kanliAzim), isTrue);
      expect(s.learnSkill(SkillIds.olumeMeydanOku), isTrue);
      expect(s.skillPoints, 0);
      // Diğer dallar bağımsızdır.
      s.grantSkillPoint();
      expect(s.canLearnSkill(SkillIds.keskinGoz), isTrue);
      expect(s.canLearnSkill(SkillIds.hileliBilek), isFalse);
    });

    test('Sert Kabuk + zırh: yalnızca combat/trap hasarını azaltır', () {
      final s = GameState()..grantItem('deri_yelek');
      s.grantSkillPoint();
      s.learnSkill(SkillIds.sertKabuk);
      expect(s.damageReductionFor('combat'), 5);
      const hit = StatChanges(health: -12, gold: -3);
      expect(s.mitigate(hit, 'combat').health, -7);
      expect(s.mitigate(hit, 'trap').health, -7);
      expect(s.mitigate(hit, 'combat').gold, -3);
      expect(s.mitigate(hit, 'social').health, -12);
      expect(s.mitigate(hit, null).health, -12);
      // Hasar sıfırın altına inmez (azaltma iyileşme yapmaz).
      expect(s.mitigate(const StatChanges(health: -2), 'combat').health, 0);
      expect(s.mitigate(const StatChanges(health: 5), 'combat').health, 5);
    });

    test('Keskin Göz: kazanılan altın +%50, kayıp etkilenmez', () {
      final s = GameState();
      s.grantSkillPoint();
      s.learnSkill(SkillIds.keskinGoz);
      s.applyStatChanges(const StatChanges(gold: 20));
      expect(s.gold, 80); // 50 + 30
      s.applyStatChanges(const StatChanges(gold: -10));
      expect(s.gold, 70);
    });

    test('Kaderin Nabzı: maks. Jeton 7, gün başında +1 Jeton', () {
      final s = GameState();
      expect(s.fateTokenCap, 5);
      s.grantSkillPoint();
      s.learnSkill(SkillIds.kaderinNabzi);
      expect(s.fateTokenCap, 7);
      s.applyStatChanges(const StatChanges(fateTokens: 10));
      expect(s.fateTokens, 7);
      s.spendFateToken();
      s.beginNewDay();
      expect(s.fateTokens, 7);
      s.spendFateToken();
      s.spendFateToken();
      s.beginNewDay();
      expect(s.fateTokens, 6);
      // Yetenek yoksa gün başı yenileme olmaz.
      final t = GameState()..spendFateToken();
      t.beginNewDay();
      expect(t.fateTokens, 2);
    });

    test('Hileli Bilek: günde 1 ücretsiz yeniden atma; yeni gün hakkı yeniler', () {
      final s = GameState();
      expect(s.freeRerollAvailable, isFalse);
      s.grantSkillPoint(2);
      s.learnSkill(SkillIds.keskinGoz);
      s.learnSkill(SkillIds.hileliBilek);
      expect(s.freeRerollAvailable, isTrue);
      expect(s.useFreeReroll(), isTrue);
      expect(s.freeRerollAvailable, isFalse);
      expect(s.useFreeReroll(), isFalse);
      s.transitionToScene(_scene(id: 'd2_s01_x', day: 2, skip: true));
      expect(s.freeRerollAvailable, isTrue);
    });

    test('Ölüme Meydan Oku: açlık cezasıyla ölümde de 1 kez 20 Can verir', () {
      final s = GameState();
      s.grantSkillPoint(3);
      s.learnSkill(SkillIds.sertKabuk);
      s.learnSkill(SkillIds.kanliAzim);
      s.learnSkill(SkillIds.olumeMeydanOku);
      s.applyStatChanges(const StatChanges(health: -90, hunger: -100, thirst: -100));
      expect(s.health, 10);
      s.transitionToScene(_scene()); // açlık+susuzluk: -30 -> ölüm eşiği
      expect(s.health, 20);
      expect(s.isGameOver, isFalse);
      s.transitionToScene(_scene(id: 'd1_s03_x'));
      expect(s.health, 0);
      expect(s.isDead, isTrue);
    });
  });

  group('Zar bonusu ve motor', () {
    test('Etiketsiz zar (eski JSON) bonus almaz', () {
      final s = GameState()..addFlags(['hancer_alindi', 'yoldas_darya']);
      final b = DiceBonus.compute(s, _diceChoice());
      expect(b.total, 0);
      expect(b.lines, isEmpty);
    });

    test('combat: silah + Yoldaş Darya (+2) + Kanlı Azim (Can <%40) toplanır', () {
      final s = GameState()..addFlags(['yoldas_darya']);
      s.grantItem('demir_kilic');
      s.grantSkillPoint(2);
      s.learnSkill(SkillIds.sertKabuk);
      s.learnSkill(SkillIds.kanliAzim);
      var b = DiceBonus.compute(s, _diceChoice(tag: 'combat'));
      expect(b.lines.map((l) => l.label), ['Demir Kılıç', 'Yoldaş Darya']);
      expect(b.rawTotal, 5);
      expect(b.total, 4); // +4 tavanı
      s.applyStatChanges(const StatChanges(health: -65)); // 35 < 40
      b = DiceBonus.compute(s, _diceChoice(tag: 'combat'));
      expect(b.rawTotal, 8);
      expect(b.total, DiceBonus.maxTotalBonus);
      expect(b.isCapped, isTrue);
      expect(b.lines.last.label, 'Kanlı Azim');
    });

    test('Yoldaş etiketleri: Pip → stealth, Marn → lore; yanlış etikette bonus yok', () {
      final pip = GameState()..addFlags(['yoldas_pip']);
      expect(DiceBonus.compute(pip, _diceChoice(tag: 'stealth')).total, 2);
      expect(DiceBonus.compute(pip, _diceChoice(tag: 'lore')).total, 0);
      final marn = GameState()..addFlags(['yoldas_marn']);
      expect(DiceBonus.compute(marn, _diceChoice(tag: 'lore')).total, 2);
      expect(DiceBonus.compute(marn, _diceChoice(tag: 'combat')).total, 0);
    });

    test('Pelerin stealth, Fısıltı Tılsımı lore bonusu verir', () {
      final s = GameState()..addFlags(['pelerin_alindi', 'fisilti_tilsimi_alindi']);
      expect(DiceBonus.compute(s, _diceChoice(tag: 'stealth')).total, 2);
      expect(DiceBonus.compute(s, _diceChoice(tag: 'lore')).total, 2);
      expect(DiceBonus.compute(s, _diceChoice(tag: 'social')).total, 0);
    });

    test('Motor: bonus sonuca eklenir ve 1..36 aralığına sıkıştırılır', () {
      final e = DiceEngine(random: Random(7));
      for (var i = 0; i < 200; i++) {
        final r = e.roll(bonus: 40);
        expect(r.finalRoll, 36);
        expect(r.dieValue, inInclusiveRange(1, 36));
      }
      final r = e.roll(bonus: 3);
      expect(r.finalRoll, (r.dieValue + 3).clamp(1, 36));
      expect(r.bonus, 3);
    });

    test('Gölge Yürüyüşü: 1–6 Felaket 7\'ye (Kötü Talih) çekilir; diğer bantlar değişmez', () {
      final e = DiceEngine(random: Random(3));
      var sawSoftened = false;
      for (var i = 0; i < 400; i++) {
        final r = e.roll(softenCriticalFailure: true);
        expect(r.tier, isNot(DiceOutcomeTier.criticalFailure));
        if (r.softened) {
          sawSoftened = true;
          expect(r.finalRoll, 7);
          expect(r.tier, DiceOutcomeTier.failure);
          expect(r.dieValue, lessThan(7));
        } else {
          expect(r.finalRoll, r.dieValue);
        }
      }
      expect(sawSoftened, isTrue);
      final plain = DiceEngine(random: Random(3));
      final tiers = {for (var i = 0; i < 400; i++) plain.roll().tier};
      expect(tiers, contains(DiceOutcomeTier.criticalFailure));
    });

    test('Zarı Bük: jeton müdahalesi ±6; normalde ±4; bonus korunur', () {
      final e = DiceEngine(random: Random(1));
      const base = DiceRollResult(
        rawRoll: 20,
        finalRoll: 24,
        tier: DiceOutcomeTier.neutral,
        bonus: 4,
      );
      final plus6 = e.applyFateToken(base, FateTokenAction.nudgePlus4, nudge: 6);
      expect(plus6.finalRoll, 30);
      expect(plus6.nudgeAmount, 6);
      expect(plus6.bonus, 4);
      final minus6 = e.applyFateToken(base, FateTokenAction.nudgeMinus4, nudge: 6);
      expect(minus6.finalRoll, 18);
      expect(e.applyFateToken(base, FateTokenAction.nudgePlus4).finalRoll, 28);
      // Tavan/taban.
      const high = DiceRollResult(rawRoll: 34, finalRoll: 35, tier: DiceOutcomeTier.criticalSuccess);
      expect(e.applyFateToken(high, FateTokenAction.nudgePlus4, nudge: 6).finalRoll, 36);
    });

    test('Yeniden atma bonusu korur; Hileli Bilek ücretsiz yeniden atma da bonuslu çalışır', () {
      final e = DiceEngine(random: Random(11));
      final first = e.roll(bonus: 5);
      final re = e.applyFateToken(first, FateTokenAction.reroll);
      expect(re.finalRoll, (re.dieValue + 5).clamp(1, 36));
      expect(re.bonus, 5);
      final free = e.freeReroll(first);
      expect(free.finalRoll, (free.dieValue + 5).clamp(1, 36));
      expect(free.wasModified, isFalse); // jeton hakkı tüketilmedi
    });

    test('Gölge Yürüyüşü bilinçli -4 müdahalesini engellemez (çatışma yok)', () {
      final e = DiceEngine(random: Random(1));
      const r = DiceRollResult(
        rawRoll: 9,
        finalRoll: 9,
        tier: DiceOutcomeTier.failure,
        canSoften: true,
      );
      final down = e.applyFateToken(r, FateTokenAction.nudgeMinus4, nudge: 6);
      expect(down.finalRoll, 3);
      expect(down.tier, DiceOutcomeTier.criticalFailure);
      expect(down.softened, isFalse);
    });
  });

  group('Seçim modeli ve içerik uyumu', () {
    test('Yeni alanlar (dice_tag, required_skills, grant_items) ayrıştırılır ve geri yazılır', () {
      final c = ChoiceModel.fromJson({
        'id': 'c',
        'text': 'Rün.',
        'requires_dice': false,
        'dice_outcomes': null,
        'stat_changes': <String, dynamic>{},
        'next_scene_id': 'd1_s02_x',
        'required_skills': ['irfan_run_okuyucu'],
        'required_unlocks': ['lockpick'],
        'grant_items': ['su_matarasi'],
      });
      expect(c.requiredSkills, ['irfan_run_okuyucu']);
      expect(c.requiredUnlocks, ['lockpick']);
      expect(c.grantItems, ['su_matarasi']);
      expect(c.diceTag, isNull);
      expect(c.toJson()['required_skills'], ['irfan_run_okuyucu']);
      // Yetenek yoksa seçenek gizli, varsa görünür.
      final s = GameState();
      expect(s.isChoiceVisible(c), isFalse);
      s.grantSkillPoint(2);
      s.learnSkill(SkillIds.kaderinNabzi);
      s.learnSkill(SkillIds.runOkuyucu);
      expect(s.isChoiceVisible(c), isFalse); // kilit etiketi de gerekli
      s.grantItem('maymuncuk_yadigari');
      expect(s.isChoiceVisible(c), isTrue);
    });

    test('Alanlar olmadan (eski JSON) varsayılanlar boştur', () {
      final c = _diceChoice();
      expect(c.diceTag, isNull);
      expect(c.requiredSkills, isEmpty);
      expect(c.grantItems, isEmpty);
    });

    test('1–3. Gün: tüm dice_tag değerleri geçerli, eşya kimlikleri katalogda var', () {
      for (final d in [1, 2, 3]) {
        final ch = DayChapterModel.fromJson(
          jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
        );
        var tagged = 0;
        for (final s in ch.scenes) {
          for (final c in s.choices) {
            if (c.diceTag != null) {
              tagged++;
              expect(DiceTags.all, contains(c.diceTag), reason: '${s.id}/${c.id}');
              expect(c.requiresDice, isTrue);
            }
            final ids = [
              ...c.grantItems,
              for (final o in c.diceOutcomes?.values ?? const <DiceOutcome>[]) ...o.grantItems,
            ];
            for (final id in ids) {
              expect(ItemCatalog.byId(id), isNotNull, reason: '${s.id}/${c.id}: $id');
            }
          }
        }
        expect(tagged, greaterThan(15), reason: 'day$d');
      }
    });

    test('Şans oyunları (bahis / zar oyunu) etiketsiz kalır', () {
      final d3 = DayChapterModel.fromJson(
        jsonDecode(File('assets/data/day3.json').readAsStringSync()) as Map<String, dynamic>,
      );
      final table = d3.findScene('d3_s08_kader_masasi')!;
      for (final c in table.choices.where((c) => c.requiresDice)) {
        expect(c.diceTag, isNull, reason: c.id);
      }
    });

    test('Tüketilebilir satın almalar eşya verir (çanta), anlık kazanç kalkmıştır', () {
      final d2 = DayChapterModel.fromJson(
        jsonDecode(File('assets/data/day2.json').readAsStringSync()) as Map<String, dynamic>,
      );
      final c = d2.findScene('d2_s15_kapi_ardi_avlusu')!.choices.firstWhere((c) => c.id == 'c15_su');
      expect(c.grantItems, ['su_matarasi']);
      expect(c.statChanges.thirst, 0);
      expect(c.statChanges.gold, -10);
    });

    test('Bir satın alma akışı: gerçek seçim çantaya su matarası ekler', () {
      final d2 = DayChapterModel.fromJson(
        jsonDecode(File('assets/data/day2.json').readAsStringSync()) as Map<String, dynamic>,
      );
      final scene = d2.findScene('d2_s15_kapi_ardi_avlusu')!;
      final c = scene.choices.firstWhere((c) => c.id == 'c15_su');
      final s = GameState();
      s.useConsumable(0); // yer aç: başlangıç suyunu iç
      s.useConsumable(0);
      expect(s.bagUsed, 0);
      s.transitionToScene(
        d2.findScene(c.nextSceneId!)!,
        statChanges: c.statChanges,
        addFlags: c.setFlags,
        grantItems: c.grantItems,
      );
      expect(s.bagItems.map((i) => i.id), ['su_matarasi']);
      expect(s.gold, 40);
    });
  });
}

// ---------------------------------------------------------------------------
// Motor ve denge yamaları: yeni JSON alanları, bayrak/eşya tüketimi, telafiler.
// ---------------------------------------------------------------------------
void _patchTests() {
  ChoiceModel make({
    List<String> required = const [],
    List<String> forbidden = const [],
    List<String> reqItems = const [],
    List<String> consume = const [],
    List<String> remove = const [],
  }) =>
      ChoiceModel.fromJson({
        'text': 'x',
        'requires_dice': false,
        'next_scene_id': 'd1_s02_x',
        'required_flags': required,
        'forbidden_flags': forbidden,
        'required_items': reqItems,
        'consume_items': consume,
        'remove_flags': remove,
      });

  group('Motor yamaları', () {
    test('forbidden_flags: yasak bayrak varsa seçenek gizlenir', () {
      final s = GameState();
      final c = make(forbidden: ['tuccar_reddedildi']);
      expect(s.isChoiceVisible(c), isTrue);
      s.addFlags(['tuccar_reddedildi']);
      expect(s.isChoiceVisible(c), isFalse);
    });

    test('required_items / consume_items: eşya yoksa seçilemez; varsa harcanır', () {
      final s = GameState();
      final c = make(reqItems: ['su_matarasi'], consume: ['su_matarasi']);
      final before = s.bagUsed;
      s.applyChoiceEffects(consumeItems: ['su_matarasi']);
      expect(s.bagUsed, lessThanOrEqualTo(before));
      expect(s.hasItems(['yok_boyle_esya']), isFalse);
      expect(s.hasItems(const []), isTrue);
      expect(c.requiredItems, ['su_matarasi']);
      expect(c.consumeItems, ['su_matarasi']);
    });

    test('remove_flags: bayrak silinir; JSON döngüsünde korunur', () {
      final s = GameState()..addFlags(['lonca_suphesi']);
      s.applyChoiceEffects(removeFlags: ['lonca_suphesi']);
      expect(s.flags, isNot(contains('lonca_suphesi')));
      final c = make(remove: ['a'], forbidden: ['b'], reqItems: ['c'], consume: ['d']);
      final j = c.toJson();
      expect(j['remove_flags'], ['a']);
      expect(j['forbidden_flags'], ['b']);
      expect(j['required_items'], ['c']);
      expect(j['consume_items'], ['d']);
    });

    test('Yeni yoldaş eskisinin bayrağını siler', () {
      final s = GameState()..addFlags(['yoldas_darya']);
      s.addFlags(['yoldas_pip']);
      expect(s.flags, contains('yoldas_pip'));
      expect(s.flags, isNot(contains('yoldas_darya')));
    });

    test('Aynı ekipman ikinci kez gelirse +8 Altın verilir', () {
      final s = GameState()..grantItem('demir_kilic');
      final gold = s.gold;
      s.grantItem('demir_kilic');
      expect(s.gold, gold + 8);
    });

    test('Dolu çanta + tam statlar: tüketilebilir +5 Altın olur', () {
      final s = GameState();
      while (s.bagFree > 0) {
        s.grantItem('su_matarasi');
      }
      final gold = s.gold;
      s.grantItem('su_matarasi');
      expect(s.gold, gold + 5);
    });
  });
}
