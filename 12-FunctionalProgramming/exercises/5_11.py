# Zadanie 5.11 (w pliku .md jako 6.11): Filtrowanie studentów z wynikiem między 50 a 70 punktów

# Lista słowników, gdzie każdy słownik reprezentuje jednego studenta (jego imię i wynik).
test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}
]

# Używamy filter(), aby wybrać tylko tych studentów 'student', których wynik mieści się w przedziale od 50 do 70.
# Zapis '50 <= student["result"] <= 70' w Pythonie oznacza: wynik większy lub równy 50 ORAZ mniejszy lub równy 70.
selected_students = list(filter(lambda student: 50 <= student["result"] <= 70, test_results))

# Wypisujemy imiona i wyniki przefiltrowanych studentów.
for s in selected_students:
    print(f"{s['name']}: {s['result']} pts")
