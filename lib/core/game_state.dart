/// "The Luck of Fate" oyununun merkezi kaynak, ilerleme ve final durum yöneticisi.
library;

import 'package:flutter/foundation.dart';

import '../models/companion_model.dart';
import '../models/item_model.dart';
import '../models/scene_model.dart';
import '../models/skill_model.dart';

/// Drakmor evrenindeki hayatta kalma kaynaklarını ve oyun akışını yönetir.
class GameState extends ChangeNotifier {
  static const int initialHealth = 100;
  static const int initialHunger = 100;
  static const int initialThirst = 100;
  static const int initialGold = 50;
  static const int initialFateTokens = 3;

  static const int maxStatValue = 100;

  /// Temel Kader Jetonu sınırı. Gerçek sınır için [fateTokenCap] kullanılır.
  static const int maxFateTokens = 5;
  static const int maxFateTokensWithSkill = 7;
  static const int totalDays = 7;

  static const int sceneHungerDrain = 3;
  static const int sceneThirstDrain = 4;
  static const int starvationHealthPenalty = 15;

  int _health = initialHealth;
  int _hunger = initialHunger;
  int _thirst = initialThirst;
  int _gold = initialGold;
  int _fateTokens = initialFateTokens;
  int _currentDay = 1;
  String? _currentSceneId;
  EndingType? _activeEnding;
  String? _deathReason;
  final Set<String> _flags = <String>{};
  final List<String> _visitedSceneIds = <String>[];

  // --- RPG çekirdeği: çanta, ekipman, yetenekler ---
  int _bagLevel = 1;
  final List<String> _bag = [...ItemCatalog.startingBag];
  final List<String> _stash = <String>[];
  final Map<EquipSlot, String> _equipped = <EquipSlot, String>{};
  int _skillPoints = 0;
  final Set<String> _skills = <String>{};
  bool _deathDefyUsed = false;
  int _freeRerollDay = 0;
  final List<String> _notices = <String>[];

  /// Mevcut sahne ziyaretinde kullanılmış ("sohbette kalma") seçenek anahtarları.
  final Set<String> _usedChoiceKeys = <String>{};

  int get health => _health;
  int get hunger => _hunger;
  int get thirst => _thirst;
  int get gold => _gold;
  int get fateTokens => _fateTokens;
  int get currentDay => _currentDay;
  String? get currentSceneId => _currentSceneId;
  EndingType? get activeEnding => _activeEnding;
  String? get deathReason => _deathReason;

  /// Oyunun herhangi bir finalle sonlanıp sonlanmadığını döndürür.
  bool get isGameOver => _activeEnding != null;

  /// Oyuncunun Can değerinin sıfırlanıp ölmediğini döndürür.
  bool get isDead => _health <= 0 || _activeEnding == EndingType.death;

  /// Kazanılan tüm hikaye bayraklarının salt-okunur görünümü.
  Set<String> get flags => Set<String>.unmodifiable(_flags);

  /// Şimdiye dek ziyaret edilen sahne kimliklerinin salt-okunur listesi.
  List<String> get visitedSceneIds =>
      List<String>.unmodifiable(_visitedSceneIds);

  /// Tüm kaynakları ve ilerlemeyi başlangıç değerlerine sıfırlar.
  void reset() {
    _health = initialHealth;
    _hunger = initialHunger;
    _thirst = initialThirst;
    _gold = initialGold;
    _fateTokens = initialFateTokens;
    _currentDay = 1;
    _currentSceneId = null;
    _activeEnding = null;
    _deathReason = null;
    _flags.clear();
    _visitedSceneIds.clear();
    _bagLevel = 1;
    _bag
      ..clear()
      ..addAll(ItemCatalog.startingBag);
    _stash.clear();
    _equipped.clear();
    _skillPoints = 0;
    _skills.clear();
    _deathDefyUsed = false;
    _freeRerollDay = 0;
    _notices.clear();
    _usedChoiceKeys.clear();
    notifyListeners();
  }

  /// Bu sahne ziyaretinde sohbet seçeneği zaten kullanıldı mı?
  bool isChoiceUsed(ChoiceModel choice) =>
      _usedChoiceKeys.contains(choice.usageKey);

  /// Sahnede kalan (`stay_in_scene`) bir seçeneği, sahne değişene dek gizlemek için işaretler.
  void markChoiceUsed(ChoiceModel choice) {
    if (_usedChoiceKeys.add(choice.usageKey)) {
      notifyListeners();
    }
  }

  static final Set<String> _companionFlags = {
    for (final c in Companion.all) c.flag,
  };

  /// Verilen eşyaların tamamı (aynı eşyadan birden fazla isteniyorsa adediyle)
  /// çantada veya ekipman deposunda var mı?
  bool hasItems(List<String> itemIds) {
    if (itemIds.isEmpty) {
      return true;
    }
    final available = <String>[..._bag, ..._stash];
    for (final id in itemIds) {
      if (!available.remove(id)) {
        return false;
      }
    }
    return true;
  }

  /// Seçeneğin bayrak, yasak bayrak, yetenek ve kilit koşullarını kontrol eder.
  bool isChoiceVisible(ChoiceModel choice) {
    if (isChoiceUsed(choice)) {
      return false;
    }
    if (!choice.requiredFlags.every(_flags.contains)) {
      return false;
    }
    if (choice.forbiddenFlags.any(_flags.contains)) {
      return false;
    }
    if (!choice.requiredSkills.every(_skills.contains)) {
      return false;
    }
    if (choice.requiredUnlocks.isNotEmpty) {
      final unlocks = unlockTags;
      if (!choice.requiredUnlocks.every(unlocks.contains)) {
        return false;
      }
    }
    return true;
  }

  /// Altın, gerekli/tüketilecek eşya ve görünürlük koşullarını kontrol eder.
  bool canSelectChoice(ChoiceModel choice) {
    if (isGameOver) {
      return false;
    }
    if (_gold < choice.requiredGold) {
      return false;
    }
    if (!hasItems(choice.requiredItems) || !hasItems(choice.consumeItems)) {
      return false;
    }
    return isChoiceVisible(choice);
  }

  /// Oyuncunun harcanabilir Kader Jetonu olup olmadığını döndürür.
  bool canSpendFateToken() => !isGameOver && _fateTokens > 0;

  /// 1 adet Kader Jetonu harcar; jeton varsa `true`, yoksa `false` döner.
  bool spendFateToken() {
    if (!canSpendFateToken()) {
      return false;
    }
    _fateTokens -= 1;
    notifyListeners();
    return true;
  }

  /// Sahne geçişi olmadan hikaye bayrakları ekler (ör. bölüm sonu).
  /// İlk kez kazanılan bayraklar kataloğa bağlı ekipmanı otomatik verir.
  void addFlags(Iterable<String> newFlags) {
    if (newFlags.isEmpty) {
      return;
    }
    _addFlagsInternal(newFlags);
    notifyListeners();
  }

  /// Verilen hikâye bayraklarını siler.
  void removeFlags(Iterable<String> oldFlags) {
    if (oldFlags.isEmpty) {
      return;
    }
    _removeFlagsInternal(oldFlags);
    notifyListeners();
  }

  void _removeFlagsInternal(Iterable<String> oldFlags) {
    for (final f in oldFlags) {
      _flags.remove(f);
    }
  }

  void _consumeItemsInternal(Iterable<String> itemIds) {
    for (final id in itemIds) {
      final item = ItemCatalog.byId(id);
      if (_bag.remove(id)) {
        if (item != null) {
          _notices.add('${item.name} verildi.');
        }
        continue;
      }
      if (_stash.remove(id)) {
        _equipped.removeWhere((_, equippedId) => equippedId == id);
        if (item != null) {
          _notices.add('${item.name} teslim edildi.');
        }
      }
    }
  }

  void _addFlagsInternal(
    Iterable<String> newFlags, {
    Set<EquipSlot> grantedSlots = const {},
  }) {
    for (final f in newFlags) {
      // Yeni yoldaş seçildiğinde önceki yoldaş bayraklarını temizle.
      if (_companionFlags.contains(f)) {
        _flags.removeWhere((e) => e != f && _companionFlags.contains(e));
      }
      final fresh = _flags.add(f);
      final itemId = ItemCatalog.flagGrants[f];
      if (fresh && itemId != null) {
        final slot = ItemCatalog.byId(itemId)?.slot;
        if (slot == null || !grantedSlots.contains(slot)) {
          _grantItemInternal(itemId);
        }
      }
    }
  }

  /// Verilen [StatChanges] değişimlerini sınırlar dahilinde uygular.
  void applyStatChanges(StatChanges changes) {
    if (changes.isEmpty) {
      return;
    }
    _applyStatChangesInternal(changes);
    notifyListeners();
  }

  /// Sahne geçişi olmadan seçim etkilerini (kaynak, bayrak, eşya) uygular.
  void applyChoiceEffects({
    StatChanges? stats,
    List<String> flags = const [],
    List<String> removeFlags = const [],
    List<String> items = const [],
    List<String> consumeItems = const [],
  }) {
    if (removeFlags.isNotEmpty) {
      _removeFlagsInternal(removeFlags);
    }
    if (consumeItems.isNotEmpty) {
      _consumeItemsInternal(consumeItems);
    }
    final grantedSlots = {for (final id in items) ?ItemCatalog.byId(id)?.slot};
    if (stats != null && !stats.isEmpty) {
      _applyStatChangesInternal(stats);
    }
    for (final id in items) {
      _grantItemInternal(id);
    }
    _addFlagsInternal(flags, grantedSlots: grantedSlots);
    notifyListeners();
  }

  /// Yeni sahneye geçiş yapar; varsa stat değişimlerini, bayrakları, eşyaları ve sahne tüketimini uygular.
  void transitionToScene(
    SceneModel nextScene, {
    StatChanges? statChanges,
    List<String> addFlags = const [],
    List<String> removeFlags = const [],
    List<String> grantItems = const [],
    List<String> consumeItems = const [],
  }) {
    if (removeFlags.isNotEmpty) {
      _removeFlagsInternal(removeFlags);
    }
    if (consumeItems.isNotEmpty) {
      _consumeItemsInternal(consumeItems);
    }
    final grantedSlots = {
      for (final id in grantItems) ?ItemCatalog.byId(id)?.slot,
    };
    for (final id in grantItems) {
      _grantItemInternal(id);
    }
    if (addFlags.isNotEmpty) {
      _addFlagsInternal(addFlags, grantedSlots: grantedSlots);
    }
    if (statChanges != null && !statChanges.isEmpty) {
      _applyStatChangesInternal(statChanges);
    }

    if (!nextScene.skipSceneDrain && !nextScene.isEnding && _health > 0) {
      _hunger = (_hunger - sceneHungerDrain).clamp(0, maxStatValue);
      _thirst = (_thirst - sceneThirstDrain).clamp(0, maxStatValue);
      if (_hunger == 0) {
        _health = (_health - starvationHealthPenalty).clamp(0, maxStatValue);
      }
      if (_thirst == 0) {
        _health = (_health - starvationHealthPenalty).clamp(0, maxStatValue);
      }
      final String? drainReason;
      if (_hunger == 0 && _thirst == 0) {
        drainReason = 'Açlık ve susuzluktan tükendin.';
      } else if (_hunger == 0) {
        drainReason = 'Açlıktan tükendin.';
      } else if (_thirst == 0) {
        drainReason = 'Susuzluktan tükendin.';
      } else {
        drainReason = null;
      }
      _resolveDeath(reason: drainReason);
    }

    if (_health <= 0 || _activeEnding == EndingType.death) {
      _health = 0;
      _activeEnding = EndingType.death;
      _deathReason ??= 'Aldığın yaralara yenik düştün.';
    } else {
      _usedChoiceKeys.clear(); // yeni sahne: sohbet seçenekleri yeniden açılır
      _currentDay = nextScene.day;
      _currentSceneId = nextScene.id;
      _visitedSceneIds.add(nextScene.id);
      if (nextScene.isEnding) {
        _activeEnding = nextScene.endingType;
      }
    }

    notifyListeners();
  }

  void _applyStatChangesInternal(StatChanges changes) {
    _health = (_health + changes.health).clamp(0, maxStatValue);
    _hunger = (_hunger + changes.hunger).clamp(0, maxStatValue);
    _thirst = (_thirst + changes.thirst).clamp(0, maxStatValue);
    var goldDelta = changes.gold;
    if (goldDelta > 0 && hasSkill(SkillIds.keskinGoz)) {
      goldDelta = (goldDelta * 1.5).round();
    }
    final updatedGold = _gold + goldDelta;
    _gold = updatedGold < 0 ? 0 : updatedGold;
    _fateTokens = (_fateTokens + changes.fateTokens).clamp(0, fateTokenCap);
    _resolveDeath();
  }

  /// Can 0 ise: "Ölüme Meydan Oku" varsa (oyunda 1 kez) 20 Can ile ayakta kal, yoksa öl.
  void _resolveDeath({String? reason}) {
    if (_health > 0) {
      return;
    }
    if (hasSkill(SkillIds.olumeMeydanOku) && !_deathDefyUsed) {
      _deathDefyUsed = true;
      _health = 20;
      _notices.add('Ölüme Meydan Oku: 20 Can ile ayaktasın.');
      return;
    }
    _health = 0;
    _activeEnding = EndingType.death;
    _deathReason ??= reason ?? 'Aldığın yaralara yenik düştün.';
  }

  // ------------------------------------------------------------------
  // Çanta ve ekipman
  // ------------------------------------------------------------------

  BagTier get bagTier => BagTier.fromLevel(_bagLevel);
  int get bagSlots => bagTier.slots;

  /// Çantadaki tüketilebilirler (her biri 1 slot).
  List<ItemModel> get bagItems => [
    for (final id in _bag)
      if (ItemCatalog.byId(id) != null) ItemCatalog.byId(id)!,
  ];
  int get bagUsed => _bag.length;
  int get bagFree => bagSlots - _bag.length;

  /// Sahip olunan tüm ekipman (kuşanılmış olanlar dahil).
  List<ItemModel> get ownedEquipment => [
    for (final id in _stash)
      if (ItemCatalog.byId(id) != null) ItemCatalog.byId(id)!,
  ];

  /// Kuşanılmamış ekipman deposu.
  List<ItemModel> get unequippedEquipment => [
    for (final i in ownedEquipment)
      if (_equipped[i.slot] != i.id) i,
  ];

  ItemModel? equippedIn(EquipSlot slot) => ItemCatalog.byId(_equipped[slot]);

  Iterable<ItemModel> get equippedItems sync* {
    for (final slot in EquipSlot.values) {
      final item = equippedIn(slot);
      if (item != null) {
        yield item;
      }
    }
  }

  /// Hikâye bayraklarına bağlı, slot yemeyen anahtar/belge eşyaları.
  List<StoryItem> get storyItems => [
    for (final s in ItemCatalog.storyItems)
      if (_flags.contains(s.flag)) s,
  ];

  /// Kuşanılmış tılsımların açtığı özel kilit etiketleri.
  Set<String> get unlockTags => {
    for (final i in equippedItems) ...i.unlockTags,
  };

  /// Sahnede `requiredUnlocks` ile kilitli bir seçenek varsa, o etiketi sağlayan
  /// ancak şu an depoda duran (kuşanılmamış) ekipmanları döndürür.
  List<ItemModel> unequippedUnlockItemsFor(Iterable<ChoiceModel> choices) {
    final needed = <String>{
      for (final c in choices)
        if (!isChoiceUsed(c) &&
            c.requiredUnlocks.isNotEmpty &&
            c.requiredFlags.every(_flags.contains) &&
            c.requiredSkills.every(_skills.contains) &&
            !c.requiredUnlocks.every(unlockTags.contains))
          ...c.requiredUnlocks,
    };
    if (needed.isEmpty) {
      return const [];
    }
    return [
      for (final item in unequippedEquipment)
        if (item.unlockTags.any(needed.contains)) item,
    ];
  }

  /// Yoldaş/ekipman/yetenekten gelen güncel azami Kader Jetonu.
  int get fateTokenCap {
    var cap = hasSkill(SkillIds.kaderinNabzi)
        ? maxFateTokensWithSkill
        : maxFateTokens;
    for (final i in equippedItems) {
      cap += i.maxFateBonus;
    }
    return cap;
  }

  /// Eşyayı verir: tüketilebilir çantaya (doluysa hemen kullanılır), ekipman
  /// depoya (slot boşsa kuşanılır), çanta eşyası seviye yükseltir.
  void grantItem(String id) {
    _grantItemInternal(id);
    notifyListeners();
  }

  void _grantItemInternal(String id) {
    final item = ItemCatalog.byId(id);
    if (item == null) {
      return;
    }
    switch (item.kind) {
      case ItemKind.consumable:
        if (_bag.length < bagSlots) {
          _bag.add(id);
          _notices.add('${item.name} çantana eklendi.');
        } else {
          final hasRoom =
              (item.effect.health > 0 && _health < maxStatValue) ||
              (item.effect.hunger > 0 && _hunger < maxStatValue) ||
              (item.effect.thirst > 0 && _thirst < maxStatValue);
          if (hasRoom) {
            _applyStatChangesInternal(item.effect);
            _notices.add('Çanta dolu: ${item.name} hemen kullanıldı.');
          } else {
            _gold += 5;
            _notices.add(
              'Çanta dolu, statların tam: ${item.name} +5 Altın etti.',
            );
          }
        }
      case ItemKind.equipment:
        if (_stash.contains(id)) {
          _gold += 8;
          _notices.add(
            '${item.name} sende zaten var: +8 Altın olarak değerlendirildi.',
          );
          return;
        }
        _stash.add(id);
        final slot = item.slot!;
        if (_equipped[slot] == null) {
          _equipped[slot] = id;
          _notices.add('${item.name} kuşanıldı.');
        } else {
          _notices.add('${item.name} ekipman deposuna eklendi.');
        }
      case ItemKind.bag:
        if (item.bagTier > _bagLevel) {
          _bagLevel = item.bagTier;
          _notices.add('Çanta yükseldi: ${item.name} ($bagSlots slot).');
        } else {
          _notices.add('${item.name}: zaten daha iyi bir çantan var.');
        }
    }
  }

  /// Çanta slotundaki tüketilebilirin etkisini uygular ve eşyayı harcar.
  bool useConsumable(int bagIndex) {
    if (isGameOver || bagIndex < 0 || bagIndex >= _bag.length) {
      return false;
    }
    final item = ItemCatalog.byId(_bag[bagIndex]);
    if (item == null) {
      return false;
    }
    _bag.removeAt(bagIndex);
    _applyStatChangesInternal(item.effect);
    notifyListeners();
    return true;
  }

  /// Depodaki ekipmanı kendi slotuna kuşanır (eski kuşanılan depoya döner).
  bool equip(String itemId) {
    final item = ItemCatalog.byId(itemId);
    if (item == null || item.slot == null || !_stash.contains(itemId)) {
      return false;
    }
    _equipped[item.slot!] = itemId;
    _fateTokens = _fateTokens.clamp(0, fateTokenCap);
    notifyListeners();
    return true;
  }

  /// Slottaki ekipmanı çıkarır (depoda kalır).
  bool unequip(EquipSlot slot) {
    if (_equipped.remove(slot) == null) {
      return false;
    }
    _fateTokens = _fateTokens.clamp(0, fateTokenCap);
    notifyListeners();
    return true;
  }

  /// UI'nin gösterebileceği bildirimleri döndürür ve temizler.
  List<String> takeNotices() {
    final out = List<String>.of(_notices);
    _notices.clear();
    return out;
  }

  /// Çatışma/tuzak hasarını zırh ve Sert Kabuk ile azaltır; diğer etiketlerde değişmez.
  StatChanges mitigate(StatChanges changes, String? tag) {
    if (tag == null ||
        !DiceTags.damageTags.contains(tag) ||
        changes.health >= 0) {
      return changes;
    }
    var reduction = 0;
    for (final i in equippedItems) {
      reduction += i.damageReduction;
    }
    if (hasSkill(SkillIds.sertKabuk)) {
      reduction += 3;
    }
    final health = (changes.health + reduction).clamp(changes.health, 0);
    return StatChanges(
      health: health,
      hunger: changes.hunger,
      thirst: changes.thirst,
      gold: changes.gold,
      fateTokens: changes.fateTokens,
    );
  }

  /// Hasar azaltmanın toplamı (arayüz bilgisi için).
  int damageReductionFor(String? tag) {
    if (tag == null || !DiceTags.damageTags.contains(tag)) {
      return 0;
    }
    var r = 0;
    for (final i in equippedItems) {
      r += i.damageReduction;
    }
    return r + (hasSkill(SkillIds.sertKabuk) ? 3 : 0);
  }

  // ------------------------------------------------------------------
  // Yetenekler
  // ------------------------------------------------------------------

  int get skillPoints => _skillPoints;
  Set<String> get skills => Set<String>.unmodifiable(_skills);
  bool hasSkill(String id) => _skills.contains(id);
  bool get deathDefyUsed => _deathDefyUsed;

  void grantSkillPoint([int amount = 1]) {
    _skillPoints += amount;
    notifyListeners();
  }

  /// Önceki kademe açıksa (kademe 1 hariç) ve puan varsa öğrenilebilir.
  bool canLearnSkill(String id) {
    final skill = SkillCatalog.byId(id);
    if (skill == null || _skillPoints < 1 || _skills.contains(id)) {
      return false;
    }
    if (skill.tier == 1) {
      return true;
    }
    final prev = SkillCatalog.ofBranch(
      skill.branch,
    ).firstWhere((s) => s.tier == skill.tier - 1);
    return _skills.contains(prev.id);
  }

  bool learnSkill(String id) {
    if (!canLearnSkill(id)) {
      return false;
    }
    _skillPoints -= 1;
    _skills.add(id);
    notifyListeners();
    return true;
  }

  /// "Hileli Bilek": günde 1 ücretsiz yeniden atma hakkı var mı?
  bool get freeRerollAvailable =>
      hasSkill(SkillIds.hileliBilek) && _freeRerollDay != _currentDay;

  bool useFreeReroll() {
    if (!freeRerollAvailable) {
      return false;
    }
    _freeRerollDay = _currentDay;
    notifyListeners();
    return true;
  }

  /// Yeni güne başlarken: "Kaderin Nabzı" ile +1 Jeton yenilenir.
  void beginNewDay() {
    if (hasSkill(SkillIds.kaderinNabzi)) {
      _fateTokens = (_fateTokens + 1).clamp(0, fateTokenCap);
    }
    notifyListeners();
  }

  /// Mevcut oyun durumunu JSON uyumlu haritaya dönüştürür.
  Map<String, dynamic> toJson() => {
    'health': _health,
    'hunger': _hunger,
    'thirst': _thirst,
    'gold': _gold,
    'fate_tokens': _fateTokens,
    'current_day': _currentDay,
    'current_scene_id': _currentSceneId,
    'active_ending': _activeEnding?.key,
    if (_deathReason != null) 'death_reason': _deathReason,
    'flags': _flags.toList(),
    'visited_scene_ids': _visitedSceneIds,
    'bag_level': _bagLevel,
    'bag': _bag,
    'stash': _stash,
    'equipped': {for (final e in _equipped.entries) e.key.key: e.value},
    'skill_points': _skillPoints,
    'skills': _skills.toList(),
    'death_defy_used': _deathDefyUsed,
    'free_reroll_day': _freeRerollDay,
    'used_choice_keys': _usedChoiceKeys.toList(),
  };

  /// Kaydedilmiş JSON durumunu mevcut [GameState] örneğine yükler.
  void loadFromJson(Map<String, dynamic> json) {
    _health = ((json['health'] as int?) ?? initialHealth).clamp(
      0,
      maxStatValue,
    );
    _hunger = ((json['hunger'] as int?) ?? initialHunger).clamp(
      0,
      maxStatValue,
    );
    _thirst = ((json['thirst'] as int?) ?? initialThirst).clamp(
      0,
      maxStatValue,
    );
    final loadedGold = (json['gold'] as int?) ?? initialGold;
    _gold = loadedGold < 0 ? 0 : loadedGold;
    _currentDay = ((json['current_day'] as int?) ?? 1).clamp(1, totalDays);
    _currentSceneId = json['current_scene_id'] as String?;
    _activeEnding = EndingType.fromKey(json['active_ending'] as String?);
    _deathReason = json['death_reason'] as String?;
    if (_health <= 0) {
      _health = 0;
      _activeEnding = EndingType.death;
      _deathReason ??= 'Aldığın yaralara yenik düştün.';
    }

    _flags
      ..clear()
      ..addAll((json['flags'] as List<dynamic>? ?? const []).cast<String>());
    _visitedSceneIds
      ..clear()
      ..addAll(
        (json['visited_scene_ids'] as List<dynamic>? ?? const [])
            .cast<String>(),
      );

    // RPG çekirdeği (eski kayıtlarda yoksa varsayılanlar / bayraklardan türetilir).
    _bagLevel = ((json['bag_level'] as int?) ?? 1).clamp(1, 3);
    _bag
      ..clear()
      ..addAll(
        json.containsKey('bag')
            ? (json['bag'] as List<dynamic>).cast<String>()
            : ItemCatalog.startingBag,
      );
    _stash.clear();
    _equipped.clear();
    if (json.containsKey('stash')) {
      _stash.addAll((json['stash'] as List<dynamic>).cast<String>());
      final eq = json['equipped'];
      if (eq is Map) {
        eq.forEach((k, v) {
          final slot = EquipSlot.fromKey(k as String?);
          if (slot != null &&
              v is String &&
              _stash.contains(v) &&
              ItemCatalog.byId(v)?.slot == slot) {
            _equipped[slot] = v;
          }
        });
      }
    } else {
      // Eski kayıt: kazanılmış bayraklardan ekipmanı geri kazandır.
      for (final f in _flags) {
        final itemId = ItemCatalog.flagGrants[f];
        if (itemId != null && !_stash.contains(itemId)) {
          _stash.add(itemId);
          final slot = ItemCatalog.byId(itemId)?.slot;
          if (slot != null && _equipped[slot] == null) {
            _equipped[slot] = itemId;
          }
        }
      }
    }
    _skillPoints = (json['skill_points'] as int?) ?? 0;
    _skills
      ..clear()
      ..addAll(((json['skills'] as List<dynamic>?) ?? const []).cast<String>());
    _deathDefyUsed = (json['death_defy_used'] as bool?) ?? false;
    _freeRerollDay = (json['free_reroll_day'] as int?) ?? 0;
    _usedChoiceKeys
      ..clear()
      ..addAll(
        ((json['used_choice_keys'] as List<dynamic>?) ?? const [])
            .cast<String>(),
      );
    _notices.clear();

    _fateTokens = ((json['fate_tokens'] as int?) ?? initialFateTokens).clamp(
      0,
      fateTokenCap,
    );

    notifyListeners();
  }
}
