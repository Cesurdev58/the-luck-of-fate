/// Seçim butonu: zar etiketi ve kaynak değişimi ipucu rozetleriyle.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../models/item_model.dart';
import '../../models/scene_model.dart';
import '../../models/skill_model.dart';

/// Bir [StatChanges] için `(-10 Altın)` biçiminde ipucu metinleri üretir.
/// `onlyCosts: true` ise yalnızca negatif bedelleri gösterir (keşif spoiler'ı gizlenir).
List<String> statHints(StatChanges c, {bool onlyCosts = false}) {
  String fmt(int v, String name) => '${v > 0 ? '+' : ''}$v $name';
  bool show(int v) => onlyCosts ? v < 0 : v != 0;
  return [
    if (show(c.health)) fmt(c.health, 'Can'),
    if (show(c.hunger)) fmt(c.hunger, 'Tokluk'),
    if (show(c.thirst)) fmt(c.thirst, 'Susuzluk'),
    if (show(c.gold)) fmt(c.gold, 'Altın'),
    if (show(c.fateTokens)) fmt(c.fateTokens, 'Kader Jetonu'),
  ];
}

class ChoiceButton extends StatelessWidget {
  const ChoiceButton({
    super.key,
    required this.choice,
    required this.enabled,
    required this.onPressed,
    this.bonus = 0,
  });

  final ChoiceModel choice;
  final bool enabled;
  final VoidCallback onPressed;

  /// Ekipman + yoldaş + yetenek toplam pasif zar bonusu (0 ise gösterilmez).
  final int bonus;

  @override
  Widget build(BuildContext context) {
    final isTrade = choice.requiredGold > 0 || choice.statChanges.gold < 0;
    final hints = statHints(choice.statChanges, onlyCosts: !isTrade);
    final grants = isTrade
        ? [
            for (final id in choice.grantItems)
              if (ItemCatalog.byId(id) != null) ItemCatalog.byId(id)!,
          ]
        : const <ItemModel>[];
    final reqItems = [
      for (final id in {...choice.requiredItems, ...choice.consumeItems})
        ItemCatalog.byId(id),
    ].whereType<ItemModel>().toList();
    return Opacity(
      opacity: enabled ? 1 : 0.5,
      child: Material(
        color: AppColors.charcoal,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(6),
          side: BorderSide(
            color: choice.requiresDice ? AppColors.blood : AppColors.gold,
            width: 1.5,
          ),
        ),
        child: InkWell(
          borderRadius: BorderRadius.circular(6),
          onTap: enabled ? onPressed : null,
          child: Padding(
            padding: const EdgeInsets.all(12),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  choice.text,
                  style: const TextStyle(
                    fontSize: 14.5,
                    height: 1.35,
                    color: AppColors.parchment,
                  ),
                ),
                if (choice.requiresDice ||
                    hints.isNotEmpty ||
                    grants.isNotEmpty ||
                    reqItems.isNotEmpty ||
                    choice.requiredSkills.isNotEmpty ||
                    choice.requiredUnlocks.isNotEmpty ||
                    choice.requiredGold > 0) ...[
                  const SizedBox(height: 7),
                  Wrap(
                    spacing: 6,
                    runSpacing: 4,
                    children: [
                      if (choice.requiresDice)
                        _Badge(
                          bonus != 0
                              ? '🎲 [d36 Zar At · ${bonus > 0 ? '+' : ''}$bonus Bonus]'
                              : '🎲 [d36 Zar At]',
                          fill: AppColors.blood,
                          text: AppColors.parchment,
                        ),
                      for (final h in hints)
                        _Badge(
                          '($h)',
                          fill: Colors.transparent,
                          text: h.startsWith('-')
                              ? AppColors.bloodBright
                              : AppColors.gold,
                          border: AppColors.goldDim,
                        ),
                      for (final g in grants)
                        _Badge(
                          '${g.emoji} ${g.name}',
                          fill: Colors.transparent,
                          text: AppColors.gold,
                          border: AppColors.goldDim,
                        ),
                      for (final req in reqItems)
                        _Badge(
                          choice.consumeItems.contains(req.id)
                              ? '${req.emoji} Harcar: ${req.name}'
                              : '${req.emoji} Gerekli: ${req.name}',
                          fill: Colors.transparent,
                          text: choice.consumeItems.contains(req.id)
                              ? AppColors.bloodBright
                              : AppColors.parchmentDim,
                          border: AppColors.goldDim,
                        ),
                      for (final sk in choice.requiredSkills)
                        _Badge(
                          '✦ ${SkillCatalog.byId(sk)?.name ?? sk}',
                          fill: Colors.transparent,
                          text: AppColors.parchmentDim,
                          border: AppColors.goldDim,
                        ),
                      for (final ul in choice.requiredUnlocks)
                        _Badge(
                          '🗝 ${ul == 'lockpick' ? 'Maymuncuk' : ul}',
                          fill: Colors.transparent,
                          text: AppColors.gold,
                          border: AppColors.goldDim,
                        ),
                      if (choice.requiredGold > 0)
                        _Badge(
                          'Gerekli: ${choice.requiredGold} Altın',
                          fill: Colors.transparent,
                          text: AppColors.parchmentDim,
                          border: AppColors.goldDim,
                        ),
                    ],
                  ),
                ],
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _Badge extends StatelessWidget {
  const _Badge(
    this.label, {
    required this.fill,
    required this.text,
    this.border,
  });

  final String label;
  final Color fill;
  final Color text;
  final Color? border;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
      decoration: BoxDecoration(
        color: fill,
        borderRadius: BorderRadius.circular(10),
        border: border == null ? null : Border.all(color: border!),
      ),
      child: Text(
        label,
        style: TextStyle(
          fontSize: 11.5,
          color: text,
          fontWeight: FontWeight.w700,
        ),
      ),
    );
  }
}
