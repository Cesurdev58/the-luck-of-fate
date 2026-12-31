#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1–7. Gün denge simülatörü (motor yamalarıyla uyumlu).

`playtest_sim.py` motorunu temel alır ve şu güncel kuralları ekler:
  forbidden_flags, remove_flags, required_items / consume_items, +4 pasif zar bonusu tavanı, yeni yoldaşın eskisinin bayrağını
  silmesi, dolu çanta + tam statta +5 Altın / tekrar eden ekipmanda +8 Altın telafisi, finaller (ending_type), 7 günlük akış.

Kullanım:
  python3 scripts/balance_sim.py                 # 4 profil x 300 koşu
  python3 scripts/balance_sim.py --runs 100 --seed 7 --no-file
JSON verilerini DEĞİŞTİRMEZ. Rapor: stdout + docs/BALANCE_REPORT.md
"""
import argparse, json, os, random, re, statistics, sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import playtest_sim as P  # noqa: E402

ROOT = P.ROOT
PROFILES = P.PROFILES + ["hedefci"]
P.PROFILE_LABEL["hedefci"] = "Hedefçi (final avcısı)"
P.SKILL_PLAN["hedefci"] = ["irfan_kaderin_nabzi", "irfan_run_okuyucu", "irfan_zari_buk"]
GOAL = {"tespih_parcasi_alindi", "murit_kemik_parcasi", "cocugun_kemik_parcasi", "kaide_kemik_parcasi", "kule_maskesi_bulundu", "kule_gunlugu_bulundu",
        "sapel_parsomeni_alindi", "yoldas_bag_guclu", "yoldas_sadik", "arsiv_gercegi_cozuldu", "mira_iz_bulundu",
        "gercek_final_kilidi_acildi", "sevra_muttefik", "sevra_kardes_gercegi", "merhamet_6", "arsiv_korundu",
        "parsomen_tabletle_eslesti", "arsiv_runlari_okundu", "defter_okundu", "onceki_dongu_notu_okundu", "marn_tabletleri_okudu", "sevra_fedakarlik", "halk_guclu"}
FINAL_PRIORITY = ["c17_kafes_defter", "c17_kafes_sadik", "c17_kafes_run", "c17_huzur", "c17_huzur_gunluk", "c17_huzur_kemik", "c17_huzur_cocuk",
                  "c17_huzur_parsomen", "c17_huzur_arsiv", "c17_huzur_kaide", "c17_dongu_reddet", "c17_dongu", "c17_feda"]
MAX_STEPS = 2500
DAYS = range(1, 8)


class State(P.State):
    def __init__(self):
        super().__init__()
        self.drain = defaultdict(lambda: [0, 0])      # gün -> [tokluk, susuzluk] sahne tüketimi toplamı
        self.day_scenes = Counter()                    # gün -> ziyaret edilen sahne sayısı
        self.day_dice = Counter()                      # gün -> görülen zar sayısı
        self.end_type = None

    # --- seçenek görünürlüğü ve seçilebilirlik (GameState.isChoiceVisible / canSelectChoice)
    def has_items(self, ids):
        avail = list(self.bag) + list(self.stash)
        for i in ids:
            if i in avail:
                avail.remove(i)
            else:
                return False
        return True

    def visible(self, c):
        if not super().visible(c):
            return False
        return not any(f in self.flags for f in c.get("forbidden_flags", []))

    def selectable(self, c):
        return (super().selectable(c) and self.has_items(c.get("required_items", []))
                and self.has_items(c.get("consume_items", [])))

    # --- bayrak / eşya
    def add_flags(self, flags):
        for f in flags:
            if f in P.COMPANIONS:
                for other in P.COMPANIONS:
                    if other != f:
                        self.flags.discard(other)
            fresh = f not in self.flags
            self.flags.add(f)
            item = P.FLAG_GRANTS.get(f)
            if fresh and item:
                self.grant(item)

    def remove_flags(self, flags):
        for f in flags:
            self.flags.discard(f)

    def consume(self, ids):
        for i in ids:
            if i in self.bag:
                self.bag.remove(i)
            elif i in self.stash:
                self.stash.remove(i)
                for s in [k for k, v in self.equipped.items() if v == i]:
                    del self.equipped[s]

    def grant(self, iid):
        it = P.ITEMS.get(iid)
        if not it:
            return
        if it["kind"] == "consumable":
            if len(self.bag) < self.bag_slots:
                self.bag.append(iid)
                return
            e = it["effect"]
            room = ((e.get("health", 0) > 0 and self.health < 100) or (e.get("hunger", 0) > 0 and self.hunger < 100)
                    or (e.get("thirst", 0) > 0 and self.thirst < 100))
            if room:
                self.overflow += 1
                self.apply_stats(e)
            else:
                self.gold += 5
                self.gold_gained += 5
        elif it["kind"] == "equipment":
            if iid in self.stash:
                self.gold += 8
                self.gold_gained += 8
                return
            self.stash.append(iid)
            if self.equipped.get(it["slot"]) is None:
                self.equipped[it["slot"]] = iid
        else:
            if it["bag"] > self.bag_level:
                self.bag_level = it["bag"]

    def apply_effects(self, stats, flags, grants, remove=(), consume=()):
        """applyChoiceEffects: kaldır → tüket → stat → bayrak → eşya."""
        self.remove_flags(remove)
        self.consume(consume)
        if stats:
            self.apply_stats(stats)
        self.add_flags(flags)
        for g in grants:
            self.grant(g)

    def transition(self, scene, stats=None, flags=(), grants=(), remove=(), consume=()):
        """transitionToScene: kaldır → tüket → bayrak → eşya → stat → sahne tüketimi."""
        self.remove_flags(remove)
        self.consume(consume)
        if flags:
            self.add_flags(flags)
        for g in grants:
            self.grant(g)
        if stats:
            self.apply_stats(stats)
        if not scene.get("skip_scene_drain") and not scene.get("is_ending") and self.health > 0 and not self.ending:
            h0, t0 = self.hunger, self.thirst
            self.hunger = max(0, self.hunger - P.SCENE_HUNGER)
            self.thirst = max(0, self.thirst - P.SCENE_THIRST)
            self.drain[scene["day"]][0] += h0 - self.hunger
            self.drain[scene["day"]][1] += t0 - self.thirst
            if self.hunger == 0:
                self.health = max(0, self.health - P.STARVE_PEN)
                self.starve_hunger += 1
            if self.thirst == 0:
                self.health = max(0, self.health - P.STARVE_PEN)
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
            self.day_scenes[scene["day"]] += 1
            if scene.get("is_ending"):
                self.ending = scene["ending_type"]

    def dice_bonus(self, choice):
        total, soften = super().dice_bonus(choice)
        return max(0, min(4, total)), soften          # DiceBonus.maxTotalBonus


def roll(st, choice, profile, rng):
    st.day_dice[st.day] += 1
    return P.roll_dice(st, choice, profile, rng)


def goal_score(st, c):
    new = [f for f in c.get("set_flags", []) if f in GOAL and f not in st.flags]
    if c["requires_dice"]:
        for band in ("26-33", "34-36"):
            new += [f for f in c["dice_outcomes"][band].get("set_flags", []) if f in GOAL and f not in st.flags]
    return len(set(new))


MERCY_RE = re.compile(r"(yardim|kurtar|merhamet|affet|koru(n|du)|_bag_)")
# Vicdan: bedelli iyiliği (yardım/kurtarma/af) seçme olasılığı. Gerçek oyuncular iyiliği bedeline rağmen seçer;
# eski sim bunu hiç yapmıyordu (Tilda zinciri sohbetçide %0).
MERCY_P = {"temkinli": 0.35, "riskci": 0.25, "sohbetci": 0.6}  # hedefçi kendi hedef skorunu izler
# Merak: temkinli oyuncu güvenli (zarsız, en çok 5 puanlık bedelli) incelemeleri de okur; eski sim hiç okumuyordu (kule maskesi %0).
EXPLORE_P = {"temkinli": 0.5, "riskci": 0.4}  # yağmacı da yerdeki eşyayı alır


def _flags_of(c):
    fl = list(c.get("set_flags", []))
    if c["requires_dice"]:
        for band in ("16-25", "26-33", "34-36"):
            fl += c["dice_outcomes"][band].get("set_flags", [])
    return fl


def _safe(c):
    return not c["requires_dice"] and all(v >= -5 for k, v in c.get("stat_changes", {}).items() if k != "gold")  # küçük bedel (≤5) sorun değil


def conscience(st, profile, cands, rng):
    if profile == "rastgele":
        return None
    mercy = [c for c in cands if any(MERCY_RE.search(f) and f not in st.flags for f in _flags_of(c))
             and (not c["requires_dice"] or profile != "temkinli") and st.health > 40
             and st.gold + c.get("stat_changes", {}).get("gold", 0) >= 0]
    if mercy and rng.random() < MERCY_P.get(profile, 0):
        return rng.choice(mercy)
    p = EXPLORE_P.get(profile, 0)
    stays = [c for c in cands if c.get("stay_in_scene") and _safe(c) and c["id"] not in st.used]
    if stays and rng.random() < p:
        return rng.choice(stays)
    return None


def policy(st, profile, cands, rng):
    cur = st.scene
    if profile != "rastgele" and cur != "d7_s17_son_karar" and P.need_pick(st, cands, rng, "sohbetci" if profile == "hedefci" else profile) is None:
        v = conscience(st, profile, cands, rng)
        if v is not None:
            return v
    if profile != "rastgele" and cur == "d7_s17_son_karar":
        for cid in FINAL_PRIORITY:                 # mümkünse en iyi final (rastgele hariç tüm profiller)
            for c in cands:
                if c["id"] == cid:
                    return c
    if profile == "hedefci":
        scored = [(goal_score(st, c), 1 if c.get("stay_in_scene") else 0, c) for c in cands]
        scored = [x for x in scored if x[0] > 0]
        if scored:
            scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
            return scored[0][2]
        return P.policy(st, "sohbetci", cands, rng)
    return P.policy(st, profile, cands, rng)


class Result:
    pass


def run_once(chapters, profile, rng):
    P.State = State
    st = State()
    scene_map = {s["id"]: s for ch in chapters.values() for s in ch["scenes"]}
    res = Result()
    res.profile, res.day_end, res.died_day, res.stuck, res.entrance = profile, {}, None, None, None
    cur = scene_map[chapters[1]["entry_scene_id"]]
    st.transition(cur)
    steps = 0
    while not st.ending and steps < MAX_STEPS:
        steps += 1
        eng = "sohbetci" if profile == "hedefci" else profile
        P.use_items(st, eng, rng)
        P.auto_equip(st)
        cur = scene_map[st.scene]
        cands = [c for c in cur["choices"] if st.selectable(c)]
        if not cands:
            res.stuck = st.scene
            break
        c = policy(st, profile, cands, rng)
        remove, consume = c.get("remove_flags", []), c.get("consume_items", [])
        if c["requires_dice"]:
            final = roll(st, c, eng, rng)
            o = c["dice_outcomes"][P.BANDS[P.tier_of(final)][0]]
            stats = st.mitigate(P.combine(c.get("stat_changes", {}), o.get("stat_changes", {})), c.get("dice_tag"))
            flags = list(c.get("set_flags", [])) + list(o.get("set_flags", []))
            grants = list(c.get("grant_items", [])) + list(o.get("grant_items", []))
            remove = list(remove) + list(o.get("remove_flags", []))
            nxt = o["next_scene_id"]
        else:
            stats, flags, grants, nxt = c.get("stat_changes", {}), c.get("set_flags", []), c.get("grant_items", []), c["next_scene_id"]
            if c.get("stay_in_scene"):
                st.apply_effects(stats, flags, grants, remove, consume)
                st.used.add(c["id"])
                if st.ending:
                    break
                continue
        if "giris_baca" in flags or "giris_hacilar" in flags or "giris_sarnic" in flags:
            res.entrance = [f for f in flags if f.startswith("giris_")][0]
        if nxt not in scene_map:
            res.stuck = f"eksik:{nxt}"
            break
        nday = scene_map[nxt]["day"]
        if nday > st.day and not scene_map[nxt].get("is_ending"):
            st.apply_effects(stats, flags, grants, remove, consume)
            if st.ending:
                break
            res.day_end[st.day] = P.snapshot(st)
            st.skill_points += 1
            P.learn_skills(st, profile, rng)
            if "irfan_kaderin_nabzi" in st.skills:
                st.tokens = min(st.token_cap, st.tokens + 1)
            st.transition(scene_map[nxt])
        else:
            st.transition(scene_map[nxt], stats, flags, grants, remove, consume)
    if not st.ending and res.stuck is None:
        res.stuck = f"döngü:{st.scene}"
    res.hp_death = st.ending == "death" and st.health <= 0
    if res.hp_death:
        res.died_day = scene_map[st.scene]["day"] if st.scene else None
    res.state = st
    res.ending = st.ending
    return res


def mean(v):
    return statistics.fmean(v) if v else 0.0


def build_report(results, runs, seed, chapters):
    L = []
    A = L.append
    A("# 7 Günlük Denge Simülasyonu\n")
    A(f"Profil başına {runs} koşu (toplam {len(results)}), seed {seed}. Motor: yamalı kurallar (+4 bonus tavanı, eşya tüketimi, "
      f"yoldaş değişimi, telafiler). Profiller: " + ", ".join(P.PROFILE_LABEL[p] for p in PROFILES) + ".\n")
    stuck = [r for r in results if r.stuck]
    A(f"**Çıkmaz/döngü:** {len(stuck)} / {len(results)} koşu" + (f" → {Counter(r.stuck for r in stuck).most_common(5)}" if stuck else "") + "\n")

    def day_table(rs, title):
        A(f"### {title}\n")
        A("| Gün | Ort. sahne | Ort. zar | Drain Tokluk | Drain Susuzluk | Bitiş Altın | Bitiş Jeton | Bitiş Can | Bu günde ölüm |")
        A("|---|---|---|---|---|---|---|---|---|")
        for d in DAYS:
            entered = [r for r in rs if r.state.day_scenes[d] > 0]
            if not entered:
                continue
            ends = [r.day_end[d] for r in entered if d in r.day_end]
            dead = sum(1 for r in entered if r.died_day == d)
            A(f"| {d} | {mean([r.state.day_scenes[d] for r in entered]):.1f} | {mean([r.state.day_dice[d] for r in entered]):.1f} | "
              f"{mean([r.state.drain[d][0] for r in entered]):.0f} | {mean([r.state.drain[d][1] for r in entered]):.0f} | "
              f"{mean([e['gold'] for e in ends]):.0f} | {mean([e['tokens'] for e in ends]):.1f} | "
              f"{mean([e['health'] for e in ends]):.0f} | {dead}/{len(entered)} (%{100 * dead / len(entered):.1f}) |")
        A("")

    day_table(results, "Tüm profiller")
    for p in PROFILES:
        day_table([r for r in results if r.profile == p], P.PROFILE_LABEL[p])

    A("### Finaller (profil bazında)\n")
    A("| Profil | Can 0 (ölüm) | Ölüm finali (karar) | Sonsuz Döngü | Huzurlu Dönüş | Asıl Hikâye | Çıkmaz |")
    A("|---|---|---|---|---|---|---|")
    for p in PROFILES:
        rs = [r for r in results if r.profile == p]
        n = len(rs)
        cnt = Counter(r.ending for r in rs)
        hp = sum(1 for r in rs if r.hp_death)
        cnt["death_choice"] = cnt["death"] - hp
        cnt["hp"] = hp
        f = lambda k: f"{cnt[k]} (%{100 * cnt[k] / n:.0f})"
        A(f"| {P.PROFILE_LABEL[p]} | {f('hp')} | {f('death_choice')} | {f('endless_loop')} | {f('peaceful_return')} | {f('true_story_begins')} | {sum(1 for r in rs if r.stuck)} |")
    A("")

    A("### 5. Gün: tek rotada görülen zar sayısı\n")
    A("Rota = seçilen Manastır girişi (baca / hacılar kapısı / sarnıç). Not: 11 zarlı seçim bir günde 11 *farklı* seçim fırsatıdır; "
      "oyuncu rota başına en çok bunların bir alt kümesini görür.\n")
    A("| Rota | Koşu | Ort. zar | Min | Maks |")
    A("|---|---|---|---|---|")
    d5 = [r for r in results if r.state.day_scenes[5] > 0]
    for ent in ("giris_baca", "giris_hacilar", "giris_sarnic"):
        rs = [r for r in d5 if r.entrance == ent]
        if rs:
            v = [r.state.day_dice[5] for r in rs]
            A(f"| {ent.replace('giris_', '')} | {len(rs)} | {mean(v):.1f} | {min(v)} | {max(v)} |")
    A("")

    A("### Zar yoğunluğu (gün başına dağılım)\n")
    A("| Gün | Min | Medyan | Maks | Hedef (5–7) dışı koşu |")
    A("|---|---|---|---|---|")
    for d in DAYS:
        v = [r.state.day_dice[d] for r in results if r.state.day_scenes[d] > 0]
        if v:
            out = sum(1 for x in v if x < 5 or x > 7)
            A(f"| {d} | {min(v)} | {statistics.median(v):.0f} | {max(v)} | {out}/{len(v)} (%{100 * out / len(v):.0f}) |")
    A("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=300)
    ap.add_argument("--seed", type=int, default=20260101)
    ap.add_argument("--no-file", action="store_true")
    a = ap.parse_args()
    chapters = {d: json.load(open(os.path.join(ROOT, "assets", "data", f"day{d}.json"), encoding="utf-8")) for d in DAYS}
    rng = random.Random(a.seed)
    results = [run_once(chapters, pr, random.Random(rng.random())) for pr in PROFILES for _ in range(a.runs)]
    report = build_report(results, a.runs, a.seed, chapters)
    print(report)
    if not a.no_file:
        out = os.path.join(ROOT, "docs", "BALANCE_REPORT.md")
        open(out, "w", encoding="utf-8").write(report)
        print(f"(rapor: {os.path.relpath(out, ROOT)})", file=sys.stderr)


if __name__ == "__main__":
    main()
