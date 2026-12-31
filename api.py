import requests

API_KEY = "YOUR_ABUSEIPDB_API_KEY"

URL_API = "https://api.abuseipdb.com/api/v2/check"


def verifier_ip(ip):
    headers = {
        "Accept": "application/json",
        "Key": API_KEY
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    try:
        response = requests.get(
            URL_API,
            headers=headers,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()["data"]

        return {
            "ip": ip,
            "score": data.get("abuseConfidenceScore", 0),
            "pays": data.get("countryCode", "Unknown"),
            "total_reports": data.get("totalReports", 0),
            "is_public": data.get("isPublic", False)
        }

    except requests.exceptions.RequestException as e:
        return {
            "ip": ip,
            "erreur": str(e)
        }
