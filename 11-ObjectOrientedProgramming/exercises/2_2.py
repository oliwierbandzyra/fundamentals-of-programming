###
# Klasa Song (utwór muzyczny) z tekstowym opisem obiektu (metoda __str__)
#

# class definition
class Song:
    # konstruktor: ustawia dane utworu w chwili tworzenia obiektu
    def __init__(self, artist, title, album, year):
        self.artist = artist
        self.title = title
        self.album = album
        self.year = year

    # __str__ to specjalna metoda. Python wywołuje ją sam, gdy robimy print(obiekt).
    # Musi ZWRÓCIĆ tekst (return), który ma się wypisać.
    def __str__(self):
        # \n to przejście do nowej linii (tekst będzie miał 4 linie)
        return (f"Performer: {self.artist}\n"
                f"Title:     {self.title}\n"
                f"Album:     {self.album}\n"
                f"Year:      {self.year}")

# object creation - dwa obiekty (dwa utwory)
song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)

## object usage - print sam woła metodę __str__
print(song1)
print()
print(song2)
