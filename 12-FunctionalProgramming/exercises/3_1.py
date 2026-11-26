# Zadanie 3.1: Przeliczanie transakcji z Euro na Złotówki (PLN) przy użyciu map() i lambda

# Lista płatności kartą w walucie Euro.
transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# Funkcja map() bierze każdy element z listy 'transactions_in_eur' po kolei i przepuszcza go przez funkcję lambda.
# Lambda mnoży każdą kwotę 'x' przez kurs 4.5.
# Funkcja list() zamienia obiekt zwrócony przez map() z powrotem na zwykłą listę w Pythonie.
transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))

# Wypisujemy przeliczone kwoty jedna pod drugą za pomocą pętli for.
# :.2f formatuje liczbę tak, aby zawsze pokazywała 2 miejsca po przecinku (jak to w pieniądzach).
for amount in transactions_in_pln:
    print(f"{amount:.2f}")
