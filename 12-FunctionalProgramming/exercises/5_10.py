# Zadanie 5.10 (w pliku .md jako 6.10): Wykres słupkowy temperatur w miastach (z użyciem map i matplotlib)

# Importujemy bibliotekę matplotlib.pyplot do rysowania wykresów (standardowo skraca się ją jako 'plt').
import matplotlib.pyplot as plt

# Słownik z temperaturami dla poszczególnych miast.
temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# Zgodnie ze wskazówką w zadaniu używamy map(), aby stworzyć dwie osobne listy:
# 1. Lista nazw miast (kluczy słownika).
cities = list(map(lambda item: item[0], temperatures.items()))
# 2. Lista wartości temperatur (wartości słownika).
temps = list(map(lambda item: item[1], temperatures.items()))

# Tworzymy wykres słupkowy (bar chart), podając na oś X miasta, a na oś Y temperatury.
plt.bar(cities, temps, color='skyblue', edgecolor='black')

# Dodajemy tytuł wykresu oraz opisy osi X i Y.
plt.title("Temperatures recorded in cities")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")

# Dodajemy poziomą linię na wysokości 0 stopni, żeby lepiej było widać temperatury ujemne i dodatnie.
plt.axhline(0, color='gray', linewidth=0.8)

# Wyświetlamy gotowy wykres w nowym oknie.
plt.show()
