from collections import defaultdict

# grupowanie danych wg gatunku
def group_by_genre(exploded):
    grouped = defaultdict(list)
    for genre, show in exploded:
        grouped[genre].append(show)
    return grouped

# średnia ocena w grupach
def avg_rating_in_genre(grouped):
    result = []
    for genre, shows in grouped.items():
        ratings = [s.get("rating", {}).get("average") for s in shows if s.get("rating", {}).get("average") is not None]
        avg = sum(ratings)/len(ratings) if ratings else 0
        result.append((genre, avg))
    return result

# liczba premier wg roku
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
def sort_desc(data):
    return sorted(data, key=lambda x: x[1], reverse=True)
