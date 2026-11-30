#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""docs/ASSET_PROMPTS.md dosyasını assets/data/day*.json içindeki kimliklerden üretir.

Kullanım: python3 scripts/gen_asset_prompts.py
Yeni gün eklenince: aşağıdaki DAY_DESC sözlüğüne o günün yeni background_id / character_id
tanımlarını ekle ve betiği yeniden çalıştır (stil blokları sabittir).
"""
import glob
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BG_STYLE = 'Dark medieval oil painting, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, single warm light source against heavy shadow, chiaroscuro, drifting fog and ash, Flemish/Baroque tenebrism, painterly, no text, no watermark, no modern elements, no people unless stated'
PT_STYLE = 'Dark medieval oil painting portrait, grim low-fantasy Drakmor setting, thick visible impasto brushstrokes, craquelure canvas texture, desaturated ash-grey palette with muted ochre, rust and deep umber, dramatic chiaroscuro from a single warm side light, head-and-shoulders bust, centered face, dark foggy blurred background, Flemish/Baroque tenebrism, painterly, no text, no watermark, no frame'

DESC_D1 = {
    'kulube_ici_gece': ('backgrounds', "Hero's hut at night, Kül Köyü", 'Cramped plague-village hut interior at night, cold dead hearth, bundles of dried sage hanging from rafters, a broken wooden chest, a single guttering tallow candle, faint ghostly whispers in the dark corners, dream-haze.'),
    'kul_koyu_kulube_ici': ('backgrounds', 'Hut interior by day', 'The same cramped hut by grey daylight leaking through shuttered slats, cold hearth, dried sage bundles, splintered chest, loose floorboards revealing a hidden cache, dust motes.'),
    'kul_koyu_sokak': ('backgrounds', 'Marked Street', 'Narrow ash-covered village street, doors marked with white chalk crosses, a flock of crows on thatched roofs, mud and grey ash on the ground, oppressive overcast sky, no people.'),
    'kul_koyu_kuyu': ('backgrounds', 'Village Square Well', 'Ash-covered stone well in an empty village square, a ring of fog hovering over the well mouth, mossy stones, a frayed rope hanging, falling ash flakes, grey tones.'),
    'yanik_saban_hani': ('backgrounds', 'Burnt Plough Inn', 'Dim medieval tavern interior, weak orange hearth glow, burnt plough iron hung above the door, rough wooden tables, a few silent hooded travelers in shadow, smoke haze.'),
    'hald_kulubesi': ('backgrounds', "Hald's Hut", 'Small moss-roofed hut behind an abandoned church, warm orange hearth light inside, herb bundles and dried fruit, bone-button cloak on a peg, herbal steam.'),
    'kul_koyu_mezarlik': ('backgrounds', 'Kül Village Cemetery', 'Village graveyard at the edge of town, fresh turned earth, offering bowls of milk, bread and honey on graves, a leaning shovel, leaning wooden markers, grey fog.'),
    'terk_edilmis_degirmen': ('backgrounds', 'Abandoned Mill', 'Derelict watermill beside a grey stream, half-buried rotting mill wheel, a clear spring eye in the stones, a rusted animal trap in the weeds, dead trees, dull light.'),
    'sis_yolu': ('backgrounds', 'Fog Road', 'Dirt road swallowed by thick white-grey fog, a silent queue of hooded travelers fading into the mist, whispering shapes, almost monochrome, faint lantern glow.'),
    'eski_tas_kopru': ('backgrounds', 'Old Stone Bridge and Border Post', 'Ancient bone-curved stone bridge over a fog-choked river, a guard post with three sentries holding red torches, stone arch, cold grey-blue mist, ominous grey light.'),
    'kul_ovasi': ('backgrounds', 'Ash Plain and Old Caravan Road', 'Vast grey steaming ash plain, skeletal dead trees, the old caravan road scarring the land like a wound, wild onions and sparse wheat, bleak overcast horizon.'),
    'kervan_enkazi': ('backgrounds', 'Caravan Wreck', "Overturned burnt wagons on an ash plain, carved warning text 'wait for those who come out of the mist' scratched into charred wood (render as illegible scratches), a plundered supply crate, scattered coins."),
    'kul_ovasi_gece': ('backgrounds', 'Ash Plain at Night', 'The ash plain under a starless night sky, faint cold moonlight on grey dunes, dead trees silhouettes, drifting ash, deep blues and blacks, a distant faint orange glow on the horizon.'),
    'kamp_atesi': ('backgrounds', "Sister Sevra's Campfire", 'A lone campfire in the dark ash plain, orange flames, ash and bone dust in the air, an overturned wagon silhouette, a stewpot over the fire, a hooded figure seen only as a silhouette.'),
    'sisli_bataklik_siniri': ('backgrounds', 'Edge of the Misty Swamp', 'Edge of a foggy bogland, rotting reeds, black still water, old stone marker on a muddy path, a faint blue lantern glow, a clear spring, grey-blue mist.'),
    'terk_edilmis_gozcu_kulesi': ('backgrounds', 'Abandoned Watchtower', 'Mossy ruined watchtower like a rotten tooth, spiral stairs visible through broken walls, bone-white scratched names carved on stone, dim grey light at the top, swamp fog around the base.'),
    'cocuk_tilda': ('portraits', 'Tilda — poor village girl', 'Thin young peasant girl about ten, muddy ragged dress, oversized haunted eyes beyond her years, dirty cheeks, hopeful yet wary expression.'),
    'hanci_borga': ('portraits', 'Borga — innkeeper', 'Broad-shouldered stout woman innkeeper, forearms blackened like charcoal, sharp watchful eyes, sardonic low-lipped expression, soot-smudged apron, warm hearth light on one side.'),
    'yasli_hald': ('portraits', 'Elder Hald — blind elder', 'Very old man, milky-white blind eyes, deep wrinkles, wispy white hair, robe fastened with bone buttons, gentle riddling expression, herb-steam haze.'),
    'mezarci_oss': ('portraits', 'Oss — gravedigger', 'Gaunt gravedigger, missing teeth, bone-white hair, weathered grey skin, holding a shovel over his shoulder, dry mocking smirk, grave-soil on his clothes.'),
    'ciftci_garrik': ('portraits', 'Garrik — feverish farmer', "Farmer with flushed fevered face, cracked lips, bound hands at the frame's edge, desperate pleading eyes, sweat-soaked hair, torn linen shirt, red torchlight on face."),
    'muhafiz_kaptan_varn': ('portraits', 'Captain Varn — border guard captain', 'Stern guard captain, fur mantle over shoulders, sharp piercing gaze, scarred jaw, dented steel gorget, cold commanding expression, faint grey light on one side.'),
    'rahibe_sevra': ('portraits', 'Sister Sevra — Shroud Sister', 'Woman in her thirties, half-shaved head, a balance-scale sign drawn on her forehead in ash and bone dust, a rosary of bone chips in her hand, hooded dark robe, dry calculating gaze, campfire glow.'),
}

DESC_D2_BG = {'batak_tahta_yol': ('Zehirli Su Yolları', 'Rotting wooden boardwalk over oily green-grey poisoned water, dead fish and yellow-green foam on the surface, a weathered warning sign reading do-not-drink (illegible scrawl), thick fog.'), 'karantina_isaret_taslari': ('Karantina İşaret Taşları', 'Whitewashed quarantine boundary stones each marked with a faded red closed-eye sign, burnt hut skeletons with doors nailed shut from outside, a sack tied to a stone, grey fog.'), 'kayikci_iskelesi': ('Kayıkçı İskelesi', 'Decayed wooden pier jutting into black water, a smuggler boat with stacked sealed crates, a lantern hanging from a pole, thin mist, no people.'), 'karsi_kiyi_kampi': ('Karşı Kıyı Kampı', 'Famine refugee camp on a swamp shore, ash-darkened tents, a large bubbling cauldron over a smoky fire, silhouettes of huddled families, grey sky.'), 'batak_rehber_kulubesi': ("Rehber Yuna'nın Kulübesi", 'Small hut on stilts above swamp water, frog bones chiming under the roof, a hanging lantern at the door, reeds and fog around.'), 'karantina_barikati': ('Karantina Barikatı', 'Wooden boardwalk blocked by a sharp-staked barricade, three sentries in fur cloaks holding torches, plague-warning banners, murky fog.'), 'curuk_sazlik': ('Çürük Sazlıklar', 'Half-sunken rotten walkway through tall dead reeds, sickly yellow poison mist, a corpse tangled in the reeds clutching a sack (shown only as a shape).'), 'kara_su_kanali': ('Kara Su Kanalı', 'Wide black canal where a collapsed bridge ends, a moored rowboat, far bank barely visible in fog, faint ripples suggesting something beneath.'), 'kitlik_pazari': ('Kıtlık Pazarı', 'Derelict barge turned into a market, half a dozen shabby stalls with sacks of food, hanging lanterns, grim merchants in shadow, famine-era mood.'), 'veba_evi': ('Veba Evi', 'Long plague house with a door marked in red lime, rows of tally notches on the wall, a veiled sister ladling soup into wooden bowls, cold grey light.'), 'batak_gece_kulubesi': ('Avcı Kulübesi (gece)', 'Crooked-roofed hunter hut on stilts at night, damp cold hearth, black swamp water gulping outside, single dim candle, deep blues and umber.'), 'karantina_kapisi_yolu': ('Karantina Kapısı Yolu', 'Stone road lined by wooden scaffolds with rows of skulls on poles, distant quarantine gate with watch fires in the fog, endless queue silhouettes.'), 'karantina_kapisi': ('Karantina Kapısı', 'Massive black stone gate with two towers and an iron-toothed portcullis, bone-carved word above the arch (illegible), a long snaking queue, sentry torches.'), 'kapi_ardi_avlusu': ('Kapı Ardı Avlusu', 'Spiked-stone waiting courtyard behind the quarantine gate, a dry fountain surrounded by huddled travelers, chalk queue numbers on the walls, an infirmary stall in the corner.'), 'derin_bataklik': ('Derin Bataklık', 'Deep swamp tunnel of reeds taller than a man, oily flat water, swarms of insects, far-off sunken bell tower faintly visible, claustrophobic.'), 'batik_sapel_girisi': ('Batık Şapel Girişi', 'Half-submerged chapel with a leaning bell tower, mossy stone steps descending into the water, blind dark windows, an old woman gutting fish on the stairs (small, silhouette).'), 'batik_sapel_ici': ("Batık Şapel'in Nefi", 'Flooded chapel nave waist-deep in water, floating pews and upside-down crosses, an altar with thirty-six candle sockets, bone-dust writing on the walls, floating candle wax glow.'), 'sapel_mahzeni': ('Şapel Mahzeni', 'Dry stone crypt beneath a chapel, shelves of bottles with rolled scrolls, a stone table with a thick cracked ledger bearing a scale emblem, cold lantern light.'), 'sapel_cati_odasi': ('Şapel Çatı Odası', 'Attic room in a ruined chapel, crooked beam, mossy bed, glowing coal pan, window showing three grey lights approaching across dark water.'), 'kul_muridi_pusu': ("Kül Müritleri'nin Pusu Yeri", 'Chapel doorway at dawn, three ash-grey hooded figures with white bone gloves seemingly standing on the water, a scale chain on the central figure, bone-tipped spears, cold mist.'), 'kervan_yolu_cikisi': ('Kervan Yolu Çıkışı', 'End of the swamp meeting a hard dry grey caravan road, three wagons with a canvas awning and a campfire, distant thin line of city walls.'), 'kervan_kavsagi_yolu': ('Kervan Kavşağı Yolu', 'Wide trampled caravan road crowded with merchants, carts, cold children at fires, an old well on the roadside, a huge city wall shadow ahead.'), 'kervan_kavsagi_surlari': ('Kervan Kavşağı Surları', 'Immense black city walls with grey banners on each tower and an enormous gate, crowds of merchants and refugees queuing, a wanted notice nailed beside the gate, a lone figure standing atop the wall.')}

DESC_D2_PT = {'kayikci_dorn': ('Kayıkçı Dorn', 'Smuggler boatman with a copper ring in one ear, a hooked boat pole, tobacco-stained beard, wet leather apron, wry guarded smile.'), 'rehber_yuna': ('Rehber Yuna', 'Young woman swamp guide with short cropped hair, muddy boots, a charm of frog bones at her neck, measured steady gaze.'), 'muhafiz_pell': ('Muhafız Pell', 'Weary quarantine guard with a cloth mask over his mouth, tired irritated eyes, damp fur mantle, sense of heavy duty.'), 'yargic_orwen': ('Yargıç Orwen', 'Thin gaunt judge in a red fur robe, wooden gavel in hand, a brass scale beside him, cold sharp bone-structured face.'), 'bekci_ilse': ('Bekçi İlse', 'Elderly keeper woman in a wet fur wrap, fish-scale flecked hands, bird-thin bones, a kind yet menacing smile.'), 'murit_vesk': ('Vesk', 'Hooded envoy in ash-grey cloak, face painted with ash, a balance-scale chain at his neck, white bone gloves, soft persuasive gaze.'), 'kervanci_sabe': ('Kervancı Sabe', 'Caravan trader woman with a hat pulled low over her eyes, a friendly thief-like grin, dusty mantle.')}

# kimlik -> (ad, tanım). Gün 1 tanımları DESC_D1'den ((tür, ad, tanım)) birleştirilir.
BG_DESC = {k: (v[1], v[2]) for k, v in DESC_D1.items() if v[0] == "backgrounds"}
PT_DESC = {k: (v[1], v[2]) for k, v in DESC_D1.items() if v[0] == "portraits"}
BG_DESC.update(DESC_D2_BG)
PT_DESC.update(DESC_D2_PT)
# --- 3. Gün tanımları (gen_day3.py ile birlikte eklenir) ---
BG_DESC_EXTRA = {'kervan_kavsagi_kapi_ici': ('Kervan Kavşağı (kapı içi)', 'Crowded medieval merchant-city entrance just inside a massive dark gate, banners of guilds, wanted notices pasted on every wall, steaming food stalls, golden lantern light against a grey sky.'), 'ilan_duvari': ('Arananlar Duvarı', 'Long stone wall covered in layered wanted posters with a red-ink notice at the top, two stern sentries inspecting palms, a small stall hanging hooded cloaks, grim street light.'), 'altin_meydan': ('Altın Meydan', 'Busy medieval market square with a tall bronze weighing tower in the center, guild banners, steaming cauldron stalls, crowds of merchants, warm gold light through smoke.'), 'bilgi_simsari_odasi': ("Bilgi Simsarı'nın Odası", 'Narrow cluttered room above a candle shop, twelve small bells hanging at the door, a desk piled with ledgers, golden spectacles on the desk, warm candlelight, secrets and paper.'), 'altin_kadeh_hani': ('Altın Kadeh Hanı', 'Warm opulent tavern interior with hundreds of small brass goblets hanging from the ceiling, long wooden bar, a roaring hearth, a hooded man alone in the shadows.'), 'tilsim_carsisi': ('Tılsım Çarşısı', 'Narrow alley bazaar of talisman and blade sellers, bone charms and claw necklaces hung on walls, curved daggers, silver price cards, sparks from a forge, orange-grey light.'), 'yeralti_kapisi': ('Yeraltı Kapısı', 'A door covered with fishing nets in a tight alley, a scale-and-die mark carved above it, a tall mercenary woman on a high stool sharpening a knife (silhouette), dim lantern.'), 'kader_masasi_salonu': ('Kader Masası Salonu', 'Vast underground gambling hall lit by hundreds of oil lamps, smoky haze, many dice tables, at the center a heavy black stone table with a giant thirty-six-sided die, crowds around it.'), 'kumar_sonrasi_sokak': ('Kumar Sonrası Sokak', 'Night city alley after midnight, scattered lanterns, wet cobblestones, a fresh ash-grey scale mark drawn on a wall, a grey hooded silhouette vanishing around the corner.'), 'han_avlusu': ('Han Avlusu', 'Small tavern courtyard at night with a single hanging lantern, three shadowed figures waiting in different corners (silhouettes), grey cold air, cobblestones.'), 'lonca_salonu': ('Lonca Salonu', 'Grand merchant guild hall with a high ceiling, red carpets, gold stamps of every city on the walls, a huge armchair at the far end, a large painting of a hooded figure on the wall.'), 'lonca_ambari': ('Lonca Ambarı', 'Dark guild warehouse stacked with crates of flour, salt and dried meat, dust in a shaft of moonlight, an ash-grey scale mark chalked beneath a crate, two guards outside the door.'), 'lonca_mahzeni_yolu': ('Lonca Mahzeni Yolu', 'Damp stone staircase descending into the dark, bone-white handrails, guild marks on the walls shrinking as they go down, a faint cold light at the bottom, dripping water.'), 'lonca_mahzeni': ('Lonca Mahzeni', 'Vast circular vaulted guild cellar, iron strongboxes and grain sacks, a towering bone-carved door in the center (illegible lettering), two motionless guards, cold lantern light.'), 'gizli_arsiv': ('Gizli Arşiv', 'Endless corridors of towering shelves with leather-bound ledgers and bone boxes holding scrolls, warm oil-lamp glow, a thin old archivist sitting far in the aisle (silhouette), dust motes.'), 'zar_sahipleri_odasi': ('Zar Sahipleri Odası', 'Small vaulted records room, a single table piled with thin dossiers, the wall studded with thirty-five nails each holding a small bone die fragment, cold candlelight.'), 'mahzen_koridoru': ('Mahzen Koridoru', 'Stone corridor with floor plates collapsing, iron spikes descending from the ceiling, lamps going out one by one, two guards at the far stairs (silhouettes), tense darkness.'), 'vael_gizli_odasi': ("Vael'in Gizli Odası", 'Opulent secret room with red candles, dark velvet curtains, a golden scale on a table with a bowl of grapes, a window showing smoke rising over the burning city.'), 'yanan_lonca_salonu': ('Yanan Lonca Salonu', 'Grand guild hall in flames, burning red carpets, ash-grey hooded raiders pouring through a broken door, thick smoke and embers, a central figure with a scale chain.'), 'yanan_sokaklar': ('Yanan Sokaklar', 'Medieval city streets on fire at night, overturned merchant carts, red scale marks drawn on doors, a small fountain still running beside a collapsed wagon, ash and embers.'), 'kanalizasyon_girisi': ('Kanalizasyon Girişi', 'Under an old stone bridge an iron-barred sewer mouth, smuggler marks scratched on the walls, a broad-shouldered man with a pack sitting by the grate (silhouette), distant orange fire glow.'), 'gizli_tunel': ('Gizli Tünel', 'Narrow wet smuggler tunnel with candle niches carved into the walls, rotting wooden stools, a small stall in a corner, dust falling from the ceiling, dim orange light.'), 'tunelin_kuru_odasi': ('Tünelin Kuru Odası', 'Dry high-ceilinged stone room inside a tunnel, cushions on the floor, a glowing coal pan, tally marks scrawled on the wall in chalk, warm firelight against cold stone.'), 'orman_siniri_yolu': ('Orman Sınırı Yolu', 'Hilltop at dawn looking onto a vast wall of impossibly tall black-barked trees with intertwined branches, a lone cabin and herb stall in front, pale grey light.'), 'fisilti_korusu_siniri': ("Fısıltı Korusu'nun Sınırı", 'Edge of an enormous dark forest, thirty-six bone-white stakes in a line at the treeline, thirty-five topped with small bone dice, the last one blank and fresh with letters carving themselves, ominous whispering mist.')}
PT_DESC_EXTRA = {'bilgi_simsari_orlu': ('Bilgi Simsarı Orlu', 'Older-looking woman information broker with golden rimmed spectacles, a ledger in her hands, sharp calculating expression, candlelight from the side.'), 'tilsim_tuccari_zehra': ('Zehra', 'Woman talisman merchant with bandaged forearms, bone charms hanging around her, silver price cards, calm honest stare, forge glow.'), 'yoldas_darya': ('Darya', 'Tall mercenary woman with a scar on her chin, red mercenary sash across her forehead, a sharpened knife, weary calm expression.'), 'yoldas_pip': ('Pip', 'Small quick pickpocket child in a torn vest, wide mischievous grin, one eyebrow raised, dirty cheeks, alley-lantern light.'), 'yoldas_marn': ('Marn', 'Bespectacled bookkeeper with a torn jacket, ink-stained fingers, tired intelligent eyes, a small ledger in hand, gambling-hall lamplight.'), 'lonca_kethudasi_vael': ('Lonca Kethüdası Vael', 'Heavy-set guild master in a gold-trimmed kaftan, rings made of weighing-scale weights on his fingers, soft menacing smile, red carpet and gold light.'), 'arsivci_lenor': ('Arşivci Lenor', 'Gaunt elderly archivist, paper-pale skin, ink-blackened fingertips, a magnifying glass in hand, bony focused stare, oil-lamp light.'), 'tunel_kacakcisi_bram': ('Tünel Kaçakçısı Bram', 'Broad-shouldered smuggler with a heavy pack, scarred hands, a copper-ringed wristband, stubborn flat expression, dim tunnel candlelight.'), 'ot_toplayici_ysolde': ('Ot Toplayıcı Ysolde', 'Young herbalist woman with leaf-green eyes and bark-like braided hair, earthy hands holding dried herbs, calm knowing gaze, pale dawn light.')}
BG_DESC.update(BG_DESC_EXTRA)
PT_DESC.update(PT_DESC_EXTRA)

# --- 4–7. Gün tanımları (FAZ: görsel hattı) ---
BG_D4 = {
    'fisilti_korusu_ici': ('Fısıldayan Ağaçlar', 'Interior of an immense black-barked forest, canopy interlocked overhead so only thin green fog-light reaches the ground, mossy roots like knuckles, faint ghostly mouths of mist between trunks, a narrow trodden path.'),
    'koru_eski_kamp': ('Sönmüş Kamp', 'A small forest campsite with a fire gone cold but still faintly smouldering, a blackened pot in the ash, a leather water skin dripping, a big oak trunk with a deep circle of knife cuts carved into the bark (no readable writing), green gloom.'),
    'koru_rehber_kulubesi': ("Elden'in Sığınağı", 'A hut built into the roots of a gigantic oak, roof of woven leaves and bark walls, a small lantern, a bone lute leaning on a stone seat outside, dappled green-grey light, strong sense of an old hermit home.'),
    'koru_yol_ayrimi': ('Hafızanın Ayrımı', 'A forest clearing where the path splits in two: on the right a dark root-lined tunnel leading downward, on the left churned mud with wheel ruts and drag marks of chains between trees, drifting mist, two diverging feelings of dread.'),
    'olu_mese_magarasi': ('Ölü Meşe', 'A colossal oak split down the middle by lightning long ago, dead and bone-pale, a cave mouth under its roots with faint smoke curling out, two sets of footprints in the mud, heavy grey sky above.'),
    'kok_siginagi_ic': ('Kök Sığınağı', 'A hidden cave under tree roots, a leaf-and-straw bed, a single candle stub, half-finished charcoal map sketches pinned to the walls (no readable writing), a bloody rag, tense intimate hideout, warm candle against deep umber shadow.'),
    'koru_sanri': ('Koru Sanrısı', 'A pale green spectral light in a root-hollow, the dim outline of a standing woman made of mist and light with no shadow on the ground, hanging roots like curtains, dream-like and unsettling, no clear face.'),
    'kok_kilitli_kutu': ('Kilitli Kutu', 'The deepest end of a root cave, a rusted iron chest half-buried in roots with a corroded lock, thirty-six small notches scratched in its lid, dripping water, one faint beam of grey light.'),
    'koru_konvoy_yolu': ('Konvoy Yolu', 'A narrow forest road low with branches, deep wheel ruts and chain drag marks in black mud, a torn scrap of cloth on a bramble, distant faint torchlight between trunks.'),
    'koru_konvoy_kampi': ('Konvoy Kampı', 'A ring of trees holding a night camp: two covered prison wagons in the centre, shackled captives huddled in silhouette, ash-grey hooded guards with torches posted around, heavy shadow, smoke haze.'),
    'koru_spor_batagi': ('Spor Bataklığı', 'Forest floor covered in luminous green spore clouds drifting between trunks, a half-buried body in rusted armour at the path edge seen only as a shape, sickly toxic light, claustrophobic.'),
    'koru_kamp_gecesi': ('Koru Kamp Gecesi', 'A small night clearing with a modest campfire, trees leaning in, soft orange firelight on roots and leaves, deep blue-black shadow, an intimate tired mood, no people.'),
    'koru_kemik_kokleri': ('Kemik Kökleri', 'Ground splitting open as thick bone-white roots burst out and knot into a huge guardian shape with a round knotted head and long spiked arms, forest gloom, faint green glow in the cracks, terrifying scale.'),
    'koru_cikisi': ('Koru Çıkışı', 'The edge of the great forest where trees thin out into a cold stone slope under a low grey sky, dark mountain mass far above, thin clean air, a feeling of release and dread.'),
    'kul_manastiri_gorunum': ("Kül Manastırı'nın Gölgesi", 'A bare windy hillside under black cliffs, at the very top a jagged black monastery with a thick column of smoke rising straight into the sky, a small patrol of ash-cloaked figures tiny on the slope.'),
    'dag_gecidi_yolu': ('Dağ Geçidi Yolu', 'A frozen mountain pass path, thin snow line, wind-whipped rocks on both sides, an old abandoned campfire under a rock overhang, a chalk arrow on a boulder (no text), freezing blue-grey light.'),
    'dag_gecidi_kampi': ('Dağ Geçidi Kampı', 'A small sheltered hollow under a rock overhang with a tiny fire flickering inside, starless sky, in the distance a smoking monastery lit red by its own fires, cold deep blue night.'),
    'koru_ucurum_gecidi': ('Uçurum Geçidi', 'A ravine ten paces wide on a mountain slope, a rotten frayed rope bridge hung across, river noise far below, mist rising, wooden slats half missing, vertigo composition.'),
    'kul_manastiri_yamaci': ('Devriye Pususu', 'A rocky slope near a monastery, a shallow rock hollow with shadows, three ash-grey hooded figures with bone-white swords closing in from different sides (silhouettes), wind-driven ash, tense ambush composition.'),
}
BG_D5 = {
    'kul_yamaci': ('Kül Yamacı', 'A steep slope under falling ash like grey snow, a smuggler wagon piled with sacks and crates leaning against a rock, a lone figure on its seat (silhouette), black monastery looming above through the haze.'),
    'manastir_gozlem': ('Manastırın Üç Kapısı', 'View up at a black-stone monastery on a cliff: chimney stacks of a bone furnace smoking at the side, a pilgrims gate with a queue of tiny figures, and an iron grate of an old cistern at the foot of the slope, cold grey light.'),
    'kemik_ocagi_baca': ('Kemik Ocağı Bacası', 'The inside of a narrow soot-black chimney shaft glowing faintly orange from below, bone dust on every ledge, heat shimmer, claustrophobic vertical composition, no people.'),
    'hacilar_kapisi': ('Hacılar Kapısı', 'A tall black stone monastery gate with two sentries checking a slow line of hooded pilgrims holding bone rosaries, falling ash, torch glow, solemn oppressive atmosphere.'),
    'eski_su_sarnici': ('Eski Su Sarnıcı', 'A rusted iron grate half-sunk into a hillside covering the dark mouth of an old cistern, black cold water below, green slime on the stones, a corroded lock chain.'),
    'manastir_avlusu': ('Manastır Avlusu', 'A grey stone monastery courtyard with a dry fountain in the middle, rows of hooded acolytes praying in line, women with sick children at the edges, ash on the paving, heavy sky.'),
    'manastir_revir': ('Revir', 'A long low infirmary ward lined with straw beds of the sick, sparse candlelight, a healer bent over a bed with dried herbs hanging overhead (silhouette), steam from a cauldron, somber and sorrowful.'),
    'manastir_yan_koridor': ('Yan Koridor', 'A dark narrow stone corridor lit by a single torch, a lone figure waiting at the far end in an ash-grey cloak (silhouette), cold drafts, moisture on the walls.'),
    'sevra_odasi': ("Sevra'nın Odası", 'A bare monastic cell with one bed, a single candle, a small child-sized bone rosary hanging on the wall, a stair going down in the corner, stark ascetic mood, warm candle against deep shadow.'),
    'arsiv_inis': ("Arşiv'e İniş", 'A spiral stone staircase descending into the dark, walls scratched with repeated tally marks (no readable words), colder with each turn, a heavy stone hatch at the bottom with three notches.'),
    'arsiv_koridoru': ('Arşiv Koridoru', 'An endless corridor of shelves filled with numbered clay tablets, each with a tiny tag, thick undisturbed dust, a faint cold lantern light, a fork leading left and right.'),
    'tablet_salonu': ('Tablet Salonu', 'A wide underground hall with a long stone table covered in clay tablets arranged in rows, faint carved symbols on them (no readable text), cold lantern light, dust motes.'),
    'heykel_odasi': ('Heykel Odası', 'A semicircle of thirty-five stone statues with closed eyes and arms at their sides, each with a thin crack running down the left cheek, the thirty-sixth plinth empty, cold blue-grey light.'),
    'ilk_muhur_odasi': ('İlk Mühür Odası', 'A small round hidden chamber with a smooth obsidian slab in the centre bearing three columns of carved glyphs (abstract, unreadable), a faint cold glow, perfect silence.'),
    'arsiv_muhur_odasi': ('Mühür Nişi', 'A small alcove in a stone wall holding a heavy guild seal on a velvet cushion, a faint red chalk arrow and fresh blood stain on the floor beside it, tense hush.'),
    'manastir_kacis': ('Küller İçinde Kaçış', 'Monastery corridors filling with smoke, torches thrown onto wooden roofs, silhouettes of acolytes running, orange-red glow against black, chaos and heat.'),
    'manastir_catilar': ('Çatılar', 'Steep ash-covered monastery rooftops at dawn, tiles slick with grey soot, the courtyard far below, smoke-lined sky, a precarious gap between two roofs.'),
    'manastir_kapi_arka': ('Arka Kapı', 'A small iron back gate at the top of a winding stair, a woman in a dark hood holding a ring of keys (silhouette), orange torch glow behind her, bitter cold wind.'),
    'manastir_disi': ('Manastırın Dışı', 'A bleak slick-stone slope descending from the monastery in the first grey light, a distant fading sound of bells implied by dust in the air, thin cold wind, ash on rocks.'),
    'kirik_kopru_yamaci': ('Kırık Köprü Yamacı', 'A river valley at dusk, a half-collapsed stone bridge over a dark river, beyond it the enormous black tower piercing the sky with lit windows like eyes, mist on the water.'),
    'kirik_kopru_kampi': ('Köprü Kemeri Kampı', 'A tiny campfire under a dark bridge arch, the black tower looming in the sky above, reflected faintly in the river, cold blue night with one warm orange point.'),
}
BG_D6 = {
    'kirik_kopru_sabahi': ('Kırık Köprü Sabahı', 'Dawn fog rising from a half-collapsed stone bridge, three armies facing each other at its ends: ash-cloaked acolytes on the tower side, gleaming mercenaries with a banner on one bank, a crowd of ragged peasants on the other, tense stand-off.'),
    'savas_kampi': ('Savaş Kampı', 'A war camp of dried-mud trenches and torn tents, women dividing bread, old men sharpening spears, smoke from small fires, heavy morning light, determined and weary mood.'),
    'halk_meclisi': ('Halk Meclisi', 'A bonfire in the centre of a camp encircled by hundreds of faces in the firelight, a figure with raised hands at the fire (silhouette), a hush before a vote, warm orange against cold dark.'),
    'lonca_ordugah': ('Lonca Ordugâhı', 'An orderly mercenary camp, tidy tents and gleaming helmets, a command tent with a table of maps in front, a gold-trimmed banner, cold precision, grey light.'),
    'kirik_kopru_orta': ('Köprünün Ortası', 'The middle of a broken bridge, a line of armoured soldiers pushing a crowd, broken planks over a deep drop, chain links on the stones, chaotic, desperate.'),
    'halk_barikati': ('Halk Barikatı', 'A barricade of planks, bone chains and spears on a bridge end, rows of ash-cloaked defenders behind it, a crowd with improvised weapons advancing, arrows in the air.'),
    'ucurum_zincirleri': ('Uçurum Zincirleri', 'Under a collapsed bridge, ancient iron chains dangling over a black abyss, storm winds, frost on the links, a tiny figure climbing them (silhouette), vertigo.'),
    'kule_temelleri': ('Kule Temelleri', 'A stone platform at the foot of a tower of colossal black stone, an old iron-bound door set in the wall with its bolt drawn from inside, wind through the opening, sheer vertical wall above.'),
    'kule_avlusu_girisi': ('Köprünün Ötesi', 'A wide grey paved approach to the tower courtyard, ash blowing, silent, an empty fountain at the end, two stone sentinels flanking the entrance.'),
    'kule_avlusu': ('Kule Avlusu', 'The tower courtyard: wide grey flagstones, a broken fountain in the middle, towering black walls on every side, a lone figure standing by the fountain (silhouette), pale shadowless light.'),
    'kule_kapisi': ('Kule Kapısı', 'A massive black tower gate closing from the sides, stone grinding, a thin strip of light between the doors, rushing silhouettes in front of it, urgent dramatic tension.'),
    'kule_ici_giris': ('Kapı Mühürleniyor', 'The inside of a tower entrance as huge doors seal shut, dust falling, a spiral stair rising into darkness, absolute stillness after chaos.'),
    'kule_siginagi': ('Merdiven Altı Sığınağı', 'A small quiet nook beneath a spiral stair inside the tower, a tiny fire, two shadows sitting close, warm light on pale stone, a rare moment of peace.'),
}
BG_D7 = {
    'siyah_kule_ic': ("Siyah Kule'nin İçi", 'Inside a black tower: a spiral of staircases folding over themselves like a cut shell, windows showing skies of different eras, rows of frozen stone masks on the walls with closed eyes.'),
    'yanki_odasi_koy': ('Külköy Yankısı', 'A ghostly village square built of mist: burned roofs, ash figures standing as if listening, a woman sobbing in the dream-haze, everything soft and sorrowful.'),
    'yanki_odasi_batak': ('Bataklık Yankısı', 'A room made of swamp fog and still black water, faint outlines of a cloaked woman and a hunter, faint lantern glow, dreamlike echo of earlier days.'),
    'yanki_odasi_sehir': ('Şehir Yankısı', 'A hall of golden dust and hazy market stalls from a vanished city, faint figures with scale chains and weights, merchants as translucent shapes, warm gold fading to grey.'),
    'kule_zirve_oncesi': ('Zirve Öncesi Sahanlık', 'The last landing before the summit: a towering stone guardian two storeys high with closed eyes blocking the stair, cracked flagstones, cold air from above, tense stand-off.'),
    'zirve_merdiveni': ('Zirve Merdiveni', 'A half-ruined landing on the final stair of the tower, a candle in a niche, bandages and a water skin on the floor, a wounded woman resting (silhouette), a quiet before the end.'),
    'hukum_salonu': ('Hüküm Salonu', 'A vast open-domed chamber at the tower summit with a giant rotating obsidian sphere at its centre, thirty-five of its faces glowing pale gold and the thirty-sixth a shattered black void, hundreds of shadows on the walls, awe and dread.'),
    'final_olum': ('Final: Kurbanın Ölümü', 'A stone altar at the tower summit with a figure locked onto it seen only as a quiet silhouette, pale gold light withdrawing from the sphere, a lone woman descending a long stair into fog far below.'),
    'final_dongu': ('Final: Sonsuz Döngü', 'A cold stone floor and a faint small cottage window, a faint warm bone die on the ground, grey dawn, the exact feeling of waking up again at the start, a tiny folded paper on the floor (no text).'),
    'final_huzur': ('Final: Huzurlu Dönüş', 'A black tower crumbling in the distance, a clean green valley opening beyond ash fields, soft golden dawn light, tiny silhouettes walking together across a meadow, bittersweet peace.'),
    'final_gercek': ('Final: Asıl Hikâye Başlıyor', 'A tower summit looking out at the horizon where distant towers burn with orange fires across a vast darkening plain, the sky tearing open at the edge with a new colour, a sense of beginning.'),
}
PT_D4_7 = {
    'kor_ozan_elden': ('Kör Ozan Elden', 'Elderly blind minstrel with a cloth blindfold over his eyes, long grey beard, weathered leaf-green cloak, a bone lute held near his chest, gentle knowing smile, green forest-gloom light.'),
    'mira_sanrisi': ('Mira Sanrısı', 'Spectral woman with a pale cracked line running down her left cheek from temple to jaw, translucent, soft green mist where her shadow should be, a faint inhuman stillness in her eyes, ghostly light.'),
    'murit_komutan_hesper': ('Komutan Hesper', 'Stern woman commander in an ash-grey cloak over dark plate armour, close-cropped hair, a clean-shaven resolute face, holding a list scroll tucked at her belt, a flicker of reluctance in her eyes, torchlight.'),
    'tas_ustasi_halvard': ('Taş Ustası Halvard', 'Old stonemason with a bandaged arm, thick forearms, sharp stubborn eyes, stone-dust in grey whiskers, a mallet at his belt, firelight from one side.'),
    'gezgin_kacakci_dagar': ('Gezgin Kaçakçı Dağar', 'Sly middle-aged wagon smuggler with a wide-brimmed hat, an ash-powdered coat, a dry half-smile, many leather pouches on his belt, grey daylight.'),
    'murit_rahip_tamsin': ('Rahip Tamsin', 'Tired young monastery priest in an ash-grey robe, shaved head, hollow cheeks, honest worried eyes, a bone rosary wrapped around his wrist, candle glow.'),
    'sifaci_yelda': ('Şifacı Yelda', 'Middle-aged healer woman with a headcloth tied back, forearms stained green from herbs, bags under her eyes, a steady compassionate stare, steam rising behind her.'),
    'basrahip_sesi': ('Başrahip', 'Ancient blind high priest with milk-white eyes, thin pale skin like old paper, an ash-grey high collar, a bone crown etched with thin cracks, cold majestic stillness, hard top-down light.'),
    'halk_sozcusu_ilke': ('Halk Sözcüsü İlke', 'Broad-shouldered woman spokesperson of a peasant army, hair tied with a rag, mud on her cheek, hands calloused, a fierce practical expression, campfire glow.'),
    'vael_kule_onunde': ('Vael (savaş kampı)', 'Heavy-set guild master in a gold-trimmed kaftan now worn under a dull steel gorget, rings made of scale weights on each finger, a soft menacing smile, command-tent lamp light. Same face and build as Vael in the day 3 portrait.'),
    'tas_muhafizi': ('Taş Muhafızı', 'Towering stone guardian statue-man, face of smooth grey stone with closed eyelids and a thin crack down the cheek, bone-white armour plates fused to his body, dust on his shoulders, cold overhead light.'),
    'mira': ('Mira', 'Woman in her early thirties with a pale cracked line running down her left cheek from temple to jaw, tired intelligent eyes, short dark hair roughly cut, patched travelling cloak, wounded but unbroken; the same face as the protagonist, a mirror image, warm candlelight from one side.'),
    'hukum_tasi': ('Otuz Altı Yüzlü Hüküm', 'A giant polished obsidian sphere with thirty-six faceted faces, thirty-five glowing soft gold and one shattered into a black void, floating in dark misty space, centred composition, no face, no human figure.'),
}
BG_DESC.update(BG_D4); BG_DESC.update(BG_D5); BG_DESC.update(BG_D6); BG_DESC.update(BG_D7)
PT_DESC.update(PT_D4_7)

NO_TEXT = 'ABSOLUTELY NO text, letters, writing, captions, signatures, watermarks, borders, frames or UI elements anywhere in the image.'

CHAR_CARDS = [
    ('Protagonist (no portrait)', 'Never shown as a portrait. When silhouetted: a thin cracked line runs down the LEFT cheek from temple to jaw; short dark hair; travel-worn cloak.'),
    ('Mira', 'The protagonist\'s sister and mirror image: same face, same cracked line on the left cheek, early thirties, short roughly cut dark hair, patched cloak. Her phantom (`mira_sanrisi`) is the same face but translucent and shadowless.'),
    ('Darya', 'Tall mercenary woman, scar on her chin, red sash across her forehead, sharpened knife, weary calm expression.'),
    ('Pip', 'Small quick child pickpocket (about twelve), torn vest, mischievous grin, one eyebrow raised, dirty cheeks.'),
    ('Marn', 'Bespectacled bookkeeper, torn jacket, ink-stained fingers, tired intelligent eyes, small ledger.'),
    ('Sevra', 'Woman in her thirties, half-shaved head, a balance-scale sign in ash on her forehead, bone-chip rosary, hooded dark robe, dry calculating gaze.'),
    ('Vesk', 'Hooded envoy in an ash-grey cloak, ash-painted face, balance-scale chain at his neck, white bone gloves, soft persuasive gaze.'),
    ('Vael', 'Heavy-set guild master, gold-trimmed kaftan, rings made of scale weights, soft menacing smile (steel gorget over the kaftan in the day 6 war camp).'),
]


def main():
    days = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "assets", "data", "day*.json"))):
        ch = json.load(open(path, encoding="utf-8"))
        days[ch["day"]] = ch
    seen_bg, seen_pt = {}, {}
    for day in sorted(days):
        for s in days[day]["scenes"]:
            seen_bg.setdefault(s["background_id"], day)
            if s.get("character_id"):
                seen_pt.setdefault(s["character_id"], day)
    miss = [k for k in list(seen_bg) if k not in BG_DESC] + [k for k in seen_pt if k not in PT_DESC]
    if miss:
        raise SystemExit(f"Tanımı eksik kimlikler: {miss}")

    o = ["# Görsel Üretim Listesi\n",
         f"> Kaynak: `assets/data/day*.json` + `docs/STORY_BIBLE.md`. {len(seen_bg)} arka plan, {len(seen_pt)} portre (kimlik ilk göründüğü günde listelenir). Dosyayı `python3 scripts/gen_asset_prompts.py` üretir.\n",
         "## Teknik Kurallar\n",
         "- **Arka planlar:** 16:9 yatay (ör. 1920×1080), PNG, `assets/images/backgrounds/<background_id>.png`. İnsan yok (aksi belirtilmedikçe); UI, portreyi sol altta üstüne bindirir, bu yüzden sol alt köşeyi sade bırak.",
         "- **Portreler:** 1:1 kare (ör. 1024×1024), PNG, `assets/images/portraits/<character_id>.png`.",
         "- Kahramanın portresi yoktur (`character_id: null`).",
         "- Her prompt = **sahneye özel tanım** + **sabit stil bloğu** + **NO_TEXT kuralı**. Stil bloğunu hiç değiştirme; tutarlılık için her görselde birebir kullan.",
         "- **Asla yazı/metin/çerçeve yok:** her prompt `" + NO_TEXT + "` cümlesini içerir (tabela, levha, rün ve harfler okunaksız çizgiler olarak çizilir).\n",
         "## Sabit Stil Blokları\n",
         "**BG_STYLE:**\n```\n" + BG_STYLE + "\n```\n",
         "**PORTRAIT_STYLE:**\n```\n" + PT_STYLE + "\n```\n",
         "**NO_TEXT (her prompta eklenir):**\n```\n" + NO_TEXT + "\n```\n",
         "## Karakter Tutarlılık Kartı\n", "Tekrar eden karakterlerin görünümü tüm portre ve sahne görsellerinde aynı kalmalıdır:\n"] + [f"- **{n}:** {d}" for n, d in CHAR_CARDS] + [""]
    for day in sorted(days):
        bgs = [k for k, d in seen_bg.items() if d == day]
        pts = [k for k, d in seen_pt.items() if d == day]
        if not bgs and not pts:
            continue
        o.append(f"---\n\n# {day}. Gün — {days[day]['day_title']}\n")
        if bgs:
            o += [f"## {day}. Gün Arka Planları (16:9) — {len(bgs)}\n", "| # | Dosya | Mekan |", "| :-: | :--- | :--- |"]
            for i, k in enumerate(bgs, 1):
                o.append(f"| {i} | `assets/images/backgrounds/{k}.png` | {BG_DESC[k][0]} |")
            o.append("")
            for k in bgs:
                n, d = BG_DESC[k]
                o += [f"### `{k}` — {n}", f"- **Dosya:** `assets/images/backgrounds/{k}.png` · **Oran:** 16:9", "- **Prompt:**", "```",
                      f"{d} {BG_STYLE}. {NO_TEXT} Wide cinematic landscape composition, 16:9 aspect ratio.", "```", ""]
        if pts:
            o += [f"## {day}. Gün Portreleri (1:1) — {len(pts)}\n", "| # | Dosya | Karakter |", "| :-: | :--- | :--- |"]
            for i, k in enumerate(pts, 1):
                o.append(f"| {i} | `assets/images/portraits/{k}.png` | {PT_DESC[k][0]} |")
            o.append("")
            for k in pts:
                n, d = PT_DESC[k]
                o += [f"### `{k}` — {n}", f"- **Dosya:** `assets/images/portraits/{k}.png` · **Oran:** 1:1", "- **Prompt:**", "```",
                      f"{d} {PT_STYLE}. {NO_TEXT} Square composition, 1:1 aspect ratio.", "```", ""]
    out = os.path.join(ROOT, "docs", "ASSET_PROMPTS.md")
    open(out, "w", encoding="utf-8").write("\n".join(o))
    print(f"ASSET_PROMPTS.md yazıldı: {len(seen_bg)} arka plan, {len(seen_pt)} portre")


if __name__ == "__main__":
    main()
