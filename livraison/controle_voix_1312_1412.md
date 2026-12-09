# Contrôle voix de Sunny — vidéos programmées les 13/12 et 14/12

Test : chaque réplique de Sunny est retrouvée dans le fichier livré (empreinte du signal), puis sa voix est comparée à celle de Misha (similarité > 0,85 = Misha). Repères : Misha 0,94 à 0,99 ; ancienne voix 0,71 à 0,82 ; Vicky 0,69 à 0,79.

| Fichier | Répliques de Sunny | Fin d'abonnement | Verdict |
|---|---|---|---|
| 1312_actu.mp4 | 5/5 Misha | — | OK |
| 1312_actu_short_cartes.mp4 | 2/2 Misha | Sunny-Misha 0,98 | OK |
| 1312_lac.mp4 | 4/4 Misha | — | OK |
| 1312_lac_short_lac.mp4 | 3/3 Misha | Vicky | OK |
| 1312_braquages.mp4 | 5/5 Misha | — | OK |
| 1312_braquages_short_flics.mp4 | 2/2 Misha | Sunny-Misha 0,98 | OK |
| 1312_braquages_short_fourgon.mp4 | 1/1 Misha | Vicky | OK |
| 1312_porsche.mp4 | 4/4 Misha | — | OK |
| 1312_porsche_short_porsche.mp4 | 3/3 Misha | Vicky | OK |
| 1312_porsche_short_amg.mp4 | Vicky seule | Sunny-Misha 0,98 | OK |
| 1312_inconduisibles.mp4 | 9/9 Misha | — | OK |
| 1312_inconduisibles_short_inconduisibles.mp4 | 5/5 Misha | Sunny-Misha 0,98 | OK |
| 1412_mysteres.mp4 | 6/6 Misha | — | OK |
| 1412_mysteres_short_sos.mp4 | 3/3 Misha | Sunny-Misha 0,98 | OK |
| 1412_diamant.mp4 | 5/5 Misha | — | OK |
| 1412_diamant_short_montre.mp4 | 2/2 Misha | Vicky | OK |
| 1412_diamant_short_braque.mp4 | 2/2 Misha | Sunny-Misha 0,98 | OK |
| 1412_actu.mp4 | 4/4 Misha | — | OK |
| 1412_actu_short_patriot.mp4 | 1/1 Misha | Sunny-Misha 0,98 | OK |
| 1412_blinde.mp4 | 5/5 Misha | — | OK |
| 1412_blinde_short_blinde.mp4 | 3/3 Misha | Sunny-Misha 0,98 | OK |
| 1412_bateaux.mp4 | 5/5 Misha | — | OK |
| 1412_bateaux_short_or.mp4 | 3/3 Misha | Vicky | OK |
| 1412_bateaux_short_yacht.mp4 | 2/2 Misha | Sunny-Misha 0,98 | OK |

Aucun fichier des 13/12 et 14/12 n'est à refaire : pas de fichier fixvoix_*.mp4 nécessaire.
Seule parole non attribuée : le jingle d'intro des guides (musique, retrouvé à 0,99).

## D'où vient l'ancienne voix
Shorts livrés avant le 12/12 : ancienne voix (répliques 0,79-0,82), avec la fin « La suite complète est dans la vidéo liée… » dans l'ancienne voix (0,76). C'est le cas de 0812_fix_imitation_short_imitation, 1012_montres_short_chien et 1012_montres_short_orrose. Publiés à côté des Shorts en voix de Misha, ils donnent l'impression de deux voix.
Risque dans le code, corrigé le 16/12 :
- la fin d'abonnement était mise en cache sous une clé de 50 lettres, sans le texte complet ;
- sa partie vidéo (zz_abonne_*) n'était jamais refaite ;
- un réglage par guide (« voix_sunny ») pouvait changer la voix de Sunny.
Corrections :
- clé = texte complet + voix ;
- partie liée à la voix ;
- « voix_sunny » interdit ;
- fins dans l'ancienne voix retirées du cache (studio/assets/ancienne_voix_NE_PAS_UTILISER).

## Contrôle automatique ajouté
studio/controle_voix.py est lancé à la fin de chaque rendu.
- Chaque réplique de Sunny doit dépasser 0,85 dans l'audio propre et être retrouvée dans le fichier livré.
- Toute fin d'abonnement ou phrase en cache entendue doit aussi dépasser 0,85.
- En cas d'échec, le fichier est retiré de livraison/ et la fiche de publication refuse de le lister.
