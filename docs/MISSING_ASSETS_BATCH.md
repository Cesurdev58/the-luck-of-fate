# Eksik Görseller — Parti Planı

> Üreten: `python3 scripts/gen_missing_batches.py` · Kaynak: `assets/data/day1..7.json` ile `assets/images/` karşılaştırması.

**Toplam eksik: 153 görsel** (117 arka plan 16:9, 36 portre 1:1) · **13 parti** (her parti 10–12 görsel).

## Kurallar

- Her görseli listelenen **tam dosya yoluna** kaydet; arka planlar 16:9 (ör. 1920×1080), portreler 1:1 (ör. 1024×1024), PNG.
- Her promptta zaten **sabit stil bloğu** ve **yazı/metin/çerçeve yok** kuralı ekli; promptu değiştirmeden yapıştır.
- Karakter görünümü tutarlılığı için `docs/ASSET_PROMPTS.md` içindeki **Karakter Tutarlılık Kartı**'na bak (Darya, Pip, Marn, Sevra, Vesk, Vael, Mira).
- Parti tamamlanınca satırdaki kutuyu işaretle ve `flutter test` çalıştır; eksik görselde oyun çökmez (görsel katmanı `errorBuilder` ile boş bırakılır).

## Özet

| Parti | Görsel | Kapsam |
| :-- | :-: | :-- |
| PARTİ 1 | 12 | 1. Günün eksik görselleri |
| PARTİ 2 | 12 | Ana karakter portreleri + 2–7. günde en sık tekrar eden 6 arka plan |
| PARTİ 3 | 12 | Kalan 2. gün arka planları ve yan karakter portreleri |
| PARTİ 4 | 12 | Kalan 2. gün arka planları ve yan karakter portreleri |
| PARTİ 5 | 12 | Kalan 2–3. gün arka planları ve yan karakter portreleri |
| PARTİ 6 | 12 | Kalan 3. gün arka planları ve yan karakter portreleri |
| PARTİ 7 | 12 | Kalan 3–4. gün arka planları ve yan karakter portreleri |
| PARTİ 8 | 12 | Kalan 4. gün arka planları ve yan karakter portreleri |
| PARTİ 9 | 12 | Kalan 4–5. gün arka planları ve yan karakter portreleri |
| PARTİ 10 | 12 | Kalan 5. gün arka planları ve yan karakter portreleri |
| PARTİ 11 | 11 | Kalan 5–6. gün arka planları ve yan karakter portreleri |
| PARTİ 12 | 11 | Kalan 6. gün arka planları ve yan karakter portreleri |
| PARTİ 13 | 11 | Kalan 6–7. gün arka planları ve yan karakter portreleri |

---

## PARTİ 1 — 1. Günün eksik görselleri (12 görsel: 5 arka plan + 7 portre)

- [ ] **1. Caravan Wreck** (Gün 1) — `assets/images/backgrounds/kervan_enkazi.png` · 16:9
```
Overturned burnt wagons on an ash plain, carved warning text 'wait for those who come out of the mist' scratched into charred wood (render as illegible scratches), a plundered supply crate, scattered coins. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Ash Plain at Night** (Gün 1) — `assets/images/backgrounds/kul_ovasi_gece.png` · 16:9
```
The ash plain under a starless night sky, faint cold moonlight on grey dunes, dead trees silhouettes, drifting ash, deep blues and blacks, a distant faint orange glow on the horizon. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Sister Sevra's Campfire** (Gün 1) — `assets/images/backgrounds/kamp_atesi.png` · 16:9
```
A lone campfire in the dark ash plain, orange flames, ash and bone dust in the air, an overturned wagon silhouette, a stewpot over the fire, a hooded figure seen only as a silhouette. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Edge of the Misty Swamp** (Gün 1) — `assets/images/backgrounds/sisli_bataklik_siniri.png` · 16:9
```
Edge of a foggy bogland, rotting reeds, black still water, old stone marker on a muddy path, a faint blue lantern glow, a clear spring, grey-blue mist. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Abandoned Watchtower** (Gün 1) — `assets/images/backgrounds/terk_edilmis_gozcu_kulesi.png` · 16:9
```
Mossy ruined watchtower like a rotten tooth, spiral stairs visible through broken walls, bone-white scratched names carved on stone, dim grey light at the top, swamp fog around the base. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Tilda — poor village girl** (Gün 1) — `assets/images/portraits/cocuk_tilda.png` · 1:1
```
Thin young peasant girl about ten, muddy ragged dress, oversized haunted eyes beyond her years, dirty cheeks, hopeful yet wary expression. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **7. Borga — innkeeper** (Gün 1) — `assets/images/portraits/hanci_borga.png` · 1:1
```
Broad-shouldered stout woman innkeeper, forearms blackened like charcoal, sharp watchful eyes, sardonic low-lipped expression, soot-smudged apron, warm hearth light on one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **8. Elder Hald — blind elder** (Gün 1) — `assets/images/portraits/yasli_hald.png` · 1:1
```
Very old man, milky-white blind eyes, deep wrinkles, wispy white hair, robe fastened with bone buttons, gentle riddling expression, herb-steam haze. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **9. Oss — gravedigger** (Gün 1) — `assets/images/portraits/mezarci_oss.png` · 1:1
```
Gaunt gravedigger, missing teeth, bone-white hair, weathered grey skin, holding a shovel over his shoulder, dry mocking smirk, grave-soil on his clothes. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **10. Garrik — feverish farmer** (Gün 1) — `assets/images/portraits/ciftci_garrik.png` · 1:1
```
Farmer with flushed fevered face, cracked lips, bound hands at the frame's edge, desperate pleading eyes, sweat-soaked hair, torn linen shirt, red torchlight on face. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **11. Captain Varn — border guard captain** (Gün 1) — `assets/images/portraits/muhafiz_kaptan_varn.png` · 1:1
```
Stern guard captain, fur mantle over shoulders, sharp piercing gaze, scarred jaw, dented steel gorget, cold commanding expression, faint grey light on one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **12. Sister Sevra — Shroud Sister** (Gün 1) — `assets/images/portraits/rahibe_sevra.png` · 1:1
```
Woman in her thirties, half-shaved head, a balance-scale sign drawn on her forehead in ash and bone dust, a rosary of bone chips in her hand, hooded dark robe, dry calculating gaze, campfire glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

## PARTİ 2 — Ana karakter portreleri + 2–7. günde en sık tekrar eden 6 arka plan (12 görsel: 6 arka plan + 6 portre)

- [ ] **1. Darya** (Gün 3) — `assets/images/portraits/yoldas_darya.png` · 1:1
```
Tall mercenary woman with a scar on her chin, red mercenary sash across her forehead, a sharpened knife, weary calm expression. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **2. Pip** (Gün 3) — `assets/images/portraits/yoldas_pip.png` · 1:1
```
Small quick pickpocket child in a torn vest, wide mischievous grin, one eyebrow raised, dirty cheeks, alley-lantern light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **3. Marn** (Gün 3) — `assets/images/portraits/yoldas_marn.png` · 1:1
```
Bespectacled bookkeeper with a torn jacket, ink-stained fingers, tired intelligent eyes, a small ledger in hand, gambling-hall lamplight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **4. Vesk** (Gün 2) — `assets/images/portraits/murit_vesk.png` · 1:1
```
Hooded envoy in ash-grey cloak, face painted with ash, a balance-scale chain at his neck, white bone gloves, soft persuasive gaze. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **5. Lonca Kethüdası Vael** (Gün 3) — `assets/images/portraits/lonca_kethudasi_vael.png` · 1:1
```
Heavy-set guild master in a gold-trimmed kaftan, rings made of weighing-scale weights on his fingers, soft menacing smile, red carpet and gold light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **6. Mira** (Gün 6) — `assets/images/portraits/mira.png` · 1:1
```
Woman in her early thirties with a pale cracked line running down her left cheek from temple to jaw, tired intelligent eyes, short dark hair roughly cut, patched travelling cloak, wounded but unbroken; the same face as the protagonist, a mirror image, warm candlelight from one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **7. Hüküm Salonu** (Gün 7) — `assets/images/backgrounds/hukum_salonu.png` · 16:9
```
A vast open-domed chamber at the tower summit with a giant rotating obsidian sphere at its centre, thirty-five of its faces glowing pale gold and the thirty-sixth a shattered black void, hundreds of shadows on the walls, awe and dread. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Zirve Öncesi Sahanlık** (Gün 7) — `assets/images/backgrounds/kule_zirve_oncesi.png` · 16:9
```
The last landing before the summit: a towering stone guardian two storeys high with closed eyes blocking the stair, cracked flagstones, cold air from above, tense stand-off. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Konvoy Kampı** (Gün 4) — `assets/images/backgrounds/koru_konvoy_kampi.png` · 16:9
```
A ring of trees holding a night camp: two covered prison wagons in the centre, shackled captives huddled in silhouette, ash-grey hooded guards with torches posted around, heavy shadow, smoke haze. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Koru Kamp Gecesi** (Gün 4) — `assets/images/backgrounds/koru_kamp_gecesi.png` · 16:9
```
A small night clearing with a modest campfire, trees leaning in, soft orange firelight on roots and leaves, deep blue-black shadow, an intimate tired mood, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Kule Avlusu** (Gün 6) — `assets/images/backgrounds/kule_avlusu.png` · 16:9
```
The tower courtyard: wide grey flagstones, a broken fountain in the middle, towering black walls on every side, a lone figure standing by the fountain (silhouette), pale shadowless light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Sevra'nın Odası** (Gün 5) — `assets/images/backgrounds/sevra_odasi.png` · 16:9
```
A bare monastic cell with one bed, a single candle, a small child-sized bone rosary hanging on the wall, a stair going down in the corner, stark ascetic mood, warm candle against deep shadow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 3 — Kalan 2. gün arka planları ve yan karakter portreleri (12 görsel: 12 arka plan + 0 portre)

- [ ] **1. Zehirli Su Yolları** (Gün 2) — `assets/images/backgrounds/batak_tahta_yol.png` · 16:9
```
Rotting wooden boardwalk over oily green-grey poisoned water, dead fish and yellow-green foam on the surface, a weathered warning sign reading do-not-drink (illegible scrawl), thick fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Karantina İşaret Taşları** (Gün 2) — `assets/images/backgrounds/karantina_isaret_taslari.png` · 16:9
```
Whitewashed quarantine boundary stones each marked with a faded red closed-eye sign, burnt hut skeletons with doors nailed shut from outside, a sack tied to a stone, grey fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Kayıkçı İskelesi** (Gün 2) — `assets/images/backgrounds/kayikci_iskelesi.png` · 16:9
```
Decayed wooden pier jutting into black water, a smuggler boat with stacked sealed crates, a lantern hanging from a pole, thin mist, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Karşı Kıyı Kampı** (Gün 2) — `assets/images/backgrounds/karsi_kiyi_kampi.png` · 16:9
```
Famine refugee camp on a swamp shore, ash-darkened tents, a large bubbling cauldron over a smoky fire, silhouettes of huddled families, grey sky. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Rehber Yuna'nın Kulübesi** (Gün 2) — `assets/images/backgrounds/batak_rehber_kulubesi.png` · 16:9
```
Small hut on stilts above swamp water, frog bones chiming under the roof, a hanging lantern at the door, reeds and fog around. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Karantina Barikatı** (Gün 2) — `assets/images/backgrounds/karantina_barikati.png` · 16:9
```
Wooden boardwalk blocked by a sharp-staked barricade, three sentries in fur cloaks holding torches, plague-warning banners, murky fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Çürük Sazlıklar** (Gün 2) — `assets/images/backgrounds/curuk_sazlik.png` · 16:9
```
Half-sunken rotten walkway through tall dead reeds, sickly yellow poison mist, a corpse tangled in the reeds clutching a sack (shown only as a shape). Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Kara Su Kanalı** (Gün 2) — `assets/images/backgrounds/kara_su_kanali.png` · 16:9
```
Wide black canal where a collapsed bridge ends, a moored rowboat, far bank barely visible in fog, faint ripples suggesting something beneath. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Kıtlık Pazarı** (Gün 2) — `assets/images/backgrounds/kitlik_pazari.png` · 16:9
```
Derelict barge turned into a market, half a dozen shabby stalls with sacks of food, hanging lanterns, grim merchants in shadow, famine-era mood. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Veba Evi** (Gün 2) — `assets/images/backgrounds/veba_evi.png` · 16:9
```
Long plague house with a door marked in red lime, rows of tally notches on the wall, a veiled sister ladling soup into wooden bowls, cold grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Avcı Kulübesi (gece)** (Gün 2) — `assets/images/backgrounds/batak_gece_kulubesi.png` · 16:9
```
Crooked-roofed hunter hut on stilts at night, damp cold hearth, black swamp water gulping outside, single dim candle, deep blues and umber. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Karantina Kapısı Yolu** (Gün 2) — `assets/images/backgrounds/karantina_kapisi_yolu.png` · 16:9
```
Stone road lined by wooden scaffolds with rows of skulls on poles, distant quarantine gate with watch fires in the fog, endless queue silhouettes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 4 — Kalan 2. gün arka planları ve yan karakter portreleri (12 görsel: 11 arka plan + 1 portre)

- [ ] **1. Karantina Kapısı** (Gün 2) — `assets/images/backgrounds/karantina_kapisi.png` · 16:9
```
Massive black stone gate with two towers and an iron-toothed portcullis, bone-carved word above the arch (illegible), a long snaking queue, sentry torches. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Kapı Ardı Avlusu** (Gün 2) — `assets/images/backgrounds/kapi_ardi_avlusu.png` · 16:9
```
Spiked-stone waiting courtyard behind the quarantine gate, a dry fountain surrounded by huddled travelers, chalk queue numbers on the walls, an infirmary stall in the corner. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Derin Bataklık** (Gün 2) — `assets/images/backgrounds/derin_bataklik.png` · 16:9
```
Deep swamp tunnel of reeds taller than a man, oily flat water, swarms of insects, far-off sunken bell tower faintly visible, claustrophobic. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Batık Şapel Girişi** (Gün 2) — `assets/images/backgrounds/batik_sapel_girisi.png` · 16:9
```
Half-submerged chapel with a leaning bell tower, mossy stone steps descending into the water, blind dark windows, an old woman gutting fish on the stairs (small, silhouette). Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Batık Şapel'in Nefi** (Gün 2) — `assets/images/backgrounds/batik_sapel_ici.png` · 16:9
```
Flooded chapel nave waist-deep in water, floating pews and upside-down crosses, an altar with thirty-six candle sockets, bone-dust writing on the walls, floating candle wax glow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Şapel Mahzeni** (Gün 2) — `assets/images/backgrounds/sapel_mahzeni.png` · 16:9
```
Dry stone crypt beneath a chapel, shelves of bottles with rolled scrolls, a stone table with a thick cracked ledger bearing a scale emblem, cold lantern light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Şapel Çatı Odası** (Gün 2) — `assets/images/backgrounds/sapel_cati_odasi.png` · 16:9
```
Attic room in a ruined chapel, crooked beam, mossy bed, glowing coal pan, window showing three grey lights approaching across dark water. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Kül Müritleri'nin Pusu Yeri** (Gün 2) — `assets/images/backgrounds/kul_muridi_pusu.png` · 16:9
```
Chapel doorway at dawn, three ash-grey hooded figures with white bone gloves seemingly standing on the water, a scale chain on the central figure, bone-tipped spears, cold mist. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Kervan Yolu Çıkışı** (Gün 2) — `assets/images/backgrounds/kervan_yolu_cikisi.png` · 16:9
```
End of the swamp meeting a hard dry grey caravan road, three wagons with a canvas awning and a campfire, distant thin line of city walls. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Kervan Kavşağı Yolu** (Gün 2) — `assets/images/backgrounds/kervan_kavsagi_yolu.png` · 16:9
```
Wide trampled caravan road crowded with merchants, carts, cold children at fires, an old well on the roadside, a huge city wall shadow ahead. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Kervan Kavşağı Surları** (Gün 2) — `assets/images/backgrounds/kervan_kavsagi_surlari.png` · 16:9
```
Immense black city walls with grey banners on each tower and an enormous gate, crowds of merchants and refugees queuing, a wanted notice nailed beside the gate, a lone figure standing atop the wall. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Kayıkçı Dorn** (Gün 2) — `assets/images/portraits/kayikci_dorn.png` · 1:1
```
Smuggler boatman with a copper ring in one ear, a hooked boat pole, tobacco-stained beard, wet leather apron, wry guarded smile. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

## PARTİ 5 — Kalan 2–3. gün arka planları ve yan karakter portreleri (12 görsel: 7 arka plan + 5 portre)

- [ ] **1. Rehber Yuna** (Gün 2) — `assets/images/portraits/rehber_yuna.png` · 1:1
```
Young woman swamp guide with short cropped hair, muddy boots, a charm of frog bones at her neck, measured steady gaze. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **2. Muhafız Pell** (Gün 2) — `assets/images/portraits/muhafiz_pell.png` · 1:1
```
Weary quarantine guard with a cloth mask over his mouth, tired irritated eyes, damp fur mantle, sense of heavy duty. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **3. Yargıç Orwen** (Gün 2) — `assets/images/portraits/yargic_orwen.png` · 1:1
```
Thin gaunt judge in a red fur robe, wooden gavel in hand, a brass scale beside him, cold sharp bone-structured face. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **4. Bekçi İlse** (Gün 2) — `assets/images/portraits/bekci_ilse.png` · 1:1
```
Elderly keeper woman in a wet fur wrap, fish-scale flecked hands, bird-thin bones, a kind yet menacing smile. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **5. Kervancı Sabe** (Gün 2) — `assets/images/portraits/kervanci_sabe.png` · 1:1
```
Caravan trader woman with a hat pulled low over her eyes, a friendly thief-like grin, dusty mantle. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **6. Kervan Kavşağı (kapı içi)** (Gün 3) — `assets/images/backgrounds/kervan_kavsagi_kapi_ici.png` · 16:9
```
Crowded medieval merchant-city entrance just inside a massive dark gate, banners of guilds, wanted notices pasted on every wall, steaming food stalls, golden lantern light against a grey sky. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Arananlar Duvarı** (Gün 3) — `assets/images/backgrounds/ilan_duvari.png` · 16:9
```
Long stone wall covered in layered wanted posters with a red-ink notice at the top, two stern sentries inspecting palms, a small stall hanging hooded cloaks, grim street light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Altın Meydan** (Gün 3) — `assets/images/backgrounds/altin_meydan.png` · 16:9
```
Busy medieval market square with a tall bronze weighing tower in the center, guild banners, steaming cauldron stalls, crowds of merchants, warm gold light through smoke. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Bilgi Simsarı'nın Odası** (Gün 3) — `assets/images/backgrounds/bilgi_simsari_odasi.png` · 16:9
```
Narrow cluttered room above a candle shop, twelve small bells hanging at the door, a desk piled with ledgers, golden spectacles on the desk, warm candlelight, secrets and paper. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Altın Kadeh Hanı** (Gün 3) — `assets/images/backgrounds/altin_kadeh_hani.png` · 16:9
```
Warm opulent tavern interior with hundreds of small brass goblets hanging from the ceiling, long wooden bar, a roaring hearth, a hooded man alone in the shadows. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Tılsım Çarşısı** (Gün 3) — `assets/images/backgrounds/tilsim_carsisi.png` · 16:9
```
Narrow alley bazaar of talisman and blade sellers, bone charms and claw necklaces hung on walls, curved daggers, silver price cards, sparks from a forge, orange-grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Yeraltı Kapısı** (Gün 3) — `assets/images/backgrounds/yeralti_kapisi.png` · 16:9
```
A door covered with fishing nets in a tight alley, a scale-and-die mark carved above it, a tall mercenary woman on a high stool sharpening a knife (silhouette), dim lantern. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 6 — Kalan 3. gün arka planları ve yan karakter portreleri (12 görsel: 12 arka plan + 0 portre)

- [ ] **1. Kader Masası Salonu** (Gün 3) — `assets/images/backgrounds/kader_masasi_salonu.png` · 16:9
```
Vast underground gambling hall lit by hundreds of oil lamps, smoky haze, many dice tables, at the center a heavy black stone table with a giant thirty-six-sided die, crowds around it. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Kumar Sonrası Sokak** (Gün 3) — `assets/images/backgrounds/kumar_sonrasi_sokak.png` · 16:9
```
Night city alley after midnight, scattered lanterns, wet cobblestones, a fresh ash-grey scale mark drawn on a wall, a grey hooded silhouette vanishing around the corner. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Han Avlusu** (Gün 3) — `assets/images/backgrounds/han_avlusu.png` · 16:9
```
Small tavern courtyard at night with a single hanging lantern, three shadowed figures waiting in different corners (silhouettes), grey cold air, cobblestones. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Lonca Salonu** (Gün 3) — `assets/images/backgrounds/lonca_salonu.png` · 16:9
```
Grand merchant guild hall with a high ceiling, red carpets, gold stamps of every city on the walls, a huge armchair at the far end, a large painting of a hooded figure on the wall. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Lonca Ambarı** (Gün 3) — `assets/images/backgrounds/lonca_ambari.png` · 16:9
```
Dark guild warehouse stacked with crates of flour, salt and dried meat, dust in a shaft of moonlight, an ash-grey scale mark chalked beneath a crate, two guards outside the door. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Lonca Mahzeni Yolu** (Gün 3) — `assets/images/backgrounds/lonca_mahzeni_yolu.png` · 16:9
```
Damp stone staircase descending into the dark, bone-white handrails, guild marks on the walls shrinking as they go down, a faint cold light at the bottom, dripping water. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Lonca Mahzeni** (Gün 3) — `assets/images/backgrounds/lonca_mahzeni.png` · 16:9
```
Vast circular vaulted guild cellar, iron strongboxes and grain sacks, a towering bone-carved door in the center (illegible lettering), two motionless guards, cold lantern light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Gizli Arşiv** (Gün 3) — `assets/images/backgrounds/gizli_arsiv.png` · 16:9
```
Endless corridors of towering shelves with leather-bound ledgers and bone boxes holding scrolls, warm oil-lamp glow, a thin old archivist sitting far in the aisle (silhouette), dust motes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Zar Sahipleri Odası** (Gün 3) — `assets/images/backgrounds/zar_sahipleri_odasi.png` · 16:9
```
Small vaulted records room, a single table piled with thin dossiers, the wall studded with thirty-five nails each holding a small bone die fragment, cold candlelight. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Mahzen Koridoru** (Gün 3) — `assets/images/backgrounds/mahzen_koridoru.png` · 16:9
```
Stone corridor with floor plates collapsing, iron spikes descending from the ceiling, lamps going out one by one, two guards at the far stairs (silhouettes), tense darkness. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Vael'in Gizli Odası** (Gün 3) — `assets/images/backgrounds/vael_gizli_odasi.png` · 16:9
```
Opulent secret room with red candles, dark velvet curtains, a golden scale on a table with a bowl of grapes, a window showing smoke rising over the burning city. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Yanan Lonca Salonu** (Gün 3) — `assets/images/backgrounds/yanan_lonca_salonu.png` · 16:9
```
Grand guild hall in flames, burning red carpets, ash-grey hooded raiders pouring through a broken door, thick smoke and embers, a central figure with a scale chain. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 7 — Kalan 3–4. gün arka planları ve yan karakter portreleri (12 görsel: 7 arka plan + 5 portre)

- [ ] **1. Yanan Sokaklar** (Gün 3) — `assets/images/backgrounds/yanan_sokaklar.png` · 16:9
```
Medieval city streets on fire at night, overturned merchant carts, red scale marks drawn on doors, a small fountain still running beside a collapsed wagon, ash and embers. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Kanalizasyon Girişi** (Gün 3) — `assets/images/backgrounds/kanalizasyon_girisi.png` · 16:9
```
Under an old stone bridge an iron-barred sewer mouth, smuggler marks scratched on the walls, a broad-shouldered man with a pack sitting by the grate (silhouette), distant orange fire glow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Gizli Tünel** (Gün 3) — `assets/images/backgrounds/gizli_tunel.png` · 16:9
```
Narrow wet smuggler tunnel with candle niches carved into the walls, rotting wooden stools, a small stall in a corner, dust falling from the ceiling, dim orange light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Tünelin Kuru Odası** (Gün 3) — `assets/images/backgrounds/tunelin_kuru_odasi.png` · 16:9
```
Dry high-ceilinged stone room inside a tunnel, cushions on the floor, a glowing coal pan, tally marks scrawled on the wall in chalk, warm firelight against cold stone. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Orman Sınırı Yolu** (Gün 3) — `assets/images/backgrounds/orman_siniri_yolu.png` · 16:9
```
Hilltop at dawn looking onto a vast wall of impossibly tall black-barked trees with intertwined branches, a lone cabin and herb stall in front, pale grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Fısıltı Korusu'nun Sınırı** (Gün 3) — `assets/images/backgrounds/fisilti_korusu_siniri.png` · 16:9
```
Edge of an enormous dark forest, thirty-six bone-white stakes in a line at the treeline, thirty-five topped with small bone dice, the last one blank and fresh with letters carving themselves, ominous whispering mist. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Bilgi Simsarı Orlu** (Gün 3) — `assets/images/portraits/bilgi_simsari_orlu.png` · 1:1
```
Older-looking woman information broker with golden rimmed spectacles, a ledger in her hands, sharp calculating expression, candlelight from the side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **8. Zehra** (Gün 3) — `assets/images/portraits/tilsim_tuccari_zehra.png` · 1:1
```
Woman talisman merchant with bandaged forearms, bone charms hanging around her, silver price cards, calm honest stare, forge glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **9. Arşivci Lenor** (Gün 3) — `assets/images/portraits/arsivci_lenor.png` · 1:1
```
Gaunt elderly archivist, paper-pale skin, ink-blackened fingertips, a magnifying glass in hand, bony focused stare, oil-lamp light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **10. Tünel Kaçakçısı Bram** (Gün 3) — `assets/images/portraits/tunel_kacakcisi_bram.png` · 1:1
```
Broad-shouldered smuggler with a heavy pack, scarred hands, a copper-ringed wristband, stubborn flat expression, dim tunnel candlelight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **11. Ot Toplayıcı Ysolde** (Gün 3) — `assets/images/portraits/ot_toplayici_ysolde.png` · 1:1
```
Young herbalist woman with leaf-green eyes and bark-like braided hair, earthy hands holding dried herbs, calm knowing gaze, pale dawn light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **12. Fısıldayan Ağaçlar** (Gün 4) — `assets/images/backgrounds/fisilti_korusu_ici.png` · 16:9
```
Interior of an immense black-barked forest, canopy interlocked overhead so only thin green fog-light reaches the ground, mossy roots like knuckles, faint ghostly mouths of mist between trunks, a narrow trodden path. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 8 — Kalan 4. gün arka planları ve yan karakter portreleri (12 görsel: 12 arka plan + 0 portre)

- [ ] **1. Sönmüş Kamp** (Gün 4) — `assets/images/backgrounds/koru_eski_kamp.png` · 16:9
```
A small forest campsite with a fire gone cold but still faintly smouldering, a blackened pot in the ash, a leather water skin dripping, a big oak trunk with a deep circle of knife cuts carved into the bark (no readable writing), green gloom. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Elden'in Sığınağı** (Gün 4) — `assets/images/backgrounds/koru_rehber_kulubesi.png` · 16:9
```
A hut built into the roots of a gigantic oak, roof of woven leaves and bark walls, a small lantern, a bone lute leaning on a stone seat outside, dappled green-grey light, strong sense of an old hermit home. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Hafızanın Ayrımı** (Gün 4) — `assets/images/backgrounds/koru_yol_ayrimi.png` · 16:9
```
A forest clearing where the path splits in two: on the right a dark root-lined tunnel leading downward, on the left churned mud with wheel ruts and drag marks of chains between trees, drifting mist, two diverging feelings of dread. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Ölü Meşe** (Gün 4) — `assets/images/backgrounds/olu_mese_magarasi.png` · 16:9
```
A colossal oak split down the middle by lightning long ago, dead and bone-pale, a cave mouth under its roots with faint smoke curling out, two sets of footprints in the mud, heavy grey sky above. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Kök Sığınağı** (Gün 4) — `assets/images/backgrounds/kok_siginagi_ic.png` · 16:9
```
A hidden cave under tree roots, a leaf-and-straw bed, a single candle stub, half-finished charcoal map sketches pinned to the walls (no readable writing), a bloody rag, tense intimate hideout, warm candle against deep umber shadow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Koru Sanrısı** (Gün 4) — `assets/images/backgrounds/koru_sanri.png` · 16:9
```
A pale green spectral light in a root-hollow, the dim outline of a standing woman made of mist and light with no shadow on the ground, hanging roots like curtains, dream-like and unsettling, no clear face. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Kilitli Kutu** (Gün 4) — `assets/images/backgrounds/kok_kilitli_kutu.png` · 16:9
```
The deepest end of a root cave, a rusted iron chest half-buried in roots with a corroded lock, thirty-six small notches scratched in its lid, dripping water, one faint beam of grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Konvoy Yolu** (Gün 4) — `assets/images/backgrounds/koru_konvoy_yolu.png` · 16:9
```
A narrow forest road low with branches, deep wheel ruts and chain drag marks in black mud, a torn scrap of cloth on a bramble, distant faint torchlight between trunks. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Spor Bataklığı** (Gün 4) — `assets/images/backgrounds/koru_spor_batagi.png` · 16:9
```
Forest floor covered in luminous green spore clouds drifting between trunks, a half-buried body in rusted armour at the path edge seen only as a shape, sickly toxic light, claustrophobic. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Kemik Kökleri** (Gün 4) — `assets/images/backgrounds/koru_kemik_kokleri.png` · 16:9
```
Ground splitting open as thick bone-white roots burst out and knot into a huge guardian shape with a round knotted head and long spiked arms, forest gloom, faint green glow in the cracks, terrifying scale. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Koru Çıkışı** (Gün 4) — `assets/images/backgrounds/koru_cikisi.png` · 16:9
```
The edge of the great forest where trees thin out into a cold stone slope under a low grey sky, dark mountain mass far above, thin clean air, a feeling of release and dread. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Kül Manastırı'nın Gölgesi** (Gün 4) — `assets/images/backgrounds/kul_manastiri_gorunum.png` · 16:9
```
A bare windy hillside under black cliffs, at the very top a jagged black monastery with a thick column of smoke rising straight into the sky, a small patrol of ash-cloaked figures tiny on the slope. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 9 — Kalan 4–5. gün arka planları ve yan karakter portreleri (12 görsel: 8 arka plan + 4 portre)

- [ ] **1. Dağ Geçidi Yolu** (Gün 4) — `assets/images/backgrounds/dag_gecidi_yolu.png` · 16:9
```
A frozen mountain pass path, thin snow line, wind-whipped rocks on both sides, an old abandoned campfire under a rock overhang, a chalk arrow on a boulder (no text), freezing blue-grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Dağ Geçidi Kampı** (Gün 4) — `assets/images/backgrounds/dag_gecidi_kampi.png` · 16:9
```
A small sheltered hollow under a rock overhang with a tiny fire flickering inside, starless sky, in the distance a smoking monastery lit red by its own fires, cold deep blue night. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Uçurum Geçidi** (Gün 4) — `assets/images/backgrounds/koru_ucurum_gecidi.png` · 16:9
```
A ravine ten paces wide on a mountain slope, a rotten frayed rope bridge hung across, river noise far below, mist rising, wooden slats half missing, vertigo composition. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Devriye Pususu** (Gün 4) — `assets/images/backgrounds/kul_manastiri_yamaci.png` · 16:9
```
A rocky slope near a monastery, a shallow rock hollow with shadows, three ash-grey hooded figures with bone-white swords closing in from different sides (silhouettes), wind-driven ash, tense ambush composition. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Kör Ozan Elden** (Gün 4) — `assets/images/portraits/kor_ozan_elden.png` · 1:1
```
Elderly blind minstrel with a cloth blindfold over his eyes, long grey beard, weathered leaf-green cloak, a bone lute held near his chest, gentle knowing smile, green forest-gloom light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **6. Mira Sanrısı** (Gün 4) — `assets/images/portraits/mira_sanrisi.png` · 1:1
```
Spectral woman with a pale cracked line running down her left cheek from temple to jaw, translucent, soft green mist where her shadow should be, a faint inhuman stillness in her eyes, ghostly light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **7. Komutan Hesper** (Gün 4) — `assets/images/portraits/murit_komutan_hesper.png` · 1:1
```
Stern woman commander in an ash-grey cloak over dark plate armour, close-cropped hair, a clean-shaven resolute face, holding a list scroll tucked at her belt, a flicker of reluctance in her eyes, torchlight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **8. Taş Ustası Halvard** (Gün 4) — `assets/images/portraits/tas_ustasi_halvard.png` · 1:1
```
Old stonemason with a bandaged arm, thick forearms, sharp stubborn eyes, stone-dust in grey whiskers, a mallet at his belt, firelight from one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **9. Kül Yamacı** (Gün 5) — `assets/images/backgrounds/kul_yamaci.png` · 16:9
```
A steep slope under falling ash like grey snow, a smuggler wagon piled with sacks and crates leaning against a rock, a lone figure on its seat (silhouette), black monastery looming above through the haze. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Manastırın Üç Kapısı** (Gün 5) — `assets/images/backgrounds/manastir_gozlem.png` · 16:9
```
View up at a black-stone monastery on a cliff: chimney stacks of a bone furnace smoking at the side, a pilgrims gate with a queue of tiny figures, and an iron grate of an old cistern at the foot of the slope, cold grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Kemik Ocağı Bacası** (Gün 5) — `assets/images/backgrounds/kemik_ocagi_baca.png` · 16:9
```
The inside of a narrow soot-black chimney shaft glowing faintly orange from below, bone dust on every ledge, heat shimmer, claustrophobic vertical composition, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Hacılar Kapısı** (Gün 5) — `assets/images/backgrounds/hacilar_kapisi.png` · 16:9
```
A tall black stone monastery gate with two sentries checking a slow line of hooded pilgrims holding bone rosaries, falling ash, torch glow, solemn oppressive atmosphere. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 10 — Kalan 5. gün arka planları ve yan karakter portreleri (12 görsel: 12 arka plan + 0 portre)

- [ ] **1. Eski Su Sarnıcı** (Gün 5) — `assets/images/backgrounds/eski_su_sarnici.png` · 16:9
```
A rusted iron grate half-sunk into a hillside covering the dark mouth of an old cistern, black cold water below, green slime on the stones, a corroded lock chain. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Manastır Avlusu** (Gün 5) — `assets/images/backgrounds/manastir_avlusu.png` · 16:9
```
A grey stone monastery courtyard with a dry fountain in the middle, rows of hooded acolytes praying in line, women with sick children at the edges, ash on the paving, heavy sky. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Revir** (Gün 5) — `assets/images/backgrounds/manastir_revir.png` · 16:9
```
A long low infirmary ward lined with straw beds of the sick, sparse candlelight, a healer bent over a bed with dried herbs hanging overhead (silhouette), steam from a cauldron, somber and sorrowful. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Yan Koridor** (Gün 5) — `assets/images/backgrounds/manastir_yan_koridor.png` · 16:9
```
A dark narrow stone corridor lit by a single torch, a lone figure waiting at the far end in an ash-grey cloak (silhouette), cold drafts, moisture on the walls. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Arşiv'e İniş** (Gün 5) — `assets/images/backgrounds/arsiv_inis.png` · 16:9
```
A spiral stone staircase descending into the dark, walls scratched with repeated tally marks (no readable words), colder with each turn, a heavy stone hatch at the bottom with three notches. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Arşiv Koridoru** (Gün 5) — `assets/images/backgrounds/arsiv_koridoru.png` · 16:9
```
An endless corridor of shelves filled with numbered clay tablets, each with a tiny tag, thick undisturbed dust, a faint cold lantern light, a fork leading left and right. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Tablet Salonu** (Gün 5) — `assets/images/backgrounds/tablet_salonu.png` · 16:9
```
A wide underground hall with a long stone table covered in clay tablets arranged in rows, faint carved symbols on them (no readable text), cold lantern light, dust motes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Heykel Odası** (Gün 5) — `assets/images/backgrounds/heykel_odasi.png` · 16:9
```
A semicircle of thirty-five stone statues with closed eyes and arms at their sides, each with a thin crack running down the left cheek, the thirty-sixth plinth empty, cold blue-grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. İlk Mühür Odası** (Gün 5) — `assets/images/backgrounds/ilk_muhur_odasi.png` · 16:9
```
A small round hidden chamber with a smooth obsidian slab in the centre bearing three columns of carved glyphs (abstract, unreadable), a faint cold glow, perfect silence. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Mühür Nişi** (Gün 5) — `assets/images/backgrounds/arsiv_muhur_odasi.png` · 16:9
```
A small alcove in a stone wall holding a heavy guild seal on a velvet cushion, a faint red chalk arrow and fresh blood stain on the floor beside it, tense hush. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Küller İçinde Kaçış** (Gün 5) — `assets/images/backgrounds/manastir_kacis.png` · 16:9
```
Monastery corridors filling with smoke, torches thrown onto wooden roofs, silhouettes of acolytes running, orange-red glow against black, chaos and heat. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **12. Çatılar** (Gün 5) — `assets/images/backgrounds/manastir_catilar.png` · 16:9
```
Steep ash-covered monastery rooftops at dawn, tiles slick with grey soot, the courtyard far below, smoke-lined sky, a precarious gap between two roofs. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 11 — Kalan 5–6. gün arka planları ve yan karakter portreleri (11 görsel: 7 arka plan + 4 portre)

- [ ] **1. Arka Kapı** (Gün 5) — `assets/images/backgrounds/manastir_kapi_arka.png` · 16:9
```
A small iron back gate at the top of a winding stair, a woman in a dark hood holding a ring of keys (silhouette), orange torch glow behind her, bitter cold wind. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Manastırın Dışı** (Gün 5) — `assets/images/backgrounds/manastir_disi.png` · 16:9
```
A bleak slick-stone slope descending from the monastery in the first grey light, a distant fading sound of bells implied by dust in the air, thin cold wind, ash on rocks. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Kırık Köprü Yamacı** (Gün 5) — `assets/images/backgrounds/kirik_kopru_yamaci.png` · 16:9
```
A river valley at dusk, a half-collapsed stone bridge over a dark river, beyond it the enormous black tower piercing the sky with lit windows like eyes, mist on the water. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Köprü Kemeri Kampı** (Gün 5) — `assets/images/backgrounds/kirik_kopru_kampi.png` · 16:9
```
A tiny campfire under a dark bridge arch, the black tower looming in the sky above, reflected faintly in the river, cold blue night with one warm orange point. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Gezgin Kaçakçı Dağar** (Gün 5) — `assets/images/portraits/gezgin_kacakci_dagar.png` · 1:1
```
Sly middle-aged wagon smuggler with a wide-brimmed hat, an ash-powdered coat, a dry half-smile, many leather pouches on his belt, grey daylight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **6. Rahip Tamsin** (Gün 5) — `assets/images/portraits/murit_rahip_tamsin.png` · 1:1
```
Tired young monastery priest in an ash-grey robe, shaved head, hollow cheeks, honest worried eyes, a bone rosary wrapped around his wrist, candle glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **7. Şifacı Yelda** (Gün 5) — `assets/images/portraits/sifaci_yelda.png` · 1:1
```
Middle-aged healer woman with a headcloth tied back, forearms stained green from herbs, bags under her eyes, a steady compassionate stare, steam rising behind her. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **8. Başrahip** (Gün 5) — `assets/images/portraits/basrahip_sesi.png` · 1:1
```
Ancient blind high priest with milk-white eyes, thin pale skin like old paper, an ash-grey high collar, a bone crown etched with thin cracks, cold majestic stillness, hard top-down light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **9. Kırık Köprü Sabahı** (Gün 6) — `assets/images/backgrounds/kirik_kopru_sabahi.png` · 16:9
```
Dawn fog rising from a half-collapsed stone bridge, three armies facing each other at its ends: ash-cloaked acolytes on the tower side, gleaming mercenaries with a banner on one bank, a crowd of ragged peasants on the other, tense stand-off. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Savaş Kampı** (Gün 6) — `assets/images/backgrounds/savas_kampi.png` · 16:9
```
A war camp of dried-mud trenches and torn tents, women dividing bread, old men sharpening spears, smoke from small fires, heavy morning light, determined and weary mood. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Halk Meclisi** (Gün 6) — `assets/images/backgrounds/halk_meclisi.png` · 16:9
```
A bonfire in the centre of a camp encircled by hundreds of faces in the firelight, a figure with raised hands at the fire (silhouette), a hush before a vote, warm orange against cold dark. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

---

## PARTİ 12 — Kalan 6. gün arka planları ve yan karakter portreleri (11 görsel: 9 arka plan + 2 portre)

- [ ] **1. Lonca Ordugâhı** (Gün 6) — `assets/images/backgrounds/lonca_ordugah.png` · 16:9
```
An orderly mercenary camp, tidy tents and gleaming helmets, a command tent with a table of maps in front, a gold-trimmed banner, cold precision, grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **2. Köprünün Ortası** (Gün 6) — `assets/images/backgrounds/kirik_kopru_orta.png` · 16:9
```
The middle of a broken bridge, a line of armoured soldiers pushing a crowd, broken planks over a deep drop, chain links on the stones, chaotic, desperate. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Halk Barikatı** (Gün 6) — `assets/images/backgrounds/halk_barikati.png` · 16:9
```
A barricade of planks, bone chains and spears on a bridge end, rows of ash-cloaked defenders behind it, a crowd with improvised weapons advancing, arrows in the air. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Uçurum Zincirleri** (Gün 6) — `assets/images/backgrounds/ucurum_zincirleri.png` · 16:9
```
Under a collapsed bridge, ancient iron chains dangling over a black abyss, storm winds, frost on the links, a tiny figure climbing them (silhouette), vertigo. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Kule Temelleri** (Gün 6) — `assets/images/backgrounds/kule_temelleri.png` · 16:9
```
A stone platform at the foot of a tower of colossal black stone, an old iron-bound door set in the wall with its bolt drawn from inside, wind through the opening, sheer vertical wall above. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Köprünün Ötesi** (Gün 6) — `assets/images/backgrounds/kule_avlusu_girisi.png` · 16:9
```
A wide grey paved approach to the tower courtyard, ash blowing, silent, an empty fountain at the end, two stone sentinels flanking the entrance. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Kule Kapısı** (Gün 6) — `assets/images/backgrounds/kule_kapisi.png` · 16:9
```
A massive black tower gate closing from the sides, stone grinding, a thin strip of light between the doors, rushing silhouettes in front of it, urgent dramatic tension. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Kapı Mühürleniyor** (Gün 6) — `assets/images/backgrounds/kule_ici_giris.png` · 16:9
```
The inside of a tower entrance as huge doors seal shut, dust falling, a spiral stair rising into darkness, absolute stillness after chaos. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Merdiven Altı Sığınağı** (Gün 6) — `assets/images/backgrounds/kule_siginagi.png` · 16:9
```
A small quiet nook beneath a spiral stair inside the tower, a tiny fire, two shadows sitting close, warm light on pale stone, a rare moment of peace. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Halk Sözcüsü İlke** (Gün 6) — `assets/images/portraits/halk_sozcusu_ilke.png` · 1:1
```
Broad-shouldered woman spokesperson of a peasant army, hair tied with a rag, mud on her cheek, hands calloused, a fierce practical expression, campfire glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **11. Vael (savaş kampı)** (Gün 6) — `assets/images/portraits/vael_kule_onunde.png` · 1:1
```
Heavy-set guild master in a gold-trimmed kaftan now worn under a dull steel gorget, rings made of scale weights on each finger, a soft menacing smile, command-tent lamp light. Same face and build as Vael in the day 3 portrait. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

## PARTİ 13 — Kalan 6–7. gün arka planları ve yan karakter portreleri (11 görsel: 9 arka plan + 2 portre)

- [ ] **1. Taş Muhafızı** (Gün 6) — `assets/images/portraits/tas_muhafizi.png` · 1:1
```
Towering stone guardian statue-man, face of smooth grey stone with closed eyelids and a thin crack down the cheek, bone-white armour plates fused to his body, dust on his shoulders, cold overhead light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
- [ ] **2. Siyah Kule'nin İçi** (Gün 7) — `assets/images/backgrounds/siyah_kule_ic.png` · 16:9
```
Inside a black tower: a spiral of staircases folding over themselves like a cut shell, windows showing skies of different eras, rows of frozen stone masks on the walls with closed eyes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **3. Külköy Yankısı** (Gün 7) — `assets/images/backgrounds/yanki_odasi_koy.png` · 16:9
```
A ghostly village square built of mist: burned roofs, ash figures standing as if listening, a woman sobbing in the dream-haze, everything soft and sorrowful. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **4. Bataklık Yankısı** (Gün 7) — `assets/images/backgrounds/yanki_odasi_batak.png` · 16:9
```
A room made of swamp fog and still black water, faint outlines of a cloaked woman and a hunter, faint lantern glow, dreamlike echo of earlier days. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **5. Şehir Yankısı** (Gün 7) — `assets/images/backgrounds/yanki_odasi_sehir.png` · 16:9
```
A hall of golden dust and hazy market stalls from a vanished city, faint figures with scale chains and weights, merchants as translucent shapes, warm gold fading to grey. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **6. Zirve Merdiveni** (Gün 7) — `assets/images/backgrounds/zirve_merdiveni.png` · 16:9
```
A half-ruined landing on the final stair of the tower, a candle in a niche, bandages and a water skin on the floor, a wounded woman resting (silhouette), a quiet before the end. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **7. Final: Kurbanın Ölümü** (Gün 7) — `assets/images/backgrounds/final_olum.png` · 16:9
```
A stone altar at the tower summit with a figure locked onto it seen only as a quiet silhouette, pale gold light withdrawing from the sphere, a lone woman descending a long stair into fog far below. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **8. Final: Sonsuz Döngü** (Gün 7) — `assets/images/backgrounds/final_dongu.png` · 16:9
```
A cold stone floor and a faint small cottage window, a faint warm bone die on the ground, grey dawn, the exact feeling of waking up again at the start, a tiny folded paper on the floor (no text). Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **9. Final: Huzurlu Dönüş** (Gün 7) — `assets/images/backgrounds/final_huzur.png` · 16:9
```
A black tower crumbling in the distance, a clean green valley opening beyond ash fields, soft golden dawn light, tiny silhouettes walking together across a meadow, bittersweet peace. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **10. Final: Asıl Hikâye Başlıyor** (Gün 7) — `assets/images/backgrounds/final_gercek.png` · 16:9
```
A tower summit looking out at the horizon where distant towers burn with orange fires across a vast darkening plain, the sky tearing open at the edge with a new colour, a sense of beginning. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```
- [ ] **11. Otuz Altı Yüzlü Hüküm** (Gün 7) — `assets/images/portraits/hukum_tasi.png` · 1:1
```
A giant polished obsidian sphere with thirty-six faceted faces, thirty-five glowing soft gold and one shattered into a black void, floating in dark misty space, centred composition, no face, no human figure. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
