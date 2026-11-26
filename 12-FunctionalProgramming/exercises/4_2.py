# Zadanie 4.2: Wykrywanie przekroczeń prędkości za pomocą filter() i lambda

# Lista zarejestrowanych prędkości pojazdów w km/h.
speeds = [48, 47, 54, 50, 42, 68, 39, 46]

# Używamy filter(), aby zostawić tylko te prędkości 's', które są większe niż 50 km/h (s > 50).
# Zwrócony wynik zamieniamy na listę za pomocą list().
too_high = list(filter(lambda s: s > 50, speeds))

# Wypisujemy wszystkie zarejestrowane prędkości oraz te, które przekroczyły limit.
# ', '.join(...) lub map(str, ...) zamienia liczby na napisy i łączy je przecinkami, aby wyglądało jak w przykładzie.
print("Recorded values:", ",".join(map(str, speeds)))
print("Speed too high:", ",".join(map(str, too_high)))
