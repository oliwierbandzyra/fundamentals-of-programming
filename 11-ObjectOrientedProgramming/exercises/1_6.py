###
# Klasa Phone - mój smartfon (stany = atrybuty, zachowania = metody)
#
# Stany (atrybuty): marka, model, poziom baterii, włączony/wyłączony, głośność
# Zachowania (metody): włącz, wyłącz, zadzwoń, naładuj
#
class Phone():
    def __init__(self, brand, model):
        self.brand = brand          # marka telefonu
        self.model = model          # model telefonu
        self.battery_level = 50     # poziom baterii w procentach
        self.is_on = False          # telefon na początku jest wyłączony
        self.volume = 5             # głośność

    # nazwy metod to czasowniki, bo opisują czynności
    def turn_on(self):
        self.is_on = True
        print('The phone is turned on.')

    def turn_off(self):
        self.is_on = False
        print('The phone is turned off.')

    def call(self, number):
        # zadzwonić można tylko włączonym telefonem
        if self.is_on:
            print(f'Calling {number}...')
            self.battery_level -= 5   # rozmowa zużywa baterię
        else:
            print('Turn the phone on first.')

    def charge(self, percent):
        self.battery_level += percent
        # bateria nie może mieć więcej niż 100%
        if self.battery_level > 100:
            self.battery_level = 100
        print('The phone has been charged.')

    # wypisuje wszystkie właściwości (stany) obiektu
    def display_properties(self):
        print(f'Brand: {self.brand}')
        print(f'Model: {self.model}')
        print(f'Battery level: {self.battery_level}%')
        print(f'Volume: {self.volume}')
        print(f'Is on: {self.is_on}')


def main():
    # tworzymy obiekt smartfona
    my_phone = Phone('Samsung', 'Galaxy S23')
    my_phone.display_properties()
    print()

    # wywołujemy metody obiektu
    my_phone.call('555-1234')    # telefon wyłączony - nie zadzwoni
    my_phone.turn_on()
    my_phone.call('555-1234')    # teraz już zadzwoni, bateria spadnie o 5%
    my_phone.charge(30)
    my_phone.turn_off()
    print()

    my_phone.display_properties()

if __name__ == "__main__":
    main()
