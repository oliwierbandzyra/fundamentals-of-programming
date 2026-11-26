# Zadanie 1.5: Obliczanie średniej prędkości pojazdu za pomocą zwykłej funkcji

# Definiujemy zwykłą funkcję 'avg_speed', przyjmującą dystans (w km), liczbę godzin oraz liczbę minut.
def avg_speed(distance, hours, minutes):
    # Najpierw przeliczamy cały czas podróży na godziny.
    # Minuty dzielimy przez 60, aby zamienić je na ułamek godziny, i dodajemy do pełnych godzin.
    total_hours = hours + (minutes / 60)
    # Średnia prędkość to dystans podzielony przez całkowity czas w godzinach (v = s / t).
    return distance / total_hours

# Pobieramy dane od użytkownika z klawiatury.
# float() pozwala wpisać dystans z ułamkiem (np. 70.5 km), a int() pobiera pełne godziny i minuty.
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

# Obliczamy średnią prędkość wywołując naszą funkcję.
speed = avg_speed(distance, hours, minutes)

# Wyświetlamy wynik zaokrąglony do jednego miejsca po przecinku (oznacza to zapis :.1f).
print(f"Average speed: {speed:.1f} km/h")
