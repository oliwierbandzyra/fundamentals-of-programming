###
# Klasa TV - etap 3.1 (włączanie i wyłączanie)
# (w kursie ta klasa leży w pliku tv.py; tutaj każdy etap ma osobny plik)
#
class TV:
    def __init__(self):
        self.is_on = False   # atrybut logiczny: czy telewizor jest włączony (na początku nie)

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    # wypisuje, czy telewizor jest włączony
    def show_status(self):
        if self.is_on:
            print('TV is on')
        else:
            print('TV is off')
