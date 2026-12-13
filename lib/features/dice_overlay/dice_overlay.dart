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
import '../widgets/d36_die_3d.dart';
import '../widgets/glyphs.dart';

/// Banda özel dramatik başlıklar.
String tierDramaTitle(DiceOutcomeTier tier) => switch (tier) {
  DiceOutcomeTier.criticalFailure => 'FELAKET',
  DiceOutcomeTier.failure => 'KÖTÜ TALİH',
  DiceOutcomeTier.neutral => 'BEDELLİ DENGE',
  DiceOutcomeTier.success => 'ZAFER',
  DiceOutcomeTier.criticalSuccess => 'KADERİN MÜDAHALESİ',
};

Color tierColor(DiceOutcomeTier tier) => switch (tier) {
  DiceOutcomeTier.criticalFailure => AppColors.bloodBright,
  DiceOutcomeTier.failure => const Color(0xFFB5703F),
  DiceOutcomeTier.neutral => AppColors.parchmentDim,
  DiceOutcomeTier.success => const Color(0xFF86A36E),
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
  static const Duration _rollDuration = Duration(milliseconds: 1700);
  static const Duration _nudgeDuration = Duration(milliseconds: 700);

  late final AnimationController _controller;
  final math.Random _visualRandom = math.Random();

  late DiceRollResult _result;
  late final DiceBonus _bonus;
  List<int> _sequence = const [1];
  bool _spinning = false;

  /// true: zar fırlatılıyor; false: yalnız öndeki sayı değişiyor (jeton ±).
  bool _tumbling = false;
  int _displayed = 1;
  int _lastTick = -1;
  int _lastBounce = 0;

  // 3B zar yönelimi: _qFrom'dan _axis etrafında _angle kadar fazla dönerek _qTo'ya.
  DieQuat _qFrom = DieQuat.identity;
  DieQuat _qTo = DieQuat.identity;
  List<double> _axis = const [0, 1, 0];
  double _angle = 0;
  double _throwFrom = -1;

  /// İzleyiciye bakan yüz (sayı değişse de zar devrilmez).
  int _frontFace = 0;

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
      _frontFace = D36Geometry.faceForValue(initial.finalRoll);
      _qTo = _qFrom = D36Geometry.restingFor(_frontFace);
    } else {
      _result = widget.diceEngine.roll(
        bonus: _bonus.total,
        softenCriticalFailure: _bonus.softenCriticalFailure,
      );
      _qFrom = _qTo = DieQuat.random(_visualRandom);
      _startRoll(_result.finalRoll);
    }
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  /// Zarı fırlatır: sekerek yuvarlanır ve [target] yüzü izleyiciye bakarak durur.
  void _startRoll(int target) {
    _qFrom = _currentOrientation;
    _frontFace = D36Geometry.faceForValue(target);
    _qTo = D36Geometry.restingFor(_frontFace);
    final a = [
      _visualRandom.nextDouble() * 2 - 1,
      _visualRandom.nextDouble() * 2 - 1,
      _visualRandom.nextDouble() * 2 - 1,
    ];
    _axis = a.every((v) => v.abs() < 0.05) ? const [0.3, 1, 0.2] : a;
    _angle = math.pi * (3 + _visualRandom.nextDouble() * 2);
    _throwFrom = _visualRandom.nextBool() ? -1 : 1;
    _displayed = target;
    _tumbling = true;
    _lastBounce = 0;
    _spinning = true;
    AudioService.instance.playSfx(Sfx.diceRoll);
    _controller
      ..duration = _rollDuration
      ..forward(from: 0);
  }

  /// Kader Jetonu ile ±: zar yerinde kalır, öndeki sayı tek tek sayarak değişir.
  void _startNudge(int from, int to) {
    final step = to >= from ? 1 : -1;
    _sequence = [for (var v = from + step; v != to + step; v += step) v];
    if (_sequence.isEmpty) {
      _sequence = [to];
    }
    _tumbling = false;
    _lastTick = -1;
    _spinning = true;
    _controller
      ..duration = _nudgeDuration
      ..forward(from: 0);
  }

  /// Animasyonun o anki karesindeki zar yönelimi.
  DieQuat get _currentOrientation {
    if (!_tumbling || !_spinning) {
      return _qTo;
    }
    final p = Curves.easeOutCubic.transform(
      (_controller.value / 0.88).clamp(0.0, 1.0),
    );
    final extra = DieQuat.axisAngle(_axis, _angle);
    final delta = (_qTo * extra).conjugate * _qFrom;
    return (_qTo *
            DieQuat.axisAngle(_axis, _angle * (1 - p)) *
            DieQuat.slerp(delta, DieQuat.identity, p))
        .normalized();
  }

  /// Sıçrama yüksekliği (0–1): üç sekişte sönümlenir.
  double get _lift {
    if (!_tumbling || !_spinning) {
      return 0;
    }
    final s = _controller.value / 0.78;
    if (s >= 1) {
      return 0;
    }
    return math.pow(1 - s, 1.5) * math.sin(math.pi * (2.5 * s + 0.5)).abs();
  }

  void _onTick() {
    if (_tumbling) {
      // Her masaya çarpışta hafif titreşim.
      final bounce = (2.5 * _controller.value / 0.78 + 0.5).floor();
      if (bounce != _lastBounce && _controller.value < 0.8) {
        _lastBounce = bounce;
        HapticFeedback.lightImpact();
      }
      setState(() {});
      return;
    }
    final idx = (_controller.value * (_sequence.length - 1)).round();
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
        _tumbling = false;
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
    _startRoll(updated.finalRoll);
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
    final before = _result.finalRoll;
    final updated = widget.diceEngine.applyFateToken(
      _result,
      action,
      nudge: _nudge,
    );
    setState(() => _result = updated);
    widget.onStateChanged?.call();
    if (action == FateTokenAction.reroll) {
      _startRoll(updated.finalRoll);
    } else {
      _startNudge(before, updated.finalRoll);
    }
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
    // Zar fırlatılırken yandan girip masanın ortasına kayar.
    final slide = _tumbling && _spinning
        ? _throwFrom *
              70 *
              (1 - Curves.easeOutCubic.transform((t / 0.85).clamp(0.0, 1.0)))
        : 0.0;
    // Jetonla sayı değişirken yüz hafifçe parlar.
    final nudgeGlow = _spinning && !_tumbling ? math.sin(t * math.pi) : 0.0;

    return PopScope(
      canPop: false,
      child: Dialog(
        backgroundColor: AppColors.obsidian,
        insetPadding: const EdgeInsets.all(14),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(2),
          side: BorderSide(color: (_spinning ? AppColors.gold : color).withValues(alpha: 0.35)),
        ),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 440),
          child: SingleChildScrollView(
            padding: const EdgeInsets.fromLTRB(22, 22, 22, 18),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Text('Kader Zarı', textAlign: TextAlign.center, style: AppType.title(size: 28, color: AppColors.gold)),
                const SizedBox(height: 6),
                Text(
                  widget.choice.text,
                  textAlign: TextAlign.center,
                  maxLines: 3,
                  overflow: TextOverflow.ellipsis,
                  style: AppType.body(size: 16, color: AppColors.parchmentDim, style: FontStyle.italic, height: 1.35),
                ),
                const SizedBox(height: 8),
                Center(
                  child: D36Die3D(
                    size: 230,
                    orientation: _currentOrientation,
                    lift: _lift,
                    offsetX: slide,
                    glow: _spinning ? AppColors.gold : color,
                    glowStrength: _tumbling ? 0.15 : 0.35 + nudgeGlow * 0.5,
                    frontFace: _frontFace,
                    frontLabel: _displayed,
                  ),
                ),
                // Okunaklılık için sonuç, zarın altında büyük yazılır.
                SizedBox(
                  height: 64,
                  child: Center(
                    child: AnimatedOpacity(
                      opacity: _tumbling ? 0 : 1,
                      duration: const Duration(milliseconds: 250),
                      child: Text(
                        '$_displayed',
                        key: const Key('dice_value'),
                        style: TextStyle(
                          fontFamily: kSerifFont,
                          fontWeight: FontWeight.w600,
                          fontFeatures: const [FontFeature.liningFigures()],
                          fontSize: 56,
                          height: 1,
                          color: _spinning ? AppColors.parchment : color,
                          shadows: const [Shadow(color: Colors.black, blurRadius: 14)],
                        ),
                      ),
                    ),
                  ),
                ),
                const SizedBox(height: 6),
                AnimatedSwitcher(
                  duration: const Duration(milliseconds: 350),
                  transitionBuilder: (child, anim) => FadeTransition(
                    opacity: anim,
                    child: SlideTransition(
                      position: Tween(begin: const Offset(0, 0.15), end: Offset.zero).animate(anim),
                      child: child,
                    ),
                  ),
                  child: _spinning
                      ? SizedBox(
                          key: const ValueKey('spinning'),
                          height: 58,
                          child: Center(
                            child: Text(
                              'Kader dönüyor…',
                              style: AppType.body(size: 16, color: AppColors.parchmentDim, style: FontStyle.italic),
                            ),
                          ),
                        )
                      : _ResultBanner(
                          key: ValueKey('result_${_result.finalRoll}'),
                          result: _result,
                          color: color,
                        ),
                ),
                const SizedBox(height: 12),
                _BandLegend(active: tier, dim: _spinning),
                if (_bonus.lines.isNotEmpty || _bonus.softenCriticalFailure) ...[
                  const SizedBox(height: 14),
                  _BonusPanel(
                    bonus: _bonus,
                    result: _result,
                    spinning: _spinning,
                    tag: widget.choice.diceTag,
                  ),
                ],
                if (!_spinning && outcome != null) ...[
                  OrnamentDivider(glyph: '❦', color: color, padding: 12),
                  Text(
                    outcome.outcomeText,
                    textAlign: TextAlign.center,
                    style: AppType.body(size: 17.5, height: 1.5),
                  ),
                  _OutcomeEffectsSummary(
                    gameState: widget.gameState,
                    choice: widget.choice,
                    outcome: outcome,
                  ),
                ],
                const SizedBox(height: 18),
                if (canIntervene) ...[
                  Text(
                    'Kader Jetonu Kullan (Kalan: ${widget.gameState.fateTokens})',
                    textAlign: TextAlign.center,
                    style: AppType.label(size: 14, color: AppColors.parchmentDim, spacing: 1),
                  ),
                  const SizedBox(height: 8),
                  Row(
                    children: [
                      Expanded(
                        child: OutlinedButton(
                          onPressed: () => _applyFateToken(FateTokenAction.reroll),
                          style: OutlinedButton.styleFrom(padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 12)),
                          child: const FittedBox(child: Text('Yeniden At (-1 Jeton)')),
                        ),
                      ),
                      if (canNudgeUp) ...[
                        const SizedBox(width: 10),
                        Expanded(
                          child: OutlinedButton(
                            onPressed: () => _applyFateToken(FateTokenAction.nudgePlus4),
                            style: OutlinedButton.styleFrom(padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 12)),
                            child: FittedBox(child: Text('+$_nudge Ekle (-1 Jeton)')),
                          ),
                        ),
                      ],
                    ],
                  ),
                  const SizedBox(height: 12),
                ] else if (!_spinning && _result.wasModified) ...[
                  Text(
                    'Bu atışta Kader Jetonu hakkı kullanıldı.',
                    textAlign: TextAlign.center,
                    style: AppType.body(size: 14.5, color: AppColors.parchmentDim, style: FontStyle.italic),
                  ),
                  const SizedBox(height: 12),
                ],
                if (!_spinning && !_result.wasModified && !isMaxTier && widget.gameState.freeRerollAvailable) ...[
                  OutlinedButton(
                    key: const Key('free_reroll'),
                    onPressed: _useFreeReroll,
                    child: const Text('Hileli Bilek: Ücretsiz Yeniden At (günde 1)'),
                  ),
                  const SizedBox(height: 10),
                ],
                FilledButton(
                  onPressed: (_spinning || outcome == null) ? null : () => widget.onConfirm(_result, outcome),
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
    final dim = AppType.body(size: 14.5, color: AppColors.parchmentDim, height: 1.3);
    return Column(
      children: [
        Text('${tierRange(tier)} · ${tierDramaTitle(tier)}', textAlign: TextAlign.center, style: AppType.title(size: 24, color: color)),
        const SizedBox(height: 2),
        Text(tier.label, style: dim),
        Text('${result.finalRoll} / 36', style: dim),
        if (result.wasModified)
          Text(
            'Ham Zar: ${result.appliedAction == FateTokenAction.reroll ? result.rawRoll : result.dieValue} • ${result.appliedActionLabel}',
            style: dim.copyWith(color: AppColors.gold),
          )
        else if (result.dieValue != result.rawRoll)
          Text('Hileli Bilek: ${result.rawRoll} → ${result.dieValue}', style: dim.copyWith(color: AppColors.gold)),
      ],
    );
  }
}

/// Beş bant: ince bir cetvel; etkin bant renkli ve altı çizili.
class _BandLegend extends StatelessWidget {
  const _BandLegend({required this.active, required this.dim});

  final DiceOutcomeTier active;
  final bool dim;

  @override
  Widget build(BuildContext context) {
    return Row(
      children: [
        for (final tier in DiceOutcomeTier.values)
          Expanded(
            flex: tier.maxRoll - tier.minRoll + 1 + 3,
            child: Builder(
              builder: (context) {
                final on = !dim && tier == active;
                final c = tierColor(tier);
                return Column(
                  children: [
                    Container(height: on ? 3 : 1, margin: const EdgeInsets.symmetric(horizontal: 1.5), color: c.withValues(alpha: on ? 1 : 0.45)),
                    const SizedBox(height: 4),
                    Text(
                      tierRange(tier),
                      style: AppType.body(size: 12.5, color: c.withValues(alpha: on ? 1 : 0.55), height: 1)
                          .copyWith(fontWeight: on ? FontWeight.w600 : FontWeight.w400),
                    ),
                  ],
                );
              },
            ),
          ),
      ],
    );
  }
}

/// Bonusların hangi kaynaktan kaç puan geldiğini listeleyen künye.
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
      padding: const EdgeInsets.symmetric(vertical: 8, horizontal: 2),
      decoration: const BoxDecoration(
        border: Border(top: BorderSide(color: AppColors.hairline), bottom: BorderSide(color: AppColors.hairline)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text('BONUSLAR$tagLabel', style: AppType.label(size: 13.5, spacing: 1.6)),
          const SizedBox(height: 4),
          for (final l in bonus.lines)
            Row(
              children: [
                Expanded(child: Text(l.label, style: AppType.body(size: 15, height: 1.35))),
                Text('+${l.value}', style: AppType.body(size: 15, color: AppColors.gold, height: 1.35).copyWith(fontWeight: FontWeight.w600)),
              ],
            ),
          if (bonus.softenCriticalFailure)
            Text(
              'Gölge Yürüyüşü: Felaket (1–6) Kötü Talih\'e (7–15) çekilir',
              style: AppType.body(size: 14, color: AppColors.parchmentDim, style: FontStyle.italic, height: 1.3),
            ),
          if (!spinning) ...[
            const SizedBox(height: 6),
            Text(
              'Zar ${result.dieValue} + Bonus ${result.bonus}'
              '${bonus.isCapped ? ' (maks +${DiceBonus.maxTotalBonus})' : ''}'
              '${result.nudgeAmount != 0 ? ' ${result.nudgeAmount > 0 ? '+' : '-'} Jeton ${result.nudgeAmount.abs()}' : ''}'
              ' = ${result.finalRoll}'
              '${(result.dieValue + result.bonus + result.nudgeAmount) > DiceEngine.maxValue ? ' (tavan)' : ''}'
              '${result.softened ? ' (Gölge Yürüyüşü)' : ''}',
              key: const Key('dice_bonus_sum'),
              textAlign: TextAlign.center,
              style: AppType.body(size: 15.5, height: 1.3).copyWith(fontWeight: FontWeight.w600),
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
      for (final id in {...choice.grantItems, ...outcome.grantItems}) ItemCatalog.byId(id),
    ].whereType<ItemModel>().toList();
    String sg(int v) => '${v > 0 ? '+' : ''}$v';

    final chips = <Widget>[];
    if (raw.health < 0 && blocked > 0) {
      chips.add(_EffectChip(Glyph.heart, '${raw.health} → ${mitigated.health} Can (Koruma +$blocked)', positive: mitigated.health == 0));
    } else if (mitigated.health != 0) {
      chips.add(_EffectChip(Glyph.heart, '${sg(mitigated.health)} Can', positive: mitigated.health > 0));
    }
    if (mitigated.hunger != 0) {
      chips.add(_EffectChip(Glyph.loaf, '${sg(mitigated.hunger)} Tokluk', positive: mitigated.hunger > 0));
    }
    if (mitigated.thirst != 0) {
      chips.add(_EffectChip(Glyph.drop, '${sg(mitigated.thirst)} Susuzluk', positive: mitigated.thirst > 0));
    }
    if (mitigated.gold != 0) {
      chips.add(_EffectChip(Glyph.coin, '${sg(mitigated.gold)} Altın', positive: mitigated.gold > 0));
    }
    if (mitigated.fateTokens != 0) {
      chips.add(_EffectChip(Glyph.die, '${sg(mitigated.fateTokens)} Jeton', positive: mitigated.fateTokens > 0));
    }
    for (final it in items) {
      chips.add(_EffectChip(glyphForEmoji(it.emoji), it.name, positive: true));
    }
    if (chips.isEmpty) {
      return const SizedBox.shrink();
    }
    return Padding(
      key: const Key('dice_outcome_effects'),
      padding: const EdgeInsets.only(top: 10),
      child: Wrap(spacing: 16, runSpacing: 6, alignment: WrapAlignment.center, children: chips),
    );
  }
}

class _EffectChip extends StatelessWidget {
  const _EffectChip(this.glyph, this.label, {required this.positive});

  final Glyph glyph;
  final String label;
  final bool positive;

  @override
  Widget build(BuildContext context) {
    final color = positive ? AppColors.gold : AppColors.bloodBright;
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        GlyphIcon(glyph, size: 15, color: color),
        const SizedBox(width: 5),
        Text(label, style: AppType.body(size: 15, color: color, height: 1.2).copyWith(fontWeight: FontWeight.w600)),
      ],
    );
  }
}
