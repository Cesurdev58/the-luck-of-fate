# The Luck of Fate — Katı JSON Veri Şeması (`SCHEMA.md`)

Bu doküman, `assets/data/day1.json` ile `assets/data/day7.json` arasındaki tüm hikaye/bölüm dosyalarının uyması gereken **katı veri sözleşmesini** tanımlar. `lib/models/scene_model.dart` ayrıştırıcısı bu şemayı birebir uygular ve ihlallerde `FormatException` fırlatır.

---

## 1. Dosya Adlandırma ve Kök Yapı (`DayChapter`)

- **Dosya Yolları:** `assets/data/day1.json`, `assets/data/day2.json`, ..., `assets/data/day7.json`
- **Kodlama:** UTF-8, geçerli JSON nesnesi.

### Kök Alanlar (`DayChapter`)

| Alan | Tür | Zorunlu | Açıklama ve Kısıtlar |
| :--- | :--- | :---: | :--- |
| `day` | `integer` | Evet | Bölüm günü. Kesinlikle `1` ile `7` arasında olmalıdır. |
| `day_title` | `string` | Evet | Günün başlığı (boş olamaz). |
| `entry_scene_id` | `string` | Evet | Bu gün açıldığında yüklenecek ilk sahnenin `id` değeri. `scenes` dizisi içinde bulunmalıdır. |
| `scenes` | `array<Scene>` | Evet | Gündeki tüm sahnelerin listesi. En az `1` sahne içermelidir. |

---

## 2. Sahne Nesnesi (`Scene`)

| Alan | Tür | Zorunlu | Varsayılan | Açıklama ve Kısıtlar |
| :--- | :--- | :---: | :---: | :--- |
| `id` | `string` | Evet | - | Benzersiz sahne kimliği. Format: `d{1-7}_s{01-99}_{slug}` veya `ending_{death\|endless_loop\|peaceful_return\|true_story_begins}`. |
| `day` | `integer` | Evet | - | `1..7` arası gün numarası (kök `day` ile eşleşmelidir). |
| `title` | `string` | Evet | - | Sahne başlığı (boş olamaz). |
| `background_id` | `string` | Evet | - | `snake_case` formatında arka plan görsel kimliği (`assets/images/backgrounds/<id>.png`). |
| `character_id` | `string \| null` | Evet | - | Konuşan/ekrandaki karakter portre kimliği (`assets/images/portraits/<id>.png`). Sahne anlatıcı odaklıysa `null` verilmelidir. |
| `audio_id` | `string \| null` | Hayır | `null` | Opsiyonel ortam sesi/müzik kimliği (`assets/audio/<id>.mp3`). |
| `is_ending` | `boolean` | Hayır | `false` | Sahne bir final sahnesi ise `true`. |
| `ending_type` | `string \| null` | Hayır | `null` | `is_ending: true` iken zorunludur. İzin verilen değerler: `"death"`, `"endless_loop"`, `"peaceful_return"`, `"true_story_begins"`. |
| `skip_scene_drain` | `boolean` | Hayır | `false` | `true` ise bu sahneye geçilirken otomatik `-6` tokluk ve `-7` susuzluk düşüşü uygulanmaz. |
| `dialogue` | `array<DialogueLine>` | Evet | - | En az `1` diyalog/anlatı satırı içermelidir. |
| `choices` | `array<Choice>` | Evet | - | Oyuncunun seçebileceği kararlar listesi. Final sahnelerinde (`is_ending: true`) boş dizi `[]` olabilir. |

### `DialogueLine` Nesnesi

| Alan | Tür | Zorunlu | Açıklama |
| :--- | :--- | :---: | :--- |
| `speaker` | `string \| null` | Hayır | Konuşan karakter adı. Dış ses / anlatıcı metni ise `null`. |
| `text` | `string` | Evet | Diyalog veya anlatı metni (boş olamaz). |

---

## 3. Seçenek Nesnesi (`Choice`)

| Alan | Tür | Zorunlu | Varsayılan | Açıklama ve Kısıtlar |
| :--- | :--- | :---: | :---: | :--- |
| `id` | `string` | Hayır | `null` | İsteğe bağlı seçenek kimliği. |
| `text` | `string` | Evet | - | Seçenek düğmesinde görünecek metin (boş olamaz). |
| `requires_dice` | `boolean` | Evet | - | Seçenek `d36` zar atışı gerektiriyorsa `true`, doğrudan ilerliyorsa `false`. |
| `dice_outcomes` | `object \| null` | Koşullu | `null` | `requires_dice: true` iken **zorunludur** ve tam olarak şu 5 anahtarı içermelidir: `"1-6"`, `"7-15"`, `"16-25"`, `"26-33"`, `"34-36"`. `requires_dice: false` iken `null` olmalıdır. |
| `stat_changes` | `StatChanges` | Evet | `{}` | `requires_dice: false` iken doğrudan stat etkisi; `requires_dice: true` iken zar öncesi bedel (değişiklik yoksa `{}`). |
| `next_scene_id` | `string \| null` | Koşullu | `null` | `requires_dice: false` iken **zorunludur** (boş olmayan sahne ID). `requires_dice: true` iken `null` olmalıdır (hedef sahne `dice_outcomes` içinden belirlenir). |
| `required_flags` | `array<string>` | Hayır | `[]` | Bu seçeneğin seçilebilmesi için oyuncuda bulunması gereken bayraklar. |
| `required_gold` | `integer` | Hayır | `0` | Bu seçeneğin açılması için gereken minimum altın miktarı (`>= 0`). |
| `set_flags` | `array<string>` | Hayır | `[]` | Seçenek tetiklendiğinde eklenecek hikaye bayrakları. |
| `forbidden_flags` | `array<string>` | Hayır | `[]` | Bu bayraklardan herhangi biri oyuncuda varsa seçenek gizlenir. |
| `remove_flags` | `array<string>` | Hayır | `[]` | Seçenek tetiklendiğinde silinecek hikaye bayrakları. |
| `required_items` | `array<string>` | Hayır | `[]` | Seçeneğin aktif olması için çantada/depoda bulunması gereken eşya kimlikleri. |
| `consume_items` | `array<string>` | Hayır | `[]` | Seçenek seçilince çantadan/depodan harcanan eşya kimlikleri (aynı zamanda gerekli sayılır). |
| `dice_tag` | `string \| null` | Hayır | `null` | Yalnızca `requires_dice: true` iken. `combat`, `stealth`, `lore`, `social`, `survival`, `trap`. Etiket varsa ekipman/yoldaş/yetenek bonusu otomatik eklenir; yoksa bonus uygulanmaz (eski içerik uyumlu). |
| `required_skills` | `array<string>` | Hayır | `[]` | Seçeneğin görünmesi için öğrenilmiş olması gereken yetenek kimlikleri (`lib/models/skill_model.dart`, örn. `irfan_run_okuyucu`). |
| `required_unlocks` | `array<string>` | Hayır | `[]` | Kuşanılmış tılsımın sağlaması gereken özel kilit etiketleri (örn. `lockpick`). |
| `grant_items` | `array<string>` | Hayır | `[]` | Seçim yapılınca verilen eşya kimlikleri (`lib/models/item_model.dart` kataloğu). |
| `response_dialogue` | `array<DialogueLine> \| null` | Hayır | `null` | Yalnızca `requires_dice: false` iken. 1–6 satır (önerilen 2–4). Seçime basılınca sahne değişmeden önce bu satırlar **mevcut sahnede** oynatılır; bitince "Devam ▸" ile `next_scene_id`'ye geçilir. Soru sorma / konuşma / inceleme seçeneklerinde cevapsız sahne atlamayı önler. |
| `stay_in_scene` | `boolean` | Hayır | `false` | `true` ise cevap bittikten sonra sahne **değişmez**; seçeneğin `stat_changes` / `set_flags` / `grant_items` etkileri hemen uygulanır ve seçenek o sahne ziyareti boyunca gizlenir (sohbet akışı). `response_dialogue` zorunludur; yalnızca zarsız seçimde olabilir. Sahnede her zaman `stay_in_scene` olmayan, koşulsuz bir çıkış seçeneği bulunmalıdır. `next_scene_id` yine zorunludur (doğrulama için), `stay_in_scene: true` iken kullanılmaz. |

### `DiceOutcome` Nesnesi (`dice_outcomes` Alt Öğesi)

`"1-6"`, `"7-15"`, `"16-25"`, `"26-33"`, `"34-36"` anahtarlarının **her biri** aşağıdaki yapıya sahip olmalıdır:

| Alan | Tür | Zorunlu | Varsayılan | Açıklama |
| :--- | :--- | :---: | :---: | :--- |
| `outcome_text` | `string` | Evet | - | Zar sonucunu açıklayan anlatı metni. |
| `stat_changes` | `StatChanges` | Evet | `{}` | Bu zar bandının uygulayacağı kaynak değişimleri. |
| `next_scene_id` | `string` | Evet | - | Bu zar sonucunun yönlendireceği sonraki sahne ID'si. |
| `set_flags` | `array<string>` | Hayır | `[]` | Bu zar bandına özel eklenecek bayraklar. |
| `remove_flags` | `array<string>` | Hayır | `[]` | Bu zar bandında silinecek bayraklar. |
| `grant_items` | `array<string>` | Hayır | `[]` | Bu zar bandında verilen eşya kimlikleri. |

### `StatChanges` Nesnesi

Tüm alanlar opsiyoneldir; belirtilmeyen alanlar `0` kabul edilir.

| Alan | Tür | Varsayılan | Etki |
| :--- | :--- | :---: | :--- |
| `health` | `integer` | `0` | Can değişimi (negatif veya pozitif). |
| `hunger` | `integer` | `0` | Tokluk değişimi. |
| `thirst` | `integer` | `0` | Susuzluk değişimi. |
| `gold` | `integer` | `0` | Altın değişimi. |
| `fate_tokens` | `integer` | `0` | Kader Jetonu değişimi (`0..5` arasında sınırlandırılır). |

---

## 4. Resmi JSON Schema (Draft 2020-12)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://drakmor.local/schemas/day_chapter.schema.json",
  "title": "The Luck of Fate - Day Chapter Schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["day", "day_title", "entry_scene_id", "scenes"],
  "properties": {
    "day": { "type": "integer", "minimum": 1, "maximum": 7 },
    "day_title": { "type": "string", "minLength": 1 },
    "entry_scene_id": { "type": "string", "minLength": 1 },
    "scenes": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/Scene" }
    }
  },
  "$defs": {
    "Scene": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "id",
        "day",
        "title",
        "background_id",
        "character_id",
        "dialogue",
        "choices"
      ],
      "properties": {
        "id": {
          "type": "string",
          "pattern": "^(d[1-7]_s[0-9]{2}_[a-z0-9_]+|ending_(death|endless_loop|peaceful_return|true_story_begins))$"
        },
        "day": { "type": "integer", "minimum": 1, "maximum": 7 },
        "title": { "type": "string", "minLength": 1 },
        "background_id": { "type": "string", "pattern": "^[a-z0-9_]+$" },
        "character_id": {
          "type": ["string", "null"],
          "pattern": "^[a-z0-9_]+$"
        },
        "audio_id": {
          "type": ["string", "null"],
          "pattern": "^[a-z0-9_]+$"
        },
        "is_ending": { "type": "boolean", "default": false },
        "ending_type": {
          "type": ["string", "null"],
          "enum": ["death", "endless_loop", "peaceful_return", "true_story_begins", null]
        },
        "skip_scene_drain": { "type": "boolean", "default": false },
        "dialogue": {
          "type": "array",
          "minItems": 1,
          "items": { "$ref": "#/$defs/DialogueLine" }
        },
        "choices": {
          "type": "array",
          "items": { "$ref": "#/$defs/Choice" }
        }
      },
      "allOf": [
        {
          "if": { "properties": { "is_ending": { "const": true } } },
          "then": {
            "required": ["ending_type"],
            "properties": {
              "ending_type": {
                "type": "string",
                "enum": ["death", "endless_loop", "peaceful_return", "true_story_begins"]
              }
            }
          }
        }
      ]
    },
    "DialogueLine": {
      "type": "object",
      "additionalProperties": false,
      "required": ["text"],
      "properties": {
        "speaker": { "type": ["string", "null"] },
        "text": { "type": "string", "minLength": 1 }
      }
    },
    "Choice": {
      "type": "object",
      "additionalProperties": false,
      "required": ["text", "requires_dice", "stat_changes", "next_scene_id"],
      "properties": {
        "id": { "type": ["string", "null"] },
        "text": { "type": "string", "minLength": 1 },
        "requires_dice": { "type": "boolean" },
        "dice_outcomes": {
          "type": ["object", "null"],
          "additionalProperties": false,
          "required": ["1-6", "7-15", "16-25", "26-33", "34-36"],
          "properties": {
            "1-6": { "$ref": "#/$defs/DiceOutcome" },
            "7-15": { "$ref": "#/$defs/DiceOutcome" },
            "16-25": { "$ref": "#/$defs/DiceOutcome" },
            "26-33": { "$ref": "#/$defs/DiceOutcome" },
            "34-36": { "$ref": "#/$defs/DiceOutcome" }
          }
        },
        "stat_changes": { "$ref": "#/$defs/StatChanges" },
        "next_scene_id": { "type": ["string", "null"] },
        "required_flags": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 }
        },
        "required_gold": { "type": "integer", "minimum": 0 },
        "set_flags": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 }
        },
        "dice_tag": {
          "type": ["string", "null"],
          "enum": ["combat", "stealth", "lore", "social", "survival", "trap", null]
        },
        "required_skills": {
          "type": "array",
          "items": { "type": "string", "pattern": "^[a-z0-9_]+$" }
        },
        "required_unlocks": {
          "type": "array",
          "items": { "type": "string", "pattern": "^[a-z0-9_]+$" }
        },
        "grant_items": {
          "type": "array",
          "items": { "type": "string", "pattern": "^[a-z0-9_]+$" }
        },
        "response_dialogue": {
          "type": ["array", "null"],
          "minItems": 1,
          "maxItems": 6,
          "items": { "$ref": "#/$defs/DialogueLine" }
        },
        "stay_in_scene": { "type": "boolean", "default": false }
      },
      "allOf": [
        {
          "if": { "properties": { "stay_in_scene": { "const": true } } },
          "then": { "required": ["response_dialogue"], "properties": { "requires_dice": { "const": false } } }
        },
        {
          "if": { "properties": { "requires_dice": { "const": true } } },
          "then": {
            "required": ["dice_outcomes"],
            "properties": {
              "dice_outcomes": { "type": "object" },
              "next_scene_id": { "type": "null" }
            }
          },
          "else": {
            "properties": {
              "dice_outcomes": { "type": "null" },
              "next_scene_id": { "type": "string", "minLength": 1 }
            }
          }
        }
      ]
    },
    "DiceOutcome": {
      "type": "object",
      "additionalProperties": false,
      "required": ["outcome_text", "stat_changes", "next_scene_id"],
      "properties": {
        "outcome_text": { "type": "string", "minLength": 1 },
        "stat_changes": { "$ref": "#/$defs/StatChanges" },
        "next_scene_id": { "type": "string", "minLength": 1 },
        "set_flags": {
          "type": "array",
          "items": { "type": "string", "minLength": 1 }
        },
        "grant_items": {
          "type": "array",
          "items": { "type": "string", "pattern": "^[a-z0-9_]+$" }
        }
      }
    },
    "StatChanges": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "health": { "type": "integer" },
        "hunger": { "type": "integer" },
        "thirst": { "type": "integer" },
        "gold": { "type": "integer" },
        "fate_tokens": { "type": "integer" }
      }
    }
  }
}
```

---

## 5. Doğrulama Kuralları

1. Her `dayX.json` dosyasındaki `entry_scene_id`, aynı dosyanın `scenes` listesinde mutlaka tanımlı olmalıdır.
2. `requires_dice: true` olan hiçbir seçenekte `dice_outcomes` içindeki 5 banttan (`"1-6"`, `"7-15"`, `"16-25"`, `"26-33"`, `"34-36"`) biri dahi eksik bırakılamaz.
3. `requires_dice: false` olan hiçbir seçenekte `next_scene_id` boş veya `null` olamaz.
4. Görsel ve ses kimlikleri (`background_id`, `character_id`, `audio_id`) yalnızca küçük harf, rakam ve alt çizgi (`snake_case`) içermeli; dosya uzantısı yazılmamalıdır.
5. `dice_tag` yalnızca `requires_dice: true` olan seçeneklerde bulunabilir ve izinli etiketlerden biri olmalıdır.
> **Zar bonusu tavanı:** ekipman + yoldaş + yetenek pasif bonusunun toplamı en fazla **+4**'tür (`DiceBonus.maxTotalBonus`).

6. `required_skills`, `required_unlocks` ve `grant_items` değerleri koddaki kataloglarda (`skill_model.dart`, `item_model.dart`) tanımlı olmalıdır; `scripts/validate_chapter.py` bunu denetler.
7. Her sahnede, bayrak/altın/yetenek/kilit koşulu **olmayan** ve `stay_in_scene` olmayan en az bir seçim bulunmalıdır (çıkmaz sokak yok).
7b. `response_dialogue` yalnızca zarsız seçimlerde bulunabilir (1–6 satır); `stay_in_scene: true` için `response_dialogue` zorunludur.
8. `is_ending: true` olan bir sahnede `ending_type` boş bırakılamaz ve `skip_scene_drain` fiilen atlanır.

---

## 6. Teknik Şema Örneği (Yalnızca Format Gösterimi)

> Aşağıdaki JSON bloğu gerçek oyun hikayesi değildir; yalnızca alan tiplerini ve zar/doğrudan seçim farkını göstermek amacıyla hazırlanmış teknik şablon örneğidir.

```json
{
  "day": 1,
  "day_title": "Ornek Bolum Basligi",
  "entry_scene_id": "d1_s01_ornek_sahne",
  "scenes": [
    {
      "id": "d1_s01_ornek_sahne",
      "day": 1,
      "title": "Ornek Sahne Basligi",
      "background_id": "bg_ornek_mekan",
      "character_id": "chr_ornek_karakter",
      "audio_id": "amb_ornek_ses",
      "is_ending": false,
      "ending_type": null,
      "skip_scene_drain": true,
      "dialogue": [
        {
          "speaker": null,
          "text": "Ornek anlatıcı satiri."
        },
        {
          "speaker": "Ornek Karakter",
          "text": "Ornek diyalog satiri."
        }
      ],
      "choices": [
        {
          "id": "c1_zarli_ornek",
          "text": "Zar gerektiren ornek secenek.",
          "requires_dice": true,
          "dice_outcomes": {
            "1-6": {
              "outcome_text": "Kritik basarisizlik metni.",
              "stat_changes": { "health": -20 },
              "next_scene_id": "d1_s02_sonraki",
              "set_flags": ["ornek_yara_alindi"]
            },
            "7-15": {
              "outcome_text": "Basarisizlik metni.",
              "stat_changes": { "health": -10, "gold": -5 },
              "next_scene_id": "d1_s02_sonraki",
              "set_flags": []
            },
            "16-25": {
              "outcome_text": "Notr sonuc metni.",
              "stat_changes": {},
              "next_scene_id": "d1_s02_sonraki",
              "set_flags": []
            },
            "26-33": {
              "outcome_text": "Basari metni.",
              "stat_changes": { "gold": 10 },
              "next_scene_id": "d1_s02_sonraki",
              "set_flags": ["ornek_basari"]
            },
            "34-36": {
              "outcome_text": "Kritik basari metni.",
              "stat_changes": { "gold": 25, "fate_tokens": 1 },
              "next_scene_id": "d1_s02_sonraki",
              "set_flags": ["ornek_kritik_ipucu"]
            }
          },
          "stat_changes": {},
          "next_scene_id": null,
          "required_flags": [],
          "required_gold": 0,
          "set_flags": []
        },
        {
          "id": "c2_dogrudan_ornek",
          "text": "Zar gerektirmeyen dogrudan secenek.",
          "requires_dice": false,
          "dice_outcomes": null,
          "stat_changes": { "gold": -10, "hunger": 20 },
          "next_scene_id": "d1_s02_sonraki",
          "required_flags": [],
          "required_gold": 10,
          "set_flags": ["ornek_tedarik_alindi"]
        }
      ]
    }
  ]
}
```
