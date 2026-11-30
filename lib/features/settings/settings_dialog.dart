/// Ses seviyeleri, daktilo yazı hızı ve metin ölçeği ayarlar penceresi.
library;

import 'package:flutter/material.dart';

import '../../core/app_settings.dart';
import '../../core/app_theme.dart';

Future<void> showSettingsDialog(BuildContext context) {
  return showDialog<void>(
    context: context,
    barrierColor: Colors.black87,
    builder: (_) => const SettingsDialog(),
  );
}

class SettingsDialog extends StatelessWidget {
  const SettingsDialog({super.key});

  static const List<String> _scaleLabels = ['Normal', 'Büyük', 'Çok Büyük'];

  @override
  Widget build(BuildContext context) {
    final settings = AppSettings.instance;
    return Dialog(
      key: const Key('settings_dialog'),
      backgroundColor: AppColors.charcoal,
      insetPadding: const EdgeInsets.all(16),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(8),
        side: const BorderSide(color: AppColors.gold, width: 2),
      ),
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 440),
        child: ListenableBuilder(
          listenable: settings,
          builder: (context, _) => SingleChildScrollView(
            padding: const EdgeInsets.all(18),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Text(
                  'AYARLAR',
                  textAlign: TextAlign.center,
                  style: TextStyle(
                    color: AppColors.gold,
                    fontSize: 18,
                    fontWeight: FontWeight.w900,
                    letterSpacing: 3,
                  ),
                ),
                const Divider(height: 22, color: AppColors.goldDim),
                _VolumeSlider(
                  sliderKey: const Key('slider_bgm'),
                  label: 'Müzik (BGM)',
                  value: settings.bgmVolume,
                  onChanged: settings.setBgmVolume,
                ),
                _VolumeSlider(
                  sliderKey: const Key('slider_ambient'),
                  label: 'Ortam Sesi',
                  value: settings.ambientVolume,
                  onChanged: settings.setAmbientVolume,
                ),
                _VolumeSlider(
                  sliderKey: const Key('slider_sfx'),
                  label: 'Ses Efektleri',
                  value: settings.sfxVolume,
                  onChanged: settings.setSfxVolume,
                ),
                const SizedBox(height: 10),
                const Text(
                  'Daktilo Yazı Hızı',
                  style: TextStyle(
                    color: AppColors.gold,
                    fontSize: 12.5,
                    fontWeight: FontWeight.w800,
                  ),
                ),
                const SizedBox(height: 6),
                Wrap(
                  spacing: 8,
                  runSpacing: 6,
                  children: [
                    for (final speed in TypingSpeed.values)
                      ChoiceChip(
                        key: Key('speed_${speed.key}'),
                        label: Text(speed.label),
                        selected: settings.typingSpeed == speed,
                        selectedColor: AppColors.blood,
                        labelStyle: TextStyle(
                          color: settings.typingSpeed == speed
                              ? AppColors.parchment
                              : AppColors.parchmentDim,
                          fontWeight: FontWeight.w700,
                        ),
                        side: BorderSide(
                          color: settings.typingSpeed == speed
                              ? AppColors.gold
                              : AppColors.goldDim,
                        ),
                        onSelected: (_) => settings.setTypingSpeed(speed),
                      ),
                  ],
                ),
                const SizedBox(height: 14),
                const Text(
                  'Metin Boyutu',
                  style: TextStyle(
                    color: AppColors.gold,
                    fontSize: 12.5,
                    fontWeight: FontWeight.w800,
                  ),
                ),
                const SizedBox(height: 6),
                Wrap(
                  spacing: 8,
                  runSpacing: 6,
                  children: [
                    for (var i = 0; i < AppSettings.textScaleOptions.length; i++)
                      ChoiceChip(
                        key: Key('scale_$i'),
                        label: Text(_scaleLabels[i]),
                        selected: (settings.textScale - AppSettings.textScaleOptions[i]).abs() < 0.02,
                        selectedColor: AppColors.blood,
                        labelStyle: TextStyle(
                          color: (settings.textScale - AppSettings.textScaleOptions[i]).abs() < 0.02
                              ? AppColors.parchment
                              : AppColors.parchmentDim,
                          fontWeight: FontWeight.w700,
                        ),
                        side: BorderSide(
                          color: (settings.textScale - AppSettings.textScaleOptions[i]).abs() < 0.02
                              ? AppColors.gold
                              : AppColors.goldDim,
                        ),
                        onSelected: (_) =>
                            settings.setTextScale(AppSettings.textScaleOptions[i]),
                      ),
                  ],
                ),
                const SizedBox(height: 18),
                Row(
                  children: [
                    TextButton(
                      key: const Key('settings_reset'),
                      onPressed: settings.resetDefaults,
                      child: const Text(
                        'Varsayılan',
                        style: TextStyle(color: AppColors.parchmentDim),
                      ),
                    ),
                    const Spacer(),
                    FilledButton(
                      key: const Key('settings_close'),
                      onPressed: () => Navigator.of(context).pop(),
                      child: const Text('Kapat'),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _VolumeSlider extends StatelessWidget {
  const _VolumeSlider({
    required this.sliderKey,
    required this.label,
    required this.value,
    required this.onChanged,
  });

  final Key sliderKey;
  final String label;
  final double value;
  final ValueChanged<double> onChanged;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          children: [
            Expanded(
              child: Text(
                label,
                style: const TextStyle(color: AppColors.parchment, fontSize: 13),
              ),
            ),
            Text(
              '%${(value * 100).round()}',
              style: const TextStyle(
                color: AppColors.gold,
                fontWeight: FontWeight.w800,
                fontSize: 12.5,
              ),
            ),
          ],
        ),
        Slider(
          key: sliderKey,
          value: value,
          activeColor: AppColors.gold,
          inactiveColor: AppColors.obsidian,
          onChanged: onChanged,
        ),
      ],
    );
  }
}
