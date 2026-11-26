###
# Klasa Book z dodaną ceną książki
#
class Book():
    # NOWY parametr price: cenę podajemy przy tworzeniu obiektu
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price          # NOWY atrybut: cena książki
        self.current_page = 1       # aktualna strona (na początku 1)
        self.is_open = False        # czy książka jest otwarta (na początku nie)

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def change_page(self, page):
        self.current_page = page

    # wypisuje informacje o książce
    def display_info(self):
        print(f"My favourite book is {self.title}.")
        print(f"Written by {self.author}.")
        print(f"This book has {self.pages} pages.")
        print(f"The price of the book is {self.price}.")   # NOWA linia z ceną
        if self.is_open:
            print(f"I am just reading the book, page {self.current_page}.")
        else:
            print("I am going to read the book later.")


def main():
    # tworzenie obiektu na podstawie klasy Book (czwarty argument to cena 48)
    favourite_book = Book(
        "Harry Potter and the Philosopher's Stone",
        "J. K. Rowling", 223, 48)

    # używanie obiektu: wywołujemy jego metody
    favourite_book.open()
    favourite_book.change_page(15)
    favourite_book.display_info()
    favourite_book.close()

if __name__ == "__main__":
    main()
