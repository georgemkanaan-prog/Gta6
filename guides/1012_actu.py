"""GTA 6 : l'actu du 10.12 (~2 min). Sunny + Vicky. Découvertes de la semaine, toutes montrées en images du jeu.

Sources : mislead (évasion à 6 étoiles par le bunker de Tola Bay sous le comté de North Mariana : trappe, bunker traversé
accroupi, hangar, étoiles qui clignotent puis « Heat cleared ») ; mislead (épave du cargo après la mission secondaire de
Kenton : casquette de capitaine sur la passerelle, coffre code 0521 plein de billets + bracelet rare, équipement de plongée,
cale porte D-05, requin, environ 20 000 $ de marchandise + 10 000 $ en liquide + lance-roquettes) ; mrsprunkgta (sur les
rails, le train freine et attend, contrairement à GTA 5). Nouvelles sans images du jeu (pub de Thanksgiving à la radio,
ventes) : non retenues (règle absolue du 06/12).
"""

T = "extraits/tiktok/1012/"

GUIDE = {
    "titre": "GTA 6 : le jeu t'a MENTI sur les 6 étoiles ?! (l'actu du 10.12)",
    "revue": "✅ vrais extraits sur 7/7 segments (6 étoiles effacées, bunker de Tola Bay, épave et requin, train GTA 5/6) ; nouvelles sans images (pub radio, soldes) abandonnées ; popup « LEAVE A LIKE » de la source repéré → extrait du train coupé avant, re-rendu ; lèvres OK 7/7 ; abonnement a05 + a07 ; 1 min 57. Short étoiles : accroche 6 étoiles dès 0 s.",
    "dossier": "videos/guides/1012_actu",
    "disposition": "grand_gauche",
    "miniature": ("6 ÉTOILES|?!", "alerte"),
    "miniature_image": ("etoiles", 70.0),
    "miniature_y": 650,
    "clips": {
        "etoiles": (T + "mislead_7713464707662892301.mp4", 0, 1450, None, "mislead"),
        "epave": (T + "mislead_7715301323821813005.mp4", 0, 1450, None, "mislead"),
        "train": (T + "mrsprunkgta_7715414848514968845.mp4", 0, 1920, None, "mrsprunkgta"),
    },
    "masques": {"epave": [(330, 410)], "train": [(220, 380), (890, 1030)]},
    "sources_noms": ["vidéos TikTok de mislead et mrsprunkgta"],
    "hashtags": "#GTA6 #GTA6News",
    "commentaire": "Le train de GTA 5 ou celui de GTA 6 ? Team GTA 5 ou team GTA 6 ? 🚂👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 6 étoiles, GTA 6 échapper police, GTA 6 bunker, GTA 6 épave, GTA 6 casquette capitaine, "
            "GTA 6 code coffre, GTA 6 requin, GTA 6 train, GTA 5 vs GTA 6, GTA 6 news, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Bloqué à six étoiles dans GTA 6 et le jeu dit que c'est perdu ? Des joueurs ont trouvé comment s'en sortir. L'actu des découvertes de la semaine en deux minutes : l'évasion à six étoiles, le butin caché de l'épave du cargo, et le débat GTA 5 contre GTA 6.

Découvertes de joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "a01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("etoiles", 64.0, 72.0), ("etoiles", 75.0, 76.6)],
         "texte": "Le jeu t'a menti : on peut échapper à six étoiles. Regarde : elles clignotent, et la police perd ta trace.",
         "cartes": [(None, "L'actu du 10.12", "6 ÉTOILES|EFFACÉES", "Le jeu t'a menti", "alerte", "rouge")]},
        {"id": "a02", "chapitre": "L'évasion à 6 étoiles", "pause": 1.0,
         "extraits": [("etoiles", 5.0, 16.0), ("etoiles", 22.0, 29.6)],
         "texte": "À six étoiles, le jeu te dit que c'est impossible. Mais un joueur a trouvé un bunker, à Tola Bay, juste sous le comté de North Mariana. Rien sur la carte, sauf le bout du bunker.",
         "cartes": [(None, "La cachette", "LE BUNKER", "Tola Bay", "carte", "cyan")]},
        {"id": "a03", "chapitre": "L'évasion à 6 étoiles", "pause": 1.0, "voix": "vicky",
         "extraits": [("etoiles", 32.0, 39.6), ("etoiles", 40.0, 49.6), ("etoiles", 60.0, 66.0)],
         "texte": "Descends par la trappe, traverse tout le bunker, accroupie, jusqu'au hangar. Et sors à pied. Ça marche à chaque fois, d'après lui. Bon. Je note.",
         "cartes": [(None, "Vicky", "LA TRAPPE", "Puis le hangar", "ok", "vert")]},
        {"id": "a04", "chapitre": "Le butin de l'épave", "pause": 1.0,
         "extraits": [("epave", 7.0, 9.6), ("epave", 30.0, 41.0), ("epave", 42.0, 49.6), ("epave", 50.0, 54.6)],
         "texte": "Autre découverte : après la mission secondaire de Kenton, retourne à l'épave du cargo. Sur la passerelle : la casquette de capitaine. Et un coffre, code zéro, cinq, deux, un, plein de billets.",
         "cartes": [(None, "L'épave", "CODE|0521", "+ la casquette de capitaine", "dollar", "jaune")]},
        {"id": "a05", "chapitre": "Le butin de l'épave", "pause": 1.0, "voix": "vicky",
         "extraits": [("epave", 57.0, 66.0), ("epave", 67.0, 74.6), ("epave", 75.0, 88.0)],
         "texte": "Prends l'équipement de plongée : dans la cale, porte D zéro cinq, un requin garde environ trente mille dollars de butin et un lance-roquettes. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "La cale", "LE REQUIN", "≈ 30 000 $ de butin", "alerte", "rouge"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "a06", "chapitre": "Le débat : GTA 5 contre GTA 6", "pause": 1.0,
         "extraits": [("train", 34.0, 40.0), ("train", 40.0, 42.3)],
         "texte": "Et le débat de la semaine. Dans GTA 6, si tu restes sur les rails, le train freine… et il t'attend. Dans GTA 5, il ne s'arrêtait pas. Plus réaliste, ou trop gentil ?",
         "cartes": [(None, "Le débat", "LE TRAIN|T'ATTEND ?!", "GTA 5 contre GTA 6", "alerte", "jaune")]},
        {"id": "a07", "chapitre": "Le débat : GTA 5 contre GTA 6", "pause": 3.5, "voix": "vicky",
         "extraits": [("train", 40.0, 42.3), ("etoiles", 75.0, 79.0)],
         "texte": "Trop gentil. Un train qui attend Sunny, c'est un train en retard. Alors : team GTA 5, ou team GTA 6 ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "GTA 5 OU|GTA 6 ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_etoiles", "titre": "6 ÉTOILES|EFFACÉES ?!", "segments": ["a01", "a02", "a03"],
         "titre_yt": "GTA 6 t'a MENTI : on peut échapper à 6 étoiles 🚨 #shorts",
         "description": "Le bunker de Tola Bay : la trappe, le hangar, et les étoiles s'effacent.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1012_actu"},
    ],
}
