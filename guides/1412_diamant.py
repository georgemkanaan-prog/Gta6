"""Guide (~2 min 30) : la montre en DIAMANTS à 1,2 million de dollars posée sur un BALCON (villa gardée), le coffre au code
1976 et l'AMG chromée ; puis l'astuce de braquage pour bloquer les flics. Duo Sunny/Vicky. Deux Shorts : la montre (luxe + prix
+ lieu insolite) et « Ne braque PAS avant d'avoir vu ça ».

Sources : diez.gg (TikTok : villa gardée sur une île de Vice City, grille, garde, toit par l'arrière du garage, balcon, montre
en diamants à plus de 1,2 M$ sur la table ; deuxième villa : chambre du docteur (drogue ~5 000 $), post-it du code 1976 sur le
portable du garde, coffre ~20 000 $, Mercedes AMG chromée rouge et argent au garage du fond, ~150 000 $ de butin au total) ;
mislead (TikTok : bloquer chaque porte d'entrée d'une banque Fleeca avec des véhicules, entrer par l'arrière masqué, casser
la caméra, code de sécurité, coffre, plus de 50 000 $, les flics restent dehors). Lieu exact de l'île non nommé dans la source :
on reste vague à l'oral.
"""

T = "extraits/tiktok/1412/"

GUIDE = {
    "titre": "GTA 6 : une montre en DIAMANTS à 1,2 M$… sur un BALCON ?!",
    "revue": "Revu image par image : vrais extraits sur 10/10 segments (villa, toit, balcon et montre en diamants, post-it 1976, coffre, AMG chromée ; banque Fleeca bloquée par des véhicules, entrée par derrière, coffre, flics dehors). Légendes et montant incrustés de la source masqués ou évités, filigrane masqué. Lèvres OK 10/10, Vicky présente. Abonnement à ~51 s et en fin. Shorts montre (luxe + prix + balcon) et « Ne braque pas » : hook dès 0 s, un seul appel final, renvoi au guide, boucle.",
    "dossier": "videos/guides/1412_diamant",
    "disposition": "grand",
    "miniature": ("1,2 M$|?!", "alerte"),
    "miniature_image": ("dz", 28.5),
    "miniature_y": 820,
    "clips": {
        "dz": (T + "diez.gg_7716666188490673430.mp4", 0, 1920, None, "diez.gg"),
        "cops": (T + "mislead_7716454478722895134.mp4", 0, 1450, None, "mislead"),
    },
    "masques": {"dz": [(640, 770)], "cops": [(300, 470)]},
    "sources_noms": ["vidéos TikTok de diez.gg et mislead"],
    "hashtags": "#GTA6 #GTA6Montre",
    "commentaire": "La montre à 1,2 M$ ou la banque sans flics ? Team Sunny ou team Vicky ? 💎👇",
    "tags": "GTA 6, GTA 6 montre diamant, GTA 6 montre 1 million, GTA 6 objet de luxe, GTA 6 villa, GTA 6 code coffre 1976, "
            "GTA 6 AMG chromée, GTA 6 braquage banque, GTA 6 bloquer la police, GTA 6 Fleeca, GTA 6 argent, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu cherches les objets les plus chers de GTA 6 ? Une montre en diamants à plus de 1,2 million de dollars attend sur la table d'un balcon. On te montre comment y monter, le code d'un coffre, une AMG chromée cachée, et l'astuce pour braquer une banque sans que la police puisse entrer.

Astuces trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "d01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("dz", 28.5, 31.0), ("dz", 25.0, 28.0), ("dz", 7.5, 9.5)],
         "texte": "Une montre en diamants à un million deux cent mille dollars. Posée sur la table d'un balcon. Et personne ne la surveille.",
         "cartes": [(None, "Luxe", "1,2 M$", "Sur un balcon", "alerte", "rouge")]},
        {"id": "d02", "chapitre": "La montre", "pause": 1.0, "voix": "vicky",
         "extraits": [("dz", 32.0, 34.5), ("dz", 14.5, 17.0), ("dz", 0.5, 3.0)],
         "texte": "Direction une villa gardée, sur une petite île chic de Vice City. Saute la grille, et occupe-toi du garde.",
         "cartes": [(None, "Où ?", "LA VILLA", "Sur une île chic", "carte", "jaune")]},
        {"id": "d03", "chapitre": "La montre", "pause": 1.0,
         "extraits": [("dz", 18.0, 21.0), ("dz", 21.5, 24.5), ("dz", 25.0, 28.0), ("dz", 28.5, 31.0)],
         "texte": "À gauche, derrière le garage, grimpe sur le toit. Fais le tour, et laisse-toi tomber sur le balcon. Sur la table : la montre la plus rare du jeu.",
         "cartes": [(None, "Étape 1", "PAR LE|TOIT", "Puis le balcon", "oeil", "cyan")]},
        {"id": "d04", "chapitre": "Le coffre", "pause": 1.0, "voix": "vicky",
         "extraits": [("dz", 35.5, 38.5), ("dz", 42.5, 45.5), ("dz", 49.5, 52.5)],
         "texte": "Plus loin, une autre villa. Dans la chambre du docteur, de la drogue pour cinq mille dollars. Et sur l'ordinateur du garde, un post-it : le code du coffre, un, neuf, sept, six.",
         "cartes": [(None, "Le code", "1976", "Sur un post-it", "alerte", "jaune")]},
        {"id": "d05", "chapitre": "Le coffre", "pause": 1.0,
         "extraits": [("dz", 56.5, 59.5), ("dz", 74.0, 77.0), ("dz", 84.5, 88.0)],
         "texte": "Vingt mille dollars dans le coffre. Et au garage du fond : une Mercedes AMG chromée, rouge et argent, que presque personne n'a trouvée.",
         "cartes": [(None, "Bonus", "AMG|CHROMÉE", "Au garage du fond", "voiture", "vert")]},
        {"id": "d06", "chapitre": "Le coffre", "pause": 1.0, "voix": "vicky",
         "extraits": [("dz", 84.5, 88.0), ("dz", 28.5, 31.0), ("dz", 77.5, 80.0)],
         "texte": "Total : plus de cent cinquante mille dollars de butin, en cinq minutes. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Total", "150 000 $", "En cinq minutes", "ok", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "d07", "chapitre": "Braquer sans flics", "pause": 1.0,
         "extraits": [("cops", 20.0, 23.0), ("cops", 30.0, 33.0), ("cops", 35.0, 38.0)],
         "texte": "Et si tu braques une banque, ne le fais pas sans ce truc. Gare une voiture devant chaque porte d'entrée. Les flics ne pourront plus rentrer.",
         "cartes": [(None, "Avant de braquer", "BLOQUE|LES PORTES", "Une voiture par porte", "alerte", "rouge")]},
        {"id": "d08", "chapitre": "Braquer sans flics", "pause": 1.0, "voix": "vicky",
         "extraits": [("cops", 40.0, 43.0), ("cops", 45.0, 48.0), ("cops", 60.0, 63.0)],
         "texte": "La porte de côté aussi, avec une camionnette. Pas besoin que ce soit parfait. Ensuite, passe par derrière, masque sur le visage, et casse la caméra.",
         "cartes": [(None, "Étape 2", "PAR|DERRIÈRE", "Masque + caméra cassée", "oeil", "cyan")]},
        {"id": "d09", "chapitre": "Braquer sans flics", "pause": 1.0,
         "extraits": [("cops", 55.0, 57.5), ("cops", 65.0, 68.0), ("cops", 95.0, 99.0), ("cops", 150.0, 153.0)],
         "texte": "Code de la sécurité, coffre ouvert : plus de cinquante mille dollars. Et les flics arrivent… et restent dehors. Ils ne sautent même pas par-dessus les voitures.",
         "cartes": [(None, "Résultat", "50 000 $", "Flics bloqués dehors", "ok", "vert")]},
        {"id": "d10", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("dz", 28.5, 31.0), ("cops", 150.0, 153.0), ("dz", 84.5, 88.0)],
         "texte": "Alors : la montre à un million deux, ou la banque sans flics ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "MONTRE OU|BANQUE ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_montre", "titre": "MONTRE À 1,2 M$|SUR UN BALCON", "segments": ["d01", "d02", "d03"],
         "titre_yt": "GTA 6 : une montre en diamants à 1 200 000 $ sur un BALCON 💎 #shorts",
         "description": "La villa gardée, le toit, le balcon : la montre la plus chère du jeu t'attend sur une table.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1412_diamant"},
        {"nom": "short_braque", "titre": "NE BRAQUE PAS|AVANT ÇA", "segments": ["d07", "d08", "d09"],
         "titre_yt": "GTA 6 : ne braque PAS de banque avant d'avoir vu ça 🚔 #shorts",
         "description": "Une voiture devant chaque porte, et la police ne peut plus entrer pendant ton braquage.",
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1412_diamant"},
    ],
}
