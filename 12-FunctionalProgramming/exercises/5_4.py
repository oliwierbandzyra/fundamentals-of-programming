# Zadanie 5.4 (w pliku .md jako 6.4): Obliczanie trzeciej potęgi (sześcianu) liczb od 1 do 20

# range(1, 21) generuje liczby całkowite od 1 do 20 włącznie (21 nie jest już brane pod uwagę).
# list() zamienia ten zakres na zwykłą listę.
numbers = list(range(1, 21))

# Używamy map(), aby podnieść każdą liczbę 'x' do trzeciej potęgi.
# Operator '**' w Pythonie oznacza potęgowanie (czyli x ** 3 to x do potęgi 3).
third_powers = list(map(lambda x: x ** 3, numbers))

# Wyświetlamy wynikową listę sześcianów liczb.
print(third_powers)
