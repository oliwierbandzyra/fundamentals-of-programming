###
# Program sprawdzający regulację głośności w telewizorze
#
import tv_3_6

def main():
    tv = tv_3_6.TV()
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox', 'Discovery', 'HBO'])
    tv.turn_on()
    tv.show_status()          # głośność na początku 0

    # trzy razy głośniej
    tv.volume_up()
    tv.volume_up()
    tv.volume_up()
    tv.show_status()          # głośność 3

    # próba ściszenia poniżej 0: pięć razy ciszej
    for i in range(5):
        tv.volume_down()
    tv.show_status()          # głośność 0 (nie zejdzie poniżej zera)

    # próba podgłośnienia powyżej 10: dwanaście razy głośniej
    for i in range(12):
        tv.volume_up()
    tv.show_status()          # głośność 10 (nie przekroczy dziesięciu)

    tv.turn_off()
    tv.show_status()

if __name__ == "__main__":
    main()
