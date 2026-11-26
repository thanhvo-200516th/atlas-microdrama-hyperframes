#!/usr/bin/env python3
"""
Synthesize 48kHz WAV SFX (chime.wav, click.wav, alert.wav, whoosh.wav) and ducked Synth Pulse BGM (bgm.wav).
Usage:
  python3 synth_atlas_sfx.py <output_audio_dir> [duration_sec]
"""
import sys
import os
import numpy as np
from scipy.io import wavfile

def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "./assets/audio"
    dur_bgm = float(sys.argv[2]) if len(sys.argv) > 2 else 48.0
    os.makedirs(out_dir, exist_ok=True)
    sr = 48000

    def save_wav(name, sig):
        sig = np.clip(sig, -0.98, 0.98)
        wavfile.write(os.path.join(out_dir, name), sr, (sig * 32767).astype(np.int16))

    # 1. Shopify / Order Cha-Ching Chime (Dual harmonic crystal bell: B5 -> E6 + shimmer)
    t = np.linspace(0, 0.65, int(sr * 0.65), endpoint=False)
    n1 = np.sin(2 * np.pi * 987.77 * t) * np.exp(-t * 14) + 0.4 * np.sin(2 * np.pi * 1975.5 * t) * np.exp(-t * 22)
    t2 = np.maximum(0, t - 0.085)
    mask2 = (t >= 0.085).astype(float)
    n2 = mask2 * (
        np.sin(2 * np.pi * 1318.51 * t2) * np.exp(-t2 * 7)
        + 0.5 * np.sin(2 * np.pi * 2637.02 * t2) * np.exp(-t2 * 12)
        + 0.25 * np.sin(2 * np.pi * 3955.5 * t2) * np.exp(-t2 * 18)
    )
    save_wav("chime.wav", 0.65 * (n1 + 1.2 * n2))

    # 2. Crisp UI Click
    t_c = np.linspace(0, 0.06, int(sr * 0.06), endpoint=False)
    click = np.sin(2 * np.pi * 1800 * np.exp(-t_c * 45) * t_c) * np.exp(-t_c * 90)
    save_wav("click.wav", click * 0.7)

    # 3. Alert / Warning Pulse (Low-mid urgent double-beep)
    t_a = np.linspace(0, 0.45, int(sr * 0.45), endpoint=False)
    env1 = ((t_a < 0.16).astype(float)) * np.exp(-t_a * 8)
    t_a2 = np.maximum(0, t_a - 0.20)
    env2 = ((t_a >= 0.20).astype(float)) * np.exp(-t_a2 * 8)
    alert = (env1 + env2) * (
        0.6 * np.sin(2 * np.pi * 440 * t_a)
        + 0.4 * np.sin(2 * np.pi * 880 * t_a)
        + 0.2 * np.sin(2 * np.pi * 660 * t_a)
    )
    save_wav("alert.wav", alert * 0.6)

    # 4. Soft Whoosh / Pop transition
    t_w = np.linspace(0, 0.28, int(sr * 0.28), endpoint=False)
    np.random.seed(42)
    noise = np.random.normal(0, 1, len(t_w))
    freq_sweep = np.sin(2 * np.pi * (160 + 600 * (t_w / 0.28) ** 2) * t_w)
    env_w = np.sin(np.pi * (t_w / 0.28)) ** 1.8
    save_wav("whoosh.wav", (0.25 * noise + 0.75 * freq_sweep) * env_w * 0.5)

    # 5. Cinematic Synth Pulse BGM Bed
    t_b = np.linspace(0, dur_bgm, int(sr * dur_bgm), endpoint=False)
    beat_env = 0.5 + 0.5 * np.sin(2 * np.pi * 2.0 * t_b - np.pi / 2)
    arp_env = np.exp(-((t_b * 4.0) % 1.0) * 4.5)

    dark_mask = np.clip(1.0 - (t_b - 20.5) / 1.5, 0.0, 1.0)
    dark_bass = (
        0.6 * np.sin(2 * np.pi * 55.0 * t_b)
        + 0.35 * np.sin(2 * np.pi * 110.0 * t_b)
        + 0.2 * np.sin(2 * np.pi * 82.41 * t_b)
    ) * (0.4 + 0.6 * beat_env)

    bright_mask = np.clip((t_b - 20.5) / 1.5, 0.0, 1.0)
    notes = np.array([220.0, 261.63, 329.63, 392.0, 440.0, 523.25, 440.0, 329.63])
    step_idx = (np.floor(t_b * 4.0).astype(int)) % len(notes)
    arp_freq = notes[step_idx]
    arp_sig = (0.5 * np.sin(2 * np.pi * arp_freq * t_b) + 0.25 * np.sin(2 * np.pi * (arp_freq * 2) * t_b)) * arp_env
    sub_bass = 0.55 * np.sin(2 * np.pi * 110.0 * t_b) * (0.5 + 0.5 * beat_env)

    fade_out = np.clip((dur_bgm - t_b) / 1.5, 0.0, 1.0)
    bgm = (dark_mask * dark_bass + bright_mask * (sub_bass + 0.55 * arp_sig)) * fade_out * 0.22
    save_wav("bgm.wav", bgm)
    print(f"[SYNTH] Generated 5 audio files in {out_dir}")

if __name__ == "__main__":
    main()
