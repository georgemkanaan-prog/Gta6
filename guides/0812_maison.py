"""Guide (~4 min) : la maison abandonnée de Key Lento (voiture rouge de collection + montre légendaire + ~20 000 $ de
butin) + bonus : la Rolex arc-en-ciel (Crowex Octane « Kaleidoscope ») de Casanova Island. Duo, VICKY mène, Sunny réagit.
Piliers voitures rares + montres (sujet b de Michelle : « Ferrari légendaire + Rolex GRATUITES dans une maison abandonnée »).

Sources : diez.gg (maison abandonnée de Key Lento : marchandise ~10 k$ à gauche et sur le comptoir, carte de collection
argent ~10 k$ dans la salle de bain, montre légendaire dans la chambre, tableau d'une voiture rouge avec le code 092319,
garage à digicode derrière la maison, « Ferrari vintage rouge ») ; 1deflay (même maison, même code 09-23-19, montre dans
la chambre, carte dans la salle de bain, mais parle d'une « Corvette ancienne », traceur standard -> désaccord signalé) ;
oll_ms (Rolex arc-en-ciel : Casanova Island près de Vice Beach, villa aux 3 voitures, portail, porte de derrière, étage,
carte de collection or, montre sur la petite table près de la fenêtre, à ranger dans le dressing) ; guides écrits
(altchar, finalboss : Crowex Octane Kaleidoscope, villa de Casanova Island).
"""

T = "extraits/tiktok/0812/"

GUIDE = {
    "titre": "GTA 6 : une voiture de COLLECTION et une montre en or GRATUITES dans une maison abandonnée ?!",
    "revue": "✅ image = texte sur 11/11 segments (maison de Key Lento, escalier, cuisine, salle de bain, montre sur la commode, tableau au code 092319, garage à digicode, voiture rouge, villa de Casanova Island, montre près de la fenêtre, dressing) ; facecam masquée, sous-titre source « IN GTA 6 » coupé ; crédit 2,5 s ; hook : la voiture rouge dès 0 s ; Vicky mène ; lèvres OK 11/11 ; 2 appels à l'abonnement dans le guide (≈ 1 min et fin), 1 seul à la fin de chaque Short. Désaccord signalé : Ferrari ou Corvette selon les joueurs.",
    "dossier": "videos/guides/0812_maison",
    "disposition": "grand",
    "miniature": ("GRATUITE|?!", "voiture"),
    "miniature_image": ("maison", 58.0),
    "miniature_y": 650,
    "clips": {
        "maison": (T + "diez.gg_7715534518756838658.mp4", 0, 1920, None, "diez.gg"),
        "maison2": (T + "1deflay_7714513445344906509.mp4", 600, 1550, None, "1deflay"),
        "rolex": (T + "oll_ms_7711859677197241602.mp4", 930, 1920, None, "oll_ms"),
    },
    "masques": {"maison": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de diez.gg, 1deflay et oll_ms", "guides écrits sur la Crowex Kaleidoscope (altchar.com, finalboss.io)"],
    "hashtags": "#GTA6 #GTA6Voiture",
    "commentaire": "Tu gardes la voiture rouge ou tu cours chercher la montre arc-en-ciel ? Team Sunny ou team Vicky ? 👇",
    "tags": "GTA 6, GTA 6 maison abandonnée, GTA 6 Ferrari, GTA 6 Corvette, GTA 6 voiture rare, GTA 6 Rolex, GTA 6 montre, "
            "GTA 6 Key Lento, GTA 6 code 092319, GTA 6 Casanova Island, GTA 6 Kaleidoscope, GTA 6 français, Leonida Live, Vicky, Sunny",
    "description": """Tu veux une voiture de collection et une montre en or sans dépenser un dollar ? Elles t'attendent dans une maison abandonnée de Key Lento, avec un code caché dans un tableau. On te montre le chemin pièce par pièce, et en bonus la Rolex arc-en-ciel du jeu.

Les joueurs ne sont pas d'accord sur le modèle de la voiture (Ferrari pour les uns, Corvette pour les autres). Rien n'est confirmé par Rockstar, et une mise à jour peut tout changer.""",
    "segments": [
        {"id": "h01", "chapitre": "Intro", "pause": 0.5, "voix": "vicky",
         "extraits": [("maison", 54.0, 58.9), ("maison", 5.6, 8.0)],
         "texte": "Une voiture rouge de collection. Une montre légendaire. Et vingt mille dollars de butin. Tout ça est gratuit, dans une maison abandonnée. Je te montre où.",
         "cartes": [(None, "Gratuit", "MAISON|ABANDONNÉE", "Voiture + montre + butin", "voiture", "rouge")]},
        {"id": "h02", "chapitre": "Intro", "pause": 0.8,
         "extraits": [("maison", 18.0, 22.0)],
         "texte": "Une maison abandonnée pleine de trésors ? Vicky, c'est mon appartement après une soirée. Sauf que chez moi, la voiture, c'est un vélo.",
         "cartes": [(None, "Sunny", "C'EST|CHEZ MOI", "Version vélo", "ok", "rose")]},
        {"id": "h03", "chapitre": "La maison", "pause": 1.0, "voix": "vicky",
         "extraits": [("maison", 10.0, 14.0), ("maison", 14.0, 18.0)],
         "texte": "Direction Key Lento, en haut à droite de l'île. Cherche cette maison en bois, monte l'escalier, et entre.",
         "cartes": [(None, "Étape 1", "KEY|LENTO", "En haut à droite de l'île", "carte", "cyan")]},
        {"id": "h04", "chapitre": "La maison", "pause": 1.0, "voix": "vicky",
         "extraits": [("maison", 18.0, 22.4), ("maison", 22.4, 27.0)],
         "texte": "Tout de suite à gauche, et sur le comptoir de la cuisine : de la marchandise, environ dix mille dollars. Dans la salle de bain, une carte de collection en argent. Encore dix mille.",
         "cartes": [(None, "Le butin", "≈ 20 000 $", "Cuisine + salle de bain", "dollar", "vert")]},
        {"id": "h05", "chapitre": "La maison", "pause": 1.0, "voix": "vicky",
         "extraits": [("maison", 27.0, 31.0), ("maison", 5.6, 8.0)],
         "texte": "Dans la chambre, sur la commode : la montre légendaire. Un invité riche l'a oubliée après une fête. Si ce guide t'aide, abonne-toi : ça nous motive.",
         "cartes": [(None, "La montre", "LÉGEN-|DAIRE", "Sur la commode de la chambre", "horloge", "jaune"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "h06", "chapitre": "Le code du garage", "pause": 1.0,
         "extraits": [("maison2", 28.0, 33.5), ("maison", 38.0, 40.0)],
         "texte": "Et maintenant, le meilleur. Dans le salon, un tableau avec une voiture rouge. En bas à droite, une date : zéro neuf, vingt-trois, dix-neuf. Retiens-la, c'est le code.",
         "cartes": [(None, "Le code", "092319", "Écrit sur le tableau", "cadenas", "vert")]},
        {"id": "h07", "chapitre": "Le code du garage", "pause": 1.0, "voix": "vicky",
         "extraits": [("maison", 42.0, 46.0), ("maison", 46.0, 52.6)],
         "texte": "Ressors, descends, et fais le tour de la maison : derrière, il y a un garage avec un digicode. Tape zéro, neuf, deux, trois, un, neuf.",
         "cartes": [(None, "Étape 3", "DERRIÈRE|LA MAISON", "Le garage à digicode", "cadenas", "cyan")]},
        {"id": "h08", "chapitre": "Le code du garage", "pause": 1.0,
         "extraits": [("maison", 52.6, 58.9), ("maison2", 37.8, 41.0)],
         "texte": "Et voilà la bête. Une sportive rouge des années soixante. Ferrari pour certains joueurs, Corvette pour d'autres. Moi, je dis : elle est à moi. Passe au Pay'n'Spray pour l'immatriculer, et elle est à toi.",
         "cartes": [(None, "Ferrari ? Corvette ?", "ELLE EST|À TOI", "Les joueurs ne sont pas d'accord", "voiture", "rouge")]},
        {"id": "h09", "chapitre": "Bonus : la Rolex arc-en-ciel", "pause": 1.0, "voix": "vicky",
         "extraits": [("rolex", 0.0, 6.8), ("rolex", 14.0, 19.0), ("rolex", 21.5, 27.9)],
         "texte": "La plus belle montre du jeu, c'est la Rolex arc-en-ciel. Direction Casanova Island, près de Vice Beach. Saute le portail de cette villa : trois voitures de luxe t'attendent.",
         "cartes": [(None, "Bonus", "LA ROLEX|ARC-EN-CIEL", "Casanova Island", "horloge", "rose")]},
        {"id": "h10", "chapitre": "Bonus : la Rolex arc-en-ciel", "pause": 1.0, "voix": "vicky",
         "extraits": [("rolex", 27.9, 35.3), ("rolex", 43.7, 50.1), ("rolex", 50.1, 53.2), ("rolex", 56.4, 61.3)],
         "texte": "Fais le tour, entre par la porte de derrière, et monte sans bruit. À l'étage, traverse le couloir : sur la petite table près de la fenêtre : la Crowex Kaleidoscope. Range-la dans ton dressing pour la garder.",
         "cartes": [(None, "La montre", "PRÈS DE|LA FENÊTRE", "Puis range-la au dressing", "horloge", "jaune")]},
        {"id": "h11", "chapitre": "Bonus : la Rolex arc-en-ciel", "pause": 3.5,
         "extraits": [("maison", 54.0, 58.9), ("rolex", 0.0, 6.8)],
         "texte": "Alors : tu gardes la voiture rouge, ou tu cours chercher la montre arc-en-ciel ? Team Sunny, la voiture, ou team Vicky, la montre ? Dis-le en commentaire, et abonne-toi, ça nous encourage. Bisous !",
         "cartes": [(None, "À toi de voter", "VOITURE OU|MONTRE ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_maison", "titre": "GRATUITE DANS|CE GARAGE ?!", "segments": ["h01", "h06", "h07", "h08"],
         "titre_yt": "GTA 6 : une voiture de COLLECTION gratuite derrière une maison abandonnée 🔑 #shorts",
         "description": "Le code 092319 est caché dans un tableau. Ferrari ou Corvette ? Les joueurs ne sont pas d'accord.",
         "abonne_voix": "vicky", "abonne": "Abonne-toi, sinon Sunny va garer son vélo dans ton garage."},
        {"nom": "short_rolex", "titre": "LA ROLEX|ARC-EN-CIEL", "segments": ["h09", "h10"],
         "titre_yt": "GTA 6 : la plus belle montre du jeu est GRATUITE 🌈⌚ #shorts",
         "description": "Casanova Island, la villa aux trois voitures, la petite table près de la fenêtre."},
    ],
}
