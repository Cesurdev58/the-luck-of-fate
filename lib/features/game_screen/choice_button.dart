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

const _roman = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];

/// Kitap tarzı seçim satırı: solda Roma rakamı (zarlıda kan kırmızısı), metin, altında küçük künye.
class ChoiceButton extends StatelessWidget {
  const ChoiceButton({
    super.key,
    required this.choice,
    required this.enabled,
    required this.onPressed,
    this.bonus = 0,
    this.index,
  });

  final ChoiceModel choice;
  final bool enabled;
  final VoidCallback onPressed;

  /// Ekipman + yoldaş + yetenek toplam pasif zar bonusu (0 ise gösterilmez).
  final int bonus;

  /// Listedeki sıra (0'dan); Roma rakamı olarak gösterilir.
  final int? index;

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
      for (final id in {...choice.requiredItems, ...choice.consumeItems}) ItemCatalog.byId(id),
    ].whereType<ItemModel>().toList();

    final dim = AppType.body(size: 14, color: AppColors.parchmentDim, style: FontStyle.italic, height: 1.3);
    final meta = <InlineSpan>[];
    void add(String t, [Color? c]) {
      if (meta.isNotEmpty) meta.add(TextSpan(text: '  ·  ', style: dim.copyWith(color: AppColors.goldDim)));
      meta.add(TextSpan(text: t, style: c == null ? dim : dim.copyWith(color: c)));
    }

    if (choice.requiresDice) {
      add(bonus != 0 ? '[d36 Zar At · ${bonus > 0 ? '+' : ''}$bonus Bonus]' : '[d36 Zar At]', AppColors.bloodBright);
    }
    for (final h in hints) {
      add('($h)', h.startsWith('-') ? AppColors.bloodBright : AppColors.gold);
    }
    for (final g in grants) {
      add(g.name, AppColors.gold);
    }
    for (final req in reqItems) {
      final consumes = choice.consumeItems.contains(req.id);
      add(consumes ? 'Harcar: ${req.name}' : 'Gerekli: ${req.name}', consumes ? AppColors.bloodBright : null);
    }
    for (final sk in choice.requiredSkills) {
      add('◆ ${SkillCatalog.byId(sk)?.name ?? sk}');
    }
    for (final ul in choice.requiredUnlocks) {
      add(ul == 'lockpick' ? 'Maymuncuk' : ul, AppColors.gold);
    }
    if (choice.requiredGold > 0) add('Gerekli: ${choice.requiredGold} Altın');

    final marker = index == null ? '❧' : '${_roman[index! % _roman.length]}.';
    final markerColor = choice.requiresDice ? AppColors.bloodBright : AppColors.gold;

    return Opacity(
      opacity: enabled ? 1 : 0.42,
      child: Material(
        type: MaterialType.transparency,
        child: InkWell(
          onTap: enabled ? onPressed : null,
          splashColor: AppColors.gold.withValues(alpha: 0.08),
          highlightColor: AppColors.gold.withValues(alpha: 0.05),
          child: Padding(
            padding: const EdgeInsets.symmetric(vertical: 11, horizontal: 4),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                SizedBox(
                  width: 38,
                  child: Padding(
                    padding: const EdgeInsets.only(top: 2),
                    child: Text(marker, style: AppType.label(size: 16, color: markerColor, spacing: 0.5)),
                  ),
                ),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(choice.text, style: AppType.body(size: 17, height: 1.38)),
                      if (meta.isNotEmpty) ...[
                        const SizedBox(height: 3),
                        Text.rich(TextSpan(children: meta)),
                      ],
                    ],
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
