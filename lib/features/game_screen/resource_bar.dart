/// Üst kaynak çubuğu: ince Can/Tokluk/Susuzluk barları, Altın ve Kader Jetonu, araç ikonları.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/game_state.dart';
import '../inventory/inventory_dialog.dart';
import '../journal/character_journal_dialog.dart';
import '../settings/settings_dialog.dart';
import '../widgets/glyphs.dart';
import '../widgets/sound_toggle.dart';

class ResourceBar extends StatelessWidget {
  const ResourceBar({
    super.key,
    required this.gameState,
    this.onChanged,
    this.onMenuTap,
  });

  final GameState gameState;
  final VoidCallback? onChanged;
  final VoidCallback? onMenuTap;

  @override
  Widget build(BuildContext context) {
    final bagDisabled = gameState.isGameOver;
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(14, 8, 6, 6),
      decoration: const BoxDecoration(
        color: AppColors.obsidian,
        border: Border(bottom: BorderSide(color: AppColors.hairline)),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Padding(
            padding: const EdgeInsets.only(right: 8),
            child: Row(
              children: [
                Expanded(
                  child: _StatMeter(glyph: Glyph.heart, label: 'Can', value: gameState.health, color: AppColors.bloodBright),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: _StatMeter(glyph: Glyph.loaf, label: 'Tokluk', value: gameState.hunger, color: AppColors.food),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: _StatMeter(glyph: Glyph.drop, label: 'Susuzluk', value: gameState.thirst, color: AppColors.water),
                ),
              ],
            ),
          ),
          const SizedBox(height: 4),
          Row(
            children: [
              Expanded(
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  alignment: Alignment.centerLeft,
                  child: Row(
                    children: [
                      _Count(glyph: Glyph.coin, label: 'Altın', value: gameState.gold),
                      const SizedBox(width: 14),
                      _Count(
                        glyph: Glyph.die,
                        label: 'Kader Jetonu',
                        value: gameState.fateTokens,
                        suffix: '/${gameState.fateTokenCap}',
                      ),
                    ],
                  ),
                ),
              ),
              _ToolButton(
                buttonKey: const Key('bag_button'),
                glyph: Glyph.satchel,
                tooltip: 'Çanta (${gameState.bagUsed}/${gameState.bagSlots})',
                badge: '${gameState.bagUsed}/${gameState.bagSlots}',
                onTap: bagDisabled ? null : () => showInventoryDialog(context, gameState, onChanged: onChanged),
              ),
              _ToolButton(
                buttonKey: const Key('journal_button'),
                glyph: Glyph.book,
                tooltip: 'Karakter ve Yolculuk Günlüğü',
                onTap: () => showCharacterJournalDialog(context, gameState),
              ),
              _ToolButton(
                buttonKey: const Key('settings_button'),
                glyph: Glyph.cog,
                tooltip: 'Ayarlar',
                onTap: () => showSettingsDialog(context),
              ),
              const SoundToggleButton(size: 38),
              if (onMenuTap != null)
                _ToolButton(
                  buttonKey: const Key('game_menu_button'),
                  glyph: Glyph.door,
                  tooltip: 'Ana Menüye Dön',
                  onTap: onMenuTap,
                ),
            ],
          ),
        ],
      ),
    );
  }
}

class _StatMeter extends StatelessWidget {
  const _StatMeter({required this.glyph, required this.label, required this.value, required this.color});

  final Glyph glyph;
  final String label;
  final int value;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final low = value <= 25;
    final tone = low ? AppColors.bloodBright : color;
    return Semantics(
      label: '$label $value',
      child: Tooltip(
        message: label,
        child: TweenAnimationBuilder<double>(
          tween: Tween<double>(end: value / GameState.maxStatValue),
          duration: const Duration(milliseconds: 700),
          curve: Curves.easeOutCubic,
          builder: (context, fraction, _) {
            return Row(
              children: [
                GlyphIcon(glyph, size: 17, color: tone),
                const SizedBox(width: 7),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Row(
                        children: [
                          Expanded(
                            child: Text(
                              label,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: AppType.label(size: 12, color: AppColors.parchmentDim, spacing: 0.6),
                            ),
                          ),
                          Text(
                            '$value',
                            style: AppType.body(size: 15, color: low ? AppColors.bloodBright : AppColors.parchment, height: 1)
                                .copyWith(fontWeight: FontWeight.w600, fontFeatures: const [FontFeature.liningFigures()]),
                          ),
                        ],
                      ),
                      const SizedBox(height: 3),
                      SizedBox(
                        height: 3,
                        child: Stack(
                          fit: StackFit.expand,
                          children: [
                            const ColoredBox(color: Color(0xFF26222A)),
                            FractionallySizedBox(
                              alignment: Alignment.centerLeft,
                              widthFactor: fraction.clamp(0.0, 1.0),
                              child: ColoredBox(color: tone),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            );
          },
        ),
      ),
    );
  }
}

class _Count extends StatelessWidget {
  const _Count({required this.glyph, required this.label, required this.value, this.suffix = ''});

  final Glyph glyph;
  final String label;
  final int value;
  final String suffix;

  @override
  Widget build(BuildContext context) {
    return Tooltip(
      message: label,
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          GlyphIcon(glyph, size: 16, color: AppColors.gold, semanticLabel: label),
          const SizedBox(width: 6),
          AnimatedSwitcher(
            duration: const Duration(milliseconds: 350),
            transitionBuilder: (child, anim) => FadeTransition(opacity: anim, child: child),
            child: Text(
              '$value',
              key: ValueKey('$label-$value'),
              style: AppType.body(size: 16, color: AppColors.parchment, height: 1)
                  .copyWith(fontWeight: FontWeight.w600, fontFeatures: const [FontFeature.liningFigures()]),
            ),
          ),
          if (suffix.isNotEmpty)
            Text(suffix, style: AppType.body(size: 13, color: AppColors.parchmentDim, height: 1)),
        ],
      ),
    );
  }
}

class _ToolButton extends StatelessWidget {
  const _ToolButton({
    required this.buttonKey,
    required this.glyph,
    required this.tooltip,
    required this.onTap,
    this.badge,
  });

  final Key buttonKey;
  final Glyph glyph;
  final String tooltip;
  final VoidCallback? onTap;
  final String? badge;

  @override
  Widget build(BuildContext context) {
    final disabled = onTap == null;
    return Tooltip(
      message: tooltip,
      child: InkResponse(
        key: buttonKey,
        onTap: onTap,
        radius: 22,
        child: SizedBox(
          width: 38,
          height: 40,
          child: Stack(
            alignment: Alignment.center,
            children: [
              GlyphIcon(glyph, size: 21, color: disabled ? AppColors.goldDim : AppColors.gold, semanticLabel: tooltip),
              if (badge != null)
                Positioned(
                  right: 1,
                  bottom: 3,
                  child: Text(
                    badge!,
                    style: AppType.body(size: 10.5, color: AppColors.parchmentDim, height: 1)
                        .copyWith(fontFeatures: const [FontFeature.liningFigures()]),
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
