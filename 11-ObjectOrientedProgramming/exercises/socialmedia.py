###
# Klasa SocialMediaProfile - profil w mediach społecznościowych
# (to jest moduł z klasą, używa go program 1_4.py)
#
class SocialMediaProfile:
    def __init__(self, username):
        self.username = username   # nazwa użytkownika
        self.posts = []            # lista postów (na początku pusta)

    # dodaje nowy post do listy
    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} added a new post: {content}")

    # NOWA metoda: wypisuje nazwę użytkownika i ponumerowaną listę postów
    def display_timeline(self):
        print(f"{self.username}'s timeline:")
        number = 1   # numer aktualnego posta
        for post in self.posts:
            print(f"{number}. {post}")
            number += 1
