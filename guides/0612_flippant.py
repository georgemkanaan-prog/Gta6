"""Vidéo (~4 min) : les 4 secrets les plus FLIPPANTS de GTA 6. Duo : Vicky a peur, Sunny se moque d'elle.

Sources : guides écrits (iggm.com et autres : python géant dans un marais au nord-ouest des bases des Kingfishers / Gullet
Marsh, téléphone dans l'herbe, vidéo d'une femme attrapée par la jambe ; hydroglisseur conseillé ; pas de récompense
vérifiée ; lieu précis variable selon les guides) -> AUCUN clip TikTok trouvé : nos cartes seules ("sans_jeu").
diez.gg (grange près de Port Gellhorn, plan d'évasion, trappe, tunnel, prisonniers sous les gravats, Desert Eagle doré,
deux hommes qui t'enferment, code 120113 du garage, muscle car chromée ~30 000 $) ; mislead (nuit, parking de Washington
Beach, tueur à gages, OVNI, hôtel au toit tordu, silhouette à la craie, sniper unique, vidéo d'enlèvement) ;
weissstudiode (route de Lummox County la nuit : brouillard, lumière verte, voix, femme sur la route, moteur bloqué).
"""

T = "extraits/tiktok/0612/"

GUIDE = {
    "titre": "GTA 6 : les 4 secrets les plus FLIPPANTS… tu oserais ?!",
    "revue": "✅ image = texte sur 13/13 segments (route de Lummox, créature dans le brouillard, grange, tunnel, code 120113, parking de nuit, hôtel, sniper ; python et téléphone en cartes seules, faute de clip, avec « selon les guides ») ; sous-titres et facecam source masqués ; crédit 2,5 s ; hook : créature de la route dès 0 s ; Vicky présente. Réserves : clip de la grange étroit et un peu flou ; scènes de nuit sombres malgré l'éclaircissement.",
    "dossier": "videos/guides/0612_flippant",
    "disposition": "grand",
    "miniature": ("NE VA PAS|LÀ-BAS ?!", "alerte"),
    "miniature_image": ("route", 46.0),
    "miniature_y": 650,
    "clips": {
        "prison": (T + "diez.gg_7714802917340990742.mp4", 0, 1920, None, "diez.gg"),
        "alien": (T + "mislead_7713723056413265166.mp4", 0, 1400, None, "mislead"),
        "route": (T + "weissstudiode_7715119842788936999.mp4", 0, 880, None, "weissstudiode"),
    },
    "masques": {"prison": [(630, 790)]},
    "eclairer": {"alien": 0.5, "route": 0.4, "prison": 0.3},
    "sources_noms": ["vidéos TikTok de diez.gg, mislead et weissstudiode", "guides écrits sur l'easter egg du python (iggm.com)"],
    "hashtags": "#GTA6 #GTA6Secret",
    "commentaire": "Team Sunny (même pas peur) ou team Vicky (plus jamais) ? 😱👇",
    "tags": "GTA 6, GTA 6 easter egg, GTA 6 secret, GTA 6 flippant, GTA 6 python, GTA 6 serpent, GTA 6 téléphone, GTA 6 OVNI, "
            "GTA 6 alien, GTA 6 évasion, GTA 6 Desert Eagle doré, GTA 6 route hantée, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu cherches les secrets qui font vraiment peur dans GTA 6 ? Un python géant et un téléphone abandonné, un tunnel d'évasion qui se referme sur toi, un OVNI au-dessus d'un tueur à gages, et une route où ta voiture refuse de redémarrer. Vicky a eu peur, Sunny s'est moquée.

Le secret du python est décrit par des guides de joueurs (lieu exact variable) : on le montre avec nos propres cartes. Rien n'est confirmé par Rockstar.""",
    "segments": [
        {"id": "f01", "chapitre": "Intro", "pause": 0.5, "voix": "vicky",
         "extraits": [("route", 43.5, 49.0), ("alien", 59.5, 63.0)],
         "texte": "Je vais être honnête : cette vidéo, je l'ai préparée avec toutes les lumières allumées. Voici les quatre secrets les plus flippants de GTA 6. Et Sunny a promis de ne pas se moquer.",
         "cartes": [(None, "Secrets", "4 SECRETS|FLIPPANTS", "Âmes sensibles…", "alerte", "rouge")]},
        {"id": "f02", "chapitre": "Intro", "pause": 0.8,
         "extraits": [("route", 12.0, 20.0)],
         "texte": "J'ai rien promis du tout. Vicky a peur de tout. La semaine dernière, elle a crié devant un flamant rose.",
         "cartes": [(None, "Sunny", "MÊME PAS|PEUR", "Enfin, presque", "ok", "rose")]},
        {"id": "f03", "chapitre": "N°1 : le python et le téléphone", "pause": 1.0, "voix": "vicky", "sans_jeu": True,
         "texte": "Numéro un, le pire. Dans un marais, au nord-ouest des cabanes des Kingfishers, il y a un python géant. Et juste à côté de sa queue, un téléphone, posé dans l'herbe.",
         "cartes": [(None, "Secret n°1", "LE PYTHON|GÉANT", "Marais au nord-ouest des Kingfishers", "alerte", "vert"),
                    ("téléphone", "Secret n°1", "UN TÉLÉPHONE|DANS L'HERBE", "À côté de sa queue", "oeil", "jaune")]},
        {"id": "f04", "chapitre": "N°1 : le python et le téléphone", "pause": 1.0, "voix": "vicky", "sans_jeu": True,
         "texte": "Tu le ramasses. Il y a une vidéo. Une femme se filme au bord de l'eau, tranquille. Et d'un coup, quelque chose lui attrape la jambe. Fin de la vidéo. Je ne dormirai plus jamais.",
         "cartes": [(None, "La vidéo", "UNE FEMME|AU BORD DE L'EAU", "Elle se filme…", "oeil", "cyan"),
                    ("attrape", "La vidéo", "QUELQUE CHOSE|L'ATTRAPE", "Fin de la vidéo", "alerte", "rouge")]},
        {"id": "f05", "chapitre": "N°1 : le python et le téléphone", "pause": 1.0, "sans_jeu": True,
         "texte": "Vicky a hurlé. Moi, j'ai une question : pourquoi tu te filmes les pieds dans un marais plein d'alligators ? Le serpent a juste fait son travail. Pour y aller, prends un hydroglisseur. Et si on te fait frissonner, abonne-toi, ça nous motive.",
         "cartes": [(None, "Comment y aller", "EN HYDRO-|GLISSEUR", "Le plus simple, selon les guides", "carte", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "f06", "chapitre": "N°2 : le tunnel de l'évasion", "pause": 1.0, "voix": "vicky",
         "extraits": [("prison", 0.0, 3.8), ("prison", 14.0, 22.0)],
         "texte": "Numéro deux. Près de Port Gellhorn, une vieille grange. Au mur, le plan d'une évasion de prison. Et dans le sol, une trappe. Bien sûr, il faut descendre.",
         "cartes": [(None, "Secret n°2", "LA GRANGE|DE L'ÉVASION", "Près de Port Gellhorn", "carte", "jaune")]},
        {"id": "f07", "chapitre": "N°2 : le tunnel de l'évasion", "pause": 1.0, "voix": "vicky",
         "extraits": [("prison", 22.0, 28.0), ("prison", 40.0, 47.8)],
         "texte": "Au bout du tunnel : des prisonniers coincés sous les gravats. Et quand tu repars, deux hommes parlent au-dessus de toi, et ils t'enferment. Attends qu'ils partent, monte l'échelle, et tire dans les planches.",
         "cartes": [(None, "Le piège", "ILS T'EN-|FERMENT", "Attends, puis tire dans les planches", "cadenas", "rouge")]},
        {"id": "f08", "chapitre": "N°2 : le tunnel de l'évasion", "pause": 1.0,
         "extraits": [("prison", 6.0, 8.0), ("prison", 56.0, 62.0), ("prison", 62.0, 67.5)],
         "texte": "Moi, je retiens surtout le Desert Eagle doré, à côté des prisonniers. Et la carte au sol, avec un code : un, deux, zéro, un, un, trois. Il ouvre un garage, avec une muscle car chromée et dorée. Plus de trente mille dollars à la revente.",
         "cartes": [(None, "La récompense", "120113", "Le code du garage", "cadenas", "vert")]},
        {"id": "f09", "chapitre": "N°3 : l'OVNI et le tueur", "pause": 1.0, "voix": "vicky",
         "extraits": [("alien", 33.0, 39.0), ("alien", 59.5, 63.5)],
         "texte": "Numéro trois. La nuit, monte en haut d'un parking de Washington Beach. Une voiture, un tueur à gages au téléphone. Et d'un coup, il meurt. Sur le toit d'en face, quelque chose s'envole. Très vite.",
         "cartes": [(None, "Secret n°3", "LE PARKING|LA NUIT", "Washington Beach", "oeil", "cyan")]},
        {"id": "f10", "chapitre": "N°3 : l'OVNI et le tueur", "pause": 1.0, "voix": "vicky",
         "extraits": [("alien", 75.0, 81.0), ("alien", 93.0, 102.0)],
         "texte": "Va à l'hôtel au toit tordu, entre par derrière, et prends l'ascenseur jusqu'au toit. Là-haut : la silhouette du tueur, tracée à la craie, et son fusil de sniper unique, déjà équipé.",
         "cartes": [(None, "La récompense", "SNIPER|UNIQUE", "Sur le toit de l'hôtel", "manette", "vert")]},
        {"id": "f11", "chapitre": "N°3 : l'OVNI et le tueur", "pause": 1.0,
         "extraits": [("alien", 120.0, 128.5)],
         "texte": "Et sur place, une vidéo : le sniper se fait aspirer. Par des extraterrestres. Vicky, respire. C'est un jeu. Les aliens ne vont pas venir te chercher. Enfin, je crois.",
         "cartes": [(None, "Sunny", "ASPIRÉ|PAR UN OVNI", "Vicky, respire", "oeil", "rose")]},
        {"id": "f12", "chapitre": "N°4 : la route de la nuit", "pause": 1.0, "voix": "vicky",
         "extraits": [("route", 22.0, 34.0), ("route", 40.0, 49.0)],
         "texte": "Numéro quatre. Dans le comté de Lummox, au nord, une route, la nuit. Du brouillard, une lumière verte, des voix. Une femme au milieu de la route. Elle court vers ta voiture. Et ton moteur ne redémarre plus.",
         "cartes": [(None, "Secret n°4", "LA ROUTE|DE LUMMOX", "Seulement la nuit", "alerte", "vert")]},
        {"id": "f13", "chapitre": "N°4 : la route de la nuit", "pause": 3.5,
         "extraits": [("route", 43.5, 49.0), ("alien", 59.5, 63.0)],
         "texte": "Alors, ce soir, tu y vas ? Ou tu fais comme Vicky : tu regardes nos vidéos sous la couette ? Team Sunny, même pas peur, ou team Vicky, plus jamais ? Dis-le en commentaire. Et abonne-toi si ça t'a plu, ça nous encourage. Bisous !",
         "cartes": [(None, "À toi de voter", "TEAM SUNNY|OU VICKY ?", "Même pas peur, ou plus jamais ?", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_python", "titre": "LE PYTHON ET|LE TÉLÉPHONE", "segments": ["f03", "f04", "f05"],
         "titre_yt": "GTA 6 : ce téléphone trouvé près d'un python cache une vidéo FLIPPANTE 🐍 #shorts",
         "description": "Vicky a eu peur, Sunny s'est moquée. Et toi, tu irais dans ce marais ?"},
        {"nom": "short_route", "titre": "NE ROULE PAS|ICI LA NUIT", "segments": ["f01", "f12", "f13"],
         "titre_yt": "GTA 6 : ne roule JAMAIS sur cette route la nuit 😱 Sunny contre Vicky #shorts",
         "description": "Brouillard, voix, moteur bloqué. Team Sunny (même pas peur) ou team Vicky ?"},
    ],
}
