###
# Klasa Contact_List - lista kontaktów (przechowuje obiekty klasy Contact)
#
class Contact_List:
    def __init__(self):
        self.contacts = []   # pusta lista na kontakty

    # dodaje nowy kontakt do listy (przyjmuje gotowy obiekt klasy Contact)
    def add_contact(self, contact):
        self.contacts.append(contact)

    # wyświetla wszystkie kontakty
    def display_contacts(self):
        print('CONTACT LIST')
        print('============')
        for contact in self.contacts:
            print(contact)   # print wywołuje __str__ z klasy Contact
