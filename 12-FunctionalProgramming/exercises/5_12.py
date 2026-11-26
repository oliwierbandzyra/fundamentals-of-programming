# Zadanie 5.12 (w pliku .md jako 6.12): Kraje, które zdobyły co najmniej 10 medali na igrzyskach

# Lista słowników przechowująca dane medalowe dla każdego kraju.
medal_table = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

# Używamy filter(), aby zostawić kraje, których suma wszystkich medali (złote + srebrne + brązowe) wynosi co najmniej 10 (>= 10).
top_countries = list(filter(lambda c: (c["gold"] + c["silver"] + c["bronze"]) >= 10, medal_table))

# Wyświetlamy nagłówek oraz dane każdego kraju spełniającego warunek.
print("COUNTRIES WITH AT LEAST 10 MEDALS")
for c in top_countries:
    print(f"{c['country']}: {c['gold']},{c['silver']},{c['bronze']}")
