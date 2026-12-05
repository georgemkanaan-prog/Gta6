"""Guide (~4 min) : des MILLIONS en quelques minutes APRÈS le patch ? 3 méthodes. Duo : Sunny fonce, Vicky freine.
Pilier ARGENT (sujet c de Michelle) + l'easter egg le plus drôle du moment (l'inventeur du gilet… pour l'entrejambe).

Sources : oll_ms (glitch du sac : entrepôt connu, un seul sac, accroupi, poser, ne pas tourner le perso, regarder le sac
avec la caméra, reprendre : la somme double ; vendre chez Tyrone) ; gamesradar, gtaboom, ezg (le glitch du sac marche
encore après la 1.003.000) ; diez.gg (tournée des fourgons : fourgon à 10 emplacements enregistré au chapitre 2, appli
des scooters, changer de perso pour faire réapparaître le butin, > 150 000 $ par tournée ; gtaboom : les fourgons ne
marchent plus chez eux -> signalé) ; diez.gg (stand de tir Griffin à l'ouest de Vice City, décharge 5 $, 2e partie du
mini-jeu, l'inventeur, l'hôtel, 2 investisseurs, 10 à 15 k$, puis 50 k$ sur BuckMe quelques jours après).
"""

T = "extraits/tiktok/0812/"

GUIDE = {
    "titre": "GTA 6 : des MILLIONS en quelques minutes… même APRÈS le patch ?!",
    "revue": "✅ image = texte sur 9/9 segments (sac posé puis repris, somme qui double, entrepôt, fourgon à 10 sacs, stand de tir Griffin, inventeur, hôtel, investisseurs, 50 000 $) ; facecams et sous-titres source coupés ; crédit 2,5 s ; hook : la somme qui double dès 0 s ; Vicky présente ; lèvres fermées hors parole (mesurées, OK sur 9/9) ; 2 appels à l'abonnement dans le guide, 1 seul à la fin de chaque Short ; sous-titres des Shorts coupés en fin de phrase (corrigé). Réserve : images du glitch et des fourgons sombres (nuit).",
    "dossier": "videos/guides/0812_argent",
    "disposition": "grand",
    "miniature": ("ENCORE|POSSIBLE ?!", "dollar"),
    "miniature_image": ("glitch", 47.0),
    "miniature_y": 650,
    "clips": {
        "glitch": (T + "oll_ms_7713055986088480022.mp4", 850, 1920, None, "oll_ms"),
        "van": (T + "diez.gg_7711484258010844448.mp4", 0, 1920, None, "diez.gg"),
        "tir": (T + "diez.gg_7715534678731590934.mp4", 0, 1790, None, "diez.gg"),
    },
    "masques": {"van": [(630, 790)], "tir": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de oll_ms et diez.gg", "gamesradar.com, gtaboom.com, ezg.com (tests après la mise à jour)"],
    "hashtags": "#GTA6 #GTA6Argent",
    "commentaire": "Team Sunny (on profite avant le patch) ou team Vicky (on joue à la loyale) ? 💰👇",
    "tags": "GTA 6, GTA 6 argent, GTA 6 glitch argent, GTA 6 money glitch, GTA 6 sac, GTA 6 après patch, GTA 6 1.003, "
            "GTA 6 fourgons, GTA 6 easter egg, GTA 6 stand de tir, GTA 6 BuckMe, GTA 6 millions, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu es fauché dans GTA 6 et tu as peur que le patch ait tout corrigé ? Trois méthodes marchent encore selon les joueurs : le glitch du sac, la tournée des fourgons, et un easter egg complètement absurde qui rapporte cinquante mille dollars.

Les sites ne sont pas d'accord sur la méthode des fourgons depuis la mise à jour : on te le dit. Rockstar peut corriger ces glitchs à tout moment.""",
    "segments": [
        {"id": "g01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("glitch", 46.7, 50.8), ("glitch", 39.1, 43.8)],
         "texte": "Des millions en quelques minutes, même après le patch ? Regarde ce sac : la somme double à chaque fois. Trois méthodes, et Vicky va me dire que c'est mal.",
         "cartes": [(None, "Argent", "LA SOMME|DOUBLE", "Même après le patch", "dollar", "vert")]},
        {"id": "g02", "chapitre": "Intro", "pause": 0.8, "voix": "vicky",
         "extraits": [("glitch", 18.0, 23.9)],
         "texte": "C'est un glitch, Sunny. Rockstar va le corriger. Mais bon… montre quand même. Pour la science.",
         "cartes": [(None, "Vicky", "POUR LA|SCIENCE", "Elle regarde quand même", "oeil", "rose")]},
        {"id": "g03", "chapitre": "Méthode 1 : le sac", "pause": 1.0,
         "extraits": [("glitch", 14.0, 17.9), ("glitch", 18.0, 23.9)],
         "texte": "Méthode un, le sac. Va à l'entrepôt que tout le monde connaît, et vide le fourgon. Un seul sac suffit. Pas besoin de dupliquer quoi que ce soit.",
         "cartes": [(None, "Méthode 1", "UN SEUL|SAC", "L'entrepôt habituel", "dollar", "cyan")]},
        {"id": "g04", "chapitre": "Méthode 1 : le sac", "pause": 1.0,
         "extraits": [("glitch", 28.0, 36.2), ("glitch", 39.1, 46.7), ("glitch", 46.7, 50.8)],
         "texte": "Accroupis-toi, ouvre tes objets, et pose le sac. Surtout, ne tourne pas ton perso. Regarde le sac avec la caméra, et ramasse-le. La somme double. Recommence, puis va vendre chez Tyrone.",
         "cartes": [(None, "Le geste", "ACCROUPI|SANS TOURNER", "Poser, regarder, reprendre", "manette", "jaune")]},
        {"id": "g05", "chapitre": "Méthode 2 : les fourgons", "pause": 1.0, "voix": "vicky",
         "extraits": [("van", 8.0, 14.5), ("van", 24.0, 32.0), ("van", 40.0, 48.0)],
         "texte": "Méthode deux, plus longue : la tournée des fourgons. Un fourgon à dix emplacements, tu le remplis de sacs, tu changes de perso, et le butin réapparaît. Plus de cent cinquante mille par tournée, selon les joueurs. Mais un site dit qu'elle ne marche plus depuis le patch. Si ce guide t'aide, abonne-toi : ça nous motive.",
         "cartes": [(None, "Méthode 2", "DIX|SACS", "À vérifier depuis le patch", "alerte", "jaune"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "g06", "chapitre": "Méthode 3 : l'inventeur", "pause": 1.0,
         "extraits": [("tir", 10.0, 14.0), ("tir", 14.0, 18.6), ("tir", 21.0, 25.6)],
         "texte": "Méthode trois, ma préférée. Au stand de tir Griffin, à l'ouest de Vice City, paie la décharge, cinq dollars, et lance le mini-jeu deux fois. Un type t'interrompt, avec une idée de génie.",
         "cartes": [(None, "Méthode 3", "LE STAND|DE TIR", "Griffin, ouest de Vice City", "carte", "cyan")]},
        {"id": "g07", "chapitre": "Méthode 3 : l'inventeur", "pause": 1.0, "voix": "vicky",
         "extraits": [("tir", 31.1, 37.6), ("tir", 37.6, 44.9)],
         "texte": "Son idée : un gilet pare-balles… pour l'entrejambe. Tu l'emmènes à l'hôtel, devant deux investisseurs, et il te demande de tirer. Là. Je refuse de commenter.",
         "cartes": [(None, "Vicky", "PARE-BALLES|POUR… LÀ", "Elle refuse de commenter", "alerte", "rouge")]},
        {"id": "g08", "chapitre": "Méthode 3 : l'inventeur", "pause": 1.0,
         "extraits": [("tir", 44.9, 50.1), ("tir", 6.0, 9.4)],
         "texte": "Les investisseurs adorent. Tu touches dix à quinze mille tout de suite, et quelques jours plus tard, cinquante mille de plus sur ton compte BuckMe. Le meilleur investissement de l'histoire.",
         "cartes": [(None, "Résultat", "+ 50 000 $", "Quelques jours plus tard", "dollar", "vert")]},
        {"id": "g09", "chapitre": "Méthode 3 : l'inventeur", "pause": 3.5,
         "extraits": [("glitch", 46.7, 50.8), ("tir", 6.0, 9.4)],
         "texte": "Alors : le sac, les fourgons, ou l'inventeur ? Team Sunny, on profite avant le patch, ou team Vicky, on joue à la loyale ? Dis-le en commentaire, et abonne-toi, ça nous encourage. Bisous !",
         "cartes": [(None, "À toi de voter", "PROFITER OU|LOYAL ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_glitch", "titre": "LA SOMME|DOUBLE ?!", "segments": ["g01", "g02", "g03", "g04"],
         "titre_yt": "GTA 6 : le glitch du sac marche ENCORE après le patch ?! 💰 Sunny contre Vicky #shorts",
         "description": "Accroupi, poser, regarder, reprendre : la somme double. Vicky dit que c'est mal."},
        {"nom": "short_inventeur", "titre": "50 000 $ POUR|CE TIR ?!", "segments": ["g06", "g07", "g08"],
         "titre_yt": "GTA 6 : l'easter egg le plus ABSURDE rapporte 50 000 $ 😂 #shorts",
         "description": "Le stand de tir Griffin, un inventeur, deux investisseurs… et un tir très mal placé.",
         "abonne_voix": "vicky", "abonne": "Abonne-toi. Et toi aussi, Sunny, arrête de rire."},
    ],
}
