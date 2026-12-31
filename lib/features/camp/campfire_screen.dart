/// Gün sonu Kamp Ateşi: gün özeti, erzak kullanımı, yetenek ağacı ve "Şafakla Yola Çık".
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../widgets/glyphs.dart';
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
            child: Column(
              key: const Key('campfire_screen'),
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const SizedBox(height: 8),
                const Center(child: GlyphIcon(Glyph.flame, size: 46, color: AppColors.food)),
                const SizedBox(height: 10),
                Text('Kamp Ateşi', textAlign: TextAlign.center, style: AppType.title(size: 34, color: AppColors.gold)),
                const SizedBox(height: 4),
                Text(
                  '$day. Gün Sona Erdi · „$dayTitle“',
                  textAlign: TextAlign.center,
                  style: AppType.body(size: 16, color: AppColors.parchmentDim, style: FontStyle.italic),
                ),
                const OrnamentDivider(padding: 14),
                const _Heading('GÜN ÖZETİ'),
                Wrap(
                  alignment: WrapAlignment.start,
                  spacing: 18,
                  runSpacing: 8,
                  children: [
                    _Stat('❤️ Can', '${gameState.health}'),
                    _Stat('🍖 Tokluk', '${gameState.hunger}'),
                    _Stat('💧 Susuzluk', '${gameState.thirst}'),
                    _Stat('🪙 Altın', '${gameState.gold}'),
                    _Stat('🎲 Jeton', '${gameState.fateTokens}/${gameState.fateTokenCap}'),
                    _Stat('📜 Bu günün sahnesi', '$visited'),
                  ],
                ),
                const SizedBox(height: 18),
                Container(
                  key: const Key('camp_skill_point_banner'),
                  padding: const EdgeInsets.symmetric(vertical: 10, horizontal: 14),
                  decoration: const BoxDecoration(
                    border: Border(
                      top: BorderSide(color: AppColors.hairline),
                      bottom: BorderSide(color: AppColors.hairline),
                    ),
                  ),
                  child: Text(
                    '+1 Yetenek Puanı kazandın · Kullanılabilir: ${gameState.skillPoints}',
                    textAlign: TextAlign.center,
                    style: AppType.label(size: 16, color: AppColors.gold, spacing: 0.8),
                  ),
                ),
                const SizedBox(height: 20),
                const _Heading('ERZAK · ÇANTADAN KULLAN'),
                ConsumableRows(
                  gameState: gameState,
                  items: gameState.bagItems,
                  onDark: true,
                  onChanged: onChanged,
                ),
                const SizedBox(height: 20),
                const _Heading('YETENEK AĞACI'),
                for (final branch in SkillBranch.values)
                  _BranchSection(gameState: gameState, branch: branch, onChanged: onChanged),
                const SizedBox(height: 18),
                FilledButton(
                  key: const Key('camp_continue'),
                  onPressed: () {
                    AudioService.instance.playSfx(Sfx.uiClick);
                    onContinue();
                  },
                  child: const Text('Şafakla Yola Çık'),
                ),
              ],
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
        padding: const EdgeInsets.only(bottom: 8),
        child: Text(text, style: AppType.label(size: 15, spacing: 2.2)),
      );
}

class _Stat extends StatelessWidget {
  const _Stat(this.label, this.value);

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    final (glyph, text) = splitLeadingEmoji(label);
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        if (glyph != null) ...[GlyphIcon(glyph, size: 15, color: AppColors.gold), const SizedBox(width: 6)],
        Text.rich(
          TextSpan(
            children: [
              TextSpan(text: '$text  ', style: AppType.body(size: 15, color: AppColors.parchmentDim)),
              TextSpan(text: value, style: AppType.body(size: 16).copyWith(fontWeight: FontWeight.w600)),
            ],
          ),
        ),
      ],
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
          Row(
            children: [
              EmojiGlyph(branch.emblem, size: 17, color: AppColors.parchment),
              const SizedBox(width: 8),
              Text(toTurkishUpper(branch.label), style: AppType.label(size: 15, color: AppColors.parchment, spacing: 2)),
            ],
          ),
          const SizedBox(height: 2),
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
        padding: const EdgeInsets.symmetric(vertical: 10),
        decoration: const BoxDecoration(
          border: Border(bottom: BorderSide(color: AppColors.hairline)),
        ),
        child: Row(
          children: [
            SizedBox(
              width: 34,
              child: Text(
                const ['I', 'II', 'III', 'IV'][(skill.tier - 1).clamp(0, 3)],
                style: AppType.label(size: 17, color: learned ? AppColors.bloodBright : color),
              ),
            ),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(skill.name, style: AppType.body(size: 17, color: color).copyWith(fontWeight: FontWeight.w600)),
                  Text(skill.description, style: AppType.body(size: 14.5, color: AppColors.parchmentDim, height: 1.3)),
                ],
              ),
            ),
            const SizedBox(width: 8),
            if (learned)
              Text('Öğrenildi', style: AppType.label(size: 13, color: AppColors.gold))
            else if (canLearn)
              OutlinedButton(
                key: Key('learn_${skill.id}'),
                style: OutlinedButton.styleFrom(
                  foregroundColor: AppColors.gold,
                  padding: const EdgeInsets.symmetric(horizontal: 14),
                  minimumSize: const Size(0, 36),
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
              const GlyphIcon(Glyph.key, size: 16, color: AppColors.goldDim),
          ],
        ),
      ),
    );
  }
}
