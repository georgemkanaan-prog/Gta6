#!/usr/bin/env python3
"""Chaîne « guide » de Leonida Live : un fichier guide (texte de Sunny + cartes) -> vidéo longue + Shorts.

Studio Vice City (décor dessiné), grand écran : cartes courtes + vraies images du jeu (extraits TikTok de 5-10 s,
recadrés/zoomés, créateur cité à l'écran et dans la description), bandeau de chapitre en bas.
Segment : "extraits": [("createur", debut, fin), ...] ; GUIDE["clips"] = {"createur": ("chemin.mp4", y_recadrage)}.

    python studio/guide.py guides/2611_argent.py          # voix + montage + Shorts
    python studio/guide.py --publier 0112 guides/a.py guides/b.py   # livraison/publication_0112.md

Fichier guide : un module Python qui définit GUIDE = {
    "titre": "GTA 6 : ...", "dossier": "videos/guides/2611_argent", "miniature": ("3-4 MOTS|ÉNORMES", "icône"),
    "segments": [{"id": "g01", "chapitre": "Intro", "texte": "...",
                  "cartes": [(mot_ancre_ou_None, "partie", "GROS|MOTS", "sous-titre", "icône", "couleur"), ...],
                  "pause": 1.5}, ...],
    "shorts": [{"nom": "argent_moses", "titre": "LIGNE 1|LIGNE 2", "segments": ["g03"]}],
    "description": "...", "tags": "...", "sources": ["https://..."]}
"""
import difflib
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import numpy as np
from PIL import Image
import soundfile as sf

sys.path.insert(0, str(Path(__file__).parent))
import monter_video2 as m2  # noqa: E402
import monter_video3 as m3  # noqa: E402
from cartes_guide import carte  # noqa: E402

RACINE = m2.RACINE
S = m2.S
VOIX = RACINE / "voix/generer_voix.py"
PY_CB = S / "venv_cb/bin/python"
m2.DECOR = RACINE / "studio/assets/studio_vc.png"
LIVRAISON = RACINE / "livraison"


def charger(chemin):
    spec = importlib.util.spec_from_file_location("guide_" + Path(chemin).stem, chemin)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.GUIDE


def norm(x):
    x = unicodedata.normalize("NFKD", x.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", " ", x).split()


def transcrire(wav):
    from faster_whisper import WhisperModel
    if not hasattr(transcrire, "m"):
        transcrire.m = WhisperModel("small", device="cpu", compute_type="int8")
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    segs, _ = transcrire.m.transcribe(np.frombuffer(pcm, np.float32), language="fr")
    return " ".join(s.text for s in segs)


def verifier(texte, wav):
    """Voix acceptée si la transcription suit le script (pas de phrase sautée, pas de répétition)."""
    a, b = norm(texte), norm(transcrire(wav))
    ratio = difflib.SequenceMatcher(None, a, b).ratio()
    trop_long = len(b) > len(a) * 1.15
    return ratio >= 0.62 and not trop_long, ratio, len(b) / max(1, len(a))


def PERSOS(G):
    if any(s.get("voix", "sunny") != "sunny" for s in G["segments"]):
        return "Sunny et Vicky sont des personnages virtuels"
    return "Sunny est un personnage virtuel"


ETIQUETTES = {"sunny": "SUNNY", "vicky": "VICKY · reporter terrain"}


def _abonne(sgt):
    return "abonne" in sgt["texte"].lower() or any("ABONNE" in (c[2] or "") for c in sgt.get("cartes", []))


def verifier_extraits(G):
    """RÈGLE ABSOLUE du 06/12 (Michelle) : chaque segment montre de VRAIS extraits du jeu sur la télé du studio.
    Nos cartes peuvent compléter un extrait, jamais le remplacer. Pas d'extrait qui montre le sujet = sujet abandonné."""
    fautes = [s["id"] for s in G["segments"]
              if s.get("sans_jeu") or not s.get("extraits") or any(e[0] not in G.get("clips", {}) for e in s["extraits"])]
    if fautes:
        raise SystemExit(f"REFUSÉ (cartes seules interdites) : segments sans vrai extrait du jeu : {', '.join(fautes)}")


def verifier_abonnement(G):
    """Consigne du 05/12 : guide = 1 appel vers 1 min + 1 à la fin ; Short = UN SEUL appel, à la fin (ajouté par shorts())."""
    segs = G["segments"]; t = 0.0; appels = []
    for sgt in segs:
        if _abonne(sgt):
            appels.append((sgt["id"], round(t)))
        t += len(sgt["texte"]) / 15 + sgt.get("pause", 1.2)
    print("abonnement (guide) :", ", ".join(f"{i} vers {s} s" for i, s in appels) or "aucun", flush=True)
    if len(appels) != 2 or not _abonne(segs[-1]) or not 40 <= appels[0][1] <= 100:
        print("ATTENTION abonnement : il faut exactement 2 appels, un vers 1 min et un dans le dernier segment", flush=True)
    par_id = {sgt["id"]: sgt for sgt in segs}
    fautifs = [(sh["nom"], i) for sh in G.get("shorts", []) for i in sh["segments"] if _abonne(par_id[i])]
    if fautifs:
        raise SystemExit("ERREUR abonnement : segments avec un appel à l'abonnement dans un Short (un seul appel, à la "
                         "fin, ajouté automatiquement) : " + ", ".join(f"{n}:{i}" for n, i in fautifs))


VOIX_SUNNY = "sunny_misha_rapide"   # 06/12 : voix de Misha validée (débit accéléré) — change si la voix de Sunny change


def signature(qui):
    return VOIX_SUNNY if qui == "sunny" else qui


def controle_voix(G, guide, fichiers=()):
    """16/12 : chaque réplique de Sunny (et chaque fin en cache) doit avoir la signature de Misha (> 0,85),
    vérifiée dans l'audio propre ET dans le fichier livré. Renvoie (ok, sortie texte)."""
    r = subprocess.run([PY_CB, RACINE / "studio/controle_voix.py", guide, *sum((["--fichier", f] for f in fichiers), [])],
                       cwd=RACINE, env={**os.environ, "HF_HOME": str(S / "hf")}, capture_output=True, text=True)
    sortie = "\n".join(l for l in r.stdout.splitlines() if "Warning" not in l)
    return r.returncode == 0, sortie


def voix_controlee(G, fichier):
    """Résultat du contrôle automatique pour un fichier livré (None = pas contrôlé)."""
    f = RACINE / G["dossier"] / "controle_voix.json"
    return json.loads(f.read_text())["fichiers"].get(fichier) if f.exists() else None


def voix(G):
    verifier_extraits(G)
    verifier_abonnement(G)
    if G.get("clips") and len({(v[4] if len(v) > 4 and v[4] else c) for c, v in G["clips"].items()}) < 2:
        print("ATTENTION monétisation : images d'une seule chaîne — ajouter au moins une autre source", flush=True)
    D = RACINE / G["dossier"] / "voix"; D.mkdir(parents=True, exist_ok=True)
    for sgt in G["segments"]:
        txt, wav = D / f"{sgt['id']}.txt", D / f"{sgt['id']}.wav"
        qui = sgt.get("voix", "sunny"); marque = D / f"{sgt['id']}.voix"          # présentatrice : sunny ou vicky
        if G.get("voix_sunny", "sunny") != "sunny":   # 16/12 : UNE seule voix pour Sunny (Misha), pas d'essai
            raise SystemExit("ERREUR voix : « voix_sunny » interdit, Sunny = voix de Misha partout")
        sig = signature(qui)                        # « sunny » sans marque = ancienne voix (avant le 06/12)
        if (not txt.exists() or txt.read_text().strip() != sgt["texte"].strip()
                or (marque.read_text().strip() if marque.exists() else "sunny") != sig):
            txt.write_text(sgt["texte"].strip() + "\n"); wav.unlink(missing_ok=True)
            (RACINE / G["dossier"] / "voix" / "mots.json").unlink(missing_ok=True)
            marque.write_text(sig + "\n")
            (RACINE / G["dossier"] / "parties" / f"{sgt['id']}.mp4").unlink(missing_ok=True)   # partie à refaire
            (RACINE / G["dossier"] / "parties" / f"norm_{sgt['id']}.mp4").unlink(missing_ok=True)
        if wav.exists():
            continue
        for graine in (1, 7, 13):
            subprocess.run([PY_CB, VOIX, "--texte", txt, "--voix", qui, "--prises", "1", "--graine", str(graine),
                            "--sortie", wav], cwd=S, env={**os.environ, "HF_HOME": str(S / "hf")},
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            ok, r, l = verifier(sgt["texte"], wav)
            print(f"voix {sgt['id']} graine {graine} : {m2.duree(wav):.1f} s, accord {r:.2f}, longueur {l:.2f}",
                  "OK" if ok else "À REFAIRE", flush=True)
            if ok:
                break
            wav.rename(wav.with_suffix(f".rate{graine}.wav"))
        else:
            meilleur = sorted(D.glob(f"{sgt['id']}.rate*.wav"))[0]
            meilleur.rename(wav); print("  ! gardée faute de mieux :", sgt["id"], flush=True)


def chapitres(G):
    ordre, vus = [], set()
    for s in G["segments"]:
        if s["chapitre"] not in vus:
            vus.add(s["chapitre"]); ordre.append(s["chapitre"])
    return ordre


CARTE_D = 3.0     # durée d'affichage d'une carte avant de passer aux vraies images


def morceau_extrait(G, nom, a, b, sortie, carte=None, credit=True):
    """Extrait d'un clip vertical TikTok -> 1280x720.

    Par défaut (brief qualité 03/12) : le clip vertical ENTIER (ou la zone y0-y1) posé au centre sur un fond flouté,
    jamais agrandi au-delà de sa netteté ; sous-titres incrustés de la source masqués par des bandeaux
    (G["masques"][nom] = [(ya, yb), ...] en coordonnées 1080x1920) ; crédit 2,5 s seulement si credit=True.
    Ancien cadrage (bande 4:3 zoomée) : G["cadrage"] = "bande".
    """
    from PIL import Image, ImageDraw, ImageFont
    credit = False   # décision de Michelle (06/12) : plus aucun crédit à l'écran (les sources restent dans la description)
    chemin, y0, y1, flou = G["clips"][nom][:4]
    pseudo = (G["clips"][nom][4] if len(G["clips"][nom]) > 4 else None) or nom   # 5e champ : pseudo (None = nom) ; 6e : haut de la bande 4:3 (y)
    cred = sortie.with_suffix(".png")
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf", 21)
    txt = f"Images : @{pseudo} (TikTok)"
    im = Image.new("RGBA", (int(f.getlength(txt)) + 28, 44), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, 43), 12, fill=(10, 6, 30, 190))
    ImageDraw.Draw(im).text((14, 22), txt, font=f, fill=(255, 255, 255), anchor="lm"); im.save(cred)
    h = y1 - y0
    masques = list(G.get("masques", {}).get(nom, [])) + ([tuple(flou)] if flou else [])
    cache = "".join(f",drawbox=x=0:y={max(0, ya - y0)}:w=iw:h={min(yb, y1) - max(ya, y0)}:color=0x1E0A36@1:t=fill"
                    for ya, yb in masques if min(yb, y1) > max(ya, y0))           # bandeau opaque sur les sous-titres source
    vis = "" if not credit else ":enable='lt(t,2.5)'"
    if G.get("cadrage") == "bande":
        zone = f"crop=1080:{h}:0:{y0}" + cache
        if G.get("disposition", "grand").startswith("grand") and h > 810:
            c0 = (h - 810) // 2 if len(G["clips"][nom]) < 6 else max(0, min(h - 810, G["clips"][nom][5] - y0))
            zone += f",crop=1080:810:0:{c0}"
        fc = (f"[0:v]scale=1080:-2,pad=1080:1920:0:(oh-ih)/2,{zone},setsar=1,fps=25,split[a][b];"
              f"[a]scale=1280:-2,crop=1280:720,boxblur=30:4,eq=brightness=-0.18[fond];"
              f"[b]scale=-2:756,crop=iw:720[av];[fond][av]overlay=(W-w)/2:0[v]")
    else:
        ecl = G.get("eclairer", {}).get(nom)                    # clip de nuit : on éclaircit (gamma) pour que l'étape se voie
        cache += f",eq=gamma={1 + ecl:.2f}:brightness=0.04" if ecl else ""
        fc = (f"[0:v]scale=1080:-2,pad=1080:1920:0:(oh-ih)/2,crop=1080:{h}:0:{y0}{cache},setsar=1,fps=25,split[a][b];"
              f"[a]scale=1280:-2,crop=1280:720,boxblur=22:2,eq=brightness=-0.10:saturation=1.1[fond];"
              f"[b]scale=-2:720[av];[fond][av]overlay=(W-w)/2:0[v]")
    fc += (f";[v][1:v]overlay=18:H-h-14{vis}" if credit else ";[v]null")
    entree_carte = []
    if carte:                                  # la carte se pose sur les images du jeu (jamais d'écran sans jeu)
        fc += ("[w];[2:v]scale=600:-2,format=rgba,colorchannelmixer=aa=0.94[c];[w][c]overlay=22:22" if G.get("cadrage") == "bande" else "[w];[2:v]scale=420:-2,format=rgba,colorchannelmixer=aa=0.96[c];[w][c]overlay=10:(H-h)/2")
        entree_carte = ["-i", carte]
    m2.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-to", f"{b:.2f}", "-i", RACINE / chemin, "-i", cred,
            *entree_carte, "-filter_complex", fc, "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", sortie])
    return sortie


def duree_clip(G, nom):
    if not hasattr(duree_clip, "c"):
        duree_clip.c = {}
    if nom not in duree_clip.c:
        duree_clip.c[nom] = m2.duree(RACINE / G["clips"][nom][0])
    return duree_clip.c[nom]


def extraits_auto(G, i, n=2, longueur=6.0):
    """Segment sans extraits choisis : on prend les clips du guide à tour de rôle (jamais d'écran sans jeu)."""
    noms = [c for c in G["clips"] if duree_clip(G, c) > longueur + 1] or list(G["clips"])
    out = []
    for k in range(n):
        nom = noms[(i * n + k) % len(noms)]; dc = duree_clip(G, nom)
        a = ((i * 7 + k * 13) % max(1, int(dc - longueur - 0.5))) if dc > longueur + 1 else 0.0
        out.append((nom, float(a), float(min(dc - 0.2, a + longueur))))
    return out


def extraits_choisis(G, ids=None, n=4):
    """Extraits déjà choisis et relus dans les segments (pas de passage au hasard : popups, facecams…)."""
    tous = [e for sg in G["segments"] if ids is None or sg["id"] in ids for e in sg.get("extraits", [])]
    if not tous:
        return None
    pas = max(1, len(tous) // n)
    return tous[::pas][:n]


MUSIQUES = RACINE / "studio/assets/musiques"            # morceaux maison ; ceux de Michelle (Drive) passent devant
MUSIQUES_DRIVE = RACINE / "studio/assets/musiques_drive"


def pistes_musique():
    drive = sorted(p for p in MUSIQUES_DRIVE.glob("*") if p.suffix.lower() in (".mp3", ".m4a", ".wav", ".ogg"))
    return drive or sorted(MUSIQUES.glob("*.m4a"))


def ajouter_musique(video, plages, sortie, volume=0.30):
    """Musique de fond : une piste par plage [(debut, fin, piste)], fondus de 1,5 s, baissée sous la voix."""
    morceaux = []
    for d0, d1, p in plages:
        brut = subprocess.run(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", p, "-t", f"{d1 - d0:.3f}", "-ac", "2",
                               "-ar", str(m2.SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(brut, np.float32).reshape(-1, 2).copy()
        nf = min(len(x) // 2, int(1.5 * int(m2.SR)))
        x[:nf] *= np.linspace(0, 1, nf)[:, None]; x[len(x) - nf:] *= np.linspace(1, 0, nf)[:, None]
        morceaux.append(x)
    wav = S / f"musique_{Path(sortie).parent.name}_{Path(sortie).stem}.wav"   # nom unique : 2 rendus en parallèle
    sf.write(wav, np.concatenate(morceaux), int(m2.SR))
    fc = (f"[1:a]volume={volume}[m];[0:a]asplit[v][sc];[m][sc]sidechaincompress=threshold=0.02:ratio=6:attack=30:"
          f"release=500[md];[v][md]amix=inputs=2:normalize=0:duration=first[a]")
    m2.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", wav, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", sortie])
    wav.unlink()
    return sortie


def ecran(G, cartes, extraits, D, sortie, carte_d=None):
    """Vidéo du grand écran : cartes [(t, png)] affichées CARTE_D s, le reste rempli par les extraits (en boucle)."""
    g = Path(G["dossier"]).name                       # un dossier par guide : les rendus en parallèle ne se mélangent pas
    sortie = S / "ecran" / g / Path(sortie).name
    tmp = S / "ecran" / g / Path(sortie).stem; tmp.mkdir(parents=True, exist_ok=True)
    pieces, t, k, e = [], 0.0, 0, 0
    cartes = sorted(cartes)
    while t < D - 0.05:
        if k < len(cartes) and cartes[k][0] <= t + 0.5:
            fin = min(D, t + (carte_d or CARTE_D))
            if k + 1 < len(cartes): fin = min(fin, max(t + 1.0, cartes[k + 1][0]))
            if D - fin < 1.2: fin = D
            while t < fin - 0.05:                 # carte longue (écran de fin) : on enchaîne les extraits relus, sans
                nom, a, b = extraits[e % len(extraits)]; e += 1      # remonter au début du clip (titres, légendes source)
                f2 = min(fin, t + (b - a))
                if fin - f2 < 1.0: f2 = fin
                if f2 - t > b - a: a = max(0.0, b - (f2 - t))
                pieces.append(morceau_extrait(G, nom, a, a + (f2 - t), tmp / f"c{len(pieces)}.mp4", carte=cartes[k][1], credit=not pieces))
                t = f2
            k += 1; continue
        nom, a, b = extraits[e % len(extraits)]; e += 1
        fin = min(D, t + (b - a))
        if k < len(cartes): fin = min(fin, cartes[k][0])
        if D - fin < 1.2: fin = D
        if fin - t > b - a:                       # dernier morceau plus long que l'extrait : on prolonge l'extrait
            a = max(0.0, b - (fin - t))
        pieces.append(morceau_extrait(G, nom, a, a + (fin - t), tmp / f"e{len(pieces)}.mp4", credit=not pieces)); t = fin
    liste = tmp / "liste.txt"; liste.write_text("".join(f"file '{p}'\n" for p in pieces))
    m2.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", liste, "-c", "copy", sortie])
    return sortie


def montage(G):
    V = RACINE / G["dossier"]
    m2.V, m2.C, m2.OUT = V, V / "cartes", V / "parties"
    m2.DISPOSITION = G.get("disposition", "grand")
    m2.OUT.mkdir(parents=True, exist_ok=True); m2.C.mkdir(exist_ok=True)
    m3.VX = V / "voix"; m3.CACHE = V / "voix/mots.json"
    chap = chapitres(G); contenu = [c for c in chap if c != "Intro"]
    carte(m2.C / "fin.png", "Abonne-toi", "UN GUIDE|PAR JOUR", "Leonida Live · GTA 6 en français", "ok", "rose")
    parts = []
    duo = any(s.get("voix", "sunny") != "sunny" for s in G["segments"])     # duo : étiquette de qui parle
    for i, s in enumerate(G["segments"]):
        sid = s["id"]; wav = m3.VX / f"{sid}.wav"; d = m2.duree(wav)
        p_ = s.get("voix", "sunny")
        qui = {"presentatrice": p_, "etiquette": ETIQUETTES[p_] if duo else None}
        cartes = []
        for k, (ancre, partie, gros, sous, ico, coul) in enumerate(s["cartes"]):
            png = m2.C / f"{sid}_{k}.png"
            if ico and ico.startswith("img:"):   # nos plans annotés (studio/plan_epaves.py)
                Image.open(RACINE / ico[4:]).convert("RGB").resize((1280, 720)).save(png)
            else:
                carte(png, partie, gros, sous, ico, coul)
            t = 0.0 if k == 0 or not ancre else m3.t(sid, ancre, d * k / len(s["cartes"]))
            cartes.append((t, png.name))
        if s["chapitre"] == "Intro":
            bandeau = G["titre"]
        else:
            bandeau = f"Chapitre {contenu.index(s['chapitre']) + 1}/{len(contenu)} · {s['chapitre']}"
        if s.get("extraits") and not (m2.OUT / f"{sid}.mp4").exists():
            D = d + s.get("pause", 1.2) + 0.6
            ev = ecran(G, [(t, m2.C / p) for t, p in cartes], s["extraits"], D, S / "ecran" / f"{sid}.mp4")
            parts.append(m2.partie(f"{sid}", wav, bandeau, gaps=[(99, s.get("pause", 1.2))], clip=ev, son=0, **qui))
        else:
            parts.append(m2.partie(f"{sid}", wav, bandeau, gaps=[(99, s.get("pause", 1.2))], cartes=cartes, **qui))
        if i == 0:
            parts.append(m2.generique(m2.OUT / "g00_generique.mp4", jingle=RACINE / "studio/assets/jingle_synthwave.wav"))
    if G.get("clips") and not (m2.OUT / "zz_fin_ecran.mp4").exists():
        sil = S / "parties/silence.wav"; (S / "parties").mkdir(exist_ok=True)
        sf.write(sil, np.zeros(int(25 * m2.SR), np.float32) + 1e-5, m2.SR)
        ev = ecran(G, [(0.0, m2.C / "fin.png")], extraits_choisis(G, n=10) or extraits_auto(G, 99, n=4), 25.6, S / "ecran" / "zz_fin.mp4", carte_d=25.6)
        parts.append(m2.partie("zz_fin_ecran", sil, "Abonne-toi • nouvelle vidéo tous les jours", clip=ev, son=0))
    else:
        parts.append(m2.ecran_fin(m2.OUT / "zz_fin_ecran.mp4"))
    normes = []
    for p in parts:
        n = m2.OUT / f"norm_{p.name}"
        ok = n.exists() and subprocess.run(["ffprobe", "-v", "error", str(n)], capture_output=True).returncode == 0
        if not ok:
            m2.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", p, "-vf", "fps=25,scale=1920:1080,format=yuv420p",
                    "-c:v", "libx264", "-crf", "23", "-preset", "medium", "-c:a", "aac", "-ar", m2.SR, "-ac", 2,
                    "-b:a", "128k", n])
        normes.append(n)
    liste = m2.OUT / "liste.txt"; liste.write_text("".join(f"file '{n}'\n" for n in normes))
    final = V / "video.mp4"
    m2.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", liste, "-c", "copy", "-movflags", "+faststart", final])
    # chapitres YouTube (0:00 en premier, ≥ 10 s chacun)
    t, debuts = 0.0, {}
    for p, n in zip(parts, normes):
        sid = p.stem
        seg = next((s for s in G["segments"] if s["id"] == sid), None)
        if seg and seg["chapitre"] not in debuts:
            debuts[seg["chapitre"]] = 0.0 if not debuts else t
        t += m2.duree(n)
    ch = [(debuts[c], c if c != "Intro" else "Introduction") for c in chap]
    if G.get("musique", True) and pistes_musique():
        pistes = pistes_musique(); dec = sum(map(ord, G["dossier"])) % len(pistes)
        bornes = [debuts[c] for c in chap] + [t]
        plages = [(bornes[k], bornes[k + 1], pistes[(dec + k) % len(pistes)]) for k in range(len(chap))]
        avec = V / "video_musique.mp4"
        ajouter_musique(final, plages, avec); avec.replace(final)
    (V / "chapitres.json").write_text(json.dumps({"duree": t, "chapitres": ch}, ensure_ascii=False))
    print(final, f"{t / 60:.2f} min", f"{final.stat().st_size / 1e6:.0f} Mo", flush=True)
    return final


ABONNE_DIR = RACINE / "studio/assets/abonne"
ABONNE_DROLES = [   # consigne du 05/12 : UN appel, à la fin du Short, court et drôle
    ("sunny", "Abonne-toi, sinon Vicky boude."),
    ("vicky", "Abonne-toi. Sinon, Sunny chante. Tu es prévenu."),
    ("sunny", "Abonne-toi, c'est gratuit. Pas comme mes chaussures."),
    ("vicky", "Abonne-toi, sinon Sunny va encore pleurer."),
    ("sunny", "Un abonnement, et je te laisse tranquille. Promis."),
    ("vicky", "Abonne-toi. Je compte jusqu'à trois."),
]


def fin_abonne_short(G, sh, k, insta=False):
    """Fin du Short : UNE phrase drôle d'abonnement (voix générée une fois, gardée dans studio/assets/abonne).
    insta=True (13/12, compte Instagram) : variante Reel sans mention YouTube ni « vidéo liée » : « Suis Leonida Live »."""
    # consigne du 06/12 (analyse 28 j) : renvoi vers le guide lié + UNE raison concrète de s'abonner + phrase qui
    # rejoint la 1re réplique (boucle). "fin" = texte complet imposé ; "boucle" = amorce qui mène à la 1re phrase.
    qui = sh.get("abonne_voix", "sunny")
    if insta:
        texte = sh.get("fin_insta") or ("Enregistre ce Reel, et suis Leonida Live : chaque jour, un secret GTA 6 "
                                        "que personne ne montre. " + sh.get("boucle", "Et retiens bien ça :"))
    else:
        texte = sh.get("fin") or ("La suite complète est dans la vidéo liée, juste en dessous. "
                                  "Abonne-toi : chaque jour, un secret GTA 6 que personne ne montre. "
                                  + sh.get("boucle", "Et retiens bien ça :"))
    # 16/12 : clé = début lisible + empreinte du texte COMPLET (avant : 50 caractères -> la même fin, parfois dans
    # l'ancienne voix, resservait pour des textes différents) ; la signature de voix est dans le nom.
    cle = re.sub(r"[^a-z0-9]+", "_", unicodedata.normalize("NFKD", texte.lower()).encode("ascii", "ignore").decode())[:40]
    cle += "_" + hashlib.sha1(texte.encode()).hexdigest()[:8]
    vq = qui
    ABONNE_DIR.mkdir(parents=True, exist_ok=True)
    txt, wav = ABONNE_DIR / f"{signature(vq)}_{cle}.txt", ABONNE_DIR / f"{signature(vq)}_{cle}.wav"
    if not wav.exists():
        txt.write_text(texte + "\n")
        for graine in (1, 7, 13, 21):
            subprocess.run([PY_CB, VOIX, "--texte", txt, "--voix", vq, "--prises", "1", "--graine", str(graine),
                            "--sortie", wav], cwd=S, env={**os.environ, "HF_HOME": str(S / "hf")},
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if wav.exists() and verifier(texte, wav)[0]:
                break
    if not wav.exists():
        return None, None
    nom = f"zz_{'suis' if insta else 'abonne'}_{sh['nom']}_{signature(vq)}_{cle[-8:]}"  # en cache : voix + texte
    if (m2.OUT / f"{nom}.mp4").exists():
        return m2.OUT / f"{nom}.mp4", txt
    clip = None
    if G.get("clips"):
        ext = extraits_choisis(G, set(sh["segments"]), n=8)
        clip = ecran(G, [], (ext[-1:] if ext else extraits_auto(G, 50, n=1)), m2.duree(wav) + 1.4, S / "ecran" / f"abonne_{Path(G['dossier']).name}_{k}.mp4")
    kw = {"clip": clip, "son": 0} if clip else {"cartes": [(0, "fin.png")]}
    return m2.partie(nom, wav, "Suis Leonida Live !" if insta else "Abonne-toi !", gaps=[(99, 0.8)], presentatrice=qui, **kw), txt


def shorts(G, prefixe):
    V = RACINE / G["dossier"]; sortis = []
    for k, sh, insta in [(k, sh, i) for k, sh in enumerate(G.get("shorts", [])) for i in (False, True)]:
        out = LIVRAISON / f"{prefixe}_{sh['nom']}{'_insta' if insta else ''}.mp4"   # _insta : Reel Instagram
        if out.exists():
            sortis.append(out); continue
        args = [S / "venv/bin/python", RACINE / "studio/short.py", "--sortie", out, "--titre", sh["titre"]]
        for sid in sh["segments"]:
            p = V / "parties" / f"{sid}.mp4"
            args += ["--passage", f"{p}:0:{m2.duree(p)}", "--texte", V / "voix" / f"{sid}.txt"]
        fin, ftxt = fin_abonne_short(G, sh, k + sum(map(ord, G["dossier"])), insta=insta)
        if fin:                                    # UN seul appel à l'abonnement, à la fin (05/12 et 06/12)
            args += ["--passage", f"{fin}:0:{m2.duree(fin)}", "--texte", ftxt]
        subprocess.run([str(a) for a in args], cwd=RACINE, env={**os.environ, "HF_HOME": str(S / "hf"),
                       "DISPOSITION": G.get("disposition", "grand")}, check=True, stdout=subprocess.DEVNULL)
        if G.get("musique", True) and pistes_musique():
            pistes = pistes_musique(); p = pistes[(sum(map(ord, sh["nom"]))) % len(pistes)]
            tmpm = out.with_name(out.stem + "_m.mp4")
            ajouter_musique(out, [(0.0, m2.duree(out), p)], tmpm, volume=0.25); tmpm.replace(out)
        sortis.append(out); print("short", out, f"{m2.duree(out):.1f} s", flush=True)
    return sortis


def miniature(G, sortie):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import demo_reaction as dr
    from cartes_guide import icone, COULEURS, NUIT
    if G.get("miniature_image"):                                   # vraie image du jeu en plein cadre
        nom, t = G["miniature_image"]; chemin, y = G["clips"][nom][0], G["miniature_y"]
        img = S / f"mini_{nom}.png"
        m2.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", RACINE / chemin, "-frames:v", 1, "-vf",
                f"scale=1080:-2,pad=1080:1920:0:(oh-ih)/2,crop=1080:608:0:{y},scale=1280:720", img])
        from PIL import ImageEnhance
        dec = ImageEnhance.Brightness(Image.open(img).convert("RGB")).enhance(0.8)
    else:
        dec = Image.open(m2.DECOR).convert("RGB").resize((1280, 720)).filter(ImageFilter.GaussianBlur(3))
        from cartes_guide import fond as fond_carte
        ecran = fond_carte().resize((640, 360))                      # remplit l'écran noir du décor
        dec.paste(ecran, (547, 100))
    s = Image.open(RACINE / "studio/avatar/sunny_taille.png").convert("RGB")
    m = dr.detourer(s, None); m = m if isinstance(m, Image.Image) else Image.fromarray(np.asarray(m).astype("uint8"))
    d = ImageDraw.Draw(dec)
    if G.get("miniature_cercle"):                                  # cercle rouge sur l'objet du sujet
        cx, cy, r = G["miniature_cercle"]
        for e in range(0, 12, 2):
            d.ellipse((cx - r - e, cy - r - e, cx + r + e, cy + r + e), outline=(255, 40, 60), width=3)
    hs = 860; ws = int(896 * hs / 860)                             # buste de Sunny en gros plan (visage lisible en miniature)
    dec.paste(s.crop((0, 0, 896, 860)).resize((ws, hs)), (-170, 720 - hs + 140), m.convert("L").crop((0, 0, 896, 860)).resize((ws, hs)))
    d = ImageDraw.Draw(dec)
    gros, ico = G["miniature"]
    if len([w for w in gros.replace("|", " ").split() if any(c.isalnum() for c in w)]) > 3:
        print("ATTENTION miniature : plus de 3 mots ->", gros, flush=True)
    lignes = gros.split("|"); y = 90
    for k, l in enumerate(lignes):
        taille = 150 if len(lignes) <= 2 else 118
        f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", taille)
        while d.textlength(l, font=f) > 760 and taille > 60:
            taille -= 6; f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", taille)
        d.text((470, y), l, font=f, fill=(255, 214, 60) if k % 2 else (255, 255, 255), stroke_width=12, stroke_fill=NUIT)
        y += taille + 14
    icone(d, ico, 1150, 600, 80, COULEURS["jaune"])
    d.rounded_rectangle((470, 610, 720, 690), 18, fill=COULEURS["rose"])
    d.text((595, 650), "GTA 6", font=ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf", 50),
           fill=(255, 255, 255), anchor="mm")
    dec.save(sortie); return sortie


def hms(t):
    t = int(t); return f"{t // 60}:{t % 60:02d}"


def credits_complets(G):
    """Crédit complet en bas de description : chaque extrait (5-10 s, son coupé) avec le lien de la vidéo d'origine."""
    if not G.get("clips"):
        return []
    L, vus = ["", "🎮 Crédits images du jeu (extraits courts commentés, son d'origine coupé) — merci, allez voir leurs comptes :"], set()
    for c, v in G["clips"].items():
        pseudo = v[4] if len(v) > 4 and v[4] else c
        fichier = Path(v[0]).stem; vid = fichier.rsplit("_", 1)[-1]; auteur = fichier.rsplit("_", 1)[0]
        lien = f"https://www.tiktok.com/@{auteur}/video/{vid}" if vid.isdigit() else ""
        if (pseudo, lien) not in vus:
            vus.add((pseudo, lien)); L.append(f"@{pseudo} {lien}".strip())
    return L + [""]


def reel_instagram(G, sh, prefixe, noms):
    """13/12 (compte Instagram de Michelle) : section « Instagram Reel » de la fiche. Même Short 9:16, fin « Suis Leonida
    Live » (fichier _insta.mp4, contrôlé comme le Short), légende courte : accroche + prix/astuce + « Enregistre ce Reel »
    + question ; 5 à 8 hashtags ; aucune mention de YouTube."""
    f = f"{prefixe}_{sh['nom']}_insta.mp4"
    if not (LIVRAISON / f).exists():
        return []
    cv = voix_controlee(G, f)
    if not (cv and cv["ok"]):
        raise SystemExit(f"NON LIVRÉ : {f} n'a pas passé le contrôle voix (Sunny = Misha)")
    ig = sh.get("insta") or {}
    accroche = ig.get("accroche") or re.sub(r"\s*#shorts\s*$", "", sh["titre_yt"]).strip()
    astuce = ig.get("astuce") or re.sub(r"[^.!?]*(vidéo liée|chaîne)[^.!?]*[.!?]?", "", sh["description"]).strip()
    question = ig.get("question") or "Et toi, tu l'as déjà testé ? Dis-le en commentaire 👇"
    v = G.get("clips", {})
    credits = ", ".join(dict.fromkeys(f"@{v[n][4]}" for n in noms if n in v and len(v[n]) > 4 and v[n][4]))
    tags = ig.get("hashtags") or "#gta6 #gtavi #gta6fr #gta6tips #gaming #jeuxvideo #leonidalive"
    return [f"#### Instagram Reel : `{f}` — même heure que le Short (ou juste après) — voix de Sunny contrôlée : 100 % Misha (min {cv['min_misha']:.2f})",
            "Fin « Suis Leonida Live » (aucune mention YouTube). Couverture : 1re image du Reel.",
            "**Légende**", "```", accroche, astuce, "📌 Enregistre ce Reel pour l'avoir sous la main.", question,
            (f"🎮 Images : {credits}, merci à eux ! " if credits else "") + "Voix et avatar IA, fan non affilié à Rockstar Games.",
            "", tags, "```", ""]


def publier(date, guides, jour_pub=None, heures=("18:00", "20:00"), heures_shorts=("12:00", "16:00", "14:00 (bonus)", "22:00 (bonus)"), lot=None):
    """Écrit livraison/publication_JJMM.md (JJMM = jour de livraison) ; planning proposé pour `jour_pub` (JJMM)."""
    jj, mm = (jour_pub or date)[:2], (jour_pub or date)[2:]
    L = [f"# Livraison du {date[:2]}/{date[2:]} — Leonida Live (guides GTA 6) · publication proposée le {jj}/{mm}", "",
         "Réglages communs : « Non, pas conçue pour les enfants » · **Contenu modifié ou synthétique : Oui** · "
         "Catégorie : Jeux vidéo · Langue : français · chapitres déjà dans la description (YouTube les découpe tout seul).", ""]
    n_short = 0
    for k, (G, prefixe) in enumerate(guides):
        V = RACINE / G["dossier"]; info = json.loads((V / "chapitres.json").read_text())
        cv = voix_controlee(G, f"{prefixe}.mp4")
        if not (cv and cv["ok"]):
            raise SystemExit(f"NON LIVRÉ : {prefixe}.mp4 n'a pas passé le contrôle voix (Sunny = Misha)")
        L += ["---", "", f"## Vidéo {k + 1} : `{prefixe}.mp4` — {jj}/{mm} à {heures[k % len(heures)]}",
              f"Miniature : `{prefixe}_miniature.png` · durée {hms(info['duree'])}"
              + (f" · **{G['test']}** (à comparer dans les stats)" if G.get("test") else ""),
              *([f"Auto-revue : {G['revue']}"] if G.get("revue") else []),
              f"Voix de Sunny contrôlée réplique par réplique : 100 % Misha (min {cv['min_misha']:.2f}, seuil 0,85)", "", "**Titre**", "```", G["titre"], "```",
              "", "**Description**", "```", G["description"].strip(), "", "⏱️ Chapitres"]
        L += [f"{hms(t)} {c}" for t, c in info["chapitres"]]
        L += ["", "Sources (guides consultés) : " + ", ".join(G.get("sources_noms", [])),
              "Les infos viennent de guides publiés et peuvent changer avec les mises à jour du jeu.",
              PERSOS(G) + " : avatar et voix générés par IA.",
              "Vidéo de fan non affiliée à Rockstar Games ni à Take-Two Interactive. " + ("Studio et cartes dessinés ; images du jeu : extraits courts, son d'origine coupé, commentés ; sources ci-dessus." if G.get("clips") else "Aucune image du jeu : studio et cartes dessinés."),
              "👍 Si ce guide t'aide, abonne-toi : ça nous motive à continuer ! Un guide GTA 6 par jour, en français.",
              *credits_complets(G), G.get("hashtags", "#GTA6 #GTAVI #GTA6Fr"), "```", "",
              "**Tags**", "```", G["tags"], "```", "",
              "**Commentaire à épingler**", "```", G.get("commentaire", "Et toi ? Réponds en commentaire, Sunny lit tout 👇"), "```", ""]
        for sh in G.get("shorts", []):
            h = heures_shorts[n_short % len(heures_shorts)]; n_short += 1
            cv = voix_controlee(G, f"{prefixe}_{sh['nom']}.mp4")
            if not (cv and cv["ok"]):
                raise SystemExit(f"NON LIVRÉ : {prefixe}_{sh['nom']}.mp4 n'a pas passé le contrôle voix (Sunny = Misha)")
            L += [f"### Short : `{prefixe}_{sh['nom']}.mp4` — {jj}/{mm} à {h} — voix de Sunny contrôlée : 100 % Misha (min {cv['min_misha']:.2f})",
                  f"**Vidéo associée à lier dans Studio** : `{prefixe}.mp4` — « {G['titre']} »",
                  "**Titre**", "```", sh["titre_yt"], "```",
                  "**Description**", "```", sh["description"].strip(), f"👉 Le guide complet sur la chaîne : « {G['titre']} »"]
            segs = {s["id"]: s for s in G["segments"]}
            noms = [n for sid in sh["segments"] for e in segs[sid].get("extraits", []) for n in [e[0] if isinstance(e, (list, tuple)) else e]]
            if noms:
                v = G["clips"]
                plates = sorted({"Instagram" if "instagram/" in str(v[n][0]) else "TikTok" for n in noms if n in v})
                L += ["🎮 Images : " + ", ".join(dict.fromkeys(f"@{v[n][4] if len(v[n]) > 4 and v[n][4] else n}" for n in noms if n in v)) + f" ({'/'.join(plates)}), merci à eux !"]
            L += [PERSOS(G) + " (avatar et voix IA). Vidéo de fan non affiliée à Rockstar Games.",
                  "👍 Abonne-toi si ça t'aide, ça nous motive à continuer !",
                  (G.get("hashtags", "#GTA6") + " #shorts"), "```", ""]
            L += reel_instagram(G, sh, prefixe, noms)
    nom = f"publication_{date}" + (f"_lot{lot}" if lot else "") + ".md"
    (LIVRAISON / nom).write_text("\n".join(L))
    print(LIVRAISON / nom)


def main():
    if sys.argv[1] == "--publier":
        date = sys.argv[2]; reste = sys.argv[3:]
        jour = reste.pop(0) if reste and re.fullmatch(r"\d{4}", reste[0]) else None
        hs = None; opts = {}
        if "--videos" in reste:                       # créneaux des vidéos, ex. --videos 12:00,15:00,18:00,20:00
            k = reste.index("--videos"); opts["heures"] = tuple(reste[k + 1].split(",")); del reste[k:k + 2]
        if "--lot" in reste:                          # livraison par lots : publication_JJMM_lotN.md
            k = reste.index("--lot"); opts["lot"] = reste[k + 1]; del reste[k:k + 2]
        if "--shorts" in reste:                       # créneaux des Shorts, ex. --shorts 12:00,14:00,20:00,21:00
            k = reste.index("--shorts"); hs = tuple(reste[k + 1].split(",")); del reste[k:k + 2]
        guides = [(charger(c), Path(c).stem) for c in reste]
        publier(date, guides, jour, **opts, **({"heures_shorts": hs} if hs else {})); return
    G = charger(sys.argv[1]); prefixe = Path(sys.argv[1]).stem
    LIVRAISON.mkdir(exist_ok=True)
    voix(G)
    dest = LIVRAISON / f"{prefixe}.mp4"
    deja = dest.exists()                               # 13/12 : vidéo déjà livrée -> on ne fait que les Shorts/Reels
    final = dest if deja else montage(G)
    if deja:
        pass
    elif final.stat().st_size > 55e6:                # 15/12 : guides < 60 Mo (téléchargement lent chez Michelle)
        m2.run(["ffmpeg", "-v", "error", "-y", "-i", final, "-c:v", "libx264", "-crf", "27", "-preset", "slow",
                "-c:a", "copy", "-movflags", "+faststart", dest])
        if dest.stat().st_size > 58e6:              # grand écran plein d'images : débit cible pour rester < 60 Mo
            kbps = int(52e6 * 8 / m2.duree(final) / 1000) - 170
            m2.run(["ffmpeg", "-v", "error", "-y", "-i", final, "-c:v", "libx264", "-b:v", f"{kbps}k", "-maxrate",
                    f"{int(kbps * 1.4)}k", "-bufsize", f"{kbps * 2}k", "-preset", "medium", "-c:a", "copy",
                    "-movflags", "+faststart", dest])
    else:
        dest.write_bytes(final.read_bytes())
    if not deja:
        miniature(G, LIVRAISON / f"{prefixe}_miniature.png")
    sortis = shorts(G, prefixe)
    ok, rapport = controle_voix(G, sys.argv[1])       # 16/12 : sinon la vidéo n'est pas livrée
    print(rapport, flush=True)
    if not ok:
        bloques = S / "bloques"; bloques.mkdir(exist_ok=True)
        res = json.loads((RACINE / G["dossier"] / "controle_voix.json").read_text())["fichiers"]
        for n, r in res.items():
            if not r["ok"] and (LIVRAISON / n).exists():
                (LIVRAISON / n).rename(bloques / n); print("NON LIVRÉ (voix) :", n, "->", bloques / n, flush=True)
    print("fini", prefixe, flush=True)


if __name__ == "__main__":
    main()
