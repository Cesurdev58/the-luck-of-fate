/// Sahne arka planı ve karakter portresi: PNG yoksa atmosferik fallback gösterir.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/turkish_text.dart';

/// `background_id` anahtar kelimelerine göre gradyan paleti seçer.
List<Color> backgroundPalette(String id) {
  final key = id.toLowerCase();
  if (key.contains('yangin') || key.contains('yanan') || key.contains('ates')) {
    return const [Color(0xFF1A0804), Color(0xFF6B2A0E), Color(0xFF120805)];
  }
  if (key.contains('firtina') || key.contains('ucurum')) {
    return const [Color(0xFF0A0D14), Color(0xFF283244), Color(0xFF0E1118)];
  }
  if (key.contains('gece') || key.contains('final_dongu')) {
    return const [Color(0xFF05060E), Color(0xFF16162B), Color(0xFF0B0A12)];
  }
  if (key.contains('final_huzur') || key.contains('koru') || key.contains('orman')) {
    return const [Color(0xFF0B1410), Color(0xFF243B2E), Color(0xFF0E1913)];
  }
  if (key.contains('final_gercek') || key.contains('sunak') || key.contains('hukum')) {
    return const [Color(0xFF171018), Color(0xFF472C2A), Color(0xFF140D12)];
  }
  if (key.contains('final_olum')) {
    return const [Color(0xFF180709), Color(0xFF4F1419), Color(0xFF100608)];
  }
  if (key.contains('manastir') || key.contains('sapel')) {
    return const [Color(0xFF131116), Color(0xFF3E3539), Color(0xFF161318)];
  }
  if (key.contains('mahzen') || key.contains('arsiv') || key.contains('tunel') || key.contains('sarnic')) {
    return const [Color(0xFF0B0C10), Color(0xFF262A32), Color(0xFF0E1014)];
  }
  if (key.contains('bataklik') || key.contains('sis') || key.contains('sazlik')) {
    return const [Color(0xFF0C1411), Color(0xFF2A3A33), Color(0xFF111A17)];
  }
  if (key.contains('mezarlik')) {
    return const [Color(0xFF0B0D0E), Color(0xFF30383A), Color(0xFF111415)];
  }
  if (key.contains('han') || key.contains('kulube') || key.contains('pazar') || key.contains('meydan')) {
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
  if (key.contains('yangin') || key.contains('yanan') || key.contains('ates')) {
    return Icons.local_fire_department;
  }
  if (key.contains('firtina')) return Icons.thunderstorm;
  if (key.contains('ucurum')) return Icons.terrain;
  if (key.contains('koru') || key.contains('orman')) return Icons.forest;
  if (key.contains('manastir') || key.contains('sapel') || key.contains('mezarlik')) {
    return Icons.church;
  }
  if (key.contains('sunak') || key.contains('hukum') || key.contains('final')) {
    return Icons.balance;
  }
  if (key.contains('arsiv')) return Icons.menu_book;
  if (key.contains('mahzen') || key.contains('tunel') || key.contains('sarnic')) {
    return Icons.vpn_key;
  }
  if (key.contains('bataklik') || key.contains('sis') || key.contains('sazlik')) {
    return Icons.cloud;
  }
  if (key.contains('kuyu')) return Icons.water_drop;
  if (key.contains('kopru')) return Icons.architecture;
  if (key.contains('kule')) return Icons.fort;
  if (key.contains('degirmen')) return Icons.settings;
  if (key.contains('han')) return Icons.local_bar;
  if (key.contains('pazar') || key.contains('meydan') || key.contains('carsi')) {
    return Icons.storefront;
  }
  if (key.contains('kulube')) return Icons.cottage;
  if (key.contains('ova') || key.contains('yol')) return Icons.landscape;
  return Icons.blur_on;
}

/// Atmosferik sahne görseli: kenarsız, alt kenarı sayfa zeminine erir (gradyan + vinyet + varsa PNG).
class SceneBackdrop extends StatelessWidget {
  const SceneBackdrop({
    super.key,
    required this.backgroundId,
    required this.assetPath,
    this.height = 190,
    this.child,
    this.fadeInto = AppColors.obsidian,
  });

  final String backgroundId;
  final String assetPath;
  final double height;
  final Widget? child;

  /// Alt kenarın eridiği renk (sayfa zemini).
  final Color fadeInto;

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: height,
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
          Image.asset(
            assetPath,
            fit: BoxFit.cover,
            errorBuilder: (_, _, _) => const SizedBox.shrink(),
          ),
          const DecoratedBox(
            decoration: BoxDecoration(
              gradient: RadialGradient(
                center: Alignment(0, -0.3),
                radius: 1.1,
                colors: [Colors.transparent, Color(0x99000000)],
              ),
            ),
          ),
          DecoratedBox(
            decoration: BoxDecoration(
              gradient: LinearGradient(
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
                stops: const [0, 0.45, 1],
                colors: [Colors.transparent, fadeInto.withValues(alpha: 0.25), fadeInto],
              ),
            ),
          ),
          ?child,
        ],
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
  if (key.contains('muhafiz') || key.contains('komutan') || key.contains('darya')) {
    return Icons.shield;
  }
  if (key.contains('rahibe')) return Icons.church;
  if (key.contains('yasli')) return Icons.elderly;
  if (key.contains('arsivci') || key.contains('simsar') || key.contains('marn')) {
    return Icons.menu_book;
  }
  if (key.contains('bekci') || key.contains('tunel') || key.contains('kacakci')) {
    return Icons.vpn_key;
  }
  if (key.contains('kayikci')) return Icons.sailing;
  if (key.contains('kervanci')) return Icons.local_shipping;
  if (key.contains('lonca') || key.contains('vael') || key.contains('yargic')) {
    return Icons.gavel;
  }
  if (key.contains('murit') || key.contains('basrahip') || key.contains('hukum')) {
    return Icons.auto_awesome;
  }
  if (key.contains('ot_toplayici')) return Icons.local_florist;
  if (key.contains('sifaci')) return Icons.healing;
  if (key.contains('rehber')) return Icons.explore;
  if (key.contains('ozan')) return Icons.music_note;
  if (key.contains('tas_ustasi')) return Icons.handyman;
  if (key.contains('tilsim')) return Icons.diamond;
  if (key.contains('pip')) return Icons.directions_run;
  if (key.contains('mira')) return Icons.face_3;
  if (key.contains('halk_sozcusu')) return Icons.campaign;
  return Icons.person;
}

String prettyName(String id) => characterDisplayName(id);

/// Kemerli karakter portresi (PNG yoksa adın baş harfi). İnce pirinç kontur, kalın çerçeve yok.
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
    final name = speaker ?? characterDisplayName(characterId);
    final arch = BorderRadius.only(
      topLeft: Radius.circular(size / 2),
      topRight: Radius.circular(size / 2),
      bottomLeft: const Radius.circular(2),
      bottomRight: const Radius.circular(2),
    );
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Container(
          width: size,
          height: size * 1.25,
          decoration: BoxDecoration(
            borderRadius: arch,
            border: Border.all(color: AppColors.gold.withValues(alpha: 0.55), width: 1),
            gradient: LinearGradient(
              begin: Alignment.topCenter,
              end: Alignment.bottomCenter,
              colors: [colors[1], colors[0]],
            ),
            boxShadow: const [BoxShadow(color: Colors.black, blurRadius: 14, spreadRadius: 1)],
          ),
          child: ClipRRect(
            borderRadius: arch,
            child: Stack(
              fit: StackFit.expand,
              children: [
                Center(
                  child: Text(
                    name.isEmpty ? '?' : name.characters.first,
                    style: AppType.title(size: size * 0.5, color: AppColors.parchment.withValues(alpha: 0.35)),
                  ),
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
        const SizedBox(height: 6),
        SizedBox(
          width: size + 30,
          child: Text(
            name,
            textAlign: TextAlign.center,
            maxLines: 2,
            overflow: TextOverflow.ellipsis,
            style: AppType.label(size: 13, color: AppColors.gold),
          ),
        ),
      ],
    );
  }
}
