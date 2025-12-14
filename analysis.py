from collections import defaultdict
from functools import wraps

# dekorator
def require_non_empty(func):
    @wraps(func)
    def wrapper(data, *args, **kwargs):
        if not data:
            raise ValueError(f"Dane wejściowe do funkcji '{func.__name__}' są puste")
        return func(data, *args, **kwargs)
    return wrapper

# grupowanie danych wg gatunku
@require_non_empty
def group_by_genre(exploded):
    grouped = defaultdict(list)
    for genre, show in exploded:
        grouped[genre].append(show)
    return grouped

# średnia ocena w grupach
@require_non_empty
def avg_rating_in_genre(grouped):
    result = []
    for genre, shows in grouped.items():
        ratings = [s.get("rating", {}).get("average") for s in shows if s.get("rating", {}).get("average") is not None]
        avg = sum(ratings)/len(ratings) if ratings else 0
        result.append((genre, avg))
    return result

# liczba premier wg roku
@require_non_empty
def count_shows_by_year(shows):
    years_count = defaultdict(int)
    for s in shows:
        premiered = s.get("premiered")
        if premiered and "-" in premiered:
            year = int(premiered.split("-")[0])
            years_count[year] += 1
    result = sorted(years_count.items())
    return result

# sortowanie malejąco wg wartości
@require_non_empty
def sort_desc(data):
    return sorted(data, key=lambda x: x[1], reverse=True)
