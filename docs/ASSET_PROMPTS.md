# Görsel Üretim Listesi

> Kaynak: `assets/data/day*.json` + `docs/STORY_BIBLE.md`. 128 arka plan, 36 portre (kimlik ilk göründüğü günde listelenir). Dosyayı `python3 scripts/gen_asset_prompts.py` üretir.

## Teknik Kurallar

- **Arka planlar:** 16:9 yatay (ör. 1920×1080), PNG, `assets/images/backgrounds/<background_id>.png`. İnsan yok (aksi belirtilmedikçe); UI, portreyi sol altta üstüne bindirir, bu yüzden sol alt köşeyi sade bırak.
- **Portreler:** 1:1 kare (ör. 1024×1024), PNG, `assets/images/portraits/<character_id>.png`.
- Kahramanın portresi yoktur (`character_id: null`).
- Her prompt = **sahneye özel tanım** + **sabit stil bloğu** + **NO_TEXT kuralı**. Stil bloğunu hiç değiştirme; tutarlılık için her görselde birebir kullan.
- **Asla yazı/metin/çerçeve yok:** her prompt `ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image.` cümlesini içerir (tabela, levha, rün ve harfler okunaksız çizgiler olarak çizilir).

## Sabit Stil Blokları

**BG_STYLE:**
```
Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated
```

**PORTRAIT_STYLE:**
```
Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame
```

**NO_TEXT (her prompta eklenir):**
```
ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image.
```

## Karakter Tutarlılık Kartı

Tekrar eden karakterlerin görünümü tüm portre ve sahne görsellerinde aynı kalmalıdır:

- **Protagonist (no portrait):** Never shown as a portrait. When silhouetted: a thin cracked line runs down the LEFT cheek from temple to jaw; short dark hair; travel-worn cloak.
- **Mira:** The protagonist's sister and mirror image: same face, same cracked line on the left cheek, early thirties, short roughly cut dark hair, patched cloak. Her phantom (`mira_sanrisi`) is the same face but translucent and shadowless.
- **Darya:** Tall mercenary woman, scar on her chin, red sash across her forehead, sharpened knife, weary calm expression.
- **Pip:** Small quick child pickpocket (about twelve), torn vest, mischievous grin, one eyebrow raised, dirty cheeks.
- **Marn:** Bespectacled bookkeeper, torn jacket, ink-stained fingers, tired intelligent eyes, small ledger.
- **Sevra:** Woman in her thirties, half-shaved head, a balance-scale sign in ash on her forehead, bone-chip rosary, hooded dark robe, dry calculating gaze.
- **Vesk:** Hooded envoy in an ash-grey cloak, ash-painted face, balance-scale chain at his neck, white bone gloves, soft persuasive gaze.
- **Vael:** Heavy-set guild master, gold-trimmed kaftan, rings made of scale weights, soft menacing smile (steel gorget over the kaftan in the day 6 war camp).

---

# 1. Gün — Uyanış ve Kül Köyü

## 1. Gün Arka Planları (16:9) — 16

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/kulube_ici_gece.png` | Hero's hut at night, Kül Köyü |
| 2 | `assets/images/backgrounds/kul_koyu_kulube_ici.png` | Hut interior by day |
| 3 | `assets/images/backgrounds/kul_koyu_sokak.png` | Marked Street |
| 4 | `assets/images/backgrounds/kul_koyu_kuyu.png` | Village Square Well |
| 5 | `assets/images/backgrounds/yanik_saban_hani.png` | Burnt Plough Inn |
| 6 | `assets/images/backgrounds/hald_kulubesi.png` | Hald's Hut |
| 7 | `assets/images/backgrounds/kul_koyu_mezarlik.png` | Kül Village Cemetery |
| 8 | `assets/images/backgrounds/terk_edilmis_degirmen.png` | Abandoned Mill |
| 9 | `assets/images/backgrounds/sis_yolu.png` | Fog Road |
| 10 | `assets/images/backgrounds/eski_tas_kopru.png` | Old Stone Bridge and Border Post |
| 11 | `assets/images/backgrounds/kul_ovasi.png` | Ash Plain and Old Caravan Road |
| 12 | `assets/images/backgrounds/kervan_enkazi.png` | Caravan Wreck |
| 13 | `assets/images/backgrounds/kul_ovasi_gece.png` | Ash Plain at Night |
| 14 | `assets/images/backgrounds/kamp_atesi.png` | Sister Sevra's Campfire |
| 15 | `assets/images/backgrounds/sisli_bataklik_siniri.png` | Edge of the Misty Swamp |
| 16 | `assets/images/backgrounds/terk_edilmis_gozcu_kulesi.png` | Abandoned Watchtower |

### `kulube_ici_gece` — Hero's hut at night, Kül Köyü
- **Dosya:** `assets/images/backgrounds/kulube_ici_gece.png` · **Oran:** 16:9
- **Prompt:**
```
Cramped plague-village hut interior at night, cold dead hearth, bundles of dried sage hanging from rafters, a broken wooden chest, a single guttering tallow candle, faint ghostly whispers in the dark corners, dream-haze. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_koyu_kulube_ici` — Hut interior by day
- **Dosya:** `assets/images/backgrounds/kul_koyu_kulube_ici.png` · **Oran:** 16:9
- **Prompt:**
```
The same cramped hut by grey daylight leaking through shuttered slats, cold hearth, dried sage bundles, splintered chest, loose floorboards revealing a hidden cache, dust motes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_koyu_sokak` — Marked Street
- **Dosya:** `assets/images/backgrounds/kul_koyu_sokak.png` · **Oran:** 16:9
- **Prompt:**
```
Narrow ash-covered village street, doors marked with white chalk crosses, a flock of crows on thatched roofs, mud and grey ash on the ground, oppressive overcast sky, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_koyu_kuyu` — Village Square Well
- **Dosya:** `assets/images/backgrounds/kul_koyu_kuyu.png` · **Oran:** 16:9
- **Prompt:**
```
Ash-covered stone well in an empty village square, a ring of fog hovering over the well mouth, mossy stones, a frayed rope hanging, falling ash flakes, grey tones. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yanik_saban_hani` — Burnt Plough Inn
- **Dosya:** `assets/images/backgrounds/yanik_saban_hani.png` · **Oran:** 16:9
- **Prompt:**
```
Dim medieval tavern interior, weak orange hearth glow, burnt plough iron hung above the door, rough wooden tables, a few silent hooded travelers in shadow, smoke haze. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `hald_kulubesi` — Hald's Hut
- **Dosya:** `assets/images/backgrounds/hald_kulubesi.png` · **Oran:** 16:9
- **Prompt:**
```
Small moss-roofed hut behind an abandoned church, warm orange hearth light inside, herb bundles and dried fruit, bone-button cloak on a peg, herbal steam. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_koyu_mezarlik` — Kül Village Cemetery
- **Dosya:** `assets/images/backgrounds/kul_koyu_mezarlik.png` · **Oran:** 16:9
- **Prompt:**
```
Village graveyard at the edge of town, fresh turned earth, offering bowls of milk, bread and honey on graves, a leaning shovel, leaning wooden markers, grey fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `terk_edilmis_degirmen` — Abandoned Mill
- **Dosya:** `assets/images/backgrounds/terk_edilmis_degirmen.png` · **Oran:** 16:9
- **Prompt:**
```
Derelict watermill beside a grey stream, half-buried rotting mill wheel, a clear spring eye in the stones, a rusted animal trap in the weeds, dead trees, dull light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `sis_yolu` — Fog Road
- **Dosya:** `assets/images/backgrounds/sis_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
Dirt road swallowed by thick white-grey fog, a silent queue of hooded travelers fading into the mist, whispering shapes, almost monochrome, faint lantern glow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `eski_tas_kopru` — Old Stone Bridge and Border Post
- **Dosya:** `assets/images/backgrounds/eski_tas_kopru.png` · **Oran:** 16:9
- **Prompt:**
```
Ancient bone-curved stone bridge over a fog-choked river, a guard post with three sentries holding red torches, stone arch, cold grey-blue mist, ominous grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_ovasi` — Ash Plain and Old Caravan Road
- **Dosya:** `assets/images/backgrounds/kul_ovasi.png` · **Oran:** 16:9
- **Prompt:**
```
Vast grey steaming ash plain, skeletal dead trees, the old caravan road scarring the land like a wound, wild onions and sparse wheat, bleak overcast horizon. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kervan_enkazi` — Caravan Wreck
- **Dosya:** `assets/images/backgrounds/kervan_enkazi.png` · **Oran:** 16:9
- **Prompt:**
```
Overturned burnt wagons on an ash plain, carved warning text 'wait for those who come out of the mist' scratched into charred wood (render as illegible scratches), a plundered supply crate, scattered coins. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_ovasi_gece` — Ash Plain at Night
- **Dosya:** `assets/images/backgrounds/kul_ovasi_gece.png` · **Oran:** 16:9
- **Prompt:**
```
The ash plain under a starless night sky, faint cold moonlight on grey dunes, dead trees silhouettes, drifting ash, deep blues and blacks, a distant faint orange glow on the horizon. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kamp_atesi` — Sister Sevra's Campfire
- **Dosya:** `assets/images/backgrounds/kamp_atesi.png` · **Oran:** 16:9
- **Prompt:**
```
A lone campfire in the dark ash plain, orange flames, ash and bone dust in the air, an overturned wagon silhouette, a stewpot over the fire, a hooded figure seen only as a silhouette. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `sisli_bataklik_siniri` — Edge of the Misty Swamp
- **Dosya:** `assets/images/backgrounds/sisli_bataklik_siniri.png` · **Oran:** 16:9
- **Prompt:**
```
Edge of a foggy bogland, rotting reeds, black still water, old stone marker on a muddy path, a faint blue lantern glow, a clear spring, grey-blue mist. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `terk_edilmis_gozcu_kulesi` — Abandoned Watchtower
- **Dosya:** `assets/images/backgrounds/terk_edilmis_gozcu_kulesi.png` · **Oran:** 16:9
- **Prompt:**
```
Mossy ruined watchtower like a rotten tooth, spiral stairs visible through broken walls, bone-white scratched names carved on stone, dim grey light at the top, swamp fog around the base. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 1. Gün Portreleri (1:1) — 7

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/cocuk_tilda.png` | Tilda — poor village girl |
| 2 | `assets/images/portraits/hanci_borga.png` | Borga — innkeeper |
| 3 | `assets/images/portraits/yasli_hald.png` | Elder Hald — blind elder |
| 4 | `assets/images/portraits/mezarci_oss.png` | Oss — gravedigger |
| 5 | `assets/images/portraits/ciftci_garrik.png` | Garrik — feverish farmer |
| 6 | `assets/images/portraits/muhafiz_kaptan_varn.png` | Captain Varn — border guard captain |
| 7 | `assets/images/portraits/rahibe_sevra.png` | Sister Sevra — Shroud Sister |

### `cocuk_tilda` — Tilda — poor village girl
- **Dosya:** `assets/images/portraits/cocuk_tilda.png` · **Oran:** 1:1
- **Prompt:**
```
Thin young peasant girl about ten, muddy ragged dress, oversized haunted eyes beyond her years, dirty cheeks, hopeful yet wary expression. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `hanci_borga` — Borga — innkeeper
- **Dosya:** `assets/images/portraits/hanci_borga.png` · **Oran:** 1:1
- **Prompt:**
```
Broad-shouldered stout woman innkeeper, forearms blackened like charcoal, sharp watchful eyes, sardonic low-lipped expression, soot-smudged apron, warm hearth light on one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `yasli_hald` — Elder Hald — blind elder
- **Dosya:** `assets/images/portraits/yasli_hald.png` · **Oran:** 1:1
- **Prompt:**
```
Very old man, milky-white blind eyes, deep wrinkles, wispy white hair, robe fastened with bone buttons, gentle riddling expression, herb-steam haze. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `mezarci_oss` — Oss — gravedigger
- **Dosya:** `assets/images/portraits/mezarci_oss.png` · **Oran:** 1:1
- **Prompt:**
```
Gaunt gravedigger, missing teeth, bone-white hair, weathered grey skin, holding a shovel over his shoulder, dry mocking smirk, grave-soil on his clothes. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `ciftci_garrik` — Garrik — feverish farmer
- **Dosya:** `assets/images/portraits/ciftci_garrik.png` · **Oran:** 1:1
- **Prompt:**
```
Farmer with flushed fevered face, cracked lips, bound hands at the frame's edge, desperate pleading eyes, sweat-soaked hair, torn linen shirt, red torchlight on face. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `muhafiz_kaptan_varn` — Captain Varn — border guard captain
- **Dosya:** `assets/images/portraits/muhafiz_kaptan_varn.png` · **Oran:** 1:1
- **Prompt:**
```
Stern guard captain, fur mantle over shoulders, sharp piercing gaze, scarred jaw, dented steel gorget, cold commanding expression, faint grey light on one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `rahibe_sevra` — Sister Sevra — Shroud Sister
- **Dosya:** `assets/images/portraits/rahibe_sevra.png` · **Oran:** 1:1
- **Prompt:**
```
Woman in her thirties, half-shaved head, a balance-scale sign drawn on her forehead in ash and bone dust, a rosary of bone chips in her hand, hooded dark robe, dry calculating gaze, campfire glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

# 2. Gün — Sisli Bataklık ve Kıtlık

## 2. Gün Arka Planları (16:9) — 23

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/batak_tahta_yol.png` | Zehirli Su Yolları |
| 2 | `assets/images/backgrounds/karantina_isaret_taslari.png` | Karantina İşaret Taşları |
| 3 | `assets/images/backgrounds/kayikci_iskelesi.png` | Kayıkçı İskelesi |
| 4 | `assets/images/backgrounds/karsi_kiyi_kampi.png` | Karşı Kıyı Kampı |
| 5 | `assets/images/backgrounds/batak_rehber_kulubesi.png` | Rehber Yuna'nın Kulübesi |
| 6 | `assets/images/backgrounds/karantina_barikati.png` | Karantina Barikatı |
| 7 | `assets/images/backgrounds/curuk_sazlik.png` | Çürük Sazlıklar |
| 8 | `assets/images/backgrounds/kara_su_kanali.png` | Kara Su Kanalı |
| 9 | `assets/images/backgrounds/kitlik_pazari.png` | Kıtlık Pazarı |
| 10 | `assets/images/backgrounds/veba_evi.png` | Veba Evi |
| 11 | `assets/images/backgrounds/batak_gece_kulubesi.png` | Avcı Kulübesi (gece) |
| 12 | `assets/images/backgrounds/karantina_kapisi_yolu.png` | Karantina Kapısı Yolu |
| 13 | `assets/images/backgrounds/karantina_kapisi.png` | Karantina Kapısı |
| 14 | `assets/images/backgrounds/kapi_ardi_avlusu.png` | Kapı Ardı Avlusu |
| 15 | `assets/images/backgrounds/derin_bataklik.png` | Derin Bataklık |
| 16 | `assets/images/backgrounds/batik_sapel_girisi.png` | Batık Şapel Girişi |
| 17 | `assets/images/backgrounds/batik_sapel_ici.png` | Batık Şapel'in Nefi |
| 18 | `assets/images/backgrounds/sapel_mahzeni.png` | Şapel Mahzeni |
| 19 | `assets/images/backgrounds/sapel_cati_odasi.png` | Şapel Çatı Odası |
| 20 | `assets/images/backgrounds/kul_muridi_pusu.png` | Kül Müritleri'nin Pusu Yeri |
| 21 | `assets/images/backgrounds/kervan_yolu_cikisi.png` | Kervan Yolu Çıkışı |
| 22 | `assets/images/backgrounds/kervan_kavsagi_yolu.png` | Kervan Kavşağı Yolu |
| 23 | `assets/images/backgrounds/kervan_kavsagi_surlari.png` | Kervan Kavşağı Surları |

### `batak_tahta_yol` — Zehirli Su Yolları
- **Dosya:** `assets/images/backgrounds/batak_tahta_yol.png` · **Oran:** 16:9
- **Prompt:**
```
Rotting wooden boardwalk over oily green-grey poisoned water, dead fish and yellow-green foam on the surface, a weathered warning sign reading do-not-drink (illegible scrawl), thick fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `karantina_isaret_taslari` — Karantina İşaret Taşları
- **Dosya:** `assets/images/backgrounds/karantina_isaret_taslari.png` · **Oran:** 16:9
- **Prompt:**
```
Whitewashed quarantine boundary stones each marked with a faded red closed-eye sign, burnt hut skeletons with doors nailed shut from outside, a sack tied to a stone, grey fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kayikci_iskelesi` — Kayıkçı İskelesi
- **Dosya:** `assets/images/backgrounds/kayikci_iskelesi.png` · **Oran:** 16:9
- **Prompt:**
```
Decayed wooden pier jutting into black water, a smuggler boat with stacked sealed crates, a lantern hanging from a pole, thin mist, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `karsi_kiyi_kampi` — Karşı Kıyı Kampı
- **Dosya:** `assets/images/backgrounds/karsi_kiyi_kampi.png` · **Oran:** 16:9
- **Prompt:**
```
Famine refugee camp on a swamp shore, ash-darkened tents, a large bubbling cauldron over a smoky fire, silhouettes of huddled families, grey sky. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `batak_rehber_kulubesi` — Rehber Yuna'nın Kulübesi
- **Dosya:** `assets/images/backgrounds/batak_rehber_kulubesi.png` · **Oran:** 16:9
- **Prompt:**
```
Small hut on stilts above swamp water, frog bones chiming under the roof, a hanging lantern at the door, reeds and fog around. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `karantina_barikati` — Karantina Barikatı
- **Dosya:** `assets/images/backgrounds/karantina_barikati.png` · **Oran:** 16:9
- **Prompt:**
```
Wooden boardwalk blocked by a sharp-staked barricade, three sentries in fur cloaks holding torches, plague-warning banners, murky fog. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `curuk_sazlik` — Çürük Sazlıklar
- **Dosya:** `assets/images/backgrounds/curuk_sazlik.png` · **Oran:** 16:9
- **Prompt:**
```
Half-sunken rotten walkway through tall dead reeds, sickly yellow poison mist, a corpse tangled in the reeds clutching a sack (shown only as a shape). Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kara_su_kanali` — Kara Su Kanalı
- **Dosya:** `assets/images/backgrounds/kara_su_kanali.png` · **Oran:** 16:9
- **Prompt:**
```
Wide black canal where a collapsed bridge ends, a moored rowboat, far bank barely visible in fog, faint ripples suggesting something beneath. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kitlik_pazari` — Kıtlık Pazarı
- **Dosya:** `assets/images/backgrounds/kitlik_pazari.png` · **Oran:** 16:9
- **Prompt:**
```
Derelict barge turned into a market, half a dozen shabby stalls with sacks of food, hanging lanterns, grim merchants in shadow, famine-era mood. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `veba_evi` — Veba Evi
- **Dosya:** `assets/images/backgrounds/veba_evi.png` · **Oran:** 16:9
- **Prompt:**
```
Long plague house with a door marked in red lime, rows of tally notches on the wall, a veiled sister ladling soup into wooden bowls, cold grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `batak_gece_kulubesi` — Avcı Kulübesi (gece)
- **Dosya:** `assets/images/backgrounds/batak_gece_kulubesi.png` · **Oran:** 16:9
- **Prompt:**
```
Crooked-roofed hunter hut on stilts at night, damp cold hearth, black swamp water gulping outside, single dim candle, deep blues and umber. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `karantina_kapisi_yolu` — Karantina Kapısı Yolu
- **Dosya:** `assets/images/backgrounds/karantina_kapisi_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
Stone road lined by wooden scaffolds with rows of skulls on poles, distant quarantine gate with watch fires in the fog, endless queue silhouettes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `karantina_kapisi` — Karantina Kapısı
- **Dosya:** `assets/images/backgrounds/karantina_kapisi.png` · **Oran:** 16:9
- **Prompt:**
```
Massive black stone gate with two towers and an iron-toothed portcullis, bone-carved word above the arch (illegible), a long snaking queue, sentry torches. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kapi_ardi_avlusu` — Kapı Ardı Avlusu
- **Dosya:** `assets/images/backgrounds/kapi_ardi_avlusu.png` · **Oran:** 16:9
- **Prompt:**
```
Spiked-stone waiting courtyard behind the quarantine gate, a dry fountain surrounded by huddled travelers, chalk queue numbers on the walls, an infirmary stall in the corner. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `derin_bataklik` — Derin Bataklık
- **Dosya:** `assets/images/backgrounds/derin_bataklik.png` · **Oran:** 16:9
- **Prompt:**
```
Deep swamp tunnel of reeds taller than a man, oily flat water, swarms of insects, far-off sunken bell tower faintly visible, claustrophobic. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `batik_sapel_girisi` — Batık Şapel Girişi
- **Dosya:** `assets/images/backgrounds/batik_sapel_girisi.png` · **Oran:** 16:9
- **Prompt:**
```
Half-submerged chapel with a leaning bell tower, mossy stone steps descending into the water, blind dark windows, an old woman gutting fish on the stairs (small, silhouette). Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `batik_sapel_ici` — Batık Şapel'in Nefi
- **Dosya:** `assets/images/backgrounds/batik_sapel_ici.png` · **Oran:** 16:9
- **Prompt:**
```
Flooded chapel nave waist-deep in water, floating pews and upside-down crosses, an altar with thirty-six candle sockets, bone-dust writing on the walls, floating candle wax glow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `sapel_mahzeni` — Şapel Mahzeni
- **Dosya:** `assets/images/backgrounds/sapel_mahzeni.png` · **Oran:** 16:9
- **Prompt:**
```
Dry stone crypt beneath a chapel, shelves of bottles with rolled scrolls, a stone table with a thick cracked ledger bearing a scale emblem, cold lantern light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `sapel_cati_odasi` — Şapel Çatı Odası
- **Dosya:** `assets/images/backgrounds/sapel_cati_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
Attic room in a ruined chapel, crooked beam, mossy bed, glowing coal pan, window showing three grey lights approaching across dark water. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_muridi_pusu` — Kül Müritleri'nin Pusu Yeri
- **Dosya:** `assets/images/backgrounds/kul_muridi_pusu.png` · **Oran:** 16:9
- **Prompt:**
```
Chapel doorway at dawn, three ash-grey hooded figures with white bone gloves seemingly standing on the water, a scale chain on the central figure, bone-tipped spears, cold mist. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kervan_yolu_cikisi` — Kervan Yolu Çıkışı
- **Dosya:** `assets/images/backgrounds/kervan_yolu_cikisi.png` · **Oran:** 16:9
- **Prompt:**
```
End of the swamp meeting a hard dry grey caravan road, three wagons with a canvas awning and a campfire, distant thin line of city walls. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kervan_kavsagi_yolu` — Kervan Kavşağı Yolu
- **Dosya:** `assets/images/backgrounds/kervan_kavsagi_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
Wide trampled caravan road crowded with merchants, carts, cold children at fires, an old well on the roadside, a huge city wall shadow ahead. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kervan_kavsagi_surlari` — Kervan Kavşağı Surları
- **Dosya:** `assets/images/backgrounds/kervan_kavsagi_surlari.png` · **Oran:** 16:9
- **Prompt:**
```
Immense black city walls with grey banners on each tower and an enormous gate, crowds of merchants and refugees queuing, a wanted notice nailed beside the gate, a lone figure standing atop the wall. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 2. Gün Portreleri (1:1) — 7

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/kayikci_dorn.png` | Kayıkçı Dorn |
| 2 | `assets/images/portraits/rehber_yuna.png` | Rehber Yuna |
| 3 | `assets/images/portraits/muhafiz_pell.png` | Muhafız Pell |
| 4 | `assets/images/portraits/yargic_orwen.png` | Yargıç Orwen |
| 5 | `assets/images/portraits/bekci_ilse.png` | Bekçi İlse |
| 6 | `assets/images/portraits/murit_vesk.png` | Vesk |
| 7 | `assets/images/portraits/kervanci_sabe.png` | Kervancı Sabe |

### `kayikci_dorn` — Kayıkçı Dorn
- **Dosya:** `assets/images/portraits/kayikci_dorn.png` · **Oran:** 1:1
- **Prompt:**
```
Smuggler boatman with a copper ring in one ear, a hooked boat pole, tobacco-stained beard, wet leather apron, wry guarded smile. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `rehber_yuna` — Rehber Yuna
- **Dosya:** `assets/images/portraits/rehber_yuna.png` · **Oran:** 1:1
- **Prompt:**
```
Young woman swamp guide with short cropped hair, muddy boots, a charm of frog bones at her neck, measured steady gaze. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `muhafiz_pell` — Muhafız Pell
- **Dosya:** `assets/images/portraits/muhafiz_pell.png` · **Oran:** 1:1
- **Prompt:**
```
Weary quarantine guard with a cloth mask over his mouth, tired irritated eyes, damp fur mantle, sense of heavy duty. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `yargic_orwen` — Yargıç Orwen
- **Dosya:** `assets/images/portraits/yargic_orwen.png` · **Oran:** 1:1
- **Prompt:**
```
Thin gaunt judge in a red fur robe, wooden gavel in hand, a brass scale beside him, cold sharp bone-structured face. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `bekci_ilse` — Bekçi İlse
- **Dosya:** `assets/images/portraits/bekci_ilse.png` · **Oran:** 1:1
- **Prompt:**
```
Elderly keeper woman in a wet fur wrap, fish-scale flecked hands, bird-thin bones, a kind yet menacing smile. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `murit_vesk` — Vesk
- **Dosya:** `assets/images/portraits/murit_vesk.png` · **Oran:** 1:1
- **Prompt:**
```
Hooded envoy in ash-grey cloak, face painted with ash, a balance-scale chain at his neck, white bone gloves, soft persuasive gaze. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `kervanci_sabe` — Kervancı Sabe
- **Dosya:** `assets/images/portraits/kervanci_sabe.png` · **Oran:** 1:1
- **Prompt:**
```
Caravan trader woman with a hat pulled low over her eyes, a friendly thief-like grin, dusty mantle. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

# 3. Gün — Tüccar Şehri: Altın ve Kader

## 3. Gün Arka Planları (16:9) — 25

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/kervan_kavsagi_kapi_ici.png` | Kervan Kavşağı (kapı içi) |
| 2 | `assets/images/backgrounds/ilan_duvari.png` | Arananlar Duvarı |
| 3 | `assets/images/backgrounds/altin_meydan.png` | Altın Meydan |
| 4 | `assets/images/backgrounds/bilgi_simsari_odasi.png` | Bilgi Simsarı'nın Odası |
| 5 | `assets/images/backgrounds/altin_kadeh_hani.png` | Altın Kadeh Hanı |
| 6 | `assets/images/backgrounds/tilsim_carsisi.png` | Tılsım Çarşısı |
| 7 | `assets/images/backgrounds/yeralti_kapisi.png` | Yeraltı Kapısı |
| 8 | `assets/images/backgrounds/kader_masasi_salonu.png` | Kader Masası Salonu |
| 9 | `assets/images/backgrounds/kumar_sonrasi_sokak.png` | Kumar Sonrası Sokak |
| 10 | `assets/images/backgrounds/han_avlusu.png` | Han Avlusu |
| 11 | `assets/images/backgrounds/lonca_salonu.png` | Lonca Salonu |
| 12 | `assets/images/backgrounds/lonca_ambari.png` | Lonca Ambarı |
| 13 | `assets/images/backgrounds/lonca_mahzeni_yolu.png` | Lonca Mahzeni Yolu |
| 14 | `assets/images/backgrounds/lonca_mahzeni.png` | Lonca Mahzeni |
| 15 | `assets/images/backgrounds/gizli_arsiv.png` | Gizli Arşiv |
| 16 | `assets/images/backgrounds/zar_sahipleri_odasi.png` | Zar Sahipleri Odası |
| 17 | `assets/images/backgrounds/mahzen_koridoru.png` | Mahzen Koridoru |
| 18 | `assets/images/backgrounds/vael_gizli_odasi.png` | Vael'in Gizli Odası |
| 19 | `assets/images/backgrounds/yanan_lonca_salonu.png` | Yanan Lonca Salonu |
| 20 | `assets/images/backgrounds/yanan_sokaklar.png` | Yanan Sokaklar |
| 21 | `assets/images/backgrounds/kanalizasyon_girisi.png` | Kanalizasyon Girişi |
| 22 | `assets/images/backgrounds/gizli_tunel.png` | Gizli Tünel |
| 23 | `assets/images/backgrounds/tunelin_kuru_odasi.png` | Tünelin Kuru Odası |
| 24 | `assets/images/backgrounds/orman_siniri_yolu.png` | Orman Sınırı Yolu |
| 25 | `assets/images/backgrounds/fisilti_korusu_siniri.png` | Fısıltı Korusu'nun Sınırı |

### `kervan_kavsagi_kapi_ici` — Kervan Kavşağı (kapı içi)
- **Dosya:** `assets/images/backgrounds/kervan_kavsagi_kapi_ici.png` · **Oran:** 16:9
- **Prompt:**
```
Crowded medieval merchant-city entrance just inside a massive dark gate, banners of guilds, wanted notices pasted on every wall, steaming food stalls, golden lantern light against a grey sky. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `ilan_duvari` — Arananlar Duvarı
- **Dosya:** `assets/images/backgrounds/ilan_duvari.png` · **Oran:** 16:9
- **Prompt:**
```
Long stone wall covered in layered wanted posters with a red-ink notice at the top, two stern sentries inspecting palms, a small stall hanging hooded cloaks, grim street light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `altin_meydan` — Altın Meydan
- **Dosya:** `assets/images/backgrounds/altin_meydan.png` · **Oran:** 16:9
- **Prompt:**
```
Busy medieval market square with a tall bronze weighing tower in the center, guild banners, steaming cauldron stalls, crowds of merchants, warm gold light through smoke. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `bilgi_simsari_odasi` — Bilgi Simsarı'nın Odası
- **Dosya:** `assets/images/backgrounds/bilgi_simsari_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
Narrow cluttered room above a candle shop, twelve small bells hanging at the door, a desk piled with ledgers, golden spectacles on the desk, warm candlelight, secrets and paper. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `altin_kadeh_hani` — Altın Kadeh Hanı
- **Dosya:** `assets/images/backgrounds/altin_kadeh_hani.png` · **Oran:** 16:9
- **Prompt:**
```
Warm opulent tavern interior with hundreds of small brass goblets hanging from the ceiling, long wooden bar, a roaring hearth, a hooded man alone in the shadows. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `tilsim_carsisi` — Tılsım Çarşısı
- **Dosya:** `assets/images/backgrounds/tilsim_carsisi.png` · **Oran:** 16:9
- **Prompt:**
```
Narrow alley bazaar of talisman and blade sellers, bone charms and claw necklaces hung on walls, curved daggers, silver price cards, sparks from a forge, orange-grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yeralti_kapisi` — Yeraltı Kapısı
- **Dosya:** `assets/images/backgrounds/yeralti_kapisi.png` · **Oran:** 16:9
- **Prompt:**
```
A door covered with fishing nets in a tight alley, a scale-and-die mark carved above it, a tall mercenary woman on a high stool sharpening a knife (silhouette), dim lantern. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kader_masasi_salonu` — Kader Masası Salonu
- **Dosya:** `assets/images/backgrounds/kader_masasi_salonu.png` · **Oran:** 16:9
- **Prompt:**
```
Vast underground gambling hall lit by hundreds of oil lamps, smoky haze, many dice tables, at the center a heavy black stone table with a giant thirty-six-sided die, crowds around it. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kumar_sonrasi_sokak` — Kumar Sonrası Sokak
- **Dosya:** `assets/images/backgrounds/kumar_sonrasi_sokak.png` · **Oran:** 16:9
- **Prompt:**
```
Night city alley after midnight, scattered lanterns, wet cobblestones, a fresh ash-grey scale mark drawn on a wall, a grey hooded silhouette vanishing around the corner. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `han_avlusu` — Han Avlusu
- **Dosya:** `assets/images/backgrounds/han_avlusu.png` · **Oran:** 16:9
- **Prompt:**
```
Small tavern courtyard at night with a single hanging lantern, three shadowed figures waiting in different corners (silhouettes), grey cold air, cobblestones. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `lonca_salonu` — Lonca Salonu
- **Dosya:** `assets/images/backgrounds/lonca_salonu.png` · **Oran:** 16:9
- **Prompt:**
```
Grand merchant guild hall with a high ceiling, red carpets, gold stamps of every city on the walls, a huge armchair at the far end, a large painting of a hooded figure on the wall. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `lonca_ambari` — Lonca Ambarı
- **Dosya:** `assets/images/backgrounds/lonca_ambari.png` · **Oran:** 16:9
- **Prompt:**
```
Dark guild warehouse stacked with crates of flour, salt and dried meat, dust in a shaft of moonlight, an ash-grey scale mark chalked beneath a crate, two guards outside the door. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `lonca_mahzeni_yolu` — Lonca Mahzeni Yolu
- **Dosya:** `assets/images/backgrounds/lonca_mahzeni_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
Damp stone staircase descending into the dark, bone-white handrails, guild marks on the walls shrinking as they go down, a faint cold light at the bottom, dripping water. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `lonca_mahzeni` — Lonca Mahzeni
- **Dosya:** `assets/images/backgrounds/lonca_mahzeni.png` · **Oran:** 16:9
- **Prompt:**
```
Vast circular vaulted guild cellar, iron strongboxes and grain sacks, a towering bone-carved door in the center (illegible lettering), two motionless guards, cold lantern light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `gizli_arsiv` — Gizli Arşiv
- **Dosya:** `assets/images/backgrounds/gizli_arsiv.png` · **Oran:** 16:9
- **Prompt:**
```
Endless corridors of towering shelves with leather-bound ledgers and bone boxes holding scrolls, warm oil-lamp glow, a thin old archivist sitting far in the aisle (silhouette), dust motes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `zar_sahipleri_odasi` — Zar Sahipleri Odası
- **Dosya:** `assets/images/backgrounds/zar_sahipleri_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
Small vaulted records room, a single table piled with thin dossiers, the wall studded with thirty-five nails each holding a small bone die fragment, cold candlelight. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `mahzen_koridoru` — Mahzen Koridoru
- **Dosya:** `assets/images/backgrounds/mahzen_koridoru.png` · **Oran:** 16:9
- **Prompt:**
```
Stone corridor with floor plates collapsing, iron spikes descending from the ceiling, lamps going out one by one, two guards at the far stairs (silhouettes), tense darkness. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `vael_gizli_odasi` — Vael'in Gizli Odası
- **Dosya:** `assets/images/backgrounds/vael_gizli_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
Opulent secret room with red candles, dark velvet curtains, a golden scale on a table with a bowl of grapes, a window showing smoke rising over the burning city. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yanan_lonca_salonu` — Yanan Lonca Salonu
- **Dosya:** `assets/images/backgrounds/yanan_lonca_salonu.png` · **Oran:** 16:9
- **Prompt:**
```
Grand guild hall in flames, burning red carpets, ash-grey hooded raiders pouring through a broken door, thick smoke and embers, a central figure with a scale chain. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yanan_sokaklar` — Yanan Sokaklar
- **Dosya:** `assets/images/backgrounds/yanan_sokaklar.png` · **Oran:** 16:9
- **Prompt:**
```
Medieval city streets on fire at night, overturned merchant carts, red scale marks drawn on doors, a small fountain still running beside a collapsed wagon, ash and embers. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kanalizasyon_girisi` — Kanalizasyon Girişi
- **Dosya:** `assets/images/backgrounds/kanalizasyon_girisi.png` · **Oran:** 16:9
- **Prompt:**
```
Under an old stone bridge an iron-barred sewer mouth, smuggler marks scratched on the walls, a broad-shouldered man with a pack sitting by the grate (silhouette), distant orange fire glow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `gizli_tunel` — Gizli Tünel
- **Dosya:** `assets/images/backgrounds/gizli_tunel.png` · **Oran:** 16:9
- **Prompt:**
```
Narrow wet smuggler tunnel with candle niches carved into the walls, rotting wooden stools, a small stall in a corner, dust falling from the ceiling, dim orange light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `tunelin_kuru_odasi` — Tünelin Kuru Odası
- **Dosya:** `assets/images/backgrounds/tunelin_kuru_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
Dry high-ceilinged stone room inside a tunnel, cushions on the floor, a glowing coal pan, tally marks scrawled on the wall in chalk, warm firelight against cold stone. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `orman_siniri_yolu` — Orman Sınırı Yolu
- **Dosya:** `assets/images/backgrounds/orman_siniri_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
Hilltop at dawn looking onto a vast wall of impossibly tall black-barked trees with intertwined branches, a lone cabin and herb stall in front, pale grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `fisilti_korusu_siniri` — Fısıltı Korusu'nun Sınırı
- **Dosya:** `assets/images/backgrounds/fisilti_korusu_siniri.png` · **Oran:** 16:9
- **Prompt:**
```
Edge of an enormous dark forest, thirty-six bone-white stakes in a line at the treeline, thirty-five topped with small bone dice, the last one blank and fresh with letters carving themselves, ominous whispering mist. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 3. Gün Portreleri (1:1) — 9

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/yoldas_pip.png` | Pip |
| 2 | `assets/images/portraits/bilgi_simsari_orlu.png` | Bilgi Simsarı Orlu |
| 3 | `assets/images/portraits/tilsim_tuccari_zehra.png` | Zehra |
| 4 | `assets/images/portraits/yoldas_darya.png` | Darya |
| 5 | `assets/images/portraits/yoldas_marn.png` | Marn |
| 6 | `assets/images/portraits/lonca_kethudasi_vael.png` | Lonca Kethüdası Vael |
| 7 | `assets/images/portraits/arsivci_lenor.png` | Arşivci Lenor |
| 8 | `assets/images/portraits/tunel_kacakcisi_bram.png` | Tünel Kaçakçısı Bram |
| 9 | `assets/images/portraits/ot_toplayici_ysolde.png` | Ot Toplayıcı Ysolde |

### `yoldas_pip` — Pip
- **Dosya:** `assets/images/portraits/yoldas_pip.png` · **Oran:** 1:1
- **Prompt:**
```
Small quick pickpocket child in a torn vest, wide mischievous grin, one eyebrow raised, dirty cheeks, alley-lantern light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `bilgi_simsari_orlu` — Bilgi Simsarı Orlu
- **Dosya:** `assets/images/portraits/bilgi_simsari_orlu.png` · **Oran:** 1:1
- **Prompt:**
```
Older-looking woman information broker with golden rimmed spectacles, a ledger in her hands, sharp calculating expression, candlelight from the side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `tilsim_tuccari_zehra` — Zehra
- **Dosya:** `assets/images/portraits/tilsim_tuccari_zehra.png` · **Oran:** 1:1
- **Prompt:**
```
Woman talisman merchant with bandaged forearms, bone charms hanging around her, silver price cards, calm honest stare, forge glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `yoldas_darya` — Darya
- **Dosya:** `assets/images/portraits/yoldas_darya.png` · **Oran:** 1:1
- **Prompt:**
```
Tall mercenary woman with a scar on her chin, red mercenary sash across her forehead, a sharpened knife, weary calm expression. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `yoldas_marn` — Marn
- **Dosya:** `assets/images/portraits/yoldas_marn.png` · **Oran:** 1:1
- **Prompt:**
```
Bespectacled bookkeeper with a torn jacket, ink-stained fingers, tired intelligent eyes, a small ledger in hand, gambling-hall lamplight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `lonca_kethudasi_vael` — Lonca Kethüdası Vael
- **Dosya:** `assets/images/portraits/lonca_kethudasi_vael.png` · **Oran:** 1:1
- **Prompt:**
```
Heavy-set guild master in a gold-trimmed kaftan, rings made of weighing-scale weights on his fingers, soft menacing smile, red carpet and gold light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `arsivci_lenor` — Arşivci Lenor
- **Dosya:** `assets/images/portraits/arsivci_lenor.png` · **Oran:** 1:1
- **Prompt:**
```
Gaunt elderly archivist, paper-pale skin, ink-blackened fingertips, a magnifying glass in hand, bony focused stare, oil-lamp light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `tunel_kacakcisi_bram` — Tünel Kaçakçısı Bram
- **Dosya:** `assets/images/portraits/tunel_kacakcisi_bram.png` · **Oran:** 1:1
- **Prompt:**
```
Broad-shouldered smuggler with a heavy pack, scarred hands, a copper-ringed wristband, stubborn flat expression, dim tunnel candlelight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `ot_toplayici_ysolde` — Ot Toplayıcı Ysolde
- **Dosya:** `assets/images/portraits/ot_toplayici_ysolde.png` · **Oran:** 1:1
- **Prompt:**
```
Young herbalist woman with leaf-green eyes and bark-like braided hair, earthy hands holding dried herbs, calm knowing gaze, pale dawn light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

# 4. Gün — Fısıltı Korusu: Hafıza ve Gölgeler

## 4. Gün Arka Planları (16:9) — 19

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/fisilti_korusu_ici.png` | Fısıldayan Ağaçlar |
| 2 | `assets/images/backgrounds/koru_eski_kamp.png` | Sönmüş Kamp |
| 3 | `assets/images/backgrounds/koru_rehber_kulubesi.png` | Elden'in Sığınağı |
| 4 | `assets/images/backgrounds/koru_yol_ayrimi.png` | Hafızanın Ayrımı |
| 5 | `assets/images/backgrounds/olu_mese_magarasi.png` | Ölü Meşe |
| 6 | `assets/images/backgrounds/kok_siginagi_ic.png` | Kök Sığınağı |
| 7 | `assets/images/backgrounds/koru_sanri.png` | Koru Sanrısı |
| 8 | `assets/images/backgrounds/kok_kilitli_kutu.png` | Kilitli Kutu |
| 9 | `assets/images/backgrounds/koru_konvoy_yolu.png` | Konvoy Yolu |
| 10 | `assets/images/backgrounds/koru_konvoy_kampi.png` | Konvoy Kampı |
| 11 | `assets/images/backgrounds/koru_spor_batagi.png` | Spor Bataklığı |
| 12 | `assets/images/backgrounds/koru_kamp_gecesi.png` | Koru Kamp Gecesi |
| 13 | `assets/images/backgrounds/koru_kemik_kokleri.png` | Kemik Kökleri |
| 14 | `assets/images/backgrounds/koru_cikisi.png` | Koru Çıkışı |
| 15 | `assets/images/backgrounds/kul_manastiri_gorunum.png` | Kül Manastırı'nın Gölgesi |
| 16 | `assets/images/backgrounds/dag_gecidi_yolu.png` | Dağ Geçidi Yolu |
| 17 | `assets/images/backgrounds/dag_gecidi_kampi.png` | Dağ Geçidi Kampı |
| 18 | `assets/images/backgrounds/koru_ucurum_gecidi.png` | Uçurum Geçidi |
| 19 | `assets/images/backgrounds/kul_manastiri_yamaci.png` | Devriye Pususu |

### `fisilti_korusu_ici` — Fısıldayan Ağaçlar
- **Dosya:** `assets/images/backgrounds/fisilti_korusu_ici.png` · **Oran:** 16:9
- **Prompt:**
```
Interior of an immense black-barked forest, canopy interlocked overhead so only thin green fog-light reaches the ground, mossy roots like knuckles, faint ghostly mouths of mist between trunks, a narrow trodden path. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_eski_kamp` — Sönmüş Kamp
- **Dosya:** `assets/images/backgrounds/koru_eski_kamp.png` · **Oran:** 16:9
- **Prompt:**
```
A small forest campsite with a fire gone cold but still faintly smouldering, a blackened pot in the ash, a leather water skin dripping, a big oak trunk with a deep circle of knife cuts carved into the bark (no readable writing), green gloom. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_rehber_kulubesi` — Elden'in Sığınağı
- **Dosya:** `assets/images/backgrounds/koru_rehber_kulubesi.png` · **Oran:** 16:9
- **Prompt:**
```
A hut built into the roots of a gigantic oak, roof of woven leaves and bark walls, a small lantern, a bone lute leaning on a stone seat outside, dappled green-grey light, strong sense of an old hermit home. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_yol_ayrimi` — Hafızanın Ayrımı
- **Dosya:** `assets/images/backgrounds/koru_yol_ayrimi.png` · **Oran:** 16:9
- **Prompt:**
```
A forest clearing where the path splits in two: on the right a dark root-lined tunnel leading downward, on the left churned mud with wheel ruts and drag marks of chains between trees, drifting mist, two diverging feelings of dread. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `olu_mese_magarasi` — Ölü Meşe
- **Dosya:** `assets/images/backgrounds/olu_mese_magarasi.png` · **Oran:** 16:9
- **Prompt:**
```
A colossal oak split down the middle by lightning long ago, dead and bone-pale, a cave mouth under its roots with faint smoke curling out, two sets of footprints in the mud, heavy grey sky above. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kok_siginagi_ic` — Kök Sığınağı
- **Dosya:** `assets/images/backgrounds/kok_siginagi_ic.png` · **Oran:** 16:9
- **Prompt:**
```
A hidden cave under tree roots, a leaf-and-straw bed, a single candle stub, half-finished charcoal map sketches pinned to the walls (no readable writing), a bloody rag, tense intimate hideout, warm candle against deep umber shadow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_sanri` — Koru Sanrısı
- **Dosya:** `assets/images/backgrounds/koru_sanri.png` · **Oran:** 16:9
- **Prompt:**
```
A pale green spectral light in a root-hollow, the dim outline of a standing woman made of mist and light with no shadow on the ground, hanging roots like curtains, dream-like and unsettling, no clear face. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kok_kilitli_kutu` — Kilitli Kutu
- **Dosya:** `assets/images/backgrounds/kok_kilitli_kutu.png` · **Oran:** 16:9
- **Prompt:**
```
The deepest end of a root cave, a rusted iron chest half-buried in roots with a corroded lock, thirty-six small notches scratched in its lid, dripping water, one faint beam of grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_konvoy_yolu` — Konvoy Yolu
- **Dosya:** `assets/images/backgrounds/koru_konvoy_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
A narrow forest road low with branches, deep wheel ruts and chain drag marks in black mud, a torn scrap of cloth on a bramble, distant faint torchlight between trunks. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_konvoy_kampi` — Konvoy Kampı
- **Dosya:** `assets/images/backgrounds/koru_konvoy_kampi.png` · **Oran:** 16:9
- **Prompt:**
```
A ring of trees holding a night camp: two covered prison wagons in the centre, shackled captives huddled in silhouette, ash-grey hooded guards with torches posted around, heavy shadow, smoke haze. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_spor_batagi` — Spor Bataklığı
- **Dosya:** `assets/images/backgrounds/koru_spor_batagi.png` · **Oran:** 16:9
- **Prompt:**
```
Forest floor covered in luminous green spore clouds drifting between trunks, a half-buried body in rusted armour at the path edge seen only as a shape, sickly toxic light, claustrophobic. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_kamp_gecesi` — Koru Kamp Gecesi
- **Dosya:** `assets/images/backgrounds/koru_kamp_gecesi.png` · **Oran:** 16:9
- **Prompt:**
```
A small night clearing with a modest campfire, trees leaning in, soft orange firelight on roots and leaves, deep blue-black shadow, an intimate tired mood, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_kemik_kokleri` — Kemik Kökleri
- **Dosya:** `assets/images/backgrounds/koru_kemik_kokleri.png` · **Oran:** 16:9
- **Prompt:**
```
Ground splitting open as thick bone-white roots burst out and knot into a huge guardian shape with a round knotted head and long spiked arms, forest gloom, faint green glow in the cracks, terrifying scale. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_cikisi` — Koru Çıkışı
- **Dosya:** `assets/images/backgrounds/koru_cikisi.png` · **Oran:** 16:9
- **Prompt:**
```
The edge of the great forest where trees thin out into a cold stone slope under a low grey sky, dark mountain mass far above, thin clean air, a feeling of release and dread. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_manastiri_gorunum` — Kül Manastırı'nın Gölgesi
- **Dosya:** `assets/images/backgrounds/kul_manastiri_gorunum.png` · **Oran:** 16:9
- **Prompt:**
```
A bare windy hillside under black cliffs, at the very top a jagged black monastery with a thick column of smoke rising straight into the sky, a small patrol of ash-cloaked figures tiny on the slope. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `dag_gecidi_yolu` — Dağ Geçidi Yolu
- **Dosya:** `assets/images/backgrounds/dag_gecidi_yolu.png` · **Oran:** 16:9
- **Prompt:**
```
A frozen mountain pass path, thin snow line, wind-whipped rocks on both sides, an old abandoned campfire under a rock overhang, a chalk arrow on a boulder (no text), freezing blue-grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `dag_gecidi_kampi` — Dağ Geçidi Kampı
- **Dosya:** `assets/images/backgrounds/dag_gecidi_kampi.png` · **Oran:** 16:9
- **Prompt:**
```
A small sheltered hollow under a rock overhang with a tiny fire flickering inside, starless sky, in the distance a smoking monastery lit red by its own fires, cold deep blue night. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `koru_ucurum_gecidi` — Uçurum Geçidi
- **Dosya:** `assets/images/backgrounds/koru_ucurum_gecidi.png` · **Oran:** 16:9
- **Prompt:**
```
A ravine ten paces wide on a mountain slope, a rotten frayed rope bridge hung across, river noise far below, mist rising, wooden slats half missing, vertigo composition. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kul_manastiri_yamaci` — Devriye Pususu
- **Dosya:** `assets/images/backgrounds/kul_manastiri_yamaci.png` · **Oran:** 16:9
- **Prompt:**
```
A rocky slope near a monastery, a shallow rock hollow with shadows, three ash-grey hooded figures with bone-white swords closing in from different sides (silhouettes), wind-driven ash, tense ambush composition. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 4. Gün Portreleri (1:1) — 4

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/kor_ozan_elden.png` | Kör Ozan Elden |
| 2 | `assets/images/portraits/mira_sanrisi.png` | Mira Sanrısı |
| 3 | `assets/images/portraits/murit_komutan_hesper.png` | Komutan Hesper |
| 4 | `assets/images/portraits/tas_ustasi_halvard.png` | Taş Ustası Halvard |

### `kor_ozan_elden` — Kör Ozan Elden
- **Dosya:** `assets/images/portraits/kor_ozan_elden.png` · **Oran:** 1:1
- **Prompt:**
```
Elderly blind minstrel with a cloth blindfold over his eyes, long grey beard, weathered leaf-green cloak, a bone lute held near his chest, gentle knowing smile, green forest-gloom light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `mira_sanrisi` — Mira Sanrısı
- **Dosya:** `assets/images/portraits/mira_sanrisi.png` · **Oran:** 1:1
- **Prompt:**
```
Spectral woman with a pale cracked line running down her left cheek from temple to jaw, translucent, soft green mist where her shadow should be, a faint inhuman stillness in her eyes, ghostly light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `murit_komutan_hesper` — Komutan Hesper
- **Dosya:** `assets/images/portraits/murit_komutan_hesper.png` · **Oran:** 1:1
- **Prompt:**
```
Stern woman commander in an ash-grey cloak over dark plate armour, close-cropped hair, a clean-shaven resolute face, holding a list scroll tucked at her belt, a flicker of reluctance in her eyes, torchlight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `tas_ustasi_halvard` — Taş Ustası Halvard
- **Dosya:** `assets/images/portraits/tas_ustasi_halvard.png` · **Oran:** 1:1
- **Prompt:**
```
Old stonemason with a bandaged arm, thick forearms, sharp stubborn eyes, stone-dust in grey whiskers, a mallet at his belt, firelight from one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

# 5. Gün — Kül Manastırı: Kefaret ve Hakikat

## 5. Gün Arka Planları (16:9) — 21

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/kul_yamaci.png` | Kül Yamacı |
| 2 | `assets/images/backgrounds/manastir_gozlem.png` | Manastırın Üç Kapısı |
| 3 | `assets/images/backgrounds/kemik_ocagi_baca.png` | Kemik Ocağı Bacası |
| 4 | `assets/images/backgrounds/hacilar_kapisi.png` | Hacılar Kapısı |
| 5 | `assets/images/backgrounds/eski_su_sarnici.png` | Eski Su Sarnıcı |
| 6 | `assets/images/backgrounds/manastir_avlusu.png` | Manastır Avlusu |
| 7 | `assets/images/backgrounds/manastir_revir.png` | Revir |
| 8 | `assets/images/backgrounds/manastir_yan_koridor.png` | Yan Koridor |
| 9 | `assets/images/backgrounds/sevra_odasi.png` | Sevra'nın Odası |
| 10 | `assets/images/backgrounds/arsiv_inis.png` | Arşiv'e İniş |
| 11 | `assets/images/backgrounds/arsiv_koridoru.png` | Arşiv Koridoru |
| 12 | `assets/images/backgrounds/tablet_salonu.png` | Tablet Salonu |
| 13 | `assets/images/backgrounds/heykel_odasi.png` | Heykel Odası |
| 14 | `assets/images/backgrounds/ilk_muhur_odasi.png` | İlk Mühür Odası |
| 15 | `assets/images/backgrounds/arsiv_muhur_odasi.png` | Mühür Nişi |
| 16 | `assets/images/backgrounds/manastir_kacis.png` | Küller İçinde Kaçış |
| 17 | `assets/images/backgrounds/manastir_catilar.png` | Çatılar |
| 18 | `assets/images/backgrounds/manastir_kapi_arka.png` | Arka Kapı |
| 19 | `assets/images/backgrounds/manastir_disi.png` | Manastırın Dışı |
| 20 | `assets/images/backgrounds/kirik_kopru_yamaci.png` | Kırık Köprü Yamacı |
| 21 | `assets/images/backgrounds/kirik_kopru_kampi.png` | Köprü Kemeri Kampı |

### `kul_yamaci` — Kül Yamacı
- **Dosya:** `assets/images/backgrounds/kul_yamaci.png` · **Oran:** 16:9
- **Prompt:**
```
A steep slope under falling ash like grey snow, a smuggler wagon piled with sacks and crates leaning against a rock, a lone figure on its seat (silhouette), black monastery looming above through the haze. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_gozlem` — Manastırın Üç Kapısı
- **Dosya:** `assets/images/backgrounds/manastir_gozlem.png` · **Oran:** 16:9
- **Prompt:**
```
View up at a black-stone monastery on a cliff: chimney stacks of a bone furnace smoking at the side, a pilgrims gate with a queue of tiny figures, and an iron grate of an old cistern at the foot of the slope, cold grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kemik_ocagi_baca` — Kemik Ocağı Bacası
- **Dosya:** `assets/images/backgrounds/kemik_ocagi_baca.png` · **Oran:** 16:9
- **Prompt:**
```
The inside of a narrow soot-black chimney shaft glowing faintly orange from below, bone dust on every ledge, heat shimmer, claustrophobic vertical composition, no people. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `hacilar_kapisi` — Hacılar Kapısı
- **Dosya:** `assets/images/backgrounds/hacilar_kapisi.png` · **Oran:** 16:9
- **Prompt:**
```
A tall black stone monastery gate with two sentries checking a slow line of hooded pilgrims holding bone rosaries, falling ash, torch glow, solemn oppressive atmosphere. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `eski_su_sarnici` — Eski Su Sarnıcı
- **Dosya:** `assets/images/backgrounds/eski_su_sarnici.png` · **Oran:** 16:9
- **Prompt:**
```
A rusted iron grate half-sunk into a hillside covering the dark mouth of an old cistern, black cold water below, green slime on the stones, a corroded lock chain. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_avlusu` — Manastır Avlusu
- **Dosya:** `assets/images/backgrounds/manastir_avlusu.png` · **Oran:** 16:9
- **Prompt:**
```
A grey stone monastery courtyard with a dry fountain in the middle, rows of hooded acolytes praying in line, women with sick children at the edges, ash on the paving, heavy sky. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_revir` — Revir
- **Dosya:** `assets/images/backgrounds/manastir_revir.png` · **Oran:** 16:9
- **Prompt:**
```
A long low infirmary ward lined with straw beds of the sick, sparse candlelight, a healer bent over a bed with dried herbs hanging overhead (silhouette), steam from a cauldron, somber and sorrowful. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_yan_koridor` — Yan Koridor
- **Dosya:** `assets/images/backgrounds/manastir_yan_koridor.png` · **Oran:** 16:9
- **Prompt:**
```
A dark narrow stone corridor lit by a single torch, a lone figure waiting at the far end in an ash-grey cloak (silhouette), cold drafts, moisture on the walls. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `sevra_odasi` — Sevra'nın Odası
- **Dosya:** `assets/images/backgrounds/sevra_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
A bare monastic cell with one bed, a single candle, a small child-sized bone rosary hanging on the wall, a stair going down in the corner, stark ascetic mood, warm candle against deep shadow. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `arsiv_inis` — Arşiv'e İniş
- **Dosya:** `assets/images/backgrounds/arsiv_inis.png` · **Oran:** 16:9
- **Prompt:**
```
A spiral stone staircase descending into the dark, walls scratched with repeated tally marks (no readable words), colder with each turn, a heavy stone hatch at the bottom with three notches. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `arsiv_koridoru` — Arşiv Koridoru
- **Dosya:** `assets/images/backgrounds/arsiv_koridoru.png` · **Oran:** 16:9
- **Prompt:**
```
An endless corridor of shelves filled with numbered clay tablets, each with a tiny tag, thick undisturbed dust, a faint cold lantern light, a fork leading left and right. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `tablet_salonu` — Tablet Salonu
- **Dosya:** `assets/images/backgrounds/tablet_salonu.png` · **Oran:** 16:9
- **Prompt:**
```
A wide underground hall with a long stone table covered in clay tablets arranged in rows, faint carved symbols on them (no readable text), cold lantern light, dust motes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `heykel_odasi` — Heykel Odası
- **Dosya:** `assets/images/backgrounds/heykel_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
A semicircle of thirty-five stone statues with closed eyes and arms at their sides, each with a thin crack running down the left cheek, the thirty-sixth plinth empty, cold blue-grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `ilk_muhur_odasi` — İlk Mühür Odası
- **Dosya:** `assets/images/backgrounds/ilk_muhur_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
A small round hidden chamber with a smooth obsidian slab in the centre bearing three columns of carved glyphs (abstract, unreadable), a faint cold glow, perfect silence. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `arsiv_muhur_odasi` — Mühür Nişi
- **Dosya:** `assets/images/backgrounds/arsiv_muhur_odasi.png` · **Oran:** 16:9
- **Prompt:**
```
A small alcove in a stone wall holding a heavy guild seal on a velvet cushion, a faint red chalk arrow and fresh blood stain on the floor beside it, tense hush. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_kacis` — Küller İçinde Kaçış
- **Dosya:** `assets/images/backgrounds/manastir_kacis.png` · **Oran:** 16:9
- **Prompt:**
```
Monastery corridors filling with smoke, torches thrown onto wooden roofs, silhouettes of acolytes running, orange-red glow against black, chaos and heat. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_catilar` — Çatılar
- **Dosya:** `assets/images/backgrounds/manastir_catilar.png` · **Oran:** 16:9
- **Prompt:**
```
Steep ash-covered monastery rooftops at dawn, tiles slick with grey soot, the courtyard far below, smoke-lined sky, a precarious gap between two roofs. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_kapi_arka` — Arka Kapı
- **Dosya:** `assets/images/backgrounds/manastir_kapi_arka.png` · **Oran:** 16:9
- **Prompt:**
```
A small iron back gate at the top of a winding stair, a woman in a dark hood holding a ring of keys (silhouette), orange torch glow behind her, bitter cold wind. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `manastir_disi` — Manastırın Dışı
- **Dosya:** `assets/images/backgrounds/manastir_disi.png` · **Oran:** 16:9
- **Prompt:**
```
A bleak slick-stone slope descending from the monastery in the first grey light, a distant fading sound of bells implied by dust in the air, thin cold wind, ash on rocks. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kirik_kopru_yamaci` — Kırık Köprü Yamacı
- **Dosya:** `assets/images/backgrounds/kirik_kopru_yamaci.png` · **Oran:** 16:9
- **Prompt:**
```
A river valley at dusk, a half-collapsed stone bridge over a dark river, beyond it the enormous black tower piercing the sky with lit windows like eyes, mist on the water. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kirik_kopru_kampi` — Köprü Kemeri Kampı
- **Dosya:** `assets/images/backgrounds/kirik_kopru_kampi.png` · **Oran:** 16:9
- **Prompt:**
```
A tiny campfire under a dark bridge arch, the black tower looming in the sky above, reflected faintly in the river, cold blue night with one warm orange point. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 5. Gün Portreleri (1:1) — 4

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/gezgin_kacakci_dagar.png` | Gezgin Kaçakçı Dağar |
| 2 | `assets/images/portraits/murit_rahip_tamsin.png` | Rahip Tamsin |
| 3 | `assets/images/portraits/sifaci_yelda.png` | Şifacı Yelda |
| 4 | `assets/images/portraits/basrahip_sesi.png` | Başrahip |

### `gezgin_kacakci_dagar` — Gezgin Kaçakçı Dağar
- **Dosya:** `assets/images/portraits/gezgin_kacakci_dagar.png` · **Oran:** 1:1
- **Prompt:**
```
Sly middle-aged wagon smuggler with a wide-brimmed hat, an ash-powdered coat, a dry half-smile, many leather pouches on his belt, grey daylight. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `murit_rahip_tamsin` — Rahip Tamsin
- **Dosya:** `assets/images/portraits/murit_rahip_tamsin.png` · **Oran:** 1:1
- **Prompt:**
```
Tired young monastery priest in an ash-grey robe, shaved head, hollow cheeks, honest worried eyes, a bone rosary wrapped around his wrist, candle glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `sifaci_yelda` — Şifacı Yelda
- **Dosya:** `assets/images/portraits/sifaci_yelda.png` · **Oran:** 1:1
- **Prompt:**
```
Middle-aged healer woman with a headcloth tied back, forearms stained green from herbs, bags under her eyes, a steady compassionate stare, steam rising behind her. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `basrahip_sesi` — Başrahip
- **Dosya:** `assets/images/portraits/basrahip_sesi.png` · **Oran:** 1:1
- **Prompt:**
```
Ancient blind high priest with milk-white eyes, thin pale skin like old paper, an ash-grey high collar, a bone crown etched with thin cracks, cold majestic stillness, hard top-down light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

# 6. Gün — Kırık Köprü: Savaş ve Bedel

## 6. Gün Arka Planları (16:9) — 13

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/kirik_kopru_sabahi.png` | Kırık Köprü Sabahı |
| 2 | `assets/images/backgrounds/savas_kampi.png` | Savaş Kampı |
| 3 | `assets/images/backgrounds/halk_meclisi.png` | Halk Meclisi |
| 4 | `assets/images/backgrounds/lonca_ordugah.png` | Lonca Ordugâhı |
| 5 | `assets/images/backgrounds/kirik_kopru_orta.png` | Köprünün Ortası |
| 6 | `assets/images/backgrounds/halk_barikati.png` | Halk Barikatı |
| 7 | `assets/images/backgrounds/ucurum_zincirleri.png` | Uçurum Zincirleri |
| 8 | `assets/images/backgrounds/kule_temelleri.png` | Kule Temelleri |
| 9 | `assets/images/backgrounds/kule_avlusu_girisi.png` | Köprünün Ötesi |
| 10 | `assets/images/backgrounds/kule_avlusu.png` | Kule Avlusu |
| 11 | `assets/images/backgrounds/kule_kapisi.png` | Kule Kapısı |
| 12 | `assets/images/backgrounds/kule_ici_giris.png` | Kapı Mühürleniyor |
| 13 | `assets/images/backgrounds/kule_siginagi.png` | Merdiven Altı Sığınağı |

### `kirik_kopru_sabahi` — Kırık Köprü Sabahı
- **Dosya:** `assets/images/backgrounds/kirik_kopru_sabahi.png` · **Oran:** 16:9
- **Prompt:**
```
Dawn fog rising from a half-collapsed stone bridge, three armies facing each other at its ends: ash-cloaked acolytes on the tower side, gleaming mercenaries with a banner on one bank, a crowd of ragged peasants on the other, tense stand-off. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `savas_kampi` — Savaş Kampı
- **Dosya:** `assets/images/backgrounds/savas_kampi.png` · **Oran:** 16:9
- **Prompt:**
```
A war camp of dried-mud trenches and torn tents, women dividing bread, old men sharpening spears, smoke from small fires, heavy morning light, determined and weary mood. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `halk_meclisi` — Halk Meclisi
- **Dosya:** `assets/images/backgrounds/halk_meclisi.png` · **Oran:** 16:9
- **Prompt:**
```
A bonfire in the centre of a camp encircled by hundreds of faces in the firelight, a figure with raised hands at the fire (silhouette), a hush before a vote, warm orange against cold dark. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `lonca_ordugah` — Lonca Ordugâhı
- **Dosya:** `assets/images/backgrounds/lonca_ordugah.png` · **Oran:** 16:9
- **Prompt:**
```
An orderly mercenary camp, tidy tents and gleaming helmets, a command tent with a table of maps in front, a gold-trimmed banner, cold precision, grey light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kirik_kopru_orta` — Köprünün Ortası
- **Dosya:** `assets/images/backgrounds/kirik_kopru_orta.png` · **Oran:** 16:9
- **Prompt:**
```
The middle of a broken bridge, a line of armoured soldiers pushing a crowd, broken planks over a deep drop, chain links on the stones, chaotic, desperate. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `halk_barikati` — Halk Barikatı
- **Dosya:** `assets/images/backgrounds/halk_barikati.png` · **Oran:** 16:9
- **Prompt:**
```
A barricade of planks, bone chains and spears on a bridge end, rows of ash-cloaked defenders behind it, a crowd with improvised weapons advancing, arrows in the air. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `ucurum_zincirleri` — Uçurum Zincirleri
- **Dosya:** `assets/images/backgrounds/ucurum_zincirleri.png` · **Oran:** 16:9
- **Prompt:**
```
Under a collapsed bridge, ancient iron chains dangling over a black abyss, storm winds, frost on the links, a tiny figure climbing them (silhouette), vertigo. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_temelleri` — Kule Temelleri
- **Dosya:** `assets/images/backgrounds/kule_temelleri.png` · **Oran:** 16:9
- **Prompt:**
```
A stone platform at the foot of a tower of colossal black stone, an old iron-bound door set in the wall with its bolt drawn from inside, wind through the opening, sheer vertical wall above. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_avlusu_girisi` — Köprünün Ötesi
- **Dosya:** `assets/images/backgrounds/kule_avlusu_girisi.png` · **Oran:** 16:9
- **Prompt:**
```
A wide grey paved approach to the tower courtyard, ash blowing, silent, an empty fountain at the end, two stone sentinels flanking the entrance. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_avlusu` — Kule Avlusu
- **Dosya:** `assets/images/backgrounds/kule_avlusu.png` · **Oran:** 16:9
- **Prompt:**
```
The tower courtyard: wide grey flagstones, a broken fountain in the middle, towering black walls on every side, a lone figure standing by the fountain (silhouette), pale shadowless light. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_kapisi` — Kule Kapısı
- **Dosya:** `assets/images/backgrounds/kule_kapisi.png` · **Oran:** 16:9
- **Prompt:**
```
A massive black tower gate closing from the sides, stone grinding, a thin strip of light between the doors, rushing silhouettes in front of it, urgent dramatic tension. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_ici_giris` — Kapı Mühürleniyor
- **Dosya:** `assets/images/backgrounds/kule_ici_giris.png` · **Oran:** 16:9
- **Prompt:**
```
The inside of a tower entrance as huge doors seal shut, dust falling, a spiral stair rising into darkness, absolute stillness after chaos. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_siginagi` — Merdiven Altı Sığınağı
- **Dosya:** `assets/images/backgrounds/kule_siginagi.png` · **Oran:** 16:9
- **Prompt:**
```
A small quiet nook beneath a spiral stair inside the tower, a tiny fire, two shadows sitting close, warm light on pale stone, a rare moment of peace. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 6. Gün Portreleri (1:1) — 4

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/halk_sozcusu_ilke.png` | Halk Sözcüsü İlke |
| 2 | `assets/images/portraits/vael_kule_onunde.png` | Vael (savaş kampı) |
| 3 | `assets/images/portraits/tas_muhafizi.png` | Taş Muhafızı |
| 4 | `assets/images/portraits/mira.png` | Mira |

### `halk_sozcusu_ilke` — Halk Sözcüsü İlke
- **Dosya:** `assets/images/portraits/halk_sozcusu_ilke.png` · **Oran:** 1:1
- **Prompt:**
```
Broad-shouldered woman spokesperson of a peasant army, hair tied with a rag, mud on her cheek, hands calloused, a fierce practical expression, campfire glow. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `vael_kule_onunde` — Vael (savaş kampı)
- **Dosya:** `assets/images/portraits/vael_kule_onunde.png` · **Oran:** 1:1
- **Prompt:**
```
Heavy-set guild master in a gold-trimmed kaftan now worn under a dull steel gorget, rings made of scale weights on each finger, a soft menacing smile, command-tent lamp light. Same face and build as Vael in the day 3 portrait. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `tas_muhafizi` — Taş Muhafızı
- **Dosya:** `assets/images/portraits/tas_muhafizi.png` · **Oran:** 1:1
- **Prompt:**
```
Towering stone guardian statue-man, face of smooth grey stone with closed eyelids and a thin crack down the cheek, bone-white armour plates fused to his body, dust on his shoulders, cold overhead light. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

### `mira` — Mira
- **Dosya:** `assets/images/portraits/mira.png` · **Oran:** 1:1
- **Prompt:**
```
Woman in her early thirties with a pale cracked line running down her left cheek from temple to jaw, tired intelligent eyes, short dark hair roughly cut, patched travelling cloak, wounded but unbroken; the same face as the protagonist, a mirror image, warm candlelight from one side. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```

---

# 7. Gün — Siyah Kule: Kaderin Son Atışı

## 7. Gün Arka Planları (16:9) — 11

| # | Dosya | Mekan |
| :-: | :--- | :--- |
| 1 | `assets/images/backgrounds/siyah_kule_ic.png` | Siyah Kule'nin İçi |
| 2 | `assets/images/backgrounds/yanki_odasi_koy.png` | Külköy Yankısı |
| 3 | `assets/images/backgrounds/yanki_odasi_batak.png` | Bataklık Yankısı |
| 4 | `assets/images/backgrounds/yanki_odasi_sehir.png` | Şehir Yankısı |
| 5 | `assets/images/backgrounds/kule_zirve_oncesi.png` | Zirve Öncesi Sahanlık |
| 6 | `assets/images/backgrounds/zirve_merdiveni.png` | Zirve Merdiveni |
| 7 | `assets/images/backgrounds/hukum_salonu.png` | Hüküm Salonu |
| 8 | `assets/images/backgrounds/final_olum.png` | Final: Kurbanın Ölümü |
| 9 | `assets/images/backgrounds/final_dongu.png` | Final: Sonsuz Döngü |
| 10 | `assets/images/backgrounds/final_huzur.png` | Final: Huzurlu Dönüş |
| 11 | `assets/images/backgrounds/final_gercek.png` | Final: Asıl Hikâye Başlıyor |

### `siyah_kule_ic` — Siyah Kule'nin İçi
- **Dosya:** `assets/images/backgrounds/siyah_kule_ic.png` · **Oran:** 16:9
- **Prompt:**
```
Inside a black tower: a spiral of staircases folding over themselves like a cut shell, windows showing skies of different eras, rows of frozen stone masks on the walls with closed eyes. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yanki_odasi_koy` — Külköy Yankısı
- **Dosya:** `assets/images/backgrounds/yanki_odasi_koy.png` · **Oran:** 16:9
- **Prompt:**
```
A ghostly village square built of mist: burned roofs, ash figures standing as if listening, a woman sobbing in the dream-haze, everything soft and sorrowful. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yanki_odasi_batak` — Bataklık Yankısı
- **Dosya:** `assets/images/backgrounds/yanki_odasi_batak.png` · **Oran:** 16:9
- **Prompt:**
```
A room made of swamp fog and still black water, faint outlines of a cloaked woman and a hunter, faint lantern glow, dreamlike echo of earlier days. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `yanki_odasi_sehir` — Şehir Yankısı
- **Dosya:** `assets/images/backgrounds/yanki_odasi_sehir.png` · **Oran:** 16:9
- **Prompt:**
```
A hall of golden dust and hazy market stalls from a vanished city, faint figures with scale chains and weights, merchants as translucent shapes, warm gold fading to grey. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `kule_zirve_oncesi` — Zirve Öncesi Sahanlık
- **Dosya:** `assets/images/backgrounds/kule_zirve_oncesi.png` · **Oran:** 16:9
- **Prompt:**
```
The last landing before the summit: a towering stone guardian two storeys high with closed eyes blocking the stair, cracked flagstones, cold air from above, tense stand-off. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `zirve_merdiveni` — Zirve Merdiveni
- **Dosya:** `assets/images/backgrounds/zirve_merdiveni.png` · **Oran:** 16:9
- **Prompt:**
```
A half-ruined landing on the final stair of the tower, a candle in a niche, bandages and a water skin on the floor, a wounded woman resting (silhouette), a quiet before the end. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `hukum_salonu` — Hüküm Salonu
- **Dosya:** `assets/images/backgrounds/hukum_salonu.png` · **Oran:** 16:9
- **Prompt:**
```
A vast open-domed chamber at the tower summit with a giant rotating obsidian sphere at its centre, thirty-five of its faces glowing pale gold and the thirty-sixth a shattered black void, hundreds of shadows on the walls, awe and dread. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `final_olum` — Final: Kurbanın Ölümü
- **Dosya:** `assets/images/backgrounds/final_olum.png` · **Oran:** 16:9
- **Prompt:**
```
A stone altar at the tower summit with a figure locked onto it seen only as a quiet silhouette, pale gold light withdrawing from the sphere, a lone woman descending a long stair into fog far below. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `final_dongu` — Final: Sonsuz Döngü
- **Dosya:** `assets/images/backgrounds/final_dongu.png` · **Oran:** 16:9
- **Prompt:**
```
A cold stone floor and a faint small cottage window, a faint warm bone die on the ground, grey dawn, the exact feeling of waking up again at the start, a tiny folded paper on the floor (no text). Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `final_huzur` — Final: Huzurlu Dönüş
- **Dosya:** `assets/images/backgrounds/final_huzur.png` · **Oran:** 16:9
- **Prompt:**
```
A black tower crumbling in the distance, a clean green valley opening beyond ash fields, soft golden dawn light, tiny silhouettes walking together across a meadow, bittersweet peace. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

### `final_gercek` — Final: Asıl Hikâye Başlıyor
- **Dosya:** `assets/images/backgrounds/final_gercek.png` · **Oran:** 16:9
- **Prompt:**
```
A tower summit looking out at the horizon where distant towers burn with orange fires across a vast darkening plain, the sky tearing open at the edge with a new colour, a sense of beginning. Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Wide cinematic landscape composition, 16:9 aspect ratio.
```

## 7. Gün Portreleri (1:1) — 1

| # | Dosya | Karakter |
| :-: | :--- | :--- |
| 1 | `assets/images/portraits/hukum_tasi.png` | Otuz Altı Yüzlü Hüküm |

### `hukum_tasi` — Otuz Altı Yüzlü Hüküm
- **Dosya:** `assets/images/portraits/hukum_tasi.png` · **Oran:** 1:1
- **Prompt:**
```
A giant polished obsidian sphere with thirty-six faceted faces, thirty-five glowing soft gold and one shattered into a black void, floating in dark misty space, centred composition, no face, no human figure. Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame. ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image. Square composition, 1:1 aspect ratio.
```
