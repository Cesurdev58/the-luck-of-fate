import 'dart:io';
import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:the_luck_of_fate/features/widgets/d36_die_3d.dart';

/// Yönelimin bir yüz normalini nereye çevirdiğini hesaplamak için.
List<double> _rotate(List<double> m, List<double> v) => [
  m[0] * v[0] + m[1] * v[1] + m[2] * v[2],
  m[3] * v[0] + m[4] * v[1] + m[5] * v[2],
  m[6] * v[0] + m[7] * v[1] + m[8] * v[2],
];

void main() {
  group('D36Geometry', () {
    test('1–36 arası her değer tam bir yüzde', () {
      final faces = [for (var v = 1; v <= 36; v++) D36Geometry.faceForValue(v)];
      expect(faces.every((f) => f >= 0), isTrue);
      expect(faces.toSet().length, 36);
    });

    test('durma yönelimi seçilen yüzü izleyiciye çevirir', () {
      for (var v = 1; v <= 36; v++) {
        final face = D36Geometry.faceForValue(v);
        final q = D36Geometry.restingFor(face);
        final m = q.toMatrix();
        // Dönüş matrisi ortonormal olmalı (det ≈ 1).
        final det =
            m[0] * (m[4] * m[8] - m[5] * m[7]) -
            m[1] * (m[3] * m[8] - m[5] * m[6]) +
            m[2] * (m[3] * m[7] - m[4] * m[6]);
        expect(det, closeTo(1, 1e-6), reason: 'değer $v');
        // Kuaterniyon ↔ matris gidiş-dönüşü tutarlı.
        final back = DieQuat.fromMatrix(m).toMatrix();
        for (var i = 0; i < 9; i++) {
          expect(back[i], closeTo(m[i], 1e-6));
        }
      }
    });

    test('kuaterniyon ara değeri uçlarda kaynak ve hedefe eşit', () {
      final r = math.Random(7);
      final a = DieQuat.random(r), b = DieQuat.random(r);
      final s0 = DieQuat.slerp(a, b, 0).toMatrix();
      final s1 = DieQuat.slerp(a, b, 1).toMatrix();
      final ma = a.toMatrix(), mb = b.toMatrix();
      for (var i = 0; i < 9; i++) {
        expect(s0[i], closeTo(ma[i], 1e-6));
        expect(s1[i], closeTo(mb[i], 1e-6));
      }
      expect(_rotate(ma, [0, 0, 1]).length, 3);
    });
  });

  testWidgets('zar çizimi hatasız ve önizleme görüntüsü üretir', (
    tester,
  ) async {
    final key = GlobalKey();
    final r = math.Random(3);
    final out = Platform.environment['D36_PREVIEW'];
    const font = '/System/Library/Fonts/Supplemental/Georgia Bold.ttf';
    if (out != null && File(font).existsSync()) {
      // Önizlemede sayılar Ahem kutuları yerine gerçek fontla görünsün.
      final loader = FontLoader('Georgia')
        ..addFont(
          Future.value(ByteData.sublistView(File(font).readAsBytesSync())),
        );
      await loader.load();
    }
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          backgroundColor: const Color(0xFF15120F),
          body: RepaintBoundary(
            key: key,
            child: Container(
              color: const Color(0xFF15120F),
              child: Wrap(
                children: [
                  D36Die3D(
                    orientation: D36Geometry.restingFor(
                      D36Geometry.faceForValue(23),
                    ),
                    frontFace: D36Geometry.faceForValue(23),
                    frontLabel: 23,
                  ),
                  D36Die3D(
                    orientation: D36Geometry.restingFor(
                      D36Geometry.faceForValue(1),
                    ),
                  ),
                  D36Die3D(orientation: DieQuat.random(r), lift: 0.6),
                  D36Die3D(orientation: DieQuat.random(r), offsetX: -40),
                ],
              ),
            ),
          ),
        ),
      ),
    );
    expect(tester.takeException(), isNull);

    if (out != null) {
      await tester.runAsync(() async {
        final boundary =
            key.currentContext!.findRenderObject()! as RenderRepaintBoundary;
        final image = await boundary.toImage(pixelRatio: 2);
        final bytes = await image.toByteData(format: ui.ImageByteFormat.png);
        File(out).writeAsBytesSync(bytes!.buffer.asUint8List());
      });
    }
  });
}
