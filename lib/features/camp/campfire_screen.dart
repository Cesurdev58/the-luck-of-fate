/// Gün sonu Kamp Ateşi: gün özeti, erzak kullanımı, yetenek ağacı ve "Şafakla Yola Çık".
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/audio_service.dart';
import '../../core/game_state.dart';
import '../../core/story_repository.dart';
import '../../core/turkish_text.dart';
import '../../models/skill_model.dart';
import '../inventory/inventory_dialog.dart';

class CampfireScreen extends StatelessWidget {
  const CampfireScreen({
    super.key,
    required this.gameState,
    required this.day,
    required this.dayTitle,
    required this.onContinue,
    this.onChanged,
  });

  final GameState gameState;
  final int day;
  final String dayTitle;
  final VoidCallback onContinue;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: gameState,
      builder: (context, _) {
        final visited = gameState.visitedSceneIds
            .where((id) => StoryRepository.dayOfSceneId(id) == day)
            .length;
        return Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 560),
            child: Container(
              key: const Key('campfire_screen'),
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                color: AppColors.charcoal,
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: AppColors.gold, width: 2),
                boxShadow: const [
                  BoxShadow(color: Colors.black, blurRadius: 18),
                ],
              ),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  const Center(
                    child: Text('🔥', style: TextStyle(fontSize: 46)),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'KAMP ATEŞİ',
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      color: AppColors.gold,
                      fontSize: 22,
                      fontWeight: FontWeight.w900,
                      letterSpacing: 5,
                    ),
                  ),
                  const SizedBox(height: 4),
                  Text(
                    '$day. Gün Sona Erdi · „$dayTitle“',
                    textAlign: TextAlign.center,
                    style: const TextStyle(
                      color: AppColors.parchmentDim,
                      fontStyle: FontStyle.italic,
                    ),
                  ),
                  const Divider(height: 24, color: AppColors.goldDim),
                  const _Heading('GÜN ÖZETİ'),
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
                      _Stat('📜 Bu günün sahnesi', '$visited'),
                    ],
                  ),
                  const SizedBox(height: 14),
                  Container(
                    key: const Key('camp_skill_point_banner'),
                    padding: const EdgeInsets.symmetric(
                      vertical: 8,
                      horizontal: 12,
                    ),
                    decoration: BoxDecoration(
                      color: AppColors.blood.withValues(alpha: 0.35),
                      borderRadius: BorderRadius.circular(6),
                      border: Border.all(color: AppColors.gold),
                    ),
                    child: Text(
                      '✦ +1 Yetenek Puanı kazandın · Kullanılabilir: ${gameState.skillPoints}',
                      textAlign: TextAlign.center,
                      style: const TextStyle(
                        color: AppColors.gold,
                        fontWeight: FontWeight.w800,
                      ),
                    ),
                  ),
                  const SizedBox(height: 16),
                  const _Heading('ERZAK · ÇANTADAN KULLAN'),
                  ConsumableRows(
                    gameState: gameState,
                    items: gameState.bagItems,
                    onDark: true,
                    onChanged: onChanged,
                  ),
                  const SizedBox(height: 16),
                  const _Heading('YETENEK AĞACI'),
                  for (final branch in SkillBranch.values)
                    _BranchSection(
                      gameState: gameState,
                      branch: branch,
                      onChanged: onChanged,
                    ),
                  const SizedBox(height: 18),
                  FilledButton(
                    key: const Key('camp_continue'),
                    style: FilledButton.styleFrom(
                      backgroundColor: AppColors.blood,
                      foregroundColor: AppColors.parchment,
                      padding: const EdgeInsets.symmetric(vertical: 14),
                    ),
                    onPressed: () {
                      AudioService.instance.playSfx(Sfx.uiClick);
                      onContinue();
                    },
                    child: const Text(
                      'Şafakla Yola Çık',
                      style: TextStyle(
                        fontWeight: FontWeight.w800,
                        letterSpacing: 1,
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        );
      },
    );
  }
}

class _Heading extends StatelessWidget {
  const _Heading(this.text);

  final String text;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(bottom: 6),
    child: Text(
      text,
      style: const TextStyle(
        color: AppColors.gold,
        fontSize: 12.5,
        fontWeight: FontWeight.w900,
        letterSpacing: 2.4,
      ),
    ),
  );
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

class _BranchSection extends StatelessWidget {
  const _BranchSection({
    required this.gameState,
    required this.branch,
    this.onChanged,
  });

  final GameState gameState;
  final SkillBranch branch;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            '${branch.emblem}  ${toTurkishUpper(branch.label)}',
            style: const TextStyle(
              color: AppColors.parchment,
              fontWeight: FontWeight.w800,
              letterSpacing: 2,
              fontSize: 13,
            ),
          ),
          const SizedBox(height: 4),
          for (final skill in SkillCatalog.ofBranch(branch))
            _SkillTile(
              gameState: gameState,
              skill: skill,
              onChanged: onChanged,
            ),
        ],
      ),
    );
  }
}

class _SkillTile extends StatelessWidget {
  const _SkillTile({
    required this.gameState,
    required this.skill,
    this.onChanged,
  });

  final GameState gameState;
  final SkillModel skill;
  final VoidCallback? onChanged;

  @override
  Widget build(BuildContext context) {
    final learned = gameState.hasSkill(skill.id);
    final canLearn = gameState.canLearnSkill(skill.id);
    final locked = !learned && !canLearn;
    final color = learned
        ? AppColors.gold
        : (locked ? AppColors.parchmentDim : AppColors.parchment);
    return Opacity(
      opacity: locked ? 0.55 : 1,
      child: Container(
        key: Key('skill_${skill.id}'),
        margin: const EdgeInsets.symmetric(vertical: 3),
        padding: const EdgeInsets.all(10),
        decoration: BoxDecoration(
          color: learned
              ? AppColors.blood.withValues(alpha: 0.25)
              : AppColors.obsidian,
          borderRadius: BorderRadius.circular(5),
          border: Border.all(
            color: learned ? AppColors.gold : AppColors.goldDim,
          ),
        ),
        child: Row(
          children: [
            Container(
              width: 26,
              height: 26,
              alignment: Alignment.center,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                border: Border.all(color: color),
              ),
              child: Text(
                '${skill.tier}',
                style: TextStyle(color: color, fontWeight: FontWeight.w900),
              ),
            ),
            const SizedBox(width: 10),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    skill.name,
                    style: TextStyle(
                      color: color,
                      fontWeight: FontWeight.w800,
                      fontSize: 14,
                    ),
                  ),
                  Text(
                    skill.description,
                    style: const TextStyle(
                      color: AppColors.parchmentDim,
                      fontSize: 12,
                      height: 1.3,
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(width: 8),
            if (learned)
              const Text(
                '✓ Öğrenildi',
                style: TextStyle(color: AppColors.gold, fontSize: 11.5),
              )
            else if (canLearn)
              OutlinedButton(
                key: Key('learn_${skill.id}'),
                style: OutlinedButton.styleFrom(
                  foregroundColor: AppColors.gold,
                  side: const BorderSide(color: AppColors.gold),
                  padding: const EdgeInsets.symmetric(horizontal: 12),
                  minimumSize: const Size(0, 34),
                ),
                onPressed: () {
                  if (gameState.learnSkill(skill.id)) {
                    AudioService.instance.playSfx(Sfx.diceGood);
                    onChanged?.call();
                  }
                },
                child: const Text('Öğren'),
              )
            else
              const Text('🔒', style: TextStyle(fontSize: 14)),
          ],
        ),
      ),
    );
  }
}
