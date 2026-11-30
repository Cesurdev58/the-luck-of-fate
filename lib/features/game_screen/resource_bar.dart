/// Üst kaynak çubuğu: animasyonlu Can/Tokluk/Susuzluk barları, Altın ve Kader Jetonu.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/game_state.dart';
import '../inventory/inventory_dialog.dart';
import '../journal/character_journal_dialog.dart';
import '../settings/settings_dialog.dart';
import 'companion_badge.dart';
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
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(12, 8, 12, 8),
      decoration: const BoxDecoration(
        color: AppColors.charcoal,
        border: Border(bottom: BorderSide(color: AppColors.gold, width: 1.5)),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Row(
            children: [
              Expanded(
                child: _StatMeter(
                  emoji: '❤️',
                  label: 'Can',
                  value: gameState.health,
                  color: AppColors.bloodBright,
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: _StatMeter(
                  emoji: '🍖',
                  label: 'Tokluk',
                  value: gameState.hunger,
                  color: AppColors.food,
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: _StatMeter(
                  emoji: '💧',
                  label: 'Susuzluk',
                  value: gameState.thirst,
                  color: AppColors.water,
                ),
              ),
            ],
          ),
          const SizedBox(height: 6),
          Wrap(
            alignment: WrapAlignment.center,
            spacing: 8,
            runSpacing: 6,
            children: [
              _CountChip(emoji: '🪙', label: 'Altın', value: gameState.gold),
              _CountChip(
                emoji: '🎲',
                label: 'Kader Jetonu',
                value: gameState.fateTokens,
                suffix: '/${gameState.fateTokenCap}',
              ),
              _BagButton(gameState: gameState, onChanged: onChanged),
              _BarPillButton(
                buttonKey: const Key('journal_button'),
                label: '📜 Günlük',
                tooltip: 'Karakter ve Yolculuk Günlüğü',
                onTap: () => showCharacterJournalDialog(context, gameState),
              ),
              _BarPillButton(
                buttonKey: const Key('settings_button'),
                label: '⚙',
                tooltip: 'Ayarlar',
                onTap: () => showSettingsDialog(context),
              ),
              const SoundToggleButton(size: 30),
              if (onMenuTap != null) _MenuButton(onTap: onMenuTap!),
              if (Companion.fromFlags(gameState.flags) case final companion?)
                CompanionBadge(companion: companion),
            ],
          ),
        ],
      ),
    );
  }
}

class _StatMeter extends StatelessWidget {
  const _StatMeter({
    required this.emoji,
    required this.label,
    required this.value,
    required this.color,
  });

  final String emoji;
  final String label;
  final int value;
  final Color color;

  @override
  Widget build(BuildContext context) {
    final low = value <= 25;
    return TweenAnimationBuilder<double>(
      tween: Tween<double>(end: value / GameState.maxStatValue),
      duration: const Duration(milliseconds: 700),
      curve: Curves.easeOutCubic,
      builder: (context, fraction, _) {
        return Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Text(emoji, style: const TextStyle(fontSize: 14)),
                const SizedBox(width: 4),
                Expanded(
                  child: Text(
                    label,
                    overflow: TextOverflow.ellipsis,
                    style: const TextStyle(
                      fontSize: 11,
                      color: AppColors.parchmentDim,
                    ),
                  ),
                ),
                Text(
                  '$value',
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: FontWeight.w800,
                    color: low ? AppColors.bloodBright : AppColors.parchment,
                  ),
                ),
              ],
            ),
            const SizedBox(height: 3),
            Container(
              height: 8,
              decoration: BoxDecoration(
                color: AppColors.obsidian,
                borderRadius: BorderRadius.circular(4),
                border: Border.all(color: AppColors.goldDim, width: 0.8),
              ),
              child: Align(
                alignment: Alignment.centerLeft,
                child: FractionallySizedBox(
                  widthFactor: fraction.clamp(0.0, 1.0),
                  child: DecoratedBox(
                    decoration: BoxDecoration(
                      color: low ? AppColors.blood : color,
                      borderRadius: BorderRadius.circular(3),
                    ),
                  ),
                ),
              ),
            ),
          ],
        );
      },
    );
  }
}

class _CountChip extends StatelessWidget {
  const _CountChip({
    required this.emoji,
    required this.label,
    required this.value,
    this.suffix = '',
  });

  final String emoji;
  final String label;
  final int value;
  final String suffix;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
      decoration: BoxDecoration(
        color: AppColors.obsidian,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppColors.gold, width: 1),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Text(emoji, style: const TextStyle(fontSize: 14)),
          const SizedBox(width: 6),
          Text(
            '$label: ',
            style: const TextStyle(fontSize: 11, color: AppColors.parchmentDim),
          ),
          AnimatedSwitcher(
            duration: const Duration(milliseconds: 350),
            transitionBuilder: (child, anim) => ScaleTransition(
              scale: anim,
              child: FadeTransition(opacity: anim, child: child),
            ),
            child: Text(
              '$value',
              key: ValueKey('$label-$value'),
              style: const TextStyle(
                fontSize: 13,
                fontWeight: FontWeight.w800,
                color: AppColors.gold,
              ),
            ),
          ),
          if (suffix.isNotEmpty)
            Text(
              suffix,
              style: const TextStyle(
                fontSize: 11,
                color: AppColors.parchmentDim,
              ),
            ),
        ],
      ),
    );
  }
}

/// Gotik "Çanta" düğmesi: dolu slot sayısını gösterir, envanter penceresini açar.
class _BagButton extends StatelessWidget {
  const _BagButton({required this.gameState, this.onChanged});

  final GameState gameState;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    final disabled = gameState.isGameOver;
    return Opacity(
      opacity: disabled ? 0.45 : 1,
      child: Material(
        color: AppColors.obsidian,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
          side: const BorderSide(color: AppColors.gold, width: 1.4),
        ),
        child: InkWell(
          key: const Key('bag_button'),
          borderRadius: BorderRadius.circular(16),
          onTap: disabled
              ? null
              : () => showInventoryDialog(
                  context,
                  gameState,
                  onChanged: onChanged,
                ),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
            child: Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                const Text('🎒', style: TextStyle(fontSize: 14)),
                const SizedBox(width: 6),
                const Text(
                  'ÇANTA',
                  style: TextStyle(
                    color: AppColors.gold,
                    fontSize: 11.5,
                    fontWeight: FontWeight.w900,
                    letterSpacing: 1.6,
                  ),
                ),
                const SizedBox(width: 6),
                Text(
                  '${gameState.bagUsed}/${gameState.bagSlots}',
                  style: const TextStyle(
                    color: AppColors.parchment,
                    fontSize: 11.5,
                    fontWeight: FontWeight.w700,
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _BarPillButton extends StatelessWidget {
  const _BarPillButton({
    required this.buttonKey,
    required this.label,
    required this.tooltip,
    required this.onTap,
  });

  final Key buttonKey;
  final String label;
  final String tooltip;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Tooltip(
      message: tooltip,
      child: Material(
        color: AppColors.obsidian,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
          side: const BorderSide(color: AppColors.goldDim, width: 1.2),
        ),
        child: InkWell(
          key: buttonKey,
          borderRadius: BorderRadius.circular(16),
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
            child: Text(
              label,
              style: const TextStyle(
                color: AppColors.gold,
                fontSize: 11.5,
                fontWeight: FontWeight.w700,
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _MenuButton extends StatelessWidget {
  const _MenuButton({required this.onTap});

  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Tooltip(
      message: 'Ana Menüye Dön',
      child: Material(
        color: AppColors.obsidian,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
          side: const BorderSide(color: AppColors.goldDim, width: 1.2),
        ),
        child: InkWell(
          key: const Key('game_menu_button'),
          borderRadius: BorderRadius.circular(16),
          onTap: onTap,
          child: const Padding(
            padding: EdgeInsets.symmetric(horizontal: 10, vertical: 5),
            child: Text(
              '↩ Menü',
              style: TextStyle(
                color: AppColors.parchmentDim,
                fontSize: 11.5,
                fontWeight: FontWeight.w700,
              ),
            ),
          ),
        ),
      ),
    );
  }
}
