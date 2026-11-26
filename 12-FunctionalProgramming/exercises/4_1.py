# Zadanie 4.1: Filtrowanie pracowników, których nazwisko zaczyna się na literę 'J'

# Lista pracowników zapisana jako napisy "NAZWISKO Imię".
employees = [
    "SMITH Lucy", "JONES Janet", "LEE Jerry",
    "JACKSON Peter", "JOHNSON Rick",
    "LEWIS Terry", "CLARKE Robin"
]

# Funkcja filter() sprawdza każdy element z listy 'employees' za pomocą funkcji lambda.
# Jeśli lambda zwróci True, pracownik zostaje w wynikowej liście. Jeśli False – jest odrzucany.
# e[0] sprawdza pierwszą literę napisu (czyli pierwszą literę nazwiska).
emp_J = list(filter(lambda e: e[0] == "J", employees))

# Wypisujemy każdego przefiltrowanego pracownika w nowej linii.
for emp in emp_J:
    print(emp)
