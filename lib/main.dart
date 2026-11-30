/// "The Luck of Fate" (Drakmor Evreni) uygulamasının giriş noktası.
library;

import 'package:flutter/material.dart';

import 'core/app_settings.dart';
import 'core/app_theme.dart';
import 'core/audio_service.dart';
import 'core/dice_engine.dart';
import 'core/save_service.dart';
import 'core/story_repository.dart';
import 'features/menu/main_menu_screen.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await AudioService.instance
      .init(); // kayıtlı ses tercihi (hata olursa sessizce atlanır)
  await AppSettings.instance.init();
  runApp(const TheLuckOfFateApp());
}

/// Uygulamanın kök widget'ı.
class TheLuckOfFateApp extends StatefulWidget {
  const TheLuckOfFateApp({
    super.key,
    this.saveService = const SaveService(),
    this.repository = const StoryRepository(),
    this.diceEngine,
  });

  final SaveService saveService;
  final StoryRepository repository;
  final DiceEngine? diceEngine;

  @override
  State<TheLuckOfFateApp> createState() => _TheLuckOfFateAppState();
}

class _TheLuckOfFateAppState extends State<TheLuckOfFateApp>
    with WidgetsBindingObserver {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    AudioService.instance.handleLifecycleChange(state);
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'The Luck of Fate',
      debugShowCheckedModeBanner: false,
      theme: buildAppTheme(),
      home: MainMenuScreen(
        saveService: widget.saveService,
        repository: widget.repository,
        diceEngine: widget.diceEngine,
      ),
    );
  }
}
