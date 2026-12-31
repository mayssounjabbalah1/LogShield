from analyse import analyser_logs
from api import verifier_ip
from donnes import sauvegarder_donnees


def afficher_menu():

    while True:
        print("\n========== LOGSHIELD ==========")
        print("1. Analyser les logs")
        print("2. Consulter les résultats")
        print("3. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":

            tentatives, suspects = analyser_logs("logs.txt")

            print("\nNombre total de tentatives :", len(tentatives))

            if not suspects:
                print("Aucune IP suspecte detectee.")
                continue

            resultats = []

            print("\n--- IP SUSPECTES ---")

            for suspect in suspects:

                ip = suspect["ip"]
                nombre = suspect["echecs"]

                print("\nIP :", ip)
                print("Echecs :", nombre)

                resultat_api = verifier_ip(ip)

                resultat = {
                    "ip": ip,
                    "nombre_echecs": nombre,
                    "verification_api": resultat_api
                }

                resultats.append(resultat)

                if "erreur" in resultat_api:
                    print("API Error :", resultat_api["erreur"])
                else:
                    print(
                        "Abuse Score :",
                        resultat_api["score"]
                    )

            sauvegarder_donnees(resultats)

        elif choix == "2":

            import json

            try:
                with open("data.json", "r", encoding="utf-8") as file:
                    donnees = json.load(file)

                print("\n--- RESULTATS ---")
                print(json.dumps(
                    donnees,
                    indent=4,
                    ensure_ascii=False
                ))

            except FileNotFoundError:
                print("Aucun résultat disponible.")

        elif choix == "3":
            print("Fermeture de LogShield...")
            break

        else:
            print("Choix invalide !")
