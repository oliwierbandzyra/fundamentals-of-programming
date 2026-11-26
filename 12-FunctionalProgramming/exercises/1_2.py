# Zadanie 1.2: Funkcja anonimowa (lambda) obliczająca średnią arytmetyczną dwóch liczb

# Pobieramy dwie liczby całkowite od użytkownika z klawiatury.
# int() zamienia wpisany tekst na liczbę całkowitą.
n1 = int(input("Podaj pierwszą liczbę całkowitą: "))
n2 = int(input("Podaj drugą liczbę całkowitą: "))

# Definiujemy funkcję anonimową (lambda) i przypisujemy ją do zmiennej 'mean'.
# Składnia: lambda argumenty : wyrażenie_zwracane
# Nie używamy tu 'def' ani 'return' – lambda automatycznie zwraca wynik działania po dwukropku.
mean = lambda x, y: (x + y) / 2

# Wywołujemy naszą funkcję lambda dokładnie tak samo jak zwykłą funkcję.
result = mean(n1, n2)

# Wypisujemy wynik na ekranie za pomocą f-stringa.
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
