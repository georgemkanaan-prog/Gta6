"""Guide (~5 min) : GTA 6 — la base militaire Mile Zero Air Station (entrer, voler le jet ou le tank, s'en sortir) + le
tank GRATUIT du bunker du président. Sunny + Vicky (pilier BASES MILITAIRES, « où + comment »).

Sources croisées : guides écrits (Mile Zero Air Station, Goose Key, sud-ouest du comté de Mariana ; tremplin au sud-est,
moto + gilet pare-balles ; bateau côté ouest ; hélicoptère de l'héliport d'en face ; portail = 4 étoiles ; jet P-996 Lazer
au nord, tank au sud ; étoiles : 2 à l'entrée puis 5, selon les guides ; s'éloigner sans repasser au-dessus), mrsprunkgta
(5 étoiles, 2e jet, fuite au ras de l'eau), 1deflay et mislead (bunker du président : codes 010317, 2975, 08535).
"""

T = "extraits/tiktok/0312/"

GUIDE = {
    "titre": "GTA 6 : Ne vole PAS de jet à la base militaire avant d'avoir vu ça (+ un tank gratuit)",
    "dossier": "videos/guides/0312_base",
    "disposition": "grand_gauche",            # variété de mise en page : présentatrice à gauche
    "miniature": ("NE FAIS|PAS ÇA !", "alerte"),
    "miniature_image": ("jet", 2.0),
    "miniature_y": 600,
    "clips": {
        "jet": (T + "mrsprunkgta_7713631198177742093.mp4", 0, 1920, None, "mrsprunkgta"),
        "bunker": (T + "1deflay_7712087463501630734.mp4", 0, 1920, None, "1deflay"),
        "tank": (T + "mislead_7710786388047744269.mp4", 0, 1920, None, "mislead"),
    },
    "sources_noms": ["vidéos TikTok de mrsprunkgta, 1deflay et mislead", "guides écrits sur Mile Zero Air Station"],
    "hashtags": "#GTA6 #GTA6BaseMilitaire",
    "commentaire": "Jet ou tank ? Et tu as réussi à semer les 5 étoiles ? Raconte ta méthode 👇",
    "tags": "GTA 6, GTA 6 base militaire, GTA 6 Mile Zero, GTA 6 jet, GTA 6 avion de chasse, GTA 6 tank, GTA 6 bunker, "
            "GTA 6 président, GTA 6 codes bunker, GTA 6 avis de recherche, GTA 6 5 étoiles, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu as foncé dans la base militaire de GTA 6 et tu t'es fait abattre en dix secondes ? Voici comment entrer à Mile Zero Air Station, choisir entre le jet et le tank, et semer les cinq étoiles. En bonus : un tank gratuit, à garder pour toujours, dans le bunker secret du président, avec tous les codes.

Le nombre d'étoiles varie selon les guides : on te le dit. Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "b01", "chapitre": "Intro", "pause": 0.6,
         "extraits": [("jet", 16.0, 20.0), ("jet", 24.0, 29.0)],
         "texte": "Tu voles un avion de chasse, et dix secondes plus tard : cinq étoiles, un deuxième jet dans ton dos, et ton moteur en feu. Ne vole pas de jet à la base militaire avant d'avoir vu ça. Et reste jusqu'au bout : il existe un tank gratuit, sans une seule étoile.",
         "cartes": [(None, "Pilier bases militaires", "NE FAIS|PAS ÇA !", "Avant de voler un jet", "alerte", "rouge")]},
        {"id": "b02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("jet", 0.0, 8.0), ("bunker", 0.0, 5.4)],
         "texte": "Ici Vicky, en direct de la rue. Enfin, de derrière un grillage militaire. La base s'appelle Mile Zero Air Station. Elle est à Goose Key, au sud-ouest du comté de Mariana. C'est la seule base militaire du jeu, et elle est gardée jour et nuit.",
         "cartes": [(None, "Où", "MILE ZERO|AIR STATION", "Goose Key, sud-ouest", "carte", "cyan")]},
        {"id": "b03", "chapitre": "Entrer dans la base", "pause": 1.5,
         "extraits": [("jet", 0.0, 4.0), ("jet", 39.0, 43.0)],
         "texte": "Trois façons d'entrer. La plus connue : le tremplin, au coin sud-est. Prends une moto, plus facile à faufiler entre les barrières qu'une voiture, et mets un gilet pare-balles. Tu passes la clôture d'un seul saut. Si cette astuce t'aide, abonne-toi : ça nous motive à continuer.",
         "cartes": [(None, "Entrée 1", "TREMPLIN|SUD-EST", "Moto + gilet pare-balles", "manette", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "b04", "chapitre": "Entrer dans la base", "pause": 1.5, "voix": "vicky",
         "extraits": [("jet", 33.0, 39.0), ("jet", 43.0, 50.0)],
         "texte": "Deuxième façon, la plus discrète : par la mer. Tu accostes côté ouest, tu neutralises les gardes, et tu passes la clôture. Troisième façon, pour les pressés : l'hélicoptère posé sur l'héliport, juste en face, et tu entres en volant bas. Et surtout pas par le portail : c'est quatre étoiles d'un coup.",
         "cartes": [(None, "Entrées 2 et 3", "BATEAU|OU HÉLICO", "Jamais le portail !", "alerte", "jaune")]},
        {"id": "b05", "chapitre": "Jet ou tank ?", "pause": 1.5,
         "extraits": [("jet", 8.0, 16.0), ("tank", 121.0, 127.0)],
         "texte": "Choisis avant d'entrer, pas une fois dedans. Au nord, la piste, avec le jet, le P-996 Lazer : mitrailleuse et missiles. Au sud, le tank. Et sache-le : dès que tu passes la clôture, les soldats tirent. Selon les guides, tu prends deux étoiles en entrant, et cinq dès que tu roules avec le jet.",
         "cartes": [(None, "Le choix", "JET AU NORD|TANK AU SUD", "Décide avant d'entrer", "carte", "cyan")]},
        {"id": "b06", "chapitre": "Semer les 5 étoiles", "pause": 1.5, "voix": "vicky",
         "extraits": [("jet", 16.0, 24.0), ("jet", 24.0, 33.0)],
         "texte": "Le plus dur commence en l'air. Deux avions te prennent en chasse, et décoller n'efface pas ton avis de recherche. Erreur numéro un : repasser au-dessus de la base. Éloigne-toi tout droit de la zone. Un joueur a réussi en plongeant au ras de l'eau, entre les îles, jusqu'à les perdre.",
         "cartes": [(None, "Erreur n°1", "NE REVIENS|PAS", "Pars tout droit", "alerte", "rouge")]},
        {"id": "b07", "chapitre": "Semer les 5 étoiles", "pause": 1.5,
         "extraits": [("jet", 43.0, 50.0), ("jet", 50.0, 56.0)],
         "texte": "Autre méthode citée par un guide : monter très haut au-dessus du centre-ville, laisser les jets te suivre, puis sauter en parachute sur les gratte-ciel et te cacher. Et avec le tank, sors par la petite rampe, du côté opposé au monticule de terre. Ensuite, sors du champ de vision de la police.",
         "cartes": [(None, "Méthode", "PARACHUTE|SUR LES TOITS", "Puis cache-toi", "oeil", "jaune")]},
        {"id": "b08", "chapitre": "Le tank gratuit du président", "pause": 1.5, "voix": "vicky",
         "extraits": [("bunker", 5.4, 11.0), ("tank", 15.0, 20.0)],
         "texte": "Et maintenant, le secret. Un tank à garder pour toujours, sans une étoile. Il est dans le bunker secret du président. Pour commencer, trouve un homme ivre, assis près d'une petite estrade, et écoute-le jusqu'au bout. Ne te moque pas de lui.",
         "cartes": [(None, "Le secret", "TANK|GRATUIT", "Le bunker du président", "ok", "vert")]},
        {"id": "b09", "chapitre": "Le tank gratuit du président", "pause": 1.5, "voix": "vicky",
         "extraits": [("bunker", 18.6, 25.0), ("bunker", 25.0, 32.6)],
         "texte": "Il t'envoie chez lui, au bas de Little Cuba : l'appartement au drapeau cubain. Au mur, un plan du bunker, et un enregistrement avec un code : zéro, un, zéro, trois, un, sept. Puis direction Sharktooth Island, d'après un des joueurs, et tu tapes ce code sur la porte du bunker.",
         "cartes": [(None, "Code 1", "010317", "Porte du bunker", "cadenas", "jaune")]},
        {"id": "b10", "chapitre": "Le tank gratuit du président", "pause": 1.5,
         "extraits": [("bunker", 42.3, 47.5), ("bunker", 55.3, 62.2)],
         "texte": "Dedans, tourne à droite et rallume le courant. Puis le bureau du président : assieds-toi dans son fauteuil, fouille le tiroir et décroche le téléphone. Un appareil sonne dans une autre pièce : écoute l'enregistrement, reviens au bureau, et lis le document du tiroir.",
         "cartes": [(None, "Dans le bunker", "COURANT|PUIS BUREAU", "Fauteuil, tiroir, téléphone", "oeil", "cyan")]},
        {"id": "b11", "chapitre": "Le tank gratuit du président", "pause": 1.5,
         "extraits": [("bunker", 63.2, 72.2), ("bunker", 72.2, 79.4)],
         "texte": "Le coffre s'ouvre avec deux, neuf, sept, cinq. Dedans, un pistolet légendaire et une photo. Retourne-la : il y a un mot, Obsess. Le dernier code est à une trappe au sol, à gauche de Big Pine : zéro, huit, cinq, trois, cinq. Descends l'échelle : le tank est à toi.",
         "cartes": [(None, "Codes 2 et 3", "2975|08535", "Coffre, puis trappe", "cadenas", "vert")]},
        {"id": "b12", "chapitre": "Le tank gratuit du président", "pause": 4.0, "voix": "vicky",
         "extraits": [("tank", 140.0, 147.0), ("jet", 39.0, 43.0)],
         "texte": "Alors, Sunny, jet ou tank ? Moi, je prends le tank du président : zéro étoile et il est à moi pour toujours. Et toi, team jet ou team tank ? Dis-le en commentaire. Si cette vidéo t'a aidé, abonne-toi : ça nous encourage à continuer, avec des vidéos GTA 6 tous les jours. Ici Vicky, à demain sur Leonida Live.",
         "cartes": [(None, "Question du jour", "JET OU|TANK ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_jet", "titre": "NE VOLE PAS|CE JET !", "segments": ["b01", "b06"],
         "titre_yt": "GTA 6 : ne vole PAS de jet avant d'avoir vu ça ✈️ #shorts",
         "description": "5 étoiles, 2 jets dans ton dos… L'erreur à ne pas faire, et comment entrer dans la base sans te faire abattre : dans la vidéo complète."},
        {"nom": "short_tank", "titre": "UN TANK|GRATUIT", "segments": ["b08", "b09", "b11"],
         "titre_yt": "GTA 6 : un TANK gratuit dans le bunker du président (codes) 🪖 #shorts",
         "description": "Codes 010317, 2975 et 08535 : le tank du président, à garder pour toujours, sans une étoile."},
    ],
}
