# Zadanie 1.8: Zwracanie inicjałów (pierwszych liter imienia i nazwiska) za pomocą funkcji lambda

# Definiujemy funkcję anonimową 'initials', przyjmującą imię (name) oraz nazwisko (surname).
# Indeks [0] pobiera pierwszy znak z napisu (w programowaniu liczymy od zera!).
# Metoda .upper() zamienia pobraną literę na wielką (dużą), na wypadek gdyby ktoś wpisał z małej.
# Znak '+' łączy (skleja) oba napisy w jeden ciąg.
initials = lambda name, surname: name[0].upper() + surname[0].upper()

# Testujemy działanie funkcji na przykładowych danych oraz danych z klawiatury.
first_name = input("Podaj imię: ")
last_name = input("Podaj nazwisko: ")

# Wywołujemy funkcję lambda i wyświetlamy inicjały.
print(f"Inicjały: {initials(first_name, last_name)}")
