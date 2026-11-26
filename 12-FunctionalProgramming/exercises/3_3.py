# Zadanie 3.3: Obliczanie łącznej wartości towarów w magazynie przy użyciu map(), sum() i lambda

# Lista produktów w magazynie. Każdy element to krotka (para liczb): (ilość_sztuk, cena_jednostkowa).
stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

# Używamy map(), aby dla każdego produktu (item) policzyć jego całkowitą wartość: ilość * cena.
# item[0] to pierwszy element pary (ilość sztuk), a item[1] to drugi element pary (cena za sztukę).
# Funkcja sum() dodaje do siebie wszystkie wyniki obliczone przez map().
total_value = sum(map(lambda item: item[0] * item[1], stock))

# Wyświetlamy stan magazynu oraz całkowitą wartość produktów (zaokrągloną do 2 miejsc po przecinku).
print(f"Products in stock: {stock}")
print(f"Total value: {total_value:.2f}")
