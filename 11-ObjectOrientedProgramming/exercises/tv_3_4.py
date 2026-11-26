###
# Klasa TV - etap 3.4 (lista kanałów)
#
class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []   # NOWY atrybut: lista nazw kanałów (na początku pusta)

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    # NOWA metoda: zapisuje w telewizorze listę kanałów (programowanie TV)
    def set_channels(self, channels_list):
        self.channels = channels_list

    # NOWA metoda: wypisuje ponumerowaną listę kanałów
    def show_channels(self):
        print('Channel list:')
        if len(self.channels) == 0:
            # pusta lista = telewizor nie jest zaprogramowany
            print('No channels available')
        else:
            number = 1
            for channel in self.channels:
                print(f'{number}. {channel}')
                number += 1

    def show_status(self):
        if self.is_on:
            print(f'TV is on, channel {self.channel_no}')
        else:
            print('TV is off')
