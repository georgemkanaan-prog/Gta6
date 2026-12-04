"""Vidéo (~4 min) : 3 DÉBATS Sunny contre Vicky -> 3 Shorts débat.
1) Mode focus : le pouvoir de Lucia (voit les serrures et le butin des coffres) contre celui de Jason (voit les gens armés
   à travers les murs) — mislead.
2) La G-Wagon caméléon en platine de Freddie (change de couleur, déclenche un ouragan) : ça vaut le coup ou c'est un piège ?
   — oll_ms (bunker près de North Leonard County, échelle, mines, drones, 2e tentative le lendemain : bulldozer + tunnel).
3) « Que se passe-t-il si tu donnes 20 000 $ à la jolie fille ? » (idée d'une vidéo YouTube, aucune image reprise) :
   humour, pilier argent, nos cartes seules ; aucun guide ne confirme une telle mécanique dans GTA 6 (dit clairement).
"""

T = "extraits/tiktok/0612/"

GUIDE = {
    "titre": "GTA 6 : Jason ou Lucia, qui a le pouvoir le plus FORT ?! (Sunny contre Vicky)",
    "revue": "✅ image = texte sur 11/11 segments (mode focus de Lucia : coffres, pistolet, adrénaline ; Jason à travers les murs ; G-Wagon, bunker, mines, Freddie, ouragan ; round 3 en cartes seules, faute d'images) ; facecam et sous-titres source coupés ; crédit 2,5 s ; hook : 3 rounds annoncés avant 5 s ; Vicky présente. Réserve : clip du mode focus sombre (nuit).",
    "dossier": "videos/guides/0612_debats",
    "disposition": "grand_gauche",
    "miniature": ("JASON OU|LUCIA ?!", "oeil"),
    "miniature_image": ("focus", 30.0),
    "miniature_y": 650,
    "clips": {
        "focus": (T + "mislead_7715223714027097358.mp4", 0, 1480, None, "mislead"),
        "gwagon": (T + "oll_ms_7715227742643555606.mp4", 850, 1590, None, "oll_ms"),
    },
    "sources_noms": ["vidéos TikTok de mislead et oll_ms"],
    "hashtags": "#GTA6 #GTA6Debat",
    "commentaire": "3 débats, 3 votes : team Sunny ou team Vicky à chaque round ? 👇",
    "tags": "GTA 6, GTA 6 débat, GTA 6 mode focus, GTA 6 pouvoir Lucia, GTA 6 pouvoir Jason, GTA 6 G-Wagon, GTA 6 Freddie, "
            "GTA 6 bunker, GTA 6 ouragan, GTA 6 argent, GTA 6 20000 dollars, GTA 6 français, Leonida Live, Sunny, Vicky",
    "description": """Tu hésites entre Jason et Lucia ? Chacun a un pouvoir caché en mode focus, et Sunny et Vicky ne sont pas d'accord. Deux autres débats : la G-Wagon de Freddie vaut-elle tous ces efforts, et que se passe-t-il si tu donnes 20 000 $ à une inconnue ?

Débats d'opinion, à toi de voter. Rien n'est confirmé par Rockstar, et aucun guide ne confirme qu'on peut donner de l'argent à un passant dans GTA 6.""",
    "segments": [
        {"id": "b01", "chapitre": "Intro", "pause": 0.5,
         "extraits": [("focus", 26.0, 33.0), ("gwagon", 4.0, 8.0)],
         "texte": "Trois débats, trois fois où Vicky a tort. Le pouvoir secret de Lucia contre celui de Jason, la voiture qui déclenche un ouragan, et vingt mille dollars donnés à une inconnue. C'est parti.",
         "cartes": [(None, "Le débat", "3 ROUNDS", "Sunny contre Vicky", "alerte", "rose")]},
        {"id": "b02", "chapitre": "Intro", "pause": 0.8, "voix": "vicky",
         "extraits": [("focus", 46.0, 50.0)],
         "texte": "Ici Vicky. Je n'ai jamais tort, j'ai seulement raison avant les autres. Tu votes à chaque round. Round un : le mode focus.",
         "cartes": [(None, "Vicky", "JAMAIS|TORT", "Tu votes à chaque round", "oeil", "rose")]},
        {"id": "b03", "chapitre": "Round 1 : Jason ou Lucia", "pause": 1.0,
         "extraits": [("focus", 17.5, 22.0), ("focus", 26.0, 33.0), ("focus", 36.0, 40.0)],
         "texte": "Appuie sur les deux sticks en même temps : c'est le mode focus. Avec Lucia, tu vois les serrures des voitures, et s'il y a un butin dans le coffre. Pistolet, adrénaline, munitions. Lucia, c'est la reine du shopping gratuit. Si tu aimes nos débats, abonne-toi.",
         "cartes": [(None, "Team Sunny", "LUCIA VOIT|LE BUTIN", "Serrures et coffres", "oeil", "vert"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
        {"id": "b04", "chapitre": "Round 1 : Jason ou Lucia", "pause": 1.0, "voix": "vicky",
         "extraits": [("focus", 50.0, 56.0), ("focus", 60.0, 71.0)],
         "texte": "Jason, lui, voit qui est armé. À travers les murs, et presque à chaque fois. Lucia, seulement si les gens font du bruit. Un coffre plein, c'est bien. Rester en vie, c'est mieux.",
         "cartes": [(None, "Team Vicky", "JASON VOIT|LES ARMES", "À travers les murs", "alerte", "rouge")]},
        {"id": "b05", "chapitre": "Round 1 : Jason ou Lucia", "pause": 1.2,
         "extraits": [("focus", 36.0, 40.0)],
         "texte": "Rester en vie, d'accord. Mais pour ouvrir des coffres. Alors : team Sunny, le butin de Lucia, ou team Vicky, la survie avec Jason ? Vote en commentaire !",
         "cartes": [(None, "Vote", "LUCIA OU|JASON ?", "Team Sunny ou team Vicky", "alerte", "rose")]},
        {"id": "b06", "chapitre": "Round 2 : la G-Wagon de Freddie", "pause": 1.0,
         "extraits": [("gwagon", 4.0, 8.0), ("gwagon", 66.0, 70.5)],
         "texte": "La G-Wagon caméléon de Freddie : en platine, elle change de couleur pendant que tu roules, et quand tu la sors, elle déclenche un ouragan. Littéralement. Moi je dis : elle vaut tous les efforts.",
         "cartes": [(None, "Team Sunny", "G-WAGON|CAMÉLÉON", "Elle déclenche un ouragan", "voiture", "vert")]},
        {"id": "b07", "chapitre": "Round 2 : la G-Wagon de Freddie", "pause": 1.0, "voix": "vicky",
         "extraits": [("gwagon", 16.0, 22.0), ("gwagon", 22.0, 30.0), ("gwagon", 44.0, 50.0)],
         "texte": "Les efforts, parlons-en. Un bunker près de North Leonard County. Tu escalades, tu évites les mines, tu détruis les drones. Et Freddie te demande de recommencer le lendemain, en plus dur : bulldozer, tunnel, et encore des mines.",
         "cartes": [(None, "Team Vicky", "MINES|+ DRONES", "Et il faut le faire deux fois", "alerte", "rouge")]},
        {"id": "b08", "chapitre": "Round 2 : la G-Wagon de Freddie", "pause": 1.0, "voix": "vicky",
         "extraits": [("gwagon", 56.0, 60.0), ("gwagon", 60.0, 66.0)],
         "texte": "Tout ça pour qu'il te parle pendant des heures, puis qu'il lance un ouragan sur ta tête. Moi, j'appelle ça un piège.",
         "cartes": [(None, "Team Vicky", "C'EST UN|PIÈGE", "Freddie et son ouragan", "oeil", "rouge")]},
        {"id": "b09", "chapitre": "Round 2 : la G-Wagon de Freddie", "pause": 1.2,
         "extraits": [("gwagon", 66.0, 70.5)],
         "texte": "Un piège avec une voiture en platine ? Je signe tout de suite. Team Sunny, elle vaut le coup, ou team Vicky, c'est un piège ? Vote !",
         "cartes": [(None, "Vote", "ÇA VAUT|LE COUP ?", "Team Sunny ou team Vicky", "alerte", "rose")]},
        {"id": "b10", "chapitre": "Round 3 : 20 000 $ à une inconnue", "pause": 1.0, "voix": "vicky", "sans_jeu": True,
         "texte": "Une question tourne partout sur internet : que se passe-t-il si tu donnes vingt mille dollars à une jolie fille ? Ma réponse : rien de bon. Et dans GTA 6, aucun guide ne confirme que donner de l'argent à un passant rapporte quoi que ce soit.",
         "cartes": [(None, "Round 3", "20 000 $|À UNE INCONNUE ?", "La question d'internet", "dollar", "jaune"),
                    ("guide", "Team Vicky", "AUCUNE|PREUVE", "Rien de confirmé dans le jeu", "alerte", "rouge")]},
        {"id": "b11", "chapitre": "Round 3 : 20 000 $ à une inconnue", "pause": 3.5, "sans_jeu": True,
         "texte": "Rien de bon ? Vicky, ça s'appelle la générosité. D'ailleurs, moi aussi j'accepte les dons, hein ! Vingt mille, dix mille, même un café. Team Sunny, la générosité, ou team Vicky, l'arnaque ? Dis-le en commentaire, et abonne-toi, ça nous encourage. Bisous !",
         "cartes": [(None, "Sunny", "MOI AUSSI J'ACCEPTE|LES DONS !", "Même un café", "dollar", "rose"),
                    ("Team", "Vote", "GÉNÉROSITÉ|OU ARNAQUE ?", "Team Sunny ou team Vicky", "alerte", "rose"),
                    ("abonne", "Leonida Live", "ABONNE-TOI|ÇA NOUS AIDE", "Une vidéo par jour", "ok", "rose")]},
    ],
    "shorts": [
        {"nom": "short_debat_focus", "titre": "JASON OU|LUCIA ?!", "segments": ["b03", "b04", "b05"],
         "titre_yt": "GTA 6 : Jason ou Lucia, qui a le meilleur POUVOIR ?! Sunny contre Vicky 🔥 #shorts",
         "description": "Lucia voit le butin, Jason voit les armes à travers les murs. Team Sunny ou team Vicky ?"},
        {"nom": "short_debat_gwagon", "titre": "PIÈGE OU|PÉPITE ?!", "segments": ["b06", "b07", "b09"],
         "titre_yt": "GTA 6 : la G-Wagon qui déclenche un OURAGAN, ça vaut le coup ?! 🌪️ #shorts",
         "description": "Sunny dit oui, Vicky dit piège. Et toi ?"},
        {"nom": "short_dons", "titre": "20 000 $ À UNE|INCONNUE ?!", "segments": ["b10", "b11"],
         "titre_yt": "GTA 6 : tu donnes 20 000 $ à une inconnue ?! 💸 Sunny contre Vicky #shorts",
         "description": "Générosité ou arnaque ? Sunny accepte les dons, Vicky n'y croit pas."},
    ],
}
