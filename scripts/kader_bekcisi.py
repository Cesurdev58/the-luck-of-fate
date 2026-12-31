#!/usr/bin/env python3
"""Kader Bekçisi — hikâye mantığı denetçisi (docs/KADER_HARITASI.md §6).

7 günü tek graf olarak okur ve bayrak akış analizi yapar:
  may[s]  = s sahnesine ulaşan EN AZ BİR yolda set edilmiş olabilecek bayraklar
  must[s] = s sahnesine ulaşan BÜTÜN yollarda kesin set edilmiş bayraklar (remove_flags siler)
Kurallar (docs/kader_sozlesmesi.json ile beslenir):
  E1 ulasilamaz_secenek   required_flags'ten biri o sahnede hiçbir yolda set edilemiyor
  E2 ulasilamaz_sahne     giriş sahnesinden erişilemeyen sahne
  E3 bilinmeyen_terim     metinde terim geçiyor ama öğreten bayrak ne must'ta ne seçeneğin required'ında
  E4 olu_konusuyor        karakterin ölüm/ayrılık bayrağı may'de iken sahne gövdesinde konuşuyor
                          (ya da seçenekte/sonuçta konuşup ilgili bayrak forbidden değil)
  E5 cift_secenek         aynı sahnede aynı metinli iki seçenek birlikte görünebiliyor
  E6 hasatsiz_dugum       sözleşmedeki kader düğümü bayrağı ekim gününden en az 1 gün sonra okunmuyor
  W1 sonucsuz_bayrak      set edilip hiçbir yerde okunmayan bayrak (kozmetik_ öneki hariç) — sayı raporu
  W2 zaman                bir gün içinde ikinci kez gece/şafak geçişi (anahtar kelime sezgisi)
Kullanım:
  python3 scripts/kader_bekcisi.py                 # özet + hatalar
  python3 scripts/kader_bekcisi.py --gun 1 --ayrinti
  python3 scripts/kader_bekcisi.py --json rapor.json
Çıkış kodu: E* hata varsa 1. Veriyi DEĞİŞTİRMEZ.
"""
import argparse, glob, json, os, re, sys
from collections import defaultdict, deque

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SOZ = os.path.join(ROOT, "docs", "kader_sozlesmesi.json")
BANDS = ["1-6", "7-15", "16-25", "26-33", "34-36"]
READ_KEYS = ("required_flags", "forbidden_flags", "remove_flags")


def gun_of(sid):
    m = re.match(r"d(\d)_", sid)
    return int(m.group(1)) if m else 0


def yukle():
    sahneler, giris = {}, None
    for f in sorted(glob.glob(os.path.join(ROOT, "assets", "data", "day*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        if d["day"] == 1:
            giris = d["entry_scene_id"]
        for s in d["scenes"]:
            sahneler[s["id"]] = s
    return sahneler, giris


def gecisler(sc):
    """(seçenek, bant|None, etki_sozlugu, hedef) dörtlüleri. Etki = seçenek + bant birleşimi."""
    for c in sc.get("choices", []):
        base_set = list(c.get("set_flags") or [])
        base_rem = list(c.get("remove_flags") or [])
        if c.get("requires_dice"):
            for b in BANDS:
                o = (c.get("dice_outcomes") or {}).get(b)
                if not o:
                    continue
                yield c, b, base_set + list(o.get("set_flags") or []), base_rem + list(o.get("remove_flags") or []), o.get("next_scene_id")
        else:
            hedef = sc["id"] if c.get("stay_in_scene") else c.get("next_scene_id")
            yield c, None, base_set, base_rem, hedef


def akis(sahneler, giris):
    may, must = defaultdict(set), {}
    must[giris] = set()
    q, inq = deque([giris]), {giris}
    while q:
        s = q.popleft(); inq.discard(s)
        sc = sahneler.get(s)
        if not sc:
            continue
        for c, b, st, rm, hedef in gecisler(sc):
            if not hedef or hedef not in sahneler:
                continue
            ym = (may[s] | set(st))
            ymu = (must[s] | set(st)) - set(rm)
            degisti = False
            if not ym <= may[hedef]:
                may[hedef] |= ym; degisti = True
            if hedef not in must:
                must[hedef] = set(ymu); degisti = True
            else:
                kes = must[hedef] & ymu
                if kes != must[hedef]:
                    must[hedef] = kes; degisti = True
            if degisti and hedef not in inq:
                q.append(hedef); inq.add(hedef)
    return may, must


def metinler(sc):
    """(kaynak, konuşmacı, metin, seçenek|None) — sahne gövdesi, seçenek metni, cevaplar, zar sonuçları."""
    for l in sc.get("dialogue") or []:
        yield "govde", l.get("speaker"), l.get("text", ""), None
    for c in sc.get("choices", []):
        yield "secenek", None, c.get("text", ""), c
        for l in c.get("response_dialogue") or []:
            yield "cevap", l.get("speaker"), l.get("text", ""), c
        for b, o in (c.get("dice_outcomes") or {}).items():
            yield "zar", None, o.get("outcome_text", ""), c


def denetle(sahneler, giris, soz):
    may, must = akis(sahneler, giris)
    hatalar, uyarilar = [], []
    H = lambda kod, sid, msg: hatalar.append({"kod": kod, "gun": gun_of(sid), "sahne": sid, "mesaj": msg})

    # E2
    for sid in sahneler:
        if sid not in must:
            H("E2_ulasilamaz_sahne", sid, "girişten erişilemiyor")
    # E1
    for sid, sc in sahneler.items():
        if sid not in must:
            continue
        for c in sc.get("choices", []):
            eksik = [f for f in (c.get("required_flags") or []) if f not in may[sid]]
            if eksik:
                H("E1_ulasilamaz_secenek", sid, f"{c.get('id')}: {eksik} bu sahneye hiçbir yolda gelmiyor")
    # E5
    for sid, sc in sahneler.items():
        cs = sc.get("choices", [])
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                a, b = cs[i], cs[j]
                if a.get("text", "").strip() != b.get("text", "").strip():
                    continue
                ra, fa = set(a.get("required_flags") or []), set(a.get("forbidden_flags") or [])
                rb, fb = set(b.get("required_flags") or []), set(b.get("forbidden_flags") or [])
                dislar = any(x != y and any(x in g and y in g for g in soz.get("dislayan_gruplar", []))
                             for x in ra for y in rb)
                if not (ra & fb or rb & fa or dislar):
                    H("E5_cift_secenek", sid, f"{a.get('id')} ve {b.get('id')} aynı metinle birlikte görünebilir")
    # E3 terimler
    for terim, kural in (soz.get("terimler") or {}).items():
        ogreten = set(kural["ogreten"])
        desen = re.compile(kural.get("desen", r"\b" + re.escape(terim)), re.I if kural.get("buyuk_kucuk_fark_yok") else 0)
        for sid, sc in sahneler.items():
            if sid not in must or gun_of(sid) < kural.get("gun_baslangic", 1):
                continue
            if sid in set(kural.get("ogreten_sahneler", [])):
                continue
            for kaynak, konusan, metin, c in metinler(sc):
                if not desen.search(metin or ""):
                    continue
                if must[sid] & ogreten:
                    continue
                if c is not None and set(c.get("required_flags") or []) & ogreten:
                    continue
                if c is not None and kaynak in ("cevap", "zar") and set(c.get("set_flags") or []) & ogreten:
                    continue
                H("E3_bilinmeyen_terim", sid, f"'{terim}' ({kaynak}{' ' + c.get('id','') if c else ''}) öğrenilmeden geçiyor")
                break
    # E4 ölü/ayrılan karakter
    for ad, kural in (soz.get("karakterler") or {}).items():
        olum = set(kural["olum_bayraklari"])
        konusan_adlar = set(kural.get("konusmaci", [ad]))
        for sid, sc in sahneler.items():
            if sid not in must or not (may[sid] & olum):
                continue
            if sid in set(kural.get("istisna_sahneler", [])):
                continue
            for kaynak, konusan, metin, c in metinler(sc):
                if konusan not in konusan_adlar:
                    continue
                if must[sid] & set(kural.get("yasam_bayraklari", [])):
                    continue
                if c is not None and (set(c.get("forbidden_flags") or []) & olum or set(c.get("required_flags") or []) & set(kural.get("yasam_bayraklari", []))):
                    continue
                H("E4_olu_konusuyor", sid, f"{ad} ({kaynak}) konuşuyor ama {sorted(may[sid] & olum)} olabilir")
                break
    # E6 hasat
    okunan_gun = defaultdict(set)
    for sid, sc in sahneler.items():
        for c in sc.get("choices", []):
            for k in READ_KEYS:
                for f in c.get(k) or []:
                    okunan_gun[f].add(gun_of(sid))
    for d in soz.get("dugumler") or []:
        for f in d["bayraklar"]:
            if not any(g >= d["ekim_gun"] + 1 for g in okunan_gun.get(f, ())):
                hatalar.append({"kod": "E6_hasatsiz_dugum", "gun": d["ekim_gun"], "sahne": d["id"],
                                "mesaj": f"{f} ekimden (G{d['ekim_gun']}) sonra hiç okunmuyor"})
    # W1
    set_eden = defaultdict(set)
    for sid, sc in sahneler.items():
        for c, b, st, rm, h in gecisler(sc):
            for f in st:
                set_eden[f].add(gun_of(sid))
    kod_metni = " ".join(open(p, encoding="utf-8", errors="ignore").read() for p in glob.glob(os.path.join(ROOT, "lib", "**", "*.dart"), recursive=True))
    sonucsuz = sorted(f for f in set_eden if f not in okunan_gun and not f.startswith("kozmetik_") and f not in kod_metni)
    uyarilar.append({"kod": "W1_sonucsuz_bayrak", "sayi": len(sonucsuz), "toplam": len(set_eden),
                     "gunlere_gore": {g: sum(1 for f in sonucsuz if min(set_eden[f]) == g) for g in range(1, 8)}})
    # W2 zaman (sahne gövdelerinde gece→şafak geçişi sayısı)
    gece = re.compile(r"\b(gece (çöküyor|bastırıyor|basıyor|iniyor)|gece boyunca|geceyarısı|gece yarısı)\b", re.I)
    safak = re.compile(r"\b(şafak (sökü|ağar)|gün ağarıyor|sabah oluyor|ertesi sabah|şafakta)\w*", re.I)
    for g in range(1, 8):
        sira = []
        for sid in sorted((s for s in sahneler if gun_of(s) == g), key=lambda s: re.sub(r"_s(\d+)", lambda m: "_s%03d" % int(m.group(1)), s)):
            govde = " ".join(l.get("text", "") for l in sahneler[sid].get("dialogue") or [])
            if gece.search(govde): sira.append(("gece", sid))
            if safak.search(govde): sira.append(("safak", sid))
        gecis = sum(1 for (a, _), (b, _) in zip(sira, sira[1:]) if a == "gece" and b == "safak")
        if gecis > 1:
            uyarilar.append({"kod": "W2_zaman", "gun": g, "mesaj": f"{gecis} gece→şafak geçişi", "sahneler": [s for _, s in sira]})
    return hatalar, uyarilar, sonucsuz


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gun", type=int)
    ap.add_argument("--ayrinti", action="store_true")
    ap.add_argument("--json")
    a = ap.parse_args()
    sahneler, giris = yukle()
    soz = json.load(open(SOZ, encoding="utf-8")) if os.path.exists(SOZ) else {}
    hatalar, uyarilar, sonucsuz = denetle(sahneler, giris, soz)
    if a.gun:
        hatalar = [h for h in hatalar if h["gun"] == a.gun]
    say = defaultdict(int)
    for h in hatalar:
        say[h["kod"]] += 1
    print(f"Kader Bekçisi — {len(sahneler)} sahne, {len(hatalar)} hata" + (f" (Gün {a.gun})" if a.gun else ""))
    for k in sorted(say):
        print(f"  {k}: {say[k]}")
    for u in uyarilar:
        if u["kod"] == "W1_sonucsuz_bayrak":
            print(f"  W1 sonuçsuz bayrak: {u['sayi']}/{u['toplam']}  günlere göre {u['gunlere_gore']}")
        elif not a.gun or u.get("gun") == a.gun:
            print(f"  {u['kod']} G{u['gun']}: {u['mesaj']}")
    if a.ayrinti:
        for h in sorted(hatalar, key=lambda h: (h["gun"], h["kod"], h["sahne"])):
            print(f"[{h['kod']}] {h['sahne']}: {h['mesaj']}")
    if a.json:
        json.dump({"hatalar": hatalar, "uyarilar": uyarilar, "sonucsuz": sonucsuz}, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(1 if hatalar else 0)


if __name__ == "__main__":
    main()
