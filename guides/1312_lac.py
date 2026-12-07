"""Guide (~2 min) : vider un lac entier dans GTA 6 pour trouver une arme unique (secret visuel). Duo Sunny/Vicky.

Sources : mislead (TikTok : barrage de Dawson, réserve de Calaga, venir SEUL, toit du bâtiment de contrôle, panneau sur
« bas », levier, jusqu'à 5 jours de jeu d'attente, rive sud-ouest : break, bagages, pistolet unique Patriarch DRX + chapeau,
alligators) ; weissstudiode (TikTok : plonger ne sert à rien, on ne voit rien ; 6-7 jours de jeu ; voiture qui était sous l'eau,
DRX avec viseur point rouge, compensateur et lampe ; le lac se remplit de nouveau en remettant le niveau sur haut).
"""

T = "extraits/tiktok/1312/"

GUIDE = {
    "titre": "GTA 6 : ne plonge PAS dans ce lac avant d'avoir vu ça ?!",
    "revue": "✅ vrais extraits sur 8/8 segments (eau trouble, barrage de Dawson, toit et lucarne, panneau du niveau, lac à sec, voiture engloutie, pistolet Patriarch DRX) ; titre « DRAIN THIS LAKE » de la source repéré en fin de l08 → remplacé, re-rendu ; plan de nuit trop sombre remplacé ; filigrane et popup Follow masqués/évités, sous-titres source coupés (cadrage) ; lèvres OK 8/8 ; abonnement l06 (~45 s) + l08 ; 1 min 58. Short lac : « ne plonge pas » dès 0 s, voix de Misha, fin renvoi guide + abonnement + boucle.",
    "dossier": "videos/guides/1312_lac",
    "disposition": "grand",
    "miniature": ("LAC VIDÉ|?!", "alerte"),
    "miniature_image": ("weiss", 84.0),
    "miniature_y": 300,
    "clips": {
        "lac": (T + "mislead_7716027471765703950.mp4", 0, 1450, None, "mislead"),
        "weiss": (T + "weissstudiode_7716282219756637473.mp4", 0, 900, None, "weissstudiode"),
    },
    "masques": {"lac": [(300, 470)]},
    "sources_noms": ["vidéos TikTok de mislead et weissstudiode"],
    "hashtags": "#GTA6 #GTA6Secret",
    "commentaire": "5 jours d'attente pour un pistolet unique : ça vaut le coup ? Team Sunny ou team Vicky ? 🌊👇",
    "tags": "GTA 6, GTA 6 lac, GTA 6 vider le lac, GTA 6 barrage, GTA 6 Dawson, GTA 6 Patriarch DRX, GTA 6 arme unique, "
            "GTA 6 secret, GTA 6 easter egg, GTA 6 pistolet rare, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Dans GTA 6, tu peux vider un lac entier… et ce qui dort au fond, personne ne l'a vu en plongeant. On te montre le barrage, le levier, combien de temps attendre, et où trouver le pistolet unique caché sous l'eau.

Secret trouvé par des joueurs : une mise à jour peut le changer.""",
    "segments": [
        {"id": "l01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("weiss", 77.0, 83.0), ("lac", 47.0, 50.0)],
         "texte": "Ce lac, tu peux le vider entièrement. Et au fond, il y a une voiture engloutie… et une arme unique.",
         "cartes": [(None, "Secret", "LAC|VIDÉ", "Une arme au fond", "oeil", "cyan")]},
        {"id": "l02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("weiss", 14.0, 16.5), ("weiss", 17.5, 21.0)],
         "texte": "Et non, plonger ne sert à rien : l'eau est trouble, tu ne verras rien du tout. Il faut ouvrir le barrage.",
         "cartes": [(None, "Attention", "NE PLONGE|PAS", "Tu ne verras rien", "alerte", "rouge")]},
        {"id": "l03", "chapitre": "Le barrage", "pause": 1.0,
         "extraits": [("lac", 7.5, 11.0), ("lac", 12.0, 15.0), ("weiss", 24.0, 27.5)],
         "texte": "Direction le barrage de Dawson, dans la réserve de Calaga. Et viens seul : avec un partenaire, ça ne marche pas.",
         "cartes": [(None, "Où ?", "BARRAGE|DE DAWSON", "Viens seul", "carte", "jaune")]},
        {"id": "l04", "chapitre": "Le barrage", "pause": 1.0, "voix": "vicky",
         "extraits": [("lac", 15.0, 17.5), ("weiss", 28.0, 33.0)],
         "texte": "Toutes les portes sont fermées. Alors grimpe sur le toit du petit bâtiment, et passe par la lucarne.",
         "cartes": [(None, "L'entrée", "PAR LE|TOIT", "Puis la lucarne", "ok", "cyan")]},
        {"id": "l05", "chapitre": "Vider le lac", "pause": 1.0,
         "extraits": [("lac", 25.0, 29.5), ("weiss", 45.5, 49.0), ("lac", 29.6, 32.0)],
         "texte": "À l'intérieur, règle le niveau de l'eau sur bas, et tire le levier. Le barrage s'ouvre, et la rivière déborde.",
         "cartes": [(None, "Le panneau", "NIVEAU :|BAS", "Puis le levier", "ok", "vert")]},
        {"id": "l06", "chapitre": "Vider le lac", "pause": 1.0, "voix": "vicky",
         "extraits": [("lac", 32.5, 37.0), ("lac", 37.5, 41.0)],
         "texte": "Ensuite, patience : il faut cinq à sept jours dans le jeu. Va dormir chez toi plusieurs fois, et reviens. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Patience", "5 À 7|JOURS", "Va dormir chez toi", "oeil", "jaune"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "l07", "chapitre": "Le trésor", "pause": 1.0,
         "extraits": [("lac", 47.0, 51.0), ("weiss", 80.5, 84.0), ("weiss", 87.5, 91.0)],
         "texte": "Le lac est à sec. Côté sud-ouest : une vieille voiture, des bagages, un chapeau, et le pistolet unique Patriarch D R X, avec viseur et lampe. Attention aux alligators.",
         "cartes": [(None, "Le trésor", "PATRIARCH|DRX", "Arme unique", "alerte", "rose")]},
        {"id": "l08", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("weiss", 94.5, 98.0), ("weiss", 98.0, 101.5), ("weiss", 84.0, 87.0), ("weiss", 73.5, 77.0)],
         "texte": "Et pour remplir le lac à nouveau, remets simplement le niveau sur haut. Alors : une semaine d'attente pour un pistolet, ça vaut le coup ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "ÇA VAUT|LE COUP ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_lac", "titre": "NE PLONGE PAS|DANS CE LAC", "segments": ["l01", "l02", "l03", "l04", "l05"],
         "titre_yt": "GTA 6 : ne plonge PAS dans ce lac avant d'avoir vu ça 🌊 #shorts",
         "description": "Vide le lac entier avec le barrage de Dawson : au fond, une voiture engloutie et une arme unique.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1312_lac"},
    ],
}
