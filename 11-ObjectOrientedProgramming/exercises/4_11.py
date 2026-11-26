###
# Klasa C - stadion podzielony na sektory (słownik: litera sektora -> liczba kibiców)
#
class C:
    # słownik z sektorami przekazujemy przy tworzeniu obiektu
    def __init__(self, sectors):
        self.sectors = sectors

    # m1: zmienia liczbę kibiców w sektorze s albo dodaje nowy sektor
    def m1(self, s, n):
        # przypisanie do klucza robi obie rzeczy:
        # jeśli sektor istnieje - zmienia wartość, jeśli nie - dodaje nową parę
        self.sectors[s] = n

    # m2: zwraca sumę kibiców w sektorach wymienionych w tekście s (np. "GD")
    def m2(self, s):
        total = 0
        # przechodzimy po każdej literze tekstu
        for letter in s:
            # sektory, których nie ma na stadionie, pomijamy
            if letter in self.sectors:
                total += self.sectors[letter]
        return total


def main():
    stadium = C({"A": 120, "D": 150, "G": 90, "K": 110})
    stadium.m1("G", 130)
    print('m2("GD") returns', stadium.m2("GD"))     # 130 + 150 = 280
    print('m2("KEJ") returns', stadium.m2("KEJ"))   # E i J nie istnieją, więc tylko 110

if __name__ == "__main__":
    main()
