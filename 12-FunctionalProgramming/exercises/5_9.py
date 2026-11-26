# Zadanie 5.9 (w pliku .md jako 6.9): Wyświetlanie miast z dodatnią temperaturą

# Słownik (dict) przechowujący pary: "Nazwa miasta": temperatura.
temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# temperatures.keys() daje nam dostęp do samych nazw miast (kluczy słownika).
# Funkcja filter() sprawdza każde miasto 'city': pobiera jego temperaturę ze słownika za pomocą temperatures[city]
# i sprawdza, czy jest większa od zera (> 0).
positive_cities = list(filter(lambda city: temperatures[city] > 0, temperatures.keys()))

# Łączymy nazwy miast spacją (" ".join(...)) i wyświetlamy wynik.
print("Cities with positive temperatures:", " ".join(positive_cities))
