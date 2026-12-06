"""Guide (~2 min 30) : « Ne finis PAS le chapitre 3 avant d'avoir vu ça » — la villa à plus de 100 000 $ de butin qui
disparaît après le chapitre 3 + soigner son profil criminel avant la fin de l'histoire. Duo Sunny / Vicky.
Formule gagnante de l'analyse 28 jours (« Ne fais PAS X avant d'avoir vu ça »).

Sources : diez.gg (villa : arme silencieuse, entrée par l'arrière à gauche, bâche, deux gardes près de la piscine, escalier,
fenêtre avec gilet pare-balles, étage impossible en discrétion, montre de luxe 10 000 $ sur la table de l'ordinateur, coffre
code 1819 avec 30 000 $, deux armes légendaires, pick-up au garage revendu plus de 25 000 $, plus de 100 000 $ au total,
introuvable après le chapitre 3) ; weissstudiode (profil criminel qui influence la fin : caresser et nourrir les chiens de
Vice Beach, friandises en magasin, jeter ses déchets à la poubelle, donner aux sans-abri, aider les gens attaqués par des
animaux). Une seule source par sujet -> présenté comme « selon des joueurs ».
"""

T = "extraits/tiktok/1012/"

GUIDE = {
    "titre": "GTA 6 : ne finis PAS le chapitre 3 avant d'avoir vu ça ?!",
    "revue": "✅ vrais extraits du jeu sur 10/10 segments (entrée par l'arrière, gilet, coffre 1819, armes, pick-up, chiens, poubelle/sans-abri) ; aucune carte seule ; lèvres OK 10/10 ; aucun titre/sous-titre/facecam source ; abonnement à ~1 min (h07) et à la fin (h10) ; 2 min 31. Short villa : accroche sur la villa dès 0 s, fin renvoi guide + abonnement + boucle.",
    "dossier": "videos/guides/1012_chapitre3",
    "disposition": "grand",
    "miniature": ("NE FINIS|PAS ?!", "alerte"),
    "miniature_image": ("villa", 38.5),
    "miniature_y": 650,
    "clips": {
        "villa": (T + "diez.gg_7712211553189154087.mp4", 0, 1920, None, "diez.gg"),
        "profil": (T + "weissstudiode_7714692021365083425.mp4", 0, 900, None, "weissstudiode"),
    },
    "masques": {"villa": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de diez.gg et weissstudiode"],
    "hashtags": "#GTA6 #GTA6Astuce",
    "commentaire": "La villa à 100 000 $ ou le profil de gentil ? Team Sunny ou team Vicky ? 👇",
    "tags": "GTA 6, GTA 6 chapitre 3, GTA 6 butin, GTA 6 argent, GTA 6 coffre code, GTA 6 montre, GTA 6 arme légendaire, "
            "GTA 6 profil criminel, GTA 6 fin, GTA 6 astuce, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu es sur le point de finir le chapitre 3 de GTA 6 ? Attends : une villa cache plus de 100 000 $ de butin, et selon des joueurs elle n'est plus accessible ensuite. On te montre comment entrer, tout ce qu'il faut prendre (code du coffre compris), puis comment soigner ton profil criminel avant la fin de l'histoire, sans spoiler.

Méthodes trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "h01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("villa", 49.0, 54.6), ("villa", 36.2, 40.8)],
         "texte": "Ne finis pas le chapitre trois avant d'avoir vu ça. Dans cette villa : plus de cent mille dollars de butin. Et selon les joueurs, après le chapitre trois, c'est fini. Pour toujours.",
         "cartes": [(None, "Chapitre 3", "NE FINIS|PAS !", "+ de 100 000 $ de butin", "alerte", "rouge")]},
        {"id": "h02", "chapitre": "Intro", "pause": 0.8, "voix": "vicky",
         "extraits": [("villa", 14.0, 18.0)],
         "texte": "Cent mille dollars ? D'accord. Mais montre d'abord comment on entre sans se faire tirer dessus.",
         "cartes": [(None, "Vicky", "ON ENTRE|COMMENT ?", "Sans se faire tirer dessus", "oeil", "rose")]},
        {"id": "h03", "chapitre": "La villa : entrer", "pause": 1.0,
         "extraits": [("villa", 14.0, 19.8), ("villa", 19.8, 22.0)],
         "texte": "Prends une arme silencieuse : l'entrée de devant est très gardée. Passe à gauche, par l'arrière, saute par-dessus la bâche, et neutralise les deux gardes près de la piscine.",
         "cartes": [(None, "Étape 1", "PAR|L'ARRIÈRE", "Arme silencieuse", "carte", "cyan")]},
        {"id": "h04", "chapitre": "La villa : entrer", "pause": 1.0, "voix": "vicky",
         "extraits": [("villa", 22.0, 27.8), ("villa", 27.8, 30.0), ("villa", 30.0, 33.6)],
         "texte": "Monte l'escalier. À mi-chemin, entre par la fenêtre : un gilet pare-balles t'attend. Enfile-le tout de suite, parce qu'à l'étage, impossible de rester discret.",
         "cartes": [(None, "Étape 2", "LE GILET|PARE-BALLES", "Par la fenêtre", "alerte", "jaune")]},
        {"id": "h05", "chapitre": "La villa : le butin", "pause": 1.0,
         "extraits": [("villa", 33.8, 35.8), ("villa", 36.2, 41.8), ("villa", 42.0, 47.8)],
         "texte": "Le butin : une montre de luxe à dix mille dollars, sur la table de l'ordinateur. Le coffre : code un, huit, un, neuf, et trente mille dollars dedans. Et deux armes légendaires.",
         "cartes": [(None, "Le butin", "CODE|1819", "30 000 $ dans le coffre", "dollar", "vert"),
                    ("légendaires", "Le butin", "2 ARMES|LÉGENDAIRES", "+ une montre à 10 000 $", "alerte", "jaune")]},
        {"id": "h06", "chapitre": "La villa : le butin", "pause": 1.0, "voix": "vicky",
         "extraits": [("villa", 47.8, 50.4), ("villa", 50.4, 54.8)],
         "texte": "Et au garage, en bas : ce pick-up, qui se revend plus de vingt-cinq mille dollars. Total : plus de cent mille. Bon. Je suis impressionnée.",
         "cartes": [(None, "Le garage", "LE PICK-UP", "+ de 25 000 $", "voiture", "vert")]},
        {"id": "h07", "chapitre": "Le profil criminel", "pause": 1.0,
         "extraits": [("profil", 2.5, 11.0)],
         "texte": "Deuxième chose à faire avant la fin : soigner ton profil criminel. Selon un joueur, il influence la fin de l'histoire. Zéro spoiler, promis. Et si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Avant la fin", "TON PROFIL|CRIMINEL", "Il change la fin ?", "oeil", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "h08", "chapitre": "Le profil criminel", "pause": 1.0, "voix": "vicky",
         "extraits": [("profil", 25.0, 31.0), ("profil", 31.0, 39.0), ("profil", 40.0, 49.0)],
         "texte": "Le plus simple : caresse les chiens. Sur la plage de Vice Beach, il y en a plein. Et au magasin, tu peux acheter des friandises pour les nourrir.",
         "cartes": [(None, "Méthode 1", "CARESSE|LES CHIENS", "Et donne des friandises", "ok", "vert")]},
        {"id": "h09", "chapitre": "Le profil criminel", "pause": 1.0,
         "extraits": [("profil", 50.0, 58.5), ("profil", 59.5, 64.5), ("profil", 65.0, 74.0), ("profil", 77.0, 81.5)],
         "texte": "Jette tes déchets à la poubelle, donne un peu d'argent aux sans-abri, et aide les gens attaqués par des animaux. Bref : sois sympa. Moi ? Je suis toujours sympa.",
         "cartes": [(None, "Méthodes 2 à 4", "SOIS|SYMPA", "Poubelle, dons, aide", "ok", "rose")]},
        {"id": "h10", "chapitre": "Le profil criminel", "pause": 3.5, "voix": "vicky",
         "extraits": [("villa", 30.0, 33.6), ("profil", 31.0, 38.0)],
         "texte": "Toujours sympa ? Tu viens de vider une villa. Alors : la villa à cent mille dollars, ou le profil de gentil ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "VILLA OU|GENTIL ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_villa", "titre": "NE FINIS PAS|LE CHAPITRE 3 ?!", "segments": ["h01", "h03", "h04", "h05", "h06"],
         "titre_yt": "GTA 6 : ne finis PAS le chapitre 3 avant d'avoir vu ça 💰 (100 000 $) #shorts",
         "description": "La villa à plus de 100 000 $ de butin : l'entrée, le gilet, le coffre (code 1819) et le pick-up.",
         "abonne_voix": "vicky", "boucle": "Alors, retiens bien :", "guide_lie": "1012_chapitre3"},
    ],
}
