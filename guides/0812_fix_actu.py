"""GTA 6 : l'actu du 08.12 (~2 min 30). Sunny seule.

Sources : insider-gaming (mise à jour 1.003.000 déployée par vagues ; ~33 % des joueurs PlayStation l'avaient d'après un
compte qui suit les tailles de jeux) ; gamesradar, gtaboom, ezg (le glitch du sac survit au patch du 30/11 ; gtaboom : la
méthode des fourgons ne marche plus chez eux, gtavibase dit l'inverse -> désaccord signalé) ; notebookcheck (portages PC
pirates, ~7 900 dépôts GitHub retirés par Take-Two) ; actionnetwork (aucune date pour le mode en ligne, les marchés de
prédiction parient sur le printemps ou l'été) ; plusieurs médias (un pirate de la fuite de 2022 plaide coupable).

VERSION CORRIGÉE du 06/12 (règle absolue : de vrais extraits du jeu sur chaque segment) : mise à jour (notification 1.003,
orages corrigés), police corrigée et braquages discrets (1deflay), le glitch marche encore (weissstudiode), méthode des fourgons
(diez.gg). Retirés faute d'images du jeu : versions PC pirates, date du mode en ligne, procès du pirate de 2022.
"""

T = "extraits/tiktok/0812/"

GUIDE = {
    "titre": "GTA 6 : le glitch d'argent a SURVÉCU au patch ?! (l'actu du 08.12)",
    "revue": "✅ RÈGLE ABSOLUE : vrais extraits du jeu sur 6/6 segments, aucune « carte seule » (glitch du sac, notification de la mise à jour 1.003 et orages, fourgons, police et braquage de bijouterie, maison abandonnée) ; plan de la mise à jour corrigé pour montrer la notification ; plus de crédit à l'écran ; sous-titres source masqués ; lèvres OK 6/6 ; 2 appels à l'abonnement (≈ 40 s et fin) avec la raison concrète. Retirés faute d'images du jeu : versions PC pirates, date du mode en ligne, procès du pirate de 2022. 1 min 52.",
    "dossier": "videos/guides/0812_fix_actu",
    "disposition": "grand_gauche",
    "miniature": ("IL MARCHE|ENCORE ?!", "dollar"),
    "miniature_image": ("glitch", 47.0),
    "miniature_y": 650,
    "clips": {
        "glitch": (T + "oll_ms_7713055986088480022.mp4", 850, 1920, None, "oll_ms"),
        "maison": (T + "diez.gg_7715534518756838658.mp4", 0, 1920, None, "diez.gg"),
        "maj": (T + "1deflay_7714155246301252878.mp4", 600, 1560, None, "1deflay"),
        "fourgon": (T + "diez.gg_7711484258010844448.mp4", 0, 1920, None, "diez.gg"),
        "banque": (T + "mislead_7711654476406476046.mp4", 0, 1330, None, "mislead"),
    },
    "masques": {"maison": [(630, 790)], "fourgon": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de oll_ms, diez.gg, 1deflay, weissstudiode et mislead",
                     "insider-gaming.com, gamesradar.com, gtaboom.com"],
    "hashtags": "#GTA6 #GTA6News",
    "commentaire": "Tu profites du glitch avant qu'il saute, ou tu joues à la loyale ? 👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 mise à jour, GTA 6 patch 1.003, GTA 6 glitch argent, GTA 6 sac, GTA 6 fourgon, "
            "GTA 6 police, GTA 6 braquage, GTA 6 news, GTA 6 français, Leonida Live, Sunny",
    "description": """Tu as peur que la mise à jour de GTA 6 ait tué ton glitch d'argent ? Bonne nouvelle : plusieurs sites l'ont retesté, et il marche encore. L'actu de la semaine en deux minutes : la mise à jour, le glitch, les fourgons et la police corrigée.

Infos tirées de la presse jeu vidéo ; les sites ne sont pas tous d'accord sur les méthodes d'argent, on te le dit à chaque fois.""",
    "segments": [
        {"id": "x01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("glitch", 46.7, 50.8), ("glitch", 36.2, 43.8)],
         "texte": "Salut la team, c'est l'actu GTA 6 ! Regarde : le sac, la somme qui double… Le glitch d'argent a survécu à la mise à jour. Et ce n'est pas la seule nouvelle de la semaine.",
         "cartes": [(None, "L'actu", "LE GLITCH|SURVIT", "Après la mise à jour", "dollar", "vert")]},
        {"id": "x02", "chapitre": "Le patch et le glitch", "pause": 1.0,
         "extraits": [("maj", 2.45, 3.4), ("maj", 2.45, 3.4), ("maj", 9.5, 17.0)],
         "texte": "D'abord, la mise à jour arrive par vagues. Sur PlayStation, environ un joueur sur trois l'avait en début de semaine. Et elle corrige la météo : les orages reviennent enfin.",
         "cartes": [(None, "Mise à jour", "PAR|VAGUES", "1 joueur PlayStation sur 3", "alerte", "jaune"),
                    ("orages", "Corrigé", "LES|ORAGES", "La météo refonctionne", "ok", "cyan")]},
        {"id": "x03", "chapitre": "Le patch et le glitch", "pause": 1.0,
         "extraits": [("glitch", 28.0, 33.4), ("glitch", 33.4, 39.1), ("glitch", 46.7, 50.8)],
         "texte": "Et le glitch du sac ? Plusieurs sites l'ont retesté après le patch. Tu t'accroupis, tu poses le sac, tu le reprends sans bouger, et la somme grimpe.",
         "cartes": [(None, "Retesté", "ÇA MARCHE|ENCORE", "Accroupi, poser, reprendre", "ok", "vert")]},
        {"id": "x04", "chapitre": "Le patch et le glitch", "pause": 1.0,
         "extraits": [("fourgon", 6.0, 14.5), ("fourgon", 24.0, 34.0)],
         "texte": "Par contre, la méthode des fourgons divise : un site dit qu'elle marche, un autre qu'elle est morte. Et tous pensent que Rockstar finira par corriger le sac. Donc si tu veux en profiter, c'est maintenant. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Désaccord", "LES FOUR-|GONS ?", "Ça dépend des sites", "alerte", "rouge"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "x05", "chapitre": "La police corrigée", "pause": 1.0,
         "extraits": [("maj", 17.5, 27.5), ("banque", 63.0, 70.0)],
         "texte": "Autre correction : la police. Plus d'étoiles de recherche qui tombent de nulle part. Et après un braquage discret, de banque ou de bijouterie, c'est plus facile de s'échapper.",
         "cartes": [(None, "Corrigé", "LA|POLICE", "Fini les étoiles au hasard", "alerte", "cyan"),
                    ("braquage", "Braquages", "PLUS FACILE|DE FUIR", "Banque ou bijouterie", "ok", "vert")]},
        {"id": "x07", "chapitre": "Le mot de la fin", "pause": 3.5,
         "extraits": [("maison", 52.6, 58.9), ("glitch", 46.7, 50.8)],
         "texte": "Et sur la chaîne, la maison abandonnée qui cache une voiture rouge de collection et une montre en or. Alors : tu profites du glitch avant qu'il saute, ou tu joues à la loyale ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre. Bisous !",
         "cartes": [(None, "Question du jour", "GLITCH OU|LOYAL ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [],
}
