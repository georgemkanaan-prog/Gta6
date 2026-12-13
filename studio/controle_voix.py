"""Contrôle automatique de la voix de Sunny (consigne du 16/12 : UNE seule voix, celle de Misha, partout).

À lancer avec le Python de chatterbox (venv_cb) :
    venv_cb/bin/python studio/controle_voix.py guides/1612_montres.py [--fichier livraison/x.mp4 ...]

1. Chaque réplique de Sunny (voix/<id>.wav) doit avoir la signature de Misha : similarité > 0,85 avec
   l'empreinte moyenne de Misha (studio/assets/voix_misha_centroide.npy) et la marque .voix attendue.
2. Chaque fichier livré (guide + Shorts) est écouté : on y retrouve chaque réplique attendue (corrélation
   du signal) ET chaque fin d'abonnement / phrase en cache (studio/assets/abonne). Toute phrase de Sunny
   retrouvée doit passer le test des 0,85 ; une parole non expliquée de plus de 2 s est mesurée elle aussi.
Écrit <dossier du guide>/controle_voix.json ; code de sortie 1 si un fichier échoue -> NE PAS LIVRER.
"""
import argparse
import glob
import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

import librosa
import numpy as np
import torch
from chatterbox.models.voice_encoder import VoiceEncoder

RACINE = Path(__file__).resolve().parent.parent
SEUIL = 0.85
SIGNATURE = "sunny_misha_rapide"          # = VOIX_SUNNY de guide.py
SR = 8000                                 # recherche des répliques dans le fichier livré
ABONNE = RACINE / "studio/assets/abonne"
JINGLES = [RACINE / "studio/assets/jingle_synthwave.wav"]


def encodeur(hf):
    ve = VoiceEncoder()
    poids = glob.glob(str(Path(hf) / "hub/models--ResembleAI--chatterbox/snapshots/*/ve.pt"))
    ve.load_state_dict(torch.load(poids[0], map_location="cpu")); ve.eval()
    return ve


def empreinte(ve, w16):
    return ve.embeds_from_wavs([w16], 16000, as_spk=True)


def lire(f, sr):
    w = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True).stdout
    return np.frombuffer(w, np.float32).copy()


class Ecoute:
    """Cherche des morceaux d'1 s d'une réplique dans l'audio livré (corrélation normalisée, FFT pré-calculée)."""

    def __init__(self, f):
        self.x = lire(f, SR); n = len(self.x) + SR
        self.N = 1 << int(np.ceil(np.log2(n)))
        self.X = np.fft.rfft(self.x, self.N)
        e = np.concatenate([[0], np.cumsum(self.x.astype(np.float64) ** 2)])
        self.en = np.sqrt(np.maximum(e[SR:] - e[:-SR], 1e-9))       # énergie de chaque fenêtre d'1 s
        self.couvert = np.zeros(len(self.x) // SR + 2, bool)

    def cherche(self, wav):
        w = librosa.load(str(wav), sr=SR)[0]; ok = n = 0; pos = []
        for i in range(0, len(w) - SR, SR):
            c = w[i:i + SR]
            if np.sqrt((c ** 2).mean()) < 0.03:
                continue
            n += 1; c = c - c.mean()
            r = np.fft.irfft(self.X * np.conj(np.fft.rfft(c, self.N)), self.N)[:len(self.en)] / (self.en * np.linalg.norm(c) + 1e-9)
            j = int(np.argmax(r))
            if r[j] > 0.5:
                ok += 1; pos.append(j / SR)
        return (ok / n if n else 0.0), pos

    def marque(self, pos):
        for t in pos:
            self.couvert[int(t):int(t) + 2] = True

    def non_expliquee(self):
        """Plages (début, fin) de parole forte, de plus de 2 s, qu'aucune réplique connue n'explique."""
        rms = np.array([np.sqrt((self.x[i * SR:(i + 1) * SR] ** 2).mean()) for i in range(len(self.x) // SR)])
        if not len(rms):
            return []
        fort = rms > np.percentile(rms, 60) * 0.8
        libre = [fort[i] and not self.couvert[i] and not self.couvert[max(i - 1, 0)] and not self.couvert[i + 1]
                 for i in range(len(rms))]
        plages, d = [], None
        for i, v in enumerate(libre + [False]):
            if v and d is None:
                d = i
            elif not v and d is not None:
                if i - d >= 2:
                    plages.append((d, i))
                d = None
        return plages


def controle(guide, fichiers, hf, signature=SIGNATURE):
    G = runpy.run_path(str(guide))["GUIDE"]; prefixe = Path(guide).stem
    V = RACINE / G["dossier"]; D = V / "voix"
    ve = encodeur(hf); M = np.load(RACINE / "studio/assets/voix_misha_centroide.npy")
    sim = {}

    def score(wav):
        if wav not in sim:
            sim[wav] = float(empreinte(ve, librosa.load(str(wav), sr=16000)[0]) @ M)
        return sim[wav]

    voixde = {s["id"]: s.get("voix", "sunny") for s in G["segments"]}
    res = {"seuil": SEUIL, "repliques": {}, "fichiers": {}}
    erreurs_lignes = []
    for sid, qui in voixde.items():                       # 1. chaque réplique de Sunny, audio propre
        if qui != "sunny":
            continue
        wav, mq = D / f"{sid}.wav", D / f"{sid}.voix"
        m = mq.read_text().strip() if mq.exists() else "sunny (ancienne)"
        s = score(wav) if wav.exists() else 0.0
        ok = wav.exists() and s > SEUIL and m == signature
        res["repliques"][sid] = {"similarite": round(s, 3), "marque": m, "ok": ok}
        if not ok:
            erreurs_lignes.append(sid)
    if not fichiers:
        fichiers = [RACINE / "livraison" / f"{prefixe}.mp4"] + [RACINE / "livraison" / f"{prefixe}_{sh['nom']}{v}.mp4"
                                                                 for sh in G.get("shorts", []) for v in ("", "_insta")]
    candidats = sorted(ABONNE.glob("*.wav"))
    for f in map(Path, fichiers):                          # 2. chaque fichier livré, réplique par réplique
        if not f.exists():
            continue
        tige = f.stem[:-len("_insta")] if f.stem.endswith("_insta") else f.stem   # Reel Instagram = même Short
        sh = next((s for s in G.get("shorts", []) if tige.endswith("_" + s["nom"])), None)
        attendues = sh["segments"] if sh else list(voixde)
        ec = Ecoute(f); det = []; mini = 1.0; ok = True
        for sid in attendues:
            part, pos = ec.cherche(D / f"{sid}.wav"); ec.marque(pos)
            if voixde[sid] == "sunny":
                s = res["repliques"][sid]["similarite"]; mini = min(mini, s)
                if part < 0.5 or not res["repliques"][sid]["ok"]:
                    ok = False; det.append(f"{sid} : " + ("absente du fichier (autre prise en cache ?)" if part < 0.5
                                                          else f"pas la voix de Misha ({s:.2f})"))
        for w in candidats + JINGLES:                       # fins d'abonnement et phrases en cache
            part, pos = ec.cherche(w)
            if part < 0.5:
                continue
            ec.marque(pos)
            if w in JINGLES or w.name.startswith("vicky_"):
                continue
            s = score(w); mini = min(mini, s)
            det.append(f"fin {w.name[:45]} : {s:.2f}")
            if s <= SEUIL:
                ok = False; det.append(f"  -> fin d'abonnement dans l'ANCIENNE voix : {w.name}")
        for a, b in ec.non_expliquee():                    # parole inconnue : on la mesure
            seg = lire(f, 16000)[a * 16000:b * 16000]
            s = float(empreinte(ve, seg) @ M)
            det.append(f"parole non expliquée {a}-{b} s (similarité Misha {s:.2f}, musique comprise)")
            if sh:                                          # dans un Short, tout doit être identifié
                ok = False
        res["fichiers"][f.name] = {"ok": ok and not [i for i in attendues if i in erreurs_lignes],
                                   "min_misha": round(mini, 3), "details": det}
    (V / "controle_voix.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    return res, erreurs_lignes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("guide")
    ap.add_argument("--fichier", action="append", default=[])
    ap.add_argument("--hf", default=os.environ.get("HF_HOME", ""))
    a = ap.parse_args()
    res, err = controle(a.guide, a.fichier, a.hf)
    print("CONTRÔLE VOIX (Sunny = Misha, seuil 0,85)")
    if err:
        print("  répliques de Sunny HORS voix de Misha :", ", ".join(
            f"{i} ({res['repliques'][i]['similarite']:.2f}, {res['repliques'][i]['marque']})" for i in err))
    tout = not err
    for n, r in res["fichiers"].items():
        print(f"  {n} : {'OK' if r['ok'] else 'À REFAIRE'} (min {r['min_misha']:.2f})")
        for d in r["details"]:
            print("     ", d)
        tout &= r["ok"]
    print("VOIX OK" if tout else "VOIX : ÉCHEC -> NE PAS LIVRER")
    sys.exit(0 if tout else 1)


if __name__ == "__main__":
    main()
