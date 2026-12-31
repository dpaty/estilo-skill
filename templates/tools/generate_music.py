#!/usr/bin/env python3
"""Generate a subtle, warm, copyright-free dark-tech lo-fi instrumental track.

Reads totalDurationSec from src/timings.json and synthesizes a 48kHz stereo
PCM WAV at public/audio/bg_tech.wav with duration = totalDurationSec + 1.0s.

Musical specs:
- 104 BPM
- Progression: Am9 – Fmaj7 – Dm9 – E7sus4 (4 bars per loop, 1 bar per chord)
- Warm low-passed detuned synth pad chords with slow breath modulation
- Gentle sub-bass pulse synced to the harmony
- Muted lo-fi kick + soft crisp shaker/hi-hat groove
- Subtle atmospheric high-register pluck arpeggio texture
- 0.5s fade-in, 1.5s fade-out, peak normalized to -6 dBFS
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

ROOT = Path(__file__).resolve().parent.parent
TIMINGS_PATH = ROOT / "src" / "timings.json"
OUT_WAV = ROOT / "public" / "audio" / "bg_tech.wav"

SR = 48000
BPM = 104.0
BEAT_SEC = 60.0 / BPM
BAR_SEC = BEAT_SEC * 4.0
TARGET_PEAK_DBFS = -6.0


def midi_to_hz(midi: float) -> float:
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


def lowpass(signal: np.ndarray, cutoff_hz: float, order: int = 4) -> np.ndarray:
    sos = butter(order, cutoff_hz / (SR / 2.0), btype="low", output="sos")
    return sosfilt(sos, signal, axis=0)


def highpass(signal: np.ndarray, cutoff_hz: float, order: int = 2) -> np.ndarray:
    sos = butter(order, cutoff_hz / (SR / 2.0), btype="high", output="sos")
    return sosfilt(sos, signal, axis=0)


def bandpass(signal: np.ndarray, low_hz: float, high_hz: float, order: int = 2) -> np.ndarray:
    sos = butter(order, [low_hz / (SR / 2.0), high_hz / (SR / 2.0)], btype="band", output="sos")
    return sosfilt(sos, signal, axis=0)


def build_warm_pad(duration_sec: float, chords: list[list[int]]) -> np.ndarray:
    """Create stereo warm detuned analog-style pad over the chord progression."""
    n = int(np.ceil(duration_sec * SR))
    out = np.zeros((n, 2), dtype=np.float64)

    bar_samples = int(round(BAR_SEC * SR))
    total_bars = int(np.ceil(n / bar_samples))
    xfade_samples = int(round(0.28 * SR))

    rng = np.random.default_rng(42)

    for b in range(total_bars):
        chord = chords[b % len(chords)]
        start = max(0, b * bar_samples - xfade_samples // 2)
        end = min(n, (b + 1) * bar_samples + xfade_samples // 2)
        seg_len = end - start
        if seg_len <= 0:
            continue

        t = np.arange(seg_len, dtype=np.float64) / SR
        seg = np.zeros((seg_len, 2), dtype=np.float64)

        for idx, note in enumerate(chord):
            base_hz = midi_to_hz(note)
            pan = np.clip(-0.45 + 0.9 * (idx / max(len(chord) - 1, 1)), -0.6, 0.6)
            l_gain = np.cos((pan + 1.0) * np.pi / 4.0)
            r_gain = np.sin((pan + 1.0) * np.pi / 4.0)

            for detune_cents, amp in [(-7.5, 0.34), (0.0, 0.50), (7.5, 0.34)]:
                hz = base_hz * (2.0 ** (detune_cents / 1200.0))
                phase0 = rng.uniform(0.0, 2.0 * np.pi)
                # Warm triangle-ish harmonic blend (fundamental + soft 2nd & 3rd)
                w = (
                    np.sin(2.0 * np.pi * hz * t + phase0)
                    + 0.28 * np.sin(4.0 * np.pi * hz * t + phase0 * 1.3)
                    + 0.12 * np.sin(6.0 * np.pi * hz * t + phase0 * 0.7)
                )
                seg[:, 0] += w * amp * l_gain
                seg[:, 1] += w * amp * r_gain

        # Smooth chord envelope for seamless crossfade
        env = np.ones(seg_len, dtype=np.float64)
        fade = min(xfade_samples, seg_len // 3)
        if fade > 0:
            env[:fade] = 0.5 * (1.0 - np.cos(np.linspace(0.0, np.pi, fade)))
            env[-fade:] = 0.5 * (1.0 + np.cos(np.linspace(0.0, np.pi, fade)))

        seg *= env[:, None] / max(len(chord), 1)
        out[start:end] += seg

    # Slow breathing motion + gentle low-pass warmth
    t_full = np.arange(n, dtype=np.float64) / SR
    lfo = 0.88 + 0.12 * np.sin(2.0 * np.pi * 0.14 * t_full)
    out *= lfo[:, None]
    out = lowpass(out, 920.0, order=4)
    return out * 0.62


def build_sub_bass(duration_sec: float, roots: list[int]) -> np.ndarray:
    """Gentle dark-tech sub-bass pulse aligned to beats 1 and 2.5 (soft groove)."""
    n = int(np.ceil(duration_sec * SR))
    out = np.zeros(n, dtype=np.float64)
    bar_samples = int(round(BAR_SEC * SR))
    total_bars = int(np.ceil(n / bar_samples))

    # Hits inside each bar (in beats): warm sustained root + subtle syncopated echo
    hit_pattern = [(0.0, 1.85, 0.90), (2.5, 1.15, 0.55)]

    for b in range(total_bars):
        root_hz = midi_to_hz(roots[b % len(roots)])
        bar_start = b * bar_samples
        for beat_pos, beat_dur, vel in hit_pattern:
            s = int(round(bar_start + beat_pos * BEAT_SEC * SR))
            length = int(round(beat_dur * BEAT_SEC * SR))
            e = min(n, s + length)
            if s >= n or e <= s:
                continue
            seg_len = e - s
            t = np.arange(seg_len, dtype=np.float64) / SR
            attack = np.minimum(1.0, t / 0.035)
            decay = np.exp(-t * 1.65)
            tail = np.minimum(1.0, (seg_len / SR - t) / 0.06)
            env = attack * decay * np.maximum(tail, 0.0)
            wave = np.sin(2.0 * np.pi * root_hz * t) + 0.18 * np.sin(4.0 * np.pi * root_hz * t)
            out[s:e] += wave * env * vel

    out = lowpass(out, 165.0, order=4)
    return np.column_stack([out, out]) * 0.42


def build_lofi_drums(duration_sec: float) -> np.ndarray:
    """Muted lo-fi kick + soft crisp shaker/hi-hat."""
    n = int(np.ceil(duration_sec * SR))
    out = np.zeros((n, 2), dtype=np.float64)
    rng = np.random.default_rng(104)

    # Pre-render muted lo-fi kick (~0.24s)
    k_len = int(round(0.24 * SR))
    kt = np.arange(k_len, dtype=np.float64) / SR
    pitch_env = 46.0 + 78.0 * np.exp(-kt * 28.0)
    phase = 2.0 * np.pi * np.cumsum(pitch_env) / SR
    kick_mono = np.sin(phase) * np.exp(-kt * 11.5) * np.minimum(1.0, kt / 0.004)
    kick_mono = np.tanh(kick_mono * 1.3)
    kick_mono = lowpass(kick_mono, 180.0, order=3)

    # Pre-render soft muted rim/brush pulse for subtle backbeat on 2 and 4
    r_len = int(round(0.09 * SR))
    rt = np.arange(r_len, dtype=np.float64) / SR
    rim_noise = rng.standard_normal(r_len) * np.exp(-rt * 38.0)
    rim_mono = bandpass(rim_noise, 900.0, 2600.0, order=2) * 0.35

    # Loop every bar
    total_beats = int(np.ceil(duration_sec / BEAT_SEC))
    for beat_idx in range(total_beats):
        pos_in_bar = beat_idx % 4
        # Slight human swing on off-beats
        s_kick = int(round(beat_idx * BEAT_SEC * SR))

        # Kick on 1 and softly on 3 (plus occasional subtle pickup on 2.5 every other bar)
        if pos_in_bar == 0:
            gain = 0.38
        elif pos_in_bar == 2:
            gain = 0.28
        else:
            gain = 0.0

        if gain > 0.0 and s_kick < n:
            e = min(n, s_kick + k_len)
            seg = kick_mono[: e - s_kick] * gain
            out[s_kick:e, 0] += seg
            out[s_kick:e, 1] += seg

        # Subtle kick ghost at 2.75 on even bars
        if pos_in_bar == 2 and ((beat_idx // 4) % 2 == 1):
            sg = int(round((beat_idx + 0.75) * BEAT_SEC * SR))
            if sg < n:
                eg = min(n, sg + k_len)
                seg = kick_mono[: eg - sg] * 0.14
                out[sg:eg, 0] += seg
                out[sg:eg, 1] += seg

        # Gentle brushed backbeat on 2 and 4
        if pos_in_bar in (1, 3) and s_kick < n:
            e = min(n, s_kick + r_len)
            seg = rim_mono[: e - s_kick] * 0.24
            out[s_kick:e, 0] += seg * 0.92
            out[s_kick:e, 1] += seg * 1.08

        # Soft eighth-note shaker/hi-hat with gentle lo-fi swing
        for sub in (0.0, 0.52):
            sh_start = int(round((beat_idx + sub) * BEAT_SEC * SR))
            if sh_start >= n:
                continue
            sh_len = int(round((0.055 if sub == 0.0 else 0.042) * SR))
            e = min(n, sh_start + sh_len)
            seg_len = e - sh_start
            st = np.arange(seg_len, dtype=np.float64) / SR
            noise = rng.standard_normal(seg_len)
            env = np.minimum(1.0, st / 0.005) * np.exp(-st * (44.0 if sub == 0.0 else 58.0))
            sh = bandpass(noise * env, 4600.0, 9800.0, order=2)
            vel = 0.095 if sub == 0.0 else 0.068
            if pos_in_bar in (1, 3) and sub == 0.0:
                vel *= 1.25
            pan_l = 0.85 if sub == 0.0 else 1.15
            pan_r = 1.15 if sub == 0.0 else 0.85
            out[sh_start:e, 0] += sh * vel * pan_l
            out[sh_start:e, 1] += sh * vel * pan_r

    return out


def build_soft_plucks(duration_sec: float, chords: list[list[int]]) -> np.ndarray:
    """Delicate dark-tech bell/rhodes-like shimmer notes very low in the mix."""
    n = int(np.ceil(duration_sec * SR))
    out = np.zeros((n, 2), dtype=np.float64)
    bar_samples = int(round(BAR_SEC * SR))
    total_bars = int(np.ceil(n / bar_samples))

    # Sparse eighth-note positions per bar
    pattern = [(0.5, 2), (1.5, 3), (2.5, 1), (3.5, 4)]

    for b in range(total_bars):
        chord = chords[b % len(chords)]
        bar_start = b * bar_samples
        for idx, (beat_pos, note_idx) in enumerate(pattern):
            note = chord[note_idx % len(chord)] + 12
            hz = midi_to_hz(note)
            s = int(round(bar_start + beat_pos * BEAT_SEC * SR))
            dur = int(round(0.95 * SR))
            e = min(n, s + dur)
            if s >= n or e <= s:
                continue
            seg_len = e - s
            t = np.arange(seg_len, dtype=np.float64) / SR
            env = np.minimum(1.0, t / 0.015) * np.exp(-t * 3.4)
            tone = (
                np.sin(2.0 * np.pi * hz * t)
                + 0.20 * np.sin(4.0 * np.pi * hz * t) * np.exp(-t * 6.0)
            ) * env
            pan = -0.55 if idx % 2 == 0 else 0.55
            l_gain = np.cos((pan + 1.0) * np.pi / 4.0)
            r_gain = np.sin((pan + 1.0) * np.pi / 4.0)
            out[s:e, 0] += tone * l_gain * 0.085
            out[s:e, 1] += tone * r_gain * 0.085

    # Gentle stereo delay echo (dotted 8th) for airy tech atmosphere
    delay_samples = int(round(0.75 * BEAT_SEC * SR))
    if delay_samples < n:
        echo = np.zeros_like(out)
        echo[delay_samples:, 0] = out[:-delay_samples, 1] * 0.35
        echo[delay_samples:, 1] = out[:-delay_samples, 0] * 0.30
        out += echo

    return lowpass(out, 2800.0, order=2)


def add_subtle_room_air(duration_sec: float) -> np.ndarray:
    """Ultra-subtle warm tape hiss / dark room bed."""
    n = int(np.ceil(duration_sec * SR))
    rng = np.random.default_rng(7)
    noise = rng.standard_normal((n, 2))
    noise = bandpass(noise, 180.0, 2600.0, order=2)
    return noise * 0.0028


def main() -> None:
    timings = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    total_dur = float(timings["totalDurationSec"])
    duration_sec = round(total_dur + 1.0, 3)

    # Am9, Fmaj7, Dm9, E7sus4 (warm dark-tech minor voicing)
    chords = [
        [57, 60, 64, 67, 71],  # Am9 (A3, C4, E4, G4, B4)
        [53, 57, 60, 64, 69],  # Fmaj7/9 (F3, A3, C4, E4, A4)
        [50, 53, 57, 60, 64],  # Dm9 (D3, F3, A3, C4, E4)
        [52, 57, 59, 62, 64],  # E7sus4 (E3, A3, B3, D4, E4)
    ]
    roots = [45, 41, 38, 40]  # A2, F2, D2, E2

    n = int(np.ceil(duration_sec * SR))
    print(f"Synthesizing dark-tech lo-fi bed: {duration_sec:.3f}s @ {BPM} BPM, {SR} Hz...")

    mix = (
        build_warm_pad(duration_sec, chords)
        + build_sub_bass(duration_sec, roots)
        + build_lofi_drums(duration_sec)
        + build_soft_plucks(duration_sec, chords)
        + add_subtle_room_air(duration_sec)
    )[:n]

    # Clean sub-rumble below 28 Hz and gentle soft-clip glue
    mix = highpass(mix, 28.0, order=2)
    mix = np.tanh(mix * 1.15) / 1.15

    # 0.5s fade-in, 1.5s fade-out
    fade_in = int(round(0.5 * SR))
    fade_out = int(round(1.5 * SR))
    if fade_in > 0:
        mix[:fade_in] *= np.linspace(0.0, 1.0, fade_in)[:, None] ** 1.4
    if fade_out > 0 and fade_out < n:
        mix[-fade_out:] *= np.linspace(1.0, 0.0, fade_out)[:, None] ** 1.8

    # Peak normalize to -6.0 dBFS
    peak = float(np.max(np.abs(mix)))
    target_linear = 10.0 ** (TARGET_PEAK_DBFS / 20.0)
    if peak > 0:
        mix *= target_linear / peak

    OUT_WAV.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(OUT_WAV), mix.astype(np.float32), SR, subtype="PCM_16")

    actual_peak_db = 20.0 * np.log10(max(float(np.max(np.abs(mix))), 1e-12))
    rms_db = 20.0 * np.log10(max(float(np.sqrt(np.mean(mix ** 2))), 1e-12))
    print(f"Wrote {OUT_WAV} ({n / SR:.3f}s, peak={actual_peak_db:.2f} dBFS, rms={rms_db:.2f} dBFS)")


if __name__ == "__main__":
    main()
