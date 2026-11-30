/// Gotik çan ikonlu Ses Aç/Kapat düğmesi (Ana Menü ve oyun üst barı).
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/audio_service.dart';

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
              child: Container(
                width: size,
                height: size,
                alignment: Alignment.center,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: AppColors.obsidian,
                  border: Border.all(
                    color: muted ? AppColors.goldDim : AppColors.gold,
                    width: 1.4,
                  ),
                  boxShadow: muted
                      ? null
                      : const [
                          BoxShadow(color: AppColors.blood, blurRadius: 8),
                        ],
                ),
                child: Text(
                  muted ? '🔕' : '🔔',
                  key: Key(muted ? 'sound_off' : 'sound_on'),
                  style: TextStyle(fontSize: size * 0.5),
                ),
              ),
            ),
          ),
        );
      },
    );
  }
}
