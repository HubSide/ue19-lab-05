import requests

API_URL = "https://icanhazdadjoke.com/"
HEADERS = {
    "Accept": "application/json",
    "User-Agent": "ue19-lab-05 (https://github.com/HubSide/ue19-lab-05)",
}


def get_joke():
    response = requests.get(API_URL, headers=HEADERS, timeout=10)
    response.raise_for_status()
    return response.json()["joke"]


def main():
    try:
        print(get_joke())
    except requests.RequestException as error:
        print(f"Erreur lors de l'appel à l'API : {error}")
    except KeyError:
        print("Réponse inattendue de l'API.")


if __name__ == "__main__":
    main()