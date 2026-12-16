"""GTA 6 : l'actu du 19.12 (~2 min). Sunny + Vicky.
1) The Game Awards (10/12, Los Angeles) : GTA VI jeu de l'année, 8 prix sur 9 selon la plupart des sites (7 selon Esquire
   India : désaccord, on dit « huit prix selon la plupart des médias ») ; Manni L. Perez (Lucia) meilleure interprétation.
   Web : wccftech.com, cgmagonline.com, dotesports.com, thepinknews.com. Images : Lucia en jeu (extraits diez.gg).
2) Découverte : la boîte de cartes à collectionner de la Fleeca de Peacock Bay (entrée par le garage et la porte de
   derrière, salle de stockage au bout du couloir à gauche) ; dormir 24 h fait réapparaître une autre carte ; « 300 000 $
   de cartes » selon le joueur (oll_ms).
3) Découverte : la Karin Contender d'un garage secret de Gorgiana Keys, tuba + treuil chez Wasteland Off-Road : elle roule
   sous l'eau et arrache les distributeurs ; enregistrement 29 150 $ (fiche à l'écran) (1deflay).
4) Découverte : la camionnette Vapid Shifter de la poste, partout en ville : 10 emplacements de sacs (1deflay).
(Patch 1.003.001 : déjà traité dans l'actu du 15/12 ; interdiction en Irak : pas d'images du jeu qui la montrent -> écartée.)
"""

T = "extraits/tiktok/1912/"
T8 = "extraits/tiktok/1812/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : 300 000 $ de cartes dans UNE boîte ?! (l'actu du 19.12)",
    "revue": "13 planches + 2 fins de Shorts relues : vrais extraits sur chaque réplique (boîte à cartes de la Fleeca, Contender sous l’eau, Shifter de la poste), lèvres OK 13/13, voix de Sunny 100 % Misha (min 0,95). Corrigé : classement « 1 CONTENDER / 3 ZORRUSSO » incrusté par le créateur (bande masquée), cartes en n02 et c02, plan sombre en c01, mauvaise voiture en s01.",
    "dossier": "videos/guides/1912_actu",
    "disposition": "grand",
    "miniature": ("300 000 $|UNE BOÎTE", "dollar"),
    "miniature_image": ("box", 11.0),
    "miniature_y": 650,
    "clips": {
        "luc": (T8 + "diez.gg_7718746362774310166.mp4", 0, 1920, None, "diez.gg"),
        "box": (T + "oll_ms_7719168489826651414.mp4", 760, 1740, None, "oll_ms"),
        "veh": (T + "1deflay_7717910245703437581.mp4", 0, 1920, None, "1deflay"),
    },
    "masques": {"luc": [(640, 770)], "veh": [(300, 820), (1300, 1440)]},
    "sources_noms": ["vidéos TikTok de oll_ms, 1deflay et diez.gg",
                     "wccftech.com, cgmagonline.com, dotesports.com, thepinknews.com (The Game Awards 2026)"],
    "hashtags": "#GTA6 #GTA6Actu",
    "commentaire": "La boîte à cartes, la Contender sous l'eau ou la camionnette à 10 sacs : tu testes quoi en premier ? Team Sunny ou team Vicky ? 🏆👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 news, GTA 6 Game Awards, GTA 6 jeu de l'année, GTA 6 Lucia, GTA 6 cartes à collectionner, "
            "GTA 6 Fleeca, GTA 6 Peacock Bay, GTA 6 Contender, GTA 6 sous l'eau, GTA 6 Vapid Shifter, GTA VI, Leonida Live",
    "description": """Tu as raté l'actu GTA 6 de la semaine ? Jeu de l'année aux Game Awards avec l'actrice de Lucia récompensée, et trois découvertes de joueurs : la boîte de cartes de la Fleeca de Peacock Bay qui se recharge (300 000 $ de cartes selon le joueur), la Contender qui roule sous l'eau et arrache les distributeurs, et la camionnette de la poste à 10 sacs.

Méthodes trouvées par des joueurs : le résultat peut varier, et Rockstar peut les corriger à tout moment.""",
    "segments": [
        {"id": "i01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("box", 47.0, 50.0), ("veh", 4.5, 6.4)],
         "texte": "Une boîte qui se remplit de cartes toute seule, et une voiture qui roule sous l'eau. L'actu GTA 6 du dix-neuf décembre.",
         "cartes": [(None, "L'actu", "DU 19.12", "Sunny et Vicky", "manette", "rose")]},
        {"id": "n01", "chapitre": "Jeu de l'année", "pause": 0.5, "voix": "vicky",
         "extraits": [("luc", 0.5, 4.5), ("luc", 5.5, 9.5)],
         "texte": "D'abord, c'est officiel : aux Game Awards, GTA 6 est le jeu de l'année, avec huit prix selon la plupart des médias. Et l'actrice qui joue Lucia remporte la meilleure interprétation.",
         "cartes": [(None, "Game Awards", "JEU DE|L'ANNÉE", "+ Lucia récompensée", "ok", "jaune")]},
        {"id": "n02", "chapitre": "Jeu de l'année", "pause": 0.5,
         "extraits": [("luc", 25.5, 29.5), ("luc", 30.5, 34.0)],
         "texte": "Lucia meilleure actrice, et moi toujours pas invité. Vicky, tu crois qu'il y a un prix pour le meilleur présentateur ?",
         "cartes": []},
        # --- la boîte à cartes (Short 1) ---
        {"id": "b01", "chapitre": "La boîte à cartes", "pause": 0.5, "voix": "vicky",
         "extraits": [("box", 10.5, 14.5), ("box", 47.0, 50.0)],
         "texte": "Première découverte : une boîte cachée dans une banque, qui te donne une carte à collectionner… et qui se recharge.",
         "cartes": [(None, "Découverte", "300 000 $|DE CARTES", "Selon le joueur", "dollar", "jaune")]},
        {"id": "b02", "chapitre": "La boîte à cartes", "pause": 0.5,
         "extraits": [("box", 16.0, 19.0), ("box", 25.5, 29.5), ("box", 30.5, 34.5)],
         "texte": "C'est la Fleeca de Peacock Bay. Passe par le garage jusqu'à la porte de derrière, crochète-la, mets ton masque, et neutralise les gardes.",
         "cartes": [(None, "Où", "FLEECA DE|PEACOCK BAY", "Porte de derrière", "banque", "cyan")]},
        {"id": "b03", "chapitre": "La boîte à cartes", "pause": 0.5, "voix": "vicky",
         "extraits": [("box", 36.0, 40.0), ("box", 41.0, 45.0), ("box", 51.0, 55.0)],
         "texte": "Ouvre la porte en face, tourne à gauche : la salle de stockage au bout du couloir. La boîte est là. Prends ta carte.",
         "cartes": [(None, "Étape", "SALLE DE|STOCKAGE", "Au bout du couloir", "carte", "vert")]},
        {"id": "b04", "chapitre": "La boîte à cartes", "pause": 1.0,
         "extraits": [("box", 56.0, 60.0), ("box", 10.5, 14.5)],
         "texte": "Puis rentre chez toi, dors vingt-quatre heures, et reviens : une nouvelle carte t'attend. Moi, dormir vingt-quatre heures, je sais faire. Enregistre ce guide.",
         "cartes": [(None, "L'astuce", "DORS 24 H", "Une nouvelle carte", "horloge", "rose")]},
        {"id": "a01", "chapitre": "La boîte à cartes", "pause": 1.0, "voix": "vicky",
         "extraits": [("box", 47.0, 50.0)],
         "texte": "Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [ABONNE]},
        # --- la Contender (Short 2) ---
        {"id": "c01", "chapitre": "La voiture sous l'eau", "pause": 0.5,
         "extraits": [("veh", 4.5, 6.4), ("veh", 20.5, 23.5)],
         "texte": "Deuxième découverte : un pick-up qui roule sous l'eau… et qui arrache les distributeurs de billets.",
         "cartes": [(None, "Découverte", "SOUS|L'EAU", "+ arrache les distributeurs", "voiture", "cyan")]},
        {"id": "c02", "chapitre": "La voiture sous l'eau", "pause": 0.5, "voix": "vicky",
         "extraits": [("veh", 10.5, 12.3), ("veh", 12.5, 16.0)],
         "texte": "C'est la Karin Contender, dans un garage secret sur une île de Gorgiana Keys. Elle a un traceur standard : vingt-neuf mille cent cinquante dollars pour l'enregistrer.",
         "cartes": [(None, "Prix", "29 150 $", "Gorgiana Keys", "dollar", "jaune")]},
        {"id": "c03", "chapitre": "La voiture sous l'eau", "pause": 1.0,
         "extraits": [("veh", 16.5, 20.0), ("veh", 4.5, 6.4), ("veh", 20.5, 23.5)],
         "texte": "Ensuite, chez Wasteland Off-Road : un tuba et un treuil. Avec le tuba, elle roule sous l'eau ; avec le treuil, tu arraches le distributeur du mur. Enregistre ce guide.",
         "cartes": [(None, "Le kit", "TUBA|+ TREUIL", "Wasteland Off-Road", "engrenage", "vert")]},
        {"id": "s01", "chapitre": "La camionnette à 10 sacs", "pause": 1.0, "voix": "vicky",
         "extraits": [("veh", 22.5, 26.0), ("veh", 28.5, 32.0)],
         "texte": "Et la plus utile pour tes braquages : la camionnette Vapid Shifter de la poste. Elle est partout en ville, et elle a dix emplacements de sacs.",
         "cartes": [(None, "Utile", "10 SACS", "La camionnette de la poste", "voiture", "jaune")]},
        {"id": "z01", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("box", 47.0, 50.0), ("veh", 4.5, 6.4), ("veh", 24.5, 28.0)],
         "texte": "Alors, tu testes quoi en premier : la boîte à cartes, la Contender sous l'eau, ou la camionnette ? Moi la Contender, Vicky la boîte. Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le débat", "CARTES OU|SOUS L'EAU ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_boite", "titre": "300 000 $|UNE BOÎTE", "segments": ["b01", "b02", "b03", "b04"],
         "titre_yt": "GTA 6 : cette boîte se RECHARGE (300 000 $ de cartes) 🃏 #shorts",
         "description": "Fleeca de Peacock Bay, salle de stockage : une carte, tu dors 24 h, une autre carte. Enregistre ce guide.",
         "insta": {"accroche": "Cette boîte GTA 6 se recharge toute seule 🃏", "astuce": "Fleeca de Peacock Bay → garage, porte de derrière, masque → salle de stockage au bout du couloir à gauche → prends la carte → dors 24 h, reviens : nouvelle carte.", "question": "Tu collectionnes ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6secret #gta6tips #gaming #leonidalive"},
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1912_actu"},
        {"nom": "short_contender", "titre": "ELLE ROULE|SOUS L'EAU", "segments": ["c01", "c02", "c03"],
         "titre_yt": "GTA 6 : ce pick-up roule SOUS L'EAU et arrache les distributeurs 🌊 #shorts",
         "description": "Karin Contender de Gorgiana Keys + tuba et treuil chez Wasteland Off-Road. Enregistre ce guide.",
         "insta": {"accroche": "Le pick-up GTA 6 qui roule SOUS L'EAU 🌊", "astuce": "Garage secret de Gorgiana Keys → Karin Contender (29 150 $ pour l'enregistrer) → Wasteland Off-Road : tuba + treuil → sous l'eau, et le treuil arrache les distributeurs.", "question": "Tu l'emmènes où ? 👇", "hashtags": "#gta6 #gtavi #gta6fr #gta6cars #gta6secret #gaming"},
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1912_actu"},
    ],
}
