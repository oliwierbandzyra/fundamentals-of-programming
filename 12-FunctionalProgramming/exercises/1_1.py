# Zadanie 1.1: Zwykła funkcja obliczająca średnią arytmetyczną dwóch liczb

# Definiujemy funkcję o nazwie 'mean', która przyjmuje dwa argumenty (x oraz y).
# Słowo kluczowe 'def' oznacza początek definicji zwykłej funkcji w Pythonie.
def mean(x, y):
    # Dodajemy obie liczby i dzielimy wynik przez 2, aby uzyskać średnią arytmetyczną.
    # Słowo kluczowe 'return' zwraca obliczony wynik z powrotem do miejsca, w którym funkcja została wywołana.
    return (x + y) / 2

# Pobieramy pierwszą liczbę od użytkownika z klawiatury za pomocą funkcji input().
# Ponieważ input() zawsze zwraca tekst (napis), używamy int(), aby zamienić ten tekst na liczbę całkowitą.
n1 = int(input("Podaj pierwszą liczbę całkowitą: "))

# Pobieramy drugą liczbę od użytkownika i od razu zamieniamy ją na liczbę całkowitą (int).
n2 = int(input("Podaj drugą liczbę całkowitą: "))

# Wywołujemy naszą funkcję 'mean', przekazując jej pobrane liczby n1 i n2.
# Wynik zapisujemy w zmiennej 'result'.
result = mean(n1, n2)

# Wyświetlamy wynik na ekranie.
# Litera 'f' przed cudzysłowem (tzw. f-string) pozwala wstawiać wartości zmiennych bezpośrednio w nawiasach klamrowych {}.
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
