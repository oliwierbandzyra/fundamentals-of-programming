# Zadanie 5.5 (w pliku .md jako 6.5): Wyświetlanie liczb od 1 do 20 podzielnych przez 2 i 3 jednocześnie

# Tworzymy listę liczb od 1 do 20.
numbers = list(range(1, 21))

# Używamy filter(), aby zostawić tylko te liczby 'x', które dzielą się bez reszty przez 2 ORAZ przez 3.
# Operator 'and' wymaga, aby oba warunki po jego obu stronach były prawdziwe jednocześnie.
divisible = list(filter(lambda x: x % 2 == 0 and x % 3 == 0, numbers))

# Wyświetlamy liczby spełniające warunek (będą to wielokrotności 6, czyli 6, 12, 18).
print(divisible)
