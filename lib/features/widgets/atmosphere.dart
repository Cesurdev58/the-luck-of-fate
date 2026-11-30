/// Sahne arka planı ve karakter portresi: PNG yoksa atmosferik fallback gösterir.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';

/// `background_id` anahtar kelimelerine göre gradyan paleti seçer.
List<Color> backgroundPalette(String id) {
  final key = id.toLowerCase();
  if (key.contains('gece')) {
    return const [Color(0xFF05060E), Color(0xFF16162B), Color(0xFF0B0A12)];
  }
  if (key.contains('bataklik') || key.contains('sis')) {
    return const [Color(0xFF0C1411), Color(0xFF2A3A33), Color(0xFF111A17)];
  }
  if (key.contains('ates')) {
    return const [Color(0xFF1A0804), Color(0xFF6B2A0E), Color(0xFF120805)];
  }
  if (key.contains('mezarlik')) {
    return const [Color(0xFF0B0D0E), Color(0xFF30383A), Color(0xFF111415)];
  }
  if (key.contains('han') || key.contains('kulube')) {
    return const [Color(0xFF150D08), Color(0xFF5A3A22), Color(0xFF1B100A)];
  }
  if (key.contains('kuyu') || key.contains('kopru') || key.contains('kule')) {
    return const [Color(0xFF0E0F13), Color(0xFF3A3D49), Color(0xFF13141A)];
  }
  if (key.contains('kul')) {
    return const [Color(0xFF111010), Color(0xFF47423E), Color(0xFF1A1817)];
  }
  final h = key.codeUnits.fold<int>(7, (a, b) => (a * 31 + b) & 0xFFFFFF);
  final hue = (h % 360).toDouble();
  return [
    HSLColor.fromAHSL(1, hue, 0.25, 0.05).toColor(),
    HSLColor.fromAHSL(1, hue, 0.22, 0.2).toColor(),
    HSLColor.fromAHSL(1, hue, 0.2, 0.07).toColor(),
  ];
}

IconData backgroundIcon(String id) {
  final key = id.toLowerCase();
  if (key.contains('ates')) return Icons.local_fire_department;
  if (key.contains('bataklik') || key.contains('sis')) return Icons.cloud;
  if (key.contains('mezarlik')) return Icons.church;
  if (key.contains('kuyu')) return Icons.water_drop;
  if (key.contains('kopru')) return Icons.architecture;
  if (key.contains('kule')) return Icons.fort;
  if (key.contains('degirmen')) return Icons.settings;
  if (key.contains('han')) return Icons.local_bar;
  if (key.contains('kulube')) return Icons.cottage;
  if (key.contains('ova') || key.contains('yol')) return Icons.landscape;
  return Icons.blur_on;
}

/// Atmosferik sahne çerçevesi (gradyan + vinyet + varsa PNG).
class SceneBackdrop extends StatelessWidget {
  const SceneBackdrop({
    super.key,
    required this.backgroundId,
    required this.assetPath,
    this.height = 190,
    this.child,
  });

  final String backgroundId;
  final String assetPath;
  final double height;
  final Widget? child;

  @override
  Widget build(BuildContext context) {
    return Container(
      height: height,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(6),
        border: Border.all(color: AppColors.gold, width: 2),
        boxShadow: const [
          BoxShadow(
            color: Colors.black87,
            blurRadius: 12,
            offset: Offset(0, 4),
          ),
        ],
      ),
      child: ClipRRect(
        borderRadius: BorderRadius.circular(4),
        child: Stack(
          fit: StackFit.expand,
          children: [
            DecoratedBox(
              decoration: BoxDecoration(
                gradient: LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: backgroundPalette(backgroundId),
                ),
              ),
            ),
            Center(
              child: Icon(
                backgroundIcon(backgroundId),
                size: 84,
                color: AppColors.parchment.withValues(alpha: 0.08),
              ),
            ),
            Image.asset(
              assetPath,
              fit: BoxFit.cover,
              errorBuilder: (_, _, _) => const SizedBox.shrink(),
            ),
            const DecoratedBox(
              decoration: BoxDecoration(
                gradient: RadialGradient(
                  radius: 1.0,
                  colors: [Colors.transparent, Color(0xCC000000)],
                ),
              ),
            ),
            ?child,
          ],
        ),
      ),
    );
  }
}

IconData portraitIcon(String id) {
  final key = id.toLowerCase();
  if (key.contains('ciftci')) return Icons.grass;
  if (key.contains('cocuk')) return Icons.child_care;
  if (key.contains('hanci')) return Icons.sports_bar;
  if (key.contains('mezarci')) return Icons.hardware;
  if (key.contains('muhafiz')) return Icons.shield;
  if (key.contains('rahibe')) return Icons.church;
  if (key.contains('yasli')) return Icons.elderly;
  return Icons.person;
}

String prettyName(String id) {
  return id
      .split('_')
      .where((p) => p.isNotEmpty)
      .map((p) => p[0].toUpperCase() + p.substring(1))
      .join(' ');
}

/// Gotik çerçeveli karakter portre kartı (PNG yoksa ikonik placeholder).
class PortraitCard extends StatelessWidget {
  const PortraitCard({
    super.key,
    required this.characterId,
    required this.assetPath,
    this.speaker,
    this.size = 92,
  });

  final String characterId;
  final String assetPath;
  final String? speaker;
  final double size;

  @override
  Widget build(BuildContext context) {
    final colors = backgroundPalette(characterId);
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(
          width: size,
          height: size * 1.2,
          decoration: BoxDecoration(
            borderRadius: const BorderRadius.only(
              topLeft: Radius.circular(40),
              topRight: Radius.circular(40),
              bottomLeft: Radius.circular(6),
              bottomRight: Radius.circular(6),
            ),
            border: Border.all(color: AppColors.gold, width: 2),
            gradient: LinearGradient(
              begin: Alignment.topCenter,
              end: Alignment.bottomCenter,
              colors: [colors[1], colors[0]],
            ),
            boxShadow: const [BoxShadow(color: Colors.black87, blurRadius: 8)],
          ),
          child: ClipRRect(
            borderRadius: const BorderRadius.only(
              topLeft: Radius.circular(38),
              topRight: Radius.circular(38),
              bottomLeft: Radius.circular(4),
              bottomRight: Radius.circular(4),
            ),
            child: Stack(
              fit: StackFit.expand,
              children: [
                Icon(
                  portraitIcon(characterId),
                  size: size * 0.6,
                  color: AppColors.parchment.withValues(alpha: 0.75),
                ),
                Image.asset(
                  assetPath,
                  fit: BoxFit.cover,
                  errorBuilder: (_, _, _) => const SizedBox.shrink(),
                ),
              ],
            ),
          ),
        ),
        const SizedBox(height: 4),
        SizedBox(
          width: size + 24,
          child: Text(
            speaker ?? prettyName(characterId),
            textAlign: TextAlign.center,
            maxLines: 2,
            overflow: TextOverflow.ellipsis,
            style: const TextStyle(
              color: AppColors.gold,
              fontSize: 11,
              fontWeight: FontWeight.w700,
            ),
          ),
        ),
      ],
    );
  }
}
