/// Kazınmış çizgi tarzı oyun ikonları (emoji yerine). Paketsiz, CustomPainter ile.
library;

import 'dart:math' as math;

import 'package:flutter/material.dart';

enum Glyph { heart, loaf, drop, coin, die, satchel, book, cog, door, key, skull, flame, star, bell, bellOff, sword, shield, amulet, flask, mask }

class GlyphIcon extends StatelessWidget {
  const GlyphIcon(this.glyph, {super.key, this.size = 18, this.color = const Color(0xFFBF9A55), this.semanticLabel});

  final Glyph glyph;
  final double size;
  final Color color;
  final String? semanticLabel;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      label: semanticLabel,
      child: SizedBox.square(
        dimension: size,
        child: CustomPaint(painter: _GlyphPainter(glyph, color)),
      ),
    );
  }
}

class _GlyphPainter extends CustomPainter {
  _GlyphPainter(this.glyph, this.color);

  final Glyph glyph;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final s = size.width;
    final stroke = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeWidth = math.max(1.2, s * 0.085)
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round;
    final fill = Paint()
      ..color = color
      ..style = PaintingStyle.fill;
    Offset p(double x, double y) => Offset(x * s, y * s);

    switch (glyph) {
      case Glyph.heart:
        final path = Path()
          ..moveTo(s * .5, s * .86)
          ..cubicTo(s * .1, s * .58, s * .06, s * .34, s * .2, s * .22)
          ..cubicTo(s * .32, s * .12, s * .45, s * .18, s * .5, s * .3)
          ..cubicTo(s * .55, s * .18, s * .68, s * .12, s * .8, s * .22)
          ..cubicTo(s * .94, s * .34, s * .9, s * .58, s * .5, s * .86)
          ..close();
        canvas.drawPath(path, stroke);
        canvas.drawLine(p(.5, .42), p(.5, .64), stroke..strokeWidth = stroke.strokeWidth * .7);
      case Glyph.loaf:
        final path = Path()
          ..moveTo(s * .1, s * .7)
          ..quadraticBezierTo(s * .08, s * .3, s * .5, s * .28)
          ..quadraticBezierTo(s * .92, s * .3, s * .9, s * .7)
          ..close();
        canvas.drawPath(path, stroke);
        for (final x in [.33, .5, .67]) {
          canvas.drawLine(p(x - .05, .46), p(x + .04, .38), stroke);
        }
      case Glyph.drop:
        final path = Path()
          ..moveTo(s * .5, s * .1)
          ..cubicTo(s * .72, s * .4, s * .82, s * .55, s * .78, s * .66)
          ..arcToPoint(p(.22, .66), radius: Radius.circular(s * .29))
          ..cubicTo(s * .18, s * .55, s * .28, s * .4, s * .5, s * .1)
          ..close();
        canvas.drawPath(path, stroke);
        canvas.drawArc(Rect.fromCircle(center: p(.5, .64), radius: s * .14), math.pi * .6, math.pi * .5, false, stroke);
      case Glyph.coin:
        canvas.drawCircle(p(.5, .5), s * .38, stroke);
        canvas.drawCircle(p(.5, .5), s * .24, stroke..strokeWidth = stroke.strokeWidth * .6);
        canvas.drawLine(p(.5, .36), p(.5, .64), stroke);
      case Glyph.die:
        final hex = Path();
        for (var i = 0; i < 6; i++) {
          final a = math.pi / 6 + i * math.pi / 3;
          final o = Offset(s * .5 + math.cos(a) * s * .4, s * .5 + math.sin(a) * s * .4);
          i == 0 ? hex.moveTo(o.dx, o.dy) : hex.lineTo(o.dx, o.dy);
        }
        hex.close();
        canvas.drawPath(hex, stroke);
        final inner = Path()
          ..moveTo(s * .5, s * .26)
          ..lineTo(s * .7, s * .62)
          ..lineTo(s * .3, s * .62)
          ..close();
        canvas.drawPath(inner, stroke..strokeWidth = stroke.strokeWidth * .7);
      case Glyph.satchel:
        final body = RRect.fromRectAndRadius(Rect.fromLTRB(s * .14, s * .36, s * .86, s * .86), Radius.circular(s * .08));
        canvas.drawRRect(body, stroke);
        canvas.drawArc(Rect.fromLTRB(s * .3, s * .14, s * .7, s * .52), math.pi, math.pi, false, stroke);
        final flap = Path()
          ..moveTo(s * .14, s * .44)
          ..lineTo(s * .5, s * .62)
          ..lineTo(s * .86, s * .44);
        canvas.drawPath(flap, stroke);
        canvas.drawCircle(p(.5, .66), s * .04, fill);
      case Glyph.book:
        final l = Path()
          ..moveTo(s * .5, s * .26)
          ..quadraticBezierTo(s * .32, s * .16, s * .1, s * .2)
          ..lineTo(s * .1, s * .78)
          ..quadraticBezierTo(s * .32, s * .74, s * .5, s * .84)
          ..quadraticBezierTo(s * .68, s * .74, s * .9, s * .78)
          ..lineTo(s * .9, s * .2)
          ..quadraticBezierTo(s * .68, s * .16, s * .5, s * .26)
          ..lineTo(s * .5, s * .84);
        canvas.drawPath(l, stroke);
      case Glyph.cog:
        canvas.drawCircle(p(.5, .5), s * .14, stroke);
        final teeth = Path();
        for (var i = 0; i < 16; i++) {
          final a = i * math.pi / 8;
          final r = i.isEven ? s * .4 : s * .3;
          final o = Offset(s * .5 + math.cos(a) * r, s * .5 + math.sin(a) * r);
          i == 0 ? teeth.moveTo(o.dx, o.dy) : teeth.lineTo(o.dx, o.dy);
        }
        teeth.close();
        canvas.drawPath(teeth, stroke);
      case Glyph.door:
        final arch = Path()
          ..moveTo(s * .22, s * .88)
          ..lineTo(s * .22, s * .4)
          ..arcToPoint(p(.78, .4), radius: Radius.circular(s * .28))
          ..lineTo(s * .78, s * .88);
        canvas.drawPath(arch, stroke);
        canvas.drawLine(p(.1, .88), p(.9, .88), stroke);
        canvas.drawCircle(p(.64, .62), s * .04, fill);
      case Glyph.key:
        canvas.drawCircle(p(.3, .5), s * .16, stroke);
        canvas.drawLine(p(.46, .5), p(.9, .5), stroke);
        canvas.drawLine(p(.76, .5), p(.76, .66), stroke);
        canvas.drawLine(p(.88, .5), p(.88, .62), stroke);
      case Glyph.skull:
        final head = Path()
          ..moveTo(s * .3, s * .74)
          ..lineTo(s * .3, s * .62)
          ..quadraticBezierTo(s * .12, s * .5, s * .16, s * .36)
          ..quadraticBezierTo(s * .22, s * .1, s * .5, s * .1)
          ..quadraticBezierTo(s * .78, s * .1, s * .84, s * .36)
          ..quadraticBezierTo(s * .88, s * .5, s * .7, s * .62)
          ..lineTo(s * .7, s * .74)
          ..close();
        canvas.drawPath(head, stroke);
        canvas.drawCircle(p(.36, .42), s * .07, fill);
        canvas.drawCircle(p(.64, .42), s * .07, fill);
        for (final x in [.42, .5, .58]) {
          canvas.drawLine(p(x, .74), p(x, .86), stroke..strokeWidth = stroke.strokeWidth * .9);
        }
      case Glyph.flame:
        final f = Path()
          ..moveTo(s * .5, s * .9)
          ..cubicTo(s * .16, s * .88, s * .14, s * .5, s * .38, s * .3)
          ..quadraticBezierTo(s * .4, s * .46, s * .5, s * .5)
          ..quadraticBezierTo(s * .46, s * .26, s * .6, s * .1)
          ..cubicTo(s * .7, s * .34, s * .92, s * .5, s * .8, s * .74)
          ..quadraticBezierTo(s * .72, s * .88, s * .5, s * .9)
          ..close();
        canvas.drawPath(f, stroke);
      case Glyph.bell:
      case Glyph.bellOff:
        final b = Path()
          ..moveTo(s * .2, s * .72)
          ..quadraticBezierTo(s * .3, s * .62, s * .3, s * .44)
          ..quadraticBezierTo(s * .3, s * .18, s * .5, s * .18)
          ..quadraticBezierTo(s * .7, s * .18, s * .7, s * .44)
          ..quadraticBezierTo(s * .7, s * .62, s * .8, s * .72)
          ..close();
        canvas.drawPath(b, stroke);
        canvas.drawArc(Rect.fromCircle(center: p(.5, .76), radius: s * .08), 0, math.pi, false, stroke);
        canvas.drawLine(p(.5, .1), p(.5, .18), stroke);
        if (glyph == Glyph.bellOff) canvas.drawLine(p(.14, .14), p(.86, .86), stroke);
      case Glyph.sword:
        canvas.drawLine(p(.22, .78), p(.8, .2), stroke);
        canvas.drawLine(p(.8, .2), p(.86, .14), stroke..strokeWidth = stroke.strokeWidth * .8);
        canvas.drawLine(p(.24, .56), p(.44, .76), stroke);
        canvas.drawLine(p(.22, .78), p(.12, .88), stroke);
      case Glyph.shield:
        final sh = Path()
          ..moveTo(s * .5, s * .1)
          ..lineTo(s * .84, s * .22)
          ..quadraticBezierTo(s * .84, s * .66, s * .5, s * .9)
          ..quadraticBezierTo(s * .16, s * .66, s * .16, s * .22)
          ..close();
        canvas.drawPath(sh, stroke);
        canvas.drawLine(p(.5, .2), p(.5, .78), stroke..strokeWidth = stroke.strokeWidth * .6);
      case Glyph.amulet:
        canvas.drawArc(Rect.fromLTRB(s * .26, s * .06, s * .74, s * .5), math.pi * .15, -math.pi * 1.3, false, stroke);
        final gem = Path()
          ..moveTo(s * .5, s * .42)
          ..lineTo(s * .72, s * .64)
          ..lineTo(s * .5, s * .9)
          ..lineTo(s * .28, s * .64)
          ..close();
        canvas.drawPath(gem, stroke);
      case Glyph.flask:
        final fl = Path()
          ..moveTo(s * .4, s * .12)
          ..lineTo(s * .4, s * .38)
          ..lineTo(s * .18, s * .8)
          ..quadraticBezierTo(s * .16, s * .88, s * .26, s * .88)
          ..lineTo(s * .74, s * .88)
          ..quadraticBezierTo(s * .84, s * .88, s * .82, s * .8)
          ..lineTo(s * .6, s * .38)
          ..lineTo(s * .6, s * .12);
        canvas.drawPath(fl, stroke);
        canvas.drawLine(p(.34, .12), p(.66, .12), stroke);
        canvas.drawLine(p(.28, .64), p(.72, .64), stroke..strokeWidth = stroke.strokeWidth * .7);
      case Glyph.mask:
        final m = Path()
          ..moveTo(s * .1, s * .34)
          ..quadraticBezierTo(s * .5, s * .22, s * .9, s * .34)
          ..quadraticBezierTo(s * .88, s * .7, s * .62, s * .68)
          ..quadraticBezierTo(s * .5, s * .56, s * .38, s * .68)
          ..quadraticBezierTo(s * .12, s * .7, s * .1, s * .34)
          ..close();
        canvas.drawPath(m, stroke);
        canvas.drawOval(Rect.fromCenter(center: p(.32, .45), width: s * .16, height: s * .08), fill);
        canvas.drawOval(Rect.fromCenter(center: p(.68, .45), width: s * .16, height: s * .08), fill);
      case Glyph.star:
        final st = Path();
        for (var i = 0; i < 8; i++) {
          final a = -math.pi / 2 + i * math.pi / 4;
          final r = i.isEven ? s * .42 : s * .16;
          final o = Offset(s * .5 + math.cos(a) * r, s * .5 + math.sin(a) * r);
          i == 0 ? st.moveTo(o.dx, o.dy) : st.lineTo(o.dx, o.dy);
        }
        st.close();
        canvas.drawPath(st, stroke);
    }
  }

  @override
  bool shouldRepaint(_GlyphPainter old) => old.glyph != glyph || old.color != color;
}

/// Veri modellerindeki eski emoji alanlarını kazınmış ikonlara çevirir.
Glyph glyphForEmoji(String emoji) {
  final e = emoji.replaceAll('\uFE0F', '').trim();
  const map = {
    '❤': Glyph.heart, '🍖': Glyph.loaf, '🍞': Glyph.loaf, '💧': Glyph.drop, '🪙': Glyph.coin, '🎲': Glyph.die,
    '🎒': Glyph.satchel, '👜': Glyph.satchel, '📜': Glyph.book, '📓': Glyph.book, '📖': Glyph.book, '📄': Glyph.book,
    '🗺': Glyph.book, '🔖': Glyph.book, '📅': Glyph.book, '🔥': Glyph.flame, '🏮': Glyph.flame, '✦': Glyph.star,
    '🏴': Glyph.star, '🔒': Glyph.key, '🔏': Glyph.key, '🗝': Glyph.key, '⚔': Glyph.sword, '🗡': Glyph.sword,
    '🔪': Glyph.sword, '🔱': Glyph.sword, '🛡': Glyph.shield, '🦺': Glyph.shield, '🧥': Glyph.shield, '🧣': Glyph.shield,
    '🔮': Glyph.amulet, '🧿': Glyph.amulet, '📿': Glyph.amulet, '👁': Glyph.amulet, '🦴': Glyph.amulet,
    '🧴': Glyph.flask, '⚗': Glyph.flask, '🌿': Glyph.flask, '🌫': Glyph.mask, '🎭': Glyph.mask, '💀': Glyph.skull,
    '⚙': Glyph.cog, '🤝': Glyph.star,
  };
  return map[e] ?? Glyph.star;
}

/// Bir emoji alanını ikon olarak çizer.
class EmojiGlyph extends StatelessWidget {
  const EmojiGlyph(this.emoji, {super.key, this.size = 18, this.color = const Color(0xFFBF9A55)});

  final String emoji;
  final double size;
  final Color color;

  @override
  Widget build(BuildContext context) => GlyphIcon(glyphForEmoji(emoji), size: size, color: color);
}

/// Baştaki emojiyi ayırır: ('❤️ Can') → (Glyph.heart, 'Can'). Emoji yoksa glyph null.
(Glyph?, String) splitLeadingEmoji(String text) {
  final t = text.trimLeft();
  if (t.isEmpty) return (null, text);
  final first = t.runes.first;
  if (first < 0x2000) return (null, text);
  final i = t.indexOf(' ');
  final head = i < 0 ? t : t.substring(0, i);
  return (glyphForEmoji(head), i < 0 ? '' : t.substring(i + 1).trimLeft());
}
