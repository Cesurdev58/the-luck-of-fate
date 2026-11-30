# -*- coding: utf-8 -*-
"""4. Gün üretici yardımcıları (docs/SCHEMA.md yeni alanlarıyla: forbidden_flags, remove_flags,
required_items, consume_items)."""

BANDS = ["1-6", "7-15", "16-25", "26-33", "34-36"]


def S(**kw):
    return {k: v for k, v in kw.items() if v}


def N(text):
    return {"speaker": None, "text": text}


def V(who, text):
    return {"speaker": who, "text": text}


def _extras(c, req_items, consume, forbid, remove, unlocks, skills, grant):
    if forbid:
        c["forbidden_flags"] = forbid
    if remove:
        c["remove_flags"] = remove
    if req_items:
        c["required_items"] = req_items
    if consume:
        c["consume_items"] = consume
    if unlocks:
        c["required_unlocks"] = unlocks
    if skills:
        c["required_skills"] = skills
    if grant:
        c["grant_items"] = grant


def C(cid, text, nxt, stats=None, flags=None, req=None, gold=0, grant=None, forbid=None, remove=None,
      items=None, consume=None, unlocks=None, skills=None, resp=None, stay=False):
    """Zarsız seçim. `resp` verilirse cevap sahnede oynar; `stay` ise sahne değişmez (sohbet)."""
    c = {
        "id": cid, "text": text, "requires_dice": False, "dice_outcomes": None,
        "stat_changes": S(**(stats or {})), "next_scene_id": nxt,
        "required_flags": req or [], "required_gold": gold, "set_flags": flags or [],
    }
    _extras(c, items, consume, forbid, remove, unlocks, skills, grant)
    if resp:
        c["response_dialogue"] = resp
    if stay:
        assert resp, cid
        c["stay_in_scene"] = True
    return c


def R(cid, text, nxt, outs, tag, req=None, gold=0, flags=None, forbid=None, remove=None,
      items=None, consume=None, unlocks=None, skills=None, pre=None):
    """Zarlı seçim: outs = 5 bant için (metin, stat, bayraklar[, eşyalar[, silinecek bayraklar]]) demetleri."""
    assert len(outs) == 5, cid
    d = {}
    for band, o in zip(BANDS, outs):
        node = {"outcome_text": o[0], "stat_changes": S(**o[1]), "next_scene_id": nxt, "set_flags": o[2]}
        if len(o) > 3 and o[3]:
            node["grant_items"] = o[3]
        if len(o) > 4 and o[4]:
            node["remove_flags"] = o[4]
        d[band] = node
    c = {
        "id": cid, "text": text, "requires_dice": True, "dice_outcomes": d, "dice_tag": tag,
        "stat_changes": S(**(pre or {})), "next_scene_id": None,
        "required_flags": req or [], "required_gold": gold, "set_flags": flags or [],
    }
    _extras(c, items, consume, forbid, remove, unlocks, skills, None)
    return c


def scene(sid, title, bg, char, audio, dialogue, choices, hub=False, day=4, ending=None):
    """`hub=True` -> sakin merkez/sohbet sahnesi (skip_scene_drain); aksi halde yol sahnesi (açlık/susuzluk düşer)."""
    return {
        "id": sid, "day": day, "title": title, "background_id": bg, "character_id": char,
        "audio_id": audio, "is_ending": ending is not None, "ending_type": ending,
        "skip_scene_drain": hub, "dialogue": dialogue, "choices": choices,
    }
