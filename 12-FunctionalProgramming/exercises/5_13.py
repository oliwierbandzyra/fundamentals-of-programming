# Zadanie 5.13 (w pliku .md jako 6.13): Wykres słupkowy łącznej liczby medali dla każdego kraju

# Importujemy bibliotekę do tworzenia wykresów.
import matplotlib.pyplot as plt

# Dane medalowe poszczególnych krajów.
medal_table = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

# Zgodnie ze wskazówką używamy map() do stworzenia dwóch tablic (list) danych do wykresu:
# 1. Lista nazw krajów.
countries = list(map(lambda c: c["country"], medal_table))
# 2. Lista łącznej liczby medali (suma złotych, srebrnych i brązowych) dla każdego kraju.
total_medals = list(map(lambda c: c["gold"] + c["silver"] + c["bronze"], medal_table))

# Rysujemy wykres słupkowy (bar chart).
plt.bar(countries, total_medals, color='gold', edgecolor='black')

# Dodajemy tytuł oraz podpisy osi X i Y.
plt.title("Total number of medals won by each country")
plt.xlabel("Country")
plt.ylabel("Total Medals")

# Wyświetlamy wykres.
plt.show()
