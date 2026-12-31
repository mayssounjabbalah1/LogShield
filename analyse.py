from collections import Counter

SEUIL_ECHECS = 3


def analyser_logs(fichier):
    tentatives = []

    with open(fichier, "r", encoding="utf-8") as file:
        for ligne in file:
            ligne = ligne.strip()

            if not ligne:
                continue

            parties = ligne.split("|")

            if len(parties) != 3:
                continue

            date = parties[0].strip()
            ip = parties[1].strip()
            statut = parties[2].strip().upper()

            tentatives.append({
                "date": date,
                "ip": ip,
                "statut": statut
            })

    echecs = [
        t["ip"] for t in tentatives
        if t["statut"] == "FAILED"
    ]

    compteur = Counter(echecs)

    suspects = []

    for ip, nombre in compteur.items():
        if nombre >= SEUIL_ECHECS:
            suspects.append({
                "ip": ip,
                "echecs": nombre
            })

    return tentatives, suspects
