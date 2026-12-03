"""Vidéo courte (~3 min) : DÉBAT Sunny contre Vicky — les glitchs d'argent dans GTA 6 : TRICHE ou malin ?

Faits : glitch du sac de butin (s'accroupir, poser le sac, ne pas toucher le joystick gauche, le reprendre : la valeur monte ;
mislead : 20 000 -> 128 000 $ ; doublet_gta : à tout moment de l'histoire) ; weissstudiode : l'ancien glitch a été corrigé
par une mise à jour (paquets retirés), une variante circule encore. Opinions présentées comme telles.
"""

T = "extraits/tiktok/0412/"

GUIDE = {
    "titre": "GTA 6 : les glitchs d'argent, TRICHE ou malin ?! (Sunny contre Vicky)",
    "revue": "✅ image = texte sur 7/7 segments (sac posé/repris et valeur qui monte, braquage de bijouterie pour « le vrai braquage », vente) ; crédit 2,5 s ; hook : sac à 128 000 $ dès 0 s ; Vicky présente ; mise en page présentatrice à gauche, bandeau corrigé. Réserve : interface du jeu en allemand sur un extrait (weissstudiode).",
    "dossier": "videos/guides/0412_debat",
    "disposition": "grand_gauche",
    "miniature": ("TRICHE|OU MALIN ?!", "dollar"),
    "miniature_image": ("sac", 47.0),
    "miniature_y": 650,
    "clips": {
        "sac": (T + "mislead_7712918571139042573.mp4", 0, 1480, None, "mislead"),
        "double": (T + "doublet_gta_7712966224400878887.mp4", 590, 1265, None, "doublet_gta"),
        "patch": (T + "weissstudiode_7714266930437197089.mp4", 0, 920, None, "weissstudiode"),
    },
    "sources_noms": ["vidéos TikTok de mislead, doublet_gta et weissstudiode"],
    "hashtags": "#GTA6 #GTA6Argent",
    "commentaire": "Team Sunny (le glitch, c'est malin) ou team Vicky (c'est de la triche) ? Vote en commentaire 👇",
    "tags": "GTA 6, GTA 6 glitch argent, GTA 6 money glitch, GTA 6 sac de butin, GTA 6 triche, GTA 6 débat, GTA 6 patch, "
            "GTA 6 argent facile, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu hésites à utiliser un glitch d'argent dans GTA 6 ? Triche, ou simple astuce dans un jeu solo ? Sunny est pour, Vicky est contre, et chacune défend son camp, images à l'appui.

C'est un débat d'opinion. Un glitch peut être corrigé à tout moment : sauvegarde avant d'essayer. Donne ton avis en commentaire.""",
    "segments": [
        {"id": "d01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("sac", 41.4, 45.8), ("sac", 45.8, 51.9)],
         "texte": "Ce sac valait vingt mille dollars. Je le pose, je le reprends, et il en vaut cent vingt-huit mille. Triche, ou malin ? Moi, je dis malin. Et Vicky va encore me faire la morale.",
         "cartes": [(None, "Le débat", "TRICHE OU|MALIN ?!", "Sunny contre Vicky", "alerte", "rose")]},
        {"id": "d02", "chapitre": "Intro", "pause": 0.8, "voix": "vicky",
         "extraits": [("double", 34.0, 38.0), ("double", 38.0, 42.0)],
         "texte": "Ici Vicky. La morale, non. Les faits, oui. Chacune ses arguments, et à la fin, c'est toi qui votes.",
         "cartes": [(None, "Vicky", "PAS|D'ACCORD", "Chacune son camp", "oeil", "rose")]},
        {"id": "d03", "chapitre": "Malin", "pause": 1.2,
         "extraits": [("sac", 8.2, 13.0), ("sac", 13.0, 16.9), ("sac", 20.4, 24.4)],
         "texte": "Mon argument : c'est un jeu solo. Tu t'accroupis, tu poses ton sac, tu tournes juste la caméra, et tu le reprends. Personne n'est volé, à part des passants virtuels. Et franchement, eux, ils l'ont cherché. Si tu aimes nos débats, abonne-toi, ça nous motive.",
         "cartes": [(None, "Team Sunny", "JEU|SOLO", "Personne n'est lésé", "ok", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "d04", "chapitre": "Malin", "pause": 1.2,
         "extraits": [("double", 58.0, 62.0), ("double", 62.0, 67.0)],
         "texte": "Et ça marche à tout moment de l'histoire. Pas besoin de farmer des heures pour s'offrir une supercar. Le temps, c'est de l'argent. Là, c'est littéralement de l'argent.",
         "cartes": [(None, "Team Sunny", "GAIN DE|TEMPS", "Dès le début du jeu", "dollar", "vert")]},
        {"id": "d05", "chapitre": "Triche", "pause": 1.2, "voix": "vicky",
         "extraits": [("patch", 11.6, 15.1), ("patch", 15.1, 19.0)],
         "texte": "Mon tour. Premier argument : Rockstar corrige. L'ancien glitch a déjà été bouché par une mise à jour. Tu bâtis ta fortune sur un bug, et un matin, plus rien. Et si ta sauvegarde plante, tu pleures.",
         "cartes": [(None, "Team Vicky", "ÇA SE|CORRIGE", "Mise à jour = fini", "alerte", "rouge")]},
        {"id": "d06", "chapitre": "Triche", "pause": 1.2, "voix": "vicky",
         "extraits": [("patch", 25.1, 30.4), ("patch", 46.0, 50.0)],
         "texte": "Deuxième argument : le plaisir. Le frisson d'un vrai braquage, le coffre qu'on ouvre en tremblant, c'est ça GTA. Avec un sac magique, tu achètes tout, et dans deux jours, tu t'ennuies. À Leonida, rien ne me surprend. Sauf les gens qui trichent contre eux-mêmes.",
         "cartes": [(None, "Team Vicky", "ÇA TUE|LE PLAISIR", "Le vrai braquage", "oeil", "rouge")]},
        {"id": "d07", "chapitre": "Le verdict", "pause": 3.5,
         "extraits": [("sac", 98.2, 101.8), ("sac", 101.8, 107.3)],
         "texte": "Ouais, mais moi je m'ennuie pas, je m'achète des voitures roses. Alors, team Sunny, le glitch c'est malin, ou team Vicky, c'est de la triche ? Vote en commentaire, on fera le compte. Et abonne-toi si ça t'a plu, ça nous encourage à continuer. Bisous !",
         "cartes": [(None, "À toi de voter", "TEAM SUNNY|OU VICKY ?", "Malin ou triche ?", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_debat_glitch", "titre": "TRICHE OU|MALIN ?!", "segments": ["d01", "d03", "d05", "d07"],
         "titre_yt": "GTA 6 : les glitchs d'argent, TRICHE ou malin ?! Sunny contre Vicky 🔥 #shorts",
         "description": "Sunny est pour, Vicky est contre. Et toi, team Sunny ou team Vicky ?"},
    ],
}
