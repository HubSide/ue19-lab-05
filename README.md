# ue19-lab-05

Application Python qui affiche une blague aléatoire en interrogeant l'API publique Official Joke.

## Fonctionnalités

- Appelle `https://icanhazdadjoke.com/` avec la librairie `requests`.
- Affiche une blague de papa.
- Affiche un message d'erreur si l'API est indisponible.

## Prérequis

- Python 3 ou Docker

## Installation locale

```bash
git clone [https://github.com/HubSide/ue19-lab-05.git](https://github.com/HubSide/ue19-lab-05.git)
cd ue19-lab-05
python -m pip install -r requirements.txt
```

## Lancement

```bash
python app.py
```

## Avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```