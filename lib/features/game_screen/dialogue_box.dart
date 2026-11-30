/// Satır satır akan (daktilo efektli) diyalog kutusu.
library;

import 'package:flutter/material.dart';

import '../../core/app_settings.dart';
import '../../core/app_theme.dart';
import '../../core/turkish_text.dart';
import '../../models/scene_model.dart';

class DialogueBox extends StatefulWidget {
  const DialogueBox({
    super.key,
    required this.lines,
    required this.onCompleted,
  });

  final List<DialogueLine> lines;

  /// Tüm satırlar tamamen gösterildiğinde bir kez çağrılır.
  final VoidCallback onCompleted;

  @override
  State<DialogueBox> createState() => _DialogueBoxState();
}

class _DialogueBoxState extends State<DialogueBox>
    with SingleTickerProviderStateMixin {
  late final AnimationController _typing;
  int _shown = 1;
  bool _completedFired = false;
  bool _suppressSyncComplete = false;

  bool get _isLast => _shown >= widget.lines.length;

  @override
  void initState() {
    super.initState();
    _typing = AnimationController(vsync: this)
      ..addStatusListener((s) {
        if (s == AnimationStatus.completed && !_suppressSyncComplete) {
          _maybeComplete();
        }
      });
    _startTyping();
    // _keepInView() burada çağrılmaz; sahne en üstten başlar.
    // Yalnızca _advance() ile sonraki satırlara geçerken aşağı kaydırılır.
  }

  @override
  void dispose() {
    _typing.dispose();
    super.dispose();
  }

  void _startTyping() {
    final len = widget.lines[_shown - 1].text.length;
    final speed = AppSettings.instance.typingSpeed;
    if (speed == TypingSpeed.instant) {
      _suppressSyncComplete = true;
      _typing
        ..duration = Duration.zero
        ..value = 1;
      _suppressSyncComplete = false;
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (mounted) {
          _maybeComplete();
        }
      });
      return;
    }
    final ms = speed == TypingSpeed.fast
        ? (len * 6).clamp(120, 900)
        : (len * 16).clamp(300, 2600);
    _typing
      ..duration = Duration(milliseconds: ms)
      ..forward(from: 0);
  }

  void _maybeComplete() {
    if (_isLast && !_completedFired) {
      _completedFired = true;
      widget.onCompleted();
    }
  }

  void _advance() {
    if (_typing.isAnimating) {
      _typing.value = 1;
      return;
    }
    if (!_isLast) {
      setState(() => _shown++);
      _startTyping();
      _keepInView();
    }
  }

  /// Yeni satır eklenince kutunun alt kısmını (Devam düğmesi) görünür tutar.
  void _keepInView() {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted || Scrollable.maybeOf(context) == null) {
        return;
      }
      Scrollable.ensureVisible(
        context,
        alignment: 1,
        duration: const Duration(milliseconds: 250),
        curve: Curves.easeOut,
      );
    });
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: AppSettings.instance,
      builder: (context, _) {
        final textScale = AppSettings.instance.textScale;
        final children = <Widget>[];
        for (var i = 0; i < _shown; i++) {
          final line = widget.lines[i];
          final isCurrent = i == _shown - 1;
          final showSpeaker =
              line.speaker != null &&
              (i == 0 || widget.lines[i - 1].speaker != line.speaker);
          children.add(
            Padding(
              padding: const EdgeInsets.only(bottom: 12),
              child: Opacity(
                opacity: isCurrent ? 1 : 0.62,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    if (showSpeaker)
                      Padding(
                        padding: const EdgeInsets.only(bottom: 3),
                        child: Text(
                          toTurkishUpper(line.speaker!),
                          style: TextStyle(
                            color: AppColors.gold,
                            fontWeight: FontWeight.w800,
                            letterSpacing: 1.4,
                            fontSize: 12 * textScale,
                          ),
                        ),
                      ),
                    if (isCurrent)
                      AnimatedBuilder(
                        animation: _typing,
                        builder: (context, _) => _typed(
                          line.text,
                          _typing.value,
                          line.speaker == null,
                          textScale,
                        ),
                      )
                    else
                      _typed(line.text, 1, line.speaker == null, textScale),
                  ],
                ),
              ),
            ),
          );
        }

        return GestureDetector(
          behavior: HitTestBehavior.opaque,
          onTap: _advance,
          child: Container(
            width: double.infinity,
            padding: const EdgeInsets.fromLTRB(16, 14, 16, 8),
            decoration: BoxDecoration(
              color: AppColors.charcoal.withValues(alpha: 0.95),
              borderRadius: BorderRadius.circular(6),
              border: Border.all(color: AppColors.goldDim, width: 1.5),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                ...children,
                AnimatedBuilder(
                  animation: _typing,
                  builder: (context, _) {
                    final done = !_typing.isAnimating;
                    if (_isLast && done) {
                      return const SizedBox.shrink();
                    }
                    return Align(
                      alignment: Alignment.centerRight,
                      child: TextButton(
                        key: const Key('dialogue_continue'),
                        onPressed: _advance,
                        child: Text(
                          done ? 'Devam ▸' : 'Atla ▸▸',
                          style: const TextStyle(color: AppColors.gold),
                        ),
                      ),
                    );
                  },
                ),
              ],
            ),
          ),
        );
      },
    );
  }

  Widget _typed(
    String text,
    double progress,
    bool narration,
    double textScale,
  ) {
    final chars = text.characters;
    final count = (chars.length * progress).floor().clamp(0, chars.length);
    final style = TextStyle(
      fontSize: 15 * textScale,
      height: 1.55,
      fontStyle: narration ? FontStyle.italic : FontStyle.normal,
      color: AppColors.parchment,
    );
    return RichText(
      text: TextSpan(
        style: style,
        children: [
          TextSpan(text: chars.take(count).toString()),
          TextSpan(
            text: chars.skip(count).toString(),
            style: const TextStyle(color: Colors.transparent),
          ),
        ],
      ),
    );
  }
}
