"""TOP 3 (~5 min) : les 3 objets les plus rares de GTA 6 (et comment les avoir). Présenté par VICKY, Sunny en contrepoint.
Disposition grand_gauche. Brief qualité 03/12 : le n°1 montré dès le début, chaque étape = son image.

Sources : diez.gg (pistolet à crochetage « snap gun » : mission du chapitre 3, braquage d'une bijouterie d'Ocean Drive
pour Yasmine, ~30 000 $ + l'objet ; ouvre portes et coffres sans bruit ni alarme ; « 500 000 $ en une heure » = un seul
joueur) ; oll_ms (montre Patek Philippe « à 600 000 $ » : maison au sud du comté, portail, gardes, toit du garage, sans
réveiller les bronzeurs) ; mislead (3 containers d'armes : Starfish Island / chantier + bulldozer ; nord d'Ambrosia,
chemin de terre ; île de Draper Bay à l'ouest de Port Gellhorn, benne à déplacer). Valeurs = celles des joueurs.
"""

T = "extraits/tiktok/0412/"

GUIDE = {
    "titre": "GTA 6 : les 3 objets les plus RARES… tu les as ratés ?!",
    "revue": "✅ image = texte sur 11/11 segments (coffre ouvert, carte Starfish/Ambrosia/Draper Bay, toit + montre Patek, bijouterie) ; webcam du créateur retirée ; crédit 2,5 s ; hook : coffre ouvert dès 0 s ; Vicky présente. Réserve : les containers d'armes sont filmés de nuit, éclaircis mais peu lisibles.",
    "dossier": "videos/guides/0412_rares",
    "disposition": "grand_gauche",
    "miniature": ("99 %|L'ONT RATÉ", "oeil"),
    "miniature_image": ("snap", 30.0),
    "miniature_y": 650,
    "clips": {
        "snap": (T + "diez.gg_7712208038274321703.mp4", 0, 1920, None, "diez.gg"),
        "patek": (T + "oll_ms_7714482925194005782.mp4", 720, 1920, None, "oll_ms"),
        "armes": (T + "mislead_7714474590629530893.mp4", 0, 1480, None, "mislead"),
    },
    "masques": {"snap": [(630, 790)]},
    "eclairer": {"armes": 0.6},
    "sources_noms": ["vidéos TikTok de diez.gg, oll_ms et mislead"],
    "hashtags": "#GTA6 #GTA6Secret",
    "commentaire": "Tu en avais combien sur les 3 ? Et c'est quoi, pour toi, l'objet le plus rare du jeu ? 👇",
    "tags": "GTA 6, GTA 6 objet rare, GTA 6 snap gun, GTA 6 crochetage, GTA 6 montre, GTA 6 Patek Philippe, GTA 6 armes, "
            "GTA 6 container armes, GTA 6 secret, GTA 6 Yasmine, GTA 6 braquage, GTA 6 français, Leonida Live, Vicky, Sunny",
    "description": """Tu as l'impression de passer à côté des meilleurs objets de GTA 6 ? Voici les trois plus rares : un outil qui ouvre tous les coffres sans alarme, une montre à 600 000 $ cachée sur un toit, et trois containers remplis d'armes. Où les trouver, et comment les récupérer, étape par étape.

Les montants viennent des joueurs et peuvent varier. Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "r01", "chapitre": "Intro", "pause": 0.5, "voix": "vicky",
         "extraits": [("snap", 25.1, 28.8), ("snap", 28.8, 33.2)],
         "texte": "Ce coffre, je l'ouvre sans clé, sans explosif, et sans une seule alarme. C'est l'objet le plus rare de GTA 6, et presque personne ne l'a. Voici le top trois, en commençant par le numéro trois.",
         "cartes": [(None, "Top 3", "LES PLUS|RARES", "Et comment les avoir", "oeil", "rose")]},
        {"id": "r02", "chapitre": "N°3 : l'arsenal en container", "pause": 1.2, "voix": "vicky",
         "extraits": [("armes", 8.2, 12.9), ("armes", 22.6, 28.0), ("armes", 28.9, 34.3)],
         "texte": "Numéro trois : un arsenal complet. Va à Starfish Island, au centre de la carte, sur le chantier. Neutralise le garde, monte dans le bulldozer, et dégage l'arrière du container.",
         "cartes": [(None, "N°3", "STARFISH|ISLAND", "Le chantier", "carte", "cyan")]},
        {"id": "r03", "chapitre": "N°3 : l'arsenal en container", "pause": 1.2, "voix": "vicky",
         "extraits": [("armes", 38.4, 45.3), ("armes", 45.3, 52.0)],
         "texte": "Dedans : un pistolet, une mitraillette et un fusil à pompe déjà personnalisés, un sniper, des gilets pare-balles, des explosifs, et même un lance-grenades. Si ce top t'aide, abonne-toi, ça nous motive à continuer.",
         "cartes": [(None, "Dedans", "TOUT|L'ARSENAL", "+ un lance-grenades", "manette", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "r04", "chapitre": "N°3 : l'arsenal en container", "pause": 1.2,
         "extraits": [("armes", 57.8, 65.3), ("armes", 74.6, 81.3)],
         "texte": "Sunny ici : il y en a deux autres. Le deuxième au nord d'Ambrosia, au bout d'un petit chemin de terre : fusil de précision, fusils à pompe, revolver, lance-roquettes. Et un pack de bières. Enfin un container qui me comprend.",
         "cartes": [(None, "Container 2", "NORD|D'AMBROSIA", "Le chemin de terre", "carte", "jaune")]},
        {"id": "r05", "chapitre": "N°3 : l'arsenal en container", "pause": 1.2, "voix": "vicky",
         "extraits": [("armes", 92.3, 96.5), ("armes", 96.9, 102.0), ("armes", 105.0, 112.5)],
         "texte": "Le troisième est sur une île de Draper Bay, à l'ouest de Port Gellhorn. Prends un chariot élévateur, déplace la benne devant le container, et c'est le meilleur des trois : fusils d'assaut, mitraillettes, et encore un lance-roquettes.",
         "cartes": [(None, "Container 3", "DRAPER|BAY", "Déplace la benne", "manette", "cyan")]},
        {"id": "r06", "chapitre": "N°2 : la montre à 600 000 $", "pause": 1.2, "voix": "vicky",
         "extraits": [("patek", 6.2, 11.4), ("patek", 11.4, 14.7)],
         "texte": "Numéro deux : une montre Patek Philippe, estimée à six cent mille dollars par le joueur qui l'a trouvée. Elle est dans une villa gardée, au sud du comté. Passe le portail et neutralise les gardes.",
         "cartes": [(None, "N°2", "600 000 $", "Patek Philippe", "dollar", "jaune")]},
        {"id": "r07", "chapitre": "N°2 : la montre à 600 000 $", "pause": 1.2, "voix": "vicky",
         "extraits": [("patek", 14.7, 18.9), ("patek", 18.9, 24.3)],
         "texte": "Monte sur le garage, puis sur la partie la plus haute du toit. Laisse-toi tomber sans bruit, pour ne pas alerter les gens qui bronzent au bord de la piscine. La montre est là.",
         "cartes": [(None, "Comment", "PAR LE|TOIT", "Sans réveiller les bronzeurs", "oeil", "cyan")]},
        {"id": "r08", "chapitre": "N°2 : la montre à 600 000 $", "pause": 1.2,
         "extraits": [("patek", 18.9, 24.3), ("patek", 21.0, 24.3)],
         "texte": "Six cent mille dollars au poignet, et je ne sais toujours pas lire l'heure sur une aiguille. Vicky, tu m'apprendras ?",
         "cartes": [(None, "Sunny", "JE SAIS|PAS LIRE", "L'heure, pas le reste", "ok", "rose")]},
        {"id": "r09", "chapitre": "N°1 : l'outil qui ouvre tout", "pause": 1.2, "voix": "vicky",
         "extraits": [("snap", 13.4, 16.9), ("snap", 16.9, 20.3), ("snap", 20.3, 25.1)],
         "texte": "Non. Numéro un : le pistolet à crochetage. Il arrive au chapitre trois : tu braques une bijouterie d'Ocean Drive pour Yasmine, tu lui revends les bijoux, et en plus de trente mille dollars, Yasmine te le donne.",
         "cartes": [(None, "N°1", "PISTOLET À|CROCHETAGE", "Chapitre 3, Yasmine", "cadenas", "rouge")]},
        {"id": "r10", "chapitre": "N°1 : l'outil qui ouvre tout", "pause": 1.2, "voix": "vicky",
         "extraits": [("snap", 25.1, 28.8), ("snap", 28.8, 33.2), ("snap", 33.2, 35.6)],
         "texte": "Avec lui, tu ouvres les portes et les coffres en silence, sans clé, sans explosif, sans alerter la police. Le joueur dit avoir gagné cinq cent mille dollars en une heure de braquages. Un seul joueur, donc prudence.",
         "cartes": [(None, "Pourquoi", "AUCUNE|ALARME", "Portes et coffres", "ok", "vert")]},
        {"id": "r11", "chapitre": "N°1 : l'outil qui ouvre tout", "pause": 3.5, "voix": "vicky",
         "extraits": [("snap", 28.8, 33.2), ("armes", 45.3, 52.0)],
         "texte": "Alors, tu en avais combien sur les trois ? Et pour toi, c'est quoi l'objet le plus rare du jeu ? Dis-le en commentaire. Si ce top t'a plu, abonne-toi : ça nous encourage à continuer. Ici Vicky. À Leonida, rien ne me surprend. Enfin, presque.",
         "cartes": [(None, "Question du jour", "TU EN AVAIS|COMBIEN ?", "Sur les 3", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_crochetage", "titre": "L'OBJET LE|PLUS RARE", "segments": ["r01", "r09", "r10"],
         "titre_yt": "GTA 6 : l'objet le plus RARE du jeu (99 % l'ont raté) 🔓 #shorts",
         "description": "Il ouvre tous les coffres sans alarme. Comment l'avoir au chapitre 3."},
        {"nom": "short_montre", "titre": "600 000 $|SUR UN TOIT", "segments": ["r06", "r07", "r08"],
         "titre_yt": "GTA 6 : une montre à 600 000 $ cachée sur un TOIT ⌚ #shorts",
         "description": "Portail, gardes, toit du garage : comment récupérer la Patek Philippe sans bruit."},
    ],
}
