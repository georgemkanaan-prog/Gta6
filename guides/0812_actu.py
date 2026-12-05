"""GTA 6 : l'actu du 08.12 (~2 min 30). Sunny seule.

Sources : insider-gaming (mise à jour 1.003.000 déployée par vagues ; ~33 % des joueurs PlayStation l'avaient d'après un
compte qui suit les tailles de jeux) ; gamesradar, gtaboom, ezg (le glitch du sac survit au patch du 30/11 ; gtaboom : la
méthode des fourgons ne marche plus chez eux, gtavibase dit l'inverse -> désaccord signalé) ; notebookcheck (portages PC
pirates, ~7 900 dépôts GitHub retirés par Take-Two) ; actionnetwork (aucune date pour le mode en ligne, les marchés de
prédiction parient sur le printemps ou l'été) ; plusieurs médias (un pirate de la fuite de 2022 plaide coupable).
"""

T = "extraits/tiktok/0812/"

GUIDE = {
    "titre": "GTA 6 : le glitch d'argent a SURVÉCU au patch ?! (l'actu du 08.12)",
    "revue": "✅ image = texte sur 7/7 segments (sac posé puis repris, somme qui double ; cartes seules pour le patch, les fourgons, les versions PC, le mode en ligne et le procès, faute d'images exactes) ; sous-titres source coupés ; crédit 2,5 s ; hook : la somme qui double dès 0 s ; lèvres fermées hors parole (OK 7/7) ; 2 appels à l'abonnement (≈ 35 s et fin). Pas de Vicky (actu solo).",
    "dossier": "videos/guides/0812_actu",
    "disposition": "grand_gauche",
    "miniature": ("IL MARCHE|ENCORE ?!", "dollar"),
    "miniature_image": ("glitch", 47.0),
    "miniature_y": 650,
    "clips": {
        "glitch": (T + "oll_ms_7713055986088480022.mp4", 850, 1920, None, "oll_ms"),
        "maison": (T + "diez.gg_7715534518756838658.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"maison": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de oll_ms et diez.gg",
                     "insider-gaming.com, gamesradar.com, gtaboom.com, notebookcheck.net, actionnetwork.com"],
    "hashtags": "#GTA6 #GTA6News",
    "commentaire": "Tu profites du glitch avant qu'il saute, ou tu joues à la loyale ? 👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 mise à jour, GTA 6 patch 1.003, GTA 6 glitch argent, GTA 6 sac, GTA 6 PC, "
            "GTA 6 en ligne, GTA 6 online date, GTA 6 news, GTA 6 français, Leonida Live, Sunny",
    "description": """Tu as peur que la mise à jour de GTA 6 ait tué ton glitch d'argent ? Bonne nouvelle : plusieurs sites l'ont retesté, et il marche encore. L'actu de la semaine en deux minutes et demie : le patch, le glitch, les versions PC pirates et le mode en ligne.

Infos tirées de la presse jeu vidéo ; les sites ne sont pas tous d'accord sur les méthodes d'argent, on te le dit à chaque fois.""",
    "segments": [
        {"id": "x01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("glitch", 46.7, 50.8), ("glitch", 36.2, 43.8)],
         "texte": "Salut la team, c'est l'actu GTA 6 ! Regarde : le sac, la somme qui double… Le glitch d'argent a survécu à la mise à jour. Et ce n'est pas la seule nouvelle de la semaine.",
         "cartes": [(None, "L'actu", "LE GLITCH|SURVIT", "Après la mise à jour", "dollar", "vert")]},
        {"id": "x02", "chapitre": "Le patch et le glitch", "pause": 1.0, "sans_jeu": True,
         "texte": "D'abord, la mise à jour arrive par vagues. Sur PlayStation, environ un joueur sur trois l'avait en début de semaine. Si tu ne l'as pas encore, c'est normal, patiente.",
         "cartes": [(None, "Mise à jour", "PAR|VAGUES", "1 joueur PlayStation sur 3", "alerte", "jaune")]},
        {"id": "x03", "chapitre": "Le patch et le glitch", "pause": 1.0,
         "extraits": [("glitch", 28.0, 33.4), ("glitch", 33.4, 39.1), ("glitch", 46.7, 50.8)],
         "texte": "Et le glitch du sac ? Plusieurs sites l'ont retesté après le patch. Tu t'accroupis, tu poses le sac, tu le reprends sans bouger, et la somme grimpe.",
         "cartes": [(None, "Retesté", "ÇA MARCHE|ENCORE", "Accroupi, poser, reprendre", "ok", "vert")]},
        {"id": "x04", "chapitre": "Le patch et le glitch", "pause": 1.0, "sans_jeu": True,
         "texte": "Par contre, les sites ne sont pas d'accord sur la méthode des fourgons : l'un dit qu'elle marche, l'autre qu'elle est morte. Et tous pensent que Rockstar finira par corriger le sac. Donc si tu veux en profiter, c'est maintenant. Si ça t'aide, abonne-toi : ça nous motive.",
         "cartes": [(None, "Désaccord", "LES FOUR-|GONS ?", "Ça dépend des sites", "alerte", "rouge"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "x05", "chapitre": "Hors du jeu", "pause": 1.0, "sans_jeu": True,
         "texte": "Hors du jeu : des versions PC pirates circulent, et Take-Two a fait retirer près de huit mille projets en ligne. Mon conseil : n'y touche pas. Tu risques un virus, pas une Ferrari.",
         "cartes": [(None, "PC", "VERSIONS|PIRATES", "Près de 8 000 retraits", "alerte", "rouge")]},
        {"id": "x06", "chapitre": "Hors du jeu", "pause": 1.0, "sans_jeu": True,
         "texte": "Le mode en ligne ? Toujours aucune date officielle. Les parieurs misent sur le printemps ou l'été. Et un des pirates de la grande fuite de 2022 a plaidé coupable. La police, elle, n'a pas besoin de glitch.",
         "cartes": [(None, "En ligne", "TOUJOURS|PAS DE DATE", "Printemps ou été ?", "oeil", "cyan"),
                    ("pirates", "Justice", "LE PIRATE|PLAIDE COUPABLE", "La fuite de 2022", "cadenas", "jaune")]},
        {"id": "x07", "chapitre": "Hors du jeu", "pause": 3.5,
         "extraits": [("maison", 52.6, 58.9), ("glitch", 46.7, 50.8)],
         "texte": "Et sur la chaîne, la maison abandonnée qui cache une voiture rouge de collection et une montre en or. Alors : tu profites du glitch avant qu'il saute, ou tu joues à la loyale ? Dis-le en commentaire, et abonne-toi pour l'actu de demain. Bisous !",
         "cartes": [(None, "Question du jour", "GLITCH OU|LOYAL ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [],
}
