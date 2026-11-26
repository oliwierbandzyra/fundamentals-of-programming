# Zadanie 5.6 (w pliku .md jako 6.6): Formatowanie listy pracowników (NAZWISKO z wielkich liter, Imię)

# Lista krotek zawierających (Nazwisko, Imię) każdego pracownika.
employees = [
    ("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
    ("Jackson", "Peter"), ("Johnson", "Rick"),
    ("Lewis", "Terry"), ("Clarke", "Robin")
]

# Używamy map(), aby przekształcić każdą parę (krotkę) 'emp' na odpowiednio sformatowany napis.
# emp[0] to nazwisko – używamy metody .upper(), aby zamienić wszystkie jego litery na WIELKIE.
# emp[1] to imię – zostawiamy je bez zmian.
# Łączymy je przecinkiem i spacją za pomocą f-stringa.
formatted_employees = list(map(lambda emp: f"{emp[0].upper()}, {emp[1]}", employees))

# Wypisujemy każdego pracownika w osobnej linii.
for person in formatted_employees:
    print(person)
