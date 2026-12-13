/// Gerçek 3B Kader Zarı: 18 kenarlı trapezohedron (36 eş uçurtma yüz).
///
/// Paket kullanmadan CustomPainter ile çizilir: perspektif izdüşüm, arka yüz
/// ayıklama, Lambert + parlama ışığı, yüzlere oturan sayılar, çatlak yüz ve
/// masaya düşen gölge. Yönelim [DieQuat] ile verilir; animasyonu çağıran taraf
/// (zar katmanı) yönetir.
library;

import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';

/// Basit birim kuaterniyon (yönelim).
@immutable
class DieQuat {
  const DieQuat(this.w, this.x, this.y, this.z);

  static const DieQuat identity = DieQuat(1, 0, 0, 0);

  final double w, x, y, z;

  factory DieQuat.axisAngle(List<double> axis, double angle) {
    final l = math.sqrt(
      axis[0] * axis[0] + axis[1] * axis[1] + axis[2] * axis[2],
    );
    final s = math.sin(angle / 2) / (l == 0 ? 1 : l);
    return DieQuat(math.cos(angle / 2), axis[0] * s, axis[1] * s, axis[2] * s);
  }

  /// 3x3 dönüş matrisinden (satır sırası) kuaterniyon.
  factory DieQuat.fromMatrix(List<double> m) {
    final tr = m[0] + m[4] + m[8];
    if (tr > 0) {
      final s = math.sqrt(tr + 1) * 2;
      return DieQuat(
        0.25 * s,
        (m[7] - m[5]) / s,
        (m[2] - m[6]) / s,
        (m[3] - m[1]) / s,
      ).normalized();
    } else if (m[0] > m[4] && m[0] > m[8]) {
      final s = math.sqrt(1 + m[0] - m[4] - m[8]) * 2;
      return DieQuat(
        (m[7] - m[5]) / s,
        0.25 * s,
        (m[1] + m[3]) / s,
        (m[2] + m[6]) / s,
      ).normalized();
    } else if (m[4] > m[8]) {
      final s = math.sqrt(1 + m[4] - m[0] - m[8]) * 2;
      return DieQuat(
        (m[2] - m[6]) / s,
        (m[1] + m[3]) / s,
        0.25 * s,
        (m[5] + m[7]) / s,
      ).normalized();
    } else {
      final s = math.sqrt(1 + m[8] - m[0] - m[4]) * 2;
      return DieQuat(
        (m[3] - m[1]) / s,
        (m[2] + m[6]) / s,
        (m[5] + m[7]) / s,
        0.25 * s,
      ).normalized();
    }
  }

  /// Rastgele, düzgün dağılımlı yönelim.
  factory DieQuat.random(math.Random r) {
    final u1 = r.nextDouble(), u2 = r.nextDouble(), u3 = r.nextDouble();
    final a = math.sqrt(1 - u1), b = math.sqrt(u1);
    return DieQuat(
      a * math.sin(2 * math.pi * u2),
      a * math.cos(2 * math.pi * u2),
      b * math.sin(2 * math.pi * u3),
      b * math.cos(2 * math.pi * u3),
    );
  }

  DieQuat operator *(DieQuat o) => DieQuat(
    w * o.w - x * o.x - y * o.y - z * o.z,
    w * o.x + x * o.w + y * o.z - z * o.y,
    w * o.y - x * o.z + y * o.w + z * o.x,
    w * o.z + x * o.y - y * o.x + z * o.w,
  );

  DieQuat get conjugate => DieQuat(w, -x, -y, -z);

  DieQuat normalized() {
    final l = math.sqrt(w * w + x * x + y * y + z * z);
    return DieQuat(w / l, x / l, y / l, z / l);
  }

  /// Kısa yoldan küresel ara değer.
  static DieQuat slerp(DieQuat a, DieQuat b, double t) {
    var dot = a.w * b.w + a.x * b.x + a.y * b.y + a.z * b.z;
    var bb = b;
    if (dot < 0) {
      dot = -dot;
      bb = DieQuat(-b.w, -b.x, -b.y, -b.z);
    }
    if (dot > 0.9995) {
      return DieQuat(
        a.w + (bb.w - a.w) * t,
        a.x + (bb.x - a.x) * t,
        a.y + (bb.y - a.y) * t,
        a.z + (bb.z - a.z) * t,
      ).normalized();
    }
    final th = math.acos(dot);
    final s = math.sin(th);
    final wa = math.sin((1 - t) * th) / s, wb = math.sin(t * th) / s;
    return DieQuat(
      a.w * wa + bb.w * wb,
      a.x * wa + bb.x * wb,
      a.y * wa + bb.y * wb,
      a.z * wa + bb.z * wb,
    );
  }

  /// 3x3 dönüş matrisi (satır sırası).
  List<double> toMatrix() => [
    1 - 2 * (y * y + z * z),
    2 * (x * y - w * z),
    2 * (x * z + w * y),
    2 * (x * y + w * z),
    1 - 2 * (x * x + z * z),
    2 * (y * z - w * x),
    2 * (x * z - w * y),
    2 * (y * z + w * x),
    1 - 2 * (x * x + y * y),
  ];
}

class _V {
  const _V(this.x, this.y, this.z);
  final double x, y, z;
  _V operator +(_V o) => _V(x + o.x, y + o.y, z + o.z);
  _V operator -(_V o) => _V(x - o.x, y - o.y, z - o.z);
  _V operator *(double s) => _V(x * s, y * s, z * s);
  double dot(_V o) => x * o.x + y * o.y + z * o.z;
  _V cross(_V o) => _V(y * o.z - z * o.y, z * o.x - x * o.z, x * o.y - y * o.x);
  double get length => math.sqrt(dot(this));
  _V get unit => this * (1 / length);
  _V rotate(List<double> m) => _V(
    m[0] * x + m[1] * y + m[2] * z,
    m[3] * x + m[4] * y + m[5] * z,
    m[6] * x + m[7] * y + m[8] * z,
  );
}

class _Face {
  _Face(
    this.verts,
    this.normal,
    this.up,
    this.right,
    this.labelAt,
    this.value,
    this.fontScale,
  );
  final List<int> verts;
  final _V normal, up, right, labelAt;

  /// 1–36; kapak yüzlerinde 0 (sayı yerine rün).
  final int value;
  final double fontScale;
}

/// Fener biçimli yontulmuş kemik zar: 12'şer yüzlük üç kuşak (36 numaralı yüz)
/// ve rünlü iki kapak. Sonucu oyun motoru belirlediğinden şekil görünüm içindir.
class D36Geometry {
  D36Geometry._();

  static const int _n = 12;

  /// Kuşak sınırlarının enlemleri (derece): kapak ve orta kuşak sınırı.
  static const double _capLat = 60;
  static const double _midLat = 20;

  /// Çatlak yüzün değeri (evrende Kader Zarı'nın bir yüzü çatlaktır).
  static const int crackedValue = 1;

  static final List<_V> _verts = _buildVerts();
  static final List<_Face> _faces = _buildFaces();

  static List<_V> _buildVerts() {
    final v = <_V>[];
    for (final lat in [_capLat, _midLat, -_midLat, -_capLat]) {
      final r = lat * math.pi / 180;
      for (var k = 0; k < _n; k++) {
        final a = 2 * math.pi * k / _n;
        v.add(
          _V(math.cos(r) * math.cos(a), math.cos(r) * math.sin(a), math.sin(r)),
        );
      }
    }
    return v;
  }

  // Karşılıklı yüzlerin toplamı 37: üst kuşak k ↔ alt kuşak k+6, orta k ↔ k+6.
  static int _upperValue(int k) => k.isEven ? k + 1 : 36 - k;
  static int _middleValue(int k) =>
      k < 6 ? (k.isEven ? 13 + k : 24 - k) : 37 - _middleValue(k - 6);

  static List<_Face> _buildFaces() {
    int ring(int r, int k) => r * _n + (k % _n);
    final faces = <_Face>[];
    for (var k = 0; k < _n; k++) {
      faces.add(
        _make(
          [ring(0, k), ring(0, k + 1), ring(1, k + 1), ring(1, k)],
          _upperValue(k),
          0.16,
        ),
      );
    }
    for (var k = 0; k < _n; k++) {
      faces.add(
        _make(
          [ring(1, k), ring(1, k + 1), ring(2, k + 1), ring(2, k)],
          _middleValue(k),
          0.2,
        ),
      );
    }
    for (var k = 0; k < _n; k++) {
      faces.add(
        _make(
          [ring(2, k), ring(2, k + 1), ring(3, k + 1), ring(3, k)],
          37 - _upperValue((k + 6) % _n),
          0.16,
        ),
      );
    }
    // Kapaklar: sayı yok, rün oyması.
    faces.add(_make([for (var k = 0; k < _n; k++) ring(0, k)], 0, 0.2));
    faces.add(_make([for (var k = 0; k < _n; k++) ring(3, k)], 0, 0.2));
    return faces;
  }

  static _Face _make(List<int> idx, int value, double fontScale) {
    final p = idx.map((i) => _verts[i]).toList();
    var centroid = const _V(0, 0, 0);
    for (final v in p) {
      centroid = centroid + v;
    }
    centroid = centroid * (1 / p.length);
    var normal = (p[1] - p[0]).cross(p[2] - p[0]).unit;
    if (normal.dot(centroid) < 0) {
      normal = normal * -1;
    }
    // Sayılar kuzey kutbuna doğru dik okunur; kapaklarda x ekseni referans.
    final ref = value == 0 ? const _V(1, 0, 0) : const _V(0, 0, 1);
    final up = (ref - normal * ref.dot(normal)).unit;
    final right = up.cross(normal).unit;
    return _Face(idx, normal, up, right, centroid, value, fontScale);
  }

  /// Değeri [value] olan yüzün dizini.
  static int faceForValue(int value) =>
      _faces.indexWhere((f) => f.value == value.clamp(1, 36));

  /// [face] yüzünü izleyiciye, sayısı dik okunacak şekilde çeviren yönelim.
  static DieQuat restingFor(int face) {
    final f = _faces[face];
    // Satırları (sağ, yukarı, normal) olan matris: yüz çerçevesini ekrana oturtur.
    return DieQuat.fromMatrix([
      f.right.x,
      f.right.y,
      f.right.z,
      f.up.x,
      f.up.y,
      f.up.z,
      f.normal.x,
      f.normal.y,
      f.normal.z,
    ]);
  }
}

/// 3B Kader Zarı.
class D36Die3D extends StatelessWidget {
  const D36Die3D({
    super.key,
    required this.orientation,
    this.size = 220,
    this.lift = 0,
    this.offsetX = 0,
    this.glow = AppColors.gold,
    this.glowStrength = 0.35,
    this.frontFace,
    this.frontLabel,
  });

  final DieQuat orientation;
  final double size;

  /// 0 = masada, 1 = en yüksek sıçrama.
  final double lift;

  /// Yatay kayma (piksel).
  final double offsetX;
  final Color glow;
  final double glowStrength;

  /// Verilirse bu yüzde [frontLabel] yazılır (Kader Jetonu ile sayı değişimi).
  final int? frontFace;
  final int? frontLabel;

  @override
  Widget build(BuildContext context) {
    return RepaintBoundary(
      child: CustomPaint(
        size: Size(size, size * 0.86),
        painter: _DiePainter(
          q: orientation,
          lift: lift,
          offsetX: offsetX,
          glow: glow,
          glowStrength: glowStrength,
          frontFace: frontFace,
          frontLabel: frontLabel,
        ),
      ),
    );
  }
}

class _DiePainter extends CustomPainter {
  _DiePainter({
    required this.q,
    required this.lift,
    required this.offsetX,
    required this.glow,
    required this.glowStrength,
    this.frontFace,
    this.frontLabel,
  });

  final DieQuat q;
  final double lift, offsetX, glowStrength;
  final Color glow;
  final int? frontFace, frontLabel;

  static const double _camDist = 6;

  /// Hafif yukarıdan bakış: sonuç yüzü tam karşıda, üst kapak az görünür.
  static final List<double> _view = DieQuat.axisAngle(const [
    1,
    0,
    0,
  ], 0.24).toMatrix();

  static final _V _light = const _V(-0.35, 0.5, 0.85).unit;
  static final _V _half = (_light + const _V(0, 0, 1)).unit;

  static final Map<String, TextPainter> _textCache = {};

  static const Color _bone = Color(0xFF2A2428);
  static const Color _ink = Color(0xFFE2CB8F);

  TextPainter _text(String s, double fontSize, Color color) {
    final key = '$s|${fontSize.toStringAsFixed(1)}|${color.toARGB32()}';
    return _textCache.putIfAbsent(key, () {
      return TextPainter(
        text: TextSpan(
          text: s,
          style: TextStyle(
            color: color,
            fontSize: fontSize,
            fontFamily: kSerifFont,
            fontFamilyFallback: kSerifFallback,
            fontWeight: FontWeight.w800,
            height: 1,
          ),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
    });
  }

  @override
  void paint(Canvas canvas, Size size) {
    final radius = size.width * 0.30;
    final ground = Offset(size.width / 2 + offsetX, size.height * 0.80);
    final hop = lift * size.height * 0.34;
    final center = Offset(ground.dx, size.height * 0.48 - hop);

    // Masa gölgesi: zar yükseldikçe küçülür ve solar.
    final shadowW = radius * 2.1 * (1 - lift * 0.35);
    canvas.drawOval(
      Rect.fromCenter(center: ground, width: shadowW, height: shadowW * 0.24),
      Paint()
        ..color = Colors.black.withValues(alpha: 0.55 * (1 - lift * 0.6))
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 7),
    );

    // Arka parıltı.
    canvas.drawCircle(
      center,
      radius * 1.15,
      Paint()
        ..color = glow.withValues(alpha: glowStrength * 0.45)
        ..maskFilter = const MaskFilter.blur(BlurStyle.normal, 22),
    );

    final rot = q.toMatrix();
    _V toWorld(_V p) => p.rotate(rot).rotate(_view);
    Offset project(_V w) {
      final k = _camDist / (_camDist - w.z);
      return Offset(center.dx + w.x * radius * k, center.dy - w.y * radius * k);
    }

    final worldVerts = D36Geometry._verts.map(toWorld).toList();
    const cam = _V(0, 0, _camDist);
    final edge = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 0.9
      ..strokeJoin = StrokeJoin.round;

    for (var i = 0; i < D36Geometry._faces.length; i++) {
      final f = D36Geometry._faces[i];
      final n = f.normal.rotate(rot).rotate(_view);
      final c = toWorld(f.labelAt);
      if (n.dot(cam - c) <= 0) {
        continue; // arka yüz
      }
      final path = Path();
      for (var j = 0; j < f.verts.length; j++) {
        final p = project(worldVerts[f.verts[j]]);
        j == 0 ? path.moveTo(p.dx, p.dy) : path.lineTo(p.dx, p.dy);
      }
      path.close();

      final diffuse = math.max(0.0, n.dot(_light));
      final spec = math.pow(math.max(0.0, n.dot(_half)), 28).toDouble();
      final rim = math.pow(1 - n.z.clamp(0.0, 1.0), 3).toDouble();
      final shade = 0.28 + 0.9 * diffuse;
      final base = Color.lerp(
        Colors.black,
        _bone,
        shade.clamp(0.0, 1.4) / 1.4,
      )!;
      final lit = Color.lerp(base, const Color(0xFFF3E6C4), spec * 0.55)!;
      canvas.drawPath(
        path,
        Paint()..color = Color.lerp(lit, glow, rim * glowStrength * 0.6)!,
      );
      canvas.drawPath(
        path,
        edge..color = AppColors.gold.withValues(alpha: 0.18 + 0.3 * diffuse),
      );

      // Yüz çerçevesini ekrana taşıyan afin dönüşüm.
      final o = project(c);
      final px = project(toWorld(f.labelAt + f.right * 0.1)) - o;
      final py = project(toWorld(f.labelAt + f.up * 0.1)) - o;
      // Neredeyse yandan görülen yüzlere yazı basma.
      final facing = n.dot((cam - c).unit);
      if (facing < 0.18) {
        continue;
      }
      final value = (frontFace == i && frontLabel != null)
          ? frontLabel!
          : f.value;
      canvas.save();
      canvas.transform(
        (Matrix4.identity()
              ..setEntry(0, 0, px.dx / 0.1)
              ..setEntry(1, 0, px.dy / 0.1)
              ..setEntry(0, 1, -py.dx / 0.1)
              ..setEntry(1, 1, -py.dy / 0.1)
              ..setEntry(0, 3, o.dx)
              ..setEntry(1, 3, o.dy))
            .storage,
      );
      final alpha = ((facing - 0.18) / 0.3).clamp(0.0, 1.0);
      if (f.value == 0) {
        _paintRune(canvas, alpha);
        canvas.restore();
        continue;
      }
      if (f.value == D36Geometry.crackedValue) {
        _paintCrack(canvas, alpha);
      }
      // Yazı 100 kat büyük hazırlanıp 0.01 ölçekle yüze oturur.
      canvas.scale(f.fontScale / 19);
      final label = value == 6 || value == 9 ? '$value.' : '$value';
      // Oyma etkisi: koyu gölge + kemik rengi sayı.
      final dark = _text(label, 19, Colors.black.withValues(alpha: alpha));
      final ink = _text(label, 19, _ink.withValues(alpha: alpha));
      final at = Offset(-ink.width / 2, -ink.height / 2);
      dark.paint(canvas, at + const Offset(0.8, 1));
      ink.paint(canvas, at);
      canvas.restore();
    }
  }

  /// Kapak yüzlerine oyulmuş rün: halka içinde dört kollu işaret.
  void _paintRune(Canvas canvas, double alpha) {
    final p = Paint()
      ..color = AppColors.gold.withValues(alpha: 0.7 * alpha)
      ..style = PaintingStyle.stroke
      ..strokeWidth = 0.03
      ..strokeCap = StrokeCap.round;
    canvas.drawCircle(Offset.zero, 0.26, p);
    canvas.drawLine(const Offset(0, -0.2), const Offset(0, 0.2), p);
    canvas.drawLine(const Offset(-0.14, -0.06), const Offset(0, -0.2), p);
    canvas.drawLine(const Offset(0.14, -0.06), const Offset(0, -0.2), p);
    canvas.drawLine(const Offset(-0.12, 0.1), const Offset(0.12, 0.1), p);
  }

  /// Yüz yerel koordinatlarında (birim: zar yarıçapı) çatlak çizgisi.
  void _paintCrack(Canvas canvas, double alpha) {
    final crack = Path()
      ..moveTo(-0.06, -0.33)
      ..lineTo(-0.12, -0.2)
      ..lineTo(-0.09, -0.1)
      ..lineTo(-0.17, 0.02)
      ..lineTo(-0.13, 0.14)
      ..lineTo(-0.2, 0.3)
      ..moveTo(-0.12, -0.2)
      ..lineTo(-0.04, -0.15);
    canvas.drawPath(
      crack,
      Paint()
        ..color = Colors.black.withValues(alpha: 0.9 * alpha)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 0.022
        ..strokeCap = StrokeCap.round,
    );
    canvas.drawPath(
      crack.shift(const Offset(0.008, 0.004)),
      Paint()
        ..color = AppColors.gold.withValues(alpha: 0.45 * alpha)
        ..style = PaintingStyle.stroke
        ..strokeWidth = 0.007,
    );
  }

  @override
  bool shouldRepaint(_DiePainter old) =>
      old.q != q ||
      old.lift != lift ||
      old.offsetX != offsetX ||
      old.glow != glow ||
      old.glowStrength != glowStrength ||
      old.frontFace != frontFace ||
      old.frontLabel != frontLabel;
}
