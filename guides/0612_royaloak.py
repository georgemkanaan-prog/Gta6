"""Guide (~4 min) : la montre « Royal Oak » (Ashore) à 1,4-2 M$ cachée dans le coffre d'un yacht échoué + 4 des 17 montres
de Jason. Présenté par VICKY, Sunny en contrepoint (pilier MONTRES, « où + comment »). Disposition grand_gauche.

Sources : oll_ms (hélico sur le toit d'une tour de Vice City, île de Belpoint, yacht échoué, entrée par la droite, code au
mur à côté du tableau, coffre 731997, 2 liasses + montre « à 2 M$ ») ; mislead (même coffre, même code 731997 : montre
« Ashore » 1/17 de Jason ; Ambassador platine-diamants à Coconut Cove ; Commodore aux objets trouvés de l'aéroport ;
Octane Orca au bowling Kingpin ; dernière montre sur une pile de containers, chariot télescopique + outil de découpe) ;
guides écrits (la gamme Ashore s'inspire de la Royal Oak). Valeur : 2 M$ (oll_ms) / 1,4 M$ (autres joueurs) -> les deux.
"""

T = "extraits/tiktok/0612/"

GUIDE = {
    "titre": "GTA 6 : une montre à 2 MILLIONS dans un yacht ÉCHOUÉ ?!",
    "revue": "✅ image = texte sur 12/12 segments (coffre + code 731997, hélico sur le toit, île de Belpoint, yacht couché, montres de Jason) ; facecam et sous-titres source coupés ; boucle de fin du clip et bouton « follow » retirés (o01, o12 corrigés) ; crédit 2,5 s ; hook : coffre puis montre au poignet avant 10 s ; Vicky présente. Réserve : intérieurs sombres (coffre, bowling).",
    "dossier": "videos/guides/0612_royaloak",
    "disposition": "grand_gauche",
    "miniature": ("2 MILLIONS|?!", "horloge"),
    "miniature_image": ("roak", 61.8),
    "miniature_y": 650,
    "clips": {
        "roak": (T + "oll_ms_7715080536896736534.mp4", 850, 1920, None, "oll_ms"),
        "montres": (T + "mislead_7714874978511916301.mp4", 0, 1480, None, "mislead"),
    },
    "sources_noms": ["vidéos TikTok de oll_ms et mislead", "guides écrits sur les montres de luxe de GTA 6"],
    "hashtags": "#GTA6 #GTA6Montre",
    "commentaire": "Tu la gardes au poignet ou tu la revends ? Team Sunny ou team Vicky ? ⌚👇",
    "tags": "GTA 6, GTA 6 montre, GTA 6 Royal Oak, GTA 6 Ashore, GTA 6 yacht, GTA 6 coffre, GTA 6 code 731997, GTA 6 Belpoint, "
            "GTA 6 montres Jason, GTA 6 17 montres, GTA 6 Kingpin, GTA 6 argent, GTA 6 français, Leonida Live, Vicky, Sunny",
    "description": """Tu veux la montre la plus chère de GTA 6 sans dépenser un dollar ? Elle dort dans le coffre d'un yacht échoué sur une île. On te montre comment y aller en hélico, comment entrer dans l'épave, où est écrit le code du coffre, et en bonus quatre autres montres de la collection de Jason.

La valeur varie selon les joueurs (de 1,4 à 2 millions de dollars). Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "o01", "chapitre": "Intro", "pause": 0.5, "voix": "vicky",
         "extraits": [("roak", 48.0, 51.0), ("roak", 60.4, 61.9)],
         "texte": "Cette montre vaudrait deux millions de dollars. Un million quatre, selon d'autres joueurs. Dans tous les cas, c'est la plus chère qu'on ait vue dans GTA 6. Elle dort dans le coffre d'un yacht échoué. Je te montre où.",
         "cartes": [(None, "Pilier montres", "1,4 À 2|MILLIONS $", "Dans un yacht échoué", "horloge", "jaune")]},
        {"id": "o02", "chapitre": "Intro", "pause": 0.8,
         "extraits": [("roak", 51.0, 58.0)],
         "texte": "Deux millions au poignet ? Vicky, je la veux. Je dormirai avec, je me doucherai avec. Bon, peut-être pas la douche.",
         "cartes": [(None, "Sunny", "JE LA|VEUX", "Même sous la douche", "ok", "rose")]},
        {"id": "o03", "chapitre": "Le trajet", "pause": 1.0, "voix": "vicky",
         "extraits": [("roak", 15.0, 19.5)],
         "texte": "D'abord, il te faut un hélicoptère. À Vice City, entre dans cette tour, prends l'ascenseur jusqu'au toit, et monte dans l'hélico qui t'attend.",
         "cartes": [(None, "Étape 1", "HÉLICO|SUR LE TOIT", "Une tour de Vice City", "carte", "cyan")]},
        {"id": "o04", "chapitre": "Le trajet", "pause": 1.0, "voix": "vicky",
         "extraits": [("roak", 19.5, 22.4), ("roak", 22.5, 28.4)],
         "texte": "Direction Belpoint, une petite île au large. Sur la plage, un bateau abandonné, couché sur le flanc. Pose-toi doucement à côté. Si ce guide t'aide, abonne-toi : ça nous motive à continuer.",
         "cartes": [(None, "Étape 2", "L'ÎLE DE|BELPOINT", "Le yacht sur la plage", "carte", "jaune"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "o05", "chapitre": "Dans l'épave", "pause": 1.0, "voix": "vicky",
         "extraits": [("roak", 28.5, 33.0), ("roak", 33.0, 37.4)],
         "texte": "Fais le tour par la droite, entre dans l'eau, puis passe par-dessus la porte couchée, et par-dessus le mur. Tout est de travers, c'est normal : le yacht est sur le côté.",
         "cartes": [(None, "Étape 3", "PAR LA|DROITE", "Porte couchée, puis le mur", "oeil", "cyan")]},
        {"id": "o06", "chapitre": "Dans l'épave", "pause": 1.0, "voix": "vicky",
         "extraits": [("roak", 45.0, 48.0), ("roak", 48.0, 51.0)],
         "texte": "Dans la cabine, retourne-toi : le code est écrit sur le mur, à côté du tableau. Sept, trois, un, neuf, neuf, sept. Tape-le sur le coffre.",
         "cartes": [(None, "Le code", "731997", "Écrit à côté du tableau", "cadenas", "vert")]},
        {"id": "o07", "chapitre": "Dans l'épave", "pause": 1.0,
         "extraits": [("roak", 51.0, 58.0), ("montres", 19.5, 24.0)],
         "texte": "Dedans : deux liasses de billets, et la montre. Dans le jeu, c'est une Ashore, la Royal Oak de Leonida. Et un deuxième joueur donne exactement le même code. Donc là, c'est carré.",
         "cartes": [(None, "Confirmé", "MÊME CODE|2 JOUEURS", "La Royal Oak de Leonida", "ok", "vert")]},
        {"id": "o08", "chapitre": "Bonus : la collection de Jason", "pause": 1.0, "voix": "vicky",
         "extraits": [("montres", 24.5, 27.0), ("montres", 27.0, 31.5)],
         "texte": "Et ce n'est que la première. Jason peut en collectionner dix-sept. Par exemple, l'Ambassador en platine et diamants, sur le meuble télé d'une villa de Coconut Cove, à l'étage.",
         "cartes": [(None, "Montre 2/17", "PLATINE|+ DIAMANTS", "Coconut Cove, à l'étage", "horloge", "cyan")]},
        {"id": "o09", "chapitre": "Bonus : la collection de Jason", "pause": 1.0,
         "extraits": [("montres", 124.5, 126.8), ("montres", 127.0, 131.5)],
         "texte": "La plus facile : au bowling Kingpin. Bureau du fond, sur la petite table. Même moi, je l'ai trouvée du premier coup.",
         "cartes": [(None, "La plus facile", "LE BOWLING|KINGPIN", "Le bureau du fond", "ok", "vert")]},
        {"id": "o10", "chapitre": "Bonus : la collection de Jason", "pause": 1.0, "voix": "vicky",
         "extraits": [("montres", 47.0, 49.3), ("montres", 49.5, 56.5)],
         "texte": "La plus dure : à l'aéroport de Vice City. Faufile-toi jusqu'aux objets trouvés, ouvre la salle réservée au personnel, et la Commodore est sur la table.",
         "cartes": [(None, "La plus dure", "L'AÉROPORT", "Objets trouvés, salle du personnel", "alerte", "rouge")]},
        {"id": "o11", "chapitre": "Bonus : la collection de Jason", "pause": 1.0, "voix": "vicky",
         "extraits": [("montres", 137.0, 141.4), ("montres", 142.0, 151.5)],
         "texte": "Et la dernière est perchée en haut d'une pile de containers. Soulève une voiture avec le chariot télescopique, grimpe, et découpe la porte avec l'outil du chapitre trois.",
         "cartes": [(None, "Montre 17/17", "EN HAUT|DES CONTAINERS", "Outil de découpe du chapitre 3", "manette", "jaune")]},
        {"id": "o12", "chapitre": "Bonus : la collection de Jason", "pause": 3.5,
         "extraits": [("roak", 51.0, 58.0)],
         "texte": "Alors, la montre à deux millions : tu la gardes au poignet comme moi, ou tu la revends comme Vicky le ferait ? Team Sunny ou team Vicky, dis-le en commentaire. Et abonne-toi si ça t'a aidé, ça nous encourage à continuer. Bisous !",
         "cartes": [(None, "À toi de voter", "GARDER OU|REVENDRE ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_royaloak", "titre": "2 MILLIONS|DANS UN YACHT", "segments": ["o01", "o04", "o06", "o02"],
         "titre_yt": "GTA 6 : une montre à 2 MILLIONS cachée dans un yacht échoué ⌚ #shorts",
         "description": "Hélico, île de Belpoint, code 731997 : comment récupérer la Royal Oak de Leonida."},
    ],
}
