"""Actu du 04.12 (~5 min) : patchs correctifs, Take-Two contre les faux portages PC, toujours pas de date pour le mode
en ligne ; pilier bases militaires (le tank qui fait ouvrir les portes de Mile Zero) ; glitch de duplication de voitures
(un joueur, prudence) ; animaux légendaires ; séquence humour « ce qui n'a aucun sens dans GTA 6 ».

Sources : hardwareluxx (deux gros patchs correctifs, missions bloquées) ; rapports sur le retrait du projet ScarlettPort et
d'environ 7 900 dépôts GitHub après une plainte de Take-Two ; pas d'annonce du mode en ligne au 02/12 ; mislead (tank du
bunker, entrée nord de Mile Zero Air Station ; 11 animaux légendaires, crabe Karkinos ~20 000 $) ; weissstudiode
(duplication : Jason et Lucia ensemble, garage, livraison d'un véhicule par téléphone) ; mrsprunkgta (situations absurdes).
Les segments sans image correspondante sont faits de nos cartes (sans_jeu), jamais d'image générique.
"""

T = "extraits/tiktok/0412/"

GUIDE = {
    "titre": "GTA 6 : l'actu du 04.12 (l'armée t'OUVRE la base, voitures dupliquées, Take-Two frappe fort)",
    "revue": "✅ image = texte sur 13/13 segments (soldats qui ouvrent au tank, carte du bunker et de l'entrée nord, garage + téléphone de la duplication, carte du crabe, commissariat, taxi) ; infos sans image (patchs, Take-Two, mode en ligne) faites de nos cartes ; sous-titres anglais du clip humour masqués (petits restes de lettres sous le bandeau), segment de l'infirmière en carte seule ; crédit 2,5 s ; hook : tank devant la base dès 0 s ; Vicky présente.",
    "dossier": "videos/guides/0412_actu",
    "disposition": "grand",
    "miniature": ("L'ARMÉE|T'OUVRE ?!", "alerte"),
    "miniature_image": ("tank", 45.0),
    "miniature_y": 650,
    "clips": {
        "tank": (T + "mislead_7714977571888205070.mp4", 0, 1480, None, "mislead"),
        "dupli": (T + "weissstudiode_7714302643119639841.mp4", 0, 920, None, "weissstudiode"),
        "animaux": (T + "mislead_7714574340246801677.mp4", 0, 1480, None, "mislead"),
        "absurde": (T + "mrsprunkgta_7714384503493414158.mp4", 400, 1920, None, "mrsprunkgta"),
    },
    "masques": {"absurde": [(660, 980)]},   # sous-titres anglais + « leave a like » de la source
    "sources_noms": ["articles sur les patchs de GTA 6 et le retrait des portages PC non officiels",
                     "vidéos TikTok de mislead, weissstudiode et mrsprunkgta"],
    "hashtags": "#GTA6 #GTA6Actu",
    "commentaire": "Le truc le plus absurde qui t'est arrivé dans GTA 6 ? Raconte 😂👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 patch, GTA 6 mise à jour, GTA 6 PC, GTA 6 Take-Two, GTA 6 GTA Online, GTA 6 base militaire, "
            "GTA 6 tank, GTA 6 duplication voiture, GTA 6 animaux légendaires, GTA 6 drôle, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu as raté l'actu GTA 6 de ces derniers jours ? En cinq minutes : les nouveaux patchs, Take-Two qui fait supprimer des milliers de faux portages PC, l'astuce du tank qui fait ouvrir les portes de la base militaire, un glitch de duplication de voitures, les animaux légendaires, et les situations les plus absurdes du jeu.

Ce qui vient d'un seul joueur est signalé. Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "a01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("tank", 31.3, 35.1), ("tank", 44.7, 48.8)],
         "texte": "Les soldats déplacent leur voiture, et t'ouvrent eux-mêmes le portail de la base militaire. Oui, toi, dans un tank. C'est l'actu GTA 6 du quatre décembre, et on commence par les nouvelles mises à jour.",
         "cartes": [(None, "L'actu du 04.12", "L'ARMÉE|T'OUVRE", "Et 4 autres infos", "alerte", "rouge")]},
        {"id": "a02", "chapitre": "Les mises à jour", "pause": 1.2, "sans_jeu": True,
         "texte": "Deux nouveaux patchs correctifs sont sortis sur consoles, d'après la presse spécialisée allemande. Ils visent les bugs qui bloquaient des missions et empêchaient d'avancer dans l'histoire. Pas de nouveau contenu, encore une fois.",
         "cartes": [(None, "Mises à jour", "2 PATCHS|CORRECTIFS", "Missions bloquées réparées", "ok", "cyan")]},
        {"id": "a03", "chapitre": "Les mises à jour", "pause": 1.2, "sans_jeu": True, "voix": "vicky",
         "texte": "Ici Vicky. Côté PC, Take-Two frappe fort : le projet de portage non officiel ScarlettPort a été retiré de GitHub, avec environ sept mille neuf cents copies. Donc si on te vend GTA 6 sur PC, c'est une arnaque. Et le mode en ligne ? Toujours aucune date.",
         "cartes": [(None, "PC", "7 900|SUPPRIMÉS", "Pas de version PC officielle", "alerte", "rouge"),
                    ("ligne", "Mode en ligne", "TOUJOURS|AUCUNE DATE", "Rien d'annoncé", "oeil", "jaune")]},
        {"id": "a04", "chapitre": "Base militaire : le tank", "pause": 1.2,
         "extraits": [("tank", 6.2, 13.0), ("tank", 13.0, 18.3)],
         "texte": "Pilier bases militaires. Il te faut le tank du bunker, celui de notre vidéo sur le bunker du président, dans le nord du comté de Mariana, au bord de l'eau. Monte dedans. Si l'actu t'est utile, abonne-toi, ça nous motive.",
         "cartes": [(None, "Pilier bases", "LE TANK|DU BUNKER", "Nord de Mariana", "carte", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "L'actu chaque jour", "ok", "rose")]},
        {"id": "a05", "chapitre": "Base militaire : le tank", "pause": 1.2,
         "extraits": [("tank", 18.3, 23.1), ("tank", 27.3, 31.3), ("tank", 31.3, 35.1)],
         "texte": "Roule jusqu'à Mile Zero Air Station, mais surtout par l'entrée la plus au nord. Au portail principal, ils te refoulent. Au nord, au premier barrage, les soldats montent dans leur voiture… et te laissent passer.",
         "cartes": [(None, "Comment", "ENTRÉE|NORD", "Jamais le portail principal", "carte", "jaune")]},
        {"id": "a06", "chapitre": "Base militaire : le tank", "pause": 1.2, "voix": "vicky",
         "extraits": [("tank", 40.1, 44.7), ("tank", 48.8, 52.3), ("tank", 52.3, 59.9)],
         "texte": "Ensuite, ils t'ouvrent le portail, puis celui de la piste. Tu vas jusqu'au jet, et tu le prends sans qu'ils réagissent. Respect total pour l'uniforme. Enfin, pour le tank.",
         "cartes": [(None, "Résultat", "LE JET|SANS ÉTOILE", "Ils t'ouvrent tout", "ok", "vert")]},
        {"id": "a07", "chapitre": "Glitch : voitures dupliquées", "pause": 1.2, "voix": "vicky",
         "extraits": [("dupli", 9.0, 15.3), ("dupli", 15.3, 20.8), ("dupli", 20.8, 28.9)],
         "texte": "Un joueur montre comment dupliquer une voiture. Il faut Jason et Lucia ensemble, et une place libre au garage. Gare la voiture, sors une seconde pour qu'elle soit enregistrée.",
         "cartes": [(None, "Un seul joueur", "VOITURE|DUPLIQUÉE ?", "Jason + Lucia ensemble", "alerte", "jaune")]},
        {"id": "a08", "chapitre": "Glitch : voitures dupliquées", "pause": 1.2, "voix": "vicky",
         "extraits": [("dupli", 29.0, 33.4), ("dupli", 40.0, 45.6), ("dupli", 58.8, 64.9)],
         "texte": "Remontez tous les deux, sortez du garage, attendez que la porte soit fermée, puis commandez un véhicule par téléphone. Au retour, la voiture est en double dans le garage. Un seul joueur, et un patch peut l'enlever : sauvegarde avant.",
         "cartes": [(None, "Comment", "SORS, ATTENDS|COMMANDE", "Puis rouvre le garage", "manette", "cyan")]},
        {"id": "a09", "chapitre": "Animaux légendaires", "pause": 1.2,
         "extraits": [("animaux", 18.9, 22.3), ("animaux", 22.3, 28.6)],
         "texte": "Côté argent, onze animaux légendaires ont été localisés. Le plus rentable : Karkinos, le crabe géant, à Wetman Bay, au nord de Key Lento. Environ vingt mille dollars. Et il pince, j'imagine.",
         "cartes": [(None, "Pilier argent", "CRABE|20 000 $", "Wetman Bay", "dollar", "vert")]},
        {"id": "a10", "chapitre": "Ce qui n'a aucun sens", "pause": 1.0,
         "extraits": [("absurde", 2.9, 7.2), ("absurde", 7.2, 10.2)],
         "texte": "Et pour finir, les trucs absurdes de GTA 6. Tu entres au commissariat, sans arme, tu discutes un peu trop avec un policier… et tout le commissariat te tire dessus. J'ai dit bonjour, c'est tout.",
         "cartes": [(None, "Absurde n°1", "BONJOUR|= BALLES", "Le commissariat", "alerte", "rose")]},
        {"id": "a11", "chapitre": "Ce qui n'a aucun sens", "pause": 1.0, "voix": "vicky",
         "extraits": [("absurde", 16.3, 19.3), ("absurde", 19.3, 22.7)],
         "texte": "Mon préféré : un taxi pour deux cents mètres, tu passes le trajet, et on te facture cent dollars. Et tu arrives presque cinquante minutes plus tard. Même à Vice City, c'est cher payé.",
         "cartes": [(None, "Absurde n°2", "200 M|= 100 $", "Le taxi", "dollar", "rose")]},
        {"id": "a12", "chapitre": "Ce qui n'a aucun sens", "pause": 1.0,
         "sans_jeu": True,
         "texte": "Et le pire : tu ramasses un blessé pour l'aider, et l'infirmière te tabasse. La gentillesse, à Leonida, ça se paie.",
         "cartes": [(None, "Absurde n°3", "L'INFIRMIÈRE|TE TABASSE", "Aide un blessé, pour voir", "alerte", "rose")]},
        {"id": "a13", "chapitre": "Ce qui n'a aucun sens", "pause": 3.5,
         "extraits": [("tank", 52.3, 56.3), ("absurde", 29.2, 33.7)],
         "texte": "Et toi, c'est quoi le truc le plus absurde qui t'est arrivé dans GTA 6 ? Raconte en commentaire, on lit tout. Et si l'actu t'a été utile, abonne-toi : ça nous encourage à continuer, avec l'actu GTA 6 tous les jours, en français. À demain, bisous !",
         "cartes": [(None, "Question du jour", "LE PLUS|ABSURDE ?", "Raconte en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "L'actu chaque jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_tank_base", "titre": "L'ARMÉE|T'OUVRE ?!", "segments": ["a04", "a05", "a06"],
         "titre_yt": "GTA 6 : l'armée t'OUVRE la base si tu viens en tank 🪖 #shorts",
         "description": "Entrée nord de Mile Zero, tank du bunker : ils t'ouvrent tout, jusqu'au jet."},
        {"nom": "short_absurde", "titre": "ÇA N'A AUCUN|SENS 😂", "segments": ["a10", "a11", "a12"],
         "titre_yt": "GTA 6 : 3 trucs qui n'ont AUCUN sens 😂 #shorts",
         "description": "Le commissariat, le taxi à 100 $, l'infirmière… Et toi, ton moment le plus absurde ?"},
    ],
}
