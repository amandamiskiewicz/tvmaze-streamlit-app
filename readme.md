# TVmaze Streamlit App

Aplikacja do analizy seriali z TVmaze API w Pythonie i Streamlit. Projekt umożliwia zarówno **analizę podstawową**, jak i **zaawansowaną analizę danych**.

## Spis treści

- [Opis projektu](#opis-projektu)
- [Funkcjonalności](#funkcjonalności)
  - [Analiza podstawowa](#analiza-podstawowa)
  - [Analiza zaawansowana](#analiza-zaawansowana)


## Opis projektu

Celem projektu jest analiza danych o serialach pobranych z API TVmaze.  
Dane są przetwarzane w Pythonie, a wyniki prezentowane w aplikacji Streamlit w formie tabel i wykresów.

Projekt spełnia wymagania:

- Pobieranie danych i przekształcanie
- Programowanie funkcyjne (funkcje, dekoratory)
- Streamlit i podział projektu na moduły
- Analiza podstawowa i wizualizacja danych
- Dokumentacja projektu

Dla wyższej oceny dodano **zaawansowaną analizę danych**.

## Funkcjonalności

### Analiza podstawowa

Aplikacja umożliwia wykonanie prostych analiz seriali z TVmaze API, w tym:

- **Ranking seriali wg oceny**  
  Wyświetla top seriali według średniej oceny użytkowników. Pokazuje tabelę z nazwami seriali i średnimi ocenami oraz wykres słupkowy Top 10.

- **Ranking gatunków wg średniej oceny**  
  Analizuje średnią ocenę w podziale na gatunki. Prezentuje tabelę oraz wykres Top 10 gatunków wg średniej oceny.

- **Liczba premier wg roku**  
  Pokazuje liczbę premier seriali w kolejnych latach. Wyniki prezentowane są w tabeli i na wykresie liniowym.

- **Ilość seriali wg języka**  
  Wyświetla liczbę seriali w podziale na język. 

### Analiza zaawansowana

Analizy zaawansowane umożliwiają głębsze wnioski i obserwacje:

- **Czy nowsze seriale są lepiej oceniane?**  
  Analiza zależności pomiędzy rokiem premiery a średnią oceną. Wyniki prezentowane są w tabeli rankingowej oraz na wykresie punktowym.

- **Najczęściej występujące kombinacje gatunków**  
  Analiza pokazuje, które kombinacje gatunków pojawiają się najczęściej. Wyniki w tabeli rankingowej i wykres Top 10 kombinacji.

- **Trendy popularności gatunków w czasie**  
  Analiza zmian popularności poszczególnych gatunków w czasie. Dane prezentowane w tabeli oraz w wykresie typu area chart.

