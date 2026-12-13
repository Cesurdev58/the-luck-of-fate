import 'dart:convert';
import 'dart:io';
import 'dart:math';
import 'dart:typed_data';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:the_luck_of_fate/core/audio_service.dart';
import 'package:the_luck_of_fate/core/dice_engine.dart';
import 'package:the_luck_of_fate/core/game_state.dart';
import 'package:the_luck_of_fate/core/scene_audio.dart';
import 'package:the_luck_of_fate/features/camp/campfire_screen.dart';
import 'package:the_luck_of_fate/features/dice_overlay/dice_overlay.dart';
import 'package:the_luck_of_fate/features/game_screen/game_screen.dart';
import 'package:the_luck_of_fate/features/game_screen/resource_bar.dart';
import 'package:the_luck_of_fate/features/inventory/inventory_dialog.dart';
import 'package:the_luck_of_fate/features/widgets/sound_toggle.dart';
import 'package:the_luck_of_fate/main.dart';
import 'package:the_luck_of_fate/models/scene_model.dart';

/// Çalınan her şeyi kaydeden sahte arka uç.
class RecordingBackend implements AudioBackend {
  final List<Sfx> sfx = [];
  final List<String> ambient = []; // "start:wind" / "stop"
  final List<String> bgm = []; // "start:kulKoyu" / "stop"

  @override
  Future<void> playSfx(Sfx s) async => sfx.add(s);

  @override
  Future<void> startAmbient(Ambient a) async => ambient.add('start:${a.name}');

  @override
  Future<void> stopAmbient() async => ambient.add('stop');

  @override
  Future<void> startBgm(BgmTrack t) async => bgm.add('start:${t.name}');

  @override
  Future<void> stopBgm() async => bgm.add('stop');
}

class ThrowingBackend implements AudioBackend {
  @override
  Future<void> playSfx(Sfx sfx) => throw StateError('eklenti yok');

  @override
  Future<void> startAmbient(Ambient ambient) => throw StateError('eklenti yok');

  @override
  Future<void> stopAmbient() => throw StateError('eklenti yok');

  @override
  Future<void> startBgm(BgmTrack track) => throw StateError('dosya veya eklenti yok');

  @override
  Future<void> stopBgm() => throw StateError('eklenti yok');
}

DayChapterModel _day1() => DayChapterModel.fromJson(
      jsonDecode(File('assets/data/day1.json').readAsStringSync()) as Map<String, dynamic>,
    );

void _phone(WidgetTester tester) {
  tester.view.physicalSize = const Size(1080, 2400);
  tester.view.devicePixelRatio = 3;
  addTearDown(tester.view.reset);
}

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  late RecordingBackend rec;

  setUp(() {
    SharedPreferences.resetStatic();
    SharedPreferences.setMockInitialValues({});
    rec = RecordingBackend();
    AudioService.instance.useBackend(rec);
  });

  tearDown(() async {
    await AudioService.instance.stopAmbient();
    await AudioService.instance.stopBgm();
    await AudioService.instance.setMuted(false);
    AudioService.instance.useBackend(const NoopAudioBackend());
  });

  group('AudioService', () {
    test('Varsayılan arka uç test ortamında no-op: hiçbir çağrı hata fırlatmaz', () async {
      final s = AudioService(); // FLUTTER_TEST ortamı → NoopAudioBackend
      for (final sfx in Sfx.values) {
        await s.playSfx(sfx);
      }
      for (final amb in Ambient.values) {
        await s.playAmbient(amb);
      }
      for (final track in BgmTrack.values) {
        await s.playBgm(track);
      }
      await s.stopAmbient();
      await s.stopBgm();
      await s.init();
      await s.toggleMute();
      expect(s.muted, isTrue);
    });

    test('Eklenti hatası veya eksik dosya fırlatan arka uç güvenle yutulur', () async {
      final s = AudioService(backend: ThrowingBackend());
      await s.playSfx(Sfx.uiClick);
      await s.playAmbient(Ambient.wind);
      await s.playBgm(BgmTrack.kulKoyu);
      await s.stopAmbient();
      await s.stopBgm();
      await s.setMuted(true);
      await s.setMuted(false);
    });

    test('PlatformAudioBackend eksik ses veya BGM dosyasında hata fırlatmaz', () async {
      final s = AudioService(
        backend: PlatformAudioBackend(
          fadeDuration: Duration.zero,
          assetExists: (_) async => false,
        ),
      );
      await s.playSfx(Sfx.horrorRiser);
      await s.playAmbient(Ambient.wind);
      for (final track in BgmTrack.values) {
        await s.playBgm(track);
      }
      await s.stopAmbient();
      await s.stopBgm();
    });

    test('Mute tercihi SharedPreferences ile kalıcıdır; yeni örnek init() ile okur', () async {
      final a = AudioService(backend: rec);
      expect(a.muted, isFalse);
      await a.setMuted(true);
      final prefs = await SharedPreferences.getInstance();
      expect(prefs.getBool(AudioService.mutedPrefKey), isTrue);
      final b = AudioService(backend: rec);
      expect(b.loaded, isFalse);
      await b.init();
      expect(b.muted, isTrue);
      expect(b.loaded, isTrue);
      await b.toggleMute();
      expect((await SharedPreferences.getInstance()).getBool(AudioService.mutedPrefKey), isFalse);
    });

    test('Sessizde SFX ve ortam çalmaz; açılınca istenen ortam sesi yeniden başlar', () async {
      final s = AudioService(backend: rec);
      await s.playAmbient(Ambient.wind);
      await s.playSfx(Sfx.coinClink);
      expect(rec.sfx, [Sfx.coinClink]);
      expect(rec.ambient, ['start:wind']);

      await s.setMuted(true);
      expect(rec.ambient.last, 'stop');
      await s.playSfx(Sfx.diceCrit);
      await s.playAmbient(Ambient.campfire); // sessizde başlatılmaz, yalnız hatırlanır
      expect(rec.sfx, [Sfx.coinClink]);
      expect(rec.ambient, ['start:wind', 'stop']);
      expect(s.desiredAmbient, Ambient.campfire);

      await s.setMuted(false);
      expect(rec.ambient.last, 'start:campfire');
    });

    test('Aynı ortam sesi yeniden istenirse tekrar başlatılmaz; stopAmbient istenen sesi sıfırlar', () async {
      final s = AudioService(backend: rec);
      await s.playAmbient(Ambient.wind);
      await s.playAmbient(Ambient.wind);
      expect(rec.ambient, ['start:wind']);
      await s.stopAmbient();
      expect(s.desiredAmbient, isNull);
      await s.playAmbient(Ambient.wind);
      expect(rec.ambient, ['start:wind', 'stop', 'start:wind']);
    });

    test('BGM kanalı: aynı parça tekrar başlatılmaz, sessizde hatırlanır ve açılınca devam eder', () async {
      final s = AudioService(backend: rec);
      await s.playBgm(BgmTrack.kulKoyu);
      await s.playBgm(BgmTrack.kulKoyu);
      expect(rec.bgm, ['start:kulKoyu']);
      expect(s.desiredBgm, BgmTrack.kulKoyu);

      await s.setMuted(true);
      expect(rec.bgm.last, 'stop');
      await s.playBgm(BgmTrack.catisma);
      expect(rec.bgm, ['start:kulKoyu', 'stop']);
      expect(s.desiredBgm, BgmTrack.catisma);

      await s.setMuted(false);
      expect(rec.bgm.last, 'start:catisma');

      await s.stopBgm();
      expect(s.desiredBgm, isNull);
      expect(rec.bgm.last, 'stop');
    });

    test('Uygulama arka plana geçince döngülü kanallar durur, dönünce kaldığı yerden devam eder', () async {
      final s = AudioService(backend: rec);
      await s.playBgm(BgmTrack.sehirHan);
      await s.playAmbient(Ambient.tavern);
      rec.bgm.clear();
      rec.ambient.clear();

      await s.handleLifecycleChange(AppLifecycleState.paused);
      expect(s.backgrounded, isTrue);
      expect(rec.bgm, ['stop']);
      expect(rec.ambient, ['stop']);
      expect(s.desiredBgm, BgmTrack.sehirHan);
      expect(s.desiredAmbient, Ambient.tavern);

      // Arka planda ses efektleri ve yeni kanallar çalmaz; istenenler yine hatırlanır.
      await s.playSfx(Sfx.uiClick);
      await s.playBgm(BgmTrack.catisma);
      expect(rec.sfx, isEmpty);
      expect(rec.bgm, ['stop']);

      await s.handleLifecycleChange(AppLifecycleState.resumed);
      expect(s.backgrounded, isFalse);
      expect(rec.bgm.last, 'start:catisma');
      expect(rec.ambient.last, 'start:tavern');

      // Sessiz moddayken ön plana dönünce ses başlatmaz.
      await s.setMuted(true);
      rec.bgm.clear();
      rec.ambient.clear();
      await s.handleLifecycleChange(AppLifecycleState.paused);
      await s.handleLifecycleChange(AppLifecycleState.resumed);
      expect(rec.bgm, isEmpty);
      expect(rec.ambient, isEmpty);
    });
  });

  group('Sahne-ses eşleyici (resolveSceneAudio)', () {
    SceneModel makeScene({
      String id = 'd1_test',
      int day = 1,
      String backgroundId = 'kul_ovasi',
      String? audioId,
      bool isEnding = false,
      EndingType? endingType,
    }) =>
        SceneModel(
          id: id,
          day: day,
          title: 'Test',
          backgroundId: backgroundId,
          audioId: audioId,
          isEnding: isEnding,
          endingType: endingType,
          dialogue: const [DialogueLine(text: 'Satır')],
          choices: const [],
        );

    test('Han / pazar / meydan / çarşı → (sehirHan, tavern)', () {
      expect(resolveSceneAudio(makeScene(backgroundId: 'yanik_saban_hani')), (BgmTrack.sehirHan, Ambient.tavern));
      expect(resolveSceneAudio(makeScene(backgroundId: 'kitlik_pazari')), (BgmTrack.sehirHan, Ambient.tavern));
      expect(resolveSceneAudio(makeScene(backgroundId: 'altin_meydan')), (BgmTrack.sehirHan, Ambient.tavern));
      expect(resolveSceneAudio(makeScene(backgroundId: 'tilsim_carsisi')), (BgmTrack.sehirHan, Ambient.tavern));
    });

    test('Yangın ve çatışma sahneleri → (catisma, fire/storm)', () {
      expect(resolveSceneAudio(makeScene(backgroundId: 'yanan_lonca_salonu', audioId: 'amb_yangin')),
          (BgmTrack.catisma, Ambient.fire));
      expect(resolveSceneAudio(makeScene(backgroundId: 'karantina_barikati')), (BgmTrack.catisma, Ambient.storm));
      expect(resolveSceneAudio(makeScene(backgroundId: 'kopru_ortasi_savas')), (BgmTrack.catisma, Ambient.storm));
      expect(resolveSceneAudio(makeScene(backgroundId: 'basrahip_salonu')), (BgmTrack.catisma, Ambient.storm));
      expect(resolveSceneAudio(makeScene(backgroundId: 'muhafiz_karakolu')), (BgmTrack.catisma, Ambient.storm));
      expect(resolveSceneAudio(makeScene(backgroundId: 'ambar_baskini')), (BgmTrack.catisma, Ambient.storm));
    });

    test('Mahzen / arşiv / tünel / lağım / kuyu / mezarlık → (mahzen, cave)', () {
      expect(resolveSceneAudio(makeScene(backgroundId: 'lonca_mahzeni')), (BgmTrack.mahzen, Ambient.cave));
      expect(resolveSceneAudio(makeScene(backgroundId: 'gizli_arsiv')), (BgmTrack.mahzen, Ambient.cave));
      expect(resolveSceneAudio(makeScene(backgroundId: 'gizli_tunel')), (BgmTrack.mahzen, Ambient.cave));
      expect(resolveSceneAudio(makeScene(backgroundId: 'lagim_gecidi')), (BgmTrack.mahzen, Ambient.cave));
      expect(resolveSceneAudio(makeScene(backgroundId: 'kul_koyu_kuyu')), (BgmTrack.mahzen, Ambient.cave));
      expect(resolveSceneAudio(makeScene(backgroundId: 'kul_koyu_mezarlik')), (BgmTrack.mahzen, Ambient.cave));
    });

    test('Bataklık / sazlık / şapel / koru / orman / spor → (sisKoru, swamp)', () {
      expect(resolveSceneAudio(makeScene(backgroundId: 'derin_bataklik')), (BgmTrack.sisKoru, Ambient.swamp));
      expect(resolveSceneAudio(makeScene(backgroundId: 'curuk_sazlik')), (BgmTrack.sisKoru, Ambient.swamp));
      expect(resolveSceneAudio(makeScene(backgroundId: 'batik_sapel_ici')), (BgmTrack.sisKoru, Ambient.swamp));
      expect(resolveSceneAudio(makeScene(backgroundId: 'fisilti_korusu_siniri')), (BgmTrack.sisKoru, Ambient.swamp));
      expect(resolveSceneAudio(makeScene(backgroundId: 'orman_siniri_yolu')), (BgmTrack.sisKoru, Ambient.swamp));
      expect(resolveSceneAudio(makeScene(backgroundId: 'spor_vadisi')), (BgmTrack.sisKoru, Ambient.swamp));
    });

    test('Kamp / hüküm / sunak / final sahneleri → (finalTema, campfire/wind)', () {
      expect(resolveSceneAudio(makeScene(backgroundId: 'kamp_atesi')), (BgmTrack.kamp, Ambient.campfire));
      expect(resolveSceneAudio(makeScene(backgroundId: 'hukum_salonu')), (BgmTrack.hukum, Ambient.wind));
      expect(resolveSceneAudio(makeScene(backgroundId: 'kanli_sunak')), (BgmTrack.hukum, Ambient.wind));
      expect(
        resolveSceneAudio(makeScene(backgroundId: 'kul_ovasi', isEnding: true, endingType: EndingType.peacefulReturn)),
        (BgmTrack.finalTema, Ambient.wind),
      );
      expect(resolveSceneAudio(makeScene(day: 7, backgroundId: 'siyah_tas')), (BgmTrack.hukum, Ambient.wind));
    });

    test('v3 çeşitlilik: ses etiketi ortamı, mekân ve gün müziği belirler', () {
      expect(resolveSceneAudio(makeScene(day: 1, backgroundId: 'eski_tas_kopru', audioId: 'amb_kopru_nehir')), (BgmTrack.yolculuk, Ambient.river));
      expect(resolveSceneAudio(makeScene(day: 4, backgroundId: 'fisilti_korusu_ici', audioId: 'amb_orman_fisilti')), (BgmTrack.sisKoru, Ambient.forest));
      expect(resolveSceneAudio(makeScene(day: 5, backgroundId: 'manastir_avlusu', audioId: 'amb_kapi_gong')), (BgmTrack.manastir, Ambient.gong));
      expect(resolveSceneAudio(makeScene(day: 5, backgroundId: 'arsiv_koridoru', audioId: 'amb_arsiv_sessizlik')), (BgmTrack.mahzen, Ambient.drip));
      expect(resolveSceneAudio(makeScene(day: 6, backgroundId: 'kule_avlusu', audioId: 'amb_kule_ruzgar')), (BgmTrack.kule, Ambient.wind));
      expect(resolveSceneAudio(makeScene(day: 7, backgroundId: 'yanki_odasi_koy', audioId: 'amb_ruya_fisilti')), (BgmTrack.ruya, Ambient.whispers));
      expect(resolveSceneAudio(makeScene(day: 7, backgroundId: 'hukum_salonu', audioId: 'amb_zar_masasi')), (BgmTrack.hukum, Ambient.cave));
    });

    test('audioId önceliklidir; eşleşmezse backgroundId, o da yoksa varsayılan (kulKoyu, wind) döner', () {
      expect(
        resolveSceneAudio(makeScene(backgroundId: 'kul_ovasi', audioId: 'amb_han_ocak')),
        (BgmTrack.sehirHan, Ambient.tavern),
      );
      expect(
        resolveSceneAudio(makeScene(backgroundId: 'kul_koyu_mezarlik', audioId: 'amb_toprak_kurek')),
        (BgmTrack.mahzen, Ambient.cave),
      );
      expect(
        resolveSceneAudio(makeScene(backgroundId: 'kul_koyu_sokak', audioId: 'amb_kul_ruzgari')),
        (BgmTrack.kulKoyu, Ambient.wind),
      );
      // Şehir, kumar, lonca salonu ve sahne kimliğine düşen baskın/lağım eşlemeleri.
      expect(
        resolveSceneAudio(makeScene(id: 'd3_s01_kervan_kavsagi', backgroundId: 'kervan_kavsagi_kapi_ici', audioId: 'amb_sehir_kapisi')),
        (BgmTrack.sehirHan, Ambient.crowd),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd3_s08_kader_masasi', backgroundId: 'kader_masasi_salonu', audioId: 'amb_zar_masasi')),
        (BgmTrack.sehirHan, Ambient.tavern),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd3_s11_lonca_kethudasi', backgroundId: 'lonca_salonu', audioId: 'amb_lonca_salonu')),
        (BgmTrack.sehirHan, Ambient.tavern),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd3_s12_ambar_baskini', backgroundId: 'lonca_ambari', audioId: 'amb_ambar_ruzgar')),
        (BgmTrack.catisma, Ambient.storm),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd2_s14b_lagim_gecidi', backgroundId: 'karantina_kapisi_yolu', audioId: 'amb_karantina_can')),
        (BgmTrack.mahzen, Ambient.cave),
      );
      // Korku ortamları: whispers ve heartbeat
      expect(
        resolveSceneAudio(makeScene(id: 'd1_s11_sis_yolu_kuyrugu', backgroundId: 'sis_yolu', audioId: 'amb_sis_fisilti')),
        (BgmTrack.sisKoru, Ambient.whispers),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd2_s11_veba_evi', backgroundId: 'veba_evi', audioId: 'amb_veba_inleme')),
        (BgmTrack.sisKoru, Ambient.whispers),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd2_s21_kul_muridi_pusu', backgroundId: 'kul_muridi_pusu', audioId: 'amb_pusu_sessizlik')),
        (BgmTrack.catisma, Ambient.heartbeat),
      );
      expect(
        resolveSceneAudio(makeScene(id: 'd3_s17_mahzen_tuzagi', backgroundId: 'mahzen_koridoru', audioId: 'amb_mahzen_damla')),
        (BgmTrack.mahzen, Ambient.heartbeat),
      );
    });

    test('resolveSceneStinger sahneye göre gerilim stinger SFX döndürür; sakin sahnelerde null', () {
      expect(
        resolveSceneStinger(makeScene(id: 'd2_s21_kul_muridi_pusu', backgroundId: 'kul_muridi_pusu', audioId: 'amb_pusu_sessizlik')),
        Sfx.horrorRiser,
      );
      expect(resolveSceneStinger(makeScene(backgroundId: 'yanan_lonca_salonu', audioId: 'amb_yangin')), Sfx.horrorRiser);
      expect(resolveSceneStinger(makeScene(backgroundId: 'veba_evi', audioId: 'amb_veba_inleme')), Sfx.horrorRiser);
      expect(resolveSceneStinger(makeScene(id: 'd3_s17_mahzen_tuzagi', backgroundId: 'mahzen_koridoru')), Sfx.horrorRiser);

      expect(resolveSceneStinger(makeScene(backgroundId: 'kulube_ici_gece', audioId: 'amb_ruya_fisilti')), Sfx.whisperStinger);
      expect(resolveSceneStinger(makeScene(backgroundId: 'fisilti_korusu_siniri')), Sfx.whisperStinger);
      expect(resolveSceneStinger(makeScene(backgroundId: 'sis_yolu')), Sfx.whisperStinger);

      expect(resolveSceneStinger(makeScene(backgroundId: 'kul_koyu_mezarlik')), Sfx.bellToll);
      expect(resolveSceneStinger(makeScene(backgroundId: 'karantina_kapisi')), Sfx.bellToll);
      expect(resolveSceneStinger(makeScene(backgroundId: 'batik_sapel_ici')), Sfx.bellToll);
      expect(resolveSceneStinger(makeScene(backgroundId: 'hukum_salonu')), Sfx.bellToll);

      expect(resolveSceneStinger(makeScene(backgroundId: 'lonca_mahzeni')), Sfx.metalScrape);
      expect(resolveSceneStinger(makeScene(backgroundId: 'gizli_arsiv')), Sfx.metalScrape);
      expect(resolveSceneStinger(makeScene(backgroundId: 'gizli_tunel')), Sfx.metalScrape);
      expect(resolveSceneStinger(makeScene(backgroundId: 'karantina_barikati')), Sfx.metalScrape);

      expect(resolveSceneStinger(makeScene(backgroundId: 'kul_koyu_sokak')), Sfx.crowScreech);
      expect(resolveSceneStinger(makeScene(backgroundId: 'kervan_enkazi')), Sfx.crowScreech);
      expect(resolveSceneStinger(makeScene(backgroundId: 'terk_edilmis_gozcu_kulesi')), Sfx.crowScreech);

      expect(
        resolveSceneStinger(makeScene(isEnding: true, endingType: EndingType.death)),
        Sfx.deathBell,
      );
      expect(
        resolveSceneStinger(makeScene(isEnding: true, endingType: EndingType.peacefulReturn)),
        Sfx.bellToll,
      );

      expect(resolveSceneStinger(makeScene(backgroundId: 'yanik_saban_hani', audioId: 'amb_han_ocak')), isNull);
      expect(resolveSceneStinger(makeScene(backgroundId: 'kul_ovasi', audioId: 'amb_kul_ruzgari')), isNull);
    });
  });

  group('Ses dosyaları (assets/audio)', () {
    test('32 WAV ve 12 BGM M4A dosyası vardır; geçerli format ve döngü dikişine sahiptir', () {
      const expected = [
        'ui_click.wav', 'page_turn.wav', 'dice_roll.wav', 'dice_disaster.wav', 'dice_good.wav', 'dice_crit.wav',
        'coin_clink.wav', 'item_use.wav',
        'sfx_heartbeat.wav', 'sfx_whisper.wav', 'sfx_horror_riser.wav', 'sfx_metal_scrape.wav',
        'sfx_bell_toll.wav', 'sfx_crow.wav', 'sfx_damage.wav', 'sfx_death.wav',
        'ambient_wind.wav', 'ambient_campfire.wav', 'ambient_tavern.wav', 'ambient_swamp.wav',
        'ambient_cave.wav', 'ambient_storm.wav', 'ambient_fire.wav',
        'ambient_whispers.wav', 'ambient_heartbeat.wav',
        'ambient_river.wav', 'ambient_forest.wav', 'ambient_church.wav', 'ambient_crowd.wav',
        'ambient_drip.wav', 'ambient_gong.wav', 'ambient_night.wav',
      ];
      expect({for (final s in Sfx.values) s.file, for (final a in Ambient.values) a.file}, expected.toSet());
      expect(File('assets/audio/bgm/.gitkeep').existsSync(), isTrue);
      for (final track in BgmTrack.values) {
        final f = File('assets/audio/${track.file}');
        expect(f.existsSync(), isTrue, reason: track.file);
        expect(f.lengthSync(), greaterThan(100 * 1024), reason: track.file);
        final head = f.readAsBytesSync().sublist(4, 8);
        expect(String.fromCharCodes(head), 'ftyp', reason: '${track.file} M4A başlığı');
      }
      for (final name in expected) {
        final f = File('assets/audio/$name');
        expect(f.existsSync(), isTrue, reason: name);
        final b = f.readAsBytesSync();
        final d = ByteData.sublistView(b);
        expect(String.fromCharCodes(b.sublist(0, 4)), 'RIFF', reason: name);
        expect(String.fromCharCodes(b.sublist(8, 12)), 'WAVE', reason: name);
        expect(d.getUint16(22, Endian.little), 1, reason: '$name mono');
        expect(d.getUint32(24, Endian.little), 22050, reason: '$name örnekleme');
        expect(d.getUint16(34, Endian.little), 16, reason: '$name bit');
        final frames = (b.length - 44) ~/ 2;
        final seconds = frames / 22050;
        if (name.startsWith('ambient_')) {
          expect(seconds, greaterThan(8), reason: name);
          // Döngü dikişi: ilk ve son örnek yakın (tık sesi yok).
          final first = d.getInt16(44, Endian.little) / 32767;
          final last = d.getInt16(b.length - 2, Endian.little) / 32767;
          expect((first - last).abs(), lessThan(0.08), reason: '$name dikiş');
        } else {
          expect(seconds, lessThan(5), reason: name);
        }
        // Sessiz dosya değil.
        var peak = 0;
        for (var i = 44; i + 1 < b.length; i += 2) {
          peak = max(peak, d.getInt16(i, Endian.little).abs());
        }
        expect(peak, greaterThan(3000), reason: '$name sessiz');
      }
    });

    test('pubspec: audioplayers bağımlılığı ve assets/audio/ ile assets/audio/bgm/ dizinleri tanımlı', () {
      final y = File('pubspec.yaml').readAsStringSync();
      expect(y, contains('audioplayers:'));
      expect(y, contains('- assets/audio/'));
      expect(y, contains('- assets/audio/bgm/'));
    });
  });

  group('Ses Aç/Kapat düğmesi', () {
    testWidgets('Düğme ikonu değiştirir, tercihi kaydeder ve açarken tık sesi çalar', (tester) async {
      final service = AudioService(backend: rec);
      await tester.pumpWidget(MaterialApp(home: Scaffold(body: Center(child: SoundToggleButton(audio: service)))));
      expect(find.byKey(const Key('sound_on')), findsOneWidget);
      await tester.tap(find.byKey(const Key('sound_toggle')));
      await tester.pump();
      expect(service.muted, isTrue);
      expect(find.byKey(const Key('sound_off')), findsOneWidget);
      expect(rec.sfx, isEmpty); // sessize alırken ses çalmaz
      await tester.tap(find.byKey(const Key('sound_toggle')));
      await tester.pump();
      expect(service.muted, isFalse);
      expect(find.byKey(const Key('sound_on')), findsOneWidget);
      expect(rec.sfx, [Sfx.uiClick]);
    });

    testWidgets('Ana Menü ve oyun üst barı (ResourceBar) düğmeyi gösterir; paylaşılan servis her ikisinde aynıdır', (tester) async {
      _phone(tester);
      await tester.pumpWidget(const TheLuckOfFateApp());
      await tester.pump();
      expect(AudioService.instance.desiredBgm, BgmTrack.kulKoyu);
      expect(AudioService.instance.desiredAmbient, Ambient.wind);
      expect(find.byKey(const Key('sound_toggle')), findsOneWidget);
      await tester.tap(find.byKey(const Key('sound_toggle')));
      await tester.pump();
      expect(AudioService.instance.muted, isTrue);

      await tester.pumpWidget(MaterialApp(home: Scaffold(body: ResourceBar(gameState: GameState()))));
      await tester.pump();
      expect(find.byKey(const Key('sound_toggle')), findsOneWidget);
      expect(find.byKey(const Key('sound_off')), findsOneWidget); // aynı servis: sessiz durumu görünür
    });
  });

  group('Oyun akışına bağlı sesler', () {
    testWidgets('Zar: dönerken kemik zar sesi, durunca banda uygun sonuç sesi', (tester) async {
      _phone(tester);
      final ch = _day1();
      final choice = ch.findScene('d1_s02_kulube_esigi')!.choices.firstWhere((c) => c.requiresDice);
      final expected = DiceEngine(random: Random(7)).roll().tier;
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: DiceOverlay(
            diceEngine: DiceEngine(random: Random(7)),
            gameState: GameState(),
            choice: choice,
            onConfirm: (a, b) {},
          ),
        ),
      ));
      await tester.pump();
      expect(rec.sfx.first, Sfx.diceRoll);
      await tester.pump(const Duration(seconds: 3));
      final tierSfx = switch (expected) {
        DiceOutcomeTier.criticalFailure => Sfx.diceDisaster,
        DiceOutcomeTier.failure => null,
        DiceOutcomeTier.neutral || DiceOutcomeTier.success => Sfx.diceGood,
        DiceOutcomeTier.criticalSuccess => Sfx.diceCrit,
      };
      if (tierSfx == null) {
        expect(rec.sfx, [Sfx.diceRoll]);
      } else {
        expect(rec.sfx, [Sfx.diceRoll, tierSfx]);
      }
    });

    testWidgets('Oyun ekranı: ilk sahnenin (rüya) fısıltı ortamı başlar; seçim tık sesi + sayfa çevirme çalar; kapanınca ortam durur', (tester) async {
      _phone(tester);
      SharedPreferences.setMockInitialValues({});
      final ch = _day1();
      final state = GameState();
      await tester.pumpWidget(MaterialApp(home: GameScreen(gameState: state, diceEngine: DiceEngine(), chapter: ch)));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
      expect(rec.ambient, contains('start:whispers'));
      expect(AudioService.instance.desiredAmbient, Ambient.whispers);

      // Ana diyalog tamamlanır, zarsız ilk seçim yapılır.
      for (var i = 0; i < 30; i++) {
        final cont = find.byKey(const Key('dialogue_continue'));
        if (cont.evaluate().isEmpty) {
          break;
        }
        await tester.ensureVisible(cont);
        await tester.pump();
        await tester.tap(cont);
        await tester.pump(const Duration(seconds: 3));
      }
      await tester.pump(const Duration(seconds: 3));
      final scene = ch.findScene(state.currentSceneId!)!;
      final choice = scene.choices.firstWhere((c) => !c.requiresDice && c.responseDialogue == null && state.canSelectChoice(c));
      final f = find.text(choice.text);
      await tester.scrollUntilVisible(
        f,
        80,
        scrollable: find.descendant(of: find.byType(ListView), matching: find.byType(Scrollable)),
      );
      await tester.ensureVisible(f);
      await tester.pump();
      rec.sfx.clear();
      await tester.tap(f);
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 400));
      expect(rec.sfx, containsAll([Sfx.uiClick, Sfx.pageTurn]));

      await tester.pumpWidget(const SizedBox());
      expect(rec.ambient.last, 'stop');
      expect(AudioService.instance.desiredAmbient, isNull);
      expect(rec.bgm.last, 'stop');
      expect(AudioService.instance.desiredBgm, isNull);
    });

    testWidgets('Çanta: tüketilebilir kullanımı eşya sesi çalar', (tester) async {
      _phone(tester);
      final state = GameState();
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: SingleChildScrollView(child: ConsumableRows(gameState: state, items: state.bagItems, showEmpty: true)),
        ),
      ));
      await tester.tap(find.byKey(const Key('use_item_0')));
      await tester.pump();
      expect(rec.sfx, [Sfx.itemUse]);
    });

    testWidgets('Kamp Ateşi: yetenek öğrenme sesi ve devam düğmesi tık sesi çalar', (tester) async {
      _phone(tester);
      final state = GameState()..grantSkillPoint();
      var continued = false;
      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: SingleChildScrollView(
            child: CampfireScreen(gameState: state, day: 1, dayTitle: 'Gün', onContinue: () => continued = true),
          ),
        ),
      ));
      final learn = find.byKey(const Key('learn_kilic_sert_kabuk'));
      await tester.ensureVisible(learn);
      await tester.tap(learn);
      await tester.pump();
      expect(rec.sfx, [Sfx.diceGood]);
      final go = find.byKey(const Key('camp_continue'));
      if (go.evaluate().isNotEmpty) {
        await tester.ensureVisible(go);
        await tester.tap(go);
        await tester.pump();
        expect(continued, isTrue);
        expect(rec.sfx, [Sfx.diceGood, Sfx.uiClick]);
      }
    });

    testWidgets('Oyun ekranı: hasar darbesi, düşük Can kalp atışı ve ölüm çanı çalar', (tester) async {
      _phone(tester);
      SharedPreferences.setMockInitialValues({});

      const chapter = DayChapterModel(
        day: 1,
        dayTitle: 'Gerilim Testi',
        entrySceneId: 'd1_s01_giris',
        scenes: [
          SceneModel(
            id: 'd1_s01_giris',
            day: 1,
            title: 'Giriş',
            backgroundId: 'yanik_saban_hani',
            audioId: 'amb_han_ocak',
            skipSceneDrain: true,
            dialogue: [DialogueLine(text: 'Başlangıç')],
            choices: [
              ChoiceModel(
                id: 'c_hit',
                text: 'Yaralan',
                requiresDice: false,
                statChanges: StatChanges(health: -70),
                nextSceneId: 'd1_s02_pusu',
              ),
            ],
          ),
          SceneModel(
            id: 'd1_s02_pusu',
            day: 1,
            title: 'Pusu',
            backgroundId: 'kul_muridi_pusu',
            audioId: 'amb_pusu_sessizlik',
            skipSceneDrain: true,
            dialogue: [DialogueLine(text: 'Pusu')],
            choices: [
              ChoiceModel(
                id: 'c_die',
                text: 'Düş',
                requiresDice: false,
                statChanges: StatChanges(health: -50),
                nextSceneId: 'd1_s02_pusu',
              ),
            ],
          ),
        ],
      );

      final state = GameState();
      await tester.pumpWidget(MaterialApp(home: GameScreen(gameState: state, diceEngine: DiceEngine(), chapter: chapter)));
      await tester.pump(const Duration(seconds: 1));
      await tester.pump(const Duration(milliseconds: 500));
      final hitBtn = find.text('Yaralan');
      await tester.ensureVisible(hitBtn);
      await tester.pump();
      await tester.tap(hitBtn);
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));

      expect(state.health, 30);
      expect(rec.sfx, containsAll([Sfx.damageHit, Sfx.heartbeat, Sfx.horrorRiser]));
      expect(rec.ambient.last, 'start:heartbeat');
      expect(rec.bgm.last, 'start:catisma');

      // Diyalog bitip seçenek paneli açılınca ölümcül darbeye basılır -> deathBell çalmalı.
      await tester.pump(const Duration(seconds: 1));
      await tester.pump(const Duration(milliseconds: 500));
      rec.sfx.clear();
      final dieBtn = find.text('Düş');
      await tester.ensureVisible(dieBtn);
      await tester.pump();
      await tester.tap(dieBtn);
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 500));
      expect(state.isDead, isTrue);
      expect(rec.sfx, contains(Sfx.deathBell));
    });
  });
}
