/// Siyah kemik dokulu, altın rünlü 36 yüzlü zar çizimi.
library;

import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';

/// Zarın gövdesini (merkezde [child] ile) çizer ve [rotation] kadar döndürür.
class D36Die extends StatelessWidget {
  const D36Die({
    super.key,
    this.size = 160,
    this.rotation = 0,
    this.tilt = 0,
    this.glow = AppColors.gold,
    this.child,
  });

  final double size;

  /// Radyan cinsinden düzlem dönüşü.
  final double rotation;

  /// Radyan cinsinden 3B eğim (perspektif hissi).
  final double tilt;
  final Color glow;
  final Widget? child;

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: size,
      height: size,
      child: Stack(
        alignment: Alignment.center,
        children: [
          Transform(
            alignment: Alignment.center,
            transform: Matrix4.identity()
              ..setEntry(3, 2, 0.0012)
              ..rotateX(tilt)
              ..rotateZ(rotation),
            child: CustomPaint(
              size: Size.square(size),
              painter: _D36Painter(glow: glow),
            ),
          ),
          ?child,
        ],
      ),
    );
  }
}

class _D36Painter extends CustomPainter {
  _D36Painter({required this.glow});

  final Color glow;

  Path _polygon(Offset c, double r, int n, double offset) {
    final path = Path();
    for (var i = 0; i < n; i++) {
      final a = offset + i * 2 * math.pi / n;
      final p = Offset(c.dx + r * math.cos(a), c.dy + r * math.sin(a));
      if (i == 0) {
        path.moveTo(p.dx, p.dy);
      } else {
        path.lineTo(p.dx, p.dy);
      }
    }
    return path..close();
  }

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final r = size.width * 0.46;

    // Dış parıltı
    canvas.drawCircle(
      c,
      r * 1.02,
      Paint()
        ..color = glow.withValues(alpha: 0.18)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 14),
    );

    // Siyah kemik gövde
    final outer = _polygon(c, r, 12, -math.pi / 2);
    canvas.drawPath(
      outer,
      Paint()
        ..shader = const RadialGradient(
          colors: [Color(0xFF2E2A30), Color(0xFF0B0A0C)],
          center: Alignment(-0.3, -0.4),
        ).createShader(Rect.fromCircle(center: c, radius: r)),
    );

    // Yüzey çizgileri (facet)
    final inner = _polygon(c, r * 0.62, 12, -math.pi / 2 + math.pi / 12);
    final facet = Paint()
      ..color = AppColors.gold.withValues(alpha: 0.35)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1;
    canvas.drawPath(inner, facet);
    for (var i = 0; i < 12; i++) {
      final a = -math.pi / 2 + i * math.pi / 6;
      final b = a + math.pi / 12;
      canvas.drawLine(
        Offset(c.dx + r * math.cos(a), c.dy + r * math.sin(a)),
        Offset(c.dx + r * 0.62 * math.cos(b), c.dy + r * 0.62 * math.sin(b)),
        facet,
      );
      canvas.drawLine(
        Offset(
          c.dx + r * math.cos(a + math.pi / 6),
          c.dy + r * math.sin(a + math.pi / 6),
        ),
        Offset(c.dx + r * 0.62 * math.cos(b), c.dy + r * 0.62 * math.sin(b)),
        facet,
      );
    }

    // Altın rün işaretleri
    final rune = Paint()
      ..color = AppColors.gold
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.6
      ..strokeCap = StrokeCap.round;
    for (var i = 0; i < 12; i++) {
      final a = -math.pi / 2 + i * math.pi / 6 + math.pi / 12;
      final rr = r * 0.80;
      final p = Offset(c.dx + rr * math.cos(a), c.dy + rr * math.sin(a));
      final dir = Offset(math.cos(a), math.sin(a));
      final perp = Offset(-dir.dy, dir.dx);
      switch (i % 3) {
        case 0:
          canvas.drawLine(p - dir * 5, p + dir * 5, rune);
        case 1:
          canvas.drawLine(p - dir * 5 - perp * 3, p + dir * 5, rune);
          canvas.drawLine(p - dir * 5 + perp * 3, p + dir * 5, rune);
        default:
          canvas.drawLine(p - perp * 4, p + perp * 4, rune);
          canvas.drawLine(p - dir * 4, p + dir * 4, rune);
      }
    }

    // Altın kenar
    canvas.drawPath(
      outer,
      Paint()
        ..color = AppColors.gold
        ..style = PaintingStyle.stroke
        ..strokeWidth = 2.4
        ..strokeJoin = StrokeJoin.round,
    );
  }

  @override
  bool shouldRepaint(covariant _D36Painter oldDelegate) =>
      oldDelegate.glow != glow;
}
