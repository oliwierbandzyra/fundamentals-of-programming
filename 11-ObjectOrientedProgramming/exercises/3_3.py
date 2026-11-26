###
# Program używający zmiany kanału w telewizorze
#
import tv_3_3

def main():
    tv = tv_3_3.TV()          # 1. tworzymy telewizor
    tv.show_status()          # 2. status
    tv.turn_on()              # 3. włączamy
    tv.show_status()          # 4. status
    tv.set_channel(5)         # 5. zmieniamy kanał na 5
    tv.show_status()          # 6. status
    tv.turn_off()             # 7. wyłączamy
    tv.show_status()          # 8. status

if __name__ == "__main__":
    main()
