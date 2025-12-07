import streamlit as st
from tvmaze import fetch_response, load_data, filter_missing_ratings, extract_rating, explode_genres
from analysis import group_by_genre, avg_rating_in_genre, count_shows_by_year, sort_desc
from plots import plot_bar_top10, plot_line
from collections import defaultdict
import pandas as pd

st.set_page_config(page_title="TVmaze - Analiza seriali", layout="wide")
st.title("Analiza seriali z TVmaze API")
st.markdown("Aplikacja do analizy seriali")

@st.cache_data
def get_shows():
    url = "https://api.tvmaze.com/shows"
    response = fetch_response(url)
    shows = load_data(response)
    return shows

shows = get_shows()

analysis_type = st.sidebar.selectbox(
    "Wybierz analizę",
    ["Top seriali wg oceny",
     "Top gatunków wg oceny",
     "Liczba premier wg roku",
     "Ilość seriali w każdym języku"]
)

def format_table(data):
    df = pd.DataFrame(data, columns=["Nazwa", "Średnia ocena"])
    df["Średnia ocena"] = df["Średnia ocena"].apply(lambda x: round(x,1))
    return df

# top seriali wg oceny
if analysis_type == "Top seriali wg oceny":
    st.header("Top seriali wg oceny")
    shows_filtered = filter_missing_ratings(shows)
    shows_sorted = sorted(shows_filtered, key=lambda x: extract_rating(x), reverse=True)

    # slider
    top_n = st.slider(
        "Wybierz ilość wyświetlanych seriali w tabeli",
        min_value=5,
        max_value=len(shows_filtered),
        value=10,
        step=1
    )

    top_shows_table = [(s['name'], extract_rating(s)) for s in shows_sorted[:top_n]]
    df = format_table(top_shows_table)
    df.index = range(1, len(df)+1)
    
    col1, col2 = st.columns([1,2])
    with col1:
        st.table(df)
    
    top_shows_plot = [(s['name'], round(extract_rating(s),1)) for s in shows_sorted[:10]]
    with col2:
        fig = plot_bar_top10(top_shows_plot, title="Top 10 seriali wg oceny", xlabel="Serial", ylabel="Średnia ocena", color='darkorange', fontsize=12)
        st.pyplot(fig)

# średnia ocena wg gatunku
elif analysis_type == "Top gatunków wg oceny":
    st.header("Top gatunków wg oceny")
    shows_filtered = filter_missing_ratings(shows)
    exploded = explode_genres(shows_filtered)
    grouped = group_by_genre(exploded)
    result = sort_desc(avg_rating_in_genre(grouped))
    
    # slider dla tabeli
    top_n = st.slider(
        "Wybierz ilość wyświetlanych gatunków w tabeli",
        min_value=5,
        max_value=len(result),
        value=10,
        step=1
    )
    
    df = pd.DataFrame(result[:top_n], columns=["Gatunek", "Średnia ocena"])
    df["Średnia ocena"] = df["Średnia ocena"].apply(lambda x: round(x,1))
    df.index = range(1, len(df)+1)
    
    col1, col2 = st.columns([1,2])
    with col1:
        st.table(df)
    
    top_plot = [(g, round(avg,1)) for g, avg in result[:10]]
    with col2:
        fig = plot_bar_top10(top_plot, title="Top 10 gatunków wg średniej oceny", xlabel="Gatunek", ylabel="Średnia ocena", color='seagreen', fontsize=12)
        st.pyplot(fig)


# liczba premier wg roku
elif analysis_type == "Liczba premier wg roku":
    st.header("Liczba premier wg roku")
    result = count_shows_by_year(shows)
    df = pd.DataFrame(result, columns=["Rok", "Liczba"])
    
    col1, col2 = st.columns([1,2])
    with col1:
        st.table(df[-20:])
    with col2:
        fig = plot_line(result, title="Liczba premier w czasie", xlabel="Rok", ylabel="Liczba seriali", color='orange', fontsize=12)
        st.pyplot(fig)

# ilość seriali wg języka
elif analysis_type == "Ilość seriali w każdym języku":
    st.header("Ilość seriali wg języka")
    language_count = defaultdict(int)
    for show in shows:
        lang = show.get("language") or "Unknown"
        language_count[lang] += 1
    
    lang_list = sort_desc(list(language_count.items()))
    df = pd.DataFrame(lang_list[:10], columns=["Język", "Liczba"])
    
    col1, col2 = st.columns([1,2])
    with col1:
        st.table(df)
    with col2:
        fig = plot_bar_top10(lang_list[:10], title="Top 10 języków wg liczby seriali", xlabel="Język", ylabel="Liczba seriali", color='purple', fontsize=12)
        st.pyplot(fig)


