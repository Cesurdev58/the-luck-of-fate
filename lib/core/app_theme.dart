/// Grimdark / Parşömen & Obsidyen renk paleti ve Material teması.
library;

import 'package:flutter/material.dart';

/// Oyunun sabit renk paleti.
class AppColors {
  AppColors._();

  static const Color obsidian = Color(0xFF0F0E11);
  static const Color charcoal = Color(0xFF1A171D);
  static const Color charcoalLight = Color(0xFF26212B);
  static const Color parchment = Color(0xFFE6DEC8);
  static const Color parchmentDim = Color(0xFFA69D8B);
  static const Color blood = Color(0xFF8B1E24);
  static const Color bloodBright = Color(0xFFB5313A);
  static const Color gold = Color(0xFFC59B27);
  static const Color goldDim = Color(0xFF6E5719);
  static const Color water = Color(0xFF4F86A8);
  static const Color food = Color(0xFFB9743A);
}

/// Serif ağırlıklı, sistem fontlarına düşen gotik metin ailesi.
const String kSerifFont = 'Georgia';
const List<String> kSerifFallback = ['Times New Roman', 'serif'];

/// Uygulamanın karanlık orta çağ teması.
ThemeData buildAppTheme() {
  const scheme = ColorScheme.dark(
    primary: AppColors.gold,
    onPrimary: AppColors.obsidian,
    secondary: AppColors.blood,
    onSecondary: AppColors.parchment,
    error: AppColors.blood,
    onError: AppColors.parchment,
    surface: AppColors.charcoal,
    onSurface: AppColors.parchment,
  );

  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: AppColors.obsidian,
    fontFamily: kSerifFont,
    fontFamilyFallback: kSerifFallback,
    textTheme: ThemeData.dark().textTheme.apply(
      bodyColor: AppColors.parchment,
      displayColor: AppColors.parchment,
      fontFamily: kSerifFont,
      fontFamilyFallback: kSerifFallback,
    ),
    appBarTheme: const AppBarTheme(
      backgroundColor: AppColors.charcoal,
      foregroundColor: AppColors.gold,
      elevation: 0,
    ),
    cardTheme: CardThemeData(
      color: AppColors.charcoal,
      elevation: 2,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(8),
        side: const BorderSide(color: AppColors.goldDim),
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        foregroundColor: AppColors.parchment,
        side: const BorderSide(color: AppColors.gold),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(6)),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        backgroundColor: AppColors.gold,
        foregroundColor: AppColors.obsidian,
        textStyle: const TextStyle(fontWeight: FontWeight.w700),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(6)),
      ),
    ),
    snackBarTheme: const SnackBarThemeData(
      backgroundColor: AppColors.charcoalLight,
      contentTextStyle: TextStyle(color: AppColors.parchment),
    ),
  );
}
