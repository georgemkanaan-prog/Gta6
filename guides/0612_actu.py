"""GTA 6 : l'actu du 06.12 (~3 min). Sunny seule.

Sources : 1deflay (contenu de la mise à jour : glitch de la vue à la 1re personne corrigé, météo bloquée réparée, étoiles
de recherche injustifiées corrigées, intérêts BuckMe, récompenses Ultimate, vêtements, Pay'n'Spray, astuce 60 i/s Xbox
retirée, missions d'histoire bloquées, sacs piégés, armes personnalisées) ; insider-gaming / X (notes de mise à jour,
version 1.003.000 / title update 930.087.001 du 30/11) ; gamingbible (plantages Xbox) ; purexbox (carte de Leonida
imprimée sur le Rockstar Store) ; récap fans sur X (extensions d'histoire évoquées, à confirmer).
"""

T = "extraits/tiktok/0612/"

GUIDE = {
    "titre": "GTA 6 : la mise à jour qui a TUÉ ton glitch préféré ?! (l'actu du 06.12)",
    "revue": "✅ image = texte sur 9/9 segments (notes de mise à jour, pluie, braquage de bijouterie ; cartes seules pour la vue FPS, BuckMe, missions, Xbox et la carte imprimée, faute d'images exactes) ; sous-titres source coupés ; crédit 2,5 s ; hook : notes de mise à jour à 0 s. Pas de Vicky (actu solo).",
    "dossier": "videos/guides/0612_actu",
    "disposition": "grand",
    "miniature": ("GLITCH|CORRIGÉ ?!", "alerte"),
    "miniature_image": ("maj", 12.0),
    "miniature_y": 650,
    "clips": {
        "maj": (T + "1deflay_7714155246301252878.mp4", 600, 1550, None, "1deflay"),
        "mamba": (T + "diez.gg_7714053854542744854.mp4", 0, 1920, None, "diez.gg"),
    },
    "masques": {"mamba": [(630, 790)]},
    "sources_noms": ["vidéos TikTok de 1deflay et diez.gg", "insider-gaming.com, gamingbible.com, purexbox.com, notes de mise à jour"],
    "hashtags": "#GTA6 #GTA6News",
    "commentaire": "Cette mise à jour a cassé ton glitch préféré, ou elle a sauvé ta partie ? 👇",
    "tags": "GTA 6, GTA 6 actu, GTA 6 mise à jour, GTA 6 patch, GTA 6 1.003, GTA 6 météo, GTA 6 police, GTA 6 première personne, "
            "GTA 6 BuckMe, GTA 6 Xbox, GTA 6 carte Leonida, GTA 6 news, GTA 6 français, Leonida Live, Sunny",
    "description": """Ta partie de GTA 6 bugue, ta météo est bloquée ou la police te poursuit sans raison ? La dernière mise à jour corrige tout ça, mais elle supprime aussi des astuces que beaucoup de joueurs adoraient. Le résumé, en trois minutes.

Infos tirées des notes de mise à jour et de la presse jeu vidéo ; les projets d'extensions ne sont pas confirmés officiellement.""",
    "segments": [
        {"id": "a01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("maj", 1.5, 4.4), ("maj", 10.5, 16.4)],
         "texte": "Salut la team, c'est l'actu GTA 6 ! Rockstar vient de sortir une grosse mise à jour. La pluie revient, la police se calme… et un glitch adoré des joueurs, c'est fini. Je te dis tout.",
         "cartes": [(None, "L'actu", "MISE À JOUR|1.003", "Ce qui change", "alerte", "rose")]},
        {"id": "a02", "chapitre": "Ce qui change en jeu", "pause": 1.0, "sans_jeu": True,
         "texte": "Premier changement : l'astuce du téléphone pour jouer en vue à la première personne a été corrigée. Désolée pour les fans de la vue FPS. On a perdu un soldat.",
         "cartes": [(None, "Corrigé", "VUE FPS|C'EST FINI", "L'astuce du téléphone", "alerte", "rouge")]},
        {"id": "a03", "chapitre": "Ce qui change en jeu", "pause": 1.0,
         "extraits": [("maj", 10.5, 16.4)],
         "texte": "La météo était bloquée chez certains joueurs : le même temps toute la partie, jamais un orage. C'est réparé, les tempêtes reviennent. Si ces infos t'aident, abonne-toi, ça nous motive.",
         "cartes": [(None, "Réparé", "LA MÉTÉO|REVIENT", "Fini le ciel bloqué", "ok", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "a04", "chapitre": "Ce qui change en jeu", "pause": 1.0,
         "extraits": [("maj", 16.5, 28.0)],
         "texte": "La police aussi : plus d'étoiles de recherche sorties de nulle part. Si personne ne t'a vu pendant un braquage de banque ou de bijouterie, tu t'échappes beaucoup plus facilement.",
         "cartes": [(None, "Police", "FINI LES|ÉTOILES GRATUITES", "Braquages plus discrets", "ok", "cyan")]},
        {"id": "a05", "chapitre": "Argent et bugs", "pause": 1.0, "sans_jeu": True,
         "texte": "Côté argent : les intérêts de ton compte BuckMe n'étaient pas versés. C'est corrigé. Les récompenses manquantes de l'édition Ultimate reviennent, les vêtements qui disparaissaient aussi, et les Pay'n'Spray inaccessibles rouvrent.",
         "cartes": [(None, "Argent", "INTÉRÊTS|BUCKME", "Enfin versés", "dollar", "vert"),
                    ("vêtements", "Aussi corrigé", "VÊTEMENTS|+ PAY'N'SPRAY", "Et les bonus Ultimate", "ok", "cyan")]},
        {"id": "a06", "chapitre": "Argent et bugs", "pause": 1.0, "sans_jeu": True,
         "texte": "Les missions d'histoire qui n'apparaissaient jamais, c'est réparé dans tous les chapitres. Tu peux de nouveau ramasser un sac après une cartouche d'encre qui explose, et tes armes personnalisées passent enfin en mission.",
         "cartes": [(None, "Histoire", "MISSIONS|DÉBLOQUÉES", "Tous les chapitres", "manette", "jaune")]},
        {"id": "a07", "chapitre": "Argent et bugs", "pause": 1.0, "sans_jeu": True,
         "texte": "Mauvaise nouvelle pour les joueurs Xbox : l'astuce pour jouer à soixante images par seconde a été retirée. Et si ta console plante, la presse jeu vidéo a publié des solutions : commence par redémarrer et vider le cache.",
         "cartes": [(None, "Xbox", "60 I/S|RETIRÉ", "L'astuce ne marche plus", "alerte", "rouge")]},
        {"id": "a08", "chapitre": "Hors du jeu", "pause": 1.0, "sans_jeu": True,
         "texte": "Hors du jeu : Rockstar vend maintenant une carte de Leonida imprimée, recto verso, avec l'affiche. Et selon des fans qui suivent Rockstar de près, des extensions d'histoire seraient prévues avec le futur mode en ligne. Rien d'officiel pour l'instant.",
         "cartes": [(None, "Boutique", "LA CARTE|IMPRIMÉE", "Recto verso, avec l'affiche", "carte", "jaune"),
                    ("extensions", "Rumeur", "EXTENSIONS|D'HISTOIRE ?", "Rien d'officiel", "oeil", "rose")]},
        {"id": "a09", "chapitre": "Hors du jeu", "pause": 3.5,
         "extraits": [("mamba", 52.4, 56.6), ("maj", 10.5, 16.4)],
         "texte": "Et sur la chaîne, la voiture la plus rare du jeu, cachée en quatre épaves. Alors : cette mise à jour a cassé ton glitch préféré, ou elle a sauvé ta partie ? Dis-le en commentaire, abonne-toi pour l'actu de demain. Bisous !",
         "cartes": [(None, "Question du jour", "CASSÉ OU|SAUVÉ ?", "Dis-le en commentaire", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_maj", "titre": "GLITCH|CORRIGÉ !", "segments": ["a01", "a02", "a04"],
         "titre_yt": "GTA 6 : la mise à jour qui a TUÉ la vue FPS 😭 #shorts",
         "description": "Vue FPS corrigée, météo réparée, police plus calme : ce qui change."},
    ],
}
