###
# Klasa Statistics - statystyki dla dowolnego zbioru liczb
#
class Statistics:
    def __init__(self):
        self.numbers = []   # lista, w której przechowujemy liczby

    # dodaje kolejną liczbę do zbioru
    def add_number(self, number):
        self.numbers.append(number)

    # wypisuje wszystkie liczby oddzielone spacją
    def show_numbers(self):
        for number in self.numbers:
            print(number, end=" ")
        print()

    # największa liczba (szukamy jej pętlą)
    def maximum(self):
        biggest = self.numbers[0]
        for number in self.numbers:
            if number > biggest:
                biggest = number
        return biggest

    # najmniejsza liczba
    def minimum(self):
        smallest = self.numbers[0]
        for number in self.numbers:
            if number < smallest:
                smallest = number
        return smallest

    # średnia arytmetyczna = suma / liczba elementów
    def mean(self):
        total = 0
        for number in self.numbers:
            total += number
        return total / len(self.numbers)

    # mediana = środkowa liczba po posortowaniu
    def median(self):
        sorted_numbers = sorted(self.numbers)   # sorted nie zmienia oryginalnej listy
        n = len(sorted_numbers)
        if n % 2 == 1:
            # nieparzysta liczba elementów - bierzemy środkowy
            return sorted_numbers[n // 2]
        # parzysta liczba elementów - średnia z dwóch środkowych
        return (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2

    # wypisuje wszystkie policzone wielkości
    def print_statistics(self):
        print('Numbers:', end=" ")
        self.show_numbers()
        print('Minimum:', self.minimum())
        print('Maximum:', self.maximum())
        print('Arithmetic mean:', self.mean())
        print('Median:', self.median())


def main():
    stats = Statistics()

    # liczby wczytujemy z klawiatury; pusta linia (sam Enter) kończy wpisywanie
    print('Enter numbers (empty line finishes):')
    while True:
        text = input('Number: ')
        if text == '':
            break
        stats.add_number(int(text))   # int() zamienia wpisany tekst na liczbę całkowitą

    stats.print_statistics()

if __name__ == "__main__":
    main()
