"""Guide (~2 min 30) : deux braquages sans effort. 1) Les flics vident la planque pour toi (explosif pour faire du bruit,
sans toucher personne : la police arrive, les gangsters fuient, tu pilles tranquille, et tu repars devant les flics).
2) Le fourgon blindé de la Lombank : 118 800 $ en moins de 3 minutes, sans être reconnu. Duo Sunny/Vicky.

Sources : mislead (TikTok : motel La Cascara, venir seul avec des explosifs, grenade de l'autre côté de la rue, la police
arrive, les gangs s'enfuient, 30 000 $ pillés + lance-grenades gratuit ; 2e planque à 42 000 $) ; oll_ms (TikTok : n'importe
quelle planque criminelle, explosif pour faire du bruit sans dégâts, pas de profil criminel, la police monte la garde à la
sortie, plus de 200 000 $ de butin et une supercar au manoir de Vespucci) ; 1deflay (TikTok : fourgon devant la Lombank du
centre, mission « Wait at the Cafe » de Yasmani, masque, caméra au pistolet silencieux, garage, gardes assommés, coffre,
118 800 $, changer de tenue dans le coffre de la voiture, incognito, revendre à Yasmani).
"""

T = "extraits/tiktok/1312/"

GUIDE = {
    "titre": "GTA 6 : ne braque PAS de planque avant d'avoir vu ça ?!",
    "revue": "✅ vrais extraits sur 9/9 segments (police devant la planque, carte La Cascara, explosif, voiture qui attend, pillage du coffre, supercar devant les flics, coffre de la Lombank à 118 800 $, mission de Yasmani, caméra, garage, changement de tenue) ; sous-titre incrusté de oll_ms repéré en b01 → bandeau ajouté sur ses extraits, re-rendu ; filigrane/popup de mislead masqués et sous-titres de 1deflay masqués ; lèvres OK 9/9 ; abonnement b05 (~45 s) + b09 ; 2 min 04. Shorts flics (« ne braque pas ») et fourgon : action dès 0 s, voix de Misha, fin renvoi guide + abonnement + boucle.",
    "dossier": "videos/guides/1312_braquages",
    "disposition": "grand",
    "miniature": ("LES FLICS|BRAQUENT ?!", "alerte"),
    "miniature_image": ("planque", 8.0),
    "miniature_y": 400,
    "clips": {
        "flics": (T + "mislead_7716002593952058637.mp4", 0, 1450, None, "mislead"),
        "planque": (T + "oll_ms_7716295439590395158.mp4", 900, 1700, None, "oll_ms"),
        "fourgon": (T + "1deflay_7716126027776265486.mp4", 360, 1560, None, "1deflay"),
    },
    "masques": {"flics": [(300, 470)], "fourgon": [(470, 600)], "planque": [(900, 1000)]},
    "sources_noms": ["vidéos TikTok de mislead, oll_ms et 1deflay"],
    "hashtags": "#GTA6 #GTA6Braquage",
    "commentaire": "Laisser les flics faire le sale boulot ou braquer le fourgon ? Team Sunny ou team Vicky ? 💰👇",
    "tags": "GTA 6, GTA 6 braquage, GTA 6 argent facile, GTA 6 planque, GTA 6 police, GTA 6 fourgon blindé, GTA 6 Lombank, "
            "GTA 6 Yasmani, GTA 6 118000, GTA 6 astuce argent, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Dans GTA 6, tu peux laisser la police vider une planque entière à ta place, puis tout piller sans tirer une balle. Et si tu préfères l'action : le fourgon de la banque, 118 800 $ en moins de 3 minutes, sans être reconnu. On te montre les deux méthodes, étape par étape.

Méthodes trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "b01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("planque", 7.5, 10.0), ("planque", 57.5, 62.0)],
         "texte": "Dans GTA 6, les flics peuvent braquer à ta place. Tu prends le butin, et tu repars juste devant eux.",
         "cartes": [(None, "Astuce", "LES FLICS|BRAQUENT", "Toi, tu ramasses", "alerte", "rouge")]},
        {"id": "b02", "chapitre": "Les flics à ton service", "pause": 1.0, "voix": "vicky",
         "extraits": [("flics", 10.0, 13.0), ("flics", 30.0, 34.0), ("planque", 22.5, 27.0)],
         "texte": "Va devant une planque criminelle, seul, avec un explosif. Fais-le exploser à côté, juste pour le bruit : ne blesse personne.",
         "cartes": [(None, "Étape 1", "JUSTE DU|BRUIT", "Ne blesse personne", "alerte", "jaune")]},
        {"id": "b03", "chapitre": "Les flics à ton service", "pause": 1.0,
         "extraits": [("flics", 52.0, 58.0), ("flics", 160.0, 166.0), ("planque", 35.0, 39.0)],
         "texte": "Personne ne sait que c'est toi. La police débarque, et les gangsters s'enfuient en courant. Attends tranquillement dans ta voiture.",
         "cartes": [(None, "Étape 2", "ILS|S'ENFUIENT", "Personne ne te soupçonne", "ok", "cyan")]},
        {"id": "b04", "chapitre": "Les flics à ton service", "pause": 1.0, "voix": "vicky",
         "extraits": [("flics", 82.0, 86.0), ("flics", 94.0, 99.0), ("planque", 40.0, 45.0)],
         "texte": "La planque est vide. Pille tout : le coffre, les armes, l'argent. Trente mille dollars dans la première, sans tirer une seule balle.",
         "cartes": [(None, "Le butin", "30 000 $", "Sans tirer une balle", "ok", "vert")]},
        {"id": "b05", "chapitre": "Les flics à ton service", "pause": 1.0,
         "extraits": [("planque", 53.0, 57.0), ("planque", 60.0, 64.0)],
         "texte": "Et en sortant, les flics montent la garde devant la porte. Tu montes dans la supercar, et tu passes devant eux. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "La sortie", "DEVANT|LES FLICS", "Zéro profil criminel", "voiture", "jaune"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "b06", "chapitre": "Le fourgon à 118 800 $", "pause": 1.0, "voix": "vicky",
         "extraits": [("fourgon", 36.0, 39.5), ("fourgon", 39.6, 42.0), ("fourgon", 7.5, 9.5)],
         "texte": "Moi, je préfère l'action. Cent dix-huit mille huit cents dollars en moins de trois minutes : le fourgon de la Lombank, au centre-ville.",
         "cartes": [(None, "Méthode 2", "118 800 $", "En moins de 3 minutes", "alerte", "rose")]},
        {"id": "b07", "chapitre": "Le fourgon à 118 800 $", "pause": 1.0,
         "extraits": [("fourgon", 12.5, 14.5), ("fourgon", 17.5, 22.0), ("fourgon", 25.0, 30.0)],
         "texte": "Il faut d'abord la mission de Yasmani. Ensuite : masque, tu détruis la caméra au pistolet silencieux, tu forces le garage, et tu assommes les gardes.",
         "cartes": [(None, "Le plan", "MASQUE +|SILENCIEUX", "Gardes assommés", "ok", "cyan")]},
        {"id": "b08", "chapitre": "Le fourgon à 118 800 $", "pause": 1.0, "voix": "vicky",
         "extraits": [("fourgon", 42.5, 44.5), ("fourgon", 47.5, 50.0), ("fourgon", 50.5, 52.5)],
         "texte": "L'alarme sonne : cours à ta voiture, enlève le masque, et change de tenue dans le coffre. Te voilà incognito : la police ne sait pas que c'est toi.",
         "cartes": [(None, "La fuite", "INCOGNITO", "Change de tenue", "oeil", "vert")]},
        {"id": "b09", "chapitre": "Le débat", "pause": 3.5,
         "extraits": [("planque", 60.0, 64.0), ("fourgon", 36.0, 39.5), ("fourgon", 57.5, 60.5)],
         "texte": "Alors : laisser les flics faire le sale boulot, ou braquer le fourgon toi-même ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "FLICS OU|FOURGON ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_flics", "titre": "NE BRAQUE PAS|AVANT ÇA", "segments": ["b01", "b02", "b03", "b04"],
         "titre_yt": "GTA 6 : ne braque PAS de planque avant d'avoir vu ça 🚓 #shorts",
         "description": "Un explosif pour le bruit, la police vide la planque, et toi tu pilles tout sans tirer une balle.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1312_braquages"},
        {"nom": "short_fourgon", "titre": "118 800 $|EN 3 MIN ?!", "segments": ["b06", "b07", "b08"],
         "titre_yt": "GTA 6 : 118 800 $ en 3 minutes avec ce fourgon 💰 #shorts",
         "description": "Le fourgon de la Lombank : masque, caméra, gardes, coffre, et tu repars incognito.",
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1312_braquages"},
    ],
}
