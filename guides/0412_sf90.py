"""Guide (~5 min) : GTA 6 — la « Ferrari SF90 » (Grotti Itali RSX) gratuite posée sur une dépanneuse + le container
d'armes juste à côté + 2 supercars gratuites en container. Sunny + Vicky (pilier SUPERCARS, « où + comment »).

Brief qualité 03/12 : résultat montré dans les 15 premières secondes ; chaque phrase = l'image correspondante
(timestamps pris dans les transcriptions) ; clips verticaux entiers, sous-titres source coupés (y0/y1) ou masqués.

Sources : 1deflay (dépanneuse en bas à droite de Port Gellhorn, sous Kelly County ; déjà déverrouillée ; traqueur avancé :
finir la liste de Randy et le job Mamba GT puis Pay'n'Spray ; container à gauche de Port Gellhorn : bateau, échelle,
bulldozer, 4 armes, lance-roquettes, gilet) ; guides écrits (la RSX = parodie de la SF90, aussi vue garée rue de l'Ocean
View, avec le cloneur de clés) ; mislead (Emerus Black Widow, container jaune au nord-est de Port Vice City, outil de
découpe du chapitre 3) ; diez.gg (McLaren Senna carbone, container du port, sans traqueur, revente 30 000 $).
Le « 3 millions » des réseaux n'est confirmé par aucune source : on ne l'annonce pas.
"""

T = "extraits/tiktok/0412/"

GUIDE = {
    "titre": "GTA 6 : une FERRARI gratuite… posée sur une DÉPANNEUSE ?!",
    "revue": "✅ image = texte sur 10/10 segments (dépanneuse, carte sous Kelly County, container, bulldozer, Emerus, Senna) ; clips verticaux entiers nets ; sous-titres source coupés ; crédit 2,5 s par segment ; hook : Ferrari à l'écran dès 0 s ; Vicky présente. Réserves : Emerus filmée de nuit (sombre), segment s08 (port) image moyenne.",
    "dossier": "videos/guides/0412_sf90",
    "disposition": "grand",
    "miniature": ("FERRARI|GRATUITE ?!", "voiture"),
    "miniature_image": ("sf90", 45.5),
    "miniature_y": 700,
    "miniature_cercle": (880, 420, 230),
    "clips": {
        "sf90": (T + "1deflay_7714690407963069709.mp4", 600, 1550, None, "1deflay"),
        "conteneurs": (T + "mislead_7714227448153509133.mp4", 0, 1480, None, "mislead"),
        "senna": (T + "diez.gg_7713282839176842518.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"senna": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de 1deflay, mislead et diez.gg", "guides écrits sur la Grotti Itali RSX et les containers Scoop"],
    "hashtags": "#GTA6 #GTA6Supercar",
    "commentaire": "Tu gardes la Ferrari ou tu la revends ? Et tu as trouvé une autre supercar en container ? 👇",
    "tags": "GTA 6, GTA 6 Ferrari, GTA 6 SF90, GTA 6 Grotti Itali RSX, GTA 6 voiture gratuite, GTA 6 supercar gratuite, "
            "GTA 6 container, GTA 6 Port Gellhorn, GTA 6 Emerus, GTA 6 McLaren Senna, GTA 6 traqueur, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu rêves d'une Ferrari dans GTA 6 mais tu n'as pas le budget ? Il y en a une, déjà déverrouillée, posée sur une dépanneuse près de Port Gellhorn. On te montre exactement où, comment la garder malgré son traqueur, le container rempli d'armes juste à côté, et deux autres supercars gratuites cachées dans des containers.

Le prix de « 3 millions » qui circule n'est confirmé nulle part : on ne te le promet pas. Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "s01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("sf90", 41.0, 44.3), ("sf90", 44.3, 48.9)],
         "texte": "Regarde ça. Une Ferrari SF90, déjà déverrouillée, posée sur une dépanneuse. Tu montes, tu descends de la remorque, et elle est à toi. Gratuite. Moi qui roule en trottinette depuis trois jours… je suis jalouse.",
         "cartes": [(None, "Pilier supercars", "FERRARI|GRATUITE", "Sur une dépanneuse", "voiture", "rouge")]},
        {"id": "s02", "chapitre": "Où la trouver", "pause": 1.2,
         "extraits": [("sf90", 34.5, 40.9), ("sf90", 40.9, 44.3)],
         "texte": "Où ? En bas à droite de Port Gellhorn, juste sous Kelly County. Tu vois le petit chemin dans les arbres ? La dépanneuse est garée là, avec la Ferrari dessus. Pas de garde, pas de combat.",
         "cartes": [(None, "Où", "SUD DE|PORT GELLHORN", "Sous Kelly County", "carte", "cyan")]},
        {"id": "s03", "chapitre": "Où la trouver", "pause": 1.2, "voix": "vicky",
         "extraits": [("sf90", 44.3, 48.9), ("sf90", 49.0, 54.0)],
         "texte": "Ici Vicky. Petit détail : dans le jeu, elle s'appelle la Grotti Itali RSX, c'est la Ferrari SF90 de Leonida. Et attention, Sunny, elle a un traqueur avancé. Tu la voles, elle te dénonce.",
         "cartes": [(None, "Le piège", "TRAQUEUR|AVANCÉ", "Grotti Itali RSX", "alerte", "rouge")]},
        {"id": "s04", "chapitre": "La garder pour toujours", "pause": 1.2,
         "extraits": [("sf90", 49.0, 54.5), ("sf90", 54.5, 59.0)],
         "texte": "Pour la garder, finis d'abord la liste de souhaits de Randy et le job de la Mamba GT. Ensuite, tu prends la Ferrari, et direct au Pay'n'Spray : il enlève le traqueur. Si ça t'aide, abonne-toi, ça nous motive à continuer.",
         "cartes": [(None, "Comment", "RANDY|PUIS PAY'N'SPRAY", "Le traqueur saute", "ok", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "s05", "chapitre": "Le container d'armes à côté", "pause": 1.2, "voix": "vicky",
         "extraits": [("sf90", 12.1, 16.3), ("sf90", 16.3, 18.6), ("sf90", 18.6, 24.7)],
         "texte": "Et pendant que tu es dans le coin, va côté gauche de Port Gellhorn. Un bateau t'attend sur la rive. Traverse jusqu'à l'île, monte l'échelle, et marche tout droit jusqu'au container jaune.",
         "cartes": [(None, "Bonus", "CÔTÉ GAUCHE|DU PORT", "Bateau puis échelle", "carte", "jaune")]},
        {"id": "s06", "chapitre": "Le container d'armes à côté", "pause": 1.2,
         "extraits": [("sf90", 24.7, 28.6), ("sf90", 29.0, 34.0)],
         "texte": "Il est bloqué ? Prends le bulldozer à côté et dégage l'entrée. Puis force la porte. Dedans : quatre armes avec accessoires, un lance-roquettes et un gilet pare-balles. Sans tirer une seule balle. Le shopping comme je l'aime.",
         "cartes": [(None, "Dedans", "4 ARMES|+ ROQUETTES", "Et un gilet", "manette", "vert")]},
        {"id": "s07", "chapitre": "2 autres supercars en container", "pause": 1.2, "voix": "vicky",
         "extraits": [("conteneurs", 13.5, 19.2), ("conteneurs", 19.2, 26.0)],
         "texte": "Et ce n'est pas la seule. Au nord-est de Port Vice City, dans un container jaune, il y a l'Emerus Black Widow. Il te faut l'outil de découpe, débloqué au chapitre trois. Tu coupes le cadenas, et tu sors au volant.",
         "cartes": [(None, "Supercar n°2", "EMERUS|BLACK WIDOW", "Nord-est de Port Vice City", "voiture", "cyan")]},
        {"id": "s08", "chapitre": "2 autres supercars en container", "pause": 1.2,
         "extraits": [("conteneurs", 26.0, 28.9), ("senna", 12.0, 16.6)],
         "texte": "Par contre, l'immatriculer coûte cher. Pour une gratuite à cent pour cent, va au port en bateau, et monte par l'échelle.",
         "cartes": [(None, "Supercar n°3", "PAR LE|PORT", "En bateau, puis l'échelle", "carte", "jaune")]},
        {"id": "s09", "chapitre": "2 autres supercars en container", "pause": 1.2, "voix": "vicky",
         "extraits": [("senna", 16.6, 21.4), ("senna", 30.5, 36.0)],
         "texte": "Élimine les gardes en silence, va à droite, saute la clôture : container. Dedans, une McLaren Senna en carbone. Sans traqueur. Tu la gardes, ou tu la revends trente mille dollars.",
         "cartes": [(None, "Supercar n°3", "SENNA|CARBONE", "Sans traqueur", "ok", "vert")]},
        {"id": "s10", "chapitre": "2 autres supercars en container", "pause": 3.5,
         "extraits": [("sf90", 54.5, 59.0), ("senna", 30.5, 36.0)],
         "texte": "Alors, Vicky, la Ferrari ou la Senna ? Moi, la Ferrari, évidemment, elle va avec mon vernis. Et toi : tu la gardes ou tu la revends ? Dis-le en commentaire. Et abonne-toi si ça t'a aidé, ça nous encourage à continuer, avec du GTA 6 tous les jours. Bisous !",
         "cartes": [(None, "Question du jour", "TU GARDES|OU REVENDS ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_ferrari", "titre": "FERRARI|GRATUITE ?!", "segments": ["s01", "s02", "s04"],
         "titre_yt": "GTA 6 : une FERRARI gratuite sur une dépanneuse ?! 🏎️ #shorts",
         "description": "Déjà déverrouillée, sous Kelly County. Comment la garder malgré le traqueur : dans la vidéo."},
        {"nom": "short_container", "titre": "SUPERCARS|EN CONTAINER", "segments": ["s07", "s09"],
         "titre_yt": "GTA 6 : 2 SUPERCARS cachées dans des containers 📦 #shorts",
         "description": "Emerus Black Widow et McLaren Senna carbone : où les trouver."},
    ],
}
