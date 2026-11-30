/// Atmosferik ana menü ve "Kader Kuralları" ekranı.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/dice_engine.dart';
import '../../core/game_state.dart';
import '../../core/save_service.dart';
import '../../core/story_repository.dart';
import '../game_screen/game_screen.dart';
import '../widgets/d36_die.dart';
import '../../core/audio_service.dart';
import '../../core/scene_audio.dart';
import '../widgets/sound_toggle.dart';

class MainMenuScreen extends StatefulWidget {
  const MainMenuScreen({
    super.key,
    this.saveService = const SaveService(),
    this.repository = const StoryRepository(),
    this.diceEngine,
  });

  final SaveService saveService;
  final StoryRepository repository;
  final DiceEngine? diceEngine;

  @override
  State<MainMenuScreen> createState() => _MainMenuScreenState();
}

class _MainMenuScreenState extends State<MainMenuScreen>
    with SingleTickerProviderStateMixin {
  late final AnimationController _glow;
  bool _hasSave = false;
  bool _loading = false;

  @override
  void initState() {
    super.initState();
    _glow = AnimationController(
      vsync: this,
      duration: const Duration(seconds: 6),
    )..repeat();
    final (bgm, ambient) = mainMenuAudio;
    AudioService.instance.playBgm(bgm);
    AudioService.instance.playAmbient(ambient);
    _refreshSave();
  }

  @override
  void dispose() {
    _glow.dispose();
    super.dispose();
  }

  Future<void> _refreshSave() async {
    final has = await widget.saveService.hasSave();
    if (mounted) {
      setState(() => _hasSave = has);
    }
  }

  Future<void> _start({required bool resume}) async {
    if (_loading) {
      return;
    }
    AudioService.instance.playSfx(Sfx.uiClick);
    setState(() => _loading = true);
    try {
      final state = GameState();
      var chapterEnd = false;
      var day = 1;
      if (resume) {
        final data = await widget.saveService.load();
        if (data != null) {
          state.loadFromJson(data);
          chapterEnd =
              data[SaveService.chapterEndKey] != null ||
              data[SaveService.campKey] != null;
          day = StoryRepository.dayOfSceneId(state.currentSceneId) ?? 1;
        }
      } else {
        await widget.saveService.clear();
      }
      final chapter = await widget.repository.loadDay(day);
      if (!mounted) {
        return;
      }
      await Navigator.of(context).push(
        MaterialPageRoute<void>(
          builder: (_) => GameScreen(
            gameState: state,
            diceEngine: widget.diceEngine ?? DiceEngine(),
            chapter: chapter,
            saveService: widget.saveService,
            repository: widget.repository,
            resumeChapterEnd: chapterEnd,
          ),
        ),
      );
      await _refreshSave();
      if (mounted) {
        final (bgm, ambient) = mainMenuAudio;
        AudioService.instance.playBgm(bgm);
        AudioService.instance.playAmbient(ambient);
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Hikaye yüklenemedi: $e')));
      }
    } finally {
      if (mounted) {
        setState(() => _loading = false);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: RadialGradient(
            center: Alignment(0, -0.5),
            radius: 1.2,
            colors: [Color(0xFF2A1618), AppColors.charcoal, AppColors.obsidian],
            stops: [0, 0.5, 1],
          ),
        ),
        child: SafeArea(
          child: Stack(
            children: [
              Center(
                child: SingleChildScrollView(
                  padding: const EdgeInsets.all(24),
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(maxWidth: 380),
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      crossAxisAlignment: CrossAxisAlignment.stretch,
                      children: [
                        Center(
                          child: AnimatedBuilder(
                            animation: _glow,
                            builder: (context, _) => D36Die(
                              size: 150,
                              rotation: _glow.value * 6.2832 * 0.25,
                              glow: Color.lerp(
                                AppColors.gold,
                                AppColors.blood,
                                (0.5 + 0.5 * (1 - (_glow.value * 2 - 1).abs())),
                              )!,
                              child: const Text(
                                '36',
                                style: TextStyle(
                                  color: AppColors.gold,
                                  fontSize: 38,
                                  fontWeight: FontWeight.w900,
                                ),
                              ),
                            ),
                          ),
                        ),
                        const SizedBox(height: 18),
                        const Text(
                          'THE LUCK OF FATE',
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            color: AppColors.gold,
                            fontSize: 30,
                            fontWeight: FontWeight.w900,
                            letterSpacing: 4,
                            shadows: [
                              Shadow(color: AppColors.blood, blurRadius: 16),
                            ],
                          ),
                        ),
                        const SizedBox(height: 4),
                        const Text(
                          'Drakmor · Kaderin Zarı Atıldı',
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            color: AppColors.parchmentDim,
                            fontStyle: FontStyle.italic,
                            letterSpacing: 1.2,
                          ),
                        ),
                        const SizedBox(height: 36),
                        _MenuButton(
                          label: 'Yeni Yolculuğa Başla',
                          primary: true,
                          onPressed: _loading
                              ? null
                              : () => _start(resume: false),
                        ),
                        const SizedBox(height: 12),
                        _MenuButton(
                          label: 'Yolculuğa Devam Et',
                          onPressed: (_hasSave && !_loading)
                              ? () => _start(resume: true)
                              : null,
                        ),
                        const SizedBox(height: 12),
                        _MenuButton(
                          label: 'Kader Kuralları (Nasıl Oynanır)',
                          onPressed: () => Navigator.of(context).push(
                            MaterialPageRoute<void>(
                              builder: (_) => const RulesScreen(),
                            ),
                          ),
                        ),
                        if (_loading) ...[
                          const SizedBox(height: 20),
                          const Center(
                            child: SizedBox(
                              width: 22,
                              height: 22,
                              child: CircularProgressIndicator(
                                strokeWidth: 2,
                                color: AppColors.gold,
                              ),
                            ),
                          ),
                        ],
                      ],
                    ),
                  ),
                ),
              ),
              const Positioned(top: 8, right: 8, child: SoundToggleButton()),
            ],
          ),
        ),
      ),
    );
  }
}

class _MenuButton extends StatelessWidget {
  const _MenuButton({
    required this.label,
    required this.onPressed,
    this.primary = false,
  });

  final String label;
  final VoidCallback? onPressed;
  final bool primary;

  @override
  Widget build(BuildContext context) {
    final enabled = onPressed != null;
    return Opacity(
      opacity: enabled ? 1 : 0.4,
      child: Material(
        color: primary
            ? AppColors.blood
            : AppColors.charcoal.withValues(alpha: 0.9),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(4),
          side: const BorderSide(color: AppColors.gold, width: 1.6),
        ),
        child: InkWell(
          onTap: onPressed,
          borderRadius: BorderRadius.circular(4),
          child: Padding(
            padding: const EdgeInsets.symmetric(vertical: 15, horizontal: 12),
            child: Text(
              label,
              textAlign: TextAlign.center,
              style: const TextStyle(
                color: AppColors.parchment,
                fontSize: 16,
                fontWeight: FontWeight.w700,
                letterSpacing: 0.8,
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class RulesScreen extends StatelessWidget {
  const RulesScreen({super.key});

  @override
  Widget build(BuildContext context) {
    Widget section(String title, List<String> lines) => Padding(
      padding: const EdgeInsets.only(bottom: 18),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            style: const TextStyle(
              color: AppColors.gold,
              fontSize: 17,
              fontWeight: FontWeight.w800,
              letterSpacing: 1,
            ),
          ),
          const SizedBox(height: 6),
          for (final l in lines)
            Padding(
              padding: const EdgeInsets.only(bottom: 4),
              child: Text('• $l', style: const TextStyle(height: 1.45)),
            ),
        ],
      ),
    );

    return Scaffold(
      appBar: AppBar(title: const Text('Kader Kuralları')),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 560),
          child: ListView(
            padding: const EdgeInsets.all(20),
            children: [
              section('🎲 36 Yüzlü Kader Zarı', const [
                'Riskli seçimler d36 ile çözülür (1–36).',
                '1–6: Kritik Başarısızlık (Felaket)',
                '7–15: Başarısızlık',
                '16–25: Nötr (Bedelli Denge)',
                '26–33: Başarı',
                '34–36: Kritik Başarı (Kaderin Müdahalesi)',
              ]),
              section('🪙 Kader Jetonu', const [
                '3 jetonla başlarsın (temel sınır 5; yetenek ve tılsımlarla 8\'e çıkabilir).',
                'Her atışta yalnızca 1 jeton harcayabilirsin.',
                'Yeniden At: zarı iptal edip yeniden atar.',
                '+4 Ekle / -4 Çıkar: sonucu kaydırır (Zarı Bük yeteneğiyle +6 / -6).',
              ]),
              section('❤️ Hayatta Kalma', const [
                'Can, Tokluk ve Susuzluk 100 ile başlar; Altın 50.',
                'Her sahne geçişinde Tokluk 3, Susuzluk 4 düşer.',
                'Biri sıfıra inerse Can kaybedersin; Can 0 olursa ölürsün.',
              ]),
              section('🎒 Çanta ve Ekipman', const [
                'Yırtık Kese 3, Deri Heybe 6, Kaşif Sırt Çantası 9 tüketilebilir slot taşır.',
                'Su Matarası, Kurutulmuş Et, Şifa Merhemi ve Panzehir istediğin an kullanılır; çanta doluysa hemen kullanılır.',
                'Silah, Zırh/Pelerin ve Tılsım olmak üzere 3 ekipman slotun var; bonusları etiketli zarlara otomatik eklenir.',
                'Hikâye eşyaları çanta slotu kaplamaz.',
              ]),
              section('🤝 Yoldaşlar', const [
                '3. Gün\'de Darya (Çatışma +2), Pip (Gizlilik +2) veya Marn (İrfan +2) yoldaşın olabilir.',
              ]),
              section('🔥 Kamp Ateşi ve Yetenekler', const [
                'Her gün sonunda Kamp Ateşi yanar: erzak kullan, +1 Yetenek Puanı kazan.',
                'Kılıç, Gölge ve İrfan dallarında 3 kademe vardır; bir kademe öncekini gerektirir.',
              ]),
              section('🏴 Seçimler ve Bayraklar', const [
                'Seçimlerin hikaye bayrakları açar; bazı yollar yalnızca belirli bayraklarla görünür.',
                'Oyun her sahne geçişinde otomatik kaydedilir.',
              ]),
            ],
          ),
        ),
      ),
    );
  }
}
