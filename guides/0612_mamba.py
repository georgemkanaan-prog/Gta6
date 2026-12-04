"""Guide (~3 min) — TEST WESH n°2 : la Mamba GT édition course ROUGE (4 épaves à scanner pour Wyman, MANQUABLE avant
la fin du chapitre 3) + bonus restauration : la « Viper » (Banshee) engloutie dans un marais. Sunny seule, ton street.

Sources : diez.gg (4 épaves : pont effondré au nord ; garage privé de Kelly County près de la prison ; mud park, à droite
du marais ; Ambrosia, porte blanche derrière le garage de dépannage ; payer Wyman ; immatriculable gratuitement ; ne pas
quitter le chapitre 3 avant) ; guides écrits (theclick.gg, games.gg : 4 scans, ~1 500 $ de main-d'œuvre via BuckMe, un
guide parle d'une édition Ultimate requise : non vérifié, signalé) ; diez.gg (Banshee engloutie : dépanneuse, Pay'n'Spray
~700 $, tuning ~5 000 $). Notre carte annotée : studio/plan_epaves.py.
"""

T = "extraits/tiktok/0612/"
PLAN = "img:studio/assets/plans/mamba_4_epaves.png"

GUIDE = {
    "titre": "GTA 6 : la voiture la plus RARE du jeu… en 4 épaves ?!",
    "revue": "✅ image = texte sur 13/13 segments (Mamba rouge, notre carte des 4 épaves, pont, garage privé, mud park, porte blanche, Wyman, Banshee engloutie, pick-up) ; sous-titres source masqués par un bandeau ; webcam du créateur retirée (m06 corrigé) ; crédit 2,5 s ; hook : Mamba rouge dès 0 s ; 2 sources. Réserves : épave 3 montrée seulement sur la carte du jeu ; m01 un peu sombre (ombre du garage). Pas de Vicky (vidéo solo du test wesh).",
    "dossier": "videos/guides/0612_mamba",
    "disposition": "grand",
    "test": "TEST WESH",
    "miniature": ("4 ÉPAVES|= ELLE ?!", "voiture"),
    "miniature_image": ("mamba", 50.5),
    "miniature_y": 650,
    "clips": {
        "mamba": (T + "diez.gg_7714053854542744854.mp4", 0, 1920, None, "diez.gg"),
        "viper": (T + "diez.gg_7714800375785655574.mp4", 0, 1920, None, "diez.gg"),
        "pickup": (T + "1deflay_7715027962223004942.mp4", 600, 1550, None, "1deflay"),
    },
    "masques": {"mamba": [(630, 790)], "viper": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de diez.gg et 1deflay", "guides écrits sur la Mamba GT de Wyman (theclick.gg, games.gg)"],
    "hashtags": "#GTA6 #GTA6Voiture",
    "commentaire": "T'as déjà tes 4 épaves, ou tu pars à la chasse ce soir ? 🔧👇",
    "tags": "GTA 6, GTA 6 Mamba GT, GTA 6 voiture rare, GTA 6 épaves, GTA 6 Wyman, GTA 6 restauration, GTA 6 manquable, "
            "GTA 6 chapitre 3, GTA 6 Banshee, GTA 6 voiture gratuite, GTA 6 carte, GTA 6 français, Leonida Live, Sunny",
    "description": """Tu cherches la voiture la plus rare de GTA 6 ? La Mamba GT rouge édition course se mérite : quatre épaves à retrouver et à scanner, puis Wyman la restaure pour toi. Voici notre carte des quatre épaves, l'ordre conseillé, et en bonus une sportive engloutie à sortir d'un marais.

Attention : à faire avant de quitter le chapitre 3. Les infos viennent de joueurs et de guides (certains parlent d'une édition du jeu requise : non vérifié). Rien n'est confirmé par Rockstar.""",
    "segments": [
        {"id": "m01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("mamba", 43.6, 51.8), ("mamba", 52.4, 56.6)],
         "texte": "Wesh la team ! Regarde-moi cette Mamba GT rouge, édition course. Une des voitures les plus rares du jeu, et elle est gratuite. Mais si tu quittes le chapitre trois sans elle, c'est mort, frérot.",
         "cartes": [(None, "Manquable", "MAMBA GT|ROUGE", "Avant la fin du chapitre 3", "alerte", "rouge")]},
        {"id": "m02", "chapitre": "La carte des 4 épaves", "pause": 1.0, "sans_jeu": True,
         "texte": "Le principe : quatre épaves cachées sur la carte. Tu les scannes avec ton téléphone, et Wyman te restaure la voiture. Voilà notre carte, mets pause si tu veux. Et si ça t'aide, abonne-toi, ça nous motive grave.",
         "cartes": [(None, "", "", "", PLAN, "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "m03", "chapitre": "La carte des 4 épaves", "pause": 1.0,
         "extraits": [("mamba", 6.0, 9.0), ("mamba", 9.0, 12.0)],
         "texte": "Épave numéro un : tout au nord de la carte, sous un pont effondré. Elle est là, à moitié dans l'eau. Sors ton téléphone, scan. Une de faite.",
         "cartes": [(None, "Épave 1", "LE PONT|EFFONDRÉ", "Tout au nord", "carte", "cyan")]},
        {"id": "m04", "chapitre": "La carte des 4 épaves", "pause": 1.0,
         "extraits": [("mamba", 12.0, 15.0), ("mamba", 15.0, 21.8)],
         "texte": "Numéro deux : dans Kelly County, pas loin de la prison. Un garage privé. Tu forces la porte, et la deuxième Mamba est dedans. Scan.",
         "cartes": [(None, "Épave 2", "GARAGE|PRIVÉ", "Kelly County, vers la prison", "cadenas", "jaune")]},
        {"id": "m05", "chapitre": "La carte des 4 épaves", "pause": 1.0,
         "extraits": [("mamba", 22.5, 27.0)],
         "texte": "Numéro trois : le mud park, le circuit dans la boue au nord de Kelly County. Contourne le marais par la droite : une autre Mamba cassée t'attend. Scan, et évite le bain de boue.",
         "cartes": [(None, "Épave 3", "LE MUD|PARK", "À droite du marais", "carte", "vert")]},
        {"id": "m06", "chapitre": "La carte des 4 épaves", "pause": 1.0,
         "extraits": [("mamba", 34.6, 43.2)],
         "texte": "Et la dernière : retourne à Ambrosia. Derrière le garage de dépannage, il y a une porte blanche. Tu l'ouvres, dernière épave, scan. Quatre sur quatre, c'est carré.",
         "cartes": [(None, "Épave 4", "PORTE|BLANCHE", "Ambrosia, derrière la dépanneuse", "cadenas", "rose")]},
        {"id": "m07", "chapitre": "Chez Wyman", "pause": 1.0,
         "extraits": [("mamba", 43.6, 51.8)],
         "texte": "Maintenant, va voir Wyman. D'après les guides, il demande environ mille cinq cents dollars de main-d'œuvre. Et en échange, la Mamba GT rouge est à toi, immatriculée gratuitement. Pour toujours.",
         "cartes": [(None, "Chez Wyman", "≈ 1 500 $", "Main-d'œuvre, puis elle est à toi", "dollar", "jaune")]},
        {"id": "m08", "chapitre": "Chez Wyman", "pause": 1.0,
         "extraits": [("mamba", 52.4, 56.6)],
         "texte": "Petit bémol : un guide dit qu'il faut une édition spéciale du jeu pour la récompense. Les autres n'en parlent pas. Moi, je te le dis, comme ça, pas de seum.",
         "cartes": [(None, "À vérifier", "ÉDITION|DU JEU ?", "Un seul guide le dit", "alerte", "rouge")]},
        {"id": "m09", "chapitre": "Bonus : la sportive engloutie", "pause": 1.0,
         "extraits": [("viper", 9.0, 12.0), ("viper", 12.0, 18.5), ("viper", 19.0, 25.0)],
         "texte": "Bonus restauration : dans un marais, il y a une sportive engloutie. Prends une dépanneuse, accroche-la, et sors-la de l'eau. Surprise : c'est une Banshee, la Viper du jeu.",
         "cartes": [(None, "Bonus", "LA VIPER|ENGLOUTIE", "Sors-la avec une dépanneuse", "voiture", "cyan")]},
        {"id": "m10", "chapitre": "Bonus : la sportive engloutie", "pause": 1.0,
         "extraits": [("viper", 33.0, 36.0), ("viper", 36.0, 40.4), ("viper", 45.0, 53.5)],
         "texte": "Ramène-la au Pay'n'Spray, répare-la pour environ sept cents dollars. Ensuite, garage tuning de Vice City : pour un peu plus de cinq mille, elle devient une dinguerie. Et elle est à ton nom.",
         "cartes": [(None, "Restauration", "700 $|+ 5 000 $", "Réparation puis tuning", "dollar", "vert")]},
        {"id": "m10b", "chapitre": "Bonus : le pick-up qui nage", "pause": 1.0,
         "extraits": [("pickup", 19.5, 22.4), ("pickup", 22.5, 30.0), ("pickup", 4.5, 7.4), ("pickup", 52.5, 57.0)],
         "texte": "Encore un bonus : à Port Gellhorn, derrière une maison avec un bateau, un pick-up déjà tout équipé. Saute la clôture, cloneur de clés, et file au Pay'n'Spray. Et avec son tuba, il roule même sous l'eau. Moi, je nage moins bien que lui.",
         "cartes": [(None, "Bonus 2", "LE PICK-UP|QUI NAGE", "Port Gellhorn, derrière le bateau", "voiture", "jaune")]},
        {"id": "m11", "chapitre": "Bonus : le pick-up qui nage", "pause": 3.5,
         "extraits": [("mamba", 52.4, 56.6), ("viper", 45.0, 53.5)],
         "texte": "Alors, t'as déjà tes quatre épaves, ou tu pars à la chasse ce soir ? Dis-moi tout en commentaire. Abonne-toi si ça t'a aidé, ça nous encourage à continuer. Bisous la team !",
         "cartes": [(None, "Question du jour", "MAMBA OU|BANSHEE ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_mamba", "titre": "4 ÉPAVES|= MAMBA GT", "segments": ["m01", "m02", "m07"],
         "titre_yt": "GTA 6 : la voiture la plus RARE du jeu se cache en 4 épaves 🔧 #shorts",
         "description": "Les 4 épaves à scanner pour Wyman, notre carte. Avant la fin du chapitre 3 !"},
    ],
}
