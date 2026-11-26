###
# Program używający telewizora z siedmioma kanałami
#
import tv_3_5

def main():
    tv = tv_3_5.TV()
    # ustawiamy 7 kanałów
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox', 'Discovery', 'HBO'])
    tv.turn_on()

    tv.show_status()      # kanał 1
    tv.set_channel(4)
    tv.show_status()      # kanał 4 (TVN)
    tv.set_channel(7)
    tv.show_status()      # kanał 7 (HBO)
    tv.set_channel(9)
    tv.show_status()      # kanał 9 - poza listą, bez nazwy
    tv.set_channel(2)
    tv.show_status()      # kanał 2 (TVP2)

    tv.turn_off()
    tv.show_status()

if __name__ == "__main__":
    main()
