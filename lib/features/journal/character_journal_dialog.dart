/// Oyun içi Karakter / Yetenek Durumu ve Yolculuk Günlüğü penceresi.
library;

import 'package:flutter/material.dart';

import '../../core/app_theme.dart';
import '../../core/game_state.dart';
import '../../core/turkish_text.dart';
import '../../models/companion_model.dart';
import '../../models/item_model.dart';
import '../../models/skill_model.dart';

/// Önemli hikâye bayraklarının günlükte gösterilecek Türkçe özetleri.
const List<(String flag, String text)> kJournalFlagEntries = [
  ('kader_zari_alindi', 'Çatlak yüzlü siyah kemik Kader Zarı\'nı aldın.'),
  ('tilda_ya_yardim_edildi', 'Kül Köyü\'nde küçük Tilda\'ya altın verip yardım ettin.'),
  ('tilda_gormezden_gelindi', 'Tilda\'nın yardım isteğini geri çevirdin.'),
  ('borga_dostu', 'Hancı Borga\'nın güvenini kazandın.'),
  ('hald_guveni', 'Yaşlı Hald\'ın güvenini kazandın.'),
  ('kirik_tas_ipucu', 'Hald\'dan Otuz Altı Yüzlü Hüküm ve kırık yüz sırrını öğrendin.'),
  ('garrik_kurtuldu', 'Sınır karakolunda çiftçi Garrik\'i idamdan kurtardın.'),
  ('garrik_surgun', 'Garrik sürgüne gönderildi.'),
  ('garrik_oldu', 'Garrik sınır karakolunda hayatını kaybetti.'),
  ('garrik_kaderine_terk_edildi', 'Garrik\'i kaderine terk ettin.'),
  ('karantina_damgasi_alindi', 'Karantina damgası edindin.'),
  ('tespih_parcasi_alindi', 'Rahibe Sevra\'dan kemik tespih parçasını aldın.'),
  ('kule_gunlugu_bulundu', 'Gözcü Kulesi\'nde kendi el yazınla yazılmış günlüğü buldun.'),
  ('kule_maskesi_bulundu', 'Kırık taş maskeyi ele geçirdin.'),
  ('otuz_altinci_yolcu_goruldu', 'Kulede Otuz Altı\'ncı Yolcu\'nun silüetini gördün.'),
  ('yuna_rehber_tutuldu', 'Bataklık rehberi Yuna ile yola çıktın.'),
  ('ilse_dostu', 'Batık Şapel bekçisi İlse\'nin dostluğunu kazandın.'),
  ('defter_okundu', 'Kefe Defteri\'ndeki otuz beş adı ve yedinci gün hükmünü okudun.'),
  ('sapel_parsomeni_alindi', 'Şapel mahzeninden kadim parşömeni aldın.'),
  ('murit_kemik_parcasi', 'Kül Müritleri elçisi Vesk\'ten kemik zar parçası aldın.'),
  ('vesk_aldatildi', 'Vesk\'i sahte kemik zarla kandırdın.'),
  ('kul_damgasi_alindi', 'Avucuna Kül Müritleri damgası vuruldu.'),
  ('yoldas_darya', 'Paralı asker Darya yoldaşın oldu.'),
  ('yoldas_pip', 'Genç hırsız Pip yoldaşın oldu.'),
  ('yoldas_marn', 'Olasılık hesapçısı Marn yoldaşın oldu.'),
  ('yoldas_secilmedi', 'Tüccar Şehri\'nden yalnız yolcu olarak ayrılmayı seçtin.'),
  ('yoldas_bag_guclu', 'Yoldaşınla arandaki güven ve bağ güçlendi.'),
  ('yoldas_sadik', 'Yoldaşın son sınava dek sadakatini kanıtladı.'),
  ('lonca_anlasmasi', 'Kethüda Vael\'in Lonca Mührü\'nü taşıyorsun.'),
  ('vael_murit_baglantisi', 'Vael ile Kül Müritleri arasındaki gizli sevkiyatı öğrendin.'),
  ('arsiv_gercegi_cozuldu', 'Lonca veya Manastır arşivlerindeki hakikati çözdün.'),
  ('cocugun_kemik_parcasi', 'Yanan sokaklarda kurtardığın çocuğun kemik parçasını aldın.'),
  ('kaide_kemik_parcasi', 'Manastır heykel kaidesinden çatlak kemik parçasını çıkardın.'),
  ('sevra_muttefik', 'Rahibe Sevra ile ittifak kurdun.'),
  ('sevra_fedakarlik', 'Sevra senin kaçışın için kendini feda etti.'),
  ('basrahip_adi_ogrenildi', 'Başrahip\'in gerçek adını (Birinci Yolcu) öğrendin.'),
  ('halk_guclu', 'Kırık Köprü önünde halk direnişini güçlendirdin.'),
  ('mira_iz_bulundu', 'Siyah Kule avlusunda gerçek 36. Yolcu Mira\'ya ulaştın.'),
  ('gercek_final_kilidi_acildi', 'Üç kemik parçasıyla dış kafesi açacak sırrı tamamladın.'),
  ('gaddar_secim_koru', 'Fısıltı Korusu\'nda acımasız bir karar bıraktın.'),
  ('gaddar_secim_vael', 'Vael ile karanlık bir ortaklık kurdun.'),
];

/// Karakter ve Yolculuk Günlüğü penceresini açar.
Future<void> showCharacterJournalDialog(
  BuildContext context,
  GameState gameState,
) {
  return showDialog<void>(
    context: context,
    barrierColor: Colors.black87,
    builder: (_) => CharacterJournalDialog(gameState: gameState),
  );
}

class CharacterJournalDialog extends StatelessWidget {
  const CharacterJournalDialog({super.key, required this.gameState});

  final GameState gameState;

  @override
  Widget build(BuildContext context) {
    final companion = Companion.fromFlags(gameState.flags);
    final dr = gameState.damageReductionFor(DiceTags.combat);
    final entries = [
      for (final e in kJournalFlagEntries)
        if (gameState.flags.contains(e.$1)) e.$2,
    ];

    return Dialog(
      key: const Key('journal_dialog'),
      backgroundColor: AppColors.charcoal,
      insetPadding: const EdgeInsets.all(14),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(8),
        side: const BorderSide(color: AppColors.gold, width: 2),
      ),
      child: ConstrainedBox(
        constraints: BoxConstraints(
          maxWidth: 500,
          maxHeight: MediaQuery.of(context).size.height * 0.88,
        ),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 14, 16, 10),
              child: Row(
                children: [
                  const Text('📜', style: TextStyle(fontSize: 24)),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text(
                          'YOLCULUK GÜNLÜĞÜ',
                          style: TextStyle(
                            color: AppColors.gold,
                            fontSize: 18,
                            fontWeight: FontWeight.w900,
                            letterSpacing: 2.5,
                          ),
                        ),
                        Text(
                          '${gameState.currentDay}. Gün · ${gameState.visitedSceneIds.length} sahne · ${gameState.flags.length} iz',
                          style: const TextStyle(
                            color: AppColors.parchmentDim,
                            fontSize: 12,
                            fontStyle: FontStyle.italic,
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            const Divider(height: 1, color: AppColors.goldDim),
            Flexible(
              child: SingleChildScrollView(
                padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    const _SectionHeader('KARAKTER VE BONUSLAR'),
                    _InfoRow(
                      'Yoldaş',
                      companion == null
                          ? 'Yalnız Yolcu'
                          : '${companion.emblem} ${companion.name} (+${Companion.diceBonus} ${DiceTags.label(companion.diceTag)})',
                    ),
                    _InfoRow('Zırh / Koruma', dr > 0 ? '-$dr Çatışma/Tuzak Hasarı' : 'Yok'),
                    _InfoRow(
                      'Yetenek Puanı',
                      '${gameState.skillPoints} kullanılabilir',
                    ),
                    if (gameState.hasSkill(SkillIds.hileliBilek))
                      _InfoRow(
                        'Hileli Bilek',
                        gameState.freeRerollAvailable ? 'Bugün hazır' : 'Bugün kullanıldı',
                      ),
                    if (gameState.hasSkill(SkillIds.olumeMeydanOku))
                      _InfoRow(
                        'Ölüme Meydan Oku',
                        !gameState.deathDefyUsed ? 'Hazır (oyunda 1 kez)' : 'Kullanıldı',
                      ),
                    const SizedBox(height: 12),
                    const _SectionHeader('YETENEK AĞACI'),
                    for (final branch in SkillBranch.values)
                      Padding(
                        padding: const EdgeInsets.only(bottom: 8),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              '${branch.emblem} ${toTurkishUpper(branch.label)}',
                              style: const TextStyle(
                                color: AppColors.parchment,
                                fontSize: 12,
                                fontWeight: FontWeight.w800,
                                letterSpacing: 1.5,
                              ),
                            ),
                            const SizedBox(height: 4),
                            for (final sk in SkillCatalog.ofBranch(branch))
                              _SkillSummaryRow(
                                skill: sk,
                                learned: gameState.hasSkill(sk.id),
                              ),
                          ],
                        ),
                      ),
                    const SizedBox(height: 8),
                    const _SectionHeader('KAYITLI İZLER VE KARARLAR'),
                    if (entries.isEmpty)
                      const Padding(
                        padding: EdgeInsets.symmetric(vertical: 6),
                        child: Text(
                          'Henüz kaydedilmiş büyük bir dönüm noktası yok.',
                          style: TextStyle(
                            color: AppColors.parchmentDim,
                            fontStyle: FontStyle.italic,
                            fontSize: 12.5,
                          ),
                        ),
                      )
                    else
                      for (final text in entries)
                        Padding(
                          padding: const EdgeInsets.only(bottom: 6),
                          child: Row(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              const Text(
                                '• ',
                                style: TextStyle(color: AppColors.gold, fontWeight: FontWeight.w800),
                              ),
                              Expanded(
                                child: Text(
                                  text,
                                  style: const TextStyle(
                                    color: AppColors.parchment,
                                    fontSize: 13,
                                    height: 1.35,
                                  ),
                                ),
                              ),
                            ],
                          ),
                        ),
                  ],
                ),
              ),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 4, 16, 12),
              child: FilledButton(
                key: const Key('journal_close'),
                onPressed: () => Navigator.of(context).pop(),
                child: const Text('Kapat'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _SectionHeader extends StatelessWidget {
  const _SectionHeader(this.title);

  final String title;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 6),
      child: Text(
        title,
        style: const TextStyle(
          color: AppColors.gold,
          fontSize: 11.5,
          fontWeight: FontWeight.w900,
          letterSpacing: 2,
        ),
      ),
    );
  }
}

class _InfoRow extends StatelessWidget {
  const _InfoRow(this.label, this.value);

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 2),
      child: Row(
        children: [
          Text(
            '$label: ',
            style: const TextStyle(color: AppColors.parchmentDim, fontSize: 12.5),
          ),
          Expanded(
            child: Text(
              value,
              textAlign: TextAlign.right,
              style: const TextStyle(
                color: AppColors.parchment,
                fontWeight: FontWeight.w700,
                fontSize: 12.5,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

class _SkillSummaryRow extends StatelessWidget {
  const _SkillSummaryRow({required this.skill, required this.learned});

  final SkillModel skill;
  final bool learned;

  @override
  Widget build(BuildContext context) {
    return Opacity(
      opacity: learned ? 1 : 0.45,
      child: Padding(
        padding: const EdgeInsets.symmetric(vertical: 2),
        child: Row(
          children: [
            Text(
              learned ? '✓' : '○',
              style: TextStyle(
                color: learned ? AppColors.gold : AppColors.parchmentDim,
                fontWeight: FontWeight.w900,
              ),
            ),
            const SizedBox(width: 6),
            Expanded(
              child: Text(
                '${skill.tier}. ${skill.name} — ${skill.description}',
                style: TextStyle(
                  color: learned ? AppColors.gold : AppColors.parchmentDim,
                  fontSize: 12,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
