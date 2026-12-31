/// Atmosferik ana menü ve "Kader Kuralları" ekranı.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/dice_engine.dart';
import '../../core/game_state.dart';
import '../../core/save_service.dart';
import '../../core/story_repository.dart';
import '../game_screen/game_screen.dart';
import '../settings/settings_dialog.dart';
import '../widgets/d36_die.dart';
import '../../core/audio_service.dart';
import '../../core/scene_audio.dart';
import '../widgets/glyphs.dart';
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

  Future<bool> _confirmOverwrite() async {
    final ok = await showDialog<bool>(
      context: context,
      barrierColor: Colors.black87,
      builder: (dialogContext) => AlertDialog(
        key: const Key('new_game_confirm_dialog'),
        backgroundColor: AppColors.charcoal,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(8),
          side: const BorderSide(color: AppColors.gold, width: 1.5),
        ),
        title: const Text(
          'Yeni Yolculuğa Başla',
          style: TextStyle(color: AppColors.gold, fontWeight: FontWeight.w800),
        ),
        content: const Text(
          'Mevcut yolculuğun silinecek. Yeni bir yolculuğa başlamak istiyor musun?',
          style: TextStyle(color: AppColors.parchment),
        ),
        actions: [
          TextButton(
            key: const Key('new_game_cancel'),
            onPressed: () => Navigator.of(dialogContext).pop(false),
            child: const Text(
              'Vazgeç',
              style: TextStyle(color: AppColors.parchmentDim),
            ),
          ),
          FilledButton(
            key: const Key('new_game_confirm'),
            onPressed: () => Navigator.of(dialogContext).pop(true),
            child: const Text('Yeni Başlat'),
          ),
        ],
      ),
    );
    return ok == true;
  }

  Future<void> _openSaveSlots() async {
    if (_loading) {
      return;
    }
    AudioService.instance.playSfx(Sfx.uiClick);
    var slots = await widget.saveService.listSlots();
    var active = await widget.saveService.getActiveSlot();
    if (!mounted) {
      return;
    }
    await showDialog<void>(
      context: context,
      barrierColor: Colors.black87,
      builder: (dialogContext) => StatefulBuilder(
        builder: (context, setDialogState) {
          return AlertDialog(
            key: const Key('save_slots_dialog'),
            backgroundColor: AppColors.charcoal,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(8),
              side: const BorderSide(color: AppColors.gold, width: 1.8),
            ),
            title: const Text(
              'Kayıt Yuvaları',
              style: TextStyle(
                color: AppColors.gold,
                fontWeight: FontWeight.w800,
              ),
            ),
            content: SizedBox(
              width: 380,
              child: SingleChildScrollView(
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    for (var i = 0; i < slots.length; i++)
                      _SaveSlotCard(
                        index: i,
                        info: slots[i],
                        isActive: i == active,
                        onContinue: slots[i] == null
                            ? null
                            : () {
                                Navigator.of(dialogContext).pop();
                                _start(resume: true, slot: i);
                              },
                        onStartNew: () async {
                          if (slots[i] != null) {
                            await widget.saveService.setActiveSlot(i);
                            if (!await _confirmOverwrite()) {
                              return;
                            }
                          }
                          if (!dialogContext.mounted) return;
                          Navigator.of(dialogContext).pop();
                          _start(resume: false, slot: i, skipConfirm: true);
                        },
                        onDelete: slots[i] == null
                            ? null
                            : () async {
                                await widget.saveService.clear(slot: i);
                                slots = await widget.saveService.listSlots();
                                active = await widget.saveService.getActiveSlot();
                                setDialogState(() {});
                                await _refreshSave();
                              },
                      ),
                  ],
                ),
              ),
            ),
            actions: [
              TextButton(
                onPressed: () => Navigator.of(dialogContext).pop(),
                child: const Text(
                  'Kapat',
                  style: TextStyle(color: AppColors.parchmentDim),
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  Future<void> _start({
    required bool resume,
    int? slot,
    bool skipConfirm = false,
  }) async {
    if (_loading) {
      return;
    }
    AudioService.instance.playSfx(Sfx.uiClick);
    if (slot != null) {
      await widget.saveService.setActiveSlot(slot);
    }
    if (!resume && !skipConfirm) {
      final hasExisting = await widget.saveService.hasSave();
      if (hasExisting) {
        if (!mounted) return;
        final confirmed = await _confirmOverwrite();
        if (!confirmed) {
          return;
        }
      }
    }
    if (!mounted) {
      return;
    }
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
            stopAudioOnDispose: false,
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
                              child: Text('36', style: AppType.title(size: 40, color: AppColors.gold)),
                            ),
                          ),
                        ),
                        const SizedBox(height: 22),
                        const Text(
                          'The Luck of Fate',
                          textAlign: TextAlign.center,
                          style: TextStyle(
                            fontFamily: kLogoFont,
                            fontSize: 54,
                            height: 1,
                            color: AppColors.parchment,
                            shadows: [Shadow(color: Colors.black, blurRadius: 18)],
                          ),
                        ),
                        const SizedBox(height: 10),
                        Text(
                          'Drakmor · Kaderin Zarı Atıldı',
                          textAlign: TextAlign.center,
                          style: AppType.label(size: 15, color: AppColors.gold, spacing: 2),
                        ),
                        const SizedBox(height: 8),
                        const OrnamentDivider(padding: 14),
                        const SizedBox(height: 10),
                        _MenuButton(
                          label: 'Yeni Yolculuğa Başla',
                          primary: true,
                          onPressed: _loading
                              ? null
                              : () => _start(resume: false),
                        ),
                        _MenuButton(
                          label: 'Yolculuğa Devam Et',
                          onPressed: (_hasSave && !_loading)
                              ? () => _start(resume: true)
                              : null,
                        ),
                        _MenuButton(
                          buttonKey: const Key('save_slots_button'),
                          label: 'Kayıt Yuvaları',
                          onPressed: _loading ? null : _openSaveSlots,
                        ),
                        _MenuButton(
                          label: 'Kader Kuralları',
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
              Positioned(
                top: 8,
                right: 8,
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Tooltip(
                      message: 'Ayarlar',
                      child: InkResponse(
                        key: const Key('settings_button'),
                        radius: 22,
                        onTap: () => showSettingsDialog(context),
                        child: const SizedBox(
                          width: 42,
                          height: 42,
                          child: Center(child: GlyphIcon(Glyph.cog, size: 22, color: AppColors.gold)),
                        ),
                      ),
                    ),
                    const SoundToggleButton(size: 42),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Menü satırı: kutusuz, büyük küçük-harf yazı; birincil seçenek kan kırmızısı süs çizgisiyle.
class _MenuButton extends StatelessWidget {
  const _MenuButton({
    this.buttonKey,
    required this.label,
    required this.onPressed,
    this.primary = false,
  });

  final Key? buttonKey;
  final String label;
  final VoidCallback? onPressed;
  final bool primary;

  @override
  Widget build(BuildContext context) {
    final enabled = onPressed != null;
    return Opacity(
      opacity: enabled ? 1 : 0.32,
      child: InkWell(
        key: buttonKey,
        onTap: onPressed,
        splashColor: AppColors.gold.withValues(alpha: 0.08),
        child: Padding(
          padding: const EdgeInsets.symmetric(vertical: 13),
          child: Column(
            children: [
              Text(
                label,
                textAlign: TextAlign.center,
                style: AppType.label(
                  size: primary ? 24 : 20,
                  color: primary ? AppColors.parchment : AppColors.gold,
                  spacing: 1.4,
                ),
              ),
              if (primary) ...[
                const SizedBox(height: 6),
                Container(
                  width: 120,
                  height: 1,
                  decoration: const BoxDecoration(
                    gradient: LinearGradient(colors: [Colors.transparent, AppColors.bloodBright, Colors.transparent]),
                  ),
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }
}

class _SaveSlotCard extends StatelessWidget {
  const _SaveSlotCard({
    required this.index,
    required this.info,
    required this.isActive,
    required this.onContinue,
    required this.onStartNew,
    required this.onDelete,
  });

  final int index;
  final SaveSlotInfo? info;
  final bool isActive;
  final VoidCallback? onContinue;
  final VoidCallback onStartNew;
  final VoidCallback? onDelete;

  @override
  Widget build(BuildContext context) {
    return Container(
      key: Key('save_slot_$index'),
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.fromLTRB(12, 10, 10, 8),
      decoration: BoxDecoration(
        border: Border(
          left: BorderSide(color: isActive ? AppColors.bloodBright : AppColors.goldDim, width: 2),
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            'Yuva ${index + 1}${isActive ? ' (Etkin)' : ''}',
            style: AppType.label(size: 16),
          ),
          const SizedBox(height: 3),
          Text(
            info == null
                ? 'Boş yuva'
                : '${info!.day}. Gün · Can ${info!.health} · ${info!.gold} Altın'
                    '${info!.companionName != null ? ' · ${info!.companionName}' : ''}',
            style: AppType.body(size: 14.5, color: AppColors.parchmentDim, height: 1.3),
          ),
          const SizedBox(height: 8),
          Wrap(
            spacing: 8,
            runSpacing: 6,
            children: [
              if (onContinue != null)
                FilledButton(
                  key: Key('slot_continue_$index'),
                  onPressed: onContinue,
                  child: const Text('Devam Et'),
                ),
              OutlinedButton(
                key: Key('slot_new_$index'),
                onPressed: onStartNew,
                child: Text(info == null ? 'Bu Yuvada Başla' : 'Yeni Başlat'),
              ),
              if (onDelete != null)
                TextButton(
                  key: Key('slot_delete_$index'),
                  onPressed: onDelete,
                  child: const Text(
                    'Sil',
                    style: TextStyle(color: AppColors.bloodBright),
                  ),
                ),
            ],
          ),
        ],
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
          Text(title, style: AppType.label(size: 20, spacing: 1.2)),
          const SizedBox(height: 8),
          for (final l in lines)
            Padding(
              padding: const EdgeInsets.only(bottom: 6),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Padding(
                    padding: const EdgeInsets.only(top: 1, right: 10),
                    child: Text('·', style: AppType.body(size: 17, color: AppColors.gold)),
                  ),
                  Expanded(child: Text(l, style: AppType.body(size: 16.5, height: 1.45))),
                ],
              ),
            ),
        ],
      ),
    );

    return Scaffold(
      appBar: AppBar(title: Text('Kader Kuralları', style: AppType.title(size: 22, color: AppColors.gold))),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 560),
          child: ListView(
            padding: const EdgeInsets.all(20),
            children: [
              section('36 Yüzlü Kader Zarı', const [
                'Riskli seçimler d36 ile çözülür (1–36).',
                '1–6: Kritik Başarısızlık (Felaket)',
                '7–15: Başarısızlık',
                '16–25: Nötr (Bedelli Denge)',
                '26–33: Başarı',
                '34–36: Kritik Başarı (Kaderin Müdahalesi)',
              ]),
              section('Kader Jetonu', const [
                '3 jetonla başlarsın (temel sınır 5; yetenek ve tılsımlarla 8\'e çıkabilir).',
                'Her atışta yalnızca 1 jeton harcayabilirsin.',
                'Yeniden At: zarı iptal edip yeniden atar.',
                '+4 Ekle: sonucu yükseltir (Zarı Bük yeteneğiyle +6; pasif zar bonusu en fazla +4 tavanlıdır).',
              ]),
              section('Hayatta Kalma', const [
                'Can, Tokluk ve Susuzluk 100 ile başlar; Altın 50.',
                'Her sahne geçişinde Tokluk 3, Susuzluk 4 düşer.',
                'Biri sıfıra inerse Can kaybedersin; Can 0 olursa ölürsün.',
              ]),
              section('Çanta ve Ekipman', const [
                'Yırtık Kese 3, Deri Heybe 6, Kaşif Sırt Çantası 9 tüketilebilir slot taşır.',
                'Su Matarası, Kurutulmuş Et, Şifa Merhemi ve Panzehir istediğin an kullanılır; çanta doluysa hemen kullanılır.',
                'Silah, Zırh/Pelerin ve Tılsım olmak üzere 3 ekipman slotun var; bonusları etiketli zarlara otomatik eklenir.',
                'Hikâye eşyaları çanta slotu kaplamaz.',
              ]),
              section('Yoldaşlar', const [
                '3. Gün\'de Darya (Çatışma +2), Pip (Gizlilik +2) veya Marn (İrfan +2) yoldaşın olabilir.',
              ]),
              section('Kamp Ateşi ve Yetenekler', const [
                'Her gün sonunda Kamp Ateşi yanar: erzak kullan, +1 Yetenek Puanı kazan.',
                'Kılıç, Gölge ve İrfan dallarında 3 kademe vardır; bir kademe öncekini gerektirir.',
              ]),
              section('Seçimler ve Bayraklar', const [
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
