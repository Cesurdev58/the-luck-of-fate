#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1–3. Gün otomatik playtest / denge simülatörü.

Dart motorunun kurallarını (GameState, DiceEngine, DiceBonus, ItemCatalog, SkillCatalog, GameScreen akışı)
birebir uygular:
  * Sahne geçişi: bayraklar (+flagGrants) → eşyalar → stat değişimi (+ölüm çözümü) → sahne tüketimi (-3 Tokluk / -4 Susuzluk,
    0'a düşen kaynak için -15 Can); `skip_scene_drain` ve final sahneleri tüketmez.
  * Zar: d36 + ekipman/yoldaş/Kanlı Azim bonusu (1..36 kıstırılır), Gölge Yürüyüşü, Hileli Bilek (günde 1 ücretsiz), Kader Jetonu
    (yeniden at / ±4, Zarı Bük ile ±6), bantlar 1-6 / 7-15 / 16-25 / 26-33 / 34-36, çatışma/tuzak hasarı azaltma (zırh, Sert Kabuk).
  * `stay_in_scene`: etkiler hemen uygulanır, seçenek sahne boyunca gizlenir; diğer cevaplı seçimler sahne geçişinde uygulanır.
  * Çanta (3/6/9 slot, doluysa eşya hemen kullanılır), ekipman slotları, tüketilebilirler, yetenek ağacı, Kamp Ateşi (+1 puan, gün sonu).
  * Gün sonu: sonraki gün sahnesi varsa kampa girilir, yoksa (4. Gün yok) koşu "tamamlandı" sayılır.

Profiller: temkinli, riskci (yağmacı), sohbetci (dedektif), rastgele. Varsayılan: her profil için 200 koşu (toplam 800).

Kullanım:
  python3 scripts/playtest_sim.py                # 4 x 200 koşu, rapor stdout + docs/playtest_report.md
  python3 scripts/playtest_sim.py --runs 50 --seed 7 --no-file
JSON verilerini DEĞİŞTİRMEZ; yalnızca okur.
"""
import argparse
import json
import math
import os
import random
import re
import statistics
import sys
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BANDS = [("1-6", 1, 6), ("7-15", 7, 15), ("16-25", 16, 25), ("26-33", 26, 33), ("34-36", 34, 36)]
TIER_START = [1, 7, 16, 26, 34]
DAMAGE_TAGS = {"combat", "trap"}
SCENE_HUNGER, SCENE_THIRST, STARVE_PEN = 3, 4, 15
MAX_STAT = 100
MAX_STEPS = 400
PROFILES = ["temkinli", "riskci", "sohbetci", "rastgele"]
PROFILE_LABEL = {"temkinli": "Temkinli", "riskci": "Riskçi/Yağmacı", "sohbetci": "Sohbetçi/Dedektif", "rastgele": "Rastgele"}


# --------------------------------------------------------------------------- Dart kataloğunu oku
def parse_catalog():
    src = open(os.path.join(ROOT, "lib", "models", "item_model.dart"), encoding="utf-8").read()
    items = {}
    for blk in src.split("static const ItemModel ")[1:]:
        blk = blk.split("static const List<ItemModel> all")[0]
        m = re.search(r"id:\s*'([a-z_]+)'", blk)
        if not m:
            continue
        it = {"id": m.group(1), "kind": re.search(r"kind:\s*ItemKind\.(\w+)", blk).group(1),
              "slot": None, "effect": {}, "tags": {}, "dr": 0, "fate": 0, "unlocks": set(), "bag": 0}
        s = re.search(r"slot:\s*EquipSlot\.(\w+)", blk)
        it["slot"] = s.group(1) if s else None
        e = re.search(r"effect:\s*StatChanges\(([^)]*)\)", blk)
        if e:
            for k, v in re.findall(r"(\w+):\s*(-?\d+)", e.group(1)):
                it["effect"][k] = int(v)
        t = re.search(r"tagBonuses:\s*\{([^}]*)\}", blk)
        if t:
            for k, v in re.findall(r"DiceTags\.(\w+):\s*(\d+)", t.group(1)):
                it["tags"][k] = int(v)
        d = re.search(r"damageReduction:\s*(\d+)", blk)
        it["dr"] = int(d.group(1)) if d else 0
        f = re.search(r"maxFateBonus:\s*(\d+)", blk)
        it["fate"] = int(f.group(1)) if f else 0
        u = re.search(r"unlockTags:\s*\{([^}]*)\}", blk)
        if u:
            it["unlocks"] = set(re.findall(r"'([a-z_]+)'", u.group(1)))
        b = re.search(r"bagTier:\s*(\d)", blk)
        it["bag"] = int(b.group(1)) if b else 0
        items[it["id"]] = it
    fg = re.search(r"flagGrants\s*=\s*\{(.*?)\};", src, re.S).group(1)
    flag_grants = dict(re.findall(r"'([a-z_]+)':\s*'([a-z_]+)'", fg))
    sb = re.search(r"startingBag\s*=\s*\[(.*?)\]", src, re.S).group(1)
    starting_bag = re.findall(r"'([a-z_]+)'", sb)
    return items, flag_grants, starting_bag


ITEMS, FLAG_GRANTS, STARTING_BAG = parse_catalog()
BAG_SLOTS = {1: 3, 2: 6, 3: 9}
COMPANIONS = {"yoldas_darya": "combat", "yoldas_pip": "stealth", "yoldas_marn": "lore"}
SKILL_TREE = {
    "kilic": ["kilic_sert_kabuk", "kilic_kanli_azim", "kilic_olume_meydan_oku"],
    "golge": ["golge_keskin_goz", "golge_hileli_bilek", "golge_golge_yuruyusu"],
    "irfan": ["irfan_kaderin_nabzi", "irfan_run_okuyucu", "irfan_zari_buk"],
}
SKILL_PLAN = {
    "temkinli": ["kilic_sert_kabuk", "kilic_kanli_azim", "kilic_olume_meydan_oku"],
    "riskci": ["kilic_sert_kabuk", "kilic_kanli_azim", "kilic_olume_meydan_oku"],
    "sohbetci": ["irfan_kaderin_nabzi", "irfan_run_okuyucu", "irfan_zari_buk"],
    "rastgele": None,
}


def tier_of(v):
    for i, (_, lo, hi) in enumerate(BANDS):
        if lo <= v <= hi:
            return i
    return 4 if v > 36 else 0


def dart_round(x):
    return int(math.floor(x + 0.5)) if x >= 0 else -int(math.floor(-x + 0.5))


# --------------------------------------------------------------------------- Motor
class State:
    def __init__(self):
        self.health = self.hunger = self.thirst = 100
        self.gold = 50
        self.tokens = 3
        self.day = 1
        self.flags = set()
        self.bag = list(STARTING_BAG)
        self.bag_level = 1
        self.stash = []
        self.equipped = {}
        self.skill_points = 0
        self.skills = set()
        self.death_defy_used = False
        self.free_reroll_day = 0
        self.used = set()
        self.ending = None
        self.scene = None
        self.visited = []
        # istatistik
        self.gold_gained = 0
        self.gold_spent = 0
        self.overflow = 0
        self.starve_hunger = 0
        self.starve_thirst = 0
        self.tokens_used = 0
        self.dice_tiers = Counter()
        self.dice_count = 0
        self.consumed = Counter()
        self.stats_min = {"health": 100}

    # -- yardımcılar
    def has(self, sk):
        return sk in self.skills

    @property
    def bag_slots(self):
        return BAG_SLOTS[self.bag_level]

    @property
    def token_cap(self):
        cap = 7 if self.has("irfan_kaderin_nabzi") else 5
        for i in self.equipped_items():
            cap += i["fate"]
        return cap

    def equipped_items(self):
        return [ITEMS[i] for i in self.equipped.values() if i in ITEMS]

    def unlock_tags(self):
        out = set()
        for i in self.equipped_items():
            out |= i["unlocks"]
        return out

    def visible(self, c):
        if c.get("id") in self.used or (c.get("id") is None and c["text"] in self.used):
            return False
        if not all(f in self.flags for f in c.get("required_flags", [])):
            return False
        if not all(s in self.skills for s in c.get("required_skills", [])):
            return False
        ru = c.get("required_unlocks", [])
        if ru and not all(u in self.unlock_tags() for u in ru):
            return False
        return True

    def selectable(self, c):
        return not self.ending and self.gold >= c.get("required_gold", 0) and self.visible(c)

    # -- stat / eşya / bayrak
    def _resolve_death(self):
        if self.health > 0:
            return
        if self.has("kilic_olume_meydan_oku") and not self.death_defy_used:
            self.death_defy_used = True
            self.health = 20
            return
        self.health = 0
        self.ending = "death"

    def apply_stats(self, st):
        self.health = min(MAX_STAT, max(0, self.health + st.get("health", 0)))
        self.hunger = min(MAX_STAT, max(0, self.hunger + st.get("hunger", 0)))
        self.thirst = min(MAX_STAT, max(0, self.thirst + st.get("thirst", 0)))
        g = st.get("gold", 0)
        if g > 0 and self.has("golge_keskin_goz"):
            g = dart_round(g * 1.5)
        before = self.gold
        self.gold = max(0, self.gold + g)
        delta = self.gold - before
        if delta > 0:
            self.gold_gained += delta
        elif delta < 0:
            self.gold_spent += -delta
        self.tokens = min(self.token_cap, max(0, self.tokens + st.get("fate_tokens", 0)))
        self._resolve_death()
        self.stats_min["health"] = min(self.stats_min["health"], self.health)

    def add_flags(self, flags):
        for f in flags:
            fresh = f not in self.flags
            self.flags.add(f)
            item = FLAG_GRANTS.get(f)
            if fresh and item:
                self.grant(item)

    def grant(self, iid):
        it = ITEMS.get(iid)
        if not it:
            return
        if it["kind"] == "consumable":
            if len(self.bag) < self.bag_slots:
                self.bag.append(iid)
            else:
                self.overflow += 1
                self.apply_stats(it["effect"])
        elif it["kind"] == "equipment":
            if iid in self.stash:
                return
            self.stash.append(iid)
            if self.equipped.get(it["slot"]) is None:
                self.equipped[it["slot"]] = iid
        else:  # çanta
            if it["bag"] > self.bag_level:
                self.bag_level = it["bag"]

    def apply_effects(self, stats, flags, grants):
        """applyChoiceEffects: sahne geçişi olmadan."""
        if stats:
            self.apply_stats(stats)
        self.add_flags(flags)
        for g in grants:
            self.grant(g)

    def use_consumable(self, idx):
        iid = self.bag.pop(idx)
        self.consumed[iid] += 1
        self.apply_stats(ITEMS[iid]["effect"])

    def mitigate(self, stats, tag):
        if tag not in DAMAGE_TAGS or stats.get("health", 0) >= 0:
            return stats
        red = sum(i["dr"] for i in self.equipped_items()) + (3 if self.has("kilic_sert_kabuk") else 0)
        out = dict(stats)
        out["health"] = min(0, max(stats["health"], stats["health"] + red))
        return out

    def transition(self, scene, stats=None, flags=(), grants=()):
        """GameState.transitionToScene."""
        if flags:
            self.add_flags(flags)
        for g in grants:
            self.grant(g)
        if stats:
            self.apply_stats(stats)
        if not scene.get("skip_scene_drain") and not scene.get("is_ending") and self.health > 0 and not self.ending:
            self.hunger = max(0, self.hunger - SCENE_HUNGER)
            self.thirst = max(0, self.thirst - SCENE_THIRST)
            if self.hunger == 0:
                self.health = max(0, self.health - STARVE_PEN)
                self.starve_hunger += 1
            if self.thirst == 0:
                self.health = max(0, self.health - STARVE_PEN)
                self.starve_thirst += 1
            self._resolve_death()
            self.stats_min["health"] = min(self.stats_min["health"], self.health)
        if self.health <= 0 or self.ending == "death":
            self.health = 0
            self.ending = "death"
        else:
            self.used.clear()
            self.day = scene["day"]
            self.scene = scene["id"]
            self.visited.append(scene["id"])

    def dice_bonus(self, choice):
        tag = choice.get("dice_tag")
        if tag is None or not choice["requires_dice"]:
            return 0, False
        total = 0
        for i in self.equipped_items():
            total += i["tags"].get(tag, 0)
        for fl, ctag in COMPANIONS.items():
            if fl in self.flags:
                if ctag == tag:
                    total += 2
                break
        if tag == "combat" and self.has("kilic_kanli_azim") and self.health < 40:
            total += 3
        soften = tag == "stealth" and self.has("golge_golge_yuruyusu")
        return total, soften


# --------------------------------------------------------------------------- Politikalar
def item_score(it):
    if it["kind"] == "equipment":
        return sum(it["tags"].values()) + 2 * it["dr"] + 3 * it["fate"] + (2 if it["unlocks"] else 0)
    return 0


def auto_equip(st):
    best = {}
    for iid in st.stash:
        it = ITEMS[iid]
        cur = best.get(it["slot"])
        if cur is None or item_score(it) > item_score(ITEMS[cur]):
            best[it["slot"]] = iid
    for slot, iid in best.items():
        st.equipped[slot] = iid


def use_items(st, profile, rng):
    th = {"temkinli": (45, 45, 55), "riskci": (35, 35, 45), "sohbetci": (40, 40, 50), "rastgele": (15, 15, 30)}[profile]
    changed = True
    while changed and not st.ending:
        changed = False
        for idx, iid in enumerate(st.bag):
            eff = ITEMS[iid]["effect"]
            need = ((eff.get("thirst", 0) > 0 and st.thirst <= th[1] and MAX_STAT - st.thirst >= eff["thirst"] * 0.6)
                    or (eff.get("hunger", 0) > 0 and st.hunger <= th[0] and MAX_STAT - st.hunger >= eff["hunger"] * 0.6)
                    or (eff.get("health", 0) > 0 and st.health <= th[2] and MAX_STAT - st.health >= eff["health"] * 0.6))
            if need:
                st.use_consumable(idx)
                changed = True
                break


def choice_effects_score(st, c):
    """Zarsız seçimin sezgisel değeri (ihtiyaca göre)."""
    s = c.get("stat_changes", {})
    score = 0.0
    h, hu, t, g = s.get("health", 0), s.get("hunger", 0), s.get("thirst", 0), s.get("gold", 0)
    score += (min(h, MAX_STAT - st.health) if h > 0 else h) * 1.0
    score += (min(hu, MAX_STAT - st.hunger) if hu > 0 else hu) * 0.6
    score += (min(t, MAX_STAT - st.thirst) if t > 0 else t) * 0.6
    score += g * 0.25
    score += s.get("fate_tokens", 0) * 6
    for gi in c.get("grant_items", []):
        it = ITEMS.get(gi)
        if it:
            score += {"equipment": 8, "bag": 10, "consumable": 4}[it["kind"]] + item_score(it)
    for f in c.get("set_flags", []):
        if f in COMPANIONS:
            score += 15
    if c.get("required_flags"):
        score += 3  # özel/avantajlı seçenek
    return score


def pick_nondice(st, cands, rng):
    best = max(choice_effects_score(st, c) for c in cands)
    top = [c for c in cands if choice_effects_score(st, c) >= best - 1e-9]
    return rng.choice(top)


NEED_THRESHOLD = {"temkinli": 60, "sohbetci": 60, "riskci": 50}
GOLD_RESERVE = 25


def is_purchase(c):
    return c.get("stat_changes", {}).get("gold", 0) < 0


def need_pick(st, cands, rng, profile="temkinli"):
    """Temel hayatta kalma sezgisi: açlık/susuzluk/can eşiğin altındayken ihtiyacı gideren seçeneği
    (parası varken satın alma dahil; çantadaki erzak ayrıca use_items ile yenir) seç."""
    thr = NEED_THRESHOLD.get(profile, 50)
    useful = []
    for c in cands:
        if c["requires_dice"]:
            continue
        s = c.get("stat_changes", {})
        gain = 0
        if st.hunger < thr:
            gain += max(0, s.get("hunger", 0))
        if st.thirst < thr:
            gain += max(0, s.get("thirst", 0))
        if st.health < thr:
            gain += max(0, s.get("health", 0))
        for gi in c.get("grant_items", []):
            it = ITEMS.get(gi)
            if it and it["kind"] == "consumable":
                if (st.hunger < thr and it["effect"].get("hunger", 0) > 0) or (st.thirst < thr and it["effect"].get("thirst", 0) > 0):
                    gain += 10
        if gain >= 8:
            useful.append(c)
    return pick_nondice(st, useful, rng) if useful else None


def wise(st, profile, exits):
    """Temkinli ve Sohbetçi, gereksiz harcamayla kendini açıkta bırakmaz: gıda/su/can getirmeyen satın almalar
    parayı rezerv eşiğinin (25) altına indiriyorsa tercih edilmez (başka seçenek varsa)."""
    if profile not in ("temkinli", "sohbetci"):
        return exits
    keep = []
    for c in exits:
        s = c.get("stat_changes", {})
        buys_need = s.get("hunger", 0) > 0 or s.get("thirst", 0) > 0 or s.get("health", 0) > 0 or any(
            ITEMS.get(g, {}).get("kind") == "consumable" for g in c.get("grant_items", []))
        if is_purchase(c) and not buys_need and st.gold + s["gold"] < GOLD_RESERVE:
            continue
        keep.append(c)
    return keep or exits


def big_purchase(st, exits, rng):
    """Riskçi/Yağmacı: yeterince altını varsa (>= 40) kalıcı yükseltme (ekipman, çanta, jeton) satın alır."""
    if st.gold < 40:
        return None
    ups = []
    for c in exits:
        s = c.get("stat_changes", {})
        if s.get("gold", 0) <= -30 and (s.get("fate_tokens", 0) > 0 or any(
                ITEMS.get(g, {}).get("kind") in ("equipment", "bag") for g in c.get("grant_items", []))):
            ups.append(c)
    return max(ups, key=lambda c: choice_effects_score(st, c)) if ups else None


def policy(st, profile, cands, rng):
    if profile != "rastgele":
        n = need_pick(st, cands, rng, profile)
        if n is not None:
            return n
    dice = [c for c in cands if c["requires_dice"]]
    stays = [c for c in cands if not c["requires_dice"] and c.get("stay_in_scene")]
    exits = wise(st, profile, [c for c in cands if not c["requires_dice"] and not c.get("stay_in_scene")])
    if profile == "rastgele":
        return rng.choice(cands)
    if profile == "temkinli":
        if exits:
            return pick_nondice(st, exits, rng)
        if stays:
            return rng.choice(stays)
        return max(dice, key=lambda c: st.dice_bonus(c)[0])
    if profile == "riskci":
        bp = big_purchase(st, exits, rng)
        if bp is not None:
            return bp
        if dice:
            return rng.choice(dice)
        if exits:
            return pick_nondice(st, exits, rng)
        return rng.choice(stays)
    if profile == "sohbetci":
        if stays:
            return rng.choice(stays)
        gated = [c for c in exits if c.get("required_flags")]
        if gated:
            return pick_nondice(st, gated, rng)
        if exits:
            return pick_nondice(st, exits, rng)
        return rng.choice(dice)
    raise ValueError(profile)


def roll_dice(st, choice, profile, rng):
    bonus, soften = st.dice_bonus(choice)

    def build(die):
        v = min(36, max(1, die + bonus))
        if soften and v < 7:
            v = 7
        return v

    die = rng.randint(1, 36)
    final = build(die)
    modified = False
    if profile != "rastgele":
        # Hileli Bilek: ücretsiz yeniden at (günde 1)
        if st.has("golge_hileli_bilek") and st.free_reroll_day != st.day and tier_of(final) <= 1:
            st.free_reroll_day = st.day
            die = rng.randint(1, 36)
            final = build(die)
        aggr = {"temkinli": 1, "riskci": 3, "sohbetci": 2}[profile]
        if st.tokens > 0:
            if tier_of(final) == 0:
                st.tokens -= 1
                st.tokens_used += 1
                die = rng.randint(1, 36)
                final = build(die)
                modified = True
            elif tier_of(final) in (1, 2, 3) and st.tokens >= (4 - aggr) // 1:
                nudge = 6 if st.has("irfan_zari_buk") else 4
                nxt = TIER_START[tier_of(final) + 1]
                if nxt - final <= nudge:
                    st.tokens -= 1
                    st.tokens_used += 1
                    final = min(36, final + nudge)
                    modified = True
    st.dice_tiers[tier_of(final)] += 1
    st.dice_count += 1
    return final


def learn_skills(st, profile, rng):
    while st.skill_points > 0:
        plan = SKILL_PLAN[profile]
        pick = None
        if plan:
            for sid in plan:
                if sid not in st.skills:
                    pick = sid
                    break
        else:
            options = []
            for br in SKILL_TREE.values():
                for i, sid in enumerate(br):
                    if sid not in st.skills and (i == 0 or br[i - 1] in st.skills):
                        options.append(sid)
            pick = rng.choice(options) if options else None
        if not pick:
            break
        st.skills.add(pick)
        st.skill_points -= 1


# --------------------------------------------------------------------------- Koşu
class Result:
    pass


def run_once(chapters, profile, rng):
    st = State()
    scene_map = {s["id"]: s for ch in chapters.values() for s in ch["scenes"]}
    res = Result()
    res.profile = profile
    res.day_end = {}
    res.death_scene = None
    res.death_cause = None
    res.death_day = None
    res.stuck = None
    res.completed = False
    res.choices_taken = Counter()
    res.choices_seen = set()
    res.seq = []
    cur = scene_map[chapters[1]["entry_scene_id"]]
    st.transition(cur)
    steps = 0
    while not st.ending and steps < MAX_STEPS:
        steps += 1
        use_items(st, profile, rng)
        auto_equip(st)
        cur = scene_map[st.scene]
        cands = [c for c in cur["choices"] if st.selectable(c)]
        for c in cur["choices"]:
            if st.visible(c):
                res.choices_seen.add(c["id"])
        if not cands:
            res.stuck = st.scene
            break
        c = policy(st, profile, cands, rng)
        res.choices_taken[c["id"]] += 1
        if c["requires_dice"]:
            final = roll_dice(st, c, profile, rng)
            o = c["dice_outcomes"][BANDS[tier_of(final)][0]]
            stats = st.mitigate(combine(c.get("stat_changes", {}), o.get("stat_changes", {})), c.get("dice_tag"))
            flags = list(c.get("set_flags", [])) + list(o.get("set_flags", []))
            grants = list(c.get("grant_items", [])) + list(o.get("grant_items", []))
            nxt = o["next_scene_id"]
        else:
            stats, flags, grants = c.get("stat_changes", {}), c.get("set_flags", []), c.get("grant_items", [])
            nxt = c["next_scene_id"]
            if c.get("stay_in_scene"):
                st.apply_effects(stats, flags, grants)
                st.used.add(c["id"])
                if st.ending:
                    break
                continue
        day_of_next = int(nxt[1])
        if day_of_next > st.day:
            st.apply_effects(stats, flags, grants)
            if st.ending:
                break
            res.day_end[st.day] = snapshot(st)
            st.skill_points += 1
            learn_skills(st, profile, rng)
            if nxt in scene_map:
                if "irfan_kaderin_nabzi" in st.skills:
                    st.tokens = min(st.token_cap, st.tokens + 1)
                st.transition(scene_map[nxt])
            else:
                res.completed = True  # 4. Gün henüz yok: koşu Gün 3 sonunda tamamlandı
                break
        else:
            if nxt not in scene_map:
                res.stuck = f"eksik:{nxt}"
                break
            st.transition(scene_map[nxt], stats, flags, grants)
    if steps >= MAX_STEPS and not st.ending and not res.completed and res.stuck is None:
        res.stuck = f"döngü:{st.scene}"
    if st.ending == "death":
        res.death_scene = cur["id"]
        res.death_day = cur["day"]
        res.death_cause = "açlık/susuzluk" if (st.hunger == 0 or st.thirst == 0) else "hasar (zar/seçim)"
    res.state = st
    res.visited = set(st.visited)
    res.final = snapshot(st)
    return res


def combine(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return out


def snapshot(st):
    return {"health": st.health, "hunger": st.hunger, "thirst": st.thirst, "gold": st.gold, "tokens": st.tokens,
            "bag": len(st.bag), "bag_level": st.bag_level, "equip": len(st.stash), "skills": len(st.skills),
            "combat": sum(i["tags"].get("combat", 0) for i in st.equipped_items()),
            "dr": sum(i["dr"] for i in st.equipped_items())}


# --------------------------------------------------------------------------- Rapor
def pct(vals, p):
    if not vals:
        return 0
    vals = sorted(vals)
    k = (len(vals) - 1) * p / 100
    lo, hi = int(math.floor(k)), int(math.ceil(k))
    return vals[lo] + (vals[hi] - vals[lo]) * (k - lo)


def mean(vals):
    return statistics.fmean(vals) if vals else float("nan")


def build_report(results, chapters, runs, seed):
    L = []
    P = L.append
    total = len(results)
    scene_ids = [s["id"] for ch in chapters.values() for s in ch["scenes"]]
    scene_day = {s["id"]: ch["day"] for ch in chapters.values() for s in ch["scenes"]}
    P(f"# Playtest / Denge Raporu (seed={seed}, {runs} koşu x {len(PROFILES)} profil = {total} oyun)\n")
    P("Motor: -3 Tokluk / -4 Susuzluk, çanta (3/6/9), ekipman bonusları, yetenekler, d36 bantları, dallanma, `stay_in_scene`.\n")

    # ---- genel sonuç
    P("## 1. Genel sonuç\n")
    P("| Profil | Tamamladı (Gün 3 sonu) | Öldü | Takıldı | Ort. adım | Ort. sahne |")
    P("|---|---|---|---|---|---|")
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr]
        done = sum(1 for r in rs if r.completed)
        dead = sum(1 for r in rs if r.state.ending == "death")
        stuck = sum(1 for r in rs if r.stuck)
        P(f"| {PROFILE_LABEL[pr]} | {done / len(rs):.0%} | {dead / len(rs):.0%} | {stuck / len(rs):.0%} | "
          f"{mean([sum(r.choices_taken.values()) for r in rs]):.0f} | {mean([len(r.visited) for r in rs]):.1f} |")
    alld = sum(1 for r in results if r.state.ending == "death")
    P(f"\n**Toplam ölüm oranı: {alld / total:.1%}**\n")

    # ---- gün sonu
    P("## 2. Gün sonu ortalamaları (o güne ulaşıp hayatta bitirenler)\n")
    for day in (1, 2, 3):
        P(f"### Gün {day} sonu")
        P("| Profil | Hayatta kalan | Can | Tokluk | Susuzluk | Altın (ort / medyan / p90) | Jeton | Çanta | Ekipman | Savaş bonusu | Zırh |")
        P("|---|---|---|---|---|---|---|---|---|---|---|")
        for pr in PROFILES:
            rs = [r for r in results if r.profile == pr]
            ends = [r.day_end[day] for r in rs if day in r.day_end]
            reached = sum(1 for r in rs if any(scene_day.get(v) == day for v in r.visited))
            if not ends:
                P(f"| {PROFILE_LABEL[pr]} | 0/{reached} | - | - | - | - | - | - | - | - | - |")
                continue
            g = [e["gold"] for e in ends]
            P(f"| {PROFILE_LABEL[pr]} | {len(ends)}/{reached} | {mean([e['health'] for e in ends]):.0f} | "
              f"{mean([e['hunger'] for e in ends]):.0f} | {mean([e['thirst'] for e in ends]):.0f} | "
              f"{mean(g):.0f} / {pct(g, 50):.0f} / {pct(g, 90):.0f} | {mean([e['tokens'] for e in ends]):.1f} | "
              f"{mean([e['bag'] for e in ends]):.1f} | {mean([e['equip'] for e in ends]):.1f} | "
              f"+{mean([e['combat'] for e in ends]):.1f} | -{mean([e['dr'] for e in ends]):.1f} |")
        allends = [r.day_end[day] for r in results if day in r.day_end]
        if allends:
            P(f"\nTüm profiller: Can {mean([e['health'] for e in allends]):.0f}, Tokluk {mean([e['hunger'] for e in allends]):.0f}, "
              f"Susuzluk {mean([e['thirst'] for e in allends]):.0f}, Altın {mean([e['gold'] for e in allends]):.0f}.\n")

    # ---- ölüm yerleri
    P("## 3. Ölüm oranı (güne göre) ve en tehlikeli sahneler\n")
    P("| Profil | Gün 1 | Gün 2 | Gün 3 |")
    P("|---|---|---|---|")
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr]
        row = []
        for day in (1, 2, 3):
            row.append(f"{sum(1 for r in rs if r.death_day == day) / len(rs):.1%}")
        P(f"| {PROFILE_LABEL[pr]} | " + " | ".join(row) + " |")
    cnt = Counter(r.death_scene for r in results if r.death_scene)
    if cnt:
        P("\nEn çok ölünen sahneler:")
        for sid, n in cnt.most_common(8):
            P(f"- `{sid}`: {n} ölüm ({n / total:.1%})")
    P("\nÖlüm nedeni (Tokluk/Susuzluk 0 iken mi, yoksa doğrudan hasarla mı):\n")
    P("| Profil | Açlık/Susuzluk | Hasar (zar/seçim) |")
    P("|---|---|---|")
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr and r.state.ending == "death"]
        c1 = sum(1 for r in rs if r.death_cause == "açlık/susuzluk")
        P(f"| {PROFILE_LABEL[pr]} | {c1} | {len(rs) - c1} |")
    # açlık / susuzluk
    P("\n### Tokluk/Susuzluk krizi (kaynak 0'a düşünce -15 Can)\n")
    P("| Profil | Ort. açlık krizi | Ort. susuzluk krizi | Kriz yaşayan koşu | Çanta taşması (eşya anında kullanıldı) |")
    P("|---|---|---|---|---|")
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr]
        crisis = sum(1 for r in rs if r.state.starve_hunger or r.state.starve_thirst)
        P(f"| {PROFILE_LABEL[pr]} | {mean([r.state.starve_hunger for r in rs]):.2f} | {mean([r.state.starve_thirst for r in rs]):.2f} | "
          f"{crisis / len(rs):.0%} | {mean([r.state.overflow for r in rs]):.2f} |")

    # ---- zar
    P("\n## 4. Zar dağılımı\n")
    P("| Profil | Ort. zar / koşu | Felaket 1–6 | Kötü 7–15 | Nötr 16–25 | Başarı 26–33 | Kritik 34–36 | Harcanan jeton |")
    P("|---|---|---|---|---|---|---|---|")
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr]
        tiers = Counter()
        for r in rs:
            tiers.update(r.state.dice_tiers)
        n = sum(tiers.values()) or 1
        P(f"| {PROFILE_LABEL[pr]} | {mean([r.state.dice_count for r in rs]):.1f} | "
          + " | ".join(f"{tiers[i] / n:.0%}" for i in range(5)) + f" | {mean([r.state.tokens_used for r in rs]):.1f} |")

    # ---- ekonomi
    P("\n## 5. Ekonomi\n")
    P("| Profil | Kazanılan altın / koşu | Harcanan altın / koşu | Harcama oranı | Gün 3 sonu altın (ort / p90 / max) |")
    P("|---|---|---|---|---|")
    flags_econ = []
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr]
        gain = mean([r.state.gold_gained for r in rs])
        spent = mean([r.state.gold_spent for r in rs])
        ends = [r.day_end[3]["gold"] for r in rs if 3 in r.day_end]
        if ends:
            P(f"| {PROFILE_LABEL[pr]} | {gain:.0f} | {spent:.0f} | {spent / gain:.0%} | {mean(ends):.0f} / {pct(ends, 90):.0f} / {max(ends)} |")
            if mean(ends) > 150:
                flags_econ.append(f"{PROFILE_LABEL[pr]}: Gün 3 sonunda ortalama {mean(ends):.0f} altın biriktirilmiş (harcanamayan altın).")
        else:
            P(f"| {PROFILE_LABEL[pr]} | {gain:.0f} | {spent:.0f} | {spent / gain:.0%} | - |" if gain else f"| {PROFILE_LABEL[pr]} | 0 | 0 | - | - |")
    P("\nTüketilebilir kullanımı (ortalama / koşu): " + ", ".join(
        f"{k} {mean([r.state.consumed[k] for r in results]):.1f}" for k in ("su_matarasi", "kurutulmus_et", "sifa_merhemi", "panzehir")))
    P("")

    # ---- erişim
    P("## 6. Sahne erişimi\n")
    visited_all = Counter()
    for r in results:
        visited_all.update(r.visited)
    never = [s for s in scene_ids if visited_all[s] == 0]
    P(f"- Hiç girilmeyen sahne: **{len(never)}** / {len(scene_ids)}" + (": " + ", ".join(f"`{s}`" for s in never) if never else ""))
    rare = [(s, visited_all[s]) for s in scene_ids if 0 < visited_all[s] < total * 0.01]
    P(f"- %1'den az koşuda girilen sahneler: " + (", ".join(f"`{s}` ({n})" for s, n in rare) if rare else "yok"))
    P("\nProfil bazında hiç girilmeyen sahneler:")
    for pr in PROFILES:
        v = set()
        for r in results:
            if r.profile == pr:
                v |= r.visited
        miss = [s for s in scene_ids if s not in v]
        P(f"- {PROFILE_LABEL[pr]}: {len(miss)}" + (" → " + ", ".join(f"`{s}`" for s in miss) if miss else ""))
    P("\nDallanma kullanımı (tüm koşularda sahneye giriş oranı):")
    branches = [s for s in scene_ids if re.match(r"d\d_s\d{2}[a-z]_", s)] + [
        "d2_s07_muhafiz_pell_barikati", "d2_s22_pusudan_sonra", "d3_s02_ilan_duvari", "d3_s14_lonca_mahzeni",
        "d3_s20_yanan_sokaklar", "d1_s10_terk_degirmen", "d1_s17_kul_ovasi", "d2_s14_karantina_kapisi"]
    for s in dict.fromkeys(branches):
        reach = sum(1 for r in results if s in r.visited)
        base = sum(1 for r in results if scene_day.get(s) and any(scene_day.get(v) == scene_day[s] for v in r.visited)) or 1
        P(f"- `{s}`: {reach / total:.0%} (gün içine giren koşuların %{reach / base:.0%}'i)")

    # ---- seçim kapsamı
    P("\n## 7. Seçim kapsamı\n")
    taken = Counter()
    seen = set()
    for r in results:
        taken.update(r.choices_taken)
        seen |= r.choices_seen
    all_choices = [(s["id"], c["id"]) for ch in chapters.values() for s in ch["scenes"] for c in s["choices"]]
    never_visible = [f"{sid}/{cid}" for sid, cid in all_choices if cid not in seen]
    never_taken = [f"{sid}/{cid}" for sid, cid in all_choices if cid in seen and taken[cid] == 0]
    P(f"- Toplam seçim: {len(all_choices)}; hiç görünür olmayan (bayrak/yetenek/kilit koşulu hiç sağlanmayan): **{len(never_visible)}**")
    if never_visible:
        P("  - " + ", ".join(f"`{x}`" for x in never_visible[:40]) + (" …" if len(never_visible) > 40 else ""))
    P(f"- Görünür olup hiç seçilmeyen: **{len(never_taken)}**")
    if never_taken:
        P("  - " + ", ".join(f"`{x}`" for x in never_taken[:30]) + (" …" if len(never_taken) > 30 else ""))

    # ---- yapısal denetim
    setters = defaultdict(set)
    for ch in chapters.values():
        for sc in ch["scenes"]:
            for c in sc["choices"]:
                fl = set(c.get("set_flags", []))
                for o in (c.get("dice_outcomes") or {}).values():
                    fl |= set(o.get("set_flags", []))
                for f in fl:
                    setters[f].add(c["id"])
    P("\n### Hiç görünür olmayan seçimlerin gerekçesi\n")
    if not never_visible:
        P("- Yok.")
    by_id = {c["id"]: (sc, c) for ch in chapters.values() for sc in ch["scenes"] for c in sc["choices"]}
    for key in never_visible:
        cid = key.split("/")[1]
        sc, c = by_id[cid]
        why = []
        for f in c.get("required_flags", []):
            src = setters.get(f)
            if not src:
                why.append(f"`{f}` hiçbir seçimde verilmiyor (**kopuk zincir**)")
            else:
                shown = sorted(src)[:3]
                why.append(f"`{f}` ← {', '.join('`'+x+'`' for x in shown)}")
        for sk in c.get("required_skills", []):
            why.append(f"yetenek `{sk}`")
        for u in c.get("required_unlocks", []):
            why.append(f"kilit `{u}`")
        P(f"- `{key}`: " + "; ".join(why))
    P("\n### Yetenek kapılı seçimlerin erişilebilirliği (Kamp Ateşi puanı gün sonunda verilir: Gün N'de N-1 puan)\n")
    tier_of_skill = {sid: i + 1 for br in SKILL_TREE.values() for i, sid in enumerate(br)}
    bad = []
    for ch in chapters.values():
        for sc in ch["scenes"]:
            for c in sc["choices"]:
                for sk in c.get("required_skills", []):
                    need = tier_of_skill[sk]
                    have = sc["day"] - 1
                    st_ = "OK" if need <= have else "**ERİŞİLEMEZ**"
                    P(f"- `{sc['id']}/{c['id']}`: `{sk}` (kademe {need}) → o gün {have} puan → {st_}")
                    if need > have:
                        bad.append(f"{sc['id']}/{c['id']}")
    structural_bad = bad

    # ---- takılma
    P("\n## 8. Takılma / döngü\n")
    stucks = Counter(r.stuck for r in results if r.stuck)
    if stucks:
        for k, n in stucks.most_common(10):
            P(f"- `{k}`: {n} koşu")
    else:
        P("- Takılan koşu yok (her durumda seçilebilir bir seçenek vardı; döngü tespit edilmedi).")

    # ---- bulgu
    P("\n## 9. Otomatik bulgular\n")
    findings = []
    for pr in PROFILES:
        rs = [r for r in results if r.profile == pr]
        d = sum(1 for r in rs if r.state.ending == "death") / len(rs)
        if d > 0.25:
            findings.append(f"**Yüksek ölüm**: {PROFILE_LABEL[pr]} profilinde ölüm oranı %{d * 100:.0f}.")
        if d == 0:
            findings.append(f"Ölüm yok: {PROFILE_LABEL[pr]} profilinde ölüm oranı %0 (zorluk düşük olabilir).")
    for day in (1, 2, 3):
        ends = [r.day_end[day] for r in results if day in r.day_end]
        if ends:
            if mean([e["hunger"] for e in ends]) > 85 and mean([e["thirst"] for e in ends]) > 85:
                findings.append(f"Gün {day} sonunda Tokluk/Susuzluk ortalaması çok yüksek: kaynak baskısı düşük.")
            if mean([e["gold"] for e in ends]) > 150:
                findings.append(f"Gün {day} sonunda ortalama altın {mean([e['gold'] for e in ends]):.0f}: ekonomi şişkin görünüyor.")
            if mean([e["health"] for e in ends]) < 35:
                findings.append(f"Gün {day} sonunda ortalama Can {mean([e['health'] for e in ends]):.0f}: çok düşük (yıpratıcı).")
    findings.extend(flags_econ)
    if never:
        findings.append(f"{len(never)} sahne hiç ziyaret edilmedi.")
    for b in structural_bad:
        findings.append(f"**Yapısal**: `{b}` yetenek kademesi o gün kazanılabilecek puandan yüksek; seçim o gün ASLA açılamaz.")
    if never_visible:
        findings.append(f"{len(never_visible)} seçim hiçbir koşuda görünür olmadı (bayrak zinciri kopuk olabilir).")
    if not findings:
        findings.append("Belirgin bir denge sorunu otomatik olarak tespit edilmedi.")
    for f in findings:
        P(f"- {f}")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20260101)
    ap.add_argument("--no-file", action="store_true")
    a = ap.parse_args()
    chapters = {d: json.load(open(os.path.join(ROOT, "assets", "data", f"day{d}.json"), encoding="utf-8")) for d in (1, 2, 3)}
    rng = random.Random(a.seed)
    results = []
    for pr in PROFILES:
        for _ in range(a.runs):
            results.append(run_once(chapters, pr, random.Random(rng.random())))
    report = build_report(results, chapters, a.runs, a.seed)
    print(report)
    if not a.no_file:
        out = os.path.join(ROOT, "docs", "PLAYTEST_REPORT.md")
        with open(out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"(rapor: {os.path.relpath(out, ROOT)})", file=sys.stderr)


if __name__ == "__main__":
    main()
