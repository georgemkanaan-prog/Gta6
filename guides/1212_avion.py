"""Guide (~2 min) : le jet privé qu'on pilote SANS étoile de recherche (reel Instagram de Michelle, 4K likes),
face au jet militaire volé à Mile Zero (5 étoiles + chasseur). Duo Sunny/Vicky, pilier véhicules / base militaire.

Sources : callmejusto (Instagram, reel Dgl2nM_x_vG : jet privé, zéro police, vol au-dessus de la ville, piste au nord
de Belville sur la carte) ; mislead (TikTok : jet débloqué par la quête secondaire Cellerica d'Andy, 3-4 missions,
piste privée au nord de Belleville, le jet reste à toi ; pratique pour découvrir toute la carte) ; mrsprunkgta (TikTok :
jet militaire volé à Mile Zero Air Station, 5 étoiles, un 2e chasseur à ses trousses) ; Forbes 05/12 (jet privé caché
après la quête Cellerica, au nord de Belville) ; guides web (jets militaires et avions de ligne = étoiles immédiates).
"""

T = "extraits/tiktok/1212/"
I = "extraits/instagram/1212/"

GUIDE = {
    "titre": "GTA 6 : ne vole PAS de jet militaire avant d'avoir vu ça ?!",
    "revue": "✅ vrais extraits sur 8/8 segments (jet privé en vol, jet militaire 5 étoiles, carte de la quête Cellerica, piste au nord de Belville, décollage) ; lèvres OK 8/8 ; titre du clip militaire coupé (cadrage), filigrane et popup Follow de la source masqués ; abonnement v06 (~1 min) + v08 ; 2 min 08. Short jet : avion en vol dès 0 s, voix de Misha, fin renvoi guide + abonnement + boucle.",
    "dossier": "videos/guides/1212_avion",
    "disposition": "grand",
    "miniature": ("0 ÉTOILE|?!", "alerte"),
    "miniature_image": ("jet", 30.0),
    "miniature_y": 300,
    "clips": {
        "jet": (I + "callmejusto_Dgl2nM_x_vG.mp4", 770, 1640, None, "callmejusto"),
        "quete": (T + "mislead_7715598214249942285.mp4", 0, 1450, None, "mislead"),
        "chasseur": (T + "mrsprunkgta_7713631198177742093.mp4", 330, 1480, None, "mrsprunkgta"),
    },
    "masques": {"quete": [(300, 470)]},
    "sources_noms": ["vidéos de callmejusto (Instagram), mislead et mrsprunkgta (TikTok)",
                     "forbes.com (jet privé après la quête Cellerica)"],
    "hashtags": "#GTA6 #GTA6Avion",
    "commentaire": "Jet privé tranquille ou jet militaire à 5 étoiles ? Team Sunny ou team Vicky ? ✈️👇",
    "tags": "GTA 6, GTA 6 avion, GTA 6 jet privé, GTA 6 sans étoile, GTA 6 jet militaire, GTA 6 Mile Zero, "
            "GTA 6 base militaire, GTA 6 Cellerica, GTA 6 Belville, GTA 6 avion sans police, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu veux piloter un avion dans GTA 6 sans avoir toute la police et l'armée sur le dos ? Il existe un jet privé que tu peux faire voler au-dessus de toute la ville sans une seule étoile de recherche. On te montre comment le débloquer, où il t'attend, et ce qui arrive si tu voles plutôt un jet militaire.

Méthode trouvée par des joueurs : une mise à jour peut la changer.""",
    "segments": [
        {"id": "v01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("jet", 24.0, 30.0), ("jet", 30.0, 34.0)],
         "texte": "Ce jet, tu peux le piloter au-dessus de toute la ville, sans une seule étoile de recherche. Pas de police. Pas de chasseur dans ton dos.",
         "cartes": [(None, "Sans police", "0 ÉTOILE", "Au-dessus de la ville", "ok", "vert")]},
        {"id": "v02", "chapitre": "Intro", "pause": 1.0, "voix": "vicky",
         "extraits": [("chasseur", 0.0, 2.4), ("chasseur", 16.0, 22.0), ("chasseur", 24.0, 27.0)],
         "texte": "Alors que si tu voles un jet militaire à Mile Zero : cinq étoiles, l'armée entière, et un deuxième chasseur qui te tire dessus.",
         "cartes": [(None, "Jet militaire", "5 ÉTOILES", "Un chasseur te suit", "alerte", "rouge")]},
        {"id": "v03", "chapitre": "Débloquer le jet", "pause": 1.0,
         "extraits": [("quete", 8.0, 12.0), ("quete", 12.0, 16.0), ("quete", 16.0, 21.0)],
         "texte": "Pour l'avoir, fais la quête secondaire Cellerica d'Andy, sur ta carte. Trois ou quatre livraisons, et le jet est à toi.",
         "cartes": [(None, "La quête", "CELLERICA", "Trois ou quatre missions", "carte", "cyan")]},
        {"id": "v04", "chapitre": "Débloquer le jet", "pause": 1.0, "voix": "vicky",
         "extraits": [("jet", 48.0, 53.0), ("quete", 27.5, 31.5), ("quete", 31.5, 35.0)],
         "texte": "Ensuite, va juste au nord de Belville. Une petite piste privée, et ton jet t'attend. Il reste là pour toujours : tu reviens le prendre quand tu veux.",
         "cartes": [(None, "Où ?", "NORD DE|BELVILLE", "Une piste privée", "carte", "jaune")]},
        {"id": "v05", "chapitre": "Voler sans étoile", "pause": 1.0,
         "extraits": [("jet", 2.0, 6.0), ("jet", 12.0, 20.0), ("jet", 20.0, 24.0)],
         "texte": "Monte, roule jusqu'au bout de la piste, et décolle. Et là : rien. Pas de flics, pas de missiles. Enfin un vol tranquille. Moi qui conduis déjà mal en voiture…",
         "cartes": [(None, "Décollage", "PAS DE|FLICS", "Pas de missiles", "ok", "vert")]},
        {"id": "v06", "chapitre": "Voler sans étoile", "pause": 1.0, "voix": "vicky",
         "extraits": [("jet", 34.0, 40.0), ("quete", 35.0, 38.0), ("jet", 40.0, 42.0)],
         "texte": "Le bonus : avec le jet, tu découvres toute la carte en quelques minutes. Et il y a un succès pour effacer toutes les zones noires. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Bonus", "TOUTE LA|CARTE", "Le succès des zones noires", "oeil", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "v07", "chapitre": "Le débat", "pause": 1.0,
         "extraits": [("chasseur", 30.0, 36.0), ("chasseur", 44.0, 50.0)],
         "texte": "Bon, j'avoue : le jet militaire, c'est plus fun. Des missiles, des loopings, cinq étoiles… et un atterrissage en catastrophe.",
         "cartes": [(None, "Sunny", "PLUS FUN ?", "Missiles et loopings", "alerte", "jaune")]},
        {"id": "v08", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("jet", 26.0, 30.0), ("chasseur", 50.0, 54.0), ("jet", 30.0, 34.0)],
         "texte": "Ou alors tu fais comme moi : jet privé, zéro étoile, et une vue magnifique. Alors : jet privé tranquille, ou jet militaire à cinq étoiles ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "PRIVÉ OU|MILITAIRE ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_jet", "titre": "AVION SANS|ÉTOILE ?!", "segments": ["v01", "v02", "v03", "v04", "v05"],
         "titre_yt": "GTA 6 : pilote cet avion SANS une seule étoile ✈️ #shorts",
         "description": "Zéro police, zéro chasseur : le jet privé qu'on pilote sans étoile de recherche… et ce qui arrive avec un jet militaire.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1212_avion"},
    ],
}
