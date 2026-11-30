/// d36 zar animasyonu, sonuç bandı ve Kader Jetonu müdahalelerini sunan katman.
library;

import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../../core/app_theme.dart';
import '../../core/audio_service.dart';
import '../../core/dice_bonus.dart';
import '../../core/dice_engine.dart';
import '../../core/game_state.dart';
import '../../models/item_model.dart';
import '../../models/scene_model.dart';
import '../../models/skill_model.dart';
import '../widgets/d36_die.dart';

/// Banda özel dramatik başlıklar.
String tierDramaTitle(DiceOutcomeTier tier) => switch (tier) {
  DiceOutcomeTier.criticalFailure => 'FELAKET',
  DiceOutcomeTier.failure => 'KÖTÜ TALİH',
  DiceOutcomeTier.neutral => 'BEDELLİ DENGE',
  DiceOutcomeTier.success => 'ZAFER',
  DiceOutcomeTier.criticalSuccess => 'KADERİN MÜDAHALESİ',
};

Color tierColor(DiceOutcomeTier tier) => switch (tier) {
  DiceOutcomeTier.criticalFailure => const Color(0xFFC2272D),
  DiceOutcomeTier.failure => const Color(0xFFC0643A),
  DiceOutcomeTier.neutral => const Color(0xFF9C8B66),
  DiceOutcomeTier.success => const Color(0xFF5FA070),
  DiceOutcomeTier.criticalSuccess => AppColors.gold,
};

/// Banda göre sonuç sesi: 1–6 felaket, 16–33 tını, 34–36 gotik çan (7–15 sessiz kalır).
Sfx? _sfxForTier(DiceOutcomeTier tier) => switch (tier) {
  DiceOutcomeTier.criticalFailure => Sfx.diceDisaster,
  DiceOutcomeTier.failure => null,
  DiceOutcomeTier.neutral || DiceOutcomeTier.success => Sfx.diceGood,
  DiceOutcomeTier.criticalSuccess => Sfx.diceCrit,
};

String tierRange(DiceOutcomeTier tier) => '${tier.minRoll}–${tier.maxRoll}';

/// Zar atışı modal penceresi.
class DiceOverlay extends StatefulWidget {
  const DiceOverlay({
    super.key,
    required this.diceEngine,
    required this.gameState,
    required this.choice,
    required this.onConfirm,
    this.initialResult,
    this.onStateChanged,
  });

  final DiceEngine diceEngine;
  final GameState gameState;
  final ChoiceModel choice;
  final void Function(DiceRollResult result, DiceOutcome outcome) onConfirm;

  /// Verilirse animasyonsuz, deterministik başlangıç sonucu olarak kullanılır (test).
  final DiceRollResult? initialResult;

  /// Jeton harcanınca veya Hileli Bilek kullanılınca anında kayıt tetiklemek için.
  final VoidCallback? onStateChanged;

  @override
  State<DiceOverlay> createState() => _DiceOverlayState();
}

class _DiceOverlayState extends State<DiceOverlay>
    with SingleTickerProviderStateMixin {
  static const Duration _spinDuration = Duration(milliseconds: 1200);
  static const Duration _nudgeDuration = Duration(milliseconds: 700);

  late final AnimationController _controller;
  final math.Random _visualRandom = math.Random();

  late DiceRollResult _result;
  late final DiceBonus _bonus;
  List<int> _sequence = const [1];
  bool _spinning = false;
  int _displayed = 1;
  int _lastTick = -1;

  @override
  void initState() {
    super.initState();
    _controller = AnimationController(vsync: this)
      ..addListener(_onTick)
      ..addStatusListener(_onStatus);

    _bonus = DiceBonus.compute(widget.gameState, widget.choice);

    final initial = widget.initialResult;
    if (initial != null) {
      _result = initial;
      _displayed = initial.finalRoll;
    } else {
      _result = widget.diceEngine.roll(
        bonus: _bonus.total,
        softenCriticalFailure: _bonus.softenCriticalFailure,
      );
      _startSpin(_result.finalRoll, _spinDuration);
    }
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  void _startSpin(int target, Duration duration) {
    final count = duration == _spinDuration ? 32 : 18;
    final seq = <int>[];
    for (var i = 0; i < count - 1; i++) {
      var v = 1 + _visualRandom.nextInt(36);
      if (seq.isNotEmpty && v == seq.last) {
        v = v % 36 + 1;
      }
      seq.add(v);
    }
    seq.add(target);
    _sequence = seq;
    _lastTick = -1;
    _spinning = true;
    AudioService.instance.playSfx(Sfx.diceRoll);
    _controller
      ..duration = duration
      ..forward(from: 0);
  }

  void _onTick() {
    // Hızlanıp yavaşlayan tık profili: easeInOutSine eğrisi.
    final eased = Curves.easeInOutSine.transform(_controller.value);
    final idx = (eased * (_sequence.length - 1)).round();
    if (idx != _lastTick) {
      _lastTick = idx;
      HapticFeedback.selectionClick();
      setState(() => _displayed = _sequence[idx]);
    } else {
      setState(() {});
    }
  }

  void _onStatus(AnimationStatus status) {
    if (status == AnimationStatus.completed) {
      setState(() {
        _spinning = false;
        _displayed = _result.finalRoll;
      });
      final sfx = _sfxForTier(_result.tier);
      if (sfx != null) {
        AudioService.instance.playSfx(sfx);
      }
      if (_result.tier == DiceOutcomeTier.criticalFailure ||
          _result.tier == DiceOutcomeTier.criticalSuccess) {
        HapticFeedback.heavyImpact();
      } else {
        HapticFeedback.mediumImpact();
      }
    }
  }

  /// "Zarı Bük" ile jeton müdahalesi ±6 olur.
  int get _nudge => widget.gameState.hasSkill(SkillIds.zariBuk)
      ? DiceEngine.strongNudgeDelta
      : DiceEngine.nudgeDelta;

  /// "Hileli Bilek": günde 1 ücretsiz yeniden atma.
  void _useFreeReroll() {
    if (_spinning || _result.wasModified || !widget.gameState.useFreeReroll()) {
      return;
    }
    final updated = widget.diceEngine.freeReroll(_result);
    setState(() => _result = updated);
    widget.onStateChanged?.call();
    _startSpin(updated.finalRoll, _spinDuration);
  }

  void _applyFateToken(FateTokenAction action) {
    if (_spinning ||
        _result.wasModified ||
        !widget.gameState.canSpendFateToken()) {
      return;
    }
    if (!widget.gameState.spendFateToken()) {
      return;
    }
    final updated = widget.diceEngine.applyFateToken(
      _result,
      action,
      nudge: _nudge,
    );
    setState(() => _result = updated);
    widget.onStateChanged?.call();
    _startSpin(
      updated.finalRoll,
      action == FateTokenAction.reroll ? _spinDuration : _nudgeDuration,
    );
  }

  @override
  Widget build(BuildContext context) {
    final tier = _result.tier;
    final color = tierColor(tier);
    final outcome = widget.choice.outcomeForRoll(_result.finalRoll);
    final isMaxTier = tier == DiceOutcomeTier.criticalSuccess;
    final canNudgeUp = _result.finalRoll < DiceEngine.maxValue;
    final canIntervene =
        !_spinning &&
        !_result.wasModified &&
        !isMaxTier &&
        widget.gameState.canSpendFateToken();

    final t = _controller.value;
    final spin = _spinning
        ? Curves.easeOutCubic.transform(t) * math.pi * 6
        : 0.0;
    final tilt = _spinning ? math.sin(t * math.pi * 5) * 0.5 : 0.0;
    final scale = _spinning ? 1.0 + math.sin(t * math.pi) * 0.12 : 1.0;

    return PopScope(
      canPop: false,
      child: Dialog(
        backgroundColor: AppColors.charcoal,
        insetPadding: const EdgeInsets.all(16),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(10),
          side: BorderSide(color: _spinning ? AppColors.gold : color, width: 2),
        ),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 440),
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(20),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Text(
                  'KADER ZARI · d36',
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    color: AppColors.gold,
                    letterSpacing: 3,
                    fontWeight: FontWeight.w700,
                    fontSize: 16,
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  widget.choice.text,
                  textAlign: TextAlign.center,
                  maxLines: 3,
                  overflow: TextOverflow.ellipsis,
                  style: const TextStyle(
                    color: AppColors.parchmentDim,
                    fontSize: 12,
                    fontStyle: FontStyle.italic,
                  ),
                ),
                const SizedBox(height: 14),
                Center(
                  child: Transform.scale(
                    scale: scale,
                    child: D36Die(
                      size: 170,
                      rotation: spin,
                      tilt: tilt,
                      glow: _spinning ? AppColors.gold : color,
                      child: Text(
                        '$_displayed',
                        key: const Key('dice_value'),
                        style: TextStyle(
                          fontSize: 46,
                          fontWeight: FontWeight.w900,
                          color: _spinning ? AppColors.parchment : color,
                          shadows: const [
                            Shadow(color: Colors.black, blurRadius: 10),
                          ],
                        ),
                      ),
                    ),
                  ),
                ),
                const SizedBox(height: 10),
                if (_bonus.lines.isNotEmpty ||
                    _bonus.softenCriticalFailure) ...[
                  _BonusPanel(
                    bonus: _bonus,
                    result: _result,
                    spinning: _spinning,
                    tag: widget.choice.diceTag,
                  ),
                  const SizedBox(height: 10),
                ],
                AnimatedSwitcher(
                  duration: const Duration(milliseconds: 350),
                  transitionBuilder: (child, anim) => ScaleTransition(
                    scale: CurvedAnimation(
                      parent: anim,
                      curve: Curves.elasticOut,
                    ),
                    child: FadeTransition(opacity: anim, child: child),
                  ),
                  child: _spinning
                      ? const SizedBox(
                          key: ValueKey('spinning'),
                          height: 62,
                          child: Center(
                            child: Text(
                              'Kader dönüyor…',
                              style: TextStyle(
                                color: AppColors.parchmentDim,
                                fontStyle: FontStyle.italic,
                              ),
                            ),
                          ),
                        )
                      : _ResultBanner(
                          key: ValueKey('result_${_result.finalRoll}'),
                          result: _result,
                          color: color,
                        ),
                ),
                const SizedBox(height: 10),
                _BandLegend(active: tier, dim: _spinning),
                const SizedBox(height: 12),
                if (!_spinning && outcome != null) ...[
                  Container(
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: AppColors.obsidian,
                      borderRadius: BorderRadius.circular(6),
                      border: Border.all(color: color.withValues(alpha: 0.5)),
                    ),
                    child: Text(
                      outcome.outcomeText,
                      textAlign: TextAlign.center,
                      style: const TextStyle(
                        color: AppColors.parchment,
                        height: 1.45,
                      ),
                    ),
                  ),
                  _OutcomeEffectsSummary(
                    gameState: widget.gameState,
                    choice: widget.choice,
                    outcome: outcome,
                  ),
                ],
                const SizedBox(height: 14),
                if (canIntervene) ...[
                  Text(
                    'Kader Jetonu Kullan (Kalan: ${widget.gameState.fateTokens})',
                    textAlign: TextAlign.center,
                    style: const TextStyle(color: AppColors.gold, fontSize: 12),
                  ),
                  const SizedBox(height: 8),
                  Wrap(
                    spacing: 8,
                    runSpacing: 8,
                    alignment: WrapAlignment.center,
                    children: [
                      OutlinedButton(
                        onPressed: () =>
                            _applyFateToken(FateTokenAction.reroll),
                        child: const Text('Yeniden At (-1 Jeton)'),
                      ),
                      if (canNudgeUp)
                        OutlinedButton(
                          onPressed: () =>
                              _applyFateToken(FateTokenAction.nudgePlus4),
                          child: Text('+$_nudge Ekle (-1 Jeton)'),
                        ),
                    ],
                  ),
                  const SizedBox(height: 14),
                ] else if (!_spinning && _result.wasModified) ...[
                  const Text(
                    'Bu atışta Kader Jetonu hakkı kullanıldı.',
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      color: AppColors.parchmentDim,
                      fontSize: 12,
                    ),
                  ),
                  const SizedBox(height: 12),
                ],
                if (!_spinning &&
                    !_result.wasModified &&
                    !isMaxTier &&
                    widget.gameState.freeRerollAvailable) ...[
                  OutlinedButton(
                    key: const Key('free_reroll'),
                    onPressed: _useFreeReroll,
                    child: const Text(
                      'Hileli Bilek: Ücretsiz Yeniden At (günde 1)',
                    ),
                  ),
                  const SizedBox(height: 10),
                ],
                FilledButton(
                  onPressed: (_spinning || outcome == null)
                      ? null
                      : () => widget.onConfirm(_result, outcome),
                  child: const Text('Kaderini Kabul Et'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _ResultBanner extends StatelessWidget {
  const _ResultBanner({super.key, required this.result, required this.color});

  final DiceRollResult result;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final tier = result.tier;
    return Container(
      padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 12),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(6),
        border: Border.all(color: color, width: 1.5),
        gradient: LinearGradient(
          colors: [
            color.withValues(alpha: 0.05),
            color.withValues(alpha: 0.30),
            color.withValues(alpha: 0.05),
          ],
        ),
      ),
      child: Column(
        children: [
          Text(
            '${tierRange(tier)} · ${tierDramaTitle(tier)}',
            textAlign: TextAlign.center,
            style: TextStyle(
              color: color,
              fontSize: 20,
              fontWeight: FontWeight.w900,
              letterSpacing: 1.5,
              shadows: [
                Shadow(color: color.withValues(alpha: 0.6), blurRadius: 12),
              ],
            ),
          ),
          const SizedBox(height: 2),
          Text(
            tier.label,
            style: const TextStyle(color: AppColors.parchmentDim, fontSize: 12),
          ),
          Text(
            '${result.finalRoll} / 36',
            style: const TextStyle(color: AppColors.parchmentDim, fontSize: 12),
          ),
          if (result.wasModified)
            Text(
              'Ham Zar: ${result.appliedAction == FateTokenAction.reroll ? result.rawRoll : result.dieValue} • ${result.appliedActionLabel}',
              style: const TextStyle(color: AppColors.gold, fontSize: 12),
            )
          else if (result.dieValue != result.rawRoll)
            Text(
              'Hileli Bilek: ${result.rawRoll} → ${result.dieValue}',
              style: const TextStyle(color: AppColors.gold, fontSize: 12),
            ),
        ],
      ),
    );
  }
}

class _BandLegend extends StatelessWidget {
  const _BandLegend({required this.active, required this.dim});

  final DiceOutcomeTier active;
  final bool dim;

  @override
  Widget build(BuildContext context) {
    return Wrap(
      spacing: 6,
      runSpacing: 4,
      alignment: WrapAlignment.center,
      children: [
        for (final tier in DiceOutcomeTier.values)
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(10),
              color: (!dim && tier == active)
                  ? tierColor(tier).withValues(alpha: 0.3)
                  : Colors.transparent,
              border: Border.all(
                color: tierColor(
                  tier,
                ).withValues(alpha: (!dim && tier == active) ? 1 : 0.35),
              ),
            ),
            child: Text(
              tierRange(tier),
              style: TextStyle(
                fontSize: 10,
                color: tierColor(
                  tier,
                ).withValues(alpha: (!dim && tier == active) ? 1 : 0.6),
              ),
            ),
          ),
      ],
    );
  }
}

/// Bonusların hangi kaynaktan kaç puan geldiğini listeleyen panel.
class _BonusPanel extends StatelessWidget {
  const _BonusPanel({
    required this.bonus,
    required this.result,
    required this.spinning,
    required this.tag,
  });

  final DiceBonus bonus;
  final DiceRollResult result;
  final bool spinning;
  final String? tag;

  @override
  Widget build(BuildContext context) {
    final tagLabel = tag == null ? '' : ' · ${DiceTags.label(tag!)}';
    return Container(
      key: const Key('dice_bonus_panel'),
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(
        color: AppColors.obsidian,
        borderRadius: BorderRadius.circular(6),
        border: Border.all(color: AppColors.goldDim),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            'BONUSLAR$tagLabel',
            style: const TextStyle(
              color: AppColors.gold,
              fontSize: 11,
              letterSpacing: 2,
              fontWeight: FontWeight.w800,
            ),
          ),
          const SizedBox(height: 4),
          for (final l in bonus.lines)
            Row(
              children: [
                Expanded(
                  child: Text(
                    l.label,
                    style: const TextStyle(
                      color: AppColors.parchment,
                      fontSize: 12.5,
                    ),
                  ),
                ),
                Text(
                  '+${l.value}',
                  style: const TextStyle(
                    color: AppColors.gold,
                    fontWeight: FontWeight.w800,
                    fontSize: 12.5,
                  ),
                ),
              ],
            ),
          if (bonus.softenCriticalFailure)
            const Text(
              'Gölge Yürüyüşü: Felaket (1–6) Kötü Talih\'e (7–15) çekilir',
              style: TextStyle(
                color: AppColors.parchmentDim,
                fontSize: 11.5,
                fontStyle: FontStyle.italic,
              ),
            ),
          if (!spinning) ...[
            const Divider(height: 12, color: AppColors.goldDim),
            Text(
              'Zar ${result.dieValue} + Bonus ${result.bonus}'
              '${bonus.isCapped ? ' (maks +${DiceBonus.maxTotalBonus})' : ''}'
              '${result.nudgeAmount != 0 ? ' ${result.nudgeAmount > 0 ? '+' : '-'} Jeton ${result.nudgeAmount.abs()}' : ''}'
              ' = ${result.finalRoll}'
              '${(result.dieValue + result.bonus + result.nudgeAmount) > DiceEngine.maxValue ? ' (tavan)' : ''}'
              '${result.softened ? ' (Gölge Yürüyüşü)' : ''}',
              key: const Key('dice_bonus_sum'),
              textAlign: TextAlign.center,
              style: const TextStyle(
                color: AppColors.parchment,
                fontWeight: FontWeight.w700,
                fontSize: 13,
              ),
            ),
          ],
        ],
      ),
    );
  }
}

/// Zar bandının sayısal stat etkilerini, zırh/Sert Kabuk korumasını ve verilen eşyaları gösterir.
class _OutcomeEffectsSummary extends StatelessWidget {
  const _OutcomeEffectsSummary({
    required this.gameState,
    required this.choice,
    required this.outcome,
  });

  final GameState gameState;
  final ChoiceModel choice;
  final DiceOutcome outcome;

  @override
  Widget build(BuildContext context) {
    final a = choice.statChanges;
    final b = outcome.statChanges;
    final raw = StatChanges(
      health: a.health + b.health,
      hunger: a.hunger + b.hunger,
      thirst: a.thirst + b.thirst,
      gold: a.gold + b.gold,
      fateTokens: a.fateTokens + b.fateTokens,
    );
    final mitigated = gameState.mitigate(raw, choice.diceTag);
    final blocked = mitigated.health - raw.health;
    final items = [
      for (final id in {...choice.grantItems, ...outcome.grantItems})
        ItemCatalog.byId(id),
    ].whereType<ItemModel>().toList();

    final chips = <Widget>[];
    if (raw.health < 0 && blocked > 0) {
      chips.add(
        _EffectChip(
          '❤️ ${raw.health} → ${mitigated.health} Can (Koruma +$blocked)',
          positive: mitigated.health == 0,
        ),
      );
    } else if (mitigated.health != 0) {
      chips.add(
        _EffectChip(
          '❤️ ${mitigated.health > 0 ? '+' : ''}${mitigated.health} Can',
          positive: mitigated.health > 0,
        ),
      );
    }
    if (mitigated.hunger != 0) {
      chips.add(
        _EffectChip(
          '🍖 ${mitigated.hunger > 0 ? '+' : ''}${mitigated.hunger} Tokluk',
          positive: mitigated.hunger > 0,
        ),
      );
    }
    if (mitigated.thirst != 0) {
      chips.add(
        _EffectChip(
          '💧 ${mitigated.thirst > 0 ? '+' : ''}${mitigated.thirst} Susuzluk',
          positive: mitigated.thirst > 0,
        ),
      );
    }
    if (mitigated.gold != 0) {
      chips.add(
        _EffectChip(
          '🪙 ${mitigated.gold > 0 ? '+' : ''}${mitigated.gold} Altın',
          positive: mitigated.gold > 0,
        ),
      );
    }
    if (mitigated.fateTokens != 0) {
      chips.add(
        _EffectChip(
          '🎲 ${mitigated.fateTokens > 0 ? '+' : ''}${mitigated.fateTokens} Jeton',
          positive: mitigated.fateTokens > 0,
        ),
      );
    }
    for (final it in items) {
      chips.add(_EffectChip('${it.emoji} ${it.name}', positive: true));
    }
    if (chips.isEmpty) {
      return const SizedBox.shrink();
    }
    return Padding(
      key: const Key('dice_outcome_effects'),
      padding: const EdgeInsets.only(top: 8),
      child: Wrap(
        spacing: 6,
        runSpacing: 6,
        alignment: WrapAlignment.center,
        children: chips,
      ),
    );
  }
}

class _EffectChip extends StatelessWidget {
  const _EffectChip(this.label, {required this.positive});

  final String label;
  final bool positive;

  @override
  Widget build(BuildContext context) {
    final color = positive ? AppColors.gold : AppColors.bloodBright;
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
      decoration: BoxDecoration(
        color: AppColors.obsidian,
        borderRadius: BorderRadius.circular(10),
        border: Border.all(color: color.withValues(alpha: 0.7)),
      ),
      child: Text(
        label,
        style: TextStyle(
          color: color,
          fontSize: 11.5,
          fontWeight: FontWeight.w700,
        ),
      ),
    );
  }
}
