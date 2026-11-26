# Zadanie 5.8 (w pliku .md jako 6.8): Filtrowanie wyników testu przy użyciu funkcji wyższego rzędu

# Lista punktów uzyskanych przez studentów.
results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

# Definiujemy funkcję wyższego rzędu 'min_pts'.
# Jest to funkcja wyższego rzędu, ponieważ zamiast zwykłej liczby zwraca inną funkcję (funkcję lambda)!
# Zapamiętuje ona podany 'limit' i tworzy funkcję sprawdzającą, czy punkty (pts) są >= limit.
def min_pts(limit):
    return lambda pts: pts >= limit

# Używamy filter() wraz z naszą funkcją min_pts dla trzech różnych progów zdawalności: 70, 40 oraz 30 punktów.
pass_70 = list(filter(min_pts(70), results))
pass_40 = list(filter(min_pts(40), results))
pass_30 = list(filter(min_pts(30), results))

# Wyświetlamy wyniki dla każdego progu punktowego.
print(f"Min 70 pts: {pass_70}")
print(f"Min 40 pts: {pass_40}")
print(f"Min 30 pts: {pass_30}")
