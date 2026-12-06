"""Guide court (~2 min) + Short : 5 réglages à changer TOUT DE SUITE dans GTA 6 (reel Instagram DgkksaxJsT7 de Michelle,
créateur français, 3K likes ; notre ancienne vidéo « Réglages » avait un bon CTR). Duo Sunny/Vicky.

Sources : rsknxzu (Instagram reel « partie 2 » + TikTok « partie 1 ») : menus Jeu (vitesse de déplacement : Courir),
Affichage (intensité du flou cinétique à 0, avant/après), Interface (réticule en point, unités métriques / 24 h),
Caméra (hauteur de tous les véhicules : Élevée ; balancement de l'arme et secousses : non ; mouvements de caméra à 0),
Jeu (aide à la visée partielle, intensité 4), Manette (courbe de réactivité : linéaire ; zones mortes à 3).
Croisé avec redbull.com, dexerto.com, thedroidguy.com, jeuxvideo.com (flou par défaut à 3 sur 10 ; certains conseillent
1 plutôt que 0 sur TV OLED à 30 i/s : désaccord signalé). Images de conduite en plus : callmejusto (Instagram).
"""

I = "extraits/instagram/1212/"
T = "extraits/tiktok/1212/"

GUIDE = {
    "titre": "GTA 6 : 5 réglages à changer TOUT DE SUITE ?!",
    "revue": "✅ vrais extraits sur 9/9 segments : les vrais menus (Affichage, Caméra, Jeu, Manette, Interface) + avant/après du flou ; sous-titres incrustés de la source masqués, ni webcam ni titre source ; lèvres OK 9/9 ; abonnement r07 (~1 min) + r09 ; 1 min 47. Short 5 réglages : menu du flou dès 0 s, fin renvoi guide + abonnement + boucle.",
    "dossier": "videos/guides/1212_reglages",
    "disposition": "grand_gauche",
    "miniature": ("5 RÉGLAGES|?!", "alerte"),
    "miniature_image": ("p2", 28.0),
    "miniature_y": 500,
    "clips": {
        "p2": (I + "ig_DgkksaxJsT7.mp4", 0, 1920, None, "rsknxzu"),
        "p1": (T + "rsknxzu_7714326476006558978.mp4", 0, 1920, None, "rsknxzu"),
        "route": (I + "callmejusto_Dgl2nM_x_vG.mp4", 770, 1640, None, "callmejusto"),
    },
    "masques": {"p2": [(1170, 1350)], "p1": [(1170, 1350)]},
    "sources_noms": ["vidéos de rsknxzu (Instagram et TikTok) et callmejusto (Instagram)",
                     "redbull.com, dexerto.com, thedroidguy.com, jeuxvideo.com (réglages conseillés)"],
    "hashtags": "#GTA6 #GTA6Reglages",
    "commentaire": "Flou à 0 ou à 1 ? Team Sunny ou team Vicky ? Et toi, quel réglage tu as changé en premier ? ⚙️👇",
    "tags": "GTA 6, GTA 6 réglages, GTA 6 paramètres, GTA 6 flou cinétique, GTA 6 motion blur, GTA 6 caméra, "
            "GTA 6 meilleurs réglages PS5, GTA 6 Xbox réglages, GTA 6 visée, GTA 6 conduite, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Ton GTA 6 te paraît flou, la caméra bouge trop et la conduite est pénible ? Ces 5 réglages changent tout, sur PS5 comme sur Xbox : on te montre exactement où ils sont dans les menus, et la différence avant/après.

Réglages conseillés par des joueurs : ils peuvent changer avec les mises à jour.""",
    "segments": [
        {"id": "r01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("p2", 26.0, 29.8), ("p2", 30.0, 30.45), ("p2", 25.4, 25.9)],
         "texte": "Ton GTA 6 est flou ? C'est pas ta télé. C'est ce réglage. Et il y en a quatre autres à changer tout de suite.",
         "cartes": [(None, "Réglage n°1", "FLOU À 0", "Onglet Affichage", "alerte", "rouge")]},
        {"id": "r02", "chapitre": "1. Le flou", "pause": 1.0, "voix": "vicky",
         "extraits": [("p2", 26.0, 29.8), ("p2", 55.0, 57.0)],
         "texte": "Numéro un : dans Affichage, l'intensité du flou cinétique est à trois par défaut. Mets-la à zéro : l'image devient bien plus nette en voiture.",
         "cartes": [(None, "Affichage", "FLOU|CINÉTIQUE : 0", "Par défaut : 3", "oeil", "cyan")]},
        {"id": "r03", "chapitre": "2. La caméra en voiture", "pause": 1.0,
         "extraits": [("p2", 55.0, 60.0), ("p2", 60.0, 62.0), ("route", 0.0, 3.5)],
         "texte": "Numéro deux : dans Caméra, passe la hauteur de tous les véhicules sur élevée. Tu vois la route de plus loin, et tu rentres moins dans les autres. Enfin, en théorie.",
         "cartes": [(None, "Caméra", "VÉHICULES :|ÉLEVÉE", "Tu vois plus loin", "voiture", "jaune")]},
        {"id": "r04", "chapitre": "3. Les secousses", "pause": 1.0, "voix": "vicky",
         "extraits": [("p2", 62.5, 66.5), ("p2", 66.5, 68.0)],
         "texte": "Numéro trois : juste en dessous, désactive le balancement de l'arme et les secousses de caméra, et mets les mouvements de caméra à zéro. Ta visée devient bien plus stable.",
         "cartes": [(None, "Caméra", "SECOUSSES :|NON", "Mouvements à 0", "ok", "vert")]},
        {"id": "r05", "chapitre": "4. Courir sans cliquer", "pause": 1.0,
         "extraits": [("p2", 12.5, 16.0), ("p2", 17.0, 21.0)],
         "texte": "Numéro quatre : dans Jeu, mets la vitesse de déplacement sur courir, et pareil en combat. Stick à fond, ton perso court tout seul. Ta manette te dit merci.",
         "cartes": [(None, "Jeu", "COURIR|AUTO", "Plus besoin de cliquer", "ok", "cyan")]},
        {"id": "r06", "chapitre": "5. La visée", "pause": 1.0, "voix": "vicky",
         "extraits": [("p1", 42.0, 45.5), ("p1", 46.0, 50.0)],
         "texte": "Numéro cinq : dans Manette, passe la courbe de réactivité de la visée sur linéaire. Tu passes d'une cible à l'autre beaucoup plus facilement. Si tu n'en gardes qu'un, c'est lui.",
         "cartes": [(None, "Manette", "VISÉE :|LINÉAIRE", "Le plus important", "alerte", "jaune")]},
        {"id": "r07", "chapitre": "Les bonus", "pause": 1.0,
         "extraits": [("p1", 22.0, 27.0), ("p2", 30.5, 33.5), ("p2", 37.0, 38.5)],
         "texte": "Bonus : aide à la visée en partielle, intensité quatre, et le réticule en point : il prend moins de place à l'écran. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Bonus", "RÉTICULE|EN POINT", "Aide à la visée : 4", "oeil", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "r08", "chapitre": "Les bonus", "pause": 1.0, "voix": "vicky",
         "extraits": [("p2", 46.5, 51.0), ("p1", 54.0, 57.0)],
         "texte": "Et tout en bas d'Interface : distances en mètres, poids en kilos, et l'heure sur vingt-quatre heures. Fini les miles.",
         "cartes": [(None, "Interface", "MÈTRES|ET KILOS", "Heure sur 24 h", "carte", "cyan")]},
        {"id": "r09", "chapitre": "Le débat", "pause": 3.5,
         "extraits": [("p2", 26.0, 29.8), ("p2", 30.0, 30.45), ("route", 12.0, 16.0)],
         "texte": "Attention quand même : sur certaines télés OLED, le flou à zéro peut saccader. Alors flou à zéro, ou à un ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "0 OU 1 ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_reglages", "titre": "5 RÉGLAGES|TOUT DE SUITE", "segments": ["r01", "r02", "r03", "r04", "r05", "r06"],
         "titre_yt": "GTA 6 : 5 réglages à changer TOUT DE SUITE ⚙️ #shorts",
         "description": "Flou, caméra, secousses, course, visée : les 5 réglages qui rendent GTA 6 plus beau et plus agréable, avec les menus.",
         "abonne_voix": "vicky", "boucle": "Alors, premier réglage :", "guide_lie": "1212_reglages"},
    ],
}
