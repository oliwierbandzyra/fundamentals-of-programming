###
# Program używający listy kanałów w telewizorze
#
import tv_3_4

def main():
    tv = tv_3_4.TV()                 # 1. tworzymy telewizor
    tv.show_status()                 # 2. status
    tv.turn_on()                     # 3. włączamy
    tv.show_status()                 # 4. status
    tv.show_channels()               # 5. lista kanałów (jeszcze pusta)
    # 6. programujemy kanały
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox', 'Discovery'])
    tv.show_channels()               # 7. lista kanałów
    tv.show_status()                 # 8. status
    tv.turn_off()                    # 9. wyłączamy

if __name__ == "__main__":
    main()
