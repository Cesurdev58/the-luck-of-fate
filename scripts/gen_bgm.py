#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The Luck of Fate (Drakmor) için 6 adet sinematik korku-gerilim BGM üretici.

44.1 kHz / Stereo / kesintisiz equal-power döngülü parçalar üretir ve macOS
`afconvert` ile 128 kbps AAC (.m4a) olarak `assets/audio/bgm/` altına yazar.

  bgm_kul_koyu.m4a   Kül Köyü & Ana Menü — Re Frigyen drone, kader çanı
  bgm_sehir_han.m4a  Kervan Kavşağı / Han — koyu ortaçağ lavtası, gergin nabız
  bgm_sis_koru.m4a   Sisli Bataklık / Koru — triton, fısıltı, waterphone korkusu
  bgm_mahzen.m4a     Lonca Mahzeni / Mezarlık — klostrofobik sub-bass, zincir, kalp
  bgm_catisma.m4a    Pusu / Yangın / Baskın — 126 BPM savaş davulu, dissonant çığlık
  bgm_final.m4a      Hüküm / Kamp Ateşi / Final — gotik koro ağıtı, katedral çanı

Kullanım: python3 scripts/gen_bgm.py
"""
from __future__ import annotations

import math
import os
import subprocess
import wave
import zlib

import numpy as np

SR = 44100
TAU = 2.0 * math.pi
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "audio", "bgm")


def n_samples(sec: float) -> int:
    return int(round(sec * SR))


def time_arr(sec: float) -> np.ndarray:
    return np.arange(n_samples(sec), dtype=np.float64) / SR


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


def stereo_reverb(L: np.ndarray, R: np.ndarray, wet: float = 0.38, decay: float = 0.55) -> tuple[np.ndarray, np.ndarray]:
    """Asal gecikmeli çoklu stereo yankı ağı."""
    n = len(L)
    wetL = np.zeros(n, dtype=np.float64)
    wetR = np.zeros(n, dtype=np.float64)
    delays_l = [1399, 2089, 2903, 3917, 5113, 6659]
    delays_r = [1553, 2269, 3163, 4211, 5441, 7013]
    for k, (dl, dr) in enumerate(zip(delays_l, delays_r)):
        g = (decay ** (k + 1)) * 0.42
        if dl < n:
            wetL[dl:] += L[:-dl] * g + R[:-dl] * (g * 0.35)
        if dr < n:
            wetR[dr:] += R[:-dr] * g + L[:-dr] * (g * 0.35)
    wetL = fft_filter(wetL, lo=70.0, hi=4200.0)
    wetR = fft_filter(wetR, lo=70.0, hi=4200.0)
    return L * (1.0 - wet * 0.4) + wetL * wet, R * (1.0 - wet * 0.4) + wetR * wet


def pan_add(L: np.ndarray, R: np.ndarray, sig: np.ndarray, at_sec: float, pan: float = 0.0, gain: float = 1.0) -> None:
    """Mono sinyali eşit güç pan ile (pan: -1..+1) L/R kanallarına ekler."""
    off = n_samples(at_sec)
    if off >= len(L):
        return
    m = min(len(sig), len(L) - off)
    theta = (np.clip(pan, -1.0, 1.0) + 1.0) * (math.pi * 0.25)
    gl = gain * math.cos(theta)
    gr = gain * math.sin(theta)
    L[off:off + m] += sig[:m] * gl
    R[off:off + m] += sig[:m] * gr


def dark_pad_stereo(
    freqs: list[float],
    sec: float,
    detune: float = 0.0045,
    cutoff: float = 750.0,
    lfo_hz: float = 0.12,
    rng: np.random.Generator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    t = time_arr(sec)
    n = len(t)
    L = np.zeros(n, dtype=np.float64)
    R = np.zeros(n, dtype=np.float64)
    for idx, f in enumerate(freqs):
        ph0 = (rng.uniform(0, TAU) if rng is not None else idx * 0.7)
        for sign, target in ((-1.0, L), (1.0, R)):
            f1 = f * (1.0 + sign * detune)
            f2 = f * (1.0 - sign * detune * 0.7)
            s = np.zeros(n, dtype=np.float64)
            for h, amp in ((1, 1.0), (2, 0.55), (3, 0.35), (4, 0.20), (5, 0.12)):
                if f * h < SR * 0.4:
                    s += amp * np.sin(TAU * (f1 * h) * t + ph0 + h * 0.3)
                    s += amp * 0.7 * np.sin(TAU * (f2 * h) * t + ph0 * 1.3)
            target += s / max(len(freqs), 1)
    L = fft_filter(L, lo=32.0, hi=cutoff)
    R = fft_filter(R, lo=32.0, hi=cutoff)
    mod_l = 0.72 + 0.28 * np.sin(TAU * lfo_hz * t)
    mod_r = 0.72 + 0.28 * np.sin(TAU * lfo_hz * t + 1.2)
    return L * mod_l, R * mod_r


def cathedral_bell(freq: float, sec: float, decay: float = 0.65) -> np.ndarray:
    t = time_arr(sec)
    partials = [
        (0.5, 0.45, 0.75),
        (1.0, 1.00, 1.00),
        (1.183, 0.60, 1.25),  # minör üçlü kısmi
        (1.505, 0.40, 1.50),
        (2.0, 0.45, 1.85),
        (2.76, 0.22, 2.50),
        (4.07, 0.10, 3.20),
    ]
    att = np.minimum(1.0, t / 0.006)
    out = np.zeros_like(t)
    for ratio, amp, dm in partials:
        f = freq * ratio
        if f < SR * 0.45:
            out += amp * np.sin(TAU * f * t) * np.exp(-decay * dm * t) * att
    return out


def waterphone(f_start: float, f_end: float, sec: float, rng: np.random.Generator) -> np.ndarray:
    """Ürpertici yaylı metalik waterphone gıcırtısı."""
    t = time_arr(sec)
    u = t / sec
    # Sinüzoidal kayma ile ürpertici pitch glissando
    f_inst = f_start + (f_end - f_start) * (0.5 - 0.5 * np.cos(math.pi * u))
    phase_base = TAU * np.cumsum(f_inst) / SR
    ratios = [(1.0, 0.9), (2.41, 0.65), (3.87, 0.45), (5.33, 0.25)]
    env = (np.sin(math.pi * u) ** 1.35) * (0.75 + 0.25 * np.sin(TAU * 4.5 * t))
    out = np.zeros_like(t)
    for r, a in ratios:
        if np.max(f_inst) * r < SR * 0.45:
            out += a * np.sin(phase_base * r + rng.uniform(0, TAU))
    # Hafif sürtünme hışırtısı
    bow = fft_filter(rng.standard_normal(len(t)), lo=900.0, hi=3200.0) * 0.06
    return (out * 0.35 + bow) * env


def karplus_strong(freq: float, sec: float, rng: np.random.Generator, damping: float = 0.9955) -> np.ndarray:
    """Ortaçağ telli çalgı (lavta/bas) sentezi."""
    n = n_samples(sec)
    period = max(2, int(round(SR / freq)))
    buf = fft_filter(rng.standard_normal(period), lo=60.0, hi=2600.0)
    buf -= np.mean(buf)
    out = np.zeros(n, dtype=np.float64)
    idx = 0
    for i in range(n):
        v = buf[idx]
        nxt = (idx + 1) % period
        buf[idx] = damping * 0.5 * (v + buf[nxt])
        out[i] = v
        idx = nxt
    t = time_arr(sec)
    out *= np.minimum(1.0, t / 0.004) * np.exp(-0.55 * t)
    return out


def deep_drum(freq: float = 52.0, sec: float = 0.55, rng: np.random.Generator | None = None) -> np.ndarray:
    t = time_arr(sec)
    f = freq + freq * 1.4 * np.exp(-26.0 * t)
    phase = TAU * np.cumsum(f) / SR
    body = np.sin(phase) * np.exp(-5.8 * t) * np.minimum(1.0, t / 0.003)
    noise_src = rng.standard_normal(len(t)) if rng is not None else np.zeros(len(t))
    skin = fft_filter(noise_src, lo=110.0, hi=680.0) * np.exp(-22.0 * t) * 0.45
    return body + skin


def heartbeat_hit(sec: float = 0.72) -> np.ndarray:
    t = time_arr(sec)
    out = np.zeros_like(t)
    for at, f0, amp, dec in ((0.0, 56.0, 1.0, 10.5), (0.21, 46.0, 0.72, 12.0)):
        mask = t >= at
        dt = t[mask] - at
        f = f0 + 28.0 * np.exp(-32.0 * dt)
        ph = TAU * np.cumsum(f) / SR
        out[mask] += amp * np.sin(ph) * np.exp(-dec * dt) * np.minimum(1.0, dt / 0.008)
    return fft_filter(out, lo=25.0, hi=190.0)


def choir_pad_stereo(
    chord_seqs: list[tuple[float, float, list[float]]],
    total_sec: float,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray]:
    """Formant filtreli karanlık gotik koro pad'i."""
    n = n_samples(total_sec)
    L = np.zeros(n, dtype=np.float64)
    R = np.zeros(n, dtype=np.float64)
    for start, dur, notes in chord_seqs:
        t = time_arr(dur)
        m = len(t)
        rawL = np.zeros(m, dtype=np.float64)
        rawR = np.zeros(m, dtype=np.float64)
        vibr = 0.0035 * np.sin(TAU * 4.8 * t)
        for f in notes:
            for sign, trg in ((-1.0, rawL), (1.0, rawR)):
                fi = f * (1.0 + sign * 0.003 + vibr)
                ph = TAU * np.cumsum(fi) / SR + rng.uniform(0, TAU)
                for h in range(1, 9):
                    if f * h < SR * 0.4:
                        trg += (1.0 / (h ** 0.85)) * np.sin(ph * h)
        # Karanlık "ah / oh" koro formantları
        fL = (
            bandpass_res(rawL, 420.0, 95.0) * 0.65
            + bandpass_res(rawL, 880.0, 140.0) * 0.40
            + bandpass_res(rawL, 2350.0, 220.0) * 0.14
        )
        fR = (
            bandpass_res(rawR, 435.0, 95.0) * 0.65
            + bandpass_res(rawR, 910.0, 140.0) * 0.40
            + bandpass_res(rawR, 2400.0, 220.0) * 0.14
        )
        env = np.sin(math.pi * t / dur) ** 0.8
        off = n_samples(start)
        k = min(m, n - off)
        if k > 0:
            L[off:off + k] += fL[:k] * env[:k] * 0.32
            R[off:off + k] += fR[:k] * env[:k] * 0.32
    return L, R


def make_stereo_loop(L: np.ndarray, R: np.ndarray, fade_sec: float = 2.5) -> tuple[np.ndarray, np.ndarray]:
    """Equal-power kosinüs çapraz geçişli kesintisiz stereo döngü."""
    f = n_samples(fade_sec)
    n = len(L) - f
    outL = L[:n].copy()
    outR = R[:n].copy()
    w = np.sin(np.linspace(0.0, math.pi * 0.5, f))
    w_prev = np.cos(np.linspace(0.0, math.pi * 0.5, f))
    outL[:f] = L[:f] * w + L[n:n + f] * w_prev
    outR[:f] = R[:f] * w + R[n:n + f] * w_prev
    return outL, outR


def write_m4a(name: str, L: np.ndarray, R: np.ndarray, peak: float = 0.85) -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    # DC offset çıkar + soft limiter + normalize
    L = L - np.mean(L)
    R = R - np.mean(R)
    L = np.tanh(L * 1.1)
    R = np.tanh(R * 1.1)
    m = max(float(np.max(np.abs(L))), float(np.max(np.abs(R))), 1e-6)
    scale = peak / m
    L = np.clip(L * scale, -1.0, 1.0)
    R = np.clip(R * scale, -1.0, 1.0)

    interleaved = np.empty(len(L) * 2, dtype=np.int16)
    interleaved[0::2] = (L * 32767.0).astype(np.int16)
    interleaved[1::2] = (R * 32767.0).astype(np.int16)

    wav_path = os.path.join(OUT_DIR, f".tmp_{name}.wav")
    m4a_path = os.path.join(OUT_DIR, name)
    try:
        with wave.open(wav_path, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(interleaved.tobytes())
        subprocess.run(
            ["afconvert", "-f", "m4af", "-d", "aac", "-b", "128000", wav_path, m4a_path],
            check=True,
            capture_output=True,
        )
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)
    kb = os.path.getsize(m4a_path) // 1024
    print(f"  {name:24s} {len(L) / SR:5.2f} sn  {kb} KB")


# --------------------------------------------------------------------------- 6 BGM Parçası

def bgm_kul_koyu(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    # Kül Köyü & Ana Menü: Re Frigyen soğuk drone, kader çanı, uzak rüzgâr nefesi
    fade = 2.5
    total = 36.0 + fade
    t = time_arr(total)
    n = len(t)

    # D1 (36.71) + A1 (55.0) + gergin Eb2 (77.78) hafif sürtünmeli drone
    L, R = dark_pad_stereo([36.71, 55.0, 73.42, 77.78, 110.0], total, detune=0.005, cutoff=460.0, lfo_hz=0.09, rng=rng)
    # Üst soğuk hayalet katmanı
    hL, hR = dark_pad_stereo([220.0, 233.08, 293.66, 311.13], total, detune=0.007, cutoff=900.0, lfo_hz=0.06, rng=rng)
    L = L * 0.72 + hL * 0.25
    R = R * 0.72 + hR * 0.25

    # Yavaş nefes alan kül rüzgârı
    wind = fft_filter(rng.standard_normal(n), lo=140.0, hi=720.0)
    L += wind * (0.09 + 0.06 * np.sin(TAU * t / 12.0))
    R += np.roll(wind, 880) * (0.09 + 0.06 * np.sin(TAU * t / 12.0 + 1.1))

    # Re Frigyen kasvetli kader çanı / tını motifleri
    motif = [
        (1.5, 293.66, -0.35, 0.34),  # D4
        (5.5, 311.13, 0.30, 0.28),   # Eb4 (Frigyen gerilimi)
        (9.5, 220.00, -0.20, 0.30),  # A3
        (14.5, 146.83, 0.0, 0.42),   # D3 pes çan
        (19.0, 349.23, 0.40, 0.24),  # F4
        (23.0, 277.18, -0.40, 0.26), # C#4 triton/uyumsuzluk
        (27.5, 293.66, 0.15, 0.32),  # D4
        (32.5, 155.56, -0.15, 0.34), # Eb3
    ]
    for at, f, p, g in motif:
        pan_add(L, R, cathedral_bell(f, 5.2, decay=0.72), at, pan=p, gain=g)

    # Seyrek ürpertici metalik fısıltı yay sürtünmesi
    pan_add(L, R, waterphone(410.0, 560.0, 4.5, rng), 11.5, pan=-0.55, gain=0.14)
    pan_add(L, R, waterphone(520.0, 390.0, 4.5, rng), 25.5, pan=0.55, gain=0.14)

    L, R = stereo_reverb(L, R, wet=0.45, decay=0.60)
    return make_stereo_loop(L, R, fade)


def bgm_sehir_han(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    # Kervan Kavşağı / Han: koyu ortaçağ lavtası + boğuk davul nabzı + gergin yaylılar
    fade = 2.5
    total = 36.0 + fade
    n = n_samples(total)
    L, R = dark_pad_stereo([73.42, 110.0, 146.83, 174.61], total, detune=0.004, cutoff=520.0, lfo_hz=0.11, rng=rng)
    L *= 0.42
    R *= 0.42

    # 68 BPM karanlık nabız ve ortaçağ lavta arpeji (D minör / Dorian / Frigyen dokunuş)
    beat = 60.0 / 68.0
    notes = [146.83, 220.00, 261.63, 293.66, 311.13, 261.63, 220.00, 196.00]
    pattern_idx = [0, 1, 3, 2, 0, 1, 4, 2, 0, 1, 3, 5, 6, 7, 1, 0]
    t = 0.0
    step = 0
    while t < total - 2.0:
        f = notes[pattern_idx[step % len(pattern_idx)]]
        if step % 16 in (14, 15):
            f *= 0.5  # pes bas dönüşü
        plucked = karplus_strong(f, 2.2, rng, damping=0.9965)
        pan_add(L, R, plucked, t, pan=0.25 if step % 2 == 0 else -0.25, gain=0.42)
        if step % 2 == 0:
            drum = deep_drum(56.0 if step % 4 == 0 else 48.0, 0.5, rng)
            pan_add(L, R, drum, t, pan=0.0, gain=0.36 if step % 4 == 0 else 0.22)
        # Gergin metalik gölge dokunuşu (her 8 vuruşta bir)
        if step % 16 == 8:
            pan_add(L, R, cathedral_bell(440.0, 3.0, decay=1.2), t, pan=-0.45, gain=0.14)
        step += 1
        t += beat * 0.5

    # Hafif ocak / karanlık oda havası
    room = fft_filter(rng.standard_normal(n), lo=90.0, hi=450.0) * 0.05
    L += room
    R += np.roll(room, 600)

    L, R = stereo_reverb(L, R, wet=0.35, decay=0.50)
    return make_stereo_loop(L, R, fade)


def bgm_sis_koru(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    # Sisli Bataklık / Şapel / Fısıltı Korusu: triton korkusu, stereo fısıltılar, waterphone
    fade = 2.5
    total = 36.0 + fade
    t = time_arr(total)
    n = len(t)

    # Triton (D2 73.42 + Ab2 103.83) ve küçük ikili (Eb3 155.56 + E3 164.81) yaylı kümesi
    L, R = dark_pad_stereo([36.71, 73.42, 103.83, 155.56, 164.81], total, detune=0.008, cutoff=720.0, lfo_hz=0.14, rng=rng)
    L *= 0.65
    R *= 0.65

    # Soldan sağa gezen nefesli fısıltı katmanları
    raw_n = rng.standard_normal(n)
    w_breath = (
        bandpass_res(raw_n, 580.0, 120.0) * 0.55
        + bandpass_res(raw_n, 1620.0, 180.0) * 0.45
        + bandpass_res(raw_n, 2850.0, 240.0) * 0.22
    )
    swell = (0.35 + 0.65 * np.maximum(0.0, np.sin(TAU * t / 9.0))) * (0.5 + 0.5 * np.sin(TAU * t / 1.9))
    pan_wave = 0.5 + 0.45 * np.sin(TAU * t / 11.0)
    L += w_breath * swell * pan_wave * 0.28
    R += np.roll(w_breath, 1100) * swell * (1.0 - pan_wave) * 0.28

    # Ürpertici waterphone yay sürtüşleri
    wp_events = [
        (2.0, 320.0, 510.0, 4.8, -0.6, 0.34),
        (9.5, 620.0, 410.0, 5.2, 0.55, 0.32),
        (17.5, 290.0, 460.0, 5.0, -0.4, 0.36),
        (25.0, 540.0, 740.0, 4.6, 0.65, 0.30),
        (31.5, 440.0, 310.0, 4.5, 0.0, 0.32),
    ]
    for at, f1, f2, dur, p, g in wp_events:
        pan_add(L, R, waterphone(f1, f2, dur, rng), at, pan=p, gain=g)

    # Uzak batık şapel çanları (D3 ve Ab3 triton)
    for at, f, p in ((4.5, 146.83, 0.35), (14.0, 207.65, -0.35), (22.5, 146.83, 0.2), (30.0, 207.65, -0.2)):
        pan_add(L, R, cathedral_bell(f, 5.5, decay=0.6), at, pan=p, gain=0.25)

    L, R = stereo_reverb(L, R, wet=0.52, decay=0.66)
    return make_stereo_loop(L, R, fade)


def bgm_mahzen(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    # Lonca Mahzeni / Arşiv / Lağım / Mezarlık: klostrofobik sub-bass, kalp atışı, metal yankısı
    fade = 2.5
    total = 36.0 + fade
    t = time_arr(total)

    # Çift beating ağır sub-bass drone (36.7 Hz ve 38.2 Hz -> 1.5 Hz basıncı)
    subL = 0.55 * np.sin(TAU * 36.71 * t) + 0.42 * np.sin(TAU * 38.2 * t) + 0.25 * np.sin(TAU * 55.0 * t)
    subR = 0.55 * np.sin(TAU * 36.71 * t + 0.4) + 0.42 * np.sin(TAU * 38.15 * t + 0.8) + 0.25 * np.sin(TAU * 55.0 * t + 0.5)
    pL, pR = dark_pad_stereo([73.42, 77.78, 109.0], total, detune=0.009, cutoff=380.0, lfo_hz=0.08, rng=rng)
    L = subL * 0.45 + pL * 0.52
    R = subR * 0.45 + pR * 0.52

    # Ağır, gerilimli kalp atışı nabzı (56 BPM)
    beat = 60.0 / 56.0
    pos = 0.4
    while pos < total - 1.5:
        hb = heartbeat_hit(0.75)
        pan_add(L, R, hb, pos, pan=0.0, gain=0.52)
        pos += beat * (2.0 if int(pos) % 5 == 0 else 1.0)

    # Taş mahzende uzak demir gıcırtıları ve düşük metalik darbe yankıları
    scrapes = [(3.0, 180.0, 145.0, -0.5), (12.5, 240.0, 310.0, 0.55), (21.5, 195.0, 130.0, -0.45), (29.5, 265.0, 210.0, 0.45)]
    for at, f1, f2, p in scrapes:
        pan_add(L, R, waterphone(f1, f2, 3.6, rng), at, pan=p, gain=0.28)
        pan_add(L, R, deep_drum(42.0, 1.2, rng), at + 0.1, pan=p * 0.5, gain=0.35)

    # Yüksek kulak çınlaması gerilimi (çok kısık, aralıklı kabaran 3100 Hz)
    tinnitus = 0.012 * np.sin(TAU * 3120.0 * t) * (np.maximum(0.0, np.sin(TAU * t / 18.0)) ** 3)
    L += tinnitus
    R += tinnitus

    L, R = stereo_reverb(L, R, wet=0.50, decay=0.65)
    return make_stereo_loop(L, R, fade)


def bgm_catisma(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    # Pusu / Yangın / Baskın / Barikat: 126 BPM adrenalin, savaş davulu, agresif bas, korku yaylıları
    fade = 2.0
    total = 32.0 + fade
    t = time_arr(total)
    n = len(t)

    # Düşük agresif testere/kare bas ostinatosu (D2 - Eb2 - D2 - Ab1 - G1)
    beat = 60.0 / 126.0
    bass_seq = [73.42, 73.42, 77.78, 73.42, 73.42, 103.83, 98.00, 77.78]
    L = np.zeros(n, dtype=np.float64)
    R = np.zeros(n, dtype=np.float64)

    pos = 0.0
    step = 0
    while pos < total - 0.8:
        # 8'lik ostinato bas darbesi
        f = bass_seq[(step // 2) % len(bass_seq)]
        dur = beat * 0.48
        tb = time_arr(dur)
        osc = np.zeros_like(tb)
        for h in range(1, 7):
            osc += (1.0 / h) * np.sin(TAU * f * h * tb)
        osc = fft_filter(osc, lo=35.0, hi=540.0) * np.exp(-5.0 * tb) * np.minimum(1.0, tb / 0.004)
        pan_add(L, R, osc, pos, pan=0.0, gain=0.45)

        # Sert savaş davulu + çarpıntılı aksan
        if step % 2 == 0:
            kick = deep_drum(58.0 if step % 4 == 0 else 50.0, 0.35, rng)
            pan_add(L, R, kick, pos, pan=0.0, gain=0.68 if step % 4 == 0 else 0.44)
        if step % 4 == 2:
            # Metalik/tahta vurmalı darbe (snare yerine karanlık perküsyon)
            hit = fft_filter(rng.standard_normal(n_samples(0.18)), lo=400.0, hi=3600.0) * np.exp(-26.0 * time_arr(0.18))
            pan_add(L, R, hit, pos, pan=0.18 if step % 8 == 2 else -0.18, gain=0.38)
        if step % 8 == 6:
            # Çift vuruş gerilimi
            pan_add(L, R, deep_drum(72.0, 0.22, rng), pos + beat * 0.25, pan=-0.25, gain=0.35)

        step += 1
        pos += beat * 0.5

    # Yükselen dissonant korku yaylıları / çığlık kümeleri
    sL, sR = dark_pad_stereo([146.83, 155.56, 207.65, 293.66, 311.13], total, detune=0.011, cutoff=1350.0, lfo_hz=0.25, rng=rng)
    # 8 saniyelik yükselme dalgaları (stres kabarması)
    riser_env = 0.25 + 0.55 * ((t % 8.0) / 8.0) ** 1.6
    L += sL * riser_env * 0.42
    R += sR * riser_env * 0.42

    # 4 saniyede bir keskin waterphone gerilim vurgusu
    for k in range(1, 8):
        pan_add(L, R, waterphone(480.0, 790.0, 2.8, rng), k * 4.0, pan=(-0.5 if k % 2 else 0.5), gain=0.24)

    L, R = stereo_reverb(L, R, wet=0.32, decay=0.45)
    return make_stereo_loop(L, R, fade)


def bgm_final(rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    # Hüküm / Kamp Ateşi / Final: gotik koro ağıtı, ağır katedral çanı, derin çello ağıtı
    fade = 2.5
    total = 36.0 + fade
    t = time_arr(total)

    # D minör ağıt döngüsü: Dm -> Bb -> Gm -> A7(b9)
    chords = [
        (0.0, 9.5, [146.83, 220.00, 261.63, 349.23]),   # Dm7
        (9.0, 9.5, [116.54, 174.61, 233.08, 293.66]),   # Bbmaj
        (18.0, 9.5, [98.00, 146.83, 233.08, 293.66]),   # Gm
        (27.0, 11.5, [110.00, 164.81, 220.00, 233.08]), # A(b9) gerilimli dönüş
    ]
    cL, cR = choir_pad_stereo(chords, total, rng)
    pL, pR = dark_pad_stereo([36.71, 55.0, 73.42, 110.0], total, detune=0.004, cutoff=420.0, lfo_hz=0.08, rng=rng)
    L = cL * 0.85 + pL * 0.55
    R = cR * 0.85 + pR * 0.55

    # Devasa katedral çanları (her akor başında ağır darbe)
    bells = [(0.2, 146.83, -0.25, 0.36), (9.2, 116.54, 0.25, 0.34), (18.2, 196.00, -0.2, 0.30), (27.2, 110.00, 0.2, 0.38)]
    for at, f, p, g in bells:
        pan_add(L, R, cathedral_bell(f, 7.0, decay=0.48), at, pan=p, gain=g)

    # Ağır derin kalp/davul darbeleri (her 4.5 sn)
    for k in range(8):
        pan_add(L, R, deep_drum(44.0, 0.9, rng), k * 4.5 + 0.2, pan=0.0, gain=0.32)

    L, R = stereo_reverb(L, R, wet=0.48, decay=0.62)
    return make_stereo_loop(L, R, fade)


BGM_TRACKS = [
    ("bgm_kul_koyu.m4a", bgm_kul_koyu, 0.82),
    ("bgm_sehir_han.m4a", bgm_sehir_han, 0.82),
    ("bgm_sis_koru.m4a", bgm_sis_koru, 0.82),
    ("bgm_mahzen.m4a", bgm_mahzen, 0.82),
    ("bgm_catisma.m4a", bgm_catisma, 0.86),
    ("bgm_final.m4a", bgm_final, 0.84),
]


def main() -> None:
    print(f"assets/audio/bgm/ altına {len(BGM_TRACKS)} korku-gerilim BGM yazılıyor ({SR} Hz, stereo AAC):")
    for name, fn, peak in BGM_TRACKS:
        rng = np.random.default_rng(zlib.crc32(f"luck-of-fate:{name}".encode("utf-8")))
        L, R = fn(rng)
        write_m4a(name, L, R, peak)


if __name__ == "__main__":
    main()
