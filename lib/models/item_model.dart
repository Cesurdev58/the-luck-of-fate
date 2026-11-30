/// Çanta seviyeleri, ekipman slotları, tüketilebilirler ve hikâye eşyaları.
///
/// Yalnızca veri yapıları ve sabit katalog içerir; oyun mantığı `GameState`'tedir.
library;

import 'scene_model.dart';

/// Eşya türü.
enum ItemKind {
  /// Çanta slotu kaplar; istenen anda kullanılır.
  consumable,

  /// Ekipman deposunda durur; bir slota kuşanılır (çanta slotu kaplamaz).
  equipment,

  /// Çanta seviyesini yükseltir.
  bag,
}

/// Üç ekipman slotu.
enum EquipSlot {
  weapon('weapon', 'Silah', '⚔'),
  armor('armor', 'Zırh / Pelerin', '🛡'),
  charm('charm', 'Tılsım / Yadigâr', '🔮');

  const EquipSlot(this.key, this.label, this.emblem);

  final String key;
  final String label;
  final String emblem;

  static EquipSlot? fromKey(String? key) {
    for (final s in values) {
      if (s.key == key) return s;
    }
    return null;
  }
}

/// 3 seviyeli çanta.
enum BagTier {
  torn(1, 'Yırtık Kese', 3),
  satchel(2, 'Deri Heybe', 6),
  explorer(3, 'Kaşif Sırt Çantası', 9);

  const BagTier(this.level, this.label, this.slots);

  final int level;
  final String label;

  /// Tüketilebilir slot sayısı.
  final int slots;

  static BagTier fromLevel(int level) =>
      values.firstWhere((t) => t.level == level, orElse: () => torn);
}

/// Zar etiketleri (`dice_tag`). Etiketsiz zarlar yalnızca ham d36 ile çözülür.
class DiceTags {
  static const String combat = 'combat';
  static const String stealth = 'stealth';
  static const String lore = 'lore';
  static const String social = 'social';
  static const String survival = 'survival';
  static const String trap = 'trap';

  static const Set<String> all = {
    combat,
    stealth,
    lore,
    social,
    survival,
    trap,
  };

  /// Çatışma/tuzak hasarı azaltma (Sert Kabuk, zırh) bu etiketlerde işler.
  static const Set<String> damageTags = {combat, trap};

  static String label(String tag) => switch (tag) {
    combat => 'Çatışma',
    stealth => 'Gizlilik',
    lore => 'İrfan',
    social => 'İkna',
    survival => 'Hayatta Kalma',
    trap => 'Tuzak',
    _ => tag,
  };
}

/// Katalogdaki tek bir eşya tanımı.
class ItemModel {
  const ItemModel({
    required this.id,
    required this.name,
    required this.description,
    required this.emoji,
    required this.kind,
    this.slot,
    this.effect = StatChanges.zero,
    this.tagBonuses = const {},
    this.damageReduction = 0,
    this.maxFateBonus = 0,
    this.unlockTags = const {},
    this.bagTier = 0,
  });

  final String id;
  final String name;
  final String description;
  final String emoji;
  final ItemKind kind;

  /// Ekipman için slot.
  final EquipSlot? slot;

  /// Tüketilebilir için kullanım etkisi.
  final StatChanges effect;

  /// Ekipman: etiketli zarlara bonus (örn. `{'combat': 3}`).
  final Map<String, int> tagBonuses;

  /// Ekipman: çatışma/tuzak hasarı azaltma.
  final int damageReduction;

  /// Ekipman (tılsım): maksimum Kader Jetonu bonusu.
  final int maxFateBonus;

  /// Ekipman (tılsım): açtığı özel kilit etiketleri (`required_unlocks`).
  final Set<String> unlockTags;

  /// Çanta eşyası için hedef seviye (1–3).
  final int bagTier;

  /// Kısa etki özeti (arayüz için).
  String get effectSummary {
    final parts = <String>[];
    if (kind == ItemKind.consumable) {
      if (effect.health != 0) {
        parts.add('${effect.health > 0 ? '+' : ''}${effect.health} Can');
      }
      if (effect.hunger != 0) {
        parts.add('${effect.hunger > 0 ? '+' : ''}${effect.hunger} Tokluk');
      }
      if (effect.thirst != 0) {
        parts.add('${effect.thirst > 0 ? '+' : ''}${effect.thirst} Susuzluk');
      }
    }
    tagBonuses.forEach(
      (t, v) => parts.add('${DiceTags.label(t)} zarlarına +$v'),
    );
    if (damageReduction > 0) {
      parts.add('Çatışma/tuzak hasarı -$damageReduction');
    }
    if (maxFateBonus > 0) {
      parts.add('Maks. Jeton +$maxFateBonus');
    }
    if (unlockTags.isNotEmpty) {
      parts.add('Özel kilit açar');
    }
    if (kind == ItemKind.bag) {
      parts.add('${BagTier.fromLevel(bagTier).slots} slot');
    }
    return parts.join(' · ');
  }
}

/// Çanta slotu yemeyen, satılamayan hikâye eşyası; bir hikâye bayrağına bağlıdır.
class StoryItem {
  const StoryItem({
    required this.flag,
    required this.name,
    required this.description,
    required this.emoji,
  });

  final String flag;
  final String name;
  final String description;
  final String emoji;
}

/// Sabit eşya kataloğu.
class ItemCatalog {
  // --- Tüketilebilirler ---
  static const ItemModel suMatarasi = ItemModel(
    id: 'su_matarasi',
    name: 'Su Matarası',
    description: 'Süzülmüş, içilebilir su.',
    emoji: '💧',
    kind: ItemKind.consumable,
    effect: StatChanges(thirst: 35),
  );
  static const ItemModel kurutulmusEt = ItemModel(
    id: 'kurutulmus_et',
    name: 'Kurutulmuş Et',
    description: 'Tuzlu, sert ama doyurucu.',
    emoji: '🍖',
    kind: ItemKind.consumable,
    effect: StatChanges(hunger: 30),
  );
  static const ItemModel sifaMerhemi = ItemModel(
    id: 'sifa_merhemi',
    name: 'Şifa Merhemi',
    description: 'Yaralara sürülen otlu merhem.',
    emoji: '🧴',
    kind: ItemKind.consumable,
    effect: StatChanges(health: 20),
  );
  static const ItemModel panzehir = ItemModel(
    id: 'panzehir',
    name: 'Panzehir',
    description: 'Bataklık ve veba zehrine karşı acı bir şişe.',
    emoji: '⚗',
    kind: ItemKind.consumable,
    effect: StatChanges(health: 15),
  );

  // --- Silahlar ---
  static const ItemModel pasliHancer = ItemModel(
    id: 'pasli_hancer',
    name: 'Paslı Hançer',
    description: 'Kör, paslı ama hâlâ bir kemiği keser.',
    emoji: '🔪',
    kind: ItemKind.equipment,
    slot: EquipSlot.weapon,
    tagBonuses: {DiceTags.combat: 1},
  );
  static const ItemModel celikKisaKilic = ItemModel(
    id: 'celik_kisa_kilic',
    name: 'Çelik Kısa Kılıç',
    description: 'Lonca ambarlarının çeliğinden; hem keser hem savuşturur.',
    emoji: '🗡',
    kind: ItemKind.equipment,
    slot: EquipSlot.weapon,
    tagBonuses: {DiceTags.combat: 3},
    damageReduction: 1,
  );
  static const ItemModel kivrikHancer = ItemModel(
    id: 'kivrik_hancer',
    name: 'Kıvrık Hançer',
    description: 'İnce, hafif, keskin.',
    emoji: '🗡',
    kind: ItemKind.equipment,
    slot: EquipSlot.weapon,
    tagBonuses: {DiceTags.combat: 1},
  );
  static const ItemModel muritHanceri = ItemModel(
    id: 'murit_hanceri',
    name: 'Kemik Uçlu Hançer',
    description: 'Kül Müritleri\'nin kemik uçlu hançeri.',
    emoji: '🦴',
    kind: ItemKind.equipment,
    slot: EquipSlot.weapon,
    tagBonuses: {DiceTags.combat: 2},
  );
  static const ItemModel demirKilic = ItemModel(
    id: 'demir_kilic',
    name: 'Demir Kılıç',
    description: 'Ağır, dengeli, gerçek bir savaş kılıcı.',
    emoji: '⚔',
    kind: ItemKind.equipment,
    slot: EquipSlot.weapon,
    tagBonuses: {DiceTags.combat: 3},
  );

  // --- Zırh / Pelerin ---
  static const ItemModel yirtikPelerin = ItemModel(
    id: 'yirtik_pelerin',
    name: 'Yırtık Pelerin',
    description: 'Delik deşik, ama gölgede iş görür.',
    emoji: '🧣',
    kind: ItemKind.equipment,
    slot: EquipSlot.armor,
    tagBonuses: {DiceTags.stealth: 1},
  );
  static const ItemModel kulPelerini = ItemModel(
    id: 'kul_pelerini',
    name: 'Kül Pelerini',
    description: 'Kül grisi, sessiz; kalabalıkta gölge, pazarlıkta nezaket.',
    emoji: '🧥',
    kind: ItemKind.equipment,
    slot: EquipSlot.armor,
    tagBonuses: {DiceTags.stealth: 2, DiceTags.social: 1},
  );
  static const ItemModel kapusonluPelerin = ItemModel(
    id: 'kapusonlu_pelerin',
    name: 'Kapüşonlu Pelerin',
    description: 'Yüzü gölgeler, adımı yutar.',
    emoji: '🧥',
    kind: ItemKind.equipment,
    slot: EquipSlot.armor,
    tagBonuses: {DiceTags.stealth: 2},
  );
  static const ItemModel deriYelek = ItemModel(
    id: 'deri_yelek',
    name: 'Deri Yelek',
    description: 'Sertleştirilmiş deri; darbeyi emer.',
    emoji: '🦺',
    kind: ItemKind.equipment,
    slot: EquipSlot.armor,
    damageReduction: 2,
  );

  // --- Tılsım / Yadigâr ---
  static const ItemModel kaderGozuTilsimi = ItemModel(
    id: 'kader_gozu_tilsimi',
    name: 'Kader Gözü Tılsımı',
    description: 'Jetona başka bir yüz verir.',
    emoji: '👁',
    kind: ItemKind.equipment,
    slot: EquipSlot.charm,
    maxFateBonus: 1,
  );
  static const ItemModel fisiltiTilsimi = ItemModel(
    id: 'fisilti_tilsimi',
    name: 'Fısıltı Tılsımı',
    description: 'Seslere ve rünlere karşı zihni keskinleştirir.',
    emoji: '🌿',
    kind: ItemKind.equipment,
    slot: EquipSlot.charm,
    tagBonuses: {DiceTags.lore: 2},
  );
  static const ItemModel panzehirTilsimi = ItemModel(
    id: 'panzehir_tilsimi',
    name: 'Panzehir Tılsımı',
    description: 'Zehre ve hastalığa karşı koruma.',
    emoji: '🧿',
    kind: ItemKind.equipment,
    slot: EquipSlot.charm,
    tagBonuses: {DiceTags.survival: 2},
  );
  static const ItemModel gumusTilsim = ItemModel(
    id: 'gumus_tilsim',
    name: 'Gümüş Tılsım',
    description: 'Arşivlerin gümüşünden; eski yazıları ve rünleri okutur.',
    emoji: '🪙',
    kind: ItemKind.equipment,
    slot: EquipSlot.charm,
    tagBonuses: {DiceTags.lore: 2},
  );
  static const ItemModel batakTilsimi = ItemModel(
    id: 'batak_tilsimi',
    name: 'Bataklık Tılsımı',
    description:
        'Batık Şapel\'in sunağında bekleyen, sisten ve sudan koruyan kemik tılsım.',
    emoji: '🌫',
    kind: ItemKind.equipment,
    slot: EquipSlot.charm,
    tagBonuses: {DiceTags.survival: 2, DiceTags.stealth: 1},
  );
  static const ItemModel maymuncukYadigari = ItemModel(
    id: 'maymuncuk_yadigari',
    name: 'Maymuncuk Yadigârı',
    description: 'Eski bir hırsızdan kalma ince çelik takımı.',
    emoji: '🗝',
    kind: ItemKind.equipment,
    slot: EquipSlot.charm,
    unlockTags: {'lockpick'},
  );

  // --- Çantalar ---
  static const ItemModel deriHeybe = ItemModel(
    id: 'deri_heybe',
    name: 'Deri Heybe',
    description: 'Sağlam dikişli; 6 tüketilebilir slotu.',
    emoji: '👜',
    kind: ItemKind.bag,
    bagTier: 2,
  );
  static const ItemModel kasifSirtCantasi = ItemModel(
    id: 'kasif_sirt_cantasi',
    name: 'Kaşif Sırt Çantası',
    description: 'Yolcu çantası; 9 tüketilebilir slotu.',
    emoji: '🎒',
    kind: ItemKind.bag,
    bagTier: 3,
  );

  static const List<ItemModel> all = [
    suMatarasi,
    kurutulmusEt,
    sifaMerhemi,
    panzehir,
    pasliHancer,
    celikKisaKilic,
    kivrikHancer,
    muritHanceri,
    demirKilic,
    yirtikPelerin,
    kulPelerini,
    kapusonluPelerin,
    deriYelek,
    kaderGozuTilsimi,
    fisiltiTilsimi,
    panzehirTilsimi,
    gumusTilsim,
    batakTilsimi,
    maymuncukYadigari,
    deriHeybe,
    kasifSirtCantasi,
  ];

  static final Map<String, ItemModel> _byId = {for (final i in all) i.id: i};

  static ItemModel? byId(String? id) => id == null ? null : _byId[id];

  /// Başlangıç çantası içeriği (Yırtık Kese: 3 slottan 2'si dolu).
  static const List<String> startingBag = ['su_matarasi', 'kurutulmus_et'];

  /// Bir hikâye bayrağı ilk kez kazanıldığında otomatik verilen ekipmanlar
  /// (1–3. Gün içeriğiyle geriye dönük uyum için).
  static const Map<String, String> flagGrants = {
    'hancer_alindi': 'kivrik_hancer',
    'murit_hanceri_alindi': 'murit_hanceri',
    'pelerin_alindi': 'kapusonlu_pelerin',
    'pelerin_calindi': 'kapusonlu_pelerin',
    'kader_gozu_tilsimi_alindi': 'kader_gozu_tilsimi',
    'fisilti_tilsimi_alindi': 'fisilti_tilsimi',
    'panzehir_tilsimi_alindi': 'panzehir_tilsimi',
  };

  /// Hikâye bayrağına bağlı, slot yemeyen anahtar/belge eşyaları.
  static const List<StoryItem> storyItems = [
    StoryItem(
      flag: 'kader_zari_alindi',
      name: 'Kader Zarı',
      description: 'Çatlak yüzlü, kemikten oyulmuş otuz altı yüzlü zar.',
      emoji: '🎲',
    ),
    StoryItem(
      flag: 'kule_gunlugu_bulundu',
      name: 'Kule Günlüğü',
      description: 'Kendi el yazınla yazılmış, son sayfası yarın tarihli.',
      emoji: '📓',
    ),
    StoryItem(
      flag: 'kule_maskesi_bulundu',
      name: 'Taş Maske',
      description: 'Bir kız kardeş yüzünü andıran, isim fısıldayan maske.',
      emoji: '🎭',
    ),
    StoryItem(
      flag: 'tespih_parcasi_alindi',
      name: 'Sevra\'nın Tespih Parçası',
      description: 'Zarın kemiğiyle aynı kemikten.',
      emoji: '📿',
    ),
    StoryItem(
      flag: 'kefe_feneri_alindi',
      name: 'Kefe Feneri',
      description: 'Kefe işaretli, zarın ışığıyla yanan fener.',
      emoji: '🏮',
    ),
    StoryItem(
      flag: 'murit_kemik_parcasi',
      name: 'Kemik Zar Parçası',
      description: 'Vesk\'in verdiği, biri bizden önce gelmiş.',
      emoji: '🦴',
    ),
    StoryItem(
      flag: 'cocugun_kemik_parcasi',
      name: 'Çocuğun Kemik Parçası',
      description: 'Yanan sokakta kurtardığın çocuğun hediyesi.',
      emoji: '🦴',
    ),
    StoryItem(
      flag: 'kaide_kemik_parcasi',
      name: 'Kaide Kemik Parçası',
      description:
          'Kül Manastırı arşivindeki boş kaidenin oyuğundan çıkan, çatlak bir kemik zar parçası.',
      emoji: '🦴',
    ),
    StoryItem(
      flag: 'kervan_hazinesi_bulundu',
      name: 'Kervan Hazinesi Sikkeleri',
      description: 'Enkazdan kalma takasa uygun sikkeler.',
      emoji: '🪙',
    ),
    StoryItem(
      flag: 'karantina_damgasi_alindi',
      name: 'Karantina Damgası',
      description: 'Kapıların açıldığı resmî iz.',
      emoji: '🔖',
    ),
    StoryItem(
      flag: 'tunel_kefe_muhru',
      name: 'Kefe Mührü',
      description: 'Tünel sandığında bulunan mühür.',
      emoji: '🔏',
    ),
    StoryItem(
      flag: 'sapel_parsomeni_alindi',
      name: 'Şapel Parşömeni',
      description: 'Batık Şapel mahzeninden çalınmış parşömen.',
      emoji: '📜',
    ),
    StoryItem(
      flag: 'vael_tunel_haritasi_alindi',
      name: 'Tünel Haritası',
      description: 'Gizli tünellerin haritası.',
      emoji: '🗺',
    ),
    StoryItem(
      flag: 'lonca_anlasmasi',
      name: 'Lonca Mührü',
      description: 'Vael\'in verdiği, mahzen kapılarını açan mühür.',
      emoji: '🔱',
    ),
    StoryItem(
      flag: 'ilan_parcasi_incelendi',
      name: 'Arama İlanı Parçası',
      description: 'Kül Müritleri mühürlü ilan parçası.',
      emoji: '📄',
    ),
  ];
}
