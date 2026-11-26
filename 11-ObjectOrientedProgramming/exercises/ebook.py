###
# Moduł z klasą EBook (książka elektroniczna)
# (klasa jest w osobnym pliku, używa go program 4_4.py)
#
class EBook:
    # konstruktor: tytuł, autora i liczbę stron podajemy przy tworzeniu obiektu
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1    # aktualnie czytana strona (na początku pierwsza)
        self.is_open = False     # książka na początku jest zamknięta

    def open(self):
        self.is_open = True
        print('The book has been opened.')

    def close(self):
        self.is_open = False
        print('The book has been closed.')

    # przejście o jedną stronę do przodu (tylko gdy książka jest otwarta)
    def next_page(self):
        if self.is_open:
            # nie można wyjść poza ostatnią stronę
            if self.current_page < self.pages:
                self.current_page += 1
        else:
            print('The book is closed. Open it first.')

    # przejście o jedną stronę do tyłu (tylko gdy książka jest otwarta)
    def previous_page(self):
        if self.is_open:
            # nie można cofnąć się przed pierwszą stronę
            if self.current_page > 1:
                self.current_page -= 1
        else:
            print('The book is closed. Open it first.')

    # czytanie kilku stron naraz
    def read_pages(self, number_of_pages):
        if self.is_open:
            # powtarzamy przejście na następną stronę podaną liczbę razy
            for i in range(number_of_pages):
                self.next_page()
            print(f'You have read {number_of_pages} pages.')
        else:
            print('The book is closed. You cannot read it.')

    # wypisuje stan książki
    def show_status(self):
        print(f'Title: {self.title}')
        print(f'Author: {self.author}')
        print(f'Number of pages: {self.pages}')
        print(f'Current page: {self.current_page}')
