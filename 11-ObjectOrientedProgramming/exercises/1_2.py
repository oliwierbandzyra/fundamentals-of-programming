###
# Klasa Square (kwadrat) z metodami liczącymi pole i obwód
#
class Square:
    # konstruktor: przy tworzeniu kwadratu podajemy długość boku a
    def __init__(self, a):
        self.a = a   # zapisujemy bok w atrybucie obiektu

    # metoda to funkcja należąca do klasy. Liczy pole kwadratu.
    def area(self):
        # self.a to bok TEGO kwadratu, na którym wywołujemy metodę
        return self.a * self.a

    # NOWA metoda: obwód kwadratu to cztery boki
    def perimeter(self):
        return 4 * self.a


def main():
    # tworzymy dwa obiekty (dwa kwadraty) z różnymi bokami
    square1 = Square(4)
    square2 = Square(6)

    # wywołanie metody: obiekt.metoda()
    print('Square with side 4:')
    print(f'Area is {square1.area()}, Perimeter is {square1.perimeter()}')
    print('Square with side 6:')
    print(f'Area is {square2.area()}, Perimeter is {square2.perimeter()}')

if __name__ == "__main__":
    main()
