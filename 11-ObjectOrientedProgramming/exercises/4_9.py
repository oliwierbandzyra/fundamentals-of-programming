###
# Klasa C - pracownik (nazwisko, pierwsza litera imienia i staż pracy)
#
class C:
    # dane pracownika podajemy w kolejności: imię, nazwisko, wiek, staż
    def __init__(self, first_name, last_name, age, seniority):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.seniority = seniority

    # tekstowa reprezentacja obiektu: nazwisko + pierwsza litera imienia + staż
    def __str__(self):
        # first_name[0] to pierwsza litera imienia
        text = self.last_name + self.first_name[0] + str(self.seniority)
        # dorosły (co najmniej 18 lat) - wielkie litery, w przeciwnym razie małe
        if self.age >= 18:
            return text.upper()
        else:
            return text.lower()


def main():
    employee1 = C("Anna", "May", 17, 7)
    employee2 = C("George", "Brown", 21, 4)
    # print wywołuje metodę __str__
    print(employee1)   # maya7
    print(employee2)   # BROWNG4

if __name__ == "__main__":
    main()
