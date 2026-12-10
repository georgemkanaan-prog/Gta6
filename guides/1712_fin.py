"""Guide long (~6 min) : ne lance PAS la dernière mission de GTA 6 avant d'avoir coché la checklist de la meilleure fin (sans
spoiler) — relation « Hot Together », profil criminel des deux persos, épargne familiale à 2 M$, sauvegarde manuelle avant les
grands choix — puis le bonus à récupérer avant la fin : la Vitello façon Tron (sujet de Michelle). Duo Sunny/Vicky, relance
toutes les 30-40 s. Shorts (bandes-annonces) : « la Lambo Tron cachée » (quelle couleur ?) et « ne finis pas sans sauvegarder ».

Sources : mislead (TikTok : prérequis cachés de la meilleure fin, relation « Hot Together », profil criminel ni dans les deux
derniers niveaux ni « irrécupérable » — ne pas tuer de flics, viser les jambes —, épargne familiale au maximum = 2 millions
versés, sauvegarde manuelle avant les choix difficiles ; Vitello « Tron » : rassemblement de jour tout au nord du Gellhorn
Raceway, l'une des deux voitures, l'enregistrer si on veut, Euroform Automotive dans le centre de Vice City, livrées
« Cyberlines » 2 à 9, plus belle de nuit). Web : insider-gaming.com, beebom.com, gameleap.com (relation au max, profil
« Professional », 2 000 000 $ d'épargne, sauvegarde manuelle : on ne peut pas rejouer une mission), comicbook.com,
sportskeeda.com (Cyberlines chez Euroform, environ 2 600 $, désaccord : brille toujours la nuit, ou seulement sous la lumière).
Désaccords signalés à l'oral : sources de fans, Rockstar n'a rien confirmé.
"""

T = "extraits/tiktok/1712/"
T16 = "extraits/tiktok/1612/"

ABONNE = ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")

GUIDE = {
    "titre": "GTA 6 : ne lance PAS la dernière mission avant ÇA (la vraie fin, sans spoiler)",
    "revue": "23 planches + 2 fins de Shorts relues : vrais extraits sur chaque réplique (menus Relationship/Criminal Profile/Family Savings, carte Gellhorn, Euroform, livrées Cyberlines, Vitello de nuit), lèvres OK 23/23, un seul appel abonne par Short, voix de Sunny 100 % Misha (min 0,96). Corrigé : filigrane « @mislead » visible en haut des images Tron, extrait recadré (420 px) et 9 répliques refaites.",
    "dossier": "videos/guides/1712_fin",
    "disposition": "grand",
    "miniature": ("PAS LA FIN|AVANT ÇA ?!", "alerte"),
    "miniature_image": ("tro", 64.0),
    "miniature_y": 900,
    "clips": {
        "duo": ("extraits/instagram/1612/ig_DgnmMrCBNXz.mp4", 620, 1460, None, "fahim_clipz"),
        "ban": ("extraits/tiktok/1512/diez.gg_7717028329370471702.mp4", 0, 1920, None, "diez.gg"),
        "fin": (T + "mislead_7710933563843153166.mp4", 240, 1920, None, "mislead"),
        "tro": (T + "mislead_7716401952883510542.mp4", 420, 1920, None, "mislead"),
        "qb": (T16 + "mislead_7716368991156997389.mp4", 420, 1920, None, "mislead"),
        "tat": (T16 + "mislead_7715950021371333902.mp4", 420, 1920, None, "mislead"),
    },
    "masques": {"ban": [(630, 780)], "fin": [(1400, 1600)], "tro": [(1460, 1640)], "qb": [(1480, 1640)], "tat": [(1480, 1640)]},
    "sources_noms": ["vidéos TikTok de mislead et diez.gg", "reel Instagram de fahim_clipz",
                     "insider-gaming.com, beebom.com, gameleap.com (conditions de la meilleure fin)",
                     "comicbook.com, sportskeeda.com (Vitello Cyberlines)"],
    "hashtags": "#GTA6 #GTA6Astuces",
    "commentaire": "Tu en es où : relation, profil, épargne ? Et ta Vitello Tron, de quelle couleur ? Team Sunny ou team Vicky ? 👇",
    "tags": "GTA 6, GTA 6 fin, GTA 6 meilleure fin, GTA 6 bonne fin, GTA 6 dernière mission, GTA 6 sans spoiler, "
            "GTA 6 épargne familiale, GTA 6 profil criminel, GTA 6 relation, GTA 6 sauvegarde, GTA 6 Vitello, GTA 6 Tron, "
            "GTA 6 Cyberlines, GTA 6 Euroform, GTA 6 Gellhorn, GTA 6 guide, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu approches de la fin de GTA 6 et tu as peur de rater la bonne ? Le jeu ne te dit pas tout : voici, sans aucun spoiler, les quatre conditions que les joueurs ont repérées pour la meilleure fin — la relation, le profil criminel, l'épargne familiale et la sauvegarde manuelle. Bonus : la Vitello façon Tron à récupérer avant le générique.

Conditions trouvées par des joueurs et des guides de fans : Rockstar n'a rien confirmé, et une mise à jour peut les changer.""",
    "segments": [
        # --- Intro
        {"id": "f01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("tro", 62.0, 66.0), ("fin", 12.0, 16.0), ("fin", 84.0, 87.0)],
         "texte": "Stop. Ne lance pas la dernière mission de GTA 6 tout de suite. Le jeu ne te le dit pas, mais quatre choses peuvent te priver de la meilleure fin. Et zéro spoiler, promis.",
         "cartes": [(None, "Attention", "PAS LA FIN|AVANT ÇA", "4 conditions cachées", "alerte", "rouge")]},
        {"id": "f02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("fin", 16.0, 20.0), ("tro", 66.0, 70.0)],
         "texte": "Au programme : la checklist complète, et à la fin, un cadeau à récupérer avant le générique. Une Lambo qui brille comme dans Tron. Sunny, interdiction de sauter à la fin.",
         "cartes": [(None, "Au programme", "LA CHECKLIST", "+ la Lambo Tron", "oeil", "cyan")]},
        # --- 1. La relation
        {"id": "f03", "chapitre": "1. La relation Jason & Lucia", "pause": 1.0,
         "extraits": [("fin", 34.0, 36.0), ("qb", 14.0, 17.0), ("tat", 60.0, 63.0)],
         "texte": "Condition numéro un : la relation entre Jason et Lucia. D'après les joueurs, elle doit être au niveau le plus haut, « Hot Together », avant la fin.",
         "cartes": [(None, "Condition 1", "HOT|TOGETHER", "Relation au max", "ok", "rose")]},
        {"id": "f04", "chapitre": "1. La relation Jason & Lucia", "pause": 1.0, "voix": "vicky",
         "extraits": [("duo", 0.5, 3.5), ("duo", 6.0, 9.0), ("qb", 30.0, 33.0)],
         "texte": "Donc passe du temps à deux, et ne laisse pas sonner leurs appels. Un couple négligé, ça se paie… même dans GTA. Sunny, ton téléphone, il est en silencieux depuis quand ?",
         "cartes": [(None, "Le piège", "NE NÉGLIGE PAS", "Leurs appels", "alerte", "jaune")]},
        {"id": "f05", "chapitre": "1. La relation Jason & Lucia", "pause": 1.0,
         "extraits": [("qb", 54.0, 57.0), ("qb", 60.0, 63.0), ("fin", 36.0, 40.0)],
         "texte": "Depuis que mon ex m'a appelée à trois heures du matin. Pour monter la relation vite, on a un guide complet sur la chaîne : le coffre du Quick Buck, en alternant les deux persos.",
         "cartes": [(None, "Astuce", "+1 CŒUR", "Le coffre du Quick Buck", "ok", "vert")]},
        {"id": "f06", "chapitre": "1. La relation Jason & Lucia", "pause": 1.0, "voix": "vicky",
         "extraits": [("fin", 46.0, 50.0), ("tro", 24.0, 28.0)],
         "texte": "Si ce guide t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre. Et maintenant, la condition qui fait le plus mal.",
         "cartes": [ABONNE]},
        # --- 2. Le profil criminel
        {"id": "f07", "chapitre": "2. Le profil criminel", "pause": 1.0,
         "extraits": [("fin", 36.0, 40.0), ("fin", 50.0, 54.0)],
         "texte": "Condition numéro deux : ton profil criminel. Celui de Jason, et celui de Lucia. Il ne doit pas tomber dans les deux niveaux les plus bas, et surtout pas « irrécupérable ».",
         "cartes": [(None, "Condition 2", "PROFIL|CRIMINEL", "Jason ET Lucia", "alerte", "rouge")]},
        {"id": "f08", "chapitre": "2. Le profil criminel", "pause": 1.0, "voix": "vicky",
         "extraits": [("fin", 50.0, 53.0), ("fin", 53.0, 56.0)],
         "texte": "Concrètement : ne tue pas de policiers, évite les morts inutiles. Un joueur conseille même de viser les jambes. Les guides parlent du profil « professionnel » comme le bon.",
         "cartes": [(None, "La règle", "VISE|LES JAMBES", "Pas de flics tués", "oeil", "jaune")]},
        {"id": "f09", "chapitre": "2. Le profil criminel", "pause": 1.0,
         "extraits": [("fin", 12.0, 16.0), ("fin", 92.0, 95.0)],
         "texte": "Moi, en voiture, je suis très professionnelle. Je ne renverse que les poubelles. Et quelques boîtes aux lettres. Bon, d'accord, et un lampadaire.",
         "cartes": [(None, "Sunny au volant", "PRO ?", "Presque", "alerte", "rose")]},
        # --- 3. L'épargne familiale
        {"id": "f10", "chapitre": "3. L'épargne familiale à 2 M$", "pause": 1.0, "voix": "vicky",
         "extraits": [("fin", 61.0, 63.5), ("fin", 58.0, 60.0), ("fin", 66.0, 68.0)],
         "texte": "Condition numéro trois, la plus dure selon les joueurs : l'épargne familiale. Il faut la remplir au maximum. Deux millions de dollars.",
         "cartes": [(None, "Condition 3", "2 000 000 $", "Épargne familiale", "dollar", "jaune")]},
        {"id": "f11", "chapitre": "3. L'épargne familiale à 2 M$", "pause": 1.0,
         "extraits": [("fin", 61.0, 63.5), ("fin", 66.0, 68.0)],
         "texte": "Et attention : cet argent, tu ne le récupères pas. Il part dans l'épargne de la famille. Deux millions qui disparaissent de ton compte… pour une bonne fin.",
         "cartes": [(None, "Le piège", "ARGENT|BLOQUÉ", "Tu ne le revois plus", "alerte", "rouge")]},
        {"id": "f12", "chapitre": "3. L'épargne familiale à 2 M$", "pause": 1.0, "voix": "vicky",
         "extraits": [("ban", 30.0, 33.0), ("ban", 60.0, 63.0), ("fin", 58.0, 60.0)],
         "texte": "Le bon réflexe : verse un peu à chaque gros coup, plutôt que tout à la fin. Et pour gagner vite, notre guide « un million avant tout le monde » est sur la chaîne.",
         "cartes": [(None, "Astuce", "VERSE|AU FUR ET À MESURE", "Pas tout à la fin", "ok", "vert")]},
        {"id": "f13", "chapitre": "3. L'épargne familiale à 2 M$", "pause": 1.0,
         "extraits": [("fin", 66.0, 68.0), ("fin", 61.0, 63.5)],
         "texte": "Deux millions, c'est aussi le prix d'une Royal Oak dans un yacht. Choix difficile. Lucia ou la montre… Non, je plaisante. Quoique.",
         "cartes": [(None, "Dilemme", "LA FAMILLE|OU LA MONTRE", "Choix difficile", "oeil", "rose")]},
        # --- 4. La sauvegarde
        {"id": "f14", "chapitre": "4. La sauvegarde manuelle", "pause": 1.0, "voix": "vicky",
         "extraits": [("fin", 92.0, 95.0), ("fin", 12.0, 15.0)],
         "texte": "Condition numéro quatre, la plus simple, et pourtant tout le monde l'oublie : avant les grands choix de la fin, fais une sauvegarde manuelle.",
         "cartes": [(None, "Condition 4", "SAUVEGARDE|MANUELLE", "Avant les grands choix", "ok", "vert")]},
        {"id": "f15", "chapitre": "4. La sauvegarde manuelle", "pause": 1.0,
         "extraits": [("fin", 84.0, 87.0), ("fin", 46.0, 49.0)],
         "texte": "Pourquoi ? Parce que, d'après les guides, GTA 6 ne te laisse pas rejouer une mission depuis le menu. Si tu fais le mauvais choix, seule une vieille sauvegarde te sauve.",
         "cartes": [(None, "Pourquoi", "PAS DE|RETOUR", "Mission non rejouable", "alerte", "rouge")]},
        {"id": "f16", "chapitre": "4. La sauvegarde manuelle", "pause": 1.0, "voix": "vicky",
         "extraits": [("fin", 15.0, 19.0), ("fin", 92.0, 95.0)],
         "texte": "Garde même deux emplacements différents. Une erreur d'emplacement, et tu écrases ta bonne sauvegarde. Sunny l'a fait. Trois fois.",
         "cartes": [(None, "Pro tip", "2 EMPLACEMENTS", "Ne l'écrase pas", "oeil", "cyan")]},
        {"id": "f17", "chapitre": "4. La sauvegarde manuelle", "pause": 1.0,
         "extraits": [("fin", 86.0, 89.0), ("fin", 50.0, 53.0)],
         "texte": "Quatre fois. Mais la quatrième, c'était pour tester. Et attention : ce sont des conditions trouvées par des joueurs. Rockstar n'a rien confirmé, et les guides ne sont pas tous d'accord.",
         "cartes": [(None, "Honnêtement", "PAS CONFIRMÉ", "Par Rockstar", "alerte", "jaune")]},
        # --- 5. Bonus Tron
        {"id": "f18", "chapitre": "5. Bonus : la Lambo Tron avant la fin", "pause": 1.0, "voix": "vicky",
         "extraits": [("tro", 8.0, 10.0), ("tro", 64.0, 68.0)],
         "texte": "Et maintenant, le cadeau. Avant la fin, récupère cette voiture : la Pegassi Vitello. Avec la bonne livrée, elle brille comme dans Tron.",
         "cartes": [(None, "Bonus", "LA LAMBO|TRON", "Pegassi Vitello", "voiture", "rose")]},
        {"id": "f19", "chapitre": "5. Bonus : la Lambo Tron avant la fin", "pause": 1.0,
         "extraits": [("tro", 10.0, 14.0), ("tro", 14.0, 17.0), ("tro", 24.0, 27.0)],
         "texte": "Va au Gellhorn Raceway, tout au nord du circuit. Et surtout, de jour : un rassemblement de voitures avec deux Vitello. Prends n'importe laquelle.",
         "cartes": [(None, "Étape 1", "GELLHORN|RACEWAY", "Au nord, de jour", "carte", "jaune")]},
        {"id": "f20", "chapitre": "5. Bonus : la Lambo Tron avant la fin", "pause": 1.0, "voix": "vicky",
         "extraits": [("tro", 27.0, 30.0), ("tro", 32.0, 36.0), ("tro", 36.0, 39.0)],
         "texte": "Tu peux l'enregistrer chez toi si tu veux la garder, ce n'est pas obligatoire. Puis direction Euroform Automotive, dans le centre de Vice City.",
         "cartes": [(None, "Étape 2", "EUROFORM", "Centre de Vice City", "carte", "cyan")]},
        {"id": "f21", "chapitre": "5. Bonus : la Lambo Tron avant la fin", "pause": 1.0,
         "extraits": [("tro", 48.0, 52.0), ("tro", 52.0, 56.0), ("tro", 56.0, 60.0)],
         "texte": "Dans les livrées personnalisables, choisis « Cyberlines ». Il y a plusieurs versions : violet, vert, bleu, rouge… Environ deux mille six cents dollars selon un guide.",
         "cartes": [(None, "Étape 3", "CYBERLINES", "Choisis ta couleur", "voiture", "rose")]},
        {"id": "f22", "chapitre": "5. Bonus : la Lambo Tron avant la fin", "pause": 1.0, "voix": "vicky",
         "extraits": [("tro", 62.0, 66.0), ("tro", 68.0, 72.5)],
         "texte": "Et elle est plus belle la nuit. Petit désaccord : certains disent qu'elle brille toute seule, d'autres seulement sous la lumière. Teste, et dis-nous.",
         "cartes": [(None, "La nuit", "ELLE BRILLE", "Seule ou sous la lumière ?", "oeil", "cyan")]},
        # --- Le débat
        {"id": "f23", "chapitre": "Le débat", "pause": 3.5,
         "extraits": [("tro", 64.0, 68.0), ("tro", 56.0, 60.0), ("fin", 61.0, 63.5)],
         "texte": "Alors : ta Vitello, tu la mets en quelle couleur ? Moi, violet, évidemment. Et toi, tu as déjà coché les quatre conditions ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi", "QUELLE|COULEUR ?", "Team Sunny ou team Vicky", "alerte", "rose"), ABONNE]},
    ],
    "shorts": [
        {"nom": "short_tron", "titre": "LA LAMBO TRON|CACHÉE", "segments": ["f18", "f19", "f20", "f21", "f22"],
         "titre_yt": "GTA 6 : la Lambo TRON cachée (et comment l'avoir) 💜 #shorts",
         "description": "La Pegassi Vitello façon Tron : Gellhorn Raceway de jour, Euroform Automotive, livrée Cyberlines. Quelle couleur pour toi ? La checklist de la fin dans la vidéo liée.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1712_fin"},
        {"nom": "short_sauvegarde", "titre": "NE FAIS PAS LA|DERNIÈRE MISSION", "segments": ["f01", "f10", "f11", "f14", "f15"],
         "titre_yt": "GTA 6 : ne fais PAS la dernière mission avant d'avoir vu ça ⚠️ #shorts",
         "description": "Deux millions bloqués et une mission impossible à rejouer : sauvegarde avant les grands choix. La checklist complète de la meilleure fin dans la vidéo liée.",
         "abonne_voix": "vicky", "boucle": "Retiens bien :", "guide_lie": "1712_fin"},
    ],
}
