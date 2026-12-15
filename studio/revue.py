#!/usr/bin/env python3
"""Auto-revue avant livraison (brief qualité du 03/12) : une planche par segment, images toutes les 2,5 s, avec le texte dit.

    python studio/revue.py guides/0412_x.py            # -> $S/revue/0412_x/<segment>.jpg (+ shorts)
    python studio/revue.py guides/0412_x.py --pas 2

À regarder planche par planche : l'image montre-t-elle EXACTEMENT ce que dit la présentatrice (lieu, objet, étape) ?
Clip net (pas de zoom flou, pas un dos/une nuque) ? Aucun sous-titre de la source ? Crédit seulement 2-3 s ?
Hook livré avant 20 s ? Vicky présente si prévue ?
Lèvres (consigne du 05/12) : mesurées automatiquement, la bouche doit rester fermée quand la présentatrice ne parle pas.
"""
import argparse
import os
import importlib.util
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parent.parent
S = Path(os.environ.get("LEONIDA_S", "/tmp/claude-0/s/333729692153/scratchpad"))  # scratchpad de la session
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"


def duree(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout.strip() or 0)


def planche(video, titre, texte, sortie, pas=2.5, largeur=480):
    d = duree(video); n = max(1, int(d / pas))
    imgs = []
    for k in range(n):
        t = min(d - 0.1, k * pas + 0.3)
        tmp = sortie.with_name(f"_{k}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1",
                        "-vf", f"scale={largeur}:-2", str(tmp)], check=True)
        im = Image.open(tmp).convert("RGB"); tmp.unlink()
        ImageDraw.Draw(im).text((6, 4), f"{t:.1f}s", font=ImageFont.truetype(FONT, 22), fill=(255, 255, 0),
                                stroke_width=3, stroke_fill=(0, 0, 0))
        imgs.append(im)
    cols = 4 if imgs[0].width > imgs[0].height else 6
    w, h = imgs[0].size; rows = (len(imgs) + cols - 1) // cols
    lignes = textwrap.wrap(f"{titre} — {texte}", 150)
    entete = 34 + 26 * len(lignes)
    out = Image.new("RGB", (cols * w, entete + rows * h), (20, 10, 40))
    dr = ImageDraw.Draw(out)
    for i, l in enumerate(lignes):
        dr.text((10, 8 + 26 * i), l, font=ImageFont.truetype(FONT, 20), fill=(255, 255, 255))
    for i, im in enumerate(imgs):
        out.paste(im, ((i % cols) * w, entete + (i // cols) * h))
    out.save(sortie, quality=80)
    return sortie


def levres(sid, guide=""):
    """Mouvement de la bouche pendant la parole et hors parole (visage animé + audio gardés dans $S/parties)."""
    import numpy as np
    vis, wav = S / "parties" / guide / f"{sid}_visage.mp4", S / "parties" / guide / f"{sid}_16.wav"
    if not vis.exists() or not wav.exists():
        return None
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(vis), "-r", "25", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                       capture_output=True).stdout
    f = np.frombuffer(b, np.uint8).reshape(-1, 1152, 896)[:, 400:500, 370:520].astype(np.float32)
    pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                                       capture_output=True).stdout, np.float32)
    n = min(len(f), len(pcm) // 640)
    db = 20 * np.log10(np.sqrt((pcm[:n * 640].reshape(n, 640) ** 2).mean(1)) + 1e-4)
    calme = np.convolve(db > -38, np.ones(9), "same")[1:n] == 0      # hors parole (marge de 4 images)
    mv = np.abs(np.diff(f[:n], axis=0)).mean((1, 2))
    return (mv[~calme].mean() if (~calme).any() else 0.0), (mv[calme].mean() if calme.any() else 0.0), calme.sum() / 25


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("guide")
    ap.add_argument("--pas", type=float, default=2.5)
    a = ap.parse_args()
    spec = importlib.util.spec_from_file_location("g", a.guide); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); G = m.GUIDE
    V = RACINE / G["dossier"]; nom = Path(a.guide).stem
    dossier = S / "revue" / nom; dossier.mkdir(parents=True, exist_ok=True)
    t0 = 0.0
    for s in G["segments"]:
        p = V / "parties" / f"{s['id']}.mp4"
        if not p.exists():
            print("manque", p); continue
        if s.get("sans_jeu") or not s.get("extraits"):     # règle absolue du 06/12
            print(f"  ÉCHEC {s['id']} : cartes seules, aucun extrait du jeu -> NE PAS LIVRER")
        qui = s.get("voix", "sunny").upper()
        print(planche(p, f"{s['id']} [{qui}] à {t0:.0f}s", s["texte"], dossier / f"{s['id']}.jpg", a.pas))
        lv = levres(s["id"], V.name)
        if lv:
            print(f"  lèvres {s['id']} : parole {lv[0]:.2f}, silence {lv[1]:.2f} sur {lv[2]:.1f} s ->",
                  "OK" if lv[1] < 0.6 else "BOUGE HORS PAROLE : à refaire")
        t0 += duree(p)
    for sh in G.get("shorts", []):
        f = RACINE / "livraison" / f"{nom}_{sh['nom']}.mp4"
        if f.exists():
            print(planche(f, f"SHORT {sh['nom']}", sh.get("titre_yt", ""), dossier / f"short_{sh['nom']}.jpg", 3.0, 240))
    cv = V / "controle_voix.json"                          # 16/12 : Sunny = voix de Misha, réplique par réplique
    if not cv.exists():
        print("CONTRÔLE VOIX : pas fait -> NE PAS LIVRER (lancer studio/controle_voix.py avec venv_cb)")
    else:
        import json
        for n, r in json.loads(cv.read_text())["fichiers"].items():
            print(f"CONTRÔLE VOIX {n} : {'OK 100 % Misha' if r['ok'] else 'ÉCHEC -> NE PAS LIVRER'} (min {r['min_misha']:.2f})")


if __name__ == "__main__":
    main()
