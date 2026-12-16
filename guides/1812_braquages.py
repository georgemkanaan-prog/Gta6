"""18/12 (guide, format flash) : les 3 braquages viraux de la semaine.
1) Le fumier : tracteur + épandeur, on asperge l'entrée de la bijouterie, tout le monde sort (gardes compris), on pille
   sans étoile (viral le 13/12, montré par 1deflay, oll_ms et mislead ; résultat variable selon les sites).
2) Six banques en solo : 1 040 000 $ sans qu'un flic voie son visage (camions devant les portes, toilettes = seule pièce
   sans caméra, changer de tenue au coffre de la voiture) ; un coffre de la Lombank du centre jusqu'à 205 000 $.
3) Bonus : amener le tracteur en ville en taxi (Lucia en taxi, Jason « suis-moi », passer le trajet) (weissstudiode).
(Le défi du pack de bières est écarté : même trajet Lombank/Fleeca que le guide du 15/12.)

Sources : TikTok 1deflay, oll_ms, mislead (fumier) ; fieldreportgta (six banques, 1 040 000 $) ; weissstudiode (taxi) ; diez.gg (images du coffre). Web : playday.one (14/12, « manure spreader robbery »), dexerto (« overpowered poop »).
"""

T = "extraits/tiktok/1812/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : braquer une bijouterie avec du FUMIER ?! (et 1 040 000 $ sans être vu)",
    "revue": "14 planches + 2 fins de Shorts relues : vrais extraits sur chaque réplique (Roval au fumier, tracteur, banques, camions, toilettes, taxi), lèvres OK 14/14, voix de Sunny 100 % Misha (min 0,94). Corrigé : légende « WITH MANURE » (recadrage), plans trop sombres en b02/b03, gros montants incrustés par le créateur en b03 (extrait raccourci).",
    "dossier": "videos/guides/1812_braquages",
    "disposition": "grand",
    "miniature": ("BRAQUAGE|AU FUMIER ?!", "alerte"),
    "miniature_image": ("dfm", 26.0),
    "miniature_y": 650,
    "clips": {
        "dfm": (T + "1deflay_7718984133371809037.mp4", 350, 1560, None, "1deflay"),
        "olm": (T + "oll_ms_7718940509191884054.mp4", 790, 1740, None, "oll_ms"),
        "mis": (T + "mislead_7718941920617123086.mp4", 0, 1920, None, "mislead"),
        "fra": (T + "fieldreportgta_7719549833215806750.mp4", 0, 1920, None, "fieldreportgta"),
        "frb": (T + "fieldreportgta_7718899275618438413.mp4", 0, 1920, None, "fieldreportgta"),
        "dzb": (T + "diez.gg_7718010402587659542.mp4", 0, 1920, None, "diez.gg"),
        "wei": ("extraits/tiktok/1912/weissstudiode_7719065862950440231.mp4", 0, 880, None, "weissstudiode"),
    },
    "masques": {"dfm": [(440, 575)], "mis": [(330, 410), (1340, 1480)], "fra": [(300, 820), (1180, 1360)],
                "frb": [(1240, 1420), (1800, 1880)], "dzb": [(640, 770)]},
    "sources_noms": ["vidéos TikTok de 1deflay, oll_ms, mislead, fieldreportgta, weissstudiode et diez.gg",
                     "playday.one et dexerto.com (braquage au fumier, 13-14/12)"],
    "hashtags": "#GTA6 #GTA6Braquage",
    "commentaire": "Tu testes lequel : le fumier, les toilettes de la banque ou le cerf ? Team Sunny ou team Vicky ? 💩🏦👇",
    "tags": "GTA 6, GTA 6 braquage, GTA 6 fumier, GTA 6 bijouterie, GTA 6 banque, GTA 6 braquer une banque, "
            "GTA 6 argent, GTA 6 astuce, GTA 6 sans étoile, GTA 6 Lombank, GTA 6 tracteur, GTA VI, Leonida Live",
    "description": """Tu te fais toujours attraper pendant tes braquages dans GTA 6 ? Les 3 méthodes virales de la semaine : la bijouterie vidée avec un épandeur à fumier (tout le monde sort, même les gardes), les six banques braquées en solo pour 1 040 000 $ sans qu'un seul policier voie ton visage, et l'astuce pour amener le tracteur en ville en un clin d'œil.

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("olm", 41.0, 44.0), ("dfm", 36.0, 39.0)],
         "texte": "Du fumier devant une bijouterie… et tout le monde sort en courant. Même les gardes. Les trois braquages qui affolent GTA 6 cette semaine.",
         "cartes": [(None, "Viral", "BRAQUAGE|AU FUMIER", "Zéro étoile", "alerte", "rose")]},
        # --- le fumier (Short 1) ---
        {"id": "f01", "chapitre": "1. Le braquage au fumier", "pause": 0.5, "voix": "vicky",
         "extraits": [("dfm", 37.5, 41.0), ("dfm", 1.0, 4.5)],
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
         "extraits": [("dfm", 41.5, 45.0), ("dfm", 45.0, 48.0), ("dfm", 50.0, 54.0)],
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
         "extraits": [("frb", 40.0, 42.5), ("dzb", 25.0, 29.0)],
         "texte": "Son astuce numéro un : bloquer les portes de la banque avec des camions. La police ne voit plus rien de l'intérieur.",
         "cartes": [(None, "Astuce 1", "CAMIONS|DEVANT", "Les portes bloquées", "voiture", "cyan")]},
        {"id": "b03", "chapitre": "2. Six banques, 1 040 000 $", "pause": 0.5,
         "extraits": [("frb", 45.0, 46.3), ("frb", 34.5, 39.0)],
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
        # --- bonus : le tracteur en taxi ---
        {"id": "t01", "chapitre": "3. Bonus : le tracteur en taxi", "pause": 0.5, "voix": "vicky",
         "extraits": [("wei", 15.5, 19.5), ("wei", 40.5, 44.5)],
         "texte": "Le problème du fumier : traverser la ville en tracteur, c'est long. L'astuce : laisse Jason au tracteur, passe sur Lucia, et appelle un taxi vers la bijouterie.",
         "cartes": [(None, "Astuce", "LE TRACTEUR|EN TAXI", "Jason te suit", "horloge", "cyan")]},
        {"id": "t02", "chapitre": "3. Bonus : le tracteur en taxi", "pause": 1.0,
         "extraits": [("wei", 46.0, 50.0), ("wei", 51.0, 55.0), ("wei", 61.0, 65.0)],
         "texte": "Dans le taxi, dis à Jason de te suivre, et passe le trajet. Le tracteur et l'épandeur arrivent avec toi, garés devant la boutique. Moi, j'aurais pris le taxi sans le fumier.",
         "cartes": []},
        {"id": "z01", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("dfm", 37.5, 41.0), ("frb", 45.0, 49.0), ("mis", 55.0, 58.0)],
         "texte": "Alors, le plus fort : le fumier, les toilettes, ou le cerf ? Moi c'est le fumier, Vicky dit les toilettes. Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "FUMIER OU|TOILETTES ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_fumier", "titre": "BRAQUAGE|AU FUMIER ?!", "segments": ["f01", "f02", "f03", "f04"],
         "titre_yt": "GTA 6 : ne braque PAS de bijouterie avant d'avoir vu ça (le FUMIER) 💩 #shorts",
         "description": "Tracteur + épandeur au nord de Belleville, on arrose la porte, tout le monde sort. Enregistre ce guide. Les 3 braquages viraux dans la vidéo liée.",
         "insta": {"accroche": "Braquer une bijouterie GTA 6 avec du FUMIER 💩", "astuce": "Ferme au nord de Belleville → tracteur + épandeur → arrose la porte (roue des armes) → tout le monde sort, même les gardes → coupe les caméras et vide tout.", "question": "Tu oserais ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6tips #braquage #gaming #jeuxvideo"},
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1812_braquages"},
        {"nom": "short_banques", "titre": "1 040 000 $|SANS ÊTRE VU", "segments": ["b01", "b02", "b03", "b04", "b05"],
         "titre_yt": "GTA 6 : ne braque PAS de banque avant d'avoir vu ça (1 040 000 $) 🏦 #shorts",
         "description": "Camions devant les portes, cachette aux toilettes, changement de tenue : la méthode des six banques. Enregistre ce guide.",
         "insta": {"accroche": "1 040 000 $ en braquant 6 banques… sans être vu 🏦", "astuce": "Bloque les portes avec des camions → à l'alarme, cache-toi aux toilettes (zéro caméra) → change de tenue au coffre de ta voiture. Un coffre de la Lombank du centre paie jusqu'à 205 000 $.", "question": "Tu le ferais 6 fois de suite ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6money #braquage #gaming #leonidalive"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1812_braquages"},
    ],
}
