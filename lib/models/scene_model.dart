/// "The Luck of Fate" (Drakmor) için sahne, seçenek, zar sonucu ve bölüm veri modelleri.
/// Bu dosya `docs/SCHEMA.md` ile birebir uyumlu katı JSON ayrıştırma kurallarını uygular.
library;

import '../core/asset_aliases.dart';

/// 36 yüzlü zar (d36) sonuç bantları.
enum DiceOutcomeTier {
  criticalFailure('1-6', 1, 6, 'Kritik Başarısızlık'),
  failure('7-15', 7, 15, 'Başarısızlık'),
  neutral('16-25', 16, 25, 'Nötr'),
  success('26-33', 26, 33, 'Başarı'),
  criticalSuccess('34-36', 34, 36, 'Kritik Başarı');

  const DiceOutcomeTier(this.key, this.minRoll, this.maxRoll, this.label);

  /// JSON şemasındaki bant anahtarı (ör. `"1-6"`).
  final String key;

  /// Bandın alt sınırı (dahil).
  final int minRoll;

  /// Bandın üst sınırı (dahil).
  final int maxRoll;

  /// Kullanıcı arayüzünde gösterilecek Türkçe bant etiketi.
  final String label;

  /// Verilen `1..36` zar değerine karşılık gelen sonuç bandını döndürür.
  static DiceOutcomeTier fromRoll(int roll) {
    if (roll < 1 || roll > 36) {
      throw RangeError.range(
        roll,
        1,
        36,
        'roll',
        'd36 zar sonucu 1 ile 36 arasında olmalıdır.',
      );
    }
    for (final tier in DiceOutcomeTier.values) {
      if (roll >= tier.minRoll && roll <= tier.maxRoll) {
        return tier;
      }
    }
    throw StateError('Geçersiz zar sonucu bandı: $roll');
  }

  /// JSON anahtarından (`"1-6"`, `"7-15"`, vb.) sonuç bandını döndürür.
  static DiceOutcomeTier fromKey(String key) {
    for (final tier in DiceOutcomeTier.values) {
      if (tier.key == key) {
        return tier;
      }
    }
    throw FormatException('Geçersiz zar sonuç bandı anahtarı: "$key"');
  }
}

/// Oyunun 4 ana final türü.
enum EndingType {
  death('death', 'Ölüm'),
  endlessLoop('endless_loop', 'Sonsuz Döngü'),
  peacefulReturn('peaceful_return', 'Huzurlu Dönüş'),
  trueStoryBegins('true_story_begins', 'Asıl Hikaye Başlıyor');

  const EndingType(this.key, this.label);

  /// JSON şemasındaki final anahtarı.
  final String key;

  /// Türkçe final başlığı.
  final String label;

  /// JSON metninden [EndingType] çözer; `null` verilmişse `null` döner.
  static EndingType? fromKey(String? key) {
    if (key == null) {
      return null;
    }
    for (final ending in EndingType.values) {
      if (ending.key == key) {
        return ending;
      }
    }
    throw FormatException('Bilinmeyen final türü: "$key"');
  }
}

/// Seçeneklerin veya zar sonuçlarının oyuncu kaynaklarına uyguladığı değişimler.
class StatChanges {
  const StatChanges({
    this.health = 0,
    this.hunger = 0,
    this.thirst = 0,
    this.gold = 0,
    this.fateTokens = 0,
  });

  /// Değişiklik içermeyen sabit örnek.
  static const StatChanges zero = StatChanges();

  final int health;
  final int hunger;
  final int thirst;
  final int gold;
  final int fateTokens;

  /// Tüm değişim alanlarının `0` olup olmadığını bildirir.
  bool get isEmpty =>
      health == 0 && hunger == 0 && thirst == 0 && gold == 0 && fateTokens == 0;

  factory StatChanges.fromJson(Map<String, dynamic>? json) {
    if (json == null || json.isEmpty) {
      return StatChanges.zero;
    }
    return StatChanges(
      health: _readOptionalInt(json, 'health'),
      hunger: _readOptionalInt(json, 'hunger'),
      thirst: _readOptionalInt(json, 'thirst'),
      gold: _readOptionalInt(json, 'gold'),
      fateTokens: _readOptionalInt(json, 'fate_tokens'),
    );
  }

  Map<String, dynamic> toJson() {
    final map = <String, dynamic>{};
    if (health != 0) map['health'] = health;
    if (hunger != 0) map['hunger'] = hunger;
    if (thirst != 0) map['thirst'] = thirst;
    if (gold != 0) map['gold'] = gold;
    if (fateTokens != 0) map['fate_tokens'] = fateTokens;
    return map;
  }
}

/// Tek bir anlatı veya karakter diyalog satırı.
class DialogueLine {
  const DialogueLine({this.speaker, required this.text});

  final String? speaker;
  final String text;

  factory DialogueLine.fromJson(dynamic json) {
    if (json is String) {
      if (json.trim().isEmpty) {
        throw const FormatException('Diyalog metni boş olamaz.');
      }
      return DialogueLine(speaker: null, text: json);
    }
    if (json is Map<String, dynamic>) {
      final speakerRaw = json['speaker'];
      if (speakerRaw != null && speakerRaw is! String) {
        throw const FormatException(
          '"speaker" alanı metin veya null olmalıdır.',
        );
      }
      final text = _requireNonEmptyString(json, 'text');
      return DialogueLine(speaker: speakerRaw as String?, text: text);
    }
    throw const FormatException(
      'Diyalog satırı JSON nesnesi veya metin olmalıdır.',
    );
  }

  Map<String, dynamic> toJson() => {'speaker': speaker, 'text': text};
}

/// Bir zar bandına ait sonuç verisi.
class DiceOutcome {
  const DiceOutcome({
    required this.outcomeText,
    required this.statChanges,
    required this.nextSceneId,
    this.setFlags = const [],
    this.removeFlags = const [],
    this.grantItems = const [],
  });

  final String outcomeText;
  final StatChanges statChanges;
  final String nextSceneId;
  final List<String> setFlags;

  /// Bu zar bandı tetiklendiğinde silinecek hikâye bayrakları.
  final List<String> removeFlags;

  /// Bu zar bandında verilen eşya kimlikleri (`assets`: `item_model.dart` kataloğu).
  final List<String> grantItems;

  factory DiceOutcome.fromJson(Map<String, dynamic> json) {
    final statChangesRaw = json['stat_changes'];
    if (statChangesRaw != null && statChangesRaw is! Map<String, dynamic>) {
      throw const FormatException(
        '"stat_changes" alanı bir JSON nesnesi olmalıdır.',
      );
    }
    return DiceOutcome(
      outcomeText: _requireNonEmptyString(json, 'outcome_text'),
      statChanges: StatChanges.fromJson(
        statChangesRaw as Map<String, dynamic>?,
      ),
      nextSceneId: _requireNonEmptyString(json, 'next_scene_id'),
      setFlags: _readStringList(json['set_flags'], 'set_flags'),
      removeFlags: _readStringList(json['remove_flags'], 'remove_flags'),
      grantItems: _readStringList(json['grant_items'], 'grant_items'),
    );
  }

  Map<String, dynamic> toJson() => {
    'outcome_text': outcomeText,
    'stat_changes': statChanges.toJson(),
    'next_scene_id': nextSceneId,
    'set_flags': setFlags,
    if (removeFlags.isNotEmpty) 'remove_flags': removeFlags,
    if (grantItems.isNotEmpty) 'grant_items': grantItems,
  };
}

/// Sahnedeki tek bir oyuncu karar seçeneği.
class ChoiceModel {
  const ChoiceModel({
    this.id,
    required this.text,
    required this.requiresDice,
    this.diceOutcomes,
    this.statChanges = StatChanges.zero,
    this.nextSceneId,
    this.requiredFlags = const [],
    this.forbiddenFlags = const [],
    this.requiredGold = 0,
    this.requiredItems = const [],
    this.consumeItems = const [],
    this.setFlags = const [],
    this.removeFlags = const [],
    this.diceTag,
    this.requiredSkills = const [],
    this.requiredUnlocks = const [],
    this.grantItems = const [],
    this.responseDialogue,
    this.stayInScene = false,
  });

  final String? id;
  final String text;
  final bool requiresDice;
  final Map<DiceOutcomeTier, DiceOutcome>? diceOutcomes;
  final StatChanges statChanges;
  final String? nextSceneId;
  final List<String> requiredFlags;

  /// Bu bayraklardan herhangi biri oyuncuda varsa seçenek gizlenir.
  final List<String> forbiddenFlags;
  final int requiredGold;

  /// Seçeneğin aktif olması için çantada/depoda bulunması gereken eşya ID'leri.
  final List<String> requiredItems;

  /// Seçenek seçildiğinde çantadan/depodan harcanacak eşya ID'leri.
  final List<String> consumeItems;
  final List<String> setFlags;

  /// Seçenek seçildiğinde silinecek hikâye bayrakları.
  final List<String> removeFlags;

  /// Zar etiketi (`combat`, `stealth`, `lore`, `social`, `survival`, `trap`).
  /// `null` ise ekipman/yoldaş/yetenek bonusu uygulanmaz (eski içerikle uyumlu).
  final String? diceTag;

  /// Seçeneğin görünmesi için gereken yetenek kimlikleri (`SkillIds`).
  final List<String> requiredSkills;

  /// Seçeneğin görünmesi için ekipmanın sağlaması gereken özel kilit etiketleri.
  final List<String> requiredUnlocks;

  /// Seçim yapıldığında verilen eşya kimlikleri.
  final List<String> grantItems;

  /// Zarsız seçime basıldığında, sahne değişmeden önce mevcut sahnede oynatılan cevap satırları.
  final List<DialogueLine>? responseDialogue;

  /// `true` ise cevap bittikten sonra sonraki sahneye geçilmez; oyuncu aynı sahnede kalır
  /// ve bu seçenek o sahne ziyareti boyunca gizlenir (sohbet akışı).
  final bool stayInScene;

  /// Bu seçimin sahne ziyareti boyunca kullanıldığını işaretlemek için kararlı anahtar.
  String get usageKey => id ?? text;

  factory ChoiceModel.fromJson(Map<String, dynamic> json) {
    final text = _requireNonEmptyString(json, 'text');
    final requiresDice = _requireBool(json, 'requires_dice');
    final idRaw = json['id'];
    if (idRaw != null && idRaw is! String) {
      throw const FormatException('"id" alanı metin veya null olmalıdır.');
    }

    final statChangesRaw = json['stat_changes'];
    if (statChangesRaw != null && statChangesRaw is! Map<String, dynamic>) {
      throw const FormatException(
        '"stat_changes" alanı bir JSON nesnesi olmalıdır.',
      );
    }

    final requiredGold = _readOptionalInt(json, 'required_gold');
    if (requiredGold < 0) {
      throw const FormatException('"required_gold" negatif olamaz.');
    }

    final nextSceneRaw = json['next_scene_id'];
    if (nextSceneRaw != null && nextSceneRaw is! String) {
      throw const FormatException(
        '"next_scene_id" alanı metin veya null olmalıdır.',
      );
    }

    Map<DiceOutcomeTier, DiceOutcome>? parsedOutcomes;
    if (requiresDice) {
      final rawOutcomes = json['dice_outcomes'];
      if (rawOutcomes is! Map<String, dynamic>) {
        throw const FormatException(
          'Zar gerektiren seçenekte "dice_outcomes" nesnesi zorunludur.',
        );
      }
      parsedOutcomes = <DiceOutcomeTier, DiceOutcome>{};
      for (final tier in DiceOutcomeTier.values) {
        final tierData = rawOutcomes[tier.key];
        if (tierData is! Map<String, dynamic>) {
          throw FormatException(
            'Zar sonuçlarında "${tier.key}" bandı eksik veya geçersiz.',
          );
        }
        parsedOutcomes[tier] = DiceOutcome.fromJson(tierData);
      }
      for (final key in rawOutcomes.keys) {
        DiceOutcomeTier.fromKey(key);
      }
    } else {
      if (nextSceneRaw is! String || nextSceneRaw.trim().isEmpty) {
        throw const FormatException(
          'Zar gerektirmeyen seçenekte "next_scene_id" boş olmayan metin olmalıdır.',
        );
      }
    }

    final responseRaw = json['response_dialogue'];
    List<DialogueLine>? response;
    if (responseRaw != null) {
      if (responseRaw is! List || responseRaw.isEmpty) {
        throw const FormatException(
          '"response_dialogue" boş olmayan bir liste olmalıdır.',
        );
      }
      if (requiresDice) {
        throw const FormatException(
          'Zarlı seçenekte "response_dialogue" kullanılamaz.',
        );
      }
      response = responseRaw.map(DialogueLine.fromJson).toList();
    }
    final stayRaw = json['stay_in_scene'];
    if (stayRaw != null && stayRaw is! bool) {
      throw const FormatException('"stay_in_scene" alanı bool olmalıdır.');
    }
    final stay = (stayRaw as bool?) ?? false;
    if (stay && response == null) {
      throw const FormatException(
        '"stay_in_scene: true" için "response_dialogue" zorunludur.',
      );
    }

    return ChoiceModel(
      id: idRaw as String?,
      text: text,
      requiresDice: requiresDice,
      diceOutcomes: parsedOutcomes,
      statChanges: StatChanges.fromJson(
        statChangesRaw as Map<String, dynamic>?,
      ),
      nextSceneId: nextSceneRaw as String?,
      requiredFlags: _readStringList(json['required_flags'], 'required_flags'),
      forbiddenFlags: _readStringList(
        json['forbidden_flags'],
        'forbidden_flags',
      ),
      requiredGold: requiredGold,
      requiredItems: _readStringList(json['required_items'], 'required_items'),
      consumeItems: _readStringList(json['consume_items'], 'consume_items'),
      setFlags: _readStringList(json['set_flags'], 'set_flags'),
      removeFlags: _readStringList(json['remove_flags'], 'remove_flags'),
      diceTag: _readOptionalTag(json['dice_tag']),
      requiredSkills: _readStringList(
        json['required_skills'],
        'required_skills',
      ),
      requiredUnlocks: _readStringList(
        json['required_unlocks'],
        'required_unlocks',
      ),
      grantItems: _readStringList(json['grant_items'], 'grant_items'),
      responseDialogue: response,
      stayInScene: stay,
    );
  }

  /// Verilen `1..36` zar sonucuna uygun [DiceOutcome] nesnesini döndürür.
  DiceOutcome? outcomeForRoll(int roll) {
    if (!requiresDice || diceOutcomes == null) {
      return null;
    }
    return diceOutcomes![DiceOutcomeTier.fromRoll(roll)];
  }

  Map<String, dynamic> toJson() => {
    if (id != null) 'id': id,
    'text': text,
    'requires_dice': requiresDice,
    'dice_outcomes': diceOutcomes?.map(
      (tier, outcome) => MapEntry(tier.key, outcome.toJson()),
    ),
    'stat_changes': statChanges.toJson(),
    'next_scene_id': nextSceneId,
    'required_flags': requiredFlags,
    'required_gold': requiredGold,
    'set_flags': setFlags,
    if (forbiddenFlags.isNotEmpty) 'forbidden_flags': forbiddenFlags,
    if (requiredItems.isNotEmpty) 'required_items': requiredItems,
    if (consumeItems.isNotEmpty) 'consume_items': consumeItems,
    if (removeFlags.isNotEmpty) 'remove_flags': removeFlags,
    if (diceTag != null) 'dice_tag': diceTag,
    if (requiredSkills.isNotEmpty) 'required_skills': requiredSkills,
    if (requiredUnlocks.isNotEmpty) 'required_unlocks': requiredUnlocks,
    if (grantItems.isNotEmpty) 'grant_items': grantItems,
    if (responseDialogue != null)
      'response_dialogue': [for (final l in responseDialogue!) l.toJson()],
    if (stayInScene) 'stay_in_scene': true,
  };
}

String? _readOptionalTag(dynamic raw) {
  if (raw == null) {
    return null;
  }
  if (raw is! String || raw.trim().isEmpty) {
    throw const FormatException(
      '"dice_tag" alanı boş olmayan metin veya null olmalıdır.',
    );
  }
  return raw;
}

/// Oyundaki tek bir anlatı sahnesi.
class SceneModel {
  const SceneModel({
    required this.id,
    required this.day,
    required this.title,
    required this.backgroundId,
    this.characterId,
    this.audioId,
    this.isEnding = false,
    this.endingType,
    this.skipSceneDrain = false,
    required this.dialogue,
    required this.choices,
  });

  final String id;
  final int day;
  final String title;
  final String backgroundId;
  final String? characterId;
  final String? audioId;
  final bool isEnding;
  final EndingType? endingType;
  final bool skipSceneDrain;
  final List<DialogueLine> dialogue;
  final List<ChoiceModel> choices;

  /// Arka plan görselinin Flutter asset yolu.
  String get backgroundAssetPath =>
      'assets/images/backgrounds/${backgroundImageKey(backgroundId)}.webp';

  /// Karakter portresinin Flutter asset yolu (karakter yoksa `null`).
  String? get portraitAssetPath =>
      characterId == null ? null : 'assets/images/portraits/${portraitImageKey(characterId!)}.webp';

  /// Eski şema geriye uyumluluğu için korunur; güncel sahne sesleri
  /// `lib/core/scene_audio.dart` içindeki 3 kanallı eşleyiciyle çözülür.
  String? get audioAssetPath =>
      audioId == null ? null : 'assets/audio/$audioId.wav';

  factory SceneModel.fromJson(Map<String, dynamic> json) {
    final id = _requireNonEmptyString(json, 'id');
    final day = _requireInt(json, 'day');
    if (day < 1 || day > 7) {
      throw FormatException(
        'Sahne gün numarası 1 ile 7 arasında olmalıdır: $day',
      );
    }

    final characterRaw = json['character_id'];
    if (characterRaw != null && characterRaw is! String) {
      throw const FormatException(
        '"character_id" alanı metin veya null olmalıdır.',
      );
    }

    final audioRaw = json['audio_id'];
    if (audioRaw != null && audioRaw is! String) {
      throw const FormatException(
        '"audio_id" alanı metin veya null olmalıdır.',
      );
    }

    final isEnding = _readOptionalBool(json, 'is_ending');
    final endingRaw = json['ending_type'];
    if (endingRaw != null && endingRaw is! String) {
      throw const FormatException(
        '"ending_type" alanı metin veya null olmalıdır.',
      );
    }
    final endingType = EndingType.fromKey(endingRaw as String?);
    if (isEnding && endingType == null) {
      throw const FormatException(
        'Final sahnelerinde ("is_ending": true) "ending_type" zorunludur.',
      );
    }

    final dialogueRaw = json['dialogue'];
    if (dialogueRaw is! List || dialogueRaw.isEmpty) {
      throw const FormatException(
        '"dialogue" alanı en az 1 satır içeren liste olmalıdır.',
      );
    }
    final dialogue = dialogueRaw.map(DialogueLine.fromJson).toList();

    final choicesRaw = json['choices'];
    if (choicesRaw is! List) {
      throw const FormatException('"choices" alanı bir liste olmalıdır.');
    }
    final choices = choicesRaw.map((item) {
      if (item is! Map<String, dynamic>) {
        throw const FormatException('Her seçenek bir JSON nesnesi olmalıdır.');
      }
      return ChoiceModel.fromJson(item);
    }).toList();

    return SceneModel(
      id: id,
      day: day,
      title: _requireNonEmptyString(json, 'title'),
      backgroundId: _requireNonEmptyString(json, 'background_id'),
      characterId: characterRaw as String?,
      audioId: audioRaw as String?,
      isEnding: isEnding,
      endingType: endingType,
      skipSceneDrain: _readOptionalBool(json, 'skip_scene_drain'),
      dialogue: dialogue,
      choices: choices,
    );
  }

  Map<String, dynamic> toJson() => {
    'id': id,
    'day': day,
    'title': title,
    'background_id': backgroundId,
    'character_id': characterId,
    'audio_id': audioId,
    'is_ending': isEnding,
    'ending_type': endingType?.key,
    'skip_scene_drain': skipSceneDrain,
    'dialogue': dialogue.map((line) => line.toJson()).toList(),
    'choices': choices.map((choice) => choice.toJson()).toList(),
  };
}

/// Tek bir güne (`day1.json`..`day7.json`) ait tüm sahneleri kapsayan bölüm modeli.
class DayChapterModel {
  const DayChapterModel({
    required this.day,
    required this.dayTitle,
    required this.entrySceneId,
    required this.scenes,
  });

  final int day;
  final String dayTitle;
  final String entrySceneId;
  final List<SceneModel> scenes;

  factory DayChapterModel.fromJson(Map<String, dynamic> json) {
    final day = _requireInt(json, 'day');
    if (day < 1 || day > 7) {
      throw FormatException(
        'Bölüm gün numarası 1 ile 7 arasında olmalıdır: $day',
      );
    }
    final dayTitle = _requireNonEmptyString(json, 'day_title');
    final entrySceneId = _requireNonEmptyString(json, 'entry_scene_id');

    final scenesRaw = json['scenes'];
    if (scenesRaw is! List || scenesRaw.isEmpty) {
      throw const FormatException(
        '"scenes" alanı en az 1 sahne içeren liste olmalıdır.',
      );
    }

    final scenes = scenesRaw.map((item) {
      if (item is! Map<String, dynamic>) {
        throw const FormatException('Her sahne bir JSON nesnesi olmalıdır.');
      }
      return SceneModel.fromJson(item);
    }).toList();

    final hasEntry = scenes.any((scene) => scene.id == entrySceneId);
    if (!hasEntry) {
      throw FormatException(
        '"entry_scene_id" ("$entrySceneId") sahneler listesinde bulunamadı.',
      );
    }

    return DayChapterModel(
      day: day,
      dayTitle: dayTitle,
      entrySceneId: entrySceneId,
      scenes: scenes,
    );
  }

  /// Verilen `sceneId` değerine sahip sahneyi döndürür; yoksa `null`.
  SceneModel? findScene(String sceneId) {
    for (final scene in scenes) {
      if (scene.id == sceneId) {
        return scene;
      }
    }
    return null;
  }

  Map<String, dynamic> toJson() => {
    'day': day,
    'day_title': dayTitle,
    'entry_scene_id': entrySceneId,
    'scenes': scenes.map((scene) => scene.toJson()).toList(),
  };
}

String _requireNonEmptyString(Map<String, dynamic> json, String key) {
  final value = json[key];
  if (value is! String || value.trim().isEmpty) {
    throw FormatException('"$key" alanı boş olmayan bir metin olmalıdır.');
  }
  return value;
}

int _requireInt(Map<String, dynamic> json, String key) {
  final value = json[key];
  if (value is! int) {
    throw FormatException('"$key" alanı tam sayı olmalıdır.');
  }
  return value;
}

int _readOptionalInt(Map<String, dynamic> json, String key) {
  final value = json[key];
  if (value == null) {
    return 0;
  }
  if (value is! int) {
    throw FormatException('"$key" alanı tam sayı olmalıdır.');
  }
  return value;
}

bool _requireBool(Map<String, dynamic> json, String key) {
  final value = json[key];
  if (value is! bool) {
    throw FormatException('"$key" alanı boolean (true/false) olmalıdır.');
  }
  return value;
}

bool _readOptionalBool(Map<String, dynamic> json, String key) {
  final value = json[key];
  if (value == null) {
    return false;
  }
  if (value is! bool) {
    throw FormatException('"$key" alanı boolean (true/false) olmalıdır.');
  }
  return value;
}

List<String> _readStringList(dynamic value, String fieldName) {
  if (value == null) {
    return const [];
  }
  if (value is! List) {
    throw FormatException('"$fieldName" alanı bir liste olmalıdır.');
  }
  return value.map((item) {
    if (item is! String || item.trim().isEmpty) {
      throw FormatException(
        '"$fieldName" öğeleri boş olmayan metin olmalıdır.',
      );
    }
    return item;
  }).toList();
}
