"""Guide long (~6 min), format « le patch du jour : VRAI vs du vent » : le glitch d'argent illimité par duplication de sac
marche-t-il encore après la mise à jour du 8 décembre ? Comment il marchait, ce que disent les tests après le patch, la variante
que certains joueurs disent encore active, le glitch des camionnettes, le plan B sans glitch, et le réflexe sauvegarde.
Duo Sunny/Vicky, relance toutes les 30-40 s. Shorts (bandes-annonces) : « VRAI ou FAUX ? » et « ne vends PAS ton butin avant ça ».

Sources : mislead (TikTok : glitch du sac — s'accroupir, lâcher le sac, ne plus toucher au stick gauche, tourner la caméra,
le reprendre : la valeur double ; 20 000 $ devenus 128 000 $ ; vendre au receleur le mieux payé, Tyrone au max pour la drogue,
Yasmine pour bijoux et billets marqués ; « il sera vite corrigé ») ; weissstudiode (TikTok, allemand : l'ancien glitch est
corrigé mais le « truc du sac » marcherait encore avec une autre méthode, bijoux montés à 211 000 $) ; mrsprunkgta (TikTok :
camionnettes de nounours d'Apollo Aggregates, passer à Lucia puis Jason, Tyrone paie 78 000 $) ; diez.gg (TikTok : Lombank et
Fleeca sans étoile, environ 150 000 $). Web : sirusgaming.com et playday.one (mise à jour 1.0.3.1 du 8 décembre : la duplication
de sac ne marche plus selon leurs tests, absent des notes officielles), insider-gaming.com (« discrètement corrigé »),
gtaboom.com. Désaccord signalé : variante encore active selon un créateur, non confirmée.
"""

T = "extraits/tiktok/1712/"
T15 = "extraits/tiktok/1512/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : le glitch d'argent ILLIMITÉ marche encore ?! (VRAI ou FAUX après le patch)",
    "revue": "21 planches + 2 fins de Shorts relues : vrais extraits sur chaque réplique (sac de butin, menu Capacity, variante au sol, camionnettes Apollo, Tyrone), aucun badge ni filigrane (les bandeaux « Tyrone Bucked You » sont des notifications du jeu), lèvres OK 21/21, un seul appel abonne par Short, voix de Sunny 100 % Misha (min 0,95).",
    "dossier": "videos/guides/1712_glitch",
    "disposition": "grand",
    "miniature": ("ARGENT ILLIMITÉ|VRAI OU FAUX ?!", "dollar"),
    "miniature_image": ("gli", 50.0),
    "miniature_y": 900,
    "clips": {
        "gli": (T + "mislead_7712918571139042573.mp4", 240, 1920, None, "mislead"),
        "nou": (T15 + "mrsprunkgta_7717155578518195487.mp4", 0, 1920, None, "mrsprunkgta"),
        "can": (T15 + "weissstudiode_7716980172041391399.mp4", 0, 900, None, "weissstudiode"),
        "ban": (T15 + "diez.gg_7717028329370471702.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"gli": [(1470, 1640)], "nou": [(1420, 1600)], "ban": [(630, 780)]},
    "sources_noms": ["vidéos TikTok de mislead, weissstudiode, mrsprunkgta et diez.gg",
                     "sirusgaming.com, playday.one, insider-gaming.com, gtaboom.com (mise à jour du 8 décembre)"],
    "hashtags": "#GTA6 #GTA6Argent",
    "commentaire": "Tu l'as testé après la mise à jour : VRAI ou FAUX ? Dis-nous ta version. Team Sunny ou team Vicky ? 💰👇",
    "tags": "GTA 6, GTA 6 glitch, GTA 6 glitch argent, GTA 6 argent illimité, GTA 6 money glitch, GTA 6 duplication, "
            "GTA 6 sac, GTA 6 patch, GTA 6 mise à jour, GTA 6 1.0.3.1, GTA 6 argent facile, GTA 6 Tyrone, GTA 6 guide, "
            "GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Le glitch d'argent illimité de GTA 6 marche-t-il encore ? Après la mise à jour du 8 décembre, on fait le tri entre le vrai et le vent : comment marchait la duplication de sac, ce que disent les tests après le patch, la variante que certains joueurs disent encore active, et le plan B pour gagner gros sans glitch.

Glitchs trouvés par des joueurs : Rockstar peut les corriger à tout moment. Teste toujours sur une sauvegarde de secours.""",
    "segments": [
        # --- Intro
        {"id": "g01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("gli", 50.0, 53.0), ("gli", 44.0, 47.0), ("nou", 54.0, 57.0)],
         "texte": "De l'argent illimité dans GTA 6, en lâchant un sac par terre. Ça a rendu des milliers de joueurs millionnaires. Mais depuis la mise à jour du 8 décembre… vrai ou faux ?",
         "cartes": [(None, "Le patch du jour", "VRAI|OU FAUX ?", "Argent illimité", "dollar", "jaune")]},
        {"id": "g02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("gli", 26.0, 29.0), ("can", 17.0, 20.0)],
         "texte": "On a tout vérifié : comment il marchait, ce que disent les tests après le patch, et le plan B pour gagner gros sans tricher. Reste jusqu'au bout, le verdict est à la fin. Enfin, presque.",
         "cartes": [(None, "Au programme", "LE VERDICT", "+ le plan B", "oeil", "cyan")]},
        # --- Comment il marchait
        {"id": "g03", "chapitre": "Comment marchait le glitch du sac", "pause": 1.0,
         "extraits": [("gli", 8.0, 11.0), ("gli", 12.0, 14.0), ("gli", 14.0, 17.0)],
         "texte": "Le principe : un sac de butin, avec n'importe quelle somme dedans. Tu t'accroupis, et tu le lâches par terre.",
         "cartes": [(None, "Étape 1", "ACCROUPI|SAC AU SOL", "N'importe quelle somme", "oeil", "jaune")]},
        {"id": "g04", "chapitre": "Comment marchait le glitch du sac", "pause": 1.0, "voix": "vicky",
         "extraits": [("gli", 17.0, 20.0), ("gli", 20.0, 23.0), ("gli", 23.0, 26.0)],
         "texte": "Ensuite, surtout, tu ne touches plus au stick gauche. Tu tournes juste la caméra, et tu reprends le sac. Sa valeur double.",
         "cartes": [(None, "Étape 2", "NE BOUGE PLUS", "Tourne la caméra", "alerte", "rouge")]},
        {"id": "g05", "chapitre": "Comment marchait le glitch du sac", "pause": 1.0,
         "extraits": [("gli", 28.0, 31.0), ("gli", 46.0, 49.0), ("gli", 49.0, 52.0)],
         "texte": "Et on recommence. Chez ce joueur, un sac à vingt mille dollars est monté à cent vingt-huit mille. Moi, quand je lâche mon sac, je perds mes clés.",
         "cartes": [(None, "Résultat", "20 000 $|→ 128 000 $", "En quelques gestes", "dollar", "vert")]},
        {"id": "g06", "chapitre": "Comment marchait le glitch du sac", "pause": 1.0, "voix": "vicky",
         "extraits": [("gli", 96.0, 99.0), ("gli", 104.0, 107.0)],
         "texte": "Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre. Et maintenant, la question qui fâche : est-ce que ça marche encore ?",
         "cartes": [ABONNE]},
        # --- Le patch
        {"id": "g07", "chapitre": "Le patch du 8 décembre", "pause": 1.0,
         "extraits": [("gli", 36.0, 39.0), ("gli", 58.0, 61.0), ("gli", 76.0, 79.0)],
         "texte": "Le 8 décembre, GTA 6 a reçu la mise à jour un point zéro point trois point un. Et dans les notes officielles… rien sur le glitch. Pas un mot.",
         "cartes": [(None, "Mise à jour", "1.0.3.1", "Le 8 décembre", "alerte", "jaune")]},
        {"id": "g08", "chapitre": "Le patch du 8 décembre", "pause": 1.0, "voix": "vicky",
         "extraits": [("gli", 80.0, 83.0), ("gli", 84.0, 87.0)],
         "texte": "Sauf que plusieurs sites l'ont retesté après la mise à jour. Leur verdict : la duplication de sac ne marche plus. Corrigé en silence.",
         "cartes": [(None, "Les tests", "NE MARCHE PLUS", "Selon plusieurs sites", "alerte", "rouge")]},
        {"id": "g09", "chapitre": "Le patch du 8 décembre", "pause": 1.0,
         "extraits": [("gli", 62.0, 65.0), ("gli", 66.0, 69.0)],
         "texte": "Le créateur qui l'avait montré l'avait même prédit : « il sera vite corrigé ». Et il avait raison. Verdict pour la méthode d'origine : faux.",
         "cartes": [(None, "Verdict n°1", "FAUX", "La méthode d'origine", "alerte", "rouge")]},
        # --- La variante
        {"id": "g10", "chapitre": "La variante qui marcherait encore", "pause": 1.0, "voix": "vicky",
         "extraits": [("can", 44.0, 47.0), ("can", 59.0, 62.0)],
         "texte": "Mais attention, rebondissement. Un autre créateur affirme que l'ancien glitch est corrigé… et que le « truc du sac » marche encore, avec une autre méthode.",
         "cartes": [(None, "Rebondissement", "ENCORE ACTIF ?", "Selon un créateur", "oeil", "cyan")]},
        {"id": "g11", "chapitre": "La variante qui marcherait encore", "pause": 1.0,
         "extraits": [("can", 62.0, 65.0), ("can", 70.0, 73.0)],
         "texte": "Chez lui, des bijoux volés montent jusqu'à deux cent onze mille dollars. Mais aucun autre test ne le confirme pour l'instant. Donc, verdict : à vérifier.",
         "cartes": [(None, "Verdict n°2", "À VÉRIFIER", "Pas encore confirmé", "alerte", "jaune")]},
        {"id": "g12", "chapitre": "La variante qui marcherait encore", "pause": 0.6, "voix": "vicky",
         "extraits": [("can", 80.0, 83.0)],
         "texte": "Sunny, toi, tu as testé la variante ?",
         "cartes": [(None, "Question", "SUNNY|A TESTÉ ?", "Oh non", "oeil", "cyan")]},
        {"id": "g12b", "chapitre": "La variante qui marcherait encore", "pause": 1.0,
         "extraits": [("can", 52.0, 54.5), ("can", 83.0, 84.5)],
         "texte": "Oui. J'ai lâché mon sac par terre. Quelqu'un l'a ramassé. Fin de l'expérience.",
         "cartes": [(None, "Le test de Sunny", "RATÉ", "Sac volé", "alerte", "rose")]},
        # --- Les camionnettes
        {"id": "g13", "chapitre": "Et le glitch des camionnettes ?", "pause": 1.0,
         "extraits": [("nou", 18.0, 21.0), ("nou", 21.0, 24.0), ("nou", 30.0, 32.0)],
         "texte": "Autre glitch célèbre : les camionnettes de nounours, dans l'entrepôt rouge d'Apollo Aggregates. Tu passes à Lucia, puis à Jason… et elles réapparaissent, pleines.",
         "cartes": [(None, "Glitch n°2", "LES NOUNOURS", "Apollo Aggregates", "voiture", "cyan")]},
        {"id": "g14", "chapitre": "Et le glitch des camionnettes ?", "pause": 1.0, "voix": "vicky",
         "extraits": [("nou", 36.0, 39.0), ("nou", 52.0, 54.0)],
         "texte": "Un joueur a revendu une seule camionnette soixante-dix-huit mille dollars. Après le patch ? Aucun test sérieux publié pour l'instant. Verdict : on ne sait pas encore.",
         "cartes": [(None, "Verdict n°3", "INCONNU", "Pas de test après le patch", "oeil", "jaune")]},
        # --- Le plan B
        {"id": "g15", "chapitre": "Le plan B sans glitch", "pause": 1.0,
         "extraits": [("ban", 9.0, 12.0), ("ban", 30.0, 33.0), ("ban", 60.0, 63.0)],
         "texte": "Le plan B, qui ne dépend d'aucun bug : la Lombank et la Fleeca du centre, sans une seule étoile. Un joueur en a sorti environ cent cinquante mille dollars.",
         "cartes": [(None, "Plan B", "150 000 $", "Sans glitch", "dollar", "vert")]},
        {"id": "g16", "chapitre": "Le plan B sans glitch", "pause": 1.0, "voix": "vicky",
         "extraits": [("gli", 0.2, 1.8), ("gli", 104.0, 107.0), ("nou", 52.0, 54.0)],
         "texte": "Et vends au bon receleur. Tyrone, une fois ses missions faites, paie le mieux la drogue. Pour les bijoux et les billets marqués, va voir Yasmine.",
         "cartes": [(None, "Le bon receleur", "TYRONE", "Drogue au meilleur prix", "dollar", "jaune")]},
        {"id": "g17", "chapitre": "Le plan B sans glitch", "pause": 1.0,
         "extraits": [("ban", 84.0, 87.0), ("ban", 96.0, 99.0)],
         "texte": "Et le détail que personne ne dit : un butin vendu au mauvais endroit, c'est parfois deux fois moins d'argent. Comme mes chaussures revendues. Je ne veux pas en parler.",
         "cartes": [(None, "Le piège", "MAUVAIS|RECELEUR", "Deux fois moins", "alerte", "rouge")]},
        # --- Ne fais pas ça
        {"id": "g18", "chapitre": "Ne fais PAS ça", "pause": 1.0, "voix": "vicky",
         "extraits": [("gli", 36.0, 39.0), ("can", 89.0, 90.5), ("can", 95.5, 99.0)],
         "texte": "Si tu testes une variante : jamais sur ta seule sauvegarde. Fais une sauvegarde manuelle avant. Un glitch qui plante, et tu perds des heures de jeu.",
         "cartes": [(None, "Ne fais PAS ça", "SAUVEGARDE|D'ABORD", "Jamais sur ta seule partie", "alerte", "rouge")]},
        # --- Le débat
        {"id": "g19", "chapitre": "Le débat", "pause": 3.5,
         "extraits": [("gli", 50.0, 53.0), ("nou", 54.0, 57.0), ("ban", 60.0, 63.0)],
         "texte": "Alors, le glitch d'argent illimité : pour moi, la méthode d'origine, c'est fini. Vicky, elle, y croit encore. Et toi : vrai ou faux ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi", "VRAI|OU FAUX ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_vraifaux", "titre": "ARGENT ILLIMITÉ|VRAI OU FAUX ?", "segments": ["g01", "g03", "g04", "g08", "g09"],
         "titre_yt": "GTA 6 : l'argent ILLIMITÉ, c'est fini ?! (vrai ou faux) 💰 #shorts",
         "description": "Le glitch du sac qui doublait ton argent : ce que disent les tests après la mise à jour du 8 décembre. Le verdict complet et le plan B dans la vidéo liée.",
         "abonne_voix": "vicky", "boucle": "Et retiens bien :", "guide_lie": "1712_glitch"},
        {"nom": "short_receleur", "titre": "NE VENDS PAS TON|BUTIN AVANT ÇA", "segments": ["g15", "g16", "g17"],
         "titre_yt": "GTA 6 : ne vends PAS ton butin avant d'avoir vu ça 💰 #shorts",
         "description": "150 000 $ sans glitch, et le bon receleur pour vendre deux fois plus cher. Le guide complet dans la vidéo liée.",
         "abonne_voix": "sunny", "boucle": "Retiens bien :", "guide_lie": "1712_glitch"},
    ],
}
