"""18/12 (guide, format flash) : 3 lieux cachés à piller.
1) L'entrepôt « inouvrable » à droite de Grassrivers : grande porte bleue fermée, astuce du changement de perso (Lucia) ;
   dedans : armurerie gratuite, gilets pare-balles, adrénaline, quad (oll_ms + weissstudiode, qui précise : armes
   standard, pas forcément légendaires -> on ne dit pas « légendaires »).
2) Le repaire criminel tout en haut de la carte : 7 gardes max, coffre, sac revendu à Yasmani ; 250 000 $ annoncés avec
   la duplication du sac (via Lucia) -> présenté comme « méthode de joueur, peut être corrigée ».
3) L'épave près de Cottonmouth Lake : trois paquets dans le coffre qui réapparaissent (avancer de 2 m et revenir),
   sac de 20 000 $ en 1 min, 20 sacs avec Jason + Lucia, pick-up + camionnette = 400 000 $ en 20 min (diez.gg ; on ne
   dit pas la nature des paquets, et on n'affiche pas l'étiquette du jeu).
(Bunker du Président écarté : déjà traité le 03/12.)

Sources : TikTok oll_ms (entrepôt, repaire), weissstudiode (entrepôt), diez.gg (épave). Web : GameRant (entrepôt d'armes).
"""

T = "extraits/tiktok/1812/"
T2 = "extraits/tiktok/1912/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : la porte « impossible » à ouvrir cache une ARMURERIE (+ 400 000 $ dans une épave)",
    "revue": "18 planches + 3 fins de Shorts relues : vrais extraits sur chaque réplique (portes bleues, armurerie, repaire, épave de Cottonmouth Lake), lèvres OK 18/18, voix de Sunny 100 % Misha (min 0,94). Corrigé : titres et légendes du créateur en haut des deux clips oll_ms (bande masquée partout), carte en p02, légende « EAGLE » sur la miniature (recadrée), voix z01 non générée (réplique reformulée).",
    "dossier": "videos/guides/1812_salles",
    "disposition": "grand",
    "miniature": ("LA PORTE|IMPOSSIBLE", "cadenas"),
    "miniature_image": ("olw", 10.5),
    "miniature_y": 940,
    "clips": {
        "olw": (T + "oll_ms_7718161228970888470.mp4", 760, 1740, None, "oll_ms"),
        "wei": (T + "weissstudiode_7718505144152804641.mp4", 0, 920, None, "weissstudiode"),
        "ol2": (T + "oll_ms_7718540540341439766.mp4", 760, 1740, None, "oll_ms"),
        "dzp": (T2 + "diez.gg_7718848467812093206.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"dzp": [(640, 770)], "olw": [(740, 930)], "ol2": [(740, 930)]},
    "sources_noms": ["vidéos TikTok de oll_ms, weissstudiode et diez.gg", "gamerant.com (entrepôt d'armes caché)"],
    "hashtags": "#GTA6 #GTA6Secret",
    "commentaire": "Tu vas où en premier : l'armurerie, le repaire à 250 000 $ ou l'épave à 400 000 $ ? Team Sunny ou team Vicky ? 🔫👇",
    "tags": "GTA 6, GTA 6 secret, GTA 6 armes gratuites, GTA 6 porte, GTA 6 entrepôt, GTA 6 Grassrivers, "
            "GTA 6 pistolet en or, GTA 6 tank, GTA 6 base militaire, GTA 6 argent, GTA VI, Leonida Live",
    "description": """Trois lieux que presque personne n'a ouverts dans GTA 6 : l'entrepôt à la porte bleue « impossible » à côté de Grassrivers (armurerie gratuite, gilets, adrénaline, quad), le repaire criminel caché tout en haut de la carte avec son coffre, et l'épave cachée près de Cottonmouth Lake dont le butin réapparaît (400 000 $ en 20 minutes).

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("olw", 54.0, 58.0), ("dzp", 36.0, 39.0)],
         "texte": "Une porte que personne n'arrive à ouvrir… et derrière, une armurerie entière, gratuite. Plus deux cachettes qui valent des centaines de milliers de dollars.",
         "cartes": [(None, "Secret", "LA PORTE|IMPOSSIBLE", "Elle s'ouvre", "cadenas", "rose")]},
        # --- l'armurerie (Short 1) ---
        {"id": "w01", "chapitre": "1. La porte impossible", "pause": 0.5, "voix": "vicky",
         "extraits": [("olw", 0.5, 4.0), ("olw", 9.5, 14.0)],
         "texte": "Derrière cette porte : des armes à lunette, des gilets pare-balles, de l'adrénaline… et un quad. Tout est gratuit.",
         "cartes": [(None, "Butin", "ARMURERIE|GRATUITE", "Gilets + adrénaline", "manette", "vert")]},
        {"id": "w02", "chapitre": "1. La porte impossible", "pause": 0.5,
         "extraits": [("wei", 15.0, 19.0), ("olw", 29.0, 33.0)],
         "texte": "Comment la trouver : l'entrepôt juste à droite de Grassrivers. Prends l'engin de chantier, et pousse la grosse caisse qui bloque l'entrée.",
         "cartes": [(None, "Étape 1", "À DROITE DE|GRASSRIVERS", "Pousse la caisse", "carte", "jaune")]},
        {"id": "w03", "chapitre": "1. La porte impossible", "pause": 0.5, "voix": "vicky",
         "extraits": [("wei", 28.0, 33.0), ("olw", 4.5, 8.0)],
         "texte": "À gauche, l'entrepôt aux grandes portes bleues. Fermées, même par l'arrière, même par le toit.",
         "cartes": [(None, "Étape 2", "PORTES|BLEUES", "Fermées partout", "cadenas", "cyan")]},
        {"id": "w04", "chapitre": "1. La porte impossible", "pause": 1.0,
         "extraits": [("olw", 19.0, 23.0), ("olw", 42.0, 47.0), ("wei", 54.0, 58.0)],
         "texte": "L'astuce : cours jusqu'à la porte, passe tout de suite sur Lucia, cours vers la porte avec elle, puis éloigne-toi. Elle s'ouvre toute seule. Enregistre ce guide.",
         "cartes": [(None, "Étape 3", "PASSE|SUR LUCIA", "Puis éloigne-toi", "ok", "vert")]},
        {"id": "w05", "chapitre": "1. La porte impossible", "pause": 1.0, "voix": "vicky",
         "extraits": [("wei", 60.0, 63.0), ("wei", 65.0, 70.0)],
         "texte": "Au début de l'histoire, quand tu n'as pas un dollar, c'est l'endroit parfait pour t'équiper. Moi j'y vais pour le quad, pas pour les armes. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [ABONNE]},
        # --- le repaire (Short 2) ---
        {"id": "c01", "chapitre": "2. Le repaire à 250 000 $", "pause": 0.5,
         "extraits": [("ol2", 0.5, 4.0), ("ol2", 5.0, 9.0)],
         "texte": "Un repaire criminel caché tout en haut de la carte, où presque personne ne va. Et il peut te rapporter deux cent cinquante mille dollars.",
         "cartes": [(None, "Butin", "250 000 $", "Tout en haut de la carte", "dollar", "jaune")]},
        {"id": "c02", "chapitre": "2. Le repaire à 250 000 $", "pause": 0.5, "voix": "vicky",
         "extraits": [("ol2", 24.0, 29.0), ("ol2", 30.0, 34.0)],
         "texte": "C'est loin : prends un taxi. Sur place, sept gardes au maximum. Élimine-les en silence, un par un.",
         "cartes": [(None, "Étape 1", "7 GARDES|MAX", "Arme silencieuse", "alerte", "rouge")]},
        {"id": "c03", "chapitre": "2. Le repaire à 250 000 $", "pause": 0.5,
         "extraits": [("ol2", 38.5, 42.0), ("ol2", 46.0, 50.0)],
         "texte": "Fais le tour, ramasse tout, et vide le coffre. Avec Lucia à côté, donne-lui le sac, accroupis-toi, et redonne-le : le sac est copié.",
         "cartes": [(None, "Étape 2", "LE SAC|COPIÉ", "Avec Lucia", "engrenage", "cyan")]},
        {"id": "c04", "chapitre": "2. Le repaire à 250 000 $", "pause": 1.0, "voix": "vicky",
         "extraits": [("ol2", 51.0, 55.0), ("ol2", 56.0, 60.0)],
         "texte": "Répète jusqu'à deux cent cinquante mille, puis revends tout chez Yasmani : il paie tout de suite. Attention, ce genre de glitch peut être corrigé. Enregistre ce guide.",
         "cartes": [(None, "Étape 3", "VENDS À|YASMANI", "Payé tout de suite", "dollar", "vert")]},
        # --- les paquets qui réapparaissent (Short 3) ---
        {"id": "p01", "chapitre": "3. La voiture abandonnée à 400 000 $", "pause": 0.5,
         "extraits": [("dzp", 15.5, 19.5), ("dzp", 25.5, 29.5)],
         "texte": "Une épave cachée dans les buissons… et ce qu'il y a dans son coffre réapparaît toutes les cinq secondes. Quatre cent mille dollars en vingt minutes.",
         "cartes": [(None, "Glitch", "400 000 $", "En 20 minutes", "dollar", "jaune")]},
        {"id": "p02", "chapitre": "3. La voiture abandonnée à 400 000 $", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzp", 5.5, 8.0), ("dzp", 20.5, 24.5)],
         "texte": "Près de Cottonmouth Lake, viens avec un pick-up ou une camionnette, et traverse les buissons jusqu'à la voiture abandonnée. Trois paquets dans le coffre. Prends-les.",
         "cartes": [(None, "Où", "COTTONMOUTH|LAKE", "Dans les buissons", "carte", "cyan")]},
        {"id": "p03", "chapitre": "3. La voiture abandonnée à 400 000 $", "pause": 0.5,
         "extraits": [("dzp", 35.5, 39.5), ("dzp", 21.0, 24.0)],
         "texte": "Remonte dans ton véhicule, avance de deux mètres, reviens : les paquets sont revenus. En une minute, un sac de vingt mille est plein.",
         "cartes": [(None, "L'astuce", "AVANCE|DE 2 MÈTRES", "Et reviens", "engrenage", "vert")]},
        {"id": "p04", "chapitre": "3. La voiture abandonnée à 400 000 $", "pause": 1.0, "voix": "vicky",
         "extraits": [("dzp", 40.5, 44.5), ("dzp", 55.5, 59.5)],
         "texte": "Viens avec Jason et Lucia, remplis le pick-up, puis une camionnette à dix places, et deux sacs chacun : vingt sacs, quatre cent mille dollars. Ce genre de glitch peut être corrigé. Enregistre ce guide.",
         "cartes": [(None, "Total", "20 SACS", "400 000 $", "dollar", "vert")]},
        {"id": "z01", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("olw", 10.0, 14.0), ("ol2", 40.0, 43.0), ("dzp", 36.0, 39.0)],
         "texte": "Alors, tu commences par quoi : l'armurerie, le repaire ou l'épave ? Moi, je fonce sur l'épave, mais Vicky préfère l'armurerie. Team Sunny ou team Vicky, dis-le en commentaire. Et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "ARMES OU|400 000 $ ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_porte", "titre": "LA PORTE|IMPOSSIBLE", "segments": ["w01", "w02", "w03", "w04"],
         "titre_yt": "GTA 6 : cette porte « impossible » cache une ARMURERIE gratuite 🔫 #shorts",
         "description": "Entrepôt à droite de Grassrivers : pousse la caisse, passe sur Lucia devant la porte bleue, éloigne-toi. Enregistre ce guide.",
         "insta": {"accroche": "Cette porte GTA 6 est « impossible » à ouvrir… sauf avec ça 🔫", "astuce": "Entrepôt à droite de Grassrivers → pousse la caisse avec l'engin → devant les portes bleues, passe sur Lucia, cours vers la porte puis éloigne-toi. Dedans : armes, gilets, adrénaline, quad.", "question": "Tu l'avais trouvée ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6secret #gta6tips #gaming #leonidalive"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1812_salles"},
        {"nom": "short_repaire", "titre": "250 000 $|LE REPAIRE", "segments": ["c01", "c02", "c03", "c04"],
         "titre_yt": "GTA 6 : le repaire caché à 250 000 $ tout en haut de la carte 💰 #shorts",
         "description": "7 gardes, un coffre, le sac copié avec Lucia, revendu chez Yasmani. Enregistre ce guide.",
         "insta": {"accroche": "250 000 $ cachés tout en haut de la carte GTA 6 💰", "astuce": "Repaire au nord de la carte → 7 gardes max en silence → vide le coffre → avec Lucia : donne le sac, accroupis-toi, redonne-le → revends chez Yasmani.", "question": "Tu ferais quoi avec 250 000 $ ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6money #gta6tips #gaming"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1812_salles"},
        {"nom": "short_epave", "titre": "400 000 $|EN 20 MIN", "segments": ["p01", "p02", "p03", "p04"],
         "titre_yt": "GTA 6 : cette épave te donne 400 000 $ en 20 min (le butin réapparaît) 💰 #shorts",
         "description": "Près de Cottonmouth Lake, la voiture abandonnée dans les buissons : avance de 2 mètres, reviens, le butin réapparaît. Enregistre ce guide.",
         "insta": {"accroche": "400 000 $ en 20 minutes dans GTA 6 💰", "astuce": "Près de Cottonmouth Lake → voiture abandonnée dans les buissons → prends le butin du coffre → avance de 2 m, reviens : il réapparaît. 20 sacs = 400 000 $.", "question": "Tu fais quoi avec 400 000 $ ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6money #gta6glitch #gaming #leonidalive"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1812_salles"},
    ],
}
