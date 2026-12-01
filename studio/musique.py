#!/usr/bin/env python3
"""Musiques de fond maison (synthèse numpy, libres de droits) en attendant les morceaux de la bibliothèque audio
YouTube que Michelle dépose dans Drive « Leonida Live/musiques ».

Styles Vice City : synthwave, retrowave, hip-hop Miami, chill de nuit. Chaque piste est une boucle de 16 mesures.

    python studio/musique.py            # (re)génère studio/assets/musiques/*.m4a
"""
import subprocess
from pathlib import Path

import numpy as np

SR = 44100
SORTIE = Path(__file__).resolve().parent / "assets/musiques"
NOTES = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def f(n):                      # n = demi-tons depuis A4
    return 440.0 * 2 ** (n / 12)


def accord(nom):               # "Am" -> demi-tons (fondamentale autour de A3)
    mineur = nom.endswith("m"); r = NOTES[nom.rstrip("m")] - 9 - 12
    return [r, r + (3 if mineur else 4), r + 7, r + 12]


def env(n, a=0.005, d=0.2, s=0.6, r=0.1):
    t = np.arange(n) / SR; e = np.ones(n) * s
    na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    nd = int(d * SR); e[na:na + nd] = np.linspace(1, s, len(e[na:na + nd]))
    nr = min(n, int(r * SR)); e[n - nr:] *= np.linspace(1, 0, nr)
    return e


def saw(fr, n, det=0.0):
    t = np.arange(n) / SR
    return sum(2 * ((t * fr * (1 + k * det)) % 1) - 1 for k in (-1, 0, 1)) / 3


def lp(x, a):                   # filtre passe-bas 1 pôle
    from scipy.signal import lfilter
    return lfilter([a], [1, a - 1], x)


def kick(n, rng):
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (50 * t + 90 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 7)


def snare(n, rng, gate=False):
    t = np.arange(n) / SR
    bruit = rng.standard_normal(n) * np.exp(-t * (6 if gate else 18))
    if gate:
        bruit[int(0.18 * SR):] = 0
    return 0.6 * bruit + 0.3 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)


def hat(n, rng):
    from scipy.signal import lfilter
    x = rng.standard_normal(n); x = lfilter([1, -1], [1, -0.3], x)
    return x * np.exp(-np.arange(n) / SR * 60) * 0.25


def piste(style, bpm, prog, graine, mesures=16):
    rng = np.random.default_rng(graine)
    temps = 60 / bpm; mes = 4 * temps; N = int(mesures * mes * SR)
    g = np.zeros(N); d = np.zeros(N); pad = np.zeros(N); bas = np.zeros(N); arp = np.zeros(N)

    def poser(buf, x, t):
        i = int(t * SR); j = min(N, i + len(x)); buf[i:j] += x[:j - i]
    swing = 0.06 if style == "hiphop" else 0.0
    for m in range(mesures):
        ch = accord(prog[m % len(prog)]); t0 = m * mes
        # pad
        n = int(mes * SR)
        p = sum(saw(f(k + 12), n, 0.004) for k in ch[:3]) / 3
        if style in ("hiphop", "chill"):                      # piano électrique doux
            tt = np.arange(n) / SR
            p = sum(np.sin(2 * np.pi * f(k + 12) * tt) * (1 + 0.3 * np.sin(2 * np.pi * 2 * f(k + 12) * tt)) for k in ch[:3]) / 3
        p = lp(p, 0.08 if style != "retro" else 0.12) * env(n, 0.3 if style == "synthwave" else 0.02, 0.5, 0.7, 0.4)
        poser(pad, p, t0)
        for b in range(4):
            tb = t0 + b * temps
            if style in ("synthwave", "retro") or b in (0, 2) or (style == "hiphop" and b == 3 and m % 2):
                poser(d, kick(int(0.5 * SR), rng), tb + (swing * temps if b % 2 else 0))
            if b in (1, 3) and style != "chill" or (style == "chill" and b == 2):
                poser(d, snare(int(0.4 * SR), rng, gate=style == "synthwave") * (0.5 if style == "chill" else 1), tb)
            for h in range(2 if style in ("hiphop", "chill") else 4):
                pas = temps / (2 if style in ("hiphop", "chill") else 4)
                poser(d, hat(int(0.08 * SR), rng) * (0.6 + 0.4 * (h % 2 == 0)), tb + h * pas + (swing * temps if h % 2 else 0))
            # basse
            racine = ch[0] - 12
            if style == "retro":
                for h in range(2):
                    nn = int(temps / 2 * SR)
                    poser(bas, lp(saw(f(racine + (12 if h else 0)), nn), 0.15) * env(nn, 0.003, 0.1, 0.5, 0.03), tb + h * temps / 2)
            elif style == "hiphop":
                if b in (0, 2):
                    nn = int(temps * 1.5 * SR); tt = np.arange(nn) / SR
                    poser(bas, np.sin(2 * np.pi * f(racine) * tt) * np.exp(-tt * 1.5), tb)
            else:
                nn = int(temps * SR)
                poser(bas, lp(saw(f(racine), nn), 0.06) * env(nn, 0.01, 0.2, 0.6, 0.05), tb)
        # arpège (synthwave / retro / chill)
        if style != "hiphop":
            pas = temps / (4 if style != "chill" else 2)
            motif = [0, 1, 2, 3, 2, 1] if graine % 2 else [0, 2, 1, 3]
            for k in range(int(mes / pas)):
                nn = int(pas * SR * 0.9)
                note = ch[motif[k % len(motif)]] + 24
                x = (np.sign(np.sin(2 * np.pi * f(note) * np.arange(nn) / SR)) * 0.5
                     if style != "chill" else np.sin(2 * np.pi * f(note) * np.arange(nn) / SR))
                poser(arp, lp(x, 0.2) * env(nn, 0.002, 0.08, 0.2, 0.03), t0 + k * pas)
    # écho sur l'arpège
    retard = int(temps * 0.75 * SR); e = arp.copy()
    for k in range(1, 4):
        e[retard * k:] += arp[:-retard * k] * 0.35 ** k
    mix = {"synthwave": (0.8, 0.35, 0.4, 0.22), "retro": (0.8, 0.3, 0.5, 0.2),
           "hiphop": (0.9, 0.45, 0.6, 0.0), "chill": (0.5, 0.45, 0.35, 0.18)}[style]
    x = mix[0] * d + mix[1] * pad + mix[2] * bas + mix[3] * e
    if style == "chill":
        x += 0.01 * rng.standard_normal(N) * (rng.random(N) > 0.9995) * 20 + 0.004 * rng.standard_normal(N)
    st = np.stack([x + 0.15 * np.roll(pad, 400), x + 0.15 * np.roll(pad, -400)], 1)
    return (st / np.abs(st).max() * 0.85).astype(np.float32)


PISTES = [
    ("01_synthwave_ocean_drive", "synthwave", 100, ["Am", "F", "C", "G"]),
    ("02_retrowave_highway", "retro", 118, ["Dm", "A#", "F", "C"]),
    ("03_miami_hiphop", "hiphop", 88, ["Em", "C", "Am", "B"]),
    ("04_chill_de_nuit", "chill", 78, ["Fm", "C#", "G#", "D#"]),
    ("05_synthwave_neon", "synthwave", 108, ["Em", "C", "G", "D"]),
    ("06_retrowave_poursuite", "retro", 126, ["Am", "G", "F", "E"]),
    ("07_miami_hiphop_sunset", "hiphop", 94, ["Gm", "D#", "A#", "F"]),
    ("08_chill_plage", "chill", 72, ["Dm", "A#", "Gm", "A"]),
]


def main():
    import soundfile as sf
    SORTIE.mkdir(parents=True, exist_ok=True)
    for k, (nom, style, bpm, prog) in enumerate(PISTES):
        out = SORTIE / f"{nom}.m4a"
        if out.exists():
            continue
        wav = SORTIE / f"{nom}.wav"
        sf.write(wav, piste(style, bpm, prog, k + 3), SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", str(SR),
                        "-c:a", "aac", "-b:a", "128k", out], check=True)
        wav.unlink(); print(out)


if __name__ == "__main__":
    main()
