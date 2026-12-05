# Test de la nouvelle voix de Sunny — à comparer par Michelle

- `TEST_VOIX_nouvelle.mp4` : Sunny avec la voix CLONÉE de Misha (échantillon `voix_sunny.ogg` du Drive). Vicky garde sa voix.
- `TEST_VOIX_ancienne.mp4` : exactement le même Short avec l'ancienne voix de Sunny.

Outil : Chatterbox multilingue (open source, licence MIT : usage commercial autorisé). XTTS-v2 et F5-TTS ont été écartés :
leurs modèles sont sous licence non commerciale, incompatible avec une chaîne monétisée.

Mesures automatiques (0 à 1, plus haut = plus proche de la voix de Misha) : nouvelle voix 0,91, ancienne voix 0,79.
Texte bien prononcé (accord avec le texte de 0,88 à 1,00). Le débit de la nouvelle voix est un peu plus posé (Short de 66 s au lieu de 55 s).

Rien d'autre n'a été changé : les autres vidéos gardent l'ancienne voix tant que Michelle n'a pas validé.
Si validé : il suffit de passer la voix de Sunny à « misha » dans voix/generer_voix.py.
