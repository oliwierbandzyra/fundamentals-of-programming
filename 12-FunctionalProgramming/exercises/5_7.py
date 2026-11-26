# Zadanie 5.7 (w pliku .md jako 6.7): Obliczanie punktów skoczków narciarskich (odrzucamy skrajne noty)

# Lista ocen dla 4 zawodników. Każdy zawodnik ma 5 ocen od sędziów.
scores = [
    (17, 15, 16, 17, 15),
    (16, 18, 19, 17, 19),
    (19, 15, 15, 19, 18),
    (18, 17, 19, 15, 16)
]

# Dla każdego zawodnika 's' liczymy sumę wszystkich 5 ocen: sum(s),
# a następnie odejmujemy od niej najniższą ocenę: min(s) oraz najwyższą ocenę: max(s).
# W ten sposób zostaje dokładnie suma trzech środkowych ocen!
# map() wykonuje to obliczenie dla każdego zawodnika z listy.
total_points = list(map(lambda s: sum(s) - min(s) - max(s), scores))

# Wyświetlamy listę końcowych wyników punktowych wszystkich skoczków.
print(total_points)
