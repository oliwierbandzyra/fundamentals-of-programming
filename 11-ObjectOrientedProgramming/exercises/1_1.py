###
# Klasa Student z trzecim atrybutem (kierunek studiów) i trzema studentami
#

# class tworzy "foremkę" (wzór) na obiekty. Klasa opisuje, jakie dane ma student.
class Student():
    # __init__ to konstruktor. Uruchamia się sam przy tworzeniu każdego nowego obiektu.
    # self oznacza "ten konkretny obiekt, który właśnie tworzymy".
    def __init__(self):
        # atrybuty to zmienne należące do obiektu (jego dane)
        self.name = ""
        self.age = 0
        self.major = ""   # NOWY, trzeci atrybut: kierunek studiów


def main():
    # Tworzenie obiektów na podstawie klasy. Student() wywołuje konstruktor.
    # Z jednej klasy powstają trzy osobne obiekty (każdy ma własne dane).
    student1 = Student()
    student2 = Student()
    student3 = Student()   # NOWY, trzeci student

    # Przypisanie wartości atrybutom: obiekt.atrybut = wartość
    student1.name = "Dominic"
    student1.age = 19
    student1.major = "Computer Science"

    student2.name = "Olivia"
    student2.age = 21
    student2.major = "Finance"

    student3.name = "Martin"
    student3.age = 20
    student3.major = "Economics"

    # Wypisanie danych wszystkich studentów
    print('LIST OF STUDENTS')
    print('================')
    print(f'{student1.name}, {student1.age} years old, {student1.major}')
    print(f'{student2.name}, {student2.age} years old, {student2.major}')
    print(f'{student3.name}, {student3.age} years old, {student3.major}')

# Ten warunek uruchamia main() tylko wtedy, gdy odpalamy ten plik bezpośrednio
if __name__ == "__main__":
    main()
