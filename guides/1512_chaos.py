"""Guide (~2 min 15) : le chaos de GTA 6 — un contrôle de police avec un basketteur qui finit en carambolage géant au
carrefour, et le tracteur-épandeur de fumier lâché au milieu des vacanciers de la plage de Vice City. Duo Sunny/Vicky.
Deux Shorts humour : « Ça dégénère en 10 secondes » et « Les vacanciers vont s'en souvenir ».

Sources : EJayWalker (Instagram : joueur en sweat avec un ballon de basket, policier, voiture qui démarre en trombe, camionnette
de la poste, carrefour bloqué, piétons au sol, lancer de ballon) ; Velldra (Instagram : tracteur avec épandeur de fumier sur la
plage de Vice City, parasols, touristes, poste de secours, voitures de police). Vidéos d'humour : on décrit ce qu'on voit, sans
donner de méthode.
"""

I = "extraits/instagram/1512/"

GUIDE = {
    "titre": "GTA 6 : tout DÉGÉNÈRE en 10 secondes… même la police est perdue ?!",
    "revue": "",
    "dossier": "videos/guides/1512_chaos",
    "disposition": "grand",
    "miniature": ("CHAOS|TOTAL", "alerte"),
    "miniature_image": ("esc", 44.0),
    "miniature_y": 760,
    "clips": {
        "esc": (I + "ig_DgrEhDIgq3M.mp4", 240, 1680, None, "EJayWalker"),
        "vac": (I + "ig_DgpOpc_MUVw.mp4", 215, 1720, None, "Velldra"),
    },
    "masques": {},
    "sources_noms": ["vidéos Instagram de EJayWalker et Velldra"],
    "hashtags": "#GTA6 #GTA6Drole",
    "commentaire": "Le carambolage du basketteur ou le tracteur à fumier ? Team Sunny ou team Vicky ? 🏀👇",
    "tags": "GTA 6, GTA 6 drôle, GTA 6 chaos, GTA 6 fail, GTA 6 police, GTA 6 carambolage, GTA 6 plage, GTA 6 Vice Beach, "
            "GTA 6 tracteur, GTA 6 fumier, GTA 6 vacanciers, GTA 6 moments drôles, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu crois que GTA 6 est un jeu calme quand tu ne fais rien ? Une simple discussion avec un policier peut finir en carambolage géant, et un tracteur sur la plage peut ruiner les vacances de tout Vice City. Les deux moments les plus fous de la semaine, en images du jeu.

Moments filmés par des joueurs.""",
    "segments": [
        {"id": "c01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("esc", 44.0, 47.0), ("vac", 3.0, 6.0), ("esc", 20.0, 23.0)],
         "texte": "Un contrôle de police qui finit en carambolage géant. Et des vacanciers arrosés de fumier. Bienvenue dans le chaos de GTA 6.",
         "cartes": [(None, "Chaos", "ÇA|DÉGÉNÈRE", "En dix secondes", "alerte", "rouge")]},
        {"id": "c02", "chapitre": "Le basketteur", "pause": 1.0, "voix": "vicky",
         "extraits": [("esc", 0.0, 3.0), ("esc", 3.5, 6.5), ("esc", 8.0, 11.0)],
         "texte": "Ça commence par rien. Un gars en sweat, son ballon de basket sous le bras, croise un policier au milieu de la rue.",
         "cartes": [(None, "Au départ", "UN BALLON|+ UN FLIC", "Rien de grave", "oeil", "cyan")]},
        {"id": "c03", "chapitre": "Le basketteur", "pause": 1.0,
         "extraits": [("esc", 12.0, 15.0), ("esc", 16.0, 19.0), ("esc", 20.0, 23.5)],
         "texte": "Le policier lui fait la leçon. Une voiture démarre en trombe juste à côté, le flic court… et une camionnette de la poste s'en mêle.",
         "cartes": [(None, "Et puis…", "ÇA PART|EN VRILLE", "Voiture + camionnette", "alerte", "jaune")]},
        {"id": "c04", "chapitre": "Le basketteur", "pause": 1.0, "voix": "vicky",
         "extraits": [("esc", 26.0, 29.0), ("esc", 30.0, 33.0), ("esc", 40.0, 43.0)],
         "texte": "Quelques secondes plus tard, tout le carrefour est bloqué : voiture de police, camionnette, voitures de sport, et des piétons par terre.",
         "cartes": [(None, "Bilan", "CARREFOUR|BLOQUÉ", "En dix secondes", "alerte", "rouge")]},
        {"id": "c05", "chapitre": "Le basketteur", "pause": 1.0,
         "extraits": [("esc", 44.0, 47.0), ("esc", 47.0, 49.0), ("esc", 49.0, 52.0)],
         "texte": "Et lui ? Il reste planté au bord du trottoir, avec son ballon. Il finit même par tenter un tir. L'essentiel, c'est le basket.",
         "cartes": [(None, "Le coupable", "IL S'EN|FICHE", "Il tire au panier", "ok", "vert")]},
        {"id": "c06", "chapitre": "La plage", "pause": 1.0, "voix": "vicky",
         "extraits": [("vac", 0.0, 3.0), ("vac", 18.0, 21.0)],
         "texte": "Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre. Et maintenant, direction la plage.",
         "cartes": [("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "c07", "chapitre": "La plage", "pause": 1.0,
         "extraits": [("vac", 3.0, 6.0), ("vac", 9.0, 12.0), ("vac", 13.0, 16.0)],
         "texte": "Sur la plage de Vice City, un joueur prend un tracteur avec un épandeur à fumier. Et il roule en plein milieu des serviettes.",
         "cartes": [(None, "Sur la plage", "TRACTEUR|À FUMIER", "Au milieu des serviettes", "voiture", "jaune")]},
        {"id": "c08", "chapitre": "La plage", "pause": 1.0, "voix": "vicky",
         "extraits": [("vac", 21.0, 24.0), ("vac", 27.0, 30.0), ("vac", 33.0, 36.0)],
         "texte": "Le fumier vole partout : sur les parasols, sur les vacanciers, jusqu'au bord de l'eau. Les touristes de GTA 6 vont s'en souvenir.",
         "cartes": [(None, "Les vacanciers", "ARROSÉS", "Jusqu'au bord de l'eau", "alerte", "rouge")]},
        {"id": "c09", "chapitre": "La plage", "pause": 1.0,
         "extraits": [("vac", 45.0, 48.0), ("vac", 54.0, 57.0), ("vac", 57.0, 60.0)],
         "texte": "Il fonce dans les parasols, jusqu'au poste des maîtres-nageurs. Moi, je reste sur ma serviette, merci.",
         "cartes": [(None, "Rien ne l'arrête", "LES|PARASOLS", "Et le poste de secours", "alerte", "jaune")]},
        {"id": "c10", "chapitre": "La plage", "pause": 1.0, "voix": "vicky",
         "extraits": [("vac", 72.0, 75.0), ("vac", 81.0, 84.0), ("vac", 84.0, 87.0)],
         "texte": "La police débarque sur le sable… mais le tracteur continue, et les vacanciers courent dans tous les sens.",
         "cartes": [(None, "La police", "DÉBORDÉE", "Le tracteur continue", "ok", "vert")]},
        {"id": "c11", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("esc", 44.0, 47.0), ("vac", 27.0, 30.0), ("esc", 30.0, 33.0)],
         "texte": "Alors : le carambolage du basketteur, ou le tracteur à fumier ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "BASKET OU|TRACTEUR ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_degenere", "titre": "ÇA DÉGÉNÈRE|EN 10 SECONDES", "segments": ["c02", "c03", "c04", "c05"],
         "titre_yt": "GTA 6 : je ne m'attendais pas à ce que ça dégénère aussi vite 😳 #shorts",
         "description": "Un ballon de basket, un policier… et dix secondes plus tard, tout le carrefour est bloqué.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1512_chaos"},
        {"nom": "short_vacanciers", "titre": "LES VACANCIERS VONT|S'EN SOUVENIR", "segments": ["c07", "c08", "c09", "c10"],
         "titre_yt": "GTA 6 : les vacanciers de Vice City vont s'en souvenir 😂💩 #shorts",
         "description": "Un tracteur-épandeur à fumier lâché au milieu de la plage de Vice City.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1512_chaos"},
    ],
}
