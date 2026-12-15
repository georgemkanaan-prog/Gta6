"""18/12 (guide, format flash) : 3 lieux cachés à piller.
1) L'entrepôt « inouvrable » à droite de Grassrivers : grande porte bleue fermée, astuce du changement de perso (Lucia) ;
   dedans : armurerie gratuite, gilets pare-balles, adrénaline, quad (oll_ms + weissstudiode, qui précise : armes
   standard, pas forcément légendaires -> on ne dit pas « légendaires »).
2) Le repaire criminel tout en haut de la carte : 7 gardes max, coffre, sac revendu à Yasmani ; 250 000 $ annoncés avec
   la duplication du sac (via Lucia) -> présenté comme « méthode de joueur, peut être corrigée ».
3) Le bunker présidentiel : vétéran ivre au Presidential Memorial, appartement de Little Cuba, enregistrement, Sharktooth
   Island, code 010317, coffre 2975 = pistolet en or du Président, puis trappe code 085355 = tank qui réapparaît,
   entrée par l'arrière de la base militaire (diez.gg).

Sources : TikTok oll_ms (entrepôt, repaire), weissstudiode (entrepôt), diez.gg (bunker). Web : GameRant (entrepôt d'armes).
"""

T = "extraits/tiktok/1812/"
T2 = "extraits/tiktok/1912/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : la porte « impossible » à ouvrir cache une ARMURERIE (+ bunker du Président, 250 000 $)",
    "revue": "",
    "dossier": "videos/guides/1812_salles",
    "disposition": "grand",
    "miniature": ("LA PORTE|IMPOSSIBLE", "cadenas"),
    "miniature_image": ("olw", 10.5),
    "miniature_y": 650,
    "clips": {
        "olw": (T + "oll_ms_7718161228970888470.mp4", 760, 1740, None, "oll_ms"),
        "wei": (T + "weissstudiode_7718505144152804641.mp4", 0, 920, None, "weissstudiode"),
        "ol2": (T + "oll_ms_7718540540341439766.mp4", 760, 1740, None, "oll_ms"),
        "dzs": (T2 + "diez.gg_7718007361754909974.mp4", 0, 1024, None, "diez.gg"),
    },
    "masques": {"dzs": [(340, 410)]},
    "sources_noms": ["vidéos TikTok de oll_ms, weissstudiode et diez.gg", "gamerant.com (entrepôt d'armes caché)"],
    "hashtags": "#GTA6 #GTA6Secret",
    "commentaire": "Tu vas où en premier : l'armurerie, le repaire à 250 000 $ ou le bunker du Président ? Team Sunny ou team Vicky ? 🔫👇",
    "tags": "GTA 6, GTA 6 secret, GTA 6 armes gratuites, GTA 6 porte, GTA 6 entrepôt, GTA 6 Grassrivers, GTA 6 bunker, "
            "GTA 6 pistolet en or, GTA 6 tank, GTA 6 base militaire, GTA 6 argent, GTA VI, Leonida Live",
    "description": """Trois lieux que presque personne n'a ouverts dans GTA 6 : l'entrepôt à la porte bleue « impossible » à côté de Grassrivers (armurerie gratuite, gilets, adrénaline, quad), le repaire criminel caché tout en haut de la carte avec son coffre, et le bunker secret du Président à Sharktooth Island (codes 010317 et 2975, pistolet en or, tank qui réapparaît).

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("olw", 54.0, 58.0), ("dzs", 56.0, 59.0)],
         "texte": "Une porte que personne n'arrive à ouvrir… et derrière, une armurerie entière, gratuite. Plus le bunker secret du Président.",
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
         "texte": "Au début de l'histoire, quand tu n'as pas un dollar, c'est l'endroit parfait pour t'équiper. Moi j'y vais pour le quad, pas pour les armes.",
         "cartes": []},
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
        # --- le bunker (Short 3) ---
        {"id": "p01", "chapitre": "3. Le bunker du Président", "pause": 0.5,
         "extraits": [("dzs", 0.5, 5.0), ("dzs", 56.0, 59.0)],
         "texte": "Ne vole pas de tank avant d'avoir vu ça. Un bunker secret du Président, son pistolet en or… et un tank qui réapparaît à chaque visite.",
         "cartes": [(None, "Secret", "PISTOLET|EN OR", "Le bunker du Président", "alerte", "jaune")]},
        {"id": "p02", "chapitre": "3. Le bunker du Président", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzs", 13.0, 18.0), ("dzs", 24.0, 30.0)],
         "texte": "Au Presidential Memorial de Vice City, parle au vétéran ivre sur sa chaise. Il t'envoie à son appartement de Little Cuba, celui avec les drapeaux cubains. Écoute l'enregistrement sur la table.",
         "cartes": [(None, "Étape 1", "LE VÉTÉRAN|IVRE", "Presidential Memorial", "carte", "cyan")]},
        {"id": "p03", "chapitre": "3. Le bunker du Président", "pause": 0.5,
         "extraits": [("dzs", 40.0, 45.0), ("dzs", 50.0, 55.0)],
         "texte": "Direction Sharktooth Island. Code zéro, un, zéro, trois, un, sept. Dans le bureau, assieds-toi sur la chaise du Président : le tiroir de droite donne le code du coffre, deux, neuf, sept, cinq.",
         "cartes": [(None, "Codes", "010317|2975", "Porte puis coffre", "cadenas", "rose")]},
        {"id": "p04", "chapitre": "3. Le bunker du Président", "pause": 1.0, "voix": "vicky",
         "extraits": [("dzs", 84.0, 88.0), ("dzs", 116.0, 121.0)],
         "texte": "Le coffre donne aussi un deuxième bunker, avec un tank qui réapparaît. Amène-le très lentement à l'entrée arrière de la base militaire, attends… et les soldats te laissent entrer. Enregistre ce guide.",
         "cartes": [(None, "Bonus", "TANK|À VIE", "Réapparaît à chaque fois", "ok", "vert")]},
        {"id": "z01", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("olw", 10.0, 14.0), ("ol2", 40.0, 43.0), ("dzs", 56.0, 59.0)],
         "texte": "Alors, tu y vas en premier : l'armurerie, le repaire, ou le bunker ? Moi c'est le pistolet en or, Vicky dit le quad. Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "ARMES OU|PISTOLET D'OR ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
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
        {"nom": "short_bunker", "titre": "PISTOLET|EN OR", "segments": ["p01", "p02", "p03", "p04"],
         "titre_yt": "GTA 6 : ne vole PAS de tank avant d'avoir vu ce bunker (codes 010317 / 2975) 🪖 #shorts",
         "description": "Vétéran du Presidential Memorial, Little Cuba, Sharktooth Island : pistolet en or du Président et tank qui réapparaît. Enregistre ce guide.",
         "insta": {"accroche": "Le bunker secret du Président dans GTA 6 🪖", "astuce": "Vétéran ivre au Presidential Memorial → appartement de Little Cuba → Sharktooth Island, code 010317 → tiroir de droite → coffre 2975 = pistolet en or + tank qui réapparaît.", "question": "Tu prends le tank ou le pistolet ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6secret #gta6tips #gaming #leonidalive"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1812_salles"},
    ],
}
