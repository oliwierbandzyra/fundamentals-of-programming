###
# Klasa TV - etap 3.2 (numer kanału w statusie)
#
class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1   # NOWY atrybut: numer kanału, na początku kanał 1

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def show_status(self):
        if self.is_on:
            # numer kanału pokazujemy TYLKO wtedy, gdy telewizor jest włączony
            print(f'TV is on, channel {self.channel_no}')
        else:
            print('TV is off')
