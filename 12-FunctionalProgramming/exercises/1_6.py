# Zadanie 1.6: Obliczanie średniej prędkości pojazdu za pomocą funkcji anonimowej (lambda)

# Definiujemy funkcję lambda 'avg_speed' przyjmującą 3 argumenty: distance, hours, minutes.
# W jednej linijce obliczamy całkowity czas w godzinach (hours + minutes / 60) i dzielimy przez niego dystans.
avg_speed = lambda distance, hours, minutes: distance / (hours + minutes / 60)

# Pobieramy odpowiednie dane od użytkownika z klawiatury.
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

# Wywołujemy funkcję lambda i zapisujemy wynik w zmiennej 'speed'.
speed = avg_speed(distance, hours, minutes)

# Wypisujemy wynik z dokładnością do 1 miejsca po przecinku (:.1f).
print(f"Average speed: {speed:.1f} km/h")
