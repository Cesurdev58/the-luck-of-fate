/// Kazınmış çan ikonlu Ses Aç/Kapat düğmesi (Ana Menü ve oyun üst barı).
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/audio_service.dart';
import 'glyphs.dart';

class SoundToggleButton extends StatelessWidget {
  const SoundToggleButton({super.key, this.audio, this.size = 34});

  /// Test için özel servis; verilmezse paylaşılan örnek kullanılır.
  final AudioService? audio;
  final double size;

  @override
  Widget build(BuildContext context) {
    final service = audio ?? AudioService.instance;
    return ListenableBuilder(
      listenable: service,
      builder: (context, _) {
        final muted = service.muted;
        return Tooltip(
          message: muted ? 'Sesi Aç' : 'Sesi Kapat',
          child: Semantics(
            button: true,
            label: muted ? 'Sesi Aç' : 'Sesi Kapat',
            child: GestureDetector(
              key: const Key('sound_toggle'),
              behavior: HitTestBehavior.opaque,
              onTap: () async {
                await service.toggleMute();
                if (!service.muted) {
                  await service.playSfx(Sfx.uiClick);
                }
              },
              child: SizedBox(
                width: size,
                height: size,
                child: Center(
                  child: GlyphIcon(
                    muted ? Glyph.bellOff : Glyph.bell,
                    key: Key(muted ? 'sound_off' : 'sound_on'),
                    size: size * 0.56,
                    color: muted ? AppColors.parchmentDim : AppColors.gold,
                  ),
                ),
              ),
            ),
          ),
        );
      },
    );
  }
}
