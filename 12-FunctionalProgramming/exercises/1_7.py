# Zadanie 1.7: Sprawdzanie czy liczba jest parzysta przy użyciu funkcji lambda

# Definiujemy funkcję anonimową 'is_even', która przyjmuje jedną liczbę 'number'.
# Operator '%' (modulo) zwraca resztę z dzielenia.
# Jeśli reszta z dzielenia liczby przez 2 wynosi 0 (number % 2 == 0), wyrażenie zwraca True (Prawda), w przeciwnym razie False (Fałsz).
is_even = lambda number: number % 2 == 0

# Pobieramy liczbę całkowitą od użytkownika, aby przetestować naszą funkcję.
num = int(input("Podaj liczbę całkowitą do sprawdzenia: "))

# Wywołujemy funkcję i wyświetlamy wynik (True jeśli parzysta, False jeśli nieparzysta).
print(f"Czy liczba {num} jest parzysta? {is_even(num)}")
