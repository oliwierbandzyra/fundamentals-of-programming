# Zadanie 4.3: Obliczanie średniej ocen z wykluczeniem ocen niedostatecznych (2.0)

# Lista wszystkich ocen uzyskanych przez studentów.
grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

# Używamy filter(), aby odrzucić oceny równe 2.0.
# Warunek 'g != 2.0' oznacza "ocena różna od 2.0" (czyli zostają tylko oceny pozytywne).
valid_grades = list(filter(lambda g: g != 2.0, grades))

# Obliczamy średnią arytmetyczną pozostałych ocen: suma wszystkich pozytywnych ocen podzielona przez ich liczbę.
# sum() sumuje elementy listy, a len() sprawdza ile ich jest.
mean_grade = sum(valid_grades) / len(valid_grades)

# Wyświetlamy średnią z dokładnością do 2 miejsc po przecinku (:.2f).
print(f"Arithmetic mean for grades <> 2.0 is {mean_grade:.2f}")
