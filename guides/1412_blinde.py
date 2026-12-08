"""Guide (~2 min 30) : la voiture PARE-BALLES gratuite de GTA 6 (muscle car des motards Hog Stars à Ambrosia) testée dans la base
militaire, le piège des vitres, et le cabriolet du studio Sound for Sound. Duo Sunny/Vicky. Short « Ne modifie PAS ta voiture ».

Sources : 1deflay (TikTok : garage d'Ambrosia, gardes, fusil légendaire et billets sur les tables, voiture déverrouillée sans
alarme ni traceur, Pay 'n' Spray juste à côté, enregistrement 8 500 $, ne pas modifier les vitres sinon la protection saute,
test dans la base de Mile Zero) ; weissstudiode (TikTok : Hog Stars au nord d'Ambrosia, benne à droite pour monter sur le toit,
chien près du bar, test à la base militaire, seul un tank l'arrête) ; mislead (TikTok : les deux voitures à vitres pare-balles,
cabriolet du studio Sound for Sound à Vice City, la « petite Charger » du garage des Hog Stars). Sources concordantes sur le
lieu (Ambrosia, Hog Stars) ; recherche web : pas encore de guide écrit sur ces voitures (découverte récente de joueurs).
"""

T = "extraits/tiktok/1412/"

GUIDE = {
    "titre": "GTA 6 : une voiture PARE-BALLES gratuite… même l'armée n'y peut rien ?!",
    "revue": "Revu image par image : vrais extraits sur 10/10 segments (motards et garage des Hog Stars, toit, tables, voiture et Pay 'n' Spray, vitres touchées, base militaire de Mile Zero, tank, studio Sound for Sound et cabriolet). Légendes source masquées, disposition grand (plus d'éclats de carte dans le Short). Lèvres OK 10/10, Vicky présente. Abonnement à ~57 s (v06) et en fin. Short « Ne modifie pas » : hook dès 0 s, un seul appel final, renvoi au guide, boucle.",
    "dossier": "videos/guides/1412_blinde",
    "disposition": "grand",
    "miniature": ("PARE-|BALLES ?!", "alerte"),
    "miniature_image": ("dl", 2.0),
    "miniature_y": 420,
    "clips": {
        "dl": (T + "1deflay_7716421018176228622.mp4", 360, 1560, None, "1deflay"),
        "wz": (T + "weissstudiode_7716586342527913249.mp4", 0, 880, None, "weissstudiode"),
        "ms": (T + "mislead_7716466992265383181.mp4", 0, 1450, None, "mislead"),
    },
    "masques": {"dl": [(470, 600)], "ms": [(300, 470)]},
    "sources_noms": ["vidéos TikTok de 1deflay, weissstudiode et mislead"],
    "hashtags": "#GTA6 #GTA6Voiture",
    "commentaire": "Le muscle car des motards ou le cabriolet du studio ? Team Sunny ou team Vicky ? 🚗👇",
    "tags": "GTA 6, GTA 6 voiture pare-balles, GTA 6 voiture blindée, GTA 6 Hog Stars, GTA 6 Ambrosia, GTA 6 base militaire, "
            "GTA 6 Mile Zero, GTA 6 voiture gratuite, GTA 6 Pay n Spray, GTA 6 Sound for Sound, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu te fais cribler de balles à chaque course-poursuite dans GTA 6 ? Il existe une voiture pare-balles gratuite, et même la base militaire n'arrive pas à l'arrêter. On te montre où la prendre, comment l'enregistrer, le piège à éviter, et une deuxième voiture à vitres blindées.

Astuces trouvées par des joueurs : une mise à jour peut les changer.""",
    "segments": [
        {"id": "v01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("dl", 2.0, 5.0), ("dl", 51.0, 54.0), ("dl", 6.0, 8.0)],
         "texte": "Des dizaines de flics qui tirent. Et zéro dégât. Cette voiture est pare-balles, et elle est gratuite.",
         "cartes": [(None, "Pare-balles", "ZÉRO|DÉGÂT", "Et gratuite", "alerte", "rouge")]},
        {"id": "v02", "chapitre": "Où la trouver", "pause": 1.0, "voix": "vicky",
         "extraits": [("wz", 22.0, 26.0), ("dl", 13.0, 15.5), ("ms", 68.0, 71.0)],
         "texte": "Direction Ambrosia, le grand garage du gang des Hog Stars. Attention : plein de motards armés, et un chien près du bar qui donne l'alerte.",
         "cartes": [(None, "Où ?", "AMBROSIA", "Garage des Hog Stars", "carte", "jaune")]},
        {"id": "v03", "chapitre": "Où la trouver", "pause": 1.0,
         "extraits": [("wz", 30.0, 34.0), ("dl", 18.0, 20.5), ("dl", 22.0, 24.0)],
         "texte": "Passe par la benne à droite, monte sur le toit, et entre en douce. Sur les tables : un fusil légendaire, et une pile de billets.",
         "cartes": [(None, "Étape 1", "PAR LE|TOIT", "Fusil + billets", "oeil", "cyan")]},
        {"id": "v04", "chapitre": "Où la trouver", "pause": 1.0, "voix": "vicky",
         "extraits": [("dl", 25.0, 27.5), ("wz", 42.0, 45.0), ("dl", 31.0, 33.5)],
         "texte": "Au milieu du garage : la voiture. Déjà déverrouillée, sans alarme ni traceur. Le Pay 'n' Spray est juste à côté : huit mille cinq cents dollars pour l'enregistrer.",
         "cartes": [(None, "Étape 2", "8 500 $", "Pour l'enregistrer", "voiture", "vert")]},
        {"id": "v05", "chapitre": "Le piège", "pause": 1.0,
         "extraits": [("ms", 44.0, 47.0), ("ms", 49.0, 52.0), ("dl", 6.0, 8.0)],
         "texte": "Et là, le piège. Ne modifie surtout pas les vitres : le jeu retire la protection pare-balles. Vitres remontées, et tu ne touches à rien.",
         "cartes": [(None, "Attention", "NE TOUCHE PAS|AUX VITRES", "Sinon, fini le blindage", "alerte", "rouge")]},
        {"id": "v06", "chapitre": "Le test", "pause": 1.0, "voix": "vicky",
         "extraits": [("wz", 62.0, 65.0), ("wz", 73.0, 76.0), ("dl", 47.0, 50.0)],
         "texte": "Le test ultime : on fonce dans la base militaire de Mile Zero. Barbelés, mitrailleuses, blindés… et elle tient. Si ça t'aide, abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "Le test", "BASE|MILITAIRE", "Elle tient", "oeil", "cyan"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
        {"id": "v07", "chapitre": "Le test", "pause": 1.0,
         "extraits": [("wz", 78.0, 80.0), ("wz", 83.5, 85.8)],
         "texte": "Seul un tank a réussi à l'arrêter. Normal, c'est un tank. Moi, je m'arrête bien toute seule contre un lampadaire.",
         "cartes": [(None, "Sa seule limite", "UN TANK", "Et encore…", "alerte", "jaune")]},
        {"id": "v08", "chapitre": "La deuxième voiture", "pause": 1.0, "voix": "vicky",
         "extraits": [("ms", 12.0, 14.0), ("ms", 24.0, 27.0), ("ms", 31.0, 34.0), ("ms", 39.0, 42.0)],
         "texte": "Deuxième option : le studio Sound for Sound, à Vice City. Saute la clôture par l'arrière : le cabriolet orange a des vitres pare-balles, devant et derrière.",
         "cartes": [(None, "Option 2", "LE STUDIO", "Sound for Sound", "carte", "cyan")]},
        {"id": "v09", "chapitre": "La deuxième voiture", "pause": 1.0,
         "extraits": [("ms", 44.0, 48.0), ("ms", 53.0, 56.0)],
         "texte": "Toit fermé, il encaisse bien plus que n'importe quelle voiture. La voiture parfaite pour tes braquages.",
         "cartes": [(None, "Toit fermé", "VITRES|BLINDÉES", "Parfait pour braquer", "ok", "vert")]},
        {"id": "v10", "chapitre": "Le débat", "pause": 3.5, "voix": "vicky",
         "extraits": [("dl", 28.0, 30.5), ("ms", 39.0, 42.0), ("wz", 69.0, 72.0)],
         "texte": "Alors : le muscle car des motards, ou le cabriolet du studio ? Team Sunny ou team Vicky ? Dis-le en commentaire, et abonne-toi : chaque jour, un secret GTA 6 que personne ne montre.",
         "cartes": [(None, "À toi de voter", "MOTARDS OU|STUDIO ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|1 SECRET/JOUR", "Que personne ne montre", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_blinde", "titre": "NE MODIFIE PAS|TA VOITURE", "segments": ["v01", "v02", "v03", "v04", "v05"],
         "titre_yt": "GTA 6 : ne modifie PAS ta voiture avant d'avoir vu ça 🚗 #shorts",
         "description": "La voiture pare-balles gratuite des Hog Stars, et le piège des vitres qui retire le blindage.",
         "abonne_voix": "sunny", "boucle": "Et retiens bien :", "guide_lie": "1412_blinde"},
    ],
}
