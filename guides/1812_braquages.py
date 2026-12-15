"""18/12 (guide, format flash) : les 3 braquages viraux de la semaine.
1) Le fumier : tracteur + épandeur, on asperge l'entrée de la bijouterie, tout le monde sort (gardes compris), on pille
   sans étoile (viral le 13/12, montré par 1deflay, oll_ms et mislead ; résultat variable selon les sites).
2) Six banques en solo : 1 040 000 $ sans qu'un flic voie son visage (camions devant les portes, toilettes = seule pièce
   sans caméra, changer de tenue au coffre de la voiture) ; un coffre de la Lombank du centre jusqu'à 205 000 $.
3) Le défi du pack de bières : la plus grosse banque braquée avec six bouteilles comme seules armes (diez.gg).

Sources : TikTok 1deflay, oll_ms, mislead (fumier) ; fieldreportgta (six banques, 1 040 000 $) ; diez.gg (coffre de la
banque, pack de bières). Web : playday.one (14/12, « manure spreader robbery »), dexerto (« overpowered poop »).
"""

T = "extraits/tiktok/1812/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : braquer une bijouterie avec du FUMIER ?! (et 1 040 000 $ sans être vu)",
    "revue": "",
    "dossier": "videos/guides/1812_braquages",
    "disposition": "grand",
    "miniature": ("BRAQUAGE|AU FUMIER ?!", "alerte"),
    "miniature_image": ("dfm", 26.0),
    "miniature_y": 650,
    "clips": {
        "dfm": (T + "1deflay_7718984133371809037.mp4", 350, 1560, None, "1deflay"),
        "olm": (T + "oll_ms_7718940509191884054.mp4", 740, 1740, None, "oll_ms"),
        "mis": (T + "mislead_7718941920617123086.mp4", 0, 1920, None, "mislead"),
        "fra": (T + "fieldreportgta_7719549833215806750.mp4", 0, 1920, None, "fieldreportgta"),
        "frb": (T + "fieldreportgta_7718899275618438413.mp4", 0, 1920, None, "fieldreportgta"),
        "dzb": (T + "diez.gg_7718010402587659542.mp4", 0, 1920, None, "diez.gg"),
        "dzk": (T + "diez.gg_7718860898080673046.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"dfm": [(440, 575)], "mis": [(330, 410), (1340, 1480)], "fra": [(300, 820), (1180, 1360)],
                "frb": [(1240, 1420), (1800, 1880)], "dzb": [(640, 770)], "dzk": [(640, 770)]},
    "sources_noms": ["vidéos TikTok de 1deflay, oll_ms, mislead, fieldreportgta et diez.gg",
                     "playday.one et dexerto.com (braquage au fumier, 13-14/12)"],
    "hashtags": "#GTA6 #GTA6Braquage",
    "commentaire": "Tu testes lequel : le fumier, les toilettes de la banque ou le pack de bières ? Team Sunny ou team Vicky ? 💩🏦👇",
    "tags": "GTA 6, GTA 6 braquage, GTA 6 fumier, GTA 6 bijouterie, GTA 6 banque, GTA 6 braquer une banque, "
            "GTA 6 argent, GTA 6 astuce, GTA 6 sans étoile, GTA 6 Lombank, GTA VI, Leonida Live",
    "description": """Tu te fais toujours attraper pendant tes braquages dans GTA 6 ? Les 3 méthodes virales de la semaine : la bijouterie vidée avec un épandeur à fumier (tout le monde sort, même les gardes), les six banques braquées en solo pour 1 040 000 $ sans qu'un seul policier voie ton visage, et le défi de la plus grosse banque braquée avec un pack de bières.

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("olm", 41.0, 44.0), ("dfm", 36.0, 39.0)],
         "texte": "Du fumier devant une bijouterie… et tout le monde sort en courant. Même les gardes. Les trois braquages qui affolent GTA 6 cette semaine.",
         "cartes": [(None, "Viral", "BRAQUAGE|AU FUMIER", "Zéro étoile", "alerte", "rose")]},
        # --- le fumier (Short 1) ---
        {"id": "f01", "chapitre": "1. Le braquage au fumier", "pause": 0.5, "voix": "vicky",
         "extraits": [("olm", 1.0, 4.0), ("dfm", 1.0, 4.5)],
         "texte": "Tu entres, la boutique est déjà vide. Plus de vendeur, plus de garde. Juste toi, et les bijoux.",
         "cartes": [(None, "Résultat", "BOUTIQUE|VIDE", "Gardes compris", "ok", "vert")]},
        {"id": "f02", "chapitre": "1. Le braquage au fumier", "pause": 0.5,
         "extraits": [("dfm", 15.0, 19.0), ("mis", 15.0, 18.5), ("dfm", 20.0, 23.0)],
         "texte": "Comment faire : va à la ferme au nord de Belleville. Prends un tracteur, et recule jusqu'à un épandeur à fumier pour l'accrocher.",
         "cartes": [(None, "Étape 1", "TRACTEUR|+ ÉPANDEUR", "Au nord de Belleville", "voiture", "jaune")]},
        {"id": "f03", "chapitre": "1. Le braquage au fumier", "pause": 0.5, "voix": "vicky",
         "extraits": [("olm", 41.0, 49.0), ("dfm", 25.0, 29.0)],
         "texte": "Gare-toi devant la bijouterie, la sortie de l'épandeur face à la porte. Dans la roue des armes, choisis le jet de fumier… et arrose.",
         "cartes": [(None, "Étape 2", "ARROSE|LA PORTE", "Roue des armes", "alerte", "jaune")]},
        {"id": "f04", "chapitre": "1. Le braquage au fumier", "pause": 1.0,
         "extraits": [("olm", 51.0, 56.0), ("dfm", 45.0, 48.0), ("dfm", 50.0, 54.0)],
         "texte": "Tout le monde fuit. Coupe les caméras, ouvre le coffre, vide les vitrines. Et tu repars en tracteur, sous le nez de la police. Moi, je ne monte pas dans un tracteur avec ces chaussures. Enregistre ce guide.",
         "cartes": [(None, "Étape 3", "VIDE TOUT", "Caméras d'abord", "dollar", "vert")]},
        {"id": "a01", "chapitre": "1. Le braquage au fumier", "pause": 1.0, "voix": "vicky",
         "extraits": [("mis", 44.0, 48.0), ("mis", 55.0, 58.0)],
         "texte": "Variante encore plus bizarre : un cerf posé par terre dans la banque fait fuir tout le monde aussi. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [ABONNE]},
        # --- six banques (Short 2) ---
        {"id": "b01", "chapitre": "2. Six banques, 1 040 000 $", "pause": 0.5,
         "extraits": [("frb", 25.0, 29.0), ("dzb", 50.0, 54.0)],
         "texte": "Un million quarante mille dollars. Six coffres de banque, en solo. Et pas un seul policier n'a vu son visage.",
         "cartes": [(None, "Record", "1 040 000 $", "Six banques en solo", "dollar", "jaune")]},
        {"id": "b02", "chapitre": "2. Six banques, 1 040 000 $", "pause": 0.5, "voix": "vicky",
         "extraits": [("fra", 9.0, 13.0), ("frb", 40.0, 44.0)],
         "texte": "Son astuce numéro un : bloquer les portes de la banque avec des camions. La police ne voit plus rien de l'intérieur.",
         "cartes": [(None, "Astuce 1", "CAMIONS|DEVANT", "Les portes bloquées", "voiture", "cyan")]},
        {"id": "b03", "chapitre": "2. Six banques, 1 040 000 $", "pause": 0.5,
         "extraits": [("fra", 14.0, 18.0), ("frb", 45.0, 49.0)],
         "texte": "Quand l'alarme sonne, cache-toi dans la seule pièce sans caméra… les toilettes. Les flics fouillent la banque, et repartent.",
         "cartes": [(None, "Astuce 2", "LES|TOILETTES", "Zéro caméra", "oeil", "rose")]},
        {"id": "b04", "chapitre": "2. Six banques, 1 040 000 $", "pause": 0.5, "voix": "vicky",
         "extraits": [("fra", 20.0, 24.0), ("dzb", 20.5, 24.5)],
         "texte": "Ensuite, change de tenue au coffre de ta voiture : le jeu te considère incognito. Et un seul coffre de la Lombank du centre paie jusqu'à deux cent cinq mille dollars.",
         "cartes": [(None, "Astuce 3", "CHANGE|DE TENUE", "Jusqu'à 205 000 $", "dollar", "vert")]},
        {"id": "b05", "chapitre": "2. Six banques, 1 040 000 $", "pause": 1.0,
         "extraits": [("dzb", 45.0, 49.0), ("dzb", 55.0, 58.5), ("frb", 50.0, 54.0)],
         "texte": "Moi, je me cacherais aux toilettes même sans braquage. Toi, tu oserais le faire six fois de suite ? Dis-le en commentaire, et enregistre ce guide.",
         "cartes": [(None, "À toi", "6 FOIS|DE SUITE ?", "Dis-le en commentaire", "alerte", "rose")]},
        # --- pack de bières (Short 3) ---
        {"id": "k01", "chapitre": "3. Le défi du pack de bières", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzk", 25.0, 29.0), ("dzk", 75.0, 78.0)],
         "texte": "Le défi le plus absurde de la semaine : braquer la plus grosse banque du jeu avec, pour seule arme… un pack de six bières.",
         "cartes": [(None, "Défi", "6 BIÈRES|1 BANQUE", "Aucune autre arme", "alerte", "jaune")]},
        {"id": "k02", "chapitre": "3. Le défi du pack de bières", "pause": 0.5,
         "extraits": [("dzk", 19.0, 23.0), ("dzk", 30.0, 34.0)],
         "texte": "Par la ruelle derrière la Lombank du centre : porte de droite, masque sur le visage, et une bouteille pour chaque garde. Bonne nuit.",
         "cartes": [(None, "Comment", "UNE BOUTEILLE|PAR GARDE", "Par la ruelle", "alerte", "rouge")]},
        {"id": "k03", "chapitre": "3. Le défi du pack de bières", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzk", 34.5, 38.0), ("dzk", 45.0, 49.0)],
         "texte": "Le code du coffre est dans la pièce de gauche : vingt mille dollars en liquide. Puis il recommence dans la banque d'en face, soixante-quinze mille de plus. Plus de cent mille en cinq minutes.",
         "cartes": [(None, "Butin", "+ 100 000 $", "En 5 minutes", "dollar", "vert")]},
        {"id": "k04", "chapitre": "3. Le défi du pack de bières", "pause": 1.0,
         "extraits": [("dzk", 60.0, 64.0), ("dzk", 95.0, 99.0)],
         "texte": "Et entre les deux, un détour par le carrossier pour repeindre la voiture : plus personne ne la reconnaît. Moi, avec six bières, je ne braque rien du tout : je fais une sieste.",
         "cartes": []},
        {"id": "z01", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("olm", 51.0, 56.0), ("frb", 45.0, 49.0), ("dzk", 25.0, 29.0)],
         "texte": "Alors, le plus fort : le fumier, les toilettes, ou les bières ? Moi c'est le fumier, Vicky dit les toilettes. Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "FUMIER OU|TOILETTES ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_fumier", "titre": "BRAQUAGE|AU FUMIER ?!", "segments": ["f01", "f02", "f03", "f04"],
         "titre_yt": "GTA 6 : braquer une bijouterie avec du FUMIER (zéro étoile) 💩 #shorts",
         "description": "Tracteur + épandeur au nord de Belleville, on arrose la porte, tout le monde sort. Enregistre ce guide. Les 3 braquages viraux dans la vidéo liée.",
         "insta": {"accroche": "Braquer une bijouterie GTA 6 avec du FUMIER 💩", "astuce": "Ferme au nord de Belleville → tracteur + épandeur → arrose la porte (roue des armes) → tout le monde sort, même les gardes → coupe les caméras et vide tout.", "question": "Tu oserais ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6tips #braquage #gaming #jeuxvideo"},
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1812_braquages"},
        {"nom": "short_banques", "titre": "1 040 000 $|SANS ÊTRE VU", "segments": ["b01", "b02", "b03", "b04", "b05"],
         "titre_yt": "GTA 6 : 1 040 000 $ en braquant 6 BANQUES sans être vu (la méthode) 🏦 #shorts",
         "description": "Camions devant les portes, cachette aux toilettes, changement de tenue : la méthode des six banques. Enregistre ce guide.",
         "insta": {"accroche": "1 040 000 $ en braquant 6 banques… sans être vu 🏦", "astuce": "Bloque les portes avec des camions → à l'alarme, cache-toi aux toilettes (zéro caméra) → change de tenue au coffre de ta voiture. Un coffre de la Lombank du centre paie jusqu'à 205 000 $.", "question": "Tu le ferais 6 fois de suite ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6money #braquage #gaming #leonidalive"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1812_braquages"},
        {"nom": "short_bieres", "titre": "6 BIÈRES|1 BANQUE ?!", "segments": ["k01", "k02", "k03", "k04"],
         "titre_yt": "GTA 6 : braquer la plus grosse BANQUE avec un pack de BIÈRES ?! 🍺 #shorts",
         "description": "Une bouteille par garde, le code du coffre dans la pièce de gauche : plus de 100 000 $ en 5 minutes. Les 3 braquages viraux dans la vidéo liée.",
         "insta": {"accroche": "La plus grosse banque de GTA 6 braquée avec… 6 bières 🍺", "astuce": "Ruelle derrière la Lombank du centre → porte de droite, masque → une bouteille par garde → code du coffre dans la pièce de gauche → 20 000 $, puis 75 000 $ dans la banque d'en face.", "question": "Ta pire arme dans GTA 6 ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6funny #braquage #gaming"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1812_braquages"},
    ],
}
