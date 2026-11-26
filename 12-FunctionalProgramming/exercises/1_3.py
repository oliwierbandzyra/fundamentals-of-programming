# Zadanie 1.3: Przeliczanie prędkości z m/s na km/h za pomocą zwykłej funkcji

# Definiujemy zwykłą funkcję 'ms_to_kmh', która przyjmuje prędkość w metrach na sekundę (ms).
def ms_to_kmh(ms):
    # Aby zamienić m/s na km/h, mnożymy wartość przez 3.6 (bo 1 km = 1000 m, a 1 godzina = 3600 s; 3600/1000 = 3.6).
    # Zwracamy obliczony wynik.
    return ms * 3.6

# Testujemy funkcję na przykładowych wartościach z zadania (10 m/s oraz 35 m/s).
speed1 = 10
speed2 = 35

# Wywołujemy funkcję i zapisujemy wyniki. Używamy int(), jeśli chcemy wyświetlić bez części dziesiętnej (lub zostawiamy wynik zmiennoprzecinkowy).
# W przykładzie wynik to "36" i "126", więc rzutujemy na int (lub formatujemy :g), aby nie było ".0".
print(f"{speed1} m/s = {ms_to_kmh(speed1):g} km/h")
print(f"{speed2} m/s = {ms_to_kmh(speed2):g} km/h")
