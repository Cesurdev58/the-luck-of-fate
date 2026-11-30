/// Gün sonu özet kartı ve final (ölüm / son) paneli.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/game_state.dart';
import '../../models/companion_model.dart';
import '../../models/scene_model.dart';
import '../widgets/atmosphere.dart';
import '../widgets/d36_die.dart';

class ChapterEndCard extends StatelessWidget {
  const ChapterEndCard({
    super.key,
    required this.day,
    required this.dayTitle,
    required this.gameState,
    required this.onExit,
    this.dayComplete = true,
  });

  /// `true`: günün tüm sahneleri bitti (sonraki gün henüz yok).
  /// `false`: gün yarım yazılmış; sonraki sahne aynı günde ama henüz eklenmemiş.
  final bool dayComplete;
  final int day;
  final String dayTitle;
  final GameState gameState;
  final VoidCallback onExit;

  static const Map<int, String> _daySummaries = {
    1: 'Sisli Bataklık Sınırına Ulaştın',
    2: 'Kervan Kavşağı Surlarına Ulaştın',
    3: 'Fısıltı Korusu\'nun Eşiğine Ulaştın',
    4: 'Fısıltı Korusu\'nun Kalbine İlerledin',
    5: 'Kırık Köprü\'nün Eşiğine Ulaştın',
    6: 'Siyah Kule\'nin Kapısına Ulaştın',
  };

  @override
  Widget build(BuildContext context) {
    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 520),
        child: Container(
          padding: const EdgeInsets.all(22),
          decoration: BoxDecoration(
            color: AppColors.charcoal,
            borderRadius: BorderRadius.circular(8),
            border: Border.all(color: AppColors.gold, width: 2),
            boxShadow: const [BoxShadow(color: Colors.black, blurRadius: 18)],
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Center(child: D36Die(size: 84)),
              const SizedBox(height: 12),
              Text(
                dayComplete
                    ? '$day. Gün Tamamlandı'
                    : '$day. Gün — İlk Yarı Tamamlandı',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  color: AppColors.gold,
                  fontSize: 24,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 1.2,
                ),
              ),
              const SizedBox(height: 6),
              Text(
                '„$dayTitle“',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  color: AppColors.parchmentDim,
                  fontStyle: FontStyle.italic,
                ),
              ),
              const SizedBox(height: 12),
              Text(
                _daySummaries[day] ?? 'Yolculuk sürüyor',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  fontSize: 18,
                  color: AppColors.parchment,
                ),
              ),
              const SizedBox(height: 4),
              Text(
                dayComplete ? '${day + 1}. Gün Yakında' : 'Devamı Yakında',
                textAlign: TextAlign.center,
                style: const TextStyle(
                  color: AppColors.bloodBright,
                  fontWeight: FontWeight.w800,
                  letterSpacing: 2,
                ),
              ),
              const Divider(height: 28, color: AppColors.goldDim),
              Wrap(
                alignment: WrapAlignment.center,
                spacing: 14,
                runSpacing: 6,
                children: [
                  _Stat('❤️ Can', '${gameState.health}'),
                  _Stat('🍖 Tokluk', '${gameState.hunger}'),
                  _Stat('💧 Susuzluk', '${gameState.thirst}'),
                  _Stat('🪙 Altın', '${gameState.gold}'),
                  _Stat(
                    '🎲 Jeton',
                    '${gameState.fateTokens}/${gameState.fateTokenCap}',
                  ),
                  _Stat('✦ Yetenek', '${gameState.skills.length}'),
                  _Stat('📜 Sahne', '${gameState.visitedSceneIds.length}'),
                ],
              ),
              const SizedBox(height: 20),
              FilledButton(
                onPressed: onExit,
                child: const Text('Ana Menüye Dön'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _Stat extends StatelessWidget {
  const _Stat(this.label, this.value);

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    return Text.rich(
      TextSpan(
        children: [
          TextSpan(
            text: '$label: ',
            style: const TextStyle(color: AppColors.parchmentDim, fontSize: 13),
          ),
          TextSpan(
            text: value,
            style: const TextStyle(
              color: AppColors.gold,
              fontWeight: FontWeight.w800,
              fontSize: 13,
            ),
          ),
        ],
      ),
    );
  }
}

class EndingPanel extends StatelessWidget {
  const EndingPanel({
    super.key,
    required this.ending,
    required this.scene,
    required this.onExit,
    this.gameState,
    this.onRestart,
  });

  final EndingType ending;
  final SceneModel? scene;
  final VoidCallback onExit;
  final GameState? gameState;
  final VoidCallback? onRestart;

  @override
  Widget build(BuildContext context) {
    final isDeath = ending == EndingType.death;
    final color = isDeath ? AppColors.bloodBright : AppColors.gold;
    final hasSceneEnding = scene != null && scene!.isEnding;
    final deathReason = gameState?.deathReason;
    final companion = gameState == null
        ? null
        : Companion.fromFlags(gameState!.flags);
    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 540),
        child: Container(
          padding: const EdgeInsets.all(22),
          decoration: BoxDecoration(
            color: AppColors.charcoal,
            borderRadius: BorderRadius.circular(8),
            border: Border.all(color: color, width: 2),
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Text(
                isDeath ? 'KADER SENİ ALDI' : 'FİNAL',
                textAlign: TextAlign.center,
                style: TextStyle(
                  color: color,
                  fontSize: 22,
                  fontWeight: FontWeight.w900,
                  letterSpacing: 3,
                ),
              ),
              const SizedBox(height: 4),
              Text(
                ending.label,
                textAlign: TextAlign.center,
                style: const TextStyle(color: AppColors.parchmentDim),
              ),
              const SizedBox(height: 14),
              if (hasSceneEnding) ...[
                SceneBackdrop(
                  backgroundId: scene!.backgroundId,
                  assetPath: scene!.backgroundAssetPath,
                  height: 150,
                ),
                const SizedBox(height: 14),
                for (final line in scene!.dialogue)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 8),
                    child: Text(
                      line.text,
                      textAlign: TextAlign.center,
                      style: const TextStyle(height: 1.5),
                    ),
                  ),
              ] else ...[
                if (deathReason != null) ...[
                  Text(
                    deathReason,
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      color: color,
                      fontWeight: FontWeight.w700,
                      height: 1.45,
                    ),
                  ),
                  const SizedBox(height: 8),
                ],
                const Text(
                  'Drakmor’un sisleri yolculuğunu yuttu. Zar bir kez daha atılacak…',
                  textAlign: TextAlign.center,
                  style: TextStyle(height: 1.5, fontStyle: FontStyle.italic),
                ),
              ],
              if (gameState != null) ...[
                const Divider(height: 24, color: AppColors.goldDim),
                Wrap(
                  alignment: WrapAlignment.center,
                  spacing: 14,
                  runSpacing: 6,
                  children: [
                    _Stat('📅 Gün', '${gameState!.currentDay}'),
                    _Stat('📜 Sahne', '${gameState!.visitedSceneIds.length}'),
                    _Stat('🪙 Altın', '${gameState!.gold}'),
                    _Stat('✦ Yetenek', '${gameState!.skills.length}'),
                    _Stat('🏴 Bayrak', '${gameState!.flags.length}'),
                    if (companion != null)
                      _Stat(companion.emblem, companion.name),
                  ],
                ),
              ],
              const SizedBox(height: 18),
              if (onRestart != null) ...[
                FilledButton(
                  key: const Key('ending_restart'),
                  onPressed: onRestart,
                  child: const Text('Yeni Yolculuğa Başla'),
                ),
                const SizedBox(height: 10),
                OutlinedButton(
                  onPressed: onExit,
                  child: const Text('Ana Menüye Dön'),
                ),
              ] else
                FilledButton(
                  onPressed: onExit,
                  child: const Text('Ana Menüye Dön'),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
