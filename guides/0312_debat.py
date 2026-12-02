"""Vidéo courte (~3 min) : DÉBAT Sunny contre Vicky — GTA 6, deux semaines après : génial ou décevant ?

Arguments appuyés sur des faits déjà vérifiés : sortie le 19/11 ; secrets trouvés chaque jour (Hyde Island, bunker du
président, Domestabot) ; mise à jour 1.003.000 du 30/11 avec 117 corrections (missions bloquées, plantages, météo,
avis de recherche) et sans nouveau contenu ; patchs précédents sans notes ; fausses vidéos IA ; police très dure (5 étoiles).
Le reste est de l'opinion, présentée comme telle.
"""

T = "extraits/tiktok/0312/"

GUIDE = {
    "titre": "GTA 6, 2 semaines après : GÉNIAL ou décevant ? (Sunny contre Vicky)",
    "dossier": "videos/guides/0312_debat",
    "disposition": "grand_gauche",            # variété de mise en page : présentatrice à gauche
    "miniature": ("GÉNIAL|OU DÉCEVANT ?", "alerte"),
    "miniature_image": ("jet", 30.0),
    "miniature_y": 600,
    "clips": {
        "jet": (T + "mrsprunkgta_7713631198177742093.mp4", 0, 1920, None, "mrsprunkgta"),
        "squid": (T + "diez.gg_7714803238821842198.mp4", 0, 1920, None, "diez.gg"),
        "bunker": (T + "1deflay_7712087463501630734.mp4", 0, 1920, None, "1deflay"),
        "urus": (T + "oll_ms_7710391893254786326.mp4", 0, 1920, None, "oll_ms", 1000),
        "hyde": (T + "mislead_7710345621995031822.mp4", 0, 1920, None, "mislead"),
    },
    "sources_noms": ["notes de la mise à jour 1.003.000 (30/11)", "vidéos TikTok de mrsprunkgta, diez.gg, 1deflay, oll_ms et mislead"],
    "hashtags": "#GTA6 #GTA6Avis",
    "commentaire": "Team Sunny (GTA 6 est génial) ou team Vicky (GTA 6 déçoit) ? Vote en commentaire 👇",
    "tags": "GTA 6, GTA 6 avis, GTA 6 décevant, GTA 6 génial, GTA 6 débat, GTA 6 bugs, GTA 6 mise à jour, GTA 6 patch, "
            "GTA 6 deux semaines après, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Deux semaines après la sortie, tu hésites encore : GTA 6 est-il à la hauteur de l'attente, ou décevant ? Sunny et Vicky ne sont pas d'accord, et chacune défend son camp, arguments et images à l'appui.

C'est un débat d'opinion : les faits cités (mise à jour du 30 novembre, secrets trouvés par les joueurs) sont vérifiés, le reste, c'est notre avis. Donne le tien en commentaire.""",
    "segments": [
        {"id": "d01", "chapitre": "Intro", "pause": 0.6,
         "extraits": [("jet", 16.0, 20.0), ("squid", 9.0, 14.0)],
         "texte": "Deux semaines après la sortie, GTA 6, c'est génial ou c'est décevant ? Moi, je dis génial. Et Vicky n'est pas du tout d'accord.",
         "cartes": [(None, "Le débat", "GÉNIAL OU|DÉCEVANT ?", "Sunny contre Vicky", "alerte", "rose")]},
        {"id": "d02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("hyde", 0.1, 6.4), ("urus", 0.5, 5.5)],
         "texte": "Ici Vicky, en direct de la rue. Pas d'accord, en effet. Mais je suis honnête : je vais te donner mes vrais arguments, et Sunny les siens. À la fin, c'est toi qui votes.",
         "cartes": [(None, "Vicky", "PAS|D'ACCORD", "Chacune son camp", "oeil", "rose")]},
        {"id": "d03", "chapitre": "Génial", "pause": 1.5,
         "extraits": [("squid", 5.0, 9.0), ("bunker", 47.5, 52.3)],
         "texte": "Mon premier argument : les secrets. Deux semaines, et les joueurs en trouvent encore tous les jours. Un Squid Game caché sur une île, un bunker du président avec un tank, un robot qui donne une Rolex. Aucun autre jeu ne m'a fait ça. Si tu aimes nos débats, abonne-toi, ça nous motive à continuer.",
         "cartes": [(None, "Team Sunny", "DES SECRETS|PARTOUT", "Encore tous les jours", "ok", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "d04", "chapitre": "Génial", "pause": 1.5,
         "extraits": [("jet", 43.0, 50.0), ("urus", 7.4, 13.0)],
         "texte": "Deuxième argument : Leonida elle-même. Un coucher de soleil sur Vice City depuis un avion de chasse, une voiture dorée qui brille sous les palmiers. On n'a jamais vu une ville de jeu aussi vivante. Et deux héros, Jason et Lucia, au lieu d'un seul.",
         "cartes": [(None, "Team Sunny", "LEONIDA|EST VIVANTE", "Et deux héros", "carte", "vert")]},
        {"id": "d05", "chapitre": "Décevant", "pause": 1.5, "voix": "vicky",
         "extraits": [("jet", 24.0, 29.0), ("hyde", 9.5, 14.7)],
         "texte": "Mon tour. Premier argument : les bugs. La mise à jour du trente novembre corrige cent dix-sept problèmes. Des missions bloquées, des plantages, la météo, les avis de recherche. Cent dix-sept, Sunny. Et zéro nouveau contenu. Avant ça, deux patchs sans aucune note.",
         "cartes": [(None, "Team Vicky", "117|CORRECTIONS", "Mise à jour du 30/11", "alerte", "rouge")]},
        {"id": "d06", "chapitre": "Décevant", "pause": 1.5, "voix": "vicky",
         "extraits": [("jet", 0.0, 8.0), ("squid", 22.6, 27.4)],
         "texte": "Deuxième argument : la police. Tu touches une clôture militaire, et c'est cinq étoiles et deux avions de chasse. Et entre les fausses vidéos faites par IA et les arnaques à la version PC, on passe plus de temps à trier le vrai du faux qu'à jouer. À Leonida, rien ne me surprend. Sauf ça.",
         "cartes": [(None, "Team Vicky", "POLICE|TROP DURE", "Et trop de fausses infos", "alerte", "rouge")]},
        {"id": "d07", "chapitre": "Le verdict", "pause": 4.0,
         "extraits": [("bunker", 86.4, 92.0), ("squid", 44.0, 48.1)],
         "texte": "Des bugs, oui, mais ils sont corrigés chaque semaine, Vicky. Moi, je reste team génial. Et toi ? Team Sunny, génial, ou team Vicky, décevant ? Vote en commentaire, on fera le compte dans une prochaine vidéo. Et abonne-toi si ça t'a plu, ça nous encourage à continuer. À très vite sur Leonida Live, bisous !",
         "cartes": [(None, "À toi de voter", "TEAM SUNNY|OU VICKY ?", "Génial ou décevant ?", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_debat", "titre": "GTA 6 : GÉNIAL|OU DÉCEVANT ?", "segments": ["d01", "d03", "d05", "d07"],
         "titre_yt": "GTA 6 : GÉNIAL ou décevant ?! Sunny contre Vicky 🔥 #shorts",
         "description": "Deux semaines après la sortie, Sunny trouve GTA 6 génial, Vicky est déçue. Et toi, team Sunny ou team Vicky ?"},
    ],
}
