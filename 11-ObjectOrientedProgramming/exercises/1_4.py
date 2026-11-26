###
# Program używający klasy SocialMediaProfile z pliku socialmedia.py
#
import socialmedia # import naszego własnego modułu (pliku socialmedia.py)

def main():
    # tworzymy obiekt: profil użytkownika 'johndoe'
    # klasę wywołujemy przez nazwę modułu: socialmedia.SocialMediaProfile
    user = socialmedia.SocialMediaProfile('johndoe')

    # dodajemy trzy posty (każde wywołanie add_post dopisuje post do listy)
    user.add_post("Hello, world!")
    user.add_post("Had a great day at the park!")
    user.add_post("What's up, Natalie? How are you?")

    print()
    # wypisanie nazwy użytkownika i jego postów
    user.display_timeline()

if __name__ == "__main__":
    main()
