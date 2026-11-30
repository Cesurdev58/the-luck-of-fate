/// Parşömen temalı envanter penceresi: ekipman, çanta slotları, depo ve hikâye eşyaları.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/audio_service.dart';
import '../../core/game_state.dart';
import '../../core/turkish_text.dart';
import '../../models/item_model.dart';

/// Parşömen paleti (açık zemin, koyu mürekkep).
class ParchmentColors {
  static const Color paper = Color(0xFFD9C8A1);
  static const Color paperDark = Color(0xFFC4AE80);
  static const Color ink = Color(0xFF2A1B0E);
  static const Color inkDim = Color(0xFF5B4630);
  static const Color seal = AppColors.blood;
}

Future<void> showInventoryDialog(
  BuildContext context,
  GameState gameState, {
  VoidCallback? onChanged,
}) {
  return showDialog<void>(
    context: context,
    barrierColor: Colors.black87,
    builder: (_) => InventoryDialog(gameState: gameState, onChanged: onChanged),
  );
}

class InventoryDialog extends StatelessWidget {
  const InventoryDialog({super.key, required this.gameState, this.onChanged});

  final GameState gameState;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    return Dialog(
      key: const Key('inventory_dialog'),
      backgroundColor: Colors.transparent,
      insetPadding: const EdgeInsets.all(14),
      child: ConstrainedBox(
        constraints: BoxConstraints(
          maxWidth: 480,
          maxHeight: MediaQuery.of(context).size.height * 0.88,
        ),
        child: Container(
          decoration: BoxDecoration(
            gradient: const LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomRight,
              colors: [ParchmentColors.paper, ParchmentColors.paperDark],
            ),
            borderRadius: BorderRadius.circular(6),
            border: Border.all(color: AppColors.goldDim, width: 3),
            boxShadow: const [BoxShadow(color: Colors.black, blurRadius: 24)],
          ),
          child: ListenableBuilder(
            listenable: gameState,
            builder: (context, _) => Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                _Header(gameState: gameState),
                const Divider(height: 1, color: AppColors.goldDim),
                Flexible(
                  child: SingleChildScrollView(
                    padding: const EdgeInsets.fromLTRB(16, 10, 16, 6),
                    child: InventoryBody(
                      gameState: gameState,
                      onChanged: onChanged,
                    ),
                  ),
                ),
                Padding(
                  padding: const EdgeInsets.fromLTRB(16, 4, 16, 12),
                  child: FilledButton(
                    key: const Key('inventory_close'),
                    style: FilledButton.styleFrom(
                      backgroundColor: ParchmentColors.seal,
                      foregroundColor: AppColors.parchment,
                    ),
                    onPressed: () => Navigator.of(context).pop(),
                    child: const Text('Kapat'),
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

class _Header extends StatelessWidget {
  const _Header({required this.gameState});

  final GameState gameState;

  @override
  Widget build(BuildContext context) {
    final tier = gameState.bagTier;
    return Padding(
      padding: const EdgeInsets.fromLTRB(16, 14, 16, 10),
      child: Row(
        children: [
          const Text('🎒', style: TextStyle(fontSize: 26)),
          const SizedBox(width: 10),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'ÇANTA',
                  style: TextStyle(
                    color: ParchmentColors.ink,
                    fontSize: 20,
                    fontWeight: FontWeight.w900,
                    letterSpacing: 4,
                  ),
                ),
                Text(
                  'Seviye ${tier.level} · ${tier.label} · ${gameState.bagUsed}/${tier.slots} slot',
                  key: const Key('bag_tier_label'),
                  style: const TextStyle(
                    color: ParchmentColors.inkDim,
                    fontStyle: FontStyle.italic,
                    fontSize: 12.5,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

/// Envanter içeriği (parşömen zemin üzerinde okunur koyu mürekkep renkleri).
class InventoryBody extends StatelessWidget {
  const InventoryBody({super.key, required this.gameState, this.onChanged});

  final GameState gameState;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    final bagItems = gameState.bagItems;
    final deposit = gameState.unequippedEquipment;
    final story = gameState.storyItems;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const _SectionTitle('EKİPMAN'),
        for (final slot in EquipSlot.values)
          _EquipRow(gameState: gameState, slot: slot, onChanged: onChanged),
        const SizedBox(height: 10),
        _SectionTitle('ÇANTA · ${gameState.bagUsed}/${gameState.bagSlots}'),
        ConsumableRows(
          gameState: gameState,
          items: bagItems,
          showEmpty: true,
          onChanged: onChanged,
        ),
        if (deposit.isNotEmpty) ...[
          const SizedBox(height: 10),
          const _SectionTitle('EKİPMAN DEPOSU'),
          for (final item in deposit)
            _ItemRow(
              item: item,
              action: OutlinedButton(
                key: Key('equip_${item.id}'),
                style: _inkButton,
                onPressed: () {
                  if (gameState.equip(item.id)) {
                    AudioService.instance.playSfx(Sfx.itemUse);
                    onChanged?.call();
                  }
                },
                child: const Text('Kuşan'),
              ),
            ),
        ],
        const SizedBox(height: 10),
        const _SectionTitle('HİKÂYE EŞYALARI · slot yemez'),
        if (story.isEmpty)
          const _Muted('Henüz hikâye eşyası yok.')
        else
          for (final s in story)
            Padding(
              padding: const EdgeInsets.symmetric(vertical: 3),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(s.emoji, style: const TextStyle(fontSize: 18)),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          s.name,
                          key: Key('story_item_${s.flag}'),
                          style: const TextStyle(
                            color: ParchmentColors.ink,
                            fontWeight: FontWeight.w800,
                            fontSize: 13.5,
                          ),
                        ),
                        Text(
                          s.description,
                          style: const TextStyle(
                            color: ParchmentColors.inkDim,
                            fontSize: 12,
                            height: 1.3,
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
      ],
    );
  }
}

final ButtonStyle _inkButton = OutlinedButton.styleFrom(
  foregroundColor: ParchmentColors.ink,
  side: const BorderSide(color: ParchmentColors.inkDim),
  padding: const EdgeInsets.symmetric(horizontal: 12),
  minimumSize: const Size(0, 34),
);

class _SectionTitle extends StatelessWidget {
  const _SectionTitle(this.text);

  final String text;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 4, top: 2),
      child: Text(
        text,
        style: const TextStyle(
          color: ParchmentColors.seal,
          fontSize: 12,
          fontWeight: FontWeight.w900,
          letterSpacing: 2.2,
        ),
      ),
    );
  }
}

class _Muted extends StatelessWidget {
  const _Muted(this.text);

  final String text;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.symmetric(vertical: 4),
    child: Text(
      text,
      style: const TextStyle(
        color: ParchmentColors.inkDim,
        fontStyle: FontStyle.italic,
        fontSize: 12.5,
      ),
    ),
  );
}

class _ItemRow extends StatelessWidget {
  const _ItemRow({required this.item, this.action});

  final ItemModel item;
  final Widget? action;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3),
      child: Row(
        children: [
          Text(item.emoji, style: const TextStyle(fontSize: 20)),
          const SizedBox(width: 8),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  item.name,
                  style: const TextStyle(
                    color: ParchmentColors.ink,
                    fontWeight: FontWeight.w800,
                    fontSize: 13.5,
                  ),
                ),
                Text(
                  item.effectSummary.isEmpty
                      ? item.description
                      : item.effectSummary,
                  style: const TextStyle(
                    color: ParchmentColors.inkDim,
                    fontSize: 12,
                    height: 1.3,
                  ),
                ),
              ],
            ),
          ),
          if (action != null) ...[const SizedBox(width: 8), action!],
        ],
      ),
    );
  }
}

class _EquipRow extends StatelessWidget {
  const _EquipRow({
    required this.gameState,
    required this.slot,
    this.onChanged,
  });

  final GameState gameState;
  final EquipSlot slot;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    final item = gameState.equippedIn(slot);
    return Container(
      margin: const EdgeInsets.symmetric(vertical: 3),
      padding: const EdgeInsets.all(8),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(4),
        border: Border.all(
          color: ParchmentColors.inkDim.withValues(alpha: 0.6),
        ),
        color: Colors.black.withValues(alpha: 0.06),
      ),
      child: Row(
        children: [
          Text(slot.emblem, style: const TextStyle(fontSize: 20)),
          const SizedBox(width: 8),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  toTurkishUpper(slot.label),
                  style: const TextStyle(
                    color: ParchmentColors.inkDim,
                    fontSize: 10.5,
                    letterSpacing: 1.4,
                    fontWeight: FontWeight.w700,
                  ),
                ),
                Text(
                  item == null ? 'Boş' : '${item.emoji} ${item.name}',
                  key: Key('equipped_${slot.key}'),
                  style: TextStyle(
                    color: item == null
                        ? ParchmentColors.inkDim
                        : ParchmentColors.ink,
                    fontWeight: FontWeight.w800,
                    fontStyle: item == null
                        ? FontStyle.italic
                        : FontStyle.normal,
                    fontSize: 13.5,
                  ),
                ),
                if (item != null && item.effectSummary.isNotEmpty)
                  Text(
                    item.effectSummary,
                    style: const TextStyle(
                      color: ParchmentColors.inkDim,
                      fontSize: 12,
                    ),
                  ),
              ],
            ),
          ),
          if (item != null)
            OutlinedButton(
              key: Key('unequip_${slot.key}'),
              style: _inkButton,
              onPressed: () {
                if (gameState.unequip(slot)) {
                  AudioService.instance.playSfx(Sfx.itemUse);
                  onChanged?.call();
                }
              },
              child: const Text('Çıkar'),
            ),
        ],
      ),
    );
  }
}

/// Çanta slotları: dolu satırlarda "Kullan" düğmesi, boş slotlar için soluk satır.
class ConsumableRows extends StatelessWidget {
  const ConsumableRows({
    super.key,
    required this.gameState,
    required this.items,
    this.showEmpty = false,
    this.onDark = false,
    this.onChanged,
  });

  final GameState gameState;
  final List<ItemModel> items;
  final bool showEmpty;

  /// Koyu zeminde (kamp ateşi) açık renkli yazı kullanır.
  final bool onDark;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    final ink = onDark ? AppColors.parchment : ParchmentColors.ink;
    final dim = onDark ? AppColors.parchmentDim : ParchmentColors.inkDim;
    final rows = <Widget>[];
    for (var i = 0; i < items.length; i++) {
      final item = items[i];
      rows.add(
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 3),
          child: Row(
            children: [
              Text(item.emoji, style: const TextStyle(fontSize: 20)),
              const SizedBox(width: 8),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      item.name,
                      style: TextStyle(
                        color: ink,
                        fontWeight: FontWeight.w800,
                        fontSize: 13.5,
                      ),
                    ),
                    Text(
                      item.effectSummary,
                      style: TextStyle(color: dim, fontSize: 12),
                    ),
                  ],
                ),
              ),
              const SizedBox(width: 8),
              OutlinedButton(
                key: Key('use_item_$i'),
                style: OutlinedButton.styleFrom(
                  foregroundColor: onDark
                      ? AppColors.gold
                      : ParchmentColors.ink,
                  side: BorderSide(
                    color: onDark ? AppColors.goldDim : ParchmentColors.inkDim,
                  ),
                  padding: const EdgeInsets.symmetric(horizontal: 12),
                  minimumSize: const Size(0, 34),
                ),
                onPressed: () {
                  if (gameState.useConsumable(i)) {
                    AudioService.instance.playSfx(Sfx.itemUse);
                    onChanged?.call();
                  }
                },
                child: const Text('Kullan'),
              ),
            ],
          ),
        ),
      );
    }
    if (showEmpty) {
      for (var i = items.length; i < gameState.bagSlots; i++) {
        rows.add(
          Container(
            margin: const EdgeInsets.symmetric(vertical: 2),
            padding: const EdgeInsets.symmetric(vertical: 6, horizontal: 10),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(4),
              border: Border.all(color: dim.withValues(alpha: 0.4)),
            ),
            child: Text(
              'Boş slot',
              style: TextStyle(
                color: dim,
                fontStyle: FontStyle.italic,
                fontSize: 12,
              ),
            ),
          ),
        );
      }
    }
    if (rows.isEmpty) {
      rows.add(
        Text(
          'Çantan boş.',
          style: TextStyle(
            color: dim,
            fontStyle: FontStyle.italic,
            fontSize: 12.5,
          ),
        ),
      );
    }
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: rows,
    );
  }
}
