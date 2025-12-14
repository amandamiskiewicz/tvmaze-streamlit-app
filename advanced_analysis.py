from functools import wraps
import pandas as pd
from collections import defaultdict
from itertools import combinations

#dekorator
def require_non_empty(func):
    @wraps(func)
    def wrapper(data, *args, **kwargs):
        if not data:
            raise ValueError(f"Dane wejściowe do funkcji '{func.__name__}' są puste!")
        return func(data, *args, **kwargs)
    return wrapper

# czy nowsze seriale są lepiej oceniane?
@require_non_empty
def compare_age_vs_rating(shows):
    data = []

    for show in shows:
        rating = show.get("rating", {}).get("average")
        premiered = show.get("premiered")

        if rating and premiered:
            year = premiered[:4]
            if year.isdigit():
                data.append((int(year), float(rating)))

    df = pd.DataFrame(data, columns=["Rok", "Średnia ocena"])

    # grupowanie po roku
    df_grouped = df.groupby("Rok")["Średnia ocena"].mean().reset_index()

    return df_grouped.sort_values("Rok")


# najczęściej występujące kombinacje gatunków
@require_non_empty
def genre_combinations(shows, min_genres=2, max_genres=3):

    counter = defaultdict(int)

    for show in shows:
        genres = show.get("genres", [])

        # kombinacje tylko gdy jest wystarczająco gatunków
        for r in range(min_genres, max_genres + 1):
            for combo in combinations(sorted(genres), r):
                counter[combo] += 1

    data = [
        (", ".join(k), v)
        for k, v in counter.items()
    ]

    df = pd.DataFrame(data, columns=["Kombinacja", "Liczba"])

    return df.sort_values("Liczba", ascending=False)


# trendy gatunkowe w czasie
@require_non_empty
def genre_trends(shows):

    records = []

    for show in shows:
        genres = show.get("genres", [])
        premiered = show.get("premiered")

        if premiered:
            year = premiered[:4]
            if year.isdigit():
                year = int(year)
                for g in genres:
                    records.append((year, g))

    df = pd.DataFrame(records, columns=["Rok", "Gatunek"])

    # liczenie wystąpień
    df_grouped = df.groupby(["Rok", "Gatunek"]).size().reset_index(name="Liczba")

    df_pivot = df_grouped.pivot(index="Rok", columns="Gatunek", values="Liczba").fillna(0)

    return df_pivot.sort_index()
