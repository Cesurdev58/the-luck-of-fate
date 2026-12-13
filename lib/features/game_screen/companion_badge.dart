/// Aktif Yoldaş (Companion) satırı: sahne başlığının altında sade bir künye.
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
    return Row(
      key: const Key('companion_badge'),
      mainAxisSize: MainAxisSize.min,
      crossAxisAlignment: CrossAxisAlignment.baseline,
      textBaseline: TextBaseline.alphabetic,
      children: [
        Text('Yoldaş', style: AppType.label(size: 12, color: AppColors.parchmentDim)),
        const SizedBox(width: 8),
        Text(toTurkishUpper(companion.name), style: AppType.label(size: 13, color: AppColors.gold, spacing: 1.6)),
        const SizedBox(width: 8),
        Flexible(
          child: Text(
            companion.expertise,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: AppType.body(size: 14, color: AppColors.parchmentDim, style: FontStyle.italic, height: 1.2),
          ),
        ),
      ],
    );
  }
}
