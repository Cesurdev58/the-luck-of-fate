#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Karanlık fantezi ve psikolojik korku-gerilim tonunda prosedürel ses üretici.

`numpy` tabanlı hızlı DSP senteziyle `assets/audio/` altına 16-bit / mono / 22.05 kHz
`.wav` dosyaları yazar. Sonuç deterministiktir (sabit tohum).

Mevcut SFX ve ortamlar:
  ui_click.wav          yumuşak parşömen / ahşap buton tıkı
  page_turn.wav         sahne geçişi kâğıt hışırtısı
  dice_roll.wav         kemik/ahşap zarın masada yuvarlanması
  dice_disaster.wav     1–6 Felaket: sub-bass çöküşü + dissonant waterphone
  dice_good.wav         16–33: yumuşak, sıcak tını
  dice_crit.wav         34–36 Kritik: gotik akor + çan
  coin_clink.wav        altın şıngırtısı
  item_use.wav          eşya kullanma / kuşanma
  ambient_wind.wav      karanlık vadi rüzgârı + uzak tahta gıcırtısı
  ambient_campfire.wav  çıtırdayan kamp ateşi + gece nefesi
  ambient_tavern.wav    kasvetli han uğultusu ve ocak
  ambient_swamp.wav     sisli bataklık, su şıpırtısı ve tekinsiz gece
  ambient_cave.wav      klostrofobik mahzen uğultusu, su damlası, uzak zincir
  ambient_storm.wav     sağanak yağmur, rüzgâr ve güçlü gök gürültüsü
  ambient_fire.wav      harlı yangın kükremesi ve ahşap çatırdaması

Yeni korku-gerilim ortamları ve SFX'ler:
  ambient_whispers.wav  sis uğultusu içinde nefesli fısıltılar ve ters yankı
  ambient_heartbeat.wav düşük basınç + 72 BPM ağır kalp atışı + kulak gerilimi
  sfx_heartbeat.wav     düşük Can stres kalp atışı
  sfx_whisper.wav       ters yankılı soğuk fısıltı stinger
  sfx_horror_riser.wav  yükselen waterphone + dissonant yaylı + bas darbesi
  sfx_metal_scrape.wav  paslı demir kapı / taş sürtünmesi ve mahzen yankısı
  sfx_bell_toll.wav     karanlık cenaze / karantina çanı
  sfx_crow.wav          boğuk kuzgun çığlığı ve kanat hışırtısı
  sfx_damage.wav        keskin hasar darbesi ve kulak şoku
  sfx_death.wav         ölüm anı sub-bass çöküşü + pes çan + sönen koro

Kullanım: python3 scripts/gen_audio.py
"""
from __future__ import annotations

import math
import os
import wave
import zlib

import numpy as np

SR = 22050
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "audio")
TAU = 2.0 * math.pi


# --------------------------------------------------------------------------- DSP yapı taşları
def n_samples(sec: float) -> int:
    return int(round(sec * SR))


def time_arr(sec: float) -> np.ndarray:
    return np.arange(n_samples(sec), dtype=np.float64) / SR


def noise(sec: float, rng: np.random.Generator, amp: float = 1.0) -> np.ndarray:
    return rng.uniform(-1.0, 1.0, n_samples(sec)) * amp


def fft_filter(x: np.ndarray, lo: float | None = None, hi: float | None = None) -> np.ndarray:
    n = len(x)
    spec = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    mask = np.ones_like(freqs)
    if lo is not None and lo > 0:
        w = max(lo * 0.35, 10.0)
        hp = np.clip((freqs - (lo - w)) / (2.0 * w), 0.0, 1.0)
        mask *= 0.5 - 0.5 * np.cos(math.pi * hp)
    if hi is not None and hi < SR * 0.5:
        w = max(hi * 0.35, 20.0)
        lp = np.clip(((hi + w) - freqs) / (2.0 * w), 0.0, 1.0)
        mask *= 0.5 - 0.5 * np.cos(math.pi * lp)
    return np.fft.irfft(spec * mask, n=n)


def bandpass_res(x: np.ndarray, center: float, bw: float) -> np.ndarray:
    n = len(x)
    spec = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(n, 1.0 / SR)
    resp = np.exp(-0.5 * ((freqs - center) / max(bw, 10.0)) ** 2)
    return np.fft.irfft(spec * resp, n=n)


def lowpass(x: np.ndarray, cutoff: float) -> np.ndarray:
    return fft_filter(x, hi=cutoff)


def highpass(x: np.ndarray, cutoff: float) -> np.ndarray:
    return fft_filter(x, lo=cutoff)


def bandpass(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    return fft_filter(x, lo=lo, hi=hi)


def sine(freq: float, sec: float, decay: float = 4.0, attack: float = 0.004, amp: float = 1.0, phase: float = 0.0) -> np.ndarray:
    t = time_arr(sec)
    att = np.minimum(1.0, t / attack) if attack > 0 else 1.0
    return amp * np.sin(TAU * freq * t + phase) * att * np.exp(-decay * t)


def bell(freq: float, sec: float, decay: float = 1.6, amp: float = 1.0, attack: float = 0.002) -> np.ndarray:
    t = time_arr(sec)
    partials = [(1.0, 1.0, 1.0), (2.0, 0.55, 1.5), (2.76, 0.4, 1.8), (5.4, 0.2, 2.6), (8.93, 0.1, 3.4)]
    att = np.minimum(1.0, t / attack) if attack > 0 else 1.0
    out = np.zeros_like(t)
    for ratio, a, dm in partials:
        f = freq * ratio
        if f < SR / 2.2:
            out += amp * a * np.sin(TAU * f * t) * np.exp(-decay * dm * t) * att
    return out


def place(base: np.ndarray, track: np.ndarray, at_sec: float, gain: float = 1.0) -> np.ndarray:
    off = n_samples(at_sec)
    if off >= len(base) or off < 0:
        return base
    m = min(len(track), len(base) - off)
    base[off:off + m] += track[:m] * gain
    return base


def echo(x: np.ndarray, delay: float = 0.18, fb: float = 0.35, taps: int = 4) -> np.ndarray:
    d = n_samples(delay)
    out = np.zeros(len(x) + d * taps, dtype=np.float64)
    out[:len(x)] += x
    for k in range(1, taps + 1):
        g = fb ** k
        off = d * k
        out[off:off + len(x)] += x * g
    return out


def reverb_mono(x: np.ndarray, wet: float = 0.35, decay: float = 0.55) -> np.ndarray:
    n = len(x)
    out = np.zeros(n, dtype=np.float64)
    for k, d in enumerate((701, 1049, 1451, 1949, 2557, 3331)):
        if d < n:
            out[d:] += x[:-d] * (decay ** (k + 1)) * 0.45
    out = fft_filter(out, lo=70.0, hi=4500.0)
    return x * (1.0 - wet * 0.35) + out * wet


def waterphone(f_start: float, f_end: float, sec: float, rng: np.random.Generator) -> np.ndarray:
    t = time_arr(sec)
    u = t / sec
    f_inst = f_start + (f_end - f_start) * (0.5 - 0.5 * np.cos(math.pi * u))
    ph = TAU * np.cumsum(f_inst) / SR
    env = (np.sin(math.pi * u) ** 1.3) * (0.78 + 0.22 * np.sin(TAU * 5.2 * t))
    out = np.zeros_like(t)
    for r, a in ((1.0, 0.9), (2.41, 0.65), (3.87, 0.42), (5.33, 0.22)):
        if np.max(f_inst) * r < SR * 0.44:
            out += a * np.sin(ph * r + rng.uniform(0, TAU))
    bow = bandpass(noise(sec, rng), 800.0, 3200.0) * 0.08
    return (out * 0.36 + bow) * env


def fade_edges(x: np.ndarray, fin: float = 0.004, fout: float = 0.02) -> np.ndarray:
    x = x.copy()
    n = len(x)
    a, b = min(n_samples(fin), n), min(n_samples(fout), n)
    if a > 0:
        x[:a] *= np.linspace(0.0, 1.0, a)
    if b > 0:
        x[-b:] *= np.linspace(1.0, 0.0, b)
    return x


def make_loop(x: np.ndarray, fade_sec: float = 1.0) -> np.ndarray:
    """Son kısmı başa kosinüs (equal-power) çapraz karıştırarak kesintisiz döngü yapar."""
    f = n_samples(fade_sec)
    n = len(x) - f
    out = x[:n].copy()
    w = np.sin(np.linspace(0.0, math.pi * 0.5, f))
    w_prev = np.cos(np.linspace(0.0, math.pi * 0.5, f))
    out[:f] = x[:f] * w + x[n:n + f] * w_prev
    return out


def write_wav(name: str, samples: np.ndarray, peak: float = 0.8) -> None:
    os.makedirs(OUT, exist_ok=True)
    samples = np.asarray(samples, dtype=np.float64)
    samples = samples - np.mean(samples)
    m = float(np.max(np.abs(samples))) or 1.0
    samples = np.clip(samples * (peak / m), -1.0, 1.0)
    pcm = (samples * 32767.0).astype(np.int16)
    path = os.path.join(OUT, name)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"  {name:24s} {len(samples) / SR:5.2f} sn  {os.path.getsize(path) // 1024} KB")


# --------------------------------------------------------------------------- mevcut SFX'ler
def ui_click(rng: np.random.Generator) -> np.ndarray:
    t = time_arr(0.05)
    tick = bandpass(noise(0.05, rng), 900, 3500) * np.exp(-90 * t)
    thump = sine(150, 0.07, decay=55, amp=0.7)
    out = np.zeros(len(thump))
    out[:len(tick)] += tick
    out += thump
    return fade_edges(out, 0.001, 0.01)


def page_turn(rng: np.random.Generator) -> np.ndarray:
    dur = 0.55
    t = time_arr(dur)
    body = bandpass(noise(dur, rng), 1800, 6500)
    body *= (np.sin(math.pi * np.minimum(1.0, t / dur)) ** 1.6) * (0.55 + 0.45 * np.sin(TAU * 21 * t))
    crinkle = np.zeros_like(t)
    tb = time_arr(0.012)
    for _ in range(9):
        at = float(rng.uniform(0.02, dur - 0.08))
        burst = highpass(noise(0.012, rng), 2500) * np.exp(-250 * tb)
        place(crinkle, burst, at, float(rng.uniform(0.3, 0.8)))
    low = lowpass(noise(dur, rng), 260) * np.sin(math.pi * np.minimum(1.0, t / dur)) * 0.35
    return fade_edges(body + crinkle + low, 0.01, 0.06)


def dice_roll(rng: np.random.Generator) -> np.ndarray:
    total = 1.25
    t_arr = time_arr(total)
    out = bandpass(noise(total, rng), 300, 1500) * 0.28 * ((1 - t_arr / total) ** 1.4) * (0.6 + 0.4 * np.sin(TAU * 38 * t_arr))
    pos, gap, amp, base = 0.0, 0.045, 1.0, 560.0
    tn = time_arr(0.03)
    while pos < total - 0.1:
        f = base * float(rng.uniform(0.85, 1.2))
        s1 = sine(f, 0.06, decay=60, amp=0.8)
        s2 = bandpass(noise(0.03, rng), 1200, 4200) * 0.7 * np.exp(-160 * tn)
        s3 = sine(f * 0.5, 0.08, decay=45, amp=0.5)
        click = s3.copy()
        click[:len(s1)] += s1
        click[:len(s2)] += s2
        place(out, click, pos, amp)
        gap *= float(rng.uniform(1.12, 1.38))
        amp *= 0.82
        base *= 0.96
        pos += gap
    return fade_edges(out, 0.002, 0.08)


def dice_disaster(rng: np.random.Generator) -> np.ndarray:
    # Felaket 1–6: derin sub-bass çöküşü + dissonant küçük ikili + metalik waterphone gıcırtısı
    total = 2.0
    t = time_arr(total)
    drop = np.sin(TAU * (42 * t + 7.2 * (1 - np.exp(-9 * t)))) * np.exp(-2.1 * t) * np.minimum(1.0, t / 0.003)
    thud = lowpass(noise(0.24, rng), 210) * np.exp(-20 * time_arr(0.24)) * 0.9
    dis = sine(92.5, total, decay=1.7, amp=0.32) + sine(98.0, total, decay=1.7, amp=0.32)
    wp = waterphone(560.0, 340.0, 1.8, rng) * 0.55
    rumble = lowpass(noise(total, rng), 130) * 0.30 * np.exp(-1.9 * t)
    out = drop + dis + rumble
    place(out, thud, 0.0)
    place(out, wp, 0.06)
    return fade_edges(reverb_mono(out, wet=0.32, decay=0.5), 0.001, 0.15)


def dice_good(rng: np.random.Generator) -> np.ndarray:
    out = np.zeros(n_samples(1.5))
    for k, f in enumerate((220.0, 261.63, 329.63)):
        s1 = sine(f, 1.4, decay=2.6, attack=0.02, amp=0.6)
        s2 = sine(f * 2, 1.2, decay=4.2, attack=0.02, amp=0.18)
        tone = s1.copy()
        tone[:len(s2)] += s2
        place(out, tone, k * 0.07)
    return fade_edges(echo(out, 0.16, 0.3, 3), 0.01, 0.15)


def dice_crit(rng: np.random.Generator) -> np.ndarray:
    out = np.zeros(n_samples(3.0))
    for k, f in enumerate((146.83, 220.0, 349.23, 440.0)):
        place(out, bell(f, 2.6, decay=1.15, amp=0.55), 0.045 * k)
    place(out, bell(73.4, 2.8, decay=0.9, amp=0.5), 0.0)
    pad = (
        sine(146.83, 2.6, decay=0.9, attack=0.25, amp=0.18)
        + sine(220.0, 2.6, decay=0.9, attack=0.3, amp=0.12)
        + sine(174.6, 2.6, decay=0.9, attack=0.35, amp=0.10)
    )
    place(out, pad, 0.05)
    return fade_edges(echo(out, 0.22, 0.38, 4), 0.004, 0.3)


def coin_clink(rng: np.random.Generator) -> np.ndarray:
    out = np.zeros(n_samples(0.8))
    for at, f, g in ((0.0, 3150, 1.0), (0.055, 3920, 0.8), (0.11, 2780, 0.7), (0.19, 4420, 0.5), (0.27, 3350, 0.35)):
        ping = sum(sine(f * r, 0.35, decay=d, amp=a, attack=0.0008) for r, a, d in ((1.0, 1.0, 14), (1.47, 0.5, 20), (2.32, 0.28, 28), (3.1, 0.14, 36)))
        place(out, ping, at, g)
    return fade_edges(out, 0.0005, 0.12)


def item_use(rng: np.random.Generator) -> np.ndarray:
    tr = time_arr(0.28)
    rustle = bandpass(noise(0.28, rng), 500, 2600) * (np.sin(math.pi * np.minimum(1.0, tr / 0.28)) ** 1.3) * (0.55 + 0.45 * np.sin(TAU * 17 * tr)) * 0.6
    t1 = sine(392.0, 0.45, decay=7, attack=0.02, amp=0.35)
    t2 = sine(587.3, 0.4, decay=8, attack=0.03, amp=0.22)
    t1[:len(t2)] += t2
    out = np.zeros(n_samples(0.55))
    place(out, rustle, 0.0)
    place(out, t1, 0.14)
    return fade_edges(out, 0.004, 0.08)


# --------------------------------------------------------------------------- 8 Yeni Korku-Gerilim SFX'i
def sfx_heartbeat(rng: np.random.Generator) -> np.ndarray:
    # İki ağır, stresli çift kalp atışı ("lub-dub") + hafif kulak basıncı
    total = 1.65
    t = time_arr(total)
    out = np.zeros_like(t)
    beats = [(0.02, 58.0, 1.0), (0.24, 46.0, 0.72), (0.78, 60.0, 0.95), (1.00, 48.0, 0.68)]
    for at, f0, amp in beats:
        mask = t >= at
        dt = t[mask] - at
        f = f0 + 30.0 * np.exp(-32.0 * dt)
        ph = TAU * np.cumsum(f) / SR
        out[mask] += amp * np.sin(ph) * np.exp(-9.5 * dt) * np.minimum(1.0, dt / 0.008)
    out = fft_filter(out, lo=25.0, hi=220.0)
    pressure = lowpass(noise(total, rng), 110.0) * 0.12 * np.sin(math.pi * t / total)
    ring = 0.018 * np.sin(TAU * 2850.0 * t) * np.sin(math.pi * t / total) ** 2
    return fade_edges(out + pressure + ring, 0.01, 0.12)


def sfx_whisper(rng: np.random.Generator) -> np.ndarray:
    # Ters yankı kabarması + soğuk nefesli formant fısıltı + buz gibi tını
    total = 2.2
    t = time_arr(total)
    raw = noise(total, rng)
    breath = (
        bandpass_res(raw, 560.0, 110.0) * 0.5
        + bandpass_res(raw, 1650.0, 160.0) * 0.55
        + bandpass_res(raw, 2900.0, 220.0) * 0.30
        + bandpass(raw, 3600.0, 6200.0) * 0.16
    )
    # Üç heceli süzülen fısıltı zarfı ("şş-ka-der...")
    env = (
        np.exp(-((t - 0.55) / 0.22) ** 2) * 0.7
        + np.exp(-((t - 1.05) / 0.24) ** 2) * 1.0
        + np.exp(-((t - 1.55) / 0.30) ** 2) * 0.65
    )
    chill = 0.045 * np.sin(TAU * (1180.0 + 40.0 * np.sin(TAU * 2.5 * t)) * t) * np.sin(math.pi * t / total)
    # Ters yankı hissi için sinyalin ters çevrilip başına yumuşakça harmanlanması
    core = breath * env + chill
    rev_swell = reverb_mono(core, wet=0.65, decay=0.6)[::-1] * 0.28 * np.minimum(1.0, t / 0.9) * np.exp(-1.5 * t)
    out = reverb_mono(core + rev_swell, wet=0.45, decay=0.6)
    return fade_edges(out, 0.02, 0.18)


def sfx_horror_riser(rng: np.random.Generator) -> np.ndarray:
    # Yükselen metalik waterphone + dissonant yaylı gerilimi + ani bas darbesi
    total = 2.65
    t = time_arr(total)
    drop_at = 2.05
    tr = time_arr(drop_at)
    ur = tr / drop_at
    # Yükselen waterphone + dissonant yaylı kümesi
    wp = waterphone(240.0, 960.0, drop_at, rng) * (ur ** 1.2)
    f_rise = 140.0 + 280.0 * (ur ** 2.2)
    ph = TAU * np.cumsum(f_rise) / SR
    dissonant = (np.sin(ph) + 0.85 * np.sin(ph * 1.06) + 0.55 * np.sin(ph * 1.414)) * (ur ** 1.6) * 0.25
    riser_noise = bandpass(noise(drop_at, rng), 350.0, 4200.0) * (ur ** 2.1) * 0.35

    out = np.zeros_like(t)
    place(out, wp + dissonant + riser_noise, 0.0)
    # Ani göğüs sıkan bas darbesi (impact)
    td = time_arr(0.6)
    boom = np.sin(TAU * (45 * td + 9.0 * (1 - np.exp(-14 * td)))) * np.exp(-5.0 * td) * np.minimum(1.0, td / 0.002)
    crack = bandpass(noise(0.18, rng), 500, 3800) * np.exp(-24 * time_arr(0.18)) * 0.7
    place(out, boom * 1.2, drop_at)
    place(out, crack, drop_at)
    return fade_edges(reverb_mono(out, wet=0.38, decay=0.58), 0.02, 0.16)


def sfx_metal_scrape(rng: np.random.Generator) -> np.ndarray:
    # Ağır paslı demir kapı / taş sürtünmesi + mahzen yankısı
    total = 1.85
    t = time_arr(total)
    active = 1.15
    ta = time_arr(active)
    env = np.sin(math.pi * ta / active) ** 0.7 * (0.7 + 0.3 * np.sin(TAU * 11.0 * ta))
    grit = bandpass(noise(active, rng), 180.0, 2200.0)
    # Metalik rezonans modları
    f_mod = 215.0 + 75.0 * np.sin(TAU * 1.7 * ta)
    ph = TAU * np.cumsum(f_mod) / SR
    scrape = (
        bandpass_res(grit, 310.0, 60.0) * 0.7
        + bandpass_res(grit, 780.0, 90.0) * 0.6
        + bandpass_res(grit, 1520.0, 120.0) * 0.4
        + (np.sin(ph) * 0.25 + np.sin(ph * 2.38) * 0.18 + np.sin(ph * 3.91) * 0.12)
    ) * env
    stone = lowpass(noise(active, rng), 140.0) * env * 0.45
    out = np.zeros_like(t)
    place(out, scrape + stone, 0.0)
    # Kapı kapanma / kilit takırtısı sonunda
    place(out, lowpass(noise(0.14, rng), 280.0) * np.exp(-28.0 * time_arr(0.14)), 0.95, 0.55)
    place(out, sine(95.0, 0.18, decay=18.0, amp=0.5), 0.95, 0.55)
    return fade_edges(reverb_mono(out, wet=0.52, decay=0.64), 0.008, 0.18)


def sfx_bell_toll(rng: np.random.Generator) -> np.ndarray:
    # Pes, karanlık, inharmonik cenaze / karantina çanı
    total = 3.25
    t = time_arr(total)
    partials = [(0.5, 0.5, 0.65), (1.0, 1.0, 0.85), (1.183, 0.65, 1.1), (1.505, 0.42, 1.35), (2.0, 0.45, 1.7), (2.76, 0.24, 2.3)]
    att = np.minimum(1.0, t / 0.005)
    out = np.zeros_like(t)
    f0 = 110.0  # A2 koyu çan
    for r, a, dm in partials:
        out += a * np.sin(TAU * (f0 * r) * t) * np.exp(-dm * t) * att
    # Hafif tokmak darbesi
    strike = bandpass(noise(0.06, rng), 600.0, 2800.0) * np.exp(-90.0 * time_arr(0.06)) * 0.45
    place(out, strike, 0.0)
    return fade_edges(reverb_mono(out, wet=0.50, decay=0.65), 0.002, 0.25)


def sfx_crow(rng: np.random.Generator) -> np.ndarray:
    # Boğuk kuzgun çığlığı (2 gırtlaksı gaklama) + kanat hışırtısı
    total = 1.55
    out = np.zeros(n_samples(total))
    for at, dur, f0 in ((0.08, 0.26, 540.0), (0.48, 0.32, 495.0)):
        tc = time_arr(dur)
        f = f0 * (1.0 - 0.22 * (tc / dur))
        # Gırtlaksı testere + 36 Hz hırıltı AM
        ph = TAU * np.cumsum(f) / SR
        raw = (np.sin(ph) + 0.7 * np.sin(2 * ph) + 0.5 * np.sin(3 * ph) + 0.35 * np.sin(4 * ph))
        raw += bandpass(noise(dur, rng), 800, 2600) * 0.3
        shaped = bandpass_res(raw, 1150.0, 260.0) * 0.7 + bandpass_res(raw, 2150.0, 320.0) * 0.45
        env = np.sin(math.pi * tc / dur) ** 0.55 * (0.65 + 0.35 * np.sin(TAU * 36.0 * tc))
        place(out, shaped * env, at)
    # Hafif kanat çırpışı
    tw = time_arr(0.16)
    flap = bandpass(noise(0.16, rng), 250, 1400) * np.sin(math.pi * tw / 0.16) * 0.30
    place(out, flap, 0.88)
    place(out, flap, 1.06, 0.7)
    return fade_edges(reverb_mono(out, wet=0.40, decay=0.52), 0.005, 0.16)


def sfx_damage(rng: np.random.Generator) -> np.ndarray:
    # Keskin et/kemik darbesi + göğüs tok vuruşu + şok çınlaması
    total = 0.75
    t = time_arr(total)
    thump = np.sin(TAU * (55.0 * t + 11.0 * (1 - np.exp(-38.0 * t)))) * np.exp(-10.0 * t) * np.minimum(1.0, t / 0.002)
    crunch = bandpass(noise(0.14, rng), 700.0, 4600.0) * np.exp(-34.0 * time_arr(0.14)) * 0.85
    shock = 0.08 * np.sin(TAU * 2650.0 * t) * np.exp(-5.5 * t)
    out = thump + shock
    place(out, crunch, 0.0)
    return fade_edges(reverb_mono(out, wet=0.22, decay=0.4), 0.001, 0.08)


def sfx_death(rng: np.random.Generator) -> np.ndarray:
    # Ölüm anı: ağır sub-bass çöküşü + pes cenaze çanı + sönen karanlık koro nefesi
    total = 3.6
    t = time_arr(total)
    sub = np.sin(TAU * (36.7 * t + 10.0 * (1 - np.exp(-4.5 * t)))) * np.exp(-1.15 * t) * np.minimum(1.0, t / 0.005)
    dark_bell = bell(82.41, total, decay=0.75, amp=0.65)
    # Sönen gotik koro (D3 + F3 + Eb3)
    breath = bandpass(noise(total, rng), 240.0, 1100.0)
    choir = (
        sine(146.83, total, decay=0.95, attack=0.25, amp=0.22)
        + sine(155.56, total, decay=1.05, attack=0.35, amp=0.16)
        + sine(174.61, total, decay=0.95, attack=0.30, amp=0.14)
        + bandpass_res(breath, 480.0, 120.0) * np.exp(-1.1 * t) * 0.35
    )
    out = sub * 0.8 + dark_bell + choir
    return fade_edges(reverb_mono(out, wet=0.52, decay=0.65), 0.004, 0.32)


# --------------------------------------------------------------------------- 9 Döngülü Ortam Sesi
def ambient_wind(rng: np.random.Generator) -> np.ndarray:
    # Karanlık vadi rüzgârı + soğuk ıslık + çok uzak tahta gıcırtısı
    fade = 1.0
    total = 12.0 + fade
    t = time_arr(total)
    base = lowpass(noise(total, rng), 390)
    mid = bandpass(noise(total, rng), 240, 1050)
    swell = 0.55 + 0.30 * np.sin(TAU * t / 6.0) + 0.15 * np.sin(TAU * t / 2.4 + 1.3)
    gust = 0.5 + 0.5 * np.sin(TAU * t / 12.0 - 0.8)
    out = base * (0.8 * swell) + mid * 0.34 * swell * gust
    # Soğuk uzak ıslık + hafif ikinci armonik
    f = 490 + 85 * np.sin(TAU * t / 6.0)
    out += 0.022 * np.sin(TAU * f * t) * (0.45 + 0.55 * np.sin(TAU * t / 12.0 - 1.0))
    # Uzak uğursuz tahta gıcırtısı
    creak = waterphone(195.0, 155.0, 2.2, rng) * 0.14
    place(out, creak, 5.2)
    return make_loop(out, fade)


def ambient_campfire(rng: np.random.Generator) -> np.ndarray:
    fade = 1.0
    total = 10.0 + fade
    t_arr = time_arr(total)
    hum = lowpass(noise(total, rng), 250)
    out = (0.7 + 0.3 * np.sin(TAU * t_arr * 0.9) * np.sin(TAU * t_arr * 0.37)) * hum * 0.6
    # Çok hafif gece rüzgârı altı
    out += bandpass(noise(total, rng), 180, 520) * 0.10
    pos = 0.0
    t_pop = time_arr(0.02)
    t_snap = time_arr(0.05)
    t_sp = time_arr(0.18)
    while pos < total - 0.25:
        pos += float(rng.exponential(1.0 / 7.5))
        kind = float(rng.random())
        if kind < 0.7:
            pop = highpass(noise(0.02, rng), 1800) * np.exp(-170 * t_pop)
            place(out, pop, pos, float(rng.uniform(0.25, 0.85)))
        elif kind < 0.93:
            s1 = bandpass(noise(0.05, rng), 600, 3200) * np.exp(-95 * t_snap)
            s2 = sine(float(rng.uniform(180, 320)), 0.05, decay=70, amp=0.35)
            place(out, s1 + s2, pos, float(rng.uniform(0.4, 1.0)))
        else:
            spark = highpass(noise(0.18, rng), 3500) * np.exp(-26 * t_sp) * (0.6 + 0.4 * np.sin(TAU * 90 * t_sp))
            place(out, spark, pos, float(rng.uniform(0.2, 0.4)))
    return make_loop(out, fade)


def ambient_tavern(rng: np.random.Generator) -> np.ndarray:
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    room = lowpass(noise(total, rng), 230)
    m1 = bandpass(noise(total, rng), 230, 640)
    m2 = bandpass(noise(total, rng), 470, 1020)
    w1 = 0.55 + 0.30 * np.sin(TAU * t / 3.5) + 0.15 * np.sin(TAU * t / 1.4 + 0.7)
    w2 = 0.50 + 0.35 * np.sin(TAU * t / 4.67 + 1.9) + 0.15 * np.sin(TAU * t / 1.75)
    out = room * 0.55 + m1 * 0.40 * w1 + m2 * 0.20 * w2
    pos = 0.2
    tp = time_arr(0.018)
    while pos < total - 0.3:
        pos += float(rng.exponential(1.0 / 2.0))
        pop = highpass(noise(0.018, rng), 2000) * np.exp(-180 * tp)
        place(out, pop, pos, float(rng.uniform(0.08, 0.22)))
    for at in (1.8, 4.7, 7.3, 10.6, 12.9):
        if rng.random() < 0.55:
            place(out, sine(float(rng.uniform(115, 165)), 0.09, decay=38, amp=0.18), at, float(rng.uniform(0.5, 0.9)))
        else:
            f = float(rng.uniform(1450, 2100))
            c1 = sine(f, 0.22, decay=18, amp=0.10)
            c2 = sine(f * 1.62, 0.16, decay=24, amp=0.05)
            c1[:len(c2)] += c2
            place(out, c1, at, float(rng.uniform(0.4, 0.8)))
    return make_loop(out, fade)


def ambient_swamp(rng: np.random.Generator) -> np.ndarray:
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    mist = lowpass(noise(total, rng), 260)
    reeds = bandpass(noise(total, rng), 480, 1250)
    swell = 0.60 + 0.28 * np.sin(TAU * t / 7.0) + 0.12 * np.sin(TAU * t / 2.8 + 1.1)
    breeze = 0.45 + 0.45 * np.sin(TAU * t / 4.67 + 2.2)
    out = mist * 0.80 * swell + reeds * 0.09 * breeze
    # Karanlık su baloncukları
    pos = 0.3
    while pos < total - 0.5:
        pos += float(rng.exponential(1.0 / 1.05))
        dur = float(rng.uniform(0.06, 0.11))
        tb = time_arr(dur)
        f0 = float(rng.uniform(210, 390))
        bub = 0.16 * np.sin(TAU * f0 * (1.0 + 1.6 * (tb / dur)) * tb) * np.sin(math.pi * tb / dur) * np.exp(-10 * tb)
        place(out, bub, pos, float(rng.uniform(0.45, 0.85)))
    # Tekinsiz gece böceği ve boğuk kurbağa
    for at in (2.1, 6.4, 11.2):
        dur = 0.85
        tc = time_arr(dur)
        f = float(rng.uniform(2300, 2800))
        chirp = 0.025 * np.sin(TAU * f * tc) * np.sin(math.pi * tc / dur) * (0.5 + 0.5 * np.sin(TAU * 18 * tc))
        place(out, chirp, at)
    for at in (3.9, 9.5):
        dur = 0.34
        tf = time_arr(dur)
        f0 = float(rng.uniform(105, 138))
        croak = 0.09 * (np.sin(TAU * f0 * tf) + 0.4 * np.sin(TAU * f0 * 2.02 * tf)) * np.sin(math.pi * tf / dur) * (0.55 + 0.45 * np.sin(TAU * 28 * tf))
        place(out, croak, at, 0.85)
    return make_loop(out, fade)


def ambient_cave(rng: np.random.Generator) -> np.ndarray:
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    rumble = lowpass(noise(total, rng), 155)
    air = bandpass(noise(total, rng), 160, 480)
    breath = 0.65 + 0.25 * np.sin(TAU * t / 7.0) + 0.10 * np.sin(TAU * t / 3.5 + 0.9)
    drone = 0.055 * np.sin(TAU * 62.0 * t) * (0.7 + 0.3 * np.sin(TAU * t / 7.0 + 1.4))
    out = rumble * 0.82 * breath + air * 0.18 * breath + drone
    # Yankılı su damlaları
    for at in (0.9, 2.6, 4.4, 6.1, 7.8, 9.3, 11.4, 12.8):
        dur = 0.065
        td = time_arr(dur)
        f0 = float(rng.uniform(520, 920))
        f = f0 + 950 * ((td / dur) ** 1.3)
        drop = 0.32 * np.sin(TAU * f * td) * np.exp(-38 * td) * np.minimum(1.0, td / 0.002)
        wet = echo(drop, delay=float(rng.uniform(0.16, 0.24)), fb=0.45, taps=5)
        place(out, wet, at, float(rng.uniform(0.5, 0.9)))
    # Çok uzak paslı zincir / taş sürtünmesi
    chain = echo(bandpass(noise(0.28, rng), 750, 2600) * np.sin(math.pi * time_arr(0.28) / 0.28) * 0.10, delay=0.22, fb=0.45, taps=4)
    place(out, chain, 6.9)
    return make_loop(out, fade)


def ambient_storm(rng: np.random.Generator) -> np.ndarray:
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    rain = bandpass(noise(total, rng), 420, 4200)
    wind = lowpass(noise(total, rng), 340)
    rain_mod = 0.75 + 0.18 * np.sin(TAU * t / 4.67) + 0.07 * np.sin(TAU * t / 2.0 + 0.6)
    gust = 0.50 + 0.35 * np.sin(TAU * t / 7.0 - 0.5) + 0.15 * np.sin(TAU * t / 2.8 + 1.8)
    out = rain * 0.40 * rain_mod + wind * 0.65 * gust
    # Güçlü, derin yuvarlanan gök gürültüleri
    for at, dur, gain in ((2.0, 3.8, 0.90), (8.6, 3.5, 0.70)):
        tt = time_arr(dur)
        th = lowpass(noise(dur, rng), 130)
        env = np.minimum(1.0, tt / 0.28) * np.exp(-0.85 * tt) * (0.65 + 0.35 * np.sin(TAU * 2.5 * tt)) * np.maximum(0.0, 1.0 - np.maximum(0.0, (tt - (dur - 0.8)) / 0.8))
        place(out, th * env, at, gain)
    return make_loop(out, fade)


def ambient_fire(rng: np.random.Generator) -> np.ndarray:
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    roar_lo = lowpass(noise(total, rng), 210)
    roar_mid = bandpass(noise(total, rng), 220, 950)
    surge = 0.68 + 0.22 * np.sin(TAU * t / 2.8) + 0.10 * np.sin(TAU * t / 1.17 + 0.8)
    flame = 0.55 + 0.35 * np.sin(TAU * t / 1.75 + 1.4) + 0.10 * np.sin(TAU * t / 0.64)
    out = roar_lo * 0.85 * surge + roar_mid * 0.34 * flame
    pos = 0.0
    tp = time_arr(0.022)
    tc = time_arr(0.06)
    tcr = time_arr(0.16)
    while pos < total - 0.2:
        pos += float(rng.exponential(1.0 / 11.0))
        kind = float(rng.random())
        if kind < 0.62:
            place(out, highpass(noise(0.022, rng), 1600) * np.exp(-155 * tp), pos, float(rng.uniform(0.20, 0.65)))
        elif kind < 0.90:
            c1 = bandpass(noise(0.06, rng), 500, 3400) * np.exp(-80 * tc)
            c2 = sine(float(rng.uniform(140, 260)), 0.06, decay=55, amp=0.32)
            place(out, c1 + c2, pos, float(rng.uniform(0.35, 0.85)))
        else:
            creak = bandpass(noise(0.16, rng), 320, 1800) * np.exp(-22 * tcr) * (0.5 + 0.5 * np.sin(TAU * 65 * tcr))
            place(out, creak, pos, float(rng.uniform(0.3, 0.55)))
    return make_loop(out, fade)


def ambient_whispers(rng: np.random.Generator) -> np.ndarray:
    # Soğuk sis uğultusu üzerine nefesli formant fısıltılar + ters yankı parıltıları
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    fog = lowpass(noise(total, rng), 290) * (0.65 + 0.25 * np.sin(TAU * t / 7.0))
    out = fog * 0.72
    # Formant nefesli fısıltı öbekleri
    for at, dur in ((1.2, 2.0), (4.5, 2.4), (8.2, 1.9), (11.5, 2.2)):
        tw = time_arr(dur)
        raw = noise(dur, rng)
        w = (
            bandpass_res(raw, 550.0, 100.0) * 0.55
            + bandpass_res(raw, 1550.0, 150.0) * 0.50
            + bandpass_res(raw, 2700.0, 200.0) * 0.25
        )
        env = (np.sin(math.pi * tw / dur) ** 1.1) * (0.55 + 0.45 * np.sin(TAU * 3.1 * tw))
        place(out, reverb_mono(w * env, wet=0.5, decay=0.6), at, 0.42)
    # Ters yankı hayalet parıltısı
    shimmer = reverb_mono(waterphone(460.0, 610.0, 2.4, rng), wet=0.55, decay=0.6)[::-1] * 0.12
    place(out, shimmer, 6.2)
    return make_loop(out, fade)


def ambient_heartbeat(rng: np.random.Generator) -> np.ndarray:
    # Klostrofobik düşük basınç uğultusu + 72 BPM gergin çift kalp atışı + ince kulak çınlaması
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    pressure = lowpass(noise(total, rng), 150.0) * (0.7 + 0.25 * np.sin(TAU * t / 7.0))
    out = pressure * 0.55
    beat = 60.0 / 72.0
    pos = 0.2
    while pos < total - 0.8:
        th = time_arr(0.65)
        hb = np.zeros_like(th)
        for dt0, f0, amp in ((0.0, 56.0, 1.0), (0.20, 45.0, 0.72)):
            mask = th >= dt0
            dt = th[mask] - dt0
            f = f0 + 26.0 * np.exp(-32.0 * dt)
            hb[mask] += amp * np.sin(TAU * np.cumsum(f) / SR) * np.exp(-10.0 * dt) * np.minimum(1.0, dt / 0.008)
        place(out, fft_filter(hb, lo=25.0, hi=190.0), pos, 0.65)
        pos += beat
    # Çok ince yüksek gerilim çınlaması
    out += 0.015 * np.sin(TAU * 2950.0 * t) * (0.5 + 0.5 * np.sin(TAU * t / 7.0))
    return make_loop(out, fade)


# --------------------------------------------------------------------------- Sahne çeşitliliği (v3)

def ambient_river(rng: np.random.Generator) -> np.ndarray:
    # Kırık köprü altında akan soğuk nehir / kayık suyu: geniş akış + kabarcık + taş çarpması
    fade = 1.0
    total = 12.0 + fade
    t = time_arr(total)
    flow = bandpass(noise(total, rng), 160, 1400) * (0.75 + 0.25 * np.sin(TAU * t / 5.0))
    rush = highpass(noise(total, rng), 2200) * 0.10 * (0.6 + 0.4 * np.sin(TAU * t / 3.1 + 0.7))
    out = flow * 0.7 + rush
    pos = 0.0
    while pos < total - 0.3:
        pos += float(rng.exponential(1.0 / 9.0))
        f = float(rng.uniform(420, 1300))
        tb = time_arr(0.06)
        bub = np.sin(TAU * (f + 900 * tb) * tb) * np.exp(-60 * tb)
        place(out, bub, pos, float(rng.uniform(0.05, 0.16)))
    out += lowpass(noise(total, rng), 120) * 0.25
    return make_loop(out, fade)


def ambient_forest(rng: np.random.Generator) -> np.ndarray:
    # Fısıltı Korusu: yaprak hışırtısı, yaşlı ağaç gıcırtısı, uzak tek kuş, dal kırılması
    fade = 1.0
    total = 14.0 + fade
    t = time_arr(total)
    leaves = bandpass(noise(total, rng), 1100, 3600) * (0.16 + 0.12 * np.maximum(0, np.sin(TAU * t / 7.0)))
    out = lowpass(noise(total, rng), 300) * 0.45 + leaves
    for at, f1, f2 in ((2.5, 140.0, 118.0), (9.0, 165.0, 210.0)):
        place(out, waterphone(f1, f2, 2.6, rng) * 0.16, at)
    for at in (5.2, 12.1):
        tb = time_arr(0.5)
        call = np.sin(TAU * (1900 - 600 * tb) * tb) * np.exp(-6 * tb) * (tb < 0.22)
        place(out, call, at, 0.06)
        place(out, call, at + 0.32, 0.04)
    place(out, highpass(noise(0.08, rng), 900) * np.exp(-50 * time_arr(0.08)), 7.4, 0.35)
    return make_loop(out, fade)


def ambient_church(rng: np.random.Generator) -> np.ndarray:
    # Batık şapel / manastır nefi: taşta dolaşan rüzgâr, alçak org nefesi, uzak tek çan
    fade = 1.2
    total = 14.0 + fade
    t = time_arr(total)
    hall = bandpass(noise(total, rng), 120, 700) * (0.45 + 0.2 * np.sin(TAU * t / 9.0))
    organ = np.zeros_like(t)
    for f, a in ((73.42, 0.5), (110.0, 0.35), (146.83, 0.22), (220.0, 0.1)):
        organ += a * np.sin(TAU * f * t) * (1 + 0.004 * np.sin(TAU * 5.1 * t))
    organ = lowpass(organ, 900) * (0.55 + 0.45 * np.sin(TAU * t / 14.0 - 1.2) ** 2) * 0.35
    out = reverb_mono(hall + organ, wet=0.45, decay=0.7)
    place(out, bell(196.0, 5.0, decay=0.9, amp=0.25), 6.5)
    return make_loop(out, fade)


def ambient_crowd(rng: np.random.Generator) -> np.ndarray:
    # Kervan Kavşağı meydanı / pazar: boğuk kalabalık mırıltısı, ara ara bağrış, metal şıngırtısı
    fade = 1.0
    total = 12.0 + fade
    t = time_arr(total)
    out = np.zeros_like(t)
    for c in (300, 520, 780, 1100):
        out += bandpass_res(noise(total, rng), float(c), 140.0) * (0.5 + 0.5 * np.sin(TAU * t / float(rng.uniform(1.3, 3.7)) + float(rng.uniform(0, 6))))
    out = out * 0.5 + lowpass(noise(total, rng), 260) * 0.3
    for at in (3.1, 8.6):
        tb = time_arr(0.6)
        shout = bandpass_res(noise(0.6, rng), 650.0, 90.0) * np.sin(np.pi * tb / 0.6)
        place(out, shout, at, 0.25)
    for at in (1.4, 6.0, 10.3):
        place(out, bell(float(rng.uniform(1800, 2600)), 0.4, decay=8.0, amp=0.07), at)
    return make_loop(reverb_mono(out, wet=0.2, decay=0.4), fade)


def ambient_drip(rng: np.random.Generator) -> np.ndarray:
    # Mahzen / tünel: yoğun taş sessizliği, düzensiz su damlaları, uzak akıntı
    fade = 1.0
    total = 12.0 + fade
    t = time_arr(total)
    out = lowpass(noise(total, rng), 160) * 0.35 + bandpass(noise(total, rng), 300, 900) * 0.05
    pos = 0.0
    while pos < total - 0.5:
        pos += float(rng.uniform(0.35, 1.6))
        f = float(rng.uniform(900, 2200))
        tb = time_arr(0.12)
        drop = np.sin(TAU * (f + 2400 * tb) * tb) * np.exp(-38 * tb)
        place(out, echo(drop, delay=0.11, fb=0.4, taps=4), pos, float(rng.uniform(0.15, 0.4)))
    return make_loop(reverb_mono(out, wet=0.5, decay=0.65), fade)


def ambient_gong(rng: np.random.Generator) -> np.ndarray:
    # Kapı / sur önü: rüzgâr altında uzaktan vurulan ağır gong ve titreşimi
    fade = 1.2
    total = 14.0 + fade
    t = time_arr(total)
    out = bandpass(noise(total, rng), 150, 800) * (0.4 + 0.2 * np.sin(TAU * t / 7.0))
    gong = np.zeros(n_samples(8.0))
    tg = time_arr(8.0)
    for f, a, d in ((82.0, 0.6, 0.45), (131.5, 0.4, 0.6), (197.0, 0.28, 0.8), (263.0, 0.18, 1.1), (341.0, 0.1, 1.5)):
        gong += a * np.sin(TAU * f * tg * (1 + 0.002 * np.sin(TAU * 0.7 * tg))) * np.exp(-d * tg)
    gong *= np.minimum(1.0, tg / 0.01)
    place(out, gong, 1.0, 0.55)
    place(out, gong, 8.5, 0.35)
    return make_loop(reverb_mono(out, wet=0.4, decay=0.7), fade)


def ambient_night(rng: np.random.Generator) -> np.ndarray:
    # Gece kampı / boş köy: cırcır böcekleri, hafif rüzgâr, uzak baykuş
    fade = 1.0
    total = 12.0 + fade
    t = time_arr(total)
    out = lowpass(noise(total, rng), 280) * 0.3
    chirp_env = (np.sin(TAU * 18.0 * t) > 0.6) * (np.sin(TAU * t / 0.9) > -0.2)
    out += np.sin(TAU * 4300.0 * t) * chirp_env * 0.035
    out += np.sin(TAU * 3900.0 * t + 1.0) * (np.sin(TAU * 15.0 * t + 2.0) > 0.7) * (np.sin(TAU * t / 1.3 + 1) > 0) * 0.025
    for at in (4.0, 4.55, 10.2):
        tb = time_arr(0.45)
        hoot = np.sin(TAU * (380 - 40 * tb) * tb) * np.sin(np.pi * tb / 0.45) ** 2
        place(out, hoot, at, 0.08)
    return make_loop(reverb_mono(out, wet=0.3, decay=0.55), fade)


SOUNDS = [
    ("ui_click.wav", ui_click, 0.70),
    ("page_turn.wav", page_turn, 0.65),
    ("dice_roll.wav", dice_roll, 0.80),
    ("dice_disaster.wav", dice_disaster, 0.90),
    ("dice_good.wav", dice_good, 0.70),
    ("dice_crit.wav", dice_crit, 0.85),
    ("coin_clink.wav", coin_clink, 0.70),
    ("item_use.wav", item_use, 0.70),
    ("sfx_heartbeat.wav", sfx_heartbeat, 0.85),
    ("sfx_whisper.wav", sfx_whisper, 0.78),
    ("sfx_horror_riser.wav", sfx_horror_riser, 0.88),
    ("sfx_metal_scrape.wav", sfx_metal_scrape, 0.80),
    ("sfx_bell_toll.wav", sfx_bell_toll, 0.86),
    ("sfx_crow.wav", sfx_crow, 0.78),
    ("sfx_damage.wav", sfx_damage, 0.88),
    ("sfx_death.wav", sfx_death, 0.90),
    ("ambient_wind.wav", ambient_wind, 0.45),
    ("ambient_campfire.wav", ambient_campfire, 0.50),
    ("ambient_tavern.wav", ambient_tavern, 0.45),
    ("ambient_swamp.wav", ambient_swamp, 0.45),
    ("ambient_cave.wav", ambient_cave, 0.45),
    ("ambient_storm.wav", ambient_storm, 0.50),
    ("ambient_fire.wav", ambient_fire, 0.52),
    ("ambient_whispers.wav", ambient_whispers, 0.46),
    ("ambient_heartbeat.wav", ambient_heartbeat, 0.50),
    ("ambient_river.wav", ambient_river, 0.45),
    ("ambient_forest.wav", ambient_forest, 0.45),
    ("ambient_church.wav", ambient_church, 0.46),
    ("ambient_crowd.wav", ambient_crowd, 0.42),
    ("ambient_drip.wav", ambient_drip, 0.45),
    ("ambient_gong.wav", ambient_gong, 0.46),
    ("ambient_night.wav", ambient_night, 0.42),
]


def main() -> None:
    import sys
    only = set(sys.argv[1:])  # dosya adları verilirse yalnız onlar üretilir
    todo = [x for x in SOUNDS if not only or x[0] in only]
    print(f"assets/audio/ altına {len(todo)} ses yazılıyor ({SR} Hz, 16-bit, mono):")
    for name, fn, peak in todo:
        rng = np.random.default_rng(zlib.crc32(f"luck-of-fate:{name}".encode("utf-8")))
        write_wav(name, fn(rng), peak)


if __name__ == "__main__":
    main()
