"""GTA 6 : l'actu du 14.12 (~2 min). Sunny + Vicky. Découvertes de la semaine, toutes montrées en images du jeu.

Sources : mislead (TikTok : enregistrer le Mammoth Patriot militaire comme véhicule perso au chapitre 2 avec l'enregistrement
gratuit de Moses, hangar rond de l'aérodrome de South Point au sud de Hamlet, dépanneuse, pneu sous la porte du garage, puis
livraison/réparation par l'appli) ; mislead (TikTok : tuer l'alien du bunker → verrouillage, gaz, puis enlèvement dehors) ;
mislead (TikTok : Lambo « Tron » = Pegassi Vitello bleue au nord du circuit de Gellhorn, en journée, livrée Cyberlines chez
Euroform) ; diez.gg (TikTok : conteneurs de l'île en face de Port Gellhorn, armes légendaires et Hermes cubaine de 1949).
Web : dexerto.com et gtabase.com confirment le Mammoth Patriot Mil-Spec militaire, dexerto/allthings.how l'easter egg de l'alien
(sources en désaccord sur le lieu du bunker : non précisé à l'oral). Nouvelles sans images du jeu : non retenues.
"""

T = "extraits/tiktok/1412/"

GUIDE = {
    "titre": "GTA 6 : un camion MILITAIRE dans ton garage ?! (l'actu du 14.12)",
    "revue": "Revu image par image : vrais extraits sur 9/9 segments (Patriot au hangar de South Point puis chez Moses, Lambo Tron chez Euroform et de nuit, bunker et alien, enlèvement, conteneur et Hermes de 1949). Titres source évités (début des clips), filigrane masqué sur la Lambo, légendes du conteneur masquées ; écran de fin refait sur les extraits relus. Lèvres OK 9/9, Vicky présente. Abonnement à ~45 s (a05) et en fin. Short Patriot « Ne vole pas » : hook dès 0 s, un seul appel final, renvoi au guide, boucle.",
    "dossier": "videos/guides/1412_actu",
    "disposition": "grand",
    "miniature": ("CAMION|MILITAIRE", "alerte"),
    "miniature_image": ("pat", 73.0),
    "miniature_y": 500,
    "clips": {
        "pat": (T + "mislead_7716695179704454414.mp4", 0, 1450, None, "mislead"),
        "al": (T + "mislead_7716711954059939085.mp4", 0, 1450, None, "mislead"),
        "tron": (T + "mislead_7716401952883510542.mp4", 0, 1450, None, "mislead"),
        "ct": (T + "diez.gg_7716666153023720726.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"tron": [(300, 470)], "ct": [(640, 770)]},
    "sources_noms": ["vidéos TikTok de mislead et diez.gg", "dexerto.com, gtabase.com (Patriot), allthings.how (alien)"],
    "hashtags": "#GTA6 #GTA6News",
    "commentaire": "Le Patriot militaire ou la Lambo Tron ? Team Sunny ou team Vicky ? 🚙👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 Patriot, GTA 6 véhicule militaire, GTA 6 Moses, GTA 6 chapitre 2, GTA 6 South Point, "
            "GTA 6 alien, GTA 6 bunker, GTA 6 Lambo Tron, GTA 6 Cyberlines, GTA 6 conteneur, GTA 6 news, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Un camion militaire enregistré dans ton garage, une Lambo qui brille comme dans Tron, et un alien qu'il vaut mieux ne pas toucher : l'actu des découvertes de la semaine sur GTA 6, en deux minutes et en images du jeu.

Découvertes de joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "a01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("pat", 73.0, 76.0), ("tron", 64.0, 67.0), ("al", 25.5, 28.0)],
         "texte": "Un camion militaire dans ton garage. Une Lambo qui brille comme dans Tron. Et un alien… qu'il ne faut surtout pas tuer.",
         "cartes": [(None, "L'actu du 14.12", "ARMÉE|+ ALIEN", "Cette semaine", "alerte", "rouge")]},
        {"id": "a02", "chapitre": "Le Patriot", "pause": 1.0, "voix": "vicky",
         "extraits": [("pat", 73.0, 76.0), ("pat", 9.0, 12.0), ("pat", 21.0, 24.0)],
         "texte": "Ce camion militaire, le Patriot, peut devenir ta voiture perso. Mais seulement au chapitre deux, avec l'enregistrement gratuit de Moses. Garde une sauvegarde.",
         "cartes": [(None, "Chapitre 2", "LE PATRIOT|À TOI", "Avec l'offre de Moses", "voiture", "cyan")]},
        {"id": "a03", "chapitre": "Le Patriot", "pause": 1.0,
         "extraits": [("pat", 37.0, 40.0), ("pat", 41.0, 44.0), ("pat", 45.0, 48.0)],
         "texte": "Il dort dans le hangar rond de l'aérodrome de South Point, au sud de Hamlet. Pas besoin de cloneur de clé : ramène-le avec une dépanneuse.",
         "cartes": [(None, "Où ?", "SOUTH|POINT", "Le hangar rond", "carte", "jaune")]},
        {"id": "a04", "chapitre": "Le Patriot", "pause": 1.0, "voix": "vicky",
         "extraits": [("pat", 57.0, 60.0), ("pat", 65.0, 69.0), ("pat", 89.0, 92.0), ("pat", 93.0, 95.0)],
         "texte": "Chez Moses, coince un pneu d'une autre voiture sous la porte du garage. Le Patriot pousse la porte, et il est à toi : enregistré, repeint, livré quand tu veux.",
         "cartes": [(None, "L'astuce", "UN PNEU|SOUS LA PORTE", "Et elle s'ouvre", "oeil", "vert")]},
        {"id": "a05", "chapitre": "La Lambo Tron", "pause": 1.0,
         "extraits": [("tron", 25.0, 28.0), ("tron", 49.5, 52.5), ("tron", 64.0, 67.0)],
         "texte": "Deuxième : la Lambo façon Tron. Prends la Vitello bleue au nord du circuit de Gellhorn, en journée, puis chez Euroform, motif Cyberlines. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Style", "LAMBO|TRON", "Motif Cyberlines", "voiture", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "a06", "chapitre": "L'alien", "pause": 1.0, "voix": "vicky",
         "extraits": [("al", 15.0, 18.0), ("al", 25.5, 28.5), ("al", 32.5, 35.0)],
         "texte": "Et l'alien du bunker… tu peux le tuer. Très mauvaise idée : le bunker se verrouille, et le gaz se déclenche.",
         "cartes": [(None, "Mauvaise idée", "TUER|L'ALIEN", "Le bunker se verrouille", "alerte", "rouge")]},
        {"id": "a07", "chapitre": "L'alien", "pause": 1.0,
         "extraits": [("al", 57.0, 60.0), ("al", 60.5, 64.0), ("al", 64.0, 67.0)],
         "texte": "Tu ressors, tu crois t'en être sorti… sauf que les copains de l'alien t'attendent dehors. Moi, je l'aurais juste caressé.",
         "cartes": [(None, "La sanction", "ENLEVÉ", "Par ses copains", "alerte", "jaune")]},
        {"id": "a075", "chapitre": "Aussi cette semaine", "pause": 1.0, "voix": "vicky",
         "extraits": [("ct", 7.5, 10.5), ("ct", 11.0, 13.5), ("ct", 60.0, 63.0)],
         "texte": "Aussi cette semaine : sur l'île en face de Port Gellhorn, un conteneur cache une Hermes cubaine de mille neuf cent quarante-neuf. Et un autre, des armes légendaires.",
         "cartes": [(None, "Aussi cette semaine", "HERMES|DE 1949", "Dans un conteneur", "voiture", "cyan")]},
        {"id": "a08", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("pat", 73.0, 76.0), ("tron", 64.0, 67.0), ("pat", 93.0, 95.0)],
         "texte": "Alors : le Patriot militaire, ou la Lambo Tron ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "PATRIOT OU|TRON ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_patriot", "titre": "NE VOLE PAS|CE CAMION", "segments": ["a02", "a03", "a04"],
         "titre_yt": "GTA 6 : ne vole PAS le camion militaire avant d'avoir vu ça 🚙 #shorts",
         "description": "Le Patriot de South Point peut devenir ta voiture perso au chapitre 2 : l'astuce du pneu sous la porte.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1412_actu"},
    ],
}
