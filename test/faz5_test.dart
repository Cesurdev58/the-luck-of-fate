import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/models/item_model.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

DayChapterModel _day(int d) => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day$d.json').readAsStringSync()) as Map<String, dynamic>,
    );

ChoiceModel _c(DayChapterModel ch, String sid, String cid) =>
    ch.findScene(sid)!.choices.firstWhere((c) => c.id == cid);

String _allText(DayChapterModel ch) {
  final b = StringBuffer();
  for (final s in ch.scenes) {
    for (final l in s.dialogue) {
      b.writeln(l.text);
    }
    for (final c in s.choices) {
      b.writeln(c.text);
      for (final r in c.responseDialogue ?? const <DialogueLine>[]) {
        b.writeln(r.text);
      }
      for (final o in (c.diceOutcomes ?? const {}).values) {
        b.writeln(o.outcomeText);
      }
    }
  }
  return b.toString();
}

void main() {
  final d = {for (var i = 1; i <= 7; i++) i: _day(i)};

  group('1. Mekanik açıklar', () {
    test('Avlu↔Revir sonsuz doldurma: ikram/çorba/sargı seçenekleri kendi bayrağıyla yasaklanır', () {
      for (final id in [
        ['d5_s06_manastir_avlusu', 'c06_corba', 'tamsin_ikrami_alindi'],
        ['d5_s07_revir', 'c07_kazan', 'revir_corbasi_icildi'],
        ['d5_s07_revir', 'c07_sar', 'yelda_yaralari_sardi'],
      ]) {
        final c = _c(d[5]!, id[0], id[1]);
        expect(c.forbiddenFlags, contains(id[2]), reason: id[1]);
        final s = GameState()..addFlags([id[2]]);
        expect(s.isChoiceVisible(c), isFalse, reason: id[1]);
      }
    });

    test('Zar tekrarı: Vesk ve kaide zarlarının 5 bandı da denendi bayrağını verir', () {
      for (final t in DiceOutcomeTier.values) {
        expect(_c(d[5]!, 'd5_s08_vesk_bulusmasi', 'c08_vesk_kemik').diceOutcomes![t]!.setFlags, contains('vesk_kemik_denendi'));
        expect(_c(d[5]!, 'd5_s15_heykel_odasi', 'c16_kaide').diceOutcomes![t]!.setFlags, contains('kaide_denendi'));
      }
    });

    test('Sevra zarında Felaket ve Başarısızlık Sevra krizine gider; müttefik yalnızca üst bantlarda', () {
      final o = _c(d[5]!, 'd5_s10_sevra_yuzlesme', 'c10_zar').diceOutcomes!;
      expect(o[DiceOutcomeTier.criticalFailure]!.nextSceneId, 'd5_s11b_sevra_krizi');
      expect(o[DiceOutcomeTier.failure]!.nextSceneId, 'd5_s11b_sevra_krizi');
      expect(o[DiceOutcomeTier.success]!.nextSceneId, 'd5_s11_sevra_muttefik');
    });

    test('Arka Kapı: Sevra repliği yalnızca müttefik seçeneğinin cevabında; sahne nötr', () {
      final s = d[5]!.findScene('d5_s22_sevranin_kapisi')!;
      expect(s.title, 'Arka Kapı');
      expect(s.characterId, isNull);
      expect(s.dialogue.any((l) => l.speaker == 'Rahibe Sevra'), isFalse);
      final kapi = _c(d[5]!, s.id, 'c23_kapi');
      expect(kapi.requiredFlags, ['sevra_muttefik']);
      expect(kapi.responseDialogue!.first.speaker, 'Rahibe Sevra');
    });

    test('Kaide kemiği ayrı hikâye eşyasıdır; 6. ve 7. Günde üçüncü parça için iki dışlayan seçenek vardır', () {
      expect(ItemCatalog.storyItems.any((s) => s.flag == 'kaide_kemik_parcasi'), isTrue);
      final k = _c(d[5]!, 'd5_s15_heykel_odasi', 'c16_kaide');
      expect(k.diceOutcomes![DiceOutcomeTier.success]!.setFlags, contains('kaide_kemik_parcasi'));
      expect(k.diceOutcomes![DiceOutcomeTier.success]!.setFlags, isNot(contains('cocugun_kemik_parcasi')));
      final a = _c(d[6]!, 'd6_s17_gecmisin_perdesi', 'c17_kemikler');
      final b = _c(d[6]!, 'd6_s17_gecmisin_perdesi', 'c17_kemikler_kaide');
      expect(a.requiredFlags, contains('cocugun_kemik_parcasi'));
      expect(b.requiredFlags, contains('kaide_kemik_parcasi'));
      expect(b.forbiddenFlags, contains('cocugun_kemik_parcasi'));
      final s = GameState()..addFlags(['tespih_parcasi_alindi', 'murit_kemik_parcasi', 'kaide_kemik_parcasi']);
      expect(s.isChoiceVisible(a), isFalse);
      expect(s.isChoiceVisible(b), isTrue);
      s.addFlags(['cocugun_kemik_parcasi']);
      expect(s.isChoiceVisible(a), isTrue);
      expect(s.isChoiceVisible(b), isFalse);
      final c7a = _c(d[7]!, 'd7_s16_sunak_tepkisi', 'c16_kemik');
      final c7b = _c(d[7]!, 'd7_s16_sunak_tepkisi', 'c16_kemik_kaide');
      expect(c7a.requiredFlags, contains('cocugun_kemik_parcasi'));
      expect(c7b.requiredFlags, contains('kaide_kemik_parcasi'));
    });

    test('Ölü seçenekler: panzehir gösterme eşya ister; "yalnızca sor" cevaplı geçiş; Ysolde satın alma', () {
      final p = _c(d[2]!, 'd2_s14_karantina_kapisi', 'c14_panzehir');
      expect(p.requiredFlags, ['veba_bulasti']);
      expect(p.requiredItems, ['panzehir']);
      final q = _c(d[1]!, 'd1_s05_yanik_saban_hani', 'c5_sadece_soru');
      expect(q.stayInScene, isFalse);
      expect(q.nextSceneId, 'd1_s06_hanci_borganin_anlattiklari');
      expect(q.responseDialogue, isNotEmpty);
    });
  });

  group('2. Geçiş mantığı', () {
    test('Konvoyu terk etmek doğrudan Spor Bataklığı\'na götürür (Halvard sahnelerini atlar)', () {
      expect(_c(d[4]!, 'd4_s13_konvoya_baskin', 'c13_geri_cekil').nextSceneId, 'd4_s17_spor_batagi');
    });

    test('Kapıdan girmeden uzaklaşmak ve Darya zarının kötü bantları Kumar Sonrası Sokak\'a gider', () {
      expect(_c(d[3]!, 'd3_s07_yeralti_kapisi', 'c07_gec').nextSceneId, 'd3_s09_kumar_sonrasi_sokak');
      final z = _c(d[3]!, 'd3_s07_yeralti_kapisi', 'c07_darya_ikna').diceOutcomes!;
      expect(z[DiceOutcomeTier.criticalFailure]!.nextSceneId, 'd3_s09_kumar_sonrasi_sokak');
      expect(z[DiceOutcomeTier.failure]!.nextSceneId, 'd3_s09_kumar_sonrasi_sokak');
    });

    test('Kötü zar bantları "içeri ışınlanma" yerine sızma/düşme anlatısı içerir', () {
      final k = _c(d[3]!, 'd3_s14_lonca_mahzeni', 'c14_kilidi_ac').diceOutcomes!;
      expect(k[DiceOutcomeTier.criticalFailure]!.outcomeText, contains('mazgal'));
      expect(k[DiceOutcomeTier.failure]!.outcomeText, contains('mazgal'));
      final b = _c(d[3]!, 'd3_s21_kanalizasyon_girisi', 'c21_bram_ikna').diceOutcomes!;
      expect(b[DiceOutcomeTier.criticalFailure]!.outcomeText, contains('mazgal'));
      expect(b[DiceOutcomeTier.failure]!.outcomeText, contains('mazgal'));
      final kp = _c(d[2]!, 'd2_s18_batik_sapel_nefi', 'c18_kapagi_zorla').diceOutcomes!;
      expect(kp[DiceOutcomeTier.criticalFailure]!.outcomeText, contains('mahzene'));
      expect(kp[DiceOutcomeTier.failure]!.outcomeText, contains('mahzene'));
      expect(_c(d[3]!, 'd3_s17_mahzen_tuzagi', 'c17_geri').responseDialogue!.length, greaterThanOrEqualTo(3));
      expect(_c(d[2]!, 'd2_s14_karantina_kapisi', 'c14_erzak_paylas').responseDialogue, isNotEmpty);
      expect(_c(d[2]!, 'd2_s04_kayikci_iskelesi', 'c04_pas_gec').responseDialogue!.last.text, contains('geçid'));
    });

    test('7. Gün Başrahip yolları: Felaket/Başarısızlık metinleri Muhafız çekirdeğinin çatladığını söyler', () {
      for (final e in {
        'd7_s07_kilic_yolu': 'c07_zirh',
        'd7_s08_golge_yolu': 'c08_zincir',
        'd7_s09_ad_yolu': 'c09_ad',
      }.entries) {
        final o = _c(d[7]!, e.key, e.value).diceOutcomes!;
        for (final t in [DiceOutcomeTier.criticalFailure, DiceOutcomeTier.failure]) {
          expect(o[t]!.outcomeText, matches(RegExp('çekird')), reason: '${e.key} $t');
        }
      }
    });
  });

  group('3. Hayalet yoldaşlar', () {
    test('Köprünün Ötesi sahnesi yoldaşsız oyuncuya da uyar; Darya yalnızca yüzleşmede', () {
      final s = d[6]!.findScene('d6_s14a_ortak_yol')!;
      expect(s.characterId, isNull);
      expect(s.dialogue.any((l) => l.text.contains('Darya')), isFalse);
    });

    test('Gece Konuşması nötr; nöbet seçeneği yalnız yolcuya kapalı', () {
      final s = d[4]!.findScene('d4_s18_yoldas_ikilemi')!;
      expect(s.dialogue.any((l) => l.text.contains('yanında yürüyen')), isFalse);
      expect(_c(d[4]!, s.id, 'c18_nobet').forbiddenFlags, ['yalniz_yolcu']);
    });

    test('7. Gün S14: yoldaşsız oyuncu doğrudan sunağa gider; yoldaşa dön yalnız yoldaşlıya görünür', () {
      final s = d[7]!.findScene('d7_s14_miranin_son_sozu')!;
      final st = GameState();
      final solo = s.choices.where((c) => !c.stayInScene && st.isChoiceVisible(c)).toList();
      expect(solo.map((c) => c.id), ['c14_sunaga']);
      expect(solo.single.nextSceneId, 'd7_s16_sunak_tepkisi');
      for (final n in ['darya', 'pip', 'marn']) {
        final g = GameState()..addFlags(['yoldas_$n']);
        final v = s.choices.where((c) => !c.stayInScene && g.isChoiceVisible(c)).toList();
        expect(v.map((c) => c.id), ['c14_yoldas_$n'], reason: n);
        expect(v.single.nextSceneId, 'd7_s15_yoldasin_son_sozu');
      }
    });

    test('Kemik parçası cümleleri koşulsuz değildir ("üçü sende" / "cebinde titriyor" yok)', () {
      expect(_allText(d[6]!).contains('üçü sende'), isFalse);
      expect(_allText(d[7]!).contains('cebinde titriyor'), isFalse);
      expect(_allText(d[6]!).contains('Mira kemik parçalarına bakıyor'), isFalse);
    });

    test('Yalnız Gerçek Final yalnız yolcu varyantında "İkiniz"; yoldaşlılarda ad geçer', () {
      expect(d[7]!.findScene('d7_s23_ending_true_story_begins')!.dialogue.last.text, contains('İkiniz kuleden iniyorsunuz'));
      expect(d[7]!.findScene('d7_s23d_ending_true_story_begins')!.dialogue.last.text, contains('Darya arkanda'));
      expect(d[7]!.findScene('d7_s23p_ending_true_story_begins')!.dialogue.last.text, contains('Pip arkanda'));
      expect(d[7]!.findScene('d7_s23m_ending_true_story_begins')!.dialogue.last.text, contains('Marn arkanda'));
    });

    test('Ölüm/Döngü final girişleri hem karara hem başarısız sınava uyar', () {
      expect(d[7]!.findScene('d7_s20_ending_death')!.dialogue.first.text, startsWith('Taş bedelini alıyor'));
      expect(d[7]!.findScene('d7_s21_ending_endless_loop')!.dialogue.first.text, startsWith('Hüküm kapandı'));
      expect(_allText(d[7]!).contains('sıcak bir kemik d36'), isFalse);
    });
  });

  group('4. Lore kanonu', () {
    test('Sevra: "yirmi yıldır" kalmadı; kız kardeşi yedi yıl önce kurban; yoldaşı bu sabah öldü', () {
      for (final n in [4, 5]) {
        final t = _allText(d[n]!);
        expect(RegExp(r'Sevra[^.]{0,80}yirmi yıldır|yirmi yıldır uykusuz|yirmi yıldır beklediğim').hasMatch(t), isFalse, reason: 'gün $n');
      }
      expect(_allText(d[1]!), contains('öz kız kardeşim yedi yıl önce'));
      expect(_allText(d[1]!), contains('kan bağımız yoktu'));
      expect(_allText(d[1]!), isNot(contains('Otuz altıncı Yolcu bir kadındı. Kız kardeşimdi.')));
    });

    test('Sevra Manastır\'da gözetim altında Arşiv bekçisi; Birinci Yolcu adını verir', () {
      final t = _allText(d[5]!);
      expect(t, contains('Arşiv bekçisi olarak burada gözetim altında'));
      expect(t, contains('Birinci Yolcu'));
      expect(_c(d[5]!, 'd5_s11_sevra_muttefik', 'c11_sifre').setFlags, contains('basrahip_adi_ogrenildi'));
      expect(_c(d[7]!, 'd7_s09_ad_yolu', 'c09_sevra').requiredFlags, contains('basrahip_adi_ogrenildi'));
    });

    test('Diğer lore: Lenor Orlu için "kadın", Garrik\'in kızının halası, tespih satırı, nehir, 7. Gün Kül Köyü', () {
      expect(_allText(d[3]!), contains('O kadının sırlarını'));
      expect(_allText(d[2]!), contains('Halasını üç gün önce'));
      expect(_allText(d[1]!), isNot(contains('Sana kemik tespih parçasını bırakıp')));
      expect(_allText(d[6]!), contains('karanlık sisin dibinde görünmez'));
      expect(d[7]!.findScene('d7_s02_kul_yankisi')!.title, 'Kül Köyü Yankısı');
      final ids = d[7]!.findScene('d7_s02_kul_yankisi')!.choices.map((c) => c.id).toSet();
      expect(ids, containsAll(['c02_koy_tilda', 'c02_koy_garrik', 'c02_koy_terk', 'c02_koy_tilda_terk']));
    });
  });

  group('5. Yazım ve cilalar', () {
    test('Yazım düzeltmeleri', () {
      expect(_allText(d[1]!), isNot(contains('başkan yok')));
      expect(_allText(d[1]!).toLowerCase(), isNot(contains('dezertör')));
      expect(_allText(d[4]!), isNot(contains('mağaza ağzı')));
      expect(_allText(d[5]!), isNot(contains('kızardeşini')));
      expect(_allText(d[6]!), isNot(contains('Bu yaştaki et')));
    });

    test('Kalan spoiler şablonları temiz', () {
      expect(_c(d[1]!, 'd1_s10_terk_degirmen', 'c10_tuzak_kur').text, isNot(contains('tutmazsa')));
      expect(_c(d[1]!, 'd1_s12_kopru_karakolu', 'c12_kaptana_altin').text, isNot(contains('ya da')));
      expect(_c(d[1]!, 'd1_s13_ilk_bedel', 'c13_nobetciden_su').text, isNot(contains('yoksa')));
      expect(_c(d[1]!, 'd1_s07_yasli_hald', 'c7_sakin_sor').text, isNot(contains('yoksa')));
      expect(_c(d[3]!, 'd3_s08_kader_masasi', 'c08_bahis_10').text, isNot(contains('kaybedersen')));
      expect(_c(d[3]!, 'd3_s08_kader_masasi', 'c08_bahis_25').text, isNot(contains('kazanırsan')));
    });

    test('d1_s24: Sevra repliği ve anlatı ayrı satırlar', () {
      final s = d[1]!.findScene('d1_s24_sisli_bataklik_yolu')!;
      final sevra = s.dialogue.where((l) => l.speaker == 'Rahibe Sevra').toList();
      expect(sevra.length, 1);
      expect(sevra.single.text, isNot(contains('gösteriyor')));
    });

    test('6. Gün Pip/Marn kapı zarları kendi etiketini kullanır', () {
      final sc = d[6]!.findScene('d6_s20_yoldas_son_sinav')!;
      expect(sc.choices.firstWhere((c) => c.id == 'c20_zar_darya').diceTag, 'combat');
      expect(sc.choices.firstWhere((c) => c.id == 'c20_zar_pip').diceTag, 'stealth');
      expect(sc.choices.firstWhere((c) => c.id == 'c20_zar_marn').diceTag, 'lore');
    });

    test('Para birimi: sikke/altın; "bakır" yalnızca nesne olarak (halka, tartı, çekiç, kâse)', () {
      for (final n in [1, 2, 3]) {
        final t = _allText(d[n]!);
        expect(RegExp(r'(birkaç|bir kese|Üç|ağır|paralar)\s+bakır').hasMatch(t), isFalse, reason: 'gün $n');
        expect(t, isNot(contains('bakırlar')), reason: 'gün $n');
      }
      expect(_allText(d[1]!), contains('Üç altın yeter'));
    });
  });
}
