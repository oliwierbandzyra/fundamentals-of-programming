# Zadanie 3.2: Obliczanie liczby liter w każdym słowie zdania przy użyciu map() i lambda

# Zdanie wejściowe zapisane w zmiennej tekstowej.
sentence = "I completely agree with you"

# Metoda sentence.split() dzieli zdanie wszędzie tam, gdzie jest spacja, tworząc listę słów:
# ['I', 'completely', 'agree', 'with', 'you']
# Następnie map() bierze każde słowo 'word' z tej listy i stosuje na nim funkcję lambda: len(word).
# Funkcja len() liczy długość (liczbę znaków) danego słowa.
# Na końcu list() zbiera wszystkie policzone długości w nową listę.
result = list(map(lambda word: len(word), sentence.split()))

# Wyświetlamy oryginalny tekst oraz listę z liczbą liter w każdym słowie.
print(f"Text: {sentence}")
print(f"No. of letters in words: {result}")
