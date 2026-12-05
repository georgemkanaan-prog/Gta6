"""TEST VOIX (05/12) : le Short « voitures de course verrouillées » avec la voix CLONÉE de Misha pour Sunny (Vicky inchangée).
À comparer avec le même Short en ancienne voix (0812_course_short_verrou). Ne pas publier sans validation de Michelle."""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("course", Path(__file__).parent / "0812_course.py")
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
C = _m.GUIDE
_ids = ["c01", "c04", "c05", "c06"]

GUIDE = {**C,
         "titre": "TEST VOIX — " + C["titre"],
         "dossier": "videos/guides/TEST_VOIX_misha",
         "voix_sunny": "misha",
         "segments": [s for s in C["segments"] if s["id"] in _ids],
         "shorts": C["shorts"]}
