# Zadanie 5.14 (w pliku .md jako 6.14): Obliczanie procentu nieprawidłowo napełnionych butelek

# Lista zmierzonych objętości płynu w 10 kolejnych butelkach (w mililitrach).
bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

# Parametry nominalne i dopuszczalna tolerancja (2%).
capacity = 500
tolerance = 0.02

# Definiujemy funkcję wyższego rzędu 'is_incorrect', która przyjmuje pojemność i tolerancję,
# a zwraca funkcję lambda sprawdzającą, czy konkretna butelka 'vol' przekracza dopuszczalny błąd.
def is_incorrect(cap, tol):
    # Obliczamy maksymalne dopuszczalne odchylenie w mililitrach (500 * 0.02 = 10 ml).
    # Czyli poprawne butelki muszą mieć od 490 ml do 510 ml.
    margin = cap * tol
    # Funkcja abs() zwraca wartość bezwzględną (odległość od 500 ml niezależnie czy na plus, czy na minus).
    # Jeśli różnica od 500 ml jest większa niż 10 ml, butelka jest napełniona nieprawidłowo (True).
    return lambda vol: abs(vol - cap) > margin

# Używamy filter() z naszą funkcją wyższego rzędu, aby wyłapać wszystkie wadliwe butelki.
incorrect_bottles = list(filter(is_incorrect(capacity, tolerance), bottles))

# Obliczamy procent wadliwych butelek: (liczba_wadliwych / liczba_wszystkich) * 100.
incorrect_percentage = (len(incorrect_bottles) / len(bottles)) * 100

# Wyświetlamy podsumowanie zgodnie ze wzorem z zadania.
print(f"Bottle capacity:    {capacity}ml")
print(f"Filling tolerance:  {int(tolerance * 100)}%")
print(f"Filled bottles:     {','.join(map(str, bottles))}")
print(f"Incorrectly filled: {incorrect_percentage:g}%")
