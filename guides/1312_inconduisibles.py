"""Guide (~2 min) : conduire et garder les voitures « inconduisibles » des rassemblements (car meets). Sunny seule.

Sources : oll_ms (TikTok : rassemblement de La Perle, voiture perso + partenaire + un sac de butin sur soi, coincer la voiture
contre un obstacle, le conducteur s'enfuit, déposer le sac, détruire sa propre voiture, demander à Lucia de conduire, basculer
sur elle, Pay 'n' Spray pour l'enregistrer) ; oll_ms (TikTok : la Jetta de Jesse (Fast & Furious), uniquement au rassemblement
de Vice Beach, explosif pour faire fuir tout le monde, en combat avec la police, monter, appuyer à droite sur la croix sans
basculer, Lucia s'installe, basculer au bon moment, ne jamais sortir, Pay 'n' Spray) ; 1deflay (TikTok : enregistrement au Pay 'n' Spray d'une voiture rare).
"""

T = "extraits/tiktok/1312/"

GUIDE = {
    "titre": "GTA 6 : ne vole PAS de voiture de rassemblement avant d'avoir vu ça ?!",
    "revue": "Revu image par image : vrais extraits partout (oll_ms rassemblement + Jetta, 1deflay), sous-titres source masqués, seuls les sous-titres du jeu restent. Lèvres OK sur i01-i09. Abonnement à ~50 s et en fin, Short 51 s avec un seul appel final, renvoi au guide.",
    "dossier": "videos/guides/1312_inconduisibles",
    "disposition": "grand",
    "miniature": ("VOITURE|INTERDITE ?!", "alerte"),
    "miniature_image": ("meet", 55.0),
    "miniature_y": 300,
    "clips": {
        "meet": (T + "oll_ms_7715839330782170390.mp4", 900, 1700, None, "oll_ms"),
        "jetta": (T + "oll_ms_7716188147440225558.mp4", 900, 1700, None, "oll_ms"),
        "comet": (T + "1deflay_7715706142168517902.mp4", 360, 1560, None, "1deflay"),
    },
    "masques": {"meet": [(900, 1000)], "jetta": [(900, 1000)], "comet": [(470, 600)]},
    "sources_noms": ["vidéos TikTok de oll_ms et 1deflay"],
    "hashtags": "#GTA6 #GTA6Voitures",
    "commentaire": "Tu prends laquelle en premier au rassemblement ? 🏎️👇",
    "tags": "GTA 6, GTA 6 voiture rare, GTA 6 car meet, GTA 6 rassemblement, GTA 6 voiture inconduisible, GTA 6 glitch voiture, "
            "GTA 6 Jetta Fast and Furious, GTA 6 Pay n Spray, GTA 6 Lucia, GTA 6 garder voiture, GTA 6 français, Leonida Live, Sunny",
    "description": """Les voitures des rassemblements de GTA 6 sont normalement impossibles à conduire. Avec Lucia, tu peux pourtant en prendre une, la conduire et la garder pour toujours. On te montre les deux méthodes, et la voiture de film qu'on trouve à un seul endroit.

Méthode trouvée par des joueurs : une mise à jour peut la changer.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("meet", 52.5, 57.0), ("meet", 7.5, 10.5)],
         "texte": "Les voitures des rassemblements ? Normalement, impossible de les conduire. Sauf avec ce glitch. Et tu la gardes pour toujours.",
         "cartes": [(None, "Glitch", "VOITURE|INTERDITE", "Tu la gardes", "alerte", "rouge")]},
        {"id": "i02", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("meet", 15.0, 18.0), ("meet", 20.0, 22.0), ("meet", 5.0, 7.0)],
         "texte": "Va à un rassemblement, celui de La Perle a les plus rapides, avec ta voiture, Lucia à côté, et un sac de butin sur toi.",
         "cartes": [(None, "Avant", "SAC DE|BUTIN", "Lucia avec toi", "carte", "jaune")]},
        {"id": "i03", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("meet", 25.0, 30.0), ("meet", 30.0, 36.0)],
         "texte": "Fonce dans l'avant de la voiture que tu veux, et coince-la contre un obstacle. Le conducteur ne peut plus partir : il finit par s'enfuir à pied.",
         "cartes": [(None, "Étape 1", "COINCE-LA", "Contre un obstacle", "voiture", "cyan")]},
        {"id": "i04", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("meet", 37.5, 41.0), ("meet", 42.0, 45.0)],
         "texte": "Pose le sac de butin dedans. Puis, étape clé : fais exploser ta propre voiture. Oui, je sais. Ça fait mal au cœur.",
         "cartes": [(None, "Étape 2", "DÉTRUIS|TA VOITURE", "Après le sac", "alerte", "jaune")]},
        {"id": "i05", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("meet", 45.0, 50.0), ("meet", 50.0, 52.4), ("meet", 55.0, 58.0)],
         "texte": "Demande à Lucia de conduire : sans voiture perso, elle monte dans celle-là. Bascule sur elle, et roule.",
         "cartes": [(None, "Étape 3", "BASCULE|SUR LUCIA", "Et roule", "ok", "vert")]},
        {"id": "i06", "chapitre": "La garder", "pause": 1.0,
         "extraits": [("meet", 59.0, 61.5), ("meet", 62.0, 64.5), ("comet", 57.5, 61.5)],
         "texte": "Pour la garder, file au Pay 'n' Spray le plus proche, et enregistre-la à ton nom. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Pour toujours", "ENREGISTRE-|LA", "Au Pay 'n' Spray", "ok", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "i07", "chapitre": "La voiture de film", "pause": 1.0,
         "extraits": [("jetta", 10.0, 12.0), ("jetta", 15.0, 20.0), ("jetta", 55.0, 57.5)],
         "texte": "Bonus : la Jetta blanche du film, avec nitro. Elle n'apparaît qu'au rassemblement de Vice Beach. Mais là, personne au volant.",
         "cartes": [(None, "Bonus", "LA JETTA|DU FILM", "Seulement à Vice Beach", "voiture", "rose")]},
        {"id": "i08", "chapitre": "La voiture de film", "pause": 1.0,
         "extraits": [("jetta", 25.0, 29.0), ("jetta", 37.5, 42.0), ("jetta", 42.5, 47.0)],
         "texte": "Un explosif pour faire fuir tout le monde. Puis, en pleine fuite avec la police, essaie de monter, et appuie à droite sur la croix, sans basculer : Lucia s'installe.",
         "cartes": [(None, "L'astuce", "DROITE SUR|LA CROIX", "Sans basculer", "alerte", "jaune")]},
        {"id": "i09", "chapitre": "La voiture de film", "pause": 3.5,
         "extraits": [("jetta", 50.0, 54.0), ("jetta", 60.0, 63.0), ("meet", 55.0, 58.0)],
         "texte": "Bascule sur elle au bon moment, et surtout ne sors jamais avant le Pay 'n' Spray. Et toi, tu prends laquelle en premier ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi", "TU PRENDS|LAQUELLE ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_inconduisibles", "titre": "NE VOLE PAS|AVANT ÇA", "segments": ["i01", "i02", "i03", "i04", "i05"],
         "titre_yt": "GTA 6 : ne vole PAS de voiture de rassemblement avant d'avoir vu ça 🏎️ #shorts",
         "description": "Les voitures « inconduisibles » des rassemblements : coince, détruis la tienne, bascule sur Lucia, et garde-la.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1312_inconduisibles"},
    ],
}
