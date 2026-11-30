/// Etiketli zar atışlarına eklenen pasif bonusların hesabı (ekipman, yoldaş, yetenek).
library;

import '../models/companion_model.dart';
import '../models/item_model.dart';
import '../models/scene_model.dart';
import '../models/skill_model.dart';
import 'game_state.dart';

/// Bonusun tek bir kaynağı ve değeri.
class BonusLine {
  const BonusLine(this.label, this.value);

  final String label;
  final int value;
}

/// Bir seçimin zar atışı için toplanmış bonus dökümü.
class DiceBonus {
  const DiceBonus(this.lines, {this.softenCriticalFailure = false, this.tag});

  /// Bonus yok (etiketsiz zar).
  static const DiceBonus none = DiceBonus([]);

  /// d36 gerilimini korumak için toplam pasif bonus üst sınırı.
  static const int maxTotalBonus = 4;

  final List<BonusLine> lines;

  /// "Gölge Yürüyüşü": bu atışta Felaket Kötü Talih'e çekilir.
  final bool softenCriticalFailure;
  final String? tag;

  int get rawTotal => lines.fold(0, (sum, l) => sum + l.value);
  int get total => rawTotal.clamp(0, maxTotalBonus);
  bool get isCapped => rawTotal > maxTotalBonus;
  bool get isEmpty => lines.isEmpty && !softenCriticalFailure;

  /// Eski (etiketsiz) JSON'lar için `choice.diceTag == null` → bonus yoktur.
  static DiceBonus compute(GameState state, ChoiceModel choice) {
    final tag = choice.diceTag;
    if (tag == null || !choice.requiresDice) {
      return DiceBonus.none;
    }
    final lines = <BonusLine>[];

    for (final item in state.equippedItems) {
      final v = item.tagBonuses[tag];
      if (v != null && v != 0) {
        lines.add(BonusLine(item.name, v));
      }
    }

    final companion = Companion.fromFlags(state.flags);
    if (companion != null && companion.diceTag == tag) {
      lines.add(BonusLine('Yoldaş ${companion.name}', Companion.diceBonus));
    }

    if (tag == DiceTags.combat &&
        state.hasSkill(SkillIds.kanliAzim) &&
        state.health < GameState.maxStatValue * 0.4) {
      lines.add(const BonusLine('Kanlı Azim', 3));
    }

    final soften =
        tag == DiceTags.stealth && state.hasSkill(SkillIds.golgeYuruyusu);
    return DiceBonus(lines, softenCriticalFailure: soften, tag: tag);
  }
}
