/// Yoldaş (Companion) tanımları. 3. Gün S10'da seçilir; bayrak adları
/// `docs/STORY_BIBLE.md` "Yoldaş (Companion) Mekaniği" ile birebir aynıdır.
library;

class Companion {
  const Companion({
    required this.flag,
    required this.name,
    required this.expertise,
    required this.emblem,
    required this.diceTag,
  });

  final String flag;
  final String name;

  /// Kısa uzmanlık etiketi.
  final String expertise;
  final String emblem;

  /// Bu yoldaşın zar bonusu (+2) verdiği zar etiketi.
  final String diceTag;

  static const int diceBonus = 2;

  static const Companion darya = Companion(
    flag: 'yoldas_darya',
    name: 'Darya',
    expertise: 'Paralı Asker · Koruma',
    emblem: '⚔',
    diceTag: 'combat',
  );
  static const Companion pip = Companion(
    flag: 'yoldas_pip',
    name: 'Pip',
    expertise: 'Hırsız · Kilit & Çatı',
    emblem: '🗝',
    diceTag: 'stealth',
  );
  static const Companion marn = Companion(
    flag: 'yoldas_marn',
    name: 'Marn',
    expertise: 'Hesapçı · Bilgi',
    emblem: '📜',
    diceTag: 'lore',
  );

  static const List<Companion> all = [darya, pip, marn];

  /// Aktif yoldaş; yoksa ya da yalnız yürünüyorsa `null`.
  static Companion? fromFlags(Iterable<String> flags) {
    final set = flags.toSet();
    for (final c in all) {
      if (set.contains(c.flag)) {
        return c;
      }
    }
    return null;
  }
}
