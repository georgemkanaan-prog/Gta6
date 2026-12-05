"""Guide (~3 min 30) : voler N'IMPORTE QUELLE voiture de course verrouillée et la garder + TOP 3 des voitures de course
et où les trouver, carte à l'appui (sujet h de Michelle, reel du 05/12). Duo : Sunny mène, Vicky freine. Pilier voitures rares.

Sources : mislead (voitures verrouillées des courses de rue : rassemblement Hit 'n' Run de Vice City, Jason + Lucia, sac de
butin, énerver les pilotes, bloquer la voiture, sac dans le coffre, faire exploser sa voiture, « tu conduis », changer de
perso, ne pas descendre avant le Pay'n'Spray) ; oll_ms (même méthode au rassemblement Hit 'n' Run de La Perle, coincer la
voiture contre un objet, enregistrer au Pay'n'Spray) ; mislead (paddock du dragway de Port Gellhorn, supercars de course
différentes à chaque visite) ; diez.gg (BMW de rallye au nitro dans un conteneur du comté de Kelly, chapitre 3, sans
traceur) ; doublet_gta (Thrax déverrouillée dans un garage fermé de Starfish Island, glitch difficile) ; gtabase (courses
Hit 'N Run VC) ; beebom (Thrax = vitesse de pointe n°1) contre dexerto (Pegassi Vitello n°1 au classement général)
-> désaccord signalé.
"""

T = "extraits/tiktok/0812/"

GUIDE = {
    "titre": "GTA 6 : comment voler N'IMPORTE QUELLE voiture de course… et la GARDER ?!",
    "revue": "✅ image = texte sur 10/10 segments (voiture verrouillée, carte du rassemblement, voiture coincée, coffre, explosion et « tu conduis », Pay'n'Spray, carte et paddock du dragway, BMW et carte du comté de Kelly, Thrax, carte de Starfish Island et garage) ; titre source « STEAL THESE LOCKED CARS » retiré (corrigé) ; facecams coupées ; crédit 2,5 s ; hook : la voiture verrouillée dès 0 s ; Vicky présente ; lèvres OK 10/10 ; 2 appels à l'abonnement (≈ 70 s et fin) ; Short : 1 seul appel en fin, renvoi vers le guide et fin en boucle (règles du 06/12). Désaccord signalé : Thrax ou Vitello la plus rapide. Guide de 2 min 52.",
    "dossier": "videos/guides/0812_course",
    "disposition": "grand",
    "miniature": ("VERROUILLÉE|?!", "cadenas"),
    "miniature_image": ("verrou", 76.0),
    "miniature_y": 650,
    "clips": {
        "verrou": (T + "mislead_7715576975355628814.mp4", 0, 1450, None, "mislead"),
        "meet": (T + "oll_ms_7715839330782170390.mp4", 850, 1920, None, "oll_ms"),
        "dragway": (T + "mislead_7713394674177707278.mp4", 0, 1450, None, "mislead"),
        "bmw": (T + "diez.gg_7713281582420806934.mp4", 0, 1920, None, "diez.gg"),
        "thrax": (T + "doublet_gta_7711878614152678678.mp4", 650, 1270, None, "doublet_gta"),
    },
    "masques": {"bmw": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de mislead, oll_ms, diez.gg et doublet_gta",
                     "gtabase.com, beebom.com, dexerto.com (classements des voitures)"],
    "hashtags": "#GTA6 #GTA6Voiture",
    "commentaire": "La Thrax, la BMW de rallye ou les supercars du dragway ? Team Sunny ou team Vicky ? 🏎️👇",
    "tags": "GTA 6, GTA 6 voiture de course, GTA 6 street racing, GTA 6 voler voiture verrouillée, GTA 6 Hit and Run, "
            "GTA 6 Thrax, GTA 6 Bugatti, GTA 6 BMW rallye, GTA 6 Gellhorn, GTA 6 dragway, GTA 6 voiture rare, "
            "GTA 6 Pay and Spray, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu vois des voitures de course incroyables aux rassemblements de GTA 6, mais elles sont verrouillées ? Il existe une méthode pour monter dans n'importe laquelle et la garder pour toujours. Et on te montre sur la carte où trouver les trois meilleures.

Méthodes trouvées par des joueurs. Les sites ne sont pas d'accord sur la voiture la plus rapide (Thrax ou Vitello) : on te le dit. Une mise à jour peut tout changer.""",
    "segments": [
        {"id": "c01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("verrou", 75.0, 79.0), ("verrou", 81.0, 84.0), ("meet", 52.4, 58.6)],
         "texte": "Cette voiture de course est verrouillée. Personne ne peut la conduire. Sauf toi, avec cette astuce. Regarde bien, c'est plus simple que tu crois.",
         "cartes": [(None, "Street racing", "N'IMPORTE|QUELLE VOITURE", "Même verrouillée", "voiture", "rouge")]},
        {"id": "c02", "chapitre": "Intro", "pause": 0.8, "voix": "vicky",
         "extraits": [("dragway", 38.0, 44.5)],
         "texte": "Voler les voitures des pilotes ? Ce n'est pas très fair-play, Sunny. Bon. Montre quand même. Et après, le top trois, carte à l'appui.",
         "cartes": [(None, "Vicky", "PAS TRÈS|FAIR-PLAY", "Mais elle regarde", "oeil", "rose")]},
        {"id": "c03", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("verrou", 15.0, 23.4), ("meet", 14.0, 17.6)],
         "texte": "D'abord, va à un rassemblement de courses de rue, celui du Hit and Run, à Vice City. Viens avec Jason et Lucia, ta propre voiture, et un sac de butin sur toi.",
         "cartes": [(None, "Étape 1", "LE RASSEM-|BLEMENT", "Jason + Lucia + un sac", "carte", "cyan")]},
        {"id": "c04", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("meet", 24.0, 34.0), ("verrou", 36.0, 46.0), ("verrou", 47.0, 53.0)],
         "texte": "Choisis ta voiture, et coince-la avec la tienne, contre un mur ou un objet. Le pilote s'énerve, et finit par sortir. Là, ouvre son coffre, et range ton sac dedans.",
         "cartes": [(None, "Étape 2", "COINCE-LA", "Puis le sac dans le coffre", "manette", "jaune")]},
        {"id": "c05", "chapitre": "La méthode", "pause": 1.0, "voix": "vicky",
         "extraits": [("meet", 40.0, 52.0), ("verrou", 69.0, 79.0)],
         "texte": "Ensuite, éloigne ta voiture, et fais-la exploser. Demande à ton partenaire de conduire : comme sa voiture n'existe plus, il monte dans la voiture verrouillée. Change de perso, et tu es au volant. Bon. C'est malin.",
         "cartes": [(None, "Étape 3", "« TU CONDUIS »", "Puis change de perso", "alerte", "rose")]},
        {"id": "c06", "chapitre": "La méthode", "pause": 1.0,
         "extraits": [("verrou", 80.0, 89.0), ("verrou", 89.5, 93.5), ("meet", 60.0, 63.8)],
         "texte": "Et surtout, ne descends pas avant le Pay and Spray : elle est encore verrouillée, tu ne pourrais plus remonter. Là-bas, enregistre-la. Elle est à toi, pour toujours.",
         "cartes": [(None, "Étape 4", "NE DESCENDS|PAS !", "Direct au Pay and Spray", "alerte", "rouge")]},
        {"id": "c07", "chapitre": "Top 3 : où les trouver", "pause": 1.0, "voix": "vicky",
         "extraits": [("dragway", 22.0, 30.0), ("dragway", 34.0, 37.6), ("dragway", 44.0, 52.0)],
         "texte": "Maintenant, le top trois. Numéro trois : à Port Gellhorn, au nord du circuit, le paddock du dragway. Des supercars de course aux peintures personnalisées, différentes à chaque visite. Si ce guide t'aide, abonne-toi : ça nous motive.",
         "cartes": [(None, "N°3", "LE PADDOCK|DU DRAGWAY", "Port Gellhorn", "carte", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "c08", "chapitre": "Top 3 : où les trouver", "pause": 1.0,
         "extraits": [("bmw", 7.5, 13.0), ("bmw", 21.0, 25.0), ("bmw", 15.0, 20.5)],
         "texte": "Numéro deux : une BMW de rallye, avec du nitro, enfermée dans un conteneur, dans le comté de Kelly. Pas de traceur, pas d'alarme. Il faut juste être au chapitre trois. Et elle drifte comme un rêve.",
         "cartes": [(None, "N°2", "LA BMW|DE RALLYE", "Conteneur, comté de Kelly", "voiture", "jaune")]},
        {"id": "c09", "chapitre": "Top 3 : où les trouver", "pause": 1.0, "voix": "vicky",
         "extraits": [("thrax", 15.0, 21.5), ("thrax", 24.0, 29.5), ("thrax", 84.0, 94.0)],
         "texte": "Numéro un : la Thrax, la plus rapide en vitesse de pointe selon plusieurs sites. Une est garée dans un garage fermé de Starfish Island, à droite du centre-ville. Déverrouillée, sans traceur. Mais pour entrer, il faut un glitch difficile : le joueur qui l'a trouvée a dû s'y reprendre huit fois.",
         "cartes": [(None, "N°1", "LA THRAX", "Starfish Island", "voiture", "rouge")]},
        {"id": "c10", "chapitre": "Top 3 : où les trouver", "pause": 3.5,
         "extraits": [("thrax", 96.0, 102.0), ("verrou", 81.0, 88.0)],
         "texte": "Attention : d'autres sites mettent la Vitello devant la Thrax. Moi, je prends la plus rapide. Alors : la Thrax, la BMW, ou les supercars du dragway ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi, ça nous encourage. Bisous !",
         "cartes": [(None, "Désaccord", "THRAX OU|VITELLO ?", "Ça dépend des sites", "alerte", "rouge"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_verrou", "titre": "VERROUILLÉE|?!", "segments": ["c01", "c04", "c05", "c06"],
         "titre_yt": "GTA 6 : la méthode pour voler N'IMPORTE QUELLE voiture de course verrouillée 🏎️🔓 #shorts",
         "description": "Coince-la, sac dans le coffre, « tu conduis », change de perso… et direct au Pay and Spray.",
         "abonne_voix": "sunny", "boucle": "Et n'oublie pas :", "guide_lie": "0812_course"},
    ],
}
