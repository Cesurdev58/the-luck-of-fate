/// 3 dallı × 3 kademeli yetenek ağacı tanımları.
library;

enum SkillBranch {
  kilic('kilic', 'Kılıç', '⚔'),
  golge('golge', 'Gölge', '🗡'),
  irfan('irfan', 'İrfan', '📖');

  const SkillBranch(this.key, this.label, this.emblem);

  final String key;
  final String label;
  final String emblem;
}

/// Yetenek kimlikleri (`required_skills` ve kayıt dosyasında kullanılır).
class SkillIds {
  static const String sertKabuk = 'kilic_sert_kabuk';
  static const String kanliAzim = 'kilic_kanli_azim';
  static const String olumeMeydanOku = 'kilic_olume_meydan_oku';
  static const String keskinGoz = 'golge_keskin_goz';
  static const String hileliBilek = 'golge_hileli_bilek';
  static const String golgeYuruyusu = 'golge_golge_yuruyusu';
  static const String kaderinNabzi = 'irfan_kaderin_nabzi';
  static const String runOkuyucu = 'irfan_run_okuyucu';
  static const String zariBuk = 'irfan_zari_buk';
}

class SkillModel {
  const SkillModel({
    required this.id,
    required this.branch,
    required this.tier,
    required this.name,
    required this.description,
  });

  final String id;
  final SkillBranch branch;

  /// 1–3; önceki kademe öğrenilmeden sonraki öğrenilemez.
  final int tier;
  final String name;
  final String description;
}

class SkillCatalog {
  static const List<SkillModel> all = [
    SkillModel(
      id: SkillIds.sertKabuk,
      branch: SkillBranch.kilic,
      tier: 1,
      name: 'Sert Kabuk',
      description: 'Çatışma ve tuzak hasarı -3.',
    ),
    SkillModel(
      id: SkillIds.kanliAzim,
      branch: SkillBranch.kilic,
      tier: 2,
      name: 'Kanlı Azim',
      description: 'Can %40\'ın altındayken savaş zarlarına +3.',
    ),
    SkillModel(
      id: SkillIds.olumeMeydanOku,
      branch: SkillBranch.kilic,
      tier: 3,
      name: 'Ölüme Meydan Oku',
      description: 'Oyunda 1 kez Can 0 olunca 20 Can ile hayatta kal.',
    ),
    SkillModel(
      id: SkillIds.keskinGoz,
      branch: SkillBranch.golge,
      tier: 1,
      name: 'Keskin Göz',
      description: 'Kazanılan altın +%50.',
    ),
    SkillModel(
      id: SkillIds.hileliBilek,
      branch: SkillBranch.golge,
      tier: 2,
      name: 'Hileli Bilek',
      description: 'Günde 1 ücretsiz zar yeniden atma.',
    ),
    SkillModel(
      id: SkillIds.golgeYuruyusu,
      branch: SkillBranch.golge,
      tier: 3,
      name: 'Gölge Yürüyüşü',
      description:
          'Gizlilik/kaçış zarlarında 1–6 Felaket gelirse 7–15 Kötü Talih\'e çekilir.',
    ),
    SkillModel(
      id: SkillIds.kaderinNabzi,
      branch: SkillBranch.irfan,
      tier: 1,
      name: 'Kaderin Nabzı',
      description: 'Maks. Jeton 7 olur; her gün başında +1 Jeton yenilenir.',
    ),
    SkillModel(
      id: SkillIds.runOkuyucu,
      branch: SkillBranch.irfan,
      tier: 2,
      name: 'Rün Okuyucu',
      description: 'Antik ve lanetli özel seçenekleri açar.',
    ),
    SkillModel(
      id: SkillIds.zariBuk,
      branch: SkillBranch.irfan,
      tier: 3,
      name: 'Zarı Bük',
      description: 'Jetonla zar değiştirme +4/-4 yerine +6/-6 olur.',
    ),
  ];

  static SkillModel? byId(String? id) {
    for (final s in all) {
      if (s.id == id) return s;
    }
    return null;
  }

  static List<SkillModel> ofBranch(SkillBranch b) =>
      all.where((s) => s.branch == b).toList()
        ..sort((a, c) => a.tier.compareTo(c.tier));

  static Set<String> get ids => {for (final s in all) s.id};
}
