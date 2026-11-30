/// Aktif Yoldaş (Companion) için gotik rozet.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/turkish_text.dart';
import '../../models/companion_model.dart';

export '../../models/companion_model.dart';

class CompanionBadge extends StatelessWidget {
  const CompanionBadge({super.key, required this.companion});

  final Companion companion;

  @override
  Widget build(BuildContext context) {
    return Container(
      key: const Key('companion_badge'),
      padding: const EdgeInsets.fromLTRB(4, 3, 12, 3),
      decoration: BoxDecoration(
        color: AppColors.obsidian,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppColors.gold, width: 1.4),
        boxShadow: const [
          BoxShadow(color: AppColors.blood, blurRadius: 6, spreadRadius: -1),
        ],
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(
            width: 26,
            height: 26,
            alignment: Alignment.center,
            decoration: BoxDecoration(
              color: AppColors.blood,
              shape: BoxShape.circle,
              border: Border.all(color: AppColors.goldDim),
            ),
            child: Text(companion.emblem, style: const TextStyle(fontSize: 13)),
          ),
          const SizedBox(width: 8),
          Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                toTurkishUpper(companion.name),
                style: const TextStyle(
                  color: AppColors.gold,
                  fontSize: 12,
                  fontWeight: FontWeight.w900,
                  letterSpacing: 1.6,
                  height: 1.1,
                ),
              ),
              Text(
                companion.expertise,
                style: const TextStyle(
                  color: AppColors.parchmentDim,
                  fontSize: 10,
                  fontStyle: FontStyle.italic,
                  height: 1.2,
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
