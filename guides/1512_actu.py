"""GTA 6 : l'actu du 15.12 (~2 min). Sunny + Vicky. Toutes les nouvelles sont montrées en images du jeu.

Sources : R2S (Instagram : images de Vice City sous la neige, Porsche dans la poudreuse de jour et de nuit, « la neige est dans
les fichiers du jeu ») ; web : dexerto.com et gtaboom.com (neige trouvée dans les fichiers et activée par un moddeur ; Rockstar
n'a rien confirmé, lien avec Noël = spéculation) ; 1deflay (TikTok : mise à jour — duplication avec le sac de butin corrigée selon
lui, raccourci du garage de la Thrax supprimé (mission des 10 tags), blocages corrigés : tableau blanc de mission, sauvegarde
automatique, téléphone qui fait tomber sous la carte) ; web : notebookcheck.net, gtaboom.com et Insider Gaming disent au contraire
que le glitch du sac a survécu aux patchs de novembre (désaccord signalé à l'oral) ; weissstudiode (TikTok : variante avec trois
sacs qui marche après la mise à jour) ; mislead (TikTok : voiture de Jason du chapitre 1 derrière l'armurerie Big Shot de Hamlet,
garage gratuit, pistolet de Brian).
"""

I = "extraits/instagram/1512/"
T = "extraits/tiktok/1512/"

GUIDE = {
    "titre": "GTA 6 : la NEIGE arrive pour Noël ?! (l'actu du 15.12)",
    "revue": "",
    "dossier": "videos/guides/1512_actu",
    "disposition": "grand",
    "miniature": ("NEIGE|À NOËL ?!", "alerte"),
    "miniature_image": ("nei", 6.0),
    "miniature_y": 1200,
    "clips": {
        "nei": (I + "ig_Dgp5-STCUFS.mp4", 670, 1920, None, "R2S"),
        "upd": (T + "1deflay_7717073477756275981.mp4", 365, 1550, None, "1deflay"),
        "can": (T + "weissstudiode_7716980172041391399.mp4", 0, 900, None, "weissstudiode"),
        "jas": (T + "mislead_7716728857230888205.mp4", 400, 1220, None, "mislead"),
    },
    "masques": {"upd": [(460, 585)]},
    "sources_noms": ["vidéos Instagram (R2S) et TikTok (1deflay, weissstudiode, mislead)",
                     "dexerto.com, gtaboom.com (neige dans les fichiers), notebookcheck.net (glitch après le patch)"],
    "hashtags": "#GTA6 #GTA6News",
    "commentaire": "La neige à Noël, tu y crois ? Team Sunny ou team Vicky ? ❄️👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 neige, GTA 6 Noël, GTA 6 mise à jour, GTA 6 patch, GTA 6 money glitch, GTA 6 Thrax, "
            "GTA 6 voiture de Jason, GTA 6 Hamlet, GTA 6 news, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu te demandes si GTA 6 aura de la neige pour Noël ? Des images de Vice City toute blanche circulent : on t'explique d'où elles viennent. Aussi dans l'actu : ce que change la dernière mise à jour, le glitch d'argent qui divise les joueurs, et la voiture de Jason que tu peux récupérer.

Rumeurs et découvertes de joueurs : Rockstar n'a rien confirmé.""",
    "segments": [
        {"id": "a01", "chapitre": "La neige", "pause": 0.5,
         "extraits": [("nei", 0.5, 3.5), ("nei", 6.0, 9.0), ("nei", 13.0, 16.0)],
         "texte": "De la neige à Vice City. Des palmiers tout blancs, une Porsche qui glisse dans la poudreuse. Et ça pourrait arriver pour Noël.",
         "cartes": [(None, "L'actu du 15.12", "NEIGE|À NOËL ?", "À Vice City", "alerte", "rouge")]},
        {"id": "a02", "chapitre": "La neige", "pause": 1.0, "voix": "vicky",
         "extraits": [("nei", 9.0, 12.0), ("nei", 3.5, 6.0), ("nei", 14.5, 17.0)],
         "texte": "Ces images viennent d'un moddeur : la neige existe dans les fichiers du jeu, mais elle est désactivée. Rockstar n'a rien confirmé.",
         "cartes": [(None, "Prudence", "RUMEUR", "Rien d'officiel", "oeil", "jaune")]},
        {"id": "a03", "chapitre": "La neige", "pause": 1.0,
         "extraits": [("nei", 6.0, 9.0), ("nei", 12.0, 15.0)],
         "texte": "Dans GTA 5 Online, la neige tombait chaque année à Noël. Alors on croise les doigts… moi, j'ai déjà sorti mon bonnet.",
         "cartes": [(None, "Dans GTA 5", "NEIGE|CHAQUE NOËL", "Alors pourquoi pas ?", "ok", "cyan")]},
        {"id": "a04", "chapitre": "La mise à jour", "pause": 1.0, "voix": "vicky",
         "extraits": [("upd", 8.0, 10.0), ("upd", 10.0, 12.0), ("upd", 12.0, 14.0)],
         "texte": "Deuxième nouvelle : une mise à jour est sortie. Un joueur affirme que la duplication avec le sac de butin est corrigée. Mais plusieurs sites disent que le glitch marche encore.",
         "cartes": [(None, "Mise à jour", "GLITCH|CORRIGÉ ?", "Les avis divergent", "alerte", "jaune")]},
        {"id": "a05", "chapitre": "La mise à jour", "pause": 1.0,
         "extraits": [("can", 3.0, 6.0), ("can", 45.0, 48.0), ("can", 60.0, 63.0)],
         "texte": "Et un autre joueur montre une variante avec trois sacs, qui marche toujours après la mise à jour. Profites-en vite : le prochain patch peut tout changer.",
         "cartes": [(None, "Variante", "3 SACS", "Marche encore", "ok", "vert")]},
        {"id": "a06", "chapitre": "La mise à jour", "pause": 1.0, "voix": "vicky",
         "extraits": [("upd", 14.0, 17.0), ("upd", 18.0, 21.0), ("upd", 22.0, 25.0)],
         "texte": "Fini aussi le raccourci du garage pour prendre la Thrax en avance : il faut scanner les dix tags et finir la mission. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "La Thrax", "PLUS DE|RACCOURCI", "Mission des 10 tags", "voiture", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "a07", "chapitre": "La mise à jour", "pause": 1.0,
         "extraits": [("upd", 40.0, 44.0), ("upd", 46.0, 49.0), ("upd", 54.0, 57.0)],
         "texte": "Corrigés aussi : le tableau blanc d'une mission qui bloquait, la sauvegarde automatique, et le téléphone qui te faisait tomber sous la carte. Moi, je tombe très bien toute seule.",
         "cartes": [(None, "Corrigé", "BLOCAGES", "Et chutes sous la carte", "ok", "vert")]},
        {"id": "a08", "chapitre": "La voiture de Jason", "pause": 1.0, "voix": "vicky",
         "extraits": [("jas", 24.0, 27.0), ("jas", 28.0, 31.0), ("jas", 34.0, 37.0)],
         "texte": "Enfin : la voiture de Jason du chapitre un revient. Derrière l'armurerie de Hamlet, ouvre le garage : elle t'attend, avec un garage gratuit et le pistolet de Brian.",
         "cartes": [(None, "Bonus", "LA VOITURE|DE JASON", "Derrière l'armurerie", "voiture", "jaune")]},
        {"id": "a09", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("nei", 6.0, 9.0), ("upd", 22.0, 25.0), ("jas", 28.0, 31.0)],
         "texte": "Alors : la neige à Noël, tu y crois, ou pas du tout ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "NEIGE|OU PAS ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_neige", "titre": "LA NEIGE|À NOËL ?!", "segments": ["a01", "a02", "a03"],
         "titre_yt": "GTA 6 : la NEIGE arrive pour Noël ?! ❄️ #shorts",
         "description": "Vice City sous la neige : d'où viennent ces images, et ce qu'on sait vraiment.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1512_actu"},
    ],
}
