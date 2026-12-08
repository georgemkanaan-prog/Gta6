"""Guide (~2 min 30) : les trésors flottants de GTA 6. Le bateau en OR gratuit (reel de Michelle DgdGUvpTdlE), le yacht
échoué qui cache une montre à 2 millions de dollars, et les ponts levants qui s'ouvrent pour les bateaux. Duo Sunny/Vicky.

Sources : zouna.gta (Instagram, reel DgdGUvpTdlE : bateau en or sur sa remorque dans un hangar des docks, Forbes Marine sur la
carte, petite porte, ouvriers hostiles, grandes portes à l'arrière, pick-up, reculer pour accrocher, mettre à l'eau) ;
oll_ms (TikTok : yacht échoué sur l'île de Bell Point, hélicoptère depuis un toit de Vice City, passage par la droite, coffre,
code 731997 sur le mur près du tableau, billets + montre AP Royal Oak à 2 000 000 $) ; mrsprunkgta (TikTok : pont levant qui
s'ouvre pour un voilier puis un yacht, les voitures et la police attendent). Croisé avec insider-gaming.com, gtabase.com,
gta6.house (Calder Ambergris Torlan, défi « Blinged Up » : on peut le scanner avec l'appli, mais pas l'enregistrer).
"""

T = "extraits/tiktok/1412/"
I = "extraits/instagram/1412/"

GUIDE = {
    "titre": "GTA 6 : un BATEAU EN OR caché… et il est à toi ?!",
    "revue": "Revu image par image : vrais extraits partout (hangar Forbes Marine, ponts levants, yacht de Bell Point). Extrait du bateau en or recadré pour sortir sous-titres et badge, textes du créateur sur la carte et le pick-up masqués, fin du Short refaite. Lèvres OK b01-b10, Sunny et Vicky. Abonnement à ~40 s et en fin, Shorts 53 s et 42 s avec un seul appel final et renvoi au guide.",
    "dossier": "videos/guides/1412_bateaux",
    "disposition": "grand",
    "miniature": ("BATEAU|EN OR ?!", "alerte"),
    "miniature_image": ("or", 22.5),
    "miniature_y": 350,
    "clips": {
        "or": (I + "ig_DgdGUvpTdlE.mp4", 290, 1110, None, "zouna.gta"),
        "yacht": (T + "oll_ms_7715080536896736534.mp4", 980, 1720, None, "oll_ms"),
        "pont": (T + "mrsprunkgta_7709882979438333198.mp4", 0, 1260, None, "mrsprunkgta"),
    },
    "masques": {"or": [(600, 710)]},
    "sources_noms": ["vidéos de zouna.gta (Instagram), oll_ms et mrsprunkgta (TikTok)",
                     "insider-gaming.com, gtabase.com, gta6.house (bateau en or)"],
    "hashtags": "#GTA6 #GTA6Bateau",
    "commentaire": "Le bateau en or ou la montre à 2 millions ? Team Sunny ou team Vicky ? 🚤👇",
    "tags": "GTA 6, GTA 6 bateau en or, GTA 6 bateau gratuit, GTA 6 Forbes Marine, GTA 6 Torlan, GTA 6 Blinged Up, GTA 6 yacht, "
            "GTA 6 montre Royal Oak, GTA 6 code coffre, GTA 6 Bell Point, GTA 6 pont levant, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Un bateau à la coque dorée dort dans un hangar des docks de GTA 6, et tu peux repartir avec. On te montre où il est, comment le sortir avec le pick-up, puis le yacht échoué qui cache une montre à 2 millions de dollars, avec le code du coffre.

Astuces trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "b01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("or", 19.5, 22.0), ("or", 22.0, 23.5)],
         "texte": "Un bateau en or, caché dans GTA 6. Et tu peux repartir avec, gratuitement.",
         "cartes": [(None, "Gratuit", "BATEAU|EN OR", "Il est à toi", "voiture", "jaune")]},
        {"id": "b02", "chapitre": "Le bateau en or", "pause": 1.0, "voix": "vicky",
         "extraits": [("or", 4.2, 6.0), ("or", 6.0, 7.0), ("or", 4.2, 5.5)],
         "texte": "Il dort sur sa remorque, dans le hangar Forbes Marine, sur les docks. Aucun repère sur la carte : cherche le nom sur le bâtiment.",
         "cartes": [(None, "Où ?", "FORBES|MARINE", "Un hangar des docks", "carte", "cyan")]},
        {"id": "b03", "chapitre": "Le bateau en or", "pause": 1.0,
         "extraits": [("or", 7.0, 10.5), ("or", 5.0, 6.0)],
         "texte": "Entre par la petite porte, et fais vite : les ouvriers n'aiment pas du tout les visiteurs.",
         "cartes": [(None, "Étape 1", "FAIS|VITE", "Ouvriers hostiles", "alerte", "rouge")]},
        {"id": "b04", "chapitre": "Le bateau en or", "pause": 1.0, "voix": "vicky",
         "extraits": [("or", 10.5, 13.5), ("or", 14.0, 16.0)],
         "texte": "Derrière, ouvre les grandes portes : un pick-up t'attend. Recule dessus pour accrocher la remorque.",
         "cartes": [(None, "Étape 2", "LE|PICK-UP", "Accroche la remorque", "voiture", "cyan")]},
        {"id": "b05", "chapitre": "Le bateau en or", "pause": 1.0,
         "extraits": [("or", 16.0, 17.4), ("or", 19.2, 21.0), ("or", 22.0, 23.5)],
         "texte": "Sors-le, recule jusqu'à l'eau, et monte à bord. Coque dorée, pont en bois. Par contre, impossible de l'enregistrer : ne le perds pas.",
         "cartes": [(None, "Attention", "PAS|D'ENREGISTREMENT", "Ne le perds pas", "alerte", "jaune")]},
        {"id": "b06", "chapitre": "Les ponts levants", "pause": 1.0, "voix": "vicky",
         "extraits": [("pont", 0.0, 3.5), ("pont", 7.0, 9.0), ("pont", 12.5, 15.0)],
         "texte": "Et en bateau, regarde : les ponts levants s'ouvrent vraiment pour te laisser passer. Les voitures attendent, même la police. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Détail fou", "LE PONT|S'OUVRE", "Même la police attend", "oeil", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "b07", "chapitre": "Le yacht échoué", "pause": 1.0,
         "extraits": [("yacht", 22.0, 26.0), ("yacht", 26.0, 28.0), ("yacht", 28.0, 32.0)],
         "texte": "Autre trésor flottant : un yacht échoué sur l'île de Bell Point. Prends un hélico, et pose-toi sur la plage.",
         "cartes": [(None, "Où ?", "BELL POINT", "En hélico", "carte", "jaune")]},
        {"id": "b08", "chapitre": "Le yacht échoué", "pause": 1.0, "voix": "vicky",
         "extraits": [("yacht", 32.0, 36.0), ("yacht", 38.0, 41.0), ("yacht", 44.0, 48.0)],
         "texte": "Entre par le côté droit, enjambe la porte couchée, et trouve le coffre. Le code est sur le mur, à côté du tableau : 7 3 1 9 9 7.",
         "cartes": [(None, "Le code", "731997", "Sur le mur, près du tableau", "ok", "vert")]},
        {"id": "b09", "chapitre": "Le yacht échoué", "pause": 1.0,
         "extraits": [("yacht", 50.0, 52.0), ("yacht", 52.0, 56.0), ("yacht", 60.0, 61.8)],
         "texte": "Dedans : des liasses de billets, et une montre Royal Oak à deux millions de dollars. La plus rare du jeu. Et elle, tu la gardes pour toujours.",
         "cartes": [(None, "Le trésor", "2 000 000 $", "Montre Royal Oak", "alerte", "rose")]},
        {"id": "b10", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("or", 19.5, 22.0), ("yacht", 60.0, 61.8), ("pont", 20.0, 23.0)],
         "texte": "Alors : le bateau en or, ou la montre à deux millions ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "BATEAU OU|MONTRE ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_or", "titre": "UN BATEAU EN OR|GRATUIT ?!", "segments": ["b01", "b02", "b03", "b04", "b05"],
         "titre_yt": "GTA 6 : un bateau en OR gratuit (et il est à toi) 🚤 #shorts",
         "description": "Le hangar Forbes Marine, la petite porte, le pick-up derrière : sors le bateau doré et prends le large.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1412_bateaux"},
        {"nom": "short_yacht", "titre": "MONTRE À 2 M$|DANS UN YACHT", "segments": ["b07", "b08", "b09"],
         "titre_yt": "GTA 6 : une montre à 2 000 000 $ dans un YACHT échoué ⌚ #shorts",
         "description": "Le yacht échoué de Bell Point, le code du coffre, et la montre la plus rare du jeu.",
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1412_bateaux"},
    ],
}
