import json
import os


FICHIER_JSON = "data.json"


def sauvegarder_donnees(resultats):
    anciennes_donnees = []

    if os.path.exists(FICHIER_JSON):
        try:
            with open(FICHIER_JSON, "r", encoding="utf-8") as file:
                anciennes_donnees = json.load(file)

            if not isinstance(anciennes_donnees, list):
                anciennes_donnees = []

        except (json.JSONDecodeError, OSError):
            anciennes_donnees = []

    anciennes_donnees.extend(resultats)

    with open(FICHIER_JSON, "w", encoding="utf-8") as file:
        json.dump(
            anciennes_donnees,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("Les résultats sont sauvegardés.")
