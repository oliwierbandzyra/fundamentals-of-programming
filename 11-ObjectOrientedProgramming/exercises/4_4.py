###
# Program używający książki elektronicznej z modułu ebook.py
#
import ebook # import naszego modułu

def main():
    # 1. Tworzymy książkę (konstruktor dostaje tytuł, autora i liczbę stron)
    book = ebook.EBook('The Hobbit', 'J.R.R. Tolkien', 310)
    # 2. Otwieramy książkę
    book.open()
    # 3. Wypisujemy status
    book.show_status()
    # 4. Czytamy kilka stron
    book.read_pages(5)
    # 5. Wypisujemy status (numer strony się zmienił)
    book.show_status()
    # 6. Zamykamy książkę
    book.close()
    # 7. Próba czytania zamkniętej książki - pojawi się komunikat
    book.read_pages(3)

if __name__ == "__main__":
    main()
