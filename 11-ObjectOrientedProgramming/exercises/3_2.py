###
# Program sprawdzający, że numer kanału wyświetla się tylko przy włączonym TV
#
import tv_3_2

def main():
    tv = tv_3_2.TV()
    tv.show_status()   # wyłączony - bez numeru kanału
    tv.turn_on()
    tv.show_status()   # włączony - z numerem kanału
    tv.turn_off()
    tv.show_status()   # znowu wyłączony - bez numeru kanału

if __name__ == "__main__":
    main()
