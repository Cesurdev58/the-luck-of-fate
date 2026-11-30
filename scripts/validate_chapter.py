#!/usr/bin/env python3
"""Bölüm JSON doğrulayıcı (docs/SCHEMA.md kuralları + bağlantı/bayrak/erişilebilirlik).

Kullanım:
  python3 scripts/validate_chapter.py assets/data/day2.json \
      [--allow-missing d2_s14_karantina_kapisi] [--expect-scenes 13]
Çıkış kodu 0 = hata yok.
"""
import argparse, json, os, re, sys

BANDS = ["1-6", "7-15", "16-25", "26-33", "34-36"]
STAT_KEYS = {"health", "hunger", "thirst", "gold", "fate_tokens"}
ID_RE = re.compile(r"^(d[1-7]_s[0-9]{2}[a-z]?_[a-z0-9_]+|ending_(death|endless_loop|peaceful_return|true_story_begins))$")
SNAKE = re.compile(r"^[a-z0-9_]+$")
ENDINGS = {"death", "endless_loop", "peaceful_return", "true_story_begins"}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DICE_TAGS = {"combat", "stealth", "lore", "social", "survival", "trap"}


def _read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


# Kataloglar Dart kaynağından okunur (tek doğruluk kaynağı).
ITEM_IDS = set(re.findall(r"ItemModel\(\s*id: '([a-z0-9_]+)'", _read("lib/models/item_model.dart")))
UNLOCK_TAGS = set(re.findall(r"unlockTags: \{'([a-z0-9_]+)'", _read("lib/models/item_model.dart")))
SKILL_IDS = set(re.findall(r"static const String \w+ = '([a-z0-9_]+)'", _read("lib/models/skill_model.dart")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--allow-missing", nargs="*", default=[])
    ap.add_argument("--expect-scenes", type=int)
    a = ap.parse_args()
    errs = []
    def e(m): errs.append(m)

    ch = json.load(open(a.path, encoding="utf-8"))
    extra = set(ch) - {"day", "day_title", "entry_scene_id", "scenes"}
    if extra: e(f"kök: bilinmeyen alanlar {extra}")
    day = ch.get("day")
    if not isinstance(day, int) or not 1 <= day <= 7: e("kök: day 1..7 olmalı")
    if not ch.get("day_title"): e("kök: day_title boş")
    scenes = ch.get("scenes", [])
    if not scenes: e("kök: scenes boş")
    ids = [s.get("id") for s in scenes]
    if len(ids) != len(set(ids)): e("yinelenen sahne id")
    if ch.get("entry_scene_id") not in ids: e("entry_scene_id sahneler içinde yok")
    if a.expect_scenes and len(scenes) != a.expect_scenes:
        e(f"sahne sayısı {len(scenes)} (beklenen {a.expect_scenes})")

    idset = set(ids)
    allowed = idset | set(a.allow_missing)
    sk = {"id","day","title","background_id","character_id","audio_id","is_ending","ending_type","skip_scene_drain","dialogue","choices"}
    ck_req = {"id","text","requires_dice","dice_outcomes","stat_changes","next_scene_id","required_flags","required_gold","set_flags"}
    ck = ck_req | {"dice_tag","required_skills","required_unlocks","grant_items","response_dialogue","stay_in_scene",
                         "forbidden_flags","remove_flags","required_items","consume_items"}
    ok = {"outcome_text","stat_changes","next_scene_id","set_flags","grant_items","remove_flags"}

    def stats(st, w):
        if not isinstance(st, dict): e(f"{w}: stat_changes nesne değil"); return
        for k, v in st.items():
            if k not in STAT_KEYS: e(f"{w}: bilinmeyen stat {k}")
            elif not isinstance(v, int) or isinstance(v, bool): e(f"{w}: {k} tamsayı değil")

    edges = {}
    set_by_scene = {}
    for s in scenes:
        sid = s.get("id", "?")
        for k in sk - {"audio_id","is_ending","ending_type","skip_scene_drain"}:
            if k not in s: e(f"{sid}: eksik alan {k}")
        if set(s) - sk: e(f"{sid}: bilinmeyen alanlar {set(s)-sk}")
        if not ID_RE.match(sid): e(f"{sid}: id formatı geçersiz")
        if s.get("day") != day: e(f"{sid}: day kökle eşleşmiyor")
        if not s.get("title"): e(f"{sid}: title boş")
        for f in ("background_id", "character_id", "audio_id"):
            v = s.get(f)
            if v is not None and not SNAKE.match(str(v)): e(f"{sid}: {f} snake_case değil: {v}")
        if not s.get("background_id"): e(f"{sid}: background_id boş")
        if s.get("is_ending") and s.get("ending_type") not in ENDINGS: e(f"{sid}: final için ending_type zorunlu")
        d = s.get("dialogue", [])
        if not d: e(f"{sid}: dialogue boş")
        for l in d:
            if not l.get("text"): e(f"{sid}: boş diyalog satırı")
            if set(l) - {"speaker", "text"}: e(f"{sid}: diyalog bilinmeyen alan")
        chs = s.get("choices", [])
        if not chs and not s.get("is_ending"): e(f"{sid}: seçim yok")
        free = [c for c in chs if not c.get("required_flags") and not c.get("required_gold")
                and not c.get("required_skills") and not c.get("required_unlocks")
                and not c.get("required_items") and not c.get("consume_items")
                and not c.get("stay_in_scene")]
        if chs and not free: e(f"{sid}: koşulsuz (her zaman seçilebilir) seçim yok -> çıkmaz sokak riski")
        cids = [c.get("id") for c in chs]
        if len(cids) != len(set(cids)): e(f"{sid}: yinelenen choice id")
        edges[sid] = set()
        set_by_scene[sid] = set()
        for c in chs:
            cid = c.get("id", "?"); w = f"{sid}/{cid}"
            if missing := ck_req - set(c): e(f"{w}: eksik alan {missing}")
            if set(c) - ck: e(f"{w}: bilinmeyen alan {set(c)-ck}")
            if not c.get("text"): e(f"{w}: text boş")
            stats(c.get("stat_changes", {}), w)
            if not isinstance(c.get("required_gold", 0), int) or c.get("required_gold", 0) < 0: e(f"{w}: required_gold")
            for f in (c.get("required_flags", []) + c.get("set_flags", []) + c.get("forbidden_flags", [])
                      + c.get("remove_flags", [])):
                if not SNAKE.match(f): e(f"{w}: bayrak snake_case değil: {f}")
            for it in c.get("required_items", []) + c.get("consume_items", []):
                if it not in ITEM_IDS: e(f"{w}: bilinmeyen eşya {it}")
            set_by_scene[sid] |= set(c.get("set_flags", []))
            resp = c.get("response_dialogue")
            if resp is not None:
                if c.get("requires_dice"): e(f"{w}: zarlı seçimde response_dialogue olamaz")
                if not isinstance(resp, list) or not 1 <= len(resp) <= 6:
                    e(f"{w}: response_dialogue 1–6 satırlık liste olmalı")
                else:
                    for ln in resp:
                        if not isinstance(ln, dict) or set(ln) - {"speaker", "text"} or not ln.get("text"):
                            e(f"{w}: response_dialogue satırı geçersiz")
            stay = c.get("stay_in_scene", False)
            if not isinstance(stay, bool): e(f"{w}: stay_in_scene bool olmalı")
            if stay and resp is None: e(f"{w}: stay_in_scene için response_dialogue zorunlu")
            tag = c.get("dice_tag")
            if tag is not None:
                if tag not in DICE_TAGS: e(f"{w}: bilinmeyen dice_tag {tag}")
                if not c.get("requires_dice"): e(f"{w}: dice_tag yalnızca zarlı seçimde olabilir")
            for skid in c.get("required_skills", []):
                if skid not in SKILL_IDS: e(f"{w}: bilinmeyen yetenek {skid}")
            for u in c.get("required_unlocks", []):
                if u not in UNLOCK_TAGS: e(f"{w}: bilinmeyen kilit etiketi {u}")
            for it in c.get("grant_items", []):
                if it not in ITEM_IDS: e(f"{w}: bilinmeyen eşya {it}")
            if c.get("requires_dice"):
                if c.get("next_scene_id") is not None: e(f"{w}: zarlıda next_scene_id null olmalı")
                do = c.get("dice_outcomes")
                if not isinstance(do, dict) or list(do) != BANDS and set(do) != set(BANDS):
                    e(f"{w}: 5 bant eksik/fazla"); continue
                for b in BANDS:
                    o = do[b]
                    if set(o) - ok or {"outcome_text","stat_changes","next_scene_id"} - set(o): e(f"{w}/{b}: alanlar")
                    if not o.get("outcome_text"): e(f"{w}/{b}: outcome_text boş")
                    stats(o.get("stat_changes", {}), f"{w}/{b}")
                    for it in o.get("grant_items", []):
                        if it not in ITEM_IDS: e(f"{w}/{b}: bilinmeyen eşya {it}")
                    n = o.get("next_scene_id")
                    if n not in allowed: e(f"{w}/{b}: bilinmeyen hedef {n}")
                    if n in idset: edges[sid].add(n)
                    for f in o.get("set_flags", []):
                        if not SNAKE.match(f): e(f"{w}/{b}: bayrak snake_case değil: {f}")
                    set_by_scene[sid] |= set(o.get("set_flags", []))
            else:
                if c.get("dice_outcomes") is not None: e(f"{w}: zarsızda dice_outcomes null olmalı")
                n = c.get("next_scene_id")
                if not n: e(f"{w}: next_scene_id boş")
                elif n not in allowed: e(f"{w}: bilinmeyen hedef {n}")
                elif n in idset: edges[sid].add(n)

    # erişilebilirlik
    seen, stack = set(), [ch.get("entry_scene_id")]
    while stack:
        x = stack.pop()
        if x in seen or x not in idset: continue
        seen.add(x); stack.extend(edges.get(x, []))
    for sid in idset - seen: e(f"{sid}: girişten erişilemiyor")

    # required_flags: önceki günlerin bayrakları veya bu bölümde set edilebilen bayraklar
    prior = set()
    for n in range(1, (day or 1)):
        pf = os.path.join(ROOT, "assets", "data", f"day{n}.json")
        if os.path.exists(pf):
            for s in json.load(open(pf, encoding="utf-8"))["scenes"]:
                for c in s["choices"]:
                    prior |= set(c.get("set_flags", []))
                    for o in (c.get("dice_outcomes") or {}).values(): prior |= set(o.get("set_flags", []))
    all_set = set().union(*set_by_scene.values()) if set_by_scene else set()
    for s in scenes:
        for c in s["choices"]:
            for f in c.get("required_flags", []):
                if f not in prior and f not in all_set: e(f"{s['id']}/{c.get('id')}: required_flag '{f}' hiçbir yerde set edilmiyor")

    # STORY_BIBLE bayrak kaydı
    bible = open(os.path.join(ROOT, "docs", "STORY_BIBLE.md"), encoding="utf-8").read()
    for f in sorted(all_set):
        if f"`{f}`" not in bible: e(f"bayrak STORY_BIBLE'da kayıtlı değil: {f}")
    for s in scenes:
        for f in ("background_id", "character_id"):
            v = s.get(f)
            if v and f"`{v}`" not in bible: e(f"{f} STORY_BIBLE'da kayıtlı değil: {v}")
        v = s.get("audio_id")
        if v and f"`{v}`" not in bible: e(f"audio_id STORY_BIBLE'da kayıtlı değil: {v}")

    nresp = sum(1 for s in scenes for c in s["choices"] if c.get("response_dialogue"))
    nstay = sum(1 for s in scenes for c in s["choices"] if c.get("stay_in_scene"))
    ndice = sum(1 for s in scenes for c in s["choices"] if c.get("requires_dice"))
    print(f"{a.path}: {len(scenes)} sahne, {ndice} zarlı seçim, {len(all_set)} yeni bayrak, {nresp} cevaplı seçim ({nstay} sohbette kalan)")
    missing_out = sorted({n for s in scenes for c in s["choices"] for n in
                          ([c["next_scene_id"]] if c.get("next_scene_id") else []) + [o["next_scene_id"] for o in (c.get("dice_outcomes") or {}).values()]
                          if n not in idset})
    print("Bölüm dışı hedefler:", missing_out or "yok")
    if errs:
        print(f"\n{len(errs)} HATA:")
        for m in errs: print(" -", m)
        sys.exit(1)
    print("0 HATA")

main()
