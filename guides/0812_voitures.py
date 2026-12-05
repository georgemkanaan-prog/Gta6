"""Guide (~3 min 30) : 4 véhicules GRATUITS que 99 % des joueurs ont ratés. VICKY seule (pilier supercars, « où + comment »).

Sources : 1deflay (Comet S2 = Porsche GT3 RS « hardtop » : gagner « Keep It PG » au circuit de Gellhorn, débloque la
course « Supercars », la voiture sans toit du paddock, monter dessus puis entrer, sans alarme ni traceur, toit rigide avec
flèche gauche + stick haut, Pay'n'Spray) ; 1deflay (Dodge Viper GTS abandonnée à Hamlet, traceur standard ; Mercedes AMG
avec nitro dans un conteneur jaune à Vice Beach) ; mislead (jet privé après les 4 missions « Cellerica » d'Andy, piste au
nord de Belleville). La Mercedes 300 SL « sous les rues » (reel de Michelle) : aucun clip trouvé -> pas montrée.
"""

T = "extraits/tiktok/0812/"

GUIDE = {
    "titre": "GTA 6 : 4 véhicules GRATUITS que 99 % des joueurs ont ratés ?!",
    "revue": "✅ image = texte sur 8/8 segments (Porsche, circuit de Gellhorn, paddock, astuce du toit, Viper abandonnée, conteneur jaune, Mercedes, jet privé et carte) ; sous-titres source coupés, bouton « follow » évité ; crédit 2,5 s ; hook : la Porsche et la Mercedes dès 0 s ; Vicky présente ; lèvres OK 8/8 ; 1 seul appel à l'abonnement dans le Short. Réserve : la Mercedes 300 SL demandée n'a pas de clip (remplacée par la Mercedes AMG du conteneur).",
    "dossier": "videos/guides/0812_voitures",
    "disposition": "grand_gauche",
    "miniature": ("99 % L'ONT|RATÉE", "voiture"),
    "miniature_image": ("porsche", 6.5),
    "miniature_y": 650,
    "clips": {
        "porsche": (T + "1deflay_7715706142168517902.mp4", 600, 1550, None, "1deflay"),
        "caches": (T + "1deflay_7714513445344906509.mp4", 600, 1550, None, "1deflay"),
        "jet": (T + "mislead_7715598214249942285.mp4", 0, 1450, None, "mislead"),
    },
    "sources_noms": ["vidéos TikTok de 1deflay et mislead"],
    "hashtags": "#GTA6 #GTA6Voiture",
    "commentaire": "Lequel tu vas chercher en premier : la Porsche, la Viper, la Mercedes ou le jet ? 👇",
    "tags": "GTA 6, GTA 6 voiture gratuite, GTA 6 Porsche, GTA 6 Comet S2, GTA 6 GT3 RS, GTA 6 Viper, GTA 6 Mercedes AMG, "
            "GTA 6 jet privé, GTA 6 Gellhorn, GTA 6 conteneur, GTA 6 voiture rare, GTA 6 français, Leonida Live, Vicky",
    "description": """Tu veux des véhicules rares sans payer un dollar ? Une Porsche de course unique, une Viper abandonnée, une Mercedes au nitro cachée dans un conteneur et un jet privé t'attendent dans GTA 6. Vicky te montre où, et comment les garder.

Méthodes trouvées par des joueurs. Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "v01", "chapitre": "Intro", "pause": 0.5, "voix": "vicky",
         "extraits": [("porsche", 0.0, 6.0), ("caches", 51.5, 57.0)],
         "texte": "Une Porsche de course unique. Une Mercedes au nitro cachée dans un conteneur. Une Viper abandonnée. Et un jet privé. Quatre véhicules gratuits, que presque tout le monde a ratés.",
         "cartes": [(None, "Gratuit", "4 VÉHICULES|RATÉS", "Porsche, Viper, Mercedes, jet", "voiture", "rouge")]},
        {"id": "v02", "chapitre": "La Porsche de course", "pause": 1.0, "voix": "vicky",
         "extraits": [("porsche", 6.0, 13.2), ("porsche", 16.0, 23.0), ("porsche", 24.0, 31.0)],
         "texte": "La Porsche de course la plus rare du jeu est gratuite. Au circuit de Gellhorn, gagne la course Keep It PG. Ça débloque la course Supercars. Dans son paddock, la voilà, en un seul exemplaire.",
         "cartes": [(None, "Véhicule 1", "LA PORSCHE|UNIQUE", "Circuit de Gellhorn", "voiture", "cyan")]},
        {"id": "v03", "chapitre": "La Porsche de course", "pause": 1.0, "voix": "vicky",
         "extraits": [("porsche", 35.4, 41.0), ("porsche", 42.6, 47.5)],
         "texte": "Elle refuse que tu montes ? Normal. Prends celle sans toit, saute dessus, puis monte. Aucune alarme, aucun traceur. Tu pars tranquille.",
         "cartes": [(None, "L'astuce", "SAUTE|DESSUS", "Puis monte dedans", "ok", "vert")]},
        {"id": "v04", "chapitre": "La Porsche de course", "pause": 1.0, "voix": "vicky",
         "extraits": [("porsche", 49.6, 54.3), ("porsche", 54.3, 58.0), ("porsche", 58.0, 62.7)],
         "texte": "Tu veux le toit ? Garde la flèche gauche et pousse le stick vers le haut : le toit rigide revient. Un passage au Pay'n'Spray, et elle est à toi.",
         "cartes": [(None, "Le toit", "FLÈCHE GAUCHE|+ STICK HAUT", "Puis le Pay'n'Spray", "manette", "jaune")]},
        {"id": "v05", "chapitre": "La Viper et la Mercedes", "pause": 1.0, "voix": "vicky",
         "extraits": [("caches", 2.0, 7.9), ("caches", 14.0, 17.3)],
         "texte": "Véhicule deux : à Hamlet, une Dodge Viper GTS abandonnée. Elle n'a qu'un traceur standard : Pay'n'Spray, puis atelier tuning, et elle devient une bête. Si ça t'aide, abonne-toi : ça nous motive.",
         "cartes": [(None, "Véhicule 2", "LA VIPER|ABANDONNÉE", "À Hamlet", "voiture", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "v06", "chapitre": "La Viper et la Mercedes", "pause": 1.0, "voix": "vicky",
         "extraits": [("caches", 46.0, 51.5), ("caches", 51.5, 57.0)],
         "texte": "Véhicule trois : à Vice Beach, un conteneur jaune. Force-le. Dedans, une Mercedes AMG déjà préparée, avec du nitro.",
         "cartes": [(None, "Véhicule 3", "LE CONTENEUR|JAUNE", "Une Mercedes au nitro", "cadenas", "jaune")]},
        {"id": "v07", "chapitre": "Le jet privé", "pause": 1.0, "voix": "vicky",
         "extraits": [("jet", 6.0, 8.0), ("jet", 8.0, 15.0), ("jet", 28.0, 37.0)],
         "texte": "Et le plus fou : un jet privé. Termine les quatre missions Cellerica d'Andy. Ensuite, au nord de Belleville, une piste t'attend, avec ton jet. Il reste là, pour toujours.",
         "cartes": [(None, "Véhicule 4", "TON JET|PRIVÉ", "Après les missions Cellerica", "carte", "cyan")]},
        {"id": "v08", "chapitre": "Le jet privé", "pause": 3.5, "voix": "vicky",
         "extraits": [("porsche", 54.3, 58.0), ("jet", 34.0, 38.0)],
         "texte": "Alors : la Porsche, la Viper, la Mercedes ou le jet ? Lequel tu vas chercher en premier ? Dis-le en commentaire, et abonne-toi, ça nous encourage. Bisous !",
         "cartes": [(None, "Question du jour", "LEQUEL|D'ABORD ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_porsche", "titre": "LA PORSCHE|UNIQUE", "segments": ["v02", "v03"],
         "titre_yt": "GTA 6 : la Porsche de course UNIQUE est gratuite (l'astuce pour monter) 🏁 #shorts",
         "description": "Circuit de Gellhorn, course Supercars : saute dessus, puis monte.",
         "abonne_voix": "vicky", "abonne": "Abonne-toi. Sinon, Sunny conduit la Porsche. Personne ne veut ça."},
    ],
}
