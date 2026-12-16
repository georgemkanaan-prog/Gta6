"""19/12 (guide, format flash) : « Ne fais PAS de course-poursuite avant d'avoir vu ça » — la voiture de fuite parfaite.
1) Transformer sa supercar en monstre tout-terrain : Wasteland Off-Road (Port Gellhorn) = kit « Off-Road Elite »
   (tenue hors route plus que doublée) + pneus boue ; 200 m plus loin, Whistler Motorsport (près du circuit) = arceau
   de course (+1 de solidité) + échappement (accélération) ; les flics glissent, toi non (diez.gg).
2) La version « circuit + terre » : Comet S2 à toit rigide qui n'apparaît qu'au circuit de Port Gellhorn ; on monte sur
   le toit pour entrer ; jantes muscle, pneus tout-terrain extrêmes, pare-buffles, moteur niveau 4 + turbo ; gagne en
   terre et mène 16 supercars sur route (mrsprunkgta, qui résume la vidéo d'un autre joueur).
3) La Gauntlet de Bravado sans traceur : garage d'Ambrosia, gens à éliminer, vitres pare-balles + nitro, sécurité
   désactivée, traceur « none », enregistrement 8 500 $ (fiche à l'écran) (1deflay).
(Écartés : Black Widow du conteneur, déjà traitée ; Porsche du circuit de Gellhorn, déjà traitée ; la vidéo « best
getaway car » de 1deflay : trop d'habillage du créateur à l'écran.)

Sources : TikTok diez.gg, mrsprunkgta, 1deflay.
"""

T = "extraits/tiktok/1912/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : ne fais PAS de course-poursuite avant d'avoir vu ça (supercar TOUT-TERRAIN)",
    "revue": "12 planches + 3 fins de Shorts relues : vrais extraits sur chaque réplique (supercar tout-terrain, Wasteland Off-Road, Comet S2, Gauntlet d’Ambrosia), lèvres OK 12/12, voix de Sunny 100 % Misha (min 0,94). Corrigé : carte du jeu en g1 et z1 (extrait raccourci).",
    "dossier": "videos/guides/1912_toutterrain",
    "disposition": "grand_gauche",
    "miniature": ("SUPERCAR|TOUT-TERRAIN", "voiture"),
    "miniature_image": ("dzo", 46.0),
    "miniature_y": 650,
    "clips": {
        "dzo": (T + "diez.gg_7718133636456811798.mp4", 0, 1920, None, "diez.gg"),
        "msp": (T + "mrsprunkgta_7719577924986326285.mp4", 100, 1440, None, "mrsprunkgta"),
        "dft": (T + "1deflay_7719440337005038862.mp4", 360, 1560, None, "1deflay"),
    },
    "masques": {"dzo": [(640, 770)], "dft": [(440, 575)]},
    "sources_noms": ["vidéos TikTok de diez.gg, mrsprunkgta et 1deflay"],
    "hashtags": "#GTA6 #GTA6Voitures",
    "commentaire": "Pour fuir la police : supercar tout-terrain, Comet monstre ou Gauntlet sans traceur ? Team Sunny ou team Vicky ? 🚓👇",
    "tags": "GTA 6, GTA 6 voiture, GTA 6 course-poursuite, GTA 6 fuir la police, GTA 6 tout-terrain, GTA 6 supercar, "
            "GTA 6 Wasteland Off-Road, GTA 6 Port Gellhorn, GTA 6 Comet S2, GTA 6 Gauntlet, GTA 6 sans traceur, GTA VI, Leonida Live",
    "description": """Ta supercar glisse comme une savonnette dès que tu quittes la route pendant une course-poursuite dans GTA 6 ? Voici comment en faire un monstre tout-terrain (Wasteland Off-Road et Whistler Motorsport à Port Gellhorn), la Comet S2 à toit rigide qui gagne sur la terre comme sur la route, et une Gauntlet blindée sans traceur à garder.

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("dzo", 56.0, 60.0), ("msp", 50.5, 54.0)],
         "texte": "Une supercar qui vole sur la terre pendant que la police glisse dans le décor. Ne fais plus aucune course-poursuite avant d'avoir vu ça.",
         "cartes": [(None, "Fuite", "SUPERCAR|TOUT-TERRAIN", "La police glisse", "voiture", "rose")]},
        # --- monstre tout-terrain (Short 1) ---
        {"id": "o1", "chapitre": "1. Ta supercar en monstre tout-terrain", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzo", 5.5, 9.5), ("dzo", 10.5, 14.0)],
         "texte": "Le problème : en pleine course-poursuite, tu sors de la route… et ta supercar glisse comme une savonnette.",
         "cartes": [(None, "Problème", "ELLE|GLISSE", "Hors de la route", "alerte", "rouge")]},
        {"id": "o2", "chapitre": "1. Ta supercar en monstre tout-terrain", "pause": 0.5,
         "extraits": [("dzo", 0.5, 4.5), ("dzo", 25.5, 29.5), ("dzo", 30.5, 34.0)],
         "texte": "La solution : à Port Gellhorn, va chez Wasteland Off-Road. Prends le kit Off-Road Elite, et les pneus boue : la tenue hors route fait plus que doubler.",
         "cartes": [(None, "Étape 1", "WASTELAND|OFF-ROAD", "Kit Off-Road Elite", "engrenage", "jaune")]},
        {"id": "o3", "chapitre": "1. Ta supercar en monstre tout-terrain", "pause": 0.5, "voix": "vicky",
         "extraits": [("dzo", 35.5, 39.0), ("dzo", 45.5, 49.5)],
         "texte": "Deux cents mètres plus loin, près du circuit : Whistler Motorsport. Un arceau de course pour la solidité, et l'échappement pour l'accélération.",
         "cartes": [(None, "Étape 2", "ARCEAU|+ ÉCHAPPEMENT", "Whistler Motorsport", "engrenage", "cyan")]},
        {"id": "o4", "chapitre": "1. Ta supercar en monstre tout-terrain", "pause": 1.0,
         "extraits": [("dzo", 55.5, 59.5), ("dzo", 60.5, 64.5), ("dzo", 65.5, 69.0)],
         "texte": "Résultat : tu coupes à travers champs avec le nitro, et les voitures de police glissent partout derrière toi. Moi, je glisse même à pied. Enregistre ce guide.",
         "cartes": [(None, "Résultat", "LA POLICE|GLISSE", "Toi, non", "ok", "vert")]},
        # --- Comet S2 (Short 2) ---
        {"id": "c1", "chapitre": "2. La Comet qui gagne partout", "pause": 0.5, "voix": "vicky",
         "extraits": [("msp", 45.5, 49.5), ("msp", 55.5, 59.0)],
         "texte": "Un joueur a construit la voiture qui gagne sur la terre… et qui mène seize supercars sur la route.",
         "cartes": [(None, "Monstre", "TERRE|+ ROUTE", "Devant 16 supercars", "voiture", "jaune")]},
        {"id": "c2", "chapitre": "2. La Comet qui gagne partout", "pause": 0.5,
         "extraits": [("msp", 15.5, 19.5), ("msp", 20.5, 24.5), ("msp", 10.5, 14.0)],
         "texte": "C'est la Comet S2 à toit rigide. Elle n'apparaît qu'au circuit de Port Gellhorn, et la portière ne s'ouvre pas : monte sur le toit, et glisse-toi au volant.",
         "cartes": [(None, "Où", "CIRCUIT DE|PORT GELLHORN", "Entre par le toit", "carte", "cyan")]},
        {"id": "c3", "chapitre": "2. La Comet qui gagne partout", "pause": 1.0, "voix": "vicky",
         "extraits": [("msp", 30.5, 34.5), ("msp", 35.5, 39.5), ("msp", 40.5, 44.0)],
         "texte": "Ensuite, trois garages : jantes muscle, pneus tout-terrain extrêmes, pare-buffles devant et derrière, moteur niveau quatre et turbo. Enregistre ce guide.",
         "cartes": [(None, "Le build", "PNEUS|EXTRÊMES", "+ moteur niveau 4 + turbo", "engrenage", "vert")]},
        {"id": "a1", "chapitre": "2. La Comet qui gagne partout", "pause": 1.0,
         "extraits": [("msp", 50.5, 54.5)],
         "texte": "Moi, je l'aurais gardée pour le style, Vicky pour la gagne. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [ABONNE]},
        # --- Gauntlet sans traceur (Short 3) ---
        {"id": "g1", "chapitre": "3. La Gauntlet blindée sans traceur", "pause": 0.5,
         "extraits": [("dft", 24.0, 26.3), ("dft", 30.5, 34.5)],
         "texte": "Et si tu veux une voiture de fuite gratuite : la Gauntlet de Bravado. Vitres pare-balles, nitro, et aucun traceur.",
         "cartes": [(None, "Gratuite", "ZÉRO|TRACEUR", "Vitres pare-balles", "voiture", "rose")]},
        {"id": "g2", "chapitre": "3. La Gauntlet blindée sans traceur", "pause": 1.0, "voix": "vicky",
         "extraits": [("dft", 30.5, 34.5), ("dft", 35.5, 39.5)],
         "texte": "Elle est dans un garage d'Ambrosia. Neutralise les gens à l'intérieur, monte, et pars : pas d'alarme. Huit mille cinq cents dollars pour l'enregistrer à ton nom. Enregistre ce guide.",
         "cartes": [(None, "Prix", "8 500 $", "Garage d'Ambrosia", "dollar", "jaune")]},
        {"id": "z1", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("dzo", 60.5, 64.5), ("msp", 55.5, 59.0), ("dft", 24.0, 26.3)],
         "texte": "Alors, pour fuir la police : la supercar tout-terrain, la Comet monstre, ou la Gauntlet ? Moi la supercar, Vicky dit la Gauntlet parce qu'elle est gratuite. Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "SUPERCAR OU|GAUNTLET ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_toutterrain", "titre": "NE FUIS PAS|AVANT ÇA", "segments": ["o1", "o2", "o3", "o4"],
         "titre_yt": "GTA 6 : ne fais PAS de course-poursuite avant d'avoir vu ça 🚓 #shorts",
         "description": "Wasteland Off-Road + Whistler Motorsport à Port Gellhorn : ta supercar devient un monstre tout-terrain. Enregistre ce guide.",
         "insta": {"accroche": "Ne fuis PLUS la police avant d'avoir vu ça 🚓", "astuce": "Port Gellhorn → Wasteland Off-Road : kit Off-Road Elite + pneus boue → 200 m plus loin, Whistler Motorsport : arceau + échappement. La police glisse, toi non.", "question": "Ta voiture de fuite préférée ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6tips #gaming #leonidalive"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1912_toutterrain"},
        {"nom": "short_comet", "titre": "TERRE|+ ROUTE", "segments": ["c1", "c2", "c3"],
         "titre_yt": "GTA 6 : la Comet qui gagne sur la TERRE et devant 16 supercars 🏁 #shorts",
         "description": "Comet S2 à toit rigide du circuit de Port Gellhorn + pneus extrêmes, pare-buffles, moteur niveau 4, turbo. Enregistre ce guide.",
         "insta": {"accroche": "La voiture qui gagne PARTOUT dans GTA 6 🏁", "astuce": "Comet S2 à toit rigide, seulement au circuit de Port Gellhorn → entre par le toit → jantes muscle, pneus tout-terrain extrêmes, pare-buffles, moteur niveau 4 + turbo.", "question": "Route ou terre ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gaming #jeuxvideo"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1912_toutterrain"},
        {"nom": "short_gauntlet", "titre": "ZÉRO|TRACEUR", "segments": ["g1", "g2"],
         "titre_yt": "GTA 6 : la Gauntlet BLINDÉE sans traceur (8 500 $) 🛡️ #shorts",
         "description": "Garage d'Ambrosia : vitres pare-balles, nitro, aucun traceur, 8 500 $ pour l'enregistrer. Enregistre ce guide.",
         "insta": {"accroche": "La voiture de fuite gratuite de GTA 6 🛡️", "astuce": "Garage d'Ambrosia → neutralise les gens → Gauntlet de Bravado : vitres pare-balles, nitro, aucun traceur → 8 500 $ pour l'enregistrer.", "question": "Tu la gardes ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6secret #gaming"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1912_toutterrain"},
    ],
}
