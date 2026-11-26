###
# Program główny (w kursie: tv_show.py) - używa klasy TV z pliku tv_3_1.py
#
import tv_3_1 # import modułu z klasą TV

def main():
    # 1. Tworzymy telewizor (obiekt klasy TV)
    tv = tv_3_1.TV()
    # 2. Pokazujemy status
    tv.show_status()
    # 3. Włączamy telewizor
    tv.turn_on()
    # 4. Pokazujemy status
    tv.show_status()
    # 5. Wyłączamy telewizor
    tv.turn_off()
    # 6. Pokazujemy status
    tv.show_status()

if __name__ == "__main__":
    main()
