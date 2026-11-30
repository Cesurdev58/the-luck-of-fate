/// 36 yüzlü zar (d36), bonus ve Kader Jetonu müdahale motoru.
library;

import 'dart:math';

import '../models/scene_model.dart';

/// Bir zar atışına Kader Jetonu ile uygulanabilecek müdahale türleri.
enum FateTokenAction {
  reroll('Yeniden At'),
  nudgePlus4('+4 Müdahale'),
  nudgeMinus4('-4 Müdahale');

  const FateTokenAction(this.label);

  /// Kullanıcı arayüzünde gösterilecek Türkçe işlem etiketi.
  final String label;
}

/// Tek bir d36 zar atışının ham, güncel ve sınıflandırılmış sonucu.
class DiceRollResult {
  const DiceRollResult({
    required this.rawRoll,
    required this.finalRoll,
    required this.tier,
    this.appliedAction,
    this.bonus = 0,
    int? dieValue,
    this.canSoften = false,
    this.softened = false,
    this.nudgeAmount = 0,
  }) : dieValue = dieValue ?? rawRoll;

  /// İlk atılan d36 zar değeri (`1..36`).
  final int rawRoll;

  /// Bonus ve Kader Jetonu uygulandıktan sonraki, `1..36` aralığındaki sonuç.
  final int finalRoll;

  /// [finalRoll] değerine karşılık gelen sonuç bandı.
  final DiceOutcomeTier tier;

  /// Uygulanan Kader Jetonu müdahalesi (uygulanmadıysa `null`).
  final FateTokenAction? appliedAction;

  /// Ekipman + Yoldaş + Yetenek bonus toplamı.
  final int bonus;

  /// Şu an geçerli zarın (yeniden atıldıysa yenisinin) ham değeri.
  final int dieValue;

  /// "Gölge Yürüyüşü": 1–6 Felaket 7'ye çekilebilir mi?
  final bool canSoften;

  /// Felaket bandı Kötü Talih'e çekildi mi?
  final bool softened;

  /// Kader Jetonuyla uygulanan nudge miktarı (±4/±6; yeniden atışta 0).
  final int nudgeAmount;

  /// Bu zar atışında daha önce Kader Jetonu kullanılıp kullanılmadığını bildirir.
  bool get wasModified => appliedAction != null;

  /// Uygulanan Kader Jetonu müdahalesinin gerçek miktarını gösteren etiketi (`±4` veya `±6`).
  String? get appliedActionLabel {
    final action = appliedAction;
    if (action == null) {
      return null;
    }
    final delta = nudgeAmount != 0 ? nudgeAmount.abs() : DiceEngine.nudgeDelta;
    return switch (action) {
      FateTokenAction.reroll => action.label,
      FateTokenAction.nudgePlus4 => '+$delta Müdahale',
      FateTokenAction.nudgeMinus4 => '-$delta Müdahale',
    };
  }
}

/// `1..36` aralığında d36 zar atışı ve Kader Jetonu mekaniğini yürüten çekirdek motor.
class DiceEngine {
  DiceEngine({Random? random}) : _random = random ?? Random();

  static const int minValue = 1;
  static const int maxValue = 36;
  static const int nudgeDelta = 4;
  static const int strongNudgeDelta = 6;

  /// "Başarısızlık" bandının alt sınırı (Gölge Yürüyüşü'nün çektiği değer).
  static const int failureFloor = 7;

  final Random _random;

  /// `1` ile `36` arasında yeni bir d36 zar atar; [bonus] sonuca eklenir (`clamp(1, 36)`).
  DiceRollResult roll({int bonus = 0, bool softenCriticalFailure = false}) {
    final value = minValue + _random.nextInt(maxValue);
    return _build(
      die: value,
      rawRoll: value,
      bonus: bonus,
      soften: softenCriticalFailure,
      base: value + bonus,
    );
  }

  DiceRollResult _build({
    required int die,
    required int rawRoll,
    required int bonus,
    required bool soften,
    required int base,
    FateTokenAction? action,
    int nudgeAmount = 0,
  }) {
    var v = base.clamp(minValue, maxValue);
    var softened = false;
    if (soften && action != FateTokenAction.nudgeMinus4 && v < failureFloor) {
      v = failureFloor;
      softened = true;
    }
    return DiceRollResult(
      rawRoll: rawRoll,
      dieValue: die,
      finalRoll: v,
      tier: evaluateTier(v),
      appliedAction: action,
      bonus: bonus,
      canSoften: soften,
      softened: softened,
      nudgeAmount: nudgeAmount,
    );
  }

  /// Mevcut zar sonucuna tek seferlik Kader Jetonu müdahalesi uygular.
  ///
  /// [nudge] `±4` (varsayılan) ya da "Zarı Bük" ile `±6` olur.
  /// Aynı atış üzerinde ikinci kez çağrılırsa [StateError] fırlatır.
  DiceRollResult applyFateToken(
    DiceRollResult current,
    FateTokenAction action, {
    int nudge = nudgeDelta,
  }) {
    if (current.wasModified) {
      throw StateError('Bu zar atışında zaten bir Kader Jetonu kullanıldı.');
    }

    switch (action) {
      case FateTokenAction.reroll:
        final die = minValue + _random.nextInt(maxValue);
        return _build(
          die: die,
          rawRoll: current.rawRoll,
          bonus: current.bonus,
          soften: current.canSoften,
          base: die + current.bonus,
          action: action,
        );
      case FateTokenAction.nudgePlus4:
        return _build(
          die: current.dieValue,
          rawRoll: current.rawRoll,
          bonus: current.bonus,
          soften: current.canSoften,
          base: current.finalRoll + nudge,
          action: action,
          nudgeAmount: nudge,
        );
      case FateTokenAction.nudgeMinus4:
        return _build(
          die: current.dieValue,
          rawRoll: current.rawRoll,
          bonus: current.bonus,
          soften: current.canSoften,
          base: current.finalRoll - nudge,
          action: action,
          nudgeAmount: -nudge,
        );
    }
  }

  /// "Hileli Bilek": jeton harcamadan yeniden atar (aynı bonusla); jeton hakkını tüketmez.
  DiceRollResult freeReroll(DiceRollResult current) {
    final die = minValue + _random.nextInt(maxValue);
    return _build(
      die: die,
      rawRoll: current.rawRoll,
      bonus: current.bonus,
      soften: current.canSoften,
      base: die + current.bonus,
      action: current.appliedAction,
      nudgeAmount: 0,
    );
  }

  /// Verilen zar değerinin hangi [DiceOutcomeTier] bandına düştüğünü çözer.
  DiceOutcomeTier evaluateTier(int roll) => DiceOutcomeTier.fromRoll(roll);
}
