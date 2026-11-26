# Zadanie 1.4: Przeliczanie prędkości z m/s na km/h za pomocą funkcji anonimowej (lambda)

# Tworzymy funkcję anonimową (lambda), która bierze jeden argument 'ms' i zwraca 'ms * 3.6'.
# Zapisujemy ją pod nazwą 'ms_to_kmh', żeby móc ją później wywołać.
ms_to_kmh = lambda ms: ms * 3.6

# Przykładowe wartości prędkości w m/s do przeliczenia.
speed1 = 10
speed2 = 35

# Wywołujemy funkcję lambda dla obu wartości i wypisujemy wynik.
# ':g' w nawiasach klamrowych sprawia, że Python ładnie formatuje liczbę (np. 36.0 wyświetla jako 36).
print(f"{speed1} m/s = {ms_to_kmh(speed1):g} km/h")
print(f"{speed2} m/s = {ms_to_kmh(speed2):g} km/h")
