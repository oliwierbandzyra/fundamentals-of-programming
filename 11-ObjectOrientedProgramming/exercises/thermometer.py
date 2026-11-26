###
# Moduł z klasą Thermometer (termometr medyczny)
# (klasa jest w osobnym pliku, używa go program 4_5.py)
#
import random # do losowania temperatury

class Thermometer:
    def __init__(self):
        self.is_on = False        # termometr na początku jest wyłączony
        self.temperature = None   # None oznacza "jeszcze nie było pomiaru"

    def turn_on(self):
        self.is_on = True
        print('The thermometer is on.')

    def turn_off(self):
        self.is_on = False
        print('The thermometer is off.')

    # pomiar: losujemy temperaturę z zakresu 34.0 - 42.0
    def measure(self):
        if self.is_on:
            # uniform losuje liczbę rzeczywistą, round(..., 1) zaokrągla do 0.1
            self.temperature = round(random.uniform(34.0, 42.0), 1)
        else:
            print('Turn the thermometer on first.')

    # wyświetla zmierzoną temperaturę
    def display(self):
        if self.temperature is None:
            print('There is no measurement yet.')
        else:
            text = f'Temperature: {self.temperature}C'
            # od 37 stopni dodajemy informację o gorączce
            if self.temperature >= 37:
                text = text + ' (fever)'
            print(text)
            # od 41 stopni dodatkowy alarm
            if self.temperature >= 41.0:
                print('CRITICAL TEMPERATURE!!')
