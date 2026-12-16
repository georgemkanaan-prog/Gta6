"""18/12 (guide, format flash) : 4 voitures à voler (et garder) cette semaine.
1) La Zorusso chrome unique de Giorgio (Sky Garage) : ascenseur -> héliport -> parachute -> étage 17 (piste de course),
   entrée par le balcon -> le clonage de clé marche ; enregistrement 87 000 $ ; Euroform : vitesse 8 -> 9,5 (diez.gg,
   1deflay : peinture holographique impossible à refaire).
2) La Stallion 1968 blindée (vitres + pneus pare-balles, nitro), à gauche d'Ambrosia, garage code 120113, aucun traceur,
   enregistrement 10 650 $ (fiche à l'écran) ; éviter le kit « Pro Build » (1deflay).
3) L'hypercar blindée de Peacock Estate : Gunrunner Camacho avec treuil, Lucia, voiturette de golf ; le treuil évite le
   cloneur de clé ; traceur avancé -> Lucia conduit jusqu'au carrossier (oll_ms).
4) La plus rapide : Fathom FR36 garée devant un repaire de gang, sans alarme ni traceur ; Stockyard Speed Shop, kit
   « Hot Rod Build Elite » 20 500 $ (prix à l'écran) : vitesse 5,4 -> 9,9 (diez.gg).

Sources : TikTok diez.gg, 1deflay, oll_ms.
"""

T = "extraits/tiktok/1812/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : la voiture UNIQUE de Giorgio (et 3 autres à garder gratuitement)",
    "revue": "17 planches + 4 fins de Shorts relues : vrais extraits sur chaque réplique (Zorusso chromée de Giorgio, héliport et piste du 17e, Stallion, Camacho à treuil, Fathom), aucun texte de source visible, lèvres OK 17/17, voix de Sunny 100 % Misha (min 0,96). Corrigé : lèvres hors parole en z2 (réplique reformulée), webcam du créateur et carte en z4, cartes en r1 et h2.",
    "dossier": "videos/guides/1812_voitures",
    "disposition": "grand",
    "miniature": ("LA SEULE|DU JEU", "voiture"),
    "miniature_image": ("dzz", 1.0),
    "miniature_y": 650,
    "clips": {
        "dzz": (T + "diez.gg_7718746362774310166.mp4", 0, 1920, None, "diez.gg"),
        "dfz": (T + "1deflay_7718781215171546381.mp4", 350, 1560, None, "1deflay"),
        "dfs": (T + "1deflay_7718242634468232461.mp4", 360, 1560, None, "1deflay"),
        "olh": (T + "oll_ms_7717116796431600918.mp4", 700, 1720, None, "oll_ms"),
        "dzr": (T + "diez.gg_7719610170342477078.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"dzz": [(640, 770)], "dfz": [(440, 575)], "dfs": [(440, 575)], "dzr": [(640, 770)]},
    "sources_noms": ["vidéos TikTok de diez.gg, 1deflay et oll_ms"],
    "hashtags": "#GTA6 #GTA6Voitures",
    "commentaire": "Tu gardes laquelle : la Zorusso unique, la Stallion blindée, l'hypercar ou la 9,9 ? Team Sunny ou team Vicky ? 🏎️👇",
    "tags": "GTA 6, GTA 6 voiture, GTA 6 voiture rare, GTA 6 Zorusso, GTA 6 Giorgio, GTA 6 voiture blindée, GTA 6 Stallion, "
            "GTA 6 hypercar, GTA 6 voiture la plus rapide, GTA 6 Fathom, GTA 6 enregistrer voiture, GTA VI, Leonida Live",
    "description": """Quatre voitures à voler et à garder dans GTA 6 : la Zorusso chrome unique de Giorgio (parachute sur la piste du 17e étage, clé clonée, 87 000 $ pour l'enregistrer), la Stallion 1968 blindée (code de garage 120113, aucun traceur), l'hypercar blindée de Peacock Estate (sans cloneur de clé, grâce au treuil) et la voiture la plus rapide du jeu (Fathom FR36, 9,9 de vitesse avec le kit à 20 500 $).

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("dfz", 50.0, 54.0), ("dzz", 30.0, 33.0)],
         "texte": "Il n'en existe qu'une dans tout le jeu, et normalement, tu ne peux même pas ouvrir la portière. Voici comment la garder… plus trois autres voitures gratuites.",
         "cartes": [(None, "Unique", "LA SEULE|DU JEU", "Chrome holographique", "voiture", "rose")]},
        # --- Zorusso (Short 1) ---
        {"id": "z1", "chapitre": "1. La Zorusso de Giorgio", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzz", 0.5, 4.0), ("dzz", 5.5, 9.5)],
         "texte": "La Zorusso chrome de Giorgio. Une seule dans tout le jeu. Tu t'approches… et rien ne se passe.",
         "cartes": [(None, "Problème", "PORTIÈRE|BLOQUÉE", "Rien ne se passe", "cadenas", "rouge")]},
        {"id": "z2", "chapitre": "1. La Zorusso de Giorgio", "pause": 0.5,
         "extraits": [("dfz", 24.0, 29.0), ("dfz", 30.0, 34.0), ("dzz", 20.0, 23.0)],
         "texte": "L'astuce : prends l'ascenseur jusqu'à l'héliport, attrape un parachute et monte dans l'hélico. Puis saute au-dessus de la tour pour atterrir sur la piste de course du dix-septième étage.",
         "cartes": [(None, "Étape 1", "PARACHUTE|ÉTAGE 17", "Sur la piste rouge", "alerte", "jaune")]},
        {"id": "z3", "chapitre": "1. La Zorusso de Giorgio", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzz", 34.0, 38.0), ("dfz", 40.0, 44.0)],
         "texte": "Comme tu es entré par le balcon et pas par l'ascenseur, le jeu te laisse cloner la clé. Elle est à toi.",
         "cartes": [(None, "Étape 2", "CLONE|LA CLÉ", "Entrée par le balcon", "ok", "vert")]},
        {"id": "z4", "chapitre": "1. La Zorusso de Giorgio", "pause": 1.0,
         "extraits": [("dzz", 44.5, 48.5), ("dzz", 55.0, 58.0), ("dzz", 40.0, 43.0)],
         "texte": "Chez le carrossier le plus proche, enregistre-la pour quatre-vingt-sept mille dollars. Et chez Euroform, sa vitesse passe de huit à neuf et demi. Enregistre ce guide.",
         "cartes": [(None, "Prix", "87 000 $", "Vitesse 8 → 9,5", "dollar", "jaune")]},
        # --- Stallion (Short 2) ---
        {"id": "s1", "chapitre": "2. La Stallion 1968 blindée", "pause": 0.5,
         "extraits": [("dfs", 0.5, 4.5), ("dfs", 5.5, 9.0)],
         "texte": "La voiture la plus solide du jeu : la Stallion de 1968. Vitres pare-balles, pneus pare-balles, et un moteur qui ne meurt jamais.",
         "cartes": [(None, "Blindée", "STALLION|1968", "Vitres + pneus", "voiture", "cyan")]},
        {"id": "s2", "chapitre": "2. La Stallion 1968 blindée", "pause": 0.5, "voix": "vicky",
         "extraits": [("dfs", 19.5, 24.0), ("dfs", 25.5, 29.5)],
         "texte": "À gauche d'Ambrosia, une maison perdue au milieu de nulle part. Faufile-toi jusqu'au garage, porte de gauche, code un, deux, zéro, un, un, trois.",
         "cartes": [(None, "Code", "120113", "À gauche d'Ambrosia", "cadenas", "rose")]},
        {"id": "s3", "chapitre": "2. La Stallion 1968 blindée", "pause": 1.0,
         "extraits": [("dfs", 34.5, 38.5), ("dfs", 40.0, 44.0), ("dfs", 45.5, 49.0)],
         "texte": "Aucun traceur, nitro de série : tu pars, tu l'enregistres pour dix mille six cent cinquante dollars. Mais n'installe pas le kit Pro Build : tu perds le blindage. Enregistre ce guide.",
         "cartes": [(None, "Attention", "PAS DE|PRO BUILD", "Sinon plus de blindage", "alerte", "rouge")]},
        {"id": "a1", "chapitre": "2. La Stallion 1968 blindée", "pause": 1.0, "voix": "vicky",
         "extraits": [("dfs", 50.5, 54.5)],
         "texte": "Et elle reste blindée même avec les jantes classiques. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [ABONNE]},
        # --- hypercar (Short 3) ---
        {"id": "h1", "chapitre": "3. L'hypercar blindée", "pause": 0.5, "voix": "vicky",
         "extraits": [("olh", 0.5, 4.5), ("olh", 50.5, 54.0)],
         "texte": "La seule hypercar blindée du jeu, et tu n'as même pas besoin de cloneur de clé.",
         "cartes": [(None, "Glitch", "SANS|CLONEUR", "Hypercar blindée", "voiture", "rose")]},
        {"id": "h2", "chapitre": "3. L'hypercar blindée", "pause": 0.5,
         "extraits": [("olh", 20.5, 24.5), ("olh", 45.5, 49.0)],
         "texte": "Il te faut le Gunrunner Camacho, celui avec un treuil à l'arrière, gardé dans un entrepôt. Élimine les gardes en silence, et pars avec.",
         "cartes": [(None, "Étape 1", "LE CAMACHO|À TREUIL", "Dans l'entrepôt", "engrenage", "jaune")]},
        {"id": "h3", "chapitre": "3. L'hypercar blindée", "pause": 0.5, "voix": "vicky",
         "extraits": [("olh", 35.5, 39.5), ("olh", 40.5, 44.5), ("olh", 60.5, 64.0)],
         "texte": "Direction Peacock Estate, avec Lucia. Saute la grille, ouvre le portail avec la voiturette de golf, puis recule le Camacho jusqu'au garage.",
         "cartes": [(None, "Étape 2", "PEACOCK|ESTATE", "Avec Lucia", "carte", "cyan")]},
        {"id": "h4", "chapitre": "3. L'hypercar blindée", "pause": 1.0,
         "extraits": [("olh", 65.5, 69.5), ("olh", 70.5, 74.5), ("olh", 75.5, 79.5)],
         "texte": "Le treuil s'accroche tout seul : avance de quelques mètres, et la porte s'ouvre sans cloneur. Elle a un traceur : laisse Lucia la conduire jusqu'au carrossier, et enregistre-la. Enregistre ce guide.",
         "cartes": [(None, "Étape 3", "LE TREUIL", "Puis Lucia conduit", "ok", "vert")]},
        # --- la plus rapide (Short 4, flash) ---
        {"id": "r1", "chapitre": "4. La plus rapide du jeu", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzr", 5.5, 7.5), ("dzr", 40.5, 43.5), ("dzr", 0.5, 3.0)],
         "texte": "Neuf virgule neuf de vitesse. La voiture la plus rapide de GTA 6… et elle t'attend garée dans la rue.",
         "cartes": [(None, "Vitesse", "9,9 / 10", "La plus rapide", "voiture", "jaune")]},
        {"id": "r2", "chapitre": "4. La plus rapide du jeu", "pause": 0.5,
         "extraits": [("dzr", 15.5, 19.5), ("dzr", 20.5, 24.5)],
         "texte": "C'est la Fathom FR trente-six, garée devant un repaire de gang. Pas besoin de te battre : pas d'alarme, pas de traceur.",
         "cartes": [(None, "Où", "FATHOM|FR36", "Pas d'alarme", "carte", "cyan")]},
        {"id": "r3", "chapitre": "4. La plus rapide du jeu", "pause": 1.0, "voix": "vicky",
         "extraits": [("dzr", 30.5, 34.5), ("dzr", 35.5, 39.5), ("dzr", 50.5, 57.5)],
         "texte": "Chez Stockyard Speed Shop, prends le kit Hot Rod Elite, vingt mille cinq cents dollars : sa vitesse passe de cinq virgule quatre à neuf virgule neuf. Par contre, elle ne sait pas tourner. Enregistre ce guide.",
         "cartes": [(None, "Kit", "20 500 $", "Vitesse 5,4 → 9,9", "dollar", "vert")]},
        {"id": "y1", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("dfz", 50.0, 54.0), ("dfs", 40.0, 44.0), ("dzr", 50.5, 54.5)],
         "texte": "Alors, tu gardes laquelle ? Moi la Zorusso, parce qu'elle est unique. Vicky veut la Stallion, parce que rien ne l'arrête. Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "ZORUSSO OU|STALLION ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_zorusso", "titre": "LA SEULE|DU JEU", "segments": ["z1", "z2", "z3", "z4"],
         "titre_yt": "GTA 6 : ne vole PAS de supercar avant d'avoir vu ça (Zorusso 87 000 $) 🚗 #shorts",
         "description": "Héliport, parachute sur la piste du 17e étage, entrée par le balcon : la clé se clone. Enregistre ce guide.",
         "insta": {"accroche": "Il n'en existe qu'UNE dans GTA 6 🚗", "astuce": "Ascenseur → héliport → parachute → atterris sur la piste du 17e étage → entre par le balcon → clone la clé → enregistre-la pour 87 000 $.", "question": "Tu la peins comment ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6tips #gaming #leonidalive"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1812_voitures"},
        {"nom": "short_stallion", "titre": "BLINDÉE|CODE 120113", "segments": ["s1", "s2", "s3"],
         "titre_yt": "GTA 6 : la Stallion 1968 BLINDÉE (code 120113, aucun traceur) 🛡️ #shorts",
         "description": "À gauche d'Ambrosia, garage code 120113 : vitres et pneus pare-balles, nitro. Pas de kit Pro Build ! Enregistre ce guide.",
         "insta": {"accroche": "La voiture blindée cachée de GTA 6 🛡️", "astuce": "À gauche d'Ambrosia → garage, porte de gauche → code 120113 → aucun traceur → 10 650 $ pour l'enregistrer. N'installe pas le Pro Build.", "question": "Tu la gardes ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6secret #gaming"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1812_voitures"},
        {"nom": "short_hypercar", "titre": "HYPERCAR|SANS CLÉ", "segments": ["h1", "h2", "h3", "h4"],
         "titre_yt": "GTA 6 : l'hypercar BLINDÉE sans cloneur de clé (le treuil) 🏎️ #shorts",
         "description": "Gunrunner Camacho à treuil, Peacock Estate, Lucia : l'hypercar blindée sans cloneur. Enregistre ce guide.",
         "insta": {"accroche": "L'hypercar blindée… sans cloneur de clé 🏎️", "astuce": "Prends le Gunrunner Camacho (treuil) → Peacock Estate avec Lucia → voiturette de golf pour le portail → recule jusqu'au garage → le treuil s'accroche → avance, entre.", "question": "Tu connaissais le treuil ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6glitch #gaming"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1812_voitures"},
        {"nom": "short_rapide", "titre": "9,9 / 10|LA PLUS RAPIDE", "segments": ["r1", "r2", "r3"],
         "titre_yt": "GTA 6 : la voiture la PLUS RAPIDE (9,9) est garée dans la rue 💨 #shorts",
         "description": "Fathom FR36 devant un repaire de gang, kit Hot Rod Elite à 20 500 $ chez Stockyard Speed Shop. Enregistre ce guide.",
         "insta": {"accroche": "La voiture la plus rapide de GTA 6 est garée dans la rue 💨", "astuce": "Fathom FR36 devant un repaire de gang (pas d'alarme, pas de traceur) → Stockyard Speed Shop → kit Hot Rod Elite 20 500 $ → vitesse 5,4 → 9,9.", "question": "Tu préfères vitesse ou maniabilité ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6tips #gaming #leonidalive"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1812_voitures"},
    ],
}
