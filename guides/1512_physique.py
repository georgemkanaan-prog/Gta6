"""Guide (~2 min 30) : la physique folle de GTA 6 — la tour de chariots élévateurs façon Tetris, le train de remorques qui part
en l'air, et le retour du BMX qui plane (sauter d'un hélicoptère avec un BMX). Duo Sunny/Vicky. Trois Shorts : chariots
(humour), remorques (fails) et « Ne saute PAS d'un hélico avant d'avoir vu ça ».

Sources : Ali Ünlü (Instagram : chariots élévateurs empilés sur un chantier, « qui a besoin de Tetris ? » ; remorques accrochées
à la chaîne qui finissent en l'air) ; MasterAngler-PR (Instagram : BMX posé sur le flotteur d'un hélicoptère, montée au-dessus des
îles, saut, longue glissade en BMX, atterrissage sur une plage). Recherche web : plusieurs vidéos de joueurs montrent le même
« vol » en vélo (physique du jeu, pas une fonction officielle) ; on le présente comme une astuce de joueurs.
"""

I = "extraits/instagram/1512/"

GUIDE = {
    "titre": "GTA 6 : la physique est COMPLÈTEMENT folle… même un BMX vole ?!",
    "revue": "",
    "dossier": "videos/guides/1512_physique",
    "disposition": "grand",
    "miniature": ("BMX|VOLANT ?!", "alerte"),
    "miniature_image": ("bmx", 96.0),
    "miniature_y": 900,
    "clips": {
        "tet": (I + "ig_DgnCVoGiM-b.mp4", 0, 1920, None, "Ali Ünlü"),
        "rem": (I + "ig_DgMBO4VIvPg.mp4", 0, 1920, None, "Ali Ünlü"),
        "bmx": (I + "ig_DgjSjcTO_qa.mp4", 430, 1440, None, "MasterAngler-PR"),
    },
    "masques": {},
    "sources_noms": ["vidéos Instagram de Ali Ünlü et MasterAngler-PR"],
    "hashtags": "#GTA6 #GTA6Physique",
    "commentaire": "La tour de chariots, les remorques volantes ou le BMX qui plane ? Team Sunny ou team Vicky ? 🚲👇",
    "tags": "GTA 6, GTA 6 physique, GTA 6 BMX, GTA 6 BMX qui plane, GTA 6 vélo volant, GTA 6 glitch, GTA 6 hélicoptère, "
            "GTA 6 chariot élévateur, GTA 6 Tetris, GTA 6 remorque, GTA 6 fail, GTA 6 drôle, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu t'ennuies dans GTA 6 entre deux missions ? La physique du jeu permet des trucs complètement fous : empiler des chariots élévateurs comme au Tetris, envoyer un train de remorques en l'air, et surtout planer en BMX après avoir sauté d'un hélicoptère. On te montre comment.

Astuces trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "p01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("tet", 42.0, 45.0), ("rem", 32.6, 36.6), ("bmx", 92.0, 95.0)],
         "texte": "Des chariots élévateurs empilés comme au Tetris. Un convoi de remorques qui part en l'air. Et un BMX qui plane au-dessus de la mer.",
         "cartes": [(None, "Physique", "C'EST|DU DÉLIRE", "Trois preuves", "alerte", "rouge")]},
        {"id": "p02", "chapitre": "Les chariots", "pause": 1.0, "voix": "vicky",
         "extraits": [("tet", 2.0, 5.0), ("tet", 8.0, 11.0), ("tet", 14.0, 17.0)],
         "texte": "Sur ce chantier, des dizaines de chariots élévateurs. Et avec un seul, tu peux soulever tous les autres.",
         "cartes": [(None, "Sur un chantier", "CHARIOTS|ÉLÉVATEURS", "Soulève les autres", "oeil", "jaune")]},
        {"id": "p03", "chapitre": "Les chariots", "pause": 1.0,
         "extraits": [("tet", 22.0, 25.0), ("tet", 26.0, 29.0), ("tet", 38.0, 41.0), ("tet", 44.0, 47.0)],
         "texte": "Et les empiler. Un, deux, trois, quatre… une vraie tour de Tetris. Moi, au Tetris, je perds au bout de dix secondes.",
         "cartes": [(None, "Résultat", "TETRIS|GÉANT", "Quatre étages", "ok", "vert")]},
        {"id": "p04", "chapitre": "Les remorques", "pause": 1.0, "voix": "vicky",
         "extraits": [("rem", 0.0, 3.0), ("rem", 4.5, 7.5), ("rem", 15.0, 18.0)],
         "texte": "Ce joueur accroche une remorque derrière un pick-up, puis une autre, puis encore une autre. Un convoi interminable sur un chemin de terre.",
         "cartes": [(None, "Le convoi", "TRAIN DE|REMORQUES", "Accrochées à la chaîne", "voiture", "cyan")]},
        {"id": "p05", "chapitre": "Les remorques", "pause": 1.0,
         "extraits": [("rem", 21.0, 24.0), ("rem", 28.5, 32.0), ("rem", 32.6, 36.6)],
         "texte": "Il descend vérifier, il charge la dernière voiture… et là, tout le convoi part en l'air. Ça vole jusqu'au-dessus de la route.",
         "cartes": [(None, "Fail", "ÇA|DÉCOLLE", "Tout le convoi", "alerte", "jaune")]},
        {"id": "p055", "chapitre": "Les remorques", "pause": 1.0, "voix": "vicky",
         "extraits": [("tet", 40.0, 43.0), ("bmx", 60.0, 63.0)],
         "texte": "Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre. Et le meilleur arrive.",
         "cartes": [("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "p06", "chapitre": "Le BMX qui plane", "pause": 1.0,
         "extraits": [("bmx", 8.0, 11.0), ("bmx", 24.0, 27.0), ("bmx", 48.0, 51.0)],
         "texte": "Ne saute plus jamais d'un hélico sans ça : le BMX qui plane est de retour. Pose ton BMX sur le flotteur d'un hélicoptère, et décolle.",
         "cartes": [(None, "Étape 1", "BMX|+ HÉLICO", "Sur le flotteur", "oeil", "cyan")]},
        {"id": "p07", "chapitre": "Le BMX qui plane", "pause": 1.0, "voix": "vicky",
         "extraits": [("bmx", 60.0, 63.0), ("bmx", 76.0, 79.0), ("bmx", 84.0, 87.0)],
         "texte": "Monte le plus haut possible, au-dessus des îles. Puis enjambe ton vélo, et saute dans le vide.",
         "cartes": [(None, "Étape 2", "SAUTE|EN BMX", "Le plus haut possible", "alerte", "jaune")]},
        {"id": "p08", "chapitre": "Le BMX qui plane", "pause": 1.0,
         "extraits": [("bmx", 92.0, 96.0), ("bmx", 108.0, 112.0), ("bmx", 128.0, 132.0)],
         "texte": "Et au lieu de tomber comme une pierre, tu planes. Des centaines de mètres au-dessus de la mer, comme avec un parachute. Sans parachute.",
         "cartes": [(None, "Résultat", "IL|PLANE", "Au-dessus de la mer", "ok", "vert")]},
        {"id": "p09", "chapitre": "Le BMX qui plane", "pause": 1.0, "voix": "vicky",
         "extraits": [("bmx", 140.0, 144.0), ("bmx", 146.0, 150.0), ("bmx", 152.0, 156.0)],
         "texte": "Tu survoles la côte, et tu te poses tranquillement sur la plage. Sans une égratignure.",
         "cartes": [(None, "Atterrissage", "EN|DOUCEUR", "Sur la plage", "ok", "vert")]},
        {"id": "p10", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("tet", 44.0, 47.0), ("rem", 32.6, 36.6), ("bmx", 100.0, 104.0)],
         "texte": "Alors : la tour de chariots, les remorques volantes, ou le BMX qui plane ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "CHARIOTS OU|BMX ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_bmx", "titre": "NE SAUTE PAS D'UN|HÉLICO AVANT ÇA", "segments": ["p06", "p07", "p08", "p09"],
         "titre_yt": "GTA 6 : ne saute PAS d'un hélico avant d'avoir vu ça 🚲 #shorts",
         "description": "Un BMX posé sur un hélicoptère, un saut dans le vide… et tu planes au-dessus de la mer.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1512_physique"},
        {"nom": "short_tetris", "titre": "TETRIS EN|CHARIOTS ?!", "segments": ["p02", "p03"],
         "titre_yt": "GTA 6 : qui a besoin de Tetris quand on a des chariots élévateurs ? 😂 #shorts",
         "description": "Sur un chantier, un chariot élévateur soulève les autres… jusqu'à une tour de quatre étages.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1512_physique"},
        {"nom": "short_remorques", "titre": "REMORQUES|VOLANTES", "segments": ["p04", "p05"],
         "titre_yt": "GTA 6 : il accroche des remorques à la chaîne… et tout part en l'air 😱 #shorts",
         "description": "Un convoi de remorques interminable, et la physique de GTA 6 fait le reste.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1512_physique"},
    ],
}
