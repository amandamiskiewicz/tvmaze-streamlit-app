import streamlit as st
import pandas as pd
from collections import defaultdict

from tvmaze import (
    fetch_response,
    load_data,
    filter_missing_ratings,
    extract_rating,
    explode_genres,
)
from analysis import (
    group_by_genre,
    avg_rating_in_genre,
    count_shows_by_year,
    sort_desc,
)
from advanced_analysis import (
    compare_age_vs_rating,
    genre_combinations,
    genre_trends,
)
from plots import (
    plot_bar_top10,
    plot_line,
    plot_scatter,
    plot_area,
)

st.set_page_config(page_title="TVmaze — Analiza seriali", layout="wide")
st.title("Analiza seriali z TVmaze API")
st.markdown("Aplikacja do analizy podstawowej i zaawansowanej")

# pobieranie danych
@st.cache_data
def get_shows():
    url = "https://api.tvmaze.com/shows"
    response = fetch_response(url)
    return load_data(response)

shows = get_shows()

# wybór kategorii analizy
analysis_category = st.sidebar.radio(
    "Wybierz typ analizy",
    ["Analiza podstawowa", "Analiza zaawansowana"]
)

# wybór konkretnej analizy w zależności od kategorii
if analysis_category == "Analiza podstawowa":
    analysis_type = st.sidebar.selectbox(
        "Wybierz analizę podstawową",
        [
            "Ranking seriali",
            "Ranking gatunków",
            "Liczba premier wg roku",
            "Ilość seriali w każdym języku"
        ]
    )
else:
    analysis_type = st.sidebar.selectbox(
        "Wybierz analizę zaawansowaną",
        [
            "Czy nowsze seriale są lepiej oceniane?",
            "Najczęściej występujące kombinacje gatunków",
            "Trendy popularności gatunków w czasie"
        ]
    )

def format_table(data, value_column="Średnia ocena"):
    df = pd.DataFrame(data, columns=["Nazwa", value_column])
    if value_column == "Średnia ocena":
        df[value_column] = df[value_column].apply(lambda x: round(x, 1))
    df.index = range(1, len(df) + 1)
    return df

# analizy podstawowe
if analysis_category == "Analiza podstawowa":
    
    if analysis_type == "Ranking seriali":
        st.header("Top seriali wg oceny")
        shows_filtered = filter_missing_ratings(shows)
        shows_sorted = sorted(shows_filtered, key=lambda x: extract_rating(x), reverse=True)

        top_n = st.slider(
            "Wybierz ilość wyświetlanych seriali w tabeli",
            min_value=5,
            max_value=len(shows_filtered),
            value=10,
            step=1
        )

        top_shows_table = [(s["name"], extract_rating(s)) for s in shows_sorted[:top_n]]
        df = format_table(top_shows_table)
        col1, col2 = st.columns([1, 2])
        with col1:
            st.table(df)

        top_shows_plot = [(s["name"], round(extract_rating(s), 1)) for s in shows_sorted[:10]]
        with col2:
            fig = plot_bar_top10(
                top_shows_plot,
                title="Top 10 seriali wg oceny",
                xlabel="Serial",
                ylabel="Średnia ocena",
                color="darkorange",
                fontsize=12,
            )
            st.pyplot(fig)

    elif analysis_type == "Ranking gatunków":
        st.header("Średnia ocena wg gatunku")
        shows_filtered = filter_missing_ratings(shows)
        exploded = explode_genres(shows_filtered)
        grouped = group_by_genre(exploded)
        result = sort_desc(avg_rating_in_genre(grouped))

        top_n = st.slider(
            "Wybierz ilość wyświetlanych gatunków w tabeli",
            min_value=5,
            max_value=len(result),
            value=10,
            step=1
        )

        df = format_table(result[:top_n])
        col1, col2 = st.columns([1, 2])
        with col1:
            st.table(df)

        with col2:
            fig = plot_bar_top10(
                result[:10],
                title="Top 10 gatunków wg średniej oceny",
                xlabel="Gatunek",
                ylabel="Średnia ocena",
                color="seagreen",
                fontsize=12,
            )
            st.pyplot(fig)

    elif analysis_type == "Liczba premier wg roku":
        st.header("Liczba premier wg roku")
        result = count_shows_by_year(shows)
        df = pd.DataFrame(result, columns=["Rok", "Liczba"])
        col1, col2 = st.columns([1, 2])
        with col1:
            st.table(df[-20:]) 
        with col2:
            fig = plot_line(
                result,
                title="Liczba premier w czasie",
                xlabel="Rok",
                ylabel="Liczba seriali",
                color="orange",
                fontsize=12,
            )
            st.pyplot(fig)

    elif analysis_type == "Ilość seriali w każdym języku":
        st.header("Ilość seriali wg języka")

        lang_count = defaultdict(int)
        for s in shows:
            lang = s.get("language") or "Unknown"
            lang_count[lang] += 1

        lang_list = sort_desc(list(lang_count.items()))

        df = pd.DataFrame(lang_list[:10], columns=["Język", "Liczba"])

        col1, col2 = st.columns([1, 2])

        with col1:
            st.table(df.style.hide(axis="index")) 

        with col2:
            fig = plot_bar_top10(
                lang_list[:10],
                title="Top 10 języków wg liczby seriali",
                xlabel="Język",
                ylabel="Liczba seriali",
                color="purple",
                fontsize=12,
            )
            st.pyplot(fig)

# ==========================================================
# analizy zaawansowane
# ==========================================================
else:

    # czy nowsze seriale są lepiej oceniane?
    if analysis_type == "Czy nowsze seriale są lepiej oceniane?":
        st.header("Czy nowsze seriale są lepiej oceniane?")

        df_age = compare_age_vs_rating(shows)

        st.markdown(
            "Poniższa tabela i wykres pokazują, jak zmieniała się średnia ocena seriali "
            "w zależności od roku ich premiery."
        )

        st.dataframe(
            df_age,
            hide_index=True,
            width="stretch"
        )

        fig = plot_scatter(
            df_age,
            "Zależność między rokiem premiery a średnią oceną",
            "Rok premiery",
            "Średnia ocena"
        )
        st.pyplot(fig)

    # najczęściej występujące kombinacje gatunków
    elif analysis_type == "Najczęściej występujące kombinacje gatunków":
        st.header("Najczęściej występujące kombinacje gatunków")

        df_combo = genre_combinations(shows)

        st.markdown(
            "Zestawienie przedstawia kombinacje gatunków, które najczęściej "
            "występują razem w serialach."
        )

        st.dataframe(
            df_combo.head(20),
            hide_index=True,
            width="stretch"
        )

        fig = plot_bar_top10(
            df_combo.head(10).values.tolist(),
            "Top 10 najczęstszych kombinacji gatunków",
            "Kombinacja gatunków",
            "Liczba seriali"
        )
        st.pyplot(fig)

    # trendy popularności gatunków w czasie
    elif analysis_type == "Trendy popularności gatunków w czasie":
        st.header("Trendy popularności gatunków w czasie")

        df_trends = genre_trends(shows)

        st.markdown(
            "Analiza pokazuje, jak zmieniała się liczba seriali poszczególnych "
            "gatunków na przestrzeni lat."
        )

        st.dataframe(
            df_trends.reset_index(),
            hide_index=True,
            width="stretch"
        )

        fig = plot_area(
            df_trends,
            "Zmiany popularności gatunków w czasie",
            "Rok",
            "Liczba seriali"
        )
        st.pyplot(fig)
