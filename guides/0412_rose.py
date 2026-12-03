"""Guide court (~3 min) — TEST WESH : la Ferrari Testarossa ROSE gratuite (5 fresques Snapmatic, MANQUABLE avant le
chapitre 4) + le garage secret à code de Key Lento (voiture Spider-Man). Sunny seule, ton un peu street + humour.

Sources : diez.gg (post du compte « 1010 » sur Snapmatic, photographier les 5 fresques : Southdale County x2, North Vice
Beach, gare de Crosstown sur la marque au sol, immeuble circulaire de Rockridge ; garage code 1010 ; post visible entre
~46 et 51 % du jeu ; à faire avant le chapitre 4) ; mislead (maison jaune au nord-est de Key Lento avant le pont,
garage à l'arrière, code 092319, voiture Spider-Man, traqueur standard, revente ~12 000 $).
"""

T = "extraits/tiktok/0412/"

GUIDE = {
    "titre": "GTA 6 : la Ferrari ROSE gratuite que tu peux perdre pour toujours ?!",
    "revue": "✅ image = texte sur 10/10 segments (post Snapmatic, cartes des 5 fresques, digicode 1010, maison jaune, digicode 092319, voiture Spider-Man) ; sous-titres source masqués par un bandeau ; crédit 2,5 s ; hook : Ferrari rose à l'écran avant 8 s. Réserves : à « la voilà » (p06) on voit le sol du garage, pas la Ferrari ; p07 image moyenne. Pas de Vicky (vidéo solo du test wesh).",
    "dossier": "videos/guides/0412_rose",
    "disposition": "grand",
    "test": "TEST WESH",
    "miniature": ("FERRARI|ROSE ?!", "voiture"),
    "miniature_image": ("rose", 58.0),
    "miniature_y": 650,
    "clips": {
        "rose": (T + "diez.gg_7713699897815452950.mp4", 0, 1920, None, "diez.gg"),
        "maison": (T + "mislead_7714492503608560909.mp4", 0, 1480, None, "mislead"),
    },
    "masques": {"rose": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de diez.gg et mislead"],
    "hashtags": "#GTA6 #GTA6Secret",
    "commentaire": "Tu l'as eue avant le chapitre 4, ou c'est trop tard pour toi ? 😭👇",
    "tags": "GTA 6, GTA 6 Ferrari rose, GTA 6 Testarossa, GTA 6 Snapmatic, GTA 6 fresques, GTA 6 code 1010, GTA 6 manquable, "
            "GTA 6 chapitre 4, GTA 6 garage secret, GTA 6 Key Lento, GTA 6 Spider-Man, GTA 6 français, Leonida Live, Sunny",
    "description": """Tu as entendu parler de la Ferrari rose de GTA 6 mais tu ne sais pas comment l'obtenir ? Cinq photos de fresques, un garage à code, et elle est à toi. Attention : c'est manquable, il faut le faire avant le chapitre 4. En bonus, un autre garage secret à code, accessible dès le début du jeu.

Les infos viennent de joueurs et peuvent changer avec une mise à jour. Rien n'est confirmé par Rockstar.""",
    "segments": [
        {"id": "p01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("rose", 55.3, 61.8), ("rose", 5.4, 11.6)],
         "texte": "Wesh la team ! Regarde-moi cette Ferrari Testarossa rose. Gratuite, à ton nom direct. Mais si tu passes le chapitre quatre sans la prendre, c'est fini, frérot. Pour toujours.",
         "cartes": [(None, "Manquable", "FERRARI|ROSE", "Avant le chapitre 4", "alerte", "rose")]},
        {"id": "p02", "chapitre": "Le post secret", "pause": 1.0,
         "extraits": [("rose", 0.0, 5.4), ("rose", 5.4, 11.6)],
         "texte": "Ouvre ton téléphone, va sur Snapmatic, et cherche le post du compte mille dix. Dans les commentaires : cinq fresques à prendre en photo. Tu les as toutes, la Ferrari est à toi. Si ça t'aide, abonne-toi, ça nous motive grave.",
         "cartes": [(None, "Étape 1", "LE POST|1010", "Sur Snapmatic", "oeil", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "p03", "chapitre": "Les 5 fresques", "pause": 1.0,
         "extraits": [("rose", 13.5, 18.0), ("rose", 18.0, 24.0)],
         "texte": "Fresque un : Southdale County. Passe entre les deux immeubles, prends l'ascenseur jusqu'au toit, puis les escaliers tout en haut. Clic, photo.",
         "cartes": [(None, "Fresque 1", "SOUTHDALE|COUNTY", "Ascenseur + escaliers", "carte", "cyan")]},
        {"id": "p04", "chapitre": "Les 5 fresques", "pause": 1.0,
         "extraits": [("rose", 24.0, 30.3), ("rose", 30.3, 35.8)],
         "texte": "Fresque deux : l'immeuble juste au nord. Accueil, à gauche, et toit. Fresque trois : North Vice Beach. Monte sur le toit, la fresque est sur l'immeuble d'en face. Tranquille.",
         "cartes": [(None, "Fresques 2 et 3", "AU NORD|+ VICE BEACH", "Toujours par le toit", "carte", "jaune")]},
        {"id": "p05", "chapitre": "Les 5 fresques", "pause": 1.0,
         "extraits": [("rose", 37.3, 42.8), ("rose", 42.8, 49.8)],
         "texte": "Quatre : la gare de Crosstown. Et là, piège : mets-toi pile sur la marque au sol, sinon la photo compte pas. Cinq : Rockridge. Ascenseur jusqu'au dernier étage, et la fresque est sur l'immeuble rond.",
         "cartes": [(None, "Fresques 4 et 5", "CROSSTOWN|+ ROCKRIDGE", "Pile sur la marque !", "alerte", "rouge")]},
        {"id": "p06", "chapitre": "Le garage", "pause": 1.0,
         "extraits": [("rose", 49.8, 55.3), ("rose", 55.3, 61.8)],
         "texte": "Après la cinquième, tu reçois un message avec l'adresse d'un garage. Tu tapes le code mille dix, la porte s'ouvre, et la voilà. En plus, le garage est pour toi. C'est carré.",
         "cartes": [(None, "Le code", "1010", "Le garage est offert", "cadenas", "vert")]},
        {"id": "p07", "chapitre": "Le garage", "pause": 1.0,
         "extraits": [("rose", 61.8, 68.8), ("rose", 68.8, 75.8)],
         "texte": "Tu vois pas le post ? T'inquiète. D'après le joueur, il apparaît vers la moitié de l'histoire. Fais deux, trois missions, ou recharge ta partie. Mais jamais le chapitre quatre avant.",
         "cartes": [(None, "Pas de post ?", "VERS 50 %|DU JEU", "Recharge la partie", "oeil", "jaune")]},
        {"id": "p08", "chapitre": "Bonus : le garage Spider-Man", "pause": 1.0,
         "extraits": [("maison", 9.4, 13.3), ("maison", 13.3, 20.3)],
         "texte": "Bonus, et celui-là, tu l'as dès le début. À Key Lento, tout au nord-est, juste avant le pont : la grande maison jaune. Elle est ouverte, y a personne. Juste un petit chien.",
         "cartes": [(None, "Bonus", "MAISON|JAUNE", "Key Lento, avant le pont", "carte", "cyan")]},
        {"id": "p09", "chapitre": "Bonus : le garage Spider-Man", "pause": 1.0,
         "extraits": [("maison", 43.1, 52.4), ("maison", 52.4, 57.1)],
         "texte": "Derrière la maison, le garage. Code : zéro, neuf, deux, trois, un, neuf. Et dedans, une voiture rouge aux couleurs de Spider-Man. Traqueur standard, et elle se revend douze mille dollars. Moi je la garde, elle est trop stylée.",
         "cartes": [(None, "Le code", "092319", "Voiture Spider-Man", "cadenas", "vert")]},
        {"id": "p10", "chapitre": "Bonus : le garage Spider-Man", "pause": 3.5,
         "extraits": [("rose", 55.3, 61.8), ("maison", 52.4, 57.1)],
         "texte": "Alors, t'as eu la Ferrari rose avant le chapitre quatre, ou c'est trop tard pour toi ? Dis-moi tout en commentaire, je juge pas. Enfin, un peu. Abonne-toi si ça t'a aidé, ça nous encourage à continuer. Bisous la team !",
         "cartes": [(None, "Question du jour", "TU L'AS|EUE ?", "Ou trop tard ?", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_rose", "titre": "FERRARI ROSE|MANQUABLE", "segments": ["p01", "p02", "p06"],
         "titre_yt": "GTA 6 : la FERRARI ROSE que tu peux perdre pour toujours 😱 #shorts",
         "description": "Post 1010 sur Snapmatic, 5 fresques, code 1010. Avant le chapitre 4 ! (TEST WESH)"},
    ],
}
