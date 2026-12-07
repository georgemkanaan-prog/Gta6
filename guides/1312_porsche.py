"""Guide débat (~2 min 30) : la Porsche de course UNIQUE cachée sur un circuit (Sunny) contre la Mercedes AMG cachée dans un
conteneur (Vicky).

Sources : 1deflay (TikTok : Comet S2 = Porsche GT3 RS en version piste, livrée introuvable en magasin, circuit de Gellhorn,
course « Keep It PG » qui débloque « Supercars », impossible d'y monter ni de l'enregistrer, prendre celle sans toit, sauter
dessus puis monter, pas d'alarme ni de traceur, toit rigide en maintenant gauche sur la croix, Pay 'n' Spray) ; weissstudiode
(TikTok : Benefactor Schafter S-Line « meilleure AMG », vitres et feux teintés impossibles à refaire, maniement, dans un
conteneur jaune à côté d'un terrain de football, catégorie street racer).
"""

T = "extraits/tiktok/1312/"

GUIDE = {
    "titre": "GTA 6 : la Porsche de course UNIQUE cachée sur un circuit ?!",
    "revue": "✅ vrais extraits sur 9/9 segments (Porsche sur le circuit, cartes de Gellhorn, parc Supercars, saut sur la voiture, toit rigide, Pay 'n' Spray, conteneur jaune, Schafter S-Line, garage) ; sous-titres incrustés de 1deflay masqués, webcam et sous-titres de weissstudiode coupés (cadrage) ; lèvres OK 9/9 ; abonnement d06 (~45 s) + d09 ; 2 min 02. Shorts Porsche et AMG : voiture dès 0 s, fin renvoi guide + abonnement + boucle.",
    "dossier": "videos/guides/1312_porsche",
    "disposition": "grand",
    "miniature": ("PORSCHE|UNIQUE ?!", "alerte"),
    "miniature_image": ("porsche", 57.5),
    "miniature_y": 400,
    "clips": {
        "porsche": (T + "1deflay_7715706142168517902.mp4", 360, 1560, None, "1deflay"),
        "amg": (T + "weissstudiode_7716118579137023265.mp4", 0, 900, None, "weissstudiode"),
    },
    "masques": {"porsche": [(470, 600)]},
    "sources_noms": ["vidéos TikTok de 1deflay et weissstudiode"],
    "hashtags": "#GTA6 #GTA6Voitures",
    "commentaire": "Porsche de course ou Mercedes AMG ? Team Sunny ou team Vicky ? 🏁👇",
    "tags": "GTA 6, GTA 6 Porsche, GTA 6 GT3 RS, GTA 6 Comet S2, GTA 6 Gellhorn, GTA 6 Mercedes AMG, GTA 6 Schafter, "
            "GTA 6 voiture rare, GTA 6 voiture unique, GTA 6 conteneur, GTA 6 meilleure voiture, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Une Porsche de course en exemplaire unique, garée sur un circuit, que le jeu t'empêche de prendre… sauf avec cette astuce. Face à elle, une Mercedes AMG au tuning impossible à refaire, cachée dans un conteneur. Sunny et Vicky ne sont pas d'accord : à toi de trancher.

Astuces trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "d01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("porsche", 10.0, 16.0), ("porsche", 0.5, 3.5)],
         "texte": "Cette Porsche de course existe en un seul exemplaire. Préparée pour la piste, une livrée qu'aucun magasin ne vend. Et elle est gratuite.",
         "cartes": [(None, "Exemplaire unique", "PORSCHE|DE COURSE", "Gratuite", "voiture", "rouge")]},
        {"id": "d02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("amg", 72.0, 77.0), ("amg", 54.0, 57.0)],
         "texte": "Moi, je préfère la Mercedes AMG cachée dans un conteneur. Elle aussi est introuvable ailleurs.",
         "cartes": [(None, "Vicky", "AMG DANS UN|CONTENEUR", "Le vrai trésor", "alerte", "rose")]},
        {"id": "d03", "chapitre": "La Porsche", "pause": 1.0,
         "extraits": [("porsche", 17.5, 20.0), ("porsche", 20.0, 24.5), ("porsche", 25.0, 29.0)],
         "texte": "Va au circuit de Gellhorn, et gagne la course Keep It PG. Ça débloque la course Supercars. Et dans l'espace Supercars, elle t'attend.",
         "cartes": [(None, "Où ?", "CIRCUIT DE|GELLHORN", "Course Keep It PG", "carte", "jaune")]},
        {"id": "d04", "chapitre": "La Porsche", "pause": 1.0, "voix": "vicky",
         "extraits": [("porsche", 30.0, 35.0), ("porsche", 35.0, 37.0)],
         "texte": "Sauf que le jeu t'empêche de monter dedans. Et impossible de l'enregistrer avec l'appli.",
         "cartes": [(None, "Le piège", "VERROUILLÉE", "Impossible d'y monter", "alerte", "rouge")]},
        {"id": "d05", "chapitre": "La Porsche", "pause": 1.0,
         "extraits": [("porsche", 37.5, 42.0), ("porsche", 42.0, 46.0), ("porsche", 46.0, 49.0)],
         "texte": "L'astuce : prends celle sans toit. Saute dessus, puis monte : ça marche. Pas d'alarme, aucun traceur. Tu pars tranquille.",
         "cartes": [(None, "L'astuce", "SAUTE|DESSUS", "Puis monte", "ok", "vert")]},
        {"id": "d06", "chapitre": "La Porsche", "pause": 1.0, "voix": "vicky",
         "extraits": [("porsche", 50.0, 52.5), ("porsche", 52.5, 56.5), ("porsche", 57.5, 61.5)],
         "texte": "Maintiens gauche sur la croix, et un toit rigide apparaît. Puis Pay 'n' Spray pour l'enregistrer. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Bonus", "TOIT|RIGIDE", "Gauche sur la croix", "ok", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "d07", "chapitre": "La Mercedes AMG", "pause": 1.0, "voix": "vicky",
         "extraits": [("amg", 66.0, 68.5), ("amg", 69.0, 72.0), ("amg", 72.0, 78.0)],
         "texte": "Pour la trouver, va au terrain de football indiqué sur la carte : juste à côté, un conteneur jaune. Force-le…",
         "cartes": [(None, "Où ?", "CONTENEUR|JAUNE", "À côté du terrain", "carte", "jaune")]},
        {"id": "d08", "chapitre": "La Mercedes AMG", "pause": 1.0, "voix": "vicky",
         "extraits": [("amg", 78.0, 84.0), ("amg", 36.0, 40.0), ("amg", 42.0, 45.0)],
         "texte": "Et voilà la Schafter S-Line. Vitres et feux teintés : un tuning que tu ne peux même pas refaire au garage. Et une tenue de route parfaite.",
         "cartes": [(None, "Tuning secret", "VITRES|TEINTÉES", "Impossible à refaire", "oeil", "cyan")]},
        {"id": "d09", "chapitre": "Le débat", "pause": 3.5,
         "extraits": [("porsche", 10.0, 14.0), ("amg", 57.0, 63.0)],
         "texte": "Une Porsche de course unique, contre une Mercedes dans un conteneur. Franchement, il n'y a pas match. Alors : team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "PORSCHE|OU AMG ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_porsche", "titre": "PORSCHE UNIQUE|SUR UN CIRCUIT", "segments": ["d01", "d03", "d04", "d05"],
         "titre_yt": "GTA 6 : la Porsche de course UNIQUE cachée sur un circuit 🏁 #shorts",
         "description": "Un seul exemplaire, le jeu t'empêche de monter… sauf avec cette astuce.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1312_porsche"},
        {"nom": "short_amg", "titre": "AMG DANS UN|CONTENEUR ?!", "segments": ["d02", "d07", "d08"],
         "titre_yt": "GTA 6 : une Mercedes AMG cachée dans un CONTENEUR 📦 #shorts",
         "description": "La Schafter S-Line au tuning impossible à refaire, enfermée dans un conteneur jaune.",
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1312_porsche"},
    ],
}
