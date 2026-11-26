###
# Program używający termometru z modułu thermometer.py
# (temperatura jest losowa, więc przy każdym uruchomieniu wynik jest inny)
#
import thermometer

def main():
    # 1. Tworzymy termometr
    t = thermometer.Thermometer()
    # 2. Włączamy go
    t.turn_on()
    # 3. Mierzymy temperaturę
    t.measure()
    # 4. Wyświetlamy zmierzoną temperaturę
    t.display()
    # 5. Wyłączamy termometr
    t.turn_off()

if __name__ == "__main__":
    main()
