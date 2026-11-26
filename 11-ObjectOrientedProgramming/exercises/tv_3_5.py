###
# Klasa TV - etap 3.5 (nazwa kanału w statusie)
#
class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        self.channels = channels_list

    def show_channels(self):
        print('Channel list:')
        if len(self.channels) == 0:
            print('No channels available')
        else:
            number = 1
            for channel in self.channels:
                print(f'{number}. {channel}')
                number += 1

    def show_status(self):
        if self.is_on:
            # kanały numerujemy od 1, a indeksy listy od 0, więc nazwa kanału
            # o numerze n leży pod indeksem n - 1.
            # Sprawdzamy, czy numer mieści się w liście dostępnych kanałów.
            if 1 <= self.channel_no <= len(self.channels):
                name = self.channels[self.channel_no - 1]
                print(f'TV is on, channel {self.channel_no} ({name})')
            else:
                # numer poza listą - wypisujemy sam numer, bez nazwy
                print(f'TV is on, channel {self.channel_no}')
        else:
            print('TV is off')
