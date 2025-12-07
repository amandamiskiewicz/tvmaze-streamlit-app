import json
from urllib.request import urlopen

# pobieranie danych z API
def fetch_response(url: str):
    return urlopen(url)

# wczytywanie danych JSON
def load_data(response):
    return json.load(response)

# usunięcie seriali bez oceny
def filter_missing_ratings(shows):
    return [show for show in shows if show.get("rating", {}).get("average")]

# funkcja zwracająca średnią ocenę serialu
def extract_rating(show):
    return show.get("rating", {}).get("average")

# funkcja zwracająca listę gatunków serialu
def extract_genres(show):
    return show.get("genres", [])

# funkcja rozbijająca gatunki na osobne rekordy
def explode_genres(shows):
    exploded = []
    for show in shows:
        for g in extract_genres(show) or []:
            exploded.append((g, show))
    return exploded
