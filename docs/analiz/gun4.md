> Antigravity (Gemini 4 Neon) analiz raporu, 2026-12-13. DOĞRULANMAMIŞ ipucu; son söz kader_bekcisi.py. Örn. 7. Gün 'ölen yoldaş konuşuyor' iddiası büyük ölçüde yanlış çıktı (kayıp yoldas_X bayrağını siliyor).

Analiz [day4.json](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/day4.json) (31 sahne) ve [STORY_BIBLE.md](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md) üzerinden yapılmıştır.

## Gün özeti
Dördüncü gün, kahramanın (ve varsa yoldaşının) Hüküm Taşı'nın sildiği anıları köklerinde saklayan Fısıltı Korusu'na girmesiyle başlar. Ormanın fısıltıları her yolcuyu kaybettiği geçmişiyle ve kendi önceki döngülerinin izleriyle sınarken, Kör Ozan Elden kahramanı iki birbirini dışlayan rotadan birine yönlendirir: çatlak yüzlü kadın Mira'nın saklandığı Kök Sığınağı ya da Kül Müritleri'nin Manastır'a sürüklediği sivil tutsak konvoyu. İki rota Spor Bataklığı'nda birleşir; burada kahraman kendi zırhını taşıyan kemikleşmiş cesedini görerek bu yolculuğun yedinci döngüsü olduğunu açıkça kavrar. Ardından gece kampında yoldaşın gizli sırrı ve sadakat krizi (veya yalnız yolcu için kendi sesiyle iç hesaplaşma) yaşanır; verilen karar yoldaşı kalıcı olarak güçlendirebilir ya da gruptan koparabilir. Sabaha karşı hafıza mezarlığının koruyucusu Koru Bekçisi aşılır ve koru geride bırakılır. Gün, uçurum geçidi, Elden'in veda uyarısı ve Kül Manastırı yamacındaki mürit devriyesi pususuyla yükselerek Manastır'ın gölgesindeki dağ geçidi kampında 5. güne bağlanır. Ana gerilim, kahramanın önceki altı başarısız döngünün ağırlığı altında kimliğini, vicdanını ve yoldaşına duyduğu güveni koruyup koruyamayacağıdır.

## Olay akışı
- **Giriş ve Yol Ayrımı:** `d4_s01_fisilti_korusu` (koru fısıltıları, yoldaş tepkileri) → `d4_s02_eski_kamp_izi` (kendi el yazınla ağaçtaki uyarı ve 36'lık çember) → `d4_s03_koru_rehberi` (Kör Ozan Elden ile sohbet) → `d4_s04_hafiza_ayrimi` (**büyük rota ayrımı**).
- **Dal A — Kök Sığınağı Rotası (`rota_kok_siginagi`):**
  - `d4_s05_olu_mese` (girişte iki çift iz: Mira ve içeriden hiç çıkmamış önceki sen) → `d4_s06_miranin_esyalari` (Mira'nın adı, Siyah Kule haritası, kaçırıldıysa Taş Maske kurtarma fırsatı) → `d4_s07_miranin_suretinde` (gölgesiz Mira sanrısı sınavı) → `d4_s08_kok_gecidi` (Mira'nın kanla yazdığı Arşiv notu) → `d4_s09_kilitli_kutu` (sandık kilidi) → `d4_s10_kurbanlar_listesi` (36 kurban listesi ve Sevra'nın kız kardeşi gerçeği) → `d4_s17_spor_batagi`.
- **Dal B — Konvoy Rotası (`rota_konvoy`):**
  - `d4_s11_konvoy_izi` (zincir izleri ve gözetleme) → `d4_s12_konvoy_kampi` (Komutan Hesper, 32 tutsak, yaralı taş ustası) → `d4_s13_konvoya_baskin` (baskın/kilit/Lonca mührü/yoldaş hamlesi ya da terk etme).
  - Konvoy terk edilirse (`c13_geri_cekil`): doğrudan `d4_s17_spor_batagi`'na atlanır.
  - Müdahale edilirse: `d4_s14_zincirlerin_kirilmasi` (kurtulanlarla erzak/yardım) → `d4_s15_yasli_tas_ustasi` (Halvard'dan Mira ve Sevra bilgileri) → `d4_s16_konvoyun_son_gecesi` (Arşiv giriş haritası) → `d4_s17_spor_batagi`.
- **Birleşme ve Yoldaş Krizi:**
  - `d4_s17_spor_batagi` (kendi eski cesedinle karşılaşma ve spor geçişi) → `d4_s18_yoldas_ikilemi` (yoldaş durumuna göre 5 çıkış):
    - `d4_s19_darya_eski_birlik` (Darya'nın yaktığı köy itirafı)
    - `d4_s19b_pip_calinti` (Pip'in keseni çalarken yakalanması, hasta kardeşi Fen)
    - `d4_s19c_marn_raporu` (Marn'ın Vael'e rapor tuttuğu itirafı)
    - `d4_s19d_yalniz_gece` (yalnız yolcunun kendi sesiyle yüzleşmesi)
    - Veya `c18_nobet` ile yüzleşmeyi atlayıp doğrudan `d4_s20_kemik_kokleri`'ne geçiş.
- **Koru Çıkışı ve Manastır Yaklaşımı:**
  - `d4_s20_kemik_kokleri` (Koru Bekçisi boss karşılaşması) → `d4_s21_kokun_bedeli` (Bekçi özü ve kök hafızası) → `d4_s22_koru_biter` (koru çıkışı) → `d4_s22b_ucurum_gecidi` (çürük ip köprü / kök tırmanışı / rün sınavı) → `d4_s23_elden_veda` (Elden'in son uyarısı ve Sevra/Mira doğrulaması) → `d4_s24_manastirin_golgesi` (Kül Manastırı görünümü) → `d4_s24b_devriye_pusu` (üç mürit pususu) → `d4_s25_dag_gecidi_yolu` (soğuk ve su sınavı) → `d4_s26_gun4_sonu` (4. gün sonu → `d5_s01_kul_yamaci`).

## Büyük kararlar
1. **Koru Rota Seçimi (`d4_s04_hafiza_ayrimi`):**
   - *Seçenekler:* Kök Sığınağı'na in (`c04_kok_siginagi`) veya Mürit konvoyunu takip et (`c04_konvoy`).
   - *Bayraklar:* `rota_kok_siginagi` veya `rota_konvoy` (birbirini dışlar).
   - *Bu gün içinde sonucu:* **Evet** — oyunun orta bölümündeki 6 sahneyi (S05–S10 vs. S11–S16) tamamen değiştirir; ayrıca `d4_s17_spor_batagi`'nda farklı kestirme seçenekleri (`c17_mira_kestirmesi` / `c17_halvard_patikasi`) açar. Uzun vadede Mira/Sevra kanıtlarına, Arşiv haritasına ve halk desteğine giden yolu belirler.
2. **Taş Maske Kurtarma (`d4_s06_miranin_esyalari` — `c06_maske_kalibi`):**
   - *Seçenek:* 1. günde bulunmadıysa yatağın altındaki taştan onarılmış Taş Maske'yi almak.
   - *Bayraklar:* `kule_maskesi_bulundu`, `maske_koruda_tamamlandi`.
   - *Bu gün içinde sonucu:* **Evet** — hemen bir sonraki sahnede (`d4_s07_miranin_suretinde` `c07_maske_boz`) Mira sanrısını zarsız ve +1 Kader Jetonu ile bozmayı sağlar. İleride Huzurlu Dönüş finali koşulunu kurtarır.
3. **Mira Sanrısına Tepki (`d4_s07_miranin_suretinde`):**
   - *Seçenekler:* Maske/tılsım/rünle sanrıyı boz (`c07_maske_boz`, `c07_tilsim_boz`, `c07_run_boz`), zarla oku (`c07_sozlerini_oku`) veya Zar'ı sanrıya uzat (`c07_zari_uzat`).
   - *Bayraklar:* `sanri_asildi`, `mira_koru_notu` ya da `zar_sanriya_uzatildi` (-15 can, -1 jeton).
   - *Bu gün içinde sonucu:* **Kısmen** — anlık can/jeton değişimi yaşanır; ancak `d4_s08_kok_gecidi`'ndeki kanlı not her durumda göründüğü için bayrak etkisi daha çok 5–7. günlere taşınır.
4. **Kilitli Sandığı Açma ve Kurbanlar Listesi (`d4_s09_kilitli_kutu` + `d4_s10_kurbanlar_listesi`):**
   - *Seçenek:* Sandığı Maymuncuk (`c09_maymuncuk`), Keskin Göz (`c09_keskin_goz`) ya da zarla (`c09_kilidi_zorla`) açıp S10'da listeyi okumak (`c10_listeyi_oku`); aksi hâlde bırakmak (`c09_birak`).
   - *Bayraklar:* `kutu_acildi`, `sevra_kardes_gercegi`, `kurbanlar_listesi_okundu` (veya `kutu_birakildi`).
   - *Bu gün içinde sonucu:* **Evet** — sandık açılmazsa S10'daki liste okunamaz ve `sevra_kardes_gercegi` kaçırılır; bu da 5. günde Sevra'yı müttefik yapma yolunu doğrudan etkiler.
5. **Konvoyu Kurtarmak veya Terk Etmek (`d4_s13_konvoya_baskin`):**
   - *Seçenekler:* Baskın/kilit/Maymuncuk/Lonca Mührü/yoldaş hamlesiyle tutsakları kurtarmak veya `c13_geri_cekil` ile konvoyu kaderine bırakmak.
   - *Bayraklar:* Kurtarma bayrakları (`merhamet_6`, `konvoy_baskini_*`, `konvoya_el_koyuldu`, `darya_konvoy_kurtardi` / `pip_zincir_acti` / `marn_belge_duzenledi`) ya da terk etme bayrakları (`konvoy_birakildi`, `gaddar_secim_koru`).
   - *Bu gün içinde sonucu:* **Evet** — terk etmek S14–S16'yı (Halvard'ı ve Arşiv haritasını) tamamen atlatır. Uzun vadede `gaddar_secim_koru` 7. gündeki Huzurlu Dönüş finalini kilitler ve 6. günde Darya yüzleşmesini / halk desteğini etkiler.
6. **Yoldaş İkilemi: Affetmek, Atlamak veya Yolları Ayırmak (`d4_s18_yoldas_ikilemi` → `d4_s19` / `19b` / `19c`):**
   - *Seçenekler:* Darya'yı savunmak (`c19d_savun`) vs. yargılamak (`c19d_yargila`); Pip'e 15 altın vermek (`c19p_altin_paylas`) / sadece affetmek (`c19p_affet`) vs. kovmak (`c19p_kov`); Marn'a güvenmek (`c19m_guven`) vs. ayrılmak (`c19m_ayrilik`); ya da S18'de yüzleşmeyi atlamak (`c18_nobet`).
   - *Bayraklar:* `yoldas_bag_guclu` (+ karaktere özel güven bayrağı) veya `yoldas_kaybedildi` + **`remove_flags: ["yoldas_darya" / "yoldas_pip" / "yoldas_marn"]`**; atlanırsa `yoldas_ikilemi_atlandi`.
   - *Bu gün içinde sonucu:* **Evet** — yoldaş kaybedilirse oyunun geri kalanında (S20'deki ip kurtarışı ve S24'teki yoldaş gözlemi dâhil) kalıcı olarak gider; `yoldas_bag_guclu` kazanılırsa hemen S20'de (`c20_yoldasin_ipi`) Koru Bekçisi zar atmadan ve az hasarla aşılır.
7. **Koru Bekçisi Karşılaşması (`d4_s20_kemik_kokleri`):**
   - *Seçenekler:* Güçlü bağla yoldaşın ipine tutun (`c20_yoldasin_ipi`) ya da kılıç/gizlilik/kök okuma zar sınavına gir.
   - *Bayraklar:* `yoldas_ipten_aldi`, `bekci_yenildi`, `bekci_adi_okundu`, `bekci_atlatildi`, `bekci_agir_yara` vb.
   - *Bu gün içinde sonucu:* **Kısmen** — ağır can kaybı (-28'e kadar) veya +1 jeton anında etki eder; ancak S21 metni sonucu gözetmeden Bekçi'yi dağılmış gösterdiği için anlatısal farkı bugün sınırlıdır.
8. **Elden'le Sevra Doğrulaması (`d4_s23_elden_veda` — `c23_sevra_liste`):**
   - *Seçenek:* 1. günde `sevra_kiz_kardesi_otuz_altinci` bayrağı alınmış ve henüz `sevra_kardes_gercegi` açılmamışsa Elden'den gerçeği doğrulamak.
   - *Bayraklar:* `sevra_kardes_gercegi`, `elden_liste_dogruladi`.
   - *Bu gün içinde sonucu:* **Hayır** — sonucu 5. günde Rahibe Sevra ile yüzleşmede ve final kurgusunda görünür (aynı zamanda Konvoy'u terk eden veya Kök Sığınağı'nda kutuyu açamayan oyuncu için kritik kurtarma kapısıdır).

## Karakter durumu
- **Kör Ozan Elden (`kor_ozan_elden`):** `d4_s03`, `d4_s04`, `d4_s23` sahnelerinde görünür. Güvenilir rehberdir; ölmez ya da ihanet etmez. Su verilirse `elden_dostu` kazanılır.
- **Mira'nın Suretindeki Sanrı (`mira_sanrisi`):** `d4_s07` sahnesinde (ve metadata hatasıyla `d4_s08`'de) görünür. Gerçek Mira değil, ormanın hafıza oyunudur; Zar'ı almaya çalışır (`zar_sanriya_uzatildi`), maske/tılsım/rün/yüksek zarla bozulur (`sanri_asildi`).
- **Komutan Hesper (`murit_komutan_hesper`):** `d4_s12`, `d4_s13` sahnelerinde görünür (ayrıca `d4_s24b`'de portre olarak atanmıştır). Başrahip'in emrinden hoşlanmasa da uygular. Baskında alarm verebilir (`hesper_alarm_verdi`), geri çekilebilir (`hesper_geri_cekildi`), kritik başarıda kılıcını bırakıp emri sorgulayabilir (`hesper_suphe_duydu`) veya hiç fark etmeden atlatılabilir (`hesper_fark_etmedi`). Öldüğü belirtilmez.
- **Taş Ustası Halvard (`tas_ustasi_halvard`):** `d4_s12` (tutsak), `d4_s15`, `d4_s16` sahnelerinde görünür. `c12_yarali_tutsak` ile panzehir verilerek yarası hafifletilebilir (`konvoy_yaralisi_kurtarildi`, `merhamet_6`). Konvoy terk edilirse (`konvoy_birakildi`) müritlerin elinde kalır; kurtarılırsa Arşiv haritasını (`arsiv_haritasi_alindi`) verip batı patikasından ayrılır.
- **Konvoy Tutsakları (yaşlılar, kadınlar, çocuklar):** `d4_s11`–`d4_s14` sahnelerinde yer alır. `c13_geri_cekil` seçilirse (`konvoy_birakildi`, `gaddar_secim_koru`) Manastır'a kefaret kurbanı olarak götürülürler; kurtarılırlarsa dağılırlar.
- **Darya (`yoldas_darya`):** `d4_s01`, `d4_s03`, `d4_s13`, `d4_s17`, `d4_s18`, `d4_s19` sahnelerinde görünür. 12 yıl önce Kül Ovası'nda bir köyün yakılmasına katıldığını itiraf eder. Savunulursa bağı güçlenir (`darya_affedildi`, `yoldas_bag_guclu`); yargılanırsa gruptan ayrılır (`darya_ayrildi`, `yoldas_kaybedildi`, `yoldas_darya` silinir).
- **Pip (`yoldas_pip`):** `d4_s01`, `d4_s03`, `d4_s13`, `d4_s17`, `d4_s18`, `d4_s19b` sahnelerinde görünür. Hasta kardeşi Fen için kahramanın altın kesesini çalmaya kalkarak **ihanet girişiminde** bulunur. 15 altınla borcu kapatılırsa sarsılmaz sadakat kazanılır (`pip_guven`, `yoldas_bag_guclu`); parasız affedilirse kalır ama bağ güçlenmez (`pip_affedildi`); kovulursa ayrılır (`pip_kovuldu`, `yoldas_kaybedildi`, `yoldas_pip` silinir).
- **Marn (`yoldas_marn`):** `d4_s01`, `d4_s03`, `d4_s13`, `d4_s17`, `d4_s18`, `d4_s19c` sahnelerinde görünür. Borcunu sildirmek için Lonca Kethüdası Vael'e kahraman hakkında gizli raporlar gönderdiğini itiraf eder (**geçmiş ihanet**). Raporları yakması istenirse bağı güçlenir (`marn_guvenildi`, `yoldas_bag_guclu`); yollar ayrılırsa gider (`marn_ayrildi`, `yoldas_kaybedildi`, `yoldas_marn` silinir).
- **Koru Bekçisi (`character_id: null`, konuşmacı: `Bekçi`):** `d4_s20` sahnesinde görünür; aslında çok önceki bir 36. Yolcu'nun hatırasından/bedeninden doğduğu anlaşılır (`bekci_adi_okundu`). S21'de gövdesi dağılır.
- **Üç Kül Müridi (`d4_s24b`):** İsimsiz devriye; yüksek sosyal zarda (`c24b_soz` 34–36) içlerinden biri *"Biz de çıkmak istiyoruz"* diyerek mürit saflarındaki çatlağı belli eder (`murit_tereddut_koru`).

## Sırlar ve ipuçları
- **Cevaplanan / Netleşen Sırlar:**
  - **Fısıltı Korusu'nun doğası (`d4_s03`):** Elden, Taş'ın insanlardan sildiği her hatıranın bu ağaç köklerinde reçine gibi biriktiğini, korunun "kapanmayan bir hafıza mezarlığı" olduğunu açıklar (`elden_koru_sirri`).
  - **Çatlak yüzlü kadının kimliği ve amacı (`d4_s06`, `d4_s08`, `d4_s15`, `d4_s23`):** Adı **Mira**'dır; kahramanla aynı kandandır (`d4_s23` `c23_sevra_liste`: *"seninle aynı kandan olanın"*). Siyah Kule'ye köprüden değil Kül Manastırı'nın altındaki Kemik Arşivi'nden gidileceğini not bırakmış ve oraya inmiştir.
  - **Döngü sayısı (`d4_s02`, `d4_s15`, `d4_s17`, `d4_s19d`, `d4_s21`, `d4_s24b`):** Ağaçtaki altı çentik + bir boşluk, spor bataklığındaki altı çentikli kendi cesedin, yalnız gece sesi ve köklerin yankısı kahramanın **yedinci döngüsünde** olduğunu kesinleştirir.
  - **Sevra'nın kız kardeşi gerçeği (`d4_s10`, `d4_s15`, `d4_s23`):** Sevra'nın yedi yıl önce Kefe'den ayrılan kız kardeşi, Taş'ın kurban listesinin **yedinci** satırındadır; "kendi isteğiyle gitti" dense de zorlandığı/isteyerek gitmediği ortaya çıkar (`sevra_kardes_gercegi`).
  - **Koru Bekçisi'nin kökeni (`d4_s20`):** Köklerin üzerindeki ad okunduğunda Bekçi'nin çok önceki bir otuz altıncı yolcu olduğu anlaşılır (`bekci_adi_okundu`).
  - **Müritlerin sivil avının nedeni (`d4_s12`):** Başrahip, Taş'ın çatlağını insan kanıyla kapatmak için 36 kişilik bir kefaret kafilesi toplamaktadır (`hesper_dinlendi`).
- **Açılan Yeni Sorular ve İleriye Dönük İpuçları:**
  - ***"Biz bunu daha önce de yaptık"*** (`d4_s08`): Kahraman ve Mira önceki döngülerde tam olarak ne denedi ve neden her seferinde başarısız oldular?
  - **Kemiklerin gerçek sayısı (`d4_s08`):** Mira'nın notu *"Orada kemiklerin gerçek sayısı yazıyor"* diyerek 5. gündeki Kemik Arşivi'ne işaret eder.
  - **Kül Manastırı'ndaki çatlaklar (`d4_s12`, `d4_s13`, `d4_s24b`):** Hesper'in emri sorgulaması ve devriye müridinin *"Biz de çıkmak istiyoruz"* itirafı, Manastır içinde isyana yatkın müritler olacağının ipucudur.
  - **Zar'ın nabzı (`d4_s16`, `d4_s26`):** Kader Zarı artık uzaktaki başka birinin — Mira'nın — ritmine uyarak atmaktadır (`zar_nabiz_atiyor`).

## Süreklilik ve mantık şüpheleri
1. **Zaman akışı ve gece-gündüz çelişkisi (`d4_s12`–`d4_s16` ve genel gün uzunluğu):**
   - Konvoy rotasında `d4_s13_konvoya_baskin` gece yarısı geçiyor; `d4_s14_zincirlerin_kirilmasi` *"Sabahın ilk gri ışığı yaprakların arasından sızarken..."* diye açılıyor (sabah olmuş).
   - Buna rağmen bir sonraki sahne `d4_s15_yasli_tas_ustasi`'nda Halvard *"şafak sökmeden dağılacağız"* diyerek zamanı geceye geri sarıyor; ardından `d4_s16_konvoyun_son_gecesi` *"Sabaha kadar küçük bir ateş yakıyorsunuz... Ağaç dalları arasında ağarmaya başlayan gökyüzü..."* diyerek aynı sabahı bir kez daha söktürüyor.
   - Üstelik bundan sonra `d4_s18`–`d4_s20` arasında bir gece daha, `d4_s26`'da bir gece daha geçiyor; buna karşın `d4_s26_gun4_sonu` hâlâ *"Dördüncü gün sona erdi"* diyor. Tek bir günün içinde (rotaya göre) **2 ila 3 tam gece** yaşanıyor.
2. **Konvoy rotasında hiç öğrenilmeyen "Mira" adının aniden bilinmesi (`d4_s23_elden_veda`, `d4_s25_dag_gecidi_yolu`, `d4_s26_gun4_sonu`):**
   - "Mira" adı 4. günde yalnızca `rota_kok_siginagi` yolunda (`d4_s06`–`d4_s08`) geçer. `rota_konvoy` yolunda (`d4_s11`–`d4_s16`) ne Halvard ne de anlatıcı bu adı söyler (sadece "çatlak yüzlü kadın" denir).
   - Buna rağmen Konvoy rotasından gelen oyuncu, hiçbir `required_flags` kontrolü olmadan `d4_s23_elden_veda` (`c23_mira_son`: *"Mira hakkında bildiği son şeyi sor"*), `d4_s25_dag_gecidi_yolu` (`c25_su_bul` 34–36: *"Mira'nın bıraktığı bir su tulumu"*) ve `d4_s26_gun4_sonu` (`c26_zari_dinle`: *"tıpkı Mira'nın kalbi gibi"*) metinlerinde bu adı zaten biliyormuş gibi konuşur.
3. **`STORY_BIBLE.md` ile ve kendi içinde "36. Yolcu kim?" çelişkisi (`d4_s23_elden_veda` vs. [STORY_BIBLE.md](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md#L30-L151)):**
   - [STORY_BIBLE.md](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md#L151) Sevra kartında *"Otuz altıncı Yolcu onun kız kardeşidir"* ve [satır 1386](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md#L1386)'da *"Sevra'nın kız kardeşinin otuz altıncı Yolcu olduğunu Elden'e sor"* yazıyor.
   - Oysa [STORY_BIBLE.md satır 57](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md#L57), [satır 751](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md#L751) ve `day4.json` `d4_s23_elden_veda` (`c23_sevra_liste`) tam tersini söyler: *"Yedi yıl önce Kefe'den ayrılıp kuyuya inen o rahibe, Taş'ın otuz altısı içinde yedinci. Otuz altıncı yüz ise başka bir kadının: seninle aynı kandan olanın."*
4. **Başarısız baskının bir sonraki sahnede tam zafere dönüşmesi (`d4_s13_konvoya_baskin` → `d4_s14_zincirlerin_kirilmasi`):**
   - `c13_baskin` (1–6): *"Yere yığılıyorsun; kamp alarm veriyor."* ve `c13_gece_kilit` (1–6): *"Kaçarken sırtına bir ok saplanıyor."* — Oyuncu yenilmiş veya kaçmış olmasına rağmen doğrudan `d4_s14_zincirlerin_kirilmasi`'na geçer.
   - S14 ise *"kafile dağılmış, zincirler çamurun içinde... Yıkılan kamp ateşinin etrafında... hepsi gözlerini senin kararlı duruşuna çeviriyor"* der; S15'te Halvard *"Beni o zincirlerden çıkardın, yabancı"* diye teşekkür eder.
5. **Atlatılan veya saygıyla eğilen Koru Bekçisi'nin S21'de parçalanıp ölmesi (`d4_s20_kemik_kokleri` → `d4_s21_kokun_bedeli`):**
   - `c20_gizlice` (16–36) ile Bekçi'nin yanından fark edilmeden sızan (`bekci_atlatildi`, `bekci_goremedi`), `c20_kilicla` (7–15) ile kaçan ya da `c20_kilicla` (34–36) ile Bekçi'nin saygıyla eğildiğini gören oyuncu, `d4_s21_kokun_bedeli`'ne geçtiğinde kesin bir metinle karşılaşır: *"Koru Bekçisi'nin düğümlü beyaz gövdesi keskin bir çatırtıyla yarılarak yavaşça dağılıyor... Ayaklarının dibinde yalnızca kemik beyazı kökler..."*
6. **Gidilmeyen rotaya atıf (`d4_s19_darya_eski_birlik`):**
   - Açılış metni: *"Sporlardan ve **konvoydan** sonra bu orman ona ne söylediyse, sonunda kemerini çözmüş."* — Oyuncu `rota_kok_siginagi` seçtiyse konvoya hiç uğramadı.
7. **Kahramanın adı olmadığı kuralıyla çelişki ve zaman sıkışması (`d4_s19c_marn_raporu`):**
   - [STORY_BIBLE.md §1](file:///private/tmp/claude-501/-Users-subasicesur58gmail-com/ddcb037e-3805-4312-b42b-a80cf1571812/scratchpad/lof/g4/STORY_BIBLE.md#L12-L14) *"Kahramanın adı yok"* ve *"Kaçınılacak Öğeler: ... kahramana isim vermek"* der. Buna rağmen `c19m_defteri_sor` yanıtında Marn *"Her satırda **kendi adın** geçiyor"* der.
   - Ayrıca 3. günde tanışılıp yoldaş seçilen Marn için anlatıcı *"haftalardır sırtında taşıdığı bir yük"* ve Marn *"Her akşam iki satır: kaçıncı günde nerede olduğun"* der; oysa kahramanla yalnızca bir gündür birliktedir.
8. **Pip'in şehirdeki kardeşine para ulaştırma mantıksızlığı (`d4_s19b_pip_calinti`):**
   - Pip, bir gün önce yanan ve terk edilen Kervan Kavşağı'ndaki kardeşi için *"on beş altın etmezse sabaha çıkmaz"* der. `c19p_altin_paylas` ile 15 altını alınca parayı gömleğine diker ama şehre dönmek yerine korunun derinliklerinden Kule'ye yürümeye devam eder; ayrıca `c19p_borcu_sor`'da *"Ama **bu şehirde** çocuk çalışmasının fiyatı yok"* diyerek hâlâ şehirdeymiş gibi konuşur.
   - Ek olarak `d4_s18_yoldas_ikilemi` (`c18_pip`) yanıtında Pip keseyle yakalanıp gözlerini kaçırdıktan hemen sonra `d4_s19b_pip_calinti` girişi aynı yakalama anını sıfırdan tekrar anlatır.
9. **Sahip olunmayan eşya ve henüz görülmemiş yer varsayımları:**
   - **Zırh:** `d4_s17_spor_batagi` (*"göğsündeki altı derin çentik, kendi zırhındaki çentiklerle birebir aynı"*) ve `c17_darya_ceset` (*"Bu zırhın kesikleri... Seninle aynı boyda"*) kahramanın zorunlu olarak altı çentikli bir zırh giydiğini varsayar; oyuncunun zırhı olmayabilir.
   - **Kılıç:** `d4_s13` (`c13_baskin`), `d4_s20` (`c20_kilicla`) ve `d4_s24b` (`c24b_dovus`) hiçbir `required_items` koşulu olmadan *"Kılıcını çek"*, *"Kılıcın..."* der.
   - **Tespih:** `d4_s24b_devriye_pusu` (`c24b_soz` 16–25) *"Mürit tespihini kontrol edip yol veriyor"* der ama `tespih_parcasi_alindi` koşulu aranmaz.
   - **Henüz görülmemiş kule duvarı yüzleri:** `d4_s06_miranin_esyalari` (`c06_maske_kalibi`) *"çizgileri tıpkı kulenin duvarındaki yüzler gibi"* der; oysa 1. gün Gözcü Kulesi'nde duvarlarda yüzler değil 35 ad vardı, 35 taş yüz ancak 7. gün Siyah Kule'de (`d7_s01`) görülür.
   - **Yanmış külden çıkan et ve diyalogsuz tılsım:** `d4_s02_eski_kamp_izi` (`c02_kulu_karistir`) `grant_items: ["kurutulmus_et"]` verirken yanıt metni *"her şeyi yakıp... dibinde yanmış bir bez şeridi ve kırık bir kemik parçası"* der, etten hiç bahsetmez. Benzer şekilde `d4_s09_kilitli_kutu` (`c09_maymuncuk`) `grant_items: ["fisilti_tilsimi"]` verir ama yanıt metninde sadece kâğıt tomarından söz eder (ve `fisilti_tilsimi_alindi` bayrağını set etmez).
10. **Hatalı `character_id` / `background_id` ve sayı tutarsızlıkları:**
    - `d4_s08_kok_gecidi`: Sanrı S07'de dağıldığı ve sahnede olmadığı hâlde `character_id: "mira_sanrisi"` kalmış.
    - `d4_s24b_devriye_pusu`: Üç isimsiz müritle geçen sahnede `character_id: "murit_komutan_hesper"` atanmış (Hesper sahnede yok ve konuşmuyor).
    - `d4_s16_konvoyun_son_gecesi`: Halvard konuşmasına rağmen `character_id: null`.
    - `d4_s23_elden_veda`: Orman dışındaki yamaç eteğinde ve düz bir kayada geçmesine rağmen `background_id: "koru_rehber_kulubesi"` (orman içi kulübe) kullanılmış.
    - `d4_s11` vs. `d4_s12`: `c11_gozetle` *"Arabalarda en az on beş kişi"* derken `d4_s12`'de Hesper tutsaklara bakıp *"Otuz iki isim"* der.
    - `d4_s10_kurbanlar_listesi`: Açılışta *"'İlk kurbanlar. Taş'ın ilk otuz altısı'"* yazarken `c10_listeyi_oku` *"Taş'ın son yüzyıldaki kurbanları. Yedinci satırda... yedi yıl önce Kefe'den ayrılıp..."* diyerek hem kronolojiyi hem de "ilk 36" tanımını bulanıklaştırır.
    - `d4_s02` vs. `d4_s17`: `d4_s02`'de *"önceki sen"* kamp ateşini **saatler önce** yakıp hâlâ ılık bırakmış, `d4_s05`'te ıslak çamurdan mağaraya girip hiç çıkmamış; fakat `d4_s17`'de önceki senin cesedi spor bataklığında **kemikleşmiş** durumdadır (zaman bükülmesi açıkça kurulmadığı için fiziksel çelişki gibi durur).
    - Küçük teknik pürüzler: `d4_s14_zincirlerin_kirilmasi` `c14_yarali_sar` seçeneği `stay_in_scene: true` ve `thirst: -3` içerip `forbidden_flags` taşımadığı için tekrar tekrar basılıp susuzluğu tüketebilir; `d4_s26_gun4_sonu` `c26_dinlen` seçeneğinde `response_dialogue` eksiktir.

## Tempo ve duygu
- **Güçlü olduğu yerler:**
  - **Açılış gizemi (`d4_s01`–`d4_s03`):** Korunun her yolcuya kaybettiği kişinin sesiyle fısıldaması, yoldaşların kendi travmalarına verdiği kısa kuru tepkiler ve Elden'in *"mezar kapanır, bu orman kapanmaz"* cümlesi atmosferi çok güçlü kurar.
  - **Psikolojik zirve (`d4_s06`–`d4_s07` ve `d4_s17`):** Mira'nın gölgesiz sanrısıyla karşılaşma ve Spor Bataklığı'nda altı çentikli kendi kemikleşmiş cesedini görmek günün en yüksek ürperti ve merak anlarıdır.
  - **Duygusal ağırlık (`d4_s18`–`d4_s19d`):** Yoldaşların kirli geçmişleriyle/ihanetleriyle yüzleşme (özellikle Darya'nın yakılan köy itirafı ve yalnız yolcunun kendi sesiyle konuşması) karakter bağını gerçekten sınayan güçlü dramatik duraklardır.
  - **Tansiyon (`d4_s12`–`d4_s13`, `d4_s20`, `d4_s24b`):** Konvoy baskını, Koru Bekçisi ve yamaçtaki mürit pususu risk duygusunu yüksek tutar.
- **Düzleştiği yerler:**
  - Koru Bekçisi'nden (`d4_s20`) gün sonuna (`d4_s26`) kadar olan son bölümde yedi sahne boyunca tempo sık sık "tampon sahne → tekil zar engeli → tekrar tampon sahne" ritmine düşer (`S21 → S22 → S22b → S23 → S24 → S24b → S25 → S26`). Özellikle `d4_s22b` ve `d4_s24b` sonradan eklenmiş hissiyatı vererek Koru'dan çıkışın duygusal kapanışını uzatır ve dağınıklaştırır; ayrıca yoldaşların S19'dan sonra S24'teki isimsiz *"yanında yürüyen gölge"* cümlesi dışında tamamen sessizleşmesi duygusal sürekliliği soğutur.
- **En zayıf 3 sahne:**
  1. **`d4_s25_dag_gecidi_yolu` (Dağ Geçidi Yolu):** Devriye pususu ile gün sonu kampı arasında sıkışmış salt hayatta kalma dolgu sahnesi (kar erit / yırtık battaniye al / yürü). Ne hikâyeyi ilerletir ne de duygu ekler; S26'ya giden ivmeyi gereksizce keser.
  2. **`d4_s16_konvoyun_son_gecesi` (Konvoyun Son Gecesi):** Tutsakların kurtuluşu S14'te, Halvard'ın kritik açıklamaları S15'te zaten tamamlanmıştır. Bu sahnede oyuncuya yalnızca "haritayı al" ve kozmetik "ateşin başında otur" seçeneği kalır; dramatik gerilimsiz bir geçiş olmasının yanında gece-sabah zaman tutarsızlığını da büyütür.
  3. **`d4_s22_koru_biter` (Koru Biter):** Koru Bekçisi ve kök özü sahnesinden hemen sonra yalnızca "geri bak / dereden su doldur / ilerle" sunan çatışmasız bir tampon sahnedir; hemen arkasından `d4_s22b_ucurum_gecidi` ve `d4_s23_elden_veda` geldiği için son perdenin temposunu gereksiz yere uzatır.
