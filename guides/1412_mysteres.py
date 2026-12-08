"""Guide (~2 min 30) : les mystères NON RÉSOLUS de GTA 6. Vicky a peur, Sunny enquête.

Sources : goodspawn_fr (Instagram, reel Df_xpcmNYZ7 de Michelle : îlot sans nom au-dessus de la base aérienne, à gauche de la
marina ; SOS en déchets, « #sendbeer », téléphone près du premier S, vidéo d'un couple sur « leur » île, attaqués par quelque
chose, la vidéo se coupe ; rien d'autre sur l'île) ; promaxpk01 (TikTok : même île dans la baie de Leonida, aucun repère,
téléphone encore chargé, la femme regarde quelque chose dans l'eau, plus rien après) ; mislead (TikTok : de nuit, toit d'un
parking de Washington Beach, un tueur à gages, quelque chose s'envole du toit d'en face, sur ce toit : silhouette à la craie,
fusil de précision unique, vidéo d'un enlèvement par des extraterrestres) ; weissstudiode (TikTok : route de Lumox County la
nuit, brouillard, lumière verte, femme au milieu de la route qui court vers la voiture, le moteur ne démarre plus, des voix).
Croisé avec prodigygamers.com et notebookcheck.net (île SOS : aucune explication officielle).
"""

T = "extraits/tiktok/1412/"
I = "extraits/instagram/1412/"

GUIDE = {
    "titre": "GTA 6 : les mystères que PERSONNE n'a résolus ?!",
    "revue": "Revu image par image : vrais extraits partout (île SOS de 2 créateurs, toit de Washington Beach, route de Lummox), sous-titres et légendes source masqués, passage de carte refait (légende sur 2 lignes). Lèvres OK m01-m11, Vicky a peur, Sunny enquête. Abonnement à ~50 s et en fin, Short SOS 51 s avec un seul appel final et renvoi au guide.",
    "dossier": "videos/guides/1412_mysteres",
    "disposition": "grand",
    "miniature": ("NON|RÉSOLU ?!", "alerte"),
    "miniature_image": ("gs", 5.0),
    "miniature_y": 400,
    "clips": {
        "gs": (I + "ig_Df_xpcmNYZ7.mp4", 240, 1680, None, "goodspawn_fr"),
        "pm": (T + "promaxpk01_7712405515363519758.mp4", 320, 1260, None, "promaxpk01"),
        "al": (T + "mislead_7713723056413265166.mp4", 0, 1450, None, "mislead"),
        "ws": (T + "weissstudiode_7715119842788936999.mp4", 0, 880, None, "weissstudiode"),
    },
    "masques": {"gs": [(1040, 1180)], "pm": [(860, 970)], "al": [(300, 470)]},
    "sources_noms": ["vidéos de goodspawn_fr (Instagram), promaxpk01, mislead et weissstudiode (TikTok)",
                     "prodigygamers.com, notebookcheck.net (île SOS)"],
    "hashtags": "#GTA6 #GTA6Mystere",
    "commentaire": "Ta théorie : requin, alligator ou extraterrestres ? Team Sunny ou team Vicky ? 👽👇",
    "tags": "GTA 6, GTA 6 mystère, GTA 6 mystère non résolu, GTA 6 île SOS, GTA 6 send beer, GTA 6 téléphone, GTA 6 easter egg, "
            "GTA 6 extraterrestre, GTA 6 alien, GTA 6 route hantée, GTA 6 fantôme, GTA 6 secret, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Un SOS écrit dans le sable, un téléphone abandonné et une vidéo qui se coupe au pire moment. Un tueur enlevé par des extraterrestres. Une femme au milieu d'une route dans le brouillard. Les mystères de GTA 6 que personne n'a encore résolus, et où aller voir par toi-même.

Mystères repérés par des joueurs : aucune explication officielle pour l'instant.""",
    "segments": [
        {"id": "m01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("pm", 0.0, 4.5), ("gs", 5.0, 7.0)],
         "texte": "Sur cette petite île de GTA 6, quelqu'un a écrit SOS dans le sable. Et personne ne sait ce qui lui est arrivé.",
         "cartes": [(None, "Mystère", "ÎLE SOS", "Non résolu", "alerte", "rouge")]},
        {"id": "m02", "chapitre": "L'île SOS", "pause": 1.0, "voix": "vicky",
         "extraits": [("gs", 17.5, 22.0), ("pm", 30.0, 34.0)],
         "texte": "Euh… on est vraiment obligées d'y aller ? Parce que juste à côté, c'est écrit « envoyez de la bière ». C'est flippant, et bizarre.",
         "cartes": [(None, "Vicky", "#SEND|BEER", "Juste à côté du SOS", "oeil", "jaune")]},
        {"id": "m03", "chapitre": "L'île SOS", "pause": 1.0,
         "extraits": [("gs", 7.5, 10.0), ("gs", 12.5, 16.5), ("pm", 12.5, 16.0)],
         "texte": "Elle n'a pas de nom sur la carte. Prends un bateau ou un avion, un peu au-dessus de la base aérienne de Mile Zero, à gauche de la marina.",
         "cartes": [(None, "Où ?", "PRÈS DE|MILE ZERO", "Aucun repère", "carte", "cyan")]},
        {"id": "m04", "chapitre": "L'île SOS", "pause": 1.0,
         "extraits": [("gs", 25.0, 29.5), ("gs", 30.0, 32.5), ("pm", 40.0, 43.0)],
         "texte": "Près du premier S, un téléphone. Encore chargé. Et dessus, une vidéo.",
         "cartes": [(None, "L'indice", "UN|TÉLÉPHONE", "Encore chargé", "oeil", "cyan")]},
        {"id": "m05", "chapitre": "L'île SOS", "pause": 1.0, "voix": "vicky",
         "extraits": [("gs", 35.0, 41.0), ("pm", 50.0, 55.0)],
         "texte": "Un couple filme son île privée, ils font la fête… puis elle regarde quelque chose dans l'eau. Et la vidéo s'arrête. Non. Non, non, non.",
         "cartes": [(None, "La vidéo", "ELLE SE|COUPE", "Au pire moment", "alerte", "rouge")]},
        {"id": "m06", "chapitre": "L'île SOS", "pause": 1.0,
         "extraits": [("gs", 57.5, 62.5), ("pm", 60.0, 65.0)],
         "texte": "J'ai fouillé toute l'île : les palmiers, la mangrove. Rien. Ni argent, ni indice. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Enquête", "AUCUN|INDICE", "Pour l'instant", "oeil", "jaune"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "m07", "chapitre": "Les extraterrestres", "pause": 1.0, "voix": "vicky",
         "extraits": [("al", 31.5, 35.0), ("al", 40.5, 44.0), ("al", 63.0, 66.0)],
         "texte": "Et ce n'est pas le seul. De nuit, en haut d'un parking de Washington Beach : un tueur à gages… et quelque chose s'envole du toit d'en face.",
         "cartes": [(None, "Mystère n°2", "LE TOIT|D'EN FACE", "Washington Beach, de nuit", "alerte", "jaune")]},
        {"id": "m08", "chapitre": "Les extraterrestres", "pause": 1.0,
         "extraits": [("al", 94.5, 98.0), ("al", 99.0, 102.5), ("al", 121.5, 126.0)],
         "texte": "Sur ce toit : la silhouette à la craie du tueur, son fusil de précision unique… et une vidéo. Il a été aspiré par un vaisseau.",
         "cartes": [(None, "Enquête", "ENLEVÉ ?!", "Un fusil unique en prime", "alerte", "rose")]},
        {"id": "m09", "chapitre": "La route hantée", "pause": 1.0, "voix": "vicky",
         "extraits": [("ws", 12.5, 17.0), ("ws", 22.5, 27.0), ("ws", 37.5, 40.0)],
         "texte": "Le pire, pour moi : cette route de Lummox County, la nuit. Du brouillard, une lumière verte… et une femme plantée au milieu de la route.",
         "cartes": [(None, "Mystère n°3", "LA ROUTE|HANTÉE", "Lummox County, la nuit", "alerte", "rouge")]},
        {"id": "m10", "chapitre": "La route hantée", "pause": 1.0,
         "extraits": [("ws", 42.5, 48.5), ("ws", 50.0, 53.0)],
         "texte": "Elle court vers ta voiture, et ton moteur ne redémarre plus. Des voix partout. Ce qui arrive ensuite, va le voir toi-même.",
         "cartes": [(None, "Attention", "MOTEUR|BLOQUÉ", "Des voix partout", "alerte", "jaune")]},
        {"id": "m11", "chapitre": "Ta théorie", "pause": 3.5, "voix": "vicky",
         "extraits": [("pm", 2.5, 5.0), ("ws", 45.0, 48.0), ("gs", 74.2, 77.0)],
         "texte": "Alors, sur l'île : un requin, un alligator… ou les extraterrestres ? Team Sunny ou team Vicky ? Dis ta théorie en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Ta théorie", "REQUIN OU|ALIENS ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_sos", "titre": "MYSTÈRE|NON RÉSOLU", "segments": ["m01", "m02", "m03", "m04", "m05"],
         "titre_yt": "GTA 6 : le plus gros mystère NON RÉSOLU (l'île SOS) 🏝️ #shorts",
         "description": "Un SOS dans le sable, un téléphone abandonné, une vidéo qui se coupe. Personne ne sait ce qui s'est passé.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1412_mysteres"},
    ],
}
