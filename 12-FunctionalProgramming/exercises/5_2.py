# Zadanie 5.2: Sumowanie wyłącznie liczb parzystych z listy przy użyciu filter(), reduce() i lambda

# Importujemy funkcję reduce z wbudowanego modułu functools (w Pythonie 3 reduce nie jest dostępne bez importu).
from functools import reduce

# Lista liczb wejściowych.
numbers = [2, 4, 6, 3, 7, 5]

# Krok 1: Filtrowanie – wybieramy z listy tylko liczby parzyste (reszta z dzielenia przez 2 wynosi 0).
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

# Krok 2: Redukowanie – reduce() bierze pierwsze dwie liczby parzyste, dodaje je (x + y),
# potem do wyniku dodaje kolejną liczbę parzystą itd., aż zredukuje całą listę do jednej sumy.
sum_even = reduce(lambda x, y: x + y, even_numbers)

# Wyświetlamy przefiltrowane liczby parzyste oraz ich sumę.
print(f"Liczby parzyste: {even_numbers}")
print(f"Suma liczb parzystych: {sum_even}")
