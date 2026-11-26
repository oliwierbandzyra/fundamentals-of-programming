###
# Klasa TaxiRide (przejazd taksówką) z metodą drukującą paragon
#
class TaxiRide:
    def __init__(self, rate_per_km):
        self.rate_per_km = rate_per_km # stawka za kilometr w € (np. €2)
        self.distance = 0              # przejechana odległość (na początku 0)
        self.fare = 0                  # opłata za przejazd (na początku 0)

    # liczy opłatę: kilometry * stawka za kilometr
    def calculate_fare(self, distance):
        self.distance = distance
        self.fare = self.distance * self.rate_per_km

    # NOWA metoda: drukuje paragon z wszystkimi informacjami o przejeździe
    def print_receipt(self):
        print('TAXI RECEIPT')
        print('------------')
        print(f'Distance: {self.distance} km')
        print(f'Rate: €{self.rate_per_km} per km')
        # :.2f oznacza liczbę z dwoma miejscami po przecinku
        print(f'Fare: €{self.fare:.2f}')
        print()


def main():
    # pierwszy przejazd: stawka €2 za km
    ride1 = TaxiRide(2)
    ride1.calculate_fare(12.5)   # przejazd 12,5 km
    ride1.print_receipt()

    # drugi przejazd: inna stawka (€2.5 za km)
    ride2 = TaxiRide(2.5)
    ride2.calculate_fare(8)      # przejazd 8 km
    ride2.print_receipt()

if __name__ == "__main__":
    main()
