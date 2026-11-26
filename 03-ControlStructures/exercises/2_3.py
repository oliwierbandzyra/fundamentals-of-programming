driving_mode = input("Enter driving mode (A/M/E): ")
driving_mode = driving_mode.upper() #do dużych liter aby nie miało problemu z małymi zamieniało na duże
distance = int(input("Enter distance in km: "))
if distance < 0: # sprawdzanie żeby liczba nie była na minusie
  print("Dystans nie może być ujemny")
else:
  fuel_consumption = 0
  poprawny_tryb = True
  # Spalanie na 100km zależne od trybu
  if driving_mode == "A":
    fuel_consumption = 7
  elif driving_mode == "M":
    fuel_consumption = 9
  elif driving_mode == "E":
    fuel_consumption = 6
  else:
    poprawny_tryb = False
    print("Zły tryb jazdy wybierz A M E")

  if poprawny_tryb: #sprawdzenie czy ktoś źle nie wpisał jesli dobrze przeliczenie i wypisanie
    total_consumption = (distance / 100) * fuel_consumption
    print(f"Total fuel consumption over a distance of {distance} km in driving mode {driving_mode} is {total_consumption} liters")
    #wypisanie z f-stringiem wyniku