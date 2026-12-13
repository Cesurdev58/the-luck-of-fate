/// "Eski basılı kitap" görsel dili: mürekkep siyahı sayfa, kemik rengi metin, pirinç vurgu,
/// kurumuş kan. Kutular yerine ince çizgi, süs ve boşlukla hiyerarşi kurulur.
library;

import 'package:flutter/material.dart';

/// Oyunun sabit renk paleti. (Adlar geriye dönük uyum için korunur.)
class AppColors {
  AppColors._();

  /// Sayfa zemini (mürekkep siyahı, hafif sıcak).
  static const Color obsidian = Color(0xFF0E0D0F);

  /// Yükseltilmiş yüzey (paneller, diyaloglar).
  static const Color charcoal = Color(0xFF17151A);
  static const Color charcoalLight = Color(0xFF221F24);

  /// Ana metin (kemik / eski kâğıt).
  static const Color parchment = Color(0xFFE4D9C0);
  static const Color parchmentDim = Color(0xFF9C927F);

  /// Kurumuş kan; zar ve tehlike.
  static const Color blood = Color(0xFF6E1B1B);
  static const Color bloodBright = Color(0xFFB0443A);

  /// Pirinç vurgu (eskiden parlak altın).
  static const Color gold = Color(0xFFBF9A55);
  static const Color goldDim = Color(0xFF5E4C2E);

  /// İnce ayırıcı çizgiler.
  static const Color hairline = Color(0x33BF9A55);

  static const Color water = Color(0xFF5F8DA6);
  static const Color food = Color(0xFFB07A45);
}

/// Metin yazı tipi (gövde): EB Garamond.
const String kSerifFont = 'EB Garamond';
const List<String> kSerifFallback = ['Georgia', 'Times New Roman', 'serif'];

/// Başlık / etiket yazı tipi: küçük harfleri küçük büyük harf (small caps) olan IM Fell English SC.
const String kDisplayFont = 'IM Fell English SC';

/// Logo ve büyük final başlıkları: gotik Pirata One.
const String kLogoFont = 'Pirata One';

/// Ortak metin stilleri.
class AppType {
  AppType._();

  /// Küçük-büyük harf etiket (GÜN, CAN, konuşan adı…).
  static TextStyle label({double size = 13, Color color = AppColors.gold, double spacing = 1.2}) => TextStyle(
        fontFamily: kDisplayFont,
        fontFamilyFallback: kSerifFallback,
        fontSize: size,
        letterSpacing: spacing,
        color: color,
        height: 1.15,
      );

  /// Sahne / pencere başlığı.
  static TextStyle title({double size = 26, Color color = AppColors.parchment}) => TextStyle(
        fontFamily: kDisplayFont,
        fontFamilyFallback: kSerifFallback,
        fontSize: size,
        color: color,
        height: 1.1,
        letterSpacing: 0.4,
      );

  /// Gövde metni.
  static TextStyle body({double size = 17, Color color = AppColors.parchment, FontStyle? style, double height = 1.5}) =>
      TextStyle(
        fontFamily: kSerifFont,
        fontFamilyFallback: kSerifFallback,
        fontSize: size,
        height: height,
        color: color,
        fontStyle: style,
      );
}

/// Ortasında küçük bir süs olan ince ayırıcı çizgi.
class OrnamentDivider extends StatelessWidget {
  const OrnamentDivider({super.key, this.glyph = '❦', this.color = AppColors.gold, this.padding = 10});

  final String glyph;
  final Color color;
  final double padding;

  @override
  Widget build(BuildContext context) {
    Widget line(bool left) => Expanded(
          child: Container(
            height: 1,
            decoration: BoxDecoration(
              gradient: LinearGradient(
                colors: left
                    ? [Colors.transparent, color.withValues(alpha: 0.45)]
                    : [color.withValues(alpha: 0.45), Colors.transparent],
              ),
            ),
          ),
        );
    return Padding(
      padding: EdgeInsets.symmetric(vertical: padding),
      child: Row(
        children: [
          line(true),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 10),
            child: Text(glyph, style: AppType.body(size: 19, color: color.withValues(alpha: 0.8), height: 1)),
          ),
          line(false),
        ],
      ),
    );
  }
}

/// Uygulamanın teması.
ThemeData buildAppTheme() {
  const scheme = ColorScheme.dark(
    primary: AppColors.gold,
    onPrimary: AppColors.obsidian,
    secondary: AppColors.blood,
    onSecondary: AppColors.parchment,
    error: AppColors.bloodBright,
    onError: AppColors.parchment,
    surface: AppColors.charcoal,
    onSurface: AppColors.parchment,
    outline: AppColors.goldDim,
  );

  const buttonLabel = TextStyle(
    fontFamily: kDisplayFont,
    fontFamilyFallback: kSerifFallback,
    fontSize: 17,
    letterSpacing: 1.1,
  );
  final square = RoundedRectangleBorder(borderRadius: BorderRadius.circular(2));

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
    splashFactory: InkRipple.splashFactory,
    appBarTheme: const AppBarTheme(
      backgroundColor: AppColors.obsidian,
      foregroundColor: AppColors.gold,
      elevation: 0,
    ),
    dialogTheme: DialogThemeData(
      backgroundColor: AppColors.charcoal,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(3),
        side: const BorderSide(color: AppColors.hairline),
      ),
      titleTextStyle: AppType.title(size: 22, color: AppColors.gold),
      contentTextStyle: AppType.body(size: 16),
    ),
    cardTheme: CardThemeData(
      color: AppColors.charcoal,
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(3),
        side: const BorderSide(color: AppColors.hairline),
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        foregroundColor: AppColors.parchment,
        side: const BorderSide(color: AppColors.goldDim),
        shape: square,
        textStyle: buttonLabel,
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 12),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        backgroundColor: AppColors.blood,
        foregroundColor: AppColors.parchment,
        disabledBackgroundColor: AppColors.charcoalLight,
        disabledForegroundColor: AppColors.parchmentDim,
        textStyle: buttonLabel,
        shape: square,
        padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 14),
      ),
    ),
    textButtonTheme: TextButtonThemeData(
      style: TextButton.styleFrom(
        foregroundColor: AppColors.gold,
        textStyle: buttonLabel.copyWith(fontSize: 16),
        shape: square,
      ),
    ),
    tooltipTheme: TooltipThemeData(
      decoration: BoxDecoration(
        color: AppColors.charcoalLight,
        border: Border.all(color: AppColors.hairline),
      ),
      textStyle: AppType.body(size: 13),
    ),
    snackBarTheme: SnackBarThemeData(
      backgroundColor: AppColors.charcoalLight,
      contentTextStyle: AppType.body(size: 15),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(2)),
    ),
  );
}
