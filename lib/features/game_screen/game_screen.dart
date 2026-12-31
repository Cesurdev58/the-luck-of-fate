/// "The Luck of Fate" ana oyun ekranı: sahne akışı, seçimler, zar ve otomatik kayıt.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/audio_service.dart';
import '../../core/dice_bonus.dart';
import '../../core/dice_engine.dart';
import '../../core/game_state.dart';
import '../../core/save_service.dart';
import '../../core/scene_audio.dart';
import '../../core/story_repository.dart';
import '../../models/scene_model.dart';
import '../camp/campfire_screen.dart';
import '../dice_overlay/dice_overlay.dart';
import '../widgets/atmosphere.dart';
import 'choice_button.dart';
import 'companion_badge.dart';
import 'dialogue_box.dart';
import 'end_panels.dart';
import 'resource_bar.dart';

class GameScreen extends StatefulWidget {
  const GameScreen({
    super.key,
    required this.gameState,
    required this.diceEngine,
    required this.chapter,
    this.saveService = const SaveService(),
    this.repository = const StoryRepository(),
    this.resumeChapterEnd = false,
    this.stopAudioOnDispose = true,
  });

  final GameState gameState;
  final DiceEngine diceEngine;

  /// Başlangıç bölümü (kayıtlı sahnenin ya da 1. Günün bölümü). Diğer günler
  /// sahne kimliği ön ekine göre [repository] üzerinden dinamik yüklenir.
  final DayChapterModel chapter;
  final SaveService saveService;
  final StoryRepository repository;

  /// Kayıttan devam ederken oyuncu gün sonu kartındaysa `true`.
  final bool resumeChapterEnd;

  /// Ekran kapanırken döngülü ses kanallarını durdurup durdurmayacağı.
  final bool stopAudioOnDispose;

  @override
  State<GameScreen> createState() => _GameScreenState();
}

class _GameScreenState extends State<GameScreen> {
  SceneModel? _scene;

  /// Henüz yazılmamış sonraki gün sahnesi (ör. `d3_s01_kervan_kavsagi`):
  /// doluysa "Gün Tamamlandı — Yakında" kartı gösterilir.
  String? _chapterEndSceneId;

  /// Gün sonu Kamp Ateşi açıkken, kamptan sonra girilecek sahne.
  String? _campNextId;
  late DayChapterModel _chapter;
  final Map<int, DayChapterModel> _chapters = {};
  bool _dialogueDone = false;

  /// Bu sahne ziyaretinde oynatılan seçim cevapları (sohbet günlüğü).
  final List<_ResponseEntry> _log = [];
  bool _busy = false;
  bool _advancing = false;
  final ScrollController _scroll = ScrollController();

  @override
  void initState() {
    super.initState();
    _chapter = widget.chapter;
    _chapters[widget.chapter.day] = widget.chapter;
    final id = widget.gameState.currentSceneId;
    _scene = id == null ? null : widget.chapter.findScene(id);
    if (widget.resumeChapterEnd) {
      _applySceneAudio(_scene);
      _resumeAtChapterEnd();
    } else if (_scene == null && !widget.gameState.isGameOver) {
      final entry = widget.chapter.findScene(widget.chapter.entrySceneId)!;
      widget.gameState.transitionToScene(entry);
      _scene = entry;
      _applySceneAudio(_scene);
      _persist();
    } else {
      _applySceneAudio(_scene);
    }
  }

  void _applyAtmosphere((BgmTrack, Ambient) pair) {
    final (bgm, ambient) = pair;
    AudioService.instance.playBgm(bgm);
    AudioService.instance.playAmbient(ambient);
  }

  void _applySceneAudio(SceneModel? scene, {bool playStinger = true}) {
    if (widget.gameState.isGameOver) {
      _applyAtmosphere(endingAudio);
      return;
    }
    if (scene == null) {
      _applyAtmosphere(mainMenuAudio);
      return;
    }
    _applyAtmosphere(resolveSceneAudio(scene));
    if (playStinger) {
      final stinger = resolveSceneStinger(scene);
      if (stinger != null) {
        AudioService.instance.playSfx(stinger);
      }
    }
  }

  void _playHealthImpactSfx(int healthBefore, bool wasDeadBefore) {
    final state = widget.gameState;
    if (state.isDead && !wasDeadBefore) {
      AudioService.instance.playSfx(Sfx.deathBell);
      return;
    }
    if (state.health < healthBefore) {
      AudioService.instance.playSfx(Sfx.damageHit);
      if (!state.isDead && state.health <= 35) {
        AudioService.instance.playSfx(Sfx.heartbeat);
      }
    }
  }

  /// Bölüm sonu kartında kaydedilmiş oyunu sürdürür: hedef gün dosyası artık
  /// varsa (ör. yeni içerik eklenmişse) oyuna devam eder, yoksa kartı gösterir.
  Future<void> _resumeAtChapterEnd() async {
    final saved = await widget.saveService.load();
    final campId = saved?[SaveService.campKey] as String?;
    if (campId != null) {
      _applyAtmosphere(campfireAudio);
      // Kamp Ateşi sırasında çıkılmıştı: puan zaten verildi, kamp yeniden açılır.
      if (mounted) {
        setState(() => _campNextId = campId);
      }
      return;
    }
    final targetId = saved?[SaveService.chapterEndKey] as String?;
    if (targetId == null) {
      return;
    }
    final resumed = await _tryEnter(targetId);
    if (!mounted) {
      return;
    }
    setState(() {
      if (!resumed) {
        _chapterEndSceneId = targetId;
      }
    });
  }

  @override
  void dispose() {
    if (widget.stopAudioOnDispose) {
      AudioService.instance.stopAmbient();
      AudioService.instance.stopBgm();
    }
    _scroll.dispose();
    super.dispose();
  }

  Future<void> _persist() async {
    if (widget.gameState.isGameOver) {
      await widget.saveService.clear();
    } else {
      await widget.saveService.save(
        widget.gameState,
        chapterEndSceneId: _chapterEndSceneId,
        campSceneId: _campNextId,
      );
    }
  }

  /// Sahne kimliğinin gününe ait bölümü döndürür; önbellekte yoksa yükler.
  /// Gün dosyası yoksa `null`.
  Future<DayChapterModel?> _chapterForScene(String sceneId) async {
    final day = StoryRepository.dayOfSceneId(sceneId);
    if (day == null) {
      return _chapter;
    }
    final cached = _chapters[day];
    if (cached != null) {
      return cached;
    }
    final loaded = await widget.repository.tryLoadDay(day);
    if (loaded != null) {
      _chapters[day] = loaded;
    }
    return loaded;
  }

  /// Hedef sahneyi (gerekirse yeni günü yükleyerek) bulup geçiş yapar.
  /// Sahne ya da gün dosyası yoksa `false` döner.
  Future<bool> _tryEnter(
    String nextId, {
    StatChanges? stats,
    List<String> flags = const [],
    List<String> removeFlags = const [],
    List<String> grants = const [],
    List<String> consumeItems = const [],
  }) async {
    final chapter = await _chapterForScene(nextId);
    final next = chapter?.findScene(nextId);
    if (!mounted || chapter == null || next == null) {
      return false;
    }
    final goldBefore = widget.gameState.gold;
    final healthBefore = widget.gameState.health;
    final wasDeadBefore = widget.gameState.isDead;
    widget.gameState.transitionToScene(
      next,
      statChanges: stats,
      addFlags: flags,
      removeFlags: removeFlags,
      grantItems: grants,
      consumeItems: consumeItems,
    );
    _playTransitionSfx(goldBefore);
    _playHealthImpactSfx(healthBefore, wasDeadBefore);
    _applySceneAudio(widget.gameState.isDead ? _scene : next);
    setState(() {
      _chapter = chapter;
      _scene = widget.gameState.isDead ? _scene : next;
      _chapterEndSceneId = null;
      _dialogueDone = false;
      _log.clear();
    });
    return true;
  }

  Future<void> _handleChoiceTap(ChoiceModel choice) async {
    if (_busy || _advancing || !widget.gameState.canSelectChoice(choice)) {
      return;
    }
    if (!choice.requiresDice) {
      AudioService.instance.playSfx(Sfx.uiClick);
    }
    if (choice.requiresDice) {
      _busy = true;
      await showDialog<void>(
        context: context,
        barrierDismissible: false,
        barrierColor: Colors.black87,
        builder: (dialogContext) => DiceOverlay(
          diceEngine: widget.diceEngine,
          gameState: widget.gameState,
          choice: choice,
          onStateChanged: _persist,
          onConfirm: (result, outcome) {
            Navigator.of(dialogContext).pop();
            _advance(
              outcome.nextSceneId,
              // Zırh / Sert Kabuk: etiketli çatışma/tuzak hasarını azaltır.
              stats: widget.gameState.mitigate(
                _combine(choice.statChanges, outcome.statChanges),
                choice.diceTag,
              ),
              flags: [...choice.setFlags, ...outcome.setFlags],
              removeFlags: [...choice.removeFlags, ...outcome.removeFlags],
              grants: [...choice.grantItems, ...outcome.grantItems],
              consumeItems: choice.consumeItems,
            );
          },
        ),
      );
      _busy = false;
      return;
    }
    if (choice.responseDialogue != null) {
      _startResponse(choice);
      return;
    }
    final next = choice.nextSceneId;
    if (next != null) {
      await _advance(
        next,
        stats: choice.statChanges,
        flags: choice.setFlags,
        removeFlags: choice.removeFlags,
        grants: choice.grantItems,
        consumeItems: choice.consumeItems,
      );
    }
  }

  /// Zarsız seçime verilen karakter cevabını mevcut sahnede oynatır. `stay_in_scene` ise
  /// etkiler hemen uygulanır ve seçenek bu sahne boyunca gizlenir.
  void _startResponse(ChoiceModel choice) {
    if (choice.stayInScene) {
      final goldBefore = widget.gameState.gold;
      final healthBefore = widget.gameState.health;
      final wasDeadBefore = widget.gameState.isDead;
      widget.gameState.applyChoiceEffects(
        stats: choice.statChanges,
        flags: choice.setFlags,
        removeFlags: choice.removeFlags,
        items: choice.grantItems,
        consumeItems: choice.consumeItems,
      );
      widget.gameState.markChoiceUsed(choice);
      if (widget.gameState.gold != goldBefore) {
        AudioService.instance.playSfx(Sfx.coinClink);
      }
      _playHealthImpactSfx(healthBefore, wasDeadBefore);
      if (widget.gameState.isGameOver) {
        _applyAtmosphere(endingAudio);
      }
      _persist();
      _showNotices();
    }
    setState(() => _log.add(_ResponseEntry(choice)));
  }

  void _onResponseTyped(_ResponseEntry entry) {
    if (mounted) {
      setState(() => entry.typed = true);
    }
  }

  /// Cevap bittikten sonra "Devam ›": sohbette kal ya da sonraki sahneye geç.
  Future<void> _finishResponse() async {
    if (_log.isEmpty || _advancing) {
      return;
    }
    final entry = _log.last;
    final choice = entry.choice;
    setState(() => entry.closed = true);
    if (choice.stayInScene) {
      return;
    }
    final next = choice.nextSceneId;
    if (next != null) {
      await _advance(
        next,
        stats: choice.statChanges,
        flags: choice.setFlags,
        removeFlags: choice.removeFlags,
        grants: choice.grantItems,
        consumeItems: choice.consumeItems,
      );
    }
  }

  Future<void> _advance(
    String nextId, {
    required StatChanges stats,
    required List<String> flags,
    List<String> removeFlags = const [],
    List<String> grants = const [],
    List<String> consumeItems = const [],
  }) async {
    _advancing = true;
    try {
      final nextDay = StoryRepository.dayOfSceneId(nextId);
      if (nextDay != null && nextDay > _chapter.day) {
        // Gün tamamlandı: yeni güne geçmeden önce Kamp Ateşi (+1 Yetenek Puanı).
        final healthBefore = widget.gameState.health;
        final wasDeadBefore = widget.gameState.isDead;
        widget.gameState.applyChoiceEffects(
          stats: stats,
          flags: flags,
          removeFlags: removeFlags,
          items: grants,
          consumeItems: consumeItems,
        );
        _playHealthImpactSfx(healthBefore, wasDeadBefore);
        if (!widget.gameState.isGameOver) {
          widget.gameState.grantSkillPoint();
          _applyAtmosphere(campfireAudio);
          AudioService.instance.playSfx(Sfx.pageTurn);
          if (mounted) {
            setState(() => _campNextId = nextId);
          }
        } else {
          _applyAtmosphere(endingAudio);
        }
      } else {
        final entered = await _tryEnter(
          nextId,
          stats: stats,
          flags: flags,
          removeFlags: removeFlags,
          grants: grants,
          consumeItems: consumeItems,
        );
        if (!entered && mounted) {
          // Henüz yazılmamış sahne: çökmeden bölüm sonu kartı göster.
          final healthBefore = widget.gameState.health;
          final wasDeadBefore = widget.gameState.isDead;
          widget.gameState.applyChoiceEffects(
            stats: stats,
            flags: flags,
            removeFlags: removeFlags,
            items: grants,
            consumeItems: consumeItems,
          );
          _playHealthImpactSfx(healthBefore, wasDeadBefore);
          if (widget.gameState.isGameOver) {
            _applyAtmosphere(endingAudio);
          }
          setState(() {
            _chapterEndSceneId = nextId;
          });
        }
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Bölüm yüklenemedi: $e')));
      }
    } finally {
      _advancing = false;
    }
    await _persist();
    _showNotices();
    if (_scroll.hasClients) {
      _scroll.jumpTo(0);
    }
  }

  /// "Şafakla Yola Çık": sonraki gün varsa yeni güne geçer (Kaderin Nabzı yenilenir) ve sahneye girer.
  Future<void> _continueFromCamp() async {
    final nextId = _campNextId;
    if (nextId == null || _advancing) {
      return;
    }
    _advancing = true;
    try {
      final chapter = await _chapterForScene(nextId);
      final next = chapter?.findScene(nextId);
      if (!mounted) {
        return;
      }
      var entered = false;
      if (chapter != null && next != null) {
        widget.gameState.beginNewDay();
        entered = await _tryEnter(nextId);
      }
      if (!entered) {
        _applyAtmosphere(mainMenuAudio);
      }
      if (mounted) {
        setState(() {
          _campNextId = null;
          if (!entered) {
            _chapterEndSceneId = nextId;
          }
        });
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Bölüm yüklenemedi: $e')));
      }
    } finally {
      _advancing = false;
    }
    await _persist();
    _showNotices();
    if (_scroll.hasClients) {
      _scroll.jumpTo(0);
    }
  }

  /// Eşya/yetenek bildirimlerini (çantaya eklendi, kuşanıldı…) kısa bir mesajla gösterir.
  void _showNotices() {
    final notices = widget.gameState.takeNotices();
    if (!mounted || notices.isEmpty) {
      return;
    }
    AudioService.instance.playSfx(Sfx.itemUse);
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(content: Text(notices.join('\n'))));
  }

  StatChanges _combine(StatChanges a, StatChanges b) => StatChanges(
    health: a.health + b.health,
    hunger: a.hunger + b.hunger,
    thirst: a.thirst + b.thirst,
    gold: a.gold + b.gold,
    fateTokens: a.fateTokens + b.fateTokens,
  );

  /// Sahne geçişi sesi: kâğıt hışırtısı; altın değiştiyse şıngırtı.
  void _playTransitionSfx(int goldBefore) {
    AudioService.instance.playSfx(Sfx.pageTurn);
    if (widget.gameState.gold != goldBefore) {
      AudioService.instance.playSfx(Sfx.coinClink);
    }
  }

  void _exit() => Navigator.of(context).pop();

  Future<void> _restartGame() async {
    if (_advancing) {
      return;
    }
    _advancing = true;
    try {
      AudioService.instance.playSfx(Sfx.uiClick);
      await widget.saveService.clear();
      widget.gameState.reset();
      final day1 = _chapters[1] ?? await widget.repository.loadDay(1);
      _chapters[1] = day1;
      final entry = day1.findScene(day1.entrySceneId)!;
      widget.gameState.transitionToScene(entry);
      if (!mounted) {
        return;
      }
      setState(() {
        _chapter = day1;
        _scene = entry;
        _chapterEndSceneId = null;
        _campNextId = null;
        _dialogueDone = false;
        _log.clear();
      });
      _applySceneAudio(entry);
      await _persist();
      if (_scroll.hasClients) {
        _scroll.jumpTo(0);
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(
          context,
        ).showSnackBar(SnackBar(content: Text('Yeni oyun başlatılamadı: $e')));
      }
    } finally {
      _advancing = false;
    }
  }

  Future<void> _confirmExit() async {
    if (widget.gameState.isGameOver) {
      _exit();
      return;
    }
    final leave = await showDialog<bool>(
      context: context,
      barrierColor: Colors.black87,
      builder: (dialogContext) => AlertDialog(
        backgroundColor: AppColors.charcoal,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(8),
          side: const BorderSide(color: AppColors.gold, width: 1.5),
        ),
        title: const Text(
          'Ana Menüye Dön',
          style: TextStyle(color: AppColors.gold, fontWeight: FontWeight.w800),
        ),
        content: const Text(
          'İlerlemen otomatik kaydedildi. Ana menüye dönmek istiyor musun?',
          style: TextStyle(color: AppColors.parchment),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(dialogContext).pop(false),
            child: const Text(
              'Kal',
              style: TextStyle(color: AppColors.parchmentDim),
            ),
          ),
          FilledButton(
            onPressed: () => Navigator.of(dialogContext).pop(true),
            child: const Text('Ana Menüye Dön'),
          ),
        ],
      ),
    );
    if (leave == true) {
      await _persist();
      if (mounted) {
        _exit();
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: widget.gameState,
      builder: (context, _) {
        return PopScope(
          canPop: widget.gameState.isGameOver,
          onPopInvokedWithResult: (didPop, _) {
            if (!didPop) {
              _confirmExit();
            }
          },
          child: Scaffold(
            body: SafeArea(
              child: Column(
                children: [
                  ResourceBar(
                    gameState: widget.gameState,
                    onChanged: _persist,
                    onMenuTap: _confirmExit,
                  ),
                  Expanded(child: _buildBody(context)),
                ],
              ),
            ),
          ),
        );
      },
    );
  }

  Widget _buildBody(BuildContext context) {
    final state = widget.gameState;
    final hasOpenResponse = _log.isNotEmpty && !_log.last.closed;
    if (state.isGameOver && !hasOpenResponse) {
      return SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: EndingPanel(
          ending: state.activeEnding!,
          scene: _scene,
          onExit: _exit,
          onRestart: _restartGame,
          gameState: state,
        ),
      );
    }
    if (_campNextId != null) {
      return SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: CampfireScreen(
          gameState: state,
          day: _chapter.day,
          dayTitle: _chapter.dayTitle,
          onContinue: _continueFromCamp,
          onChanged: _persist,
        ),
      );
    }
    if (_chapterEndSceneId != null) {
      return SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: ChapterEndCard(
          day: _chapter.day,
          dayTitle: _chapter.dayTitle,
          dayComplete:
              StoryRepository.dayOfSceneId(_chapterEndSceneId) != _chapter.day,
          gameState: state,
          onExit: _exit,
        ),
      );
    }
    final scene = _scene;
    if (scene == null) {
      return const Center(child: CircularProgressIndicator());
    }

    final visibleChoices = scene.choices.where(state.isChoiceVisible).toList();
    final unlockHints = state.unequippedUnlockItemsFor(scene.choices);

    return Column(
      key: ValueKey(scene.id),
      children: [
        Expanded(
          child: SingleChildScrollView(
            controller: _scroll,
            padding: const EdgeInsets.only(bottom: 12),
            child: Center(
              child: ConstrainedBox(
                constraints: const BoxConstraints(maxWidth: 680),
                child: _SceneColumn(
                  scene: scene,
                  companion: Companion.fromFlags(state.flags),
                  onDialogueCompleted: () {
                    if (mounted) {
                      setState(() => _dialogueDone = true);
                    }
                  },
                  extra: [
                    for (final e in _log)
                      _ResponseBlock(entry: e, onTyped: _onResponseTyped),
                  ],
                ),
              ),
            ),
          ),
        ),
        AnimatedSize(
          duration: const Duration(milliseconds: 300),
          alignment: Alignment.topCenter,
          child: (_dialogueDone && _log.isNotEmpty && !_log.last.closed)
              ? Container(
                  padding: const EdgeInsets.fromLTRB(18, 10, 18, 14),
                  decoration: const BoxDecoration(
                    color: AppColors.charcoal,
                    border: Border(top: BorderSide(color: AppColors.hairline)),
                  ),
                  child: Center(
                    child: ConstrainedBox(
                      constraints: const BoxConstraints(maxWidth: 680),
                      child: SizedBox(
                        width: double.infinity,
                        child: FilledButton(
                          key: const Key('response_continue'),
                          onPressed: _log.last.typed ? _finishResponse : null,
                          child: Text(_log.last.typed ? 'Devam ›' : 'Dinliyorsun…'),
                        ),
                      ),
                    ),
                  ),
                )
              : _dialogueDone
              ? Container(
                  constraints: BoxConstraints(
                    maxHeight: MediaQuery.of(context).size.height * 0.42,
                  ),
                  padding: const EdgeInsets.fromLTRB(16, 2, 18, 8),
                  decoration: const BoxDecoration(
                    color: AppColors.charcoal,
                    border: Border(top: BorderSide(color: AppColors.hairline)),
                    boxShadow: [BoxShadow(color: Colors.black54, blurRadius: 18, offset: Offset(0, -6))],
                  ),
                  child: Center(
                    child: ConstrainedBox(
                      constraints: const BoxConstraints(maxWidth: 680),
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        crossAxisAlignment: CrossAxisAlignment.stretch,
                        children: [
                          if (unlockHints.isNotEmpty)
                            Padding(
                              key: const Key('unlock_hint_banner'),
                              padding: const EdgeInsets.fromLTRB(4, 10, 4, 0),
                              child: Text(
                                'Depodaki ${unlockHints.map((i) => i.name).join(', ')} kuşanılırsa gizli bir seçenek açılır.',
                                style: AppType.body(size: 14, color: AppColors.gold, style: FontStyle.italic, height: 1.3),
                              ),
                            ),
                          Flexible(
                            child: ListView.separated(
                              shrinkWrap: true,
                              itemCount: visibleChoices.length,
                              padding: EdgeInsets.zero,
                              separatorBuilder: (_, _) =>
                                  const Divider(height: 1, thickness: 1, color: AppColors.hairline, indent: 42),
                              itemBuilder: (context, i) {
                                final choice = visibleChoices[i];
                                return ChoiceButton(
                                  index: i,
                                  choice: choice,
                                  enabled: state.canSelectChoice(choice),
                                  bonus: DiceBonus.compute(state, choice).total,
                                  onPressed: () => _handleChoiceTap(choice),
                                );
                              },
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),
                )
              : const SizedBox(width: double.infinity),
        ),
      ],
    );
  }
}

/// Bir seçime verilen cevabın oynatma durumu.
class _ResponseEntry {
  _ResponseEntry(this.choice);

  final ChoiceModel choice;

  /// Tüm cevap satırları yazıldı ("Devam ›" gösterilir).
  bool typed = false;

  /// Oyuncu "Devam ›"a bastı (cevap günlükte statik kalır).
  bool closed = false;
}

/// Oyuncunun seçimi ve karakterin cevabı: yazılırken animasyonlu, kapanınca statik.
class _ResponseBlock extends StatelessWidget {
  const _ResponseBlock({required this.entry, required this.onTyped});

  final _ResponseEntry entry;
  final void Function(_ResponseEntry) onTyped;

  @override
  Widget build(BuildContext context) {
    final lines = entry.choice.responseDialogue!;
    return Padding(
      key: Key('response_${entry.choice.usageKey}'),
      padding: const EdgeInsets.fromLTRB(20, 6, 20, 0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          const OrnamentDivider(glyph: '·', padding: 8),
          Text(
            '» ${entry.choice.text}',
            style: AppType.body(size: 16, color: AppColors.gold, style: FontStyle.italic, height: 1.4),
          ),
          const SizedBox(height: 10),
          if (entry.closed)
            Opacity(
              opacity: 0.6,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  for (final l in lines)
                    Padding(
                      padding: const EdgeInsets.only(bottom: 8),
                      child: Text.rich(
                        TextSpan(
                          children: [
                            if (l.speaker != null)
                              TextSpan(text: '${l.speaker!}  ', style: AppType.label(size: 14.5, spacing: 1.2)),
                            TextSpan(text: l.text),
                          ],
                        ),
                        style: AppType.body(size: 16.5, height: 1.5),
                      ),
                    ),
                ],
              ),
            )
          else
            DialogueBox(
              key: ObjectKey(entry),
              lines: lines,
              onCompleted: () => onTyped(entry),
            ),
        ],
      ),
    );
  }
}

class _SceneColumn extends StatelessWidget {
  const _SceneColumn({
    required this.scene,
    required this.onDialogueCompleted,
    this.companion,
    this.extra = const [],
  });

  final SceneModel scene;
  final VoidCallback onDialogueCompleted;
  final Companion? companion;

  /// Sahne diyaloğunun altında gösterilen ek bloklar (seçim cevapları).
  final List<Widget> extra;

  @override
  Widget build(BuildContext context) {
    final hasPortrait = scene.characterId != null;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        SceneBackdrop(
          backgroundId: scene.backgroundId,
          assetPath: scene.backgroundAssetPath,
          height: hasPortrait ? 300 : 240,
          child: Positioned(
            left: 20,
            right: 20,
            bottom: 6,
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.end,
              children: [
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Text('${scene.day}. Gün', style: AppType.label(size: 14, color: AppColors.bloodBright, spacing: 2)),
                      const SizedBox(height: 4),
                      Text(
                        scene.title,
                        style: AppType.title(size: 30).copyWith(
                          shadows: const [Shadow(color: Colors.black, blurRadius: 12)],
                        ),
                      ),
                    ],
                  ),
                ),
                if (hasPortrait) ...[
                  const SizedBox(width: 12),
                  PortraitCard(
                    characterId: scene.characterId!,
                    assetPath: scene.portraitAssetPath!,
                    size: 84,
                  ),
                ],
              ],
            ),
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(20, 8, 20, 0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (companion != null) ...[
                CompanionBadge(companion: companion!),
                const SizedBox(height: 4),
              ],
              const OrnamentDivider(padding: 8),
              DialogueBox(lines: scene.dialogue, onCompleted: onDialogueCompleted),
            ],
          ),
        ),
        ...extra,
      ],
    );
  }
}
