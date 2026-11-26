###
# Klasa TV - etap 3.6 (końcowa wersja z regulacją głośności)
# (to jest pełna klasa TV z wszystkimi funkcjami)
#
class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []
        self.volume = 0   # NOWY atrybut: głośność 0-10, na początku 0

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        self.channels = channels_list

    # NOWA metoda: zwiększa głośność o 1, ale nie powyżej 10
    def volume_up(self):
        if self.volume < 10:
            self.volume += 1

    # NOWA metoda: zmniejsza głośność o 1, ale nie poniżej 0
    def volume_down(self):
        if self.volume > 0:
            self.volume -= 1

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
            if 1 <= self.channel_no <= len(self.channels):
                name = self.channels[self.channel_no - 1]
                print(f'TV is on, channel {self.channel_no} ({name}), volume {self.volume}')
            else:
                print(f'TV is on, channel {self.channel_no}, volume {self.volume}')
        else:
            print('TV is off')
